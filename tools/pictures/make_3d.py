#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["cascadio>=0.0.17", "fast-simplification>=0.1.9", "mujoco>=3.3", "networkx>=3", "numpy>=2", "pillow>=11", "pycollada>=0.9", "pyyaml>=6", "trimesh>=4.6", "xacro>=2.2"]
# ///
"""Make the 3D model that a robot's page shows, from its open model, as tools/pictures/models.yaml describes it.

  uv run tools/pictures/make_3d.py so-101 unitree-go2     into pictures/3d/, with the credits
  uv run tools/pictures/make_3d.py so-101 --made <folder>  into another folder, without the credits

For each robot it writes <page>.glb (the parts, in the pose of the picture), <page>.json (the joints that a reader can move, and where
the camera looks) and <page>.txt (where the model is from, what was changed, and its licence). It takes away triangles until the first
two fit into the weight that tools/schema.yaml allows, first where that is seen the least. Build the site and look at the robot's page before you commit.

Blender comes from --blender, from the variable BLENDER, or from the PATH.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import shutil
import struct
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

import mujoco
import numpy as np
import trimesh
import yaml
from numpy.polynomial import Polynomial

from fetch_model import fetch, licences
from load_model import Look, Part, Robot, couplings, ends_of, joint_number, load_robot
from render_robots import HERE, MODELS, PICTURES, ROOT, add_credit, credit, run_blender

MOST_JOINTS = 8  # a robot with more can only be turned
CREASE = math.cos(math.radians(32))  # a sharper edge stays sharp, as in the pictures
# from +z up to the +y up of glTF
UPRIGHT = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)
HINGE, SLIDE = mujoco.mjtJoint.mjJNT_HINGE, mujoco.mjtJoint.mjJNT_SLIDE


# ---- the joints ----


def shown_joints(model: dict, robot: Robot) -> dict[int, str]:
    """The joints that get a slider, with the names that a reader sees."""
    compiled = robot.compiled
    if compiled is None:
        return {}
    if "joints" in model:
        chosen = {joint_number(compiled, joint): shown for joint, shown in (model["joints"] or {}).items()}
        if len(chosen) > MOST_JOINTS:
            raise RuntimeError(f"`joints` names {len(chosen)} joints; at most {MOST_JOINTS}")
        return chosen
    following = couplings(compiled, set())
    numbers = [number for number in range(compiled.njnt) if compiled.jnt_type[number] in (HINGE, SLIDE) and number not in following]
    names = {number: mujoco.mj_id2name(compiled, mujoco.mjtObj.mjOBJ_JOINT, number) or f"joint {number + 1}" for number in numbers}
    return {} if len(names) > MOST_JOINTS else {number: re.sub(r"[_\W]+", " ", name).strip().capitalize() for number, name in names.items()}


def followers(compiled: mujoco.MjModel | None, joints: dict[int, str]) -> dict[int, tuple[int, Polynomial]]:
    """The joints that move with one that has a slider."""
    return {} if compiled is None else {one: found for one, found in couplings(compiled, set(joints)).items() if found[0] in joints and one not in joints}


def unit_of(kind: int) -> float:
    """The page counts in degrees and millimetres."""
    return 180 / math.pi if kind == HINGE else 1000


def movement(robot: Robot, number: int, nodes: dict[int, str]) -> dict:
    """What moves, and how. Axis and place are those of the start pose, seen from the part."""
    compiled, data = robot.compiled, robot.data
    body = int(compiled.jnt_bodyid[number])
    turned = data.xmat[body].reshape(3, 3)
    return {
        "node": nodes[body],
        "kind": "hinge" if compiled.jnt_type[number] == HINGE else "slide",
        "axis": rounded(data.xaxis[number] @ turned),
        "at": rounded((data.xanchor[number] - data.xpos[body]) @ turned),
    }


def joint_entry(model: dict, robot: Robot, number: int, shown: str, nodes: dict[int, str], following: dict[int, tuple[int, Polynomial]]) -> dict:
    """What the page needs for a slider, in whole degrees or millimetres."""
    compiled, data = robot.compiled, robot.data
    kind = compiled.jnt_type[number]
    if kind not in (HINGE, SLIDE):
        raise RuntimeError(f"the joint '{shown}' neither turns nor slides")
    if kind == SLIDE and not compiled.jnt_limited[number]:
        raise RuntimeError(f"the joint '{shown}' slides without a limit")
    unit = unit_of(kind)
    low, high = compiled.jnt_range[number] * unit if compiled.jnt_limited[number] else (-180, 180)
    start = data.qpos[compiled.jnt_qposadr[number]] * unit
    name = mujoco.mj_id2name(compiled, mujoco.mjtObj.mjOBJ_JOINT, number)
    entry = {
        "name": shown,
        **movement(robot, number, nodes),
        "range": [math.ceil(low - 0.01), math.floor(high + 0.01)],
        "start": round(start, 2),
    }
    if sway := model.get("sway", {}).get(name):
        entry["sway"] = round(sway * unit, 1)
        if not low <= start - sway * unit <= start + sway * unit <= high:
            raise RuntimeError(f"`sway` moves '{name}' past its limit")
    if with_it := [(one, curve) for one, (leader, curve) in following.items() if leader == number]:
        # `curve`: the numbers a, b, c of a + b x + c x x, with x the value on the slider
        entry["with"] = [
            {**movement(robot, one, nodes), "curve": rounded((unit_of(compiled.jnt_type[one]) * curve(Polynomial([0, 1 / unit]))).coef, 8)} for one, curve in with_it
        ]
    return entry


def rounded(numbers, digits: int = 6) -> list[float]:
    return [round(float(number), digits) + 0.0 for number in numbers]  # + 0.0 makes -0.0 a plain 0


# ---- fewer triangles ----


class Shape:
    """A shape as the model has it, its vertices joined: a CAD mesh comes face by face, and would tear."""

    def __init__(self, part: Part):
        mesh = trimesh.Trimesh(part.points, part.triangles, process=False)
        mesh.merge_vertices(digits_vertex=5)
        mesh.update_faces(mesh.nondegenerate_faces())
        self.middle = mesh.bounds.mean(0)
        self.half = float(mesh.extents.max()) / 2
        self.points = ((mesh.vertices - self.middle) / self.half).astype(np.float32)
        self.triangles = mesh.faces.astype(np.int32)


class Version(NamedTuple):
    """A shape with some of its triangles, in the numbers of the file."""

    places: np.ndarray
    normals: np.ndarray
    triangles: np.ndarray
    off: float  # metres from the full shape

    @property
    def weight(self) -> int:
        """Bytes in the file: a vertex has 12, as `Glb.mesh` writes it."""
        return 12 * len(self.places) + self.triangles.size * (2 if len(self.places) <= 65535 else 4)


def carrier(robot: Robot, body: int, movers: set[int]) -> int:
    """The body that moves this one: itself, the nearest one above it with a joint of its own, or the ground."""
    while body and body not in movers:
        body = robot.compiled.body_parentid[body]
    return int(body)


def moving_bodies(robot: Robot, joints: dict[int, str]) -> set[int]:
    return {int(robot.compiled.jnt_bodyid[number]) for number in [*joints, *followers(robot.compiled, joints)]}


def versions(blender: str, robot: Robot, shapes: dict[str, Shape], movers: set[int]) -> dict[str, list[Version]]:
    """Each shape that can be seen, without what is hidden inside, with fewer and fewer triangles."""
    with tempfile.TemporaryDirectory() as scratch:
        full, light = Path(scratch) / "full.npz", Path(scratch) / "light.npz"
        arrays = {}
        for number, shape in enumerate(shapes.values()):
            arrays |= {f"{number}|points": shape.points, f"{number}|triangles": shape.triangles}
        numbers = {key: number for number, key in enumerate(shapes)}
        for one, (_, part) in enumerate(robot.parts):
            shape, place = shapes[part.shape], np.eye(4)
            place[:3, :3], place[:3, 3] = part.turn * shape.half, part.turn @ shape.middle + part.shift
            arrays |= {f"part|{one}|shape": np.array(numbers[part.shape]), f"part|{one}|carrier": np.array(carrier(robot, part.body, movers)), f"part|{one}|place": place}
        np.savez(full, **arrays)
        run_blender(blender, "blender_lighten.py", str(full), str(light))
        found: dict[str, list[Version]] = {}
        with np.load(light) as made:
            for number, (key, shape) in enumerate(shapes.items()):
                steps = sum(name.startswith(f"{number}|") and name.endswith("|off") for name in made.files)
                found[key] = [
                    Version(*in_file(made[f"{number}|{step}|points"], made[f"{number}|{step}|triangles"]), float(made[f"{number}|{step}|off"]) * shape.half)
                    for step in range(steps)
                ]
        return {key: steps for key, steps in found.items() if steps}


def chosen(found: dict[str, list[Version]], room: int) -> dict[str, Version]:
    """The versions that fit together, with the same care for each shape: the one that is off the most gets more triangles first."""
    step = {key: len(steps) - 1 for key, steps in found.items()}
    left = room - sum(steps[-1].weight for steps in found.values())
    if left < 0:
        raise RuntimeError("it is too heavy: draw fewer small parts with `leave_out`")
    open_ones = set(found)
    while open_ones:
        key = max(open_ones, key=lambda key: found[key][step[key]].off)
        more = found[key][step[key] - 1].weight - found[key][step[key]].weight if step[key] else 0
        if step[key] == 0 or more > left:
            open_ones.remove(key)
        else:
            step[key] -= 1
            left -= more
    return {key: found[key][step[key]] for key in found}


def in_file(points: np.ndarray, triangles: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Points and normals in the numbers of the file, and the triangles."""
    corners = points[triangles].astype(float)
    across = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    good = np.linalg.norm(across, axis=1) > 1e-12
    triangles, across = triangles[good], across[good]
    normals = np.round(corner_normals(triangles, across) * 127).astype(np.int8)
    places = np.round(np.clip(points[triangles.ravel()], -1, 1) * 32767).astype(np.int16)
    # corners with the same place and normal are one vertex
    vertices, index = np.unique(np.concatenate([places, normals.astype(np.int16)], axis=1), axis=0, return_inverse=True)
    return vertices[:, :3], vertices[:, 3:].astype(np.int8), index.reshape(-1, 3)


