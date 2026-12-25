---
type: tool
name: RSL-RL
summary: "The small learner behind most walking policies: PPO, SAC and teacher-to-student training in readable PyTorch, by ETH Zurich and NVIDIA. Isaac Lab, mjlab and MuJoCo Playground use it, so you mostly meet it through them. BSD-3-Clause."
tags: [sim-to-real, isaac-sim, mujoco, python]
keywords: [rsl_rl, rsl-rl, rsl-rl-lib, eth-zurich, reinforcement-learning, ppo, sac, flashsac, distillation, teacher-student, rnd, symmetry, locomotion, legged-gym, onnx]
kind: library
area: learning
support:
license: BSD-3-Clause
links: {repo: "https://github.com/leggedrobotics/rsl_rl", docs: "https://leggedrobotics.github.io/rsl_rl/", site: }
version: {tested: , latest: 6.1.0, as_of: 2026-12-25}
platforms: [linux, windows, macos]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# RSL-RL

The part that learns, while the simulator only plays. RSL-RL holds few methods on purpose: PPO, SAC since 6.0, and distillation, in which a student that
sees only what the robot measures copies a teacher that sees everything [1][2]. **Licence:** BSD-3-Clause [1]. **Release 6.1.0 is of 2026-12-07** [3], the last
commit of 2026-12-14 [1].

## When to use it

- **Use it** through [Isaac Lab](isaac-lab.md), [mjlab](mjlab.md) or [MuJoCo Playground](mujoco-playground.md), which bring it along [1]. Learn its settings, because
  you tune them there.
- **Use it alone** when you wrote a simulator that runs many robots at once on a graphics card.
- **Shown on:** it has no robot of its own. What others trained with fast simulation of this kind is under
  [Walking](../../papers/walking.md).
- **Take something else** for one small environment on the processor ([Stable-Baselines3](stable-baselines3.md)), for many methods with one interface or for JAX
  ([skrl](skrl.md)), and for learning from demonstrations alone, which it does not do, by its authors' word [4].

## Setup

`pip install rsl-rl-lib` (the name is not `rsl-rl`), Python 3.9 or newer, PyTorch 2.6 or newer [1]. Computer: not stated; the simulator decides.
Several graphics cards are supported [1].

## How an agent works with it

- **The settings that a walking task uses** stand in mjlab's G1 task: three layers of 512, 256 and 128, 24 steps for each robot, 5 rounds of learning,
  `gamma` 0.99, and a learning rate that follows `desired_kl` 0.01 [5]. Start from them, not from zero.
- **Watch** mean reward, episode length and the spread of the actions (`Model/mean_policy_std` since 6.0). A spread that grows means that it learns nothing.
- **Export:** the runner writes the policy as TorchScript or ONNX, `export_policy_to_onnx` [7]. How to run it on the robot is in
  [learn-edge-deployment](../../../skills/learn-edge-deployment/SKILL.md).

## Traps

- **Each framework pins its own version:** mjlab 5.5.2, Playground 5.4.2, Isaac Lab 3.1 its own package `rsl-rl-lib-extras` 6.0.0.2 [5][6][7]. Never update it alone.
- **6.0 broke things:** `update()` gives back two dictionaries, and names in the log changed, such as `Train/` to `Training/`. Old dashboards stay empty [2].
- **6.1 continues after the saved step:** take out any +1 of your own when you go on from a checkpoint [8].

## Alternatives

[skrl](skrl.md), [Stable-Baselines3](stable-baselines3.md), rl_games.

<!-- papers:start -->
## Papers

- **[Learning to Walk in Minutes](../../papers/walking.md#learning-to-walk-in-minutes),** 2021: Train on thousands of simulated robots at once, with short runs of each, and give a robot harder ground as soon as it copes.
<!-- papers:end -->

## Sources

1. [RSL-RL repository: README, LICENSE, pyproject.toml, history](https://github.com/leggedrobotics/rsl_rl), accessed 2026-12-25
2. [RSL-RL 6.0.0, release notes](https://github.com/leggedrobotics/rsl_rl/releases/tag/v6.0.0), accessed 2026-12-25
3. [PyPI: rsl-rl-lib](https://pypi.org/project/rsl-rl-lib/), accessed 2026-12-25
4. [Schwarke et al., RSL-RL: A Learning Library for Robotics Research (arXiv 2509.10771)](https://arxiv.org/abs/2509.10771), accessed 2026-12-25
5. [mjlab: pyproject.toml and the documentation of its RSL-RL settings](https://github.com/mujocolab/mjlab/blob/main/docs/source/training/rsl_rl.rst), accessed 2026-12-25
6. [MuJoCo Playground: pyproject.toml](https://github.com/google-deepmind/mujoco_playground/blob/main/pyproject.toml), accessed 2026-12-25
7. [Isaac Lab 3.1.0, release notes: updated dependencies and policy export](https://github.com/isaac-sim/IsaacLab/releases/tag/v3.1.0), accessed 2026-12-25
8. [RSL-RL 6.1.0, release notes](https://github.com/leggedrobotics/rsl_rl/releases/tag/v6.1.0), accessed 2026-12-25
