---
type: guide
name: Choose a robot dog
summary: "Which robot dog to buy, build or copy: for a first walk with little money, a kit that works at once, learning in simulation and on the floor, model-based control and jumping, or as a research standard, with one table over the small dogs by joints, feedback, brain, mass, price, licence and what proves that they walk."
tags: [low-cost, beginner-friendly, sim-to-real, 3d-printed]
keywords: [robot-dog, quadruped, four-legged, kit, open-source, buy, build, sesame, bittle, mini-pupper, mcdog, micro-dog, q8bot, pupper, opendoge, unitree-go2, solo-12, learned-walk, reinforcement-learning, comparison]
question: Which robot dog should I buy, build or copy?
options: [sesame, petoi-nybble-bittle, mini-pupper, mcdog, micro-dog, q8bot, openroboticdog, pupper-v3, odri-solo, unitree-go2]
recommendation: "Sesame for the least money, Petoi's Bittle for a kit that works the same day, mcdog to build a dog that learns to walk, Pupper v3 for brushless joints and a course with it, and a Unitree Go2 when papers must be compared. Wait with Mini Pupper 4 until people have it in their hands."
evidence: researched
last_verified: 2026-12-30
---

# Choose a robot dog

For somebody who wants a robot on four legs, from a toy for $60 to a dog for research. We read their files, papers and logs, and ran none of them. To design your own, go on to [its joints](choose-the-joints-of-a-small-walking-robot.md) and [its brain](choose-the-brain-of-a-small-walking-robot.md).

## Short answer

| You want | Take | Why |
|---|---|---|
| **a first walk for little money** | [Sesame](../robots/sesame.md), about $60 in parts | eight hobby servos, a face, all files under Apache-2.0. You solder about 50 joints: [the list to order](parts-for-a-small-walking-robot.md) |
| **a kit that walks the same day** | [Petoi Bittle X](../robots/petoi-nybble-bittle.md), from $319 | no soldering, sold for years, free firmware. Its servos do not tell their angle |
| **to build a robot in a class, many times** | [Q8bot](../robots/q8bot.md), about $300 in parts | eleven people built it in 55 minutes on average [1]. No cables, MIT. It has no motion sensor and plays its gait blindly |
| **to teach a dog to walk, in simulation and on the floor** | [mcdog](../robots/mcdog.md), parts to be added up by yourself | twelve joints that report, a measured motor model, 17 policies with what each did wrong, and licences that allow a product |
| **the same, smaller** | [Micro Dog](../robots/micro-dog.md) | twelve XL330, 960 g, weighed model and policy. Not for a product, and without a parts list so far |
| **jumping, balance by calculation, contact felt in the motor** | [Pupper v3](../robots/pupper-v3.md), $2,159 in parts | brushless joints, and Stanford's course with labs, simulator and measured delay |
| **a research standard that others have too** | [Unitree Go2](../robots/unitree-go2.md) | most papers show it. Closed, and joint control needs the dearest version. Fully open: [Solo 12](../robots/odri-solo.md), which has stood still since 2022 |

**Before you choose, ask one thing: do the joints tell their angle?** Without that the robot can walk, but you learn little from it, and most of the ways to learn a walk want it.

## Small dogs on servos

Prices are from the robots' own pages, with the day on which they were read. "Walks by a learned policy" names the proof: a **table** or log of tests on the robot, a **film**, or only the author's **word**. We saw that the films exist and did not judge the walk from them.

