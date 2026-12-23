---
type: robot
name: Mobile ALOHA
summary: Stanford's two-armed mobile manipulator, ALOHA's four arms on an AgileX Tracer base that the operator pushes from behind while both hands teleoperate; about $32,000 in parts, no lift, and ROS 1 code untouched since January 2024.
tags: [mobile-manipulator, bimanual, teleoperation, whole-body, leader-follower, viperx, widowx, agilex-tracer, act, co-training, imitation-learning, stanford]
category: mobile-manipulator
tier: B
openness: partial
maker: Zipeng Fu, Tony Z. Zhao and Chelsea Finn, Stanford University
year: 2024
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/MarkFzp/mobile-aloha", docs: , cad: , paper: "https://arxiv.org/abs/2401.02117", site: "https://mobile-aloha.github.io"}
specs: {dof: 16, payload_kg: 0.75, reach_mm: 1000, mass_kg: 75, size_mm: "1350 x 900 x 1400", speed_mps: 1.42, runtime_h: 12}
stack: {actuators: "Dynamixel servos in two ViperX 300 and two WidowX 250 arms; AgileX Tracer differential-drive base", mcu: , compute: "laptop on board: Intel i7-12800H, NVIDIA RTX 3070 Ti with 8 GB", sensors: ["3 x Logitech C922x webcams (two wrist, one front)", "2 Dynamixel wheel-odometry units", "servo encoders"], sim_models: [], ros2: none}
cost: {type: bom, usd: 31757.86, as_of: 2024-01-04, source: "https://mobile-aloha.github.io"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2024-01-03, stars: 4495, active: false}
use_cases: [teleop, imitation-learning, data-collection, manipulation, research]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://arxiv.org/abs/2401.02117", title: "Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation (arXiv v1, 4 January 2024)", accessed: 2026-11-05}
  - {url: "https://mobile-aloha.github.io", title: "Mobile ALOHA project page, with its build tutorial and BOM", accessed: 2026-11-05}
  - {url: "https://github.com/MarkFzp/mobile-aloha", title: "mobile-aloha repository (commit 0e40324)", accessed: 2026-11-05}
  - {url: "https://arxiv.org/abs/2412.10447", title: "TidyBot++: An Open-Source Holonomic Mobile Manipulator for Robot Learning", accessed: 2026-11-05}
  - {url: "https://arxiv.org/abs/2503.10070", title: "AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI (arXiv v2)", accessed: 2026-11-05}
---

# Mobile ALOHA

[ALOHA](aloha.md)'s four arms bolted to a driving base. The operator stands behind it, tied to the
frame at the waist, and pushes the robot around while both hands move the leader arms, so arms and
base are recorded together [1]. Zipeng Fu, Tony Z. Zhao and Chelsea Finn published it in January
2024. Later low-cost mobile manipulators compare themselves with it [4][5], and its main training
result, that data from a fixed table helps a moving robot, costs no hardware to copy.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 16: six joints and a gripper on each of two follower arms, plus two for the base | [1] |
| Size, W x L x H | 90 x 135 x 140 cm with the leader arms, 80 x 84 x 140 cm without | [1] |
| Mass | 75 kg | [1] |
| Reach | 65 to 200 cm above the floor, 100 cm out from the base; there is no lift | [1] |
| Payload | 750 g per arm; the heaviest pot in the tests, 1.4 kg, took both arms | [1] |
| Arm accuracy | 1 mm repeatability, 5 to 8 mm accuracy | [1] |
| Pull | 100 N, at 1.5 m height in the text and 1.0 m in the spec figure | [1] |
| Speed | About 1.42 m/s; the base alone is rated 1.6 m/s | [1] |
| Battery | 14 kg; 1.26 kWh in the text, 1,620 Wh and 12 h in the spec figure | [1] |
| Ground | 30 mm clearance; steps to 10 mm and slopes to 8° with a load | [1] |
| Cameras | One front, two wrist, 480 x 640; 50 Hz in the text, 30 frames per second in the appendix | [1] |

Every figure is the authors' own, and the paper disagrees with itself on battery, pull and camera
rate.

## How it works

**Base and frame.** The base is an AgileX Tracer, a low differential-drive warehouse robot rated for
100 kg. An aluminium extrusion frame (4040) carries [two ViperX 300 and two WidowX 250
arms](interbotix-x-series-arms.md), all facing forward, where ALOHA's face each other [1][2]. The
battery sits low as ballast against tipping [1]; the tip-over margin is not published.

**Driving by pushing.** The Tracer's wheels turn freely when their torque is off, about 13 N to roll
on vinyl floor [1]. Because the wheels hold whenever the base is powered, two extra Dynamixel wheels
measure the motion [2][3]. Tether height and leader positions adjust by up to 30 cm, and four screws
release the leader section for autonomous runs [1].