def corner_normals(triangles: np.ndarray, across: np.ndarray) -> np.ndarray:
    """For each corner the normal of the smooth patch round its vertex: the faces that lead to its own without a crease, large ones first."""
    flat = across / np.linalg.norm(across, axis=1, keepdims=True)
    vertex = triangles.ravel()
    face = np.repeat(np.arange(len(triangles)), 3)
    order = np.argsort(vertex, kind="stable")
    starts = np.flatnonzero(np.r_[True, np.diff(vertex[order]) > 0])
    sizes = np.diff(np.r_[starts, len(order)])
    # every pair of corners that meet in a vertex
    around = np.repeat(sizes, sizes)
    first = np.repeat(np.arange(len(order)), around)
    second = np.repeat(np.repeat(starts, sizes), around) + np.arange(len(first)) - np.repeat(np.cumsum(around) - around, around)
    one, other = order[first], order[second]
    smooth = (flat[face[one]] * flat[face[other]]).sum(1) > CREASE
    one, other = one[smooth], other[smooth]
    group = np.arange(len(vertex))  # the first corner of the smooth patch that a corner belongs to
    while True:
        lower = group.copy()
        np.minimum.at(lower, one, group[other])
        if (lower == group).all():
            break
        group = lower
    total = np.zeros((len(vertex), 3))
    np.add.at(total, group, across[face])
    length = np.linalg.norm(total, axis=1)[group]
    # faces of a patch that look in opposite directions cancel out: then each keeps its own
    return np.where((length > 1e-12)[:, None], total[group] / np.maximum(length, 1e-12)[:, None], flat[face])


