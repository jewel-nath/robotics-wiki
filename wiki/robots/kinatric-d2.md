---
type: robot
name: Kinatric D2
summary: Quadruped of 16.1 kg on 12 RobStride 06 motors that runs its walking policy on an ARM board without an AI chip; CAD under an open hardware licence, circuit boards closed, building guide still missing.
tags: [sim-to-real, isaac-sim, mujoco, ros2, can-bus]
keywords: [kinatric, d2, quadruped, robot-dog, robstride-06, rk3576, newton, moe-cts, cern-ohl-w]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: Kinatric
year: 2026
license: {hardware: CERN-OHL-W-2.0, software: GPL-3.0-or-later, docs: }
links: {repo: "https://github.com/Kinatric/d2", docs: "https://github.com/Kinatric/rl_sim2real", cad: "https://github.com/Kinatric/d2/tree/master/cad", paper: , site: "https://updates.kinatric.com/products/kinatric-d2", shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 16.1, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [robstride-06, "12 x RobStride 06 on four CAN buses, one for each leg"], mcu: , compute: "RK3576 (ARM64), policy on the processor", sensors: [imu], ros2: official}
models:
  - {format: [urdf], shows: robot, url: "https://github.com/Kinatric/d2_rl_lab/tree/main/source/d2_rl_lab/d2_rl_lab/assets/d2_description", license: }
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-11-30, stars: 6, active: true}
use_cases: [research, locomotion, reinforcement-learning]
evidence: researched
last_verified: 2026-12-31
---

# Kinatric D2

A young open project for a dog of the Go2's size [1]. Two things make it worth reading: twelve quick RobStride 06 motors in a machined frame [2], and a
walking policy that runs at 50 Hz on the processor of an ordinary ARM board, without a Jetson [3].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 RobStride 06; the model allows 36 N·m and 50 rad/s | [2][4] |
| Mass | 16.1 kg, added up from the simulation model, not a weighing | [4] |
| Computer | RK3576, ROS 2 Jazzy, ONNX on the processor | [3] |
| Buses | four CAN buses, one for each leg | [3] |
| Rates | control 200 Hz, policy 50 Hz | [3] |

## How it works

Training runs in Isaac Lab 3 with Newton or PhysX; the policy sees 45 values over ten steps [4]. The robot's program stands up, walks and lies down, and it lies down by itself when the battery is
low [3]. Lying down before the power goes off matters on brushless joints: without current they give way at once.

## What it is used for

Development by its maker. Its own page of 2026-10-15 says that full acceptance on the real robot is not finished [3].

## Cost and BOM

The parts list names every part and no price [2]. Twelve motors of this kind are the largest item: [the list of motors](../components/motors/README.md) has their price.

## What is open

| Item | Where | Licence |
|---|---|---|
| Machined parts as STEP and drawings, print files, parts list | [d2](https://github.com/Kinatric/d2) [1] | CERN-OHL-W-2.0 |
| Training, robot program, policy | [d2_rl_lab](https://github.com/Kinatric/d2_rl_lab), [rl_sim2real](https://github.com/Kinatric/rl_sim2real) [3][4] | GPL-3.0 or later |
| Circuit boards, native CAD | not published [1] | closed |

There is no assembly guide yet, and with the main board closed nobody else can build it as it is [1].

## Strengths and limits

- **Strengths:** clear licences; logs of failures and tests in the open; a cheap computer is enough [1][3].
- **Limits:** closed boards, no guide, no results of others.

## Related robots

- [NavBot D1](navbot-d1.md): the same size with all files and a price list.
- [MEVIUS2](mevius.md): larger, with metal parts by mail order.

## Sources

1. [Kinatric/d2, README and licensing](https://github.com/Kinatric/d2), accessed 2026-12-31
2. [D2: parts list](https://github.com/Kinatric/d2/blob/master/bom/bom.xlsx), accessed 2026-12-31
3. [rl_sim2real: current state and guides](https://github.com/Kinatric/rl_sim2real/tree/main/src/d2_deploy/docs), accessed 2026-12-31
4. [d2_rl_lab: tasks and robot model](https://github.com/Kinatric/d2_rl_lab), accessed 2026-12-31
