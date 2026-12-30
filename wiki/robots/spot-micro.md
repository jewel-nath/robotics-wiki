---
type: robot
name: Spot Micro
summary: The much-copied printed 12-servo dog design, with two living software routes, the Leika firmware for ESP32-S3 with a MuJoCo twin and mike4192's ROS 1 code; the servos give no feedback.
tags: [3d-printed, esp32, raspberry-pi, ros1, mujoco, kinematics]
keywords: [spotmicro, spot-micro, leika, kdy0523, quadruped, robot-dog, mg996r, pca9685]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: KDY0523 (frame); runeharlyk (Leika); mike4192 (ROS)
year:
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/runeharlyk/SpotMicroESP32-Leika", docs: "https://github.com/runeharlyk/SpotMicroESP32-Leika/tree/master/docs", cad: "https://www.thingiverse.com/thing:3445283", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 2, size_mm: "430 x 240 x 220", speed_mps: , runtime_h: 0.5}
stack: {actuators: [towerpro-mg996r, "12 x MG996R or stronger; MG92B in the small version"], mcu: [espressif-esp32-s3, "ESP32-S3 with a PCA9685 (Leika)"], compute: [raspberry-pi, "Raspberry Pi 3B (ROS 1 version)"], sensors: [imu, "IMU optional: MPU6050, ICM-20948 or BNO055"], ros2: none}
models:
  - {format: [urdf], shows: "robot, ROS 1", url: "https://github.com/mike4192/spotMicro/tree/master/spot_micro_rviz/urdf", license: MIT}
  - {format: [mjcf], shows: "full and small version, of Leika", url: "https://github.com/runeharlyk/SpotMicroESP32-Leika/tree/master/simulation/src/resources", license: MIT}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-12-28, stars: 111, active: true}
use_cases: [hobby, education, locomotion]
evidence: researched
last_verified: 2026-12-30
---

# Spot Micro

A printed robot dog that many people have built in their own way. The frame came from KDY0523 on Thingiverse
[4]; the software is what differs. Two routes are worth a look: **Leika**, ESP32 firmware that is still
changed often [1], and **mike4192's** ROS 1 code, unchanged since 2021 [4].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12; the small version has a four-bar knee | [1] |
| Servos | MG996R at least, CLS6336HV advised; small version MG92B | [2] |
| Mass, size (full) | 2 kg, 430 x 240 x 220 mm | [2] |
| Board (Leika) | ESP32-S3 with PCA9685, optional IMU, camera and sonar | [2] |
| Battery | 2S, about 30 minutes | [2] |
| Screws | 84 M2x8, 92 M3x8, 64 M3x20 with nuts, 12 bearings | [2] |

## How it works

Leika runs ESP-IDF with a 100 Hz motion loop, trot and crawl, a web app, and stops after 500 ms without
commands [1]. The same motion code drives a MuJoCo twin and a virtual robot on a PC, and its scripts fit servo
lag and strength from a recording [3]. A learned policy is planned as corrections on top of the gait; no
trained policy is committed [3].

Its hardware log is worth reading: writing servo pulses over I2C is slow and uneven, an IMU board 6 degrees
askew made the small robot tip until it was levelled, and a sensor kept reporting old values as valid after a
power cut [5].

mike4192's version runs C++ and Python nodes under ROS Kinetic on a Raspberry Pi 3B, with a lidar for SLAM [4].

## What it is used for

Lessons in kinematics, gaits and ROS, and as a base for hobby builds [1][4].

## Cost and BOM

The builders' parts lists carry no total that we could read, so no cost is given [2][4].

## Building it

**Difficulty 3:** large prints, about 250 screws, soldering and setting each servo's zero [2].

**What two students met in a school year** with MG996R servos: printed parts that cracked, horns that did not fit and one that stripped, one servo and one servo board burnt, a gamepad that would not pair. At the end it did "not walk in a full step yet" [7]. Plan for spare prints and servos, and test one leg first.

## What is open

| Item | Where | Licence |
|---|---|---|
| Leika firmware, app, simulation | [repository](https://github.com/runeharlyk/SpotMicroESP32-Leika) [1] | MIT |
| ROS 1 code | [mike4192/spotMicro](https://github.com/mike4192/spotMicro) [4] | MIT |
| A simulator, and a learned correction on top of a scripted gait, with films of the real robot | [spot_mini_mini](https://github.com/OpenQuadruped/spot_mini_mini) [6], stopped in November 2020 | MIT |
| Frame and remixes | Thingiverse | not read |

The licences of the printed parts were not read. Check them before you sell anything.

## Strengths and limits

- **Strengths:** large community; MIT software; an honest log of hardware tests [1][5].
- **Limits:** blind servos; many screws; learned walking is not proven on the robot [2][3].

## Related robots

- [Py-Apple Dog 5](py-apple-dog.md): learned policies on a similar controller.
- [Petoi Nybble and Bittle](petoi-nybble-bittle.md): a bought kit instead of a print.

## Sources

1. [SpotMicroESP32-Leika](https://github.com/runeharlyk/SpotMicroESP32-Leika), accessed 2026-12-30
2. [Leika docs: components and assembly](https://github.com/runeharlyk/SpotMicroESP32-Leika/tree/master/docs), accessed 2026-12-30
3. [Leika simulation README](https://github.com/runeharlyk/SpotMicroESP32-Leika/blob/master/simulation/README.md), accessed 2026-12-30
4. [mike4192/spotMicro, README](https://github.com/mike4192/spotMicro), accessed 2026-12-30
5. [Leika: hardware acceptance log](https://github.com/runeharlyk/SpotMicroESP32-Leika/blob/master/docs/hardware-acceptance.md), accessed 2026-12-30
6. [spot_mini_mini, README](https://github.com/OpenQuadruped/spot_mini_mini), accessed 2026-12-31
7. [Spot Micro as a senior project, builders' diaries](https://sites.google.com/view/senior-tech-project), accessed 2026-12-31
