---
type: tool
name: TD-MPC2
summary: "The world model to try first at home: a small network learns what a motion will do and plans with it, on one graphics card with 8 GB. One group of settings for 104 simulated tasks, over 300 ready checkpoints. Code and weights MIT; its authors show it only in simulation. With DreamerV3, the other well-known one."
tags: [mujoco, nvidia-gpu, python]
keywords: [td-mpc2, tdmpc2, td-mpc, world-model, model-based, reinforcement-learning, planning, mppi, dreamer, dreamerv3, dmcontrol, meta-world, maniskill2, myosuite, uc-san-diego]
kind: policy
area: learning
support:
license: MIT
links: {repo: "https://github.com/nicklashansen/tdmpc2", docs: , site: "https://www.tdmpc2.com"}
version: {tested: , latest: , as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# TD-MPC2

Reinforcement learning with a [world model](../../concepts/world-model.md): the network learns to foresee its own features and the reward, and a planner
tries many short motions inside it before each step. By Nicklas Hansen, Hao Su and Xiaolong Wang, UC San Diego [1]. **Licences:** code MIT [1]; the checkpoints on
Hugging Face are MIT too [2], so a product may use them. **No releases;** last commit 2026-10-20 [1].

## When to use it

- **Use it** to learn how a world model works, or when each try in your simulator is slow, so that learning must get by with fewer tries.
- **Shown on:** 104 tasks in simulation, from DM Control, Meta-World, ManiSkill2 and MyoSuite [1]. No real robot by its authors.
- **Take something else** when your simulator runs thousands of robots at once: PPO in [mjlab](../frameworks/mjlab.md) or
  [Isaac Lab](../frameworks/isaac-lab.md) is the usual way there. For a task that you can show by hand, [ACT](act.md).

## Setup

| Need | By its makers [1] |
|---|---|
| To train one task | a graphics card with 8 GB and at least 12 GB of RAM |
| To train on the data of 80 tasks | 128 GB of RAM; the largest model (317 million numbers) wants a card with 24 GB |
| To run | the ready models run on 8 GB. On a robot's computer: not stated |

```bash
git clone https://github.com/nicklashansen/tdmpc2 && cd tdmpc2/docker && docker build . -t tdmpc2:1.0.1
python train.py task=walker-walk                                         # in the folder tdmpc2, one task, 5M model
python evaluate.py task=dog-run checkpoint=/path/to/dog-1.pt save_video=true
```

## How an agent works with it

- **Your own task** goes into the folder `envs`, by the example of the others. Tasks that can end early need `episodic=true`, which is off by default [1].
- **Leave the settings alone** for one task, the size of 5 million included; that is its strong point [1].

## Traps

- **Meta-World here wants MuJoCo 2.1.0 and `gym` 0.21,** which hardly install any more, by the authors' own word [1]. Begin with DM Control.
- **LeRobot's `tdmpc` policy** is a version of its own, and LeRobot's remote inference cannot run it [3].

## DreamerV3, the other one

DreamerV3 learns in the same spirit, but trains its policy on dreamed runs in place of planning at each step. The code is MIT, runs in JAX on Linux or Mac with
Python 3.11 or newer, and got its last commit on 2026-10-03. It is a new writing of the method by its first author, not Google's own code [4]. It names no card or memory, and only
says how to make the network smaller. No robot weights come with it. Take it when the robot sees only pictures and a run is long. On fine work of the hand TD-MPC2's authors
[found it weaker](../../papers/world-models.md), in their own test. The method before it learned [on four real robots](../../papers/world-models.md#daydreamer).

## Alternatives

[V-JEPA 2](../models/v-jepa-2.md) plans to a goal picture without a reward. [World Models](../../papers/world-models.md) compares the papers.

<!-- papers:start -->
## Papers

- **[TD-MPC2](../../papers/world-models.md#td-mpc2),** 2023: Learn a small model that predicts only what the task needs, not the picture, and let it try short motions ahead at each step.
- **[DayDreamer](../../papers/world-models.md#daydreamer),** 2022: Let the robot practise in the real world, learn a model of what happens, and train the policy inside that model while the robot goes on.
<!-- papers:end -->

## Sources

1. [TD-MPC2 repository: README, LICENSE, history](https://github.com/nicklashansen/tdmpc2), accessed 2026-12-25
2. [Hugging Face: nicklashansen/tdmpc2, licence field](https://huggingface.co/nicklashansen/tdmpc2), accessed 2026-12-25
3. [LeRobot remote inference: policy support table](https://github.com/huggingface/lerobot/blob/main/src/lerobot/remote_inference/README.md), accessed 2026-12-25
4. [DreamerV3 repository: README, LICENSE, history](https://github.com/danijar/dreamerv3), accessed 2026-12-25
