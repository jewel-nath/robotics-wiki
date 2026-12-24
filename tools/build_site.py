#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6", "markdown-it-py[linkify]>=3", "pillow>=11"]
# ///
"""Build the website from the wiki's own files, into site/, which git ignores.

  uv run tools/build_site.py            build it, and check every link inside it
  uv run tools/build_site.py --serve    build it, and show it at http://localhost:8765

Every page keeps its place: wiki/robots/so-101.md becomes wiki/robots/so-101.html, with the plain Markdown beside it for AI
agents. The pages are the README, as the front page and as about.html, wiki/, playbooks/, skills/ and mcp/; a link to any other file goes to GitHub. A section without a
page stays out. Each old address in tools/moved.yaml leads to the page's new one. The look is in tools/site/, and site_pictures.py
brings the pictures of pictures/.
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import html
import http.server
import json
import math
import posixpath
import re
import shutil
import string
import sys
import textwrap
import urllib.parse
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token

import site_pictures
from build_index import job_name, short_name
from common import ROOT, as_list, cost_words, dig, dollars, fixed_words, heading_slug, is_empty, load_frontmatter, load_yaml, makers, model_rows, page_slug, read_text, rel, strip_frontmatter, utf8_output, write_text

SITE = ROOT / "site"
LOOK = ROOT / "tools" / "site"
SITE_URL = "https://jewel-nath.github.io/robotics-wiki/"
REPO_URL = "https://github.com/jewel-nath/robotics-wiki"
PORT = 8765
WIDE = 1440  # pixels: the screen on which the robots of the front page stand in one row
FONT = "fonts/mona-sans.woff2"
ABOUT = "about.html"
FIRST_BUDGET = 1000  # in US dollars, where the slider of the front page stands at first
AGENTS = {"claude": "Claude Code", "codex": "Codex"}  # the first word of a line that installs the plugin: whose line it is

# The sections of the site: their folder, their name, and whether they stand in the bar at the top. The foot lists all of them.
SECTIONS = [
    ("wiki/robots", "Robots", True),
    ("wiki/components", "Components", True),
    ("wiki/build-with-ai", "Build with AI", True),
    ("wiki/software", "Software", True),
    ("wiki/robot-learning", "Robot Learning", True),
    ("wiki/guides", "Guides", True),
    ("skills", "Skills", True),
    ("wiki/applications", "Applications", True),
    ("wiki/concepts", "Concepts", False),
    ("playbooks", "Playbooks", False),
    ("mcp", "Connections", False),
    ("wiki", "All sections", False),
]
EVIDENCE = {
    "built": ("Built", "somebody built or ran it"),
    "researched": ("Researched", "read in its repository, documents or paper"),
    "vendor-claim": ("Maker's word", "only the maker says so"),
}
OPENNESS = {"full": "Fully open", "partial": "Partly open", "software-only": "Only the software", "closed-reference": "Closed"}
SYSTEMS = {"linux": "Linux", "windows": "Windows", "macos": "macOS"}
LONG_TITLE = 24  # letters; a longer name of a robot is set smaller
SHORT_FACT = 44  # letters that fit on two lines of the strip
MOVES = {
    "differential": "two driven wheels",
    "skid-steer": "four driven wheels, no steering",
    "omni": "omni wheels",
    "mecanum": "mecanum wheels",
    "swerve": "swerve modules",
    "ackermann": "steered wheels, like a car",
    "tracks": "tracks",
    "legs": "legs",
    "flying": "rotors",
}
LINK_NAMES = {"repo": "code", "docs": "documents", "cad": "CAD", "paper": "paper", "site": "site"}
ABOUT_FOUND = 200  # letters of a page's summary in the search; the window shows one line of them
COMMON_HEADING = 8  # a heading on more pages than this, such as "Traps", is no word to find a page by
PRICE_STEPS = 200  # of the slider over the list of robots; the last one is "any price"
# the words of `?category=` before the robots had types: old addresses of the list still work
OLD_CATEGORIES = {
    "arm": ["robot-arm"],
    "mobile-base": ["mobile-robot"],
    "mobile-manipulator": ["mobile-manipulator"],
    "humanoid": ["humanoid"],
    "legged": ["robot-dog", "other-walker"],
    "social": ["companion"],
    "gripper": ["hand-gripper"],
}

FENCED_OR_INLINE_CODE = re.compile(r"(^[ ]*(?P<f>```|~~~)[^\n]*\n.*?^[ ]*(?P=f)[^\n]*$|`[^`\n]*`)", re.S | re.M)
MARKDOWN_LINK = re.compile(r"(\]\(\s*)<?([^)\s>]+)>?")
CITATION = re.compile(r"( ?)\[(\d{1,2}(?:[,–-] ?\d{1,2})*)\]")  # with the space before it
TRAPS = re.compile(r"\btraps\b", re.I)  # "Traps", "Known traps", "If you take Cloudflare: traps"
DATE = r"\d{4}-\d\d-\d\d"
AMOUNT = r"(?:US\$|USD |[$€£~≈±≤≥<>])?\d[\d,]*(?:\.\d+)?"
UNIT = r"(?:N·m|kg·cm|kg|g|mm|cm|m|m/s|rad/s|rpm|RPM|V|A|mA|Ah|mAh|Wh|W|kW|Hz|kHz|MHz|GHz|MB|GB|TB|TOPS|ms|s|min|h|°|°C|%|dB|Mbit/s|kbit/s|DOF|USD)"
# a date, an amount with its unit, or a range: a cell of a table does not break inside it
UNBROKEN = re.compile(rf"\b{DATE}\b|{AMOUNT}(?:(?: ?[–x×/-] ?| to ){AMOUNT})+(?: {UNIT}(?![\w/]))?|{AMOUNT} {UNIT}(?![\w/])")
MONEY_HEAD = re.compile(r"\b(?:price|cost|usd)\b", re.I)
DOLLARS = re.compile(rf"(?:about |~|≈)?(?P<sign>US\$|USD |\$)?(?P<amount>\d[\d,]*(?:\.\d+)?)(?: USD)?(?:,? {DATE})?")
SOURCE_ENTRY = re.compile(r"^(\d+)\. (.*)$", re.M)
SECTION_ROW = re.compile(r"^\| \[[^\]]+\]\((\S+)/README\.md\) \| (.+?) \| (.+?) \|$", re.M)  # in the README's table of sections
GROUP_ROW = re.compile(r"^\| `([a-z0-9-]+)([/-])` \| (.+?) \|", re.M)  # a folder or a prefix of names, in the README of a section


@dataclass
class Page:
    path: str  # in the repository, for example wiki/robots/so-101.md
    data: dict
    body: str
    headings: list[tuple[int, str, str]] = field(default_factory=list)  # level, id, text
    place: str = ""  # where the HTML goes, when its file does not say it

    @property
    def folder(self) -> str:
        return posixpath.dirname(self.path)

    @property
    def is_list(self) -> bool:
        """A README without a header is a list; with one it is a page, such as wiki/build-with-ai/pcb-design/README.md."""
        return posixpath.basename(self.path) == "README.md" and not self.data

    @property
    def address(self) -> str:
        """Where the HTML goes: a README or a SKILL.md is the front page of its folder."""
        name = posixpath.basename(self.path)
        return self.place or posixpath.join(self.folder, "index.html" if name in ("README.md", "SKILL.md") else name[:-3] + ".html")

    @property
    def section(self) -> tuple[str, str]:
        return next(((folder, name) for folder, name, _ in SECTIONS if (self.path + "/").startswith(folder + "/")), ("", ""))

    @property
    def title(self) -> str:
        heading = re.search(r"^# (.+)$", self.body, re.M)
        return str(self.data.get("name") or (plain(heading.group(1)) if heading else posixpath.basename(self.path)[:-3]))

    @property
    def summary(self) -> str:
        text = self.data.get("summary") or self.data.get("description")
        if not text:
            text = next((p for p in re.split(r"\n\s*\n", self.body) if p.strip() and p.lstrip()[0] not in "#|>`<-*["), "")
        return " ".join(plain(str(text)).split())

    @property
    def checked(self) -> str:
        return str(self.data.get("last_verified") or dig(self.data, "metadata", "last_verified") or "")


def plain(text: str) -> str:
    """Markdown without its marks."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[`*]", "", text).strip()


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def load_pages() -> dict[str, Page]:
    files = [ROOT / "README.md"]
    for folder in ("wiki", "playbooks", "skills", "mcp"):
        files += sorted((ROOT / folder).rglob("*.md"), key=rel)  # by the written path, so that Windows and Linux agree
    pages = {}
    for file in files:
        data, _ = load_frontmatter(file)
        body = re.sub(r"<!--.*?-->\n?", "", strip_frontmatter(read_text(file)), flags=re.S)
        pages[rel(file)] = Page(rel(file), data or {}, body)
    pages = {path: page for path, page in pages.items() if not (page.is_list and is_alone(page, pages))}
    readme = pages["README.md"]
    robots = len(robot_pages(pages))
    readme.data = {
        "name": "Robotics Wiki",
        "summary": f"The open wiki for building robots with AI: {robots} robots, what each one costs, how it works and what to copy from it, with a source behind every number.",
    }
    return {"README.md": readme, ABOUT: about_page(readme)} | pages


