---
type: robot
name: ElectroPup
summary: One builder's 4.3 kg brushless quadruped with a full parts list, weighed masses, measured motor heat and print times; it walks by formulas, not by a learned policy, and has no licence.
tags: [can-bus, raspberry-pi, 3d-printed, kinematics, torque-control, mujoco]
keywords: [electropup, quadruped, robot-dog, mg4010, lkmtech, brushless, motor-heat, bno055]
types: [robot-dog]
tier: B
drive: [legs]
openness: partial
maker: reubenstr
year: 2024
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/reubenstr/ElectroPup", docs: "https://github.com/reubenstr/ElectroPup/tree/main/docs", cad: "https://github.com/reubenstr/ElectroPup", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 4.313, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "12 x LKMTECH MG4010E-i10v3 brushless servo motors with 10:1 gears, on CAN", mcu: , compute: [raspberry-pi, "Raspberry Pi with a two-channel CAN HAT"], sensors: [imu, "BNO055 IMU"], ros2: none}
models:
  - {format: [mjcf], shows: "masses not true, per the author", url: "https://github.com/reubenstr/ElectroPup/blob/main/src/model/scene.xml", license: none}
cost: {type: bom, usd: 2026.40, as_of: 2026-12-30, source: "https://github.com/reubenstr/ElectroPup/blob/main/docs/bom.ods"}
build: {difficulty: 4, hours: , print_hours: 29}
maturity: {last_commit: 2026-07-30, stars: 410, active: true}
use_cases: [hobby, locomotion]
evidence: researched
last_verified: 2026-12-30
---

# ElectroPup

A hobbyist's brushless dog, documented with the numbers that are usually missing: a parts list with prices,
weights, motor heat and print times [1]. **No licence file**: learn from it, copy nothing.

## Specs

| Item | Value | Source |
|---|---|---|
| Joints, motors | 12 x MG4010E-i10v3, 10:1, 2.5 N·m rated, 4.5 N·m peak | [1][2] |
| Mass | 4,313 g weighed; motors 2,856 g, printed parts 620 g | [3] |
| Computer, sensor | Raspberry Pi, BNO055 | [1][2] |
| Battery | 6 cells 18650 in series, 73 Wh | [2] |
| Bus | two CAN buses, six motors each, 12 to 17 ms for a round | [4] |
| Printing | 834 g of tough PLA, 29 hours by the slicer | [5] |

## How it works

A gait computed from curves drives the legs, about 140 mm to the knee and again to the foot [1]. The motors
were clamped to a bench with weights on a 136 mm lever at 20 V, and the power into one motor was measured [6]:

| Torque held | 0.48 N·m | 1.31 N·m | 2.14 N·m | 2.97 N·m | 3.38 N·m |
|---|---|---|---|---|---|
| Power | 1.8 W | 5.4 W | 13.0 W | 26.2 W | protection switched it off |

Holding still costs heat, and about twice the torque costs about three times the power. The stated peak of
4.5 N·m was not reached in this holding test. The whole dog draws 21.6 W with motors off and 33.8 W standing [6].

## What it is used for

A walking demonstrator, shown in the builder's film [7]. There is no learned policy; the author says the
MuJoCo model has no true masses [1].

## Cost and BOM

USD 2,026.40 in parts, of which the motors are about four fifths [2].

## Building it

**Difficulty 4:** soldering, crimping, a spot welder for the battery, own circuit boards and carbon tubes held
by glue; motor numbers and limits are set with a Windows program over a serial cable [1][2].

The author would change: battery and computer placed for balance, the knee motor moved up with a belt, foot
contact sensors, a fuse and stiffer carbon rods, which twist when it runs [4].

## What is open

| Item | Where | Licence |
|---|---|---|
| CAD, code, KiCad boards, parts list, weights | [reubenstr/ElectroPup](https://github.com/reubenstr/ElectroPup) [1] | no licence file |

## Strengths and limits

- **Strengths:** real mass, heat and cost figures [3][6].
- **Limits:** no licence; no learning; heavy for its size; a welded battery [1][2].

## Related robots

- [Pupper v3](pupper-v3.md): similar motor class, lighter, with a learned walk.
- [OpenDoge](opendoge.md): another brushless dog of this size.

## Sources

1. [reubenstr/ElectroPup, README](https://github.com/reubenstr/ElectroPup), accessed 2026-12-30
2. [ElectroPup bill of materials](https://github.com/reubenstr/ElectroPup/blob/main/docs/bom.ods), accessed 2026-12-30
3. [ElectroPup weights](https://github.com/reubenstr/ElectroPup/blob/main/docs/weights.ods), accessed 2026-12-30
4. [ElectroPup notes and design notes](https://github.com/reubenstr/ElectroPup/tree/main/docs), accessed 2026-12-30
5. [ElectroPup print list](https://github.com/reubenstr/ElectroPup/blob/main/docs/3d-prints.ods), accessed 2026-12-30
6. [ElectroPup power calculations](https://github.com/reubenstr/ElectroPup/blob/main/docs/power-calcs.ods), accessed 2026-12-30
7. [ElectroPup in motion (film)](https://youtu.be/YjTVNw8BXlM), accessed 2026-12-30
