"""Blender's part of make_3d.py: each shape of a robot without what nobody can see, then with fewer and fewer triangles, and how far each
version is off.

blender --background --factory-startup --offline-mode --python-exit-code 1 -P blender_lighten.py -- <in.npz> <out.npz>

It reads <shape>|points and <shape>|triangles, whose vertices must be joined already, and for each part of the robot part|<number>|shape,
part|<number>|carrier (parts with the same one never move against each other) and part|<number>|place, a 4 x 4 matrix. It writes <shape>|<step>|points, |triangles and |off,
the distance in the unit of the points under which 99 of 100 vertices of the full shape are from the light one.
"""

import sys

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

STEPS = 14
FEWER = 0.72  # each step keeps this share of the triangles of the one before
FEWEST = 60
LOOKED_AT = 6000  # vertices
WAYS = 96  # directions from which a spot may be seen
ENOUGH = 3  # so many of them must see a small triangle. A gap where a large one was would be seen
SPOT = 1 / 40  # of the robot's size: the distance between the spots of a large triangle


# ---- what nobody can see ----


def directions():
    turn = np.arange(WAYS) + 0.5
    height, around = 1 - 2 * turn / WAYS, np.pi * (1 + 5**0.5) * turn
    flat = np.sqrt(1 - height**2)
    ways = np.stack([np.cos(around) * flat, np.sin(around) * flat, height], axis=1)
    return ways[np.random.default_rng(1).permutation(WAYS)]  # in any order, a spot in the open is soon found to be so


def spots(corners, longest, distance):
    """The middle of a triangle, and unless it is tiny also points near its corners, and all over a large one."""
    if longest < distance / 10:
        return corners.mean(0, keepdims=True)
    parts = min(14, 1 + int(longest / distance))
    shares = np.array([(1 / 3, 1 / 3, 1 / 3), *((a / parts, b / parts, 1 - (a + b) / parts) for a in range(parts + 1) for b in range(parts + 1 - a))])
    return (shares * 0.94 + 0.02) @ corners


def in_sight(surface, start, front, enough):
    """Whether a spot is seen from enough directions. One or two look through a narrow gap, at something too dark and small to notice."""
    free = 0
    for left, way in zip(range(len(front), 0, -1), front):
        if free + left < enough:
            return False
        free += surface.ray_cast(start, way)[0] is None
        if free == enough:
            return True
    return False


def seen(shapes, parts):
    """For each shape, which of its triangles can be seen in at least one of its places. Only parts that never move against each other hide
    one another."""
    found = {number: np.zeros(len(triangles), bool) for number, (_, triangles) in shapes.items()}
    placed = [(number, carrier, shapes[number][0] @ place[:3, :3].T + place[:3, 3]) for number, carrier, place in parts]
    everything = np.concatenate([points for _, _, points in placed])
    size = np.linalg.norm(np.ptp(everything, axis=0))
    ways = directions()
    for group in sorted({carrier for _, carrier, _ in placed}):
        own = [(number, points) for number, carrier, points in placed if carrier == group]
        starts = np.cumsum([0, *(len(points) for _, points in own)])
        surface = BVHTree.FromPolygons(
            np.concatenate([points for _, points in own]).tolist(),
            np.concatenate([shapes[number][1] + start for (number, _), start in zip(own, starts)]).tolist(),
            all_triangles=True,
        )
        for number, points in own:
            corners = points[shapes[number][1]].astype(float)
            across = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
            across /= np.linalg.norm(across, axis=1, keepdims=True) + 1e-30
            longest = np.linalg.norm(corners - np.roll(corners, 1, axis=1), axis=2).max(1)
            for triangle in np.flatnonzero(~found[number]):
                front = [Vector(way) for way in ways[ways @ across[triangle] > 0.03].tolist()]
                starts_here = [Vector(spot) for spot in (spots(corners[triangle], longest[triangle], size * SPOT) + across[triangle] * size * 2e-5).tolist()]
                enough = 1 if longest[triangle] > size * SPOT else ENOUGH
                found[number][triangle] = any(in_sight(surface, start, front, enough) for start in starts_here)
    return found


# ---- fewer triangles ----


def steps(points, triangles):
    mesh = bpy.data.meshes.new("shape")
    mesh.from_pydata(points.tolist(), [], triangles.tolist())
    shape = bpy.data.objects.new("shape", mesh)
    bpy.context.scene.collection.objects.link(shape)
    fewer = shape.modifiers.new("fewer", "DECIMATE")
    looked_at = points[:: max(1, len(points) // LOOKED_AT)].tolist()
    yield points, triangles, 0.0
    for step in range(1, STEPS):
        fewer.ratio = FEWER**step
        if fewer.ratio * len(triangles) < FEWEST:
            break
        done = shape.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        done.calc_loop_triangles()
        places = np.empty(3 * len(done.vertices), np.float32)
        corners = np.empty(3 * len(done.loop_triangles), np.int32)
        done.vertices.foreach_get("co", places)
        done.loop_triangles.foreach_get("vertices", corners)
        places, corners = places.reshape(-1, 3), corners.reshape(-1, 3)
        surface = BVHTree.FromPolygons(places.tolist(), corners.tolist(), all_triangles=True)
        yield places, corners, np.percentile([surface.find_nearest(point)[3] for point in looked_at], 99)
    bpy.data.objects.remove(shape)


source, target = sys.argv[sys.argv.index("--") + 1 :]
bpy.ops.wm.read_factory_settings(use_empty=True)
given, made = np.load(source), {}
shapes = {name.split("|")[0]: (given[name], given[name.replace("points", "triangles")]) for name in given.files if name.endswith("|points")}
count = sum(name.endswith("|place") for name in given.files)
parts = [(str(given[f"part|{one}|shape"]), int(given[f"part|{one}|carrier"]), given[f"part|{one}|place"]) for one in range(count)]
visible = seen(shapes, parts)
for number, (points, triangles) in shapes.items():
    triangles = triangles[visible[number]]
    if not len(triangles):
        continue
    used, triangles = np.unique(triangles, return_inverse=True)
    for step, (points, triangles, off) in enumerate(steps(points[used], triangles.reshape(-1, 3).astype(np.int32))):
        made |= {f"{number}|{step}|points": points, f"{number}|{step}|triangles": triangles, f"{number}|{step}|off": np.array(off)}
np.savez(target, **made)
