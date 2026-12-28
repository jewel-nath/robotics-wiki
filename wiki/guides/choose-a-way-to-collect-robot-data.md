---
type: guide
name: Choose a way to collect robot data
summary: "What to hold in your hand when you teach a robot by showing: a leader arm, a VR headset or phone, a gripper in the hand, or arms and gloves that you wear. With the cost of each, what it cannot do, and how much to record."
tags: [leader-follower, lerobot, action-policy, so-101, low-cost]
keywords: [data-collection, demonstrations, teleoperation, imitation-learning, leader-arm, gello, vr-headset, meta-quest, phone, umi, hand-held-gripper, exoskeleton, airexo, glove, dexcap, dexumi, homie, dataset]
question: What should I use to record demonstrations for my robot?
options: [so-101, koch-v1-1, umi-gripper, airexo-2, aloha]
recommendation: "A leader arm when you have one arm: with an SO-101 it is part of the pair, about $230 in parts; for a larger arm print a GELLO, under $300. A headset for several different robots, a hand-held gripper for many places without a robot, a worn arm or glove only for whole arms or hands with fingers."
evidence: researched
last_verified: 2026-12-25
---

# Choose a way to collect robot data

You want to teach a robot by showing, and must decide what you hold in your hand while you show it. For builders of one arm up to a small lab. What research found about each way is in
[Collecting Data](../papers/data-collection.md); how to record with LeRobot is in the skill [learn-robot-learning](../../skills/learn-robot-learning/SKILL.md).

## Short answer

