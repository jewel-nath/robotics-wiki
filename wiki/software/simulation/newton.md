---
type: tool
name: Newton
summary: "Physics on an NVIDIA card for robots that touch soft things: rigid robots, cloth, cables, sand and snow in one scene, with a solver for each. Isaac Lab installs it by default and MuJoCo Warp is one of its solvers. Apache-2.0, by Disney Research, Google DeepMind and NVIDIA under the Linux Foundation."
tags: [nvidia-gpu, mujoco, isaac-sim, robot-models, python]
keywords: [newton, newton-physics, nvidia-warp, mujoco-warp, mjwarp, kamino, steel, vbd, mpm, style3d, cloth, cable, deformable, soft-body, simulation, simulator, openusd, urdf, mjcf, linux-foundation]
kind: library
area: sim
support: documented
license: Apache-2.0
links: {repo: "https://github.com/newton-physics/newton", docs: "https://newton-physics.github.io/newton/latest/", site: }
version: {tested: , latest: 1.9.0, as_of: 2026-12-25}
platforms: [linux, windows, macos]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# Newton

A physics engine in Python that runs thousands of worlds at once on one graphics card. It is an umbrella: several solvers work on the same scene, so you
can change the solver and keep the robot [1]. **Licence:** Apache-2.0, its documentation CC-BY-4.0 [1]. **Release 1.9.0 is of 2026-12-10** [2], the last commit of
2026-12-24 [1].

## When to use it

- **You probably use it already:** [Isaac Lab](../../robot-learning/frameworks/isaac-lab.md) installs it by default since 3.0.
- **Use it alone** when the robot must handle cloth, cables or grains, or when you write a simulator of your own.
- **Take something else** for one robot on an ordinary computer ([MuJoCo](mujoco.md) itself), for ROS 2 with lidar and maps ([Gazebo](gazebo.md)), or to
  teach walking: [mjlab](../../robot-learning/frameworks/mjlab.md) brings tasks and a learner, which Newton has not.
- **Shown on real robots:** not stated by Newton itself.

| Solver | For | State, by its makers [3] |
|---|---|---|
| MuJoCo | robots with joints and contact; runs MuJoCo Warp on the card or MuJoCo on the processor | the usual choice |
| Kamino (Disney) | mechanisms with closed loops, such as four-bar legs | experimental |
| Steel (Skild AI) | robots with joints, with a guide for scenes from PhysX | experimental |
| VBD | cloth, soft bodies and rigid ones together | experimental |
| Implicit MPM | sand, snow, thick fluids | |
| Style3D | cloth | |
| Featherstone, Semi-Implicit | learning by gradients through the physics | basic examples |

Several solvers can share one scene, for example a MuJoCo robot with VBD cloth; that part is experimental too [1].

## Setup

| Need | By its makers [4] |
|---|---|
| Card | NVIDIA of the Turing generation or newer (RTX 20 and up), driver 580 or newer. On macOS only the processor |
| Memory | no fixed need. Rough figures: 16,384 worlds with a Unitree G1 about 6.5 GiB; 256 worlds with a Franka and a T-shirt about 14 GiB. That is the physics alone, without learning |
| Python | 3.11 or newer |

```bash
pip install "newton[examples]"
python -m newton.examples robot_g1
python -m newton.examples cloth_franka
```

## MuJoCo Warp alone

`pip install mujoco-warp` gives only the MuJoCo solver on the card: 4.2.0 of 2026-12-16, Apache-2.0, kept by Google DeepMind and NVIDIA [5][6]. It follows the version numbers of
[MuJoCo](mujoco.md) and reads the same MJCF. [mjlab](../../robot-learning/frameworks/mjlab.md) and
[MuJoCo Playground](../../robot-learning/frameworks/mujoco-playground.md) stand on it. On a processor it is for finding faults, not for work [5].

## How an agent works with it

- **Load** MJCF, URDF or USD, choose a solver, step the time. `python -m newton.examples --describe <name>` prints what an example does and when it counts as right, without
  running it [1].
- **Compare solvers on one scene** before you trust one. If a grasp holds in only one of them, it is the solver and not the robot.

## Traps

- **CUDA 12 is not supported** by the standard packages [7]. An old driver is the first thing to check.
- **Runs differ on the card:** MuJoCo Warp does not promise equal results bit by bit for every model [3].
- **"Experimental" means that names change** between versions [3]. Pin the version.
- **Tested on Ada and Blackwell cards** only, by its makers [7]; older ones should work.

## Alternatives

[MuJoCo](mujoco.md), [Isaac Sim](isaac-sim.md) with PhysX, [Genesis](genesis.md). [Choose a simulator](../../guides/choose-a-simulator.md) compares them.

## Sources

1. [Newton repository: README, LICENSE.md, pyproject.toml, history](https://github.com/newton-physics/newton), accessed 2026-12-25
2. [PyPI: newton](https://pypi.org/project/newton/), accessed 2026-12-25
3. [Newton documentation: solvers, with the table of supported features](https://newton-physics.github.io/newton/latest/solvers/index.html), accessed 2026-12-25
4. [Newton documentation: installation, with GPU memory](https://newton-physics.github.io/newton/latest/guide/installation.html), accessed 2026-12-25
5. [MuJoCo Warp repository: README and LICENSE](https://github.com/google-deepmind/mujoco_warp), accessed 2026-12-25
6. [PyPI: mujoco-warp](https://pypi.org/project/mujoco-warp/), accessed 2026-12-25
7. [Newton documentation: compatibility](https://newton-physics.github.io/newton/latest/guide/compatibility.html), accessed 2026-12-25
