"""Make a robot's GLB light enough for a web page: join the vertices of each mesh, take triangles away, smooth it, write it back.

    blender --background --factory-startup --offline-mode --python-exit-code 1 -P lighten-glb.py -- in.glb out.glb 0.25
    blender --background --factory-startup --offline-mode --python-exit-code 1 -P lighten-glb.py -- --self-test

The last number is the share of the triangles to keep. Parts of fewer than SMALL triangles stay whole. Names, places and materials
survive. Run it with Blender, not with python.
"""
import math
import os
import sys
import tempfile

import bmesh
import bpy

SMALL = 200
WELD = 1e-5                     # m: vertices this close are one
SMOOTH = math.radians(30)       # edges sharper than this stay sharp


def meshes():
    return [o for o in bpy.context.scene.objects if o.type == "MESH"]


def triangles(objects):
    return sum(len(p.vertices) - 2 for o in objects for p in o.data.polygons)


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)


def lighten(source, target, keep):
    load(source)
    parts, before = meshes(), triangles(meshes())
    for o in parts:
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        # a CAD part comes meshed face by face; taking triangles from unjoined faces tears it apart
        joined = bmesh.new()
        joined.from_mesh(o.data)
        bmesh.ops.remove_doubles(joined, verts=joined.verts, dist=WELD)
        joined.to_mesh(o.data)
        joined.free()
        if keep < 1 and triangles([o]) >= SMALL:
            modifier = o.modifiers.new("lighten", "DECIMATE")
            modifier.ratio = keep
            bpy.ops.object.modifier_apply(modifier=modifier.name)
        bpy.ops.object.shade_smooth_by_angle(angle=SMOOTH)
    after = triangles(parts)
    bpy.ops.export_scene.gltf(filepath=target, export_format="GLB", export_animations=False)
    print("%d parts, %d -> %d triangles, %.2f -> %.2f MB"
          % (len(parts), before, after, os.path.getsize(source) / 1e6, os.path.getsize(target) / 1e6))


def self_test(folder):
    whole, light = os.path.join(folder, "whole.glb"), os.path.join(folder, "light.glb")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.1)
    bpy.context.object.name = "ball"
    bpy.ops.object.modifier_add(type="EDGE_SPLIT")          # every face on its own, as a CAD export has them
    bpy.context.object.modifiers[0].split_angle = 0
    bpy.ops.object.modifier_apply(modifier=bpy.context.object.modifiers[0].name)
    bpy.ops.mesh.primitive_cube_add(size=0.05, location=(0.3, 0, 0))
    bpy.context.object.name = "small box"
    bpy.ops.export_scene.gltf(filepath=whole, export_format="GLB")
    lighten(whole, light, 0.25)
    load(light)
    parts = {o.name: o for o in meshes()}
    ball = parts["ball"]
    full = 64 * 2 + 64 * 30 * 2
    results = {
        "both parts are there by name": set(parts) == {"ball", "small box"},
        "a quarter of the ball's %d triangles is left: %d" % (full, triangles([ball])): abs(triangles([ball]) - full / 4) < 0.02 * full,
        "the ball is still 200 mm across: %.1f" % (1000 * max(ball.dimensions)): abs(max(ball.dimensions) - 0.2) < 0.002,
        "the box is whole: %d" % triangles([parts["small box"]]): triangles([parts["small box"]]) == 12,
    }
    for name, ok in results.items():
        print("ok   " if ok else "WRONG", name)
    if not all(results.values()):
        raise SystemExit("self-test failed")


arguments = sys.argv[sys.argv.index("--") + 1:]
if arguments == ["--self-test"]:
    with tempfile.TemporaryDirectory() as folder:
        self_test(folder)
else:
    lighten(arguments[0], arguments[1], float(arguments[2]))