**Learning.** A policy outputs 16 numbers: 14 arm and gripper targets and the base's linear and
angular speed. The base answers later than the arms, so the robot pairs the first arm actions of
each chunk with the last base actions [1]. Everything runs on the laptop on board [1]. The
repository is a fork of ALOHA's teleoperation and recording scripts and drives the base through
AgileX's Python SDK over CAN [3]; training code is in `act-plus-plus`, covered on the
[ACT](../learning/policies/act.md) page.

## What it is used for

Household tasks learned from demonstration. The authors trained ACT with and without 825 episodes
from the static ALOHA table, and scored whole tasks on the real robot [1]:

| Task | Mobile demonstrations | With table data | Without |
|---|---|---|---|
| Wipe wine | 50 | 95% | 50% |
| Cook shrimp | 20 | 40% | 20% |
| Rinse pan | 50 | 80% | 0% |
| Use cabinet | 50 | 85% | 85% |
| Call elevator | 50 | 95% | 0% |
| Push chairs | 50 | 80% | 0% |
| High five | 20 | 85% | 85% |

Each figure is 20 trials, but only 5 for the shrimp [1]. The text gives an average gain of 34
points; the table averages 46 (320 points over seven tasks, computed from [1]).

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Whole robot | 31,757.86 | BOM | tutorial undated | [2] |
| Of which the four arms (2 x 6,129.95 and 2 x 3,549.95) | 19,359.80 (61%) | BOM | tutorial undated | [2] |
| Of which the Tracer base | 6,999.95 (22%) | BOM | tutorial undated | [2] |
| Of which the laptop and the battery pack | about 2,400 and 699 | BOM | tutorial undated | [2] |

The paper says about $32,000 [1]; `as_of` uses its date, and the shares are computed from [2]. Both
arm models have since been [discontinued](interbotix-x-series-arms.md), so the list can no longer be
bought.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Teleoperation, recording and replay code | Python, ROS 1 | [mobile-aloha](https://github.com/MarkFzp/mobile-aloha) [3] | MIT |
| Camera mounts, shims, gripper and joint-adapter parts | STL, archives, one PDF | the same repository [3] | MIT |
| Frame | CAD on Autodesk, with a copy at Vention | links in the tutorial [2] | Not stated |
| BOM and assembly tutorial | Google Doc | linked from the project page [2] | Not stated |

## Strengths and limits

- **Strengths:** both arms and the base move at once with no extra controller; long tasks learned
  from 20 to 50 demonstrations; power and computing on board [1].
- **It cannot reach low.** With the arms fixed at one height, the authors name lower cabinets, ovens
  and dishwashers as hard to reach [1].
- **It is big and local.** The authors call the 90 x 135 cm footprint a problem on some paths [1].
  Rival papers add that the operator is far from the grippers [4] and must be on site [5].
- **Replaying does not work.** Playing a recorded task back never completed it. In 20 replays of a 6
  s drive with a half turn, the hand landed about 10 cm to one side, spread along about 20 cm [1].
  The policy has to correct by camera.
- **Arms fall without power.** The joints have no brakes. The README sets the gripper motors'
  current limit to 300 [3], where [ALOHA](aloha.md)'s sets 200.
- **Old code:** tested on Ubuntu 18.04 and 20.04 with ROS 1 Noetic; ROS 2 is still "ongoing", with
  no commit since 3 January 2024 [3]. The frame's CAD is not in the repository [3].

## What to reuse

- Tie the operator to a base whose wheels turn freely, and both hands stay free for the arms [1].
- Mix fixed-arm data into mobile training: half of each batch, with zeros for the base actions [1].
- Shift the base commands inside each action chunk to cover the base's delay [1].

## Related robots

- [ALOHA](aloha.md): the fixed version. [TidyBot++](tidybot.md): a holonomic base for one arm,
  driven with a phone.
- With a vertical lift: [AhaRobot](aharobot.md), [Nori A3](nori-a3.md), [YOR](yor.md), [Hello Robot
  Stretch](hello-robot-stretch.md) and [AlohaMini](alohamini.md).

## Sources

1. [Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation (arXiv v1, 4 January 2024)](https://arxiv.org/abs/2401.02117), accessed 2026-11-05
2. [Mobile ALOHA project page, with its build tutorial and BOM](https://mobile-aloha.github.io), accessed 2026-11-05
3. [mobile-aloha repository (commit 0e40324)](https://github.com/MarkFzp/mobile-aloha), accessed 2026-11-05
4. [TidyBot++: An Open-Source Holonomic Mobile Manipulator for Robot Learning](https://arxiv.org/abs/2412.10447), accessed 2026-11-05
5. [AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI (arXiv v2)](https://arxiv.org/abs/2503.10070), accessed 2026-11-05
