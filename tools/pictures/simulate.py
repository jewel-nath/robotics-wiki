#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["mujoco>=3.3", "numpy>=2", "pillow>=11", "pyyaml>=6"]
# ///
"""Let the SO-101 pick up a block in MuJoCo and keep one frame of it, for pictures/sections/simulation.webp.

  uv run tools/pictures/simulate.py vendor/pictures/simulation.webp

The arm is the one that models.yaml names. Its motors are driven to six positions, and gravity, grip and contact do the rest: nothing is
posed. The picture shows what MuJoCo knows at that moment: arrows for the contact forces, and the way that the gripper has come.
"""

import argparse
from pathlib import Path

import mujoco
import numpy as np
import yaml
from PIL import Image

from fetch_model import fetch

HERE = Path(__file__).resolve().parent
MODELS = HERE.parent.parent / "vendor" / "models"
SIZE, FINER = (960, 600), 3
PRINTED, DARK, BLUE = (0.96, 0.4, 0.09, 1), (0.13, 0.13, 0.14, 1), (0.02, 0.38, 0.85, 1)
OPEN, CLOSED = 1.3, 0  # radians; closed further than the block is wide, so that the motor presses
HALF = (0.015, 0.015, 0.026)  # metres: half the sides of the block
BLOCK = (0.225, 0.004, HALF[2])  # nearer to the jaw that does not move


def build(file: Path) -> mujoco.MjModel:
    spec = mujoco.MjSpec.from_file(str(file))
    # the colours of the robot's own picture
    for material in spec.materials:
        material.rgba = DARK if "sts3215" in material.name else PRINTED
    spec.add_texture(name="mat", type=mujoco.mjtTexture.mjTEXTURE_2D, builtin=mujoco.mjtBuiltin.mjBUILTIN_CHECKER, rgb1=(0.86, 0.89, 0.92), rgb2=(0.68, 0.75, 0.82), width=512, height=512)
    mat = spec.add_material(name="mat", texuniform=True, texrepeat=(20, 20))
    mat.textures[mujoco.mjtTextureRole.mjTEXROLE_RGB] = "mat"
    spec.worldbody.add_geom(type=mujoco.mjtGeom.mjGEOM_PLANE, size=(0.2, 0.14, 0.01), pos=(0.12, 0, 0), material="mat")
    block = spec.worldbody.add_body(name="block", pos=BLOCK)
    block.add_freejoint()
    block.add_geom(name="block", type=mujoco.mjtGeom.mjGEOM_BOX, size=HALF, mass=0.05, friction=(1, 0.03, 0.003), condim=4, rgba=(0.16, 0.65, 0.42, 1))
    spec.worldbody.add_light(pos=(0.5, -0.7, 1.3), dir=(-0.3, 0.55, -1), diffuse=(0.62, 0.61, 0.6), specular=(0.2, 0.2, 0.2), castshadow=True, type=mujoco.mjtLightType.mjLIGHT_DIRECTIONAL)
    spec.visual.headlight.ambient, spec.visual.headlight.diffuse, spec.visual.headlight.specular = (0.5,) * 3, (0.34,) * 3, (0.05,) * 3
    spec.visual.quality.shadowsize, spec.visual.quality.offsamples = 8192, 8
    spec.visual.global_.offwidth, spec.visual.global_.offheight = (side * FINER for side in SIZE)
    spec.visual.global_.fovy = 24
    spec.visual.map.force, spec.visual.scale.forcewidth = 0.0018, 0.022
    spec.visual.rgba.contactforce = BLUE
    return spec.compile()


def reach(model: mujoco.MjModel, target: np.ndarray) -> np.ndarray:
    """The angles of the arm that bring the middle of the gripper to a place, with the gripper pointing down."""
    data, site = mujoco.MjData(model), model.site("gripperframe").id
    data.qpos[:6] = (0, 0, 0.5, 1.1, np.pi / 2, OPEN)
    place, turn = np.zeros((3, model.nv)), np.zeros((3, model.nv))
    for _ in range(300):
        mujoco.mj_forward(model, data)
        mujoco.mj_jacSite(model, data, place, turn, site)
        lean = np.cross(data.site_xmat[site].reshape(3, 3)[:, 0], (0, 0, -1))
        off = np.concatenate([target - data.site_xpos[site], 0.1 * lean])
        ways = np.vstack([place, 0.1 * turn])[:, :4]
        data.qpos[:4] += 0.3 * ways.T @ np.linalg.solve(ways @ ways.T + 1e-6 * np.eye(6), off)
    print(f"  to {target.round(3)}: {np.linalg.norm(off[:3]) * 1000:.1f} mm off")
    return data.qpos[:4].copy()


