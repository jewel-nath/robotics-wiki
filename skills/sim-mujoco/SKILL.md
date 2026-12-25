---
name: sim-mujoco
description: >-
  Simulate a wheeled or two-armed robot in MuJoCo from its CAD: build the model, check it against the CAD, find parts
  that cannot collide, run the first tests (tilt table, push, braking, motor torque, steps), make a motor limp or a floor
  slippery while it runs, sense and film it, with tested Python helpers and the traps that cost time. Use when asked to
  simulate, tip-test, drive-test or film a robot, to check tipping, braking, wheel loads or motor torque, to test a robot's
  software against its simulation, when upgrading MuJoCo, or when an MJCF, mesh, contact or viewer problem comes up.
license: Apache-2.0
metadata:
  sources: [mujoco, robotics-antigravity-plugin]
  evidence: built
  last_verified: 2026-12-24
---

# MuJoCo for a robot you are designing

A simulation is a **cross-check on your calculations, never evidence.** It rests on assumed grip and masses, so say so in
every result, and let tests on the robot decide. The helpers were run on MuJoCo 3.14.0 and 4.0.1; the lessons come from
three private robots simulated in 2026. What MuJoCo is and how to install it: [MuJoCo](../../wiki/software/simulation/mujoco.md).
A model of a known robot: [robot models](../../wiki/robots/models/README.md). From CAD or a URDF: [the guide](../../wiki/guides/get-from-cad-to-a-robot-model.md).

## When to use

- A robot exists in CAD and you want to know how it tips, brakes, climbs a step or loads its motors.
- A model behaves oddly: it slides, creeps, floats, or a mesh is missing.
- MuJoCo is to be upgraded.

## Quick start

```bash
pip install mujoco numpy Pillow
```

```bash
python scripts/check-tilt-table.py
```

It tilts a table under a small stand-in robot whose answers can be worked out by hand: 8 cases, about 25 s, and it must
end with `0 wrong`. `--video tip.mp4` records it (needs ffmpeg), `--view` shows it live.

| Script | Gives you |
|---|---|
| [mujoco_sim.py](scripts/mujoco_sim.py) | wheel brakes, wheel loads and contacts, the support polygon, a live viewer, an MP4 recorder |
| [tilt_table.py](scripts/tilt_table.py) | the tilt-table test: the steepest table the robot stands on, in any direction, and the same angle by hand |
| [example_robot.py](scripts/example_robot.py) | the stand-in robot |
| [check-colliders.py](scripts/check-colliders.py) | the drawn parts of any model that cannot collide; two robots of 60 and 213 drawn parts took 2 s each |
| [check-run-time.py](scripts/check-run-time.py) | a limp motor, a push, a slope and a slippery tyre, each against a hand calculation |

The helpers expect a root body `chassis` with a free joint `root`, and wheels named `wheel_*` and `caster_*`.

## Workflow

### 1. Build the model from the CAD

1. Export each part from the CAD build: one mesh, its mass and inertia, its box and colour, and a **fingerprint** of the
   dimensions it came from. Masses come from the build, not from the mesh's volume.
2. Write the MJCF by script: the chassis on a free joint with every part that does not move on it, and each wheel or moving
   part on its own body and joint.
3. **Collide with simple shapes** (a cylinder tyre, a sphere for a caster, boxes) and only draw the CAD meshes
   (`contype="0" conaffinity="0"`). A part without a collision shape passes through the floor, the robot and the
   scene, and nothing says so: `check-colliders.py robot.xml` lists them. The first time two robots were checked like this,
   both arms of one and most of the lift of both had none.
4. **Refuse a stale export:** if the fingerprint no longer matches the dimensions, stop. A run on an old model looks like
   evidence.

Options that worked: `timestep=0.001`, `integrator=implicitfast`, `cone=elliptic`, `impratio=10`.

### 2. Check the model before any test

Mass, centre of mass, how level it parks, and the front-to-back load split, each against the CAD or statics. Most mistakes
show here: one model weighed 28.651 kg against the CAD's 28.650, and a wheel laid flat by a unit mistake showed as a
7.5° lean.

### 3. Run the tests in this order

| Test | It answers | How |
|---|---|---|
| Tilt table | at what angle does it tip, each way? | brake the wheels, tilt slowly, halve to the steepest angle it stands on; compare with `atan(distance to the tipping edge / height of the centre of mass)` |
| Push at the top | how hard a push tips it? | a steady force and a short shove, both rising |
| Drive and brake | does it tip or slip first? | rising rates up to the motors' full torque; also the stopping distance |
| Motor torque | what does carpet, a ramp or a step ask? | read the actuator force, compare with the motor's curve |
| Step and cable | does it cross, and how fast? | tyres as cylinders or capsules against a square edge |

Print the numbers plainly, and keep each run (numbers, video, versions, commit) in a dated folder.

### 4. Test the robot's software

Motors that go limp, brakes, pushes, slopes and slippery floors while the robot runs, many runs at once, and what MuJoCo makes of a URDF:
[references/at-run-time.md](references/at-run-time.md).

### 5. Film or sense

Recording, cameras, a lidar and putting robots into scenes: [references/traps.md](references/traps.md).

## Traps

The five that cost most; the rest are in [references/traps.md](references/traps.md).

- **Angles in MJCF are degrees** unless `<compiler angle="radian"/>`.
- **Soft friction creeps.** A parked robot crept 80 to 110 mm while a table tilted. `noslip_iterations = 20` stops it, and a
  slide counts only if it goes on once the table holds still.
- **A table's grip must be above `tan(tip angle)`,** or the robot slides before it tips.
- **Hidden shapes:** geom groups 3 and up are not drawn by default.
- **`python -I` hides a MuJoCo installed for your user:** `No module named 'mujoco'`.

## Checks

1. **Compare every result with a hand calculation.** A simulation that agrees only with itself proves nothing.
2. **Keep a case that must come out differently,** such as a higher centre of mass or a slippery table.
3. **Label each assumed number** (grip, damping, gains, motor limits) where it is set and in the result.
4. **After an upgrade,** run every script on the old version and the new and compare the output.

## Related

- [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md): the dimensions the model is built from
- The hand calculations to compare with: [tipping](../../wiki/concepts/tipping-and-braking.md), [drive motor](../../wiki/concepts/size-a-drive-motor.md), [arm joint](../../wiki/concepts/size-an-arm-joint.md)
- [sim-to-real](../sim-to-real/SKILL.md): fitting the model to the real robot
- [sim-gazebo](../sim-gazebo/SKILL.md), [Choose a simulator](../../wiki/guides/choose-a-simulator.md)
- MuJoCo ships agent skills of its own from 4.0.0, in the package under `mujoco/doc/skills/`: Python, editing a model,
  rendering, batch runs
