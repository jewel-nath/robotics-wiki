#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6", "markdown-it-py[linkify]>=3", "pillow>=11"]
# ///
"""Build the website from the wiki's own files, into site/, which git ignores.

  uv run tools/build_site.py            build it, and check every link inside it
  uv run tools/build_site.py --serve    build it, and show it at http://localhost:8765

Every page keeps its place: wiki/robots/so-101.md becomes wiki/robots/so-101.html, with the plain Markdown beside it for AI
agents. A paper or a course has no page of its own but a place in a list, and tools/calc/ becomes the calculators on the pages of the
concepts. The pages are the README, as the front page and as about.html, wiki/, playbooks/, skills/ and mcp/; a link to any other file goes to GitHub. A section without a
page stays out. Two pages have no file: hardware.html and learn.html, each for a group of the bar. Each old address in tools/moved.yaml leads to the page's new one. The look is in tools/site/, and site_pictures.py
brings the pictures of pictures/.
"""

from __future__ import annotations

import argparse
import ast
import functools
import hashlib
import html
import http.server
import itertools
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
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Callable

from markdown_it import MarkdownIt
from markdown_it.token import Token

import site_pictures
from calc_to_js import to_javascript
from build_index import CASE_COLUMNS, FIGURES, PLACES, PRICES, SUMS, UNCHECKED, ToolSet, any_page_link, bought, case_cells, cases, course_by, course_facts, course_price, course_robot, courses_of, fault_anchor, faults_of, folder_kinds, headline, in_a_line, job_name, level_text, model_users, models_in, paper_anchor, parts_lists, piece_name, ready_sets, robot_model_link, robots_with_models, rows_with_cad, series_pages, set_page, short_name, spec_value, specs_line, strings_in, sum_of, tool_name, toolbox, toolbox_tools, topic_papers, tried_page, tried_version, way_page
from common import KEBAB, ROOT, ROW_PAGES, SERIES, SHELVES, SKIP_DIRS, as_list, calculators, cost_words, courses, dig, dollars, faults, fixed_words, folders, heading_slug, is_empty, kinds, load_calculator, load_frontmatter, load_yaml, makers, model_rows, page_file, page_slug, papers, read_text, rel, section_of, strip_frontmatter, utf8_output, ways, write_text

SITE = ROOT / "site"
LOOK = ROOT / "tools" / "site"
SITE_URL = "https://robotics-wiki.jewelnath.dev/"
REPO_URL = "https://github.com/jewel-nath/robotics-wiki"
PORT = 8765
FONT = "fonts/mona-sans.woff2"
THREE = "three/three.js"
ABOUT = "about.html"
JOB_PAGES = {"ai-design": ("README.md", "Short answer"), "ai-steps": ("steps.md", "Steps"), "ai-tests": ("tests.md", "Tests")}  # the three pages of a job
TOOLBOX = "wiki/build-with-ai/ai-toolbox/README.md"  # made from the source registry, so it has no pages under it
AGENTS = {"claude": "Claude Code", "codex": "Codex"}  # the first word of a line that installs the plugin: whose line it is

COURSES = "wiki/education/courses/README.md"  # made from courses.yaml
MODELS = "wiki/robots/models/README.md"  # made from the headers of the robots
CAD = "wiki/components/cad/README.md"  # made from `cad` and `mount` in the rows of the components
FAULTS = "wiki/guides/find-a-fault.md"  # made from faults.yaml

# The sections of the site: their folder and their name. In the order in which the search shows them before somebody types.
SECTIONS = [
    ("wiki/robots", "Robots"),
    ("wiki/components", "Components"),
    ("wiki/lab-tools", "Lab Tools"),
    ("wiki/build-with-ai", "Build with AI"),
    ("wiki/software", "Software"),
    ("wiki/robot-learning", "Robot Learning"),
    ("wiki/education", "Education"),
    ("wiki/guides", "Guides"),
    ("wiki/papers", "Papers"),
    ("skills", "Skills"),
    ("wiki/applications", "Applications"),
    ("wiki/concepts", "Concepts"),
    ("playbooks", "Playbooks"),
    ("mcp", "Connections"),
    ("wiki", "All sections"),
]
# The groups in the bar at the top, each with its sections. The name of a group leads to its section of the same name, or to a page of its own.
GROUPS = {
    "Robots": ["wiki/robots"],
    "Hardware": ["wiki/components", "wiki/lab-tools"],
    "Build with AI": ["wiki/build-with-ai", "skills", "mcp"],
    "Software": ["wiki/software", "wiki/robot-learning"],
    "Learn": ["wiki/education", "wiki/guides", "wiki/concepts", "playbooks", "wiki/papers", "wiki/applications"],
}
FIRST_COMPANIES = 24  # on the front page; the page Hardware has all
SMALL_PICTURES = {"wiki/components": 6, "wiki/lab-tools": 3}  # beside the large one of a folder on the page Hardware
EVIDENCE = {
    "built": ("Built", "somebody built or ran it"),
    "researched": ("Researched", "read in its repository, documents or paper"),
    "vendor-claim": ("Maker's word", "only the maker says so"),
}
PROOF_MARKS = {"measured": "built", "made": "built", "checked": "researched", "claimed": "vendor-claim"}  # the mark of EVIDENCE for each word of `proof`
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
    "thrusters": "propellers in the water",
}
LINK_NAMES = {"repo": "code", "docs": "documents", "cad": "CAD", "paper": "paper", "site": "site"}
ROBOTS_SHOWN = 8  # on the page of a component; the others are folded
BANK_CARD = (85.6, 54)  # mm, what the true size of a component is drawn beside
ABOUT_FOUND = 200  # letters of a page's summary in the search; the window shows one line of them
COMMON_HEADING = 8  # a heading on more pages than this, such as "Traps", is no word to find a page by
FILTER_FROM = 20  # entries of a list of text pages; a shorter one has no field to filter it
PRICE_STEPS = 200  # of the slider over a list; the last one is "any price"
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
FIRST_PARAGRAPH = re.compile(r"\s*<p>(.*?)</p>", re.S)
TABLE = re.compile(r'<div class="table">.*?</table></div>\n?', re.S)
WHEN = re.compile(r"(?<=\. )Use (?=when |before |after |for |to )")  # in the description of a skill: from here on it says when to use it
TESTED = re.compile(r"\b[Rr]un on ((?:(?!\. )[^;])*?\d\.\d(?:(?!\. )[^;])*?)(?:;|\.(?:\s|$))")  # "Run on FreeCAD 1.1.4 and 26.3.0, Windows."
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
    def is_skill(self) -> bool:
        return posixpath.basename(self.path) == "SKILL.md"

    @property
    def address(self) -> str:
        """Where the HTML goes: a README or a SKILL.md is the front page of its folder."""
        name = posixpath.basename(self.path)
        return self.place or posixpath.join(self.folder, "index.html" if name in ("README.md", "SKILL.md") else name[:-3] + ".html")

    @property
    def section(self) -> tuple[str, str]:
        return next(((folder, name) for folder, name in SECTIONS if (self.path + "/").startswith(folder + "/")), ("", ""))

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
        "summary": f"The open wiki for building robots with AI: {robots} robots, {len(list(model_rows()))} parts and tools, software, courses and guides, compared side by side, with prices and a source behind every number.",
    }
    return {"README.md": readme, ABOUT: about_page(readme)} | pages


def about_page(readme: Page) -> Page:
    """The whole README as a page of its own, without its name and its badges, because the front page shows only parts of it."""
    text = re.sub(r"^(?:# |\[!\[).*\n+", "", readme.body, flags=re.M)
    summary = "What the wiki holds, how to install it for your AI agent, how to use it, and how to give something back."
    return Page(readme.path, {"name": "About and use", "summary": summary}, f"# About and use\n\n{text}", place=ABOUT)


def is_alone(page: Page, pages: dict[str, Page]) -> bool:
    """A list with no page under its folder: its section stays out of the site until the first one is written. A list made from rows stands
    alone too."""
    made = {TOOLBOX, COURSES, MODELS, CAD, *(f"wiki/{about['section']}/{folder}/README.md" for folder, about in folders().items() if folder_kinds(folder)), *(rel(set_page(one)) for one in ready_sets())}
    return page.path not in made and not any(path != page.path and path.startswith(posixpath.join(page.folder, "")) for path in pages)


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


def root_of(page: Page) -> str:
    """The way from a page to the top of the site."""
    return relative(page.address, "index.html").removesuffix("index.html")


def html_link(page: Page, target: str, pages: dict[str, Page]) -> str:
    found = resolve(page, target, pages)
    if not found:
        return target
    kind, file, anchor = found
    if file == "README.md" and anchor:  # its headings stand on the page About and use
        file = ABOUT
    if kind == "page" and anchor and (choice := filter_of_heading(file, anchor[1:])):  # the site has one table with a filter, and no heading for each kind
        anchor = f"?{choice}"
    return relative(page.address, pages[file].address) + anchor if kind == "page" else on_github(file, anchor)


LINK_PARTS = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")


def filter_of_heading(file: str, anchor: str) -> str:
    """What the filter of a list shows for a heading of its Markdown: a kind of component or lab tool, a job of the AI toolbox, or a stage
    of the courses. Or ""."""
    if file == TOOLBOX:
        return next((f"job={job}" for job, about in fixed_words("toolbox_jobs").items() if heading_slug(about["name"]) == anchor), "")
    if file == COURSES:
        return next((f"stage={stage}" for stage, about in fixed_words("stages").items() if heading_slug(about["name"]) == anchor), "")
    match = re.fullmatch(rf"wiki/(?:{'|'.join(SHELVES)})/([\w-]+)/README\.md", file)
    return next((f"kind={kind}" for kind in folder_kinds(match[1]) if heading_slug(kind_name(kind)) == anchor), "") if match else ""


def kind_name(kind: str) -> str:
    return kinds()[kind]["name"]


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


TICK = re.compile(r"\[ \] ")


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
        elif token.type == "list_item_open" and tokens[index + 2].type == "inline" and TICK.match(tokens[index + 2].content):  # "[ ] " as on GitHub
            token.attrSet("class", "tick")
            tick_box(tokens[index + 2])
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


def tick_box(line: Token) -> None:
    """Turn the "[ ] " at the start of a line into a box to tick, named by the words in bold behind it. site.js keeps the ticks."""
    line.children[0].content = TICK.sub("", line.children[0].content)
    words = "".join(child.content for child in line.children if child.type in ("text", "code_inline", "softbreak"))
    line.children.insert(0, raw_token(f'<input type="checkbox" aria-label="{esc(in_short(words))}">'))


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


def robot_facts(page: Page) -> list[tuple[str, str]]:
    data = page.data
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
        ("Model files", model_files_fact(page)),
    ]


def model_files_fact(page: Page) -> str:
    """The formats in which a simulator can load this robot, as a link to its line in the list of all models."""
    forms = [about["name"] for form, about in fixed_words("model_formats").items() if models_in(page.data, form)]
    names = ", ".join([*(name for name in forms if name.isupper()), *(name.lower() if any(map(str.isupper, forms)) else name for name in forms if not name.isupper())])
    return f'<a href="models/index.html#{page_slug(ROOT / page.path)}">{esc(names)}</a>' if forms else ""


def part_facts(page: Page) -> list[tuple[str, str]]:
    """What the models of its own folder say together. Their makers stand in the head of the page."""
    rows = [row for folder, row in models_of(page) if folder == posixpath.basename(page.folder)]
    prices = [row["price"] for row in rows if not is_empty(dig(row, "price", "usd"))]
    cost = ""
    if prices:
        lowest, highest = min(prices, key=lambda price: price["usd"]), max(price["usd"] for price in prices)
        note = f"read {min(str(price['as_of']) for price in prices)}" + (", the lowest on a marketplace" if on_marketplace(lowest) else "")
        cost = f"<b>{dollars(lowest['usd'])}</b>" + (f" to {dollars(highest)}" if highest > lowest["usd"] else "") + small(note)
    return [("Price", cost), ("Kind", esc(", ".join(map(kind_name, as_list(page.data.get("kind")))))), ("Models", str(len(rows) or ""))]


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


def tested_with(page: Page) -> str:
    """The programs that a skill was run with, when it says so before its first heading."""
    match = TESTED.search(" ".join(plain(page.body.partition("\n## ")[0]).split()))
    return esc(match[1]) if match else ""


def facts(page: Page) -> str:
    """The header of a page as one strip that a person can read. What is empty stays out."""
    data, rows = page.data, []
    kind = data.get("type")
    if kind in ("ai-steps", "ai-tests"):  # they stand on the first page of the job
        return ""
    if kind in ROW_PAGES:
        rows += part_facts(page)
    elif kind == "tool":
        rows += tool_facts(data)
    elif kind == "guide" and (listed := parts_lists().get(ROOT / page.path)):
        pieces = bought(listed)
        rows += [("To order", counted(len(pieces), "piece")), ("Together", f"<b>{dollars(sum_of(pieces).usd)}</b>{small('without shipping and tax')}")]
    elif kind == "guide":
        rows.append(("Compares", counted(len(data["options"]), "option") if data.get("options") else ""))
    elif kind == "ai-design":
        rows.append(("Compares", f"{counted(data['ways'], 'way')}, {counted(data['tools'], 'tool')}"))
    elif kind == "application":
        rows += [(name, str(dig(data, "counts", key) or "")) for name, key in (("Products", "products"), ("Open projects", "projects"), ("Ideas", "ideas"))]
    elif kind == "stage":
        stages = list(fixed_words("stages"))
        rows += [("Stage", f"{stages.index(page_slug(ROOT / page.path)) + 1} of {len(stages)}"), ("Afterwards you can", esc(fixed_words("stages")[page_slug(ROOT / page.path)]["about"]))]
    elif kind == "paper-topic":
        rows += [("Papers", str(len(topic_papers(page_slug(ROOT / page.path))))), ("They answer", esc(fixed_words("paper_topics")[page_slug(ROOT / page.path)]["about"]))]
    elif page.is_skill:
        rows.append(("Tested with", tested_with(page)))
    if kind == "robot":  # its licence and links stand in the head of its page
        rows += robot_facts(page)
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


def contents(page: Page, entries: list[tuple[str, str]] | None = None) -> str:
    """The headings of a page, or these. style.css shows the list beside the text where there is room, and closed above it where not."""
    entries = entries or main_headings(page)
    if len(entries) < 3:
        return ""
    items = "".join(f'<li><a href="#{esc(slug)}">{esc(text)}</a></li>' for slug, text in entries)
    return f'<nav class="contents" aria-label="On this page"><details><summary>On this page</summary><ul>{items}</ul></details></nav>'


def main_headings(page: Page) -> list[tuple[str, str]]:
    return [(slug, text) for level, slug, text in page.headings if level == 2]


# ---- the pages ----


@functools.cache
def template(name: str) -> string.Template:
    return string.Template(read_text(LOOK / name))


def section_links(page: Page, wanted: list[str], pages: dict[str, Page]) -> list[str]:
    links = []
    for folder in wanted:
        if f"{folder}/README.md" in pages:
            here = ' aria-current="true"' if page.section[0] == folder else ""
            links.append(f'<a href="{relative(page.address, folder + "/index.html")}"{here}>{dict(SECTIONS)[folder]}</a>')
    return links


def address_of_group(name: str) -> str:
    own = next((folder for folder in GROUPS[name] if dict(SECTIONS)[folder] == name), "")
    return f"{own}/index.html" if own else f"{heading_slug(name)}.html"


def group_of(page: Page) -> str:
    """The group of the bar that the page belongs to, or ""."""
    return next((name for name, own in GROUPS.items() if page.section[0] in own or page.address == address_of_group(name)), "")


def bar(page: Page, pages: dict[str, Page]) -> str:
    """The groups at the top: each a link to its page. site.js adds the list of what is inside."""
    links = []
    for name in GROUPS:
        address = address_of_group(name)
        here = f' aria-current="{"page" if page.address == address else "true"}"' if name == group_of(page) else ""
        links.append(f'<a href="{relative(page.address, address)}" data-group="{heading_slug(name)}"{here}>{name}</a>')
    return "".join(links)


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
    """The table of a section with a heading row for each group."""

    def regroup(table: re.Match) -> str:
        rows = re.findall(r"<tr>.*?</tr>\n", table.group(2), re.S)
        parts = {group.anchor: [row for row in rows if re.match(rf'<tr>\s*<td><a href="{group.start}', row)] for group in found}
        if sum(map(len, parts.values())) != len(rows):  # another table of the page
            return table.group()
        columns = table.group(1).count("<th")
        return table.group(1) + "".join(
            f'<tbody>\n<tr class="group"><th colspan="{columns}" scope="rowgroup">{esc(group.name)}</th></tr>\n{"".join(parts[group.anchor])}</tbody>\n'
            for group in found
        )

    return re.sub(r"(<tr>(?:(?!</thead>).)*</thead>\n)<tbody>\n(.*?)</tbody>\n", regroup, body, flags=re.S) if found else body


