---
type: robot
name: AlohaMini and AlohaMini2
summary: Open two-armed mobile robot with a motorised lift on three servo-driven omni wheels, run through a LeRobot fork; AlohaMini1 (2025) carries SO-101 arms and AlohaMini2 (2026) larger AM-ARM200 arms, for about $600 and $950 in parts without leader arms. Its EDU version adds a lidar, an IMU, mapping and Nav2.
tags: [so-101, bimanual, lift, lerobot, nav2, low-cost]
keywords: [mobile-manipulator, alohamini2-edu, alohamini-framework, 3d-printed, moveit, slam, rplidar-c1, rack-and-pinion, omni-wheels, holonomic, feetech, sts3215, sts3095, am-arm200]
types: [mobile-manipulator]
tier: A
drive: [omni]
openness: full
maker: Li Yiteng and Wu Zhiyong
year: 2025
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/liyiteng/AlohaMini", docs: "https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini2/docs/assembly_guide.md", cad: "https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini2/hardware/mobile_base2", paper: , site: }
specs: {arms: 2, dof: 18, payload_kg: 1, reach_mm: 520, mass_kg: , size_mm: , speed_mps: 0.25, runtime_h: }
stack: {actuators: [feetech-sts3215-12v, feetech-sts3095-12v, feetech-sts3215, "Feetech serial-bus servos, 12 V: AlohaMini2 has 11 x STS3215 (wheels and lighter arm joints) and 7 x STS3095 (lift and heavier arm joints); AlohaMini1 has 16 x STS3215"], mcu: [waveshare-bus-servo-driver-board, "none; two Waveshare bus servo adapters (USB to serial bus)"], compute: [raspberry-pi, "Raspberry Pi 5 on the robot as host; a PC with the leader arms as client"], sensors: [usb-camera, "5 USB cameras, 720p (two enabled by default)", "servo encoders", "EDU version: Slamtec C1 lidar and a USB IMU"], ros2: official}
models:
  - {format: [urdf], shows: "AlohaMini 1, a package for ROS 1 and ROS 2", url: "https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini1/simulation/src/Aloha/urdf", license: Apache-2.0}
  - {format: [urdf], shows: AlohaMini 2 and 2 Pro, url: "https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini2/urdf", license: Apache-2.0}
  - {format: [sim], shows: Isaac Sim scenes and scripted episodes, url: "https://github.com/liyiteng/lerobot_alohamini/tree/main/alohamini_sim", license: Apache-2.0}
cost: {type: bom, usd: 950, as_of: 2026-12-18, source: "https://github.com/liyiteng/AlohaMini"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-12-27, stars: 1138, active: true}
use_cases: [teleop, imitation-learning, data-collection, research, hobby]
evidence: researched
last_verified: 2026-12-28
---

# AlohaMini and AlohaMini2

An open robot with two arms on a motorised lift, by Li Yiteng and Wu Zhiyong [1]. AlohaMini1 (2025)
carries [SO-101](so-101.md) arms, AlohaMini2 (June 2026) the authors' larger [AM-ARM200](am-arm200.md)
arms [1]. Wheels, lift and arms all turn on Feetech bus servos, with no motor driver and no custom board,
run by the authors' LeRobot fork [5][10]. It is worth studying as a whole robot on bus servos, but its
load claims need a careful reading.

## Specs

| Item | AlohaMini1 | AlohaMini2 (used in the frontmatter) | Source |
|---|---|---|---|
| Degrees of freedom | 16: base 3, lift 1, two arms of 5 joints and a gripper | 18: the same with 6-joint arms | [1][14] |
| Arm reach and payload (claims) | 40 cm, 0.3 kg | 52 cm, 1 kg | [1] |
| Drive | three 4 in [omni wheels](../components/mechanical/wheel-caster.md), each on an STS3215 (12 V, 1:345) | three 127 mm omni wheels, same servo | [3][5] |
| Base load (claim) | 10 kg | 70 kg, examined below | [1] |
| Lift | one STS3215; 0 to 60 cm; 5 kg (claim) | one STS3095, 95 kg·cm; ±0.3 m in the URDF; 30 kg (claim) | [1][2][5][9] |
| Forward speed | presets 0.15 to 0.25 m/s; 0.27 m/s at the code's wheel limit (computed) | same presets; 0.33 m/s (computed) | [10] |
| Mass in the URDF (real mass not published) | 8.4 kg | about 12.4 kg without its copied links (computed) | [8][9] |
| Cameras, 720p USB | top, front, back, two wrist | front, back, chest, two wrist | [1][2] |
| Computer and batteries | Raspberry Pi 5; two 12 V Li-ion packs | Raspberry Pi 5 (2 GB) or Jetson Orin Nano; two 12 V, 11.2 Ah packs | [1][2][3][5] |

