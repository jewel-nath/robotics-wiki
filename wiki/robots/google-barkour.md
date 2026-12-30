---
type: robot
name: Google Barkour
summary: Google DeepMind's 14 kg agile research quadruped, released with CAD, circuit boards, cable drawings, firmware and MuJoCo models under Apache-2.0; a model of how to document a robot, not a kit.
tags: [mujoco, sim-to-real, torque-control]
keywords: [barkour, deepmind, google, ethercat, ak80-9, quadruped, robot-dog, mjx, menagerie]
types: [robot-dog]
tier: B
drive: [legs]
openness: full
maker: Google DeepMind
year: 2023
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/google-deepmind/barkour_robot", docs: "https://github.com/google-deepmind/barkour_robot/tree/main/docs", cad: "https://gdm.onshape.com/documents/2587dbf423d784b45437b14a/v/b07bb08c3dc8b02bae21b866/e/bdcd5797385cee9e4f78dfef", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 14, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "T-Motor AK80-9 (modified) with Google's own drivers on EtherCAT, 9 N·m nominal, at least 18 N·m peak", mcu: , compute: ["Intel NUC11TNBv7"], sensors: [realsense-d435i, "3DMCV7-AHRS IMU", "Luxonis camera"], ros2: none}
models:
  - {format: [mjcf, urdf], shows: Barkour vB, url: "https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_vb", license: Apache-2.0}
  - {format: [mjcf, urdf], shows: Barkour v0, url: "https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_v0", license: Apache-2.0}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 5, hours: , print_hours: }
maturity: {last_commit: 2024-07-15, stars: 393, active: false}
use_cases: [research, locomotion, reinforcement-learning]
evidence: researched
last_verified: 2026-12-30
---

# Google Barkour

The robot of DeepMind's agility research, with the design released: CAD in two versions (fixed head, or a
moving head with a gripper), boards, cable drawings, assembly guides and firmware [1]. It is not an official
Google product and there is no kit.

## Specs

| Item | Value | Source |
|---|---|---|
| Mass | about 14 kg | [2] |
| Joint torque | 9 N·m nominal, at least 18 N·m peak; at least 25 rad/s | [2] |
| Bus | EtherCAT, typically 1 kHz | [2] |
| Computer | Intel NUC | [2] |
| Battery voltage | 30 to 60 V | [2] |
| Extras | wireless stop with at least 50 m range | [2] |

## How it works

Each joint is a T-Motor AK80-9 with Google's own driver and encoder boards instead of T-Motor's [2]. The body
is printed, with a separate basket for the electronics [2]. MuJoCo models with an MJX variant train a policy on a
graphics card [1].

## What it is used for

Agility research, and a ready quadruped for MuJoCo: the MJX tutorial that the repository points to trains a
policy on it [1].

## Cost and BOM

No price and no total are given; custom boards, motors and EtherCAT hardware make it a lab build [1].

## Building it

**Difficulty 5:** own circuit boards to order, motors to modify, cable assemblies to make and a long assembly in
several guides [1].

## What is open

| Item | Where | Licence |
|---|---|---|
| CAD, PCBs, cables, firmware, guides | [barkour_robot](https://github.com/google-deepmind/barkour_robot) [1] | Apache-2.0 |
| Simulation models | [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_vb) [3] | Apache-2.0 |

## Strengths and limits

- **Strengths:** complete and permissive; unusually good cable and range-of-motion documents [1].
- **Limits:** unchanged since July 2024; a lab-scale build [1].

## Related robots

- [MEVIUS](mevius.md): a similar size from ordered parts.
- [Mini Cheetah](mini-cheetah.md): the research quadruped that set the joint design.

## Sources

1. [google-deepmind/barkour_robot](https://github.com/google-deepmind/barkour_robot), accessed 2026-12-30
2. [Barkour: hardware overview](https://github.com/google-deepmind/barkour_robot/blob/main/docs/hardware_overview.md), accessed 2026-12-30
3. [MuJoCo Menagerie: Barkour vB](https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_vb), accessed 2026-12-30
