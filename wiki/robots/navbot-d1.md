---
type: robot
name: NavBot D1
summary: Open 14.7 kg quadruped of the Unitree Go2's size on 12 Damiao joint motors and a Jetson, with CAD, a power board, a training pipeline and a full price list of $4,249; strong but slow joints, and machined metal to order.
tags: [sim-to-real, isaac-sim, mujoco, jetson, can-bus, ros2]
keywords: [navbot, d1, quadruped, robot-dog, damiao, dm-6248p, himloco, amp, rl-sar, orin-nano-super, bms]
types: [robot-dog]
tier: B
drive: [legs]
openness: full
maker: NavBot
year: 2026
license: {hardware: GPL-3.0, software: CC-BY-NC-SA-4.0, docs: }
links: {repo: "https://github.com/NavBotHub/D1", docs: "https://github.com/NavBotHub/D1_rl_sar", cad: "https://github.com/NavBotHub/D1/tree/main/mechanical-models-and-drawings", paper: , site: "https://frankfu.blog/openai/building-navbot-d1-from-parts-jetson-and-ros-2-to-reinforcement-learning-locomotion/", shop: "https://navbot.com"}
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 14.7, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "12 x Damiao DM-6248P on CAN FD", mcu: , compute: ["NVIDIA Jetson Orin Nano Super"], sensors: [imu, "Damiao DM-IMU-L1"], ros2: official}
models:
  - {format: [urdf, mjcf], shows: robot, url: "https://github.com/NavBotHub/D1_HIMLoco/tree/main/legged_gym/resources/robots/d1", license: CC-BY-NC-SA-4.0}
cost: {type: bom, usd: 4249.36, as_of: 2026-12-31, source: "https://github.com/NavBotHub/D1/blob/main/bom/BOM.xlsx"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-12-15, stars: 79, active: true}
use_cases: [research, locomotion, reinforcement-learning]
evidence: researched
last_verified: 2026-12-31
---

# NavBot D1

An open dog of the size of a Unitree Go2, with a price for every group of parts [1][2]. It shows what that size costs when one builds it: about
$4,250, half of it for the motors and more than a quarter for metal [2].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12 Damiao DM-6248P | [2] |
| Torque, speed | "up to 97 N·m peak" by the maker; its model limits the joints to 20 and 55 N·m and 6.28 rad/s, which is 60 turns a minute | [3][4] |
| Mass | 14.7 kg, added up from the simulation model, not a weighing | [4] |
| Computer, bus | Jetson Orin Nano Super; USB adapter for two CAN FD buses | [2][5] |
| Battery | 6S, 5,000 mAh, with an own power board | [1][2] |

## How it works

The knee is driven through a rocker and a linkage, and the frame is of aluminium tubes, machined plates and sheet metal [2]. The software is in three more repositories: walking data
from model-based control, training in Isaac Gym, and a program that checks a policy in MuJoCo and runs it on the robot [1][5]. The program limits the commands to 0.9 m/s ahead and 0.4 sideways [5].

**The joints are strong and slow.** Sixty turns a minute is enough to walk and not to run.

## What it is used for

Learning to walk on a robot of research size [1]. We found no table of tests on the real robot [1][5].

## Cost and BOM

$4,249.36 in the project's own list, read on 2026-12-31: motors $2,082, leg parts $764, sheet metal $191, joint supports $181, Jetson and its carrier $398, radio with GPS and video $259 [2].

## Building it

**Difficulty 4:** metal parts to order, bearings, many kinds of screws, twelve motors to number and to zero. The guide asks for the first power-up with the robot hung up and an emergency switch at hand [2][5].

## What is open

| Item | Where | Licence |
|---|---|---|
| CAD, drawings, print files, parts list, power board | [D1](https://github.com/NavBotHub/D1) [1] | GPL-3.0 |
| Training | [D1_HIMLoco](https://github.com/NavBotHub/D1_HIMLoco) [4] | CC BY-NC-SA 4.0: not for commercial use |
| Program for the robot | [D1_rl_sar](https://github.com/NavBotHub/D1_rl_sar) [5] | no licence file at the top |

## Strengths and limits

- **Strengths:** everything is there, with prices; own power board; a careful guide for the first start [1][2][5].
- **Limits:** no published results; slow joints; costs more than a closed Go2 without joint control.

## Related robots

- [Kinatric D2](kinatric-d2.md): the same size on faster motors.
- [Pupper v3](pupper-v3.md): the learning dog at 3 kg and half the price.

## Sources

1. [NavBotHub/D1, README](https://github.com/NavBotHub/D1), accessed 2026-12-31
2. [D1: parts list](https://github.com/NavBotHub/D1/blob/main/bom/BOM.xlsx), accessed 2026-12-31
3. [NavBot's article on building D1](https://frankfu.blog/openai/building-navbot-d1-from-parts-jetson-and-ros-2-to-reinforcement-learning-locomotion/), accessed 2026-12-31
4. [D1_HIMLoco: robot model and licence](https://github.com/NavBotHub/D1_HIMLoco), accessed 2026-12-31
5. [D1_rl_sar: running a policy on the robot](https://github.com/NavBotHub/D1_rl_sar), accessed 2026-12-31