Computed speed: 3,000 ticks/s at 4,096 ticks a turn on 50 and 63 mm wheel radius, over cos 30°, the angle
at which the two pushing wheels stand to the motion. Size and runtime are not published.

## How it works

### Mechanics and actuation

**Base.** Three wheels at 120° move it in any direction, as on [LeKiwi](lekiwi.md). The arms face the
single front wheel [6]. That is the stable side: a wheel is twice as far from the centre as the line
between two wheels.

**Wheels.** On AlohaMini2 a printed hexagonal connector, screwed to the servo's output disc, drives the
wheel from inside, and a 12 x 80 mm steel pin in a 12 x 18 x 4 mm bearing in the chassis wall holds the
outside [5][6]. So the servo shares the robot's weight with the pin. On AlohaMini1 the bearing is
optional [3][4]; without it the servo carries the wheel alone.

**Lift.** The shoulder block rolls up a printed tower on eight small bearings while the servo turns a
printed gear on a printed rack [6], 84 mm per turn on AlohaMini1 and 131 mm on AlohaMini2 [10]. A rack
does not lock by itself, and the project does not say whether the arms stay up when the power goes.

**Balance** (computed from the URDF [9], which lists no batteries or counterweight). With both arms
straight ahead, 1 kg in each and the lift at mid-height, AlohaMini2's centre of mass is about 30 mm behind
the front wheel and 370 mm up. A stop harder than about 0.8 m/s² then tips it; with empty grippers, 3.6 m/s².

### The 70 kg and 30 kg claims

The README states a base load of 70 kg and a lift capacity of 30 kg [1], with no test, speed, floor or
slope, and without saying if the load moves. The servo figures allow a check. The STS3215 stalls at
2.94 N·m and 2.7 A [13]; the fork rates it at 0.9 A and stops a sustained load at 1.8 A [10]. If torque
follows current, that is 0.98 N·m rated. The table gives the total mass, robot included, that two wheels
of 63 mm radius then push forward (computed from [10][13]). Rolling resistance is assumed, 0.03 on the
floor and 0.18 on carpet; omni rollers roll harder, so these are upper limits.

| Servo current | Forward push | Smooth hard floor, steady | Same floor, starting at 0.2 m/s² | Carpet, steady |
|---|---|---|---|---|
| 0.9 A, rated | 27 N | 92 kg | 55 kg | 15 kg |
| 1.8 A, the fork's limit | 54 N | 183 kg | 109 kg | 31 kg |
| 2.7 A, stall | 81 N | 275 kg | 164 kg | 46 kg |

- **70 kg fits** slow, steady driving at rated current on a smooth, level floor (about 82 kg with the
  robot), or a load that stands still. Nothing published supports it on carpet, on ramps or with quick
  starts, and no load rating is given for the omni wheels or the printed chassis.
- **The motors do not explain the jump from 10 kg.** AlohaMini1 has the same servos on smaller wheels and
  pushes harder, 33 N rated (computed). What changed is the chassis and the wheel mounting [5][6].
- **30 kg on the lift is above the fork's own limit.** It takes 6.1 N·m at the 20.9 mm gear, 66% of the
  STS3095's stall. The fork rates that servo at 2.2 A of a 9.8 A stall, about 10 kg, and stops a sustained
  load at 4.4 A, about 20 kg (computed from [5][10]), carriage and arms included (3.5 kg in the URDF [9]).

### Electronics and firmware

Two Waveshare adapters link the servo buses to the Pi. The left bus carries the left arm, the wheels and
the lift, the right bus the right arm [6][10]. One battery feeds both buses, the other the Pi, through a
12 V to 5 V converter [4][6]. No fuse, switch, emergency stop or battery management is described [4][6].
On AlohaMini2 all 18 servos hang on one 5.5 x 2.1 mm barrel plug; at rated current they would draw 25 A,
about 300 W (computed from [5][10]). The BOM gives no current rating for plug or pack.

### Software and control

`lerobot_alohamini` is LeRobot 0.6.1 plus the AlohaMini robot types; on 2026-12-18 it was 506 commits
behind LeRobot, then at 0.7.2 [10]. The Pi is the host and a PC with the leader arms the client; a Quest 3
can drive AlohaMini2 Pro. The host stops after 1 s without a command, obeys one controller at a time, and
stops on a servo overload after 650 ms, or 80 ms near stall. By default it opens two of the five cameras [10].

