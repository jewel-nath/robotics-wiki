#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["cascadio>=0.0.17", "embreex>=2.17", "fast-simplification>=0.1.9", "mujoco>=3.3", "networkx>=3", "numpy>=2", "pillow>=11", "pycollada>=0.9", "pyyaml>=6", "rtree>=1.3", "scipy>=1.14", "trimesh>=4.6", "xacro>=2.2"]
# ///
"""Make the 3D models that a component's page shows, from an open library of parts, as tools/pictures/parts.yaml names them.

  uv run tools/pictures/make_parts.py adafruit-bme280-2652 raspberry-pi-pico   into pictures/3d/, with the credits
  uv run tools/pictures/make_parts.py --all                                    every part of parts.yaml again
  uv run tools/pictures/make_parts.py --all --made <folder>                    into another folder, without the credits

For each part it writes <row>.glb, <row>.json (where the camera looks, the CAD file, the outer size and how sure the library is of it) and
<row>.txt (where it is from, what was changed, and its licence). It takes away triangles until the first two fit into the weight that
tools/schema.yaml allows. It prints the outer size beside that of the row: more than a millimetre apart is another version of the part, or
a note. Build the site and look at the component's page before you commit.

It needs git and no Blender. Only the files that parts.yaml names are fetched, into vendor/models/, and nothing from there is run.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import xml.etree.ElementTree as ElementTree
import zipfile
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote

import fast_simplification
import numpy as np
import trimesh
import yaml

from fetch_model import check_licence, fetch
from load_model import Look, Part, Robot, channels_of, ends_of
from make_3d import Shape, Version, in_file, write_glb, write_json
from render_robots import HERE, MODELS, PICTURES, ROOT, add_credit, credit

CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
MOST_XML = 50_000_000  # bytes. The largest part of the library has 3 MB
FROM_FRONT = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float)  # the library's front is -y, that of the stage +x
VIEW = [30, 42]  # degrees: most parts are flat boards, seen from above
WAYS = 96  # directions from which a triangle may be seen
SPOTS = np.array([(1, 1, 1), (18, 1, 1), (1, 18, 1), (1, 1, 18), (9, 9, 2), (2, 9, 9), (9, 2, 9)]) / [[3], *[[20]] * 6]  # on each triangle
UNSEEN = 0.00003  # metres: on the screen a part of 5 cm has 0.1 mm for a pixel
MOST_OFF = 0.0005
AIM_KB, FAR = 150, 0.0002  # a part weighs no more, unless a point would have to be so far off. Then it may have what tools/schema.yaml allows
BENDS = (0.000001, 0.000003, 0.00001, 0.00003, 0.0001, 0.0002)  # metres, about: how far a surface may move in each version of a piece
QUIET = 0.00032  # the square root of the most that fast_simplification spends on a corner with agg=1
FEWER, STEPS = 0.72, 10  # and other versions with this share of the triangles, that share of these and so on
FEWEST = 2
LOOKED_AT = 1500  # vertices of a full piece whose distance from the light one is measured


# ---- the library ----


def folder_of(part: str, folders: dict[str, dict]) -> dict:
    """The library's folder that holds the part: the one with the longest beginning that fits."""
    return folders[max((start for start in folders if part.startswith(start)), key=len)]


def fetch_library(listed: dict) -> Path:
    """The files of all parts that parts.yaml names, at the commit there, with their licences and the library's own lists."""
    library, folders = listed["library"], listed["folders"]
    shapes = [folder_of(about["part"], folders)["shape"].format(part=about["part"]) for about in listed["parts"].values()]
    beside = [folder[field] for folder in folders.values() for field in ("licence_file", "list")]
    first = folders[""]
    model = {"repo": library["repo"], "commit": library["commit"], "folders": sorted({*shapes, *beside}), "file": first["list"], "licence": first["licence"], "licence_file": first["licence_file"]}
    place = MODELS / library["repo"].rsplit("/", 1)[1]
    fetch(model, place)
    return place


def said_of(part: str, folder: dict, place: Path) -> dict:
    """What the library says about the part."""
    found = json.loads((place / folder["list"]).read_text(encoding="utf-8"))
    rows = found["parts"] if isinstance(found["parts"], list) else next(value for value in found.values() if isinstance(value, list))
    return next(row for row in rows if row["id"] == part)


# ---- a 3MF ----


