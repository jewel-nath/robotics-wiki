#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=11", "numpy>=2"]
# ///
"""Make the product pictures of many makers look as if one studio had taken them.

  uv run tools/pictures/prepare.py vendor/pictures/motors vendor/pictures/motors-done
  uv run tools/pictures/prepare.py vendor/pictures/makers vendor/pictures/makers-done --robots
  uv run tools/pictures/prepare.py vendor/pictures/programs vendor/pictures/programs-done --programs

Every picture in the first folder becomes <name>.webp in the second, 600 x 600, and sheet.webp there shows them all on the site's tile. Look at
the sheet before you copy a picture to pictures/components/ and write its entry in pictures/credits.yaml. With --robots the pictures are
720 x 720, for pictures/robots/.

The wall behind the product becomes white, and the product stands in the middle of a square. On the site the white takes the colour of the
tile. Each picture gets one of three words:

  white   its wall was bright and even: nothing left to do
  cut     its wall was dark and even: the product is cut out, so look at its edge
  scene   it has no even wall: look for another picture first, otherwise it fills the tile as it is

SMALL means that the product has fewer than 400 pixels, which looks soft.

With --programs the pictures show programs at work, or their logos, for pictures/programs/: 960 x 600. Their ground stays as it is. A picture of
nearly that shape is cut to it a little (word `cut`), and another one stands whole in the middle, with see-through edges (word `whole`).

A maker's logo, name or web address at the edge of a photo stays: never cut it off. Only a name across the product is a reason to take another photo.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import NamedTuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

MARGIN = 0.07  # air round the product, as a share of its longer side
SMALL = 400
PRODUCT, ROBOT = (600, 50), (720, 60)  # pixels and the most KB of tools/schema.yaml, which the lint reads
PROGRAM = ((960, 600), 80)
CUT_AT_MOST = 0.07  # of the width or the height of a program's picture
LIT, FLOOR = (246, 249, 252), (215, 224, 234)  # --lit and --floor of the site


class Prepared(NamedTuple):
    name: str
    word: str
    pixels: int
    kilobytes: float


def load(path: Path) -> np.ndarray:
    image = Image.open(path)
    if image.mode in ("RGBA", "LA", "P"):
        image = image.convert("RGBA")
        white = Image.new("RGBA", image.size, "white")
        white.alpha_composite(image)
        image = white
    image = image.convert("RGB")
    image.thumbnail((1400, 1400), Image.LANCZOS)
    return np.asarray(image).astype(np.float32)


def find_wall(pixels: np.ndarray) -> tuple[np.ndarray, float, float]:
    """The wall behind the product as a smooth surface, how much of the picture's edge it fits, and how rough it is."""
    height, width, _ = pixels.shape
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    x, y = x / width - 0.5, y / height - 0.5
    terms = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
    border = max(4, int(min(height, width) * 0.04))
    edge = np.ones((height, width), bool)
    edge[border:-border, border:-border] = False
    known, colours = terms[edge][::3], pixels[edge][::3]
    keep = np.abs(colours - np.median(colours, 0)).max(1) < 40
    for _ in range(4):  # a cable that leaves the picture must not bend the wall
        fit, *_ = np.linalg.lstsq(known[keep], colours[keep], rcond=None)
        off = np.abs(colours - known @ fit).max(1)
        keep = off < max(8.0, 2.5 * np.median(off[keep]))
    return np.clip(terms @ fit, 1, 255), float((off < 16).mean()), float(np.median(off[keep]))


