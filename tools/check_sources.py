#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Compare every source registry entry, or every robot page, with its upstream today.

Registry mode asks GitHub about each source, and PyPI or npm about each `package`, and reports what
changed since the recorded baseline: new commits or releases, archived or moved repos, licence
changes, and repos with no push for 180 days. Page mode (--pages) checks each robot page in
wiki/robots/ against its `links.repo`: moved or deleted, archived, a licence on GitHub the page does
not list, commits newer than `maturity.last_commit`, and `maturity.active` against the last push.
It changes nothing unless asked:

  uv run tools/check_sources.py                  report in the terminal
  uv run tools/check_sources.py --report         also write sources/reports/<today>.md
  uv run tools/check_sources.py --record         also set last_checked to today in the registry
  uv run tools/check_sources.py --rebaseline ID  record today's upstream state as ID's baseline
  uv run tools/check_sources.py --only ID ...    check only these entries
  uv run tools/check_sources.py --json           print the results as JSON

  uv run tools/check_sources.py --due            check only what is due (check_days in schema.yaml)
  uv run tools/check_sources.py --changed        print one line for each source that changed, no table
  uv run tools/check_sources.py --before-use ID  one source: the version tested here, the newest one,
                                                 and the release notes between them

  uv run tools/check_sources.py --pages                 check the robot pages instead
  uv run tools/check_sources.py --pages --only SLUG ... check only these pages
  uv run tools/check_sources.py --pages --report        add a pages section to today's report
  uv run tools/check_sources.py --pages --record-pages  set maturity.last_commit, stars and active

--due, --changed and --json go together, also with --pages. Retired entries are skipped, except by
--only and --before-use. Exit codes of --changed and --before-use: 0 nothing new, 1 something to
read, 2 a wrong command, 3 something could not be checked, and the output says what.

Without GITHUB_TOKEN the API allows 60 requests an hour: about 15 sources or 30 pages. What it has
no requests left for is named, with exit code 3 in registry mode. The token is read from the
environment, and never printed or stored.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
from pathlib import Path

import before_use
from check_pages import check_pages, pages_section, record_pages, robot_pages
from common import ROOT, as_date, dig, flow, load_yaml, read_text, utf8_output, write_text
from upstream import (
    COUNT_WINDOW,
    STALE_PUSH_DAYS,
    TODAY,
    GitHub,
    RateLimited,
    Unreadable,
    latest_release,
    newest_package,
    package_of,
    plain_version,
    read_upstream,
    same_commit,
)

REGISTRY = ROOT / "sources" / "registry.yaml"
REPORTS = ROOT / "sources" / "reports"
SCHEMA = ROOT / "tools" / "schema.yaml"
GITHUB_REPO = re.compile(r"^https://github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?/?$")
REPORT_SECTIONS = {"registry": "## Registry sources", "pages": "## Robot Atlas pages"}
NOTHING_NEW, SOMETHING_NEW, WRONG_COMMAND, NOT_CHECKED = 0, 1, 2, 3  # exit codes


# --- Registry entries ------------------------------------------------------------------------


def check(gh: GitHub, entry: dict) -> dict:
    """One entry against its upstream today.

    `flags` is all there is to say, as the report shows it. `changes` is the part that is new since the baseline,
    `health` what holds whether it is new or not, and `problem` why the entry could not be checked.
    """
    result = {"id": entry.get("id"), "status": entry.get("status"), "flags": [], "changes": [], "health": [], "now": {}, "ok": False, "problem": None}
    try:
        compare(gh, entry, result)
    except Unreadable as exc:
        result["ok"] = False
        result["problem"] = str(exc)
        result["flags"].append(str(exc))
    return result