- **No autonomy in the LeRobot fork:** no lidar, IMU, bumper or cliff sensor, no ROS 2 driver, no Nav2, and wheel
  speeds are not added up into a position [5][10]. For that there is the makers' second program:
- **AlohaMini Framework** (December 2026) runs the same robots under ROS 2 Humble or Jazzy, with MoveIt for the arms [15]. The **EDU** version
  has a Slamtec C1 lidar and a USB IMU for slam_toolbox, AMCL and [Nav2](../software/navigation/nav2.md), with Nav2's collision monitor between planner and wheels [16].
  Its page is honest about the limits: Nav2 knows only the base with folded arms, the lidar looks 180° forward and so the robot does not reverse
  by itself, and mounting, base geometry and stopping distances "still require hardware validation" [16]. We found no published run on the real robot.
- **One program at a time:** either teleoperation and policies, or ROS 2, holds the motors. A recording from ROS (scan, IMU, wheel speeds) can be
  joined to an episode of the arms afterwards, by time [16].
- **Code and CAD disagree on the base.** The code puts the wheels 125 mm (AlohaMini1, LeKiwi's figure) and
  195 mm (AlohaMini2) from the centre, the URDFs 179 and 153 mm [8][9][10]. If the URDFs are right, the
  robots turn at 70% and 127% of the commanded rate. Measure yours and correct `model_specs.py`.

### Simulation

- **AlohaMini1:** a ROS package with RViz for ROS 1 and ROS 2, Gazebo for ROS 1 only [8]. All 13 moving
  joints have limits of zero: PyBullet freezes them, MuJoCo leaves them free (issue 20) [8][11].
- **AlohaMini2:** the URDF adds up to 75.5 kg, because three body cameras and three wheel links each carry
  a 10.1 kg copy of base and carriage. The wheels are fixed; the base slides on virtual joints [9]. The visual
  and collision meshes of both arm bases have a wrong path, so correct it before loading (seen 2026-12-24) [9].
- **Isaac Sim:** the fork builds a scene from a phone video of a room and scripts episodes in it [10].

## What it is used for

- Teleoperation, and recording for imitation learning with [LeRobot](../robot-learning/frameworks/lerobot.md)
  [10]; an example fine-tunes Pi-0.5 [14].
- Running AM-ARM200 arms in LeRobot, with one extra option, `--arm_profile am-follower-6dof` [10].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| AlohaMini1, self-printed, no leader arms | about 600 | BOM | read 2026-12-18 | [2] |
| AlohaMini2, main parts, no leader arms | about 950 | BOM | read 2026-12-18 | [1] |
| AlohaMini2, full list with leader arms | about 1,097 stated; its lines add up to about 1,210 | BOM | read 2026-12-18 | [5] |

The gap is in the mobile base: $344 stated, $441 added up [5]. Filament (5 to 6 kg) is extra [1][5]. Most
of the money is seven STS3095 at $50.37, eleven STS3215 at $15.97 and three omni wheels at $40 [5]. The
same battery costs $16, $32.99 or $43 in the project's lists [2][3][5]. Kits are sold on Taobao [1].

## Building it

**Difficulty 3:** large prints, epoxy joints and 18 servo IDs to set, but no custom electronics. The
authors claim about 60 and 120 minutes, with the arms already built [1][2].

- **Printing:** AlohaMini2 fits a Bambu P2S; use 6 walls on load-bearing parts, and metal pins, since the
  guide warns that printed ones are much weaker [7]. AlohaMini1 needs a 385 x 345 x 64 mm print space [3].
- **Raise the wheels for the first drive test.** The guide uses `examples/debug/wheels.py` [6], whose
  `stop()` fails without a message, so Ctrl+C can leave the base moving. The pull request that reported it
  (10) was closed unmerged [10][12].
- **Files, cables, WiFi:** two folders named in the BOM do not exist; use `mobile_base2/` and the AM-ARM
  repository [1][5]. The guide advises a 140 cm wheel-to-lift cable, the BOM lists 90 cm [5][6].
  Teleoperation can halt when WiFi replies take over 200 ms (pull request 11, open) [12].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| AlohaMini2 base and lift | STEP and STL per part, no full assembly | [mobile_base2/](https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini2/hardware/mobile_base2) | Apache-2.0 |
| AlohaMini1 | STEP and STL per part, STEP assembly | [AlohaMini1/hardware/](https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini1/hardware) | Apache-2.0 |
| AlohaMini2's arms | separate repository | [AM-ARM](https://github.com/liyiteng/AM-ARM) | see [AM-ARM200](am-arm200.md) |
| BOM and guides; models | Markdown; URDF with meshes | [5][6][7]; [8][9] | Apache-2.0; AlohaMini1's ROS package says BSD |
| Software | Python | [lerobot_alohamini](https://github.com/liyiteng/lerobot_alohamini) | Apache-2.0 |
| ROS 2, navigation, simulation, policies | Python, ROS 2 | [alohamini-framework](https://github.com/AlohaMini/alohamini-framework) [15] | Apache-2.0 |
| Pro versions: metal parts, STS3250 servos on the 2 Pro | URDF of the 2 Pro only | [9] | No CAD published |

## Strengths and limits

- **Strengths:** a whole two-armed robot in open files [1]; one servo family throughout; prints on a
  consumer machine [7]; a maintained fork with a watchdog and overload stops [10].
- **Limits:** untested load claims [1]; a weak drive on carpet; no obstacle sensing outside the EDU version, and no emergency stop;
  models that need repair before simulation [8][9]; a fork that trails LeRobot [10].

## What to reuse

- A pin and bearing on the wheel's outer side, so a small servo does not carry the load alone [6].
- Tapered wedges that lock a tower's foot into a chassis printed in three glued segments [6].
- A separate battery for the computer [6], and overload stops timed for each servo type [10].
- A warning: keep wheel radius and wheel circle in one file that code and URDF both read.

## Related robots

- [SO-101](so-101.md) and [AM-ARM200](am-arm200.md), its arms; [LeKiwi](lekiwi.md), whose three-wheel
  servo base and split between robot and PC it follows [3][5]; [XLeRobot](xlerobot.md), without a lift.
- Other lifts: [Nori A3](nori-a3.md) and [robots on a lifting column](reference-lift-column-robots.md).

## Sources

1. [AlohaMini repository and README (AlohaMini2)](https://github.com/liyiteng/AlohaMini), accessed 2026-12-18
2. [AlohaMini1 README](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini1/README.md), accessed 2026-12-18
3. [AlohaMini1 bill of materials](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini1/docs/BOM.md), accessed 2026-12-18
4. [AlohaMini1 assembly guide](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini1/docs/hardware_assembly.md), accessed 2026-12-18
5. [AlohaMini2 bill of materials](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini2/docs/BOM.md), accessed 2026-12-18
6. [AlohaMini2 assembly guide, with photos](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini2/docs/assembly_guide.md), accessed 2026-12-18
7. [AlohaMini2 print guide](https://github.com/liyiteng/AlohaMini/blob/main/AlohaMini2/docs/print_guide.md), accessed 2026-11-05
8. [AlohaMini1 simulation package and URDF](https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini1/simulation), accessed 2026-12-18
9. [AlohaMini2 and AlohaMini2 Pro URDFs](https://github.com/liyiteng/AlohaMini/tree/main/AlohaMini2/urdf), accessed 2026-12-18 and 2026-12-24
10. [lerobot_alohamini, the LeRobot fork (docs, robot classes, debug scripts)](https://github.com/liyiteng/lerobot_alohamini), accessed 2026-12-18
11. [AlohaMini issue tracker](https://github.com/liyiteng/AlohaMini/issues), accessed 2026-12-18
12. [lerobot_alohamini pull requests](https://github.com/liyiteng/lerobot_alohamini/pulls), accessed 2026-12-18
13. [XLeRobot-Pro servo limits, quoting the STS3215 datasheet](https://github.com/Minko82/xlerobot-pro/blob/main/src/xlerobot_pro/firmware_limits.py), accessed 2026-12-18
14. [Pi-0.5 on AlohaMini, fine-tuning example](https://github.com/liyiteng/AlohaMini/tree/main/examples/pi0.5_openpi), accessed 2026-12-18
15. [AlohaMini Framework: ROS 2, MoveIt and Gazebo](https://github.com/AlohaMini/alohamini-framework/blob/main/docs/ros2.md), accessed 2026-12-28
16. [AlohaMini Framework: AlohaMini2 EDU, sensors, mapping and navigation](https://github.com/AlohaMini/alohamini-framework/blob/main/docs/ros2-navigation.md), accessed 2026-12-28
