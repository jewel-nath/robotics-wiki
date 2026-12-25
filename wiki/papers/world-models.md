---
type: paper-topic
name: World Models
summary: "When a robot should learn what happens next: six ways, from a model the size of a small network to generated video, with what each was shown on and the graphics card it needs."
tags: [action-policy, nvidia-gpu, whole-body-control, sim-to-real]
keywords: [world-model, model-based, dreamer, td-mpc2, jepa, dino, video-model, reinforcement-learning, planning, goal-image, imagination, prediction, robot-learning]
picks: [td-mpc2, daydreamer, v-jepa-2]
evidence: researched
last_verified: 2026-12-25
---

# World Models

What the word means, and which one runs on which card: [World model](../concepts/world-model.md).

A world model foresees what a motion will do, so that the robot can practise or plan inside it. It pays when real tries are costly and no
good simulator exists. When you have a good simulator, train there first: the papers themselves say so.

## Try this first

- **You have a simulator and want to compare a method:** TD-MPC2. One setting, one graphics card, open weights.
- **You have a sturdy robot and no simulator:** DayDreamer's way, with somebody beside the robot who can stop it.
- **You have an arm and can show the goal as a picture:** DINO-WM to learn how it works, V-JEPA 2 for an arm like the one it was trained on.
- **None of these is a first project.** For one task with recordings, a [policy](policies.md) gets there sooner.

<!-- index:start -->
## The papers

### TD-MPC2

**Learn a small model that predicts only what the task needs, not the picture, and let it try short motions ahead at each step.** Use it when you train a control task in simulation and want one setting to try first. **Care:** Simulation only, 104 tasks. It wants a reward for each step. One model for 80 tasks took 4 to 33 days on an RTX 3090.

