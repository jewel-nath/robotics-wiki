---
type: robot
name: Haller
summary: Two SO-101 arms driven from a Meta Quest browser, planned for a light three-wheel base with a Jetson and a 2D lidar. The base is not built, and the repository declares Apache-2.0 without holding a licence file; its tipping and power design notes are the useful part.
tags: [bimanual, so-101, differential-drive, meta-quest, webxr, teleoperation, ros2, jetson-orin-nano, lerobot, act, mujoco, tipping, power-design]
category: mobile-manipulator
tier: B
openness: partial
maker: Oscar Devos
year: 2025
license: {hardware: , software: "Apache-2.0 (declared, no licence file)", docs: }
links: {repo: "https://github.com/oscardvs/haller_ws", docs: "https://oscardvs.github.io/haller_ws/docs/", cad: , paper: , site: }
specs: {dof: 14, payload_kg: , reach_mm: 476, mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "12 x Feetech STS3215 7.4 V (1/345) bus servos in two arms; 2 x LK-TECH MF5010 brushless motors for the base (on hand, not installed)", mcu: "none for the arms (one Waveshare bus servo board each); controllers inside the drive motors", compute: "Jetson Orin Nano 8 GB; rented cloud GPUs for training", sensors: ["Intel RealSense D455 on the tower", "2 OV2710 USB wrist cameras", "Slamtec RPLIDAR A1M8 (on hand, for the base)"], sim_models: ["MJCF (one-arm, two-arm and leader-follower MuJoCo scenes)", "URDF/xacro of a generic base (haller_description)"], ros2: "for the base only, which is not built"}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-09-11, stars: 2, active: true}
use_cases: [teleop, imitation-learning, data-collection, manipulation, research]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/oscardvs/haller_ws", title: Haller repository README, accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/base/chassis-design.mdx", title: "Haller docs: chassis geometry and weight distribution", accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hardware/bom.mdx", title: "Haller docs: bill of materials", accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hardware/build.mdx", title: "Haller docs: build instructions", accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/docs/hardware_inventory.md", title: Haller hardware inventory, accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/docs/power_system.md", title: Haller power system, accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/docs/wiring.md", title: Haller wiring guide, accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/HALLER_ROADMAP.md", title: Haller roadmap (v3), accessed: 2026-12-18}
  - {url: "https://oscardvs.github.io/haller_ws/docs/", title: Haller documentation site, accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/data/pi05-run.mdx", title: "Haller docs: the ACT baseline and the π0.5 run", accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/data/dataset-collection.mdx", title: "Haller docs: dataset collection", accessed: 2026-12-18}
  - {url: "https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hmi/quest-vr-teleop.mdx", title: "Haller docs: Quest VR teleoperation", accessed: 2026-12-18}
---

# Haller

Oscar Devos's one-person project for a light two-armed mobile robot: two [SO-101](so-101.md) arms over a
three-wheel base with a Jetson, a 2D lidar and ROS 2 [1]. Today it is a bench rig. The two arms stand on a
fixed tower and are driven from the browser of a Meta Quest [1][4].

**The mobile base is not built.** The build guide and the roadmap say so [4][8]; the documentation site
still calls it "operational", which is out of date [9]. No figure below about the base has met a floor.

**There is no licence file.** The README and the packages declare Apache-2.0, but the repository holds no
licence text of its own and GitHub reports none [1]. Ask the author before copying from it.

## Specs

| Item | Value | State | Source |
|---|---|---|---|
| Degrees of freedom | 14 in the design: 2 drive wheels, and 5 joints plus a gripper in each arm | 12 in the arms work | [1][2] |
| Arms | 2 SO-101 followers with 7.4 V STS3215 servos (1/345) on an XLeRobot tower; 476 mm from mount to grip point | built | [2][3] |
| Payload per arm | 231 g at full reach if the shoulder servo runs at stall; nothing at half of stall | computed by the maker | [2] |
| Computer, cameras | Jetson Orin Nano 8 GB; RealSense D455 on the tower, a 1280 x 720 camera on each wrist | built | [5] |
| Battery | Hilti power-tool pack, 21.6 V, 194.4 Wh, 1.33 kg; about 3 h at 60 W (estimate) | on hand | [6] |
| Base | Two driven front wheels of 100 mm, 340 mm apart, and a swivel caster 360 mm behind them | design | [2] |
| Drive motors | 2 LK-TECH MF5010, direct drive, 0.26 N·m rated; together 10.4 N of thrust, or 1.42 m/s² loaded | on hand; thrust computed | [2] |
| Mass, size | 6.30 kg empty, 3.0 kg of it assumed; 448 x 365 mm and about 1.0 m tall | design | [2] |

## How it works

**Teleoperation.** A web page in the headset shows the real arms through passthrough. Squeezing a grip
ties the hand to that arm, releasing it freezes the arm, and a collision check on both arms runs inside
the 60 Hz loop [12]. No app is installed, but the page must be served over HTTPS [12]. The web backend
drives the arms through [LeRobot](../learning/frameworks/lerobot.md), without ROS. Both arms are
followers, so LeRobot's own recorder cannot capture a two-arm demonstration and the project has its own
[11]. The ROS 2 packages, with [Nav2](../software/nav2.md) settings, are for the base and not in use [1].