| Dog | Joints | They tell their angle | Brain | Mass | Price | Licence | Walks by a learned policy |
|---|---|---|---|---|---|---|---|
| [Sesame](../robots/sesame.md) | 8, PWM | no | ESP32-S2 or S3 | — | $60 parts, 2026-11-17 | Apache-2.0 | none |
| [Petoi Bittle X](../robots/petoi-nybble-bittle.md) | 9, PWM | no | ESP32 | about 0.3 kg | $319, 2026-11-18 | firmware MIT, body closed | the first Bittle, by others in 2022: film |
| [Q8bot](../robots/q8bot.md) | 8, XL330 | yes | ESP32-C3 | 0.22 kg | $300 parts, 2026-12-30 | MIT | none |
| [MiNI-Q](../robots/q8bot.md) | 8, XL330 | yes | ESP32-S3 and C3 | 0.27 kg | — | MIT, files not out yet | **table** [2] |
| [Mini Pupper 4](../robots/mini-pupper.md) | 12, own modules | yes | ESP32-S3 | 0.41 kg | $398 early bird, 2026-12-30; ships March 2027 by its maker | software Apache-2.0 | **table**, its maker's own, one run for each order [3] |
| [Micro Dog](../robots/micro-dog.md) | 12, XL330 | yes | Pi Zero 2 W | 0.96 kg | — | CC BY-NC-SA, not for products | word |
| [mcdog](../robots/mcdog.md) | 12, STS3215 | yes | Raspberry Pi 5 | 1.55 kg | — | Apache-2.0, CERN-OHL-P-2.0 | **log and film** |
| [OpenRoboticDog](../robots/openroboticdog.md) | 12, STS3215 | yes | Raspberry Pi 5 | 1.5 kg | $241 parts without computer, sensor and battery, 2026-12-30 | no licence file | film |
| [smalldog](../robots/smalldog.md) | 12, STS3215 | yes | Orange Pi 5 Pro | 2.55 kg | — | no licence file | **log**, about 0.2 m/s over 20 cm, twice [4] |
| [Py-Apple Dog](../robots/py-apple-dog.md) | 12, PWM | no | ESP32-S3 | — | — | GPL-3.0 | film, by its maker |
| [TNY-360](../robots/tny-360.md) | 12 and two ears, rebuilt PWM | yes, by a wire that you solder | ESP32-S3 | — | €289 bare kit, announced | CC BY-NC-SA, not for products | none |
| [Spot Micro](../robots/spot-micro.md) | 12, PWM | no | ESP32-S3 or a Pi | 2 kg | — | code MIT | none deployed |
| [Orion](../robots/orion-quadruped.md) | 12, PWM | no | Jetson Orin Nano, STM32 | 2.8 kg, from its model | — | no licence file | none. Maps and finds its way |
| [SunFounder PiDog](../robots/sunfounder-pidog.md) | 12, PWM | no | Raspberry Pi | — | — | library GPL-2.0 | none found |
| [Waveshare WAVEGO](../robots/waveshare-wavego.md) | 12, PWM; the Pro bus servos | the Pro only | ESP32, with a Pi | 0.47 kg | from $245, Pro from $243, 2026-12-30 | MIT, GPL-3.0 | none found |
| [XGO](../robots/xgo.md) | 12, bus servos | yes | ESP32 and a Pi | — | $739, 2026-12-30 | software Apache-2.0 | film, by its maker |
| [Hiwonder PuppyPi](../robots/hiwonder-puppypi.md) | 8 | none found | Raspberry Pi | 0.72 kg | $590, 2026-12-25 | software MIT | none found |

[HyperDog](../robots/hyperdog.md), 5 kg on strong PWM servos, is worth a look for ROS 2 and micro-ROS on a leg. [RealAnt and the Open Ant](../robots/realant.md) are crawlers for learning on the floor and not dogs.

## Dogs on brushless joints