def cut_out(pixels: np.ndarray, wall: np.ndarray, rough: float) -> np.ndarray:
    """Everything that can be reached from the edge without crossing the product becomes white."""
    soft = np.asarray(Image.fromarray(pixels.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)
    differs = np.abs(soft - wall).max(2) > max(17.0, 4 * rough)
    mask = Image.fromarray((differs * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    height, width, _ = pixels.shape
    framed = Image.new("L", (width + 2, height + 2), 0)  # one pixel more on each side, so that the filling gets round the product
    framed.paste(mask, (1, 1))
    ImageDraw.floodfill(framed, (0, 0), 128)
    inside = np.asarray(framed)[1:-1, 1:-1] != 128
    alpha = Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.0))
    share = np.asarray(alpha).astype(np.float32)[..., None] / 255
    return pixels * share + 255 * (1 - share)


def square(pixels: np.ndarray) -> tuple[np.ndarray, int]:
    """The product in the middle of a white square, and how many pixels its longer side has."""
    seen = pixels.min(2) < 240
    rows, columns = np.where(seen.mean(1) > 0.004)[0], np.where(seen.mean(0) > 0.004)[0]
    if not len(rows) or not len(columns):
        return pixels, 0  # an empty picture: the sheet says SMALL
    pixels = pixels[rows[0] : rows[-1] + 1, columns[0] : columns[-1] + 1]
    height, width, _ = pixels.shape
    side = int(max(height, width) * (1 + 2 * MARGIN))
    made = np.full((side, side, 3), 255, np.float32)
    top, left = (side - height) // 2, (side - width) // 2
    made[top : top + height, left : left + width] = pixels
    return made, max(height, width)


def prepare(source: Path, target: Path, size: int) -> Prepared:
    pixels = load(source)
    wall, fits, rough = find_wall(pixels)
    if fits > 0.7 and float(np.median(wall.min(2))) > 185:
        pixels = np.clip(pixels / wall * 255, 0, 255)
        nearly_white = np.clip((pixels.min(2) - 234) / 16, 0, 1)[..., None]
        word, (pixels, longest) = "white", square(pixels * (1 - nearly_white) + 255 * nearly_white)
    elif fits > 0.6:
        word, (pixels, longest) = "cut", square(cut_out(pixels, wall, rough))
    else:
        height, width, _ = pixels.shape
        longest = min(height, width)
        top, left = (height - longest) // 2, (width - longest) // 2
        word, pixels = "scene", pixels[top : top + longest, left : left + longest]
    image = Image.fromarray(pixels.astype(np.uint8)).resize((size, size), Image.LANCZOS)
    image.save(target, "WEBP", quality=80, method=6)
    return Prepared(target.stem, word, longest, target.stat().st_size / 1024)


def prepare_program(source: Path, target: Path) -> Prepared:
    (width, height), most_kb = PROGRAM
    image = Image.open(source).convert("RGBA")
    longest = max(image.size)
    ratio = image.width / image.height / (width / height)
    word = "cut" if 1 - CUT_AT_MOST <= min(ratio, 1 / ratio) else "whole"
    made = ImageOps.fit(image, (width, height), Image.LANCZOS) if word == "cut" else ImageOps.pad(image, (width, height), Image.LANCZOS, color=(0, 0, 0, 0))
    if made.getextrema()[3][0] == 255:
        made = made.convert("RGB")
    for quality in (84, 76, 68, 60, 50):
        made.save(target, "WEBP", quality=quality, method=6)
        if target.stat().st_size <= most_kb * 1024:
            break
    return Prepared(target.stem, word, longest, target.stat().st_size / 1024)


def write_sheet(rows: list[Prepared], folder: Path) -> None:
    across, tile, gap, line = 6, 230, 14, 26
    sheet = Image.new("RGB", (across * (tile + gap) + gap, -(-len(rows) // across) * (tile + line + gap) + gap), "white")
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(14)
    down = np.linspace(0, 1, tile)[:, None, None]
    studio = np.broadcast_to(np.array(LIT) * (1 - down) + np.array(FLOOR) * down, (tile, tile, 3))
    for number, row in enumerate(rows):
        x, y = gap + number % across * (tile + gap), gap + number // across * (tile + line + gap)
        image = Image.open(folder / f"{row.name}.webp")
        if image.width != image.height:
            image = ImageOps.contain(image.convert("RGBA"), (tile, tile), Image.LANCZOS)
            sheet.paste(Image.fromarray(studio.astype(np.uint8)), (x, y))
            sheet.paste(image, (x, y + (tile - image.height) // 2), image)
        else:
            pixels = np.asarray(image.convert("RGB").resize((tile, tile), Image.LANCZOS)).astype(np.float32)
            sheet.paste(Image.fromarray((pixels if row.word == "scene" else pixels * studio / 255).astype(np.uint8)), (x, y))
        draw.text((x + 2, y + tile + 4), f"{row.name[:21]} {row.word}{' SMALL' if row.pixels < SMALL else ''}", fill="#142031", font=font)
    sheet.save(folder / "sheet.webp", "WEBP", quality=85)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("originals", type=Path, help="the folder with the makers' pictures, each named after the id of its row")
    parser.add_argument("made", type=Path, help="the folder to write to; it is made when it is not there")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--robots", action="store_true", help="the pictures show robots, which are larger")
    group.add_argument("--programs", action="store_true", help="the pictures show programs at work, or their logos")
    args = parser.parse_args()
    size, most_kb = ROBOT if args.robots else PROGRAM if args.programs else PRODUCT

    args.made.mkdir(parents=True, exist_ok=True)
    sources = [path for path in sorted(args.originals.iterdir()) if path.is_file() and path.name != "sheet.webp"]
    rows = [
        prepare_program(path, args.made / f"{path.stem}.webp") if args.programs else prepare(path, args.made / f"{path.stem}.webp", size) for path in sources
    ]
    for row in rows:
        small, heavy = " SMALL" if row.pixels < SMALL else "", f" more than {most_kb} KB" if row.kilobytes > most_kb else ""
        print(f"{row.name:44} {row.word:6} product {row.pixels:4} px {row.kilobytes:5.1f} KB{small}{heavy}")
    write_sheet(rows, args.made)


if __name__ == "__main__":
    main()
