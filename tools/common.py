"""Shared helpers for the wiki's scripts: paths, YAML, frontmatter and generated sections."""

from __future__ import annotations

import datetime as dt
import functools
import importlib
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

import yaml

ROOT = Path(__file__).resolve().parent.parent
PICTURES = ROOT / "pictures"
WIKI_SECTIONS = ("robots", "components", "lab-tools", "software", "robot-learning", "education", "concepts", "papers", "guides", "build-with-ai", "applications")
SKIP_DIRS = {".git", "vendor", "node_modules", ".venv", "__pycache__", "site"}
KEBAB = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
INDEX_START = "<!-- index:start -->"
INDEX_END = "<!-- index:end -->"
MODELS_START = "<!-- models:start -->"
MODELS_END = "<!-- models:end -->"
PAPERS_START = "<!-- papers:start -->"
PAPERS_END = "<!-- papers:end -->"
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


@dataclass(frozen=True)
class Shelf:
    """A section of the wiki whose folders hold a models.yaml: the names of its two lists in tools/words.yaml, and the type of its pages."""

    folders: str
    kinds: str
    page: str


SHELVES = {
    "components": Shelf("component_folders", "component_kinds", "part"),
    "lab-tools": Shelf("tool_folders", "tool_kinds", "lab-tool"),
}
ROW_PAGES = tuple(shelf.page for shelf in SHELVES.values())  # the types of page whose figures stand in rows


@dataclass(frozen=True)
class Series:
    """Pages that are known before they are written: one for each word of a list in tools/words.yaml, in its order, named like the word."""

    folder: str
    words: str
    page: str

    def path(self, word: str) -> Path:
        return ROOT / self.folder / f"{word}.md"


SERIES = {
    "stage": Series("wiki/education", "stages", "stage"),
    "paper-topic": Series("wiki/papers", "paper_topics", "paper-topic"),
    "playbook": Series("playbooks", "playbook_stages", "playbook"),
}


def utf8_output() -> None:
    """Print UTF-8 even when Windows pipes output through a legacy code page."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def read_text(path: Path) -> str:
    """Read a UTF-8 file with LF line endings, whatever the checkout uses."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


class OnceOnly(yaml.SafeLoader):
    """Refuses a key that stands twice in one block. YAML alone would keep the last one without a word."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, _ in node.value:
            if key.value in seen:
                raise yaml.constructor.ConstructorError(problem=f"'{key.value}' stands twice, again in line {key.start_mark.line + 1}")
            seen.add(key.value)
        return super().construct_mapping(node, deep)


def parse_yaml(text: str):
    return yaml.load(text, Loader=OnceOnly)


def load_yaml(path: Path):
    return parse_yaml(read_text(path))


@functools.cache
def fixed_words(name: str) -> dict[str, dict]:
    """One list of tools/words.yaml in its order: word -> its shown `name` and what it is `about`."""
    return load_yaml(ROOT / "tools" / "words.yaml")[name]


@functools.cache
def folders() -> dict[str, dict]:
    """The folders of every section with rows: folder -> its words and its `section`. No name stands in two sections."""
    return {word: about | {"section": section} for section, shelf in SHELVES.items() for word, about in fixed_words(shelf.folders).items()}


@functools.cache
def kinds() -> dict[str, dict]:
    """The kinds of every row, component or lab tool: kind -> its words, its `folder` among them. No kind stands in two sections."""
    return {word: about for shelf in SHELVES.values() for word, about in fixed_words(shelf.kinds).items()}


def section_of(row: dict) -> str:
    """The section of the wiki that a row belongs to: components or lab-tools."""
    return folders()[kinds()[row["kind"]]["folder"]]["section"]


@functools.cache
def makers() -> dict[str, dict]:
    """The companies of sources/makers.yaml: id -> its `name`, website, shop and country."""
    return load_yaml(ROOT / "sources" / "makers.yaml")


def model_files() -> list[Path]:
    return [path for section in SHELVES for path in sorted((ROOT / "wiki" / section).glob("*/models.yaml"))]


@functools.cache
def model_rows() -> list[tuple[Path, dict]]:
    """Every model of every models.yaml, with the folder it stands in, in the order of the files."""
    return [(path.parent, row) for path in model_files() for row in load_yaml(path) or []]


@functools.cache
def rows_by_id() -> dict[str, dict]:
    return {row["id"]: row for _, row in model_rows()}


@functools.cache
def shape_of(name: str) -> dict | None:
    """What pictures/3d/ says about the 3D model of a component, its CAD file among it. None for a component without one."""
    file = PICTURES / "3d" / f"{name}.json"
    return json.loads(read_text(file)).get("part") if file.is_file() else None


def cad_files(row: dict) -> list[dict]:
    """The CAD files of a component: the one its row names, then the one that its 3D model was made from. Each with `url`, `format`, and `by`
    when it is not the maker's own."""
    named, shape = row.get("cad") or {}, shape_of(row["id"])
    if named.get("same_as"):
        return cad_files(rows_by_id()[named["same_as"]])
    files = [named] if named else []
    if shape:
        drawn = {} if not shape.get("grade") else {"by": picture_credits()[f"3d/{row['id']}"]["by"]}
        files.append({"url": shape["cad"], "format": "step"} | drawn)
    return files


