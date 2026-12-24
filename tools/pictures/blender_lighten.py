"""Blender's part of make_3d.py: each shape of a robot with fewer and fewer triangles, and how far each version is off.

blender --background --factory-startup --offline-mode --python-exit-code 1 -P blender_lighten.py -- <in.npz> <out.npz>

It reads <shape>|points and <shape>|triangles, whose vertices must be joined already. It writes <shape>|<step>|points, |triangles and |off,
the distance in the unit of the points under which 99 of 100 vertices of the full shape are from the light one.
"""

import sys

import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

STEPS = 14
FEWER = 0.72  # each step keeps this share of the triangles of the one before
FEWEST = 60
LOOKED_AT = 6000  # vertices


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
shapes, made = np.load(source), {}
for number in sorted({name.split("|")[0] for name in shapes.files}):
    for step, (points, triangles, off) in enumerate(steps(shapes[f"{number}|points"], shapes[f"{number}|triangles"])):
        made |= {f"{number}|{step}|points": points, f"{number}|{step}|triangles": triangles, f"{number}|{step}|off": np.array(off)}
np.savez(target, **made)
