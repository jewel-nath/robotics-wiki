#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools==4.69.1", "brotli==1.2.1"]
# ///
"""Make mona-sans.woff2 from the variable file of Mona Sans; README.md beside this file has the command.

It keeps the weights and widths that style.css uses, all Latin letters, and every other sign of the wiki's pages that the font
has. It prints the signs that the font does not have: the browser takes those from a font of the computer.
"""

import sys
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
AXES = {"wght": (400, 400, 680), "wdth": (100, 100, 112)}
LATIN = {*range(0x20, 0x7F), *range(0xA0, 0x180), 0x218, 0x219, 0x21A, 0x21B, 0x1E9E}
SIGNS = set(map(ord, "–—‘’‚“”„†•…‹›⁄€™←↑→↓−√∞≈≠≤≥"))
NAME = "Wiki Sans"  # the licence keeps the name "Mona" for the unchanged font


def signs_of_pages() -> set[int]:
    files = [ROOT / "README.md", *HERE.parent.glob("*.html")]
    for folder in ("wiki", "playbooks", "skills", "mcp"):
        files += (ROOT / folder).rglob("*.md")
    return {ord(sign) for file in files for sign in file.read_text(encoding="utf-8")} - set(range(0x20))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    font = TTFont(sys.argv[1])

    # the font draws the micro sign only as the Greek letter mu, which looks the same
    for table in font["cmap"].tables:
        if table.isUnicode() and 0x3BC in table.cmap:
            table.cmap[0xB5] = table.cmap[0x3BC]

    used = signs_of_pages()
    missing = sorted(used - set(font.getBestCmap()))
    options = Options()
    options.layout_features = ["kern", "mark", "mkmk", "ccmp", "locl", "liga", "rlig"]
    options.hinting = False
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14, 25]
    options.notdef_outline = True
    subsetter = Subsetter(options)
    subsetter.populate(unicodes=used | LATIN | SIGNS)
    subsetter.subset(font)
    font = instancer.instantiateVariableFont(font, AXES)

    for record in font["name"].names:
        if record.nameID in (1, 3, 4, 6, 25):
            record.string = NAME.replace(" ", "") if record.nameID in (6, 25) else NAME

    font.flavor = "woff2"
    font.save(HERE / "mona-sans.woff2")
    print(f"{(HERE / 'mona-sans.woff2').stat().st_size} bytes, {len(font.getBestCmap())} signs")
    print("not in the font:", " ".join(f"{chr(sign)} U+{sign:04X}" for sign in missing))


if __name__ == "__main__":
    main()
