"""Blender's part: photograph robots in one studio, each once in a square and once for the line-up. render_robots.py starts it.

blender --background --factory-startup --offline-mode --python-exit-code 1 -P blender_studio.py -- <folder> <samples> <page> [<page> ...]

It reads <folder>/<page>.npz and writes <page>-square.png, <page>-line-up.png and <page>.json beside it.
"""

import json
import math
import sys
import time
from itertools import product
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Vector

SQUARE = 900  # pixels; made smaller to 720 afterwards, which hides the grain
PIXELS_PER_METRE = 640
SMALL_ROBOT = 0.3  # metres from corner to corner; below it the line-up picture is three times as fine
MOST_TRIANGLES = 500_000


def linear(colour):
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in colour) + (1,)


def material(colour, metal, picture):
    made = bpy.data.materials.new("look")
    made.use_nodes = True
    surface = made.node_tree.nodes["Principled BSDF"].inputs
    surface["Base Color"].default_value = linear(colour)
    if picture is not None:
        height, width, _ = picture.shape
        image = bpy.data.images.new("picture", width, height)
        # Blender wants the lowest row first, and how solid each pixel is
        image.pixels.foreach_set(np.dstack([picture[::-1] / 255, np.ones((height, width))]).astype(np.float32).ravel())
        node = made.node_tree.nodes.new("ShaderNodeTexImage")
        node.image = image
        made.node_tree.links.new(node.outputs["Color"], surface["Base Color"])
    surface["Metallic"].default_value = 0.75 if metal else 0
    surface["Roughness"].default_value = 0.32 if metal else 0.42 if min(colour) > 0.75 else 0.5
    return made


def without_flat_triangles(points, triangles):
    """A CAD mesh may have thousands of triangles without a surface, and Blender then joins its vertices for many minutes."""
    _, first, same = np.unique(np.round(points / 1e-5), axis=0, return_index=True, return_inverse=True)
    triangles = same.reshape(-1)[triangles]
    a, b, c = triangles.T
    solid = (a != b) & (b != c) & (a != c)
    return points[first], triangles[solid], solid


def build(file):
    """The robot as one object for each look. Returns the two corners of the box round it."""
    parts = np.load(file)
    keys = sorted({name.split("|")[0] for name in parts.files})
    total = sum(len(parts[f"{key}|triangles"]) for key in keys)
    for key in keys:
        points, triangles, solid = without_flat_triangles(parts[f"{key}|points"], parts[f"{key}|triangles"])
        mesh = bpy.data.meshes.new(key)
        mesh.from_pydata(points.tolist(), [], triangles.tolist())
        picture = parts[f"{key}|picture"] if f"{key}|picture" in parts.files else None
        mesh.materials.append(material(parts[f"{key}|colour"].tolist(), bool(parts[f"{key}|metal"]), picture))
        if picture is not None:
            corners = parts[f"{key}|corners"][solid]
            corners[..., 1] = 1 - corners[..., 1]  # Blender counts from the bottom
            mesh.uv_layers.new(name="picture").data.foreach_set("uv", corners.ravel())
        robot = bpy.data.objects.new(key, mesh)
        bpy.context.scene.collection.objects.link(robot)
        # a CAD mesh comes face by face: join its vertices, or it tears when triangles are taken away
        joined = bmesh.new()
        joined.from_mesh(mesh)
        bmesh.ops.remove_doubles(joined, verts=joined.verts, dist=1e-5)
        joined.to_mesh(mesh)
        joined.free()
        bpy.context.view_layer.objects.active = robot
        robot.select_set(True)
        if total > MOST_TRIANGLES and len(triangles) > 3000:
            fewer = robot.modifiers.new("fewer", "DECIMATE")
            fewer.ratio = MOST_TRIANGLES / total
            bpy.ops.object.modifier_apply(modifier="fewer")
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32))
        robot.select_set(False)
    everything = np.concatenate([parts[f"{key}|points"] for key in keys])
    return Vector(everything.min(0).tolist()), Vector(everything.max(0).tolist())


def look_at(thing, target):
    thing.rotation_euler = (target - thing.location).to_track_quat("-Z", "Y").to_euler()


