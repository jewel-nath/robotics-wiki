---
type: robot
name: ROSMO
summary: A 100 x 80 mm teaching robot whose circuit board is also its chassis, with N20 motors and an ESP32-S3 on micro-ROS over WiFi; it needs no soldering or 3D printer and is clearly licensed, but it comes with no ROS 2 model or settings of its own.
tags: [esp32-s3, micro-ros, wifi, n20, skid-steer, pcb-chassis, kicad, lidar, ld19, udp, linorobot2, microblocks, education]
category: mobile-base
tier: B
openness: full
maker: rosmo-robot project
year:
license: {hardware: CERN-OHL-S-2.0, software: Apache-2.0, docs: CC-BY-4.0}
links: {repo: "https://github.com/rosmo-robot/rosmo", docs: "https://rosmo-robot.github.io", cad: "https://github.com/rosmo-robot/rosmo", paper: , site: "https://rosmo-robot.github.io"}
specs: {dof: 4, payload_kg: , reach_mm: , mass_kg: , size_mm: "100 x 80 (circuit board)", speed_mps: 0.22, runtime_h: }
stack: {actuators: "4 x N20 gear motors with encoders, 6 V, 150 rpm (2 in the smaller version)", mcu: [espressif-esp32-s3, "ESP32-S3 dev board, PlatformIO board esp32-s3-devkitc-1"], compute: "none on the robot; a PC runs ROS 2", sensors: ["LD19 2D lidar (optional)", "wheel encoders", "battery voltage"], sim_models: [], ros2: community}
cost: {type: bom, usd: 80, as_of: 2026-12-14, source: "https://rosmo-robot.github.io"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2024-06-16, stars: 5, active: false}
use_cases: [education, hobby]
evidence: researched
last_verified: 2026-12-14
sources:
  - {url: "https://github.com/rosmo-robot/rosmo-firmware", title: "rosmo-firmware repository: config.h, platformio.ini, lidar code", accessed: 2026-12-14}
  - {url: "https://github.com/rosmo-robot/rosmo", title: "rosmo hardware repository: board, BOM, Gerbers, schematic", accessed: 2026-12-14}
  - {url: "https://rosmo-robot.github.io", title: "ROSMO docs site: parts list, build guide, software, lessons", accessed: 2026-12-14}
  - {url: "https://github.com/hippo5329/linorobot2", title: "hippo5329's linorobot2 fork, jazzy branch: lidar launch file and install script", accessed: 2026-12-14}
  - {url: "https://github.com/MOGI-ROS/Week-7-8-ROS2-Navigation", title: "BME MOGI-ROS course, weeks 7 and 8: ROS 2 navigation", accessed: 2026-12-14}
---

# ROSMO