def compare(gh: GitHub, entry: dict, result: dict) -> None:
    flags, changes, health = result["flags"], result["changes"], result["health"]
    match = GITHUB_REPO.match(str(entry.get("url") or ""))
    if not match:
        raise Unreadable("not on GitHub: check by hand")
    full_name = f"{match.group(1)}/{match.group(2)}"
    base, pinned = entry.get("baseline") or {}, entry.get("pinned") or {}

    now = read_upstream(gh, full_name)
    if now is None:
        for found in (flags, changes, health):
            found.append("repo not found: deleted or made private")
        return
    result["now"] = now

    if str(now["full_name"]).lower() != full_name.lower():
        health.append(f"moved to {now['full_name']}")
    if now["license"] and now["license"] != "NOASSERTION" and entry.get("license") and now["license"] != entry["license"]:
        health.append(f"licence is now {now['license']} (registry: {entry['license']})")
    if now["archived"] != bool(base.get("archived")):
        flags.append("archived" if now["archived"] else "no longer archived")
    flags += health
    changes += flags

    count_commits(gh, entry, result)
    package = package_of(entry)
    if package:
        now["release"], now["release_date"] = newest_package(*package, gh.timeout)
    else:
        now["release"], now["release_date"] = latest_release(gh, now["full_name"])
    latest = plain_version(now["release"])
    known = {plain_version(base.get("release")), plain_version(pinned.get("version"))} - {""}
    if latest and latest not in known:
        flags.append(f"new release {now['release']}")
    # Some baselines were read without the releases, so a release older than such a baseline is no news.
    released, seen = as_date(now["release_date"]), as_date(base.get("as_of"))
    old = not base.get("release") and released and seen and released < seen
    if latest and latest != plain_version(base.get("release")) and not old:
        changes.append(f"new release {now['release']}")

    pushed = as_date(now["pushed"])
    if pushed and (TODAY - pushed).days > STALE_PUSH_DAYS:
        quiet = f"no push since {pushed}"
        flags.append(quiet)
        health.append(quiet)
        if seen and (seen - pushed).days <= STALE_PUSH_DAYS:
            changes.append(quiet)
    result["ok"] = True


def count_commits(gh: GitHub, entry: dict, result: dict) -> None:
    """Flag the commits since our pin, or else since the baseline; a change is only what came after the baseline."""
    now = result["now"]
    base, pin = dig(entry, "baseline", "commit"), dig(entry, "pinned", "commit")
    base = base or pin
    if not now.get("head") or all(not ref or same_commit(ref, now["head"]) for ref in (pin, base)):
        return
    # The commits list is far lighter than the compare endpoint, which returns whole diffs.
    recent = gh.rows(f"/repos/{now['full_name']}/commits?sha={now['head']}&per_page={COUNT_WINDOW}")
    shas = [str(row.get("sha") or "") for row in recent]

    def since(reference: str, label: str) -> str | None:
        position = next((i for i, sha in enumerate(shas) if same_commit(reference, sha)), None)
        if position == 0:
            return None
        if position is not None:
            return f"{position} new commit(s) since {label}"
        if len(shas) == COUNT_WINDOW:
            return f"more than {COUNT_WINDOW} new commits since {label}"
        return f"head moved since {label}; {label} commit not found upstream"

    if pin:
        now["since_pin"] = since(pin, "pin")
    since_base = since(base, "baseline")
    result["flags"] += filter(None, [now.get("since_pin") if pin else since_base])
    result["changes"] += filter(None, [since_base])


def check_entries(gh: GitHub, ids: list[str], entries: dict[str, dict]) -> tuple[list[dict], int]:
    """The results of all ids, and how many of them were left out because GitHub's requests were used up."""
    results = []
    for index, ident in enumerate(ids):
        try:
            results.append(check(gh, entries[ident]))
        except RateLimited as exc:
            left = ids[index:]
            why = f"left out: {exc}"
            results += [
                {"id": i, "status": entries[i].get("status"), "flags": [why], "changes": [], "health": [], "now": {}, "ok": False, "problem": why}
                for i in left
            ]
            return results, len(left)
    return results, 0


def stars_text(entry: dict, now: dict) -> str:
    before, after = dig(entry, "baseline", "stars"), now.get("stars")
    if after is None:
        return "—"
    if isinstance(before, int):
        return f"{after} ({after - before:+d})"
    return str(after)


