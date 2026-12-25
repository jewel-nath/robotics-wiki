---
type: tool
name: onshape-to-robot
summary: A free command that turns an Onshape assembly into a URDF, SDF or MuJoCo model, so that the simulation follows the CAD; several robots of this wiki use it.
tags: [robot-models, mujoco, gazebo, python]
keywords: [onshape, urdf, sdf, mjcf, cad-to-sim, robot-description, mates, rhoban, pybullet]
kind: tool
area: cad
support: documented
license: MIT
links: {repo: "https://github.com/Rhoban/onshape-to-robot", docs: "https://onshape-to-robot.readthedocs.io/", site: }
version: {tested: , latest: 1.11.0, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# onshape-to-robot

Reads an assembly from [Onshape](onshape.md) and writes the robot's description with links, joints, masses and meshes, for URDF, SDF or MuJoCo [1]. After a
change in the CAD you run it again, so the model does not grow old.

## When to use it

- **Your CAD is in Onshape and you simulate.** [SO-101](../../robots/so-101.md), [Open Duck Mini](../../robots/open-duck-mini.md) and
  [Microban](../../robots/microban.md) made their models with it.
- **You need one URDF once:** Onshape's own export may be enough ([files](onshape.md#files-for-a-robot)).
- **Your CAD is somewhere else:** [RobotCAD](robotcad.md) for FreeCAD, an [exporter](solidworks.md#files-for-a-robot) for SolidWorks.

## Setup

`pip install onshape-to-robot`; 1.11.0 is from 2026-12-16 [2]. Make an API key in your Onshape account and keep it in a `.env` file that git leaves out. Then a
folder with a `config.json` that names the assembly, and one command [3]:

```bash
onshape-to-robot my-robot
```

**Names decide.** It exports the top assembly: each part or sub-assembly in it is a link, and the first one is the base. A mate whose name begins with `dof_` becomes a
joint, one with `frame_` a frame [4]. All other mates are ignored [4].

## How an agent works with it

It is a command with a text file beside it, so an agent needs no more. **Not tried here.** Let the agent compare the total mass with the weighed robot, and move
each joint in the viewer. [The check in one minute](../../guides/get-from-cad-to-a-robot-model.md#check-it), and [how to check a description](../../../skills/ros2-robot-description/SKILL.md).

## Traps

- **Masses come from the CAD.** A part without a material, or a motor drawn as a solid block, makes the whole model wrong:
  [six published models](../../build-with-ai/simulation/tests.md#masses-in-published-robot-models).
- **Joints inside sub-assemblies are now exported.** Until lately they were stiff. Lock a sub-assembly in Onshape if it should stay so [4].
- **Loops are cut.** URDF is a tree, so a linkage needs the `closing_` mates of its documents [4].
- **Each run uses API calls,** and there are 2,500 a year on Onshape's free plan ([source](onshape.md#how-an-agent-works-with-it)).

## Alternatives

[RobotCAD](robotcad.md), the [exporters for SolidWorks](solidworks.md#files-for-a-robot), or a [URDF](../ros2/urdf.md) written by hand.

## Sources

1. [onshape-to-robot repository: README and LICENSE](https://github.com/Rhoban/onshape-to-robot), accessed 2026-12-25
2. [onshape-to-robot on PyPI](https://pypi.org/project/onshape-to-robot/), accessed 2026-12-25
3. [Documentation: getting started](https://onshape-to-robot.readthedocs.io/en/latest/getting_started.html), accessed 2026-12-25
4. [Documentation: how to prepare the assembly](https://onshape-to-robot.readthedocs.io/en/latest/design.html), accessed 2026-12-25
