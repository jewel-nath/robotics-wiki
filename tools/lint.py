#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Check the wiki: page frontmatter, file names, links, the source registry, the makers, the models, the sets of lab tools, the
courses and the ways through them, the faults, the models of the robots, the papers, the examples of the calculators, the example robot of the playbooks, the lists of candidates, the pictures, skills, the generated sections and the pages of the search test. Errors exit 1; warnings, such as stale pages, do not.

  uv run tools/lint.py
  uv run tools/lint.py --warnings-as-errors
  uv run tools/lint.py --old-prices           also name every model whose price is older than 90 days

Allowed fields and values come from tools/schema.yaml, and the fixed lists of words from tools/words.yaml.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import json
import re
import sys
import urllib.parse
from pathlib import Path

import yaml

import build_index
from common import (
    KEBAB,
    MODELS_END,
    MODELS_START,
    PICTURES,
    ROOT,
    ROW_PAGES,
    SERIES,
    SHELVES,
    WIKI_SECTIONS,
    any_page,
    as_date,
    as_list,
    cad_files,
    calculators,
    courses,
    dig,
    faults,
    fixed_words,
    folders,
    heading_slug,
    is_empty,
    iter_markdown,
    kinds,
    load_calculator,
    load_frontmatter,
    load_yaml,
    makers,
    model_files,
    model_rows,
    page_file,
    page_slug,
    paper_files,
    papers,
    picture_credits,
    read_text,
    rel,
    replace_index,
    rows_by_id,
    tool_sets,
    utf8_output,
    ways,
    webp_header,
    wiki_pages,
)

TODAY = dt.date.today()
REGISTRY = "sources/registry.yaml"
MAKERS = "sources/makers.yaml"
SETS = "wiki/lab-tools/sets.yaml"

LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCED_CODE = re.compile(r"^(```|~~~)[^\n]*\n.*?^\1[^\n]*$", re.S | re.M)
INLINE_CODE = re.compile(r"`[^`\n]*`")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
ROW_ANCHOR = re.compile(r'<a id="([^"]+)"></a>')  # of a row in the AI toolbox
SOURCES_HEADING = "\n## Sources\n"
SOURCE_ENTRY = re.compile(r"^(\d+)\. (.*(?:\n(?!\d+\. |\n).*)*)", re.M)
SOURCE_LINK = re.compile(r"\]\(https?://")
CITATION = re.compile(r"(?<![\w!])\[(\d{1,2}(?:[,–-] ?\d{1,2})*)\](?![(\[:])|(?<![\w!])\[(\d{1,2})\](?=\[\d)")


class Report:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, str, str]] = []

    def error(self, where: str, code: str, message: str) -> None:
        self.items.append(("error", where, code, message))

    def warn(self, where: str, code: str, message: str) -> None:
        self.items.append(("warning", where, code, message))

    def count(self, level: str) -> int:
        return sum(1 for item in self.items if item[0] == level)


def check_enum(report: Report, where: str, field: str, value, allowed: list) -> None:
    for item in value if isinstance(value, list) else [value]:
        if not is_empty(item) and item not in allowed:
            report.error(where, "E003", f"'{field}' is '{item}'; allowed: {', '.join(map(str, allowed))}")


def check_difficulty(report: Report, where: str, build) -> None:
    """`build.difficulty` is one whole number of the scale, or empty."""
    value = build.get("difficulty") if isinstance(build, dict) else build
    scale = list(fixed_words("build_difficulty"))
    if not is_empty(value) and (type(value) is not int or value not in scale):
        report.error(where, "E003", f"'build.difficulty' is '{value}'; allowed: {', '.join(map(str, scale))}, or empty")


def check_list(report: Report, where: str, field: str, value, most: int | None) -> None:
    if is_empty(value):
        return
    if not isinstance(value, list) or any(is_empty(item) for item in value):
        report.error(where, "E003", f"'{field}' must be a list of words, such as [one] or [one, two]")
        return
    if most and len(value) > most:
        report.error(where, "E003", f"'{field}' has {len(value)} words; at most {most}")
    for item in value:
        if value.count(item) > 1:
            report.error(where, "E003", f"'{field}' names '{item}' twice")
            break


def check_date(report: Report, where: str, field: str, value) -> dt.date | None:
    if is_empty(value):
        return None
    date = as_date(value)
    if date is None:
        report.error(where, "E004", f"'{field}' must be a YYYY-MM-DD date, not '{value}'")
    return date


def cited_numbers(text: str) -> set[int]:
    """Every source number the text cites, as in [3], [1, 4] or [2-5]."""
    found: set[int] = set()
    for match in CITATION.finditer(strip_code(text)):
        for part in (match.group(1) or match.group(2)).split(","):
            ends = [int(number) for number in re.findall(r"\d+", part)]
            found.update(range(ends[0], ends[-1] + 1))
    return found


def check_source_list(report: Report, where: str, text: str) -> None:
    """A page ends with its one numbered list of sources, and cites only what is in it."""
    body, heading, listed = text.partition(SOURCES_HEADING)
    if not heading or "\n## " in listed:
        report.error(where, "E002", "the page must end with one '## Sources' section")
        return
    entries = SOURCE_ENTRY.findall(listed)
    if [int(number) for number, _ in entries] != list(range(1, len(entries) + 1)) or not entries:
        report.error(where, "E002", "the sources must be numbered 1, 2, 3 ... without a gap")
        return
    for number, entry in entries:
        if not SOURCE_LINK.search(entry):
            report.error(where, "E002", f"source {number} has no link")
        if not re.search(r"\b\d{4}-\d\d-\d\d\b", entry):
            report.error(where, "E004", f"source {number} has no date of access")
    for number in sorted(cited_numbers(body) - set(range(1, len(entries) + 1))):
        report.error(where, "E015", f"[{number}] is cited, but the list ends at {len(entries)}")


def check_makers(report: Report, schema: dict) -> set[str]:
    """Every company has a name and only known fields. Returns the ids that a page may use."""
    try:
        entries = makers()
    except (yaml.YAMLError, ValueError) as exc:
        report.error(MAKERS, "E019", "invalid YAML: " + str(exc).splitlines()[0])
        return set()
    if not isinstance(entries, dict):
        report.error(MAKERS, "E019", "the file must be a list of companies, each under its id")
        return set()
    rules = schema["maker"]
    for ident, entry in entries.items():
        where = f"{MAKERS} [{ident}]"
        if not KEBAB.fullmatch(str(ident)):
            report.error(where, "E019", "the id must be kebab-case")
        if not isinstance(entry, dict):
            report.error(where, "E019", "every entry must be a mapping")
            continue
        for field in rules["required"]:
            if is_empty(entry.get(field)):
                report.error(where, "E019", f"'{field}' is empty")
        for field in entry:
            if field not in rules["fields"]:
                report.error(where, "E019", f"unknown field '{field}'; allowed: {', '.join(rules['fields'])}")
        for field in ("website", "shop"):
            if not is_empty(entry.get(field)) and not re.match(r"https?://", str(entry[field])):
                report.error(where, "E019", f"'{field}' must be a link")
        check_date(report, where, "last_checked", entry.get("last_checked"))
    return set(entries)


NUMBER = r"\d+(?:\.\d+)?"
RANGE = re.compile(rf"({NUMBER})-({NUMBER})")
UP_TO = re.compile(rf"up to {NUMBER}")
SIZE = re.compile(rf"Ø?{NUMBER}(?: x {NUMBER}){{1,2}}")
AMOUNT = re.compile(r"\$\s?\d[\d.,]*|\bUSD\s?\d[\d.,]*|\b\d[\d.,]*\s?USD\b")


def check_specs(report: Report, where: str, specs) -> None:
    """Every key is in tools/words.yaml, and every value a number, a range or, for a key with sides, two or three numbers."""
    if is_empty(specs):
        return
    if not isinstance(specs, dict):
        report.error(where, "E020", "'specs' must be a mapping, such as {mass_g: 765}")
        return
    for key, value in specs.items():
        if key not in fixed_words("spec_keys"):
            report.error(where, "E020", f"'specs' has the unknown key '{key}': see spec_keys in tools/words.yaml")
        elif type(value) in (int, float):
            continue
        elif fixed_words("spec_keys")[key].get("sides"):
            if not SIZE.fullmatch(str(value)):
                report.error(where, "E020", f"'{key}' is '{value}'; write \"45.2 x 24.7 x 35\" or \"Ø57 x 46\"")
        else:
            ends = RANGE.fullmatch(str(value))
            if not (ends and float(ends[1]) < float(ends[2])) and not UP_TO.fullmatch(str(value)):
                report.error(where, "E020", f"'{key}' is '{value}'; write a number, a range such as \"12-24\", or \"up to 46\"; the rest goes in 'note'")


