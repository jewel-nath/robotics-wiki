---
type: robot
name: ESP-Drone
summary: Espressif's port of the Crazyflie flight code to the ESP32 family, with a board of 2020 and a deck for height and place; the root of LiteWing and many other ESP32 drones, repaired in 2026, but its own ESP32-S2 is too slow to hold a place.
tags: [flight-control, esp32, low-cost, rtos]
keywords: [drone, quadcopter, espressif, esp32-s2, crazyflie, cfclient, crtp, mpu6050, pmw3901, vl53l1x, esp-idf, position-hold, wifi]
types: [drone]
tier: B
drive: [flying]
openness: full
maker: Espressif
year: 2020
license: {hardware: GPL-3.0, software: GPL-3.0, docs: }
links: {repo: "https://github.com/espressif/esp-drone", docs: "https://docs.espressif.com/projects/espressif-esp-drone/en/latest/", cad: "https://github.com/espressif/esp-drone/tree/master/hardware", paper: , site: , shop: }
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [small-drone-motor, "4 x 716 brushed motors with 46 mm propellers, or 720 with 55 mm"], mcu: "ESP32-S2-WROVER; the code builds for ESP32 and ESP32-S3 too", compute: "none; a phone or PC steers it over Wi-Fi", sensors: [imu, "MPU-6050 IMU", optical-flow, distance-sensor, "deck with PMW3901 and VL53L1X"], ros2: }
models: []
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-10-26, stars: 2735, active: true}
use_cases: [education, hobby]
evidence: researched
last_verified: 2026-12-28
---

# ESP-Drone

Espressif, the maker of the ESP32, put the flight code of the [Crazyflie](crazyflie.md) (release 2021.01) on its own chips and drew a board that is also the frame [1]. Most small ESP32 drones come from it, such as [LiteWing](litewing.md) and
ESP-FLY. Read this page before you start from its code: the good and the bad of the copies come from here.

## Specs

| Item | Value | Source |
|---|---|---|
| Board | V1.2 of May 2020 with an ESP32-S2: one core, no floating-point unit | [2] |
| Motors, battery | 716 with 46 mm propellers or 720 with 55 mm; one cell of 300 or 350 mAh | [1] |
| Loop | 1,000 Hz, angle 500 Hz; motors switched at 15 kHz in 256 steps | [1] |
| Mass, flight time | Not stated | |

## How it works

Tasks under FreeRTOS read the IMU over I2C, work out the angle and set four transistors, as on the Crazyflie [1]. The deck adds a flow sensor and a distance sensor for height and place. Two phone apps of 2020 and the Crazyflie's PC program, in a
copy of its own, talk to it over UDP [1].

## Know before you use it

- **The ESP32-S2 cannot hold a place.** With distance and flow sensor on, a user measured 865 instead of 1,000 passes a second, and the Kalman filter ran 11 instead of 100 times [3]. Take an ESP32-S3. There is no S3 board from Espressif.
- **Today's code does not arm by itself.** Since August 2026 the motors stay off until they are armed, and in the repository only the parameter `forceArm` does that [1]. Whether the apps of 2020 set it was not found. Older copies start **armed**.
- **An empty Wi-Fi packet** made older versions read outside their memory. Espressif repaired it in 2026 [1]; copies need the same line.
- **A low battery only plays a sound,** and after 2 s without the link the thrust goes to zero, so the drone falls [1].
- **I2C can lock up:** a disturbed reading of the MPU-6050 holds the bus until the battery is pulled [5].

## Proof

No flight is shown in the repository, and the test of August 2026 says that sensors, motors and flight were not covered [4]. Its code flies in LiteWing, which is sold.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Firmware | C, ESP-IDF 5.5 and 6.1 | [esp-drone](https://github.com/espressif/esp-drone) [1] | GPL-3.0 |
| Board and deck | OrCAD, PADS, Gerber, PDF | `hardware` [2] | GPL-3.0, the only licence of the repository |

Whoever builds on the code ships it under the GPL too.

## Strengths and limits

- **Strengths:** controllers and estimators of the Crazyflie, on a chip with Wi-Fi [1]; cleaned up from August to October 2026 [1]; the PC tools of the Crazyflie.
- **Limits:** "limited support" since December 2022, says its README [1]; the board has no protection against a battery that is plugged in the wrong way round, and only small capacitors (read from the drawing by the wiki [2]).

## Related robots

- [LiteWing](litewing.md): its code on an S3 board that one can buy.
- [StampFly](stampfly.md): place hold on an S3 that is proven by logs, under the MIT licence.
- [Which flight firmware for an ESP32](../guides/choose-a-flight-firmware-for-an-esp32.md) compares them all.

## Sources

1. [ESP-Drone at commit 9d5a4f8: README, guides and source code](https://github.com/espressif/esp-drone/tree/9d5a4f85199ea056f40472b2248e10dcb6988b5c), accessed 2026-12-28
2. [ESP-Drone: main board V1.2, schematic](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/hardware/ESP32_S2_Drone_V1_2/SCH_Mainboard_ESP32_S2_Drone_V1_2.pdf), accessed 2026-12-28
3. [ESP-Drone issue 143: loop rates with the flow deck, measured by a user](https://github.com/espressif/esp-drone/issues/143), accessed 2026-12-28
4. [ESP-Drone: hardware validation of 2026-08-10, in Chinese](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/docs/hardware-validation-esp32s2-2026-08-10.md), accessed 2026-12-28
5. [ESP-Drone issue 105: the bus locks up in flight](https://github.com/espressif/esp-drone/issues/105), accessed 2026-12-28
