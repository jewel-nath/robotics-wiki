---
type: robot
name: XGO (Luwu) and Yahboom DOGZILLA
summary: Small 12-joint bus-servo robot dogs with a Raspberry Pi, some with an arm; Luwu now publishes its ESP32 motion firmware, mjlab training and models, while Yahboom's DOGZILLA ships courses and no licensed code.
tags: [raspberry-pi, esp32, sim-to-real, mujoco, ready-made]
keywords: [xgo, xgo-lite3, xgo-mini2s, xgo-mini2sw, luwu, yahboom, dogzilla, quadruped, robot-dog, mjlab]
types: [robot-dog]
tier: B
drive: [legs]
openness: software-only
maker: Luwu Dynamics; Yahboom (DOGZILLA)
year:
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/LuwuDynamics/xgodog_firmware", docs: "https://github.com/LuwuDynamics/xgodog_firmware/blob/main/docs/api_en.md", cad: , paper: , site: "https://www.xgorobot.com/", shop: "https://www.robotshop.com/products/xgo-lite3-quadruped-robot"}
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: 2}
stack: {actuators: "Luwu's own serial bus servos (12 in the legs, 3 more for an arm); DOGZILLA: 12 bus servos with angle feedback", mcu: [espressif-esp32, "ESP32 motion controller (XGO)"], compute: [raspberry-pi, "Raspberry Pi CM4 or CM5 (XGO); Raspberry Pi 5 (DOGZILLA)"], sensors: [imu, "joint position and current sensors (XGO-Lite3, per the shop)"], ros2: community}
models:
  - {format: [urdf, mjcf], shows: "XGO-Lite3, mini2S, mini2SW and other Luwu robots", url: "https://github.com/LuwuDynamics/luwu_description", license: none}
  - {format: [urdf, mjcf], shows: "the same robots, for mjlab", url: "https://github.com/LuwuDynamics/luwu_mjlab/tree/main/src/assets/robots", license: Apache-2.0}
cost: {type: retail, usd: 739, as_of: 2026-12-30, source: "https://www.robotshop.com/products/xgo-lite3-quadruped-robot"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-11, stars: 11, active: true}
use_cases: [education, hobby, reinforcement-learning]
evidence: vendor-claim
last_verified: 2026-12-30
---

# XGO and DOGZILLA

A family of desk-size robot dogs on the makers' own bus servos, sold finished, with a Raspberry Pi for vision
and voice [1][5]. In December 2026 Luwu published the ESP32 motion firmware and an mjlab training project with
models [2][3], which makes XGO far more open than before.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 in the legs; XGO-Lite3 adds a 3-joint arm; the mini2SW has wheels at the feet | [1][2] |
| Compute | ESP32 for motion, Raspberry Pi CM5 for the application (Lite3) | [2][4] |
| Sensors | 6-axis IMU, joint position and current sensors (Lite3, per the shop) | [4] |
| Run time | about two hours, depending on use (Lite3, per the shop) | [4] |
| DOGZILLA | 12 joints, bus servos with angle feedback, Raspberry Pi 5, lidar on the S2 | [5] |

## How it works

The firmware finds the servo type, IMU and wheel motors at start-up and serves motion, BLE and UART commands;
zero positions survive a normal flash [2]. A serial protocol reads and writes joint angles and feet positions
[6]. **luwu_mjlab** trains walking and turn-over tasks on an NVIDIA card and shows sim and real clips of one
model [3]. The Python library is [xgo_doglib](https://github.com/LuwuDynamics/xgo_doglib) [7].

## What it is used for

Teaching, AI demos and hobby work [1][5].

## Cost and BOM

RobotShop lists XGO-Lite3 at USD 739 [4]. No parts list is published.

## Building it

Sold assembled, so no difficulty is given.

## What is open

| Item | Where | Licence |
|---|---|---|
| Motion firmware | [xgodog_firmware](https://github.com/LuwuDynamics/xgodog_firmware) [2] | Apache-2.0 |
| Training and models | [luwu_mjlab](https://github.com/LuwuDynamics/luwu_mjlab) [3] | Apache-2.0 |
| Models alone | [luwu_description](https://github.com/LuwuDynamics/luwu_description) [8] | no licence file |
| DOGZILLA courses | [YahboomTechnology/DOGZILLA](https://github.com/YahboomTechnology/DOGZILLA) [5] | no licence file |

## Strengths and limits

- **Strengths:** joint feedback; open motion firmware and training for Luwu's robots [2][3].
- **Limits:** servos and boards are the maker's own and closed; several models and versions, so check which one a
  file is for [1][2]. Yahboom's README is unclear about its servo count [5].

## Related robots

- [Waveshare WAVEGO](waveshare-wavego.md): a cheaper small dog.
- [Mini Pupper](mini-pupper.md): another small dog with open training code.

## Sources

1. [Luwu Dynamics: XGO robots](https://www.xgorobot.com/en/miniw.html), accessed 2026-12-30
2. [LuwuDynamics/xgodog_firmware](https://github.com/LuwuDynamics/xgodog_firmware), accessed 2026-12-30
3. [LuwuDynamics/luwu_mjlab](https://github.com/LuwuDynamics/luwu_mjlab), accessed 2026-12-30
4. [RobotShop: XGO-Lite3](https://www.robotshop.com/products/xgo-lite3-quadruped-robot), accessed 2026-12-30
5. [YahboomTechnology/DOGZILLA](https://github.com/YahboomTechnology/DOGZILLA), accessed 2026-12-30
6. [XGO firmware: communication API](https://github.com/LuwuDynamics/xgodog_firmware/blob/main/docs/api_en.md), accessed 2026-12-30
7. [LuwuDynamics/xgo_doglib](https://github.com/LuwuDynamics/xgo_doglib), accessed 2026-12-30
8. [LuwuDynamics/luwu_description](https://github.com/LuwuDynamics/luwu_description), accessed 2026-12-30