def check_price(report: Report, where: str, price, rules: dict, old_prices: bool) -> None:
    if is_empty(price):
        return
    if not isinstance(price, dict):
        report.error(where, "E013", "'price' must be a mapping or empty")
        return
    for field in rules["price"]:
        if is_empty(price.get(field)):
            report.error(where, "E013", f"a price needs '{field}'")
    for field in price:
        if field not in rules["price"]:
            report.error(where, "E013", f"'price' has the unknown field '{field}'; allowed: {', '.join(rules['price'])}")
    if not is_empty(price.get("usd")) and (type(price["usd"]) not in (int, float) or price["usd"] <= 0):
        report.error(where, "E013", f"'price.usd' must be a number, not '{price['usd']}'")
    if not is_empty(price.get("url")) and not re.match(r"https?://", str(price["url"])):
        report.error(where, "E013", "'price.url' must be a link")
    check_enum(report, where, "price.at", price.get("at"), list(fixed_words("price_at")))
    read = check_date(report, where, "price.as_of", price.get("as_of"))
    if old_prices and read and (TODAY - read).days > rules["old_price_days"]:
        report.warn(where, "W004", f"the price is from {read}, more than {rules['old_price_days']} days ago")


def check_models(report: Report, schema: dict, known_makers: set[str], old_prices: bool) -> None:
    """Every row of every models.yaml: its fields, words, dates and links, and that its id is the only one."""
    rules = schema["model"]
    slugs = {page_slug(path) for section in SHELVES for path in wiki_pages(section)}
    seen: dict[str, str] = {}
    picks: dict[tuple, str] = {}  # which lab tool has a level of its kind
    for path in model_files():
        section = path.parent.parent.name
        also = rules["also"].get(section) or {"fields": [], "optional": []}
        fields, optional = rules["fields"] + also["fields"], rules["optional"] + also["optional"]
        try:
            rows = load_yaml(path)
        except (yaml.YAMLError, ValueError) as exc:
            report.error(rel(path), "E020", "invalid YAML: " + str(exc).splitlines()[0])
            continue
        if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
            report.error(rel(path), "E020", "the file must be a list of models")
            continue
        for number, row in enumerate(rows, 1):
            ident = row.get("id")
            where = f"{rel(path)} [{ident or number}]"
            for field in fields:
                if field not in row:
                    report.error(where, "E020", f"'{field}' is missing; leave it empty when it is unknown")
                elif field in rules["required"] + also["fields"] and is_empty(row[field]):
                    report.error(where, "E020", f"'{field}' is empty")
            for field in row:
                if field not in fields + optional:
                    report.error(where, "E020", f"unknown field '{field}'; allowed: {', '.join(fields + optional)}")
            if ident in seen:
                report.error(where, "E020", f"the id is also in {seen[ident]}")
            seen[ident] = rel(path)
            maker, kind = row.get("maker"), row.get("kind")
            if not is_empty(maker) and maker not in known_makers:
                report.error(where, "E019", f"maker '{maker}' is not in {MAKERS}")
            if not KEBAB.fullmatch(str(ident)) or (not is_empty(maker) and not str(ident).startswith(f"{maker}-")):
                report.error(where, "E020", "the id must be <maker>-<model> in kebab-case")
            check_enum(report, where, "kind", kind, list(fixed_words(SHELVES[section].kinds)))
            if dig(kinds(), kind, "folder") not in (None, path.parent.name):
                report.error(where, "E005", f"kind '{kind}' belongs in folder '{kinds()[kind]['folder']}/'")
            if section == "lab-tools":
                check_pick(report, where, row, picks, rules)
            check_enum(report, where, "figures_from", row.get("figures_from"), list(fixed_words("figures_from")))
            check_specs(report, where, row.get("specs"))
            check_list(report, where, "interfaces", row.get("interfaces"), None)
            check_price(report, where, row.get("price"), rules, old_prices)
            check_date(report, where, "checked", row.get("checked"))
            if not is_empty(row.get("docs")) and not re.match(r"https?://", str(row["docs"])):
                report.error(where, "E020", "'docs' must be a link")
            if not is_empty(row.get("page")) and row["page"] not in slugs:
                report.error(where, "E020", f"page '{row['page']}' does not exist")
            check_cad(report, where, row, rules, known_makers)


def check_cad(report: Report, where: str, row: dict, rules: dict, known_makers: set[str]) -> None:
    """The CAD file of a component, and the outline, holes and heights of its board."""
    cad, mount = row.get("cad"), row.get("mount")
    if "cad" in row and not isinstance(cad, dict) or "mount" in row and not isinstance(mount, dict):
        report.error(where, "E033", "'cad' and 'mount' are mappings; leave the field out when nothing is known")
        return
    if cad and "same_as" in cad:
        other = rows_by_id().get(cad["same_as"])
        if len(cad) > 1 or mount:
            report.error(where, "E033", "'same_as' stands alone: file, holes and heights are those of the other row")
        if other is None or dig(other, "cad", "same_as") or not (other.get("cad") or other.get("mount")):
            report.error(where, "E033", f"'cad.same_as' names '{cad['same_as']}', which is no row with a CAD file of its own")
        return
    for name, value, about in (("cad", cad, rules["cad"]), ("mount", mount, rules["mount"])):
        if value is None:
            continue
        for field in about["required"]:
            if field != "holes" and is_empty(value.get(field)) or field not in value:
                report.error(where, "E033", f"'{name}' needs '{field}'")
        for field in value:
            if field not in about["required"] + about["optional"]:
                report.error(where, "E033", f"'{name}' has the unknown field '{field}'; allowed: {', '.join(about['required'] + about['optional'])}")
    if cad:
        check_enum(report, where, "cad.format", cad.get("format"), list(fixed_words("cad_formats")))
        if not str(cad.get("url")).startswith("https://"):
            report.error(where, "E033", "'cad.url' must be a link that starts with https://")
        if not is_empty(cad.get("by")) and cad["by"] not in known_makers:
            report.error(where, "E033", f"'cad.by' is '{cad['by']}', which is not in {MAKERS}. Leave it out when the maker drew the file")
        if cad.get("by") == row.get("maker") and cad.get("by"):
            report.error(where, "E033", "'cad.by' is the maker: leave it out")
    if mount:
        check_mount(report, where, mount, rules["mount"])
        if mount.get("from") == "cad" and not cad_files(row):
            report.error(where, "E033", "'mount.from' is 'cad', and the row names no CAD file")


def check_mount(report: Report, where: str, mount: dict, rules: dict) -> None:
    """The holes lie on the board, and the board has three sides."""
    check_enum(report, where, "mount.from", mount.get("from"), rules["from"])
    size = [float(side) for side in str(mount.get("board_mm")).split(" x ")] if SIZE.fullmatch(str(mount.get("board_mm"))) and "Ø" not in str(mount["board_mm"]) else []
    if len(size) not in (2, 3):
        report.error(where, "E033", "'mount.board_mm' is width, length and thickness, such as \"21 x 51 x 1\"")
        return
    holes = mount.get("holes")
    if not isinstance(holes, list) or not all(isinstance(hole, list) and len(hole) == 3 and all(type(value) in (int, float) for value in hole) for hole in holes):
        report.error(where, "E033", "'mount.holes' is a list of [diameter, from the left, from below], or []")
    elif outside := [hole for hole in holes if hole[0] <= 0 or not all(hole[0] / 2 <= at <= side - hole[0] / 2 for at, side in zip(hole[1:], size))]:
        report.error(where, "E033", f"the hole {outside[0]} is not on the board of {size[0]:g} x {size[1]:g} mm")
    elif len({tuple(hole[1:]) for hole in holes}) < len(holes):
        report.error(where, "E033", "two holes of 'mount.holes' have the same place")
    for field in ("above_mm", "below_mm"):
        if field in mount and (type(mount[field]) not in (int, float) or mount[field] < 0):
            report.error(where, "E033", f"'mount.{field}' must be a number of 0 or more")
    out = mount.get("out_mm")
    if "out_mm" in mount and not (isinstance(out, dict) and set(out) <= set(rules["sides"]) and all(type(value) in (int, float) and value > 0 for value in out.values())):
        report.error(where, "E033", f"'mount.out_mm' names sides, {', '.join(rules['sides'])}, each with a number, such as {{lower: 1.3}}")


def check_pick(report: Report, where: str, row: dict, picks: dict[tuple, str], rules: dict) -> None:
    """What only a lab tool has: its level, which no other pick of its kind has, the piece of the tool that it is, and when to take it."""
    level, kind, piece = row.get("level"), row.get("kind"), row.get("piece")
    pieces = dig(kinds(), kind, "pieces") or {}
    check_enum(report, where, "level", level, list(fixed_words("pick_levels")))
    if pieces and piece not in pieces:
        report.error(where, "E025", f"'piece' is '{piece}'; '{kind}' needs one of: {', '.join(pieces)}")
    elif piece is not None and not pieces:
        report.error(where, "E025", f"'{kind}' has no pieces, so 'piece' does not belong here")
    if (kind, piece, level) in picks:
        report.error(where, "E025", f"'{picks[kind, piece, level]}' is already the pick '{level}' of '{piece or kind}'")
    picks[kind, piece, level] = str(row.get("id"))
    if len(str(row.get("when") or "")) > rules["when_letters"]:
        report.error(where, "E025", f"'when' has {len(row['when'])} letters; at most {rules['when_letters']}")