Read first. *TD-MPC2: Scalable, Robust World Models for Continuous Control*, Nicklas Hansen and others, UC San Diego, 2023. [Paper](https://arxiv.org/abs/2310.16828), [code](https://github.com/nicklashansen/tdmpc2) (MIT), weights: MIT. Shown only in simulation. In this wiki: [TD-MPC2](../robot-learning/policies/td-mpc2.md). Checked on 2026-12-25.

### DayDreamer

**Let the robot practise in the real world, learn a model of what happens, and train the policy inside that model while the robot goes on.** Use it when you have a sturdy robot, no simulator of the task, and some hours. **Care:** An A1 dog walked after 1 hour, in a single run; two arms needed 8 to 10 hours. The code has no licence, and hours of trying wear a robot.

Read first. *DayDreamer: World Models for Physical Robot Learning*, Philipp Wu and others, UC Berkeley, 2022. [Paper](https://arxiv.org/abs/2206.14176), [code](https://github.com/danijar/daydreamer) (no licence, so ask before you use it). Shown on a real robot. In this wiki: [Unitree A1, Aliengo and Laikago](../robots/unitree-a1.md), [UFACTORY xArm and Lite 6](../robots/ufactory-xarm.md), [Universal Robots UR3, UR5, UR10 and e-Series](../robots/universal-robots.md), [TD-MPC2](../robot-learning/policies/td-mpc2.md). Checked on 2026-12-25.

### V-JEPA 2

**Learn from ordinary video first, then add 62 hours of robot video, and let the arm search for the motion that leads to a goal picture.** Use it when an arm of a common kind must move simple things in a new place, without training there. **Care:** Each move takes 16 s to plan on an RTX 4090. Picking and placing worked in 65 to 80 % of 20 tries, with pictures of steps on the way.

Read first. *V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning*, Mahmoud Assran and others, Meta, 2025. [Paper](https://arxiv.org/abs/2506.09985), [code](https://github.com/facebookresearch/vjepa2) (MIT, with parts under Apache-2.0). Shown on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md), [DROID](../robot-learning/datasets/droid.md), [V-JEPA 2](../robot-learning/models/v-jepa-2.md). Checked on 2026-12-25.

### Robotic World Model

**Train the model on its own predictions many steps ahead, not on the next step alone, so that it stays right long enough to train a policy in it.** Use it when you want to replace a slow or wrong simulator by a learned one. **Care:** Its data came from a simulator too. With a good simulator the usual way is as good and takes 10 minutes, not 55.

*Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics*, Chenhao Li and others, ETH Zurich, 2025. [Paper](https://arxiv.org/abs/2501.10100), [code](https://github.com/leggedrobotics/robotic_world_model) (BSD-3-Clause). Shown in simulation and on a real robot. In this wiki: [ANYmal B, C, D and X](../robots/anymal.md), [Unitree G1](../robots/unitree-g1.md), [Isaac Lab](../robot-learning/frameworks/isaac-lab.md). Checked on 2026-12-25.

### Ctrl-World

**Try a new policy inside a video model first: it shows whether the robot goes for the right thing, before a real arm moves.** Use it when you compare policies for an arm like that of the DROID data and real tries cost too much time. **Care:** It judges the grip badly and shows too few successes. Training it took 16 H100 cards for two to three days.

*Ctrl-World: A Controllable Generative World Model for Robot Manipulation*, Yanjiang Guo and others, Stanford and Tsinghua University, 2025. [Paper](https://arxiv.org/abs/2510.10125), [code](https://github.com/Robert-gyj/Ctrl-World) (MIT), weights: MIT. Shown in simulation and on a real robot. In this wiki: [DROID](../robot-learning/datasets/droid.md), [π0 family](../robot-learning/models/pi0.md). Checked on 2026-12-25.

### DINO-WM

**Do not learn to see: take the features of a ready vision model, learn only how motion changes them, and plan towards a picture of the goal.** Use it when you have recordings of random motion and no reward, and the goal can be shown as a picture. **Care:** Simulation only, on small tasks such as pushing a T or a rope. The recordings must cover what the robot will meet.

*DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning*, Gaoyue Zhou and others, New York University and Meta, 2024. [Paper](https://arxiv.org/abs/2411.04983), [code](https://github.com/gaoyuezhou/dino_wm) (MIT). Shown only in simulation. In this wiki: [V-JEPA 2](../robot-learning/models/v-jepa-2.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree not to paint the picture.** TD-MPC2, DINO-WM and V-JEPA 2 predict features, not images. With the part that learned to draw, DINO-WM fell from
  92 to 80 % on its pushing task [1]. Ctrl-World does draw, because a person or a policy has to look at the result [2].
- **A learned simulator does not beat a good one.** Robotic World Model reached 0.90 in its reward on the real robot, and so did the usual training in a
  simulator, in 10 minutes and not 55 [3]. Its data came from that simulator, which its abstract does not say. Its use is where no simulator exists.
- **Which one is best to start with?** TD-MPC2's authors write that DreamerV3, the successor of the method in DayDreamer, had trouble with fine work of the hand [4].
  They tested it themselves, in simulation. DayDreamer moved four real robots, the dog in a single run [5].
- **"Without training there" has limits.** V-JEPA 2 moved things in two new labs, but gripped a box in only 25 % of 20 tries, and needed two pictures of steps on the way to pick and
  place [6].
- **A video model may rank policies, not measure them.** Ctrl-World shows well whether a policy follows the order, and shows too few successes [2]. A test at
  Google with its own closed model found the same: the order was right, the numbers too low [7]. So use it to drop the worst, then test on the robot.

## Which computer it takes

As the authors report it; nobody here measured it.

| Paper | To train | To run |
|---|---|---|
| TD-MPC2 | one RTX 3090: 4 to 33 days for one model of 80 tasks [4] | |
| DINO-WM | | planning was timed on an RTX A6000 [1] |
| V-JEPA 2 | the video part is far beyond one computer, but its weights are open; the robot part took 62 hours of open video | 16 s for each move on an RTX 4090 [6] |
| Robotic World Model | about 55 minutes in all [3] | 1 ms for each step of the policy [3] |
| Ctrl-World | 16 H100 cards for two to three days [2] | ready weights are open |

## Sources

1. [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/html/2411.04983), section 5 and appendices A.4 and A.8, accessed 2026-12-25
2. [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/html/2510.10125), sections 5.3 and 6 and appendix A, accessed 2026-12-25
3. [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/html/2501.10100), abstract and section 5, table 1, accessed 2026-12-25
4. [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/html/2310.16828), section 4.1, table 1 and section 5, accessed 2026-12-25
5. [DayDreamer: World Models for Physical Robot Learning](https://arxiv.org/html/2206.14176), sections 3 and 5, accessed 2026-12-25
6. [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/html/2506.09985), sections 3 and 4, tables 2 and 3, accessed 2026-12-25
7. [Evaluating Gemini Robotics Policies in a Veo World Simulator](https://arxiv.org/html/2512.10675), sections 3.2, 4 and 7, accessed 2026-12-25