ROSMO is a small teaching robot whose circuit board is also its chassis. The motors, an ESP32-S3 dev
board and a power bank go on it without soldering or a 3D printer [2][3], and it talks micro-ROS over
WiFi to a PC [1]. The board and the clear licences are worth a builder's time. The ROS 2 side is not
finished: the current repositories hold no robot model, Nav2 or SLAM settings for it.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | The four-motor version, as the firmware is set | [1] |
| Size | 100 x 80 mm circuit board (maker's figure) | [3] |
| Drive | Two or four motors; the firmware is set to four-wheel skid steer; DOF counts the four driven wheels | [1][3] |
| Motors | N20 gear motors with encoders, 6 V and 150 rpm (site's figures), supplied with 5 V | [1][3] |
| Encoder counts | 1050 per wheel turn: 7 per motor turn x 150 gear ratio | [1] |
| Wheels, track | 40 mm wheels, 105 mm apart (firmware settings) | [1] |
| Speed | 0.22 m/s: the firmware's cap of 106 rpm (150 rpm x 5/6 V x 0.85) on 40 mm wheels (computed from [1]) | [1] |
| Motor drivers | Four L9110S, one per motor, about $0.17 each | [2] |
| Controller | ESP32-S3 dev board; the site recommends Olimex's ESP32-S3-DevKit-Lipo | [1][3] |
| Lidar | LD19 (D300), optional | [3] |
| Power | USB power bank, 2 A | [3] |

## How it works

**Board.** It carries the four motor drivers, six-pin ZH sockets for the motors and encoders, a Qwiic
socket, a mikroBUS footprint and pin headers [2]. The battery sits between two circuit boards [3].

**Firmware.** ROSMO's own part is a `config.h` for [linorobot2](../software/linorobot2.md)'s micro-ROS
firmware, taken through hippo5329's fork and built with PlatformIO [1]. ROS messages go over WiFi to an
agent on the PC at UDP port 8888. Updates over the air and a log over UDP are switched on [1][3].

**The lidar goes around micro-ROS.** The ESP32-S3 reads the LD19 at 230400 baud and copies its raw bytes
into plain UDP datagrams to port 8889 on the PC [1]. There the lidar's ROS 2 driver, `ldlidar_stl_ros2`
in its `udp_server` mode, decodes them and publishes `/scan` [4].

- **For it:** at most 23 kB/s can come out of the lidar (230400 baud at 10 bits a byte, computed from
  [1]), so the robot sends every byte and bins nothing, and [micro-ROS](../software/micro-ros.md)'s
  message size limit does not matter.
- **Against it:** nothing repairs lost or reordered datagrams; a note in the code leaves TCP for later
  [1]. The scan is stamped when it reaches the PC, so WiFi jitter gets into its timing (read from the
  code, not measured) [4].

**On the PC.** ROSMO uses hippo5329's linorobot2 on ROS 2 Jazzy, in a Docker image with a desktop [3][4].
The site's own status is that the wheels spin and the encoders work but are "not fully tested yet" [3].

## What it is used for

- Teaching in steps: drive straight, read the encoders, draw with a marker, follow a line, then the
  IMU, the camera, ROS 2 and mapping a room with a lidar [3].
- MicroBlocks or MicroPython in place of ROS 2 for beginners, but without the lidar: the site marks it
  "Never" for both [3].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Two-motor version, without the lidar | about 50 | the site's estimate | read 2026-12-14 | [3] |
| Four-motor version, without the lidar | about 80 | the site's estimate | read 2026-12-14 | [3] |
| Of which: board about 12, motors 16 to 32, ESP32-S3 board 6 to 12, power bank about 9 | | the site's estimates | read 2026-12-14 | [3] |

The site planned sales for early 2025 and still points to a waiting list on Tindie [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Board, which is the chassis | KiCad, EasyEDA, Gerbers, BOM, schematic PDF | [rosmo](https://github.com/rosmo-robot/rosmo) [2] | CERN-OHL-S-2.0 |
| Firmware | PlatformIO, C++ | [rosmo-firmware](https://github.com/rosmo-robot/rosmo-firmware) [1] | Apache-2.0 |
| Build guide, parts list, lessons | Markdown | [docs site](https://rosmo-robot.github.io) [3] | CC-BY-4.0; the MIT file in its repository covers only the web theme |
| PC software | ROS 2 | [hippo5329/linorobot2](https://github.com/hippo5329/linorobot2) [4] | Not checked for this fork |
| ROS 2 course | ROS 2, Gazebo | [MOGI-ROS](https://github.com/MOGI-ROS/Week-7-8-ROS2-Navigation) [5] | Apache-2.0 |

## Strengths and limits

- **Strengths:** an open board with fabrication files [2]; no printer and no soldering iron [3]; one
  clear licence for each kind of work [1][2][3]; docs still edited in November 2026 [3].
- **Pins used twice.** In `config.h`, pin 8 is I2C data and a motor 3 input, pin 9 is the I2C clock and a
  motor 1 encoder, and pin 1 is battery sensing and a motor 4 input. The lidar is put on serial port 4,
  but the [ESP32-S3](../parts/mcu/espressif-esp32-s3.md) has ports 0 to 2 (read, not tested) [1].
- **Nothing of its own in ROS 2.** None of the current repositories has a URDF, or Nav2 or SLAM
  settings, and the `rosmo` branches that the lessons tell students to clone do not exist (checked
  2026-12-14) [3].
- **Gaps in the firmware.** No IMU is enabled. The lidar's speed pin is defined but its set-up is
  commented out, so the scan rate is not controlled. The repository's own `rosmo.cpp` is an empty stub;
  the program that runs is upstream's [1].
- **The course is about another robot:** an unchanged copy of the MOGI-ROS course, which drives a
  simulated robot with a 0.3 m track in Gazebo [5].
- The board's repository has not changed since 2024-06-16, the firmware's since 2025-09-22 [1][2].

## What to reuse

- The board as the chassis, with sockets for motors and encoders, so a class needs no workshop [2][3].
- A licence for each kind of work: CERN-OHL-S for the board, Apache-2.0 for the firmware, CC-BY for the
  lessons [1][2][3].
- Updates and logs over WiFi, so an assembled robot needs no cable [1].

## Related robots

- [Makerspet](makerspet.md): also sends raw lidar bytes, but inside micro-ROS messages that are numbered
  and time-stamped on the robot.
- [Yahboom's micro-ROS cars](yahboom-microros-cars.md): build a `LaserScan` on the ESP32-S3 and send that.
- [FastBot](fastbot.md): a small teaching robot with a Raspberry Pi on board.
- [linorobot2](../software/linorobot2.md): the firmware and PC software underneath.

## Sources

1. [rosmo-firmware repository: config.h, platformio.ini, lidar code](https://github.com/rosmo-robot/rosmo-firmware), accessed 2026-12-14
2. [rosmo hardware repository: board, BOM, Gerbers, schematic](https://github.com/rosmo-robot/rosmo), accessed 2026-12-14
3. [ROSMO docs site: parts list, build guide, software, lessons](https://rosmo-robot.github.io), accessed 2026-12-14
4. [hippo5329's linorobot2 fork, jazzy branch: lidar launch file and install script](https://github.com/hippo5329/linorobot2), accessed 2026-12-14
5. [BME MOGI-ROS course, weeks 7 and 8: ROS 2 navigation](https://github.com/MOGI-ROS/Week-7-8-ROS2-Navigation), accessed 2026-12-14