def check_sets(report: Report, schema: dict) -> None:
    """Every set names kinds of lab tools and components that exist, and only a set that has all of its tools has a page."""
    rules = schema["tool_set"]
    try:
        sets = tool_sets()
    except (OSError, yaml.YAMLError, ValueError) as exc:
        report.error(SETS, "E026", "the file does not read: " + str(exc).splitlines()[0])
        return
    components = {row.get("id") for folder, row in readable_rows() if folder.parent.name == "components"}
    known = {"tool": set(fixed_words("tool_kinds")), "component": components}
    seen = set()
    for number, entry in enumerate(sets, 1):
        where = f"{SETS} [{entry.get('id') or number}]"
        for field in rules["required"]:
            if is_empty(entry.get(field)):
                report.error(where, "E026", f"'{field}' is empty")
        for field in entry:
            if field not in rules["required"] + rules["optional"]:
                report.error(where, "E026", f"unknown field '{field}'; allowed: {', '.join(rules['required'] + rules['optional'])}")
        if not KEBAB.fullmatch(str(entry.get("id"))) or entry.get("id") in seen:
            report.error(where, "E026", "the id must be kebab-case and the only one")
        seen.add(entry.get("id"))
        for line in entry.get("tools") or []:
            named = [key for key in rules["tool"]["one_of"] if key in line]
            if len(named) != 1 or set(line) != {*named, *rules["tool"]["required"]} or is_empty(line.get("why")):
                report.error(where, "E026", f"a line of 'tools' needs one of {', '.join(rules['tool']['one_of'])}, and 'why': {line}")
            elif line[named[0]] not in known[named[0]]:
                report.error(where, "E026", f"{named[0]} '{line[named[0]]}' does not exist")
    if any(where.startswith(SETS) and level == "error" for level, where, _, _ in report.items):
        return
    ready = {one.ident for one in build_index.ready_sets()}
    for path in sorted((ROOT / SETS).with_suffix("").glob("*/")):
        if path.name not in ready:
            report.error(rel(path), "E026", "no set with all of its tools has this name: take the folder away, or complete the set")


def readable_rows() -> list[tuple[Path, dict]]:
    """The rows, or none when a file does not read: check_models has reported that."""
    try:
        return [(folder, row) for folder, row in model_rows() if isinstance(row, dict)]
    except (yaml.YAMLError, ValueError, TypeError):
        return []


def check_row_page(report: Report, where: str, path: Path, data: dict, schema: dict) -> None:
    """The page of a component or a lab tool is in the folder of its kinds. Its figures and prices stand in models.yaml, and nowhere on the page
    by hand."""
    folder, section = path.parent.name, path.parent.parent.name
    if dig(folders(), folder, "section") != section:
        report.error(where, "E005", f"its page goes in one of: {', '.join(fixed_words(next(shelf.folders for shelf in SHELVES.values() if shelf.page == data['type'])))}")
        return
    for kind in as_list(data.get("kind")):
        if kind in kinds() and folder != kinds()[kind]["folder"]:
            report.error(where, "E005", f"kind '{kind}' belongs in folder '{kinds()[kind]['folder']}/', not in '{folder}/'")
    for field in schema["types"][data["type"]]["in_rows"]:
        if field in data:
            report.error(where, "E002", f"'{field}' stands in models.yaml now, not on the page: see docs/frontmatter.md")
    rows = [row for _, row in readable_rows() if row.get("page") == page_slug(path)]
    here = {row.get("kind") for row in rows if dig(kinds(), row.get("kind"), "folder") == folder}
    if not here:
        report.error(where, "E020", f"no model in {rel(path.parent)}/models.yaml names this page")
    elif here != set(as_list(data.get("kind"))):
        report.error(where, "E003", f"'kind' must name the kinds of the page's models in this folder: {', '.join(sorted(map(str, here)))}")
    by_hand = replace_index(read_text(path), "", MODELS_START, MODELS_END) or read_text(path)
    for amount in AMOUNT.findall(strip_code(by_hand)):
        report.error(where, "E021", f"'{amount.strip()}': a price stands only in models.yaml; say it in words")


def check_pages(report: Report, schema: dict) -> None:
    stale_days = schema["stale_days"]
    software_folders = schema["software_folders"]
    playbooks = [path for path in sorted((ROOT / "playbooks").glob("*.md")) if path.name != "README.md"]
    for section in (*WIKI_SECTIONS, "playbooks"):
        allowed_types = schema["sections"][section]
        for path in playbooks if section == "playbooks" else wiki_pages(section):
            where = rel(path)
            if not KEBAB.fullmatch(page_slug(path)):
                report.error(where, "E006", "the file name must be the kebab-case slug")
            data, problem = load_frontmatter(path)
            if problem:
                report.error(where, "E001", problem)
                continue
            kind = data.get("type")
            if kind not in allowed_types:
                expected = ", ".join(allowed_types)
                report.error(where, "E005", f"type '{kind}' does not belong in {section}/ (expected: {expected})")
                continue

            rules = schema["types"][kind]
            for field in schema["common"]["required"] + rules.get("required", []):
                if is_empty(data.get(field)):
                    report.error(where, "E002", f"'{field}' is empty")
            for field, allowed in (schema["common"]["enums"] | (rules.get("enums") or {})).items():
                check_enum(report, where, field, data.get(field), list(fixed_words(allowed)) if isinstance(allowed, str) else allowed)
            for field, most in (schema["common"]["max_items"] | (rules.get("max_items") or {})).items():
                check_list(report, where, field, data.get(field), most)
            one, other = schema["common"]["apart"]
            for word in as_list(data.get(one)):
                if word in as_list(data.get(other)):
                    report.error(where, "E003", f"'{word}' is in '{one}' and in '{other}'; keep it in '{one}'")
            for old, new in (rules.get("renamed") or {}).items():
                if old in data:
                    report.error(where, "E002", f"'{old}' is now '{new}': see docs/frontmatter.md")
            if "sources" in data:
                report.error(where, "E002", "list the sources once, under '## Sources', not in the frontmatter")
            if rules.get("sources") != "optional" or SOURCES_HEADING in read_text(path):
                check_source_list(report, where, read_text(path))
            if rules.get("named_by") and page_slug(path) not in fixed_words(rules["named_by"]):
                report.error(where, "E005", f"the file must be named like a word of '{rules['named_by']}' in tools/words.yaml")
            if rules.get("file"):
                check_job(report, where, path, rules["file"], [other["file"] for other in schema["types"].values() if other.get("file")])

            verified = check_date(report, where, "last_verified", data.get("last_verified"))
            limit = stale_days.get(section, stale_days["default"])
            if verified and (TODAY - verified).days > limit:
                report.warn(where, "W001", f"last verified {verified}, more than {limit} days ago")

            cost = data.get("cost")
            if isinstance(cost, dict) and not is_empty(cost.get("usd")):
                for field in ("as_of", "source"):
                    if is_empty(cost.get(field)):
                        report.error(where, "E013", f"a cost needs '{field}'")
                check_date(report, where, "cost.as_of", cost.get("as_of"))

            if kind == "robot":
                check_difficulty(report, where, data.get("build"))
                check_robot_models(report, where, data, rules["models"])
            if kind in ROW_PAGES:
                check_row_page(report, where, path, data, schema)
            if section == "software":
                folder = path.parent.name
                if folder not in software_folders:
                    report.error(where, "E005", f"software goes in one of: {', '.join(software_folders)}")
                elif data.get("area") and data["area"] not in software_folders[folder]:
                    report.error(where, "E005", f"area '{data['area']}' does not match folder '{folder}/'")


def check_robot_models(report: Report, where: str, data: dict, rules: dict) -> None:
    """The models of a robot in its header, from which wiki/robots/models/ is made."""
    if "sim_models" in (data.get("stack") or {}):
        report.error(where, "E031", "'stack.sim_models' is now 'models', with a link for each: see docs/frontmatter.md")
    if not isinstance(data.get("models"), list):
        report.error(where, "E031", "'models' is missing; write [] when no model can be had")
        return
    seen = set()
    for number, model in enumerate(data["models"], 1):
        if not isinstance(model, dict) or set(model) != set(rules["fields"]):
            report.error(where, "E031", f"model {number} needs the fields {', '.join(rules['fields'])}")
            continue
        for field in rules["required"]:
            if is_empty(model[field]):
                report.error(where, "E031", f"model {number}: '{field}' is empty")
        check_enum(report, where, "format", model["format"], list(fixed_words("model_formats")))
        if not re.match(r"https?://", str(model["url"])):
            report.error(where, "E031", f"model {number}: 'url' must be a link")
        key = (model["url"], model["shows"])
        if key in seen:
            report.error(where, "E031", f"'{model['url']}' stands here twice")
        seen.add(key)
    for name in data.get("loads_as") or []:
        if not str(name).endswith("_description"):
            report.error(where, "E031", f"'loads_as' names '{name}'; the names of robot_descriptions end with _description")


