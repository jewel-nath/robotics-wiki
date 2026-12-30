---
type: guide
name: Train a robot to walk or balance
summary: "How to teach legs or two wheels by reward in simulation and bring the result onto the robot: mjlab, Isaac Lab or MuJoCo Playground, which computer, the order of the steps up to the first supervised test, and small robots to begin with."
tags: [sim-to-real, mujoco, isaac-sim, nvidia-gpu, safety]
keywords: [robot-dog, mcdog, mini-pupper-4, pupper-v3, colab, rent-a-gpu, mirror-loss, sts3215, walking, locomotion, reinforcement-learning, biped, quadruped, humanoid, wheeled-biped, mjlab, isaac-lab, mujoco-playground, rsl-rl, ppo, upkie, microban, open-duck-mini, domain-randomization, first-test]
question: Which framework and computer should I use to teach a robot to walk or balance, and in which order?
options: [mjlab, isaac-lab, mujoco-playground, stable-baselines3, rsl-rl, skrl]
recommendation: "mjlab on Linux with one NVIDIA RTX card, starting from a finished robot such as Upkie or Microban in simulation; Isaac Lab when the robot must see, or when you need its many ready robots; MuJoCo Playground for arms and for following a motion. No card: balance on two wheels with Stable-Baselines3 on the processor."
evidence: researched
last_verified: 2026-12-30
---

# Train a robot to walk or balance

For somebody with a legged or balancing robot, or who wants to build one, and with some Python. A policy tries in thousands of simulated robots what earns a reward, and one of them later steers the real one. The methods are in
[Walking](../papers/walking.md), the measuring in the skill [sim-to-real](../../skills/sim-to-real/SKILL.md). We have read all of this and trained none of it.

## Short answer

- **Begin in simulation with a robot that others finished.** The two-wheeled [Upkie](../robots/upkie.md) has a ready policy that runs on an ordinary computer without a graphics card: clone `mjlab_upkie`, then `uv run python sim.py` [1].
- **Then train it yourself** with [mjlab](../robot-learning/frameworks/mjlab.md) on Linux and one NVIDIA card.
- **Isaac Lab** when the robot needs camera pictures, or when your robot is among its many ready ones.
- **Ask first whether you need learning.** Two wheels balance well with a plain controller: Upkie brings one of each kind to compare with [2]. Learning pays for legs, rough ground and pushes.

## Which framework

| Question | [mjlab](../robot-learning/frameworks/mjlab.md) | [Isaac Lab](../robot-learning/frameworks/isaac-lab.md) | [MuJoCo Playground](../robot-learning/frameworks/mujoco-playground.md) |
|---|---|---|---|
| Follow a speed, the usual first walk | G1, Go1; examples for Upkie, Microban, ANYmal C, Mini Pupper 4 and Pupper v3 | G1, H1, Go2, ANYmal, Spot, Cassie and others | only in the old JAX version |
| Follow a recorded motion | G1 | G1 | G1 |
| Robot file | MJCF | USD, made from URDF or MJCF | MJCF |
| Card | NVIDIA Turing or newer, driver 580; they recommend RTX 40 | NVIDIA Turing or newer; since 3.1 driver 595 on Linux PCs | NVIDIA with CUDA 12 or 13 |
| System to train | Linux | Ubuntu, Windows 11 | Linux |
| Size and pace | small, few parts | large; changes much with each version | in between; rewritten in November 2026 |
| Learner | [RSL-RL](../robot-learning/frameworks/rsl-rl.md) | RSL-RL, [skrl](../robot-learning/frameworks/skrl.md) and others | RSL-RL |

