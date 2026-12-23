---
type: robot
name: MOSS
summary: Small printed tracked rover with an SO-101 arm, a bin, a 2D lidar and an on-board computer, built to pick up litter, about $600 to $1,390 in parts. It publishes its bench failures as well as its files, but the hardware licence forbids commercial use.
tags: [tracked, rover, litter, outdoor, so-101, jgb37-520, esp32-s3, jetson-orin-nano, dimos, lidar-odometry, 3d-printed, skid-steer]
category: mobile-manipulator
tier: B
openness: full
maker: Laurent Genoud (Show Robotics), Thailand
year: 2026
license: {hardware: CC-BY-NC-SA-4.0, software: Apache-2.0, docs: CC-BY-4.0}
links: {repo: "https://github.com/metrox-eth/moss", docs: "https://www.showrobotics.ai/moss/build/", cad: "https://github.com/metrox-eth/moss/releases/tag/v0.6-r92", paper: , site: "https://www.showrobotics.ai/moss/"}
specs: {dof: 8, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: 0.32, runtime_h: }
stack: {actuators: "2 x JGB37-520 12 V 90:1 gearmotors with Hall encoders on the tracks; 5 x ST3215 12 V bus servos in the arm; CF35-12 force-controlled gripper servo", mcu: [espressif-esp32-s3, "Adafruit QT Py ESP32-S3 with a Cytron MDD10A motor driver"], compute: "Jetson Orin Nano Super, or Raspberry Pi 5 with a Hailo AI HAT, or Orange Pi Zero 3W (experimental)", sensors: ["SLAMTEC RPLIDAR C1 2D lidar", "Intel RealSense D455 or Orbbec Gemini 2 depth camera", "USB wrist camera", "Hall encoders on the motors", "INA219 battery voltage sensor"], sim_models: ["MJCF (MOSS repo, simulation/mujoco; not calibrated)"], ros2: none}
cost: {type: bom, usd: 1390, as_of: 2026-12-18, source: "https://github.com/metrox-eth/moss#build-options"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-12-22, stars: 187, active: true}
use_cases: [hobby, teleop, manipulation, navigation, data-collection]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/metrox-eth/moss", title: MOSS repository README, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/BOM.md", title: MOSS bill of materials (R92), accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/Software.md", title: MOSS software guide, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/docs/base.md", title: MOSS tracked base guide, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/docs/build/WIRING.md", title: MOSS wiring guide, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/docs/litter.md", title: MOSS litter mission guide, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/docs/arm.md", title: MOSS arm guide, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/blob/main/CHANGELOG.md", title: MOSS changelog, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/tree/main/simulation/dual_shoulder", title: MOSS shoulder load and tipping simulations, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/tree/main/hardware/power/custom-3s4p-battery", title: MOSS custom battery guide, accessed: 2026-12-18}
  - {url: "https://www.showrobotics.ai/moss/", title: MOSS project page and build log, accessed: 2026-12-18}
  - {url: "https://github.com/metrox-eth/moss/issues/2", title: "MOSS issue #2: shoulder strength and weights", accessed: 2026-12-18}
---

# MOSS

