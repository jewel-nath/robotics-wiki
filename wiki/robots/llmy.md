---
type: robot
name: LLMy
summary: Fully printed mobile manipulator with two hub motors, an arm on Feetech servos, a lidar and a depth camera, all under ROS 2 Jazzy with Nav2 and MoveIt. Open under the MIT licence, about $530 to $830 without the computer and the wheel motors.
tags: [ros2, nav2, slam, moveit, low-cost, 3d-printed]
keywords: [llmy, cristi-dragomir, axon, rp2350, mobile-manipulator, differential-drive, ddsm210, hub-motor, st3215, rplidar-c1, usb-c-power-bank, mcp, gazebo, jazzy]
types: [mobile-manipulator]
tier: B
drive: [differential]
openness: full
maker: Cristi Dragomir
year: 2026
license: {hardware: MIT, software: MIT, docs: MIT}
links: {repo: "https://github.com/cristidragomir97/LLMy", docs: "https://github.com/cristidragomir97/LLMy/blob/main/docs/bom.md", cad: , paper: , site: }
specs: {arms: 1, dof: 8, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [waveshare-ddsm210, feetech-sts3215-12v, "2 x Waveshare DDSM210 hub motors; 7 Feetech ST3215 bus servos in arm and head"], mcu: "Axon, the maker's own RP2350 board: USB to servo bus, wheel motors, lidar, RS485, CAN and I2C", compute: "any small computer below 65 to 75 W", sensors: [slamtec-rplidar, realsense-d400, "Slamtec C1 lidar", "RGB-D head camera, such as a RealSense D435i", "USB wrist camera", "ICM-20948 IMU"], ros2: official}
models:
  - {format: [urdf], shows: "robot; masses are CAD defaults, 17.4 kg in all", url: "https://github.com/cristidragomir97/LLMy/tree/main/ros/src/llmy_description/urdf", license: MIT}
  - {format: [sim], shows: Gazebo Harmonic, url: "https://github.com/cristidragomir97/LLMy/tree/main/ros/src/llmy_gazebo", license: MIT}
cost: {type: bom, usd: 527, as_of: 2026-12-28, source: "https://github.com/cristidragomir97/LLMy/blob/main/docs/bom.md"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-04-27, stars: 34, active: false}
use_cases: [research, navigation, manipulation, hobby]
evidence: researched
last_verified: 2026-12-28
---

# LLMy

One maker's answer to "a mobile manipulator that I can print": two [hub motors](../components/motors/waveshare-ddsm115.md) for the wheels, bus servos for arm and head, a USB-C power bank, and ROS 2 from the motors to the planner [1]. No commit since April 2026, so take it as a
design to read, not as a kit with support.

## How it works

**One small board for every bus.** Axon, an RP2350, shows up on the computer as one USB device with several serial ports: servos, wheel motors, lidar, and RS485, CAN and I2C besides. Each keeps its own name under `/dev` [1]. That
replaces four USB adapters and their loose plugs.

**ros2_control in the middle.** Nav2, MoveIt, the gamepad and an MCP server for language models all speak to the same controllers. The same start files run Gazebo or the robot [1]. Packages for the servo group and for the wheel motors are separate, so each can be used alone [1].

**Power from a bank.** A 145 W USB-C power bank feeds two USB-PD triggers set to 12 V [1][2]. The bank brings its own protection and charger.

## What it is used for

Trying ROS 2 on a whole robot, and letting a language model give it tasks through MCP [1].

## Cost and BOM

$325 for the base platform and $527 and more with a depth camera (type `bom`), without the computer [2]. **The two wheel motors are missing from that list** though the README names them [1][2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| All packages, URDF, parts list | ROS 2 Jazzy | [LLMy](https://github.com/cristidragomir97/LLMy) [1] | MIT |
| Axon board | RP2350 board and firmware | [axon](https://github.com/cristidragomir97/axon) | not read |

## Strengths and limits

- **Strengths:** a permissive licence for everything; navigation and arm in one set of packages; tidy wiring.
- **Limits:** no recording or policies in the packages [1]; masses in the model are CAD defaults [1], so do not compute tipping from it; idle since April 2026.

## Related robots

- [Innate MARS](innate-mars.md): the same wheel motors, sold as a product.
- [LeKiwi](lekiwi.md) and [XLeRobot](xlerobot.md): made for learning, without navigation.
- [OHHO OmniBot](ohho-omnibot.md): the same software idea on mecanum wheels.

## Sources

1. [LLMy repository: README, packages, URDF](https://github.com/cristidragomir97/LLMy), accessed 2026-12-28
2. [LLMy: bill of materials](https://github.com/cristidragomir97/LLMy/blob/main/docs/bom.md), accessed 2026-12-28