def check_job(report: Report, where: str, path: Path, name: str, names: list[str]) -> None:
    """A page of a job of Build with AI has the file name of its type, and the job has its other pages too."""
    if path.name != name:
        report.error(where, "E005", f"this type of page is named {name}")
    for other in names:
        if not (path.parent / other).is_file():
            report.error(where, "E005", f"its job has no {other}")


COURSES = "wiki/education/courses.yaml"
WAYS = "wiki/education/ways.yaml"


def rows_in(report: Report, where: str, code: str, read) -> list[dict]:
    """The rows of a file, or none, with an error, when it does not read."""
    try:
        rows = read()
    except (OSError, yaml.YAMLError, ValueError, AttributeError) as exc:
        report.error(where, code, "the file does not read: " + str(exc).splitlines()[0])
        return []
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        report.error(where, code, "the file must be a list of rows")
        return []
    return rows


def check_row(report: Report, where: str, code: str, row: dict, rules: dict) -> None:
    """The fields of one row: those it must have, those that may not be empty, its fixed words, and how long a text may be."""
    allowed = rules["fields"] + rules["optional"]
    for field in rules["fields"]:
        if field not in row:
            report.error(where, code, f"'{field}' is missing; leave it empty when it is unknown")
        elif field in rules["required"] and is_empty(row[field]):
            report.error(where, code, f"'{field}' is empty")
    for field in row:
        if field not in allowed:
            report.error(where, code, f"unknown field '{field}'; allowed: {', '.join(allowed)}")
    if not KEBAB.fullmatch(str(row.get("id"))):
        report.error(where, code, "the id must be kebab-case")
    for field, words in rules["enums"].items():
        check_enum(report, where, field, row.get(field), list(fixed_words(words)))
    for field, most in rules["letters"].items():
        text = str(row.get(field) or "")
        if len(text) > most:
            report.error(where, code, f"'{field}' has {len(text)} letters; at most {most}")
        if text.endswith("."):
            report.error(where, code, f"'{field}' ends with a full stop: the lists set it themselves")
    if not is_empty(row.get("year")) and not (type(row["year"]) is int and 1950 <= row["year"] <= TODAY.year):
        report.error(where, code, f"'year' is '{row['year']}'; write one year, such as 2024")
    check_date(report, where, "checked", row.get("checked"))


def check_courses(report: Report, schema: dict) -> None:
    """The rows of wiki/education/courses.yaml, the picks of each stage, and that every way names each stage once."""
    rules, seen = schema["course"], set()
    rows = rows_in(report, COURSES, "E028", courses)
    for number, row in enumerate(rows, 1):
        where = f"{COURSES} [{row.get('id') or number}]"
        check_row(report, where, "E028", row, rules)
        for key in ("id", "url"):
            if row.get(key) in seen:
                report.error(where, "E028", f"'{row[key]}' stands here twice")
            seen.add(row.get(key))
        check_list(report, where, "stage", row.get("stage"), rules["most_stages"])
        check_list(report, where, "needs", row.get("needs"), None)
        if not re.match(r"https?://", str(row.get("url"))):
            report.error(where, "E028", "'url' must be a link")
        if not is_empty(row.get("hours")) and type(row["hours"]) not in (int, float):
            report.error(where, "E028", "'hours' must be a number, or empty when its maker does not say it")
        robot = str(row.get("robot"))
        if robot not in fixed_words("course_robots") and not (robot.startswith("robots/") and page_file(robot)):
            report.error(where, "E028", f"'robot' is '{robot}'; write {', '.join(fixed_words('course_robots'))}, or a page such as robots/so-101")
        if "language" in row and (is_empty(row["language"]) or row["language"] == "English"):
            report.error(where, "E028", "'language' stands only in the row of a course that is not in English")
        if "usd" in row and (row.get("price") != "paid" or type(row["usd"]) not in (int, float)):
            report.error(where, "E028", "'usd' is a number, and only for a course whose price is 'paid'")
    check_picks(report, "stage", {stage: {row.get("id") for row in rows if stage in as_list(row.get("stage"))} for stage in fixed_words("stages")})

    rules = schema["way"]
    for number, way in enumerate(rows_in(report, WAYS, "E028", ways), 1):
        where = f"{WAYS} [{way.get('id') or number}]"
        if set(rules["required"]) - set(way) or set(way) - set(rules["required"] + rules["optional"]) or not isinstance(way.get("skip"), dict):
            report.error(where, "E028", f"a way has the fields {', '.join(rules['required'])}, and may have {', '.join(rules['optional'])}")
            continue
        steps = [step.get("stage") for step in way["take"] if set(step) == {"stage", "how"}]
        if len(steps) != len(way["take"]):
            report.error(where, "E028", "each step has a 'stage' and a 'how', in quotes when it has a comma")
        if sorted([*map(str, steps), *way["skip"]]) != sorted(fixed_words("stages")):
            report.error(where, "E028", "every stage stands once, under 'take' or under 'skip'")
        if way.get("page") and not page_file(way["page"]):
            report.error(where, "E028", f"page 'wiki/{way['page']}' does not exist")


FAULTS = "wiki/guides/faults.yaml"


def check_faults(report: Report, schema: dict) -> None:
    """The rows of wiki/guides/faults.yaml, from which the guide "Find a fault" is made."""
    rules, seen = schema["fault"], set()

    def length(where: str, field: str, text) -> None:
        if is_empty(text) or not isinstance(text, str):
            report.error(where, "E030", f"'{field}' is empty or no text")
        elif len(text) > rules["letters"][field]:
            report.error(where, "E030", f"'{field}' has {len(text)} letters; at most {rules['letters'][field]}")
        elif text.endswith("."):
            report.error(where, "E030", f"'{field}' ends with a full stop: the page sets it itself")

    for number, row in enumerate(rows_in(report, FAULTS, "E030", faults), 1):
        where = f"{FAULTS} [{row.get('id') or number}]"
        if set(rules["required"]) - set(row) or set(row) - set(rules["required"] + rules["optional"]):
            report.error(where, "E030", f"a fault has the fields {', '.join(rules['required'])}, and may have {', '.join(rules['optional'])}")
            continue
        if not KEBAB.fullmatch(str(row["id"])):
            report.error(where, "E030", "the id must be kebab-case")
        for key in (row["id"], str(row["symptom"]).lower()):
            if key in seen:
                report.error(where, "E030", f"'{key}' stands here twice")
            seen.add(key)
        check_enum(report, where, "group", row["group"], list(fixed_words("fault_groups")))
        check_list(report, where, "also", row.get("also"), None)
        length(where, "symptom", row["symptom"])
        if "danger" in row:
            length(where, "danger", row["danger"])
        causes = row["causes"] if isinstance(row["causes"], list) else []
        if not 1 <= len(causes) <= rules["most_causes"]:
            report.error(where, "E030", f"a fault has one to {rules['most_causes']} causes, the one that is checked for nothing first")
        for cause in causes:
            if not isinstance(cause, dict) or set(cause) != set(rules["cause"]):
                report.error(where, "E030", f"a cause has the fields {', '.join(rules['cause'])}, in quotes when it has a comma")
                continue
            for field in rules["cause"]:
                length(where, field, cause[field])
        for name in as_list(row["pages"]):
            if not any_page(str(name)):
                report.error(where, "E030", f"page '{name}' does not exist; write it from the root, such as skills/fw-mcu")


def check_picks(report: Report, kind: str, known: dict[str, set]) -> None:
    """The page of a stage or of a topic picks rows of its own."""
    for word, data in build_index.series_pages(kind).items():
        where = rel(SERIES[kind].path(word))
        for ident in as_list(data.get("picks")):
            if ident not in known.get(word, set()):
                report.error(where, "E028" if kind == "stage" else "E029", f"'picks' names '{ident}', which is no row of this {'stage' if kind == 'stage' else 'topic'}")
        for name in as_list(data.get("build_with")):
            if not page_file(name):
                report.error(where, "E028", f"'build_with' names '{name}', which is no page")


