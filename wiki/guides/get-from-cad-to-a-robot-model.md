---
type: guide
name: Get from CAD to a robot model
summary: "How to turn a robot's CAD into a file for a simulator: first see whether the model exists already, then which exporter for Onshape, SolidWorks, FreeCAD and Fusion, URDF or MJCF or SDF or USD for which simulator, and a check that finds the usual mistakes in a minute."
tags: [robot-models, mujoco, gazebo, isaac-sim, ros2, python]
keywords: [urdf, xacro, mjcf, sdf, usd, exporter, cad-to-sim, robot-description, onshape-to-robot, robotcad, sw2robot, solidworks-urdf-exporter, assembly2mujoco, phobos, blender, menagerie, fusion2urdf, yourdfpy, xacrodoc, robot-descriptions, urdf-loaders, inertia, mass-check, collision-mesh, convert-urdf-to-mjcf]
question: How do I get from CAD to a robot model that a simulator can use, and how do I know that it is right?
options: [onshape-to-robot, robotcad, solidworks, fusion, onshape]
recommendation: "Look in the table of robot models first. For your own robot: keep one URDF as the master, made by a script from the CAD (onshape-to-robot for Onshape, sw2robot for SolidWorks, RobotCAD for FreeCAD), convert it once for MuJoCo, let Gazebo and Isaac Sim import it, and compare its mass with the scale before you trust any result."
evidence: researched
last_verified: 2026-12-25
---

# Get from CAD to a robot model

For somebody with a robot in CAD who wants to see it move in a simulator or in ROS 2. Of the exporters two were run here, Assembly2MuJoCo and Phobos, and the others read; the checks below were run too.

## Short answer

