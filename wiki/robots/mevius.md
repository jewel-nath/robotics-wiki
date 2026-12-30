---
type: robot
name: MEVIUS and MEVIUS2
summary: Two open metal quadrupeds from the University of Tokyo's JSK lab built from parts ordered online, 15.5 kg and 22.9 kg, MIT licensed, with learned walking outdoors; large and costly.
tags: [can-bus, isaac-sim, mujoco, sim-to-real, outdoor, torque-control]
keywords: [mevius, mevius2, jsk, kawaharazuka, ak70-10, robstride-03, sheet-metal, quadruped, robot-dog, legged-gym]
types: [robot-dog]
tier: B
drive: [legs]
openness: full
maker: JSK lab, University of Tokyo (Kento Kawaharazuka and others)
year: 2024
license: {hardware: MIT, software: MIT, docs: }
links: {repo: "https://github.com/haraduka/mevius2", docs: "https://haraduka.github.io/mevius2-hardware/", cad: "https://drive.google.com/drive/folders/1m8s6-Upx6yeogyJqEuW0Rl8RT7Q_2TD-?usp=sharing", paper: "https://arxiv.org/abs/2603.22031", site: "https://haraduka.github.io/mevius-hardware", shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 22.9, size_mm: , speed_mps: , runtime_h: 1}
stack: {actuators: "MEVIUS2: 12 x RobStride 03 (20 N·m continuous, 60 N·m peak) on two CAN buses; MEVIUS: 12 x T-Motor AK70-10 on one", mcu: , compute: ["NVIDIA Jetson (MEVIUS2); Intel NUC (MEVIUS)"], sensors: [livox-mid-360, "two Livox Mid-360 lidars and a camera (MEVIUS2)", "Intel RealSense T265 (MEVIUS)"], ros2: none}
models:
  - {format: [urdf, mjcf], shows: MEVIUS2, url: "https://github.com/haraduka/mevius2/tree/main/models", license: MIT}
  - {format: [urdf, mjcf], shows: MEVIUS (first version), url: "https://github.com/haraduka/mevius/tree/main/models", license: MIT}
cost: {type: bom, usd: 12905, as_of: 2026-03-24, source: "https://arxiv.org/abs/2603.22031"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-03-24, stars: 200, active: false}
use_cases: [research, locomotion, reinforcement-learning, navigation]
evidence: researched
last_verified: 2026-12-30
---

# MEVIUS and MEVIUS2

Metal research dogs whose parts one orders from the web: machined and welded sheet-metal parts by part number,
and motors off the shelf [1][2]. They show that such a robot can be built without its own motor design.

## Specs

| Item | MEVIUS | MEVIUS2 | Source |
|---|---|---|---|
| Mass, leg segment | 15.5 kg, 0.25 m | 22.9 kg, 0.30 m | [1][2] |
| Motors | AK70-10, 25 N·m peak | RobStride 03, 20 N·m continuous, 60 N·m peak | [1][2] |
| Computer | Intel NUC | NVIDIA Jetson | [1][2] |
| Parts cost | about USD 12,000 | USD 12,905, of it USD 6,150 metal | [2] |

## How it works

The knee motor sits near the body and drives the shank through a parallel link [2]. MEVIUS controls all twelve
motors over **one** CAN-USB adapter at 150 Hz with the policy at 50 Hz; the communication delay is about 20 to
60 ms. A policy trained without delay broke legs by heavy vibration, so training delays actions by one to three
steps [1]. Policies are trained in Isaac Gym, MEVIUS2's checked in MuJoCo, and written in Python [1][2].

## What it is used for

Legged research outdoors: stairs, grass, slopes and wet ground; MEVIUS2 builds height maps from its lidars [1][2].

## Cost and BOM

The MEVIUS2 paper gives USD 12,905 for the whole robot, about half of it the metal parts [2].

## Building it

**Difficulty 4:** order metal parts by number, assemble a heavy robot with a wireless emergency stop and two
battery packs; the papers give no building time [1][2].

## What is open

| Item | Where | Licence |
|---|---|---|
| Code, models, CAD and parts lists (on Google Drive) | [mevius](https://github.com/haraduka/mevius), [mevius2](https://github.com/haraduka/mevius2) [3][4] | MIT (licence files; the ROS package of MEVIUS says BSD) |

## Strengths and limits

- **Strengths:** no custom electronics; learned walking outdoors; the delay problem measured and solved [1].
- **Limits:** expensive and heavy; ROS 1; the parts list lives on a drive [2][4].

## Related robots

- [ODRI Solo](odri-solo.md): small and printed, open boards.
- [Google Barkour](google-barkour.md): a large open lab robot with its own drivers.

## Sources

1. [MEVIUS: a quadruped easily constructed through e-commerce](https://arxiv.org/abs/2409.14721), accessed 2026-12-30
2. [MEVIUS2: practical open-source quadruped](https://arxiv.org/abs/2603.22031), accessed 2026-12-30
3. [haraduka/mevius](https://github.com/haraduka/mevius), accessed 2026-12-30
4. [haraduka/mevius2](https://github.com/haraduka/mevius2), accessed 2026-12-30