def check_papers(report: Report, schema: dict) -> None:
    """The rows of every topic in wiki/papers/: an idea that somebody can act on, the licence of what a paper ships, and pages that exist."""
    rules, seen = schema["paper"], {}
    empty_words = re.compile(rf"\b(?:{'|'.join(map(re.escape, rules['no_words']))})\b", re.I)
    known: dict[str, set] = {}
    for path in paper_files():
        topic, names = path.stem, set()
        if topic not in fixed_words("paper_topics"):
            report.error(rel(path), "E029", "the file must be named like a word of 'paper_topics' in tools/words.yaml")
        if not path.with_suffix(".md").is_file():
            report.error(rel(path), "E029", f"its page {topic}.md is missing: see templates/paper-topic.md")
        rows = rows_in(report, rel(path), "E029", lambda: load_yaml(path) or [])
        known[topic] = {row.get("id") for row in rows}
        if len(rows) > rules["most_in_topic"]:
            report.error(rel(path), "E029", f"{len(rows)} papers; at most {rules['most_in_topic']}, so take the weakest out")
        for number, row in enumerate(rows, 1):
            where = f"{rel(path)} [{row.get('id') or number}]"
            check_row(report, where, "E029", row, rules)
            links, terms = (row.get(field) if isinstance(row.get(field), dict) else {} for field in ("links", "license"))
            for key in (row.get("id"), links.get("paper")):
                if key in seen:
                    report.error(where, "E029", f"'{key}' has its row in {seen[key]} already")
                seen[key] = rel(path)
            anchor = heading_slug(str(row.get("name")))
            if anchor in names or anchor == "the-papers":
                report.error(where, "E029", f"another paper of this topic is named '{row.get('name')}' too")
            names.add(anchor)
            idea = str(row.get("idea") or "")
            if found := empty_words.search(idea):
                report.error(where, "E029", f"'idea' says '{found[0]}', which helps nobody: write what a builder can do")
            if re.search(r"[.!?] [A-Z]", idea):
                report.error(where, "E029", "'idea' is one sentence; the rest goes into 'when' or 'care'")
            if is_empty(links.get("paper")):
                report.error(where, "E029", "'links.paper' is empty")
            for field, allowed, given in (("links", rules["links"], links), ("license", rules["license"], terms)):
                for key, value in given.items():
                    if key not in allowed or is_empty(value):
                        report.error(where, "E029", f"'{field}.{key}' is unknown or empty; allowed: {', '.join(allowed)}, and only with a value")
            for key, link in links.items():
                if not re.match(r"https?://", str(link)):
                    report.error(where, "E029", f"'links.{key}' must be a link")
                if key in rules["license"] and is_empty(terms.get(key)):
                    report.error(where, "E029", f"'license.{key}' is missing: the licence of the {key}, or none when it names none")
            for name in as_list(row.get("pages")):
                target = page_file(str(name))
                if not target or not read_text(target).startswith("---\n"):
                    report.error(where, "E029", f"'pages' names '{name}', which is no page of the wiki")
    for topic in build_index.series_pages("paper-topic"):
        if topic not in known:
            report.error(f"wiki/papers/{topic}.md", "E029", f"its rows {topic}.yaml are missing")
    check_picks(report, "paper-topic", known)


CALL = re.compile(r"^```bash\n(?:python|uv run) (tools/calc/(\w+)\.py)([^\n]*)\n```\n+(?:```text\n(.*?)\n```)?", re.M | re.S)


def check_calculators(report: Report) -> None:
    """Each calculator belongs to a page of wiki/concepts/, and gives the result that stands there."""
    named = {}
    for path in wiki_pages("concepts"):
        data, _ = load_frontmatter(path)
        where = rel(path)
        scripts = [str(script) for script in as_list((data or {}).get("calculator"))]
        shown_calls = CALL.findall(read_text(path)) if scripts else []
        for script in scripts:
            if ROOT / script not in calculators():
                report.error(where, "E030", f"'calculator' names '{script}', which is no script in tools/calc/")
                continue
            named[script] = where
            if not any(call[0] == script for call in shown_calls):
                report.error(where, "E030", f"the page shows no call of its calculator: a block ```bash with 'python {script} ...', and its answer in a block ```text")
        calls = [call for call in shown_calls if call[0] in named]
        for script, name, words, shown in calls:
            try:
                module = load_calculator(ROOT / script)
                import calculator  # tools/calc/calculator.py, which load_calculator has made known

                with contextlib.redirect_stderr(io.StringIO()) as said:
                    answer = calculator.answer(module, words.split())
            except (Exception, SystemExit) as exc:  # argparse leaves with SystemExit when it does not know an option
                report.error(where, "E030", f"'{name}.py{words}' does not run: {said.getvalue().strip().rpartition('error: ')[2] or exc}")
                continue
            if answer != shown:
                report.error(where, "E030", f"'{name}.py{words}' answers something else than the page says. It answers:\n{answer}")
    for path in calculators():
        if rel(path) not in named:
            report.error(rel(path), "E030", "no page of wiki/concepts/ names this calculator")


SHOWN_CALL = re.compile(r"`(?:python|uv run) tools/calc/(\w+)\.py([^`]*)`(.*?)(?=`(?:python|uv run) tools/calc/|\n\n|\n[-|]|\Z)", re.S)


def check_playbooks(report: Report) -> None:
    """The parts lists of the example robot and of the guides name models of the wiki, and in the playbooks each result in bold behind a call of a calculator is what the calculator says."""
    prices = {row["id"]: row.get("price") for _, row in model_rows()}
    for where in ("playbooks/example-parts.yaml", "wiki/guides/parts-lists.yaml"):
        listed = load_yaml(ROOT / where)
        for one in [listed] if "parts" in listed else listed.values():
            for part in one["parts"]:
                if not prices.get(part["id"]):
                    report.error(where, "E032", f"'{part['id']}' is no model with a price in wiki/components/ or wiki/lab-tools/")
    for path in sorted((ROOT / "playbooks").glob("*.md")):
        for name, words, after in SHOWN_CALL.findall(read_text(path)):
            shown = [" ".join(result.split()) for result in re.findall(r"\*\*(.+?)\*\*", after, re.S)]
            script = ROOT / "tools" / "calc" / f"{name}.py"
            if script not in calculators() or not shown:
                report.error(rel(path), "E032", f"'{name}.py{words}': no such calculator, or no result in bold behind the call")
                continue
            module = load_calculator(script)
            import calculator  # tools/calc/calculator.py, which load_calculator has made known

            try:
                with contextlib.redirect_stderr(io.StringIO()) as said:
                    answer = calculator.answer(module, words.split())
            except (Exception, SystemExit) as exc:
                report.error(rel(path), "E032", f"'{name}.py{words}' does not run: {said.getvalue().strip().rpartition('error: ')[2] or exc}")
                continue
            lines = {" ".join(line.split()) for line in answer.splitlines()}
            for result in shown:
                if result not in lines:
                    report.error(rel(path), "E032", f"'{name}.py{words}' does not answer '{result}'. It answers:\n{answer}")


CREDITS = "pictures/credits.yaml"
TILES = "tools/site/tiles.yaml"
PARTS = "tools/pictures/parts.yaml"
MODEL_FILES = (".glb", ".json", ".txt")  # of a 3D model in pictures/3d/


def picture_names(registry: dict[str, dict]) -> dict[str, set[str] | None]:
    """The names a picture may have in each folder of pictures/. None: any name in kebab-case."""
    robots = {page_slug(path) for path in wiki_pages("robots")}
    rows = {section: {str(row.get("id")) for folder, row in readable_rows() if folder.parent.name == section} for section in ("components", "lab-tools")}
    programs = {page_slug(path) for section in ("software", "robot-learning") for path in wiki_pages(section)} | set(registry)
    learn = {"courses": {str(row.get("id")) for row in courses()}, "papers": {str(row.get("id")) for topic in papers().values() for row in topic}}
    return {"robots": robots, "line-up": robots, "3d": robots | rows["components"], **rows, "programs": programs, "sections": None, **learn}


