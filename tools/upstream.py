"""What a source looks like today: its GitHub repository, its releases, and its package on PyPI or npm.

check_sources.py and its two parts, check_pages.py and before_use.py, read everything through this file. A problem becomes
one of two exceptions with a text for the reader: RateLimited, and Unreadable for all else.
"""

from __future__ import annotations

import datetime as dt
import http.client
import json
import re
import urllib.error
import urllib.parse
import urllib.request

from common import dig

API = "https://api.github.com"
USER_AGENT = "robotics-wiki-source-check"  # the same for everybody: it names no person and no computer
STALE_PUSH_DAYS = 180
COUNT_WINDOW = 30  # newest commits searched for our reference commit
TODAY = dt.date.today()
VERSION_NUMBERS = re.compile(r"\d+(?:\.\d+)*")
PACKAGE_SITES = {"pypi": "PyPI", "npm": "npm"}


class Unreadable(Exception):
    """A service did not answer, or answered with something that cannot be used."""


class RateLimited(Exception):
    """The GitHub API has no requests left this hour."""


def fetch(url: str, headers: dict, timeout: int) -> tuple[int, object, object]:
    """The status, the JSON and the headers of an answer; the JSON is None when the status is an error."""
    host = urllib.parse.urlsplit(url).netloc
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **headers})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, json.load(response), response.headers
    except urllib.error.HTTPError as exc:
        return exc.code, None, exc.headers
    except ValueError:  # its own text could hold a header, and so the token
        raise Unreadable(f"broken answer from {host}") from None
    except (OSError, http.client.HTTPException) as exc:
        reason = getattr(exc, "reason", None) or exc
        if isinstance(reason, TimeoutError):
            raise Unreadable(f"network error: {host} did not answer in {timeout} s") from None
        raise Unreadable(f"network error: {host}: {str(reason) or type(reason).__name__}") from None


class GitHub:
    def __init__(self, token: str | None, timeout: int = 30) -> None:
        self.token = (token or "").strip()
        self.timeout = timeout
        self.remaining: str | None = None
        self.reset: str | None = None

    def get(self, path: str) -> tuple[int, object]:
        headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        code, body, answer = fetch(API + path, headers, self.timeout)
        self.remaining = answer.get("X-RateLimit-Remaining")
        self.reset = answer.get("X-RateLimit-Reset")
        if code == 429 or code == 403 and (self.remaining == "0" or answer.get("Retry-After")):
            hint = "" if self.token else "; set GITHUB_TOKEN for more"
            raise RateLimited(f"GitHub's requests are used up, new ones {self.reset_time()}{hint}")
        if code == 401:
            raise Unreadable("GitHub refused the token in GITHUB_TOKEN")
        return code, body

    def rows(self, path: str) -> list[dict]:
        """A list from the API. An empty repository answers 409, and has none."""
        code, body = self.get(path)
        if code == 409:
            return []
        if code != 200 or not isinstance(body, list):
            raise Unreadable(f"GitHub answered {code}" if code != 200 else "broken answer from GitHub")
        return [row for row in body if isinstance(row, dict)]

    def check_limit(self) -> None:
        """Ask how many requests are left; this call does not count against the limit."""
        code, body = self.get("/rate_limit")
        core = dig(body, "resources", "core")
        if code == 200 and isinstance(core, dict):
            self.remaining, self.reset = str(core.get("remaining")), str(core.get("reset"))

    def requests_left(self) -> int | None:
        return int(self.remaining) if self.remaining and self.remaining.isdigit() else None

    def reset_time(self) -> str:
        """When the hourly limit resets, as local time."""
        if not (self.reset and self.reset.isdigit()):
            return "within the hour"
        return "at " + dt.datetime.fromtimestamp(int(self.reset)).strftime("%H:%M")


def plain_version(value) -> str:
    return str(value or "").strip().lstrip("vV")


def version_key(value) -> tuple[int, ...] | None:
    """The numbers of a version, to compare two: "v26.3.0" and "26.3" are equal. None for a name such as "assets"."""
    match = VERSION_NUMBERS.search(str(value or ""))
    if not match:
        return None
    numbers = [int(part) for part in match.group().split(".")]
    while len(numbers) > 1 and numbers[-1] == 0:
        numbers.pop()
    return tuple(numbers)


def same_commit(a, b) -> bool:
    a, b = str(a or ""), str(b or "")
    return bool(a and b) and (a.startswith(b) or b.startswith(a))


def read_upstream(gh: GitHub, full_name: str) -> dict | None:
    """A GitHub repo's state today with its newest commit, or None when it is gone."""
    code, meta = gh.get(f"/repos/{full_name}")
    if code == 404:
        return None
    if code != 200 or not isinstance(meta, dict) or not meta.get("full_name"):
        raise Unreadable(f"GitHub answered {code}" if code != 200 else "broken answer from GitHub")
    now = {
        "full_name": meta["full_name"],
        "stars": meta.get("stargazers_count"),
        "archived": bool(meta.get("archived")),
        "license": (meta.get("license") or {}).get("spdx_id"),
        "pushed": (meta.get("pushed_at") or "")[:10],
    }
    for newest in gh.rows(f"/repos/{now['full_name']}/commits?per_page=1")[:1]:
        now["head"] = str(newest.get("sha") or "")
        now["commit"] = now["head"][:7]
        now["commit_date"] = str(dig(newest, "commit", "committer", "date") or "")[:10]
    return now


def latest_release(gh: GitHub, full_name: str) -> tuple[str | None, str | None]:
    """The tag and the date of the newest full release; both None when there is none."""
    code, release = gh.get(f"/repos/{full_name}/releases/latest")
    if code == 404:
        return None, None
    if code != 200 or not isinstance(release, dict):
        raise Unreadable(f"GitHub answered {code}" if code != 200 else "broken answer from GitHub")
    return release.get("tag_name"), str(release.get("published_at") or "")[:10] or None


def package_of(entry: dict) -> tuple[str, str] | None:
    """The site and the name of an entry's package, such as ("pypi", "cad")."""
    return next(((site, name) for site, name in (entry.get("package") or {}).items() if site in PACKAGE_SITES and name), None)


def newest_package(site: str, name: str, timeout: int) -> tuple[str, str | None]:
    """The version that an install gets today, and its date where the site gives one."""
    quoted = urllib.parse.quote(name, safe="@")
    url = f"https://pypi.org/pypi/{quoted}/json" if site == "pypi" else f"https://registry.npmjs.org/-/package/{quoted}/dist-tags"
    code, body, _ = fetch(url, {"Accept": "application/json"}, timeout)
    if code != 200:
        raise Unreadable(f"{PACKAGE_SITES[site]} answered {code} for {name}")
    version = dig(body, "info", "version") if site == "pypi" else dig(body, "latest")
    if not version:
        raise Unreadable(f"broken answer from {PACKAGE_SITES[site]}")
    files = dig(body, "urls") if site == "pypi" else None
    uploaded = dig(files[0], "upload_time") if isinstance(files, list) and files else None
    return str(version), str(uploaded)[:10] if uploaded else None


def package_page(site: str, name: str, version: str) -> str:
    if site == "pypi":
        return f"https://pypi.org/project/{name}/{version}/"
    return f"https://www.npmjs.com/package/{name}/v/{version}"