def read_3mf(file: Path, metal: set[str], alike: dict[str, str]) -> list[tuple[Look, Part]]:
    """The shapes of a 3MF, one for each colour, in metres. It is a stranger's file, so nothing in it may point outside or unpack without end."""
    with zipfile.ZipFile(file) as archive:
        inside = archive.getinfo("3D/3dmodel.model")
        if inside.file_size > MOST_XML:
            raise RuntimeError(f"{file.name} unpacks to {inside.file_size:,} bytes")
        content = archive.read(inside).decode("utf-8-sig")  # as text, or a file in UTF-16 would pass the next line
    if "<!DOCTYPE" in content or "<!ENTITY" in content:
        raise RuntimeError(f"{file.name} declares entities")
    root = ElementTree.fromstring(content)
    if root.get("unit") != "millimeter" or any(element.get("transform") for element in root.iter()):
        raise RuntimeError(f"{file.name} has another unit than millimetres, or moves its shapes")
    colours = {group.get("id"): [base.get("displaycolor")[:7].lower() for base in group.iter(f"{CORE}base")] for group in root.iter(f"{CORE}basematerials")}
    by_colour: dict[str, list[tuple[np.ndarray, np.ndarray]]] = {}
    for thing in root.iter(f"{CORE}object"):
        mesh = thing.find(f"{CORE}mesh")
        if mesh is None:  # it only puts the others together
            continue
        colour = colours[thing.get("pid")][int(thing.get("pindex"))]
        points = np.array([[float(vertex.get(axis)) for axis in "xyz"] for vertex in mesh.iter(f"{CORE}vertex")]) / 1000
        triangles = np.array([[int(triangle.get(corner)) for corner in ("v1", "v2", "v3")] for triangle in mesh.iter(f"{CORE}triangle")])
        by_colour.setdefault(alike.get(colour, colour), []).append((points, triangles))
    parts = []
    for colour, same in by_colour.items():
        starts = np.cumsum([0, *(len(points) for points, _ in same)])
        look = Look(channels_of(colour), colour in metal)
        points, triangles = np.concatenate([points for points, _ in same]), np.concatenate([triangles + start for (_, triangles), start in zip(same, starts)])
        parts.append((look, Part((colour,), look.colour, colour, points, triangles, np.eye(3), np.zeros(3))))
    return parts


def on_stage(parts: list[tuple[Look, Part]]) -> Robot:
    """The part with its front to +x, its middle over 0 and its lowest point on the floor."""
    ends = np.array([end for _, part in parts for end in ends_of(part.points @ FROM_FRONT.T)])
    low, high = ends.min(0), ends.max(0)
    return Robot(parts, FROM_FRONT, np.array([*(-(low + high) / 2)[:2], -low[2]]), None, None)


# ---- fewer triangles ----


def in_sight(shapes: list[tuple[np.ndarray, np.ndarray]]) -> list[np.ndarray]:
    """For each shape, which of its triangles somebody can see. The underside of a chip on its board is hidden."""
    starts = np.cumsum([0, *(len(points) for points, _ in shapes)])
    whole = trimesh.Trimesh(np.concatenate([points for points, _ in shapes]), np.concatenate([triangles + start for (_, triangles), start in zip(shapes, starts)]), process=False)
    rays = trimesh.ray.ray_pyembree.RayMeshIntersector(whole, scale_to_box=True)
    turn = np.arange(WAYS) + 0.5
    height, around = 1 - 2 * turn / WAYS, np.pi * (1 + 5**0.5) * turn
    ways = np.stack([np.cos(around) * np.sqrt(1 - height**2), np.sin(around) * np.sqrt(1 - height**2), height], axis=1)
    seen = np.zeros(len(whole.faces), bool)
    for spot in SPOTS:
        from_here = np.einsum("i,nij->nj", spot, whole.triangles) + whole.face_normals * whole.scale * 2e-5
        for way in ways:
            asked = np.flatnonzero(~seen & (whole.face_normals @ way > 0.03))
            seen[asked[~rays.intersects_any(from_here[asked], np.broadcast_to(way, (len(asked), 3)))]] = True
    return np.split(seen, np.cumsum([len(triangles) for _, triangles in shapes])[:-1])


class Piece(NamedTuple):
    """What hangs together in a shape, such as one resistor, in several versions: points, triangles, metres from the full one."""

    steps: list[tuple[np.ndarray, np.ndarray, float]]

    def lightest(self, allowed: float) -> tuple[np.ndarray, np.ndarray]:
        points, triangles, _ = min((step for step in self.steps if step[2] <= allowed), key=lambda step: len(step[1]))
        return points, triangles