def light(middle, radius, way, size, strength, colour=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=middle + Vector(way) * radius)
    lamp = bpy.context.object
    lamp.data.size, lamp.data.energy, lamp.data.color = size * radius, strength * radius**2, colour
    look_at(lamp, middle)


def studio(middle, radius, samples):
    """Lights, room and floor grow with the robot, so that a gripper and a humanoid stand in the same light."""
    scene = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=40 * radius)
    bpy.context.object.is_shadow_catcher = True
    scene.world = bpy.data.worlds.new("room")
    scene.world.use_nodes = True
    room = scene.world.node_tree.nodes["Background"].inputs
    room["Color"].default_value, room["Strength"].default_value = (0.86, 0.92, 1, 1), 0.46
    light(middle, radius, (1.2, -2.6, 3.0), 1.7, 165, (1, 0.97, 0.93))
    light(middle, radius, (2.8, 1.8, 1.2), 1.6, 55, (0.88, 0.94, 1))
    light(middle, radius, (-2.4, 1.4, 2.8), 1.4, 150)

    render, cycles = scene.render, scene.cycles
    render.engine, cycles.device, cycles.samples = "CYCLES", "CPU", samples
    cycles.use_denoising = True
    cycles.denoising_quality = cycles.denoising_prefilter = "FAST"
    cycles.max_bounces, cycles.diffuse_bounces, cycles.glossy_bounces = 5, 2, 2
    render.film_transparent = True
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    render.image_settings.file_format, render.image_settings.color_mode = "PNG", "RGBA"


def way(right, above):
    """The direction from the robot to a camera that stands so many degrees to its right and above it."""
    side, height = math.radians(-right), math.radians(above)
    return Vector((math.cos(side) * math.cos(height), math.sin(side) * math.cos(height), math.sin(height)))


def shoot(file, width, height):
    render = bpy.context.scene.render
    render.resolution_x, render.resolution_y, render.filepath = width, height, str(file)
    bpy.ops.render.render(write_still=True)


def photograph(folder, name, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    low, high = build(folder / f"{name}.npz")
    middle, radius = (low + high) / 2, (high - low).length / 2
    studio(middle, radius, samples)
    bpy.ops.object.camera_add()
    camera = bpy.context.scene.camera = bpy.context.object

    camera.data.lens = 80
    half_view = math.atan(camera.data.sensor_width / 2 / camera.data.lens)
    camera.location = middle + way(50, 16) * radius / math.sin(half_view) * 1.1
    look_at(camera, middle)
    shoot(folder / f"{name}-square.png", SQUARE, SQUARE)

    camera.data.type = "ORTHO"
    camera.location = middle + way(52, 9) * max(6, 6 * radius)
    look_at(camera, middle)
    bpy.context.view_layer.update()
    seen = camera.matrix_world.inverted()
    corners = [seen @ Vector(corner) for corner in product(*zip(low, high))]
    feet = seen @ Vector((0, 0, 0))
    # room for the shadow at the sides and below
    across = 1.1 * max(corner.x for corner in corners) + 0.03 + 0.05 * radius
    up = max(max(corner.y for corner in corners) + 0.02, -min(corner.y for corner in corners) + 0.05 * radius + 0.02)
    scale = PIXELS_PER_METRE if 2 * radius > SMALL_ROBOT else 3 * PIXELS_PER_METRE
    width, height = int(2 * across * scale), int(2 * up * scale)
    camera.data.ortho_scale = max(width, height) / scale
    shoot(folder / f"{name}-line-up.png", width, height)
    measures = {
        "pixels_per_metre": scale, "w": width, "h": height,
        "x": round(width / 2 + feet.x * scale, 1), "y": round(height / 2 - feet.y * scale, 1),
        "height_m": round(high.z - low.z, 3), "width_m": round(max(high.x - low.x, high.y - low.y), 3),
    }  # fmt: skip
    (folder / f"{name}.json").write_text(json.dumps(measures), encoding="utf-8")


folder, samples, *names = sys.argv[sys.argv.index("--") + 1 :]
for name in names:
    start = time.time()
    photograph(Path(folder), name, int(samples))
    print(f"PHOTOGRAPHED {name} {time.time() - start:.1f}", flush=True)
