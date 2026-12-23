---
type: robot
name: Yahboom MicroROS V2 and ESP32 MicroROS car
summary: Yahboom's two ESP32-S3 teaching cars, which send lidar, IMU and odometry to a ROS 2 PC by micro-ROS over WiFi; worth reading for how each gets a 2.9 kB scan across, but the firmware is closed and only part of the code has a licence.
tags: [yahboom, esp32-s3, micro-ros, wifi, lidar, ydlidar-t-mini-plus, orbbec-ms200, laserscan, qos, mtu, differential-drive, skid-steer, ros2-humble, kit, education]
category: mobile-base
tier: B
openness: closed-reference
maker: Yahboom
year:
license: {hardware: , software: BUSL-1.1, docs: }
links: {repo: "https://github.com/YahboomTechnology/MicroROS-V2-Robot-Car", docs: "https://www.yahboom.net/study/MicroROS-V2", cad: , paper: , site: }
specs: {dof: 2, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "2 x MD520Z30 gear motors, 12 V, 1:30, with encoders", mcu: [espressif-esp32-s3, "ESP32-S3-WROOM-1U-N4R2 on Yahboom's YB-EET01-V2.0 board"], compute: "none on the robot; a PC runs ROS 2 Humble", sensors: ["YDLIDAR T-mini Plus 2D lidar", "QMI8658B IMU", "wheel encoders", "separate ESP32-S3 WiFi camera"], sim_models: ["URDF in the ROS 2 code; no Gazebo model found"], ros2: official}
cost: {type: kit, usd: 189, as_of: 2026-12-14, source: "RobotShop, MicroROS V2 basic kit page"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-11, stars: 3, active: true}
use_cases: [education, navigation, teleop]
evidence: researched
last_verified: 2026-12-14
sources:
  - {url: "https://www.yahboom.net/study/MicroROS-V2", title: "Yahboom MicroROS V2 course: pages, and the ROS 2 code 1.0.1 and factory firmware v1.1.0 it links to", accessed: 2026-12-14}
  - {url: "https://github.com/YahboomTechnology/MicroROS-V2-Robot-Car", title: "MicroROS-V2-Robot-Car repository: V2's lessons as PDFs", accessed: 2026-12-14}
  - {url: "https://github.com/YahboomTechnology/Mirco-Ros-Car_VM", title: "Mirco-Ros-Car_VM repository: the ESP32 car's lessons as PDFs", accessed: 2026-12-14}
  - {url: "https://www.yahboom.net/study/MicroROS-Board", title: "Yahboom MicroROS-Board course: pages, and the factory firmware and ROS code it links to", accessed: 2026-12-14}
  - {url: "https://github.com/micro-ROS/rmw_microxrcedds", title: "rmw_microxrcedds, humble branch: rmw_publish.c", accessed: 2026-12-14}
  - {url: "https://github.com/eProsima/Micro-XRCE-DDS-Client", title: "Micro-XRCE-DDS-Client, ros2 branch: CMakeLists.txt and write_access.c", accessed: 2026-12-14}
  - {url: "https://github.com/YahboomTechnology/520-Motor", title: "Yahboom 520-Motor repository: motor parameters", accessed: 2026-11-04}
  - {url: "https://www.robotshop.com/products/yahboom-yahboom-esp32-microros-robot-car-virtual-machine-controller-standard-version", title: "RobotShop: Yahboom ESP32 MicroROS Robot Car, Standard", accessed: 2026-12-14}
---

# Yahboom MicroROS V2 and ESP32 MicroROS car

