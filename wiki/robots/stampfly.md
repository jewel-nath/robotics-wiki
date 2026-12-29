---
type: robot
name: M5Stack StampFly
summary: M5Stack's palm-sized ESP32-S3 quadcopter with optical flow, two distance sensors, barometer and current sensor in 37 g; with the open firmware of its designer it holds height and place on board, has a simulator and lessons, and is the best documented ESP32 drone one can buy.
tags: [flight-control, esp32, low-cost, beginner-friendly, rtos]
keywords: [drone, quadcopter, m5stack, stamp-fly, stamps3, stampfly-ecosystem, esp-idf, esp-now, position-hold, altitude-hold, kalman-filter, pmw3901, bmi270, vl53l3cx, coreless-motor, tinyflight, workshop]
types: [drone]
tier: B
drive: [flying]
openness: partial
maker: M5Stack
year: 2024
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/M5Fly-kanazawa/stampfly_ecosystem", docs: "https://docs.m5stack.com/en/app/Stamp%20Fly", cad: , paper: , site: "https://docs.m5stack.com/en/app/Stamp%20Fly", shop: "https://shop.m5stack.com/products/m5stamp-fly-v1-1-with-m5stamps3a"}
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: 0.037, size_mm: "81.5 x 81.5 x 31", speed_mps: , runtime_h: 0.07}
stack: {actuators: [small-drone-motor, "4 x 716 brushed motors with 31 mm propellers in ducts"], mcu: [espressif-esp32-s3, "M5Stamp-S3 module, S3A in version 1.1"], compute: "none; a hand controller with an ESP32-S3 steers it over ESP-NOW", sensors: [imu, "BMI270 IMU", pixart-pmw3901mb, "2 x VL53L3CX distance sensors, down and forward", barometer, "BMP280 barometer and BMM150 compass", current-sensor, "INA3221"], ros2: }
models:
  - {format: [sim], shows: "flies its whole firmware on a PC, on MuJoCo", url: "https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/main/simulator", license: MIT}
cost: {type: retail, usd: 49.95, as_of: 2026-12-28, source: "https://shop.m5stack.com/products/m5stamp-fly-v1-1-with-m5stamps3a"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-23, stars: 59, active: true}
use_cases: [education, research, hobby, reinforcement-learning]
evidence: researched
last_verified: 2026-12-28
---

# M5Stack StampFly

A drone the size of a hand that is sold ready to fly, with every sensor that a small indoor drone needs [1][2]. Kouhei Ito of Kanazawa wrote its first firmware and now leads the StampFly Ecosystem: a second
firmware under the MIT licence with position hold, a simulator, measuring tools and a workshop [3]. For a builder its notes are worth as much as the drone: they say how each number was measured, and which ones turned out wrong.

## Specs

| Item | Value | Source |
|---|---|---|
| Version described | 1.0 (K138), read from its schematic. It is no longer made; the shop sells 1.1 (K138-V11) with a better antenna and boot button | [2][4][12] |
| Mass | 27.7 g for 1.0 and 27.6 g for 1.1 (maker). **37 g with its battery,** measured on a kitchen scale by Ito | [1][2][5] |
| Size | 81.5 x 81.5 x 31 mm for 1.0 (maker). Version 1.1 is no smaller: the maker states 73.6 x 73.6 x 32 mm, but its drawing shows 73.6 as the length from the front plate to the end of the battery. With motors 65 mm apart from corner to corner and rings of 36.2 mm it is about 82 mm over the rings (computed) | [1][2][14] |
| Flight time | about 4 min (maker) | [1] |
| Battery | one high-voltage cell, 300 mAh; the table of the shop says 320 for 1.1 | [1][2] |
| Thrust | 18.2 g from one motor at 4.17 V and 90 % power, measured on a bench; so four give about twice the weight on a full cell (computed) | [6] |

`mass_kg` in the header is with the battery.

## How it works

The ESP32-S3 reads the motion sensor and the flow sensor over SPI and all slow sensors over one I2C bus. Four transistors switch the brushed motors [4]. The Ecosystem firmware runs on ESP-IDF 5.5.2 with a loop of
400 Hz. A Kalman filter joins motion, flow, distance and barometer, and from it the drone holds its angle, height and place on board [3]. A person steers with M5Stack's joystick over ESP-NOW, not with a phone.