def mount_of(row: dict) -> dict | None:
    """The outline of a component's board, its holes and its heights."""
    same = dig(row, "cad", "same_as")
    return mount_of(rows_by_id()[same]) if same else row.get("mount")


@functools.cache
def tool_sets() -> list[dict]:
    """The sets of lab tools in wiki/lab-tools/sets.yaml, those that still wait for a tool too."""
    return load_yaml(ROOT / "wiki" / "lab-tools" / "sets.yaml") or []


@functools.cache
def courses() -> list[dict]:
    """The rows of wiki/education/courses.yaml, in the order of the file."""
    return load_yaml(ROOT / "wiki" / "education" / "courses.yaml") or []


@functools.cache
def ways() -> list[dict]:
    """The ways through the stages in wiki/education/ways.yaml."""
    return load_yaml(ROOT / "wiki" / "education" / "ways.yaml") or []


def paper_files() -> list[Path]:
    return sorted((ROOT / "wiki" / "papers").glob("*.yaml"))


@functools.cache
def papers() -> dict[str, list[dict]]:
    """The rows of each topic that has a file in wiki/papers/, in the order of tools/words.yaml."""
    return {topic: load_yaml(path) or [] for topic in fixed_words("paper_topics") if (path := ROOT / "wiki" / "papers" / f"{topic}.yaml").is_file()}


@functools.cache
def faults() -> list[dict]:
    """The rows of wiki/guides/faults.yaml, in the order of the file."""
    return load_yaml(ROOT / "wiki" / "guides" / "faults.yaml") or []


def any_page(name: str) -> Path | None:
    """The file of a page or a skill, named from the root and without its ending: "skills/fw-mcu" or "wiki/concepts/motor-heat"."""
    return next((path for path in (ROOT / f"{name}.md", ROOT / name / "SKILL.md", ROOT / name / "README.md") if path.is_file()), None)


def calculators() -> list[Path]:
    """The scripts of tools/calc/, without what they share."""
    return sorted(path for path in (ROOT / "tools" / "calc").glob("*.py") if path.name != "calculator.py")


def load_calculator(path: Path):
    """The module of a calculator, with its INPUTS, OUTPUTS and `calculate`."""
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))  # where it finds calculator.py
    return importlib.import_module(path.stem)


def picks_first(rows: list[dict], picks: list[str]) -> list[dict]:
    """The rows that a page picks, in the order of its `picks`, then the others as they stand."""
    return sorted(rows, key=lambda row: picks.index(row["id"]) if row["id"] in picks else len(picks))


@functools.cache
def picture_credits() -> dict[str, dict]:
    """The entries of pictures/credits.yaml: "robots/so-101" -> whose picture it is and where it is from."""
    return load_yaml(PICTURES / "credits.yaml") or {}


def webp_header(content: bytes) -> tuple[int, int, bool] | None:
    """Width, height and "has see-through parts" of a WebP picture, from its first 30 bytes. None when it is no still WebP."""
    kind = content[12:16]
    if content[:4] != b"RIFF" or content[8:12] != b"WEBP" or len(content) < 30:
        return None
    if kind == b"VP8X" and not content[20] & 0x02:  # this bit marks a film
        return int.from_bytes(content[24:27], "little") + 1, int.from_bytes(content[27:30], "little") + 1, bool(content[20] & 0x10)
    if kind == b"VP8 ":
        return int.from_bytes(content[26:28], "little") & 0x3FFF, int.from_bytes(content[28:30], "little") & 0x3FFF, False
    if kind == b"VP8L":
        bits = int.from_bytes(content[21:25], "little")
        return (bits & 0x3FFF) + 1, (bits >> 14 & 0x3FFF) + 1, bool(bits >> 28 & 1)
    return None


