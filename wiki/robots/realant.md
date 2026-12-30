---
type: robot
name: RealAnt and The Open Ant
summary: Two small eight-joint four-legged crawlers built so that reinforcement learning can run on the real robot for hours, with published accounts of what wears, overheats and drops out.
tags: [sim-to-real, mujoco, low-cost, 3d-printed, benchmark]
keywords: [realant, open-ant, ant, quadruped, crawler, dynamixel, ax-12a, xc430, on-robot-learning, sac]
types: [other-walker]
tier: B
drive: [legs]
openness: partial
maker: Aalto University and Ote Robotics (RealAnt); Lupu and others (The Open Ant)
year: 2020
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/OteRobotics/realant", docs: , cad: "https://github.com/OteRobotics/realant/tree/master/stl", paper: "https://arxiv.org/abs/2607.18488", site: , shop: }
specs: {dof: 8, payload_kg: , reach_mm: , mass_kg: 0.71, size_mm: , speed_mps: 0.065, runtime_h: }
stack: {actuators: [robotis-ax-12a, "8 x AX-12A (RealAnt); XC430-W240 and XM430-W210 (Open Ant), XL430-W250 in its cheaper version"], mcu: , compute: "the user's PC, over USB; camera and ArUco tag for position", sensors: [imu, camera], ros2: none}
models:
  - {format: [mjcf], shows: RealAnt, url: "https://github.com/AaltoVision/realant-rl/blob/master/realant_sim/mujoco.xml", license: MIT}
cost: {type: bom, usd: 410, as_of: 2020-11-06, source: "https://arxiv.org/abs/2011.03085"}
build: {difficulty: 2, hours: 1, print_hours: 13.5}
maturity: {last_commit: 2023-01-05, stars: 53, active: false}
use_cases: [research, reinforcement-learning, education]
evidence: researched
last_verified: 2026-12-30
---

# RealAnt and The Open Ant

The simulated "Ant" of reinforcement-learning benchmarks, made real, twice: RealAnt (2020) and The Open Ant
(2026) [1][4]. They are no dogs. They are the plainest platforms for learning on the robot and the clearest
lessons in what breaks when you do.

## Specs

| Item | RealAnt | The Open Ant | Source |
|---|---|---|---|
| Joints | 8 | 8 | [1][4] |
| Servos | AX-12A | XC430 hip and XM430 knee; Lite: XL430 | [1][4] |
| Mass | about 710 g | 1.2 kg, Lite 0.98 kg | [1][4] |
| Power | | mains supply with cables | [4] |
| Cost | about EUR 350 in materials | about USD 2,200; Lite about USD 500 | [1][4] |
| Assembly | under an hour | 2 to 5 hours | [1][4] |

## How it works

An overhead camera reads a tag on the body for the reward, the program runs on a PC [1][4]. RealAnt walked
after less than 10 minutes of data with REDQ, at about 4 to 6.5 cm/s [1]. The Open Ant learned walking on the
robot in about an hour with SAC or SARSA; simulated policies transferred, but the best one in simulation was
only sixth on the robot [4].

What made them survive [1][4]:

- RealAnt: torque limit halved in software, a temperature sensor in the servo, parts that flex a little.
- Open Ant: foot tips wore, so TPU socks; printed hips and legs cracked and got ribs; an XL430 knee reached its
  72 °C cut-off after about 30 minutes under full load; a barrel plug lost contact from vibration, so screw
  terminals.

## What it is used for

Real-world reinforcement learning and teaching it; a winter school of five teams trained on the Open Ant [4].

## Cost and BOM

See the table. RealAnt's price is from the paper of 2020 [1].

## Building it

**Difficulty 2:** print and screw together; a soldering iron for the power wires of the RealAnt [1][2].

## What is open

| Item | Where | Licence |
|---|---|---|
| RealAnt models, firmware, pose tracking | [OteRobotics/realant](https://github.com/OteRobotics/realant) [2] | MIT |
| RealAnt training code and simulation | [AaltoVision/realant-rl](https://github.com/AaltoVision/realant-rl) [3] | MIT |
| Open Ant design and software | the paper says GitHub; the address was not found [4] | not read |

## Strengths and limits

- **Strengths:** cheap, learns on the floor, failures documented [1][4].
- **Limits:** tethered to a PC and a camera; crawl rather than walk; RealAnt unchanged since 2023 [2][4].

## Related robots

- [Q8bot and MiNI-Q](q8bot.md): small walkers that carry their own battery.
- [ODRI Solo](odri-solo.md): a research quadruped with torque control.

<!-- papers:start -->
## Papers

- **[The Open Ant](../papers/small-walkers.md#the-open-ant),** 2026: Feed a robot that learns for hours from the mains through screwed terminals: a plug that shakes loose looks like a fault of the bus.
- **[RealAnt](../papers/small-walkers.md#realant),** 2020: Build a robot that learns by trying from servos with a torque limit and a thermometer, halve their torque, and keep it light with short legs.
<!-- papers:end -->

## Sources

1. [RealAnt: an open-source low-cost quadruped for real-world reinforcement learning](https://arxiv.org/abs/2011.03085), accessed 2026-12-30
2. [OteRobotics/realant](https://github.com/OteRobotics/realant), accessed 2026-12-30
3. [AaltoVision/realant-rl](https://github.com/AaltoVision/realant-rl), accessed 2026-12-30
4. [The Open Ant: a robot platform for reinforcement learning research](https://arxiv.org/abs/2607.18488), accessed 2026-12-30