**Servo power.** 12 V would destroy all twelve 7.4 V servos [3]. The design therefore puts a fast fuse and
then a suppressor diode on their supply: if the voltage rises, the diode conducts and blows the fuse [7].
The emergency stop breaks a relay's coil, so a cut wire also stops the arms [7]. As drawn it stops only
the arms; the drive motors hang on another branch [7].

**Balance (the maker's calculation, not tested).** The shoulder servo's stall torque, plus the arm's
weight at its mount, caps the moment an arm can put on the base. So the base can be sized against one
torque instead of every pose [2]. The answer is to stand the arms 180 mm behind the drive axle and let
them reach out over it. With the arms on the axle, the loaded robot would tip on a 2.9° slope [2].

| Design point | Arms stowed | Arms out, 0.5 kg in each |
|---|---|---|
| Centre of mass behind the axle | 167 mm | 104 mm |
| Tips forward at | 31.3° | 17.7° |
| Tips forward under braking at | 5.97 m/s² | 3.14 m/s² |

Of the 104 mm, braking at the motors' peak uses 72.6 mm and a 5° slope 28.4 mm, so almost nothing is left
[2]. The arm plate stays at 450 mm; at 750 mm, table height, the motors' own braking nearly tips it [2].

## What it is used for

- Two-arm teleoperation and dataset recording on a bench, with MuJoCo scenes for rehearsal [1][11].
- A test of the [ACT](../learning/policies/act.md) policy with one arm and one top camera. Trained on 77
  of 91 kept demonstrations, it put a cube in a box in 9 of 20 trials (45%, 95% interval 26 to 66%) [10].
  Most failures were missed grasps, as the gripper hides the cube from above; wrist cameras came later
  [5][10].

## Cost and BOM

The maker estimates the whole build at about €2,730 in mid-2026: arms €700, base €700, cameras and lidar
€550, Jetson €500, power €200, tower €80 [3]. No USD price is given.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Web interface, recorder, MuJoCo scenes, ROS 2 packages | Python, TypeScript, C++ | [haller_ws](https://github.com/oscardvs/haller_ws) [1] | Apache-2.0 declared, no licence file |
| Chassis, wiring and power design, BOM | Markdown | [2][3][6][7] | Covered only by the README's one line |
| CAD for chassis, motor mounts and arm plates | Listed as still to do | [4] | — |

## Strengths and limits

- **Strengths:** reasoning written down with each figure's origin, wrong turns included [2][6][10];
  two-arm headset teleoperation with a dead-man grip per arm [12]; a self-protecting servo supply [7].
- **Limits:** no base, no CAD and no licence file; one author. The winding of the drive motors is not
  recorded, a factor of about four in current [5].
- **Files that disagree:** the BOM still describes webcam teleoperation, which was removed on 2026-08-22
  [1][3]; the inventory names ROS 2 Humble, the README Jazzy [1][5]; the simulated arms stand 400 mm
  apart, the design's 266 mm [2].

## What to reuse

Ideas only, because of the licence:

- Bound the arm's moment by the shoulder's stall torque, then spend the distance between centre of mass
  and axle on braking and slope. It needs only masses, heights and one torque [2].
- Size the caster distance for the moment after reversing: a 40 mm trail cuts 360 mm to 280 mm [2].
- Keep two base-speed values in every dataset from the first day, zero until the base exists, so that old
  and new recordings stay compatible [8][11].

## Related robots

- [XLeRobot](xlerobot.md): the source of its tower, arm spacing and soft fingers.
- [LeKiwi](lekiwi.md), [OHHO OmniBot](ohho-omnibot.md), [MOSS](moss.md): SO-101 robots whose bases exist.

## Sources

1. [Haller repository README](https://github.com/oscardvs/haller_ws), accessed 2026-12-18
2. [Haller docs: chassis geometry and weight distribution](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/base/chassis-design.mdx), accessed 2026-12-18
3. [Haller docs: bill of materials](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hardware/bom.mdx), accessed 2026-12-18
4. [Haller docs: build instructions](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hardware/build.mdx), accessed 2026-12-18
5. [Haller hardware inventory](https://github.com/oscardvs/haller_ws/blob/main/docs/hardware_inventory.md), accessed 2026-12-18
6. [Haller power system](https://github.com/oscardvs/haller_ws/blob/main/docs/power_system.md), accessed 2026-12-18
7. [Haller wiring guide](https://github.com/oscardvs/haller_ws/blob/main/docs/wiring.md), accessed 2026-12-18
8. [Haller roadmap (v3)](https://github.com/oscardvs/haller_ws/blob/main/HALLER_ROADMAP.md), accessed 2026-12-18
9. [Haller documentation site](https://oscardvs.github.io/haller_ws/docs/), accessed 2026-12-18
10. [Haller docs: the ACT baseline and the π0.5 run](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/data/pi05-run.mdx), accessed 2026-12-18
11. [Haller docs: dataset collection](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/data/dataset-collection.mdx), accessed 2026-12-18
12. [Haller docs: Quest VR teleoperation](https://github.com/oscardvs/haller_ws/blob/main/website/content/docs/hmi/quest-vr-teleop.mdx), accessed 2026-12-18
