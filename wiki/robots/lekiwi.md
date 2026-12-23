---
type: robot
name: LeKiwi
summary: LeRobot's low-cost mobile manipulator, one SO-101 arm on a printed base with three omni wheels and a Raspberry Pi 5, about $482 in parts with its leader arm. A person or a learned policy drives it; it has no lidar, IMU or odometry of its own.
tags: [lerobot, omni-wheels, kiwi-drive, holonomic, feetech, sts3215, so-101, so-100, raspberry-pi-5, 3d-printed, low-cost, dynamixel, nav2]
category: mobile-manipulator
tier: A
openness: full
maker: SIGRobotics at the University of Illinois Urbana-Champaign, with Hugging Face
year: 2025
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/SIGRobotics-UIUC/LeKiwi", docs: "https://huggingface.co/docs/lerobot/en/lekiwi", cad: "https://a360.co/4k1P8yO", paper: , site: }
specs: {dof: 9, payload_kg: , reach_mm: , mass_kg: , size_mm: "300 x 300 x 230", speed_mps: 0.27, runtime_h: }
stack: {actuators: "9 x Feetech STS3215 serial-bus servos on one bus: 6 in the arm, 3 on the omni wheels", mcu: "none; one Waveshare bus servo adapter (USB to serial bus) for arm and wheels", compute: "Raspberry Pi 5 (4 GB) on the robot; a PC for the leader arm and policies", sensors: ["2 USB colour cameras (front, wrist)", "servo encoders"], sim_models: ["URDF (LeKiwi repo; steel masses, fixed omni rollers)", "MJCF (LeKiwi-sim, no licence, same faults)"], ros2: community}
cost: {type: bom, usd: 482, as_of: 2026-12-18, source: "https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md"}
build: {difficulty: 2, hours: 2, print_hours: 34}
maturity: {last_commit: 2026-08-05, stars: 1571, active: true}
use_cases: [teleop, imitation-learning, data-collection, manipulation, education, research]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi", title: LeKiwi repository README, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md", title: LeKiwi bill of materials, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/Assembly.md", title: LeKiwi assembly guide, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/3DPrinting.md", title: LeKiwi 3D printing guide, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/URDF/LeKiwi.urdf", title: LeKiwi URDF, accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot/tree/main/src/lerobot/robots/lekiwi", title: "LeRobot 0.7.2: LeKiwi driver, host and client", accessed: 2026-12-18}
  - {url: "https://huggingface.co/docs/lerobot/en/lekiwi", title: LeRobot LeKiwi guide, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/issues", title: LeKiwi issues and pull requests, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi/tree/main/DynamixelLeKiwi", title: Dynamixel LeKiwi documents, accessed: 2026-12-18}
  - {url: "https://github.com/SIGRobotics-UIUC/LeKiwi-sim", title: LeKiwi-sim repository, accessed: 2026-12-18}
  - {url: "https://www.seeedstudio.com/LeKiwi-Full-Kit-12V-Verision.html", title: Seeed Studio LeKiwi kit page, accessed: 2026-12-18}
  - {url: "https://foxglove.dev/blog/upgrading-the-lekiwi-into-a-lidar-equipped-explorer", title: "Kamath: Upgrading the LeKiwi into a LiDAR-equipped explorer (February 2026)", accessed: 2026-12-18}
  - {url: "https://foxglove.dev/blog/autonomous-navigation-with-lekiwi-and-nav2", title: "Kamath: Autonomous Navigation with LeKiwi (June 2026)", accessed: 2026-12-18}
  - {url: "https://foxglove.dev/blog/autonomous-navigation-with-lekiwi-part-2", title: "Kamath: Autonomous Navigation with LeKiwi, Part 2 (July 2026)", accessed: 2026-12-18}
  - {url: "https://github.com/adityakamath/lekiwi_ros2", title: lekiwi_ros2 repository README, accessed: 2026-12-18}
  - {url: "https://github.com/Vector-Wangel/XLeRobot/issues", title: "XLeRobot issue tracker (issue #45)", accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot/blob/main/docs/source/integrate_hardware.mdx", title: "LeRobot 0.7.2 docs: Bring Your Own Hardware", accessed: 2026-12-18}
---

# LeKiwi

A small mobile manipulator: one SO-100 or [SO-101](so-101.md) arm on a printed base with three omni
wheels, a Raspberry Pi 5 on board, and the same Feetech servo model on every joint and wheel [1][6].
SIGRobotics, a student group at the University of Illinois Urbana-Champaign, designed it with Hugging Face
in 2025 [1]. Its driver is part of LeRobot, so it follows LeRobot's releases [6].

Two facts decide whether it fits a project. A person or a learned policy has to drive it, because it
cannot navigate by itself; and it is close to tipping when the arm reaches straight ahead.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 9 actuated: 3 wheels, 5 arm joints and the gripper | [5][6] |
| Drive | 3 x 4-inch omni wheels in a kiwi layout, two in front and one behind; holonomic. The driver takes 125 mm from the centre for each; the URDF, which issue #14 calls outdated, puts the back wheel at 142 mm (computed) | [1][2][5][6][8] |
| Servos | 9 x Feetech STS3215 on one bus: IDs 1 to 6 in the arm, 7 to 9 on the wheels | [6][7] |
| Build versions | 12 V servos and battery; 7.4 V servos on a power bank ("5 V"); wired, with no Pi or battery | [2] |
| Speed | presets of 0.1, 0.2 and 0.3 m/s; the driver's cap allows about 0.27 m/s forward, 0.23 m/s sideways and 105 °/s (computed, see below) | [6][7] |
| Size | 300 x 300 x 230 mm (seller's listing) | [11] |
| Mass | Not published. Seeed lists 1.7 kg for its base kit with battery; an outside group estimates 2.3 to 2.9 kg for the whole robot from the BOM, not weighed | [8][11] |
| Computers, cameras | Raspberry Pi 5 (4 GB) on the robot, a PC for the leader arm and the policy; 2 USB colour cameras at 30 fps, front 640 x 480 and wrist 480 x 640 | [2][6][7] |
| Battery | 12 V: a "12v 5a" Li-ion pack, named 5.2 Ah in the URDF, so about 60 Wh (computed). 5 V: a 20,000 mAh power bank | [2][5] |
| Payload, reach, runtime | Not published | — |

## How it works

### Mechanics and actuation

Two printed plates sit 50 mm apart on standoffs, with 3.5 mm holes on a 20 mm grid, so parts can move
without a new print [1][5]. Each wheel is screwed to a printed hub, the hub to the servo horn, and the
horn to the servo by a single M3 x 6 screw; the servo's shaft carries the load, with no other bearing [3].
The maintainer of XLeRobot, which uses this wheel design, reports that such wheels work loose [16].

**Speed.** The driver caps every wheel at 3,000 encoder counts per second, which is 4.6 rad/s or 0.23 m/s
at the wheel [6]. Going forward, only the front wheels push, each at 30° to the motion, so the limit is
0.23 / cos 30° = 0.27 m/s and the 0.3 m/s preset is never reached (computed from [6]).

**Balance.** The arm stands on the front edge of the wheel triangle: the line between the front wheels
runs 61 mm ahead of the plate centre, and the shoulder pan axis is 67 mm ahead (computed from [5]). With
the arm level at full reach straight ahead, the robot balances with only 0 to 0.08 kg in the gripper
before it tips forward; turned 90° to a side it holds 0.29 to 0.42 kg. This is a static sum, not a test:
arm masses from the SO-101's own model, and an assumed base of 1.7 to 2.3 kg centred on the plate (Seeed's
kit; the outside estimate less the arm). Braking makes it worse, a bent arm helps.

### Electronics and firmware

There is no custom board and no firmware to flash: one Waveshare bus servo adapter, on the Pi's USB, runs
the arm and the wheels [2][7]. At 12 V, lever connectors split the battery between that adapter and a
12-to-5 V, 5 A converter for the Pi [3]. At 5 V a power bank feeds both: 65 W in the README, 85 W in the
BOM [1][2]. Wired, a USB hub and an extension lead go to a laptop, which runs everything [2][3]. The BOM
and the assembly guide show no fuse, power switch or emergency stop [2][3].

### Software and control

LeRobot 0.7.2 holds the whole stack: `lekiwi_host` runs on the Pi and `lekiwi_client` on the PC [6].
Actions and observations share nine names, six joint positions plus `x.vel`, `y.vel` and `theta.vel`, so
LeRobot's teleoperate, record and rollout commands work as they do for an arm [6][7]. The two sides talk
over WiFi with ZeroMQ at up to 30 Hz and keep only the newest command [6]. If no command arrives for
500 ms the host stops the wheels, while the arm holds its last goal [6]. Limits to know:

- The host exits after 30 s by default; `--host.connection_time_s` sets a longer session [7].
- Keyboard driving needs X11, Windows or macOS, not Wayland or a headless machine [7].
- Wheel speeds are read back but never added up into a position, so there is no odometry [6].
- Depth cameras are refused, because the link carries colour frames only [6].
- Remote rollout does not support LeKiwi: a waiting robot must repeat its last command, and a repeated
  wheel speed keeps the base moving [17].

**ROS 2** comes from the community. Aditya Kamath runs [Nav2](../software/nav2.md) on a LeKiwi base with
the Pi 5 on board [13][15]. That build adds an LDROBOT LD19 lidar, fuses a BNO055 IMU with wheel odometry
at 50 Hz, maps with [slam_toolbox](../software/slam-toolbox.md) and drives with Nav2's MPPI controller
[12][13]. This is the builder's own account. The arm was set aside for it, and the repository supports the
base without an arm and has no hardwired emergency stop [12][15].

### Simulation

The URDF in the repository is a raw Fusion export and needs repair before use. Its masses add up to
17.3 kg (computed from [5]), because most parts carry the density of steel (issue #36) [8]. Each omni
wheel is one rigid body, so the robot cannot roll sideways; one group's simulated LeKiwi turned 45° when
told to drive straight (#36) [8]. Forward is +Y, the base lies below the floor (#14) and the shoulder pan
axis is reversed (#32) [8]. Pull requests #30 and #32 fix part of this and were open on 2026-12-18 [8].
LeKiwi-sim, the makers' MuJoCo model, has the same masses and wheels, and no licence [10].

## What it is used for

- Recording mobile-manipulation demonstrations with [LeRobot](../learning/frameworks/lerobot.md): the
  leader arm moves the arm, a keyboard or gamepad drives the wheels [7].
- As a base for other robots: [XLeRobot](xlerobot.md) uses its wheel design [16], and Kamath's stack turns
  it into a holonomic base for learning navigation [15]. The makers have published no paper [8].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Robot with leader arm: 12 V, 5 V | 482, 499 | BOM | read 2026-12-18 | [2] |
| Base only: 12 V, 5 V, wired | 251.50, 248, 184 | BOM | read 2026-12-18 | [2] |
| Dynamixel version: with both arms, base only | 770.47, 339.47 | BOM | read 2026-12-18 | [9] |
| Seeed 12 V base kit: printed parts, battery, 3 servos, wheels, converter; no Pi or cameras | 179 | kit | 2026-12-18 | [11] |

The robot totals cover the Pi, two cameras, power, and the servos and boards of both arms, but not
printing [2]. The largest items at 12 V are 15 servos at $13.89, the Pi at $60 and the battery at $32.99
[2]. The 12 V and 5 V "base only" lists hold no servo adapter, because the base shares the arm's [2][7].
The 5 V sections add up to about $491, not the $499 in the table's head (computed from [2]). The BOM also
has EU and China totals: €545.80 and ¥2,891 for the 12 V robot [2].

## Building it

**Difficulty 2:** print the parts, screw in off-the-shelf servos and join the power leads with lever
connectors; the harder part is setting up a Raspberry Pi over SSH [3][7].

- **Which version:** the makers advise 5 V for a first robot and 12 V for lifting more [1][2].
- **Time (makers' figures):** about 34 hours of printing in PLA at 0.2 mm layers and 15% infill, then
  about 2 hours to assemble the base, with the arm already built [3][4].
- **Pitfalls:** the EU 12 V battery needs its own printed mount (#12) [4][8]; an EU converter link leads
  to a 3 A part, not 5 A (#6, open) [8]; the first motor mount flexed, so print `drive_motor_mount_v2`
  (#9) [4][8]; the arm shook at a P gain of 32, and LeRobot now sets 16 (#10) [6][8].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Printed parts | STL; STEP for the webcam mounts only | [3DPrintMeshes/](https://github.com/SIGRobotics-UIUC/LeKiwi/tree/main/3DPrintMeshes) | Apache-2.0 |
| Editable CAD | Fusion 360, an online share outside the repository | [Fusion share](https://a360.co/4k1P8yO) [1] | Not stated |
| BOM and guides | Markdown with buy links | [2][3][4] | Apache-2.0 |
| Simulation models | URDF; MJCF in LeKiwi-sim | [URDF/](https://github.com/SIGRobotics-UIUC/LeKiwi/tree/main/URDF), [LeKiwi-sim](https://github.com/SIGRobotics-UIUC/LeKiwi-sim) [10] | Apache-2.0; LeKiwi-sim none |
| Robot software | Python, in LeRobot | [6] | Apache-2.0 |
| Dynamixel version | Koch v1.1 arm, three XL430-W250-T wheel servos; its code is one commit in a LeRobot fork | [DynamixelLeKiwi/](https://github.com/SIGRobotics-UIUC/LeKiwi/tree/main/DynamixelLeKiwi) [9] | Apache-2.0 |
| ROS 2 stack | community packages, Jazzy to Lyrical | [lekiwi_ros2](https://github.com/adityakamath/lekiwi_ros2) [15] | Apache-2.0 |

## Strengths and limits

- **Strengths:** a maintained driver inside LeRobot and one servo type on one bus [6]; it moves in any
  direction; bought and printed parts only, openly licensed [1][2].
- **Limits:** it tips with the arm stretched forward (computed above); wheels hang on the servo shafts
  [3]; no lidar, IMU, bumper or odometry [2][6]; no published mass, payload or runtime; no fuse or stop
  switch in the parts list [2][3]; both simulation models need repair [8][10].

## What to reuse

- **Base speeds as ordinary actions.** Three velocity names beside the joint names are enough for LeRobot
  to record and run a mobile robot [6].
- **A watchdog on the robot's side of the radio link,** so a lost connection stops the wheels [6].
- **One hole grid on every plate,** 3.5 mm holes every 20 mm [1].
- **From the ROS 2 version:** Nav2's collision monitor placed after the joystick switch, so it limits a
  human driver too [14]; the lidar sector behind the robot's own camera masked out [13]; and an Apache-2.0
  [ros2_control driver for STS servos](https://github.com/adityakamath/sts_hardware_interface) [12].

## Related robots

- [SO-101](so-101.md): the arm it carries, and the leader that drives it.
- [XLeRobot](xlerobot.md) and [AlohaMini](alohamini.md): low-cost robots whose newer versions take the
  wheel load off the servo.
- [OHHO OmniBot](ohho-omnibot.md), [MOSS](moss.md) and [Haller](haller.md): other SO-101 robots, on
  mecanum wheels, on tracks, and on a differential base that is not built yet.
- [Koch v1.1](koch-v1-1.md): the arm of the Dynamixel version.

## Sources

1. [LeKiwi repository README](https://github.com/SIGRobotics-UIUC/LeKiwi), accessed 2026-12-18
2. [LeKiwi bill of materials](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md), accessed 2026-12-18
3. [LeKiwi assembly guide](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/Assembly.md), accessed 2026-12-18
4. [LeKiwi 3D printing guide](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/3DPrinting.md), accessed 2026-12-18
5. [LeKiwi URDF](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/URDF/LeKiwi.urdf), accessed 2026-12-18
6. [LeRobot 0.7.2: LeKiwi driver, host and client](https://github.com/huggingface/lerobot/tree/main/src/lerobot/robots/lekiwi), accessed 2026-12-18
7. [LeRobot LeKiwi guide](https://huggingface.co/docs/lerobot/en/lekiwi), accessed 2026-12-18
8. [LeKiwi issues and pull requests](https://github.com/SIGRobotics-UIUC/LeKiwi/issues), accessed 2026-12-18
9. [Dynamixel LeKiwi documents](https://github.com/SIGRobotics-UIUC/LeKiwi/tree/main/DynamixelLeKiwi), accessed 2026-12-18
10. [LeKiwi-sim repository](https://github.com/SIGRobotics-UIUC/LeKiwi-sim), accessed 2026-12-18
11. [Seeed Studio LeKiwi kit page](https://www.seeedstudio.com/LeKiwi-Full-Kit-12V-Verision.html), accessed 2026-12-18
12. [Kamath: Upgrading the LeKiwi into a LiDAR-equipped explorer (February 2026)](https://foxglove.dev/blog/upgrading-the-lekiwi-into-a-lidar-equipped-explorer), accessed 2026-12-18
13. [Kamath: Autonomous Navigation with LeKiwi (June 2026)](https://foxglove.dev/blog/autonomous-navigation-with-lekiwi-and-nav2), accessed 2026-12-18
14. [Kamath: Autonomous Navigation with LeKiwi, Part 2 (July 2026)](https://foxglove.dev/blog/autonomous-navigation-with-lekiwi-part-2), accessed 2026-12-18
15. [lekiwi_ros2 repository README](https://github.com/adityakamath/lekiwi_ros2), accessed 2026-12-18
16. [XLeRobot issue tracker (issue #45)](https://github.com/Vector-Wangel/XLeRobot/issues), accessed 2026-12-18
17. [LeRobot 0.7.2 docs: Bring Your Own Hardware](https://github.com/huggingface/lerobot/blob/main/docs/source/integrate_hardware.mdx), accessed 2026-12-18
