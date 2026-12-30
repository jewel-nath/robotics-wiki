---
type: robot
name: Orion
summary: Printed quadruped of about 2.8 kg on 12 hobby servos with bearings in every joint, a Jetson and own circuit boards, that maps rooms and drives to a point; good ideas for the body, no licence file.
tags: [ros2, jetson, 3d-printed, lidar, isaac-sim]
keywords: [orion, quadruped, robot-dog, stm32f401, pca9685, bno055, rplidar-a1, silicone-feet, four-bar, freertos, isaac-ros]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: AshishA26 (one builder)
year: 2026
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/AshishA26/Orion-Quadruped", docs: , cad: "https://github.com/AshishA26/Orion-Quadruped/tree/master/models", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 2.8, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [pwm-servo, "12 PWM servos of 270 degrees, type not stated"], mcu: "STM32F401 with FreeRTOS", compute: ["NVIDIA Jetson Orin Nano"], sensors: [imu, "BNO055", "RPLIDAR A1M8", "two CSI cameras"], ros2: official}
models:
  - {format: [urdf], shows: robot, url: "https://github.com/AshishA26/Orion-Quadruped/tree/master/urdf", license: none}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-09-03, stars: 329, active: true}
use_cases: [navigation, hobby, education]
evidence: researched
last_verified: 2026-12-31
---

# Orion

A dog that one person designed, built and programmed in eight months [1]. It walks by formula and is made for seeing and finding its way: lidar maps, navigation to a point, depth
from two cameras, and hand signs [1].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 PWM servos through a PCA9685; they report nothing back | [1] |
| Mass | 2.8 kg, added up from the simulation model, not a weighing | [2] |
| Boards | own control board (STM32F401, BNO055) and power board | [1] |
| Computer, sensors | Jetson Orin Nano; RPLIDAR A1M8, two cameras | [1] |

## How it works

The microcontroller computes legs and gait and balances with the motion sensor; the Jetson runs ROS 2 and sends commands over a serial line [1]. Training in Isaac Lab is prepared for "potential"
use on the robot, so no learned walk is shown [3].

## What is open

CAD in SolidWorks, STL and 3MF, circuit boards in KiCad, firmware and ROS 2 packages are in the repository [1]. **There is no licence file:** read it, and ask before you use a part.

## What to reuse

Ideas, not files:

- **A rail for one leg:** the leg slides up and down with weights, so that strength and gait are tested before the body exists [4].
- **A lid held by magnets,** so that one reaches the electronics without a tool [1].
- **Feet of silicone,** cast in a printed mould of two halves [4].
- **A bearing in every joint** [1].

## Strengths and limits

- **Strengths:** the most complete perception on a small home-built dog that we read; clear documents [1].
- **Limits:** blind servos of unknown type, no licence, no parts list with prices.

## Related robots

- [Spot Micro](spot-micro.md): the same class, built by many.
- [mcdog](mcdog.md): joints that report, and a learned walk.

## Sources

1. [Orion-Quadruped, README](https://github.com/AshishA26/Orion-Quadruped), accessed 2026-12-31
2. [Orion: robot descriptions](https://github.com/AshishA26/Orion-Quadruped/tree/master/urdf), accessed 2026-12-31
3. [Orion: reinforcement learning](https://github.com/AshishA26/Orion-Quadruped/tree/master/Software/reinforcement-learning), accessed 2026-12-31
4. [Orion: CAD models](https://github.com/AshishA26/Orion-Quadruped/tree/master/models), accessed 2026-12-31
