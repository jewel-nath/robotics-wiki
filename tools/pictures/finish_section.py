#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=11", "pymupdf>=1.24"]
# ///
"""Make a drawing sheet or a render of a circuit board ready for pictures/sections/: 960 x 600, see-through, at most 80 KB.

  uv run tools/pictures/finish_section.py vendor/pictures/2d-drawing.pdf vendor/pictures/2d-drawing.webp
  uv run tools/pictures/finish_section.py vendor/pictures/pcb-design.png vendor/pictures/pcb-design.webp

A PDF becomes a sheet of paper with a soft shadow. A see-through PNG is cut to what is seen in it and put in the middle.
"""

import argparse
from pathlib import Path

import pymupdf
from PIL import Image, ImageFilter

WIDTH, HEIGHT = 960, 600
AIR = 14  # pixels above and below
MOST_KB = 80  # tools/schema.yaml
INK = 1.6  # thin lines stay dark when the sheet gets small


def paper(file: Path) -> Image.Image:
    drawn = pymupdf.open(file)[0].get_pixmap(dpi=300)
    sheet = Image.frombytes("RGB", (drawn.width, drawn.height), drawn.samples)
    height = HEIGHT - 2 * AIR - 8
    sheet = sheet.resize((round(sheet.width * height / sheet.height), height), Image.LANCZOS).convert("L")
    return sheet.point(lambda grey: round(255 * (grey / 255) ** INK)).convert("RGBA")


def with_shadow(sheet: Image.Image) -> Image.Image:
    made = Image.new("RGBA", (WIDTH, HEIGHT))
    left = (WIDTH - sheet.width) // 2
    shade = Image.new("L", made.size)
    shade.paste(70, (left + 3, AIR + 8, left + sheet.width - 3, AIR + sheet.height + 6))
    made.paste((20, 32, 49), (0, 0, WIDTH, HEIGHT))
    made.putalpha(shade.filter(ImageFilter.GaussianBlur(6)))
    made.alpha_composite(sheet, (left, AIR))
    return made


def board(file: Path) -> Image.Image:
    seen = Image.open(file).convert("RGBA")
    seen = seen.crop(seen.getchannel("A").getbbox()).convert("RGBa")  # RGBa: the empty ground does not bleed into the edges
    scale = min((WIDTH - 2 * AIR) / seen.width, (HEIGHT - 2 * AIR) / seen.height)
    seen = seen.resize((round(seen.width * scale), round(seen.height * scale)), Image.LANCZOS).convert("RGBA")
    made = Image.new("RGBA", (WIDTH, HEIGHT))
    made.paste(seen, ((WIDTH - seen.width) // 2, (HEIGHT - seen.height) // 2))
    return made


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="a drawing sheet (.pdf) or a render with a see-through ground (.png)")
    parser.add_argument("picture", type=Path, help="the .webp to write")
    args = parser.parse_args()
    made = with_shadow(paper(args.source)) if args.source.suffix == ".pdf" else board(args.source)
    for quality in range(90, 50, -4):
        made.save(args.picture, quality=quality, alpha_quality=80, method=6)
        if args.picture.stat().st_size <= MOST_KB * 1024:
            break
    print(f"{args.picture}: {args.picture.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
