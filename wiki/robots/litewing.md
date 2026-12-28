---
type: robot
name: LiteWing
summary: CircuitDigest's ESP32-S3 quadcopter whose circuit board is also its frame, with board files and firmware on GitHub; it understands the Crazyflie's Python tools at about a fifth of the price, for non-commercial use.
tags: [flight-control, low-cost, esp32, beginner-friendly, non-commercial, kicad]
keywords: [drone, quadcopter, circuitdigest, semiconlab, esp-drone, crazyflie, cflib, cfclient, betaflight, coreless-motor, pcb-frame, esp32-s3, wifi]
types: [drone]
tier: B
drive: [flying]
openness: full
maker: CircuitDigest (SemiconLab)
year:
license: {hardware: CC-BY-NC-SA-4.0, software: CC-BY-NC-SA-4.0, docs: }
links: {repo: "https://github.com/Circuit-Digest/LiteWing", docs: "https://circuitdigest.com/wiki/litewing/", cad: "https://github.com/Circuit-Digest/LiteWing/tree/main/hardware", paper: , site: "https://circuitdigest.com/wiki/litewing/", shop: "https://www.elecrow.com/litewing-esp32-based-programmable-drone.html"}
specs: {arms: , dof: 4, payload_kg: 0.025, reach_mm: , mass_kg: 0.045, size_mm: "100 x 100", speed_mps: , runtime_h: }
stack: {actuators: [small-drone-motor, "4 x 720 coreless DC motors with 55 or 65 mm propellers"], mcu: [espressif-esp32-s3, "ESP32-S3 at 240 MHz"], compute: "none; a phone or PC steers it over Wi-Fi", sensors: [imu, "MPU6050 IMU", "optional VL53L1X height sensor, MS5611 barometer and PMW3901 optical flow"], ros2: }
models: []
cost: {type: retail, usd: 49, as_of: 2026-12-25, source: "https://www.elecrow.com/litewing-esp32-based-programmable-drone.html"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-09-28, stars: 100, active: true}
use_cases: [education, hobby]
evidence: researched
last_verified: 2026-12-28
---

# LiteWing

A drone the size of a hand, from the Indian electronics site CircuitDigest. The circuit board is the frame: motors, chip and battery sit
straight on it [1]. The firmware grew out of Espressif's ESP-Drone and the [Crazyflie](crazyflie.md), so the Crazyflie's PC program and its
Python library can steer it [1]. That makes it the cheap way into code that later flies a better drone.

## Specs

| Item | Value | Source |
|---|---|---|
| Size, mass | 100 x 100 mm; about 45 g without battery (maker's claims) | [1] |
| Payload | About 25 g with 55 mm propellers (maker's claim) | [1] |
| Chip | ESP32-S3, two cores at 240 MHz, Wi-Fi and Bluetooth LE | [1] |
| Sensor | MPU6050 IMU; pads for a height sensor, barometer and optical flow | [1] |
| Battery | One LiPo cell, 20C or more; charger with up to 1 A on the board | [1] |
| Flight time | Not stated on the page we read | |

`mass_kg` in the frontmatter is without the battery.

## How it works

The IMU feeds the ESP32-S3, which drives each coreless motor through a MOSFET [1]. A phone app steers it over Wi-Fi, so no remote control is
needed. It can also run Betaflight, the firmware of racing drones, or your own Arduino code [1]. With the optional distance sensor
it holds its height. **Its place it holds only with a PC:** a Python program reads the flow sensor over Wi-Fi and sends corrections 50 times a second [5]. The maker's guide aims at 0.15 m to each side, gives no measured result, and
warns that an error of 1 cm/s makes 60 cm in a minute [5].

## What it is used for

Lessons and first experiments with flight code. The maker's wiki goes from the first flight to reading sensors with Python and to a planned
flight path [1].

## Cost and BOM

The assembled drone stands at **$49.00** in the maker's shop at Elecrow, out of stock on 2026-12-25 (type `retail`) [2]. The battery's place in
that price is not clear from the page: ask before you order.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Board, versions 2.5 and 2.6 | In the folder `hardware` | [LiteWing](https://github.com/Circuit-Digest/LiteWing) [3] | CC BY-NC-SA 4.0 |
| Firmware, Arduino and Python examples | C, Arduino, Python | The same [3] | CC BY-NC-SA 4.0 in the only licence file |

**Two licences meet here.** The repository has one licence, which forbids commercial use [3]. The ESP-Drone code that the firmware is based on
is GPL-3.0 [4], which allows it. Whoever wants to sell something based on this starts from ESP-Drone and draws a board of their own.

## Safety

- Hold it by the board and never near the propellers; keep it away from faces and eyes.
- The LiPo cell is charged on the board: stay beside it, and read the page on [batteries](../components/power/battery.md).
- **It does nothing when the cell is empty.** The function that should switch it off has no content, and the correction of the thrust for a sinking voltage is commented out [6]. Land by the clock.
- **The battery plug has no protection against swapped wires** [6]. Check plus and minus with a meter first.
- **Its firmware is older than the repairs in [ESP-Drone](esp-drone.md):** it starts armed, and its receiver does not check for packets that are too short [6]. Give its Wi-Fi a password of your own.
- A weak battery makes it drop out of the air: the maker names a low discharge rating as the usual cause of a lost connection at take-off [1].

## Strengths and limits

- **Strengths:** no wiring; the Crazyflie's Python tools [1]; open board files [3].
- **A supply with little to spare:** 3.3 V come from a linear regulator of 500 mA, with one capacitor of 10 µF at the battery [6]. [Why that matters beside motors](../components/power/voltage-converter.md#33-v-from-one-cell-beside-motors).
- **Limits:** no commercial use [3]; no height or place hold without extra sensors [1]; brushed motors wear out; the shop we read had none left [2].

## Related robots

- [ESP-Drone](esp-drone.md): where its firmware comes from, under the GPL alone. [StampFly](stampfly.md): holds its place without a PC.
- [Crazyflie](crazyflie.md): its model, with better sensors, add-on boards and a ROS 2 stack.
- [Flix](flix.md): the same class, wired by hand, with code written to be read.

## Sources

1. [CircuitDigest: LiteWing wiki](https://circuitdigest.com/wiki/litewing/), accessed 2026-12-25
2. [Elecrow: LiteWing, sold by SemiconLab](https://www.elecrow.com/litewing-esp32-based-programmable-drone.html), accessed 2026-12-25
3. [LiteWing repository: LICENSE, hardware folder and last push](https://github.com/Circuit-Digest/LiteWing), accessed 2026-12-25
4. [ESP-Drone repository: LICENSE](https://github.com/espressif/esp-drone), accessed 2026-12-25
5. [CircuitDigest: holding a place with the positioning module, guide](https://circuitdigest.com/microcontroller-projects/litewing-flight-positioning-module-optical-position-hold-guide), accessed 2026-12-28
6. [LiteWing: board file V2.6.C and firmware at commit be00f91](https://github.com/Circuit-Digest/LiteWing/tree/be00f916ec33d5a4a76cdd4e53558e346165428c), accessed 2026-12-28
