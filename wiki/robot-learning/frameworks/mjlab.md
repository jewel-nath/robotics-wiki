---
type: tool
name: mjlab
summary: "Teaches legged robots to walk, balance and follow a recorded motion on one NVIDIA card: Isaac Lab's way of writing a task on MuJoCo Warp, without Isaac Sim. Apache-2.0; training wants Linux; several small open robots, among them Mini Pupper 4, Pupper v3, Microban and Upkie, have their tasks written for it."
tags: [mujoco, sim-to-real, whole-body-control, nvidia-gpu, python]
keywords: [mini-pupper-4, pupper-v3, cs123, bam, robot-dog, mjlab, mujoco-warp, isaac-lab, reinforcement-learning, rsl-rl, ppo, locomotion, velocity-tracking, motion-imitation, beyondmimic, humanoid, quadruped, unitree-g1, unitree-go1, i2rt-yam, onnx]
kind: framework
area: learning
support:
license: Apache-2.0
links: {repo: "https://github.com/mujocolab/mjlab", docs: "https://mujocolab.github.io/mjlab/", site: }
version: {tested: , latest: 1.6.2, as_of: 2026-12-25}
platforms: [linux]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-30
---

# mjlab

mjlab trains control policies in thousands of simulated robots at once. A task is put together from small blocks for observations, rewards and
events, as in [Isaac Lab](isaac-lab.md), but the physics is [MuJoCo Warp](../../software/simulation/newton.md#mujoco-warp-alone) and a robot
is a plain MuJoCo model [1][2]. **Licence:** Apache-2.0; a few helpers taken from Isaac Lab stay BSD-3-Clause [1]. It ships code and robot models,
no trained policy. **Release 1.6.2 is of 2026-12-22** [3], the last commit of 2026-12-21 [1].

## When to use it

- **Use it** to teach your own legged or balancing robot to follow a speed, or a humanoid to follow a recorded motion. Tasks come for the
  [Unitree G1](../../robots/unitree-g1.md), the Unitree Go1 and the YAM arm (lifting a cube) [1].
- **Shown on real robots:** its authors show a running G1 [4]. [Microban](../../robots/microban.md), a 30 cm humanoid with hobby servos, walks with
  a policy from `mjlab_microban` [5]. [Mini Pupper 4](../../robots/mini-pupper.md), a robot dog of 0.4 kg, walks and gets up with policies from it, by its maker's tests [9].
- **Taught with it:** Stanford's course CS 123 trains [Pupper v3](../../robots/pupper-v3.md) in a version of its own since autumn 2026 [10]: 3,000 rounds in about 18 minutes on a rented RTX Pro 6000, for about $10 a student [11].
- **Take something else:** [Isaac Lab](isaac-lab.md) for camera pictures, soft things or many ready tasks: rendering good colour pictures is out of
  mjlab's scope by its own word [2]. [MuJoCo Playground](mujoco-playground.md) for an SO-101 arm.
  [The guide](../../guides/train-a-robot-to-walk-or-balance.md) compares the three.

## Setup

| Need | By its makers [2] |
|---|---|
| To train | Linux and an NVIDIA card of the Turing generation or newer, driver 580 or newer. They recommend an RTX 40 or newer. Memory: not stated |
| To watch a trained policy | also macOS or Windows (WSL), on the processor, slower |
| Python | 3.10 to 3.13 for release 1.6.2 [3] |

```bash
uvx --from mjlab --refresh demo            # a look, nothing installed
uv init --package my_robot && cd my_robot
uv add mjlab
uv run train Mjlab-Velocity-Flat-Unitree-G1 --env.scene.num-envs 4096
uv run play Mjlab-Velocity-Flat-Unitree-G1 --checkpoint-file latest
```

## How an agent works with it

- **Your own robot:** start from its MJCF. Copy a finished example instead of an empty task: `anymal_c_velocity` for a dog [2], `mjlab_microban`
  for a small humanoid [5], `mjlab_upkie` for two wheels [6].
- **First a run with nothing learned:** `uv run play <task> --agent zero`, then `--agent random`. A robot that explodes here has a wrong model.
- **Motors:** choose an actuator with a torque limit that falls with speed, and set `delay_min_lag` and `delay_max_lag` [2]. What to measure is in
  the skill [sim-to-real](../../../skills/sim-to-real/SKILL.md).
- **Every setting is a flag:** `--agent.algorithm.learning-rate 3e-4`. Flags take hyphens, and a yes or no wants the word `True` or `False` [2].
- **Small servos:** Rhoban's BAM has measured friction for the STS3215, the XL330 and others, and an actuator for mjlab (`pip install better-actuator-models`, 1.2.0 of 2026-12-10, Apache-2.0) [12]. Its STS3215 has no limit of acceleration, the real one [has](../../components/motors/feetech-sts3215.md#in-a-walking-robot).
- **Learner:** [RSL-RL](rsl-rl.md), pinned to 5.5.2 [1].

## Traps

- **Logs go to Weights & Biases** unless you choose another logger (`logger: str = "wandb"`) [1], checkpoints included. Following a motion also
  needs a registry there for the recordings [2].
- **Convert recordings with mjlab's own `csv_to_npz`.** A file made for Isaac Lab numbers the bodies in another order, and training never works [2].
- **`<option>` in your robot's XML is ignored without a word.** Set time step and solver in the task's `MujocoCfg` [2].
- **Same seed, other result:** MuJoCo Warp does not promise equal runs [2]. Judge two or three seeds.
- **NaN in the training** stops with "normal expects all elements of std >= 0.0". Run once with `--enable-nan-guard True` and look at the state it saves [2].
- **The examples of the small robots pin mjlab 1.3.0** [5][6]. Use their lock file before you update.

## Alternatives

[Isaac Lab](isaac-lab.md), [MuJoCo Playground](mujoco-playground.md), [ManiSkill](maniskill.md) for arms. LocoMuJoCo (MIT, 1.2.1 of 2026-11-24) has
recorded motions for 12 humanoids and 4 four-legged robots, with a way onto a real G1 [7]. The first code of
[BeyondMimic](../../papers/walking.md#beyondmimic) is retired and sends its readers to mjlab [8].

<!-- papers:start -->
## Papers

- **[Delay randomization](../../papers/sim-to-real.md#delay-randomization),** 2026: Measure the delay from policy to motor, then train with random delays well beyond it; the usual 0 to 20 ms add little.
- **[BeyondMimic](../../papers/walking.md#beyondmimic),** 2025: Follow recorded human motion with one small set of rewards, and get motor inertia and delay right before you randomise anything.
- **[GMR](../../papers/walking.md#gmr),** 2025: Clean the recorded motion before you train: no foot under the floor, no body part inside another, no sudden jumps.
<!-- papers:end -->

## Sources

1. [mjlab repository: README, LICENSE, pyproject.toml, tasks, src/mjlab/rl/config.py, history](https://github.com/mujocolab/mjlab), accessed 2026-12-25
2. [mjlab documentation, read in its source: installation, FAQ, motivation, RSL-RL, motion imitation, actuators](https://github.com/mujocolab/mjlab/tree/main/docs/source), accessed 2026-12-25
3. [PyPI: mjlab](https://pypi.org/project/mjlab/), accessed 2026-12-25
4. [Zakka et al., mjlab: A Lightweight Framework for GPU-Accelerated Robot Learning (arXiv 2601.22074)](https://arxiv.org/abs/2601.22074), accessed 2026-12-25
5. [mjlab_microban: README and pyproject.toml](https://github.com/MarcDcls/mjlab_microban), accessed 2026-12-25
6. [mjlab_upkie: README and pyproject.toml](https://github.com/MarcDcls/mjlab_upkie), accessed 2026-12-25
7. [LocoMuJoCo: README](https://github.com/robfiras/loco-mujoco), accessed 2026-12-25
8. [whole_body_tracking: README, the notice at its top](https://github.com/HybridRobotics/whole_body_tracking), accessed 2026-12-25
9. [mini_pupper_4_rl: README and the tests on the robot, Apache-2.0](https://github.com/mangdangroboticsclub/mini_pupper_4_rl), accessed 2026-12-30
10. [pupper-mjlab, Apache-2.0](https://github.com/cs123-stanford/pupper-mjlab), accessed 2026-12-30
11. [Stanford CS 123, autumn 2026, lab 4](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-4.html), accessed 2026-12-30
12. [Rhoban: bam, its actuators and their use in mjlab](https://bam.readthedocs.io/en/latest/usage/actuators.html), with [PyPI](https://pypi.org/project/better-actuator-models/), accessed 2026-12-30
