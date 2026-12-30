---
type: robot
name: SunFounder PiDog
summary: A Raspberry Pi dog kit with 12 metal-gear PWM servos including a moving head and tail, touch, sound direction and ultrasonic sensors, and a GPL Python library with voice and language-model examples.
tags: [raspberry-pi, python, beginner-friendly, voice, ready-made]
keywords: [pidog, sunfounder, quadruped, robot-dog, sf006pro, robot-hat, pet]
types: [robot-dog, companion]
tier: B
drive: [legs]
openness: software-only
maker: SunFounder
year:
license: {hardware: , software: GPL-2.0, docs: }
links: {repo: "https://github.com/sunfounder/pidog", docs: "https://docs.sunfounder.com/projects/pidog/en/latest/", cad: , paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [pwm-servo, "12 x SunFounder SF006PRO metal-gear servos: 8 in the legs, 3 in the head, 1 in the tail"], mcu: , compute: [raspberry-pi, "Raspberry Pi 3, 4, 5 or Zero 2 W (V2), not included"], sensors: [imu, "6-axis IMU", "ultrasonic sensor", "sound direction sensor", "touch sensor", "camera"], ros2: none}
models: []
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-09-11, stars: 95, active: true}
use_cases: [education, hobby, hri]
evidence: vendor-claim
last_verified: 2026-12-30
---

# SunFounder PiDog

A pet-like robot dog kit: it looks around, wags its tail, reacts to touch and sound, and the Raspberry Pi on its
back runs Python you can change [1][2]. Its use for a builder is interaction, not walking research.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 servos: 8 legs (two a leg), 3 head, 1 tail | [1][2] |
| Sensors | 6-axis IMU, camera, ultrasonic, sound direction, two touch sensors, light strip | [1] |
| Computer | Raspberry Pi, not in the box; the V2 kit supports Pi 5 | [1] |
| Frame | aluminium alloy | [1] |
| Mass, size, run time | Not stated | [1] |

## How it works

Plain PWM servos on a HAT, with no reported joint angle, so all motion is set positions. Legs with two joints
cannot step sideways. The library ships actions and examples: balance, face following, patrol, and voice control
with a language model, local through Ollama or online [2].

## What it is used for

Lessons in Python and Raspberry Pi robotics, and pet behaviour [1][2].

## Cost and BOM

The maker's shop refused to answer when checked, so no price is given.

## Building it

**Difficulty 1:** screws and plugs; calibrate the servo zero positions with the supplied script [1][2].

## What is open

| Item | Where | Licence |
|---|---|---|
| Python library and examples | [sunfounder/pidog](https://github.com/sunfounder/pidog) [2] | GPL-2.0 |
| Body and board | closed | |

## Strengths and limits

- **Strengths:** expressive head and tail, many sensors, readable code [1][2].
- **Limits:** no joint feedback; no learned walking found; body closed [1][2].

## Related robots

- [Petoi Nybble and Bittle](petoi-nybble-bittle.md): smaller and on its own controller.
- [Hiwonder PuppyPi](hiwonder-puppypi.md): another Raspberry Pi dog with eight leg servos.

## Sources

1. [SunFounder PiDog documentation](https://docs.sunfounder.com/projects/pidog/en/latest/), accessed 2026-12-30
2. [sunfounder/pidog, library, examples and licence](https://github.com/sunfounder/pidog), accessed 2026-12-30