**How well it holds its place:** within 6 to 7 cm by its own estimate, say its authors [3]. Somebody else measured from outside: where the drone believed that it had flown 0.5 m, it was up to 0.84 m [7]. So the scale of the flow
sensor has to be [calibrated](../components/sensors/optical-flow.md#using-it).

Four other programs fly it: M5Stack's own Arduino firmware [8], [tinyflight](../guides/choose-a-flight-firmware-for-an-esp32.md) in Go, ArduPilot, and RAPTOR, a neural network of 2,084 numbers that flew it under motion capture [9].

## What it is used for

- **Lessons:** a workshop of five days with fourteen lessons, from one motor to a landing contest. The first flight comes in the sixth, with nothing but P control of the turning speed [10]. The lessons are in Japanese with English titles.
- **Research on small chips:** learned flight on an ESP32-S3 [9].
- **A measuring object:** flight logs and bench tables are in the repository [3][6].

## Cost and BOM

**$49.95** in the maker's shop, in stock on 2026-12-28 (type `retail`), with battery and two spare propellers [2]. The joystick is sold apart, for $29.95 on the same day [11].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Ecosystem firmware, simulator, tools, logs | C++ on ESP-IDF, Python | [stampfly_ecosystem](https://github.com/M5Fly-kanazawa/stampfly_ecosystem) [3] | MIT; the settings file of the motion sensor is Bosch's and ST's driver is ST's, both BSD-3-Clause |
| M5Stack's firmware | Arduino | [M5StampFly](https://github.com/m5stack/M5StampFly) [8] | MIT, with a Madgwick filter inside that is under the GPL |
| Schematics | PDF | in the Ecosystem repository [4] | None stated. No board or body files were found |

## Strengths and limits

- **Strengths:** all sensors on board and proven in flight [3]; MIT code; tests, logs and a simulator that runs the firmware unchanged [3].
- **Limits:** little thrust to spare. With a second board as camera it weighs 46.7 g and still flies [7], but not much more.
- **While armed, 13 to 22 % of the loop's passes come late,** its authors found in their logs; the cause is open [3].
- **When the radio link breaks it flies on for 3 s with the last stick,** then lands. The authors name this a fault [3].
- The accelerometer [clips at the standard range of 8 g](../components/sensors/imu.md#what-a-drones-vibration-does): two projects changed it to 16 g.
- A battery that is plugged in one pin off burns the adapter [13].

## What to reuse

- **The sensor set,** as proof that it fits into 37 g.
- **The way it checks its simulator:** motor commands of a real flight go into the model, and the turning it predicts is compared with the gyroscope ([more](../../skills/sim-to-real/references/reality-gap.md#7-a-robot-that-flies)).
- **A measured current:** the INA3221 shows at once whether a motor is stuck or a cell is weak.

## Related robots

- [LiteWing](litewing.md) and [ESP-Drone](esp-drone.md): the Crazyflie's code on an ESP32; place hold needs more sensors.
- [SparrowFlight](sparrowflight.md): a board that one may change, without flow.
- [Crazyflie](crazyflie.md): the research drone of this size, with ready ROS 2.
- What decides the parts of such a drone: [the guide](../guides/choose-parts-for-a-small-indoor-drone.md).

## Sources

1. [M5Stack documentation: Stamp Fly, K138](https://docs.m5stack.com/en/app/Stamp%20Fly), accessed 2026-12-28
2. [M5Stack shop: Stamp Fly v1.1, K138-V11](https://shop.m5stack.com/products/m5stamp-fly-v1-1-with-m5stamps3a), accessed 2026-12-28
3. [StampFly Ecosystem at commit 527d736: README, firmware and its design notes](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/527d736ca04ba65fb7afea937fea37074400c05b), accessed 2026-12-28
4. [StampFly schematics, main board of 2024-06-05](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/527d736ca04ba65fb7afea937fea37074400c05b/docs/hardware/schematics), accessed 2026-12-28
5. [Kouhei Ito: mass and inertia, measured 2026-11-23](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/analysis/notes/mass_inertia_measurements_20261123.md), accessed 2026-12-28
6. [stampfly-motor-autotest: bench of one motor](https://github.com/kouhei1970/stampfly-motor-autotest), accessed 2026-12-28
7. [yuiseki: a StampFly with a camera, notes on flying](https://github.com/yuiseki/m5-stampfly-fpv-autonomy/blob/7bd02fc290d93fd557a224eb3cec774bed1e9279/docs/flying.md), accessed 2026-12-28
8. [M5Stack: M5StampFly firmware](https://github.com/m5stack/M5StampFly), accessed 2026-12-28
9. [RAPTOR: A Foundation Policy for Quadrotor Control](https://arxiv.org/abs/2509.11481), accessed 2026-12-28
10. [StampFly workshop, slides](https://m5fly-kanazawa.github.io/stampfly_ecosystem/assets/workshop_slides.pdf), accessed 2026-12-28
11. [M5Stack shop: Atom JoyStick with AtomS3](https://shop.m5stack.com/products/atom-joystick-with-m5atoms3), accessed 2026-12-28
12. [M5Stack shop: Stamp Fly 1.0, marked as end of life](https://shop.m5stack.com/products/m5stamp-fly-with-m5stamps3), accessed 2026-12-28
13. [M5Fly-kanazawa: first StampFly firmware, with its warning on the battery](https://github.com/M5Fly-kanazawa/StampFly), accessed 2026-12-28
14. [M5Stack: size drawing of Stamp Fly v1.1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1247/K138-V11_StampFly_v1.1_model_size.pdf), accessed 2026-12-29