def registry_section(results: list[dict], entries: dict[str, dict]) -> str:
    lines = [
        f"Checked {len(results)} source(s) against the baselines in `sources/registry.yaml` with "
        "`tools/check_sources.py`. Flagged entries go to `/review-sources`.",
        "",
        "| Source | Status | Flags | Commit (baseline → now) | Latest release | Stars | Last push |",
        "|---|---|---|---|---|---|---|",
    ]
    for result in results:
        entry, now = entries[result["id"]], result["now"]
        commit = f"{dig(entry, 'baseline', 'commit') or '—'} → {now.get('commit') or '—'}"
        flags = "; ".join(result["flags"]) or "no change"
        lines.append(
            f"| {result['id']} | {result['status']} | {flags} | {commit} | {now.get('release') or '—'} | "
            f"{stars_text(entry, now)} | {now.get('pushed') or '—'} |"
        )
    return "\n".join(lines)


def entry_span(lines: list[str], ident: str) -> tuple[int, int] | None:
    """The registry lines of one entry: from its '- id:' line to the next entry or comment."""
    start = next((i for i, line in enumerate(lines) if line.rstrip() == f"  - id: {ident}"), None)
    if start is None:
        return None
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("  - id: ") or lines[i].startswith("  #")),
        len(lines),
    )
    return start, end


def set_field(lines: list[str], span: tuple[int, int], key: str, value: str) -> bool:
    for i in range(*span):
        if lines[i].startswith(f"    {key}:"):
            lines[i] = f"    {key}: {value}"
            return True
    return False


def append_history(lines: list[str], span: tuple[int, int], event: str, note: str) -> None:
    last = max((i for i in range(*span) if lines[i].startswith("      - {date:")), default=None)
    if last is not None:
        lines.insert(last + 1, f"      - {{date: {TODAY}, event: {event}, note: {note}}}")


def update_registry(results: list[dict], record: bool, rebaseline: set[str]) -> list[str]:
    lines = read_text(REGISTRY).split("\n")
    changed = []
    for result in results:
        if not result["ok"]:
            continue
        span = entry_span(lines, result["id"])
        if span is None:
            continue
        if record and set_field(lines, span, "last_checked", str(TODAY)):
            changed.append(f"{result['id']}: last_checked")
        if result["id"] in rebaseline:
            now = result["now"]
            baseline = {
                "as_of": TODAY,
                "commit": now.get("commit"),
                "commit_date": now.get("commit_date"),
                "release": now.get("release"),
                "stars": now.get("stars"),
                "archived": now.get("archived"),
            }
            if set_field(lines, span, "baseline", flow(baseline)):
                span = entry_span(lines, result["id"])
                append_history(lines, span, "rebaselined", "upstream state recorded as the new baseline")
                changed.append(f"{result['id']}: baseline")
    write_text(REGISTRY, "\n".join(lines))
    return changed


# --- What is due, and what changed --------------------------------------------------------------


def days_over(kind: str, last_look) -> int:
    """How many days a check is overdue; below 0 it is not due yet. The days of each kind stand in tools/schema.yaml."""
    looked = as_date(last_look)
    return (TODAY - looked).days - load_yaml(SCHEMA)["check_days"].get(kind, 0) if looked else 9999


def due(overdue: dict[str, int]) -> list[str]:
    """The names that are due, the most overdue first, so that a run which is cut short did those."""
    return sorted((name for name, over in overdue.items() if over >= 0), key=lambda name: -overdue[name])


def print_changed(results: list[dict], as_json: bool) -> int:
    """One line for each source or page that changed, and one for each reason why some were not checked."""
    changed = {r.get("id") or r["page"]: r["changes"] for r in results if r["changes"]}
    unchecked: dict[str, list[str]] = {}
    for result in results:
        if result["problem"]:
            unchecked.setdefault(result["problem"], []).append(result.get("id") or result["page"])
    checked = len(results) - sum(map(len, unchecked.values()))
    if as_json:
        print(json.dumps({"checked": checked, "changed": changed, "not_checked": unchecked}, indent=2, default=str))
    else:
        for name, changes in changed.items():
            print(f"{name}: {'; '.join(changes)}")
        if not changed:
            print(f"Nothing changed: {checked} checked.")
        for reason, names in unchecked.items():
            print(f"NOT CHECKED, {len(names)}: {', '.join(names)} ({reason})")
    return NOT_CHECKED if unchecked else SOMETHING_NEW if changed else NOTHING_NEW


