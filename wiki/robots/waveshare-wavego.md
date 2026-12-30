---
type: robot
name: Waveshare WAVEGO
summary: A small 12-joint dog kit with an ESP32 and an optional Raspberry Pi; the first version uses blind PWM servos with open MIT code, the Pro of 2025 uses bus servos that report position.
tags: [esp32, raspberry-pi, ready-made, kinematics, computer-vision]
keywords: [wavego, wavego-pro, waveshare, quadruped, robot-dog, linkage, pca9685, bus-servo]
types: [robot-dog]
tier: B
drive: [legs]
openness: software-only
maker: Waveshare
year: 2022
license: {hardware: , software: MIT AND GPL-3.0, docs: }
links: {repo: "https://github.com/waveshareteam/WAVEGO_Pro", docs: , cad: , paper: , site: "https://www.waveshare.com/wavego-pro.htm", shop: "https://www.waveshare.com/wavego.htm"}
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 0.465, size_mm: "218 x 116 x 152", speed_mps: , runtime_h: }
stack: {actuators: "12 x 2.3 kg·cm servos: PWM on a PCA9685 (WAVEGO), bus servos with feedback (WAVEGO Pro)", mcu: [espressif-esp32, "ESP32 as the motion controller"], compute: [raspberry-pi, "Raspberry Pi 4B or 5, in some kits"], sensors: [imu, "9-axis ICM20948 (Pro)", "camera"], ros2: none}
models: []
cost: {type: retail, usd: 244.99, as_of: 2026-12-30, source: "https://www.waveshare.com/wavego.htm"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2025-07-29, stars: 27, active: false}
use_cases: [education, hobby]
evidence: vendor-claim
last_verified: 2026-12-30
---

# Waveshare WAVEGO

A palm-to-forearm sized dog with linkage legs, sold assembled or as a kit, where an ESP32 does the gait and a
Raspberry Pi can add vision [1][2]. The maker's figures only; the two versions differ most in their servos.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12, three a leg | [1][2] |
| Servos | 2.3 kg·cm; WAVEGO plain PWM, Pro bus servos reporting position, speed and voltage | [2][3] |
| Mass, size (first version) | 465 g with batteries (basic), 218 x 116 x 152 mm standing | [1] |
| Battery | two 18650 cells, 7 to 8.4 V, not in unassembled kits | [1] |

## How it works

The ESP32 solves the linkage and makes the gaits; a Raspberry Pi, if fitted, sends commands over UART and
runs camera functions such as face and colour following in a web app [2]. The Pro's IMU is an ICM20948 [2].
The first version's code reads no joint angle [3].

## What it is used for

Gait and vision lessons [1][2].

## Cost and BOM

The first WAVEGO is listed from USD 244.99 to USD 417.99 by variant [1]; the Pro from USD 242.99 to USD 446.99
[2]. Both were read on 2026-12-30. No parts list is published.

## Building it

**Difficulty 1:** a kit with screws and plugs, or bought assembled [1].

## What is open

| Item | Where | Licence |
|---|---|---|
| WAVEGO firmware and Pi code | [waveshare/WAVEGO](https://github.com/waveshare/WAVEGO) [3] | MIT |
| Pro Raspberry Pi application and ESP32 project | [waveshareteam/WAVEGO_Pro](https://github.com/waveshareteam/WAVEGO_Pro) [4] | GPL-3.0 |
| Body and boards | closed | |

## Strengths and limits

- **Strengths:** low price for a 12-joint dog; code to read [1][3].
- **Limits:** closed hardware; the first version's code is from 2022 and its servos are blind; no learned walk
  was found [3].

## Related robots

- [Petoi Nybble and Bittle](petoi-nybble-bittle.md) and [Hiwonder PuppyPi](hiwonder-puppypi.md).
- [XGO](xgo.md): another small 12-joint dog with bus servos.

## Sources

1. [Waveshare: WAVEGO](https://www.waveshare.com/wavego.htm), accessed 2026-12-30
2. [Waveshare: WAVEGO Pro](https://www.waveshare.com/wavego-pro.htm), accessed 2026-12-30
3. [waveshare/WAVEGO](https://github.com/waveshare/WAVEGO), accessed 2026-12-30
4. [waveshareteam/WAVEGO_Pro](https://github.com/waveshareteam/WAVEGO_Pro), accessed 2026-12-30