def counted(size: int, thing: str) -> str:
    return f"{size} {thing}{'' if size == 1 else 's'}"


def inside(section: str, pages: dict[str, Page]) -> list[tuple[str, str, str, str]]:
    """What is inside a section: (address, name, number, picture). The pictures are for a page at the top of the site."""
    address = f"{section}/index.html"
    own = [page for path, page in pages.items() if path.startswith(f"{section}/") and path != f"{section}/README.md"]
    if section == "wiki/robots":
        sizes = {word: sum(word in (page.data.get("types") or []) for page in own) for word in fixed_words("robot_types")}
        return [(f"{address}?type={word}", about["name"], str(sizes[word]), tile("robot_types", word)) for word, about in fixed_words("robot_types").items() if sizes[word]]
    if shelf := SHELVES.get(section.removeprefix("wiki/")):
        sizes = {word: sum(map(len, folder_kinds(word).values())) for word in fixed_words(shelf.folders)}
        return [
            (f"{section}/{word}/index.html", about["name"], counted(sizes[word], "model"), tile(shelf.folders, word))
            for word, about in fixed_words(shelf.folders).items()
            if sizes[word]
        ]
    if section == "wiki/build-with-ai":
        jobs = [(page.address, job_name(ROOT / page.path), counted(page.data["ways"], "way"), "") for page in job_pages(pages)]
        return [*jobs, (pages[TOOLBOX].address, pages[TOOLBOX].title, counted(len(toolbox_tools()), "tool"), "")]
    if section == "wiki/applications":
        return [(page.address, page.title, counted(dig(page.data, "counts", "ideas"), "idea"), "") for page in own]
    if section == "wiki/education":
        stages = [(page.address, fixed_words("stages")[stage]["name"], counted(len(courses_of(stage)), "course"), tile("stages", stage)) for stage, page in in_series("stage", pages)]
        return [*stages, (pages[COURSES].address, pages[COURSES].title, str(len(courses())), "")]
    if section == "wiki/papers":
        return [(page.address, page.title, counted(len(topic_papers(topic)), "paper"), tile("paper_topics", topic)) for topic, page in in_series("paper-topic", pages)]
    if section == "playbooks":
        return [(page.address, page.title, "", "") for _, page in in_series("playbook", pages)]
    if section == "wiki/guides":
        return [(f"{address}#{anchor}", name, counted(len(here), "guide"), "") for anchor, name, here in by_group(section, own, pages)]
    found = groups(section, pages)
    if found:
        return [(f"{address}#{group.anchor}", group.name, counted(group.size, "skill" if section == "skills" else "page"), "") for group in found]
    return [(page.address, page.title, "", "") for page in own]


def tile(words: str, word: str) -> str:
    return site_pictures.show(site_pictures.stands_for(words, word), word, root="", copy="small")


@functools.cache
def front() -> dict:
    return load_yaml(LOOK / "front.yaml")


def holds(pages: dict[str, Page]) -> dict[str, str]:
    """What the README says that each section holds, such as "126 robots"."""
    return {folder: size for folder, size, _ in SECTION_ROW.findall(pages["README.md"].body)}


def first_number(text: str) -> str:
    return found.group() if (found := re.match(r"\d[\d,]*", text)) else ""


@dataclass
class Part:
    """A list under a name of the bar. One with a heading is a whole section."""

    heading: str
    address: str
    entries: list[tuple[str, str, str]]  # address, name, number


def parts_of(group: str, pages: dict[str, Page]) -> list[Part]:
    size, names = holds(pages), dict(SECTIONS)

    def whole(folder: str) -> tuple[str, str, str]:
        return f"{folder}/index.html", names[folder], first_number(size[folder])

    def within(folder: str) -> list[tuple[str, str, str]]:
        return [(address, name, first_number(number)) for address, name, number, _ in inside(folder, pages)]

    if group == "Learn":
        return [Part("", "", [whole(folder) for folder in GROUPS[group]])]
    if group == "Robots":
        return [Part("", "", [*within("wiki/robots"), (pages[MODELS].address, pages[MODELS].title, "")])]
    if group == "Build with AI":
        *jobs, chest = within("wiki/build-with-ai")
        return [Part("", "", [*((address, name, "") for address, name, _ in jobs), chest, whole("skills"), whole("mcp")])]
    return [Part(names[folder], f"{folder}/index.html", within(folder)) for folder in GROUPS[group]]


def panel(pages: dict[str, Page]) -> str:
    """What is inside each group of the bar. One file for all pages, which site.js fetches when somebody reaches for the bar."""
    made = []
    for group in GROUPS:
        lists = ""
        for part in parts_of(group, pages):
            links = "".join(f'<li><a href="{esc(address)}">{esc(name)}{f" <span>{number}</span>" if number else ""}</a></li>' for address, name, number in part.entries)
            heading = f'<h3><a href="{part.address}">{esc(part.heading)}</a></h3>' if part.heading else ""
            lists += f"<div>{heading}<ul>{links}</ul></div>"
        made.append(f'<section data-group="{heading_slug(group)}"><h2><a href="{address_of_group(group)}">{group}</a></h2>{lists}</section>\n')
    return "".join(made)


def picture_of(page: Page) -> str:
    """The name of the page's picture in pictures/credits.yaml, or "" when it has none. The page of a component or a lab tool takes
    that of its first model, and a job of Build with AI, until it has its own, the one that tiles.yaml names."""
    slug, kind = page_slug(ROOT / page.path), page.data.get("type")
    names = {"robot": [f"robots/{slug}"], "tool": [f"programs/{slug}"]}.get(kind, [])
    if kind in ("stage", "paper-topic"):
        names = [site_pictures.stands_for(SERIES[kind].words, slug)]
    if kind in JOB_PAGES:
        job = posixpath.basename(page.folder)
        names = [f"sections/{job}", site_pictures.stands_for("jobs", job)]
    if kind in ROW_PAGES:
        names = [picture_key(row) for _, row in models_of(page)]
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


def whole_page(page: Page, main: str, pages: dict[str, Page], versions: dict[str, str], title: str, own_styles: tuple[str, ...] = ()) -> str:
    """The frame round a page. `own_styles` are the style sheets of tools/site/ that only some pages need."""
    root = root_of(page)
    copy = esc(posixpath.basename(page.path))
    chat = link_image(page, versions)
    moved = moved_headings(page)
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
        own_styles="\n".join(f'<link rel="stylesheet" href="{root}{name}?{versions[name]}">' for name in own_styles),
        script=versions["site.js"],
        panel=versions["panel.html"],
        search=version((versions["search.js"] + versions["search.json"]).encode()),
        data=structured_data(page, chat["image"]),
        navigation=bar(page, pages),
        section=f"{page.section[0]}/" if page.section[0] else "",
        sections="".join(section_links(page, list(dict(SECTIONS)), pages)),
        main=main,
        moved=f'<script type="application/json" id="moved">{embedded(moved)}</script>' if moved else "",
        own=f'<a href="{REPO_URL}/edit/main/{page.path}">Correct this page</a><a href="{copy}">This page as Markdown</a>' if in_wiki else "",
        repo=REPO_URL,
    )


def styles_of(page: Page) -> tuple[str, ...]:
    learns = page.section[0] in ("wiki/education", "wiki/papers") or page.data.get("calculator")
    filtered = page.path in (MODELS, CAD, FAULTS)
    in_bar = page.address in map(address_of_group, GROUPS)
    return (*(["groups.css"] if in_bar else []), *(["list.css"] if page.is_list or filtered else []), *(["learn.css"] if learns or filtered else []))


def crumbs(page: Page, pages: dict[str, Page]) -> str:
    """The way to the page: its section, and each folder between that has a list of its own."""
    section, name = page.section
    steps = [step for step in page.folder.removeprefix(section).split("/") if step]
    links = []
    for depth in range(len(steps) + 1):
        folder = posixpath.join(section, *steps[:depth])
        above = pages.get(f"{folder}/README.md") or pages.get(f"{folder}/SKILL.md")
        if above and above is not page:
            words = name if not depth else job_name(ROOT / above.path) if above.data.get("type") == "ai-design" else above.title
            links.append(f'<a href="{relative(page.address, above.address)}">{esc(words)}</a>')
    if (group := group_of(page)) and group not in (name, page.title):
        links.insert(0, f'<a href="{relative(page.address, address_of_group(group))}">{group}</a>')
    if page.data.get("type") == "robot":
        names = fixed_words("robot_types")
        links.append(", ".join(f'<a href="index.html?type={word}">{esc(names[word]["name"])}</a>' for word in page.data["types"]))
    return f'<nav class="crumb" aria-label="Path">{" / ".join(links)}</nav>' if links else ""


def first_paragraph(text: str) -> tuple[str, str]:
    """What stands in the first paragraph, with its links, and the text after it."""
    first = FIRST_PARAGRAPH.match(text)
    return (first.group(1), text[first.end() :]) if first else ("", text)


FILTER = (
    '<form class="filters" aria-label="Filter the list"><div class="found"><label class="word">{label} <input type="search" name="find" autocomplete="off" spellcheck="false"></label>\n'
    '<p role="status" data-all="{size}">{size}</p></div></form>'
)


def filtered_page(page: Page, pages: dict[str, Page], versions: dict[str, str], title: str, lead: str, label: str, size: str, parts: list[tuple[str, str, list[str]]], look: str, above: str, rest: str) -> str:
    """A page whose entries hold more than one link: a field that filters them by words, then the entries in groups (anchor, name, entries).
    names.js filters. `above` stands before the entries and `rest` after them."""
    links = "".join(f'<a href="#{anchor}">{esc(name)} <b>{len(entries)}</b></a>' for anchor, name, entries in parts)
    return template("names.html").substitute(
        crumbs=crumbs(page, pages),
        title=title,
        lead=f'<p class="lead">{lead}</p>{above}',
        jump=f'<nav class="jump" aria-label="Groups of this list">{links}</nav>',
        filters=FILTER.format(label=label, size=size),
        to_table="",
        groups="\n".join(f'<section id="{anchor}"><h2>{esc(name)}</h2>\n<ul class="{look}">\n{chr(10).join(entries)}\n</ul></section>' for anchor, name, entries in parts),
        none='<div class="none" hidden><p>No entry has these words.</p><button type="button" class="do">Show all again</button></div>',
        table="",
        rest=f'<div class="read wide"><div class="text">{rest}</div></div>',
        scripts=f'<script src="{root_of(page)}names.js?{versions["names.js"]}" defer></script>',
    )


def without_made(text: str, first: str, after: str) -> tuple[str, str]:
    """What a person wrote before and after the part that build_index.py makes: `first` is how that part starts, `after` the id of the heading behind it."""
    start = text.index(first)
    return text[:start], text[text.index(f'<h2 id="{after}">', start) :]


def models_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """Every robot that a simulator can load, by its type, with its files, whose they are and their licence."""
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    md = MarkdownIt("commonmark")
    forms = fixed_words("model_formats")

    def one(path, data: dict) -> str:
        slug = page_slug(path)
        lines = "".join(
            f"<div><dt>{about['name']}</dt><dd>{'<br>'.join(outside_links(md.renderInline(robot_model_link(model))) for model in own)}</dd></div>" for form, about in forms.items() if (own := models_in(data, form))
        )
        if names := data.get("loads_as"):
            lines += f"<div><dt>Loads by name</dt><dd>{', '.join(f'<code>{esc(name)}</code>' for name in names)}</dd></div>"
        words = " ".join(map(str, [slug, data.get("maker") or "", *(data.get("keywords") or [])]))
        shown = site_pictures.show(f"robots/{slug}", data["types"][0], root_of(page), copy="small")
        return f'<li id="{slug}" data-words="{esc(words)}">{shown}<div><h3><a href="../{slug}.html">{esc(robot_name(pages[rel(path)]))}</a></h3>\n<dl>{lines}</dl></div></li>'

    robots = robots_with_models()
    parts = [(word, about["name"], [one(path, data) for path, data in robots if data["types"][0] == word]) for word, about in fixed_words("robot_types").items()]
    _, rest = without_made(text, "<p><strong>", "how-to-use-it")
    return filtered_page(page, pages, versions, title + end, lead, "Robot, maker or format", counted(len(robots), "robot"), [part for part in parts if part[2]], "kits", "", rest)


def case_facts(cells: list[str]) -> str:
    """The CAD file, the holes and the heights of a component, one line each. `cells` are those of its line in the Markdown."""
    md = MarkdownIt("commonmark")
    said = [(title, words) for title, words in zip(CASE_COLUMNS, cells) if words != "—"]
    return f'<dl>{"".join(f"<div><dt>{esc(title)}</dt><dd>{outside_links(md.renderInline(words))}</dd></div>" for title, words in said)}</dl>'


def with_case_facts(text: str, rows: list[dict]) -> str:
    """The wide table for whoever draws a case becomes a list, which a phone shows whole. One that has only links stays a table."""
    before, heading, after = text.partition("<p><strong>To draw a case or a mount</strong></p>")
    if not heading or f"<th>{CASE_COLUMNS[1]}</th>" not in after.partition("</thead>")[0]:
        return text
    entries = "\n".join(f"<li><h3>{esc(names)}</h3>{case_facts(cells)}</li>" for names, cells in cases(rows))
    lead, table, rest = after.partition(TABLE.search(after)[0])
    return f'{before}{heading}{lead}<ul class="case">\n{entries}\n</ul>{rest}'


def cad_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """Every component with a CAD file, by its folder, with its holes and heights."""
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)

    def one(row: dict, folder: str) -> str:
        of_page = next((other for other in pages.values() if row.get("page") and other.data.get("type") == "part" and page_slug(ROOT / other.path) == row["page"]), None)
        name = f'<a href="{relative(page.address, of_page.address)}">{esc(row["model"])}</a>' if of_page else esc(row["model"])
        shown = site_pictures.show(picture_key(row), folder, root_of(page), copy="small")
        return f'<li id="{row["id"]}" data-words="{esc(" ".join([row["id"], maker_name(row)]))}">{shown}<div><h3>{name}</h3>\n<p>{esc(maker_name(row))}</p>{case_facts(case_cells(row))}</div></li>'

    parts = [(folder, about["name"], [one(row, folder) for row in rows_with_cad(folder)]) for folder, about in fixed_words("component_folders").items()]
    size = counted(sum(len(entries) for _, _, entries in parts), "component")
    before, rest = without_made(text, "<p><strong>", "how-to-read-the-numbers")
    notes = f"<p>{esc(PLACES)} {esc(UNCHECKED)}</p>"
    heading = re.search(r"<h2[^>]*>(.*?)</h2>", before)
    before = f'<details class="first" id="{heading_slug(heading[1])}"><summary>{heading[1]}</summary>{before.replace(heading[0], "", 1)}{notes}</details>'
    return filtered_page(page, pages, versions, title + end, lead, "Component or maker", size, [part for part in parts if part[2]], "kits", before, rest)


def outside_links(text: str) -> str:
    return text.replace("<a href=", '<a rel="noopener" href=')


def faults_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The guide to faults: each symptom opens to its causes. Without a script the browser opens them too."""
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    md = MarkdownIt("commonmark")
    show = md.renderInline

    def one(row: dict) -> str:
        danger = f'<p class="danger"><b>Danger:</b> {show(row["danger"])}.</p>' if row.get("danger") else ""
        causes = "".join(
            f"<li><b>{show(one['cause'])}.</b><p><i>Check</i> {show(one['check'])}{'' if one['check'].endswith('?') else '.'}</p><p><i>Do</i> {show(one['fix'])}.</p></li>" for one in row["causes"]
        )
        more = ", ".join(f'<a href="{html_link(page, link[1], pages)}">{esc(link[0])}</a>' for name in row["pages"] for link in [LINK_PARTS.fullmatch(any_page_link(name, ROOT / page.folder)).groups()])
        words = " ".join([*(row.get("also") or []), "robot"])
        return f'<li id="{fault_anchor(row)}" data-words="{esc(words)}"><details><summary>{esc(row["symptom"])}</summary>\n{danger}<ol>{causes}</ol>\n<p class="note">More: {more}</p></details></li>'

    parts = [(heading_slug(about["name"]), about["name"], [one(row) for row in faults_of(group)]) for group, about in fixed_words("fault_groups").items() if faults_of(group)]
    before, rest = without_made(text, "<p><strong>", "where-this-comes-from")
    before = f'<details class="first" id="{heading_slug(re.search(r"<h2[^>]*>(.*?)</h2>", before)[1])}" open><summary>{re.search(r"<h2[^>]*>(.*?)</h2>", before)[1]}</summary>{re.sub(r"<h2.*?</h2>", "", before, count=1)}</details>'
    return filtered_page(page, pages, versions, title + end, lead, "What do you see?", counted(len(faults()), "fault"), parts, "faults", before, rest)


def article(page: Page, body: str, pages: dict[str, Page], under: str = "", entries: list[tuple[str, str]] | None = None) -> str:
    """A page of text: its head with path, title and summary, then its facts, its contents and its text. `under` stands in the head in place
    of the summary, and `entries` are the contents when they are not the headings of the page's Markdown."""
    title, end, text = body.partition("</h1>")
    lead = f'<p class="lead">{esc(page.summary)}</p>'
    if not (page.data.get("summary") or page.data.get("description")):  # the first paragraph is the summary: it moves up, with its links
        first, text = first_paragraph(text)
        lead = f'<p class="lead">{first}</p>' if first else ""
    head = f'<header class="top">{crumbs(page, pages)}{title}{end}{under or lead}</header>'
    beside = contents(page, entries)
    wide = "" if beside else " wide"
    return f'<article>{head}{facts(page)}<div class="read{wide}">{beside}<div class="text">{text}</div></div></article>'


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