def about_page(readme: Page) -> Page:
    """The whole README as a page of its own, without its name and its badges, because the front page shows only parts of it."""
    text = re.sub(r"^(?:# |\[!\[).*\n+", "", readme.body, flags=re.M)
    summary = "What the wiki holds, how to install it for your AI agent, how to use it, and how to give something back."
    return Page(readme.path, {"name": "About and use", "summary": summary}, f"# About and use\n\n{text}", place=ABOUT)


def is_alone(page: Page, pages: dict[str, Page]) -> bool:
    """A list with no page under its folder: its section stays out of the site until the first one is written."""
    return not any(path != page.path and path.startswith(posixpath.join(page.folder, "")) for path in pages)


# ---- links ----


def resolve(page: Page, target: str, pages: dict[str, Page]) -> tuple[str, str, str] | None:
    """(kind, file, anchor) of a relative link: a page of this site, or a file that only GitHub has. None for a full address."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
        return None
    file, _, anchor = target.partition("#")
    file = posixpath.normpath(posixpath.join(page.folder, file))
    if (ROOT / file).is_dir() and f"{file}/README.md" in pages:
        file = f"{file}/README.md"
    return ("page" if file in pages else "github", file, f"#{anchor}" if anchor else "")


def on_github(file: str, anchor: str = "") -> str:
    return f"{REPO_URL}/{'tree' if (ROOT / file).is_dir() else 'blob'}/main/{file}{anchor}"


def html_link(page: Page, target: str, pages: dict[str, Page]) -> str:
    found = resolve(page, target, pages)
    if not found:
        return target
    kind, file, anchor = found
    if file == "README.md" and anchor:  # its headings stand on the page About and use
        file = ABOUT
    return relative(page.address, pages[file].address) + anchor if kind == "page" else on_github(file, anchor)


def relative(source: str, target: str) -> str:
    return posixpath.relpath(target, posixpath.dirname(source) or ".")


def markdown_copy(page: Page, pages: dict[str, Page]) -> str:
    """The page as it is in git, except that links to files outside the site lead to GitHub."""

    def fix(match: re.Match) -> str:
        found = resolve(page, match.group(2), pages)
        return match.group(1) + (on_github(found[1], found[2]) if found and found[0] == "github" else match.group(2))

    parts = FENCED_OR_INLINE_CODE.split(read_text(ROOT / page.path))
    # split() returns text, code, the fence's own mark, text, ...
    return "".join(part if index % 3 == 1 else MARKDOWN_LINK.sub(fix, part) for index, part in enumerate(parts) if index % 3 != 2)


# ---- Markdown to HTML ----


def markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False, "linkify": True}).enable(["table", "strikethrough", "linkify"])
    md.linkify.set({"fuzzy_link": False, "fuzzy_email": False})
    md.add_render_rule("table_open", lambda self, tokens, i, options, env: '<div class="table"><table>\n')
    md.add_render_rule("table_close", lambda self, tokens, i, options, env: "</table></div>\n")
    return md


def render(md: MarkdownIt, page: Page, pages: dict[str, Page]) -> str:
    tokens = mark_traps(md.parse(page.body))
    shares = {} if page.is_list else price_shares(tokens)
    widen_columns(tokens)
    in_cell = False
    sources = dict(SOURCE_ENTRY.findall(page.body.partition("\n## Sources\n")[2]))
    seen: dict[str, int] = {}
    in_sources, number = False, 0
    for index, token in enumerate(tokens):
        if token.type in ("td_open", "td_close"):
            in_cell = token.type == "td_open"
        elif token.type == "heading_open":
            text = "".join(child.content for child in tokens[index + 1].children if child.type in ("text", "code_inline"))
            slug = heading_slug(text)
            seen[slug] = seen.get(slug, -1) + 1
            slug = f"{slug}-{seen[slug]}" if seen[slug] else slug
            token.attrSet("id", slug)
            page.headings.append((int(token.tag[1]), slug, CITATION.sub("", text)))
            in_sources = text == "Sources"
        elif token.type == "list_item_open" and in_sources and token.level == 1:
            number += 1
            token.attrSet("id", f"source-{number}")
        elif token.type == "inline" and token.content in EVIDENCE:  # a cell of a list
            token.children = [raw_token(f'<span class="whole"><span class="sure {token.content}"></span>{token.content}</span>')]
        elif token.type == "inline":
            children = [new for child in inline_links(token.children, page, pages) for new in cite(child, sources, in_sources)]
            if in_cell:
                children = [new for child in children for new in unbroken(child)]
            if index in shares:
                children = [raw_token(f'<span class="usd" style="--share:{shares[index]:.3g}%">'), *children, raw_token("</span>")]
            token.children = children
    return md.renderer.render(tokens, md.options, {})


def inline_links(children: list[Token], page: Page, pages: dict[str, Page]) -> list[Token]:
    """Point the links at the site's own addresses, mark the text inside a link so that nothing in it is cited, and join a citation to its word."""
    depth = 0
    for child in children:
        if child.type == "link_open":
            child.attrSet("href", html_link(page, str(child.attrGet("href")), pages))
            depth += 1
        elif child.type == "link_close":
            depth -= 1
        child.meta["in_link"] = depth > 0
    for child, after in zip(children, children[1:]):
        if child.type == "softbreak" and after.type == "text" and CITATION.match(after.content):  # a chip must not start a line
            child.type, child.tag, child.content = "text", "", ""
            after.content = " " + after.content
    return children


def cite(child: Token, sources: dict[str, str], in_sources: bool) -> list[Token]:
    """Make each number of a [3], [2, 5] or [3-6] in the text a chip that leads to its source. The brackets stay in the text, unseen, for
    whoever copies or prints it. Brackets with a number that is no source, such as the interval [0, 1], are no citation."""
    if child.type != "text" or in_sources or child.meta.get("in_link"):
        return [child]
    made, position = [], 0
    for match in CITATION.finditer(child.content):
        numbers = cited(match.group(2))
        if not all(str(number) in sources for number in numbers):
            continue
        made.append(text_token(child.content[position : match.start()] + ("\u00a0" if match.group(1) else "")))
        made += [raw_token(f'<a class="cite" href="#source-{number}" aria-label="Source {number}"><i>[</i>{number}<i>]</i></a>') for number in numbers]
        position = match.end()
    return [*made, text_token(child.content[position:])] if made else [child]


def cited(text: str) -> list[int]:
    """The sources that "2, 5" or "3-6" names."""
    numbers = []
    for part in re.split(r", ?", text):
        first, *last = map(int, re.split(r"[–-] ?", part))
        numbers += range(first, last[-1] + 1) if last else [first]
    return numbers


def mark_traps(tokens: list[Token]) -> list[Token]:
    """Put a frame round each section of traps, from its heading to the next one of its level."""
    made, level = [], 0
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and token.level == 0:
            here = int(token.tag[1])
            if level and here <= level:
                made.append(block_token("</section>\n"))
                level = 0
            if not level and here > 1 and TRAPS.search(tokens[index + 1].content):
                made.append(block_token('<section class="traps">\n'))
                level = here
        made.append(token)
    return [*made, block_token("</section>\n")] if level else made


# ---- tables ----


