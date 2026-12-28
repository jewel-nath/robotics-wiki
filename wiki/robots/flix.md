---
type: robot
name: Flix
summary: Oleg Kalachev's palm-sized quadcopter from an ESP32 board, four small motors and a printed frame, with about 2,000 lines of readable Arduino code and a Gazebo simulation; the best open drone for learning how flight control works.
tags: [flight-control, low-cost, esp32, arduino, gazebo, 3d-printed]
keywords: [drone, quadcopter, okalachev, esp32-mini, brushed-motor, 8520, mavlink, qgroundcontrol, pyflix, from-scratch, education]
types: [drone]
tier: B
drive: [flying]
openness: partial
maker: Oleg Kalachev
year: 2023
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/okalachev/flix", docs: "https://github.com/okalachev/flix/blob/master/docs/usage.md", cad: "https://github.com/okalachev/flix/tree/master/docs/assets", paper: , site: "https://quadcopter.dev", shop: }
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [small-drone-motor, "4 x 8520 brushed motors, 3.7 V, each switched by a MOSFET, with 65 mm propellers"], mcu: [espressif-esp32, "ESP32 Mini board; ESP32-S3 and C3 boards work too"], compute: "none; a phone or PC steers it over Wi-Fi", sensors: [imu, "GY-91, ICM-20948 or MPU-6050 board"], ros2: none}
models:
  - {format: [sdf], shows: "drone, runs its own flight code", url: "https://github.com/okalachev/flix/tree/master/gazebo/models/flix", license: none}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-12-26, stars: 2656, active: true}
use_cases: [education, hobby, research]
evidence: researched
last_verified: 2026-12-28
---

# Flix

Flix is a small quadcopter made from parts that any electronics shop has: an ESP32 board, an IMU board, four brushed motors, four
MOSFETs and a printed frame [1]. Its author made it for teaching. The firmware is about 2,000 lines of Arduino code, short enough to read in
an evening, and the same code flies in a Gazebo simulation [1].

## Specs

| Item | Value | Source |
|---|---|---|
| Version described | 1.1, with the printed frame; `dof: 4` counts the four motors | [1] |
| Motors, propellers | 4 x 8520, exactly 3.7 V; propellers of 65 or 55 mm | [1] |
| Battery | One LiPo cell, 1000 mAh and 25C or more recommended | [1] |
| Control | USB gamepad, remote control or phone; MAVLink over Wi-Fi or ESP-NOW | [1] |
| Mass, flight time | Not stated; the simulator's model has 65 g | [4] |
| Loop | 1,000 Hz, tied to the IMU; motors switched at 78 kHz | [4] |

## How it works

The IMU tells how the drone turns and leans. The ESP32 compares that with what the pilot wants and sets the speed of each motor through its
MOSFET. There is no flight controller to buy: this board is it [1]. It speaks MAVLink, so the program QGroundControl shows its state and can
steer it, and a Python library, pyflix, reads data and flies it by script [1][2].

The flight core itself, from the IMU to the motors, is about 1,000 lines (counted by us [4]). Its filter uses the accelerometer to find level **only on the ground.** In the air it pulls slowly towards level, since a pilot keeps the drone more or less so [4].
That is simple and fine by hand, and wrong for a drone that flies by itself.

It holds its angle, not its height or place. Position control is planned, and a board of its own, Flix2, is in development [1]. Others have added it in copies: teams at a camp in 2026 held a place with a camera above the drone [1], and Open32Drone uses a
[flow sensor](../components/sensors/optical-flow.md) [7].

## What it is used for

Courses: the author shows its use at a school camp in 2025 and writes a textbook on flight control beside it [1].

## Cost and BOM

The repository lists every part but no prices [1], so none is given here. All of them are cheap modules of the kind that many sellers have.

## Building it

- **Solder and print.** The tools are a 3D printer, a soldering iron, screwdrivers and a multimeter [1]. The author says plainly that it
  is not easy to put together and set up.
- **MOSFETs decide.** The parts list names one maker's 100N03A and warns that others under the same number may not work [1].
- **Motors for exactly 3.7 V.** With 6 V motors the first drone was weak and flew for 20 to 30 seconds [6].
- **It does not fly? Go in this order:** the real rate of the IMU (the command `imu` prints it, about 1,000), the voltage and kind of the motors, their direction, loose motors, and only then the gains [1][3][6].
- **Mind the photos.** Those in the assembly guide show an early build whose motors turn the other way round; follow the table [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Firmware, simulation, Python library | Arduino C++, Gazebo, Python | [flix](https://github.com/okalachev/flix) [1] | **None in the repository** |
| Frame | STL, STEP | `docs/assets` [1] | None |
| Wiring | Drawings | README [1] | None |

**No licence, on purpose.** The author wrote in September and October 2026 that they want no commercial use before their own board is out, have nothing against hobby use, and plan MIT or GPL after that [5]. For your own drone that is enough. Do not put the code into a
product. Copies of Flix that carry a licence file of their own cannot give what its author has not given.

## Safety

- Take the propellers off before any motor test, as its guide asks [2]. Small ones cut too: wear eye protection.
- The battery is a bare LiPo cell: see [batteries](../components/power/battery.md).
- **Nothing happens when the battery runs low,** and the code switches off the chip's own reset for low voltage [4]. Land by the clock.
- Fly it over a soft floor, away from faces: [tests in order](../guides/test-a-small-drone.md). The law on drones may count outdoors, small or not.

## Strengths and limits

- **Strengths:** all of the control loop in readable code [1]; simulation with the same code [1]; active, last change on 2026-12-26 [1]; many copies by others fly, with films [1].
- **Limits:** no licence; hand wiring; no hold of height or place [1]; part of the talk about it is in Russian [1].

## What to reuse

- The way the simulation compiles the very code of the drone, so what flies there flies on the robot.
- A command line over Wi-Fi for calibration and logs [2].

## Related robots

- [StampFly](stampfly.md) and [SparrowFlight](sparrowflight.md): height or place hold on board, with a licence. [Every flight firmware for an ESP32](../guides/choose-a-flight-firmware-for-an-esp32.md) compared.
- [LiteWing](litewing.md): the same class on a finished board, without wiring.
- [Crazyflie](crazyflie.md): the finished research drone of this size.
- [Holybro X500 V2](holybro-x500-v2.md): the next step, with a real autopilot and payload.

## Sources

1. [Flix repository: README, parts list and last push](https://github.com/okalachev/flix), accessed 2026-12-25
2. [Flix: usage, set-up and motor tests](https://github.com/okalachev/flix/blob/master/docs/usage.md), accessed 2026-12-25
3. [Flix: assembly guide](https://github.com/okalachev/flix/blob/master/docs/assembly.md), accessed 2026-12-25
4. [Flix at commit ef4756b: source code](https://github.com/okalachev/flix/tree/ef4756b5407a3fa33f6866b188ceb266ca6bc6f2/flix), accessed 2026-12-28
5. Flix, [issue 47](https://github.com/okalachev/flix/issues/47) and [issue 48](https://github.com/okalachev/flix/issues/48): the author on the licence, 2026-09-28 and 2026-10-14, accessed 2026-12-28
6. [Oleg Kalachev: how Flix was made, on Habr](https://habr.com/en/articles/814127/), accessed 2026-12-28
7. [Open32Drone: a drone of Northwestern Polytechnical University on Flix's flight code](https://github.com/npu-ius-lab/open32drone), accessed 2026-12-28
