---
type: paper-topic
name: Collecting Data
summary: How a robot is taught by showing - a gripper in the hand, a small copy of the arm, and how many rooms, objects and repeats are enough.
tags: [action-policy, leader-follower, low-cost]
keywords: [demonstrations, imitation-learning, teleoperation, data-collection, dataset, vr, exoskeleton, hand-held-gripper, leader-arm]
picks: [umi, gello, data-scaling-laws]
evidence: researched
last_verified: 2026-12-25
---

# Collecting Data

A policy copies what it was shown, so the way to record decides what a robot can learn. The papers here answer two questions: which
device to hold in your hand, and where to spend the hours.

## Try this first

- **You have an arm:** build a leader arm for it, as in GELLO. An [SO-101](../robots/so-101.md) comes with one.
- **You have no arm, or need many places:** the hand-held gripper of UMI.
- **In both cases:** plan rooms and objects first, and repeats last. The authors of the Data Scaling Laws reached about 90 % success in new
  rooms with 32 rooms, one object in each and 50 recordings for each [3].

<!-- index:start -->
## The papers

### UMI

**Let people record the task with a gripper in the hand and a camera on it, then put the same camera and fingers on the robot.** Use it when you need demonstrations from many places and have one robot, or none. **Care:** It finds its place by looking at the room, so white walls spoil the recording. The CAD files name no licence.

Read first. *Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots*, Cheng Chi and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2402.10329), [code](https://github.com/real-stanford/universal_manipulation_interface) (MIT), [drawings and parts](https://docs.google.com/document/d/1TPYwV9sNVPAi0ZlAupDMkXZ4CA1hsZx7YDMSmcEy6EU/edit) (no licence, so ask before you use it), [site](https://umi-gripper.github.io/). Shown on a real robot. In this wiki: [UMI gripper](../robots/umi-gripper.md). Read on 2026-12-25.

### GELLO

**Print a small copy of your arm with the same joints and cheap servos in it, and steer the real arm by moving the copy.** Use it when you own an arm and want to teach it by hand, without a second arm of the same price. **Care:** The hand feels no force from the robot. Without a spring or a rubber band the small arm sinks under its own weight.

Read first. *GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators*, Philipp Wu and others, UC Berkeley, 2023. [Paper](https://arxiv.org/abs/2309.13037), [code](https://github.com/wuphilipp/gello_software) (MIT), [drawings and parts](https://github.com/wuphilipp/gello_mechanical) (MIT), [site](https://wuphilipp.github.io/gello_site/). Shown on a real robot. In this wiki: [UFACTORY xArm and Lite 6](../robots/ufactory-xarm.md), [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md), [Universal Robots UR3, UR5, UR10 and e-Series](../robots/universal-robots.md), [Koch v1.1](../robots/koch-v1-1.md). Read on 2026-12-25.

### Data Scaling Laws

**Record in many rooms, with another object in each, and about 50 times per room; more repeats in one room soon stop helping.** Use it when you plan a data collection and must decide where the hours go. **Care:** Shown for one task per policy, with the UMI gripper. The authors expect that fine work needs more than 50.

Read first. *Data Scaling Laws in Imitation Learning for Robotic Manipulation*, Fanqi Lin and others, Tsinghua University, 2024. [Paper](https://arxiv.org/abs/2410.18647), [code](https://github.com/Fanqi-Lin/Data-Scaling-Laws) (MIT), [site](https://data-scaling-laws.github.io/). Shown on a real robot. In this wiki: [UMI gripper](../robots/umi-gripper.md), [Diffusion Policy](../robot-learning/policies/diffusion-policy.md). Read on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Easy to use beats exact.** With 12 people who had never steered a robot, GELLO's authors counted 92 % success over five tasks, against 72 %
  with a VR controller and 63 % with a 3D mouse [2]. UMI's authors measured more than three times the speed of a 3D mouse, in one task with a cup [1].
- **With or without the robot?** A leader arm records only what the robot can really do. A hand-held gripper is free of the robot, so some
  recordings are out of its reach and must be sorted out [1].
- **Feeling the force** is missing in both. GELLO's authors left it out to keep the device cheap, and name it as its limit for tasks with much
  contact [2].
- **Every number here is its authors' own,** from their robots and tasks.

## Sources

1. [Universal Manipulation Interface](https://arxiv.org/html/2402.10329), sections V, VII and VIII, accessed 2026-12-25
2. [GELLO](https://arxiv.org/html/2309.13037), table II and sections IV and V, accessed 2026-12-25
3. [Data Scaling Laws in Imitation Learning for Robotic Manipulation](https://arxiv.org/html/2410.18647), sections 1, 4 and 5, accessed 2026-12-25