- **One arm on a table: a leader arm.** The [SO-101](../robots/so-101.md) comes as a pair. For a larger arm print a [GELLO](../papers/data-collection.md#gello), a small copy with the same joints.
- **Nothing bought yet, only a try:** your phone. LeRobot steers an SO-101 with it [1]. Good enough to learn, tiring for 50 recordings.
- **Several different robots: a VR headset,** as in [Open Teach](../papers/data-collection.md#open-teach). One headset serves all.
- **Many rooms, or no robot yet: a gripper in the hand,** such as [UMI](../robots/umi-gripper.md).
- **Both whole arms, or a hand with fingers: something you wear.** It is the most work, so only when the others cannot do the task.

## What decides it

- **Do you have the robot, and is it free?** A leader arm, a headset and a phone need it beside you. A gripper in the hand and an exoskeleton do not, but then some recordings are out of the robot's reach.
- **What does your robot have at its end?** Two fingers: all ways work. Five fingers: a headset or a glove.
- **How many people will record?** New users did best with a leader arm in the one test that compared: 92 % against 72 % with a VR controller ([where](../papers/data-collection.md#where-they-agree-and-where-not)).
- **Phone against headset:** 12 people in a simulation, each with two of the four devices, needed 30 s with a phone, 26 s with a VR headset, 31 s with a 3D mouse and 46 s with a keyboard for a task. They had to start again in 29 % of the tries with the phone and 42 % with the headset, and
  hit a wanted pose best with the phone [9]. **A short training lesson helped with every device:** less time and fewer restarts. No leader arm was in that test.
- **Does the task need force?** Cheap ways do not let you feel it. Two papers add it to a leader arm: [FACTR](../papers/data-collection.md#factr) and
  [force from motor current](../papers/data-collection.md#force-feedback-from-motor-current).
- **What will be trained?** [ACT](../robot-learning/policies/act.md) and most models of LeRobot want joint angles and camera pictures of the robot itself. A leader arm gives both without extra work.

## Options compared

Costs are for parts or for the device alone, without the robot, its cameras and the computer. Most are the makers' or authors' own sums.

| Option | Cost | Strengths | It cannot | Best when |
|---|---|---|---|---|
| Leader arm of a cheap pair | [SO-101](../robots/so-101.md): $230 for leader and follower, one follower alone $122 (November 2026). [Koch](../robots/koch-v1-1.md) leader: $199 (2024) | Records exactly what the robot can do; LeRobot supports it from the first command | let you feel force; steer another kind of arm | your first robot that learns |
| Leader arm for a larger arm (GELLO) | under $300 in parts, by the paper [2] | Beat VR and a 3D mouse with 12 new users | hold itself up without a spring; fit an arm with other joints | you own an xArm, Franka or UR |
| Two leader arms | [ALOHA](../robots/aloha.md): the whole bench with four arms $19,500 to 27,000 (2024) | Fine work with two hands | be cheap; its arms are no longer made. Two SO-101 pairs are the small way | two-handed tasks |
| Phone | your own | Nothing to build | turn the wrist far, or go on for hours | a first afternoon |
| VR headset | about $500 for a Meta Quest 3, by the paper (2024) [3] | One device for many robots, arms and hands | see hidden fingers; be as quick: new users took over twice an expert's time | several robots, or one far away |
| Gripper in the hand (UMI) | $371 with its camera (2024); about $547 more for the camera on each robot arm | No robot needed; quick; many rooms | find its place before white walls; teach what the robot cannot reach; work without the same fingers on the robot | the policy must work in new places |
| Phone on a grabber stick (Dobb-E) | about $25 and a phone with depth, by the paper (2023) | Cheapest without a robot | place things well with turns in all directions | one home, simple tasks |
| Worn arms (AirExo-2) | about $600 without the camera (2025) | Both whole arms, elbows too | be used in a product: files are for non-commercial use only | arms like a person's, in many places |
| Worn arms with gloves (HOMIE) | about $500 for all, by the paper (2025) [4] | Steers a humanoid's arms and hands while pedals move the legs | work without the robot | a humanoid with fingers |
| Gloves with motion capture (DexCap) | under $4,000, by the paper (2024) [5] | Fingers without a robot, about three times as fast as steering it | feel force; run longer than about 40 minutes on its battery | a robot hand with many fingers |
| Worn hand made for one robot hand (DexUMI) | not stated | Your fingers can only do what the robot's can; about 3.2 times the speed of steering, by its authors [6] | fit another robot hand: each needs its own | one robot hand, much data |

## A leader arm that is easy to hold

The hand gets tired before the robot does. What was measured:

| What | Result | Source |
|---|---|---|
| Springs and pulleys that carry the leader, against motors that do it by computation | 1.38 against 0.97 parts put into their holes a minute, six people. The motors felt jerky, which better tuning may cure, say its authors; and a fault in them can move the arm in your hand | [ALOHA 2](../robots/aloha.md) [10] |
| A light trigger or gripper on the leader | from 14.7 N down to 0.84 N to open it, by a rail with little friction and another motor | ALOHA 2 [10] |
| No spring at all on a small copy arm | about 1.9 N in the hand all the time, and the elbow drops when you let go | [GELLO](../papers/data-collection.md#gello) [2] |
| Force passed back from the current of the working arm's servos | 91 % of obstacles felt, but also something in 8 of 40 tries without one; its author suspects the arm's own weight | [paper](../papers/data-collection.md#force-feedback-from-motor-current) |

**So: a spring or friction, no motor power in the leader, and a trigger that one finger moves without thinking.** The [SO-101](../robots/so-101.md) does it with gears: three of its leader's servos have a high ratio and stay where they are left, three a low
one. A leader without power in its motors cannot move by itself.

**An arm with five joints and a phone or a headset:** your hand turns in ways that the arm [cannot follow](../concepts/forward-and-inverse-kinematics.md#what-five-joints-cannot-do), and the program has to drop part of the turn. A leader with the same joints has no such trouble.

## How much to record

1. **Practise first.** The first recordings of a beginner taught the robot next to nothing in one test ([practice](../papers/data-collection.md#where-they-agree-and-where-not)).
2. **Begin with 50 recordings of one task,** ten from each place where the thing may lie. Train, watch it fail, and record there.
3. **For new rooms, change the room and not the count:** about 32 rooms with 50 recordings each in the largest test ([Data Scaling Laws](../papers/data-collection.md#data-scaling-laws)).
4. **Look at the recordings before you train.** The skill has [a script for it](../../skills/learn-robot-learning/references/dataset-checks.md). Kalanos (Apache-2.0) also finds a frozen camera, a dead joint and a jumping clock in LeRobot and MCAP files,
   on your own computer; it is young, with a new release every week or two [7].

**Safety:** a steered arm repeats your mistakes at once. Set a step limit, begin slowly, keep other people's hands away, and know where its power switch is.

## When the answer changes

- **The policy nearly works:** stop recording whole tasks. Let it run and correct it where it fails (`--strategy.type=dagger` in LeRobot).
- **The task needs speed or balance that nobody can steer:** [train by reward](train-a-robot-to-walk-or-balance.md) in simulation.
- **You can film people but have no device:** [Phantom](../papers/data-collection.md#phantom) needs only a depth camera. It is for slow tasks with two fingers.
- **Large open recordings fit your arm:** then fine-tune a model that saw them. [DROID](../robot-learning/datasets/droid.md) is for a Franka; AgiBot World has a million recordings with two arms, but forbids business use [8].

## Sources

1. [LeRobot documentation: phone teleoperation](https://github.com/huggingface/lerobot/blob/main/docs/source/phone_teleop.mdx), accessed 2026-12-25
2. [Wu et al., GELLO (arXiv 2309.13037), abstract page of the paper and its table of costs](https://arxiv.org/abs/2309.13037), accessed 2026-12-25
3. [Iyer et al., Open Teach (arXiv 2403.07870)](https://arxiv.org/abs/2403.07870), accessed 2026-12-25
4. [HOMIE: Humanoid Loco-Manipulation with Isomorphic Exoskeleton Cockpit (arXiv 2502.13013)](https://arxiv.org/abs/2502.13013), accessed 2026-12-25
5. [DexCap (arXiv 2403.07788)](https://arxiv.org/abs/2403.07788), accessed 2026-12-25
6. [DexUMI (arXiv 2505.21864)](https://arxiv.org/abs/2505.21864), accessed 2026-12-25
7. [Kalanos repository: README, and its releases on PyPI](https://github.com/KalanosAI/kalanos), accessed 2026-12-25
8. [AgiBot World repository: README with its licence, CC BY-NC-SA 4.0](https://github.com/OpenDriveLab/AgiBot-World), accessed 2026-12-25
9. [Agarwal and others: COBALT, tables II and III (arXiv 2605.19138)](https://arxiv.org/abs/2605.19138), accessed 2026-12-27
10. [ALOHA 2 (arXiv 2405.02292), figure 4 and the test of gravity compensation](https://arxiv.org/abs/2405.02292), accessed 2026-12-27
