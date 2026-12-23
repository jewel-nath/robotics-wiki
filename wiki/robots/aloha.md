---
type: robot
name: ALOHA and ALOHA 2
summary: Bench rig for two-handed teleoperation, two WidowX leader arms and two ViperX followers with four cameras; the rig behind the ACT policy, reworked by Google DeepMind as ALOHA 2, $19,529 to $27,067 in parts, its code frozen since April 2024 and both arm models discontinued.
tags: [bimanual, teleoperation, leader-follower, viperx, widowx, dynamixel, act, imitation-learning, data-collection, gravity-compensation, ros1, stanford, google-deepmind]
category: arm
tier: B
openness: partial
maker: Tony Z. Zhao and colleagues, Stanford University; ALOHA 2 by Google DeepMind with Stanford and Hoku Labs
year: 2023
license: {hardware: MIT, software: MIT, docs: }
links: {repo: "https://github.com/tonyzhaozh/aloha", docs: "https://docs.google.com/document/d/1sgRZmpS7HMcZTPfGy3kAxDrqFMtNNzmK-yVtX5cKYME/edit", cad: "https://github.com/tonyzhaozh/aloha/tree/main/aloha2", paper: "https://arxiv.org/abs/2304.13705", site: "https://aloha-2.github.io/"}
specs: {dof: 14, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "Dynamixel X-series servos, 9 per arm; XM430-W350 on the follower gripper, XC430-W150 on ALOHA 2's leader gripper", mcu: none, compute: "one desktop PC with at least six USB 3 ports", sensors: ["4 x Logitech C922x webcams (ALOHA)", "4 x Intel RealSense D405 (ALOHA 2)", "servo encoders"], sim_models: ["MJCF (MuJoCo Menagerie, aloha, the ALOHA 2 cell)"], ros2: "Trossen's fork only; the original is ROS 1 Noetic"}
cost: {type: bom, usd: 27067.41, as_of: 2024-01-01, source: "https://docs.google.com/spreadsheets/d/1mibobot-dKf3M0cO71KjR7yZXrTZGx0kQ4Enj80XqoU/edit?resourcekey=0-YgOJx3JKd2HEAeZUwuH-0w"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2024-04-19, stars: 2386, active: false}
use_cases: [teleop, imitation-learning, data-collection, manipulation, research]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/tonyzhaozh/aloha", title: "ALOHA repository: README, scripts, configuration and launch files", accessed: 2026-12-18}
  - {url: "https://docs.google.com/document/d/1sgRZmpS7HMcZTPfGy3kAxDrqFMtNNzmK-yVtX5cKYME/edit", title: "ALOHA hardware assembly tutorial, with its BOM", accessed: 2026-12-18}
  - {url: "https://docs.google.com/document/d/e/2PACX-1vQAr4fcUgOcmp3efQvwHxh1ua9muOuepyQ8ih7F-zncDaT3aGLIm8sHigDQTf7RRtyo4cuMCJ-YMKL9/pub", title: "ALOHA 2 build tutorial (January 2024)", accessed: 2026-12-18}
  - {url: "https://docs.google.com/spreadsheets/d/1mibobot-dKf3M0cO71KjR7yZXrTZGx0kQ4Enj80XqoU/edit?resourcekey=0-YgOJx3JKd2HEAeZUwuH-0w", title: "ALOHA 2 bill of materials", accessed: 2026-12-18}
  - {url: "https://arxiv.org/abs/2405.02292", title: "ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation", accessed: 2026-12-18}
  - {url: "https://arxiv.org/abs/2304.13705", title: "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ALOHA and ACT)", accessed: 2026-12-18}
  - {url: "https://github.com/google-deepmind/mujoco_menagerie/tree/main/aloha", title: "MuJoCo Menagerie: ALOHA 2 model", accessed: 2026-12-18}
  - {url: "https://github.com/tonyzhaozh/aloha/issues", title: "ALOHA repository issues", accessed: 2026-12-18}
  - {url: "https://github.com/Interbotix/aloha", title: "Trossen's ROS 2 fork, Interbotix/aloha", accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot", title: "LeRobot 0.7.2: source tree and third-party robot list", accessed: 2026-12-18}
  - {url: "https://www.trossenrobotics.com/aloha-stationary", title: "Trossen: ALOHA Stationary product page", accessed: 2026-12-18}
---

# ALOHA and ALOHA 2

A table with four arms: a person moves two small leader arms, two larger followers copy them, and
four cameras record the work for imitation learning. Tony Z. Zhao and colleagues published it in
2023 with the ACT policy [6]; Google DeepMind's ALOHA 2 (2024) reworked the grippers, leader
support, frame and cameras [5]. Learn from it rather than copy it: both arm models are
[discontinued](interbotix-x-series-arms.md) and the code is frozen on ROS 1 [1].

## Specs

| Item | Value | Source |
|---|---|---|
| Arms | Two ViperX 300 S followers and two WidowX 250 S leaders, 9 Dynamixel motors each; reach, payload and accuracy are on the [arms' own page](interbotix-x-series-arms.md) | [1] |
| Degrees of freedom | 14: six joints and a gripper on each follower, as the code records them | [1] |
| Teleoperation and recording | 50 Hz by design; an episode that averages under 42 Hz is rejected | [1] |
| Cameras | Four: overhead, front and one on each wrist, 640 x 480 in ALOHA's scripts | [1] |
| Table | 48 x 30 in; ALOHA 2's model puts the follower bases 0.938 m apart, facing each other | [2][3][7] |
| Computer and power | One PC with at least six USB 3 ports; one supply shared by all four arms, 12 V, 50 A and 600 W on ALOHA 2 | [1][2][4] |

## How it works

Leader and follower have the same joint layout, so the code copies six joint angles one to one and
rescales only the gripper opening; the leaders run with torque off [1]. The authors chose this
because standard inverse kinematics often failed near singularities, and the leader's weight
steadies the hand [6].

`record_episodes.py` moves all four arms to a start pose, then waits until the person closes both
leader grippers. Each step logs position, velocity, effort and action (14 numbers each) and four
images. It also sleeps a full 20 ms on top of its own work, so the loop never reaches 50 Hz: to stay
above 42 Hz, the rest must fit in about 3.8 ms (1/42 s less 20 ms, computed from [1]).

| | ALOHA (2023) | ALOHA 2 (2024) | Source |
|---|---|---|---|
| Leader gripper | Printed handle and scissor linkage, 14.68 N to open | Low-friction rail and a lower-geared motor, 0.84 N (authors' test) | [5] |
| Follower gripper | Printed PLA and acrylic, 12.8 N closing force | Low-friction rail, carbon-fibre nylon, 27.9 N (authors' test) | [5] |
| Leader's weight | Rubber bands | Hanging retractors, springs and pulleys | [2][3][5] |
| Frame | 20 mm extrusion cage braced with crossed steel cables | Simpler, open on the far side for a second person or props | [5][6] |
| Cameras | Logitech C922x webcams | RealSense D405, with global shutter and depth | [5][6] |

MuJoCo Menagerie models the ALOHA 2 cell, with gains, damping, friction and torque limits fitted to
11 recorded trajectories [7]. LeRobot keeps ALOHA as two simulated tasks and has no driver for the
rig; its list of outside plugins has one for Trossen's WidowX and ALOHA-style arms [10].

## What it is used for

- The [ACT policy](../learning/policies/act.md) came with this rig; its results are on that page.
- [Mobile ALOHA](mobile-aloha.md) puts the same four arms on a driving base.
- Google DeepMind ran a fleet of ALOHA 2 cells and reports hundreds of demonstrations per robot per
  day (authors' claim) [5].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| ALOHA, no computer; the four arms are 17,983.80 of it (92%) | 19,529.03 | BOM | 2023 | [2] |
| ALOHA 2; the four arms are 19,359.80 (72%), the PC 4,199 and the cameras 1,126.16 | 27,067.41 | BOM | January 2024 | [3][4] |

Shares are computed from the lists. The ALOHA 2 list carries no day, so `as_of` uses the first of
its tutorial's month. Trossen sold the rig as a kit; its page now says it is discontinued [11].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Teleoperation and recording code | Python, ROS 1 | [aloha_scripts/](https://github.com/tonyzhaozh/aloha/tree/main/aloha_scripts) | MIT in `LICENSE`, BSD in `package.xml` |
| ALOHA 2 grippers, mounts and cell model | STL, ZIP, one PDF | [aloha2/](https://github.com/tonyzhaozh/aloha/tree/main/aloha2) | The repository's MIT; no notice of its own |
| Build tutorials and BOMs | Google Docs and Sheet | [2][3][4] | None stated |
| Simulation model | MJCF | MuJoCo Menagerie [7] | BSD-3-Clause |
| ROS 2 version of the scripts | Python | [Interbotix/aloha](https://github.com/Interbotix/aloha) [9], last commit 2024-12-05 | MIT |

## Strengths and limits

- **Strengths:** fine two-handed work from off-the-shelf arms [6]; a parts list and tutorial for
  both versions [2][3]; a simulation model fitted to the real rig [7].
- **Scattered software:** the scripts need Ubuntu 18.04 or 20.04 and ROS 1 Noetic [1]. The tutorial
  asks for ROS 2 Humble [2] and the ALOHA 2 team ran ROS 2 [5]; the repository has no ROS 2 code.
- **The README and the scripts disagree.** Its recording command passes `--dataset_dir`, which the
  script rejects, and omits the required `--task_name`. It says `sleep.py` lowers all four arms;
  only the followers move. Reusing an episode number overwrites the old file without asking [1].
- **Nothing catches a fault.** The arms have no brakes and fall when torque goes off; the scripts
  have no watchdog and no stop for a lost leader [1].
- **Follower grippers overload.** The README has you set a current limit of 200 by hand [1]; one
  user found that limits above 300 still overload the motor [8].
- **Slow loops lose data.** One user's RTX 4090 PC ran at 36 to 38 Hz, so every episode was
  rejected; two others got only 30 frames per second from the C922 webcams [8]. Raw images take
  about 3.7 GB per 20 s episode (4 x 480 x 640 x 3 bytes x 1,000 steps, computed from [1]).
- **Weak hands:** sealed bottles and work that needs a fingernail defeat it, the authors say [6].

## What to reuse

- Check the real loop rate after every episode, and throw slow episodes away [1].
- Start recording by closing the leader's gripper, so the hands never leave the arms [1].
- Balance the leader with springs, not motors: six users placed 1.38 shapes a minute with springs
  and 0.97 with motor torque (authors' test) [5].
- Plug each arm straight into the PC, put at most two cameras on a hub, and name every device with
  udev rules [1].

## Related robots

- [Interbotix X-Series arms](interbotix-x-series-arms.md): the four arms, with specs and drivers.
- [SO-101](so-101.md) and [Koch v1.1](koch-v1-1.md): the same leader-follower idea for a few hundred
  dollars a pair; [AlohaMini](alohamini.md) and [XLeRobot](xlerobot.md) put two such arms on a base.

## Sources

1. [ALOHA repository: README, scripts, configuration and launch files](https://github.com/tonyzhaozh/aloha), accessed 2026-12-18
2. [ALOHA hardware assembly tutorial, with its BOM](https://docs.google.com/document/d/1sgRZmpS7HMcZTPfGy3kAxDrqFMtNNzmK-yVtX5cKYME/edit), accessed 2026-12-18
3. [ALOHA 2 build tutorial (January 2024)](https://docs.google.com/document/d/e/2PACX-1vQAr4fcUgOcmp3efQvwHxh1ua9muOuepyQ8ih7F-zncDaT3aGLIm8sHigDQTf7RRtyo4cuMCJ-YMKL9/pub), accessed 2026-12-18
4. [ALOHA 2 bill of materials](https://docs.google.com/spreadsheets/d/1mibobot-dKf3M0cO71KjR7yZXrTZGx0kQ4Enj80XqoU/edit?resourcekey=0-YgOJx3JKd2HEAeZUwuH-0w), accessed 2026-12-18
5. [ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation](https://arxiv.org/abs/2405.02292), accessed 2026-12-18
6. [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ALOHA and ACT)](https://arxiv.org/abs/2304.13705), accessed 2026-12-18
7. [MuJoCo Menagerie: ALOHA 2 model](https://github.com/google-deepmind/mujoco_menagerie/tree/main/aloha), accessed 2026-12-18
8. [ALOHA repository issues](https://github.com/tonyzhaozh/aloha/issues), accessed 2026-12-18
9. [Trossen's ROS 2 fork, Interbotix/aloha](https://github.com/Interbotix/aloha), accessed 2026-12-18
10. [LeRobot 0.7.2: source tree and third-party robot list](https://github.com/huggingface/lerobot), accessed 2026-12-18
11. [Trossen: ALOHA Stationary product page](https://www.trossenrobotics.com/aloha-stationary), accessed 2026-12-18