All three are free for products. All three can run on the same physics, [MuJoCo Warp](../software/simulation/newton.md#mujoco-warp-alone), so what they differ in is comfort, not truth.

**An old Playground tutorial fails?** `pip install playground` gives the rewritten version now, without the old `train-jax-ppo`. Repeat the tutorial with `playground==0.2.0` ([more](../robot-learning/frameworks/mujoco-playground.md#traps)), and begin a new walking robot with mjlab.

## Which computer

No maker states the memory that you need. What is known:

- **The physics is not the problem:** 16,384 simulated G1 take about 6.5 GiB on the card, by [Newton's makers](../software/simulation/newton.md#setup). The learner comes on top. If the card is full, halve `--env.scene.num-envs`.
- **Time:** a walk on flat ground took under 30 minutes for a G1 and under 15 for a Berkeley Humanoid, on two RTX 4090 and in the old Playground [3]. Rough ground took about 20 minutes for a dog on an RTX A6000 ([where](../papers/walking.md#learning-to-walk-in-minutes)).
  Each is one good run; you will need dozens to find your rewards.
- **A small card:** 8 GB hold 1,024 to 2,048 robots with twelve joints in MuJoCo's MJX, says the builder of a small dog, and there the memory is the limit and not the speed [6].
- **No card:** rent one by the hour. In Stanford's course of autumn 2026 the students train Pupper v3 in a notebook on Google Colab with an RTX Pro 6000: 3,000 rounds in about 18 minutes, for about $10 [5]. Or stay with two wheels. Upkie has a playground for the processor with [Stable-Baselines3](../robot-learning/frameworks/stable-baselines3.md) [2].
- **On the robot** a small computer does: Microban and [Open Duck Mini](../robots/open-duck-mini.md) run their policy on a Raspberry Pi Zero 2 W.

## A robot to begin with

| Robot | Cost | Why | Mind |
|---|---|---|---|
| Upkie, in simulation only | nothing | Two wheels, six joints, a ready policy, plain controllers to compare | the real one is costly: over $4,000 for its motors and boards alone |
| [Open Duck Mini](../robots/open-duck-mini.md) | about $437 in parts | Walks on cheap Feetech servos; its servo model is published | trained with the old Playground code; its training files name no licence |
| [Microban](../robots/microban.md) | about $567 in parts | The whole way on mjlab, from training to the Raspberry Pi | hardware for non-commercial use only |
| **[mcdog](../robots/mcdog.md),** a dog with twelve STS3215 | not added up by its maker | Four legs are easier than two. A measured motor, 17 policies with what each did wrong, Isaac Lab, free licences | one builder, and you print and wire it |
| [Mini Pupper 4](../robots/mini-pupper.md), a dog of 0.4 kg | $398 early bird, 2026-12-30 | Walk and get-up trained in mjlab, run on its ESP32-S3; code, model and tests on the robot under Apache-2.0. In simulation you can begin today | ships in March 2027 by its maker, and the tests are its maker's own |
| [Pupper v3](../robots/pupper-v3.md), brushless | $2,159 in parts | Stanford's course with labs, in mjlab since autumn 2026 | a step up in cost, and it can pinch |
| [Berkeley Humanoid Lite](../robots/berkeley-humanoid-lite.md) | about $4,350 in parts | Printed gears, torque control, Isaac Lab | a large step up in cost and in danger |

## The order of the steps

Do not go on before the check is true.

1. **Run somebody else's policy in simulation.** *Check:* push it with the mouse; it catches itself.
2. **Train the same task without a change.** *Check:* your policy does as well as theirs.
3. **Put in your own robot.** Weigh the parts; take mass and inertia from the CAD. *Check:* with zero actions it falls like a real thing and does not shake, and the model's mass is the scale's.
4. **Measure the motors and the delay** on the real robot, before you train for it. Look how the board asks the servos: on one dog a helper chip asked them one by one, and twelve joints took 240 ms ([latency of cheap servos](../papers/sim-to-real.md#latency-of-cheap-servos)). Asked in one message they take [3 to 5 ms](../concepts/how-fast-a-bus-is.md#what-others-measured).
   **With an STS3215 lift its limit of acceleration first,** or put it into the simulator: as delivered a trot does not get through, and the robot rocks in place ([how](../components/motors/feetech-sts3215.md#in-a-walking-robot)).
   Rhoban's BAM gives the friction of a hobby servo ([how](../papers/sim-to-real.md#servo-friction-models)). *Check:* the simulated joint follows a step like the real one.
5. **Train on flat ground,** with a speed to follow, and only with senses that the robot has: joint angles, IMU, last action. *Check:* two or three seeds reach a similar walk.
   A leg that drags or stays in the air? Mirror left and right in the training: on mcdog that cured it, where a further reward taught the dog to walk on three legs [7].
6. **Vary what you could not measure:** friction, delay, mass, small pushes. *Check:* it still walks at the edge of each range.
7. **Run the exported policy in another simulator** with the program that will run on the robot. For a Go2 from Isaac Lab, `policy-crosscheck` (Apache-2.0) does it in MuJoCo and Genesis; its makers saw a policy with
   99.8 % survival in training fall in all three tries at 0.5 m/s, in both [4]. *Check:* it works without a change.
   Put some inputs with their right answers into the file of the policy: the robot computes them first, and gets no power when it differs ([an example](https://github.com/mangdangroboticsclub/minipupper-4-mcu/blob/main/docs/RL.md)).
8. **The first test on the real robot,** below.

## The first test on the real robot

A robot that learned by reward does sudden, strong things that nobody planned. Two people, eye protection, no children or animals in the room.

1. **Find the switch.** One that takes the power from the motors, in the hand of the second person, tried out today. [Size the emergency stop](size-the-power-and-the-emergency-stop.md).
2. **Hang it up,** feet or wheels off the ground, on a rope that holds several times its weight. A robot without power falls, so the rope stays for all early tests ([why](../papers/safety.md#emergency-stop-of-a-humanoid)).
3. **Low limits** for torque and speed in the motor drivers, not only in your program.
4. **Move each joint a little by hand command:** right joint, right direction, right zero. Most first failures are a wrong order or sign.
5. **Start the policy in the air.** It should look like the same test in simulation. If it shakes, stop: look at delay and gains.
6. **Feet on the ground, rope loose but ready,** speed zero, ten seconds. Then slowly forward.
7. **Record everything,** and change one thing at a time. Feel the motors after each run; hot ones come before burnt ones.

Batteries, falling and pinched fingers are the usual harm at this size. Above about 10 kg, or with strong motors, keep out of its reach altogether while it has power.

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| mjlab | free, Apache-2.0 | Quick to install, plain MuJoCo files, small open robots already on it | no good colour pictures; Linux and NVIDIA | your own small robot, one card |
| Isaac Lab | free, BSD-3-Clause; Isaac Sim under NVIDIA's terms | Most ready robots, cameras, several learners | heavy; code breaks between versions | cameras, terrain, a known robot |
| MuJoCo Playground | free, Apache-2.0 | Fits motors and deploys for the SO-101 with one program | no task yet for following a speed | arms; repeating the 2025 results |
| Stable-Baselines3 | free, MIT | Runs on the processor, good guides | slow with legs | two wheels, a pendulum, learning how it works |
| A plain controller (PD, LQR, or [MPC](../software/manipulation/casadi.md)) | free | You understand each part; no training | needs a good model; hard on rough ground | two wheels; and always as the thing to beat |

## When the answer changes

- **It should dance or move like a person:** fit a recording to your robot with GMR (MIT, runs on a processor, 17 humanoids), then the tracking task of mjlab. [Walking](../papers/walking.md#gmr) says what to watch.
- **The motors overload:** [end the run at the limit](../papers/walking.md#cat) instead of adding penalties.
- **There is no simulation of your robot and it is sturdy:** it can [learn on the floor](../papers/walking.md#a-walk-in-the-park), or in a [world model](../concepts/world-model.md).
- **The task is with the hands:** [record demonstrations](choose-a-way-to-collect-robot-data.md) instead.

## Sources

1. [mjlab_upkie repository: README, playing the policy on the processor](https://github.com/MarcDcls/mjlab_upkie), accessed 2026-12-25
2. [Upkie repository: README, examples and learning playgrounds](https://github.com/upkie/upkie), accessed 2026-12-25
3. [Zakka et al., MuJoCo Playground (arXiv 2502.08844), locomotion](https://arxiv.org/abs/2502.08844), accessed 2026-12-25
4. [policy-crosscheck repository: README, tables of the falls](https://github.com/Helpforce-AI/policy-crosscheck), accessed 2026-12-25
5. [Stanford CS 123, autumn 2026, lab 4: train Pupper](https://cs123-stanford.readthedocs.io/en/latest/schedule/labs/fall-26/lab-4.html), accessed 2026-12-30
6. [smalldog: training, the memory of the card](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/rl/README.md), accessed 2026-12-30
7. [mcdog: history of its walking policies](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/policy-history.md), accessed 2026-12-30
