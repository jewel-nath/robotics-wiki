---
type: robot
name: XLeRobot
summary: Low-cost two-armed household robot with two SO-101 arms and a two-servo head on an IKEA cart, on three omni wheels (0.3) or two driven wheels (0.4), powered by a portable power station and run through LeRobot, for about $660 in parts.
tags: [mobile-manipulator, bimanual, ikea-raskog, so-101, lekiwi, omni-wheels, differential-drive, mecanum, feetech, sts3215, odrive, hub-motor, lerobot, low-cost, household]
category: mobile-manipulator
tier: A
openness: full
maker: Gaotian (Vector) Wang and contributors
year: 2025
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/Vector-Wangel/XLeRobot", docs: "https://xlerobot.readthedocs.io", cad: "https://github.com/Vector-Wangel/XLeRobot/tree/main/hardware", paper: , site: }
specs: {dof: 17, payload_kg: 0.6, reach_mm: 400, mass_kg: 12, size_mm: , speed_mps: 0.27, runtime_h: 8}
stack: {actuators: "Feetech STS3215, 12 V: 17 on version 0.3 (12 in the arms, 2 in the head, 3 on omni wheels), 16 on 0.4 (2 driven wheels); two hub motors on an ODrive in the unfinished brushless 0.4", mcu: "none; two Waveshare bus servo boards (USB to serial bus)", compute: "a laptop or PC; an optional Raspberry Pi 5 only relays over WiFi", sensors: ["head camera: RGB, stereo or RealSense", "2 USB wrist cameras", "servo encoders"], sim_models: ["MJCF (repo, simulation/mujoco, omni base)", "URDF for ManiSkill (repo, simulation/Maniskill)", "URDF of version 0.4 (repo, simulation/xlerobot)", "Isaac Sim archive (repo, simulation/Isaac_sim)"], ros2: community}
cost: {type: bom, usd: 660, as_of: 2026-12-18, source: "https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/material.html"}
build: {difficulty: 2, hours: 4, print_hours: }
maturity: {last_commit: 2026-12-08, stars: 5979, active: true}
use_cases: [teleop, imitation-learning, data-collection, education, research, hobby]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/Vector-Wangel/XLeRobot", title: XLeRobot repository and README, accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/blob/b017b5e6354b/docs/en/source/index.md", title: "XLeRobot docs, home page of October 2026", accessed: 2026-10-22}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/blob/main/docs/en/source/hardware/hardware_intro/index.md", title: "XLeRobot docs, hardware intro (0.3)", accessed: 2026-12-18}
  - {url: "https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/material.html", title: "XLeRobot docs, bill of materials (0.3)", accessed: 2026-12-18}
  - {url: "https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/assemble.html", title: "XLeRobot docs, assembly (0.3)", accessed: 2026-12-18}
  - {url: "https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/assemble_2wheel.html", title: "XLeRobot docs, dual-wheel assembly (0.4)", accessed: 2026-12-18}
  - {url: "https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/3d.html", title: "XLeRobot docs, 3D printing", accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/tree/main/software", title: "XLeRobot software: robot classes, LeRobot plugins, examples", accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/tree/main/software/examples/odrive", title: "XLeRobot ODrive guide and controller scripts", accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/tree/main/simulation", title: XLeRobot simulation models, accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/issues", title: XLeRobot issues and pull requests, accessed: 2026-12-18}
  - {url: "https://arxiv.org/abs/2603.09051", title: "Shaw et al.: Cutting the Cord (the XLeRobot-Pro paper), version 2", accessed: 2026-12-18}
  - {url: "https://github.com/Minko82/xlerobot-pro", title: "XLeRobot-Pro repository", accessed: 2026-12-18}
  - {url: "https://www.ikea.com/us/en/p/raskog-utility-cart-black-40582181/", title: "IKEA: RÅSKOG utility cart", accessed: 2026-12-18}
  - {url: "https://www.ankersolix.com/products/c300-dc", title: "Anker: SOLIX C300 DC power station", accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/blob/main/docs/community_usecases/data.json", title: "XLeRobot community papers and projects", accessed: 2026-12-18}
---

# XLeRobot

Two [SO-101](so-101.md) arms and a two-servo head on an IKEA RÅSKOG cart, with driven wheels under the
bottom shelf and a portable power station on board, run through
[LeRobot](../learning/frameworks/lerobot.md) [1][3]. Gaotian (Vector) Wang and contributors publish it
as a non-profit project [1]. **The base changed between versions:** 0.3 drives on three omni wheels, 0.4
on two driven wheels and casters. The parts list, the assembly page and the published weight still
belong to 0.3, so check the version behind every figure.

## Specs

| Base | 0.3, omni | 0.4, servo wheels | 0.4, brushless | Mecanum variant |
|---|---|---|---|---|
| Released | August 2025 | December 2025 | unfinished | no date given |
| Drive | three 4 in omni wheels, each on an STS3215 | two wheels, each on an STS3215; 5 in casters | two hoverboard hub motors on an ODrive | four wheels, each on an STS3215 |
| Motion | any direction | drive and turn | drive and turn | any direction |
| Geometry in the code | wheel radius 50 mm, 125 mm from the centre | wheel radius 50 mm, track 250 mm | wheel diameter 165 mm | wheel radius 50 mm, track 535 mm |
| Top speed | 0.27 m/s (computed) | 0.23 m/s (computed) | speed key goes up to 4.0 m/s | not published |
| LeRobot type | `xlerobot` | `xlerobot_2wheels` | none, a separate script | `xlerobot_mecanum` |
| Source | [1][5][8] | [1][6][8] | [6][9] | [8] |

Computed speeds: the code's limit of 3,000 ticks/s, at 4,096 ticks a turn on a 50 mm wheel, is 0.23 m/s.
Driving forward, the omni base gains 1/cos 30°.

| Item | Value | Version | Source |
|---|---|---|---|
| Degrees of freedom | base 3, head 2, two arms of 5 joints and a gripper: 17; on 0.4 the base has 2, so 16 | 0.3 in the frontmatter | [4][8] |
| Arm reach and payload | about 40 cm; 0.6 to 1 kg per arm (maker's claims) | all | [2] |
| Weight | about 12 kg (maker's claim) | 0.3 | [3][5] |
| Work area | 0.5 to 1.25 m above the floor, 0.36 m beyond the cart's edge (maker) | 0.3 | [3] |
| Cart | 349 x 451 x 772 mm, steel; carries 18.1 kg in all, 5.9 kg a shelf (IKEA) | all | [14] |
| Power station | Anker SOLIX C300 DC: 288 Wh, 300 W, 2.80 kg (Anker) | 0.3, 0.4 servo | [4][15] |
| Runtime | 8 h of hard use; 10 h or 12 h of normal use, the page gives both (claims) | 0.3 | [3] |
| Computer | a laptop or PC does the work; a Raspberry Pi 5 is an optional WiFi relay | all | [3] |

## How it works

### Mechanics and actuation

**Arms and head.** The arms clamp to the corners of the top shelf; the head is a pan-tilt built like the
SO-101's first two joints [5][7]. There is no lift. The author tried one and dropped it: with servos only it
was hard to keep stable and to maintain, and extra joints made policies generalise worse [6].

**0.3.** LeKiwi's three-wheel plate is screwed under the bottom shelf, while the cart's own four casters
stay on the floor [5]. The height of the printed connectors, or of washers in the casters, decides how
much weight the omni wheels carry, and so how hard they can push [7]. The share is not published.

**0.4 with servos.** Two wheels push straight ahead, each with a 30 x 37 x 4 mm bearing that takes load
off its servo [1][6]. The author reports a steadier, more accurate and cheaper base with more torque, at
the price of sideways motion [1][6]. The same servos do push 15% harder this way, with one servo fewer:
two wheels give 2 times one servo's force, three omni wheels 2 x cos 30° = 1.73 (computed). The page also
says faster [6], but at the code's limit it is slower, unless the real wheels are larger than in the code.

**0.4 brushless.** The motors and ODrive settings follow Bracket Bot [6][9]. The base needs its own 24 V
supply and costs about $300 (the author, issue 97) [11]; the README calls it similar in price to the servo
version [1]. The controller script lets the speed key rise to 4.0 m/s and turns the ODrive's watchdog off
[9], so the drive will not stop by itself if the script hangs. Treat it as an experiment.

### Electronics and firmware

There is no custom board. One servo bus carries an arm and the head, the other an arm and the wheels
[5][8]. Each bus board takes 12 V from its own USB-C lead, and a third lead feeds the Pi [5].

**This wiring can brown out.** The assembly page says up to 100 W per port was tested as enough [5]. The
XLeRobot-Pro team moved an arm and the head together and measured the servo supply falling from 12.2 V
to 306 mV in 5 of 5 stress trials, each ending in a power cycle [12][13]; [their page](xlerobot-pro.md)
has the repair. An open issue (140) reports undervoltage on a Pi 5 when servos move [11]. The docs describe
no fuse, switch or emergency stop; the power station's own cut-off is the only electrical protection.

### Software and control

Since October 2026 each servo base is a LeRobot plugin installed with pip, so LeRobot's own commands work
with `--robot.type=xlerobot` [8]. The plugins do not pin a LeRobot version; an open pull request (159)
limits them to 0.6 and 0.7, because 0.7 deprecates the servo bus they use [11]. You can drive with a
keyboard, an Xbox pad, Joy-Cons, a Quest 3 or leader arms [2][4][8]. The robot's host stops the base after
500 ms without a command, and ends by itself after an hour unless you change it [8].

- **No navigation:** no lidar, IMU, bumper or cliff sensor, and no ROS 2 in the repository. The author
  plans SLAM from cameras, without a lidar (issue 42) [11]. The community list has ROS 2 packages [16].
- **0.4's code and model disagree.** The code sets the driven wheels 0.25 m apart, the URDF 0.45 m
  [8][10]. If the URDF is right, the robot turns at 56% of the commanded rate (0.25/0.45). Measure yours
  and set `wheelbase`. Code from before 18 September 2026 also swaps driving and turning (149) [8][11].

### Simulation

The repository has a MuJoCo model of the omni robot, a ManiSkill agent, an Isaac Sim archive and, since
September 2026, a URDF of 0.4 [10]; a browser demo runs MuJoCo [1]. **Do not take masses from them:** the
0.4 URDF has a 10 kg placeholder chassis (13.8 kg in all), ManiSkill's a 70 kg base (79 kg in all) [10].

## What it is used for

- Household tasks by teleoperation, and learned arm skills. The
  [software docs](https://xlerobot.readthedocs.io/en/latest/software/index.html) have tutorials for
  [ACT](../learning/policies/act.md), SmolVLA, Pi-0.5 and a language-model agent [1].
- Research and spin-offs: by September 2026 the project listed nine papers and 34 projects [16], among
  them a 30-person comparison of teleoperation methods and the first prototype of [Nori A3](nori-a3.md).

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| 0.3 with your own laptop and one RGB head camera | about 660 | BOM | read 2026-12-18 | [4] |
| Add a Raspberry Pi 5 / a RealSense head camera | 79 / 220 | BOM | read 2026-12-18 | [4] |
| Upgrade from an SO-101 and a LeKiwi | 250 | BOM (maker's figure) | read 2026-10-22 | [2] |
| Wowrobo developer kit, without power station and cart | 579 | kit | 2025-09-09 | [1] |

Printing, tools, shipping and tax are extra. The big items are 17 servos at $14, the power station at
$179.99 and the cart at $39.99 [4]. The kit seemed sold out in December 2026; check the
[shop](https://shop.wowrobo.com/products/xlerobot-dual-arm-mobile-household-robot-kit) first.

## Building it

**Difficulty 2:** the work of two SO-101 arms and a small wheel base, plus long servo cables that US
builders must make up from a connector kit [4]. The docs say 2 to 4 hours, 1 to 2 with finished arms [5].

- **Buy the larger RÅSKOG.** There are two sizes and the base fits only the bigger one (issue 105) [11].
- **Print the arms with 4 perimeters.** In XLeRobot-Pro's tests that raised the failure load by 67% over
  the default 2, for 80 g more per arm [13].
- **0.3:** adjust the connector height until omni wheels and casters all touch the floor [5][7].
- **Check the wheel screws.** One M3 screw holds each omni wheel to its servo and works loose; a printed
  washer helped but did not cure it (issue 45) [5][11].
- **Lift it, never push it:** pushing the cart can damage the servo gears. Connect power last, and unplug
  it before touching other cables, to protect the bus boards [5].
- **VR:** delete `XLeVR/cert.pem` and `key.pem` before use. The private key is in the public repository,
  and the server makes a new pair when they are missing [1].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| 0.3 print files | 3MF, STL | [hardware/](https://github.com/Vector-Wangel/XLeRobot/tree/main/hardware) | Apache-2.0 |
| 0.4 parts and dual-wheel bases | STL, STEP | [hardware/step/XLeRobot_040/](https://github.com/Vector-Wangel/XLeRobot/tree/main/hardware/step/XLeRobot_040) | Apache-2.0 |
| BOM and guides | web pages; 0.4 and mecanum pages unfinished | [docs](https://xlerobot.readthedocs.io) | Apache-2.0 |
| Software | Python plugins, examples | [software/](https://github.com/Vector-Wangel/XLeRobot/tree/main/software) | Apache-2.0; the VR server is MIT |
| Models | MJCF, URDF, Isaac Sim archive | [simulation/](https://github.com/Vector-Wangel/XLeRobot/tree/main/simulation) | Apache-2.0 |
| HighTorque holders and models, for a planned successor [6] | STEP, ZIP, no documents | [hardware/high_torque_robotics/](https://github.com/Vector-Wangel/XLeRobot/tree/main/hardware/high_torque_robotics) | Apache-2.0 |

## Strengths and limits

- **Strengths:** two arms on wheels for about $660, with buy links for four regions [4]; a large community
  [16]; standard LeRobot commands [8]; a stable cart: with both arms straight ahead, tipping it takes
  about 8 kg in the grippers (computed from the 12 kg claim, assumed centred, and the 0.4 URDF [3][10]).
- **Limits:** no lift and no navigation; servo wheels that the author calls noisy and not very fast [6];
  wiring that can brown out [12]; no published weighing or load test. On the same arms, with servos capped
  at 45% torque, one shoulder held 0.7 kg for 30 minutes 18.6 cm out and let 1 kg slip [13].

## What to reuse

- A bought steel cart as the frame, wide enough that light arms cannot tip it.
- Two driven wheels instead of three omni wheels where sideways motion is not needed, with a bearing
  beside each servo to take the robot's weight [1][6].
- Robot classes shipped as LeRobot plugins instead of a fork [8].

## Related robots

- [XLeRobot-Pro](xlerobot-pro.md): the 0.3 robot with a computer on board, new wiring and measurements.
- [LeKiwi](lekiwi.md): the source of the 0.3 base. [AlohaMini](alohamini.md): two arms with a lift.

## Sources

1. [XLeRobot repository and README](https://github.com/Vector-Wangel/XLeRobot), accessed 2026-12-18
2. [XLeRobot docs, home page of October 2026](https://github.com/Vector-Wangel/XLeRobot/blob/b017b5e6354b/docs/en/source/index.md), accessed 2026-10-22
3. [XLeRobot docs, hardware intro (0.3)](https://github.com/Vector-Wangel/XLeRobot/blob/main/docs/en/source/hardware/hardware_intro/index.md), accessed 2026-12-18
4. [XLeRobot docs, bill of materials (0.3)](https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/material.html), accessed 2026-12-18
5. [XLeRobot docs, assembly (0.3)](https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/assemble.html), accessed 2026-12-18
6. [XLeRobot docs, dual-wheel assembly (0.4)](https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/assemble_2wheel.html), accessed 2026-12-18
7. [XLeRobot docs, 3D printing](https://xlerobot.readthedocs.io/en/latest/hardware/getting_started/3d.html), accessed 2026-12-18
8. [XLeRobot software: robot classes, LeRobot plugins, examples](https://github.com/Vector-Wangel/XLeRobot/tree/main/software), accessed 2026-12-18
9. [XLeRobot ODrive guide and controller scripts](https://github.com/Vector-Wangel/XLeRobot/tree/main/software/examples/odrive), accessed 2026-12-18
10. [XLeRobot simulation models](https://github.com/Vector-Wangel/XLeRobot/tree/main/simulation), accessed 2026-12-18
11. [XLeRobot issues and pull requests](https://github.com/Vector-Wangel/XLeRobot/issues), accessed 2026-12-18
12. [Shaw et al.: Cutting the Cord (the XLeRobot-Pro paper), version 2](https://arxiv.org/abs/2603.09051), accessed 2026-12-18
13. [XLeRobot-Pro repository](https://github.com/Minko82/xlerobot-pro), accessed 2026-12-18
14. [IKEA: RÅSKOG utility cart](https://www.ikea.com/us/en/p/raskog-utility-cart-black-40582181/), accessed 2026-12-18
15. [Anker: SOLIX C300 DC power station](https://www.ankersolix.com/products/c300-dc), accessed 2026-12-18
16. [XLeRobot community papers and projects](https://github.com/Vector-Wangel/XLeRobot/blob/main/docs/community_usecases/data.json), accessed 2026-12-18
