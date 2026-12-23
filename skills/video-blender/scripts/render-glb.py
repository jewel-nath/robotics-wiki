"""Render a still of a robot's GLB in a plain studio: a floor, three soft lights and a camera that fits the robot.

    blender --background --factory-startup --offline-mode --python-exit-code 1 -P render-glb.py -- robot.glb robot.png [options]

    --azimuth 35     degrees round the robot; 0 looks at the side that faces +Z in the GLB
    --elevation 15   degrees above the floor
    --samples 32     more is cleaner and slower
    --size 1280x720

Run it with Blender, not with python. For a film, change the angle or the parts between frames and render still after still.
"""
import argparse
import math
import sys
import time

import bpy
from mathutils import Vector


def arguments():
    parser = argparse.ArgumentParser(prog="render-glb.py")
    parser.add_argument("model")
    parser.add_argument("picture")
    parser.add_argument("--azimuth", type=float, default=35)
    parser.add_argument("--elevation", type=float, default=15)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--size", default="1280x720")
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1:])


def look_at(thing, target):
    thing.rotation_euler = (Vector(target) - thing.location).to_track_quat("-Z", "Y").to_euler()


def main():
    args = arguments()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=args.model)
    scene = bpy.context.scene
    corners = [o.matrix_world @ Vector(c) for o in scene.objects if o.type == "MESH" for c in o.bound_box]
    low = Vector(min(c[i] for c in corners) for i in range(3))
    high = Vector(max(c[i] for c in corners) for i in range(3))
    middle, reach = (low + high) / 2, (high - low).length / 2

    bpy.ops.mesh.primitive_plane_add(size=60 * reach, location=(middle.x, middle.y, low.z))
    floor = bpy.data.materials.new("floor")
    floor.use_nodes = True
    floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.75, 0.74, 0.72, 1)
    bpy.context.object.data.materials.append(floor)
    world = bpy.data.worlds.new("studio")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.82, 0.85, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5
    scene.world = world
    # light falls with the square of the distance, so its power grows with the square of the robot's size
    for x, y, z, power in ((-2, -3, 3, 300), (3, -2, 2, 120), (0, 3, 3, 200)):
        bpy.ops.object.light_add(type="AREA", location=middle + Vector((x, y, z)) * reach)
        lamp = bpy.context.object
        lamp.data.size, lamp.data.energy = 2 * reach, power * reach ** 2
        look_at(lamp, middle)

    # glTF's Y up becomes Blender's Z up, so a robot that faces +Z in the GLB faces -Y here
    around, above = math.radians(args.azimuth), math.radians(args.elevation)
    way = Vector((math.sin(around) * math.cos(above), -math.cos(around) * math.cos(above), math.sin(above)))
    width, height = (int(v) for v in args.size.split("x"))
    bpy.ops.object.camera_add()
    camera = scene.camera = bpy.context.object
    camera.data.lens = 60
    half_view = math.atan(camera.data.sensor_width / 2 / camera.data.lens * min(1, height / width))
    camera.location = middle + way * reach / math.sin(half_view) * 1.05
    look_at(camera, middle)

    scene.render.engine = "CYCLES"          # on a PC without a graphics card the processor beat EEVEE
    scene.cycles.device = "CPU"
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = True
    scene.cycles.denoising_quality = scene.cycles.denoising_prefilter = "FAST"
    scene.cycles.max_bounces, scene.cycles.diffuse_bounces, scene.cycles.glossy_bounces = 6, 2, 2
    scene.view_settings.view_transform = "AgX"      # Standard burns a warm white out
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.filepath = args.picture
    start = time.time()
    bpy.ops.render.render(write_still=True)
    print("rendered %s in %.1f s, robot %.2f m across" % (args.size, time.time() - start, 2 * reach))


main()