| Dog | Motor | Mass | Price | Licence | Walks by a learned policy |
|---|---|---|---|---|---|
| **[Pupper v3](../robots/pupper-v3.md)** | Steadywin GIM4305 | 3 kg | $2,159 parts, 2026-11-18 | code GPL-3.0 and MIT, none for the CAD | **yes,** by students each year |
| [OpenDoge](../robots/opendoge.md) | RobStride EduLite 05 | 4.6 kg | — | code Apache-2.0, none for the CAD | tried, not steady in November 2026 |
| [ElectroPup](../robots/electropup.md) | LKMTECH MG4010E | 4.3 kg | $2,026 parts, 2026-12-30 | none | no. It walks by formulas, on film |
| [Stanford Doggo](../robots/stanford-doggo.md) | T-Motor, belts | 4.8 kg | $2,971 parts, 2026-11-18 | MIT | no. It jumps. The project ended |
| [Solo 8 and 12](../robots/odri-solo.md) | T-Motor, belts | 2.5 kg | — | BSD-3-Clause, every file | **yes,** in a paper [5] |
| [MEVIUS and MEVIUS2](../robots/mevius.md) | CubeMars, RobStride 03 | 15.5 and 22.9 kg | $12,905 for the second, 2026-03-24 | MIT | **yes,** outdoors |
| [Google Barkour](../robots/google-barkour.md) | its own | 14 kg | — | Apache-2.0, every file | **yes** |
| [NavBot D1](../robots/navbot-d1.md) | Damiao DM-6248P, 60 turns a minute | 14.7 kg | $4,249 parts, 2026-12-31 | hardware GPL-3.0, training not for commercial use | policy and guide published, no results found |
| [Kinatric D2](../robots/kinatric-d2.md) | RobStride 06 | 16.1 kg | — | CAD CERN-OHL-W-2.0, code GPL-3.0, boards closed | runs on the robot, acceptance not finished, by its maker |
| [Unitree Go2](../robots/unitree-go2.md) | its own | 15 kg | $1,600 to $2,800 without joint control | software only | **yes,** in many papers |

## What decides it

- **Joints that report,** as above.
- **A model with true masses and a measured motor.** mcdog, Mini Pupper 4, Micro Dog, OpenRoboticDog and Pupper v3 have one. Without it you spend the first months making it.
- **The licence.** No licence file means that you may read and not use: OpenRoboticDog, smalldog, ElectroPup and the CAD of Pupper v3 and OpenDoge. Two of the nicest small ones forbid products.
- **Who has tested it?** The tables of Mini Pupper 4 are good, and its maker's own. Nobody outside had one on 2026-12-30.
- **What breaks.** Gears in falls below 1 kg, printed brackets above. [What broke where](choose-the-joints-of-a-small-walking-robot.md#what-breaks).
- **Learned walks on small servos are slow.** The measured ones go 0.13 to 0.2 m/s. Speed on film is mostly brushless.

## When the answer changes

- **You have an arm with STS3215 already:** mcdog uses the same servos, spare parts and adapters.
- **It shall weigh 3 kg or more:** then brushless joints are the better buy. A servo strong enough for that costs as much as a small brushless motor: [the joints compared](choose-the-joints-of-a-small-walking-robot.md#the-step-to-brushless).
- **You have no graphics card:** the card can be rented: about $10 for a student in Stanford's course, [how](train-a-robot-to-walk-or-balance.md#which-computer).
- **Mini Pupper 4 is delivered and others repeat its tests:** then it is the first choice for learning without building.
- **It shall carry a lidar, a camera and an arm:** none of the small ones can. Take a Go2, or [wheels](choose-a-base-and-its-motors.md).
- **Two legs in place of four:** [Open Duck Mini](../robots/open-duck-mini.md) and [Microban](../robots/microban.md) are built from the same servos.

## Sources

1. [Q8bot paper, on building it](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
2. [Around the World paper, sections V and VI](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
3. [mini_pupper_4_rl: what was measured on the short robot](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/getup/docs/ROBOT_SKU1.md), accessed 2026-12-30
4. [smalldog: fast servos, the walk on the floor](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/ideas/FAST_SERVOS.md), accessed 2026-12-30
5. [Aractingi and others: Controlling the Solo12 Quadruped Robot with Deep Reinforcement Learning, 2023](https://arxiv.org/abs/2309.16683), accessed 2026-12-30
