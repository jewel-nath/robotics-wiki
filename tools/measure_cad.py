#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Take the outline, the holes and the heights of a component's board from its CAD file, for whoever draws a case.

  uv run tools/measure_cad.py pololu-drv8833                     fetches the file that the row names and prints what is in it
  uv run tools/measure_cad.py pololu-drv8833 --keep 2.1          writes `mount` into its row, with the holes of 2.1 mm
  uv run tools/measure_cad.py pololu-drv8833 --keep 2.1,3.2      with the holes of both sizes; --keep none for a board without holes for screws
  uv run tools/measure_cad.py pololu-g2-18v17 --keep 2.18 --leave-out 3,4,5,6    without the third to sixth of them, as printed: they are for wires
  uv run tools/measure_cad.py pololu-drv8833 --keep 2.1 --note "..."   with a note, such as what the heights leave out. Without it the old note stays

The CAD file is that of `cad` in models.yaml, or else the one that the component's 3D model was made from. It must be a STEP file, alone or in a
.zip with several of them, where `file` of `cad` says which. The file goes to vendor/cad/ and is only read. FreeCAD measures it, with
skills/cad-freecad-scripting/scripts/measure-step.py: say where freecadcmd is with --freecadcmd or the variable FREECADCMD.
The links of ROBOTIS give a script only a web page: fetch those files in a browser, and measure them with that script.

Look at the outline and the holes before you keep them: pins of plugs are holes too, and the floor of a housing looks like a board.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

from common import ROOT, cad_files, dig, model_files, needs_quotes, read_text, rows_by_id, utf8_output, write_text

FILES = ROOT / "vendor" / "cad"
MEASURE = ROOT / "skills" / "cad-freecad-scripting" / "scripts" / "measure-step.py"
MOST_BYTES = 200_000_000  # of a file, and of what a .zip unpacks to
SECONDS = 600
SAME = 0.06  # mm: holes that differ less are one size


def fetched(name: str, address: str, wanted: str) -> Path:
    """The STEP file of a component on this computer. Of a .zip it is the one whose name ends with `wanted`, or the first."""
    folder = FILES / name
    ready, source = folder / "part.step", folder / "address.txt"
    if ready.is_file() and source.is_file() and source.read_text(encoding="utf-8") == address + wanted:
        return ready
    folder.mkdir(parents=True, exist_ok=True)
    plain = re.sub(r"^https://github\.com/([^/]+/[^/]+)/blob/", r"https://raw.githubusercontent.com/\1/", address)
    request = urllib.request.Request(plain.replace(" ", "%20"), headers={"User-Agent": "Mozilla/5.0 (compatible; robotics-wiki)"})
    with urllib.request.urlopen(request, timeout=120) as answer:
        content = answer.read(MOST_BYTES + 1)
    if len(content) > MOST_BYTES:
        raise RuntimeError(f"the file is larger than {MOST_BYTES:,} bytes")
    if content[:2] == b"PK":
        packed = folder / "file.zip"
        packed.write_bytes(content)
        with zipfile.ZipFile(packed) as archive:
            steps = [entry for entry in archive.infolist() if entry.filename.lower().endswith((".step", ".stp")) and "__MACOSX" not in entry.filename and entry.filename.endswith(wanted)]
            if not steps:
                raise RuntimeError(f"no STEP file in it: {', '.join(archive.namelist()[:8])}")
            if len(steps) > 1:
                print(f"{name}: took {steps[0].filename}; also there: {', '.join(entry.filename for entry in steps[1:6])}")
            if steps[0].file_size > MOST_BYTES:
                raise RuntimeError(f"it unpacks to more than {MOST_BYTES:,} bytes")
            content = archive.read(steps[0])
    if b"ISO-10303-21" not in content[:2000]:
        raise RuntimeError(f"no STEP file came from {address}: open it in a browser, it may ask for a login")
    ready.write_bytes(content)
    source.write_text(address + wanted, encoding="utf-8")
    return ready


def measured(step: Path, freecadcmd: str) -> dict:
    if not shutil.which(freecadcmd):
        raise RuntimeError("freecadcmd was not found: say where it is with --freecadcmd or the variable FREECADCMD")
    out = step.with_name("measured.json")
    out.unlink(missing_ok=True)
    done = subprocess.run([freecadcmd, str(MEASURE)], env=os.environ | {"FC_STEP": str(step), "FC_JSON": str(out)}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=SECONDS)
    if not out.is_file():
        raise RuntimeError(f"FreeCAD did not measure it: {done.stderr.strip()[-600:] or done.stdout.strip()[-600:]}")
    return json.loads(out.read_text(encoding="utf-8"))


def plain(value: float) -> str:
    return f"{round(value, 2):g}"