1. **Is there a model already?** [Robot models](../robots/models/README.md) lists the robots of this wiki that have one, with links and licences.
2. **No:** export from your CAD program with a tool that can be run again, because the CAD will change.
3. **Keep one master.** URDF if the robot runs ROS 2, MJCF if it only lives in MuJoCo. Make the others from it.
4. **Check it** before the first simulation: mass, inertia, directions, collision shapes. [One minute](#check-it).

## Which exporter

| Your CAD | Take | Gives | Mind |
|---|---|---|---|
| [Onshape](../software/design/onshape.md) | [onshape-to-robot](../software/design/onshape-to-robot.md); for one time only, Onshape's own export | URDF, SDF, MJCF | you name the joints in the assembly by a rule |
| [SolidWorks](../software/design/solidworks.md) | [sw2robot](https://github.com/jsk-ros-pkg/solidworks_urdf_exporter2): reads the joints from the assembly, then you correct them in the browser [1] | URDF | new in 2026. Only the reading needs Windows and SolidWorks; its editor opens any URDF. The older [solidworks_urdf_exporter](https://github.com/ros/solidworks_urdf_exporter) (MIT) has had no new installer since SolidWorks 2021 |
| [FreeCAD](../software/design/freecad.md) | [RobotCAD](../software/design/robotcad.md) | URDF or Xacro, with files for ROS 2 | some of its functions run on its makers' server |
| FreeCAD, and only MuJoCo | [Assembly2MuJoCo](https://github.com/AnesBenmerzoug/FreeCAD-Assembly2MuJoCo) 0.4.0 (LGPL-2.1 or later), an add-on for FreeCAD's own assemblies | MJCF, loops too | run here on 26.3: [mend three things](#after-assembly2mujoco) first |
| [Fusion](../software/design/fusion.md) | [fusion360-urdf-ros2](https://github.com/runtimerobotics/fusion360-urdf-ros2), by volunteers | URDF | check the masses twice: the raw export of [LeKiwi](../robots/lekiwi.md) weighs 17 kg |
| only meshes, in Blender | [Phobos](https://github.com/dfki-ric/phobos) 2.1.0 (BSD-3-Clause) | URDF, SDF | run here: its command line made SDF from a small URDF, only with `-a`, and stopped at one of its own test robots. In Blender 5.3.1 it built the robot from a URDF, but stopped at the colour of a part when it wrote it out: its makers name Blender 3.3. `pip install phobos` brings a stranger's program |
| CAD made by scripts, or none that has an exporter | write the URDF by a script of your own: [the skill](../../skills/ros2-robot-description/SKILL.md) | URDF, MJCF | masses from the CAD, never guessed |

**Whatever the tool:** give each part its real material or its weighed mass, put motors and screws into the link that they move with, and export simple shapes for contact beside the fine ones to look at.

### After Assembly2MuJoCo

We exported two of its own examples on 2026-12-25, a pan-tilt head and a crank with a slider, without a window. MuJoCo 4.2.0 loaded both and ran 1,000 steps. Before you believe what you see:

1. **The masses are wrong.** It does not read the materials, so MuJoCo takes every part for water, 1,000 kg/m³. Write a `mass` into each `geom`: a servo such as the STS3215 weighs 1.4 times as much for its size (computed), steel almost eight times.
2. **Nothing touches anything.** Every shape is only for the eye (`contype="0"`). Add simple shapes for contact.
3. **The joints are slow as in honey.** It gives each a `damping` of 10 and an `armature` of 1, far too much for a small robot. Set your motor's own in its window before you export, or in the file.

## Which format for which simulator

| Simulator | Its own format | Reads also |
|---|---|---|
| [MuJoCo](../software/simulation/mujoco.md) | MJCF | URDF, a part of it: convert once, then go on in MJCF |
| [Gazebo](../software/simulation/gazebo.md) | SDF | URDF, which it converts by itself when it loads |
| [Isaac Sim](../software/simulation/isaac-sim.md) and Isaac Lab | USD | URDF and MJCF, by its importers |
| [Newton](../software/simulation/newton.md), [Genesis](../software/simulation/genesis.md) | | MJCF, URDF, USD |
| [PyBullet](../software/simulation/pybullet.md) | | URDF best; SDF and MJCF in part |
| [Webots](../software/simulation/webots.md) | PROTO | URDF, by its converter |
| ROS 2: RViz, MoveIt, ros2_control | URDF or Xacro | |

- **A URDF is a tree.** A linkage that closes, as in many grippers and legs, cannot be written in it. MJCF and SDF can. In a URDF take a `mimic` joint, or the extra tags of your simulator:
  [which program knows which](https://github.com/gbionics/awesome-urdf/blob/main/urdf-extensions.md). A reader skips a tag that it does not know, without a word [2].
- **A URDF has no motors** with gains, no sensors and little on contact. These you add in MJCF, SDF or ROS 2.

## Tools worth knowing

| Tool | For | Licence |
|---|---|---|
| [robot_descriptions](https://github.com/robot-descriptions/robot_descriptions.py) | one line of Python fetches a known robot and opens it in MuJoCo, Pinocchio, PyBullet or yourdfpy [3] | Apache-2.0; each robot has its own |
| [xacrodoc](https://github.com/adamheins/xacrodoc) | Xacro to URDF, and Xacro or URDF to MJCF, without ROS, on Windows too [4] | MIT |
| [yourdfpy](https://github.com/clemense/yourdfpy) | read, look at, check and change a URDF from Python, or `yourdfpy robot.urdf` to see it [5] | MIT |
| [urdf-viz](https://github.com/openrr/urdf-viz) | the same as one program without Python; key `c` shows the collision shapes. Xacro needs ROS there [6] | Apache-2.0 |
| [urdf-loaders](https://github.com/gkjohnson/urdf-loaders) | show a robot in your own web page with three.js, or in Unity. Its example page takes a robot's folder [7] | Apache-2.0 |
| `check_urdf`, `gz sdf -p` | come with ROS 2 and Gazebo: [how to use them](../../skills/ros2-robot-description/SKILL.md#checks) | |

**Convert to MuJoCo** without ROS; run it in the folder of the package, or files that name each other are not found:

```bash
uvx --from "xacrodoc[mujoco]" xacrodoc robot.urdf --mjcf -c assets -o robot.xml
```

We ran it on 2026-12-25 with xacrodoc 2.0.2, on Windows, with the model of [Upkie](../robots/upkie.md). A package that the file names needs `-p its_name:=its/folder`.

## Check it

Save this as `check_model.py`. It reads a URDF or an MJCF and names what is usually wrong:

```python
import sys
import mujoco

spec = mujoco.MjSpec.from_file(sys.argv[1])
spec.compiler.discardvisual = False
spec.compiler.fusestatic = False  # or parts on fixed joints vanish from the list
model = spec.compile()
print(f"whole robot {model.body_mass.sum():.3f} kg")
for body in map(model.body, range(1, model.nbody)):
    low, middle, high = sorted(body.inertia)
    wrong = body.mass[0] > 0 and (low <= 0 or high > low + middle + 1e-9)
    touches = any(model.geom_contype[g] for g in range(body.geomadr[0], body.geomadr[0] + body.geomnum[0]))
    print(f"{body.name:28} {body.mass[0]:7.3f} kg", "IMPOSSIBLE INERTIA" if wrong else "", "" if touches else "no collision shape")
for joint in map(model.joint, range(model.njnt)):
    print(f"{joint.name:28} axis {joint.axis.round(2)} from {joint.range[0]:.2f} to {joint.range[1]:.2f}")
```

```bash
uv run --with mujoco python check_model.py robot.urdf
```

| Check | Right when | If not |
|---|---|---|
| **Mass** | the sum is that of the robot on the scale, within a few percent | a part has no material, steel in place of plastic, or a link stands in it twice: [six published models that are wrong](../build-with-ai/simulation/tests.md#masses-in-published-robot-models) |
| **Inertia** | no line says IMPOSSIBLE. Empty frames may | the unit: 1 g·mm² is 1e-9 kg·m². [How to compute it](../../skills/ros2-robot-description/references/inertials.md) |
| **Collision shapes** | each part that touches something has one, simple and few | add boxes, cylinders and spheres; a mesh with a hollow closes up in MuJoCo |
| **Joint directions** | move each joint a little in a viewer: plus is where you want it. Both wheels have the same axis, and plus drives forwards | turn the axis in the CAD or the exporter, not later in the code |
| **Limits** | from and to are those of the real joint, in radians | 0 to 0 means no limit, or a forgotten one |
| **Frames** | x forwards, y left, z up; a camera has a second frame that looks along z | [frames and rotations](../concepts/frames-units-and-rotations.md) |
| **It stands still** | put it just above the floor and wait ten seconds: it neither shakes nor sinks | [the robot explodes in simulation](find-a-fault.md#the-robot-explodes-shakes-or-flies-away-in-simulation) |

**A trap that we met on 2026-12-25:** Upkie's URDF weighs 5.339 kg. MuJoCo 4.2.0 without the line `fusestatic` said 2.545 kg, and so did the MJCF that xacrodoc made. A URDF has no word for "this robot is loose", so MuJoCo screws its first link to the world, and
the torso with the battery is gone from the sum. For a robot that drives, walks or flies, give the first body a `<freejoint/>` in the MJCF, and look at the mass again.

After that the first real tests: [tilt it, push it, brake it](../../skills/sim-mujoco/SKILL.md).

## When the answer changes

- **You only want to train a policy:** begin with the MJCF. [mjlab](../robot-learning/frameworks/mjlab.md) takes it as it is, and Isaac Lab makes USD from it.
- **The robot is to be sold or shared:** write the licence of the model beside it. 10 of the 290 links in our table lead to a folder without one, and nobody may build on those.
- **A new version of the CAD every week:** put the export and the check into one script, and refuse to simulate when the CAD is newer than the model.

## What stays out

[Bubblify](https://github.com/bheijden/bubblify), which covers a robot with spheres for fast planning, and [URDFly](https://github.com/Democratizing-Dexterous/URDFly), an editor for arms, have no licence file. [iDynTree](https://github.com/robotology/idyntree) reads,
cuts and writes URDF too, but it is a library on dynamics for humanoids; yourdfpy does what a builder needs. urdfdom, SDFormat and xacro are parts of ROS and Gazebo: [URDF](../software/ros2/urdf.md).

## Sources

1. [sw2robot, README](https://github.com/jsk-ros-pkg/solidworks_urdf_exporter2), accessed 2026-12-25
2. [Awesome URDF: extensions of URDF](https://github.com/gbionics/awesome-urdf/blob/main/urdf-extensions.md), accessed 2026-12-25
3. [robot_descriptions, README](https://github.com/robot-descriptions/robot_descriptions.py), accessed 2026-12-25; 3.4.0 was run here
4. [xacrodoc, README](https://github.com/adamheins/xacrodoc), accessed 2026-12-25; 2.0.2 was run here
5. [yourdfpy, README](https://github.com/clemense/yourdfpy), accessed 2026-12-25; 0.0.60 was run here
6. [urdf-viz, README](https://github.com/openrr/urdf-viz), accessed 2026-12-25
7. [urdf-loaders, README](https://github.com/gkjohnson/urdf-loaders), accessed 2026-12-25
