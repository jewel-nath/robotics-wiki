---
type: robot
name: OpenDoge
summary: A 4.6 kg open quadruped on 12 RobStride EduLite 05 joint motors with CAD, simulation, training and robot code; it stands but did not yet walk steadily with a learned policy in November 2026, and its fault log is very useful.
tags: [can-bus, mujoco, sim-to-real, torque-control]
keywords: [opendoge, quadruped, robot-dog, edulite-05, robstride, orange-pi, brushless]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: OpenDogeRobotics
year: 2026
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/OpenDogeRobotics/OpenDoge_origin", docs: "https://github.com/OpenDogeRobotics/OpenDoge_deploy/tree/main/docs", cad: "https://github.com/OpenDogeRobotics/OpenDoge_hardware", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 4.6, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [robstride-edulite-05, "12 x RobStride EduLite 05; the calf joint has a further 1.5:1"], mcu: , compute: ["Orange Pi 5"], sensors: [imu, "Damiao DM-IMU-L1 over USB"], ros2: none}
models:
  - {format: [urdf, mjcf], shows: "V1.1, training model", url: "https://github.com/OpenDogeRobotics/OpenDoge_train/tree/main/src/assets/robots/opendoge", license: Apache-2.0}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-11-08, stars: 19, active: true}
use_cases: [reinforcement-learning, locomotion, research]
evidence: researched
last_verified: 2026-12-30
---

# OpenDoge

An open quadruped on the cheapest class of proper joint motors, from a Chinese team, with the whole chain from
CAD to robot code [1]. It is not finished. Read it for the log of what went wrong between simulator and floor [3].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12: hip, thigh, calf | [1] |
| Motors | RobStride EduLite 05, 6 N·m peak, 9 N·m at the calf | [1] |
| Mass | about 4.6 kg, from the simulation model | [1] |
| Computer, motion sensor | Orange Pi 5, DM-IMU-L1 | [1] |
| Bus | four CAN buses at 1 Mbit/s, one for each leg | [1] |
| Rates | policy 100 Hz, motors 200 Hz | [1] |
| Parts list, price | Not published | [1] |

## How it works

Policies are trained in simulation and run on the Orange Pi [1]. By the team's own table of November 2026,
"PD standing works; RL walking still being tuned", with fast shaking, CAN timing and a noisy motion sensor
named as causes [1].

From the fault log [3]:

- A gear ratio left out of a table made eight joints turn the wrong way; the safety check used the same number
  and saw nothing, and a joint broke. Range checks and a hard limit in the driver followed.
- Through a USB-CAN adapter driven from Python, 10 to 17 % of the answers were lost.
- The motor keeps running its last command when the bus dies unless its time-out is set, and it is off as
  delivered.
- In their simulator the robot turns steadily with 20 ms of delay and shakes at 14 Hz with 30 ms.

## What it is used for

Sim-to-real research on cheap brushless joints [1].

## Cost and BOM

No parts list is published, so no cost is given [1].

## Building it

**Difficulty 4:** printed or machined structure, twelve joint motors to set direction, zero and ratio by hand,
and four buses [1][3]. No print settings, screws or hours are given, and the team warns that the motor torque is
enough to break a printed structure [1].

## What is open

| Item | Where | Licence |
|---|---|---|
| Overview, status | [OpenDoge_origin](https://github.com/OpenDogeRobotics/OpenDoge_origin) [1] | see the single repositories |
| CAD (SolidWorks) | [OpenDoge_hardware](https://github.com/OpenDogeRobotics/OpenDoge_hardware) [2] | no licence file |
| Training, robot code, fault log | [OpenDoge_train](https://github.com/OpenDogeRobotics/OpenDoge_train), [OpenDoge_deploy](https://github.com/OpenDogeRobotics/OpenDoge_deploy) [3][4] | Apache-2.0 |

## Strengths and limits

- **Strengths:** complete software chain; a long, honest log [3][4].
- **Limits:** no stable learned walk yet; no parts list; hardware without a licence [1][2].

## Related robots

- [Pupper v3](pupper-v3.md): a smaller brushless dog with a shipped walk.
- [ElectroPup](electropup.md): another one-team brushless dog.

## Sources

1. [OpenDoge_origin: overview and status](https://github.com/OpenDogeRobotics/OpenDoge_origin), accessed 2026-12-30
2. [OpenDoge_hardware](https://github.com/OpenDogeRobotics/OpenDoge_hardware), accessed 2026-12-30
3. [OpenDoge_deploy: fault log](https://github.com/OpenDogeRobotics/OpenDoge_deploy/tree/main/docs), accessed 2026-12-30
4. [OpenDoge_train](https://github.com/OpenDogeRobotics/OpenDoge_train), accessed 2026-12-30
