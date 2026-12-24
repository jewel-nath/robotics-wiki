---
type: robot
name: Blue Robotics BlueBoat
summary: Blue Robotics' 1.2 m robot boat with two hulls, 15 kg for batteries and instruments and up to 62 hours at sea by its maker's figures; the open software of the BlueROV2 on the water, for surveys and research.
tags: [raspberry-pi, outdoor]
keywords: [boat, usv, asv, uncrewed-surface-vessel, catamaran, water-robot, blue-robotics, ardurover, blueos, navigator, bathymetry, sonar, survey, marine]
types: [water-robot]
tier: B
drive: [thrusters]
openness: software-only
maker: Blue Robotics
year:
license: {hardware: , software: "AGPL-3.0-only or a custom licence (BlueOS); GPL-3.0 (ArduRover)", docs: }
links: {repo: "https://github.com/bluerobotics/BlueOS", docs: "https://bluerobotics.com/store/boat/blueboat/blueboat/", cad: "https://bluerobotics.com/store/boat/blueboat/blueboat/", paper: , site: "https://bluerobotics.com/store/boat/blueboat/blueboat/", shop: "https://bluerobotics.com/store/boat/blueboat/blueboat/"}
specs: {arms: , dof: 2, payload_kg: 15, reach_mm: , mass_kg: 14.5, size_mm: "1200 x 930 x 460", speed_mps: 3, runtime_h: 18}
stack: {actuators: "2 x Blue Robotics M200 motors with weedless propellers and Basic ESC 500", mcu: , compute: [raspberry-pi, "Raspberry Pi 4 (2 GB) under a Blue Robotics Navigator board"], sensors: [gps, "u-blox NEO-M9N GPS", "two compasses and IMU on the Navigator", "current and voltage sensor"], sim_models: [], ros2: }
cost: {type: kit, usd: 4650, as_of: 2026-12-25, source: "https://bluerobotics.com/store/boat/blueboat/blueboat/"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-21, stars: 482, active: true}
use_cases: [research, navigation, industry]
evidence: vendor-claim
last_verified: 2026-12-25
---

# Blue Robotics BlueBoat

A boat without a crew, for measuring the bottom of lakes and coasts, carrying instruments and testing navigation code [1]. It has two hulls,
which come apart for transport. It steers like a robot with two driven wheels: one propeller on each side, and no rudder. The computer and the
software are those of the [BlueROV2](bluerov2.md) [1].

## Specs

All figures are the maker's claims [1].

| Item | Value |
|---|---|
| Size, ready to go | 1200 x 930 x 460 mm |
| Mass | 14.5 kg without batteries and load |
| Load | 15 kg, batteries included |
| Speed | 3 m/s at most, with two batteries and no load |
| Endurance at 1 m/s, no load | 18 hours or 65 km with 2 batteries (2.4 kg); 62 hours or 220 km with 8 (9.3 kg) |
| Radio | Up to 250 m with the antennas supplied; over 800 m with directional ones |
| Depth in the water | 320 mm at full load |

The frontmatter has the time with two batteries. The front of the page says "over 60 hours", which needs eight, so 9.3 of the 15 kg.

## How it works

ArduRover, the version of [ArduPilot](../software/firmware/ardupilot.md) for vehicles and boats, follows points on a map with GPS and two compasses
[1]. It runs on a Raspberry Pi 4 with BlueOS. The hulls and propellers are shaped so that weeds slide off. The space between the hulls is free for
instruments, with a fused supply for them [1].

## What it is used for

Surveys of depth with a sonar, science, and development of robot software on water [1].

## Cost and BOM

From **$4,650.00** in the maker's shop on 2026-12-25 (type `kit`) [1]. The base station, batteries, charger, gamepad and sonar are choices on the same
page.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| BlueOS | Python, web | [BlueOS](https://github.com/bluerobotics/BlueOS) [2] | AGPL-3.0-only or a custom licence, by its SPDX line |
| ArduRover | C++ | [ArduPilot](../software/firmware/ardupilot.md) | GPL-3.0 |
| 3D models of boat, hulls and brackets; wiring drawing | Zip files, PDF | Product page [1] | None stated |

## Safety

Our own advice, not the maker's:

- The propellers of a boat that waits for its next point can start at any time. Switch the motors off before you lift it.
- Plan what it does when the radio is lost, and try that near the shore first.
- Other boats do not expect it. Ask the harbour or the owner of the water, and make it easy to see.

## Strengths and limits

- **Strengths:** carries its own weight; days at sea with enough batteries [1]; open autopilot and computer [2].
- **Limits:** short radio range as delivered [1]; the hulls are moulded, so nobody copies them at home; all figures come from the maker.

## What to reuse

Two hulls with one motor each: it turns on the spot and needs no rudder, so ground-robot code fits. A do-it-yourself boat can start with
the same autopilot and two foam or pipe hulls.

## Related robots

- [BlueROV2](bluerov2.md): under the water, with the same computer and software.
- [OpenMantaClaus](openmantaclaus.md): a cheap robot that swims on its own.

## Sources

1. [Blue Robotics: BlueBoat, product page with specifications](https://bluerobotics.com/store/boat/blueboat/blueboat/), accessed 2026-12-25
2. [BlueOS repository: LICENSE.md and last push](https://github.com/bluerobotics/BlueOS), accessed 2026-12-25
