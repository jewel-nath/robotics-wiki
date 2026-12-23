---
type: robot
name: AhaRobot
summary: Two-armed mobile robot from Tianjin University with each arm on its own belt-driven vertical rail and joints that never lift the arm's weight, about $1,000 in hardware by its authors' count; its files are GPL-3.0 with a ban on all commercial use.
tags: [mobile-manipulator, bimanual, vertical-rail, belt-drive, scara, feetech, sts3215, backlash, hub-motor, odrive, differential-drive, apriltag, teleoperation, imitation-learning, ros2, non-commercial]
category: mobile-manipulator
tier: B
openness: partial
maker: Haiqin Cui, Yifu Yuan, Yan Zheng and Jianye Hao, Tianjin University
year: 2025
license: {hardware: "GPL-3.0 with added terms that forbid commercial use", software: "GPL-3.0 with added terms that forbid commercial use", docs: }
links: {repo: "https://github.com/hilookas/astra_ws", docs: "https://aharobot.readthedocs.io/en/latest/get_parts.html", cad: "https://github.com/hilookas/Astra_Hardwares", paper: "https://arxiv.org/abs/2503.10070", site: "https://aha-robot.github.io"}
specs: {dof: 16, payload_kg: 1.5, reach_mm: 750, mass_kg: 51, size_mm: "550 x 500 x 1550", speed_mps: , runtime_h: 4}
stack: {actuators: "Feetech STS3215 servos, two on each arm joint; two steppers on the belt slides; two hub motors on an ODrive 3.6", mcu: "five ESP32 boards; an ESP32-S3 in the lift firmware", compute: "Mini-ITX PC with an RTX 4060 as tested", sensors: ["camera on a pan-tilt head", "2 wrist cameras", "photoelectric switch at the bottom of each rail"], sim_models: ["URDF (Astra_Hardwares)"], ros2: official}
cost: {type: bom, usd: 1000, as_of: 2026-05-05, source: "https://arxiv.org/abs/2503.10070"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-10-12, stars: 26, active: true}
use_cases: [teleop, data-collection, imitation-learning, research]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://arxiv.org/abs/2503.10070", title: "AhaRobot paper, version 2 (2026-05-05)", accessed: 2026-11-05}
  - {url: "https://aha-robot.github.io", title: AhaRobot project page, accessed: 2026-11-05}
  - {url: "https://aharobot.readthedocs.io/en/latest/get_parts.html", title: "AhaRobot docs: parts list and assembly guide", accessed: 2026-11-05}
  - {url: "https://github.com/hilookas/astra_ws", title: "astra_ws: ROS 2 workspace, commit 4d648e4", accessed: 2026-11-05}
  - {url: "https://github.com/hilookas/Astra_Hardwares", title: "Astra_Hardwares: CAD and URDF, commit 27528e9", accessed: 2026-11-05}
  - {url: "https://github.com/hilookas/AstraFirmwares", title: "AstraFirmwares: index of the firmware repositories", accessed: 2026-11-05}
  - {url: "https://github.com/hilookas/AstraLiftController", title: "AstraLiftController: lift firmware, commit 24f9b73", accessed: 2026-11-05}
---

# AhaRobot

A two-armed mobile robot from Tianjin University, built to collect teleoperation data cheaply [1]. Each
arm rides its own vertical belt slide and reaches out flat, so no joint has to lift the arm's weight. That
is how it gets 75 cm of reach from the [SO-101](so-101.md)'s hobby servo [1].

**Licence:** GPL-3.0 with added terms that forbid any commercial use: you may study, build and change it,
but not sell its files or a product based on them [4][5]. The project page names no licence [2].

## Specs

Performance figures are the authors' own.

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 16 by the authors' count, which fits a lift, five joints and a gripper per arm plus two in the head, without the drive wheels | [1][5] |
| Size, mass | 550 x 500 x 1,550 mm; 51 kg, which the authors list as a limit | [1] |
| Arms | 750 mm horizontal reach; 1.5 kg payload each; gripper opens to 120 mm | [1] |
| Lift travel | 1,250 mm in the paper; 1,200 mm in the model and the firmware | [1][5][7] |
| Repeatability | 0.72 mm at the gripper over 15 approaches, base fixed, on a test platform | [1] |
| Base | two hub motors at the front on an ODrive 3.6, one caster at the rear; turns on the spot | [1] |
| Runtime | 4 to 5 h; a 24 V Li-poly pack for the motors, a 1 kWh power station for the computer | [1] |
| Computer | Mini-ITX PC with an RTX 4060 as tested; a Raspberry Pi is named as a lower option | [1][3] |

## How it works

**Lift.** The two slides double as the upper frame, and each arm has its own, so the arms can stand at
different heights [1][5]. The authors chose belts because they found lead screws too slow [1]. A stepper
drives each slide without an encoder: the firmware counts steps of 0.094 mm, and at every start it drives
down at 100 mm/s until a switch at the bottom sets zero. It moves at 300 mm/s and speeds up at 100 mm/s²,
slowed down on purpose for stability [7].

**Arms.** Each arm is laid out horizontally, as on a SCARA robot, so no joint carries its weight and the
motors fight only inertia and payload [1]. Two STS3215 servos drive each joint with opposite bias voltages.
That keeps the gear teeth pressed together and removes the backlash; a small, fast shake overcomes static
friction [1].

