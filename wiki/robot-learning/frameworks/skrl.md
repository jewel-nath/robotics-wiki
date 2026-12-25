---
type: tool
name: skrl
summary: "One interface to many reinforcement learning methods, in PyTorch, JAX or NVIDIA Warp, for Isaac Lab, MuJoCo Playground, ManiSkill and Gymnasium. Take it for what RSL-RL lacks: learning a style from recordings (AMP), several robots that learn together, or JAX. MIT."
tags: [isaac-sim, mujoco, python]
keywords: [skrl, reinforcement-learning, ppo, sac, td3, amp, ippo, mappo, multi-agent, jax, warp, gymnasium, pettingzoo, isaac-lab]
kind: library
area: learning
support:
license: MIT
links: {repo: "https://github.com/Toni-SM/skrl", docs: "https://skrl.readthedocs.io", site: }
version: {tested: , latest: 2.1.2, as_of: 2026-12-25}
platforms: [linux, windows, macos]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# skrl

A library of reinforcement learning methods written to be read. The same script works with environments of [Isaac Lab](isaac-lab.md),
[MuJoCo Playground](mujoco-playground.md), [ManiSkill](maniskill.md), [Gymnasium](gymnasium.md) and PettingZoo [1]. **Licence:** MIT [1].
**Release 2.1.2 is of 2026-11-14** [2], the last commit of 2026-12-23 [1].

## When to use it

- **Use it** when you need a method that [RSL-RL](rsl-rl.md) does not have. It has PPO, SAC, TD3, DDPG, TRPO and others, AMP to learn a style of motion from
  recordings, and IPPO and MAPPO for several robots at once [3].
- **Use it** to compare methods on one task without a new program for each.
- **Shown on:** the library itself names no robot.
- **Take something else** for a first walking robot: the tasks of Isaac Lab and [mjlab](mjlab.md) are tuned for RSL-RL. For one environment on the processor,
  [Stable-Baselines3](stable-baselines3.md) has the better guides.

## Setup

| Want | Install [4] |
|---|---|
| PyTorch | `pip install skrl[torch]` |
| JAX | install JAX for your card first, then `pip install skrl[jax]`; otherwise it runs on the processor |
| Warp | `pip install skrl[warp]` |
| Inside Isaac Lab | `uv run --extra skrl isaaclab train --rl_library skrl --task <task>` |

Python 3.10 or newer [4]. Computer: not stated; the simulator decides.

## How an agent works with it

- **Begin from an example** in its documentation for your simulator, then change memory, model and settings one at a time.
- **Several learners in one run:** it can share out the simulated robots among agents, so two settings train side by side [1].

## Traps

- **2.0 (April 2026) is a new main version** [2]. Examples from before may not fit; look at their date.
- **The newest changes are on the branch `develop`,** with documentation of its own [1]. Check that the page you read belongs to your version.

## Alternatives

[RSL-RL](rsl-rl.md), [Stable-Baselines3](stable-baselines3.md), rl_games.

## Sources

1. [skrl repository: README, LICENSE, history](https://github.com/Toni-SM/skrl), accessed 2026-12-25
2. [PyPI: skrl](https://pypi.org/project/skrl/), accessed 2026-12-25
3. [skrl documentation, read in its source: agents and multi-agents](https://github.com/Toni-SM/skrl/tree/main/docs/source/api), accessed 2026-12-25
4. [skrl documentation, read in its source: installation](https://github.com/Toni-SM/skrl/blob/main/docs/source/intro/installation.rst), accessed 2026-12-25