A small, mostly printed tracked rover that carries one [SO-101](so-101.md) arm, a bin, a 2D lidar, a depth
camera and a computer, built to pick up litter [1]. Laurent Genoud of Show Robotics in Thailand has
designed it in public since September 2026, partly with OpenAI's Codex [1]. It is a young prototype, but
it publishes its measurements and failures: worth reading before you put an arm on a small outdoor base.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | V0.6 / R92 (October 2026) with Jetson and RealSense | [1] |
| Degrees of freedom | 8 counted: 2 tracks, 5 arm joints, gripper | [2] |
| Drive | 2 printed TPU tracks, skid steer, each on a JGB37-520 gearmotor (12 V, 90:1, 110 rpm, Hall encoder) | [2] |
| Speed | 0.32 m/s flat out, measured by the maker; the code still holds a 0.45 m/s placeholder | [4][11] |
| Arm, gripper | SO-101 with five 12 V ST3215 servos; NormaCore parallel gripper widened to 90 mm; 768 g together, weighed by the maker | [2][9] |
| Mass | About 4.2 kg for the September prototype (maker's figure); the current build has not been weighed | [12] |
| Sensors | RPLIDAR C1; RealSense D455 or Orbbec Gemini 2 in the nose; USB camera in the hand; motor encoders | [2] |
| Battery | 3S4P Li-ion with BMS and a 15 A fuse. The maker's own pack: 20 Ah and 219 Wh from the cell ratings, 910 g weighed | [2][10] |
| Runtime | Not measured; 1.5 to 2 h is a planning estimate | [10] |

## How it works

**Drive.** An ESP32-S3 board sends power levels to a Cytron MDD10A driver, with no speed control loop
[2][3]. Loaded tracks are hard to start: the first motors, 56:1 on a 3 A driver, did not move them at 25%
power [8], and the present 90:1 motors on a 10 A driver need 40% [4]. Pivots therefore run at full power
[4]; on gravel they dug in, so the rover now drives arcs [11]. Position comes from lidar odometry with
[KISS-ICP](../software/kiss-icp.md), because the encoders are not calibrated as shipped [3][4].

**Arm.** The rover drives the object to one fixed pick pose; the arm does not reach for it [6]. That pose
is a stretch, 0.18 m past the front of the tracks. In the maker's simulation the shoulder servo holds
0.92 N·m there, against a continuous rating of 0.98 N·m, almost all of it the arm's own weight; picking
about 6 cm closer would halve the servo's heating [9].

**Software.** Everything runs on board under [dimOS](https://github.com/dimensionalOS/dimos), a Python
robot framework, not ROS 2 [3]. Its modes run from gamepad driving through mapping and exploration to a
litter mission [3][6]. dimOS is pinned to one commit, because later ones moved parts that MOSS needs [3].

## What it is used for

Picking up street litter, so far in single runs reported by the maker:

- 26 November 2026: driven with two VR controllers, it binned a box, paper and a can in one take [8].
- 8 December 2026: first autonomous pickups outdoors, on gravel. The gripper lifted litter in 6 of 7
  attempts, with 3 drops confirmed; one full sequence ran from a single start, in 87.9 s [11]. The code
  for this run is not public, and the README of 14 December still calls it the next milestone [1].

## Cost and BOM

Parts estimates by the maker, read 2026-12-18. The base with arm, lidar and battery is about $460 [1]. The
project page gives another third option, a Pi 5 with a MightyCam for $400 [11].

| Computer and depth camera | Adds (USD) | Total (USD, BOM) |
|---|---|---|
| Jetson Orin Nano Super, RealSense D455 | 930 | about 1,390 |
| Raspberry Pi 5, Hailo AI HAT, Orbbec Gemini 2 | 740 | about 1,200 |
| Orange Pi Zero 3W, MightyCam (experimental) | 140 | about 600 |

## Building it

**Difficulty 3:** over 100 printed parts (PETG, PLA, TPU), bearings, cut steel axles, power wiring,
firmware to flash and servo IDs to set [2][5][8]. At least one other builder has one driving; kits are
only announced [1].

- Buy the 12 V, 110 rpm motor. JGB37-520 is a family name, and the ratio alone does not identify it [2].
- On a Jetson, `pyrealsense2` from PyPI installs but does not import under JetPack 6 [3].
- The custom battery means spot-welding twelve lithium cells; its guide warns off the inexperienced [10].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Mechanical design | Fusion, STEP, STL, 3MF plates | [release v0.6-r92](https://github.com/metrox-eth/moss/releases/tag/v0.6-r92) [1] | CC BY-NC-SA 4.0 since 2026-11-01; earlier copies CERN-OHL-S-2.0 |
| MOSS Core controller board | KiCad, Gerbers; never built, on hold. Version V1C has a pin error and must not be made | `hardware/electronics/` [1][8] | CC BY-NC-SA 4.0 |
| Firmware, robot code, simulation code | Arduino C++, Python | [repository](https://github.com/metrox-eth/moss) [1] | Apache-2.0 |
| Documents, media | Markdown, images | [1] | CC BY 4.0 |

**Reuse in one line:** you may build it and share changed design files under the same licence, but not use
the CAD or board files commercially, for example in a kit you sell; the Apache-2.0 code has no such limit.

## Strengths and limits

- **Strengths:** computer, lidar, depth camera and arm on one small outdoor base [2]; failures and bench
  figures in the open [4][8]; hard to tip: in the maker's simulation it takes 1.09 kg held out sideways
  [9].
- **Limits:** the stop button is only an input to the ESP32, so it stops the tracks through firmware, cuts
  no power and does not stop the arm [5]. The last 20 cm of an approach run on odometry alone, and no
  camera checks the grasp [6]. The robot's geometry values ship as placeholders [3].

## What to reuse

- Two timeouts in series after the last command, 0.5 s in the host and 0.3 s in the ESP32 [4].
- A table of forbidden arm poses, swept from the CAD in MuJoCo, that keeps the arm off its own robot [7].
- A start-up check that refuses to launch with a missing board, a silent lidar or a low battery [3].

## Related robots

- [LeKiwi](lekiwi.md), [OHHO OmniBot](ohho-omnibot.md), [Haller](haller.md): SO-101 arms on wheeled bases.
- [NanoSaur](nanosaur.md): a smaller printed tracked robot, on ROS 2.
- Moss v1, an older LeRobot arm from Tau Robotics, is unrelated.

## Sources

1. [MOSS repository README](https://github.com/metrox-eth/moss), accessed 2026-12-18
2. [MOSS bill of materials (R92)](https://github.com/metrox-eth/moss/blob/main/BOM.md), accessed 2026-12-18
3. [MOSS software guide](https://github.com/metrox-eth/moss/blob/main/Software.md), accessed 2026-12-18
4. [MOSS tracked base guide](https://github.com/metrox-eth/moss/blob/main/docs/base.md), accessed 2026-12-18
5. [MOSS wiring guide](https://github.com/metrox-eth/moss/blob/main/docs/build/WIRING.md), accessed 2026-12-18
6. [MOSS litter mission guide](https://github.com/metrox-eth/moss/blob/main/docs/litter.md), accessed 2026-12-18
7. [MOSS arm guide](https://github.com/metrox-eth/moss/blob/main/docs/arm.md), accessed 2026-12-18
8. [MOSS changelog](https://github.com/metrox-eth/moss/blob/main/CHANGELOG.md), accessed 2026-12-18
9. [MOSS shoulder load and tipping simulations](https://github.com/metrox-eth/moss/tree/main/simulation/dual_shoulder), accessed 2026-12-18
10. [MOSS custom battery guide](https://github.com/metrox-eth/moss/tree/main/hardware/power/custom-3s4p-battery), accessed 2026-12-18
11. [MOSS project page and build log](https://www.showrobotics.ai/moss/), accessed 2026-12-18
12. [MOSS issue #2: shoulder strength and weights](https://github.com/metrox-eth/moss/issues/2), accessed 2026-12-18
