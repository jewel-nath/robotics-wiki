---
type: guide
name: Choose a gripper for a desk arm
summary: Which gripper to put on an SO-101-class arm - its own swinging jaw, the same in soft plastic, or one of the open parallel grippers with rigid or soft fingers - decided by the object, the weight at the hand, the grip force a load really needs and the shared data; with licences and what is measured.
tags: [so-101, low-cost, lerobot]
keywords: [gripper, parallel-gripper, angular-jaw, swinging-jaw, fin-ray, tpu, fingertip, grip-force, friction, paraflex, pincopen, fastgripper, norma-core, pgripper, robonine, compliant-gripper, sts3215, hls3930m]
question: Which gripper should a small arm have?
options: [so-101, robonine-parallel-gripper, umi-gripper]
recommendation: "Keep the SO-101's own jaw, with soft pads or its soft TPU version, as long as you want the community's data; take a parallel gripper with soft fingers, such as ParaFlex, for flat, thin and round things; do not look for more force, since about 11 N on each soft jaw hold half a kilogram and more breaks the thing or the gripper."
evidence: researched
last_verified: 2026-12-27
---

# Choose a gripper for a desk arm

For arms that lift up to half a kilogram, such as the [SO-101](../robots/so-101.md). How to drive one from ROS 2: [manip-grasping](../../skills/manip-grasping/SKILL.md). Hands with fingers: [papers](../papers/hands.md).

## Short answer