Yahboom sells two cars that teach ROS 2 with no computer on the robot: an ESP32-S3 sends lidar, IMU and
odometry data by [micro-ROS](../software/micro-ros.md) over WiFi to a PC [1][3]. The ESP32 car came
first, then MicroROS V2. A lidar scan is too big for micro-ROS's default message, and the two cars get
round that in opposite ways. They are commercial products: read [What is open](#what-is-open) first.

## Specs

| Item | MicroROS V2 (variant in frontmatter) | ESP32 car | Source |
|---|---|---|---|
| Drive | Two driven wheels and a ball caster; DOF counts the two wheels | Four wheels, skid steer | [1][3] |
| Board | YB-EET01-V2.0, ESP32-S3-WROOM-1U-N4R2 | YB-EET01-V1.0, same module | [1][4] |
| Firmware | ESP-IDF 5.1.2, v1.1.0, built 2026-07-30 | ESP-IDF 5.1.2, v2.0.0, 2024-04-03 | [1][4] |
| Motors | MD520Z30, 12 V, 1:30; 1320 counts per wheel turn | 310 motor, 1:20; 1040 counts per wheel turn | [2][3][7] |
| Wheels, track | 67.5 mm wheels, 171 mm apart (computed from the URDF) | Not stated | [1][2] |
| Lidar | YDLIDAR T-mini Plus: 0.05 to 12 m, 4000 points/s, 6 Hz by default (6 to 12) | Orbbec MS200: 0.03 to 12 m, 4500 points/s, 10 Hz | [1][3] |
| IMU, camera | QMI8658B; a separate WiFi camera whose MJPEG stream the PC pulls | ICM42670P; in the Vision version a separate WiFi camera with its own micro-ROS link | [1][3] |
| Battery | 3S, 2200 mAh | 2S, 7.4 V, 2000 mAh | [1][3] |
| Link | WiFi, agent at UDP port 8090 | The same, or serial at 921600 baud with the same firmware | [1][3] |

## How it works

**The problem.** Both cars sort one lidar turn into 360 slots and publish a standard `LaserScan` with
360 ranges and 360 intensities. That is 720 numbers of 4 bytes, about 2.9 kB with the header (computed
from [2][4]). Micro-ROS's UDP transport carries 512 bytes by default [6]. A reliable stream can split a
larger message; a best-effort stream refuses it [5][6].

| | MicroROS V2 | ESP32 car |
|---|---|---|
| Stream | Best effort, like every topic it sends | Reliable |
| UDP transport MTU | Raised to 4096 bytes in the lesson's `colcon.meta` table | Left at 512: the set-up page changes only publisher and history counts |
| On the air | One message in about two IP packets (computed) | Pieces of at most 512 bytes that the PC acknowledges |
| Publish rate | 10 Hz timer in the lesson; expect "about 6-8 Hz", says the course | 11 Hz in the lesson, 12 Hz in the factory firmware's topic list |
| A piece is lost | The whole scan is gone and nothing reports it | The publisher waits for the acknowledgement |
| Source | [1][2] | [4] |

The lost-piece row is read from upstream's code [5][6]; no measured loss or delay is published.

- **What is thrown away.** At 6 Hz the T-mini Plus takes about 667 points a turn (4000 / 6), and 360
  slots remain. All 667 with intensities would be 5.3 kB, too big even for 4096 bytes (computed from
  [1][2]).
- **Bandwidth is not the limit:** a scan at 10 Hz is about 0.24 Mbit/s (computed from [2]). Nor must 6 to
  8 Hz mean loss, since V2's lidar turns at 6 Hz by default [1].
- **4096 is the lesson's value.** The factory firmware does not show its own, but it sends the scan best
  effort, which cannot work at 512 bytes, so it very likely uses the same [1][6].
- **Reading the lidar:** V2 takes it in at 230400 baud, with a 1024-byte ring buffer and its own task [2].
- **Keeping the link:** V2 pings the agent after 10 failed publishes, syncs its clock every 30 s and
  switches WiFi power saving off [1][2]. The lessons stop the motors 1.5 or 2 s after the last command [2].

**On the PC.** V2's code fuses wheel speed, turn rate and IMU heading in a 20 Hz EKF, maps with
gmapping, slam_toolbox or Cartographer, and drives with [Nav2](../software/nav2.md) [1].

## What it is used for

- Teaching: the courses run from Linux and ROS 2 basics to mapping, Nav2 and computer vision [1][3].
- A worked example of a lidar on a microcontroller, for people who build their own [2].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| MicroROS V2, basic kit | 189.00 | kit | 2026-12-14 | RobotShop |
| ESP32 car, Standard; Vision version | 229.00; 259.00 | retail | 2026-12-14 | RobotShop [8] |

Each has its own RobotShop page ([8] is the Standard car's), read through a summarising tool; check it.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| V2's ROS 2 code 1.0.1: bringup, EKF, Nav2, SLAM, URDF | ROS 2 | Zip linked from the course [1] | Business Source License 1.1 (BUSL-1.1); Apache-2.0 from 2029-01-01 |
| Firmware of both cars | Binary; source not published | Linked from the courses [1][4] | None stated |
| Lessons and the code printed in them | Web, PDF | [1][2][3][4] | None stated |
| The ESP32 car's ROS code | ROS 2 | Zip linked from [4] | None stated |
| V2's 3D models | STEP | Linked from the course [1] | None stated |

A plain reading, not legal advice:

- **You may** use what you learn: message sizes, stream types, rates, topic layout. Write your own
  firmware with the same settings; micro-ROS itself is Apache-2.0.
- **You may not** use V2's ROS 2 code in a competing product or hosted service before 2029-01-01, or copy
  the firmware, lessons, ESP32 car's code or 3D models, which no licence allows.

## Strengths and limits

- **Strengths:** taught step by step [1][3]; the settings that carry a scan over WiFi are published [2].
- **Wrong units:** the ESP32 car's IMU lesson sends degrees/s and g; ROS expects rad/s and m/s² [3].
- **Lessons and code differ.** V2's course shows Nav2's DWB controller at 0.35 m/s; the shipped code
  uses MPPI at 0.2 m/s [1]. One lesson sets 3 publishers and a history of 3, another 6 and 1 [2].
- **Loose ends.** The ESP32 car's bringup prepares a settings file for its IMU filter and never passes
  it. Its Nav2 asks for 0.30 m/s, but the velocity smoother stops at 0.26 m/s [3][4].
- **Calibrate your own:** V2's calibration file scales distance by 1.26 and turns by 1.07 to 1.09 [1].

## What to reuse

- V2's recipe for a plain `LaserScan` from a microcontroller: best effort, an MTU above the message size,
  a fixed number of slots, power saving off, regular clock sync [1][2]. Count lost scans on the PC.
- Leave out the intensities and 720 ranges fit in the same 2.9 kB (computed).
- One firmware for WiFi and serial, chosen in the settings [3].

## Related robots

- [Makerspet](makerspet.md): raw lidar bytes in numbered messages of about 480 bytes, decoded on the PC.
- [ROSMO](rosmo.md): raw lidar bytes in plain UDP, outside micro-ROS.
- [FastBot](fastbot.md): the lidar on a Raspberry Pi, so the scan is ordinary ROS 2 traffic.
- [linorobot2](../software/linorobot2.md): open firmware and PC software for a base like these.

## Sources

1. [Yahboom MicroROS V2 course: pages, and the ROS 2 code 1.0.1 and factory firmware v1.1.0 it links to](https://www.yahboom.net/study/MicroROS-V2), accessed 2026-12-14
2. [MicroROS-V2-Robot-Car repository: V2's lessons as PDFs](https://github.com/YahboomTechnology/MicroROS-V2-Robot-Car), accessed 2026-12-14
3. [Mirco-Ros-Car_VM repository: the ESP32 car's lessons as PDFs](https://github.com/YahboomTechnology/Mirco-Ros-Car_VM), accessed 2026-12-14
4. [Yahboom MicroROS-Board course: pages, and the factory firmware and ROS code it links to](https://www.yahboom.net/study/MicroROS-Board), accessed 2026-12-14
5. [rmw_microxrcedds, humble branch: rmw_publish.c](https://github.com/micro-ROS/rmw_microxrcedds), accessed 2026-12-14
6. [Micro-XRCE-DDS-Client, ros2 branch: CMakeLists.txt and write_access.c](https://github.com/eProsima/Micro-XRCE-DDS-Client), accessed 2026-12-14
7. [Yahboom 520-Motor repository: motor parameters](https://github.com/YahboomTechnology/520-Motor), accessed 2026-11-04
8. [RobotShop: Yahboom ESP32 MicroROS Robot Car, Standard](https://www.robotshop.com/products/yahboom-yahboom-esp32-microros-robot-car-virtual-machine-controller-standard-version), accessed 2026-12-14
