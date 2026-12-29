#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Write the wiki's generated sections.

Generated: the tables in README.md, in each wiki section's README, in the README of each folder of components and of lab tools and in skills/README.md, the table of
models on the page of a component or a lab tool (from the models.yaml files), the page of each set of lab tools (from sets.yaml), the path, the ways and the
courses of wiki/education/, the models of robots, the faults, the papers of each topic and those that a page names (from the rows of wiki/papers/), the stages of playbooks/, the AI toolbox and the summary in sources/README.md, and NOTICE (from the registry's distilled and copied entries).
The text between the markers and the whole of NOTICE are overwritten, so edit the pages, the rows and the registry, never the output.

  uv run tools/build_index.py           write whatever changed
  uv run tools/build_index.py --check   report only; exit 1 when anything is out of date
"""

from __future__ import annotations

import argparse
import functools
import os
import re
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from common import (
    INDEX_END,
    INDEX_START,
    MODELS_END,
    MODELS_START,
    PAPERS_END,
    PAPERS_START,
    ROOT,
    SERIES,
    SHELVES,
    WIKI_SECTIONS,
    any_page,
    as_list,
    cad_files,
    cost_words,
    courses,
    dig,
    dollars,
    faults,
    fixed_words,
    folders,
    heading_slug,
    kinds,
    load_frontmatter,
    load_yaml,
    makers,
    model_rows,
    mount_of,
    page_file,
    page_slug,
    papers,
    picks_first,
    picture_credits,
    read_text,
    rel,
    replace_index,
    section_of,
    tool_sets,
    utf8_output,
    ways,
    wiki_pages,
    write_text,
)

STATUS_TITLES = {
    "in-use": "In use",
    "trial": "Trial",
    "planned": "Planned",
    "watching": "Watching",
    "rejected": "Rejected",
    "retired": "Retired",
}


# The ways a robot moves, in the order of the Atlas's second table; tools/schema.yaml allows the same words.
DRIVES = {
    "differential": "two driven wheels, with casters or balancing",
    "skid-steer": "four or more driven wheels that do not steer",
    "omni": "three or more omni wheels; moves sideways",
    "mecanum": "four mecanum wheels; moves sideways",
    "swerve": "wheels that are driven and steered, powered casters among them; moves sideways",
    "ackermann": "steers with some of its wheels, like a car",
    "tracks": "two tracks",
    "legs": "walks",
    "flying": "flies",
    "thrusters": "propellers push it through the water",
}


def cell(value) -> str:
    """One table cell: lists joined, pipes escaped, empty shown as a dash."""
    if value is None or value == "" or value == [] or value == {}:
        return "—"
    if isinstance(value, list):
        value = ", ".join(str(item) for item in value)
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def table(headers: list[str], rows: list[list[str]], empty: str = "_No pages yet._") -> str:
    if not rows:
        return empty
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def href(target: Path, base: Path) -> str:
    return os.path.relpath(target, base).replace(os.sep, "/")


def pages(section: str) -> list[tuple[Path, dict]]:
    """Pages whose frontmatter reads; the lint reports the others."""
    found = []
    for path in wiki_pages(section):
        data, _ = load_frontmatter(path)
        if data:
            found.append((path, data))
    return found


def by(*keys: str) -> Callable:
    return lambda item: tuple(str(item[1].get(key) or "").lower() for key in keys)


def name_link(path: Path, data: dict, base: Path) -> str:
    return f"[{cell(data.get('name') or page_slug(path))}]({href(path, base)})"


def cost_text(cost) -> str:
    words = cost_words(cost)
    return cell(f"{words} ({cost['as_of']})" if words and cost.get("as_of") else words)


def difficulty_text(level) -> str:
    """How hard a robot is to build, with the scale's name for the number: "3 (Medium)"."""
    name = dig(fixed_words("build_difficulty"), level, "name")
    return cell(f"{level} ({name})" if name else level)


def strings_in(value) -> set[str]:
    """Every string anywhere inside a nested value, such as a robot's stack."""
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        return set().union(*(strings_in(item) for item in value))
    return {value.strip()} if isinstance(value, str) else set()


def short_name(path: Path, data: dict) -> str:
    """A page's name without what stands in brackets at its end."""
    return re.sub(r"\s*\([^)]*\)$", "", str(data.get("name") or path.stem))


def robots_index() -> str:
    base = ROOT / "wiki" / "robots"
    names = {word: about["name"] for word, about in fixed_words("robot_types").items()}
    robots = sorted(pages("robots"), key=type_then_cost(list(names)))
    rows = [
        [
            name_link(path, d, base),
            cell([names.get(word, word) for word in d.get("types") or []]),
            cell(dig(d, "specs", "arms")),
            cell(dig(d, "specs", "dof")),
            cell(dig(d, "specs", "payload_kg")),
            cost_text(d.get("cost")),
            difficulty_text(dig(d, "build", "difficulty")),
            cell(d.get("openness")),
            cell(d.get("tier")),
            cell(d.get("evidence")),
            cell(d.get("last_verified")),
        ]
        for path, d in robots
    ]
    headers = ["Robot", "Type", "Arms", "DOF", "Payload (kg)", "Cost", "Build", "Openness", "Tier", "Evidence", "Verified"]
    return (
        f"## All robots\n\n{table(headers, rows)}\n\n"
        f"## By type\n\n{types_table(robots, base)}\n\n"
        f"## By how they move\n\n{drives_table(base)}"
    )


# ---- the models of robots, for simulators ----


def models_in(data: dict, form: str) -> list[dict]:
    return [model for model in data.get("models") or [] if form in as_list(model.get("format"))]


def robot_model_link(model: dict) -> str:
    """One model: what it shows, as a link to its folder, then who keeps it and its licence."""
    owner = re.match(r"https://github\.com/([^/]+)/", model["url"])
    licence = "no licence file" if model.get("license") == "none" else model.get("license")
    return f"[{cell(model['shows'])}]({model['url']})" + "".join(f", {cell(word)}" for word in (owner and owner[1], licence) if word)


def robots_with_models() -> list[tuple[Path, dict]]:
    return [(path, d) for path, d in sorted(pages("robots"), key=by("name")) if d.get("models")]


def robot_models_index() -> str:
    """Every robot that names a model in its header, one line each, so that a search for its name gives all that somebody needs."""
    base = ROOT / "wiki" / "robots" / "models"
    forms = fixed_words("model_formats")
    robots = robots_with_models()
    rows = [
        [
            f'<a id="{page_slug(path)}"></a>{name_link(path, d, base)}',
            *("<br>".join(map(robot_model_link, models_in(d, form))) or "—" for form in forms),
            " ".join(f"`{name}`" for name in d.get("loads_as") or []) or "—",
        ]
        for path, d in robots
    ]
    size = ", ".join(f"{sum(bool(models_in(d, form)) for _, d in robots)} {about['name'] if about['name'].isupper() else about['name'].lower()}" for form, about in forms.items())
    head = f"**{len(robots)} robots** with {sum(len(d['models']) for _, d in robots)} links: {size}. {sum(bool(d.get('loads_as')) for _, d in robots)} load by name."
    return f"{head}\n\n{table(['Robot', *(about['name'] for about in forms.values()), 'Loads by name'], rows)}"


def type_then_cost(order: list[str]) -> Callable:
    """Robots of one main type together, in the order of the list of types, by what they cost; those without a known cost at the
    end, by name."""

    def key(item: tuple[Path, dict]) -> tuple:
        data = item[1]
        main = (data.get("types") or [""])[0]
        usd = dig(data, "cost", "usd")
        return order.index(main) if main in order else len(order), usd is None, float(usd or 0), str(data.get("name")).lower()

    return key


def types_table(robots: list[tuple[Path, dict]], base: Path) -> str:
    """One row per type that has a robot: those of which it is the main type, then those of which it is the second."""
    rows = []
    for word, about in fixed_words("robot_types").items():
        main, second = (
            [f"[{cell(short_name(path, d))}]({href(path, base)})" for path, d in robots if word in (d.get("types") or [])[place]]
            for place in (slice(0, 1), slice(1, None))
        )
        if main or second:
            rows.append([about["name"], about["about"], str(len(main) + len(second)), cell(main), cell(second)])
    return table(["Type", "What it is", "Robots", "Main type", "Second type"], rows)


def drives_table(base: Path) -> str:
    """One row per way of moving, with every robot whose page names it in `drive`."""
    robots = [
        (d.get("drive") or [], short_name(path, d), path)
        for path, d in sorted(pages("robots"), key=by("name"))
    ]
    rows = []
    for drive, meaning in DRIVES.items():
        users = [f"[{cell(name)}]({href(path, base)})" for drives, name, path in robots if drive in drives]
        if users:
            rows.append([f"`{drive}`", meaning, ", ".join(users)])
    return table(["Drive", "What it is", "Robots"], rows)


def plain_words(slug: str | None) -> str:
    """'rs485-encoder' as people write it: RS485 encoder."""
    return " ".join(w.upper() if w in ABBREVIATIONS else {"wifi": "Wi-Fi", "poe": "PoE", "grove": "Grove", "ethercat": "EtherCAT", "qwiic": "Qwiic", "gravity": "Gravity", "stemma": "STEMMA", "2d": "2D", "3d": "3D", "a": "A", "c": "C"}.get(w, w) for w in str(slug or "").split("-"))


ABBREVIATIONS = {"can", "pwm", "ttl", "usb", "uart", "i2c", "spi", "csi", "dsi", "pcie", "gpio", "gmsl2", "rs485", "rs422", "rs232", "gmsl", "sdio", "pcb", "cad", "swd", "jtag", "xt30", "xt60", "ec5", "jst", "ph", "ato", "m8", "i2s", "hdmi", "vga", "crsf", "sbus", "ibus", "ppm", "nfc", "rj45", "fakra"}


def job_name(path: Path) -> str:
    """'pcb-design' as the lists show it: PCB Design."""
    return " ".join(word[0].upper() + word[1:] for word in plain_words(page_slug(path)).split())


FIGURES = "The figures are the maker's own, read on the day in the column \"Read\", unless that column names somebody else."
PRICES = "Prices are in USD, without shipping and tax, each with its day."
SHOWN_SPECS = 5  # how many figures of a model the list of all models shows


def spec_value(value) -> str:
    """A figure as people write it: 4,096 and 57 × 46."""
    return f"{value:,}" if isinstance(value, (int, float)) else str(value).replace(" x ", " × ")


def in_a_line(name: str) -> str:
    """A name inside a sentence: "Rated torque" loses its capital, "PSRAM" and "AI speed" keep theirs."""
    return name if name[:2].isupper() else name.lower()


def specs_line(specs: dict) -> str:
    """A model's first figures in one line: "rated torque 0.96 N·m, supply 12-24 V"."""
    known = [(about, specs[key]) for key, about in fixed_words("spec_keys").items() if key in specs]
    return ", ".join(f"{in_a_line(about['name'])} {spec_value(value)} {about['unit']}".strip().replace(" °", "°") for about, value in known[:SHOWN_SPECS])


def price_text(price) -> str:
    if not isinstance(price, dict):
        return "—"
    marketplace = ", marketplace" if price["at"] == "marketplace" else ""
    return f"[{dollars(price['usd'])}]({price['url']}), {price['as_of']}{marketplace}"


def read_cell(row: dict) -> str:
    """When the figures were read, as a link to where, and who gives them when it is not the maker."""
    giver = dig(fixed_words("figures_from"), row.get("figures_from"), "name")
    return f"[{row['checked']}]({row['docs']})" + (f", {giver} figures" if giver else "")


def maker_name(row: dict) -> str:
    return cell(dig(makers(), row.get("maker"), "name"))


def buses(names) -> str:
    return cell(", ".join(map(plain_words, names or [])))


def piece_name(row: dict) -> str:
    """Which piece of its tool a row is: "Flux" of solder, flux and wick. "" for a tool that is one thing."""
    return dig(kinds(), row["kind"], "pieces", row.get("piece")) or ""


def level_text(row: dict) -> str:
    """The level of a lab tool, with its piece: "Flux, budget" or "Budget"."""
    level = fixed_words("pick_levels")[row["level"]]["name"]
    return f"{piece_name(row)}, {level.lower()}" if row.get("piece") else level


def models_table(rows: list[dict]) -> str:
    """The models of one page, with every figure that one of them has. A table for each kind."""
    groups: dict[str, list[dict]] = {}
    for row in rows:
        groups.setdefault(row["kind"], []).append(row)
    several_makers = len({row.get("maker") for row in rows}) > 1
    blocks = []
    for kind, group in groups.items():
        keys = [key for key in fixed_words("spec_keys") if any(key in (row.get("specs") or {}) for row in group)]
        columns = [("Model", lambda row: cell(row["model"]))]
        if group[0].get("level"):  # a lab tool
            columns += [("Level", level_text), ("Take it when", lambda row: cell(row["when"]))]
        if several_makers:
            columns.append(("Maker", maker_name))
        for key in keys:
            about = fixed_words("spec_keys")[key]
            title = f"{about['name']} ({about['unit']})" if about["unit"] else about["name"]
            columns.append((title, lambda row, key=key: cell(spec_value((row.get("specs") or {}).get(key, "")))))
        if not group[0].get("level") or any(row.get("interfaces") for row in group):  # most tools have no plug at all
            columns.append(("Bus or plug", lambda row: buses(row.get("interfaces"))))
        columns += [("Price", lambda row: price_text(row.get("price"))), ("Read", read_cell)]
        if any(row.get("note") for row in group):
            columns.append(("Note", lambda row: cell(row.get("note"))))
        made = table([title for title, _ in columns], [[show(row) for _, show in columns] for row in group])
        blocks.append(f"**{kinds()[kind]['name']}**\n\n{made}" if len(groups) > 1 else made)
    return "\n\n".join([f"{FIGURES} {PRICES}", *blocks, *case_table(rows)])


# ---- the CAD files of components, with holes and heights, for whoever draws a case ----

PLACES = "A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts."
UNCHECKED = "Nobody held these numbers against a real part: measure yours before you print."


def number(value) -> str:
    return f"{value:g}"


def cad_link(file: dict) -> str:
    """One CAD file: its format as the link, then who drew it when it was not the maker, which one of a .zip, its licence and what one must know."""
    drawn = makers().get(file.get("by"), {}).get("name") or file.get("by")
    words = [f"by {drawn}" if drawn else "", f"in it `{file['file']}`" if file.get("file") else "", f"licence {file['licence']}" if file.get("licence") else "", file.get("note") or ""]
    return f"[{fixed_words('cad_formats')[file['format']]['name']}]({file['url']})" + "".join(f", {cell(word)}" for word in words if word)


def close(values: list[float], apart: float = 0.06) -> list[float]:
    """The values without those that differ by less than a drawing's rounding: [3.5, 3.51, 26.5] gives [3.5, 26.5]."""
    found: list[float] = []
    for value in sorted(values):
        if not found or value - found[-1] > apart:
            found.append(value)
    return found


def holes_text(holes: list[list]) -> str:
    """'4 × Ø2.1, 11.4 × 47 apart, the first at (4.8, 2)'. Four holes at the corners of a rectangle are told by their distance."""
    said, sizes = [], close([hole[0] for hole in holes])
    for size, larger in reversed(list(zip(sizes, [*sizes[1:], float("inf")]))):
        same = [hole for hole in holes if size <= hole[0] < larger]
        xs, ys, most = close([x for _, x, _ in same]), close([y for _, _, y in same]), max(hole[0] for hole in same)
        if len(same) == 4 and len(xs) == len(ys) == 2:
            where = f"{number(round(xs[1] - xs[0], 2))} × {number(round(ys[1] - ys[0], 2))} apart, the first at ({number(xs[0])}, {number(ys[0])})"
        else:
            where = "at " + ", ".join(f"({number(x)}, {number(y)})" for _, x, y in same)
        said.append(f"{len(same)} × Ø{number(size)}{f' to {number(most)}' if most > size else ''}, {where}")
    return "; ".join(said)


def mount_cells(mount: dict | None) -> list[str]:
    """The board, its holes, the heights, and what sticks out with the notes, as the tables show them."""
    if not mount:
        return ["—"] * 4
    heights = [f"{number(mount[key])} {word}" for key, word in (("above_mm", "above"), ("below_mm", "below")) if mount.get(key) is not None]
    out = [f"{number(value)} past the {side} edge" for side, value in (mount.get("out_mm") or {}).items()]
    notes = [", ".join(out), "From the maker's drawing" if mount["from"] == "drawing" else "", mount.get("note") or ""]
    return [mount["board_mm"].replace(" x ", " × "), holes_text(mount["holes"]) or "none for screws", ", ".join(heights) or "—", cell(". ".join(filter(None, notes)))]


CASE_COLUMNS = ["CAD file", "Board (mm)", "Holes (mm)", "Parts (mm)", "What stands out (mm), and notes"]


def case_cells(row: dict) -> list[str]:
    return ["; ".join(map(cad_link, cad_files(row))) or "—", *mount_cells(mount_of(row))]


def cases(rows: list[dict]) -> list[tuple[str, list[str]]]:
    """(models, cells) for those with a CAD file or with numbers. Models that share all of it, such as one board with more memory, share a line."""
    shared: dict[tuple, list[str]] = {}
    for row in rows:
        if cad_files(row) or mount_of(row):
            shared.setdefault(tuple(case_cells(row)), []).append(row["model"])
    return [("; ".join(names), list(cells)) for cells, names in shared.items()]


def case_table(rows: list[dict]) -> list[str]:
    """For a component's page: the CAD files of its models, and the numbers that a case needs. Nothing when no model has a file."""
    if not cases(rows):
        return []
    with_numbers = any(mount_of(row) for row in rows)
    width = None if with_numbers else 1
    made = table(["Model", *CASE_COLUMNS[:width]], [[cell(names), *cells[:width]] for names, cells in cases(rows)])
    return [f"**To draw a case or a mount**\n\n{f'{PLACES} {UNCHECKED}' if with_numbers else 'Measure your own part before you print.'}\n\n{made}"]


def rows_with_cad(folder: str) -> list[dict]:
    return [row for path, row in model_rows() if path.name == folder and section_of(row) == "components" and (cad_files(row) or mount_of(row))]


def cad_index() -> str:
    """Every component with a CAD file or with its holes, one line each, so that a search for its name gives all that somebody needs."""
    base = ROOT / "wiki" / "components" / "cad"
    by_slug, blocks, count, numbers = row_pages(), [], 0, 0
    for folder, about in fixed_words(SHELVES["components"].folders).items():
        lines = []
        for row in sorted(rows_with_cad(folder), key=lambda row: (maker_name(row).lower(), row["model"].lower())):
            page = by_slug.get(row.get("page"))
            name = f"[{cell(row['model'])}]({href(page, base)})" if page else cell(row["model"])
            lines.append([f"{name} `{row['id']}`", maker_name(row), *case_cells(row)])
            count, numbers = count + 1, numbers + bool(mount_of(row))
        if lines:
            blocks.append(f"## {about['name']}\n\n{table(['Model', 'Maker', *CASE_COLUMNS], lines)}")
    return "\n\n".join([f"**{count} components** with a CAD file or a drawing, {numbers} of them with their holes and heights as numbers.", f"{PLACES} {UNCHECKED}", *blocks])


@dataclass
class Users:
    """The robots that use a model."""

    own: list[tuple[str, Path]]  # those that name the model itself: name and page
    family: list[tuple[str, Path]]  # those that name its page, which stands for a whole family
    first: dict | None  # the model at which the lists name the robots of the family


@functools.cache
def model_users() -> dict[str, Users]:
    """The robots of each model, by its id. A robot's `stack` names a page's slug or a model's id. The robots of a page belong to the models
    of its main kind from the maker of the first one, because a robot's page names the family and not the model."""
    named: dict[str, list[tuple[str, Path]]] = {}
    for path, d in pages("robots"):
        for slug in strings_in(d.get("stack")):
            named.setdefault(slug, []).append((short_name(path, d), path))
    main_kinds = {page_slug(path): as_list(d.get("kind"))[0] for path, d in pages("components")}
    first: dict[str, dict] = {}
    users = {}
    for _, row in model_rows():
        slug = row.get("page")
        own = named.get(row["id"], []) if row["id"] != slug else []
        if main_kinds.get(slug) == row["kind"] and slug in named:
            first.setdefault(slug, row)
            users[row["id"]] = Users(own, named[slug] if row.get("maker") == first[slug].get("maker") else [], first[slug])
        else:
            users[row["id"]] = Users(own, [], None)
    return users


def robots_line(robots: list[tuple[str, Path]], base: Path) -> str:
    return ", ".join(f"[{cell(name)}]({href(robot, base)})" for name, robot in sorted(set(robots))) or "—"


def folder_kinds(folder: str) -> dict[str, list[dict]]:
    """The models of a folder by their kind, in the order of tools/words.yaml. A kind without a model stays out."""
    rows = [row for path, row in model_rows() if path.name == folder]
    return {kind: here for kind in kinds() if (here := [row for row in rows if row["kind"] == kind])}


def shelf_index(section: str, kinds_head: str) -> str:
    """The folders of the components or of the lab tools, each with its kinds and numbers. One without a row stays out."""
    base = ROOT / "wiki" / section
    rows = []
    for folder, about in fixed_words(SHELVES[section].folders).items():
        here = folder_kinds(folder)
        if here:
            links = [f"[{name}]({folder}/README.md#{heading_slug(name)}) {len(models)}" for kind, models in here.items() for name in [kinds()[kind]["name"]]]
            written = sum(path.parent == base / folder for path, _ in pages(section))
            rows.append([f"[{about['name']}]({folder}/README.md)", about["about"], ", ".join(links), str(sum(map(len, here.values()))), str(written)])
    return table(["Folder", "About", kinds_head, "Models", "Pages"], rows)


def components_index() -> str:
    return shelf_index("components", "Kinds, with their number of models")


def lab_tools_index() -> str:
    """The sets that have all of their tools, then the folders."""
    base = ROOT / "wiki" / "lab-tools"
    levels = fixed_words("pick_levels")
    rows = [
        [f"[{cell(one.name)}]({href(set_page(one), base)})", cell(one.about), str(len(one.lines)), *(sum_text(one.at(level)) for level in levels)]
        for one in ready_sets()
    ]
    heads = ["Set", "What it is for", "Tools", *(about["name"] for about in levels.values())]
    return f"## Sets\n\n{table(heads, rows)}\n\n{SUMS}\n\n## All tools\n\n{shelf_index('lab-tools', 'Tools, with their number of models')}"


# ---- sets of lab tools ----

SUMS = "A sum is added up from the prices of its picks, without shipping and tax, each read on its day. Where a tool has no pick of a level, the nearest cheaper one counts, or else the next dearer one."


@dataclass
class SetLine:
    """One line of a set: a lab tool with its picks, or a component."""

    name: str
    why: str
    rows: list[dict]

    def at(self, level: str) -> list[dict]:
        """What somebody buys at this level: one row, or one for each piece of the tool."""
        order = list(fixed_words("pick_levels"))
        wanted = order.index(level)
        pieces: dict[str | None, list[dict]] = {}
        for row in self.rows:
            pieces.setdefault(row.get("piece"), []).append(row)

        def far(row: dict) -> tuple[bool, int]:
            place = order.index(row["level"]) if row.get("level") else wanted
            return place > wanted, abs(place - wanted)  # the cheaper side comes first

        return [min(picks, key=far) for picks in pieces.values()]


@dataclass
class ToolSet:
    ident: str
    name: str
    about: str
    lines: list[SetLine]
    not_in_sum: str

    def at(self, level: str) -> list[dict]:
        return [row for line in self.lines for row in line.at(level)]


@functools.cache
def ready_sets() -> list[ToolSet]:
    """The sets of wiki/lab-tools/sets.yaml of which every tool has a pick. The others wait."""
    rows = [row for _, row in model_rows()]
    found = []
    for entry in tool_sets():
        lines = []
        for line in entry["tools"]:
            own = [row for row in rows if row["kind"] == line["tool"]] if "tool" in line else [row for row in rows if row["id"] == line["component"]]
            pieces = dig(kinds(), line.get("tool"), "pieces") or {None: ""}
            if set(pieces) <= {row.get("piece") for row in own}:
                lines.append(SetLine(kinds()[line["tool"]]["name"] if "tool" in line else own[0]["model"], line["why"], own))
        if len(lines) == len(entry["tools"]):
            found.append(ToolSet(entry["id"], entry["name"], entry["about"], lines, entry.get("not_in_sum") or ""))
    return found


def set_page(one: ToolSet) -> Path:
    return ROOT / "wiki" / "lab-tools" / "sets" / one.ident / "README.md"


@dataclass
class Sum:
    usd: float
    first: str  # the days on which its prices were read, the oldest and the newest
    last: str
    without: int  # how many of its rows have no price

    @property
    def days(self) -> str:
        return self.first if self.first == self.last else f"{self.first} to {self.last}"


def sum_of(rows: list[dict]) -> Sum:
    prices = [row["price"] for row in rows if row.get("price")]
    days = sorted(str(price["as_of"]) for price in prices) or [""]
    return Sum(round(sum(price["usd"] for price in prices), 2), days[0], days[-1], len(rows) - len(prices))


def sum_text(rows: list[dict]) -> str:
    total = sum_of(rows)
    return f"{dollars(total.usd)}, {total.days}" + (f", and {total.without} without a price" if total.without else "")


def set_index(one: ToolSet) -> str:
    """The tools of one set, with the pick for each level, and the sum of each level."""
    base = set_page(one).parent
    by_slug = row_pages()
    levels = fixed_words("pick_levels")

    def pick(row: dict) -> str:
        page = by_slug.get(row.get("page"))
        name = f"[{cell(row['model'])}]({href(page, base) if page else row['docs']})"
        return f"{name} {price_text(row.get('price')).partition(',')[0]}"

    def tool(line: SetLine) -> str:
        row = line.rows[0]
        folder = kinds()[row["kind"]]["folder"]
        target = ROOT / "wiki" / section_of(row) / folder / "README.md"
        return f"[{cell(line.name)}]({href(target, base)}#{heading_slug(kinds()[row['kind']]['name'])})"

    rows = [[tool(line), cell(line.why), *("<br>".join(map(pick, line.at(level))) for level in levels)] for line in one.lines]
    rows.append(["**Sum**", "", *(f"**{sum_text(one.at(level))}**" for level in levels)])
    rest = f"\n\n**Not in the sum:** {one.not_in_sum}." if one.not_in_sum else ""
    return f"{table(['Tool', 'Why', *(about['name'] for about in levels.values())], rows)}\n\n{SUMS}{rest}"


def new_set(one: ToolSet) -> str:
    """The page of a set that has all of its tools for the first time. What stands around the table is then kept by hand."""
    return f"# {one.name}\n\n{one.about}.\n\n{INDEX_START}\n{INDEX_END}\n"


def row_pages() -> dict[str, Path]:
    """The pages that a row may name, by their slug."""
    return {page_slug(path): path for section in SHELVES for path, _ in pages(section)}


def models_index(folder: str) -> str:
    """Every model of one folder, by kind. The robots of a family stand at its first model. A lab tool has its level in place of the robots."""
    section = folders()[folder]["section"]
    base = ROOT / "wiki" / section / folder
    by_slug = row_pages()
    of_robots = section == "components"

    def used_in(row: dict) -> str:
        users = model_users()[row["id"]]
        if users.first is None or users.first is row:
            return robots_line(users.own + users.family, base)
        if users.own:
            return robots_line(users.own, base)
        return cell(f"see {users.first['model']}") if users.family else "—"

    def line(row: dict) -> list[str]:
        page = by_slug.get(row.get("page"))
        name = f"[{cell(row['model'])}]({href(page, base)})" if page else cell(row["model"])
        specs, bus, price = cell(specs_line(row.get("specs") or {})), buses(row.get("interfaces")), price_text(row.get("price"))
        shared = [specs, bus, price, read_cell(row), cell(row.get("note"))]
        if of_robots:
            return [name, maker_name(row), cell(row["does"]), *shared, used_in(row)]
        return [name, level_text(row), maker_name(row), cell(row["does"]), cell(row["when"]), *shared]

    shared = ["Main figures", "Bus or plug", "Price", "Read", "Note"]
    headers = ["Model", "Maker", "What it does", *shared, "Used in"] if of_robots else ["Model", "Level", "Maker", "What it does", "Take it when", *shared]
    used = "\"Used in\" counts a page's whole family and stands at its first model. " if of_robots else ""
    note = f"{FIGURES} {PRICES} {used}A model without a link has no page of its own."
    names = kinds()
    return "\n\n".join([note, *(f"## {names[kind]['name']}\n\n{table(headers, list(map(line, rows)))}" for kind, rows in folder_kinds(folder).items())])


def new_list(folder: str) -> str:
    """The list of a folder that gets its first model. The line under the title is then kept by hand."""
    about = folders()[folder]
    return f"# {about['name']}\n\nThey {about['about']}.\n\n{INDEX_START}\n{INDEX_END}\n"


def licence_text(data: dict) -> str:
    """The code's licence, and the weights' own terms for a model."""
    weights = data.get("weights_license")
    return f"code {cell(data.get('license'))}; weights: {cell(weights)}" if weights else cell(data.get("license"))


def tools_index(section: str) -> Callable[[], str]:
    def build() -> str:
        base = ROOT / "wiki" / section
        rows = [
            [
                name_link(path, d, base),
                cell(d.get("kind")),
                cell(d.get("area")),
                cell(d.get("support")),
                licence_text(d),
                cell(dig(d, "version", "tested")),
                cell(d.get("agent_access")),
                cell(d.get("last_verified")),
            ]
            for path, d in sorted(pages(section), key=by("area", "name"))
        ]
        return table(["Name", "Kind", "Area", "Support", "Licence", "Tested", "Agent access", "Verified"], rows)

    return build


def concepts_index() -> str:
    base = ROOT / "wiki" / "concepts"
    rows = [
        [name_link(path, d, base), cell(d.get("area")), cell(d.get("summary")), ", ".join(f"[{Path(script).stem}]({href(ROOT / script, base)})" for script in as_list(d.get("calculator"))) or "—"]
        for path, d in sorted(pages("concepts"), key=by("area", "name"))
    ]
    return table(["Concept", "Area", "Summary", "Calculator"], rows)


# ---- education: the path, the ways through it, and the courses ----


def series_pages(kind: str) -> dict[str, dict]:
    """The headers of the pages of a series that are written, by their word, in the order of tools/words.yaml."""
    one = SERIES[kind]
    return {word: data for word in fixed_words(one.words) if one.path(word).is_file() and (data := load_frontmatter(one.path(word))[0])}


def series_link(kind: str, word: str, base: Path) -> str:
    """The name of a stage, topic or playbook, as a link once its page is written."""
    one = SERIES[kind]
    name = fixed_words(one.words)[word]["name"]
    return f"[{name}]({href(one.path(word), base)})" if one.path(word).is_file() else name


def courses_of(stage: str) -> list[dict]:
    """The courses of a stage: those that its page picks first, then those for which it is the main stage, the easiest first."""
    levels = list(fixed_words("course_levels"))
    own = sorted((row for row in courses() if stage in row["stage"]), key=lambda row: (row["stage"][0] != stage, levels.index(row["level"]), row["name"].lower()))
    return picks_first(own, dig(series_pages("stage"), stage, "picks") or [])


def course_by(ident: str) -> dict | None:
    return next((row for row in courses() if row["id"] == ident), None)


def course_price(row: dict) -> str:
    name = fixed_words("course_prices")[row["price"]]["name"]
    return f"{name}, {dollars(row['usd'])}" if row.get("usd") else name


def course_robot(row: dict) -> str:
    """What robot a course needs, in words: "No robot", "A simulated robot" or the name of a robot of the wiki."""
    if row["robot"] in fixed_words("course_robots"):
        return fixed_words("course_robots")[row["robot"]]["name"]
    path = page_file(row["robot"])
    return short_name(path, load_frontmatter(path)[0])


def course_facts(row: dict) -> list[str]:
    """What somebody must know before they begin, in a few words each."""
    facts = [fixed_words("course_kinds")[row["kind"]]["name"], fixed_words("course_levels")[row["level"]]["name"].lower(), course_price(row).lower(), course_robot(row) if course_robot(row)[1].isupper() else course_robot(row)[0].lower() + course_robot(row)[1:]]
    facts += [f"about {row['hours']} hours"] if row.get("hours") else []
    facts += [f"from {row['year']}"] if row.get("year") else []
    return facts + ([f"in {row['language']}"] if row.get("language") else [])


def way_page(way: dict) -> str:
    """The title of the page that belongs to a way."""
    return re.search(r"^# (.+)$", read_text(page_file(way["page"])), re.M).group(1)


def education_index() -> str:
    base = ROOT / "wiki" / "education"
    written = series_pages("stage")

    def start_with(stage: str) -> str:
        row = course_by(next(iter(dig(written, stage, "picks") or []), "")) or next(iter(courses_of(stage)), None)
        return f"[{cell(row['name'])}]({row['url']})" if row else "—"

    rows = [
        [str(number), series_link("stage", stage, base), cell(about["about"]), start_with(stage), cell(dig(written, stage, "build"))]
        for number, (stage, about) in enumerate(fixed_words("stages").items(), 1)
    ]
    blocks = ["## The path", table(["#", "Stage", "Afterwards you can", "Start with", "Build"], rows)]
    if len(written) < len(rows):
        blocks.append("A stage without a link has no page yet.")
    blocks.append(f"**[All {len(courses())} courses](courses/README.md)** in one list: books, videos, tutorials and competitions, with level, price and the robot that each needs.")
    blocks += ["## Ways through it", "Take the stages in the order of your way. Nobody needs all of them. When you build a robot of your own, the twelve [playbooks](../../playbooks/README.md) say what comes next; the last line of each way says where to begin."]
    for way in ways():
        steps = [f"{number}. **{series_link('stage', step['stage'], base)}:** {step['how']}" for number, step in enumerate(way["take"], 1)]
        skip = "; ".join(f"**{fixed_words('stages')[stage]['name']}**, {why}" for stage, why in way["skip"].items())
        own = f" Its own part of the wiki: [{way_page(way)}]({href(page_file(way['page']), base)})." if way.get("page") else ""
        blocks += [f"### {way['name']}", f"{way['about']}.{own}", "\n".join(steps), f"Skip: {skip}.", f"**Then build:** {way['build']}."]
    return "\n\n".join(blocks)


def courses_index() -> str:
    """Every course, by its main stage."""
    base = ROOT / "wiki" / "education" / "courses"

    def line(row: dict) -> list[str]:
        note = ". ".join(filter(None, [f"Also for {fixed_words('stages')[row['stage'][1]]['name']}" if len(row["stage"]) > 1 else "", str(row.get("note") or "")]))
        return [
            f'<a id="{row["id"]}"></a>[{cell(row["name"])}]({row["url"]})',
            cell(row["by"]),
            fixed_words("course_kinds")[row["kind"]]["name"],
            fixed_words("course_levels")[row["level"]]["name"],
            cell(row["teaches"]),
            cell(row["when"]),
            cell(row.get("needs")),
            cell(course_robot(row)),
            course_price(row),
            cell(row.get("year")),
            cell(row.get("hours")),
            cell(row["checked"]),
            cell(note),
        ]

    headers = ["Course", "By", "Kind", "Level", "What it teaches", "Take it when", "Know before", "Robot", "Price", "Year", "Hours", "Read", "Note"]
    blocks = [f"**{len(courses())} courses.** Year is that of the material, and an empty field means that its maker does not say it."]
    for stage, about in fixed_words("stages").items():
        if own := [row for row in courses_of(stage) if row["stage"][0] == stage]:
            blocks.append(f"## {about['name']}\n\n{series_link('stage', stage, base)}: {about['about']}.\n\n{table(headers, list(map(line, own)))}")
    return "\n\n".join(blocks)


def stage_index(stage: str) -> str:
    """The courses that the page of a stage picks, and the way to its others."""
    picks = series_pages("stage")[stage]["picks"]
    others = len(courses_of(stage)) - len(picks)
    lines = []
    for place, ident in enumerate(picks):
        row = course_by(ident)
        note = f" {row['note']}." if row.get("note") else ""
        words = f"{'**Start with ' if place == 0 else '**Then, or instead: '}[{row['name']}]({row['url']})** by {row['by']}"
        lines.append(f"- {words}. {row['teaches']}. Take it when {row['when']}. *{'; '.join(course_facts(row))}.*{note}")
    more = f"[{others} more for this stage](courses/README.md#{heading_slug(fixed_words('stages')[stage]['name'])}) in the list of courses." if others else ""
    return "\n\n".join(filter(None, ["## Learn it from", "\n".join(lines), more]))


# ---- faults ----


def faults_of(group: str) -> list[dict]:
    return [row for row in faults() if row["group"] == group]


def fault_anchor(row: dict) -> str:
    return heading_slug(row["symptom"])


def any_page_link(name: str, base: Path) -> str:
    """A page or a skill that a fault names, by its own name."""
    path = any_page(name)
    data = load_frontmatter(path)[0] or {}
    return f"[{cell('skill ' + data['name'] if path.name == 'SKILL.md' else short_name(path, data))}]({href(path, base)})"


def faults_index() -> str:
    """The symptoms by group, then each fault with its causes in the order in which to check them."""
    base = ROOT / "wiki" / "guides"
    groups = {group: about for group, about in fixed_words("fault_groups").items() if faults_of(group)}
    rows = [[f"[{about['name']}](#{heading_slug(about['name'])})", cell("; ".join(row["symptom"] for row in faults_of(group)))] for group, about in groups.items()]
    blocks = [f"**{len(faults())} faults** in {len(groups)} groups.", table(["Group", "What you see"], rows)]
    for group, about in groups.items():
        blocks.append(f"## {about['name']}")
        for row in faults_of(group):
            causes = [f"{number}. **{one['cause']}.** Check: {one['check']}{'' if one['check'].endswith('?') else '.'} Do: {one['fix']}." for number, one in enumerate(row["causes"], 1)]
            danger = [f"**Danger:** {row['danger']}."] if row.get("danger") else []
            blocks += [f"### {row['symptom']}", *danger, "\n".join(causes), f"More: {', '.join(any_page_link(name, base) for name in row['pages'])}."]
    return "\n\n".join(blocks)


# ---- papers ----


def paper_anchor(row: dict) -> str:
    return heading_slug(row["name"])


def topic_papers(topic: str) -> list[dict]:
    """The papers of a topic: those that its page picks, then the others, the newest first."""
    return picks_first(sorted(papers().get(topic, []), key=lambda row: -row["year"]), dig(series_pages("paper-topic"), topic, "picks") or [])


def paper_links(row: dict) -> str:
    """The ways to a paper and to what it ships, each with its licence."""
    names = {"paper": "Paper", "code": "code", "hardware": "drawings and parts", "site": "site"}
    terms = {key: "no licence, so ask before you use it" if value == "none" else value for key, value in (row.get("license") or {}).items()}
    parts = [f"[{name}]({row['links'][key]})" + (f" ({terms[key]})" if terms.get(key) else "") for key, name in names.items() if row["links"].get(key)]
    return ", ".join(parts + ([f"weights: {terms['weights']}"] if terms.get("weights") else []))


def page_name_link(name: str, base: Path) -> str:
    path = page_file(name)
    return f"[{cell(short_name(path, load_frontmatter(path)[0]))}]({href(path, base)})"


def topic_index(topic: str) -> str:
    base = ROOT / "wiki" / "papers"
    picks = series_pages("paper-topic")[topic]["picks"]
    blocks = ["## The papers"]
    for row in topic_papers(topic):
        first = "Read first. " if row["id"] in picks else ""
        care = f" **Care:** {row['care']}." if row.get("care") else ""
        here = f" In this wiki: {', '.join(page_name_link(name, base) for name in row['pages'])}." if row.get("pages") else ""
        proof = fixed_words("shown_on")[row["shown_on"]]["name"]
        blocks += [
            f"### {row['name']}",
            f"**{row['idea']}.** Use it when {row['when']}.{care}",
            f"{first}*{row['title']}*, {row['by']}, {row['year']}. {paper_links(row)}. Shown {proof[0].lower() + proof[1:]}.{here} Checked on {row['checked']}.",
        ]
    return "\n\n".join(blocks)


def papers_index() -> str:
    """The first paper of each topic, and the topics."""
    base = ROOT / "wiki" / "papers"
    written = series_pages("paper-topic")
    first = [
        [f"[{cell(row['name'])}]({topic}.md#{paper_anchor(row)}), {row['year']}", cell(row["idea"]), cell(row["when"]), series_link("paper-topic", topic, base)]
        for topic in written
        for row in topic_papers(topic)[:1]
    ]
    rows = [[series_link("paper-topic", topic, base), about["about"], ", ".join(f"[{cell(row['name'])}]({topic}.md#{paper_anchor(row)})" for row in topic_papers(topic)) or "none yet"] for topic, about in fixed_words("paper_topics").items()]
    return "\n\n".join(["## Begin with these", "The one to read first in each topic.", table(["Paper", "Its idea", "Use it when", "Topic"], first), "## Topics", table(["Topic", "Its papers answer", "Papers"], rows)])


def papers_on(path: Path) -> list[tuple[str, dict]]:
    """The papers whose row names this page, the newest first."""
    name = rel(path).removeprefix("wiki/").removesuffix(".md").removesuffix("/README")
    return sorted(((topic, row) for topic, rows in papers().items() for row in rows if name in (row.get("pages") or [])), key=lambda item: (-item[1]["year"], item[1]["name"].lower()))


def with_papers(text: str, path: Path) -> str:
    """The text of a page with the papers that name it, before its sources. The heading and its marks come and go with the papers."""
    text = re.sub(rf"{PAPERS_START}\n.*?{PAPERS_END}\n\n", "", text, flags=re.S)
    lines = [f"- **[{row['name']}]({href(ROOT / 'wiki' / 'papers' / f'{topic}.md', path.parent)}#{paper_anchor(row)}),** {row['year']}: {row['idea']}." for topic, row in papers_on(path)]
    if not lines:
        return text
    block = "\n".join([PAPERS_START, "## Papers", "", *lines, PAPERS_END])
    return text.replace("\n## Sources\n", f"\n{block}\n\n## Sources\n", 1)


def playbooks_index() -> str:
    """The twelve stages from the idea to the robot. One without a page has no link."""
    written = series_pages("playbook")
    rows = [
        [str(number), series_link("playbook", word, ROOT / "playbooks"), cell(about["about"]), cell(dig(written, word, "done"))]
        for number, (word, about) in enumerate(fixed_words("playbook_stages").items(), 1)
    ]
    missing = "" if len(written) == len(rows) else "\n\nA stage without a link has no page yet."
    return f"{table(['#', 'Stage', 'Covers', 'Done when'], rows)}{missing}"


def rows_of_list(listed: dict) -> list[tuple[dict, dict]]:
    """Each entry of a parts list with its model."""
    by_id = {row["id"]: row for _, row in model_rows()}
    return [(part, by_id[part["id"]]) for part in listed["parts"]]


def bought(listed: dict) -> list[dict]:
    """The models of a parts list, each as often as it is bought."""
    return [row for part, row in rows_of_list(listed) for _ in range(part["count"])]


def parts_list(listed: dict, base: Path) -> str:
    """Parts that are ordered together, with the reason for each and their sum. `base` is the folder of the page that shows them."""
    by_slug, rows = row_pages(), []
    for part, row in rows_of_list(listed):
        page = by_slug.get(row.get("page"))
        name = f"[{cell(row['model'])}]({href(page, base) if page else row['docs']})"
        rows.append([str(part["count"]), f"{name}, {maker_name(row)}", cell(part["why"]), price_text(row.get("price"))])
    rows.append(["", "**Sum**", "", f"**{sum_text(bought(listed))}**"])
    return f"{table(['Pieces', 'Part', 'Why', 'Price of one'], rows)}\n\n**Not in the sum:** {listed['not_in_sum']}."


@functools.cache
def parts_lists() -> dict[Path, dict]:
    """Every page with a parts list: the example robot of the playbooks, and the guides that name parts which work together."""
    guides = ROOT / "wiki" / "guides"
    lists = {guides / f"{slug}.md": listed for slug, listed in load_yaml(guides / "parts-lists.yaml").items()}
    return {ROOT / "playbooks" / "README.md": load_yaml(ROOT / "playbooks" / "example-parts.yaml"), **lists}


def guides_index() -> str:
    base = ROOT / "wiki" / "guides"
    rows = [
        [name_link(path, d, base), cell(d.get("question")), cell(d.get("recommendation"))]
        for path, d in sorted(pages("guides"), key=by("name"))
    ]
    return table(["Guide", "Question", "Recommendation"], rows)


def jobs() -> list[tuple[Path, dict]]:
    """The first page of each job of Build with AI, by name. Its steps and its tests stand beside it."""
    return sorted((page for page in pages("build-with-ai") if page[1].get("type") == "ai-design"), key=lambda page: page_slug(page[0]))


def ai_design_index() -> str:
    base = ROOT / "wiki" / "build-with-ai"
    rows = [
        [
            f"[{job_name(path)}]({href(path, base)})",
            cell(d.get("answer")),
            ", ".join(f"[{name}]({href(path.with_name(f'{name}.md'), base)})" for name in ("steps", "tests")),
            cell(d.get("ways")),
            cell(d.get("tools")),
            cell(d.get("evidence")),
            cell(d.get("last_verified")),
        ]
        for path, d in jobs()
    ]
    return table(["Job", "Best answer today", "How to do it, and what was tried", "Ways", "Tools", "Evidence", "Verified"], rows)


@functools.cache
def toolbox() -> dict[str, list[dict]]:
    """The entries of the AI toolbox for each job, in the order of tools/words.yaml. An entry with several jobs stands at each. Those with the
    strongest proof come first, then by name."""
    live = [entry for entry in registry().get("sources") or [] if entry.get("toolbox") and entry.get("status") not in ("rejected", "retired")]
    live.sort(key=lambda entry: (list(fixed_words("proofs")).index(entry["toolbox"]["proof"]), tool_name(entry).lower()))
    return {job: [entry for entry in live if job in entry["toolbox"]["job"]] for job in fixed_words("toolbox_jobs")}


def toolbox_tools() -> list[dict]:
    """Every tool of the toolbox once."""
    return list({entry["id"]: entry for entries in toolbox().values() for entry in entries}.values())


def tool_name(entry: dict) -> str:
    return entry["toolbox"].get("name") or entry["id"]


def tried_page(entry: dict) -> str:
    """The file that says what was tried here with the tool, for one with more than the maker's word: a skill, or the test that was run."""
    if entry["toolbox"]["proof"] == "claimed":
        return ""
    skill = next((path for path in entry["used_in"] if path.startswith("skills/")), None)
    return f"{skill}/SKILL.md" if skill else f"sources/{entry['benchmark']['path'].strip('/')}/run.md"


def tried_version(entry: dict) -> str:
    return "" if entry["toolbox"]["proof"] == "claimed" else str(dig(entry, "pinned", "version") or dig(entry, "pinned", "commit") or "")


def toolbox_index() -> str:
    base = ROOT / "wiki" / "build-with-ai" / "ai-toolbox"

    def line(job: str, entry: dict) -> list[str]:
        row, tried = entry["toolbox"], tried_page(entry)
        name, proof = tool_name(entry), fixed_words("proofs")[row["proof"]]["name"]
        anchor = f'<a id="{entry["id"]}"></a>' if job == next(one for one in fixed_words("toolbox_jobs") if one in row["job"]) else ""  # in its first table
        return [
            f"{anchor}[{cell(name)}]({entry['url']})" + (f" `{entry['id']}`" if name != entry["id"] else ""),
            fixed_words("ai_kinds")[entry["kind"]]["name"],
            cell(row["does"]) + (f". **Care:** {cell(row['care'])}" if row.get("care") else ""),
            cell(row["works_with"]),
            fixed_words("toolbox_prices")[row["price"]]["name"],
            cell(entry["license"]),
            f"[{proof}]({href(ROOT / tried, base)})" if tried else proof,
            cell(entry["last_checked"]),
            cell(tried_version(entry)),
        ]

    headers = ["Tool", "What it is", "What it does", "Works with", "Price", "Licence", "Proof", "Last check", "Tested here"]
    blocks = [f"**{len(toolbox_tools())} tools.** One that does several jobs stands at each of them."]
    for job, entries in toolbox().items():
        blocks.append(f"## {fixed_words('toolbox_jobs')[job]['name']}\n\n{table(headers, [line(job, entry) for entry in entries], empty='_No tool here yet._')}")
    return "\n\n".join(blocks)


def applications_index() -> str:
    base = ROOT / "wiki" / "applications"
    rows = [
        [
            name_link(path, d, base),
            cell(d.get("scope")),
            cell(dig(d, "counts", "products")),
            cell(dig(d, "counts", "projects")),
            cell(dig(d, "counts", "ideas")),
            cell(d.get("last_verified")),
        ]
        for path, d in sorted(pages("applications"), key=by("name"))
    ]
    return table(["Application", "Scope", "Products", "Projects", "Ideas", "Verified"], rows)


def skills_index() -> str:
    base = ROOT / "skills"
    rows = []
    for path in sorted(base.glob("*/SKILL.md")):
        data, _ = load_frontmatter(path)
        if data:
            rows.append(
                [
                    f"[{cell(data.get('name'))}]({href(path, base)})",
                    cell(headline(data.get("description"))),
                    cell(dig(data, "metadata", "evidence")),
                    cell(dig(data, "metadata", "last_verified")),
                ]
            )
    return table(["Skill", "What it does", "Evidence", "Verified"], rows)


def registry() -> dict:
    return load_yaml(ROOT / "sources" / "registry.yaml") or {}


def first_sentence(text, limit: int = 140) -> str:
    text = " ".join(str(text or "").split())
    end = text.find(". ")
    if end >= 0:
        text = text[: end + 1]
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def front_page() -> str:
    """The wiki's own table of contents, with today's numbers."""
    count = {section: len(pages(section)) for section in WIKI_SECTIONS}
    rows_in = {section: sum(path.parent.name == section for path, _ in model_rows()) for section in SHELVES}
    skills = len(list((ROOT / "skills").glob("*/SKILL.md")))
    playbooks = len(series_pages("playbook"))
    rows = [  # link, how many pages, their name, what you find
        ("[Robots](wiki/robots/README.md)", count["robots"], "robots", "what each one is, how it works and moves, what it costs, what to copy from it"),
        ("[Build with AI](wiki/build-with-ai/README.md)", len(jobs()), f"jobs, {len(toolbox_tools())} AI tools", "every way to do PCB design, 3D CAD, 2D drawings, simulation, firmware and robot software with an AI agent, compared, with the steps and the faults to look for; and a toolbox of MCP servers, skill sets, plugins and AI apps"),
        ("[Guides](wiki/guides/README.md)", count["guides"], "guides", "which arm, base, motor, lidar, computer, simulator, SLAM system, planner or policy to take, and why; how to size the power; what a board of your own costs; how a robot gets a voice or a server; licences; from CAD to a robot model; what a robot must meet before it is sold; and what to check when something goes wrong"),
        ("[Components](wiki/components/README.md)", count["components"], f"pages, {rows_in['components']} models", "motors, drivers, sensors, computers, microcontrollers, power, CAN and radio, screens and sound, wheels and frames: figures, traps, today's price, and the robots that use each"),
        ("[Lab Tools](wiki/lab-tools/README.md)", len({row["kind"] for path, row in model_rows() if path.parent.name == "lab-tools"}), f"tools, {rows_in['lab-tools']} models", "what stays on the bench: tools to measure, solder, wire, print and test, a cheap and a better one of each with today's price, and sets that say what a job needs"),
        ("[Software](wiki/software/README.md)", count["software"], "pages", "tools and libraries: CAD, circuit board and slicing programs, simulators, ROS 2 packages, perception, navigation, manipulation and firmware"),
        ("[Robot Learning](wiki/robot-learning/README.md)", count["robot-learning"], "pages", "policies, models, datasets, frameworks and benchmarks"),
        ("[Education](wiki/education/README.md)", len(courses()), f"courses in {len(fixed_words('stages'))} stages", "how to learn robotics step by step, from the first program to a robot that learns: what to know, which course to take, what to build at each stage, and which mathematics you need for it; with a way through it for a pupil, a programmer, an engineer and somebody who builds with an AI agent"),
        ("[Concepts](wiki/concepts/README.md)", count["concepts"], "concept" if count["concepts"] == 1 else "concepts", "how things work, with formula, example and a calculator for your own numbers: drive motors, arm joints, gears, motor heat, batteries, wire and fuse, PID, wheels and odometry, quaternions, inverse kinematics, tipping, Kalman filter, bus speed, cameras, delay"),
        ("[Papers](wiki/papers/README.md)", sum(map(len, papers().values())), "papers", "ideas worth borrowing from research, each in one sentence, with when to use it, what to watch out for, and whether its code and drawings may be used"),
        ("[Applications](wiki/applications/README.md)", count["applications"], "areas", "problems, products, gaps and project ideas, from farming to schools"),
        ("[Playbooks](playbooks/README.md)", playbooks, "stages", "the path from an idea to a working robot"),
        ("[Skills](skills/README.md)", skills, "skills", "steps an agent follows, many of them with tested scripts"),
    ]
    shown = [[link, f"{number} {unit}", find] for link, number, unit, find in rows if number]  # a section without a page stays out
    shown.append(["[Connections](mcp/README.md)", "FreeCAD, KiCad", "how to let an agent work in the real program"])
    return table(["Section", "Holds", "What you find"], shown)


def headline(description) -> str:
    """A skill's description up to its first dash, colon or full stop, without the lists in brackets."""
    text = re.sub(r"\s*\([^)]*\)", "", " ".join(str(description or "").split()))
    return re.split(r" - |: |\. |; ", text, maxsplit=1)[0].rstrip(".")


def sources_summary() -> str:
    entries = registry().get("sources") or []
    blocks = []
    for status, title in STATUS_TITLES.items():
        group = sorted(
            (e for e in entries if e.get("status") == status),
            key=lambda e: (str(e.get("area")), str(e.get("id"))),
        )
        if not group:
            continue
        rows = [
            [
                f"[{cell(e.get('id'))}]({e.get('url')})",
                cell(e.get("kind")),
                cell(e.get("area")),
                cell(e.get("relation")),
                cell(e.get("license")),
                cell(dig(e, "pinned", "version") or dig(e, "pinned", "commit")),
                cell(e.get("last_checked")),
                cell(first_sentence(e.get("notes"))),
            ]
            for e in group
        ]
        headers = ["Source", "Kind", "Area", "Relation", "Licence", "Pinned", "Checked", "Notes"]
        blocks.append(f"### {title} ({len(group)})\n\n" + table(headers, rows))

    notes = []
    for path in sorted((ROOT / "sources").glob("*.md")):
        if path.name == "README.md":
            continue
        data, _ = load_frontmatter(path)
        if data and data.get("type") == "source":
            notes.append(
                [
                    f"[{cell(data.get('name') or path.stem)}]({path.name})",
                    cell(data.get("read_on")),
                    cell(dig(data, "counts", "entries")),
                    cell(dig(data, "counts", "pages")),
                    cell(dig(data, "counts", "waiting")),
                    cell(dig(data, "counts", "index_only")),
                    cell(dig(data, "counts", "deferred")),
                    cell(dig(data, "counts", "rejected")),
                ]
            )
    headers = ["Source", "Read on", "Entries", "Pages", "Waiting", "Index only", "Deferred", "Rejected"]
    blocks.append("### Triage notes\n\n" + table(headers, notes, empty="_None yet._"))
    return "\n\n".join(blocks)


def wrap(text: str, first: str, rest: str) -> list[str]:
    return textwrap.wrap(
        " ".join(text.split()),
        76,
        initial_indent=first,
        subsequent_indent=rest,
        break_long_words=False,
        break_on_hyphens=False,
    )


def terms_list(text: str, terms: dict[str, list[str]]) -> list[str]:
    lines = [*wrap(text, "", ""), ""]
    for licence, keys in sorted(terms.items()):
        lines += wrap(f"{licence}: {', '.join(keys)}", "- ", "  ")
    return [*lines, ""]


def picture_notice() -> list[str]:
    """Which pictures are not under this repository's licence."""
    text = (
        "The pictures whose entry in pictures/credits.yaml says `how: maker` or `how: logo` belong to "
        "their makers and are not under this repository's licence."
    )
    lines = [*wrap(text, "", ""), ""]
    if any(key.startswith("3d/") for key in picture_credits()):
        text = (
            "The 3D models in pictures/3d/ are open models of other makers, changed: fewer triangles, other colours and for robots a pose of our own. "
            "Beside each stands a .txt with the same name, with its maker, its source and the text of its licence."
        )
        lines += [*wrap(text, "", ""), ""]
    terms: dict[str, list[str]] = {}
    programs: dict[str, list[str]] = {}
    for key, entry in picture_credits().items():
        if key.startswith("programs/") and entry.get("licence"):
            programs.setdefault(entry["licence"], []).append(key)
        elif entry.get("licence") and entry["licence"] != "Apache-2.0":
            terms.setdefault(entry["licence"], []).append(key)
    if terms:
        text = (
            "These pictures and 3D models are made from open 3D models with terms of their own. Their entries there name the maker and the source."
        )
        lines += terms_list(text, terms)
    if programs:
        text = (
            "The pictures of programs come from the programs' own repositories, cut or made smaller. Their entries there name the owner and the "
            "source. These are the licences of those repositories; a logo stays its owner's mark."
        )
        lines += terms_list(text, programs)
    return lines


def notice() -> str:
    reg = registry()
    lines = [str(reg.get("notice_header") or "").strip(), ""]
    adapted = [
        e
        for e in reg.get("sources") or []
        if e.get("relation") in ("distilled", "copied")
        and e.get("status") not in ("rejected", "retired")
        and e.get("notice")
    ]
    if adapted:
        lines += ["This product includes material adapted from the projects below.", ""]
        for e in adapted:
            lines += wrap(f"{e['id']} ({e.get('url')}), {e.get('license')}.", "- ", "  ")
            lines += wrap(str(e["notice"]), "  ", "  ")
            lines.append("")
    lines += picture_notice()
    footer = (
        "Every outside source is recorded in sources/registry.yaml, and every picture in "
        "pictures/credits.yaml. This file is generated from both by tools/build_index.py: "
        "edit them, not this file."
    )
    lines += wrap(footer, "", "")
    return "\n".join(lines) + "\n"


SECTIONS: dict[str, Callable[[], str]] = {
    "README.md": front_page,
    "wiki/robots/README.md": robots_index,
    "wiki/robots/models/README.md": robot_models_index,
    "wiki/components/README.md": components_index,
    "wiki/components/cad/README.md": cad_index,
    "wiki/lab-tools/README.md": lab_tools_index,
    "wiki/software/README.md": tools_index("software"),
    "wiki/robot-learning/README.md": tools_index("robot-learning"),
    "wiki/education/README.md": education_index,
    "wiki/education/courses/README.md": courses_index,
    "wiki/concepts/README.md": concepts_index,
    "wiki/papers/README.md": papers_index,
    "wiki/guides/README.md": guides_index,
    "wiki/guides/find-a-fault.md": faults_index,
    "wiki/build-with-ai/README.md": ai_design_index,
    "wiki/build-with-ai/ai-toolbox/README.md": toolbox_index,
    "wiki/applications/README.md": applications_index,
    "playbooks/README.md": playbooks_index,
    "skills/README.md": skills_index,
    "sources/README.md": sources_summary,
}


def render_all() -> dict[Path, str]:
    """The full new text of every file with a generated part."""
    rendered = {}
    for relpath, build in SECTIONS.items():
        path = ROOT / relpath
        text = replace_index(read_text(path), build())
        if text is None:
            raise SystemExit(f"{relpath}: the index markers are missing")
        rendered[path] = text
    lists = [(ROOT / "wiki" / about["section"] / folder / "README.md", new_list, models_index, folder) for folder, about in folders().items() if folder_kinds(folder)]
    lists += [(set_page(one), new_set, set_index, one) for one in ready_sets()]
    for path, new, index, what in lists:
        text = replace_index(read_text(path) if path.exists() else new(what), index(what))
        if text is None:
            raise SystemExit(f"{rel(path)}: the index markers are missing")
        rendered[path] = text
    for path, listed in parts_lists().items():
        text = replace_index(rendered.get(path) or read_text(path), parts_list(listed, path.parent), MODELS_START, MODELS_END)
        if text is None:
            raise SystemExit(f"{rel(path)}: the markers {MODELS_START} and {MODELS_END} are missing")
        rendered[path] = text
    for kind, index in (("stage", stage_index), ("paper-topic", topic_index)):
        for word in series_pages(kind):
            path = SERIES[kind].path(word)
            text = replace_index(read_text(path), index(word))
            if text is None:
                raise SystemExit(f"{rel(path)}: the index markers are missing")
            rendered[path] = text
    rendered[ROOT / "NOTICE"] = notice()
    for path in row_pages().values():
        named = [(folder, row) for folder, row in model_rows() if row.get("page") == page_slug(path)]
        if rows := [row for _, row in sorted(named, key=lambda item: item[0] != path.parent)]:  # its own folder first
            text = replace_index(read_text(path), models_table(rows), MODELS_START, MODELS_END)
            if text is None:
                raise SystemExit(f"{rel(path)}: the markers {MODELS_START} and {MODELS_END} are missing")
            rendered[path] = text
    named_pages = {path for rows in papers().values() for row in rows for name in row.get("pages") or [] if (path := page_file(name))}
    for path in named_pages | set(pages_with_papers()):
        rendered[path] = with_papers(rendered.get(path) or read_text(path), path)
    return rendered


def pages_with_papers() -> list[Path]:
    """The pages that name papers now, those whose papers are gone among them."""
    return [path for section in WIKI_SECTIONS for path, _ in pages(section) if PAPERS_START in read_text(path)]


def out_of_date(rendered: dict[Path, str] | None = None) -> list[Path]:
    rendered = rendered if rendered is not None else render_all()
    return [path for path, text in rendered.items() if not path.exists() or read_text(path) != text]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report only; exit 1 when anything is out of date")
    args = parser.parse_args()
    utf8_output()

    rendered = render_all()
    stale = out_of_date(rendered)
    if args.check:
        for path in stale:
            print(f"out of date: {rel(path)}")
        return 1 if stale else 0
    for path in stale:
        write_text(path, rendered[path])
        print(f"updated: {rel(path)}")
    if not stale:
        print("all generated sections are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