# ---- the files ----


def material(look: Look, matt: bool = False) -> dict:
    """The surface that blender_studio.py gives the same colour. It is drawn from both sides: behind a deep hole, whose bottom was taken away as
    hardly seen, stands then the inside of the part and not the page. `matt` is for flat boards: a smooth one mirrors the lamp and looks pale."""
    linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4 for channel in look.colour]
    rough = 0.32 if look.metal else 0.85 if matt else 0.42 if min(look.colour) > 0.75 else 0.5
    return {"doubleSided": True, "pbrMetallicRoughness": {"baseColorFactor": [*rounded(linear, 4), 1], "metallicFactor": 0.75 if look.metal else 0, "roughnessFactor": rough}}


class Glb:
    def __init__(self, about: dict):
        self.tree = {
            "asset": {"version": "2.0", **about}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [], "meshes": [], "materials": [],
            "accessors": [], "bufferViews": [], "extensionsUsed": ["KHR_mesh_quantization"], "extensionsRequired": ["KHR_mesh_quantization"],
        }  # fmt: skip
        self.data = bytearray()

    def add(self, what: str, thing: dict) -> int:
        self.tree[what].append(thing)
        return len(self.tree[what]) - 1

    def node(self, parent: int | None, turn: np.ndarray, shift: np.ndarray, **more) -> int:
        quaternion = trimesh.transformations.quaternion_from_matrix(np.block([[turn, np.zeros((3, 1))], [np.zeros((1, 3)), np.ones((1, 1))]]))
        number = self.add("nodes", {**more, "translation": rounded(shift), "rotation": rounded([*quaternion[1:], quaternion[0]])})
        if parent is not None:
            self.tree["nodes"][parent].setdefault("children", []).append(number)
        return number

    def array(self, values: np.ndarray, target: int, kind: int, **more) -> int:
        """`values` padded to a multiple of four bytes a row, as the graphics card wants it."""
        content = values.tobytes()
        view = {"buffer": 0, "byteOffset": len(self.data), "byteLength": len(content), "target": target}
        if values.ndim == 2:
            view["byteStride"] = values.strides[0]
        self.data += content + bytes(-len(content) % 4)
        return self.add("accessors", {"bufferView": self.add("bufferViews", view), "componentType": kind, "count": len(values), **more})

    def mesh(self, version: Version) -> dict:
        places, normals, triangles, _ = version

        def padded(values: np.ndarray) -> np.ndarray:
            return np.concatenate([values, np.zeros((len(values), 1), values.dtype)], axis=1)

        wide = len(places) > 65535
        ends = {"min": places.min(0).tolist(), "max": places.max(0).tolist()}
        return {
            "attributes": {
                "POSITION": self.array(padded(places), 34962, 5122, normalized=True, type="VEC3", **ends),
                "NORMAL": self.array(padded(normals), 34962, 5120, normalized=True, type="VEC3"),
            },
            "indices": self.array(triangles.ravel().astype(np.uint32 if wide else np.uint16), 34963, 5125 if wide else 5123, type="SCALAR"),
        }

    def content(self) -> bytes:
        text = json.dumps(self.tree | {"buffers": [{"byteLength": len(self.data)}]}, separators=(",", ":"), ensure_ascii=False).encode()
        text += b" " * (-len(text) % 4)
        head = struct.pack("<4sII", b"glTF", 2, 28 + len(text) + len(self.data))
        return head + struct.pack("<I4s", len(text), b"JSON") + text + struct.pack("<I4s", len(self.data), b"BIN\0") + bytes(self.data)