def robot_price(robot: Page) -> tuple[str, str]:
    """The cost of a robot on a card, and which kind of cost it is."""
    cost = dict(robot.data.get("cost") or {})
    if not is_empty(cost.get("usd")):
        cost["usd"] = round(cost["usd"])  # the page of the robot has the cents
    return re.fullmatch(r"(\S*) ?(.*)", cost_words(cost)).groups()


def robot_card(robot: Page, root: str, in_sight: bool = False, in_list: bool = True, way: str = "") -> str:
    """A robot in the list, or, without the box to compare, on the page of another robot or of a component. `way` leads to the robots' folder."""
    price, kind = robot_price(robot)
    slug, name = page_slug(ROOT / robot.path), esc(robot_name(robot))
    picture = site_pictures.show(f"robots/{slug}", robot.data["types"][0], root, first=in_sight)
    maker = esc(in_short(str(robot.data.get("maker") or "")))
    pick = f'\n<label class="pick"><input type="checkbox" value="{slug}" aria-label="Compare {name}">Compare</label>' if in_list else ""
    return (
        f'<li class="card"{f' id="{slug}"' if in_list else ""}>{picture}<div class="say"><h3><a href="{way}{slug}.html">{name}</a></h3>\n'
        f'<p class="price">{f"<b>{esc(price)}</b> {esc(kind)}" if price else "no public price"}</p>\n'
        f'<p class="about">{esc(in_short(robot.summary))}</p>\n'
        f'<p class="by"><span>{maker}</span> {maker_link(robot)}</p></div>{pick}</li>'
    )


def robot_entry(robot: Page) -> dict:
    """What robots.js filters, sorts and compares by."""
    data, known = robot.data, dict(robot_facts(robot))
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


def options(names: dict) -> str:
    return "".join(f'<option value="{esc(value)}">{esc(name)}</option>' for value, name in names.items())


def list_scripts(root: str, name: str, versions: dict[str, str]) -> str:
    return "\n".join(f'<script src="{root}{file}?{versions[file]}" defer></script>' for file in ("listing.js", name))


def robots_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The list of robots: every card and the table are written into the page, and listing.js and robots.js only hide, sort and compare."""

    robots = sorted(robot_pages(pages), key=lambda robot: price_then_name(dig(robot.data, "cost", "usd"), robot_name(robot)))
    entries = [robot_entry(robot) for robot in robots]
    root = root_of(page)
    sizes = {word: sum(word in robot["types"] for robot in entries) for word in fixed_words("robot_types")}
    old_words = {new: old for old, words in OLD_CATEGORIES.items() for new in words}
    prices = [robot["usd"] for robot in entries if not is_empty(robot["usd"])]
    drives = {drive for robot in entries for drive in robot["drive"]}

    def type_button(word: str, name: str) -> str:
        picture = site_pictures.show(site_pictures.stands_for("robot_types", word), word, root, copy="small", first=True)
        return f'<button type="button" data-choice="{word}" data-was="{old_words.get(word, "")}" aria-pressed="false">{picture}{esc(name)} <b>{sizes[word]}</b></button>'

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
        scripts=list_scripts(root, "robots.js", versions),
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


def thing_page(page: Page, body: str, pages: dict[str, Page], picture: str, kind: str, by: str, buttons: list[tuple[str, str, str]], links: list[str], credit: str, ends: str, question: str, size: str = "", lead: str = "", stage: tuple[str, str] = ("", ""), tabs: str = "", shapes: tuple[str, str, str] = ("", "", "")) -> str:
    """The page of a robot, a component or a lab tool: its head with the picture and the ways to its maker, the facts, the text, and what to look at next.
    `kind` is the type or the folder whose outline stands there when there is no picture, `lead` stands in place of the summary, and
    `stage` is what site_pictures.stage gives for a robot with a 3D model, and `shapes` what site_pictures.shapes gives for a component."""
    title, end, text = body.partition("</h1>")
    ways = "".join(f'<a class="{look}" href="{esc(address)}" rel="noopener">{words}</a>' for address, words, look in buttons if address)
    issue = esc(new_issue(page))
    if not site_pictures.find(picture):
        credit += f'. <a href="{issue}" rel="noopener">Send one</a>'
    beside = contents(page)
    return template("thing.html").substitute(
        long=" long" if len(page.headings[0][2]) > LONG_TITLE else "",
        crumbs=crumbs(page, pages),
        title=title + end,
        summary=esc(lead or page.summary),
        tabs=tabs,
        maker=f'<div class="maker">{f"<p>By {esc(by)}</p>" if by else ""}{f"<p>{ways}</p>" if ways else ""}</div>' if by or ways else "",
        links="".join(f"<p>{line}</p>" for line in links if line),
        picture=site_pictures.show(picture, kind, root_of(page), alt=page.title if site_pictures.find(picture) else "", first=True, main=True),
        size=size,
        stage=stage[0] + shapes[0],
        joints=stage[1] + shapes[1],
        credit=f'<div class="of-photo">{credit}</div>{shapes[2]}' if shapes[2] else credit,
        facts=facts(page),
        wide="" if beside else " wide",
        contents=beside,
        text=text,
        ends=ends,
        question=question,
        issue=issue,
    )


def stage_scripts(versions: dict[str, str]) -> dict[str, str]:
    """What the 3D stage loads, from the top of the site."""
    return {"script": f"arm.js?{versions['arm.js']}", "three": f"{THREE}?{versions[THREE]}"}


def robot_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """A robot's page, with four robots to look at next."""
    data, root = page.data, root_of(page)
    by = ", ".join(str(value) for value in (data.get("maker"), data.get("year")) if not is_empty(value))
    shop, maker = address_of(data, "shop"), address_of(data, "site", "repo")
    buttons = [(maker, "Visit the maker", "do"), (shop, "Where to buy", "do light")] if maker != shop else [(shop, "Buy from the maker", "do")]
    links = ", ".join(links_of(data, {key: name[0].upper() + name[1:] for key, name in LINK_NAMES.items() if key != "site"}))
    slug = page_slug(ROOT / page.path)
    picture = f"robots/{slug}"
    ends = row_of_cards("Look at these too", [robot_card(other, root, in_list=False) for other in neighbours(page, pages)])
    credit = site_pictures.credit_line(picture, "type", str(data.get("maker") or ""))
    if site_pictures.model(slug):
        credit = site_pictures.stage_credit(slug, root, credit, str(data.get("maker") or ""))
    stage = site_pictures.stage(slug, stage_scripts(versions))
    ways = [links, licence_line(data.get("license"))]
    return thing_page(page, body, pages, picture, data["types"][0], by, buttons, ways, credit, ends, "Is this your robot?", stage=stage)


def row_of_cards(title: str, cards: list[str], ident: str = "", folded: str = "") -> str:
    """Some cards at the end of a page. `folded` is what the line says that opens those after the first ROBOTS_SHOWN."""
    first, more = (cards[:ROBOTS_SHOWN], cards[ROBOTS_SHOWN:]) if folded else (cards, [])
    rest = f'<details><summary>{folded}</summary>\n<ul class="cards">\n{"\n".join(more)}\n</ul></details>' if more else ""
    return f'<section class="alike"{f' id="{ident}"' if ident else ""}><h2>{esc(title)}</h2>\n<ul class="cards">\n{"\n".join(first)}\n</ul>{rest}</section>'


# ---- components and lab tools: everything made from rows ----


def models_of(page: Page) -> list[tuple[str, dict]]:
    """The models that name this page, each with its folder. Those of the page's own folder come first."""
    named = [(folder.name, row) for folder, row in model_rows() if row.get("page") == page_slug(ROOT / page.path)]
    return sorted(named, key=lambda item: item[0] != posixpath.basename(page.folder))


def picture_key(row: dict) -> str:
    return f"{section_of(row)}/{row['id']}"


def head_model(page: Page) -> tuple[str, dict]:
    """The model that the head of a component's or a lab tool's page shows, with its folder: the first one with a picture, or else the first one."""
    models = models_of(page)
    return next((model for model in models if site_pictures.find(picture_key(model[1]))), models[0])


@dataclass
class Product:
    """What one card shows: a model, or several versions of it."""

    folder: str
    rows: list[dict]

    @property
    def name(self) -> str:
        """The part of the names that all versions share before the first comma, such as "Raspberry Pi 5" of "Raspberry Pi 5, 4 GB"."""
        starts = {row["model"].partition(",")[0] for row in self.rows}
        return starts.pop() if len(self.rows) > 1 and len(starts) == 1 else self.rows[0]["model"]

    @property
    def price(self) -> dict | None:
        """The lowest one."""
        return min((row["price"] for row in self.rows if usd_of(row) is not None), key=lambda price: price["usd"], default=None)

    @property
    def usd(self) -> float | None:
        return self.price["usd"] if self.price else None


def usd_of(row: dict) -> float | None:
    usd = dig(row, "price", "usd")
    return None if is_empty(usd) else usd


@functools.cache
def products() -> list[Product]:
    """The cards of all components and lab tools. Models share one when they have the same picture (`same_as` in credits.yaml), page, maker and kind."""
    found: dict[tuple, Product] = {}
    for folder, row in model_rows():
        picture = site_pictures.find(picture_key(row))
        key = (row["kind"], row.get("maker"), row.get("page"), picture.key) if picture and row.get("page") else (row["id"],)
        found.setdefault(key, Product(folder.name, [])).rows.append(row)
    return list(found.values())


def host(address: str) -> str:
    return urllib.parse.urlsplit(address).netloc.removeprefix("www.")


def firm(address: str) -> str:
    """Whose site it is: "robotis" of shop-global.robotis.com and of robotis.us, "towerpro" of towerpro.com.tw."""
    return [part for part in host(address).split(".")[:-1] if part not in ("com", "co")][-1]


def on_marketplace(price: dict) -> bool:
    return price["at"] == "marketplace"


def outside(address: str, words: str) -> str:
    # without noreferrer: a maker may see that a visitor comes from here
    return f'<a href="{esc(address)}" rel="noopener">{esc(words)}</a>' if address else esc(words)


def maker_site(row: dict) -> str:
    about = makers().get(row.get("maker")) or {}
    return about.get("website") or about.get("shop") or ""


def maker_name(row: dict) -> str:
    return dig(makers(), row.get("maker"), "name") or "No single maker"


def way_to(row: dict, page: Page, pages: dict[str, Page]) -> str:
    """The address of a model: its page, and there its row in the table when the head shows another model. Without a page it is where its
    figures were read."""
    target = next((other for other in pages.values() if other.data.get("type") in ROW_PAGES and page_slug(ROOT / other.path) == row.get("page")), None)
    if not target:
        return row["docs"]
    return relative(page.address, target.address) + ("" if head_model(target)[1]["id"] == row["id"] else f"#{row['id']}")


def component_card(product: Product, page: Page, pages: dict[str, Page], in_sight: bool = False, in_list: bool = True, label: str = "", why: str = "") -> str:
    """A model, or several versions of one. A lab tool says its level above its name and when to take it. In a set the `label` names the tool
    that the model is a pick for, and `why` says what the set needs it for."""
    row, price = product.rows[0], product.price
    address = way_to(row, page, pages)
    versions = f"{len(product.rows)} versions, " if len(product.rows) > 1 else ""
    cost = f"{versions}{'from ' if versions else ''}<b>{dollars(price['usd'])}</b> <span class='whole'>on {price['as_of']}</span>{', marketplace' if on_marketplace(price) else ''}" if price else f"{versions}no price yet"
    leaves = f'\n<p class="leaves">No page here yet: leads to {esc(host(address))}</p>' if not row.get("page") else ""
    label = label or (esc(level_text(row)) if row.get("level") else "")
    level = f'<p class="level">{label}</p>\n' if label else ""
    when = f'\n<p class="when"><b>Take it when</b> {esc(row["when"])}</p>' if row.get("when") and not why else ""
    return (
        f'<li class="card"{f' id="{row["id"]}"' if in_list else ""}>{site_pictures.show(picture_key(row), product.folder, root_of(page), first=in_sight)}'
        f'<div class="say">{level}<h3><a href="{esc(address)}"{' rel="noopener"' if leaves else ""}>{esc(product.name)}</a></h3>\n'
        f'<p class="price">{cost}</p>\n'
        f'<p class="about">{esc(why or row["does"])}</p>{when}{leaves}\n'
        f'<p class="by"><span>By {outside(maker_site(row), maker_name(row))}</span></p></div></li>'
    )


def robots_with(row: dict) -> int:
    users = model_users()[row["id"]]
    return len(set(users.own + users.family))


def component_row(row: dict, folder: str, page: Page, pages: dict[str, Page]) -> str:
    """A model in the table of its folder. Where a component says how many robots use it, a lab tool says when to take it."""
    price, robots, address = row.get("price"), robots_with(row), way_to(row, page, pages)
    name = f'<a href="{esc(address)}"{"" if row.get("page") else ' rel="noopener"'}>{esc(row["model"])}</a>' + ("" if row.get("page") else small(f"leads to {host(address)}"))
    cost = f'{outside(price["url"], dollars(price["usd"]))}{small(f"{price['as_of']}, {host(price['url'])}{', marketplace' if on_marketplace(price) else ''}")}' if price else "—"
    giver = dig(fixed_words("figures_from"), row.get("figures_from"), "name")
    cells = [
        f'<span class="model">{thumb(row, folder, page)}<span>{name}</span></span>',
        outside(maker_site(row), maker_name(row)),
        esc(sentence_case(specs_line(row.get("specs") or {}))) or "—",
        cost,
        level_cell(row) if row.get("level") else f'<a href="{esc(address.partition("#")[0])}#used-by">{robots}</a>' if robots else "—",
        outside(row["docs"], str(row["checked"])) + small(giver and f"{giver} figures"),
    ]
    return "<tr>" + "".join(f"<td>{one}</td>" for one in cells) + "</tr>"


def level_cell(row: dict) -> str:
    return f"<b>{esc(level_text(row))}</b>{small(sentence_case(row['when']))}"


def thumb(row: dict, folder: str, page: Page) -> str:
    return site_pictures.show(picture_key(row), folder, root_of(page), copy="small")


def price_then_name(usd: float | None, name: str) -> tuple:
    return usd is None, usd or 0, name.lower()


