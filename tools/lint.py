#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Check the wiki: page frontmatter, file names, links, the source registry, the makers, the models,
skills and the generated sections. Errors exit 1; warnings, such as stale pages, do not.

  uv run tools/lint.py
  uv run tools/lint.py --warnings-as-errors
  uv run tools/lint.py --old-prices           also name every model whose price is older than 90 days

Allowed fields and values come from tools/schema.yaml, and the fixed lists of words from tools/words.yaml.
"""

from __future__ import annotations

import argparse
import datetime as dt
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
    ROOT,
    WIKI_SECTIONS,
    as_date,
    as_list,
    dig,
    fixed_words,
    heading_slug,
    is_empty,
    iter_markdown,
    load_frontmatter,
    load_yaml,
    makers,
    model_files,
    model_rows,
    page_slug,
    read_text,
    rel,
    replace_index,
    utf8_output,
    wiki_pages,
)

TODAY = dt.date.today()
REGISTRY = "sources/registry.yaml"
MAKERS = "sources/makers.yaml"

LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCED_CODE = re.compile(r"^(```|~~~)[^\n]*\n.*?^\1[^\n]*$", re.S | re.M)
INLINE_CODE = re.compile(r"`[^`\n]*`")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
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
    """Every key is in tools/words.yaml, and every value a number, a range or, for a size, two or three numbers."""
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
        elif key == "size_mm":
            if not SIZE.fullmatch(str(value)):
                report.error(where, "E020", f"'size_mm' is '{value}'; write \"45.2 x 24.7 x 35\" or \"Ø57 x 46\"")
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
    rules, kinds = schema["model"], fixed_words("component_kinds")
    slugs = {page_slug(path) for path in wiki_pages("components")}
    seen: dict[str, str] = {}
    for path in model_files():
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
            for field in rules["fields"]:
                if field not in row:
                    report.error(where, "E020", f"'{field}' is missing; leave it empty when it is unknown")
                elif field in rules["required"] and is_empty(row[field]):
                    report.error(where, "E020", f"'{field}' is empty")
            for field in row:
                if field not in rules["fields"] + rules["optional"]:
                    report.error(where, "E020", f"unknown field '{field}'; allowed: {', '.join(rules['fields'] + rules['optional'])}")
            if ident in seen:
                report.error(where, "E020", f"the id is also in {seen[ident]}")
            seen[ident] = rel(path)
            maker, kind = row.get("maker"), row.get("kind")
            if not is_empty(maker) and maker not in known_makers:
                report.error(where, "E019", f"maker '{maker}' is not in {MAKERS}")
            if not KEBAB.fullmatch(str(ident)) or (not is_empty(maker) and not str(ident).startswith(f"{maker}-")):
                report.error(where, "E020", "the id must be <maker>-<model> in kebab-case")
            check_enum(report, where, "kind", kind, list(kinds))
            if dig(kinds, kind, "folder") not in (None, path.parent.name):
                report.error(where, "E005", f"kind '{kind}' belongs in folder '{kinds[kind]['folder']}/'")
            check_enum(report, where, "figures_from", row.get("figures_from"), list(fixed_words("figures_from")))
            check_specs(report, where, row.get("specs"))
            check_list(report, where, "interfaces", row.get("interfaces"), None)
            check_price(report, where, row.get("price"), rules, old_prices)
            check_date(report, where, "checked", row.get("checked"))
            if not is_empty(row.get("docs")) and not re.match(r"https?://", str(row["docs"])):
                report.error(where, "E020", "'docs' must be a link")
            if not is_empty(row.get("page")) and row["page"] not in slugs:
                report.error(where, "E020", f"page '{row['page']}' does not exist")


def readable_rows() -> list[tuple[Path, dict]]:
    """The rows, or none when a file does not read: check_models has reported that."""
    try:
        return [(folder, row) for folder, row in model_rows() if isinstance(row, dict)]
    except (yaml.YAMLError, ValueError, TypeError):
        return []


def check_component(report: Report, where: str, path: Path, data: dict, schema: dict, known_makers: set[str]) -> None:
    """A component's page is in the folder of its kinds. Its figures and prices stand in models.yaml, and nowhere on the page by hand."""
    folder, folders, kinds = path.parent.name, fixed_words("component_folders"), fixed_words("component_kinds")
    if folder not in folders:
        report.error(where, "E005", f"components go in one of: {', '.join(folders)}")
        return
    for kind in as_list(data.get("kind")):
        if kind in kinds and folder != kinds[kind]["folder"]:
            report.error(where, "E005", f"kind '{kind}' belongs in folder '{kinds[kind]['folder']}/', not in '{folder}/'")
    if not (path.parent / "models.yaml").exists():  # BRIDGE: goes away with the last folder without a models.yaml
        for maker in as_list(data.get("maker")):
            if not isinstance(maker, str) or maker not in known_makers:
                report.error(where, "E019", f"maker '{maker}' is not in {MAKERS}")
        return
    for field in schema["types"]["part"]["in_rows"]:
        if field in data:
            report.error(where, "E002", f"'{field}' stands in models.yaml now, not on the page: see docs/frontmatter.md")
    rows = [row for _, row in readable_rows() if row.get("page") == page_slug(path)]
    here = {row.get("kind") for row in rows if dig(kinds, row.get("kind"), "folder") == folder}
    if not here:
        report.error(where, "E020", f"no model in {rel(path.parent)}/models.yaml names this page")
    elif here != set(as_list(data.get("kind"))):
        report.error(where, "E003", f"'kind' must name the kinds of the page's models in this folder: {', '.join(sorted(map(str, here)))}")
    by_hand = replace_index(read_text(path), "", MODELS_START, MODELS_END) or read_text(path)
    for amount in AMOUNT.findall(strip_code(by_hand)):
        report.error(where, "E021", f"'{amount.strip()}': a price stands only in models.yaml; say it in words")


def check_pages(report: Report, schema: dict, known_makers: set[str]) -> None:
    stale_days = schema["stale_days"]
    software_folders = schema["software_folders"]
    for section in WIKI_SECTIONS:
        allowed_types = schema["sections"][section]
        for path in wiki_pages(section):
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
                report.error(where, "E005", f"type '{kind}' does not belong in wiki/{section}/ (expected: {expected})")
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
            check_source_list(report, where, read_text(path))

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
            if kind == "part":
                check_component(report, where, path, data, schema, known_makers)
            if section == "software":
                folder = path.parent.name
                if folder not in software_folders:
                    report.error(where, "E005", f"software goes in one of: {', '.join(software_folders)}")
                elif data.get("area") and data["area"] not in software_folders[folder]:
                    report.error(where, "E005", f"area '{data['area']}' does not match folder '{folder}/'")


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
    known_makers = check_makers(report, schema)
    check_models(report, schema, known_makers, args.old_prices)
    check_pages(report, schema, known_makers)
    check_source_notes(report, schema, registry)
    check_skills(report, schema, registry)
    check_links(report)
    check_tables(report)
    check_ai_test(report)
    check_manifests(report)
    check_generated(report)

    for level, where, code, message in sorted(report.items, key=lambda item: (item[0] != "error", item[1], item[2])):
        print(f"{level.upper():7} {code} {where}: {message}")
    errors, warnings = report.count("error"), report.count("warning")
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors or (args.warnings_as_errors and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