def write_glb(name: str, model: dict, robot: Robot, shapes: dict[str, Shape], light: dict[str, Version], joints: dict[int, str], matt: bool = False) -> tuple[bytes, dict[int, str], int]:
    """The file, the name of the node of each body that moves, and the number of triangles drawn."""
    glb = Glb({"generator": "Robotics Wiki, tools/pictures/make_3d.py", "copyright": f"{model['by']}, {model['licence']}"})
    looks = list(dict.fromkeys(look for look, _ in robot.parts))
    glb.tree["materials"] = [material(look, matt) for look in looks]
    top = glb.node(None, UPRIGHT @ robot.turn, UPRIGHT @ robot.shift, name=name)
    compiled, data = robot.compiled, robot.data
    frames = {0: (top, np.eye(3), np.zeros(3))}  # body that moves by itself: its node, and where it is
    names: dict[int, str] = {}

    def place(body: int, turn: np.ndarray, shift: np.ndarray, **more) -> int:
        node, base, origin = frames[body]
        return glb.node(node, base.T @ turn, (shift - origin) @ base, **more)

    for body in sorted(moving_bodies(robot, joints)):  # MuJoCo counts a body after the one that carries it
        turn, shift = data.xmat[body].reshape(3, 3), data.xpos[body]
        called = re.sub(r"\W+", "_", mujoco.mj_id2name(compiled, mujoco.mjtObj.mjOBJ_BODY, body) or "body")
        names[body] = f"{called}-{body}"
        frames[body] = (place(carrier(robot, body, set(frames)), turn, shift, name=names[body]), turn, shift)

    arrays = {key: glb.mesh(version) for key, version in light.items()}
    meshes: dict[tuple[str, Look], int] = {}
    for look, part in robot.parts:
        if part.shape not in light:  # it is hidden inside
            continue
        shape, key = shapes[part.shape], (part.shape, look)
        if key not in meshes:
            meshes[key] = glb.add("meshes", {"primitives": [arrays[part.shape] | {"material": looks.index(look)}]})
        place(carrier(robot, part.body, set(frames)), part.turn, part.turn @ shape.middle + part.shift, mesh=meshes[key], scale=[round(shape.half, 7)] * 3)
    return glb.content(), names, sum(len(light[part.shape].triangles) for _, part in robot.parts if part.shape in light)