def table_columns(tokens: list[Token]) -> list[list[tuple[Token, int]]]:
    """Every column of every table: its cells from the head down, each as the token that opens it and the place of its content."""
    found, columns, cell = [], [], 0
    for index, token in enumerate(tokens):
        if token.type == "table_open":
            columns = []
        elif token.type == "tr_open":
            cell = 0
        elif token.type in ("th_open", "td_open"):
            if cell == len(columns):
                columns.append([])
            columns[cell].append((token, index + 1))
            cell += 1
        elif token.type == "table_close":
            found += columns
    return found


def cell_words(token: Token) -> str:
    return plain(CITATION.sub("", token.content))


def widen_columns(tokens: list[Token]) -> None:
    """Give a column of long texts room for a few words a line, so that a wide table scrolls and does not become a row of thin towers."""
    for (head, _), *cells in table_columns(tokens):
        longest = max((len(cell_words(tokens[place])) for _, place in cells), default=0)
        if longest > 20:
            head.attrSet("style", f"--room:{min(longest / 4, 13):.3g}em")


def price_shares(tokens: list[Token]) -> dict[int, float]:
    """For the columns of prices in US dollars: the place of each price, and how much of the column's largest it is, in per cent.
    A column that mostly holds words or ranges has none."""
    shares = {}
    for (_, head), *cells in table_columns(tokens):
        name = tokens[head].content
        if not MONEY_HEAD.search(name):
            continue
        prices = {}
        for _, place in cells:
            match = DOLLARS.fullmatch(cell_words(tokens[place]))
            if match and (match["sign"] or "USD" in name):
                prices[place] = float(match["amount"].replace(",", ""))
        filled = sum(cell_words(tokens[place]) not in ("", "—") for _, place in cells)
        if len(prices) > 1 and len(prices) * 2 >= filled and max(prices.values()) > 0:
            shares |= {place: 100 * price / max(prices.values()) for place, price in prices.items()}
    return shares


def unbroken(child: Token) -> list[Token]:
    if child.type != "text":
        return [child]
    made, position = [], 0
    for match in UNBROKEN.finditer(child.content):
        made += [text_token(child.content[position : match.start()]), raw_token(f'<span class="whole">{esc(match.group())}</span>')]
        position = match.end()
    return [*made, text_token(child.content[position:])]


def text_token(text: str) -> Token:
    return Token("text", "", 0, content=text)


def raw_token(text: str) -> Token:
    return Token("html_inline", "", 0, content=text)


def block_token(text: str) -> Token:
    return Token("html_block", "", 0, content=text)


# ---- the facts beside a page ----


def moves_words(data: dict) -> str:
    return ", ".join(MOVES[drive] for drive in data.get("drive") or [])


def licence_parts(licence) -> dict[str, str]:
    return {what: str(value) for what, value in licence.items() if not is_empty(value)} if isinstance(licence, dict) else {"": str(licence or "")}


def licence_fact(licence) -> str:
    """The licence in a few letters. A long one opens to its full text."""
    parts = licence_parts(licence)
    values = list(dict.fromkeys(parts.values()))
    full = values[0] if len(values) == 1 else ", ".join(f"{what} {value}" for what, value in parts.items())
    if len(full) <= SHORT_FACT:
        return esc(full)
    names = list(dict.fromkeys(re.match(r"\(*([\w.-]+)", part)[1] for value in values for part in re.split(r" AND | OR ", value)))
    more = f" and {len(names) - 1} more" if len(names) > 1 else ", with conditions"
    return opening(names[0] + more, full)


def opening(short: str, full: str) -> str:
    return f"<details><summary>{esc(short)}</summary>{esc(full)}</details>"


def measure(value, unit: str) -> str:
    return "" if is_empty(value) else f"{value} {unit}"


def small(text) -> str:
    return f"<small>{esc(text)}</small>" if text else ""


def robot_facts(data: dict) -> list[tuple[str, str]]:
    specs = data.get("specs") or {}
    cost, kind = re.fullmatch(r"(\S*) ?(.*)", cost_words(data.get("cost"))).groups()
    as_of = dig(data, "cost", "as_of")
    return [
        ("Cost", f"<b>{esc(cost)}</b> {esc(kind)}{small(as_of and f'read {as_of}')}" if cost else ""),
        ("Joints", esc(specs.get("dof") or "")),
        ("Reach", esc(measure(specs.get("reach_mm"), "mm"))),
        ("Lifts", esc(measure(specs.get("payload_kg"), "kg"))),
        ("Weighs", esc(measure(specs.get("mass_kg"), "kg"))),
        ("Moves by", esc(moves_words(data))),
        ("To build", esc(dig(fixed_words("build_difficulty"), dig(data, "build", "difficulty"), "name") or "")),
        ("Open", OPENNESS.get(data.get("openness"), "")),
    ]


def part_facts(page: Page) -> list[tuple[str, str]]:
    """What the rows of its models say together."""
    rows = [row for folder, row in model_rows() if rel(folder) == page.folder and f"{row.get('page')}.md" == posixpath.basename(page.path)]
    prices = [row["price"] for row in rows if isinstance(dig(row, "price", "usd"), (int, float))]
    cost = ""
    if prices:
        lowest, highest = min(price["usd"] for price in prices), max(price["usd"] for price in prices)
        cost = f"<b>{dollars(lowest)}</b>" + (f" to {dollars(highest)}" if highest > lowest else "") + small(f"read {min(str(price['as_of']) for price in prices)}")
    kinds = [fixed_words("component_kinds")[kind]["name"] for kind in as_list(page.data.get("kind"))]
    return [
        ("Price", cost),
        ("Kind", esc(", ".join(kinds))),
        ("Models", str(len(rows) or "")),
        ("Maker", esc(", ".join(dict.fromkeys(dig(makers(), row.get("maker"), "name") or "" for row in rows)))),
    ]


def tool_facts(data: dict) -> list[tuple[str, str]]:
    version, as_of = dig(data, "version", "latest"), dig(data, "version", "as_of")
    return [
        ("Kind", esc(str(data.get("kind") or "").capitalize())),
        ("Newest version", esc(version) + small(as_of and f"on {as_of}") if version else ""),
        ("Runs on", esc(", ".join(SYSTEMS[system] for system in SYSTEMS if system in (data.get("platforms") or [])))),
    ]


def address_of(data: dict, *keys: str) -> str:
    """The first of these links that a page has."""
    return next((str(link) for key in keys if str(link := dig(data, "links", key) or "").startswith("http")), "")


def links_of(data: dict, names: dict[str, str]) -> list[str]:
    # without noreferrer: a maker may see that a visitor comes from here
    return [f'<a href="{esc(link)}" rel="noopener">{name}</a>' for key, name in names.items() if (link := address_of(data, key))]


def facts(page: Page) -> str:
    """The header of a page as one strip that a person can read. What is empty stays out."""
    data, rows = page.data, []
    kind = data.get("type")
    if kind == "part":
        rows += part_facts(page)
    elif kind == "tool":
        rows += tool_facts(data)
    elif kind == "guide":
        rows.append(("Compares", counted(len(data["options"]), "option") if data.get("options") else ""))
    elif kind == "ai-design":
        rows.append(("Compares", counted(data["ways"], "way")))
    elif kind == "application":
        rows += [(name, str(dig(data, "counts", key) or "")) for name, key in (("Products", "products"), ("Open projects", "projects"), ("Ideas", "ideas"))]
    if kind == "robot":  # its licence and links stand in the head of its page
        rows += robot_facts(data)
    else:
        rows += [("Licence", licence_fact(data.get("license"))), ("Links", ", ".join(links_of(data, LINK_NAMES)))]
    weights = str(data.get("weights_license") or "")
    rows.append(("Weights", opening(textwrap.shorten(weights, SHORT_FACT, placeholder=" …"), weights) if len(weights) > SHORT_FACT else esc(weights)))
    evidence = data.get("evidence") or dig(data, "metadata", "evidence")
    if evidence in EVIDENCE:
        name, meaning = EVIDENCE[evidence]
        rows.append(("How sure", f'<span class="sure {evidence}"></span>{esc(name)}{small(meaning)}'))
    rows.append(("Checked", esc(page.checked)))
    listed = "".join(f"<div><dt>{label}</dt><dd>{value}</dd></div>" for label, value in rows if value)
    return f'<dl class="facts">{listed}</dl>' if listed else ""