def told(found: dict) -> str:
    if "board_mm" not in found:
        return f"outer size {' x '.join(map(plain, found['size_mm']))} mm; no circuit board in it"
    sizes: dict[float, list] = {}
    for diameter, x, y in found["holes"]:
        sizes.setdefault(diameter, []).append(f"({plain(x)}, {plain(y)})")
    holes = "; ".join(f"{len(places)} of {plain(size)} mm {' '.join(places if size > 2 else places[:6])}{' ...' if size <= 2 and len(places) > 6 else ''}" for size, places in sorted(sizes.items(), reverse=True))
    out = ", ".join(f"{side} {plain(value)}" for side, value in found["out_mm"].items() if value > 0.05) or "nothing"
    return (
        f"outer size {' x '.join(map(plain, found['size_mm']))} mm\n  board {' x '.join(map(plain, found['board_mm']))} mm, parts {plain(found['above_mm'])} above, {plain(found['below_mm'])} below; past the edge: {out}\n  holes: {holes or 'none'}"
    )


def mount_line(found: dict, sizes: list[float], left_out: set[int], note: str | None) -> str:
    """The row's `mount`, as models.yaml writes it."""
    holes = [hole for hole in sorted(found["holes"], key=lambda hole: (-hole[0], *hole[1:])) if any(abs(hole[0] - size) <= SAME for size in sizes)]
    if missing := [size for size in sizes if not any(abs(hole[0] - size) <= SAME for hole in holes)]:
        raise RuntimeError(f"no hole of {missing[0]:g} mm in it")
    holes = [hole for place, hole in enumerate(holes, 1) if place not in left_out]
    # a board drawn in layers has the hole twice, in the board and in its paint: the narrower one counts
    holes = [hole for place, hole in enumerate(holes) if not any(math.dist(hole[1:], other[1:]) <= SAME for other in holes[place + 1 :])]
    fields = [
        f'board_mm: "{" x ".join(map(plain, found["board_mm"]))}"',
        f"holes: [{', '.join('[' + ', '.join(map(plain, hole)) + ']' for hole in holes)}]",
        f"above_mm: {plain(found['above_mm'])}",
        f"below_mm: {plain(found['below_mm'])}",
    ]
    if out := {side: value for side, value in found["out_mm"].items() if value > 0.05}:
        fields.append(f"out_mm: {{{', '.join(f'{side}: {plain(value)}' for side, value in out.items())}}}")
    fields.append("from: cad")
    if note:
        fields.append(f"note: {json.dumps(note, ensure_ascii=False) if needs_quotes(note) or ',' in note else note}")
    return f"  mount: {{{', '.join(fields)}}}\n"


def keep(name: str, line: str) -> None:
    """Write the line into the row: in place of the old one, or at its end."""
    for file in model_files():
        text = read_text(file)
        found = re.search(rf"^- id: {re.escape(name)}\n(?:  .*\n|\n(?=  ))*", text, re.M)
        if found:
            row = re.sub(r"^  mount: .*\n", "", found[0], flags=re.M).rstrip("\n") + "\n" + line
            tail = found[0][len(found[0].rstrip("\n")) + 1 :]
            write_text(file, text[: found.start()] + row + tail + text[found.end() :])
            return
    raise RuntimeError("its row was not found in any models.yaml")


def main() -> int:
    utf8_output()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("rows", nargs="+", help="ids of rows in wiki/components/")
    parser.add_argument("--keep", metavar="SIZES", help="write into the row, with the holes of these diameters in mm, or `none`")
    parser.add_argument("--leave-out", metavar="NUMBERS", default="", help="which of these holes are not for screws, counted from 1 in the order that is printed")
    parser.add_argument("--note", help="what a reader must know about these numbers")
    parser.add_argument("--freecadcmd", default=os.environ.get("FREECADCMD", "freecadcmd"))
    args = parser.parse_args()
    if len(args.rows) > 1 and (args.keep or args.note):
        parser.error("keep one row at a time: each has its own holes")
    sizes = [] if args.keep in (None, "none") else [float(size) for size in args.keep.split(",")]
    failed = 0
    for name in args.rows:
        try:
            if name not in rows_by_id():
                raise RuntimeError("no row has this id")
            step = next((file for file in cad_files(rows_by_id()[name]) if file["format"] == "step"), None)
            if not step:
                raise RuntimeError("its row names no STEP file: add `cad` first")
            found = measured(fetched(name, step["url"], step.get("file") or ""), args.freecadcmd)
            print(f"{name}: {told(found)}")
            if args.keep:
                if "board_mm" not in found:
                    raise RuntimeError("there is no board to write down")
                keep(name, mount_line(found, sizes, {int(place) for place in args.leave_out.split(",") if place}, args.note if args.note is not None else dig(rows_by_id()[name], "mount", "note")))
        except (RuntimeError, OSError, zipfile.BadZipFile, subprocess.TimeoutExpired) as problem:
            print(f"{name}: {problem}", file=sys.stderr)
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