def write_json(model: dict, robot: Robot, joints: dict[int, str], nodes: dict[int, str]) -> bytes:
    """The joints, and the ball round the robot at which the camera looks. blender_studio.py puts its camera by the same one."""
    ends = np.array([end for _, part in robot.parts for end in ends_of(part.placed @ robot.turn.T + robot.shift)])
    low, high = ends.min(0), ends.max(0)
    following = followers(robot.compiled, joints)
    about = {
        "middle": rounded(UPRIGHT @ ((low + high) / 2), 4),
        "radius": round(float(np.linalg.norm(high - low)) / 2, 4),
        "joints": [joint_entry(model, robot, number, shown, nodes, following) for number, shown in joints.items()],
    }
    return (json.dumps(about, ensure_ascii=False) + "\n").encode()


def terms(name: str, model: dict, texts: list[str]) -> str:
    source = model.get("from", model["repo"])
    extra = "".join(f"{word:8} {model[field]}\n" for word, field in (("Shows", "shows"), ("Note", "note")) if model.get(field))
    return f"""{name}.glb and {name}.json: a 3D model of a robot, changed by the Robotics Wiki

By       {model["by"]}
From     {source}
         {model["file"]} at commit {model["commit"]}
Licence  {model["licence"]}
{extra}Changed  Fewer triangles, colours and a pose of our own, only the parts that are seen, and limits of the joints in whole degrees or
         millimetres. Take the original for anything but looking at it.

The text of the licence, as it stands beside the original:

{(chr(10) + "-" * 100 + chr(10) * 2).join(texts)}"""