**Base and control.** The chassis is 30 mm aluminium profile, with computer and battery at the rear as a
counterweight. Five ESP32 boards run arms, head and lifts under ROS 2 Humble, with a 66 Hz control loop
and an emergency stop switch [1]. The MoveIt setup in the workspace is marked as deprecated [4].

**Teleoperation.** A $50 kit replaces leader arms: a webcam reads two hand-held blocks, each with 26
[AprilTag](../software/apriltag.md) faces, and four foot pedals run base, lift and grippers [1]. Against a
6-faced block, the tracking error fell from 5.4° to 1.1° and from 9.9 mm to 2.1 mm. The authors report
work 30% faster than with a SpaceMouse or a leader arm, and policies that succeed about as often as those
trained with a Meta Quest Pro (73% against 70%, three tasks) [1].

## What it is used for

- Collecting demonstrations, also from operators far away, and long remote-controlled tasks [1].
- Imitation learning: six tasks with 10 trials each, from 10 of 10 for moving a box to 5 to 8 of 10 for
  the steps of sweeping with a pan [1].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Hardware without computer | 1,000 | BOM | 2026-05-05 | [1] |
| With computer | 1,800 | BOM | 2026-05-05 | [1] |
| Hardware subtotal on the project page | 826.10 | BOM | read 2026-11-05 | [2] |
| Base, frame, power, arms and head on the parts page | about 990 | BOM, from yuan | read 2026-11-05 | [3] |

The sources do not agree and do not say why. The parts page lists 26 STS3215 servos and adds $1,124 for
the computer and $33 for teleoperation [3]. Read its quantities and prices again before you order.

## Building it

**Difficulty 4:** an aluminium frame, two tall belt slides, 26 servos, five microcontroller boards and
ROS 2. The authors say assembly takes about three days [1]. The assembly and flashing guides are Notion
pages outside the repositories [3][6].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD | STEP of the whole robot and of each profile, STL for printed parts | [Astra_Hardwares](https://github.com/hilookas/Astra_Hardwares) | GPL-3.0, no commercial use |
| Robot model | URDF with one joint per axis | [Astra_Hardwares](https://github.com/hilookas/Astra_Hardwares) | the same |
| Control and web teleoperation | ROS 2 workspace, with a LeRobot copy | [astra_ws](https://github.com/hilookas/astra_ws) | the same |
| Lift firmware | PlatformIO, ESP32-S3 | [AstraLiftController](https://github.com/hilookas/AstraLiftController) | the same |
| Arm and head firmware | separate repositories | [AstraFirmwares](https://github.com/hilookas/AstraFirmwares) | see each repository |
| Parts list | web page, no file | [docs](https://aharobot.readthedocs.io/en/latest/get_parts.html) | — |

## Strengths and limits

- **Strengths:** a long reach and a lift that comes down to the floor, from cheap parts; joints without
  backlash; a cheap way to teleoperate; CAD of the whole robot [1][5].
- **The lift is weakly guarded.** The top of the travel has no switch, only a length limit in software. The
  firmware has no timeout, so it keeps the last target if commands stop [7]. A belt does not hold a load by
  itself, and nothing says what stops the carriage when the power goes.
- **Not tested:** tipping, bending of the rails under load, wear or collision force. The paper says the
  robot has no collision sensing [1].
- **The files disagree.** The URDF's masses add up to 21.9 kg, the paper says 51 kg [1][5]. The CAD folder
  holds a slide named GT45-600, the parts page a GT45-1200 [3][5].

## What to reuse

- Vertical motion in a rail, reach in flat joints: small servos then carry payload, not the arm. The price
  is a tall, heavy frame.
- Two cheap servos per joint, biased against each other, instead of one low-backlash gearbox [1].
- Printed handles, a webcam and pedals in place of a pair of leader arms [1].

## Related robots

- [AlohaMini](alohamini.md): two arms on one rack-driven lift. [Nori A3](nori-a3.md), [YOR](yor.md) and
  [others](reference-lift-column-robots.md): a bought lifting column instead of belt slides.
- [XLeRobot-Pro](xlerobot-pro.md): its authors name AhaRobot's vertical axis as their next step.

## Sources

1. [AhaRobot paper, version 2 (2026-05-05)](https://arxiv.org/abs/2503.10070), accessed 2026-11-05
2. [AhaRobot project page](https://aha-robot.github.io), accessed 2026-11-05
3. [AhaRobot docs: parts list and assembly guide](https://aharobot.readthedocs.io/en/latest/get_parts.html), accessed 2026-11-05
4. [astra_ws: ROS 2 workspace, commit 4d648e4](https://github.com/hilookas/astra_ws), accessed 2026-11-05
5. [Astra_Hardwares: CAD and URDF, commit 27528e9](https://github.com/hilookas/Astra_Hardwares), accessed 2026-11-05
6. [AstraFirmwares: index of the firmware repositories](https://github.com/hilookas/AstraFirmwares), accessed 2026-11-05
7. [AstraLiftController: lift firmware, commit 24f9b73](https://github.com/hilookas/AstraLiftController), accessed 2026-11-05