def contents(page: Page) -> str:
    """The headings of a page. style.css shows the list beside the text where there is room, and closed above it where not."""
    entries = [(slug, text) for level, slug, text in page.headings if level == 2]
    if len(entries) < 3:
        return ""
    items = "".join(f'<li><a href="#{esc(slug)}">{esc(text)}</a></li>' for slug, text in entries)
    return f'<nav class="contents" aria-label="On this page"><details><summary>On this page</summary><ul>{items}</ul></details></nav>'


# ---- the pages ----


def template(name: str) -> string.Template:
    return string.Template(read_text(LOOK / name))


def section_links(page: Page, pages: dict[str, Page], only_bar: bool) -> list[str]:
    links = []
    for folder, name, in_bar in SECTIONS:
        if (in_bar or not only_bar) and f"{folder}/README.md" in pages:
            here = ' aria-current="true"' if page.section[0] == folder else ""
            links.append(f'<a href="{relative(page.address, folder + "/index.html")}"{here}>{name}</a>')
    return links


@dataclass
class Group:
    """Some pages of a section that belong together: those in one folder, or those whose names start alike."""

    anchor: str  # its place in the section's list
    start: str  # how the links to its pages start in that list
    name: str
    size: int


def groups(section: str, pages: dict[str, Page]) -> list[Group]:
    """The groups of a section, in the order of the table in its README. One without a page stays out."""
    found = []
    for word, end, about in GROUP_ROW.findall(pages[f"{section}/README.md"].body):
        size = sum(path.startswith(f"{section}/{word}{end}") and (section != "skills" or path.endswith("/SKILL.md")) for path in pages)
        folder = dig(fixed_words("tags"), word, "name") or word.replace("-", " ").capitalize()
        if size:
            found.append(Group(word, word + end, folder if end == "/" else plain(about), size))
    return found


def with_groups(body: str, found: list[Group]) -> str:
    """The list of a section with a heading row for each group, which the panel under the bar leads to."""

    def regroup(table: re.Match) -> str:
        rows = re.findall(r"<tr>.*?</tr>\n", table.group(2), re.S)
        parts = {group.anchor: [row for row in rows if re.match(rf'<tr>\s*<td><a href="{group.start}', row)] for group in found}
        if sum(map(len, parts.values())) != len(rows):  # another table of the page
            return table.group()
        columns = table.group(1).count("<th")
        return table.group(1) + "".join(
            f'<tbody id="{group.anchor}">\n<tr class="group"><th colspan="{columns}" scope="rowgroup">{esc(group.name)}</th></tr>\n{"".join(parts[group.anchor])}</tbody>\n'
            for group in found
        )

    return re.sub(r"(<tr>(?:(?!</thead>).)*</thead>\n)<tbody>\n(.*?)</tbody>\n", regroup, body, flags=re.S) if found else body


def counted(size: int, thing: str) -> str:
    return f"{size} {thing}{'' if size == 1 else 's'}"


def inside(section: str, pages: dict[str, Page]) -> list[tuple[str, str, str, str]]:
    """What the panel under the bar shows of a section: (address, name, number, picture)."""
    address = f"{section}/index.html"
    own = [page for path, page in pages.items() if path.startswith(f"{section}/") and path != f"{section}/README.md"]
    if section == "wiki/robots":
        sizes = {word: sum(word in (page.data.get("types") or []) for page in own) for word in fixed_words("robot_types")}
        return [(f"{address}?type={word}", about["name"], str(sizes[word]), tile("robot_types", word)) for word, about in fixed_words("robot_types").items() if sizes[word]]
    if section == "wiki/components":
        sizes = {word: sum(folder.name == word for folder, _ in model_rows()) for word in fixed_words("component_folders")}
        return [
            (f"{address}#{heading_slug(about['name'])}", about["name"], counted(sizes[word], "model"), tile("component_folders", word))
            for word, about in fixed_words("component_folders").items()
            if sizes[word]
        ]
    if section == "wiki/build-with-ai":
        return [(page.address, job_name(ROOT / page.path), counted(page.data["ways"], "way"), "") for page in own]
    if section == "wiki/applications":
        return [(page.address, page.title, counted(dig(page.data, "counts", "ideas"), "idea"), "") for page in own]
    found = groups(section, pages)
    if found:
        return [(f"{address}#{group.anchor}", group.name, counted(group.size, "skill" if section == "skills" else "page"), "") for group in found]
    return [(page.address, page.title, "", "") for page in own]


def tile(words: str, word: str) -> str:
    return site_pictures.show(site_pictures.stands_for(words, word), word, root="", copy="small")


def panel(pages: dict[str, Page]) -> str:
    """What is inside each section of the bar. One file for all pages, which site.js fetches when somebody reaches for the bar."""
    about = {folder: (holds, find) for folder, holds, find in SECTION_ROW.findall(pages["README.md"].body)}
    parts = []
    for folder, name, in_bar in SECTIONS:
        if not in_bar or f"{folder}/README.md" not in pages:
            continue
        holds, find = about[folder]
        tiles = folder in ("wiki/robots", "wiki/components")
        links = "".join(
            f'<li><a href="{esc(address)}">{picture}<b>{esc(title)}</b>{f" <span>{esc(number)}</span>" if number else ""}</a></li>\n'
            for address, title, number, picture in inside(folder, pages)
        )
        parts.append(
            f'<details name="inside" data-section="{folder}/index.html"><summary>{name} <span>{esc(holds)}</span></summary>\n'
            f'<div class="{"tiles" if tiles else "part"}"><div class="about"><h2>{name}</h2><p>{esc(find[0].upper() + find[1:])}.</p><p>{esc(holds)}</p></div>\n'
            f'<a class="go" href="{folder}/index.html">Go to {name}</a>\n<ul>{links}</ul></div></details>\n'
        )
    return "".join(parts)


def picture_of(page: Page) -> str:
    """The name of the page's picture in pictures/credits.yaml, or "" when it has none. A component's page takes that of its first model."""
    slug, kind = page_slug(ROOT / page.path), page.data.get("type")
    names = {"robot": [f"robots/{slug}"], "tool": [f"programs/{slug}"], "ai-design": [f"sections/{slug}"]}.get(kind, [])
    if kind == "part":
        rows = sorted(model_rows(), key=lambda item: rel(item[0]) != page.folder)  # its own folder first
        names = [f"{folder.parent.name}/{row['id']}" for folder, row in rows if row.get("page") == slug]
    return next((name for name in names if site_pictures.find(name)), "")


def link_image(page: Page, versions: dict[str, str]) -> dict[str, str]:
    """What a chat shows beside a link to the page."""
    picture = site_pictures.find(picture_of(page))
    name, version = (picture.key, picture.version) if picture else (site_pictures.GENERAL, versions[site_pictures.GENERAL])
    return {"image": f"{SITE_URL}pictures/links/{name}.jpg?{version}", "shows": esc(page.title if picture else "Open robots of the wiki side by side, at one scale")}


def structured_data(page: Page, image: str) -> str:
    licence = {"license": "https://www.apache.org/licenses/LICENSE-2.0"}
    site = {"@type": "WebSite", "name": "Robotics Wiki", "url": SITE_URL}
    if page.address == "index.html":
        return embedded({"@context": "https://schema.org", **site, "description": page.summary, "image": image, "inLanguage": "en", **licence, "sameAs": REPO_URL})
    data = {"@context": "https://schema.org", "@type": "TechArticle", "headline": page.title, "description": page.summary, "url": SITE_URL + page.address, "image": image}
    if page.data.get("type") == "robot":
        about = {"@type": "ProductModel", "name": page.title, "manufacturer": page.data.get("maker")}
        data["about"] = {key: value for key, value in about.items() if value}
    if page.checked:
        data["dateModified"] = page.checked
    return embedded(data | licence | {"isPartOf": site})


