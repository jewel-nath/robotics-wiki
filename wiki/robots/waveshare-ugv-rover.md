---
type: robot
name: Waveshare UGV Rover
summary: Waveshare's metal rover on six wheels, four of them driven, with an ESP32 for the motors, a Raspberry Pi or Jetson above it and open code for ROS 2 Humble; a sturdy ready base from about $245 for people who want to write software.
tags: [ros2, nav2, slam, raspberry-pi, esp32, low-cost]
keywords: [waveshare, ugv, ugv-rover, ugv-beast, ugv01, rover, skid-steer, json, d500-lidar, oak-d-lite, pan-tilt, jupyter, kit, jetson-orin-nano]
types: [mobile-robot]
tier: B
drive: [skid-steer]
openness: software-only
maker: Waveshare
year:
license: {hardware: , software: "Apache-2.0 (ROS 2 workspace); GPL-3.0 (Raspberry Pi program and ESP32 firmware)", docs: }
links: {repo: "https://github.com/waveshareteam/ugv_ws", docs: "https://github.com/waveshareteam/ugv_rpi", cad: , paper: , site: "https://www.waveshare.com/ugv-rover.htm", shop: "https://www.waveshare.com/ugv-rover.htm"}
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: 2.19, size_mm: "230 x 252 x 255", speed_mps: 1.3, runtime_h: }
stack: {actuators: [feetech-sts3215-12v, "4 driven wheels; the pan-tilt has ST3215 bus servos"], mcu: [espressif-esp32, "ESP32 on the driver board"], compute: [raspberry-pi, "Raspberry Pi 4B or 5 (4 GB); other kits have a Jetson Orin Nano"], sensors: [luxonis-oak-d-lite, ldrobot-ld19, "5 MP camera with 175 degrees", "ROS 2 kits: D500 lidar and OAK-D Lite depth camera"], ros2: official}
models:
  - {format: [urdf], shows: "UGV Rover, Beast and RaspRover", url: "https://github.com/waveshareteam/ugv_ws/tree/ros2-humble-develop/src/ugv_main/ugv_description/urdf", license: Apache-2.0}
  - {format: [sim], shows: Gazebo, url: "https://github.com/waveshareteam/ugv_ws/tree/ros2-humble-develop/src/ugv_main/ugv_gazebo", license: Apache-2.0}
cost: {type: kit, usd: 244.99, as_of: 2026-12-25, source: "https://www.waveshare.com/ugv-rover.htm"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-11-26, stars: 77, active: true}
use_cases: [education, navigation, teleop, hobby]
evidence: vendor-claim
last_verified: 2026-12-28
---

# Waveshare UGV Rover

A small rover with a metal body for people who want to write robot software and not to build a chassis. It exists with or without a Raspberry
Pi, with a camera on a pan-tilt, and as a ROS 2 kit with lidar and depth camera [1]. What sets it apart from most kits of its kind is that the
code of all three layers is on GitHub with a real licence [2][3][4].

## Specs

All figures are the maker's claims [1].

| Item | Value |
|---|---|
| Variant in frontmatter | With pan-tilt and Raspberry Pi |
| Size | 230.42 x 252.40 x 254.53 mm; 122.55 mm high without the pan-tilt |
| Mass | 2.19 kg; 1.87 kg without the pan-tilt |
| Wheels | Six of 80 mm, four of them driven; turns on the spot |
| Speed | 1.3 m/s at most by default |
| Battery | Three 18650 cells, **not in the kit** |
| ROS 2 | Humble |

**With an arm: UGV Rover M2** [5]. The same rover with a [RoArm-M2](waveshare-roarm-m2.md) in place of the pan-tilt: 3.1 kg, 230 x 252 x 522 mm, Raspberry Pi 4B or 5, Humble with MoveIt for the arm. Three
joints and a gripper, so the hand's tilt cannot be chosen. In the maker's drawing the shoulder stands about 209 mm over the floor and the tip reaches 519 mm from it (computed from [6]),
so the arm ends just under a table of 740 mm. It has no lidar and no depth camera; the plate has the holes for a D500 lidar. The maker warns that the 1 m circle of the table arm does not hold on the rover, and gives no load [5].

## How it works

Two computers share the work. The ESP32 on the driver board controls the motors and reads the sensors. The Raspberry Pi sees and plans, and sends
it short JSON messages over a serial line [3]. A web page from the Pi shows the camera and drives the rover [3].

The ROS 2 workspace has packages for mapping, [Nav2](../software/navigation/nav2.md), exploring by itself, [Gazebo](../software/simulation/gazebo.md)
and markers [2]. They need the lidar, and that is only in the ROS 2 kits [1].

## What it is used for

Learning Python, computer vision and ROS 2 navigation; a base to put your own things on [1][3].

## Cost and BOM

**$244.99 to $486.99** in the maker's shop on 2026-12-25 (type `kit`): with or without Raspberry Pi and pan-tilt [1]. We read the lowest price as the
version with neither. The ROS 2 kits with lidar and depth camera are products of their own; their price was not read. Cells and a charger come on top.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS 2 workspace | ROS 2 | [ugv_ws](https://github.com/waveshareteam/ugv_ws) [2] | Apache-2.0 |
| Raspberry Pi program | Python | [ugv_rpi](https://github.com/waveshareteam/ugv_rpi) [3] | GPL-3.0 |
| ESP32 firmware | Arduino C++ | [ugv_base_ros](https://github.com/waveshareteam/ugv_base_ros) [4] | GPL-3.0 |
| Chassis | CAD not found | | |

## Strengths and limits

- **Strengths:** licences that allow real use [2-4]; metal body; ROS 2 on Humble by the maker.
- **Limits:** four driven wheels scrub when it turns, so its odometry drifts, as two users report [7]; the workspace says how to start it, and little more; load and running
  time are not stated.
- **Battery:** loose 18650 cells go in by hand. Buy protected ones from a known maker, and see [batteries](../components/power/battery.md).

## What to reuse

The plain JSON line between Pi and ESP32: anybody can test the base with a terminal, and swap the upper computer without touching the firmware.

## Related robots

- [Hiwonder MentorPi](hiwonder-mentorpi.md) and [Yahboom ROSMASTER X3](yahboom-rosmaster-x3.md): the same class on mecanum wheels.
- [Waveshare RoArm-M2](waveshare-roarm-m2.md): the arm that the same maker puts on this rover.
- [Yahboom's micro-ROS cars](yahboom-microros-cars.md): ROS 2 with no computer on the car.

## Sources

1. [Waveshare: UGV Rover, product page](https://www.waveshare.com/ugv-rover.htm), accessed 2026-12-25
2. [ugv_ws repository: LICENSE, README and last push](https://github.com/waveshareteam/ugv_ws), accessed 2026-12-25
3. [ugv_rpi repository: LICENSE and README](https://github.com/waveshareteam/ugv_rpi), accessed 2026-12-25
4. [ugv_base_ros repository: licence](https://github.com/waveshareteam/ugv_base_ros), accessed 2026-12-25
5. [Waveshare: UGV Rover M2 documentation](https://docs.waveshare.com/UGV-Rover-M2), accessed 2026-12-28
6. [Waveshare: UGV Rover M2, drawing](https://files.waveshare.com/wiki/UGV-Rover-M2/Ugv_m2.pdf), accessed 2026-12-28
7. [ugv_ws issue 20: map drifts, half a turn counted as more than a whole one (July 2025)](https://github.com/waveshareteam/ugv_ws/issues/20), accessed 2026-12-28
