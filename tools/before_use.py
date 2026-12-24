"""One source before somebody works with it: the version tested here, the newest one, and the release notes between them.

The --before-use part of check_sources.py. look() collects the facts and text() writes them for a reader.
"""

from __future__ import annotations

from common import dig
from upstream import PACKAGE_SITES, GitHub, Unreadable, package_of, package_page, plain_version, version_key

MOST_NOTES = 20  # release notes named one by one; the page with all releases has the rest


def not_checked(entry: dict, reason: str) -> dict:
    """The facts of a source that could not be read: what the registry knows, and why there is no more."""
    history = [h for h in entry.get("history") or [] if isinstance(h, dict)]
    return {
        "id": entry["id"],
        "url": entry.get("url"),
        "status": entry.get("status"),
        "status_note": dig(history[-1], "note") if history and entry.get("status") in ("rejected", "retired") else None,
        "tested": {key: str(value) for key in ("version", "commit") if (value := dig(entry, "pinned", key))},
        "newest": {},
        "newest_commit": {},
        "newer": None,  # is there something newer than what was tested here? None: nothing was tested, or it is not known
        "commits_since_tested": None,
        "health": [],
        "notes": [],
        "more_notes": 0,
        "links": {},
        "news": False,
        "problem": reason,
    }


def look(gh: GitHub, entry: dict, result: dict) -> dict:
    """The facts, from the result of check() and the list of releases."""
    facts = not_checked(entry, result["problem"])
    now = result["now"]
    if now:
        facts["newest_commit"] = {"commit": now.get("commit"), "date": now.get("commit_date")}
    facts["health"] = (["archived: no more changes will come"] if now.get("archived") else []) + result["health"]
    if now:
        try:
            compare_versions(gh, entry, now, facts)
        except Unreadable as exc:
            facts["problem"] = facts["problem"] or str(exc)
    facts["news"] = facts["newer"] is not False or bool(facts["health"])
    return facts


def compare_versions(gh: GitHub, entry: dict, now: dict, facts: dict) -> None:
    repo = f"https://github.com/{now['full_name']}"
    package = package_of(entry)
    wanted = 100 if facts["tested"].get("version") else 5
    releases = [r for r in gh.rows(f"/repos/{now['full_name']}/releases?per_page={wanted}") if r.get("tag_name") and not r.get("draft")]
    full = [r for r in releases if not r.get("prerelease")]
    if releases:
        facts["links"]["all releases"] = f"{repo}/releases"

    if now.get("release"):
        site = PACKAGE_SITES[package[0]] if package else "GitHub"
        facts["newest"] = {"version": now["release"], "date": now.get("release_date"), "from": site}
        if package:
            facts["links"]["package"] = package_page(*package, now["release"])
    elif releases:
        first = releases[0]
        facts["newest"] = {"version": first["tag_name"], "date": str(first.get("published_at") or "")[:10], "from": "GitHub, a pre-release"}
        full = releases

    tested, newest = facts["tested"].get("version"), facts["newest"].get("version")
    if tested and newest:
        facts["newer"] = is_newer(newest, tested)
        if facts["newer"]:
            notes = notes_between(full, tested, newest)
            facts["notes"], facts["more_notes"] = notes[:MOST_NOTES], len(notes[MOST_NOTES:])
            if not notes:
                facts["links"]["all changes"] = changes_link(gh, now, repo, tested, newest)
    elif facts["tested"].get("commit"):
        commit = facts["tested"]["commit"]
        facts["commits_since_tested"] = now.get("since_pin")
        facts["newer"] = bool(now.get("since_pin"))
        if facts["newer"]:
            facts["links"]["all changes"] = f"{repo}/compare/{commit}...{now['commit']}"
    if not facts["links"]:
        facts["links"]["commits"] = f"{repo}/commits"


def is_newer(newest, tested) -> bool:
    new, old = version_key(newest), version_key(tested)
    return new > old if new and old else plain_version(newest) != plain_version(tested)


def notes_between(releases: list[dict], tested, newest) -> list[dict]:
    """The releases after the tested version, up to the newest one, the newest first."""
    low, high = version_key(tested), version_key(newest)
    if not low or not high:
        return []
    between = [(key, r) for r in releases if (key := version_key(r["tag_name"])) and low < key <= high]
    between.sort(key=lambda pair: pair[0], reverse=True)
    return [{"version": r["tag_name"], "date": str(r.get("published_at") or "")[:10], "url": r.get("html_url")} for _, r in between]


def changes_link(gh: GitHub, now: dict, repo: str, tested, newest) -> str:
    """GitHub's page with every change between two versions, or the list of commits when the versions have no tags."""
    tags = {plain_version(row.get("name")): row.get("name") for row in gh.rows(f"/repos/{now['full_name']}/tags?per_page=100")}
    old, new = tags.get(plain_version(tested)), tags.get(plain_version(newest))
    return f"{repo}/compare/{old}...{new}" if old and new else f"{repo}/commits"


# --- For a reader ----------------------------------------------------------------------------


def text(facts: dict) -> str:
    lines = [f"{facts['id']}  {facts['url']}"]
    lines.append(f"  tested here:  {tested_words(facts)}")
    if facts["newest"]:
        found = facts["newest"]
        lines.append(f"  newest:       {found['version']} ({', '.join(filter(None, [found['from'], found['date']]))})")
    elif facts["newest_commit"] and not facts["problem"]:
        lines.append("  newest:       it has no releases")
    if facts["newest_commit"].get("commit"):
        lines.append(f"  last commit:  {facts['newest_commit']['commit']} ({facts['newest_commit']['date']})")
    if facts["commits_since_tested"]:
        lines.append(f"  since then:   {facts['commits_since_tested']}")
    if facts["status_note"]:
        lines.append(f"  {facts['status']} in this wiki: {facts['status_note']}")
    lines += [f"  NOTE: {warning}" for warning in facts["health"]]
    if facts["notes"]:
        lines.append("  release notes in between:")
        lines += [f"    {note['version']}  {note['date']}  {note['url']}" for note in facts["notes"]]
    if facts["more_notes"]:
        lines.append(f"    and {facts['more_notes']} older ones")
    lines += [f"  {name}: {url}" for name, url in facts["links"].items()]
    return "\n".join([*lines, verdict(facts)])


def tested_words(facts: dict) -> str:
    tested = facts["tested"]
    commit = f"commit {tested['commit']}" if tested.get("commit") else ""
    if tested.get("version"):
        return tested["version"] + (f" ({commit})" if commit else "")
    return commit or "no version was tested here"


def verdict(facts: dict) -> str:
    if facts["problem"]:
        page = f" Look by hand: {facts['url']}/releases" if "github.com" in str(facts["url"]) and not facts["links"] else ""
        return f"NOT CHECKED: {facts['problem']}. Say that it was not checked.{page}"
    if not facts["newest_commit"]:
        return "It is gone from its place: find out where it went before you use it, and say so."
    if not facts["tested"]:
        return "No version was tested here: read its release notes or last commits, and say so."
    if facts["newer"] is None:
        return "It publishes no versions to compare with the one tested here: read its last commits, and say so."
    if facts["newer"]:
        stay = tested_words(facts)
        return f"Newer than what was tested here: read what changed, say it, and stay on {stay} until somebody has tried the new one."
    return "Nothing newer, but read the note above." if facts["health"] else "Nothing new: go on."
