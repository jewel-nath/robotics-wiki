---
type: robot
name: OpenRoboticDog
summary: A 1.5 kg printed quadruped on 12 STS3215 servos whose RL fork walks with a learned policy on a Raspberry Pi 5 and publishes some of the best measurements of this servo in a leg; the fork and the design repository have no licence file.
tags: [sim-to-real, mujoco, raspberry-pi, 3d-printed, low-cost]
keywords: [openroboticdog, quadruped, robot-dog, sts3215, mujoco-playground, brax, bno055]
types: [robot-dog]
tier: A
drive: [legs]
openness: partial
maker: Mathias Garcia (design); HR Robotics, a high-school club (learning)
year: 2025
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/garciamathias/OpenRoboticDog", docs: "https://github.com/jounw/OpenRoboticDog-RL/tree/main/rl", cad: "https://github.com/garciamathias/OpenRoboticDog/tree/main/Fusion360", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 1.497, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [feetech-sts3215-12v, "12 x STS3215, front and rear legs on two serial ports"], mcu: , compute: [raspberry-pi, "Raspberry Pi 5 with a Waveshare bus servo driver HAT (A)"], sensors: [imu, "BNO055 IMU"], ros2: none}
models:
  - {format: [mjcf], shows: "robot, of the RL fork", url: "https://github.com/jounw/OpenRoboticDog-RL/tree/main/rl/sim/assets/openroboticdog", license: none}
cost: {type: bom, usd: 241, as_of: 2026-12-30, source: "https://github.com/garciamathias/OpenRoboticDog"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2025-04-29, stars: 19, active: false}
use_cases: [reinforcement-learning, locomotion, hobby, education]
evidence: researched
last_verified: 2026-12-30
---

# OpenRoboticDog

A twelve-joint printed dog: the body is Mathias Garcia's design, and a robotics club at a Korean high school
added a learned walking policy in a fork, with careful measurements of the servo [1][2]. A builder gets
the numbers that are usually missing. It is not a kit.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12: hip, thigh, calf | [2][3] |
| Servos | STS3215, 12 V, two serial ports at 1 Mbit/s | [3] |
| Computer, IMU | Raspberry Pi 5, BNO055 on I2C | [2][3] |
| Power | 3S LiPo 2,200 mAh with inline fuse | [3] |
| Mass | 1.497 kg with battery | [3] |

## How it works

### Mechanics and actuation

Printed body and legs; the design repository gives about 500 g of PLA and 80 M3 screws [1].

### Software and control

Trained in [MuJoCo Playground](../robot-learning/frameworks/mujoco-playground.md) with Brax PPO, 281.8 million
steps in 2 h 16 min on one rented GPU [2]. The policy has 45 inputs, 12 outputs and runs at 50 Hz, with a
low-pass filter on the actions both in training and on the robot [4]. On the robot thighs and calves can run
in PWM mode with the position loop on the Pi, while hips stay in position mode. It turns torque off when the
robot tilts over 60 degrees, and ends the run on low battery, over-current or a hot servo [4].

### The servo, as measured

One servo, leg in the air [5]:

| Finding | Value |
|---|---|
| Position mode | acceleration held at about 8.5 rad/s² by the servo's firmware; a 0.3 rad step takes about 400 ms |
| PWM mode, position loop on the host | the same step in 107 to 139 ms; loop measured at 221 to 227 Hz |
| Command delay | about 8 ms |
| Twelve servos at 1 Mbit/s | read positions 3.0 ms, read 15 bytes 4.0 ms, write 0.5 ms |
| Offset register | subtracted in position mode, not in PWM mode: 85 steps, 7.5° |

### Simulation

An MJCF with the fitted servo is in the fork [4].

## What it is used for

Learning to walk on a real robot. The team reports that it walks and turns under a phone joystick; in
simulation it tracks 0.5 m/s ahead but sideways only about 60 % of the command, and on the robot it jitters
more than in simulation, with gear backlash and the IMU path suspected [4].

## Cost and BOM

The design repository totals about USD 241 for servos, two driver boards, cables, supplies and screws,
**without** filament, computer, IMU and battery [1].

## Building it

**Difficulty 3:** printing, servo numbering and calibration, a fused battery and a Pi to set up. Neither
repository has a building guide, and the design repository still says code will come [1][2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD | STL and Fusion 360 | [garciamathias/OpenRoboticDog](https://github.com/garciamathias/OpenRoboticDog) [1] | the README says MIT; no licence file |
| Training, deployment, model, policy | Python, MJCF | [jounw/OpenRoboticDog-RL](https://github.com/jounw/OpenRoboticDog-RL) [2] | no licence file |

Read it and cite it; do not copy files without asking the authors.

## Strengths and limits

- **Strengths:** a walking policy on the floor with a cheap servo; measured delay, bus time and mode
  behaviour [4][5].
- **Limits:** no licence file, no build guide, only one servo measured; the torque constant used is the
  maker's figure [1][5].

## What to reuse

- Read all joints with one sync read, and close the position loop outside the servo if the joint must be
  fast [5].
- Software cut-offs on tilt, current and temperature [3][4].

## Related robots

- [mcdog](mcdog.md): the same servo, under free licences.
- [SmallDog](smalldog.md): a heavier dog on the same servo.
- [Micro Dog](micro-dog.md): a smaller learned walker on Dynamixel servos.

## Sources

1. [garciamathias/OpenRoboticDog, README](https://github.com/garciamathias/OpenRoboticDog), accessed 2026-12-30
2. [jounw/OpenRoboticDog-RL, README](https://github.com/jounw/OpenRoboticDog-RL), accessed 2026-12-30
3. [OpenRoboticDog-RL: hardware notes](https://github.com/jounw/OpenRoboticDog-RL/blob/main/rl/docs/HARDWARE.md), accessed 2026-12-30
4. [OpenRoboticDog-RL: the rl folder and policy notes](https://github.com/jounw/OpenRoboticDog-RL/tree/main/rl), accessed 2026-12-30
5. [OpenRoboticDog-RL: measured servo data](https://github.com/jounw/OpenRoboticDog-RL/blob/main/rl/sim/sysid/SERVO_DATASHEET.md), accessed 2026-12-30
