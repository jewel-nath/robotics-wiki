---
type: robot
name: HyperDog
summary: A 5 kg printed and carbon-fibre quadruped with 12 RC servos that uses ROS 2 and micro-ROS on an STM32, with Gazebo simulation; MIT licensed, a worked example of micro-ROS on a legged robot.
tags: [ros2, micro-ros, stm32, jetson, gazebo, 3d-printed]
keywords: [hyperdog, skoltech, quadruped, robot-dog, rds5160, pca9685, gazebo-11, foxy]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: Skoltech researchers (Nipun Weerakkodi and others)
year: 2022
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/NDHANA94/hyperdog_ros2", docs: , cad: , paper: "https://arxiv.org/abs/2209.09171", site: , shop: }
specs: {dof: 12, payload_kg: 2, reach_mm: , mass_kg: 5, size_mm: "300 x 175 x 240", speed_mps: , runtime_h: 0.83}
stack: {actuators: [pwm-servo, "12 x RDS5160 RC servos with current sensors and encoders"], mcu: ["STM32F407 Discovery board"], compute: ["NVIDIA Jetson Nano"], sensors: [imu, "current sensor per servo"], ros2: official}
models:
  - {format: [urdf, sim], shows: "robot with Gazebo 11 world", url: "https://github.com/NDHANA94/hyperdog_ros2/tree/main/hyperdog_gazebo_sim", license: MIT}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2024-09-08, stars: 148, active: false}
use_cases: [research, education, locomotion]
evidence: researched
last_verified: 2026-12-30
---

# HyperDog

An open ROS 2 quadruped from Skoltech whose microcontroller runs micro-ROS: the Jetson plans, the STM32 drives
the servos over a serial link [1][2]. It is a worked example of that split on legs, not a current build.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12, servos near the hip for low leg inertia | [2] |
| Mass, payload | 5 kg; 2 kg | [2] |
| Size | 300 x 175 x 240 mm | [2] |
| Battery, run time | 8.4 V 8.8 Ah Li-ion, about 50 minutes | [2] |
| Servos | RDS5160, up to 7 N·m and 2.5 A each, 150 g | [2] |

## How it works

Carbon-fibre upper and lower legs with a spring and TPU paw, printed body [2]. A Jetson Nano runs gait and
inverse-kinematics nodes and talks through the micro-ROS agent to the STM32, which drives the servos through a
PCA9685 and reads the IMU, encoders and current sensors [2]. The paper uses the current to notice foot contact
[2]. Gazebo 11 simulates it [1].

## What it is used for

Gait and interface research; the authors published related papers on the same platform [1]. No learned walk is
reported [2].

## Cost and BOM

Neither paper nor repository gives a parts list with prices [1][2].

## Building it

Design files for printing were not found in the software repository, so no difficulty is given [1].

## What is open

| Item | Where | Licence |
|---|---|---|
| ROS 2 packages and simulation | [hyperdog_ros2](https://github.com/NDHANA94/hyperdog_ros2) [1] | MIT |

## Strengths and limits

- **Strengths:** clear ROS 2 and micro-ROS structure; permissive [1].
- **Limits:** written for the old ROS 2 Foxy; heavy for RC servos [1][2].

## Related robots

- [Stanford Pupper v3](pupper-v3.md): a current ROS 2 quadruped with a learned walk.
- [Spot Micro](spot-micro.md): a lighter servo dog.

## Sources

1. [NDHANA94/hyperdog_ros2](https://github.com/NDHANA94/hyperdog_ros2), accessed 2026-12-30
2. [HyperDog: an open-source quadruped platform based on ROS2 and micro-ROS](https://arxiv.org/abs/2209.09171), accessed 2026-12-30