# --- Report and command line -----------------------------------------------------------------


def report_text(sections: dict[str, str]) -> str:
    lines = [f"# Source check {TODAY}"]
    for kind, heading in REPORT_SECTIONS.items():
        if sections.get(kind):
            lines += ["", heading, "", sections[kind].strip()]
    return "\n".join(lines) + "\n"


def report_sections(text: str) -> dict[str, str]:
    """The sections of a report; text before any section heading is the registry's (older reports)."""
    kinds = {heading: kind for kind, heading in REPORT_SECTIONS.items()}
    sections, kind, body = {}, "registry", []
    for line in text.split("\n")[1:]:
        if line.strip() in kinds:
            sections[kind] = "\n".join(body).strip()
            kind, body = kinds[line.strip()], []
        else:
            body.append(line)
    sections[kind] = "\n".join(body).strip()
    return {k: v for k, v in sections.items() if v}


def write_report(kind: str, body: str) -> Path:
    """Write one section of today's report, keeping the other section if it is there."""
    path = REPORTS / f"{TODAY}.md"
    sections = report_sections(read_text(path)) if path.exists() else {}
    sections[kind] = body
    write_text(path, report_text(sections))
    return path


def run_registry(args: argparse.Namespace, gh: GitHub) -> int:
    entries = registry_entries()
    rebaseline = set(args.rebaseline)
    wanted = set(args.only or []) | rebaseline
    unknown = wanted - set(entries)
    if unknown:
        print(f"not in the registry: {', '.join(sorted(unknown))}", file=sys.stderr)
        return WRONG_COMMAND
    ids = [i for i in entries if (i in wanted if wanted else entries[i].get("status") != "retired")]
    if args.due:
        ids = due({i: 9999 if i in rebaseline else days_over(entries[i].get("kind"), entries[i].get("last_checked")) for i in ids})
        if not ids:
            return say_nothing_due(args)

    results, left_out = check_entries(gh, ids, entries)
    section = registry_section(results, entries)
    status = NOT_CHECKED if left_out else 0
    if args.changed:
        status = print_changed(results, args.json)
    else:
        print(json.dumps(results, indent=2, default=str) if args.json else report_text({"registry": section}))
    if left_out:
        print(f"left out {left_out} of {len(ids)} source(s): {results[-1]['problem'].removeprefix('left out: ')}", file=sys.stderr)
    if args.report:
        print(f"wrote {write_report('registry', section).relative_to(ROOT).as_posix()}", file=sys.stderr)
    if args.record or args.rebaseline:
        for change in update_registry(results, args.record, rebaseline):
            print(f"registry: {change}", file=sys.stderr)
    return status


def run_before_use(args: argparse.Namespace, gh: GitHub) -> int:
    ident, entries = args.before_use, registry_entries()
    if ident not in entries:
        near = [i for i in entries if ident.lower() in i or ident.lower() in str(entries[i].get("url")).lower()]
        near += [i for i in difflib.get_close_matches(ident.lower(), entries, n=5, cutoff=0.5) if i not in near]
        hint = f" Do you mean: {', '.join(near[:5])}?" if near else " All ids: sources/README.md."
        print(f"'{ident}' is not in the registry.{hint}", file=sys.stderr)
        return WRONG_COMMAND
    entry = entries[ident]
    try:
        facts = before_use.look(gh, entry, check(gh, entry))
    except RateLimited as exc:
        facts = before_use.not_checked(entry, str(exc))
    print(json.dumps(facts, indent=2, default=str) if args.json else before_use.text(facts))
    if facts["problem"]:
        return NOT_CHECKED
    return SOMETHING_NEW if facts["news"] else NOTHING_NEW


def registry_entries() -> dict[str, dict]:
    registry = load_yaml(REGISTRY) or {}
    return {e["id"]: e for e in registry.get("sources") or [] if isinstance(e, dict) and e.get("id")}


def say_nothing_due(args: argparse.Namespace) -> int:
    if args.json:
        print(json.dumps({"checked": 0, "changed": {}, "not_checked": {}} if args.changed else []))
    else:
        print("Nothing is due.")
    return 0


