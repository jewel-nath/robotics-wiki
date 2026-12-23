---
type: robot
name: AM-ARM200
summary: Printable arm with six joints and a gripper on the SO-101's Feetech bus, with three 95 kg·cm servos at the base, shoulder and elbow; the arm of AlohaMini 2, about $388 in parts for a leader and a follower, run through a LeRobot fork.
tags: [leader-follower, feetech, sts3095, sts3215, lerobot, 3d-printed, low-cost, wrist-yaw, alohamini, so-101-derivative]
category: arm
tier: B
openness: full
maker: Li Yiteng and Wu Zhiyong (AlohaMini)
year: 2026
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/liyiteng/AM-ARM", docs: "https://github.com/liyiteng/AM-ARM/tree/main/am-arm200", cad: "https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/stp", paper: , site: }
specs: {dof: 7, payload_kg: 1, reach_mm: 520, mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "Feetech serial-bus servos: follower 3 x STS3095 and 4 x STS3215 (12 V); leader 7 x STS3215 (5 V)", mcu: "none on the arm; one Waveshare bus servo board per arm", compute: "host PC over USB", sensors: ["servo encoders", "optional 720p USB wrist camera"], sim_models: ["URDF (AM-ARM repo; wrong camera mass and placeholder limits)"], ros2: none}
cost: {type: bom, usd: 387.77, as_of: 2026-12-18, source: "https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/bom.md"}
build: {difficulty: 3, hours: , print_hours: 20}
maturity: {last_commit: 2026-12-18, stars: 111, active: true}
use_cases: [teleop, imitation-learning, data-collection, manipulation, education]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/liyiteng/AM-ARM", title: "AM-ARM repository README", accessed: 2026-12-18}
  - {url: "https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/bom.md", title: "AM-ARM200 bill of materials", accessed: 2026-12-18}
  - {url: "https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/urdf", title: "AM-ARM200 URDF and meshes (the Pro's are in am-arm200-pro/urdf)", accessed: 2026-12-18}
  - {url: "https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/3d-print.md", title: "AM-ARM200 3D printing guide", accessed: 2026-12-18}
  - {url: "https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/hardware_assembly.md", title: "AM-ARM200 hardware assembly guide", accessed: 2026-12-18}
  - {url: "https://github.com/liyiteng/lerobot_alohamini", title: "lerobot_alohamini, the LeRobot fork", accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot/blob/main/docs/source/integrate_hardware.mdx", title: "LeRobot 0.7.2 docs: integrate your own hardware", accessed: 2026-12-18}
  - {url: "https://www.feetechrc.com/525603.html", title: "Feetech servo pages: ST-3215-C018 (linked) and ST-3095-C001 (its page 555959)", accessed: 2026-12-18}
  - {url: "https://openelab.io/products/feetech-st3095-c002-serial-servo", title: "OpenELAB: Feetech ST3095-C002 listing", accessed: 2026-11-05}
  - {url: "https://servodatabase.com/servo/feetech/sts3095", title: "Servo Database: Feetech STS3095", accessed: 2026-11-05}
  - {url: "https://github.com/TheRobotStudio/SO-ARM100", title: "SO-ARM100 repository: SO-101 URDF and BOM", accessed: 2026-12-18}
---

# AM-ARM200

A 3D-printed leader-follower arm that keeps the [SO-101](so-101.md)'s servo bus and adapter board,
adds a wrist yaw joint and puts much stronger servos at the base, shoulder and elbow [1]. Li Yiteng
and Wu Zhiyong published it in 2026. It costs about $158 more in parts than an SO-101 pair [2][11]
and holds about three times as much at full reach (computed below), but you leave stock LeRobot and
every shared SO-101 dataset behind.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 7: shoulder pan, shoulder lift, elbow flex, wrist flex, wrist yaw, wrist roll and the gripper | [1] |
| Follower servos | STS3095 (12 V, 1/399) on the first three joints, 4 x STS3215 (12 V, 1/345) | [1][2] |
| Leader servos | 7 x STS3215 (5 V, 1/147) | [2] |
| Reach | 52 cm (maker's claim); 528 mm from the shoulder axis to the jaw tip (computed from the URDF), with links of 135 mm to the elbow and 198 mm to the wrist | [1][3] |
| Payload | 1 kg (maker's claim, at no stated reach) | [1] |
| Mass, joint ranges, repeatability | Not published | — |

## How it works

The yaw joint sits between the wrist flex and the wrist roll, so the hand can turn sideways towards
an object without moving the whole arm. The STS3095s carry the loaded joints and the lighter
STS3215s stay at the wrist and hand, all on one bus and one USB board, as on the SO-101 [1][2].

**Strength.** The 1 kg claim names no reach, so this is computed from the URDF [3]: arm level, load
at the jaw tip, stall torque 95 kg·cm for the STS3095 [9][10] and 30 kg·cm for the STS3215 [8], and
the faulty camera link set to 30 g.

| Joint | Torque to hold the empty arm | Load held at half stall | At stall |
|---|---|---|---|
| Shoulder lift (STS3095) | 1.82 N·m | 0.55 kg | 1.45 kg |
| Elbow flex (STS3095) | 0.92 N·m | 0.97 kg | 2.18 kg |
| Wrist flex (STS3215) | 0.17 N·m | 0.69 kg | 1.46 kg |

The shoulder decides. An SO-101 with 12 V servos, worked the same way from its own URDF [11], holds
0.15 kg at half stall and 0.52 kg at stall. Holding the claimed 1 kg at full reach takes about 75%
of the shoulder's stall torque, so read it as a short lift or a closer load.

**Software.** The arm runs on `lerobot_alohamini`, a fork at LeRobot 0.6.1, with LeRobot's own
calibrate, teleoperate and record commands, the SO-101's robot types and one extra flag,
`--arm_profile am-follower-6dof`. Contributors have added a watchdog and current protection [6].

## What it is used for

Teleoperation and recording for imitation learning. [AlohaMini](alohamini.md) 2 carries two and is a
complete worked example. No shared dataset or pretrained policy fits its joints.

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Follower | 243.33 | BOM | read 2026-12-18 | [2] |
| Leader | 144.44 | BOM | read 2026-12-18 | [2] |

Together $387.77. An STS3095 costs $50.37, an STS3215 $15.97. Screws, inserts, filament and camera
carry no price, and one Waveshare board counts as $5, the other $12.47 [2]. Kits: Taobao only [1].

## Building it

**Difficulty 3:** 6-wall prints, heat-set inserts and a servo mode to change by hand.

- **Printing:** PLA, PETG or ABS at 15 to 20% infill; 2 walls for the leader, 6 for the follower,
  where the guide calls 4 "barely sufficient". Shoulder and elbow parts are strongest printed flat;
  if they warp, print them upright [4]. The maker claims 20 hours to print, 60 minutes to build [1].
- **Leader servos** arrive in multi-turn mode: set each phase to 12 with the fork's script [5].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD and print files, both arms | STEP, STL | [stp/](https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/stp) and [stl/](https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/stl) | Apache-2.0 |
| BOM, printing and assembly guides | Markdown | [am-arm200/](https://github.com/liyiteng/AM-ARM/tree/main/am-arm200) | Apache-2.0 |
| Model | URDF, no MJCF or ROS 2 package | [am-arm200/urdf/](https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/urdf) | Apache-2.0 |
| Software | LeRobot fork, Python | [lerobot_alohamini](https://github.com/liyiteng/lerobot_alohamini) [6] | Apache-2.0 |

## Strengths and limits

- **Strengths:** the longest reach and highest computed payload of the arms in [Choose a low-cost
  arm](../guides/choose-a-low-cost-arm.md); the SO-101's board and tools; full CAD.
- **The URDF is wrong.** Its "camera" link weighs 1.271 kg, half of the model's 2.543 kg, and every
  joint has ±180° limits with zero effort and speed [3]. Fix both before any simulation or gravity
  model. The announced AM-ARM200 Pro, with STS3250 servos, repeats the error: 1.151 of 2.301 kg [3].
- **The patch for stock LeRobot is out of date.** It edits `motors/feetech/tables.py` [1], a file
  LeRobot 0.7 dropped for the rustypot library; its list of supported servos lacks the STS3095 [7].
  The fork follows LeRobot only when its author merges a release.
- **The supply is small:** 12 V 4 A [2] for three servos that each stall at about 10 A [8][9][10].
- **Servo figures conflict.** Feetech gives 35 kg·cm rated at 8.4 V [8], sellers 22.5 [9][10]. At
  rated torque the shoulder then holds 0.31 kg or only 0.07 kg at the jaw tip (computed). Which one
  fits the BOM's 12 V, 1/399 servo is open.

## What to reuse

- A yaw joint between wrist flex and roll, for one more servo.
- Large servos only at the loaded joints, from the same bus family, on unchanged electronics.

## Related robots

- [SO-101](so-101.md): the easier start, with native LeRobot support. [SO-ARM 102](so-arm-102.md):
  between the two in reach and strength, with a stiffer frame.

## Sources

1. [AM-ARM repository README](https://github.com/liyiteng/AM-ARM), accessed 2026-12-18
2. [AM-ARM200 bill of materials](https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/bom.md), accessed 2026-12-18
3. [AM-ARM200 URDF and meshes (the Pro's are in am-arm200-pro/urdf)](https://github.com/liyiteng/AM-ARM/tree/main/am-arm200/urdf), accessed 2026-12-18
4. [AM-ARM200 3D printing guide](https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/3d-print.md), accessed 2026-12-18
5. [AM-ARM200 hardware assembly guide](https://github.com/liyiteng/AM-ARM/blob/main/am-arm200/hardware_assembly.md), accessed 2026-12-18
6. [lerobot_alohamini, the LeRobot fork](https://github.com/liyiteng/lerobot_alohamini), accessed 2026-12-18
7. [LeRobot 0.7.2 docs: integrate your own hardware](https://github.com/huggingface/lerobot/blob/main/docs/source/integrate_hardware.mdx), accessed 2026-12-18
8. [Feetech servo pages: ST-3215-C018 (linked) and ST-3095-C001 (its page 555959)](https://www.feetechrc.com/525603.html), accessed 2026-12-18
9. [OpenELAB: Feetech ST3095-C002 listing](https://openelab.io/products/feetech-st3095-c002-serial-servo), accessed 2026-11-05
10. [Servo Database: Feetech STS3095](https://servodatabase.com/servo/feetech/sts3095), accessed 2026-11-05
11. [SO-ARM100 repository: SO-101 URDF and BOM](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-12-18
