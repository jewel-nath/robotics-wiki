---
type: tool
name: RoboTwin 2.0
summary: "Fifty tasks for two arms in simulation, with more than 100,000 ready recordings and a program that makes more, under changing light, clutter and table height. The place to compare policies for a two-armed robot before you record anything. Code and recordings MIT; LeRobot can test on it."
tags: [bimanual, benchmark, lerobot, vla]
keywords: [robotwin, robotwin-2.0, dual-arm, sapien, curobo, domain-randomization, dataset, agilex, aloha, franka, ur5, xpolicylab, leaderboard, simulation]
kind: framework
area: learning
support:
license: MIT
links: {repo: "https://github.com/RoboTwin-Platform/RoboTwin", docs: "https://robotwin-platform.github.io/doc/", site: "https://robotwin-platform.github.io/"}
version: {tested: , latest: "2.0", as_of: 2026-12-25}
platforms: [linux, windows]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# RoboTwin 2.0

A test ground for robots with two arms: stack blocks, hand a block over, open a laptop, scan an object. A script makes recordings by itself, with other lamps, textures, clutter and words each time [1]. **Licence:** MIT for the code [1] and for the ready
recordings [2]. Its leaderboard compares published policies [1]. **Last commit 2026-12-01** [1].

## When to use it

- **Use it** to choose between policies for two arms, or to train a first one while your robot is not built yet.
- **Shown on:** simulation. Whether what is learned here works on your robot is not promised; mix it with recordings of your own.
- **Take something else** for one arm ([LIBERO](libero.md)), a kitchen and a moving base ([RoboCasa](robocasa.md)), or to train by reward on thousands of robots at once ([ManiSkill](../frameworks/maniskill.md)).

## Setup

| Need | By its makers [3] |
|---|---|
| Card | NVIDIA or AMD to draw the pictures, an RTX card for ray tracing. Memory: not stated |
| System | Linux; Windows only in part; no macOS by their words |
| Software | Python 3.10, CUDA 12.1, Vulkan. They say about 20 minutes |

```bash
conda create -n RoboTwin python=3.10 -y && conda activate RoboTwin
git clone --recurse-submodules https://github.com/RoboTwin-Platform/RoboTwin.git && cd RoboTwin
bash scripts/_install.sh
```

With LeRobot: `lerobot-eval --env.type=robotwin`; [LeRobot](../frameworks/lerobot.md) lists it among its simulations.

## Traps

- **Red and blue change places** when you decode the pictures yourself. Two formats stand side by side; use only its `decode_image_bit` [1].
- **Making recordings can hang on data-centre cards** (A and H series); its makers name it as open [3].
- **It uses cuRobo,** whose licence allowed only research in the version of 2025: see [Isaac Lab](../frameworks/isaac-lab.md#traps). Read the one that the script installs.

## Alternatives

[LIBERO](libero.md), [RoboCasa](robocasa.md), [SimplerEnv](simpler-env.md); on real robots, [RoboArena](roboarena.md).

## Sources

1. [RoboTwin repository: README, LICENSE, history](https://github.com/RoboTwin-Platform/RoboTwin), accessed 2026-12-25
2. [Hugging Face: TianxingChen/RoboTwin2.0, licence field](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0), accessed 2026-12-25
3. [RoboTwin documentation: install and download](https://robotwin-platform.github.io/doc/usage/robotwin-install.html), accessed 2026-12-25