- **You use LeRobot and other people's recordings:** the arm's own swinging jaw. Print its [soft version](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional/Compliant_Gripper) in TPU 95A; it fits without any change [1].
- **You script grasps, or pick flat, thin or round things:** a parallel gripper with soft fingers. [ParaFlex](https://github.com/FrederikHasecke/paraflex-gripper) uses the servo that you have [2].
- **You want force:** first do the sum below. Most small grippers are too strong, not too weak.

## How much force

```text
force of each jaw (N) = reserve · m · (g + a) / (2 · µ)
  m mass (kg), g = 9.81, a how fast the arm starts upwards (m/s²)
  µ friction: about 0.3 for bare printed plastic, 0.6 for soft pads (assumed; test yours)
```

| Load, reserve 2, a = 3 m/s² (computed) | Plain plastic, µ 0.3 | Soft pads, µ 0.6 |
|---|---|---|
| 100 g | 4 N | 2 N |
| 250 g | 11 N | 5 N |
| 500 g | 21 N | 11 N |

**Pads halve the force.** The SO-101's jaw gives about 20 N at its tip with a 12 V STS3215 at the 50 % torque limit that LeRobot sets, and 11 N with the 7.4 V one (computed from its robot file: 73 mm from the axis to the grasp). **But only for two seconds:** LeRobot also
sets the overload threshold to 25 %, and a servo that stays above it falls back to 20 %, about 8 N. That still holds 250 g with pads, not 500 g. For holding all day the servo's rated torque gives 13 N, if you raise that threshold to a third.

## Swinging or parallel

| Question | Swinging jaw | Parallel jaws |
|---|---|---|
| Where is the middle of the grasp? | it moves with the opening; one jaw pushes the thing aside | always in the same place |
| How do the faces meet the thing? | tilted: 8° at 10 mm, 24° at 30 mm, 40° at 50 mm (computed for the SO-101). A smooth round thing is squeezed out | flat |
| Parts, weight | one moving part, lightest | racks, guides, more parts; the known ones add up to 70 g |
| Data | the channel that most community recordings have | the same number 0 to 100, but another motion |
| Play | that of the servo | plus that of the slides |

## Options compared

| Gripper | Jaws, fingers | Opening | Force | Weight | Licence | State |
|---|---|---|---|---|---|---|
| [SO-101's own](../robots/so-101.md) | swinging, rigid | wide | about 20 N (computed) | 99 g with servo, by its model | Apache-2.0 | the standard |
| The same in TPU [1] | swinging, soft ribs | the same | not said | not said | Apache-2.0 | files in the arm's repository |
| [ParaFlex](https://github.com/FrederikHasecke/paraflex-gripper) [2] | parallel, soft fins | 50 mm | 5.9 to 8.8 N, on a kitchen scale | not said | Apache-2.0 | alpha, active in December 2026; under $20 without servo |
| [Norma Core pgripper](https://github.com/norma-core/norma-core/tree/main/hardware/pgripper) | parallel, rigid | 54 mm | 4 kg or more, its maker says [2] | about 91 g of plastic, without the servo | [Apache-2.0](https://github.com/norma-core/norma-core/blob/main/hardware/pgripper/LICENSE), in its own folder | base of ParaFlex |
| [Robonine](../robots/robonine-parallel-gripper.md) | parallel, rigid | 84 mm | 120 N claimed; breaks its own parts | 170 g | CERN-OHL-P-2.0 | active |
| [PincOpen](https://github.com/pollen-robotics/PincOpen) [3] | parallel by levers, tips to change | see its CAD | not said | not said | CC BY-SA 4.0 | about €25 with servo; from Pollen's Reachy 2 |
| [FastGripper](https://github.com/Transcend-Mechanics/fastgripper-lerobot) [4] | parallel, worm gear, yielding | not said | "high" | not said | Apache-2.0 (the plugin) | sold with a LeRobot plugin; **holds without power** |

**No printer, and an arm or a car of your own?** Metal and plastic claws come ready from a shop, for $10 to $40: [ready-made grippers](../components/mechanical/gripper.md). They are for an arm of your own: none has a mount for an SO-101, and none has shared recordings. The two whose drawings name a clamping force have 5 and 8 N, by the sum above enough for about 115 and 185 g with bare jaws (computed).

## Soft or rigid

- **Soft fingers forgive.** A two-armed robot with STS3215 servos and soft fin fingers in TPU picked five things of 17 to 858 g in 74 of 75 tries [5].
- **They are soft in one direction only.** Putting a peg into a hole after learning from demonstrations worked in 36 % of the tries with a rigid gripper, 43 % with soft fins and 76 % with a yielding wrist behind the gripper [6]. For assembly look at the wrist.
- **Soft plastic is not one material.** TPU 95A is the usual one; the stiffness of a rib goes with the third power of its thickness, so change the wall and not the filament. Fins wear: print spares.
- **Heavy, hard things** want rigid jaws with a thin soft pad.

## Limit the force

- **STS servos:** set the torque limit (register 48) and the overload values. LeRobot writes 50 % torque, 50 % current and 25 % as the threshold of an overload for the SO arms' gripper when it connects; the torque limit it writes (register 16) acts from the next power-on. A rack multiplies: 7 % of a 12 V STS3215's stall torque is already 15 N on
  Robonine's rack (computed, without friction). So a limit for a jaw is wrong for a rack.
- **A servo with a torque mode,** such as [Feetech's HLS3930M](../components/motors/feetech-hls.md), closes until it feels the set force. LeRobot does not know it yet.
- **By current:** closing against a soft finger lets the current rise slowly, which makes a usable measure of the grip; against a rigid one it jumps. [Nori A3](../robots/nori-a3.md) works this way.

## When the answer changes

- **The power may fail with a glass in the hand:** a worm gear holds, everything else here lets go.
- **You record with a hand-held gripper** ([UMI](../robots/umi-gripper.md)): use the same jaws on the arm.
- **The shoulder is at its limit:** each 70 g at the hand cost about 0.24 N·m at the shoulder of a stretched SO-101 (computed): a quarter of its servo's rating.

## Sources

1. [SO-ARM100: compliant gripper guide](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional/Compliant_Gripper), accessed 2026-12-27
2. [ParaFlex gripper README, with its table of grippers for the SO-101](https://github.com/FrederikHasecke/paraflex-gripper), accessed 2026-12-27
3. [PincOpen README](https://github.com/pollen-robotics/PincOpen), accessed 2026-12-27
4. [FastGripper LeRobot plugin README and notes](https://github.com/Transcend-Mechanics/fastgripper-lerobot), accessed 2026-12-27
5. [Shaw and others: Cutting the Cord, grasp trials](https://arxiv.org/abs/2603.09051), accessed 2026-12-27
6. [CLAW: A Soft Wrist with Anisotropic and Selectable Stiffness](https://arxiv.org/abs/2602.14434), accessed 2026-12-27
