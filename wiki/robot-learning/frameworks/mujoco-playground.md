---
type: tool
name: MuJoCo Playground
summary: "Google DeepMind's ready tasks on MuJoCo, from the simulated robot to the real one: since version 1.0 (November 2026) in PyTorch and centred on arms such as the SO-101, with teleoperation, motor fitting and deployment. The older JAX tasks for walking dogs and humanoids live on in one folder. Apache-2.0."
tags: [mujoco, sim-to-real, so-101, python, nvidia-gpu]
keywords: [mujoco-playground, playground, google-deepmind, reaf-sim, mujoco-warp, mjx, jax, brax, rsl-rl, reinforcement-learning, so101, i2rt-yam, unitree-g1, unitree-go1, berkeley-humanoid, leap-hand, system-identification, teleoperation]
kind: framework
area: learning
support:
license: Apache-2.0
links: {repo: "https://github.com/google-deepmind/mujoco_playground", docs: "https://reaf-sim.readthedocs.io/en/latest/playground/index.html", site: "https://playground.mujoco.org/"}
version: {tested: , latest: 1.1.1, as_of: 2026-12-25}
platforms: [linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# MuJoCo Playground

A collection of robot tasks by the MuJoCo team: train in simulation, watch, and run the result on the real robot with one command line.
**There are two Playgrounds in one repository, and most texts on the web mean the old one** [1][2]:

| Part | New: 1.0 and later | Old: the RSS 2025 version |
|---|---|---|
| Where | the main folder; `playground>=1.1` on PyPI | the folder `rss2025`; PyPI stops at `playground==0.2.0` |
| Built on | PyTorch, MuJoCo Warp, [RSL-RL](rsl-rl.md) | JAX, MJX, Brax or RSL-RL |
| Tasks | SO-101 and YAM arms pick things up, G1 follows a motion, sim and real teleoperation, motor fitting | **walking** for dogs and humanoids, hands, a Franka arm, the DM Control Suite |

**Licence:** Apache-2.0 [1]. **Release 1.1.1 is of 2026-12-16** [3], the last commit of 2026-12-23. It calls itself alpha and is no official Google product [1].

## When to use it

- **Use the new one** for an [SO-101](../../robots/so-101.md): it trains to pick a cube by the wrist camera and runs on the arm without
  more training. Its makers tried three setups of the arm [4].
- **Use the old one** to repeat its results. Its authors ran policies on a Berkeley Humanoid, a Unitree Go1 and [G1](../../robots/unitree-g1.md), a
  [LEAP Hand](../../robots/leap-hand.md) and a [Franka](../../robots/franka-panda.md) [5].
  [Open Duck Mini](../../robots/open-duck-mini.md) was trained on a relative of it.
- **Take something else** to teach a new walking robot: the new version has no task yet that follows a speed, only one that follows a motion [1].
  [mjlab](mjlab.md) has both, on the same physics.

## Setup

| Need | By its makers |
|---|---|
| To train | Linux with an NVIDIA card (CUDA 13, or CUDA 12 with extra flags); on a processor only with few worlds, such as 64 [1]. Card and memory: not stated for 1.x |
| How long | old version, two RTX 4090: under 15 minutes for the Berkeley Humanoid and under 30 for the G1, on flat ground [5] |
| To run on the arm | the computer at the arm; not stated further [4] |
| Python | 3.12 to 3.15 [1] |

```bash
uv venv --python 3.14 && source .venv/bin/activate
uv pip install --default-index https://pypi.org/simple "playground[rl]>=1.1"
playground train rsl_rl --env=SO101PickCube --logdir=runs/so101_pick_cube      # add --overrides='{"nworld": 64}' without a card
playground play rsl_rl --env=SO101PickCube --resume_path=runs/so101_pick_cube
```

## How an agent works with it

- **One order for each step:** `train`, `play`, `eval`, `teleop`, `sysid`, `deploy` [1].
- **Fit the motors first:** record a teleoperation that moves every joint with `playground teleop so101`, then `playground sysid so101` fits stiffness, damping,
  friction and inertia of each joint and measures the delay [6].
- **Deploy in simulation, then on the arm:** `playground deploy so101_pick_cube --mode=sim`, then `--mode=real` with the same checkpoint [4].
- **It has a task made for coding agents,** `tabletop_v0`, with its own `AGENT_PROMPT.md` [1]. Read
  [what research says about the limits](../../papers/safety.md) before you let an agent move a real arm.

## Traps

- **`pip install playground` gives the new version,** so old tutorials with `train-jax-ppo` fail. For those: `playground==0.2.0`, or the folder `rss2025` [1][2].
- **Brax is no longer maintained** and names Playground and MuJoCo Warp as its successors [7]. Do not begin with it.
- **A bad calibration beats a good policy.** The SO-101 is easily 1 to 2 cm wrong in height when calibrated by hand; if it hits the table, calibrate again [4].
- **Dark shadows** confuse the policy that sees through the camera [4].

## Alternatives

[mjlab](mjlab.md), [Isaac Lab](isaac-lab.md), [ManiSkill](maniskill.md). FastTD3 (MIT, last commit 2026-05-15) is another learner for the old tasks; its
authors claim a few hours on one card for humanoid tasks, in simulation [8].

## Sources

1. [MuJoCo Playground repository: README, LICENSE, pyproject.toml, tasks and robots, history](https://github.com/google-deepmind/mujoco_playground), accessed 2026-12-25
2. [MuJoCo Playground, RSS 2025 version: README](https://github.com/google-deepmind/mujoco_playground/tree/main/rss2025), accessed 2026-12-25
3. [PyPI: playground](https://pypi.org/project/playground/), accessed 2026-12-25
4. [SO-101 pick cube, training and deployment: README](https://github.com/google-deepmind/mujoco_playground/tree/main/mujoco_playground/tasks/manipulation/pick_cube/so101/deploy), accessed 2026-12-25
5. [Zakka et al., MuJoCo Playground (arXiv 2502.08844)](https://arxiv.org/abs/2502.08844), accessed 2026-12-25
6. [SO-101 system identification: README](https://github.com/google-deepmind/mujoco_playground/tree/main/mujoco_playground/tasks/sysid/so101), accessed 2026-12-25
7. [Brax repository: README](https://github.com/google/brax), accessed 2026-12-25
8. [FastTD3 repository: README](https://github.com/younggyoseo/FastTD3), accessed 2026-12-25
