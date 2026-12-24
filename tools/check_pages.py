"""Compare each robot page in wiki/robots/ with its `links.repo` today. The --pages part of check_sources.py."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from common import as_date, dig, flow, load_frontmatter, read_text, wiki_pages, write_text
from upstream import STALE_PUSH_DAYS, TODAY, GitHub, RateLimited, Unreadable, read_upstream

# Page links may point into a repo (…/tree/main/hardware); the repo is what gets checked.
GITHUB_LINK = re.compile(r"^https?://(?:www\.)?github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?(?:[/#?].*)?$")
REQUESTS_PER_PAGE = 2  # the repo, and its newest commit
MATURITY_LINE = re.compile(r"^maturity:\s*\{(?P<body>.*)\}\s*(?P<comment>#.*)?$")
SPDX_WORD = re.compile(r"[A-Za-z0-9.+-]+")


def robot_pages() -> dict[str, tuple[Path, dict]]:
    """Every robot page by slug; pages whose frontmatter cannot be read are left to the lint."""
    pages = {}
    for path in wiki_pages("robots"):
        data, _ = load_frontmatter(path)
        if data and data.get("type") == "robot":
            pages[path.stem] = (path, data)
    return pages


def normal_licence(spdx: str) -> str:
    # GitHub reports GPL-3.0 for both GPL-3.0-only and GPL-3.0-or-later.
    return re.sub(r"(-ONLY|-OR-LATER|\+)$", "", spdx.upper())


def licence_ids(expression) -> set[str]:
    """The licence ids in an SPDX expression such as 'CC-BY-NC-4.0 AND MIT'."""
    words = SPDX_WORD.findall(str(expression or ""))
    return {normal_licence(w) for w in words if w.upper() not in ("AND", "OR", "WITH")}


def licence_flag(page: dict, detected: str | None) -> str | None:
    """A flag when GitHub's licence is neither the page's software nor its hardware licence."""
    if not detected or detected == "NOASSERTION":
        return None
    listed = {kind: dig(page, "license", kind) for kind in ("software", "hardware")}
    listed = {kind: value for kind, value in listed.items() if value}
    if any(normal_licence(detected) in licence_ids(value) for value in listed.values()):
        return None
    if not listed:
        return f"GitHub licence is {detected}; the page lists no software or hardware licence"
    return f"GitHub licence is {detected} (page: {', '.join(f'{k} {v}' for k, v in listed.items())})"


def check_page(gh: GitHub, slug: str, page: dict) -> dict:
    url = str(dig(page, "links", "repo") or "")
    result = {"page": slug, "repo": url, "flags": [], "now": {}, "ok": False}
    match = GITHUB_LINK.match(url)
    if not match:
        result["problem"] = "repo not on GitHub: check by hand"
        result["flags"].append(result["problem"])
        return result
    full_name = f"{match.group(1)}/{match.group(2)}"

    now = read_upstream(gh, full_name)
    if now is None:
        result["flags"].append("repo not found: deleted or made private")
        return result
    pushed = as_date(now["pushed"])
    now["active"] = not now["archived"] and pushed is not None and (TODAY - pushed).days <= STALE_PUSH_DAYS
    result["now"] = now
    result["ok"] = True

    flags = result["flags"]
    active = dig(page, "maturity", "active")
    if str(now["full_name"]).lower() != full_name.lower():
        flags.append(f"moved to {now['full_name']}")
    if now["archived"] and active is not False:
        flags.append("archived")
    licence = licence_flag(page, now["license"])
    if licence:
        flags.append(licence)

    recorded, newest = as_date(dig(page, "maturity", "last_commit")), as_date(now.get("commit_date"))
    if newest and not recorded:
        flags.append("no maturity.last_commit on the page")
    elif newest and newest > recorded:
        flags.append(f"new commits since {recorded}")

    if active is True and pushed and (TODAY - pushed).days > STALE_PUSH_DAYS:
        flags.append(f"no push since {pushed}, but the page says active")
    if active is False and now["active"]:
        flags.append(f"pushed on {pushed}, but the page says inactive")
    return result


def check_pages(gh: GitHub, slugs: list[str], pages: dict) -> tuple[list[dict], list[str]]:
    """Check pages while the API has requests left; return the results and the skipped slugs."""
    try:
        gh.check_limit()
    except (RateLimited, Unreadable):
        pass  # the loop below stops at the limit either way
    results = []
    for index, slug in enumerate(slugs):
        left = gh.requests_left()
        if left is not None and left < REQUESTS_PER_PAGE:
            return results, slugs[index:]
        try:
            results.append(check_page(gh, slug, pages[slug][1]))
        except RateLimited:
            return results, slugs[index:]
        except Unreadable as exc:
            repo = dig(pages[slug][1], "links", "repo")
            results.append({"page": slug, "repo": repo, "flags": [str(exc)], "now": {}, "ok": False, "problem": str(exc)})
    return results, []


def bool_text(value) -> str:
    return "true" if value is True else "false" if value is False else "—"


def change_text(before, after) -> str:
    """'before → after', with the difference when both are counts."""
    if isinstance(before, int) and not isinstance(before, bool) and isinstance(after, int):
        return f"{before} → {after} ({after - before:+d})"
    return f"{'—' if before in (None, '') else before} → {'—' if after is None else after}"


def pages_section(results: list[dict], pages: dict, skipped: list[str], no_repo: list[str]) -> str:
    lines = [
        f"Checked {len(results)} robot page(s) in `wiki/robots/` against their `links.repo` with "
        "`tools/check_sources.py --pages`. New commits mean the page's `maturity` and `last_verified` "
        f"are out of date; \"active\" means a push in the last {STALE_PUSH_DAYS} days and not archived. "
        "Flagged pages go to `/review-sources`.",
        "",
    ]
    if skipped:
        lines += [f"Skipped near the API rate limit, {len(skipped)} page(s): {', '.join(skipped)}.", ""]
    if no_repo:
        lines += [f"No `links.repo`, so not checked: {', '.join(no_repo)}.", ""]
    lines += [
        "| Page | Flags | Last commit (page → now) | Active (page → now) | Stars (page → now) | GitHub licence | Last push |",
        "|---|---|---|---|---|---|---|",
    ]
    for result in results:
        page, now = pages[result["page"]][1], result["now"]
        flags = "; ".join(result["flags"]) or "no change"
        pushed = (now.get("pushed") or "—") + (" (archived)" if now.get("archived") else "")
        lines.append(
            f"| {result['page']} | {flags} | {change_text(dig(page, 'maturity', 'last_commit'), now.get('commit_date'))} | "
            f"{bool_text(dig(page, 'maturity', 'active'))} → {bool_text(now.get('active'))} | "
            f"{change_text(dig(page, 'maturity', 'stars'), now.get('stars'))} | {now.get('license') or '—'} | {pushed} |"
        )
    return "\n".join(lines)


def update_maturity(path: Path, values: dict) -> list[str] | None:
    """Edit a page's one-line `maturity: {…}`; return the keys changed, or None without that line."""
    lines = read_text(path).split("\n")
    end = next((i for i in range(1, len(lines)) if lines[i] == "---"), 0)
    for i in range(1, end):
        match = MATURITY_LINE.match(lines[i])
        if match:
            break
    else:
        return None
    current = yaml.safe_load("{" + match.group("body") + "}") or {}
    changed = [key for key, value in values.items() if value is not None and current.get(key) != value]
    if changed:
        merged = {**current, **{key: values[key] for key in changed}}
        comment = f"  {match.group('comment')}" if match.group("comment") else ""
        lines[i] = f"maturity: {flow(merged)}{comment}"
        write_text(path, "\n".join(lines))
    return changed


def record_pages(results: list[dict], pages: dict) -> list[str]:
    notes = []
    for result in results:
        if not result["ok"]:
            continue
        now = result["now"]
        values = {"last_commit": as_date(now.get("commit_date")), "stars": now.get("stars"), "active": now.get("active")}
        changed = update_maturity(pages[result["page"]][0], values)
        if changed is None:
            notes.append(f"{result['page']}: no one-line `maturity: {{…}}` in the frontmatter; update it by hand")
        elif changed:
            notes.append(f"{result['page']}: {', '.join(changed)}")
    return notes
