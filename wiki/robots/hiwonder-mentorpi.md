---
type: robot
name: Hiwonder MentorPi
summary: Hiwonder's small metal car for a Raspberry Pi 5 with lidar, depth camera and a choice of mecanum, Ackermann or tank chassis; ROS 2 Humble code under the MIT licence, from about $300 without the Pi.
tags: [ros2, nav2, slam, raspberry-pi, stm32, low-cost]
keywords: [hiwonder, mentorpi, mentorpi-m1, mentorpi-a1, mentorpi-t1, mecanum, ackermann, tank, rrc-lite, coin-d6, nuwa-hp60c, yolo, kit, llm]
types: [mobile-robot]
tier: B
drive: [mecanum, ackermann, tracks]
openness: software-only
maker: Hiwonder
year:
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/Hiwonder/MentorPi-ROS", docs: "https://docs.hiwonder.com/projects/MentorPi/en/latest/", cad: , paper: , site: "https://www.hiwonder.com/products/mentorpi-m1", shop: "https://www.hiwonder.com/products/mentorpi-m1"}
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: 1.2, size_mm: "212 x 171 x 147", speed_mps: , runtime_h: }
stack: {actuators: [dc-gear-motor, "4 x 310 gear motors with encoders"], mcu: [hiwonder-rrc-lite, "Hiwonder RRC Lite (STM32)"], compute: [raspberry-pi, "Raspberry Pi 5 (2 to 16 GB)"], sensors: [2d-lidar, angstrong-nuwa-hp60c, "COIN-D6 lidar", "Nuwa-HP60C depth camera, or a plain camera on two servos"], ros2: official}
models:
  - {format: [urdf], shows: robot, url: "https://github.com/Hiwonder/MentorPi-ROS/tree/MentorPi-M1/simulations/mentorpi_description/urdf", license: MIT}
cost: {type: kit, usd: 299.99, as_of: 2026-12-25, source: "https://www.hiwonder.com/products/mentorpi-m1"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-14, stars: 35, active: true}
use_cases: [education, navigation, hobby]
evidence: vendor-claim
last_verified: 2026-12-25
---

# Hiwonder MentorPi

A car a little larger than a hand for learning ROS 2 and self-driving [1]. It comes on three chassis with the same electronics: M1 on mecanum wheels, A1
steering like a car, T1 on tracks [1]. The maker puts the ROS 2 code on GitHub under the MIT licence [2], which few kit makers do, so what you learn
on it may go into your own robot.

## Specs

All figures are the maker's claims [1].

| Item | M1 with depth camera (variant in frontmatter) |
|---|---|
| Size, mass | 212 x 171 x 147 mm, 1.2 kg |
| Motors | 4 x 310 gear motors with encoders; `dof: 4` counts them |
| Battery | 7.4 V, 2200 mAh LiPo |
| Controller | RRC Lite with an STM32, under a Raspberry Pi 5 |
| Lidar, camera | COIN-D6; depth camera Nuwa-HP60C, 0.2 to 4 m, for indoors |
| ROS 2 | Humble, in a container |
| Running time, speed | Not stated |

## How it works

The [RRC Lite](../components/microcontrollers/robot-control-boards.md) turns the wheels and reads the encoders and the motion sensor; the Raspberry Pi runs ROS 2
over it. The repository has the drivers, calibration, mapping, navigation, simulation, several robots at once, object detection and examples with large
language models, each in a folder of its own [2].

## What it is used for

Lessons on mapping, navigation, traffic signs and lane following [1][2].

## Cost and BOM

| M1 kit | Without a Raspberry Pi | With a Pi 5, 4 GB | Date | Source |
|---|---|---|---|---|
| Starter | $299.99 | $489.99 | 2026-12-25 | [1] |
| Standard | $439.99 | $629.99 | 2026-12-25 | [1] |
| Advanced | $469.99 | $659.99 | 2026-12-25 | [1] |

**Lidar and depth camera are not in every kit:** compare the packing lists before you order. The page we read did not say it in its text.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS 2 code | ROS 2 | [MentorPi-ROS](https://github.com/Hiwonder/MentorPi-ROS) [2] | MIT |
| Lessons | Web | docs.hiwonder.com [2] | None stated |
| Controller, the RRC Lite | circuit diagram and program, to read | [Hiwonder's folder](../components/microcontrollers/robot-control-boards.md#hiwonders-documents) | None stated |
| Chassis | Closed | | |

## Strengths and limits

- **Strengths:** MIT code [2]; three chassis; active, last change on 2026-12-14 [2].
- **Limits:** small battery; a depth camera for indoors only [1]; wheels too small for carpet edges and grass.
- **It does not stop by itself.** When the Raspberry Pi hangs or its cable comes out, the board drives on with the last speed: [what we read in the programs](../components/microcontrollers/robot-control-boards.md#when-the-computer-falls-silent). Try it with the wheels off the floor.
- **Battery:** a LiPo pack in a toy-sized car: see [batteries](../components/power/battery.md).

## Related robots

- [Yahboom ROSMASTER X3](yahboom-rosmaster-x3.md): larger, with better sensors and no licence.
- [Waveshare UGV Rover](waveshare-ugv-rover.md): for rougher ground.
- [TurtleBot3](turtlebot3.md): the classic for ROS courses, open in hardware too.
- [Hiwonder PuppyPi](hiwonder-puppypi.md): the same maker's robot on four legs.

## Sources

1. [Hiwonder: MentorPi M1, product page with specifications and options](https://www.hiwonder.com/products/mentorpi-m1), accessed 2026-12-25
2. [MentorPi-ROS repository: LICENSE, README and last push](https://github.com/Hiwonder/MentorPi-ROS), accessed 2026-12-25
