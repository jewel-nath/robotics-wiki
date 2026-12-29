---
type: robot
name: Yahboom ROSMASTER X3
summary: Yahboom's metal car on mecanum wheels with an RPLIDAR A1 and a depth camera, for a Raspberry Pi 5 or a Jetson; good parts and long courses for ROS 2 on wheels that drive sideways, but no licence on the code.
tags: [ros2, slam, lidar, depth-vision, raspberry-pi, jetson]
keywords: [yahboom, rosmaster, rosmaster-x3, mecanum, omnidirectional, rplidar-a1, astra-pro-plus, orbbec, voice, kit, ros1, humble, foxy]
types: [mobile-robot]
tier: B
drive: [mecanum]
openness: closed-reference
maker: Yahboom
year:
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/YahboomTechnology/ROSMASTERX3", docs: "https://github.com/YahboomTechnology/ROSMASTERX3", cad: , paper: , site: "https://www.yahboom.store/products/rosmaster-x3", shop: "https://www.yahboom.store/products/rosmaster-x3"}
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: 3.2, size_mm: , speed_mps: , runtime_h: 1.5}
stack: {actuators: [dc-gear-motor, "4 x 520 gear motors with encoders"], mcu: [yahboom-ros-control-board-v4, "Yahboom ROS robot expansion board"], compute: [raspberry-pi-5-8gb, "Raspberry Pi 5 (8 GB), or Jetson Nano, Orin Nano or Orin NX"], sensors: [slamtec-rplidar-a1m8, "RPLIDAR A1 (S2L in the largest kit)", "Orbbec Astra Pro Plus depth camera"], ros2: official}
models: []
cost: {type: kit, usd: 659, as_of: 2026-12-25, source: "https://www.yahboom.store/products/rosmaster-x3"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-06-11, stars: 105, active: false}
use_cases: [education, navigation, research]
evidence: vendor-claim
last_verified: 2026-12-25
---

# Yahboom ROSMASTER X3

A car for ROS lessons with the sensors of a research robot: lidar, depth camera and four wheels that let it drive sideways [1]. It is bought for the
finished hardware and the courses. The code comes with it, but no licence says what you may do with it [2].

## Specs

| Item | Value | Source |
|---|---|---|
| Mass | 3.2 to 4.6 kg, by version (maker's claim); the frontmatter has the lightest | [1] |
| Motors | 4 x 520 gear motors with encoders; `dof: 4` counts them | [1] |
| Battery | 12.6 V, 6000 mAh; 1.5 h with a Raspberry Pi 5, 1 h with a Jetson Orin (maker's claims) | [1] |
| Lidar, camera | RPLIDAR A1 and Astra Pro Plus; the Ultimate kit has the RPLIDAR S2L | [1] |
| ROS | ROS 1 Melodic; ROS 2 Foxy and Humble | [1] |
| Size, speed, load | Not found as text or on the drawings we opened | |

## How it works

Rollers on a mecanum wheel stand at 45 degrees, so four motors at the right speeds push the car in any direction; the
[guide to bases](../guides/choose-a-base-and-its-motors.md) explains it. Yahboom's control board drives the motors and passes their encoders on to the
computer. On top run mapping, navigation, following and voice commands from the maker's packages [1][2].

## What it is used for

Courses: 103 video lessons by the maker's count, for ROS 1 and ROS 2, mostly in Chinese with English subtitles, says a buyer [1].

## Cost and BOM

| Kit, Raspberry Pi 5 version | Price (USD) | Date | Source |
|---|---|---|---|
| Standard-without | 659 | 2026-12-25 | [1] |
| Standard-with | 989 | 2026-12-25 | [1] |

The shop does not explain "with" and "without" in words. From the difference of $330 we read it as with and without the computer: ask before you order.
Most Jetson versions were sold out.

## Building it

Hand tools. One buyer needed about 14 hours and 42 minutes for the largest version, with breaks [1].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Lessons, assembly steps | PDF | [ROSMASTERX3](https://github.com/YahboomTechnology/ROSMASTERX3) [2] | None stated |
| ROS code | Behind a download link in the same place [2]; not opened | | None found |

Yahboom calls the code open source. Without a licence you may read it and learn, but not pass it on or build a product on it.

## Strengths and limits

- **Strengths:** a real lidar and depth camera [1]; metal body; long courses.
- **It may drive on when its computer hangs.** The older program of its control board has no time limit for the last order: [what we read in it, and how to add a guard](../components/microcontrollers/robot-control-boards.md#when-the-computer-falls-silent). Try it with the wheels off the floor.
- **Limits:** no licence [2]; mecanum wheels slip, so trust the lidar more than the wheels; the maker told a customer that it has no plan for another ROS 2
  version [1].
- **Battery:** a 6000 mAh pack in a robot that children use: charge it only with its own charger, and stay near it.

## Related robots

- [Hiwonder MentorPi](hiwonder-mentorpi.md): smaller, cheaper, the same wheels, and code under MIT.
- [ROSMASTER M3 Pro](yahboom-rosmaster-m3-pro.md): the larger one with an arm.
- [Yahboom's micro-ROS cars](yahboom-microros-cars.md): the same maker's cheap cars.
- [Waveshare UGV Rover](waveshare-ugv-rover.md): plain wheels and licensed code.

## Sources

1. [Yahboom: ROSMASTER X3, shop page with specifications, options and reviews](https://www.yahboom.store/products/rosmaster-x3), accessed 2026-12-25
2. [ROSMASTERX3 repository: contents, no licence file, last push](https://github.com/YahboomTechnology/ROSMASTERX3), accessed 2026-12-25