def check_pictures(report: Report, schema: dict, registry: dict[str, dict]) -> str:
    """Every picture has its entry in credits.yaml and every entry its picture, with the right name, size and weight.
    Returns how many robots and models still have neither a picture nor a `none`."""
    rules, names = schema["picture"], picture_names(registry)
    try:
        entries = picture_credits()
        measures = json.loads(read_text(PICTURES / "line-up" / "measures.json"))
    except (OSError, yaml.YAMLError, ValueError) as exc:
        report.error("pictures", "E022", "credits.yaml or line-up/measures.json does not read: " + str(exc).splitlines()[0])
        return ""
    if not isinstance(entries, dict):
        report.error(CREDITS, "E022", "the file must be a list of pictures, each under its path without .webp")
        return ""

    files, weight = set(), 0
    for path in sorted(PICTURES.rglob("*")):
        if not path.is_file() or path.relative_to(PICTURES).as_posix() in ("credits.yaml", "line-up/measures.json"):
            continue
        weight += path.stat().st_size
        folder = path.relative_to(PICTURES).parent.as_posix()
        if folder == "3d" and path.suffix in MODEL_FILES:
            files.add(f"{folder}/{path.stem}")
            continue
        if folder == "3d" or folder not in names or path.suffix != ".webp":
            report.error(rel(path), "E022", f"only .webp pictures in one of: {', '.join(name for name in names if name != '3d')}, and {', '.join(MODEL_FILES)} in 3d")
            continue
        key = f"{folder}/{path.stem}"
        files.add(key)
        if key not in entries:
            report.error(rel(path), "E022", f"the picture has no entry in {CREDITS}")
        check_picture_file(report, path, rules["folders"][folder], measures.get(path.stem) if folder == "line-up" else None)
    if weight > rules["max_total_mb"] * 1024 * 1024:
        report.error("pictures", "E022", f"all pictures together weigh {weight / 1024 / 1024:.1f} MB; at most {rules['max_total_mb']} MB")
    for name in measures:
        if f"line-up/{name}" not in files:
            report.error("pictures/line-up/measures.json", "E022", f"'{name}' has no picture")

    for key, entry in entries.items():
        where = f"{CREDITS} [{key}]"
        folder, _, name = str(key).partition("/")
        if folder not in names or not KEBAB.fullmatch(name):
            report.error(where, "E022", f"the name must be <folder>/<name>, with one of the folders {', '.join(names)}")
        elif names[folder] is not None and name not in names[folder]:
            report.error(where, "E022", f"'{name}' is no page, row or program of the wiki")
        check_credit(report, where, key, entry, entries, files, rules)
    for key in sorted(key for key in files if key.startswith("3d/")):
        check_model(report, key, entries.get(key), rules["models"], key.removeprefix("3d/") in names["components"])
    check_parts(report, files, names["components"])
    check_tiles(report, entries)
    return missing_pictures(entries, names | {"programs": {ident for ident, entry in registry.items() if entry.get("toolbox")}})


def check_parts(report: Report, files: set[str], components: set[str]) -> None:
    """The components that can be turned in 3D are those that parts.yaml names, so that all of them can be made again."""
    named, made = set(load_yaml(ROOT / PARTS)["parts"]), {key.removeprefix("3d/") for key in files if key.startswith("3d/")} & components
    for name in sorted(named - made):
        report.error(PARTS, "E022", f"'{name}' has no 3D model, or is no row of a component: uv run tools/pictures/make_parts.py {name}")
    for name in sorted(made - named):
        report.error(f"pictures/3d/{name}.glb", "E022", f"{PARTS} does not name this component")


def check_model(report: Report, key: str, entry, rules: dict, is_part: bool) -> None:
    """A 3D model has all its files, is light enough, has a licence that lets it be passed on, and brings the text of that licence. That of a
    component also says where its CAD file is."""
    paths = [PICTURES / f"{key}{ending}" for ending in MODEL_FILES]
    if absent := [path.name for path in paths if not path.is_file()]:
        report.error(f"pictures/{key}", "E022", f"the 3D model is not complete: {', '.join(absent)} is missing")
        return
    glb, about, terms = paths
    weight = glb.stat().st_size + about.stat().st_size
    most = rules["part_kb" if is_part else "max_kb"]
    if weight > most * 1024:
        report.error(rel(glb), "E022", f"with its .json it has {weight / 1024:.0f} KB; at most {most} KB")
    if glb.read_bytes()[:4] != b"glTF":
        report.error(rel(glb), "E022", "the file is no GLB")
    try:
        said = json.loads(read_text(about))
        ready = {"middle", "radius", "joints"} <= set(said) and (not is_part or ("size_mm" in said["part"] and said["part"]["cad"].startswith("https://")))
    except (AttributeError, KeyError, TypeError, ValueError):
        ready = False
    if not ready:
        report.error(rel(about), "E022", "the file does not say `middle`, `radius` and `joints`, or for a component `part`: make it with tools/pictures/make_3d.py or make_parts.py")
    if not isinstance(entry, dict):
        report.error(rel(glb), "E022", f"the 3D model has no entry in {CREDITS}")
    elif entry.get("how") != "model" or not set(str(entry.get("licence")).split(" AND ")) <= set(rules["licences"]):
        report.error(f"{CREDITS} [{key}]", "E022", f"'how' must be 'model', and 'licence' one that lets it be passed on: {', '.join(rules['licences'])}")
    elif not re.search(rf"^Licence +{re.escape(entry['licence'])}$", read_text(terms), re.M):
        report.error(rel(terms), "E022", f"the file does not say 'Licence  {entry['licence']}', as {CREDITS} does")


def check_picture_file(report: Report, path: Path, limits: dict, measure: dict | None) -> None:
    where, content = rel(path), path.read_bytes()
    found = webp_header(content)
    sizes = limits.get("sizes") or ([[measure["w"], measure["h"]]] if measure else [])
    if not found:
        report.error(where, "E022", "the file is no still WebP picture")
    elif not sizes:
        report.error(where, "E022", "the picture has no line in measures.json")
    elif list(found[:2]) not in sizes:
        report.error(where, "E022", f"the size is {found[0]} x {found[1]}; it must be {' or '.join(f'{w} x {h}' for w, h in sizes)}")
    if len(content) > limits["max_kb"] * 1024:
        report.error(where, "E022", f"the file has {len(content) / 1024:.0f} KB; at most {limits['max_kb']} KB")


def check_credit(report: Report, where: str, key: str, entry, entries: dict, files: set[str], rules: dict) -> None:
    if not isinstance(entry, dict):
        report.error(where, "E022", "every entry must be a mapping")
        return
    if "same_as" in entry:
        if len(entry) > 1:
            report.error(where, "E022", "'same_as' stands alone: the other entry says the rest")
        if entry["same_as"] not in files or entry["same_as"] not in entries:
            report.error(where, "E022", f"'same_as' leads to '{entry['same_as']}', which has no picture of its own")
        if key in files:
            report.error(where, "E022", "the entry says 'same_as', but it has a picture of its own")
        return
    how = entry.get("how")
    if how not in rules["how"]:
        report.error(where, "E022", f"'how' is '{how}'; allowed: {', '.join(rules['how'])}")
        return
    for field in rules["how"][how]:
        if is_empty(entry.get(field)):
            report.error(where, "E022", f"'{field}' is empty; '{how}' needs it")
    for field in entry:
        if field not in rules["fields"]:
            report.error(where, "E022", f"unknown field '{field}'; allowed: {', '.join(rules['fields'])}, or same_as alone")
    for field in ("from", "file"):
        if not is_empty(entry.get(field)) and not re.match(r"https?://", str(entry[field])):
            report.error(where, "E022", f"'{field}' must be a link")
    if not is_empty(entry.get("commit")) and not isinstance(entry["commit"], str):
        report.error(where, "E022", "'commit' must be quoted, or YAML reads it as a number")
    check_date(report, where, "made", entry.get("made"))
    if how == "none" and key in files:
        report.error(where, "E022", "'how' is 'none', but there is a picture")
    elif how != "none" and key not in files:
        report.error(where, "E022", f"pictures/{key}{'.glb' if key.startswith('3d/') else '.webp'} does not exist")


def check_tiles(report: Report, entries: dict) -> None:
    """The robots and models that stand for a type or a folder are pages and rows of that type or folder."""
    robots = {f"robots/{page_slug(path)}": (load_frontmatter(path)[0] or {}).get("types") for path in wiki_pages("robots")}
    rows = {f"{folder.parent.name}/{row.get('id')}": [folder.name] for folder, row in readable_rows()}
    tiles = load_yaml(ROOT / TILES)
    for words, known in (("robot_types", robots), *((shelf.folders, rows) for shelf in SHELVES.values())):
        for word, key in tiles[words].items():
            if word not in fixed_words(words):
                report.error(TILES, "E022", f"'{word}' is not in {words} of tools/words.yaml")
            elif word not in as_list(known.get(key)):
                report.error(TILES, "E022", f"'{key}' does not belong to '{word}'")
    for words in ("stages", "paper_topics"):
        for word, key in tiles[words].items():
            if word not in fixed_words(words) or not (PICTURES / f"{key}.webp").is_file():
                report.error(TILES, "E022", f"'{word}' is not in {words} of tools/words.yaml, or 'pictures/{key}.webp' does not exist")
    for key in tiles["link_picture"]:
        if f"line-up/{key}" not in entries:
            report.error(TILES, "E022", f"'{key}' has no picture in pictures/line-up/")


def missing_pictures(entries: dict, names: dict[str, set[str] | None]) -> str:
    counts = []
    for folder, thing in (("robots", "robots"), ("components", "components"), ("lab-tools", "lab tools"), ("programs", "tools of the AI toolbox")):
        without = sum(f"{folder}/{name}" not in entries for name in names[folder])
        if without:
            counts.append(f"{without} of {len(names[folder])} {thing}")
    return f"Nobody has looked for a picture yet: {', '.join(counts)}" if counts else ""


