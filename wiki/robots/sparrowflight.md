---
type: robot
name: SparrowFlight
summary: A 100 mm quadcopter from bought modules on an open two-layer board that a factory can make, with a buck-boost supply, height hold by a distance sensor, a flight log in flash and an iPhone app; the clearest open ESP32 flight board to learn from.
tags: [flight-control, low-cost, esp32, arduino, non-commercial]
keywords: [drone, quadcopter, sparrow, lileetung, xiao, xiao-esp32s3, mpu6050, vl53l0x, tps63020, buck-boost, 720, coreless-motor, height-hold, blackbox, ios-app, carbon-frame, platformio]
types: [drone]
tier: B
drive: [flying]
openness: full
maker: lileetung
year: 2026
license: {hardware: CERN-OHL-S-2.0, software: GPL-3.0-or-later, docs: CC-BY-SA-4.0}
links: {repo: "https://github.com/lileetung/SparrowFlight", docs: "https://github.com/lileetung/SparrowFlight/blob/main/firmware/README.md", cad: "https://github.com/lileetung/SparrowFlight/tree/main/hardware", paper: , site: , shop: }
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: , size_mm: "100 x 100", speed_mps: , runtime_h: 0.06}
stack: {actuators: [small-drone-motor, "4 x 720 brushed motors with 55 mm propellers"], mcu: [seeed-studio-xiao-esp32s3-plus], compute: "none; an iPhone steers it over Wi-Fi", sensors: [imu, "MPU-6050 board (GY-521)", distance-sensor, "VL53L0X board (GY-530), looking down"], ros2: }
models: []
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-11-18, stars: 48, active: true}
use_cases: [education, hobby]
evidence: researched
last_verified: 2026-12-28
---

# SparrowFlight

A small quadcopter, called Sparrow, from parts that electronics shops sell: a [XIAO ESP32-S3](../components/microcontrollers/seeed-xiao.md), an IMU board, a distance sensor board and 720 motors [1]. Its flight controller is a board of 40 x 40 mm with two layers, whose files go
straight to a board factory [1]. It is young and by one author, but the author flies it, measures in the air, and writes down what went wrong [2].

## Specs

| Item | Value | Source |
|---|---|---|
| Frame | 100 x 100 mm, 1.5 mm carbon plate cut from one DXF file | [1] |
| Battery, flight time | one LiPo cell, 400 mAh 20C; about 3.5 to 4 min (maker) | [1] |
| Mass | Not stated | |
| Thrust | about twice the weight at full throttle, by the author's own test in flight | [2] |
| Loop | 500 Hz; motors switched at 32 kHz | [2] |
| Height | holds 0.3 to 0.8 m above what is below it; the sensor reads to about 1.2 m | [2] |

## How it works

The battery feeds the four motors directly, and a TPS63020 converter that makes 4.67 V whether the cell stands higher or lower; the XIAO turns that into 3.3 V. So the chip keeps its voltage when the motors pull the cell down [3]. Each
motor has a transistor, a Schottky diode and capacitors of its own. A transistor in the ground line protects against a battery that is plugged in the wrong way round [3].

An iPhone joins the drone's own Wi-Fi. Take-off and landing are buttons, and a centred stick holds the height [2]. **It does not hold its place:** there is no flow sensor. The firmware also accepts the packets of [ESP-Drone](esp-drone.md) [2].

## Building it

Order the assembled board from its files, have the plate cut, then solder the three modules and the motors [1]. PlatformIO builds the firmware.

- **Read the part on chargers first.** With a computer on USB the motors stay off. A USB *charger* is not a computer: with a battery connected, each motor then turns [2].
- **The slide switch does not cut the motors.** They stay joined to the battery [3]. Unplug it.
- **A camera board pulls one motor pin up.** The board of the XIAO Sense does so with 4.7 kΩ; the author fitted 1 kΩ to ground there instead of 10 [3]. [Why](../components/motors/small-drone-motor.md#one-transistor-for-a-brushed-motor).

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Flight controller | EasyEDA project, Gerber, parts list, schematic as PDF | `hardware/flight-controller` [3] | CERN-OHL-S-2.0: a changed board must be published under the same licence |
| Firmware | C++, Arduino, PlatformIO | `firmware` [2] | GPL-3.0-or-later |
| Frame | DXF | `hardware/frame` [1] | **CC BY-NC-SA 4.0,** because it follows [LiteWing's](litewing.md). Draw your own for a product |
| App | description only | App Store [1] | The app's code was not found |

## Strengths and limits

- **Strengths:** a supply that bridges a weak cell; a log of every flight that survives a crash; each refusal to start names its reason [2]; tests in the air that give the drone's own numbers for thrust and turning [2].
- **Limits:** no place hold; it only warns of an empty battery and does not land by itself [2]; the plug, PH2.0, is made for about 2 A and carries more, says the author [3]; an iPhone is needed for its own app [1].

## What to reuse

- **The power stage as an idea:** buck-boost for the chip, Schottky and capacitors at each motor, protection at the input.
- **The Wi-Fi that an iPhone does not leave:** [how](../components/communication/radio-module.md#a-phone-on-the-robots-own-wi-fi).
- **When the link is silent for 0.5 s it lands level,** guided by the distance sensor, and does not cut the motors in the air [2].

## Related robots

- [StampFly](stampfly.md): ready made, with flow and place hold.
- [Flix](flix.md): the same class from loose parts, with shorter code.
- [LiteWing](litewing.md): the drone whose frame it follows.

## Sources

1. [SparrowFlight at commit cf2ccd0: README and LICENSE.md](https://github.com/lileetung/SparrowFlight/tree/cf2ccd0670f4630827e3ad017ca45280a8501a91), accessed 2026-12-28
2. [SparrowFlight: firmware README, with dated flight tests](https://github.com/lileetung/SparrowFlight/blob/cf2ccd0670f4630827e3ad017ca45280a8501a91/firmware/README.md), accessed 2026-12-28
3. [SparrowFlight: flight controller, README and schematic](https://github.com/lileetung/SparrowFlight/tree/cf2ccd0670f4630827e3ad017ca45280a8501a91/hardware/flight-controller), accessed 2026-12-28
