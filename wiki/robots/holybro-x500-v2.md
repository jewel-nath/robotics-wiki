---
type: robot
name: Holybro X500 V2 (PX4 Development Kit)
summary: Holybro's 500 mm carbon-fibre quadcopter kit with a Pixhawk 6C, screwed together without soldering; the drone that PX4's own documents build step by step, with room for a companion computer.
tags: [flight-control, gazebo, outdoor, ros2]
keywords: [drone, quadcopter, holybro, x500, pixhawk, pixhawk-6c, pixhawk-6x, px4, ardupilot, gz_x500, carbon-fibre, kit, uav]
types: [drone]
tier: B
drive: [flying]
openness: software-only
maker: Holybro
year:
license: {hardware: , software: BSD-3-Clause, docs: }
links: {repo: "https://github.com/PX4/PX4-Autopilot", docs: "https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c", cad: , paper: , site: "https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2", shop: "https://newbeedrone.com/products/holybro-x500-v2-full-kit-pixhawk-6c915mhz-telemetry-radio"}
specs: {arms: , dof: 4, payload_kg: 1, reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: 0.3}
stack: {actuators: "4 x Holybro 2216 KV920 brushless motors with 1045 propellers and 20 A BLHeli_S ESCs", mcu: "Pixhawk 6C flight controller (or 6X)", compute: "none in the kit; mounting holes for a Raspberry Pi 4 or Jetson Nano", sensors: [gps, imu, "GPS module (M8N or M10, by listing)"], ros2: official}
models:
  - {format: [sdf], shows: "X500, which PX4 starts as gz_x500", url: "https://github.com/PX4/PX4-gazebo-models/tree/main/models/x500", license: BSD-3-Clause}
cost: {type: kit, usd: 999.99, as_of: 2026-12-25, source: "https://newbeedrone.com/products/holybro-x500-v2-full-kit-pixhawk-6c915mhz-telemetry-radio"}
build: {difficulty: 1, hours: 0.5, print_hours: }
maturity: {last_commit: 2026-12-24, stars: 13316, active: true}
use_cases: [research, education, navigation, hobby]
evidence: researched
last_verified: 2026-12-25
---

# Holybro X500 V2 (PX4 Development Kit)

A quadcopter kit with a 500 mm frame of carbon fibre, sold by Holybro with motors, speed controllers, flight controller, GPS and radio
[1]. It is one of the three developer kits that PX4's documents name, and they show its assembly with photos [2][3]. For a builder it is
the plain way to a drone that carries a computer and runs open software.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | With the Pixhawk 6C; `dof: 4` counts the four motors | [1] |
| Frame | 500 mm from motor to motor; plates 144 x 144 mm, 2 mm carbon fibre; arms of 16 mm tube | [1] |
| Mass | 610 g for the frame kit alone (maker's claim); the whole drone is not stated | [1] |
| Flight time | About 18 minutes of hover with a 5000 mAh battery and no load (maker's claim) | [1] |
| Payload | About 1 kg with a 4S 5000 mAh battery at 70% throttle (maker's claim). PX4's page says 1.5 kg | [1][2] |
| Motors, propellers | 4 x 2216 KV920, 1045 propellers, 20 A BLHeli_S speed controllers | [1] |
| Battery | 4S, 2000 to 5000 mAh, **not in the kit** | [1] |

Holybro's figure for the payload stands in the frontmatter, because it says under which conditions it holds.

## How it works

The Pixhawk 6C holds the drone in the air. It comes with [PX4](../software/firmware/px4.md) and also runs
[ArduPilot](../software/firmware/ardupilot.md) [1]. The motors and speed controllers are fixed on the arms already and plug into a power
board, so nothing is soldered [1]. Two rails and a plate with holes carry a Raspberry Pi 4, a Jetson Nano or a depth camera [1].

PX4 brings a model of this drone for Gazebo, which the build command `make px4_sitl gz_x500` starts, so a program can fly in simulation
first ([PX4](../software/firmware/px4.md)). A companion computer talks to PX4 over ROS 2 or [MAVROS](../software/ros2/mavros.md).

## What it is used for

- A base for your own computer, camera and code: PX4's page recommends it for that [2].
- Learning PX4 on a frame for which the documents have an assembly guide and ready settings [3].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| With Pixhawk 6C, 915 MHz radio, NewBeeDrone | 999.99 | kit | 2026-12-25 | [4] |
| With Pixhawk 6X, 915 MHz radio, Pyrodrone | 1,149.99 | kit | 2026-12-25 | [5] |

Battery, charger and remote control come on top. Holybro's own shop answered our script with a refusal, so its price was not read. **Order the
radio for your country:** 915 MHz is not allowed everywhere.

## Building it

Hand tools and about 30 minutes (maker's claim) [1]. PX4's guide warns about two places: the numbered arms belong to their side, and the
propellers with a silver mark belong on the motors with the same mark [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Flight software | C++ | [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) [6] | BSD-3-Clause |
| Assembly and set-up guide | Web | PX4 docs [3] | Not checked |
| Frame, motors, flight controller | Not published as files that we found | [1] | None stated |

## Safety

- PX4 tells beginners to keep people at least 100 m away on the first flight, to bring somebody with experience and to read the law first:
  many countries ask for a licence or a registration [7].
- Take the propellers off for every test on the bench.
- Charge its LiPo battery as the page on [batteries](../components/power/battery.md) says.

## Strengths and limits

- **Strengths:** no soldering [1]; documents, simulation model and flight software from one project [3]; real payload.
- **Limits:** the hardware is a product, not an open design; too large for a room; nothing on it sees obstacles until you add a sensor.

## Related robots

- [ModalAI Starling 2](modalai-starling-2.md): small enough for indoors, with cameras and computer in it, and sold ready to fly.
- [StampFly](stampfly.md), [Flix](flix.md) and [LiteWing](litewing.md): palm-sized, to learn how flight control works. [What decides their parts](../guides/choose-parts-for-a-small-indoor-drone.md).
- [Crazyflie](crazyflie.md): the small one for swarms.

## Sources

1. [Holybro docs: PX4 Development Kit X500 V2](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2), accessed 2026-12-25
2. [PX4 docs: developer kits](https://docs.px4.io/main/en/dev_kits/), accessed 2026-12-25
3. [PX4 docs: Holybro X500 V2 with Pixhawk 6C, assembly](https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c), accessed 2026-12-25
4. [NewBeeDrone: X500 V2 full kit, Pixhawk 6C](https://newbeedrone.com/products/holybro-x500-v2-full-kit-pixhawk-6c915mhz-telemetry-radio), accessed 2026-12-25
5. [Pyrodrone: X500 V2 kit, Pixhawk 6X](https://pyrodrone.com/products/holybro-x500-v2-pixhawk-development-kit-with-the-pixhawk-6x-standard-m10-gps-915mhz-telemetry-radio), accessed 2026-12-25
6. [PX4-Autopilot repository: LICENSE and last push](https://github.com/PX4/PX4-Autopilot), accessed 2026-12-25
7. [PX4 docs: first flight guidelines](https://docs.px4.io/main/en/flying/first_flight_guidelines), accessed 2026-12-25