def check_registry(report: Report, schema: dict) -> dict[str, dict]:
    try:
        data = load_yaml(ROOT / REGISTRY) or {}
    except (yaml.YAMLError, ValueError) as exc:
        report.error(REGISTRY, "E009", "invalid YAML: " + str(exc).splitlines()[0])
        return {}
    entries = data.get("sources")
    if not isinstance(entries, list):
        report.error(REGISTRY, "E009", "'sources' must be a list")
        return {}

    rules = schema["registry"]
    found: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            report.error(REGISTRY, "E009", "every entry must be a mapping")
            continue
        ident = entry.get("id")
        where = f"{REGISTRY} [{ident or '?'}]"
        for field in rules["required"]:
            if is_empty(entry.get(field)):
                report.error(where, "E009", f"'{field}' is empty")
        if ident:
            if not KEBAB.fullmatch(str(ident)):
                report.error(where, "E009", "the id must be kebab-case")
            if ident in found:
                report.error(where, "E009", "duplicate id")
            found[ident] = entry
        for field, allowed in rules["enums"].items():
            check_enum(report, where, field, entry.get(field), allowed)

        for block in ("pinned", "baseline"):
            commit = dig(entry, block, "commit")
            if not is_empty(commit) and not isinstance(commit, str):
                report.error(where, "E009", f"{block}.commit must be quoted, or YAML reads it as a number")

        package = entry.get("package")
        if package is not None and not (isinstance(package, dict) and len(package) == 1 and set(package) <= set(rules["package"]) and all(package.values())):
            report.error(where, "E009", f"'package' must be one site ({' or '.join(rules['package'])}) and one name")

        checked = check_date(report, where, "last_checked", entry.get("last_checked"))
        if checked and entry.get("status") in ("trial", "in-use"):
            limit = rules["stale_check_days"]
            if (TODAY - checked).days > limit:
                report.warn(where, "W002", f"last checked {checked}, more than {limit} days ago")

        for path in entry.get("used_in") or []:
            if not (ROOT / path).exists():
                report.error(where, "E010", f"used_in path '{path}' does not exist")
        bench = dig(entry, "benchmark", "path")
        if bench and not (ROOT / "sources" / bench).exists():
            report.error(where, "E010", f"benchmark path 'sources/{bench}' does not exist")

        history = entry.get("history")
        if isinstance(history, list):
            for item in history:
                if not isinstance(item, dict) or as_date(item.get("date")) is None or is_empty(item.get("event")):
                    report.error(where, "E009", "every history entry needs a date and an event")

        adapted = entry.get("relation") in ("distilled", "copied")
        if adapted and entry.get("status") not in ("rejected", "retired") and is_empty(entry.get("notice")):
            report.error(where, "E009", "distilled and copied sources need a 'notice' for NOTICE")
    return found


def check_toolbox(report: Report, schema: dict, registry: dict[str, dict]) -> None:
    """Every live entry for an AI agent has its row in the toolbox, with fixed words, and no other entry has one."""
    rules = schema["registry"]["toolbox"]
    kinds = list(fixed_words(rules["kinds"]))
    low, high = rules["does_letters"]
    for ident, entry in registry.items():
        where, row = f"{REGISTRY} [{ident}]", entry.get("toolbox")
        if entry.get("kind") not in kinds:
            if row is not None:
                report.error(where, "E024", f"'toolbox' is only for the kinds {', '.join(kinds)}")
            continue
        if row is None and entry.get("status") in ("rejected", "retired"):
            continue
        if not isinstance(row, dict):
            report.error(where, "E024", "'toolbox' is missing: its row in the AI toolbox, see sources/README.md")
            continue
        for field in rules["required"]:
            if is_empty(row.get(field)):
                report.error(where, "E024", f"'toolbox.{field}' is empty")
        for field in row:
            if field not in rules["required"] + rules["optional"]:
                report.error(where, "E024", f"unknown field 'toolbox.{field}'; allowed: {', '.join(rules['required'] + rules['optional'])}")
        for field in rules["lists"]:
            check_list(report, where, f"toolbox.{field}", row.get(field), None)
        for field, words in rules["enums"].items():
            check_enum(report, where, f"toolbox.{field}", row.get(field), list(fixed_words(words)))
        does = str(row.get("does") or "")
        if does and not low <= len(does) <= high:
            report.error(where, "E024", f"'toolbox.does' has {len(does)} letters; it needs {low} to {high}")
        care = row.get("care")
        if "care" in row and (not isinstance(care, str) or not 0 < len(care) <= rules["care_letters"]):
            report.error(where, "E024", f"'toolbox.care' has {len(str(care or ''))} letters; it needs 1 to {rules['care_letters']}")
        in_a_skill = any(str(path).startswith("skills/") for path in entry.get("used_in") or [])
        if row.get("proof") not in (None, "claimed") and not in_a_skill and dig(entry, "benchmark", "status") != "run":
            report.error(where, "E024", f"'{row['proof']}' needs a skill in 'used_in', or a 'benchmark' that was run, which says what was tried here; otherwise it is 'claimed'")
        if not re.match(r"https?://", str(entry.get("url"))):
            report.error(where, "E024", "'url' must be a link")


def check_source_notes(report: Report, schema: dict, registry: dict[str, dict]) -> None:
    for path in sorted((ROOT / "sources").glob("*.md")):
        if path.name == "README.md":
            continue
        where = rel(path)
        if not KEBAB.fullmatch(path.stem):
            report.error(where, "E006", "the file name must be the kebab-case slug")
        data, problem = load_frontmatter(path)
        if problem:
            report.error(where, "E001", problem)
            continue
        if data.get("type") != "source":
            report.error(where, "E005", "triage notes in sources/ need 'type: source'")
        for field in schema["source_note"]["required"]:
            if is_empty(data.get(field)):
                report.error(where, "E002", f"'{field}' is empty")
        if data.get("registry") and data["registry"] not in registry:
            report.error(where, "E011", f"registry id '{data['registry']}' is not in {REGISTRY}")
        check_date(report, where, "read_on", data.get("read_on"))


def check_candidates(report: Report, schema: dict, registry: dict[str, dict]) -> None:
    """What waits for a row or a page in sources/candidates/: known fields and words, nothing twice, nothing that has its row already."""
    rules = schema["candidates"]
    done = {
        "id": "\n".join(read_text(path) for path in (ROOT / "wiki" / "papers").glob("*.yaml")),
        "url": "\n".join(read_text(path) for path in (ROOT / "wiki" / "education").glob("*.yaml")),
        "repo": "",
    }
    origins = {"wiki", "plan", "search", *registry}
    for path in sorted((ROOT / "sources" / "candidates").glob("*.yaml")):
        where, rule = rel(path), rules["files"].get(path.name)
        if not rule:
            report.error(where, "E027", "no rule for this file in tools/schema.yaml, 'candidates'")
            continue
        try:
            data = load_yaml(path) or {}
        except yaml.YAMLError as exc:
            report.error(where, "E027", "the file does not read: " + str(exc).splitlines()[0])
            continue
        seen: set[str] = set()
        for row in data.get("waiting") or []:
            name = f"{where} ({row.get('id')})"
            key = str(row.get(rule["key"]) or "")
            for field in rule["required"]:
                if is_empty(row.get(field)):
                    report.error(name, "E027", f"'{field}' is empty")
            for field in row:
                if field not in rule["required"] + rule["optional"]:
                    report.error(name, "E027", f"unknown field '{field}'")
            for field, words in rule["words"].items():
                check_enum(report, name, field, row.get(field), list(fixed_words(words)) if isinstance(words, str) else words)
            for origin in as_list(row.get("from")):
                if origin not in origins:
                    report.error(name, "E027", f"'from' names '{origin}', which is not in {REGISTRY}, nor wiki, plan or search")
            if len(str(row.get("why") or "")) > rules["why_letters"]:
                report.error(name, "E027", f"'why' has {len(row['why'])} letters; at most {rules['why_letters']}")
            for page in row.get("pages") or []:
                if not (ROOT / "wiki" / f"{page}.md").exists() and not (ROOT / "wiki" / page / "README.md").exists():
                    report.error(name, "E027", f"page 'wiki/{page}' does not exist")
            for file in row.get("named_in") or []:
                if not (ROOT / file).exists():
                    report.error(name, "E027", f"'{file}' does not exist")
            if key in seen:
                report.error(name, "E027", f"'{key}' stands here twice")
            elif key and re.search(re.escape(key) + r"(?![\w.-])", done[rule["key"]]):
                report.error(name, "E027", f"'{key}' has its row in the wiki: delete it here")
            seen.add(key)
        for row in data.get("refused") or []:
            name = f"{where} ({row.get('id') or row.get('name')})"
            if is_empty(row.get("why")) and is_empty(row.get("better")):
                report.error(name, "E027", "'why' or 'better' must give the reason")
            if check_date(report, name, "date", row.get("date")) is None:
                report.error(name, "E027", "'date' is empty")
            key = str(row.get(rule["key"]) or "")
            if key and key in seen:
                report.error(name, "E027", f"'{key}' waits and is refused, or stands here twice")
            seen.add(key)


