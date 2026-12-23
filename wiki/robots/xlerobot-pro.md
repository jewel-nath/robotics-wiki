---
type: robot
name: XLeRobot-Pro
summary: XLeRobot rebuilt by a university team with a Jetson Orin Nano Super on board, separate power outlets and stiffer arm prints, for $1,247 in parts, and with published measurements of power, holding strength, base acceleration and on-board learning that apply to any SO-101 robot.
tags: [mobile-manipulator, bimanual, xlerobot, so-101, sts3215, omni-wheels, jetson-orin-nano, realsense, brownout, servo-limits, measured, act, smolvla, lerobot]
category: mobile-manipulator
tier: B
openness: full
maker: Artemis Shaw and seven co-authors, with the Correll Lab at CU Boulder
year: 2026
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/Minko82/xlerobot-pro", docs: "https://minko82.github.io/xlerobot-pro-website/", cad: "https://github.com/Minko82/xlerobot-pro/tree/main/hardware", paper: "https://arxiv.org/abs/2603.09051", site: "https://minko82.github.io/xlerobot-pro-website/"}
specs: {dof: 17, payload_kg: , reach_mm: 400, mass_kg: , size_mm: , speed_mps: 0.27, runtime_h: }
stack: {actuators: "17 x Feetech STS3215, 12 V (12 in the arms, 2 in the neck, 3 on omni wheels)", mcu: "none; two bus servo adapters (USB to serial bus)", compute: "Jetson Orin Nano Super 8 GB on the robot", sensors: ["Intel RealSense D435 on the neck", "servo encoders", "optional wrist cameras"], sim_models: ["URDF for viewing and inverse kinematics (masses are placeholders)"], ros2: none}
cost: {type: bom, usd: 1247.27, as_of: 2026-10-26, source: "https://github.com/Minko82/xlerobot-pro"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-10-27, stars: 15, active: true}
use_cases: [teleop, imitation-learning, data-collection, research]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/Minko82/xlerobot-pro", title: XLeRobot-Pro repository and README, accessed: 2026-12-18}
  - {url: "https://arxiv.org/abs/2603.09051", title: "Shaw et al.: Cutting the Cord, version 2 (2026-03-21)", accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro-data", title: "xlerobot-pro-data: raw logs, results tables and protocols", accessed: 2026-12-18}
  - {url: "https://minko82.github.io/xlerobot-pro-website/", title: "XLeRobot-Pro site: components and build guide", accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro/blob/main/hardware/README.md", title: XLeRobot-Pro print settings and link tests, accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro/blob/main/src/xlerobot_pro/firmware_limits.py", title: "XLeRobot-Pro servo limits, with their reasons", accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro/blob/main/benchmarks/README.md", title: XLeRobot-Pro inference benchmarks, accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro/blob/main/diagnostics/README.md", title: XLeRobot-Pro diagnostics, accessed: 2026-12-18}
---

# XLeRobot-Pro

The omni-wheel [XLeRobot](xlerobot.md) with its computer on board: two [SO-101](so-101.md) arms, a
two-servo neck and three omni wheels on an IKEA cart, plus a Jetson, a depth camera, new power wiring and
stiffer arm prints [1]. Artemis Shaw and seven co-authors, with the Correll Lab at CU Boulder, published
a paper and the raw data [2][3][4]. **The measurements are the reason to read it:** they cover SO-101 arms
and STS3215 servos, parts that many low-cost robots share.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 17: base 3, neck 2, two arms of 5 joints and a gripper | [1] |
| Base | three 4 in omni wheels on STS3215 servos, under a cart that keeps its own four casters | [1][4] |
| Top speed | 0.27 m/s forward, computed from the code's wheel limit of 3,000 ticks/s | [1][6] |
| Arms | reach over 40 cm (authors' claim); 838 g each, measured | [2][4][5] |
| Height | 1.20 m; mass not published | [2] |
| Computer, camera | Jetson Orin Nano Super 8 GB, JetPack 6; RealSense D435 | [1] |
| Power | Anker SOLIX C300 DC, 288 Wh, 2.8 kg | [1][4] |
| Runtime | projected from charge readings, never run down: about 17 h holding loads, 13 to 16 h running SmolVLA | [1] |

## How it works

The team changed three things on XLeRobot [1]:

- **Power.** Both arms share one servo bus on the car socket (12 V) of the power station, neck and wheels a
  second bus on a USB-C outlet, and the Jetson has its own. At every connection the code limits torque, to
  45% on the arms and 65% on neck and wheels, and softens acceleration [6].
- **Prints.** Every arm part gets 4 perimeters instead of 2.
- **Computer.** A Jetson on the cart does everything, from recording to training and running policies.

The software is a copy of LeRobot 0.4.1 with XLeRobot's robot classes, plus vision and inverse kinematics
code [1]. The paper's abstract claims autonomous navigation, with RTAB-Map and Nav2, but that ROS 2
workspace is not published and the README says navigation was not evaluated [1][2].

## What the team measured

These are the authors' own results, valid only under the conditions listed.

| Test | Result | Conditions | Source |
|---|---|---|---|
| XLeRobot's wiring | supply fell from 12.2 V to 306 mV in 5 of 5 trials | an arm and the head moving together | [1][2] |
| New wiring | held about 12.0 V in 5 of 5 trials; one arm peaked at 1.41 A | new outlets and servo limits together, not tested apart | [1][2][3] |
| Arm strength | failed at 11.1 N with 2 perimeters, 12.0 N with 50% infill, 18.5 N with 4 perimeters | PLA, loaded 18.6 cm from the shoulder, five tests each; the last broke in the servo or gearbox, not the print | [5] |
| Shoulder hold | 0.7 kg held for 30 min; the servo hit 65 °C in 27.8 min with 0.8 kg and in 22.1 min with 0.9 kg; 1 kg slipped | one servo, 45% torque limit, 18.6 cm, 24.4 °C room | [1][3][6] |
| Lifting under load | shoulder follows about 1% of a commanded move, elbow about 29% | 366 g in the gripper, 45% torque limit; not in the paper | [6] |
| Base acceleration | 0.151 and 0.136 m/s² for commands of 0.25 and 0.5 m/s² | servo acceleration setting 20 | [3][6] |
| Learned grasp | 49 of 50 | ACT trained on the Jetson in under an hour; one bottle, one marked spot, base still | [1][3] |
| Time per policy pass | ACT 104.5 ms, Diffusion Policy 540 ms, SmolVLA 997 ms | Jetson at full power, 10 denoising steps for the last two | [1][7] |
| Peg in a hole by teleoperation | 48.2 s with VR controllers, 68.3 s with hand tracking, 248.7 s with an Xbox pad | 25 trials, three people | [2] |
| Jetson heat | 61.1 °C without slowing; one 60,000-step training run overheated and shut down after about 2 h | inference with servos loaded, 24.4 °C room; add a fan for long training | [1][2] |

- **A hold is not a lift.** The load alone asks 1.28 N·m at 0.7 kg and 1.82 N·m at 1 kg, while the limit
  allows about 1.32 N·m (computed from [6]). Gear friction seems to carry the rest of a still load, so an
  arm can hold what it cannot raise.
- **The slow base is a setting:** 20 units of 8.7 °/s² on a 50 mm wheel make 0.152 m/s² [6]. A higher
  setting starts faster and draws larger current spikes.
- **Walls beat infill:** 4 perimeters add 67% strength for 80 g, 50% infill 9% for 238 g (from [5]).

## Where the sources disagree

- **Payload:** the paper says 1.0 kg per arm; in the later tests 1 kg slipped twice, and the README gives
  0.7 kg only as a test result [1][2][3].
- **Policy timing:** the paper's 36 ms for ACT and 714 ms for SmolVLA come from public checkpoints; the
  README timed the robot's own ACT policy and a 30-minute SmolVLA run [1][2][7].
- **Cost and buses:** the paper prints $1,202.28, but its lines add up to the README's $1,247.27; and its
  "Tri-Bus" is three supplies for two servo buses [1][2][3].

## What it is used for

- On-board learning: 49 hand-guided demonstrations, training and a grasping policy, all on the robot [1].
- VR and gamepad teleoperation; 74 of 75 grasps of five objects succeeded [1].

## Cost and BOM

**$1,247.27**, the prices the authors paid, undated [1]. The Jetson with its card ($260.23) and the D435
($333.75) are almost half; the rest costs about as much as an XLeRobot. The 17 servos and two bus boards
are $292.93, the power station $159.99. Printer, TPU for the fingers and VR headset are extra [1].

## Building it

- **Difficulty 3:** an XLeRobot with three supplies to wire. Plug both servo adapters straight into the
  Jetson; it did not find them through a USB hub that also carried the camera [1].
- Let a loaded arm down slowly. It drops the moment torque goes, which `disconnect()` causes by default;
  this code fades torque over 8 s, and stops at 65 °C, before the servo cuts out at 70 °C [6][8].
- If a servo answers but never moves, check its 12 V supply through `Present_Voltage` [8].
- There are no extra fuses: the power station switches off an overloaded outlet [1].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Print files | 3MF and STL; STEP for the arm base only | [hardware/](https://github.com/Minko82/xlerobot-pro/tree/main/hardware) | Apache-2.0 |
| Software, servo limits, diagnostics | Python | [xlerobot-pro](https://github.com/Minko82/xlerobot-pro) | Apache-2.0 |
| Raw logs and protocols | data, Python | [xlerobot-pro-data](https://github.com/Minko82/xlerobot-pro-data) | none stated |
| Paper | PDF | [arXiv](https://arxiv.org/abs/2603.09051) | CC BY-NC-ND 4.0 |
| ROS 2 navigation workspace | — | not published | — |

## Strengths and limits

- **Strengths:** measured data on SO-101 arms with raw logs [3]; servo limits explained in one file [6].
- **Limits:** the hold is one servo, the grasp one bottle position [1]; no usable accuracy figure (the one
  precision log shows 275 mm errors, and the paper does not use it) [1]; no lidar or IMU [3].

## Related robots

- [XLeRobot](xlerobot.md): the base design. [LeKiwi](lekiwi.md): the source of its wheel base.
- [AhaRobot](aharobot.md): its vertical axis is what the paper wants to add next [2].

## Sources

1. [XLeRobot-Pro repository and README](https://github.com/Minko82/xlerobot-pro), accessed 2026-12-18
2. [Shaw et al.: Cutting the Cord, version 2 (2026-03-21)](https://arxiv.org/abs/2603.09051), accessed 2026-12-18
3. [xlerobot-pro-data: raw logs, results tables and protocols](https://github.com/Minko82/xlerobot-pro-data), accessed 2026-12-18
4. [XLeRobot-Pro site: components and build guide](https://minko82.github.io/xlerobot-pro-website/), accessed 2026-12-18
5. [XLeRobot-Pro print settings and link tests](https://github.com/Minko82/xlerobot-pro/blob/main/hardware/README.md), accessed 2026-12-18
6. [XLeRobot-Pro servo limits, with their reasons](https://github.com/Minko82/xlerobot-pro/blob/main/src/xlerobot_pro/firmware_limits.py), accessed 2026-12-18
7. [XLeRobot-Pro inference benchmarks](https://github.com/Minko82/xlerobot-pro/blob/main/benchmarks/README.md), accessed 2026-12-18
8. [XLeRobot-Pro diagnostics](https://github.com/Minko82/xlerobot-pro/blob/main/diagnostics/README.md), accessed 2026-12-18
