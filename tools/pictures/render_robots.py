#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["cascadio>=0.0.17", "fast-simplification>=0.1.9", "mujoco>=3.3", "networkx>=3", "numpy>=2", "pillow>=11", "pycollada>=0.9", "pyyaml>=6", "trimesh>=4.6", "xacro>=2.2"]
# ///
"""Render the pictures of robots from their open 3D models, as tools/pictures/models.yaml describes them.

  uv run tools/pictures/render_robots.py unitree-go2 unitree-g1          into vendor/pictures/robots/, with sheet.webp
  uv run tools/pictures/render_robots.py unitree-go2 unitree-g1 --keep   and then into pictures/, with measures and credits

It fetches each model into vendor/models/, poses it with MuJoCo and photographs it with Blender. Look at the sheet before you use --keep:
with it, pictures that are already made are not made again.

Blender comes from --blender, from the variable BLENDER, or from the PATH.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

from fetch_model import fetch
from load_model import load

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PICTURES = ROOT / "pictures"
MODELS = ROOT / "vendor" / "models"
MADE = ROOT / "vendor" / "pictures" / "robots"
KINDS = {"robots": ("square", 0.20, 60), "line-up": ("line-up", 0.16, 70)}  # Blender's name, the faded edge, and the most KB of tools/schema.yaml
LIT, WALL, FLOOR = (246, 249, 252), (230, 236, 243), (215, 224, 234)  # --lit, --wall and --floor of the site


# ---- making ----


def write_triangles(model: dict, name: str, folder: Path) -> None:
    looks = load(model, fetch(model, MODELS / name))
    arrays = {}
    for number, (look, (points, triangles, corners)) in enumerate(looks.items()):
        arrays |= {f"{number}|points": points.astype(np.float32), f"{number}|triangles": triangles.astype(np.int32)}
        arrays |= {f"{number}|colour": np.array(look.colour), f"{number}|metal": np.array(look.metal)}
        if look.picture:
            arrays |= {f"{number}|picture": look.picture.pixels, f"{number}|corners": corners.astype(np.float32)}
    np.savez(folder / f"{name}.npz", **arrays)
    size = np.ptp(np.concatenate([surface.points for surface in looks.values()]), axis=0)
    count = sum(len(surface.triangles) for surface in looks.values())
    print(f"{name:32} {' x '.join(f'{side:.3f}' for side in size)} m, {count:,} triangles, {len(looks)} colours")


def run_blender(blender: str, script: str, *words: str) -> str:
    """Run a script of this folder in Blender, without a window. Returns what it printed."""
    options = ["--background", "--factory-startup", "--offline-mode", "--python-exit-code", "1"]
    done = subprocess.run([blender, *options, "-P", str(HERE / script), "--", *words], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit("Blender failed:\n" + "\n".join((done.stdout + done.stderr).splitlines()[-25:]))
    return done.stdout


def photograph(blender: str, names: list[str], folder: Path, samples: int) -> dict[str, float]:
    """The seconds that Blender needed for each robot."""
    printed = run_blender(blender, "blender_studio.py", str(folder), str(samples), *names)
    return {name: float(seconds) for name, seconds in re.findall(r"^PHOTOGRAPHED (\S+) ([\d.]+)", printed, re.M)}


def fade_shadow(image: Image.Image, edge: float) -> Image.Image:
    """The shadow runs out before the picture ends. The robot itself stays as it is."""
    pixels = np.asarray(image.convert("RGBA")).astype(np.float32)
    height, width = pixels.shape[:2]
    y, x = np.mgrid[0:height, 0:width]
    inside = np.clip(np.minimum(np.minimum(x, width - 1 - x) / (width * edge), np.minimum(y, height - 1 - y) / (height * edge)), 0, 1)
    alpha = pixels[..., 3]
    shadow = ((pixels[..., :3].max(-1) < 60) & (alpha < 235)) | (alpha < 90)
    pixels[..., 3] = np.where(shadow, alpha * 0.9 * inside * inside * (3 - 2 * inside), alpha)
    return Image.fromarray(pixels.clip(0, 255).astype(np.uint8))


def save(image: Image.Image, file: Path, most_kb: int) -> None:
    for shadow in (100, 80, 75):  # the soft shadow of a large robot weighs more than the robot: 75 is at most 3 of 255 steps off
        for quality in range(84, 40, -4):
            image.save(file, "WEBP", quality=quality, alpha_quality=shadow, method=6)
            if file.stat().st_size <= most_kb * 1024:
                return
    raise RuntimeError(f"{file.name} is still over {most_kb} KB")


def finish(name: str, folder: Path) -> None:
    for kind, (shot, edge, most_kb) in KINDS.items():
        image = fade_shadow(Image.open(folder / f"{name}-{shot}.png"), edge)
        if kind == "robots":
            image = image.resize((720, 720), Image.LANCZOS)
        (folder / kind).mkdir(exist_ok=True)
        save(image, folder / kind / f"{name}.webp", most_kb)


# ---- looking ----


def tile(width: int, height: int) -> Image.Image:
    down = np.linspace(0, 1, height)[:, None]
    column = np.stack([np.interp(down[:, 0], (0, 0.62, 1), stops) for stops in zip(LIT, WALL, FLOOR)], -1)
    return Image.fromarray(np.broadcast_to(column[:, None], (height, width, 3)).astype(np.uint8)).convert("RGBA")


def on_tile(file: Path, width: int, height: int) -> Image.Image:
    ground, image = tile(width, height), Image.open(file).convert("RGBA")
    image.thumbnail((width, height), Image.LANCZOS)
    ground.alpha_composite(image, ((width - image.width) // 2, height - image.height))
    return ground


def write_sheet(names: list[str], folder: Path) -> Path:
    """Each robot large, at 112 pixels, and in the line-up; beside it the pictures that the wiki has now."""
    large, small, gap, line = 420, 112, 14, 28
    views = [(folder, "new"), (PICTURES, "in the wiki now")]
    one = large + gap + small + gap + large + 2 * gap
    sheet = Image.new("RGB", (2 * one, len(names) * (large + line + gap) + gap), "white")
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(16)
    for row, name in enumerate(names):
        y = gap + row * (large + line + gap)
        for column, (pictures, word) in enumerate(views):
            x = gap + column * one
            draw.text((x, y), f"{name}: {word}", fill="#142031", font=font)
            places = [("robots", large, x), ("robots", small, x + large + gap), ("line-up", large, x + large + small + 2 * gap)]
            for kind, side, left in places:
                file = pictures / kind / f"{name}.webp"
                if file.is_file():
                    sheet.paste(on_tile(file, side, side).convert("RGB"), (left, y + line))
    file = folder / "sheet.webp"
    sheet.save(file, "WEBP", quality=90)
    return file


# ---- keeping ----


def credit(model: dict, day: str) -> str:
    def text(value: str) -> str:
        return json.dumps(value, ensure_ascii=False)

    commit = model["commit"][:7]
    # YAML reads 1234567 and 12345e6 as numbers
    commit = commit if isinstance(yaml.safe_load(commit), str) and not re.fullmatch(r"[\de]+", commit) else text(commit)
    fields = {"how": "model", "by": text(model["by"]) if "," in model["by"] else model["by"], "from": text(model.get("from", model["repo"])), "commit": commit, "licence": model["licence"], "made": day}
    for field in ("shows", "note"):
        if model.get(field):
            fields[field] = text(model[field])
    return "{" + ", ".join(f"{key}: {value}" for key, value in fields.items()) + "}"


def add_credit(text: str, key: str, entry: str) -> str:
    """The text of credits.yaml with this entry in place of the old one, or in its place in the alphabet."""
    lines = text.split("\n")
    new, folder = f"{key}: {entry}", key.split("/")[0] + "/"
    same_folder = [number for number, line in enumerate(lines) if line.startswith(folder)]
    old = [number for number in same_folder if lines[number].startswith(f"{key}:")]
    if old:
        lines[old[0]] = new
    else:
        later = [number for number in same_folder if lines[number].split(":")[0] > key]
        lines.insert(later[0] if later else same_folder[-1] + 1 if same_folder else len(lines) - 1, new)
    return "\n".join(lines)


def keep(names: list[str], models: dict, folder: Path) -> None:
    credits_file, measures_file = PICTURES / "credits.yaml", PICTURES / "line-up" / "measures.json"
    text = credits_file.read_text(encoding="utf-8")
    measures = json.loads(measures_file.read_text(encoding="utf-8"))
    for name in names:
        for kind in KINDS:
            made = folder / kind / f"{name}.webp"
            day = dt.date.fromtimestamp(made.stat().st_mtime).isoformat()
            shutil.copyfile(made, PICTURES / kind / f"{name}.webp")
            text = add_credit(text, f"{kind}/{name}", credit(models[name], day))
        measures[name] = json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))
    credits_file.write_text(text, encoding="utf-8", newline="")
    lines = ",\n".join(f'  "{name}": {json.dumps(measure)}' for name, measure in sorted(measures.items()))
    measures_file.write_text("{\n" + lines + "\n}\n", encoding="utf-8", newline="")
    print(f"{len(names)} robots are in pictures/ now, with their measures and credits")


def main() -> None:
    for stream in (sys.stdout, sys.stderr):  # CAD parts have names that a Windows console cannot print
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("robots", nargs="+", help="names of wiki pages that models.yaml describes")
    parser.add_argument("--keep", action="store_true", help="copy the finished pictures into pictures/ and write their credits; make those that are missing")
    parser.add_argument("--blender", default=os.environ.get("BLENDER") or shutil.which("blender"), help="the Blender program")
    parser.add_argument("--samples", type=int, default=64, help="rays for a pixel: fewer are faster and lose fine edges (default: 64)")
    parser.add_argument("--made", type=Path, default=MADE, help="the folder to write to (default: vendor/pictures/robots)")
    args = parser.parse_args()

    models = yaml.safe_load((HERE / "models.yaml").read_text(encoding="utf-8"))
    if unknown := [name for name in args.robots if name not in models]:
        sys.exit(f"not in tools/pictures/models.yaml: {', '.join(unknown)}")
    folder = args.made.resolve()
    folder.mkdir(parents=True, exist_ok=True)

    finished = {name for name in args.robots if all((folder / kind / f"{name}.webp").is_file() for kind in KINDS)}
    names = [name for name in args.robots if not (args.keep and name in finished)]
    failed = []
    for name in list(names):
        start = time.time()
        try:
            write_triangles(models[name], name, folder)
        except (RuntimeError, ValueError, KeyError) as problem:  # one bad model does not stop the others
            print(f"{name}: {problem}", file=sys.stderr)
            names.remove(name)
            failed.append(name)
            continue
        print(f"{'':32} loaded in {time.time() - start:.1f} s")
    if names:
        if not args.blender:
            sys.exit("Blender was not found: name it with --blender or in the variable BLENDER")
        seconds = photograph(args.blender, names, folder, args.samples)
        for name in names:
            finish(name, folder)
            weights = ", ".join(f"{kind} {(folder / kind / f'{name}.webp').stat().st_size / 1024:.0f} KB" for kind in KINDS)
            print(f"{name:32} photographed in {seconds[name]:.1f} s: {weights}")
    good = [name for name in args.robots if name not in failed]
    if good:
        print(f"Look at {write_sheet(good, folder)}")
    if args.keep and good:
        keep(good, models, folder)
    if failed:
        sys.exit(f"not made: {', '.join(failed)}")


if __name__ == "__main__":
    main()
