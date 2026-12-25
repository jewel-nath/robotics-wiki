---
type: robot
name: Waveshare RoArm-M2
summary: Waveshare's light desk arm of carbon fibre and aluminium with ST3215 bus servos and an ESP32 that solves its own kinematics; from about $180, with open firmware, a web page to steer it and ROS 2 with MoveIt 2.
tags: [ros2, moveit, esp32, low-cost, beginner-friendly]
keywords: [waveshare, roarm, roarm-m2-s, roarm-m2-pro, desk-arm, st3215, st3235, bus-servo, esp-now, json, moveit2, kit]
types: [robot-arm]
tier: B
drive: []
openness: software-only
maker: Waveshare
year:
license: {hardware: , software: AGPL-3.0, docs: }
links: {repo: "https://github.com/waveshareteam/roarm_m2", docs: "https://docs.waveshare.com/RoArm-M2-GA", cad: , paper: , site: "https://www.waveshare.com/roarm-m2-s.htm", shop: "https://www.waveshare.com/roarm-m2-s.htm"}
specs: {arms: 1, dof: 4, payload_kg: 0.5, reach_mm: 508, mass_kg: 0.93, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [feetech-sts3215-12v, "5 bus servos: ST3215 in the M2-S, ST3235 in the M2-Pro"], mcu: [espressif-esp32, "ESP32 on its own driver board"], compute: "none needed; a PC or Raspberry Pi for ROS 2", sensors: ["12-bit encoder in each servo"], ros2: official}
models:
  - {format: [urdf], shows: "arm, with MoveIt 2", url: "https://github.com/waveshareteam/roarm_ws_em0/tree/ros2-humble/src/roarm_main/roarm_description/urdf", license: MIT}
cost: {type: kit, usd: 179.99, as_of: 2026-12-25, source: "https://www.waveshare.com/roarm-m2-s.htm"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2025-01-13, stars: 43, active: false}
use_cases: [education, manipulation, hobby, teleop]
evidence: vendor-claim
last_verified: 2026-12-25
---

# Waveshare RoArm-M2

A small arm with a base, shoulder, elbow and gripper, light enough to stand on a mobile robot [1][2]. Its ESP32 works out the joint angles itself: you
send the point where the hand should go, from a web page, over USB or by radio [2]. That makes it the quickest arm to start with, for simple picking.
For learning from demonstrations the [SO-101](so-101.md) is the better buy.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 3 and the gripper (maker's count: 3+1); `dof: 4` | [1] |
| Reach | 1017 mm across the full circle, so about 508 mm to one side (computed) | [1] |
| Payload | 0.5 kg at 0.5 m (maker's claim) | [1] |
| Mass | 930 g without the desk clamp, by the maker's documents; the shop page says 826 g for the M2-S | [1][4] |
| Repeatability | About ±4 mm with the same load (maker's claim) | [1] |
| Supply | 7 to 12.6 V; a 12 V, 5 A adapter comes with it | [1] |

The maker's README claims a repeatability of 0.088°. That is only the step of a 12-bit encoder, 360° / 4096 (computed); the ±4 mm are what a builder gets.

## How it works

The base turns; two servos together lift the shoulder; one moves the elbow and one the gripper [2]. All are [ST3215 bus servos](../components/motors/feetech-sts3215.md) or,
in the M2-Pro, ST3235 with a metal case [3]. There is no wrist, so the gripper cannot turn or stay level by itself. Commands are short JSON lines over
USB, Wi-Fi or ESP-NOW. For ROS 2 there is a workspace with [MoveIt 2](../software/manipulation/moveit2.md) [2].

## What it is used for

Lessons, small pick-and-place, and an arm for a rover: the maker sells it on its own [UGV](waveshare-ugv-rover.md) [5].

## Cost and BOM

**$179.99 to $299.99** in the maker's shop on 2026-12-25 (type `kit`) [4]. The page covers the M2-S and the M2-Pro; we read the lowest price as the M2-S.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ESP32 firmware | Arduino C++ | [roarm_m2](https://github.com/waveshareteam/roarm_m2) [2] | AGPL-3.0 in the licence file; the README says GPL-3.0 |
| ROS 2 workspace | ROS 2 | [roarm_ws_em0](https://github.com/waveshareteam/roarm_ws_em0) | No licence file found |
| Arm | CAD not checked | | |

## Strengths and limits

- **Strengths:** useful within minutes; strong for its mass; solves its own kinematics [2].
- **Limits:** no wrist; ±4 mm [1]; firmware without a change since January 2025 [2]; no licence on the ROS 2 code.
- **Fingers:** the shoulder has two servos of 30 kg·cm each (maker's claim [3]). Clamp it to the desk, keep faces out of its circle, and pull the plug to stop it.

## What to reuse

Two servos side by side on the joint that carries the most, and the kinematics on the microcontroller, so that any computer can send plain
coordinates.

## Related robots

- [SO-101](so-101.md): six joints, printed, with LeRobot.
- [OpenManipulator-X](openmanipulator-x.md): the same size of arm for ROS, with better servos and a higher price.
- [Waveshare UGV Rover](waveshare-ugv-rover.md): the base for it.

## Sources

1. [Waveshare docs: RoArm-M2, specifications](https://docs.waveshare.com/RoArm-M2-GA), accessed 2026-12-25
2. [roarm_m2 repository: LICENSE, README and last push](https://github.com/waveshareteam/roarm_m2), accessed 2026-12-25
3. [CNX Software: RoArm-M2-S and M2-Pro, 2024-11-23](https://www.cnx-software.com/2024/11/23/waveshare-roarm-m2-esp32-robotic-arms-offer-four-degrees-of-freedom-various-servo-options/), accessed 2026-12-25
4. [Waveshare: RoArm-M2-S, product page](https://www.waveshare.com/roarm-m2-s.htm), accessed 2026-12-25
5. [Waveshare: UGV Rover, product page](https://www.waveshare.com/ugv-rover.htm), accessed 2026-12-25
