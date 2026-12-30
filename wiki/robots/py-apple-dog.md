---
type: robot
name: Py-Apple Dog 5
summary: A Chinese open quadruped with 12 PWM servos and passive wheels on an ESP32-S3 that ships trained policies, among them trot and get-up, without any joint sensing; GPL, main documents in Chinese with English copies.
tags: [esp32, sim-to-real, edge-ai, 3d-printed, low-cost]
keywords: [py-apple, pineapple, deng-ge, stackforce, quadruped, robot-dog, mjlab, pca9685, bno055, gimbal-motor]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: Deng-ge (StackForce)
year: 2026
license: {hardware: GPL-3.0, software: GPL-3.0, docs: }
links: {repo: "https://github.com/Deng-ge-open-source/py-apple-quadruped-robot-AI", docs: , cad: "https://github.com/Deng-ge-open-source/py-apple-quadruped-robot-AI", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [pwm-servo, "12 PWM servos on a PCA9685; a passive wheel on each lower leg"], mcu: [espressif-esp32-s3, "own ESP32-S3-N16R8 board"], compute: , sensors: [imu, "BNO055 IMU module", "round touch display"], ros2: none}
models: []
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-11-18, stars: 22, active: true}
use_cases: [reinforcement-learning, locomotion, hobby, education]
evidence: vendor-claim
last_verified: 2026-12-30
---

# Py-Apple Dog 5

A dog of hobby servos that walks by learned policies on an ESP32-S3, with no joint feedback at all [1]. That is
the reason to read it. A kit is sold in China; the main documents are in Chinese, with English copies [1].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 driven, and a passive wheel on each lower leg | [1] |
| Servos | PWM on a PCA9685 | [1] |
| Board | own ESP32-S3-N16R8 board and a connector board | [1] |
| IMU | BNO055 module | [1] |
| Printed parts | 16 files; each lower leg prints with its wheel already in it | [1] |
| Mass, price, run time | Not stated | [1] |

## How it works

Five policies are published: forward trot, trot in all directions, slow walk, bound, and getting up after a
fall [1]. The trot takes 585 inputs and gives 120 outputs, of which 12 are joint commands; the rest is the
controller's own state fed back [1]. Training runs on the user's computer through the maker's web tools, with
playback in a browser simulator and upload from a web page [1].

An older brushless branch, **Py-Apple Brushless 1**, has eight gimbal motors on FOC drivers, was last changed
in 2022 and is a different machine [2].

## What it is used for

Learning how far blind servos and a policy can go. The repository shows the real robot walking forward and
back and righting itself; the other gaits are shown in simulation [1].

## Cost and BOM

The maker sells a kit on Taobao; no price was read, so none is given [1].

## Building it

**Difficulty 3:** printing and wiring harnesses that the builder makes to the pin labels [1].

## What is open

| Item | Where | Licence |
|---|---|---|
| STL, schematics, policies, training package | [repository](https://github.com/Deng-ge-open-source/py-apple-quadruped-robot-AI) [1] | GPL licence file |
| Board factory files | a second repository linked there | GPL, per the README [1] |

The web tools are a service and are not in the repository [1].

## Strengths and limits

- **Strengths:** learned gait and get-up on an ESP32-S3 with cheap servos; few printed files [1].
- **Limits:** tool chain tied to the maker's websites; hand-made harnesses; no mass or price stated [1].

## Related robots

- [Spot Micro](spot-micro.md): another ESP32-S3 dog with blind servos.
- [Sesame](sesame.md): eight hobby servos and hand-written gaits.

## Sources

1. [Py-Apple Dog 5 repository: README, wiring and policy notes](https://github.com/Deng-ge-open-source/py-apple-quadruped-robot-AI), accessed 2026-12-30
2. [ToanTech/py-apple-bldc-quadruped-robot](https://github.com/ToanTech/py-apple-bldc-quadruped-robot), accessed 2026-12-30