def whole_page(page: Page, main: str, pages: dict[str, Page], versions: dict[str, str], title: str, own_style: str = "") -> str:
    """The frame round a page. `own_style` is a style sheet of tools/site/ that only this page needs."""
    root = relative(page.address, "index.html").removesuffix("index.html")
    copy = esc(posixpath.basename(page.path))
    chat = link_image(page, versions)
    in_wiki = page.path in pages  # all but the page for a wrong address, which has no file to correct or to read
    return template("page.html").substitute(
        title=esc(title),
        description=esc(textwrap.shorten(page.summary, 300, placeholder=" …")),
        address=SITE_URL + page.address.removesuffix("index.html"),
        kind="website" if page.address == "index.html" else "article",
        alternate=f'<link rel="alternate" type="text/markdown" href="{copy}" title="This page as Markdown">' if in_wiki else "",
        **chat,
        root=root,
        font=versions[FONT],
        style=versions["style.css"],
        own_style=f'<link rel="stylesheet" href="{root}{own_style}?{versions[own_style]}">' if own_style else "",
        script=versions["site.js"],
        panel=versions["panel.html"],
        search=version((versions["search.js"] + versions["search.json"]).encode()),
        data=structured_data(page, chat["image"]),
        navigation="".join(section_links(page, pages, only_bar=True)),
        sections="".join(section_links(page, pages, only_bar=False)),
        main=main,
        own=f'<a href="{REPO_URL}/edit/main/{page.path}">Correct this page</a><a href="{copy}">This page as Markdown</a>' if in_wiki else "",
        repo=REPO_URL,
    )


def crumbs(page: Page, pages: dict[str, Page]) -> str:
    """The way to the page: its section, and each folder between that has a list of its own."""
    section, name = page.section
    steps = [step for step in page.folder.removeprefix(section).split("/") if step]
    links = []
    for depth in range(len(steps) + 1):
        above = pages.get(posixpath.join(section, *steps[:depth], "README.md"))
        if above and above is not page:
            links.append(f'<a href="{relative(page.address, above.address)}">{esc(above.title if depth else name)}</a>')
    if page.data.get("type") == "robot":
        names = fixed_words("robot_types")
        links.append(", ".join(f'<a href="index.html?type={word}">{esc(names[word]["name"])}</a>' for word in page.data["types"]))
    return f'<nav class="crumb" aria-label="Path">{" / ".join(links)}</nav>' if links else ""