def pieces(shape: Shape) -> list[Piece]:
    found = []
    for group in trimesh.graph.connected_components(trimesh.graph.face_adjacency(shape.triangles), nodes=np.arange(len(shape.triangles)), min_len=1):
        used, corners = np.unique(shape.triangles[group], return_inverse=True)
        full, triangles = shape.points[used], corners.reshape(-1, 3).astype(np.int32)
        steps, looked_at = [(full, triangles, 0.0)], full[:: max(1, len(full) // LOOKED_AT)]
        tries = [(full, 1 - FEWER**step, 3, 1) for step in range(1, STEPS)]
        for bend in BENDS:
            # the library gives up a corner that costs less than a fixed number, so the size of the piece decides how much may be lost
            scale = QUIET / bend
            tries.append((full * shape.half * scale, 0.999, 1, scale * shape.half))
        for points, less, care, scale in tries:
            points, fewer = fast_simplification.simplify(points, triangles, less, agg=care)
            if FEWEST <= len(fewer) < len(triangles):
                points = points / scale
                _, off, _ = trimesh.proximity.closest_point(trimesh.Trimesh(points, fewer, process=False), looked_at)
                steps.append((points, fewer, float(off.max()) * shape.half))
        found.append(Piece(steps))
    return found


def lighter(shapes: dict[str, Shape], aim: int, most: int) -> dict[str, Version]:
    """The shapes without what nobody can see, in `aim` bytes, or in `most` when a point would have to go far from the full form for `aim`. The
    hidden triangles go last, because a closed shape is easier to make light."""
    found, allowed = {key: pieces(shape) for key, shape in shapes.items()}, UNSEEN
    while allowed <= MOST_OFF:
        whole = {}
        for key, own in found.items():
            points, triangles = zip(*(piece.lightest(allowed) for piece in own))
            starts = np.cumsum([0, *(len(part) for part in points)])
            whole[key] = (np.concatenate(points), np.concatenate([part + start for part, start in zip(triangles, starts)]))
        seen = in_sight([(points * shapes[key].half + shapes[key].middle, triangles) for key, (points, triangles) in whole.items()])
        light = {key: Version(*in_file(points, triangles[mine]), allowed) for (key, (points, triangles)), mine in zip(whole.items(), seen) if mine.any()}
        weight = sum(version.weight for version in light.values())
        if weight <= aim or (allowed >= FAR and weight <= most):
            return light
        allowed *= 1.25
    raise RuntimeError(f"it is too heavy, even when a point may be {MOST_OFF * 1000:g} mm off")


# ---- the files ----


def about_part(model: dict, robot: Robot, size: list[float]) -> bytes:
    """What the page needs to know, and the way to the CAD file for whoever draws a case."""
    right, above = model["view"]
    part = {"name": model["part"], "cad": model["cad"], "size_mm": size}
    part |= {field: model[field] for field in ("grade", "note") if model.get(field)}
    about = json.loads(write_json({}, robot, {}, {})) | {"view": {"right": right, "above": above}, "part": part}
    return (json.dumps(about, ensure_ascii=False) + "\n").encode()


def terms(name: str, model: dict, text: str) -> str:
    note = f"Note     {model['note']}\n" if model.get("note") else ""
    return f"""{name}.glb and {name}.json: a 3D model of a component, changed by the Robotics Wiki

By       {model["by"]}
From     {model["library"]}, {model["from"]}
         {model["file"]} at commit {model["commit"]} of {model["repo"]}
CAD      {model["cad"]}
Licence  {model["licence"]}
{note}Changed  Made into another file format, without the triangles that nobody can see and with fewer of the others. Colours that stand for
         metal shine, the lids of radio modules are a plain grey, and the walls of holes in black boards have the colour of the board. Its size was not changed. It was not checked against the
         real part: take the CAD file for a case, and measure yours first.

The text of the licence, as it stands beside the original:

{text}"""


def described(name: str, about: dict, listed: dict, place: Path) -> dict:
    """The part in the words that make_3d.py has for a robot, and what the library says about it."""
    library, part = listed["library"], about["part"]
    folder = folder_of(part, listed["folders"])
    said = said_of(part, folder, place)
    cad = f"{library['repo']}/blob/{library['commit']}/{folder['cad'].format(part=part)}" if folder.get("cad") else quote(said["original"], safe=":/%")
    if not cad.startswith("https://"):
        raise RuntimeError(f"the address of the CAD file is no web address: {cad}")
    return {
        **{field: folder[field] for field in ("by", "licence", "licence_file")},
        "part": part, "library": library["name"], "repo": library["repo"], "commit": library["commit"], "from": library["page"].format(part=part),
        "file": folder["shape"].format(part=part), "cad": cad, "grade": said.get("grade"), "note": about.get("note"), "view": about.get("view", VIEW),
    }  # fmt: skip


def make(name: str, model: dict, rules: dict, place: Path, listed: dict, size_of_row: str) -> dict[str, bytes]:
    if model["licence"] not in rules["licences"]:
        raise RuntimeError(f"may the model be passed on under {model['licence']}? Read its terms; if so, add it to `models` in tools/schema.yaml")
    check_licence(model, place)
    robot = on_stage(read_3mf(place / model["file"], set(listed["metal"]), listed["alike"]))
    ends = np.array([end for _, part in robot.parts for end in ends_of(part.points)]) * 1000
    size = [round(float(side), 1) for side in np.ptp(ends, axis=0)]
    shapes = {part.shape: Shape(part) for _, part in robot.parts}
    about = about_part(model, robot, size)

    full = sum(len(shape.triangles) for shape in shapes.values())
    light = lighter(shapes, *(kilobytes * 1000 - len(about) - 900 * len(shapes) for kilobytes in (AIM_KB, rules["part_kb"])))  # 900: what a shape needs beside its triangles
    glb, _, drawn = write_glb(name, model, robot, shapes, light, {}, matt=True)
    print(
        f"{name:32} {(len(glb) + len(about)) / 1000:4.0f} KB, {drawn:6,} of {full:6,} triangles, at most {next(iter(light.values())).off * 1000:.2f} mm off, "
        f"{' x '.join(f'{side:g}' for side in size)} mm; the row says {size_of_row or 'nothing'}"
    )
    text = (place / model["licence_file"]).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    return {"glb": glb, "json": about, "txt": terms(name, model, text).encode()}


def rows() -> dict[str, dict]:
    files = sorted((ROOT / "wiki" / "components").glob("*/models.yaml"))
    return {row["id"]: row for file in files for row in yaml.safe_load(file.read_text(encoding="utf-8")) or []}


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("rows", nargs="*", help="ids of rows that parts.yaml names")
    parser.add_argument("--all", action="store_true", help="every part of parts.yaml")
    parser.add_argument("--made", type=Path, help="another folder to write to, to try something out; the credits stay as they are")
    args = parser.parse_args()

    listed = yaml.safe_load((HERE / "parts.yaml").read_text(encoding="utf-8"))
    rules = yaml.safe_load((ROOT / "tools" / "schema.yaml").read_text(encoding="utf-8"))["picture"]["models"]
    names, known = list(listed["parts"]) if args.all else args.rows, rows()
    if not names:
        parser.error("name a row, or --all")
    if unknown := [name for name in names if name not in listed["parts"] or name not in known]:
        sys.exit(f"not in tools/pictures/parts.yaml, or no row of a component: {', '.join(unknown)}")
    folder = (args.made or PICTURES / "3d").resolve()
    folder.mkdir(parents=True, exist_ok=True)
    place, credits_file, failed = fetch_library(listed), PICTURES / "credits.yaml", []
    for name in names:
        try:
            model = described(name, listed["parts"][name], listed, place)
            files = make(name, model, rules, place, listed, str((known[name].get("specs") or {}).get("size_mm") or ""))
        except (RuntimeError, ValueError, LookupError, TypeError, AttributeError, StopIteration, zipfile.BadZipFile, ElementTree.ParseError) as problem:  # one bad file does not stop the others
            print(f"{name}: {type(problem).__name__} {problem}", file=sys.stderr)
            failed.append(name)
            continue
        for ending, content in files.items():
            (folder / f"{name}.{ending}").write_bytes(content)
        if not args.made:
            text = add_credit(credits_file.read_text(encoding="utf-8"), f"3d/{name}", credit(model, dt.date.today().isoformat()))
            credits_file.write_text(text, encoding="utf-8", newline="")
    if failed:
        sys.exit(f"not made: {', '.join(failed)}")


if __name__ == "__main__":
    main()