def run(model: mujoco.MjModel) -> tuple[mujoco.MjData, list[np.ndarray]]:
    data, way = mujoco.MjData(model), []
    places = ((0.17, 0.1, 0.17), (BLOCK[0], 0, 0.1), (BLOCK[0], 0, 0.03), (0.215, 0, 0.1))
    start, above, down, up = (reach(model, np.array(place)) for place in places)
    steps = [(start, OPEN, 0.01), (start, OPEN, 0.5), (above, OPEN, 1), (down, OPEN, 1), (down, OPEN, 0.4), (down, CLOSED, 0.6), (up, CLOSED, 1.2), (up, CLOSED, 0.8)]
    data.qpos[:6] = data.ctrl[:] = (*start, np.pi / 2, OPEN)
    for arm, gripper, seconds in steps:
        before, goal = data.ctrl.copy(), np.array((*arm, np.pi / 2, gripper))
        count = round(seconds / model.opt.timestep)
        for step in range(count):
            share = (step + 1) / count
            data.ctrl[:] = before + (goal - before) * share * share * (3 - 2 * share)
            mujoco.mj_step(model, data)
            way.append(data.site("gripperframe").xpos.copy())
    return data, way


def report(model: mujoco.MjModel, data: mujoco.MjData) -> None:
    held, force = np.zeros(3), np.zeros(6)
    block = model.geom("block").id
    for number in range(data.ncon):
        contact = data.contact[number]
        if block in contact.geom:
            mujoco.mj_contactForce(model, data, number, force)
            held += contact.frame.reshape(3, 3).T @ force[:3] * (1 if contact.geom[1] == block else -1)
            other = contact.geom[0] if contact.geom[1] == block else contact.geom[1]
            print(f"  {model.body(model.geom_bodyid[other]).name}: {force[0]:.2f} N")
    speed = np.linalg.norm(data.body("block").cvel[3:])
    print(f"after {data.time:.2f} s the block hangs {(data.body('block').xpos[2] - HALF[2]) * 1000:.0f} mm above the mat, moving {speed * 1000:.2f} mm/s")
    print(f"the contacts carry {held[2]:.3f} N; the block weighs {model.body('block').mass[0] * 9.81:.3f} N")


def photograph(model: mujoco.MjModel, data: mujoco.MjData, way: list[np.ndarray]) -> Image.Image:
    camera, options = mujoco.MjvCamera(), mujoco.MjvOption()
    camera.lookat, camera.distance, camera.azimuth, camera.elevation = (0.12, 0, 0.088), 0.98, 128, -18
    options.flags[mujoco.mjtVisFlag.mjVIS_CONTACTFORCE] = True
    options.geomgroup[:] = (1, 1, 1, 0, 0, 0)
    with mujoco.Renderer(model, SIZE[1] * FINER, SIZE[0] * FINER, max_geom=4000) as renderer:
        renderer.update_scene(data, camera, options)
        scene = renderer.scene
        scene.flags[mujoco.mjtRndFlag.mjRND_SKYBOX] = scene.flags[mujoco.mjtRndFlag.mjRND_HAZE] = False
        for place in way[::16]:
            mujoco.mjv_initGeom(scene.geoms[scene.ngeom], mujoco.mjtGeom.mjGEOM_SPHERE, np.full(3, 0.002), place, np.eye(3).ravel(), np.array(BLUE, np.float32))
            scene.ngeom += 1
        picture = renderer.render()
        renderer.enable_depth_rendering()
        empty = renderer.render() > 5  # metres: nothing is there
    image = Image.fromarray(np.dstack([picture, np.where(empty, 0, 255).astype(np.uint8)]), "RGBA")
    return image.convert("RGBa").resize(SIZE, Image.LANCZOS).convert("RGBA")  # RGBa: the empty ground does not bleed into the edges


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("picture", type=Path, help="the file to write")
    file = parser.parse_args().picture
    robot = yaml.safe_load((HERE / "models.yaml").read_text(encoding="utf-8"))["so-101"]
    model = build(fetch(robot, MODELS / "so-101"))
    data, way = run(model)
    report(model, data)
    file.parent.mkdir(parents=True, exist_ok=True)
    photograph(model, data, way).save(file, quality=88, method=6)
    print(f"MuJoCo {mujoco.__version__}: {file}, {file.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