def make(name: str, model: dict, rules: dict, blender: str) -> dict[str, bytes]:
    if unknown := [licence for licence in licences(model) if licence not in rules["licences"]]:
        raise RuntimeError(f"may the model be passed on under {', '.join(unknown)}? Read its terms; if so, add it to `models` in tools/schema.yaml")
    robot = load_robot(model, fetch(model, MODELS / name))
    joints = shown_joints(model, robot)
    if unknown := [joint for joint in model.get("sway", {}) if joint_number(robot.compiled, joint) not in joints]:
        raise RuntimeError(f"`sway` names joints without a slider: {', '.join(unknown)}")
    shapes: dict[str, Shape] = {}
    for _, part in robot.parts:
        if part.shape not in shapes:
            shapes[part.shape] = Shape(part)
    all_triangles = sum(len(shape.triangles) for shape in shapes.values())

    found, room = versions(blender, robot, shapes, moving_bodies(robot, joints)), rules["max_kb"] * 1000
    glb, nodes, _ = write_glb(name, model, robot, shapes, {key: steps[-1] for key, steps in found.items()}, joints)
    about = write_json(model, robot, joints, nodes)
    frame = len(glb) + len(about) - sum(steps[-1].weight for steps in found.values())  # what the file holds beside the triangles
    light = chosen(found, room - frame - 2000)  # longer numbers in the frame, and the gaps between the arrays
    glb, nodes, drawn = write_glb(name, model, robot, shapes, light, joints)
    kept, off = sum(len(version.triangles) for version in light.values()), max(version.off for version in light.values())
    print(
        f"{name:32} {len(glb) / 1000:.0f} + {len(about) / 1000:.1f} KB, {len(joints)} joints, {kept:,} of {all_triangles:,} triangles "
        f"({sum(len(steps[0].triangles) for steps in found.values()):,} can be seen), "
        f"{drawn:,} drawn, at most {off * 1000:.2f} mm off"
    )
    texts = [(MODELS / name / file).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") for file in licences(model).values()]
    return {"glb": glb, "json": about, "txt": terms(name, model, texts).encode()}


def main() -> None:
    for stream in (sys.stdout, sys.stderr):  # CAD parts have names that a Windows console cannot print
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("robots", nargs="+", help="names of wiki pages that models.yaml describes")
    parser.add_argument("--made", type=Path, help="another folder to write to, to try something out; the credits stay as they are")
    parser.add_argument("--blender", default=os.environ.get("BLENDER") or shutil.which("blender"), help="the Blender program")
    args = parser.parse_args()

    models = yaml.safe_load((HERE / "models.yaml").read_text(encoding="utf-8"))
    rules = yaml.safe_load((ROOT / "tools" / "schema.yaml").read_text(encoding="utf-8"))["picture"]["models"]
    if unknown := [name for name in args.robots if name not in models]:
        sys.exit(f"not in tools/pictures/models.yaml: {', '.join(unknown)}")
    if not args.blender:
        sys.exit("Blender was not found: name it with --blender or in the variable BLENDER")
    folder = (args.made or PICTURES / "3d").resolve()
    folder.mkdir(parents=True, exist_ok=True)
    credits_file, failed = PICTURES / "credits.yaml", []
    for name in args.robots:
        try:
            files = make(name, models[name], rules, args.blender)
        except (RuntimeError, ValueError, KeyError) as problem:  # one bad model does not stop the others
            print(f"{name}: {problem}", file=sys.stderr)
            failed.append(name)
            continue
        for ending, content in files.items():
            (folder / f"{name}.{ending}").write_bytes(content)
        if not args.made:
            text = add_credit(credits_file.read_text(encoding="utf-8"), f"3d/{name}", credit(models[name], dt.date.today().isoformat()))
            credits_file.write_text(text, encoding="utf-8", newline="")
    if failed:
        sys.exit(f"not made: {', '.join(failed)}")


if __name__ == "__main__":
    main()
