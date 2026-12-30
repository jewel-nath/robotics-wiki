---
type: robot
name: Micro Dog
summary: A 960 g quadruped on 12 Dynamixel XL330 with a Raspberry Pi Zero 2 W, published URDF, USD and a walking policy trained in Isaac Lab; non-commercial licence, no parts list or build guide yet.
tags: [non-commercial, isaac-sim, sim-to-real, raspberry-pi, 3d-printed, robot-models]
keywords: [micro-dog, quadruped, robot-dog, xl330, dynamixel, parallelogram-knee, rsl-rl]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: moieboy9999
year: 2026
license: {hardware: CC-BY-NC-SA-4.0, software: GPL-3.0-or-later, docs: }
links: {repo: "https://github.com/moieboy9999/Micro_Dog", docs: "https://github.com/moieboy9999/Micro_Dog/blob/main/docs/specs.md", cad: "https://github.com/moieboy9999/Micro_Dog", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 0.96, size_mm: "334.5 x 165.5 x 145.2", speed_mps: , runtime_h: }
stack: {actuators: [robotis-xl330-m288, "12 x XL330-M288-T on one TTL bus"], mcu: , compute: [raspberry-pi-zero-2-w, "Raspberry Pi Zero 2 W with Pollen Robotics' robot HAT"], sensors: [imu], ros2: none}
models:
  - {format: [urdf, usd], shows: "robot with weighed masses and limits", url: "https://github.com/moieboy9999/Micro_Dog/tree/main/urdf", license: CC-BY-NC-SA-4.0}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-09-25, stars: 10, active: true}
use_cases: [reinforcement-learning, locomotion, research]
evidence: researched
last_verified: 2026-12-30
---

# Micro Dog

A clear small example of what a research dog needs: twelve joints with feedback, a model with masses from the
scale, and a policy that the author reports walking on the real robot [1][3]. **Non-commercial:** a product
may not use its files [4].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12: hip roll, thigh pitch, knee pitch | [2] |
| Servos | XL330-M288-T | [2] |
| Computer | Raspberry Pi Zero 2 W, 2-cell lithium battery | [1][2] |
| Mass | 960 g weighed; the CAD sums to 912.6 g | [2] |
| Legs | thigh 95 mm, shank 97 mm, foot radius 13 mm | [2] |
| Size | 334.5 x 165.5 x 145.2 mm, standing height 170 mm | [2] |

## How it works

The knee servo sits in the thigh and drives the shank through a parallelogram, so the heavy part stays near the
hip and the simulator sees one revolute joint [2]. Joint names follow the Unitree Go2, so Go2 training settings
need few edits [2].

The policy was trained in Isaac Lab with RSL-RL: 45 inputs, a network of 512, 256 and 128, 12 position targets,
50 Hz; servos run in position mode [3]. Actuator constants come from a BAM fit of the XL330, and the effort in
training is capped below the URDF's [3]. The training environment is not included [3].

## What it is used for

Sim-to-real with a small robot. Its author warns that the XL330 is enough for walking and light jogging, that
harder use breaks gears, and that the servo's current limit is not enforced in position mode [1].

## Cost and BOM

The parts list is announced but not published [1].

## Building it

No guide, parts list or statement about soldering [1], so no difficulty is given. Some parts are machined in the
author's build; he writes that printed ones are strong enough [2].

## What is open

| Item | Where | Licence |
|---|---|---|
| CAD (Inventor, STEP), STL, URDF, USD, policy weights | [moieboy9999/Micro_Dog](https://github.com/moieboy9999/Micro_Dog) [1] | CC BY-NC-SA 4.0 [4] |
| Scripts in `tools/` | same | GPL-3.0-or-later [4] |

## Strengths and limits

- **Strengths:** weighed masses and measured limits in the model; policy and contract published [2][3].
- **Limits:** non-commercial; no build guide or training code; speed and run time not stated [1][4].

## Related robots

- [Q8bot and MiNI-Q](q8bot.md): eight XL330, lighter.
- [mcdog](mcdog.md): a learned walker on larger servos under free licences.

## Sources

1. [moieboy9999/Micro_Dog, README](https://github.com/moieboy9999/Micro_Dog), accessed 2026-12-30
2. [Micro Dog: specifications](https://github.com/moieboy9999/Micro_Dog/blob/main/docs/specs.md), accessed 2026-12-30
3. [Micro Dog: policy notes](https://github.com/moieboy9999/Micro_Dog/blob/main/policy/README.md), accessed 2026-12-30
4. [Micro Dog: attribution and licences](https://github.com/moieboy9999/Micro_Dog/blob/main/ATTRIBUTION.md), accessed 2026-12-30
