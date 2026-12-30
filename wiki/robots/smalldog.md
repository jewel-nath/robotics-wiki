---
type: robot
name: SmallDog
summary: A 2.5 kg printed quadruped on 12 STS3215 servos whose author publishes careful torque, friction, backlash and speed measurements of the servo; it walks with a learned policy in PWM mode, and there is no licence file.
tags: [sim-to-real, mujoco, ros2, 3d-printed]
keywords: [smalldog, quadruped, robot-dog, sts3215, st3215, mjx, cadquery, orange-pi, servo-measurement]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: alarin, continued in a fork by astroyat
year: 2026
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/alarin/smalldog", docs: "https://github.com/astroyat/smalldog", cad: , paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 2.55, size_mm: , speed_mps: 0.2, runtime_h: }
stack: {actuators: [feetech-sts3215-12v, "12 x ST3215, 12 V"], mcu: , compute: ["Orange Pi 5 Pro"], sensors: [], ros2: official}
models:
  - {format: [urdf, mjcf], shows: "robot, generated from the CAD script", url: "https://github.com/alarin/smalldog/tree/main/ros2/smalldog_description", license: none}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-09-21, stars: 1, active: true}
use_cases: [reinforcement-learning, locomotion, research, hobby]
evidence: researched
last_verified: 2026-12-30
---

# SmallDog

A printed dog on twelve serial-bus servos, drawn as code. Its value to a builder is the measurement file of
the STS3215 [3]. The original is [alarin/smalldog](https://github.com/alarin/smalldog); a fork by astroyat
goes on with it [1][2]. **Neither has a licence file**: read and cite, copy nothing.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 ST3215 (Waveshare's name for the STS3215), 12 V | [2] |
| Mass | 2.55 kg on the bench with a 1 kg plate as ballast | [4] |
| Computer | Orange Pi 5 Pro, ROS 2 with `ros2_control` | [2] |
| Body | CadQuery script, PETG or ASA, no bearings | [2] |
| Speed | about 0.2 m/s, the author's word | [4] |

## How it works

The policy is trained in MJX with Brax; every number of the model comes out of the CAD script [2]. In position
mode the policy danced on the spot, because the servo's firmware limits acceleration to about 7.7 rad/s². In
PWM mode, with the loop outside the servo, it walked [5].

| Servo, as measured at 12 V [3] | Value |
|---|---|
| Torque for up to 2 s, cold | about 3.2 N·m |
| Torque that lasts | about 2.3 N·m, cut by the servo's own protection |
| Friction | 0.18 N·m plus 0.28 N·m for each N·m carried |
| Backlash | 0.50° |
| ±15° swing that arrives, position mode | 74 % at 1 Hz, 25 % at 2 Hz, 7 % at 5 Hz |
| The same in PWM mode, loop at 250 Hz | 99 %, 97 %, 62 % |

An older figure of 4.50 N·m on the same page was withdrawn by its author; do not quote it [3]. The figures
come from one to four servos on one bench.

## What it is used for

Sim-to-real work and servo study. The robot notes also record traps: the current register shows what the servo
draws from the supply, temperature readings jump for single samples, and front hip brackets broke when new
soles gripped better [4].

## Cost and BOM

No priced parts list that we could total was found, so no cost is given.

## Building it

**Difficulty 3:** printing, twelve servos to number and calibrate, and a computer to set up [2]. No building
time is stated.

## What is open

| Item | Where | Licence |
|---|---|---|
| CAD script, ROS 2 packages, models, training | [alarin/smalldog](https://github.com/alarin/smalldog) [1] | no licence file |
| Continued work, measurements | [astroyat/smalldog](https://github.com/astroyat/smalldog) [2][3] | no licence file |

## Strengths and limits

- **Strengths:** the most careful public figures of this servo in a leg [3].
- **Limits:** no licence; heavy for its servos; one builder [2][4].

## Related robots

- [mcdog](mcdog.md) and [OpenRoboticDog](openroboticdog.md): the same servo.

## Sources

1. [alarin/smalldog](https://github.com/alarin/smalldog), accessed 2026-12-30
2. [astroyat/smalldog, README and plan](https://github.com/astroyat/smalldog), accessed 2026-12-30
3. [SmallDog: measured STS3215 parameters](https://github.com/astroyat/smalldog/blob/main/ST3215_STS3215_measured_parameters.md), accessed 2026-12-30
4. [SmallDog: robot notes](https://github.com/astroyat/smalldog/blob/main/robot/README.md), accessed 2026-12-30
5. [SmallDog: fast servos](https://github.com/astroyat/smalldog/blob/main/ideas/FAST_SERVOS.md), accessed 2026-12-30