def run_pages(args: argparse.Namespace, gh: GitHub) -> int:
    pages = robot_pages()
    unknown = set(args.only or []) - set(pages)
    if unknown:
        print(f"not a robot page in wiki/robots/: {', '.join(sorted(unknown))}", file=sys.stderr)
        return WRONG_COMMAND
    slugs = [s for s in pages if s in args.only] if args.only else list(pages)
    if args.due:
        slugs = due({s: days_over("robot", pages[s][1].get("last_verified")) for s in slugs})
        if not slugs:
            return say_nothing_due(args)
    no_repo = [s for s in slugs if not dig(pages[s][1], "links", "repo")]
    slugs = [s for s in slugs if s not in no_repo]

    results, skipped = check_pages(gh, slugs, pages)
    section = pages_section(results, pages, skipped, no_repo)
    status = 0
    if args.changed:
        status = print_changed(changed_pages(results, skipped, no_repo), args.json)
    elif args.json:
        print(json.dumps({"pages": results, "skipped": skipped, "no_repo": no_repo}, indent=2, default=str))
    else:
        print(report_text({"pages": section}))
    if skipped:
        print(
            f"skipped {len(skipped)} of {len(slugs)} page(s): the GitHub API limit resets {gh.reset_time()}. "
            "Set GITHUB_TOKEN, or run again later with --only.",
            file=sys.stderr,
        )
    if args.report:
        print(f"wrote {write_report('pages', section).relative_to(ROOT).as_posix()}", file=sys.stderr)
    if args.record_pages:
        for note in record_pages(results, pages):
            print(f"page: {note}", file=sys.stderr)
    return status


def changed_pages(results: list[dict], skipped: list[str], no_repo: list[str]) -> list[dict]:
    """The robot pages in the form that print_changed reads. A page is its own baseline, so each of its flags is a change."""
    rows = [{"page": r["page"], "changes": [] if r.get("problem") else r["flags"], "problem": r.get("problem")} for r in results]
    rows += [{"page": slug, "changes": [], "problem": "left out: GitHub's requests are used up"} for slug in skipped]
    return rows + [{"page": slug, "changes": [], "problem": "no `links.repo` on the page"} for slug in no_repo]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pages", action="store_true", help="check the robot pages in wiki/robots/ instead of the registry")
    parser.add_argument("--only", nargs="+", metavar="ID", help="check only these registry ids (with --pages: page slugs)")
    parser.add_argument("--due", action="store_true", help="check only what was not checked for the days of its kind")
    parser.add_argument("--changed", action="store_true", help="print only what changed, one line each, and what could not be checked")
    parser.add_argument("--before-use", metavar="ID", help="one source: the version tested here, the newest, the notes between them")
    parser.add_argument("--report", action="store_true", help="write this check's section of sources/reports/<today>.md")
    parser.add_argument("--record", action="store_true", help="set last_checked to today for checked entries")
    parser.add_argument("--rebaseline", nargs="+", metavar="ID", default=[], help="record today's state as the baseline")
    parser.add_argument("--record-pages", action="store_true", help="with --pages: set maturity.last_commit, stars and active")
    parser.add_argument("--json", action="store_true", help="print the results as JSON")
    args = parser.parse_args()
    if args.pages and (args.record or args.rebaseline):
        parser.error("--record and --rebaseline are for registry entries; pages use --record-pages")
    if args.record_pages and not args.pages:
        parser.error("--record-pages needs --pages")
    others = (args.pages, args.only, args.due, args.changed, args.report, args.record, args.rebaseline, args.record_pages)
    if args.before_use is not None and any(others):
        parser.error("--before-use looks at one source and goes only with --json")
    utf8_output()

    if args.before_use is not None:
        return run_before_use(args, GitHub(os.environ.get("GITHUB_TOKEN"), timeout=10))
    gh = GitHub(os.environ.get("GITHUB_TOKEN"))
    status = run_pages(args, gh) if args.pages else run_registry(args, gh)
    if gh.remaining is not None:
        print(f"GitHub API requests left this hour: {gh.remaining}", file=sys.stderr)
    return status


if __name__ == "__main__":
    sys.exit(main())