def as_list(value) -> list:
    """A field that holds one word or a list of words, as a list."""
    if is_empty(value):
        return []
    return value if isinstance(value, list) else [value]


def load_frontmatter(path: Path) -> tuple[dict | None, str | None]:
    """Return (data, None), or (None, what is wrong)."""
    match = _FRONTMATTER.match(read_text(path))
    if not match:
        return None, "no frontmatter block at the top of the file"
    try:
        data = parse_yaml(match.group(1))
    except (yaml.YAMLError, ValueError) as exc:  # ValueError: an impossible date such as 2026-13-01
        return None, "invalid YAML in frontmatter: " + str(exc).splitlines()[0]
    if not isinstance(data, dict):
        return None, "frontmatter is not a mapping"
    return data, None


def strip_frontmatter(text: str) -> str:
    return _FRONTMATTER.sub("", text, count=1)


def heading_slug(heading: str) -> str:
    """The anchor GitHub gives a heading."""
    heading = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return heading.replace(" ", "-")


def iter_markdown() -> Iterator[Path]:
    """Every Markdown file of the wiki, skipping project repos and fetched code."""
    for dirpath, dirnames, filenames in os.walk(ROOT):
        here = Path(dirpath)
        inside_projects = here == ROOT / "projects"
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not inside_projects)
        for name in sorted(filenames):
            if name.endswith(".md"):
                yield here / name


def wiki_pages(section: str) -> Iterator[Path]:
    """The pages of one wiki section. A README.md is a page only when it has a header; the others are generated lists."""
    for path in sorted((ROOT / "wiki" / section).rglob("*.md")):
        if path.name != "README.md" or read_text(path).startswith("---\n"):
            yield path


def page_file(name: str) -> Path | None:
    """The file of a page that a row names without its ending: "robots/so-101", or the folder "lab-tools/sets/build-an-so-101"."""
    return next((path for path in (ROOT / "wiki" / f"{name}.md", ROOT / "wiki" / name / "README.md") if path.is_file()), None)


def page_slug(path: Path) -> str:
    """A page's slug: its file name, or its folder's name when the page is a README.md."""
    return path.parent.name if path.name == "README.md" else path.stem


def needs_quotes(text: str) -> bool:
    """Would YAML read this text as a number, such as the release "26.10", or not at all, such as "@scope/name"?"""
    try:
        value = yaml.safe_load(f"{{text: {text}}}")["text"]
    except (yaml.YAMLError, ValueError, KeyError):
        return True
    return isinstance(value, (int, float)) or isinstance(value, str) and value != text


def flow(mapping: dict) -> str:
    """A one-line YAML mapping in the registry's style, with quotes around commits and where a text needs them."""
    parts = []
    for key, value in mapping.items():
        if value is None or value == "":
            parts.append(f"{key}: ")
        elif isinstance(value, bool):
            parts.append(f"{key}: {'true' if value else 'false'}")
        elif key == "commit" or isinstance(value, str) and needs_quotes(value):
            parts.append(f'{key}: "{value}"')
        else:
            parts.append(f"{key}: {value}")
    return "{" + ", ".join(parts) + "}"


def as_date(value) -> dt.date | None:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    if isinstance(value, str):
        try:
            return dt.date.fromisoformat(value)
        except ValueError:
            return None
    return None


def is_empty(value) -> bool:
    return value is None or value == "" or value == [] or value == {}


def dig(data, *keys):
    """data[k1][k2]…, or None as soon as a level is missing."""
    for key in keys:
        if not isinstance(data, dict):
            return None
        data = data.get(key)
    return data


COST_KIND = {"bom": "in parts", "kit": "as a kit", "retail": "to buy"}


def cost_words(cost) -> str:
    """A page's cost for a reader: "$1,000 in parts", or nothing when it is not known."""
    if not isinstance(cost, dict) or is_empty(cost.get("usd")):
        return ""
    return f"{dollars(cost['usd'])} {COST_KIND.get(cost.get('type'), '')}".strip()


def dollars(usd) -> str:
    try:
        amount = float(usd)
    except ValueError:  # a range such as 15-19
        return f"${usd}"
    return f"${amount:,.0f}" if amount == int(amount) else f"${amount:,.2f}"


def replace_index(text: str, body: str, start_mark: str = INDEX_START, end_mark: str = INDEX_END) -> str | None:
    """Put body between the markers; None when they are missing."""
    start = text.find(start_mark)
    end = text.find(end_mark)
    if start < 0 or end < start:
        return None
    return f"{text[: start + len(start_mark)]}\n{body.strip()}\n{text[end:]}"