def check_skills(report: Report, schema: dict, registry: dict[str, dict]) -> None:
    rules = schema["skill"]
    prefixes = tuple(prefix + "-" for prefix in rules["prefixes"])
    declared: dict[str, set] = {}

    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = path.parent.name
        skill = f"skills/{name}"
        where = rel(path)
        data, problem = load_frontmatter(path)
        if problem:
            report.error(where, "E001", problem)
            continue
        if data.get("name") != name:
            report.error(where, "E014", "'name' must match the folder name")
        if not name.startswith(prefixes):
            report.warn(where, "W003", "the name has no known category prefix (see skills/README.md)")
        for field in rules["required"]:
            if is_empty(data.get(field)):
                report.error(where, "E002", f"'{field}' is empty")

        meta = data.get("metadata")
        if not isinstance(meta, dict):
            report.error(where, "E002", "'metadata' with sources, evidence and last_verified is missing")
            continue
        if not isinstance(meta.get("sources"), list):
            report.error(where, "E002", "'metadata.sources' must be a list ([] when written here)")
        for field in ("evidence", "last_verified"):
            if is_empty(meta.get(field)):
                report.error(where, "E002", f"'metadata.{field}' is empty")
        check_enum(report, where, "metadata.evidence", meta.get("evidence"), rules["evidence"])
        check_date(report, where, "metadata.last_verified", meta.get("last_verified"))

        ids = meta.get("sources") if isinstance(meta.get("sources"), list) else []
        declared[skill] = set(ids)
        for ident in ids:
            entry = registry.get(ident)
            if entry is None:
                report.error(where, "E011", f"source '{ident}' is not in {REGISTRY}")
            elif not any(p.rstrip("/") == skill or p.startswith(skill + "/") for p in entry.get("used_in") or []):
                report.error(where, "E012", f"registry entry '{ident}' does not list {skill} in used_in")

    for ident, entry in registry.items():
        for used in entry.get("used_in") or []:
            parts = used.strip("/").split("/")
            if len(parts) >= 2 and parts[0] == "skills":
                skill = f"skills/{parts[1]}"
                if skill in declared and ident not in declared[skill]:
                    report.error(
                        f"{REGISTRY} [{ident}]",
                        "E012",
                        f"lists {skill} in used_in, but that skill's metadata.sources does not name '{ident}'",
                    )


def strip_code(text: str) -> str:
    text = FENCED_CODE.sub("", text)
    text = HTML_COMMENT.sub("", text)
    return INLINE_CODE.sub("", text)


def anchors(path: Path, cache: dict[Path, set]) -> set:
    if path not in cache:
        seen: dict[str, int] = {}
        found = set()
        for heading in HEADING.findall(HTML_COMMENT.sub("", FENCED_CODE.sub("", read_text(path)))):
            slug = heading_slug(re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading))
            count = seen.get(slug, 0)
            found.add(slug if count == 0 else f"{slug}-{count}")
            seen[slug] = count + 1
        found.update(ROW_ANCHOR.findall(read_text(path)))
        cache[path] = found
    return cache[path]


def check_links(report: Report) -> None:
    cache: dict[Path, set] = {}
    for path in iter_markdown():
        where = rel(path)
        for match in LINK.finditer(strip_code(read_text(path))):
            target = match.group(1)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / urllib.parse.unquote(file_part)).resolve() if file_part else path
            if not dest.exists():
                report.error(where, "E007", f"broken link: {target}")
            elif anchor and dest.is_file() and dest.suffix == ".md" and anchor.lower() not in anchors(dest, cache):
                report.error(where, "E007", f"no heading for '#{anchor}' in {file_part or path.name}")


def check_tables(report: Report) -> None:
    """Every column of a table has a name, because a screen reader and an AI read a cell by it."""
    for path in iter_markdown():
        text = re.sub(r"^(```|~~~).*?^\1", "", read_text(path), flags=re.S | re.M)  # a name may be written as code, so only blocks go
        lines = text.splitlines()
        for head, rule in zip(lines, lines[1:]):
            if re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+\s*", rule) and not all(cell.strip() for cell in head.strip()[1:-1].split("|")):
                report.error(rel(path), "E018", f"a column has no name: {head.strip()[:60]}")


def check_ai_test(report: Report) -> None:
    """The answers of the AI test must still stand on the pages they name."""
    path = ROOT / "tools" / "ai-test" / "questions.yaml"
    for question in load_yaml(path):
        where = f"{rel(path)} [{question.get('id')}]"
        missing = [page for page in question["pages"] if not (ROOT / page).exists()]
        if missing:
            report.error(where, "E016", f"page '{missing[0]}' does not exist")
        elif question["pages"]:
            text = "\n".join(read_text(ROOT / page) for page in question["pages"])
            for pattern in question.get("proof") or question["must"]:
                if not re.search(pattern, text, re.I):
                    report.error(where, "E016", f"'{pattern}' is no longer on its pages: correct the answer")


def check_search_test(report: Report) -> None:
    """The pages that the test of the website's search expects exist, with their type of robot or their kind of component or lab tool."""
    path = "tools/site/search-test.yaml"
    for question in load_yaml(ROOT / path):
        where = f"{path} [{question.get('ask')}]"
        if not isinstance(question.get("ask"), str) or not question.get("pages"):
            report.error(where, "E023", "a question needs `ask`, in quotes when it is a number, and `pages`")
            continue
        for page in question["pages"]:
            file, _, choice = page.partition("#")[0].partition("?")
            folder = Path(file).parent.name
            allowed = {f"kind={kind}" for kind, about in kinds().items() if about["folder"] == folder}
            if folder in ("robots", "courses"):
                allowed = {f"type={word}" for word in fixed_words("robot_types")} if folder == "robots" else {f"stage={word}" for word in fixed_words("stages")}
            if not (ROOT / file).is_file():
                report.error(where, "E023", f"page '{file}' does not exist")
            elif choice and choice not in allowed:
                report.error(where, "E023", f"'{choice}' is no filter of {file}")


def check_manifests(report: Report) -> None:
    """The plugin says the same thing in Claude Code's manifest and in the shared one that Codex reads."""
    claude, shared, claude_shop, codex_shop = (
        json.loads(read_text(ROOT / path))
        for path in (".claude-plugin/plugin.json", "plugin.json", ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")
    )
    for field in ("name", "description", "author", "homepage", "repository", "license", "keywords"):
        if claude.get(field) != shared.get(field):
            report.error("plugin.json", "E017", f"'{field}' differs from .claude-plugin/plugin.json")
    if claude_shop["plugins"][0].get("description") != claude["description"]:
        report.error(".claude-plugin/marketplace.json", "E017", "the plugin's description differs from .claude-plugin/plugin.json")
    if {shop["plugins"][0].get("name") for shop in (claude_shop, codex_shop)} != {claude["name"]}:
        report.error(".agents/plugins/marketplace.json", "E017", "the plugin's name differs from .claude-plugin/plugin.json")


def check_generated(report: Report) -> None:
    try:
        stale = build_index.out_of_date()
    except (Exception, SystemExit) as exc:  # a broken registry or page must not hide the other findings
        report.error("tools/build_index.py", "E008", f"could not build the generated sections: {exc}")
        return
    for path in stale:
        report.error(rel(path), "E008", "generated section is out of date: run uv run tools/build_index.py")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--warnings-as-errors", action="store_true", help="exit 1 on warnings too")
    parser.add_argument("--old-prices", action="store_true", help="warn about prices that are older than schema.yaml allows")
    args = parser.parse_args()
    utf8_output()

    schema = load_yaml(ROOT / "tools" / "schema.yaml")
    report = Report()
    registry = check_registry(report, schema)
    check_toolbox(report, schema, registry)
    check_models(report, schema, check_makers(report, schema), args.old_prices)
    check_sets(report, schema)
    check_pages(report, schema)
    check_courses(report, schema)
    check_papers(report, schema)
    check_faults(report, schema)
    check_calculators(report)
    check_playbooks(report)
    check_source_notes(report, schema, registry)
    check_candidates(report, schema, registry)
    check_skills(report, schema, registry)
    open_pictures = check_pictures(report, schema, registry)
    check_links(report)
    check_tables(report)
    check_ai_test(report)
    check_search_test(report)
    check_manifests(report)
    check_generated(report)

    for level, where, code, message in sorted(report.items, key=lambda item: (item[0] != "error", item[1], item[2])):
        print(f"{level.upper():7} {code} {where}: {message}")
    if open_pictures:
        print(open_pictures)
    errors, warnings = report.count("error"), report.count("warning")
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors or (args.warnings_as_errors and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