def article(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A page of text: its head with path, title and summary, then its facts, its contents and its text."""
    before, end, text = body.partition("</h1>")
    title = before + end
    lead = f'<p class="lead">{esc(page.summary)}</p>'
    if not (page.data.get("summary") or page.data.get("description")):  # the first paragraph is the summary: it moves up, with its links
        first = re.match(r"\s*<p>(.*?)</p>", text, re.S)
        lead = f'<p class="lead">{first.group(1)}</p>' if first else ""
        text = text[first.end() :] if first else text
    head = f'<header class="top">{crumbs(page, pages)}{title}{lead}</header>'
    beside = "" if page.is_list else contents(page)
    wide = "" if beside else " wide"
    return f'<article>{head}{"" if page.is_list else facts(page)}<div class="read{wide}">{beside}<div class="text">{text}</div></div></article>'


def embedded(value) -> str:
    """JSON that a script on the page reads."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def robot_pages(pages: dict[str, Page]) -> list[Page]:
    return [page for page in pages.values() if page.data.get("type") == "robot"]


def can_be_built(data: dict) -> bool:
    return not is_empty(dig(data, "build", "difficulty")) or dig(data, "cost", "type") in ("bom", "kit")


def in_short(text: str) -> str:
    """The first sentence, or its part before a semicolon that stands outside brackets. style.css cuts what is still too long for a card."""
    for match in re.finditer(r"; |(?<=[a-z0-9)])\. (?=[A-Z])", text):
        before = text[: match.start()]
        if before.count("(") == before.count(")"):
            return before
    return text.rstrip(".")


def maker_link(robot: Page) -> str:
    """The way to whoever makes the robot: their site, or else their repository."""
    links = robot.data.get("links") or {}
    address, words = next(((str(links[key]), words) for key, words in (("site", "Maker’s page"), ("repo", "Its repository")) if links.get(key)), ("", ""))
    # without noreferrer: a maker may see that a visitor comes from here
    return f'<a href="{esc(address)}" rel="noopener" aria-label="{words}: {esc(robot_name(robot))}">{words}</a>' if address else ""


def robot_name(robot: Page) -> str:
    return short_name(ROOT / robot.path, robot.data)


def robot_card(robot: Page, root: str, in_sight: bool = False, in_list: bool = True) -> str:
    """A robot in the list, or, without the box to compare, on the page of another robot."""
    cost = dict(robot.data.get("cost") or {})
    if not is_empty(cost.get("usd")):
        cost["usd"] = round(cost["usd"])  # the page of the robot has the cents
    price, kind = re.fullmatch(r"(\S*) ?(.*)", cost_words(cost)).groups()
    slug, name = page_slug(ROOT / robot.path), esc(robot_name(robot))
    picture = site_pictures.show(f"robots/{slug}", robot.data["types"][0], root, first=in_sight)
    maker = esc(in_short(str(robot.data.get("maker") or "")))
    pick = f'\n<label class="pick"><input type="checkbox" value="{slug}" aria-label="Compare {name}">Compare</label>' if in_list else ""
    return (
        f'<li class="card"{f' id="{slug}"' if in_list else ""}>{picture}<div class="say"><h3><a href="{slug}.html">{name}</a></h3>\n'
        f'<p class="price">{f"<b>{esc(price)}</b> {esc(kind)}" if price else "no public price"}</p>\n'
        f'<p class="about">{esc(in_short(robot.summary))}</p>\n'
        f'<p class="by"><span>{maker}</span> {maker_link(robot)}</p></div>{pick}</li>'
    )


def robot_entry(robot: Page) -> dict:
    """What robots.js filters, sorts and compares by."""
    data, known = robot.data, dict(robot_facts(robot.data))
    evidence = EVIDENCE.get(data.get("evidence"), ("", ""))[0]
    facts = {
        "Cost": known.pop("Cost") or "No public price",
        "Type": esc(", ".join(fixed_words("robot_types")[word]["name"] for word in data["types"])),
        "Arms": esc(dig(data, "specs", "arms") or "None"),
        **known,
        "How sure": esc(evidence),
        "Maker": f"{esc(data.get('maker') or '')}<br>{maker_link(robot)}",
    }
    return {
        "id": page_slug(ROOT / robot.path),
        "types": data["types"],
        "arms": str(dig(data, "specs", "arms") or 0),
        "drive": data.get("drive") or [],
        "usd": dig(data, "cost", "usd"),
        "hard": dig(data, "build", "difficulty"),
        "build": can_be_built(data),
        "open": data.get("openness") == "full",
        "year": data.get("year"),
        "facts": facts,
    }


def robots_page(page: Page, body: str, pages: dict[str, Page], version: str) -> str:
    """The list of robots: every card and the table are written into the page, and robots.js only hides, sorts and compares."""

    def price_then_name(robot: Page) -> tuple:
        usd = dig(robot.data, "cost", "usd")
        return is_empty(usd), usd or 0, robot_name(robot).lower()

    robots = sorted(robot_pages(pages), key=price_then_name)
    entries = [robot_entry(robot) for robot in robots]
    root = relative(page.address, "index.html").removesuffix("index.html")
    sizes = {word: sum(word in robot["types"] for robot in entries) for word in fixed_words("robot_types")}
    old_words = {new: old for old, words in OLD_CATEGORIES.items() for new in words}
    prices = [robot["usd"] for robot in entries if not is_empty(robot["usd"])]
    drives = {drive for robot in entries for drive in robot["drive"]}

    def type_button(word: str, name: str) -> str:
        picture = site_pictures.show(site_pictures.stands_for("robot_types", word), word, root, copy="small", first=True)
        return f'<button type="button" data-type="{word}" data-was="{old_words.get(word, "")}" aria-pressed="false">{picture}{esc(name)} <b>{sizes[word]}</b></button>'

    def options(names: dict) -> str:
        return "".join(f'<option value="{esc(value)}">{esc(name)}</option>' for value, name in names.items())

    title, _, text = body.partition("</h1>")
    intro, _, listed = text.partition('<h2 id="all-robots">All robots</h2>')
    intro = re.sub(r" The list goes\s[^.]*\.", "", intro)  # true for the Markdown; here the reader chooses the order
    table, end, rest = listed.partition("</table></div>")
    # the two lists that the filters replace stay for whoever has no script or wants all names at once, closed
    rest = re.sub(r'(<h2 id="by-[\w-]+">.*?</h2>)\s*(<div class="table">.*?</table></div>)', r"<details><summary>\1</summary>\2</details>", rest, flags=re.S)
    return template("robots.html").substitute(
        title=f"{title}</h1>",
        robots=len(robots),
        types="\n".join(type_button(word, about["name"]) for word, about in fixed_words("robot_types").items() if sizes[word]),
        steps=PRICE_STEPS,
        low=min(prices),
        high=max(prices),
        drives=options({drive: words for drive, words in MOVES.items() if drive in drives}),
        levels=options({level: about["name"].lower() for level, about in fixed_words("build_difficulty").items()}),
        cards="\n".join(robot_card(robot, root, in_sight=place < 8) for place, robot in enumerate(robots)),
        table=table + end,
        rest=f'<h2 id="how-to-read">How to read this list</h2>{intro}{rest}',
        data=embedded(entries),
        root=root,
        script=version,
    )


def neighbours(robot: Page, pages: dict[str, Page]) -> list[Page]:
    """Four robots to look at next: those of the same main type first, then those that share a type, then the rest. Among them the nearest
    price comes first, by ratio, so that $100 is as near to $50 as to $200. Without a price it is the most similar in openness and difficulty."""
    types, usd = robot.data["types"], dig(robot.data, "cost", "usd")
    levels = list(OPENNESS)

    def apart(one, other) -> float:
        return (one != other) * 9 if is_empty(one) or is_empty(other) else abs(one - other)

    def distance(other: Page) -> tuple:
        theirs = other.data["types"]
        kind = 0 if theirs[0] == types[0] else 1 if set(theirs) & set(types) else 2
        alike = (
            apart(levels.index(robot.data["openness"]), levels.index(other.data["openness"])),
            apart(dig(robot.data, "build", "difficulty"), dig(other.data, "build", "difficulty")),
        )
        price = dig(other.data, "cost", "usd")
        cost = 0 if is_empty(usd) else math.inf if is_empty(price) else abs(math.log(price / usd))
        return kind, cost, *alike, not picture_of(other), robot_name(other).lower()

    return sorted((other for other in robot_pages(pages) if other is not robot), key=distance)[:4]


def new_issue(robot: Page) -> str:
    """The address that opens an issue on GitHub with its title and the page filled in."""
    words = f"Page: {SITE_URL}{robot.address}\n\nWhat is wrong or missing, with a link where we can read it:\n\n\nA picture we may show, and whose it is:\n"
    return f"{REPO_URL}/issues/new?" + urllib.parse.urlencode({"title": f"{robot_name(robot)}: picture or correction", "body": words}, quote_via=urllib.parse.quote)


def licence_line(licence) -> str:
    parts = licence_parts(licence)
    if not any(parts.values()):
        return ""
    same = len(parts) == len(licence) and len(set(parts.values())) == 1
    return "Licence: " + esc(next(iter(parts.values())) if same else ", ".join(f"{'documents' if what == 'docs' else what} {value}" for what, value in parts.items()))


def robot_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A robot's page: its head with the picture and the ways to its maker, the facts, the text, and four robots to look at next."""
    data, slug = page.data, page_slug(ROOT / page.path)
    root = relative(page.address, "index.html").removesuffix("index.html")
    title, end, text = body.partition("</h1>")
    by = ", ".join(str(value) for value in (data.get("maker"), data.get("year")) if not is_empty(value))
    shop, maker = address_of(data, "shop"), address_of(data, "site", "repo")
    buttons = [(maker, "Visit the maker", "do"), (shop, "Where to buy", "do light")] if maker != shop else [(shop, "Buy from the maker", "do")]
    ways = "".join(f'<a class="{look}" href="{esc(address)}" rel="noopener">{words}</a>' for address, words, look in buttons if address)
    links = ", ".join(links_of(data, {key: name[0].upper() + name[1:] for key, name in LINK_NAMES.items() if key != "site"}))
    picture = f"robots/{slug}"
    credit = site_pictures.credit_line(picture, "type")
    if not site_pictures.find(picture):
        credit += f'. <a href="{esc(new_issue(page))}" rel="noopener">Send one</a>'
    beside = contents(page)
    return template("robot.html").substitute(
        long=" long" if len(page.headings[0][2]) > LONG_TITLE else "",
        crumbs=crumbs(page, pages),
        title=title + end,
        summary=esc(page.summary),
        maker=f'<div class="maker">{f"<p>By {esc(by)}</p>" if by else ""}{f"<p>{ways}</p>" if ways else ""}</div>' if by or ways else "",
        links="".join(f"<p>{line}</p>" for line in (links, licence_line(data.get("license"))) if line),
        picture=site_pictures.show(picture, data["types"][0], root, alt=page.title if site_pictures.find(picture) else "", first=True, main=True),
        credit=credit,
        facts=facts(page),
        wide="" if beside else " wide",
        contents=beside,
        text=text,
        cards="\n".join(robot_card(other, root, in_list=False) for other in neighbours(page, pages)),
        issue=esc(new_issue(page)),
    )


# ---- the front page ----


@dataclass
class Standing:
    """A robot of the line-up on the front page."""

    page: Page
    name: str
    usd: float
    picture: site_pictures.Picture
    measure: dict  # its entry in pictures/line-up/measures.json

    @property
    def room(self) -> tuple[float, int, int]:
        """How wide its place is: so many metres and so many pixels, but at least so many pixels, for its name."""
        return self.measure["width_m"], 14, 92


def line_up(pages: dict[str, Page]) -> list[Standing]:
    """The robots that tools/site/line-up.yaml names, the cheapest first. One without a price or a picture stays out."""
    row = []
    for slug, short in load_yaml(LOOK / "line-up.yaml")["robots"].items():
        page = pages.get(f"wiki/robots/{slug}.md")
        usd, picture, measure = dig(page.data, "cost", "usd") if page else None, site_pictures.find(f"line-up/{slug}"), site_pictures.measures().get(slug)
        if is_empty(usd) or not picture or not measure:
            print(f"line-up.yaml: {slug} stays out, because it has no {'page' if not page else 'price' if is_empty(usd) else 'picture in pictures/line-up/'}")
        else:
            row.append(Standing(page, short or robot_name(page), usd, picture, measure))
    row.sort(key=lambda robot: robot.usd)
    scale, side = 0.165 * WIDE, 0.022 * WIDE  # --s and --edge of home.css at this width
    wide = 2 * side + sum(max(least, metres * scale + extra) for metres, extra, least in (robot.room for robot in row))
    if wide > WIDE:
        print(f"line-up.yaml: the row is {wide:.0f} px wide on a screen of {WIDE} px: take a robot out")
    return row


def place_in_row(row: list[Standing], usd: float) -> str:
    """Where an amount stands in the row, as a length in CSS that holds at every width of the screen. home.js measures the same: the price
    grows by equal ratios from the middle of one robot to the middle of the next."""
    after = next((index for index, robot in enumerate(row) if robot.usd > usd), len(row))
    if after in (0, len(row)):
        return "0px" if after == 0 else "100%"
    low, high = row[after - 1].usd, row[after].usd
    at = after - 1 + math.log(usd / low) / math.log(high / low)  # 8.1 is a tenth of the way from the ninth robot to the tenth
    share = at / (len(row) - 1)  # of what is left between the robots
    terms = [f"var(--edge) + (100% - 2 * var(--edge)) * {share:.4f}"]
    for index, robot in enumerate(row):
        metres, extra, least = robot.room
        before = min(1, max(0, (at - index + 1) / 2)) if abs(at - index) < 1 else float(index < at)  # how much of its place lies before
        terms.append(f"{before - share:.4f} * max({least}px, {metres} * var(--s) + {extra}px)")
    return f"calc({' + '.join(terms)})"


def standing(robot: Standing) -> str:
    slug, measure, picture = page_slug(ROOT / robot.page.path), robot.measure, robot.picture
    scale = measure["pixels_per_metre"]
    size = {"w": picture.width / scale, "up": (picture.height - measure["y"]) / scale, "off": (measure["x"] - picture.width / 2) / scale}
    size |= {"wide": measure["width_m"], "tall": measure["height_m"]}
    return (
        f'<li class="bot{" in" if robot.usd <= FIRST_BUDGET else ""}" style="{";".join(f"--{name}:{value:.4g}" for name, value in size.items())}">'
        f'<a href="{robot.page.address}"><img src="pictures/medium/line-up/{slug}.webp?{picture.version}" width="{picture.width}" height="{picture.height}" alt="" draggable="false">'
        f'<span class="tag"><b>{esc(robot.name)}</b> <span>{dollars(round(robot.usd))}</span></span></a></li>'
    )


def kinds_of_robot(pages: dict[str, Page]) -> str:
    about = {words["name"]: words["about"] for words in fixed_words("robot_types").values()}
    return "\n".join(
        f'<li><a href="{address}">{picture}<b>{esc(name)}</b><span>{esc(sentence_case(about[name]))}</span><i>{number}</i></a></li>'
        for address, name, number, picture in inside("wiki/robots", pages)
    )


def section_tiles(pages: dict[str, Page]) -> str:
    """The sections other than the robots, with what the README says of them."""
    about = {folder: (holds, find) for folder, holds, find in SECTION_ROW.findall(pages["README.md"].body)}
    pictures = site_pictures.tiles()["sections"]
    return "\n".join(
        f'<li><a href="{folder}/index.html">{site_pictures.show(pictures.get(folder, ""), folder, root="", copy="medium")}<b>{name}</b>'
        f"<span>{esc(sentence_case(in_short(plain(about[folder][1]))))}</span><i>{esc(about[folder][0])}</i></a></li>"
        for folder, name, _ in SECTIONS
        if folder in about and folder != "wiki/robots" and f"{folder}/README.md" in pages
    )


def sentence_case(text: str) -> str:
    return text[0].upper() + text[1:]


def passage(page: Page, words: str) -> str:
    """The one sentence or row of a table on the page that holds these words. A row is told as "its first cell: its second", or as the
    one cell with the words."""
    found = []
    for block in re.split(r"\n\s*\n|\n(?=[|#>-])", page.body.partition("\n## Sources\n")[0]):
        if words not in " ".join(block.split()):
            continue
        if block.startswith("|"):
            cells = [cell.strip() for cell in block.strip("| \n").split(" | ")]
            found.append(": ".join(cells[:2]) if words in cells[0] else next(cell for cell in cells if words in cell))
        else:
            found += [part for part in re.split(r"(?<=[.\]])\s+(?=[A-Z])", " ".join(block.split())) if words in part]
    if len(found) != 1:
        raise SystemExit(f"tools/site/examples.yaml: {len(found)} passages of {page.path} hold the words '{words}', not one")
    return sentence_case(plain(CITATION.sub("", found[0])).rstrip("."))


def sure_examples(pages: dict[str, Page]) -> str:
    """One real passage for each of the three marks, from a page that carries the mark."""
    made = []
    chosen = load_yaml(LOOK / "examples.yaml")
    for word, (name, meaning) in EVIDENCE.items():
        page = pages[chosen[word]["page"]]
        if (page.data.get("evidence") or dig(page.data, "metadata", "evidence")) != word:
            raise SystemExit(f"tools/site/examples.yaml: {page.path} is not marked '{word}'")
        title = plain(re.search(r"^# (.+)$", page.body, re.M).group(1))
        made.append(
            f'<li><b><span class="sure {word}"></span>{name}</b><p>“{esc(passage(page, chosen[word]["find"]))}”</p>'
            f'<p class="from">{sentence_case(meaning)}: <a href="{page.address}">{esc(title)}</a>, <span class="whole">checked on {page.checked}</span></p></li>'
        )
    return "\n".join(made)


def install_lines(readme: str) -> str:
    """The lines of the README that install the plugin, for each agent."""
    lines = [line for block in re.findall(r"^```bash\n(.*?)^```", readme, re.S | re.M) for line in block.splitlines()]
    parts = []
    for word, name in AGENTS.items():
        own = "".join(f"<pre><code>{esc(line)}</code></pre>" for line in lines if line.startswith(f"{word} "))
        if not own:
            raise SystemExit(f"README.md: no line installs the plugin in {name}")
        parts.append(f'<section id="in-{word}"><h3>{name}</h3>{own}</section>')
    return "\n".join(parts)


def home(page: Page, pages: dict[str, Page], version: str) -> str:
    """The front page. Each number on it comes from the headers and the texts of the pages."""
    row = line_up(pages)
    prices = sorted(usd for robot in robot_pages(pages) if not is_empty(usd := dig(robot.data, "cost", "usd")))
    questions = re.findall(r'^- "(.+)"$', page.body, re.M)
    return template("home.html").substitute(
        budget=f"{FIRST_BUDGET:,}",
        max=FIRST_BUDGET,
        summary=esc(page.summary),
        at=place_in_row(row, FIRST_BUDGET),
        row="\n".join(map(standing, row)),
        within=sum(usd <= FIRST_BUDGET for usd in prices),
        priced=len(prices),
        kinds=kinds_of_robot(pages),
        sections=section_tiles(pages),
        sure=sure_examples(pages),
        questions="".join(f"<li>{esc(plain(question))}</li>" for question in questions[:3]),
        install=install_lines(page.body),
        data=embedded({"first": FIRST_BUDGET, "row": [robot.usd for robot in row], "prices": prices}),
        script=version,
    )


# ---- the search, the map of the site and the check ----


def row_words(row: dict) -> str:
    """What somebody may type to find a model: its maker, its name and its kind."""
    return f"{dig(makers(), row.get('maker'), 'name') or ''} {row['model']} {fixed_words('component_kinds')[row['kind']]['name']}".strip()


@dataclass
class Found:
    """What the search can show, a page or a place in a list: the fields of a result in search.json."""

    address: str
    title: str
    section: str
    about: str
    words: str  # that somebody may type, besides the title
    picture: str  # its HTML
    number: str = ""  # a price, or how many things a list holds


def found_picture(key: str, kind: str) -> str:
    return site_pictures.show(key, kind, root="", copy="small", first=True)


def section_picture(folder: str) -> str:
    """The picture of a section, as on the front page. A page outside all sections shows that of the robots."""
    folder = folder or "wiki/robots"
    return found_picture(site_pictures.tiles()["sections"].get(folder, ""), folder)


def price_range(rows: list[dict]) -> str:
    prices = [usd for row in rows if not is_empty(usd := dig(row, "price", "usd"))]
    if not prices:
        return ""
    low, high = dollars(min(prices)), dollars(max(prices))
    return low if low == high else f"{low} to {high}"


def found_lists(pages: dict[str, Page]) -> list[Found]:
    """The lists: each section, each type of robot, and each folder and kind of components. The sections of the bar come first, because the
    window shows them before somebody types."""
    about = {folder: (holds, find) for folder, holds, find in SECTION_ROW.findall(pages["README.md"].body)}
    found = [
        Found(f"{folder}/index.html", name, "", sentence_case(plain(about[folder][1])), "", section_picture(folder), about[folder][0])
        for folder, name, _ in SECTIONS
        if folder in about and f"{folder}/README.md" in pages
    ]
    types = {words["name"]: (word, words["about"]) for word, words in fixed_words("robot_types").items()}
    for address, name, number, _ in inside("wiki/robots", pages):
        word, meaning = types[name]
        picture = found_picture(site_pictures.stands_for("robot_types", word), word)
        found.append(Found(address, name, "Robots", sentence_case(meaning), word, picture, counted(int(number), "robot")))
    folders = {words["name"]: (word, words["about"]) for word, words in fixed_words("component_folders").items()}
    for address, name, number, _ in inside("wiki/components", pages):
        folder, meaning = folders[name]
        picture = found_picture(site_pictures.stands_for("component_folders", folder), folder)
        found.append(Found(address, name, "Components", sentence_case(meaning), folder, picture, number))
        for kind, words in fixed_words("component_kinds").items():
            rows = [f"components/{row['id']}" for _, row in model_rows() if row["kind"] == kind]
            if words["folder"] == folder and rows:
                picture = found_picture(next(filter(site_pictures.find, rows), ""), folder)
                place = f"wiki/components/index.html#{heading_slug(words['name'])}"
                found.append(Found(place, words["name"], "Components", sentence_case(words["about"]), kind, picture, counted(len(rows), "model")))
    return found


def found_page(page: Page, common: set[str]) -> Found:
    """A page. `common` are the headings that many pages share: nobody finds a page by them."""
    data, own, number = page.data, picture_of(page), ""
    names = [fixed_words("tags")[tag]["name"] for tag in data.get("tags") or [] if tag in fixed_words("tags")]
    words = [str(word) for key in ("types", "tags", "keywords", "drive") for word in data.get(key) or []]
    words += names + [text for level, _, text in page.headings if 1 < level < 4 and text not in common]
    if data.get("type") == "robot":
        usd = dig(data, "cost", "usd")
        picture = found_picture(own, data["types"][0])
        number = "" if is_empty(usd) else dollars(round(usd))
    elif data.get("type") == "part":
        rows = [row for _, row in model_rows() if row.get("page") == page_slug(ROOT / page.path)]
        words += map(row_words, rows)
        picture, number = found_picture(own, posixpath.basename(page.folder)), price_range(rows)
    else:
        picture = found_picture(own, page.section[0]) if own else section_picture(page.section[0])
    about = textwrap.shorten(page.summary, ABOUT_FOUND, placeholder=" …")
    return Found(page.address, page.title, page.section[1] or "Start", about, " ".join(dict.fromkeys(words)), picture, number)


def found_models(pages: dict[str, Page]) -> list[Found]:
    """The models without a page of their own: the search leads to their place in the list."""
    return [
        Found(
            f"wiki/{folder.parent.name}/index.html#{heading_slug(fixed_words('component_kinds')[row['kind']]['name'])}",
            f"{dig(makers(), row.get('maker'), 'name') or ''} {row['model']}".strip(),
            pages[f"wiki/{folder.parent.name}/README.md"].section[1],
            row["does"],
            row_words(row),
            found_picture(f"{folder.parent.name}/{row['id']}", folder.name),
            price_range([row]),
        )
        for folder, row in model_rows()
        if not row.get("page")
    ]


def search_data(pages: dict[str, Page]) -> str:
    """search.json. A section and a picture stand once in a list of their own, and each result names them by their place there."""
    sizes = Counter(text for page in pages.values() for text in {text for _, _, text in page.headings})
    common = {text for text, size in sizes.items() if size > COMMON_HEADING}
    lists = found_lists(pages)
    listed = {one.address for one in lists}
    order = [name for _, name, _ in SECTIONS]  # of two results that fit alike, the one whose section stands first in the bar comes first
    others = [found_page(page, common) for page in pages.values() if page.address not in listed] + found_models(pages)
    found = lists + sorted(others, key=lambda one: order.index(one.section) if one.section in order else len(order))
    sections = list(dict.fromkeys(one.section for one in found))
    pictures = list(dict.fromkeys(one.picture for one in found))
    data = {
        "starts": sum(in_bar and f"{folder}/README.md" in pages for folder, _, in_bar in SECTIONS),
        "sections": sections,
        "pictures": pictures,
        "related": load_yaml(LOOK / "related-words.yaml"),
        "pages": [[one.address, one.title, sections.index(one.section), one.about, one.words, pictures.index(one.picture), one.number] for one in found],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def sitemap(pages: dict[str, Page]) -> str:
    rows = []
    for page in pages.values():
        checked = f"<lastmod>{page.checked}</lastmod>" if page.checked else ""
        rows.append(f"<url><loc>{SITE_URL}{page.address.removesuffix('index.html')}</loc>{checked}</url>")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n"


REDIRECT = string.Template("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>$title | Robotics Wiki</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="$address">
<script>location.replace("$link" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url=$link">
</head>
<body><p>This page has moved: <a href="$link">$title</a>.</p></body>
</html>
""")


def write_redirects(pages: dict[str, Page]) -> list[str]:
    """At each old address in tools/moved.yaml, a page that leads to the new one, and a note beside it at the old address of the
    Markdown, because a plain file cannot redirect. Returns what is wrong with the map."""
    by_address = {page.address: page for page in pages.values()}
    wrong = []
    for old, new in load_yaml(ROOT / "tools" / "moved.yaml").items():
        page = by_address.get(new)
        old_markdown = re.sub(r"index\.html$", "README.html", old).removesuffix(".html") + ".md"
        if not page:
            wrong.append(f"tools/moved.yaml: {old} leads to {new}, which is no page")
        elif old in by_address or old_markdown in pages:
            wrong.append(f"tools/moved.yaml: a page stands at the old address {old}")
        else:
            address = SITE_URL + new.removesuffix("index.html")
            write_text(SITE / old, REDIRECT.substitute(title=esc(page.title), address=address, link=relative(old, new)))
            write_text(SITE / old_markdown, f"# {page.title}\n\nThis page has moved: read [{page.path}]({relative(old_markdown, page.path)}).\n")
    return wrong


def broken_links() -> list[str]:
    """Every link of the built site that leads to no file or to no heading."""
    built = {path.relative_to(SITE).as_posix(): read_text(path) for path in SITE.rglob("*.html")}
    ids = {name: set(re.findall(r'\sid="([^"]+)"', text)) for name, text in built.items()}
    broken = []
    for name, text in built.items():
        links = re.findall(r'(?:href|src)="([^"]*)"', text)
        links += [relative(name, address) for address in re.findall(rf'content="{SITE_URL}(pictures/[^"]*)"', text)]
        for target in map(html.unescape, links):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            file, _, anchor = target.partition("#")
            file = posixpath.normpath(posixpath.join(posixpath.dirname(name), file.partition("?")[0])) if file else name
            file = posixpath.join(file, "index.html") if (SITE / file).is_dir() else file
            if not (SITE / file).is_file():
                broken.append(f"{name}: no file for {target}")
            elif anchor and file in ids and anchor not in ids[file]:
                broken.append(f"{name}: no heading for {target}")
    return broken


def version(content: bytes) -> str:
    """Goes into the address of a file, so that a browser takes a changed one anew."""
    return hashlib.sha256(content).hexdigest()[:8]


def build() -> tuple[dict[str, Page], list[str]]:
    """The pages, and what is wrong with the redirects."""
    if SITE.exists():
        shutil.rmtree(SITE)
    pages = load_pages()
    versions = {FONT: version((LOOK / FONT).read_bytes()), site_pictures.GENERAL: site_pictures.write_pictures(SITE)}
    looks = {name: read_text(LOOK / name).replace(FONT, f"{FONT}?{versions[FONT]}") for name in ("style.css", "site.js", "search.js", "robots.js", "home.css", "home.js")}
    looks["panel.html"] = panel(pages)
    md = markdown()
    bodies = {page.address: render(md, page, pages) for page in pages.values() if page.address != "index.html"}  # it also finds the headings
    looks["search.json"] = search_data(pages)
    versions |= {name: version(text.encode()) for name, text in looks.items()}
    for page in pages.values():
        if page.address == "index.html":
            text = whole_page(page, home(page, pages, versions["home.js"]), pages, versions, "Robotics Wiki: the open wiki for building robots with AI", "home.css")
        else:
            body = bodies[page.address]
            if page.path == "wiki/robots/README.md":
                main = robots_page(page, body, pages, versions["robots.js"])
            elif page.data.get("type") == "robot":
                main = robot_page(page, body, pages)
            else:
                main = article(page, with_groups(body, groups(page.folder, pages)) if page.is_list else body, pages)
            text = whole_page(page, main, pages, versions, f"{page.title} | Robotics Wiki")
        write_text(SITE / page.address, text)
        write_text(SITE / page.path, markdown_copy(page, pages))
    missing = Page("404.md", {"name": "This page is not here"}, "")
    sections = "".join(f"<li>{link}</li>" for link in section_links(missing, pages, only_bar=False))
    text = whole_page(missing, template("404.html").substitute(sections=sections), pages, versions, "Not found | Robotics Wiki")
    write_text(SITE / "404.html", re.sub(r'(href|src|data-root)="(?!https?:|#|/)', rf'\1="{SITE_URL}', text))
    for name, text in looks.items():
        write_text(SITE / name, text)
    shutil.copytree(LOOK / "fonts", SITE / "fonts", ignore=shutil.ignore_patterns("*.md", "*.py", "__pycache__"))
    write_text(SITE / "sitemap.xml", sitemap(pages))
    write_text(SITE / ".nojekyll", "")  # GitHub Pages then serves the files as they are, the Markdown too
    return pages, write_redirects(pages)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--serve", action="store_true", help=f"show it at http://localhost:{PORT} until you stop it")
    args = parser.parse_args()
    utf8_output()

    pages, wrong = build()
    broken = wrong + broken_links()
    print("\n".join(broken[:40]))
    print(f"{len(pages)} pages in {rel(SITE)}/, {len(broken)} broken link(s)")
    if args.serve:
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))
        print(f"http://localhost:{PORT}", flush=True)
        http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