def component_folder(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The list of a folder of components or lab tools: every card and row is written into the page, and components.js only hides and sorts."""
    folder = posixpath.basename(page.folder)
    cards = sorted((product for product in products() if product.folder == folder), key=lambda product: price_then_name(product.usd, product.name))
    card_of = {row["id"]: product.rows[0]["id"] for product in cards for row in product.rows}
    rows = sorted((row for product in cards for row in product.rows), key=lambda row: price_then_name(usd_of(row), row["model"]))
    names = {row["maker"]: maker_name(row) for row in rows if row.get("maker")}
    prices = [usd for row in rows if (usd := usd_of(row)) is not None]
    title, _, text = body.partition("</h1>")
    lead, *notes = re.findall(r"<p>.*?</p>", text.partition("<h2")[0], re.S)[:-1]  # the last one explains the tables of the Markdown
    of_tools = page.section[0] == "wiki/lab-tools"
    levels = {word: about["name"] for word, about in fixed_words("pick_levels").items() if any(row.get("level") == word for row in rows)}
    notes += [f"<p>{esc(FIGURES)} {esc(PRICES)}</p>"]
    notes += ["<p>" + " ".join(f"<b>{esc(fixed_words('pick_levels')[word]['name'])}</b> is {esc(fixed_words('pick_levels')[word]['about'])}." for word in levels) + "</p>"] if of_tools else [
        "<p>Versions of one model that look the same share a card, with the lowest of their prices. The number of robots is that of the whole family on a component’s page.</p>",
    ]
    here = folder_kinds(folder)
    entries = [
        {"card": card_of[row["id"]], "name": row["model"], "kind": row["kind"], "level": row.get("level") or "", "maker": row.get("maker") or "", "usd": usd_of(row), "robots": robots_with(row)}
        for row in rows
    ]
    return template("components.html").substitute(
        crumbs=crumbs(page, pages),
        title=f"{title}</h1>",
        lead=lead.removeprefix("<p>").removesuffix("</p>"),
        numbers=f"{counted(len(rows), 'model')} from {counted(len(names), 'maker')}" + (f", {dollars(min(prices))} to {dollars(max(prices))}" if prices else ""),
        models=len(rows),
        kinds="\n".join(f'<button type="button" data-choice="{kind}" aria-pressed="false">{esc(kind_name(kind))} <b>{len(found)}</b></button>' for kind, found in here.items()),
        steps=PRICE_STEPS,
        low=min(prices, default=1),
        high=max(prices, default=2),
        level=f'<label>Level <select name="level"><option value="">any</option>{options(levels)}</select></label>' if of_tools else "",
        used="" if of_tools else '<option value="used">most used</option>',
        last='<th style="--room:13em">Take it when</th>' if of_tools else "<th>Robots</th>",
        makers=options(dict(sorted(names.items(), key=lambda item: item[1].lower()))),
        cards="\n".join(component_card(product, page, pages, in_sight=place < 8) for place, product in enumerate(cards)),
        rows="\n".join(component_row(row, folder, page, pages) for row in rows),
        rest="\n".join(notes),
        data=embedded(entries),
        scripts=list_scripts(root_of(page), "components.js", versions),
    )


def folder_tiles(page: Page, words: str) -> str:
    """A tile for each folder of a section with rows. The names of the kinds keep the anchors of the old list of all models."""
    tiles = []
    for folder, about in fixed_words(words).items():
        here = folder_kinds(folder)
        if not here:
            continue
        links = ", ".join(f'<a id="{heading_slug(kind_name(kind))}" href="{folder}/index.html?kind={kind}">{esc(kind_name(kind))}</a>' for kind in here)
        picture = site_pictures.show(site_pictures.stands_for(words, folder), folder, root_of(page), copy="medium", first=True)
        tiles.append(
            f'<li id="{heading_slug(about["name"])}">{picture}<h2><a href="{folder}/index.html">{esc(about["name"])}</a></h2>\n'
            f"<p>{esc(sentence_case(about['about']))}</p>\n<p><b>{counted(sum(map(len, here.values())), 'model')}</b></p>\n<p>{links}</p></li>"
        )
    return f'<ul class="folders">\n{"\n".join(tiles)}\n</ul>\n'


def shelf_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """The page Components, or Lab Tools with its sets first: tiles in place of the tables of the Markdown, then its text."""
    title, _, text = body.partition("</h1>")
    lead, _, rest = text.partition("</p>")
    words = SHELVES[posixpath.basename(page.folder)].folders
    tiles = folder_tiles(page, words)
    made = 1  # tables that the script wrote into the Markdown: the tiles say the same
    if page.section[0] == "wiki/lab-tools" and ready_sets():
        made = 2
        tiles = f'<h2 class="over" id="sets">Sets for a job</h2>\n{set_tiles(page)}<h2 class="over" id="all-tools">All tools</h2>\n{tiles}'
    rest = rest.split("</table></div>", made)[-1]
    return (
        f'<header class="top">{crumbs(page, pages)}{title}</h1><p class="lead">{lead.partition("<p>")[2]}</p></header>\n{tiles}'
        f'<div class="read wide"><div class="text">{rest}</div></div>'
    )


# ---- sets of lab tools ----


def address_of_set(one: ToolSet) -> str:
    return rel(set_page(one)).replace("README.md", "index.html")


def lowest_sum(one: ToolSet) -> float:
    return min(sum_of(one.at(level)).usd for level in fixed_words("pick_levels"))


def set_tiles(page: Page) -> str:
    """Each set as a wide tile with the pictures of its tools side by side."""
    tiles = []
    for one in ready_sets():
        shown = "".join(site_pictures.show(picture_key(line.rows[0]), kinds()[line.rows[0]["kind"]]["folder"], root_of(page), copy="small", first=True) for line in one.lines)
        sums = " · ".join(f"{about['name']} <b>{dollars(sum_of(one.at(level)).usd)}</b>" for level, about in fixed_words("pick_levels").items())
        tiles.append(
            f'<li id="{one.ident}"><div class="together">{shown}</div><h2><a href="{relative(page.address, address_of_set(one))}">{esc(one.name)}</a></h2>\n'
            f"<p>{esc(one.about)}</p>\n<p>{counted(len(one.lines), 'tool')}: {esc(', '.join(line.name for line in one.lines))}</p>\n<p>{sums}</p></li>"
        )
    return f'<ul class="folders sets">\n{"\n".join(tiles)}\n</ul>\n'


def set_view(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A set: its tools at each level, with the sum. Three round buttons show one level at a time, without a script; at first it is the
    cheapest one."""
    one = next(one for one in ready_sets() if rel(set_page(one)) == page.path)
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    levels = fixed_words("pick_levels")
    buttons = "".join(
        f'<label><input type="radio" name="level" id="level-{level}"{" checked" if place == 0 else ""}>{esc(about["name"])} <b>{dollars(sum_of(one.at(level)).usd)}</b></label>'
        for place, (level, about) in enumerate(levels.items())
    )
    parts = []
    for level, about in levels.items():
        total = sum_of(one.at(level))
        cards = [
            component_card(Product(kinds()[row["kind"]]["folder"], [row]), page, pages, in_sight=level == next(iter(levels)) and place < 4, in_list=False, label=f"{esc(line.name)}{f': {esc(piece.lower())}' if (piece := piece_name(row)) else ''}", why=line.why)
            for place, line in enumerate(one.lines)
            for row in line.at(level)
        ]
        missing = f" {counted(total.without, 'tool')} without a price not counted." if total.without else ""
        parts.append(
            f'<section class="at-level" data-level="{level}" aria-label="{esc(about["name"])}">\n<p class="sum"><b>{dollars(total.usd)}</b> for {counted(len(cards), "thing")}, prices read <span class="whole">{total.days}</span>.{missing} '
            f'{esc(sentence_case(about["about"]))}.</p>\n<ul class="cards">\n{"\n".join(cards)}\n</ul></section>'
        )
    besides = f"<p><b>Not in the sum:</b> {esc(one.not_in_sum)}.</p>" if one.not_in_sum else ""
    rest = text.partition("</table></div>")[2]
    for _ in range(2 if one.not_in_sum else 1):  # the lines under the table stand here in a place of their own
        rest = first_paragraph(rest)[1]
    return (
        f'<div class="set"><header class="top">{crumbs(page, pages)}{title}{end}<p class="lead">{lead}</p>\n'
        f'<fieldset class="levels"><legend>How good shall it be?</legend>{buttons}</fieldset></header>\n{"\n".join(parts)}</div>\n'
        f'<div class="read wide"><div class="text"><h2 id="the-sum">The sum</h2>{besides}<p>{esc(SUMS)}</p>{rest}</div></div>'
    )


def true_size(row: dict) -> str:
    """The component or tool drawn to scale beside a bank card. Two or three sides are shown as length and width, a round one as its circle."""
    size = str(dig(row, "specs", "size_mm") or "")
    sides = [float(number) for number in re.findall(r"\d+(?:\.\d+)?", size)]
    if not sides:
        return ""
    is_round = size.startswith("Ø")
    if not is_round and len(sides) < 2:
        return ""
    wide, high = (sides[0], sides[0]) if is_round else sides[:2]
    card, card_high = BANK_CARD
    tall, left = max(card_high, high), card + 10
    scale = min(0.8, 260 / (left + wide), 150 / tall)  # pixels for a millimetre: a large one makes the card smaller
    shape = f'<circle cx="{left + wide / 2:g}" cy="{tall - high / 2:g}" r="{wide / 2:g}"/>' if is_round else f'<rect x="{left:g}" y="{tall - high:g}" width="{wide:g}" height="{high:g}" rx="2"/>'
    return (
        f'<div class="to-scale"><svg width="{(left + wide) * scale:.0f}" height="{tall * scale:.0f}" viewBox="0 0 {left + wide:g} {tall:g}" aria-hidden="true">'
        f'<rect class="card-size" y="{tall - card_high:g}" width="{card}" height="{card_high}" rx="4"/>{shape}</svg><p>{esc(spec_value(size))} mm,<br>beside a bank card</p></div>'
    )


def buy_button(row: dict) -> tuple[str, str, str]:
    """The way to the price of a model. It is no shop when the price was read in a report or in somebody's list."""
    price, about = row.get("price"), makers().get(row.get("maker")) or {}
    if not price:
        return "", "", ""
    own = {firm(about[key]) for key in ("website", "shop") if about.get(key)}
    is_shop = price["at"] == "distributor" or (price["at"] == "maker" and firm(price["url"]) in own)
    return price["url"], "Where to buy" if is_shop else "Where the price is from", "do light"


def with_thumbs(text: str, page: Page) -> str:
    """The first table row of each model gets a small picture, and the model's id, to which the lists lead."""
    left = {row["model"]: (folder, row) for folder, row in models_of(page)}

    def mark(match: re.Match) -> str:
        found = left.pop(html.unescape(re.sub(r"<[^>]+>", "", match[1])), None)
        if not found:
            return match[0]
        folder, row = found
        return f'<tr id="{row["id"]}">\n<td><span class="model">{thumb(row, folder, page)}<span>{match[1]}</span></span></td>'

    text = re.sub(r"<tr>\n<td>(.*?)</td>", mark, text)
    for _, row in models_of(page):  # a page named like its model: the id belongs to the row
        text = text.replace(f'<h1 id="{row["id"]}">', "<h1>")
    if left:
        raise SystemExit(f"{page.path}: no table row for {', '.join(left)}")
    return text


def similar_products(page: Page) -> list[Product]:
    """Up to four components or lab tools of the same kind with the nearest price, or else of the same folder. Each page is named once before one comes twice."""
    slug, usd = page_slug(ROOT / page.path), usd_of(head_model(page)[1])

    def distance(product: Product) -> tuple:
        far = math.inf if product.usd is None else 0 if usd is None else abs(math.log(product.usd / usd))
        return far, not site_pictures.find(picture_key(product.rows[0])), product.name.lower()

    others = sorted((product for product in products() if product.rows[0].get("page") != slug), key=distance)
    alike = [product for product in others if product.rows[0]["kind"] in as_list(page.data.get("kind"))]
    alike = alike or [product for product in others if product.folder == posixpath.basename(page.folder)]
    seen: Counter = Counter()
    turns = []
    for product in alike:
        turns.append(seen[product.rows[0].get("page")])
        seen[product.rows[0].get("page")] += 1
    return [product for _, product in sorted(zip(turns, alike), key=lambda item: item[0])][:4]


def component_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The page of a component or a lab tool: the picture and the true size of its first model, all models in a table, the robots that use it, and
    others of its kind."""
    models = [row for _, row in models_of(page)]
    folder, row = head_model(page)
    names = list(dict.fromkeys(maker_name(one) for one in models if one.get("maker")))
    by = f"{', '.join(names[:-1])} and {names[-1]}" if len(names) > 1 else "".join(names)
    site, (shop, words, look) = maker_site(row), buy_button(row)
    buttons = [(site, f"Visit {esc(maker_name(row))}" if len(names) > 1 else "Visit the maker", "do"), (shop, words, look)]
    credit = site_pictures.credit_line(picture_key(row))
    if len(models) > 1 and site_pictures.find(picture_key(row)):
        credit = f"{esc(row['model'])}. {credit}"

    slugs = {page_slug(ROOT / page.path), *(one["id"] for one in models)}
    robots = [robot for robot in robot_pages(pages) if slugs & strings_in(robot.data.get("stack"))]
    robots.sort(key=lambda robot: (not picture_of(robot), *price_then_name(dig(robot.data, "cost", "usd"), robot_name(robot))))
    way = relative(page.address, "wiki/robots/index.html").removesuffix("index.html")
    cards = [robot_card(robot, root_of(page), in_list=False, way=way) for robot in robots]
    others = similar_products(page)
    title = "Others of the same kind" if others and others[0].rows[0]["kind"] in as_list(page.data.get("kind")) else f"Others in {folders()[folder]['name']}" if row.get("level") else f"Other {folders()[folder]['name'].lower()}"
    ends = row_of_cards(f"{counted(len(robots), 'robot')} that use{'s' if len(robots) == 1 else ''} it", cards, "used-by", f"Show {len(robots) - ROBOTS_SHOWN} more") if robots else ""
    ends += row_of_cards(title, [component_card(product, page, pages, in_list=False) for product in others]) if others else ""
    return thing_page(page, with_case_facts(with_thumbs(body, page), models), pages, picture_key(row), folder, by, buttons, [], credit, ends, "Is this your product?", true_size(row), shapes=site_pictures.shapes(models, row, root_of(page), stage_scripts(versions)))


# ---- the lists of text pages ----


def listed_pages(section: str, pages: dict[str, Page]) -> list[Page]:
    """The pages that the list of a section names: of a skill only its SKILL.md."""
    if section == "playbooks":
        return [page for _, page in in_series("playbook", pages)]
    own = [page for path, page in pages.items() if path.startswith(f"{section}/") and not page.is_list and (section != "skills" or page.is_skill)]
    return sorted(own, key=lambda page: page.title.lower())


def one_line(page: Page) -> str:
    """What the list says of a page: the question of a guide, what is true at the end of a playbook, the first words of a skill's description, else the start of the summary."""
    if page.is_skill:
        return plain(headline(page.data["description"]))
    return str(page.data.get("question") or page.data.get("done") or in_short(plain(str(page.data.get("scope") or page.summary))))


def by_group(section: str, own: list[Page], pages: dict[str, Page]) -> list[tuple[str, str, list[Page]]]:
    """The entries of a list in groups: (anchor, name, pages). They are those of the section's README, or of guide-groups.yaml. A section
    without groups is one group without a name."""
    if section == "wiki/guides":
        chosen = load_yaml(LOOK / "guide-groups.yaml")
        places = {page.path: guide_group(page, chosen, pages) for page in own}
        parts = [(group["id"], group["name"], [page for page in own if places[page.path] == group["id"]]) for group in chosen]
    else:
        parts = [(group.anchor, group.name, [page for page in own if page.path.startswith(f"{section}/{group.start}")]) for group in groups(section, pages)]
        if not parts:
            return [("all", "", own)]
    if sum(len(part) for _, _, part in parts) != len(own):
        raise SystemExit(f"{section}/README.md: its table of groups leaves out a page")
    return [part for part in parts if part[2]]


def guide_group(page: Page, chosen: list[dict], pages: dict[str, Page]) -> str:
    where = Counter(found.page.section[0] for option in page.data.get("options") or [] if (found := option_of(option, pages)))
    for group in chosen:
        if page_slug(ROOT / page.path) in (group.get("pages") or []):
            return group["id"]
        sections = group.get("options_in") or []
        if where and 2 * sum(where[section] for section in sections) > where.total():
            return group["id"]
        if not where and set(group.get("tags") or []) & set(page.data.get("tags") or []):
            return group["id"]
    return chosen[-1]["id"]


def entry_picture(page: Page, pages: dict[str, Page]) -> str:
    """The name of the small picture of an entry: its own, or for a guide that of the first option that has one."""
    options = [found for option in page.data.get("options") or [] if (found := option_of(option, pages))]
    return picture_of(page) or next((found.picture for found in options if site_pictures.find(found.picture)), "")


def entry(page: Page, base: Page, picture: str) -> str:
    words = [fixed_words("tags")[tag]["name"] for tag in page.data.get("tags") or [] if tag in fixed_words("tags")] + (page.data.get("keywords") or [])
    shown = site_pictures.show(picture, "", root_of(base), copy="small") if picture else ""
    number = f"{[*fixed_words('playbook_stages')].index(page_slug(ROOT / page.path)) + 1}. " if page.data.get("type") == "playbook" else ""
    return f'<li data-words="{esc(" ".join(map(str, words)))}">{shown}<div><a href="{relative(base.address, page.address)}">{number}{esc(page.title)}</a><p>{esc(one_line(page))}</p></div></li>'


def names_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The list of a section of text pages: name and one line in two columns, by group. The table of the Markdown is the second view, and
    names.js filters both."""
    section = page.folder
    own = listed_pages(section, pages)
    title, end, text = with_groups(body, groups(section, pages)).partition("</h1>")
    lead, text = first_paragraph(text)
    table = next((found[0] for found in TABLE.finditer(text) if all(f'<td><a href="{relative(page.address, one.address)}">' in found[0] for one in own)), "")
    before, _, after = text.partition(table) if table else (text, "", "")
    before = re.sub(r"(<h2[^>]*>)[^<]*(</h2>\s*(?:<p>(?:(?!</p>).)*</p>\s*)?)$", r"\1How to read this list\2", before, flags=re.S)  # it stood over the table
    rest = (before + after).strip()

    parts = by_group(section, own, pages)
    blocks = []
    for anchor, name, here in parts:
        pictures = {one.path: entry_picture(one, pages) for one in here}
        shown = " with-pictures" if 2 * sum(map(bool, pictures.values())) >= len(here) else ""
        items = "\n".join(entry(one, page, pictures[one.path] if shown else "") for one in here)
        heading = f"<h2>{esc(name)}</h2>" if name else '<h2 class="unseen">All of them</h2>'
        blocks.append(f'<section id="{anchor}">{heading}\n<ul class="lines{shown}">\n{items}\n</ul></section>')

    noun = {"wiki/guides": "guide", "skills": "skill", "wiki/applications": "area", "wiki/concepts": "concept", "playbooks": "stage"}.get(section, "page")
    field = '<label class="word">Filter by a word <input type="search" name="find" autocomplete="off" spellcheck="false"></label>\n' if len(own) >= FILTER_FROM else ""
    size = counted(len(own), noun)
    filters = (
        f'<form class="filters" aria-label="Filter the list"><div class="found">{field}<p role="status" data-all="{size}">{size}</p>\n'
        '<div class="views" role="group" aria-label="Show as"><button type="button" data-view="list" aria-pressed="true">List</button>'
        '<button type="button" data-view="table" aria-pressed="false">Table</button></div></div></form>'
    )
    links = "".join(f'<a href="#{anchor}">{esc(name)} <b>{len(here)}</b></a>' for anchor, name, here in parts)
    return template("names.html").substitute(
        crumbs=crumbs(page, pages),
        title=title + end,
        lead=f'<p class="lead">{lead}</p>',
        jump=software_groups(page, pages) if section == "wiki/software" else f'<nav class="jump" aria-label="Groups of this list">{links}</nav>' if len(parts) > 2 else "",
        filters=filters if table else "",
        to_table='<p class="to-table"><a href="#table">The same list as a table, with all its columns</a></p>' if table else "",
        groups="\n".join(blocks),
        none='<div class="none" hidden><p>No entry has these words.</p><button type="button" class="do">Show all again</button></div>' if table else "",
        table=f'<section class="in-table wide" id="table" aria-label="The list as a table">{table}</section>' if table else "",
        rest=f'<div class="read wide"><div class="text">{rest}</div></div>' if rest else "",
        scripts=f'<script src="{root_of(page)}names.js?{versions["names.js"]}" defer></script>' if table else "",
    )


def software_groups(page: Page, pages: dict[str, Page]) -> str:
    """Over the list of programs: its groups with names that people know, and those of Robot Learning, which the bar puts beside them."""
    learning = pages["wiki/robot-learning/README.md"]
    return (
        f'<div class="band head-lines"><h2 class="unseen">Groups</h2><ul class="entries four">\n{known_lines("wiki/software", page, pages)}\n</ul>\n'
        f'<h2><a href="{relative(page.address, learning.address)}">{esc(learning.title)}</a></h2><ul class="entries four">\n{known_lines("wiki/robot-learning", page, pages)}\n</ul></div>'
    )


def sections_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """All sections: a tile for each, then the text of the Markdown."""
    about = {folder: (holds, find) for folder, holds, find in SECTION_ROW.findall(pages["README.md"].body)}
    pictures = site_pictures.tiles()["sections"]
    tiles = "\n".join(
        f'<li>{site_pictures.show(pictures.get(folder, ""), folder, root_of(page), copy="medium", first=True)}'
        f'<h2><a href="{relative(page.address, folder + "/index.html")}">{name}</a></h2>\n'
        f"<p>{esc(sentence_case(plain(about[folder][1])))}</p>\n<p><b>{esc(about[folder][0])}</b></p></li>"
        for folder, name in SECTIONS
        if folder in about and f"{folder}/README.md" in pages
    )
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    return (
        f'<header class="top">{title}{end}<p class="lead">{lead}</p></header>\n<ul class="folders">\n{tiles}\n</ul>\n'
        f'<div class="read wide"><div class="text">{text}</div></div>'
    )


# ---- guides ----


@dataclass
class Option:
    """Something that a guide compares and that has a page here."""

    page: Page
    name: str
    price: str  # its HTML
    picture: str  # its name in pictures/credits.yaml
    kind: str  # whose outline stands there without a picture


def option_of(option: str, pages: dict[str, Page]) -> Option | None:
    """What a word in the `options` of a guide names: a page by its slug, or a model by its id or its maker and name."""
    page = by_slug(option, pages)
    if page and page.data["type"] == "robot":
        price, kind = robot_price(page)
        return Option(page, robot_name(page), f"<b>{esc(price)}</b> {esc(kind)}" if price else "no public price", f"robots/{option}", page.data["types"][0])
    if page and page.data["type"] in ROW_PAGES:
        models = [row for _, row in models_of(page)]
        main = [row for row in models if row["kind"] == as_list(page.data["kind"])[0]]  # without the parts that belong to it
        named = [row for row in main if row["model"].startswith(page.title)]  # a Pi Zero is no Raspberry Pi 5
        price = price_range(named or main) or price_range(models)
        return Option(page, page.title, f"<b>{price}</b>" if price else "no price yet", picture_of(page), posixpath.basename(page.folder))
    if page:
        return Option(page, page.title, esc(page.data.get("kind") or ""), picture_of(page), "")
    for folder, row in model_rows():
        if row.get("page") and option.lower() in (row["id"], f"{maker_name(row)} {row['model']}".lower()):
            price = price_range([row])
            return Option(by_slug(row["page"], pages), row["model"], f"<b>{price}</b>" if price else "no price yet", picture_key(row), folder.name)
    return None


def option_card(option: Option, page: Page) -> str:
    shown = site_pictures.show(option.picture, option.kind, root_of(page), copy="medium") if option.kind or option.picture else ""
    return f'<li>{shown}<a href="{relative(page.address, option.page.address)}">{esc(option.name)}</a><span>{option.price}</span></li>'


def by_slug(slug: str, pages: dict[str, Page]) -> Page | None:
    return next((page for path, page in pages.items() if page.data.get("type") in ("robot", "tool", *ROW_PAGES) and page_slug(ROOT / path) == slug), None)


def options_compared(page: Page, pages: dict[str, Page]) -> str:
    """The options of a guide that have a page here as small cards, or "". Programs have no picture yet and stand in a row of their own."""
    named = {str(option): option_of(str(option), pages) for option in page.data.get("options") or []}
    found = [option for option in named.values() if option]
    if not found:
        return ""

    things = [option for option in found if option.kind or option.picture]
    programs = [option for option in found if option not in things]
    rows = [f'<ul class="options{look}">\n{"\n".join(option_card(option, page) for option in part)}\n</ul>' for look, part in (("", things), (" plain", programs)) if part]
    others = [option.replace("-", " ") if KEBAB.fullmatch(option) else option for option, own in named.items() if not own]
    also = f'<p>Also compared, without a page here: {esc(", ".join(others))}.</p>' if others else ""
    return f'<h2 id="options">{options_heading(page)}</h2>\n{"\n".join(rows)}\n{also}\n'


def options_heading(page: Page) -> str:
    return "The robot and its main parts" if ROOT / page.path in parts_lists() else "What it compares"


def guide_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A guide: its short answer first, then the options it compares, then the rest of its text."""
    title, end, text = body.partition("</h1>")
    entries = main_headings(page)
    heads = [match.start() for match in re.finditer(r'(?:<section class="traps">\s*)?<h2 ', text)]
    answer, place = "", heads[0]
    if entries[0][0] == "short-answer":
        place = heads[1]
    else:
        answer = f'<h2 id="short-answer">Short answer</h2>\n<p>{esc(page.data["recommendation"])}</p>\n'
        entries.insert(0, ("short-answer", "Short answer"))
    if options := options_compared(page, pages):
        entries.insert(1, ("options", options_heading(page)))
    return article(page, title + end + text[:place] + answer + options + text[place:], pages, entries=entries)


# ---- education: the path, its stages and the courses ----


def in_series(kind: str, pages: dict[str, Page]) -> list[tuple[str, Page]]:
    """The written pages of a series, such as the stages, each with its word and in the order of the list of words."""
    return [(word, pages[rel(SERIES[kind].path(word))]) for word in series_pages(kind)]


def between(text: str, ident: str, made: str) -> str:
    """The text with `made` in place of what stands under the heading with this id, up to the next heading of its level."""
    start = text.index(f'<h2 id="{ident}">')
    after = text.index("</h2>", start) + len("</h2>")
    end = re.compile(r'(?:<section class="traps">\s*)?<h2 |$').search(text, after).start()
    return f"{text[:after]}\n{made}\n{text[end:]}"


def small_card(name: str, page: Page, pages: dict[str, Page]) -> str:
    """A page that a stage needs, as the small cards of a guide show it: a robot, a component, or a set of lab tools with its lowest sum."""
    file = rel(page_file(name))
    one_set = next((one for one in ready_sets() if rel(set_page(one)) == file), None)
    if one_set:
        option = Option(pages[file], one_set.name, f"tools from <b>{dollars(lowest_sum(one_set))}</b>", picture_key(one_set.lines[0].rows[0]), "")
    else:
        option = option_of(page_slug(ROOT / file), pages) or Option(pages[file], pages[file].title, "", picture_of(pages[file]), "")
    return option_card(option, page)


def course_entry(row: dict, page: Page, ident: bool = False, label: str = "") -> str:
    """A course as a line of a list: its small picture or the shape of its kind, what it teaches, when to take it, and what to know before."""
    kind, *facts = course_facts(row)
    needs = f" Know before: {esc(', '.join(row['needs']))}." if row.get("needs") else ""
    note = f'\n<p class="note">{esc(row["note"])}.</p>' if row.get("note") else ""
    chips = "".join(f'<li>{esc(sentence_case(fact))}</li>' for fact in facts)
    return (
        f'<li class="entry"{f' id="{row["id"]}"' if ident else ""}>{site_pictures.show(f"courses/{row['id']}", row["kind"], root_of(page), copy="small")}<div>'
        f'<p class="label">{esc(label or kind)}{f", {esc(row["by"])}" if not label else f": {esc(kind.lower())}, {esc(row["by"])}"}</p>\n<h3>{outside(row["url"], row["name"])}</h3>\n'
        f'<p>{esc(row["teaches"])}.</p>\n<p class="when"><b>Take it when</b> {esc(row["when"])}.{needs}</p>\n<ul class="chips">{chips}</ul>{note}</div></li>'
    )


def stage_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A stage of the path: its picks as cards of a list, what to build with pictures, and the stages before and after it."""
    stage = page_slug(ROOT / page.path)
    picks = [course_by(ident) for ident in page.data["picks"]]
    labels = ["Start with this one", *["Then, or instead"] * (len(picks) - 1)]
    others = len(courses_of(stage)) - len(picks)
    more = f'<p><a href="courses/index.html?stage={stage}">{counted(others, "more course")} for this stage</a></p>' if others else ""
    body = between(body, "learn-it-from", f'<ul class="entries">\n{"\n".join(course_entry(row, page, label=label) for row, label in zip(picks, labels))}\n</ul>{more}')
    cards = "\n".join(small_card(name, page, pages) for name in page.data["build_with"])
    body = re.sub(r'(<h2 id="build-this">.*?</h2>)', lambda found: f'{found[1]}\n<p class="goal">{esc(page.data["build"])}.</p>\n<ul class="options">\n{cards}\n</ul>', body, count=1)
    return article(page, body, pages) + beside_it(stage, page)


def beside_it(stage: str, page: Page) -> str:
    """The way to the stage before and to the one after. One without a page has no link."""
    stages, written = list(fixed_words("stages")), series_pages("stage")
    place = stages.index(stage)

    def way(other: int, words: str) -> str:
        if not 0 <= other < len(stages):
            return "<span></span>"
        name = f"{other + 1}. {fixed_words('stages')[stages[other]]['name']}"
        return f'<a href="{stages[other]}.html"><span>{words}</span> {name}</a>' if stages[other] in written else f"<p><span>{words}</span> {name}</p>"

    return f'<nav class="turn" aria-label="The stages beside it">{way(place - 1, "Before")}{way(place + 1, "Next")}</nav>'


def education_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """Education: where to begin, the stages as a path with pictures, the ways through it side by side, and then the text."""
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    begin = text[: text.index("<h2")].strip()  # where somebody who knows nothing yet begins
    written = dict(in_series("stage", pages))
    steps = []
    for number, (stage, about) in enumerate(fixed_words("stages").items(), 1):
        own, row = written.get(stage), next(iter(courses_of(stage)), None)
        picture = site_pictures.show(site_pictures.stands_for("stages", stage), "", root_of(page), copy="medium", first=number < 5)
        name = f'<a href="{stage}.html">{esc(about["name"])}</a>' if own else esc(about["name"])
        learn = f"<p><b>Learn:</b> {outside(row['url'], row['name'])}, {esc(course_price(row).lower())}</p>" if row else ""
        build = f"<p><b>Build:</b> {esc(own.data['build'])}</p>" if own else '<p class="open">Its page is not written yet</p>'
        steps.append(f'<li id="stage-{stage}"{"" if own else " class=\"unwritten\""}>{picture}<h3><i>{number}</i> {name}</h3>\n<p>{esc(sentence_case(about["about"]))}</p>\n{learn}{build}</li>')

    def stop(stage: str) -> str:
        name = esc(fixed_words("stages")[stage]["name"])
        return f'<a href="{stage}.html">{name}</a>' if stage in written else f"<b>{name}</b>"

    blocks = []
    builds = re.findall(r"<p><strong>Then build:</strong> .*?</p>", text, re.S)  # one for each way, with its links
    for way, build in zip(ways(), builds, strict=True):
        taken = "\n".join(f"<li>{stop(step['stage'])} <span>{esc(step['how'])}</span></li>" for step in way["take"])
        left_out = "".join(f"<li><b>{esc(fixed_words('stages')[stage]['name'])}:</b> {esc(why)}</li>" for stage, why in way["skip"].items())
        own = f' <a href="{relative(page.address, pages[rel(page_file(way["page"]))].address)}">{esc(way_page(way))}</a> has the steps.' if way.get("page") else ""
        blocks.append(f'<section id="{way["id"]}"><h3>{esc(way["name"])}</h3>\n<p>{esc(way["about"])}.{own}</p>\n<ol>\n{taken}\n</ol>\n<details><summary>Skip {counted(len(way["skip"]), "stage")}</summary><ul>{left_out}</ul></details>\n{build}</section>')
    rest = text[text.index("<h2", text.index(builds[-1])) :]  # the parts below the ways
    links = "".join(f'<a href="#{way["id"]}">{esc(way["name"])}</a>' for way in ways())
    return (
        f'<header class="top">{title}{end}<p class="lead">{lead}</p>\n<div class="begin">{begin}</div>\n<p class="maker"><a class="do" href="courses/index.html">All {len(courses())} courses</a></p></header>\n'
        f'<nav class="jump ask-way" aria-label="Ways through the path"><span>Who are you?</span>{links}</nav>\n'
        f'<h2 class="over" id="the-path">The path</h2>\n<ol class="folders path">\n{"\n".join(steps)}\n</ol>\n'
        f'<h2 class="over" id="ways-through-it">Ways through it</h2>\n<p class="under">Take the stages in the order of your way. Nobody needs all of them.</p>\n<div class="ways-through">\n{"\n".join(blocks)}\n</div>\n'
        f'<div class="read wide"><div class="text">{rest}</div></div>'
    )


def courses_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """All courses: every entry and row is written into the page, and courses.js only hides and sorts."""
    title, _, text = body.partition("</h1>")
    lead, _ = first_paragraph(text)
    stages, levels = list(fixed_words("stages")), list(fixed_words("course_levels"))
    rows = [row for stage in stages for row in courses_of(stage) if row["stage"][0] == stage]
    sizes = {stage: sum(stage in row["stage"] for row in rows) for stage in stages}

    def chosen(words: str, field: str) -> str:
        return options({word: about["name"] for word, about in fixed_words(words).items() if any(row[field] == word for row in rows)})

    def line(row: dict) -> str:
        cells = [
            f'{outside(row["url"], row["name"])}{small(row["by"])}',
            esc(", ".join(fixed_words("stages")[stage]["name"] for stage in row["stage"])),
            fixed_words("course_kinds")[row["kind"]]["name"],
            fixed_words("course_levels")[row["level"]]["name"],
            esc(row["teaches"]) + small(f"Take it when {row['when']}"),
            esc(", ".join(row.get("needs") or [])) or "—",
            esc(course_robot(row)),
            esc(course_price(row)),
            str(row.get("year") or "—"),
            str(row.get("hours") or "—"),
            f'<span class="whole">{row["checked"]}</span>',
        ]
        return "<tr>" + "".join(f"<td>{one}</td>" for one in cells) + "</tr>"

    return template("courses.html").substitute(
        crumbs=crumbs(page, pages),
        title=f"{title}</h1>",
        lead=lead,
        courses=len(rows),
        stages="\n".join(f'<button type="button" data-choice="{stage}" aria-pressed="false">{esc(fixed_words("stages")[stage]["name"])} <b>{sizes[stage]}</b></button>' for stage in stages if sizes[stage]),
        kinds=chosen("course_kinds", "kind"),
        levels=chosen("course_levels", "level"),
        entries="\n".join(course_entry(row, page, ident=True) for row in rows),
        rows="\n".join(map(line, rows)),
        data=embedded(
            [
                {"id": row["id"], "name": row["name"], "stages": row["stage"], "kind": row["kind"], "level": row["level"], "hard": levels.index(row["level"]), "free": row["price"] != "paid", "robot": row["robot"] not in ("none", "simulated"), "year": row.get("year") or 0}
                for row in rows
            ]
        ),
        scripts=list_scripts(root_of(page), "courses.js", versions),
    )


# ---- papers ----


def paper_picture(row: dict) -> str:
    """The name of a paper's picture: its own, or that of the first page it belongs to."""
    own = [f"papers/{row['id']}"]
    for name in row.get("pages") or []:
        own += [f"robots/{posixpath.basename(name)}", f"programs/{posixpath.basename(name)}"]
    return next(filter(site_pictures.find, own), "")


def paper_in_short(row: dict, page: Page, topic: str) -> str:
    """The first paper of a topic on the page of all papers: its idea, which leads to the whole entry, and when to use it."""
    return (
        f'<li class="entry">{site_pictures.show(paper_picture(row), "paper", root_of(page), copy="small")}<div>'
        f'<p class="label">{esc(fixed_words("paper_topics")[topic]["name"])}: {esc(row["name"])}, {row["year"]}</p>\n<h3><a href="{topic}.html#{paper_anchor(row)}">{esc(row["idea"])}</a></h3>\n'
        f'<p class="when"><b>Use it when</b> {esc(row["when"])}.</p></div></li>'
    )


def paper_entry(row: dict, page: Page, pages: dict[str, Page], first: bool) -> str:
    """A paper as a line of a list. Its idea is the heading, because a builder looks for an idea and not for a title."""
    idea = esc(row["idea"])
    care = f'\n<p class="care-line"><b>Care:</b> {esc(row["care"])}.</p>' if row.get("care") else ""
    terms = {key: "no licence" if value == "none" else str(value) for key, value in (row.get("license") or {}).items()}
    names = {"paper": "Read the paper", "code": "Code", "hardware": "Drawings and parts", "site": "Site"}
    links = "".join(f'<li>{outside(row["links"][key], name)}{f" <span>{esc(terms[key])}</span>" if terms.get(key) else ""}</li>' for key, name in names.items() if row["links"].get(key))
    links += f"<li>Weights <span>{esc(terms['weights'])}</span></li>" if terms.get("weights") else ""
    files = [rel(page_file(name)) for name in row.get("pages") or []]
    here = ", ".join(f'<a href="{relative(page.address, pages[file].address)}">{esc(short_name(ROOT / file, pages[file].data))}</a>' for file in files)
    proof = fixed_words("shown_on")[row["shown_on"]]["name"]
    return (
        f'<li class="entry" id="{paper_anchor(row)}">{site_pictures.show(paper_picture(row), "paper", root_of(page), copy="small")}<div>'
        f'<p class="label">{"Read first: " if first else ""}{esc(row["name"])}</p>\n<h3>{idea}</h3>\n'
        f'<p class="when"><b>Use it when</b> {esc(row["when"])}.</p>{care}\n'
        f'<p class="note"><cite>{esc(row["title"])}</cite>, {esc(row["by"])}, {row["year"]}. Shown {proof[0].lower()}{proof[1:]}. Checked on <span class="whole">{row["checked"]}</span>.</p>\n'
        f'<ul class="ship">{links}</ul>{f'<p class="note">In this wiki: {here}</p>' if here else ""}</div></li>'
    )


def topic_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A topic of the papers: its text, with the papers as a list whose headings are the ideas."""
    topic, picks = page_slug(ROOT / page.path), page.data["picks"]
    entries = "\n".join(paper_entry(row, page, pages, row["id"] in picks) for row in topic_papers(topic))
    return article(page, between(body, "the-papers", f'<ul class="entries">\n{entries}\n</ul>'), pages)


def papers_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """Papers: the topics as tiles with their question, the one paper to read first in each, and then the text."""
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    written = dict(in_series("paper-topic", pages))
    tiles = "\n".join(
        f'<li>{picture}<h2><a href="{topic}.html">{esc(own.title)}</a></h2>\n<p>{esc(fixed_words("paper_topics")[topic]["about"])}</p>\n<p><b>{counted(len(topic_papers(topic)), "paper")}</b></p></li>'
        for topic, own in written.items()
        for picture in [site_pictures.show(site_pictures.stands_for("paper_topics", topic), "paper", root_of(page), copy="medium", first=True)]
    )
    first = "\n".join(paper_in_short(row, page, topic) for topic in written for row in topic_papers(topic)[:1])
    waiting = [about["name"].lower() for topic, about in fixed_words("paper_topics").items() if topic not in written]
    later = f'<p class="under">Not written yet: {esc(", ".join(waiting))}.</p>\n' if waiting else ""
    rest = text[text.index('<h2 id="how-this-list-is-kept">') :]
    return (
        f'<header class="top">{title}{end}<p class="lead">{lead}</p></header>\n<h2 class="over" id="topics">What do you want to know?</h2>\n<ul class="folders topics">\n{tiles}\n</ul>\n{later}'
        f'<h2 class="over" id="begin-with-these">Begin with these</h2>\n<p class="under">The one to read first in each topic.</p>\n<ul class="cards entries">\n{first}\n</ul>\n<div class="read wide"><div class="text">{rest}</div></div>'
    )


# ---- concepts and their calculators ----


def concept_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """A concept. One with a calculator gets fields for the reader's own numbers above its mathematics. Two that go opposite ways stand below each other."""
    files = as_list(page.data.get("calculator"))
    if not files:
        return article(page, body, pages)
    place = body.index('<h2 id="the-math">')
    entries = main_headings(page)
    entries.insert([slug for slug, _ in entries].index("the-math"), ("calculator", "Try your own numbers"))
    forms = "".join(calculator_form(page, file, at, len(files), versions) for at, file in enumerate(files))
    loads = f'<script type="module" src="{root_of(page)}calculator.js?{versions["calculator.js"]}"></script>\n'
    return article(page, body[:place] + forms + loads + body[place:], pages, entries=entries)


def calculator_form(page: Page, file: str, at: int, count: int, versions: dict[str, str]) -> str:
    """The fields of a calculator with the numbers of its first example on the page, and its results. calculator.js computes them anew."""
    script = load_calculator(ROOT / file)
    import calculator  # tools/calc/calculator.py, which load_calculator has made known

    words = re.search(rf"^python {re.escape(file)}([^\n]*)", page.body, re.M)[1].split()
    values, found = calculator.results(script, calculator.given_in(script, words)[0])

    def one_field(one) -> str:
        if one.choices:
            choices = "".join(f"<option{' selected' if word == values[one.name] else ''}>{esc(word)}</option>" for word in one.choices)
            field = f'<select name="{one.name}">{choices}</select>'
        else:
            whole = ' data-whole="yes"' if one.whole else ""
            field = f'<input type="text" inputmode="{"text" if one.low < 0 else "decimal"}" autocomplete="off" name="{one.name}" value="{values[one.name]:g}" data-min="{one.low:g}" data-max="{one.high:g}" data-unit="{esc(one.unit)}"{whole} required>'
        return f'<label><b>{esc(sentence_case(one.label))}</b><span class="with-unit">{field}<i>{esc(one.unit)}</i></span><small>{esc(sentence_case(one.help))}</small></label>'

    def one_result(one) -> str:
        value = found[one.name]
        places = f' data-places="{one.places}"' if one.places is not None else ""
        hidden = " hidden" if isinstance(value, str) else ""
        return f'<div><dt>{esc(sentence_case(one.label))}</dt><dd><output name="{one.name}"{places}>{calculator.shown(value, one.places)}</output> <span{hidden}>{esc(one.unit)}</span><small>{esc(sentence_case(one.help))}</small></dd></div>'

    fields = "\n".join(map(one_field, script.INPUTS))
    results = "\n".join(map(one_result, script.OUTPUTS))
    root, name = root_of(page), f"calc/{posixpath.basename(file)[:-3]}.js"
    slug = f"calculator-{at + 1}" if at else "calculator"
    title = f"{sentence_case(script.__name__.replace('_', ' '))}: try your own numbers" if count > 1 else "Try your own numbers"
    return (
        f'<section class="try" aria-labelledby="{slug}"><h2 id="{slug}">{esc(title)}</h2>\n<form class="calc" data-script="{root}{name}?{versions[name]}" novalidate>\n<div class="fields">\n{fields}\n</div>\n'
        f'<div class="answers"><dl>\n{results}\n</dl>\n<p class="wrong" role="status"></p><button type="reset">Back to the example</button></div></form>\n{curve_of(script)}'
        f'<p class="note">The same formula as <a href="{on_github(file)}">{posixpath.basename(file)}</a>, which an AI agent can run.</p></section>\n'
    )


def curve_of(script) -> str:
    """The empty drawing of a calculator that has a curve, with the names of its lines. calculator.js fills it."""
    if not hasattr(script, "CURVE"):
        return ""
    curve = script.CURVE
    names = "".join(f'<li class="line-{at}">{esc(sentence_case(line))}</li>' for at, line in enumerate(curve.lines, 1))
    what = f"{sentence_case(curve.up)} ({curve.up_unit}) over {curve.across} ({curve.across_unit})"
    return f'<figure class="curve"><figcaption>{esc(what)}<ul>{names}</ul></figcaption><svg viewBox="0 0 640 270" role="img" aria-label="{esc(what)}. The results above say the same in numbers."></svg></figure>\n'


# ---- skills ----


def parts_of_description(description: str) -> tuple[str, str, str]:
    """What a skill is for, what it covers, and when to use it, from the text that its agent reads."""
    text = " ".join(description.replace("`", "").split())
    when = WHEN.search(text)
    what = text[: when.start()].strip() if when else text
    for match in re.finditer(r" - |: |; |\. ", what):
        before = what[: match.start()]
        if before.count("(") == before.count(")"):
            return before, what[match.end() :], text[when.end() :] if when else ""
    return what.rstrip("."), "", text[when.end() :] if when else ""


def skill_files(page: Page) -> list[tuple[str, str, str]]:
    """The other files of a skill: (its path in the folder, its place, what it is)."""
    folder = ROOT / page.folder
    files = sorted(path for path in folder.rglob("*") if path.is_file() and path != ROOT / page.path and not SKIP_DIRS & set(path.parts))
    return [(path.relative_to(folder).as_posix(), rel(path), first_line(path)) for path in files]


def first_line(path) -> str:
    """The title of a Markdown file, or the first sentence of what a Python script says of itself."""
    if path.suffix == ".md":
        heading = re.search(r"^# (.+)$", read_text(path), re.M)
        return plain(heading[1]) if heading else ""
    if path.suffix == ".py":
        text = " ".join((ast.get_docstring(ast.parse(read_text(path))) or "").partition("\n\n")[0].split())
        return re.split(r"(?<=[a-z0-9)`])\.(?= [A-Z])", text, maxsplit=1)[0].rstrip(".")
    return ""


def skill_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A skill: what it is for and when to use it in the head, then its text, and at the end its other files."""
    purpose, covers, when = parts_of_description(str(page.data["description"]))
    rows = [("Use it", esc(when)), ("It covers", esc(covers)), ("Its name", f"<code>{esc(page.title)}</code>")]
    brief = "".join(f"<div><dt>{label}</dt><dd>{value}</dd></div>" for label, value in rows if value)
    install = relative(page.address, ABOUT) + "#use-it"
    under = f'<p class="lead">{esc(purpose)}.</p><dl class="brief">{brief}</dl><p class="maker"><a class="do" href="{install}">Install the skills</a></p>'
    entries, files = main_headings(page), skill_files(page)
    if files:
        items = "\n".join(
            f'<li><a href="{html_link(page, name, pages)}">{esc(name)}</a>{f"<p>{esc(about)}</p>" if about else ""}</li>' for name, _, about in files
        )
        body += f'<h2 id="files">Its other files</h2>\n<ul class="files">\n{items}\n</ul>\n'
        entries.append(("files", "Its other files"))
    return article(page, body, pages, under, entries)


# ---- Build with AI ----


def job_pages(pages: dict[str, Page]) -> list[Page]:
    return [page for page in pages.values() if page.data.get("type") == "ai-design"]


def job_picture(job: Page, root: str) -> str:
    return site_pictures.show(picture_of(job), "", root, first=True)


def jobs_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """Build with AI: each job as a wide tile with everything that the table of the Markdown holds, then the text."""
    tiles = []
    for job in job_pages(pages):
        name, _ = EVIDENCE[job.data["evidence"]]
        tiles.append(
            f'<li>{job_picture(job, root_of(page))}<h2><a href="{relative(page.address, job.address)}">{esc(job_name(ROOT / job.path))}</a></h2>\n'
            f"<p>{esc(job.data['answer'])}</p>\n<p><b>{counted(job.data['ways'], 'way')} and {counted(job.data['tools'], 'tool')} compared</b></p>\n"
            f'<p><span class="sure {job.data["evidence"]}"></span>{name}, checked on <span class="whole">{job.checked}</span></p></li>'
        )
    title, end, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    text = TABLE.sub("", text, count=1)
    way, rest = first_paragraph(text)
    text = rest if relative(page.address, pages[TOOLBOX].address) in way else text  # toolbox_way says the same
    return (
        f'<header class="top">{title}{end}<p class="lead">{lead}</p></header>\n<ul class="folders jobs">\n{"\n".join(tiles)}\n</ul>\n{toolbox_way(page, pages)}{agent_groups(page, pages)}'
        f'<div class="read wide"><div class="text">{text}</div></div>'
    )


def agent_groups(page: Page, pages: dict[str, Page]) -> str:
    """Under the jobs: the skills by group, and the connections, which the bar puts beside them."""

    def lines(section: str) -> str:
        return "\n".join(entry_line(relative(page.address, address), name, "", first_number(number)) for address, name, number, _ in inside(section, pages))

    return "".join(
        f'<section class="band"><div class="over-band"><h2><a href="{relative(page.address, f"{section}/index.html")}">{dict(SECTIONS)[section]}</a></h2><p>{esc(front()["about"][section])}</p></div>\n'
        f'<ul class="entries four">\n{lines(section)}\n</ul></section>\n'
        for section in ("skills", "mcp")
    )


def job_tabs(page: Page) -> str:
    """The row of links that holds the three pages of a job together."""
    links = [
        f'<a href="{relative(page.address, posixpath.join(page.folder, "index.html" if file == "README.md" else file[:-3] + ".html"))}"{" aria-current=\"page\"" if kind == page.data["type"] else ""}>{name}</a>'
        for kind, (file, name) in JOB_PAGES.items()
    ]
    return f'<nav class="tabs" aria-label="The pages of this job">{"".join(links)}</nav>'


def job_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """A job of Build with AI: its picture and its short answer in the head, and the other jobs at the end. Its steps and its tests are pages
    of text with the same row of links."""
    if page.data["type"] != "ai-design":
        return article(page, body, pages, under=f'<p class="lead">{esc(page.summary)}</p>{job_tabs(page)}')
    cards = [
        f'<li class="card">{job_picture(job, root_of(page))}<div class="say"><h3><a href="{relative(page.address, job.address)}">{esc(job_name(ROOT / job.path))}</a></h3>\n'
        f'<p class="about">{esc(job.data["answer"])}</p></div></li>'
        for job in job_pages(pages)
        if job is not page
    ]
    picture = picture_of(page)
    return thing_page(page, body, pages, picture, "", "", [], [esc(page.summary)], site_pictures.credit_line(picture), row_of_cards("The other jobs", cards), "Is something wrong or missing?", lead=page.data["answer"], tabs=job_tabs(page))


def tool_page(page: Page, body: str, pages: dict[str, Page]) -> str:
    """The page of a program that has a picture: it stands in the head, with whose it is. One without a picture stays a page of text."""
    picture = picture_of(page)
    return thing_page(page, body, pages, picture, "", "", [], [], site_pictures.credit_line(picture), "", "Is something wrong or missing?")


# ---- the AI toolbox ----


def tool_key(tool: dict) -> str:
    return f"programs/{tool['id']}"


def tool_proof(tool: dict, page: Page, pages: dict[str, Page]) -> str:
    """The word with its mark, and for a tool that was tried here a link to the skill or the test that says how."""
    proof, tried = tool["toolbox"]["proof"], tried_page(tool)
    word = fixed_words("proofs")[proof]["name"]
    if tried:  # a skill has a page here, a test stands only on GitHub
        address = relative(page.address, pages[tried].address) if tried in pages else on_github(tried)
        word = f'<a href="{address}">{word}</a>'
    return f'<span class="whole"><span class="sure {PROOF_MARKS[proof]}"></span>{word}</span>'


def tool_care(tool: dict) -> str:
    """What to know before use, with a sign and a word, so that it is seen without colour too."""
    care = tool["toolbox"].get("care")
    sign = '<svg width="18" height="17" viewBox="0 0 18 17" aria-hidden="true"><path d="M9 1.5 17 15.5H1Z"/><path d="M9 6.5v4M9 12.6v.6"/></svg>'
    return f'<span class="care">{sign}<b>Care:</b> {esc(care)}</span>' if care else ""


def tool_card(tool: dict, page: Page, pages: dict[str, Page], in_sight: bool) -> str:
    row, version = tool["toolbox"], tried_version(tool)
    return (
        f'<li class="card" id="{tool["id"]}">{site_pictures.show(tool_key(tool), "mcp", root_of(page), first=in_sight)}'
        f'<div class="say"><h3>{outside(tool["url"], tool_name(tool))}</h3>\n'
        f'<p class="price"><b>{fixed_words("toolbox_prices")[row["price"]]["name"]}</b> {fixed_words("ai_kinds")[tool["kind"]]["name"]}</p>\n'
        f'<p class="about">{esc(row["does"])}</p>\n{tool_care(tool)}'
        f'<p class="proof">{tool_proof(tool, page, pages)}{f" with {esc(version)}" if version else ""}</p>\n'
        f'<p class="by"><span>{esc(tool["license"])}, looked at on <span class="whole">{tool["last_checked"]}</span></span></p></div></li>'
    )


def tool_row(tool: dict, page: Page, pages: dict[str, Page]) -> str:
    row, name = tool["toolbox"], tool_name(tool)
    picture = site_pictures.show(tool_key(tool), "mcp", root_of(page), copy="small")
    cells = [
        f'<span class="model">{picture}<span>{outside(tool["url"], name)}{small(tool["id"] if name != tool["id"] else "")}</span></span>',
        fixed_words("ai_kinds")[tool["kind"]]["name"],
        esc(row["does"]) + tool_care(tool),
        esc(", ".join(fixed_words("toolbox_jobs")[job]["name"] for job in row["job"])),
        esc(", ".join(row["works_with"])),
        fixed_words("toolbox_prices")[row["price"]]["name"],
        esc(tool["license"]),
        tool_proof(tool, page, pages),
        f'<span class="whole">{tool["last_checked"]}</span>',
        esc(tried_version(tool)) or "—",
    ]
    return "<tr>" + "".join(f"<td>{one}</td>" for one in cells) + "</tr>"


def toolbox_page(page: Page, body: str, pages: dict[str, Page], versions: dict[str, str]) -> str:
    """The AI toolbox: every card and row is written into the page, and toolbox.js only hides and sorts."""
    tools = sorted(toolbox_tools(), key=lambda tool: (list(fixed_words("proofs")).index(tool["toolbox"]["proof"]), tool_name(tool).lower()))
    title, _, text = body.partition("</h1>")
    lead, text = first_paragraph(text)
    text = text.partition(f"<p><strong>{len(tools)} tools.</strong>")[0]  # from here on it is the tables of the Markdown
    empty = [about["name"] for job, about in fixed_words("toolbox_jobs").items() if not toolbox()[job]]
    tried = sum(bool(tried_page(tool)) for tool in tools)

    def chosen(words: str, of: Callable[[dict], str]) -> str:
        """The choices of one filter: only the words that a tool has."""
        return options({word: about["name"] for word, about in fixed_words(words).items() if any(of(tool) == word for tool in tools)})

    return template("toolbox.html").substitute(
        crumbs=crumbs(page, pages),
        title=f"{title}</h1>",
        lead=lead,
        numbers=f"{counted(len(tools), 'tool')}, {tried} of them tried here." + (f" None yet for: {', '.join(map(in_a_line, empty))}." if empty else ""),
        tools=len(tools),
        jobs="\n".join(
            f'<button type="button" data-choice="{job}" aria-pressed="false">{esc(fixed_words("toolbox_jobs")[job]["name"])} <b>{len(here)}</b></button>'
            for job, here in toolbox().items()
            if here
        ),
        kinds=chosen("ai_kinds", lambda tool: tool["kind"]),
        prices=chosen("toolbox_prices", lambda tool: tool["toolbox"]["price"]),
        proofs=chosen("proofs", lambda tool: tool["toolbox"]["proof"]),
        cards="\n".join(tool_card(tool, page, pages, in_sight=place < 8) for place, tool in enumerate(tools)),
        rows="\n".join(tool_row(tool, page, pages) for tool in tools),
        rest=text,
        data=embedded(
            [
                {"id": tool["id"], "name": tool_name(tool), "jobs": tool["toolbox"]["job"], "kind": tool["kind"], "price": tool["toolbox"]["price"], "proof": tool["toolbox"]["proof"]}
                for tool in tools
            ]
        ),
        scripts=list_scripts(root_of(page), "toolbox.js", versions),
    )


def toolbox_way(page: Page, pages: dict[str, Page]) -> str:
    """The way from Build with AI to the toolbox: some of its pictures, and a link for each job."""
    address = relative(page.address, pages[TOOLBOX].address)
    links = "".join(f'<a href="{address}?job={job}">{esc(fixed_words("toolbox_jobs")[job]["name"])} <b>{len(here)}</b></a>' for job, here in toolbox().items() if here)
    return (
        f'<section class="to-toolbox"><h2><a href="{address}">{pages[TOOLBOX].title}</a></h2>\n'
        f"<p>{len(toolbox_tools())} MCP servers, skill sets, plugins and AI apps, with price, licence and proof. Pick a job:</p>\n"
        f'<nav class="jump" aria-label="Jobs of the toolbox">{links}</nav></section>\n'
    )


# ---- the front page ----


def known(folder: str) -> str:
    """Names that people know from the folder. Each must stand there, so that the list cannot promise what is gone."""
    names = front()["known"][folder]
    there = "\n".join(read_text(path) for path in sorted((ROOT / folder).iterdir()) if path.suffix in (".md", ".yaml")).lower()
    if gone := [name for name in names if name.lower() not in there]:
        raise SystemExit(f"tools/site/front.yaml: {folder} does not hold {', '.join(gone)}")
    return ", ".join(names)


def entry_line(address: str, name: str, about: str = "", number: str = "") -> str:
    """An entry of the lists with class "entries"."""
    return f'<li><a href="{esc(address)}"><b>{esc(name)}</b>{f"<span>{esc(about)}</span>" if about else ""}{f"<i>{esc(number)}</i>" if number else ""}</a></li>'


def tile_line(address: str, name: str, number: str, picture: str, about: str = "") -> str:
    """An entry of the lists with class "tiles"."""
    return f'<li><a href="{esc(address)}">{picture}<b>{esc(name)}</b><i>{esc(number)}</i>{f"<span>{esc(about)}</span>" if about else ""}</a></li>'


def known_lines(section: str, page: Page, pages: dict[str, Page]) -> str:
    """The groups of Software or Robot Learning, each with names that people know."""
    return "\n".join(
        entry_line(relative(page.address, address), name, known(f"{section}/{address.partition('#')[2]}"), first_number(number)) for address, name, number, _ in inside(section, pages)
    )


def ways_to(entries: list[dict], words: str, pages: dict[str, Page]) -> str:
    """The questions of front.yaml, each with the page that answers it."""
    if gone := [entry["page"] for entry in entries if entry["page"] not in pages]:
        raise SystemExit(f"tools/site/front.yaml: no page {', '.join(gone)}")
    return "\n".join(entry_line(pages[entry["page"]].address, entry[words], entry.get("about", "")) for entry in entries)


def about_lines(entries: list[tuple[str, str, str]]) -> str:
    return "\n".join(entry_line(address, name, front()["about"][posixpath.dirname(address)], number) for address, name, number in entries)


def counted_models() -> dict[str, list[dict]]:
    """The rows of the components and of the lab tools."""
    found: dict[str, list[dict]] = {"components": [], "lab-tools": []}
    for folder, row in model_rows():
        found[folder.parent.name].append(row)
    return found


def companies() -> list[tuple[str, str, int]]:
    """Each maker of a component or a lab tool with the number of its models, the most first: (id, name, number)."""
    sizes = Counter(row["maker"] for _, row in model_rows() if row.get("maker"))
    return sorted(((maker, makers()[maker]["name"], size) for maker, size in sizes.items()), key=lambda one: (-one[2], one[1].lower()))


def company_links(found: list[tuple[str, str, int]]) -> str:
    return "\n".join(f'<li><a href="hardware.html?maker={maker}">{esc(name)} <span>{size}</span></a></li>' for maker, name, size in found)


def door(name: str, number: str) -> str:
    """One of the five things on the first screen. Its pictures stand on the floor without a tile."""
    entry, shown = front()["doors"][name], []
    looks = ["behind", "before"] if len(entry["pictures"]) == 2 else ["alone"]
    for key, look in zip(entry["pictures"], looks, strict=True):
        picture = site_pictures.find(key)
        if not picture:
            raise SystemExit(f"tools/site/front.yaml: no picture {key}")
        shown.append(f'<img class="{look}{" on-white" if picture.on_white else ""}" src="pictures/medium/{key}.webp?{picture.version}" width="{picture.width}" height="{picture.height}" alt="">')
    return f'<li><a href="{address_of_group(name)}"><span class="stand">{"".join(shown)}</span><b>{name}</b><i>{esc(number)}</i><span>{esc(entry["say"])}</span></a></li>'


def sentence_case(text: str) -> str:
    return text[:1].upper() + text[1:]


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


def home(page: Page, pages: dict[str, Page], script: str) -> str:
    """The front page: everything that is inside, in sight. Each number on it comes from the headers and the rows of the pages."""
    size, rows, all_companies = holds(pages), counted_models(), companies()
    parts, tools = map(len, rows.values())
    pages_on_software = sum(int(first_number(size[folder])) for folder in GROUPS["Software"])
    numbers = {
        "Robots": size["wiki/robots"],
        "Hardware": f"{parts} parts, {tools} tools",
        "Build with AI": size["wiki/build-with-ai"],
        "Software": f"{pages_on_software} programs and models",
        "Learn": f"{counted(len(courses()), 'course')}, {size['wiki/guides']}",
    }
    files = pages[MODELS]
    questions = re.findall(r'^- "(.+)"$', page.body, re.M)
    return template("home.html").substitute(
        tries=" ".join(f'<button type="button" class="ask-search" data-words="{esc(words)}">{esc(words)}</button>' for words in front()["tries"]),
        doors="\n".join(door(name, numbers[name]) for name in GROUPS),
        tasks=ways_to(front()["tasks"], "want", pages),
        parts=parts,
        part_makers=len({row["maker"] for row in rows["components"] if row.get("maker")}),
        components="\n".join(tile_line(address, name, number, picture, known(posixpath.dirname(address))) for address, name, number, picture in inside("wiki/components", pages)),
        bench=" ".join(f'<a href="{address}">{esc(name)} <span>{first_number(number)}</span></a>' for address, name, number, _ in inside("wiki/lab-tools", pages)),
        robots=size["wiki/robots"],
        kinds="\n".join(tile_line(*one) for one in inside("wiki/robots", pages))
        + f'\n<li><a href="{files.address}">{site_pictures.show("sections/simulation", "", root="", copy="small")}<b>{esc(files.title)}</b><i>{len(robots_with_models())}</i></a></li>',
        software=known_lines("wiki/software", page, pages),
        learning=known_lines("wiki/robot-learning", page, pages),
        jobs=about_lines(parts_of("Build with AI", pages)[0].entries),
        learn=about_lines(parts_of("Learn", pages)[0].entries),
        makers=len(all_companies),
        companies=company_links(all_companies[:FIRST_COMPANIES]),
        questions="".join(f"<li>{esc(plain(question))}</li>" for question in questions[:3]),
        install=install_lines(page.body),
        script=script,
    )


# ---- the pages of the groups Hardware and Learn, which have no file ----


def group_pages() -> list[Page]:
    about = {
        "Hardware": "Every part of a robot and every tool for the bench in this wiki: microcontrollers, computers, motors, sensors, power and more, with figures, prices and makers.",
        "Learn": "Courses, guides, concepts with calculators, playbooks, papers and project ideas for people who build robots, from the first program on.",
    }
    return [Page(f"{heading_slug(name)}.md", {"name": name, "summary": text}, "", place=address_of_group(name)) for name, text in about.items()]


def sheet(section: str, folder: str, name: str, about: str) -> str:
    """A folder of components or lab tools as one large picture and some small ones, a kind each as far as they go, so that one sees how much is there."""
    here = folder_kinds(folder)
    rows = [row for found in here.values() for row in found]
    prices = [usd for row in rows if (usd := usd_of(row)) is not None]
    address = f"{section}/{folder}/index.html"
    stands = site_pictures.stands_for(SHELVES[section.removeprefix("wiki/")].folders, folder)
    turns = [list(dict.fromkeys(picture.key for row in found if (picture := site_pictures.find(picture_key(row))) and picture.key != stands)) for found in here.values()]
    mixed = list(dict.fromkeys(key for turn in itertools.zip_longest(*turns) for key in turn if key))
    small = "".join(site_pictures.show(key, folder, root="", copy="small") for key in mixed[: SMALL_PICTURES[section]])
    links = " ".join(f'<a href="{address}?kind={kind}">{esc(kind_name(kind))} <span>{len(found)}</span></a>' for kind, found in here.items())
    return (
        f'<li id="{folder}"><div class="sheet">{site_pictures.show(stands, folder, root="", copy="medium")}<div class="more">{small}</div></div>'
        f'<h3><a href="{address}">{esc(name)}</a></h3>\n<p>{esc(sentence_case(about))}</p>\n'
        f"<p><b>{counted(len(rows), 'model')}</b>{f', {dollars(min(prices))} to {dollars(max(prices))}' if prices else ''}</p>\n<p class=\"kinds-of\">{links}</p></li>"
    )


def hardware_page(page: Page, pages: dict[str, Page], versions: dict[str, str]) -> str:
    def sheets(section: str) -> str:
        words = SHELVES[section.removeprefix("wiki/")].folders
        return "\n".join(sheet(section, folder, about["name"], about["about"]) for folder, about in fixed_words(words).items() if folder_kinds(folder))

    parts, tools = map(len, counted_models().values())
    jump = [(posixpath.basename(posixpath.dirname(address)), name) for address, name, _, _ in inside("wiki/components", pages)]
    return template("hardware.html").substitute(
        parts=parts,
        tools=tools,
        jump="".join(f'<a href="#{anchor}">{esc(name)}</a>' for anchor, name in [*jump, ("on-the-bench", "Lab Tools")]),
        components=sheets("wiki/components"),
        choose=ways_to(front()["choose"], "ask", pages),
        bench=sheets("wiki/lab-tools"),
        sets="\n".join(entry_line(address_of_set(one), one.name, f"{one.about}. {counted(len(one.lines), 'tool')}, from {dollars(lowest_sum(one))}") for one in ready_sets()),
        companies=company_links(companies()),
        data=versions["hardware.json"],
        script=versions["hardware.js"],
    )


def hardware_data() -> str:
    """hardware.json: every model, for the field on the page Hardware that finds a part by a word or a maker."""
    models = []
    for folder, row in model_rows():
        picture = site_pictures.find(picture_key(row))
        place = f"wiki/{folder.parent.name}/{folder.name}/{row['page']}.html" if row.get("page") and (folder / f"{row['page']}.md").is_file() else f"wiki/{folder.parent.name}/{folder.name}/index.html?kind={row['kind']}"
        models.append(
            {
                "name": row["model"],
                "maker": row.get("maker") or "",
                "kind": kind_name(row["kind"]),
                "words": f"{folders()[folder.name]['name']} {row['does']}",
                "usd": usd_of(row),
                "day": str(dig(row, "price", "as_of") or ""),
                "page": place,
                "picture": f"pictures/small/{picture.key}.webp?{picture.version}" if picture else "",
            }
        )
    return json.dumps({"makers": {maker: name for maker, name, _ in companies()}, "models": models}, ensure_ascii=False, separators=(",", ":"))


def learn_page(page: Page, pages: dict[str, Page]) -> str:
    """Everything that teaches: each section with all that is inside it."""
    size = holds(pages)

    def titles(found: list[Page], numbered: bool = False) -> str:
        links = "\n".join(f'<li><a href="{one.address}">{esc(one.title)}</a></li>' for one in found)
        return f'<ol class="titles">\n{links}\n</ol>' if numbered else f'<ul class="titles">\n{links}\n</ul>'

    def pictured(section: str) -> str:
        return '<ul class="tiles five">\n' + "\n".join(tile_line(*one) for one in inside(section, pages) if one[3]) + "\n</ul>"

    guides = "".join(f"<h3>{esc(name)}</h3>\n{titles(found)}\n" for _, name, found in by_group("wiki/guides", listed_pages("wiki/guides", pages), pages))
    ideas = "\n".join(entry_line(address, name, "", number) for address, name, number, _ in inside("wiki/applications", pages))
    made = {
        "wiki/education": pictured("wiki/education"),
        "wiki/guides": guides,
        "wiki/concepts": titles(listed_pages("wiki/concepts", pages)),
        "playbooks": titles(listed_pages("playbooks", pages), numbered=True),
        "wiki/papers": pictured("wiki/papers"),
        "wiki/applications": f'<ul class="entries four">\n{ideas}\n</ul>',
    }
    if list(made) != GROUPS["Learn"]:
        raise SystemExit("tools/build_site.py: learn_page does not have the sections of the group Learn")
    names = dict(SECTIONS)
    return template("learn.html").substitute(
        jump="".join(f'<a href="#{heading_slug(names[folder])}">{names[folder]}</a>' for folder in made),
        sections="\n".join(
            f'<section class="band"><div class="over-band"><h2 id="{heading_slug(names[folder])}"><a href="{folder}/index.html">{names[folder]}</a></h2>'
            f'<p>{esc(front()["about"][folder])}. <a href="{folder}/index.html">See all {esc(size[folder].partition(" in ")[0])}</a></p></div>\n{body}</section>'
            for folder, body in made.items()
        ),
    )


# ---- the search, the map of the site and the check ----


def row_words(row: dict) -> str:
    """What somebody may type to find a model: its maker, its name and its kind."""
    return f"{dig(makers(), row.get('maker'), 'name') or ''} {row['model']} {kinds()[row['kind']]['name']} {piece_name(row)}".strip()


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
    """The lists: each section, each type of robot, each folder and kind of components and lab tools, and each set of tools. The sections come first, because the
    window shows them before somebody types."""
    about = {folder: (holds, find) for folder, holds, find in SECTION_ROW.findall(pages["README.md"].body)}
    found = [
        Found(f"{folder}/index.html", name, "", sentence_case(plain(about[folder][1])), "", section_picture(folder), about[folder][0])
        for folder, name in SECTIONS
        if folder in about and f"{folder}/README.md" in pages
    ]
    types = {words["name"]: (word, words["about"]) for word, words in fixed_words("robot_types").items()}
    for address, name, number, _ in inside("wiki/robots", pages):
        word, meaning = types[name]
        picture = found_picture(site_pictures.stands_for("robot_types", word), word)
        found.append(Found(address, name, "Robots", sentence_case(meaning), word, picture, counted(int(number), "robot")))
    for one in ready_sets():
        words = " ".join(["set", "kit", "what do i need", *(line.name for line in one.lines)])
        found.append(Found(address_of_set(one), one.name, "Lab Tools", one.about, words, found_picture(picture_key(one.lines[0].rows[0]), ""), f"from {dollars(lowest_sum(one))}"))
    for folder, about in folders().items():
        here = folder_kinds(folder)
        if not here:
            continue
        section, words = pages[f"wiki/{about['section']}/README.md"].section[1], SHELVES[about["section"]].folders
        address = f"wiki/{about['section']}/{folder}/index.html"
        picture = found_picture(site_pictures.stands_for(words, folder), folder)
        found.append(Found(address, about["name"], section, sentence_case(about["about"]), folder, picture, counted(sum(map(len, here.values())), "model")))
        for kind, rows in here.items():
            picture = found_picture(next(filter(site_pictures.find, map(picture_key, rows)), ""), folder)
            found.append(Found(f"{address}?kind={kind}", kind_name(kind), section, sentence_case(kinds()[kind]["about"]), kind, picture, counted(len(rows), "model")))
    found.append(Found(pages[COURSES].address, pages[COURSES].title, "Education", pages[COURSES].summary, "course book video tutorial competition learn", section_picture("wiki/education"), counted(len(courses()), "course")))
    model_words = "urdf mjcf sdf usd xacro robot model file simulation mujoco gazebo isaac description download"
    found.append(Found(pages[MODELS].address, pages[MODELS].title, "Robots", pages[MODELS].summary, model_words, section_picture("wiki/robots"), counted(len(robots_with_models()), "robot")))
    cad_words = "cad step stp 3d file dimensions drawing mounting holes hole pattern case enclosure bracket mount standoff"
    cad_count = sum(len(rows_with_cad(folder)) for folder in fixed_words("component_folders"))
    found.append(Found(pages[CAD].address, pages[CAD].title, "Components", pages[CAD].summary, cad_words, section_picture("wiki/components"), counted(cad_count, "component")))
    size, sizes = holds(pages), [counted(len(rows), thing) for rows, thing in zip(counted_models().values(), ("part", "tool"), strict=True)]
    numbers = {"Hardware": ", ".join(sizes), "Learn": f"{counted(len(courses()), 'course')}, {size['wiki/guides']}"}
    pictures = {"Hardware": "wiki/components", "Learn": "wiki/education"}
    found += [Found(page.address, page.title, "", page.summary, "", section_picture(pictures[page.title]), numbers[page.title]) for page in group_pages()]
    toolbox_words = "mcp server skill set plugin ai app agent tools"
    found.append(Found(pages[TOOLBOX].address, pages[TOOLBOX].title, "Build with AI", pages[TOOLBOX].summary, toolbox_words, section_picture("wiki/build-with-ai"), counted(len(toolbox_tools()), "tool")))
    return found


def found_tools(pages: dict[str, Page]) -> list[Found]:
    """The tools of the AI toolbox: the search leads to their card."""
    return [
        Found(
            f"{pages[TOOLBOX].address}#{tool['id']}",
            tool_name(tool),
            "Build with AI",
            tool["toolbox"]["does"],
            " ".join([tool["id"], fixed_words("ai_kinds")[tool["kind"]]["name"], *(fixed_words("toolbox_jobs")[job]["name"] for job in tool["toolbox"]["job"])]),
            found_picture(tool_key(tool), "mcp"),
            fixed_words("ai_kinds")[tool["kind"]]["name"],
        )
        for tool in toolbox_tools()
    ]


def found_courses(pages: dict[str, Page]) -> list[Found]:
    """The courses: the search leads to their place in the list of all courses. What a course needs stays out: who types probability wants to learn it."""
    return [
        Found(
            f"{pages[COURSES].address}#{row['id']}",
            row["name"],
            "Education",
            row["teaches"],
            " ".join(["course learn", row["by"], fixed_words("course_kinds")[row["kind"]]["name"], fixed_words("course_levels")[row["level"]]["name"], *(fixed_words("stages")[stage]["name"] for stage in row["stage"])]),
            found_picture(f"courses/{row['id']}", row["kind"]),
            course_price(row),
        )
        for row in courses()
    ]


def found_papers(pages: dict[str, Page]) -> list[Found]:
    """The papers: the search leads to their place on the page of their topic, and shows their idea."""
    return [
        Found(
            f"{pages[f'wiki/papers/{topic}.md'].address}#{paper_anchor(row)}",
            row["name"],
            "Papers",
            row["idea"],
            " ".join(["paper", row["title"], row["by"], row["when"], fixed_words("paper_topics")[topic]["name"]]),
            found_picture(paper_picture(row), "paper"),
            str(row["year"]),
        )
        for topic, rows in papers().items()
        for row in rows
    ]


def found_faults(pages: dict[str, Page]) -> list[Found]:
    """The faults: the search leads to the symptom, which opens."""
    return [
        Found(
            f"{pages[FAULTS].address}#{fault_anchor(row)}",
            row["symptom"],
            "Guides",
            f"Look first: {in_a_line(plain(row['causes'][0]['cause']))}",
            " ".join(["fault problem trouble", *(row.get("also") or []), *(one["cause"] for one in row["causes"])]),
            section_picture("wiki/guides"),
            "fault",
        )
        for row in faults()
    ]


def found_page(page: Page, common: set[str]) -> Found:
    """A page. `common` are the headings that many pages share: nobody finds a page by them."""
    data, own, number = page.data, picture_of(page), ""
    names = [fixed_words("tags")[tag]["name"] for tag in data.get("tags") or [] if tag in fixed_words("tags")]
    words = [str(word) for key in ("types", "tags", "keywords", "drive") for word in data.get(key) or []]
    words += names + [text for level, _, text in page.headings if 1 < level < 4 and text not in common and page.path != FAULTS]  # each fault is found by itself
    if data.get("type") == "robot":
        usd = dig(data, "cost", "usd")
        picture = found_picture(own, data["types"][0])
        number = "" if is_empty(usd) else dollars(round(usd))
    elif data.get("type") in ROW_PAGES:
        rows = [row for _, row in models_of(page)]
        words += map(row_words, rows)
        picture, number = found_picture(own, posixpath.basename(page.folder)), price_range(rows)
    else:
        picture = found_picture(own, page.section[0]) if own else section_picture(page.section[0])
    if data.get("type") == "stage":
        words.append("learn course stage how to begin")
    about, title = textwrap.shorten(page.summary, ABOUT_FOUND, placeholder=" …"), page.title
    if data.get("type") == "stage" and "Learn" not in title:  # so that "learn electronics" finds it before the components
        title = f"Learn {title}"
    if data.get("type") in JOB_PAGES:  # its name in the bar, so that "pcb" finds the job before the tools with pcb in their name
        file, name = JOB_PAGES[data["type"]]
        words = [page.title, *words]
        title = job_name(ROOT / page.folder / "README.md") + ("" if file == "README.md" else f": {name}")
    return Found(page.address, title, page.section[1] or "Start", about, " ".join(dict.fromkeys(words)), picture, number)


def found_models(pages: dict[str, Page]) -> list[Found]:
    """The models without a page of their own: the search leads to their place in the list."""
    return [
        Found(
            f"wiki/{folder.parent.name}/{folder.name}/index.html?kind={row['kind']}",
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
    about = {folder for folder, _, _ in SECTION_ROW.findall(pages["README.md"].body)}
    listed = {one.address for one in lists}
    order = [name for _, name in SECTIONS]  # of two results that fit alike, the one whose section stands first there comes first
    others = [found_page(page, common) for page in pages.values() if page.address not in listed] + found_models(pages) + found_tools(pages) + found_courses(pages) + found_papers(pages) + found_faults(pages)
    found = lists + sorted(others, key=lambda one: order.index(one.section) if one.section in order else len(order))
    sections = list(dict.fromkeys(one.section for one in found))
    pictures = list(dict.fromkeys(one.picture for one in found))
    data = {
        "starts": sum(folder in about for folder, _ in SECTIONS),
        "sections": sections,
        "pictures": pictures,
        "related": load_yaml(LOOK / "related-words.yaml"),
        "pages": [[one.address, one.title, sections.index(one.section), one.about, one.words, pictures.index(one.picture), one.number] for one in found],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def sitemap(pages: dict[str, Page]) -> str:
    rows = []
    for page in [*pages.values(), *group_pages()]:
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


def moved_headings(page: Page) -> dict[str, str]:
    """The headings that left this page, each with its new place, from the lines of tools/moved.yaml that have a #."""
    lines = {old.partition("#")[2]: new for old, new in load_yaml(ROOT / "tools" / "moved.yaml").items() if old.startswith(f"{page.address}#")}
    return {anchor: relative(page.address, new) for anchor, new in lines.items()}


def write_redirects(pages: dict[str, Page]) -> list[str]:
    """At each old address in tools/moved.yaml, a page that leads to the new one, and a note beside it at the old address of the
    Markdown, because a plain file cannot redirect. Returns what is wrong with the map."""
    by_address = {page.address: page for page in pages.values()}
    wrong = []
    for old, new in load_yaml(ROOT / "tools" / "moved.yaml").items():
        if "#" in old:  # a heading: site.js leads to its new place
            (left, anchor), (goal, place) = old.split("#"), new.split("#")
            if goal not in by_address or place not in ids_of(goal):
                wrong.append(f"tools/moved.yaml: {old} leads to {new}, which is no heading")
            elif left not in by_address or anchor in ids_of(left):
                wrong.append(f"tools/moved.yaml: {old} still stands there, or its page does not")
            continue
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


def ids_of(address: str) -> set[str]:
    return ids_in(read_text(SITE / address))


def ids_in(text: str) -> set[str]:
    return set(re.findall(r'\sid="([^"]+)"', text))


def broken_links() -> list[str]:
    """Every link of the built site that leads to no file or to no heading."""
    found = {path.relative_to(SITE).as_posix(): path for path in SITE.rglob("*")}
    folders_of_site = {name for name, path in found.items() if path.is_dir()} | {"."}
    names = [name for name in found if name.endswith(".html")]
    with ThreadPoolExecutor() as readers:  # Windows is slow to open a file, and there are many
        built = dict(zip(names, readers.map(lambda name: read_text(found[name]), names)))
    ids = {name: ids_in(text) for name, text in built.items()}
    broken = []
    for name, text in built.items():
        links = re.findall(r'(?:href|src)="([^"]*)"', text)
        links += [relative(name, address) for address in re.findall(rf'content="{SITE_URL}(pictures/[^"]*)"', text)]
        for target in map(html.unescape, links):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            file, _, anchor = target.partition("#")
            file = posixpath.normpath(posixpath.join(posixpath.dirname(name), file.partition("?")[0])) if file else name
            file = posixpath.normpath(posixpath.join(file, "index.html")) if file in folders_of_site else file
            if file not in found or file in folders_of_site:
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
    looks = {name: read_text(LOOK / name).replace(FONT, f"{FONT}?{versions[FONT]}") for name in ("style.css", "site.js", "search.js", "list.css", "learn.css", "listing.js", "robots.js", "components.js", "toolbox.js", "names.js", "courses.js", "calculator.js", "groups.css", "home.css", "home.js", "hardware.js", "arm.js", THREE)}
    looks |= {f"calc/{path.stem}.js": to_javascript(path) for path in calculators()}
    looks |= {"panel.html": panel(pages), "hardware.json": hardware_data()}
    md = markdown()
    bodies = {page.address: render(md, page, pages) for page in pages.values() if page.address != "index.html"}  # it also finds the headings
    looks["search.json"] = search_data(pages)
    versions |= {name: version(text.encode()) for name, text in looks.items()}
    for page in pages.values():
        if page.address == "index.html":
            text = whole_page(page, home(page, pages, versions["home.js"]), pages, versions, "Robotics Wiki: the open wiki for building robots with AI", ("groups.css", "home.css"))
        else:
            body = bodies[page.address]
            above, folder = posixpath.split(page.folder)
            is_folder = page.is_list and dig(folders(), folder, "section") == above.removeprefix("wiki/")
            if page.path == "wiki/robots/README.md":
                main = robots_page(page, body, pages, versions)
            elif is_folder:
                main = component_folder(page, body, pages, versions)
            elif page.path == "wiki/education/README.md":
                main = education_page(page, body, pages)
            elif page.path == COURSES:
                main = courses_page(page, body, pages, versions)
            elif page.path == "wiki/papers/README.md":
                main = papers_page(page, body, pages)
            elif page.path == MODELS:
                main = models_page(page, body, pages, versions)
            elif page.path == CAD:
                main = cad_page(page, body, pages, versions)
            elif page.path == FAULTS:
                main = faults_page(page, body, pages, versions)
            elif page.path == TOOLBOX:
                main = toolbox_page(page, body, pages, versions)
            elif page.is_list and above == "wiki" and folder in SHELVES:
                main = shelf_page(page, body, pages)
            elif page.is_list and above == "wiki/lab-tools/sets":
                main = set_view(page, body, pages)
            elif page.data.get("type") == "robot":
                main = robot_page(page, body, pages, versions)
            elif page.data.get("type") in ROW_PAGES:
                main = component_page(page, body, pages, versions)
            elif page.data.get("type") == "tool" and picture_of(page):
                main = tool_page(page, body, pages)
            elif page.data.get("type") == "guide":
                main = guide_page(page, body, pages)
            elif page.data.get("type") == "stage":
                main = stage_page(page, body, pages)
            elif page.data.get("type") == "paper-topic":
                main = topic_page(page, body, pages)
            elif page.data.get("type") == "concept":
                main = concept_page(page, body, pages, versions)
            elif page.data.get("type") in JOB_PAGES:
                main = job_page(page, body, pages)
            elif page.is_skill:
                main = skill_page(page, body, pages)
            elif page.path == "wiki/README.md":
                main = sections_page(page, body, pages)
            elif page.path == "wiki/build-with-ai/README.md":
                main = jobs_page(page, body, pages)
            elif page.is_list:
                main = names_page(page, body, pages, versions)
            else:
                main = article(page, body, pages)
            text = whole_page(page, main, pages, versions, f"{page.title} | Robotics Wiki", styles_of(page))
        write_text(SITE / page.address, text)
        write_text(SITE / page.path, markdown_copy(page, pages))
    for page in group_pages():
        main = hardware_page(page, pages, versions) if page.title == "Hardware" else learn_page(page, pages)
        write_text(SITE / page.address, whole_page(page, main, pages, versions, f"{page.title} | Robotics Wiki", ("groups.css",)))
    missing = Page("404.md", {"name": "This page is not here"}, "")
    outline = site_pictures.show("", "robot-arm", root="", first=True)
    sections = "".join(f"<li>{link}</li>" for link in section_links(missing, list(dict(SECTIONS)), pages))
    text = whole_page(missing, template("404.html").substitute(sections=sections, outline=outline), pages, versions, "Not found | Robotics Wiki")
    write_text(SITE / "404.html", re.sub(r'(href|src|data-root)="(?!https?:|#|/)', rf'\1="{SITE_URL}', text))
    for name, text in looks.items():
        write_text(SITE / name, text)
    shutil.copyfile(LOOK / "three" / "LICENSE", SITE / "three" / "LICENSE.txt")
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
