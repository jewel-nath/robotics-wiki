---
type: robot
name: Pixel (Carnegie Mellon)
summary: Wheeled two-armed research humanoid from Carnegie Mellon, designed together with its wearable data gear, controller and policy so that demonstrations recorded without the robot transfer to it; the authors claim under $15,000 to assemble, but no files had been released on 2026-11-04.
tags: [humanoid, wheeled-humanoid, bimanual, mobile-manipulator, swerve, lift, desk-column, agilex-nero, whole-body-control, geometric-fabrics, imitation-learning, wearable-data-collection, cmu, unreleased]
category: humanoid
tier: B
openness: closed-reference
maker: Carnegie Mellon University (Tao, Liu, Salakhutdinov and Pathak)
year: 2026
license: {hardware: , software: , docs: }
links: {repo: , docs: , cad: , paper: "https://arxiv.org/abs/2611.03648", site: "https://pixel-robot.com/pixel/"}
specs: {dof: 23, payload_kg: 3, reach_mm: , mass_kg: , size_mm: "455 x 535 footprint", speed_mps: , runtime_h: 2.5}
stack: {actuators: "4 SDS MK4n swerve modules (motors not named); Kraken X60 on the lift; MyActuator X10-100 torso pitch; 2 AgileX NERO 7-DoF arms; 4 DAMIAO DM-J4310-2EC (head yaw and pitch, one per gripper)", mcu: , compute: "Raspberry Pi 4 for base and lift; onboard GPU laptop, typically with an RTX 5090", sensors: ["3 x Arducam B0385 global-shutter cameras (head and wrists)", "RealSense D435 on the head", "Livox Mid-360 LiDAR with IMU on the base"], sim_models: [], ros2: }
cost: {type: bom, usd: 15000, as_of: 2026-11-02, source: "https://arxiv.org/abs/2611.03648"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: , stars: , active: }
use_cases: [research, imitation-learning, teleop, data-collection, manipulation, home]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://arxiv.org/abs/2611.03648", title: "Pixel: A Co-Designed Full-Stack Robot System for Learning General-Purpose Mobile Manipulation (version 1, 2026-11-02)", accessed: 2026-11-05}
  - {url: "https://pixel-robot.com/pixel/", title: Pixel project page and its 3D model, accessed: 2026-11-04}
---

# Pixel (Carnegie Mellon)

A wheeled, two-armed research humanoid from Carnegie Mellon University. Its authors designed the
robot, the gear that records demonstrations, the controller and the policy together, so that what a
person records without a robot also works on the robot [1]. **Nothing can be downloaded yet:** on
2026-11-04 the project page said "Open Sourced Soon!", and hardware files, code, data and a licence
were all missing [2]. Until they appear, read the paper: it backs its main choices with figures and
tests.

## Specs

The authors' figures from the paper, unless marked. Pixel is not a product.

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 23 commanded: two 7-DoF arms (14), torso pitch (1), head (2), lift (1), base x, y and yaw (3), two grippers (2) | [1] |
| Size | Footprint 45.5 x 53.5 cm; about 1.5 m tall in the page's 3D model, which does not say how high the lift is | [1][2] |
| Base | Four SDS MK4n swerve modules with Colson wheels on an aluminium extrusion frame | [1] |
| Lift | 430 mm of travel at 75 mm/s; carries 26 kg, designed for 40 kg | [1] |
| Arms | Two AgileX NERO, rated 3 kg each | [1] |
| Grippers | Own design: 240 mm opening, 680 g, under $200; 92.9 ± 2.4 N closing force, measured by the authors | [1] |
| Sensors | Three global-shutter RGB cameras (head, wrists), RealSense D435, Livox Mid-360 LiDAR | [1] |
| Computers | Raspberry Pi 4 for base and lift; an onboard GPU laptop, typically an RTX 5090, for the rest | [1] |
| Power | 48 V, 25 Ah LFP pack, plus a 288 Wh AC power station for the laptop; 2.5 to 3 h | [1] |
| Not published | Mass, height, shoulder height, arm reach, base speed and the base's motors | [1] |

## How it works

**Base.** Each wheel steers exactly above its contact patch, so steering does not push the chassis
sideways and jerk the hands, as offset casters like [TidyBot++](tidybot.md)'s can. The price is that
wheels must turn before the base can move in a new direction. The base controller reverses a wheel
when that is the shorter turn and slows it while it is still turning [1].

**Lift.** A bought electric table column gets a new drive: a Kraken X60 motor, a 3.6:1 chain and a
screw of 3 mm lead. The numbers can be checked: 40 kg on that screw at the assumed 30% efficiency
needs 0.17 N·m, and the motor gives about 0.65 N·m at 5,400 rpm, which is 75 mm/s. The authors say
the screw locks itself and holds the upper body without power. Either end switch stops the motor,
and the two together set the height scale [1].

**Torso.** One pitch joint (50 N·m rated) leans the whole upper body forward, so the arms reach low
objects while the base stands still [1].

**Control.** One whole-body controller at 200 Hz serves the operator and the learned policy alike,
so both move the robot the same way. Its goals are weights, not hard limits. Moving the lift costs
20 times and the torso 10 times as much as moving an arm, and the base joins in only when a hand
target leaves a 0.8 m sphere round the shoulder. The computers run ROS 2 over a private network [1].

## What it is used for

Learning household work: tidying toys and pillows, hanging clothes, fetching snacks [1]. A person
wears a Quest headset, two 386 g grippers like the robot's and a small computer, under $1,000 in
all. On two tasks, 12 test users were 4.2 to 6.2 times faster with it than with the three ways to
teleoperate the robot, and all 12 ranked it first [1].

| Authors' own test | Result | Source |
|---|---|---|
| One part disabled (5 trials, 3 tasks) | Full robot 100%; without lift 71.2%, head 52.0%, torso pitch 47.4% | [1] |
| Policies from wearable data alone, 3 tasks | 82.0% on average | [1] |
| Fewer cameras | Wrists only 66.5%, head only 39.9%, against 82.0% with all three | [1] |
| Training on human and robot data together | 94.3%, up from 85.0% | [1] |
| Gripper against AgileX Piper's, same motor | Closing force 92.9 against 63.3 N | [1] |

## Cost and BOM

**Under $15,000** to assemble, the authors' claim in the paper of 2026-11-02 [1]. The files that
would let you check it are not out, and `cost` holds that upper bound.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Paper with appendices on hardware and control | PDF | [arXiv 2611.03648](https://arxiv.org/abs/2611.03648) [1] | — |
| 3D model for viewing, one pose | GLB in the page | [Project page](https://pixel-robot.com/pixel/) [2] | Not stated |
| Hardware files, code, data | — | "Open Sourced Soon!" on 2026-11-04 [2] | None yet |

## Strengths and limits

- **Strengths:** mostly bought parts and no CNC work, a lift whose sizing can be recomputed, and
  tests that show what each joint group adds [1].
- **You cannot build it yet** [2], and the paper does not name the base's drive and steering motors
  [1].
- **The authors rule out** stairs, rough ground and multi-finger hands. There is no touch sensing,
  and how well the language model chains skills was not evaluated [1].
- **Tests are small and the authors' own:** the part-by-part result is 5 trials on 3 tasks [1].
- **The size does not agree with the model:** the 3D model's base measures about 488 x 575 mm with
  its side covers, against 455 x 535 mm in the paper [1][2].
- Run time is limited by the small AC pack that feeds the laptop, not by the main battery [1].

## What to reuse

- **A softer finger skin on the wearable than on the robot:** the recorded opening is a little too
  small, so the robot grips a little harder [1].
- **Touch from a camera:** the wrist camera sees the soft finger membrane bend [1].
- **A hold for a swerve base at rest,** so its wheels do not twitch: enter it below 0.01 m/s and
  0.07 rad/s, leave it above 0.05 m/s or 0.08 rad/s [1].
- **Leader angles as hand poses:** turn a leader arm's joint angles into gripper poses first, so the
  controller still applies limits and avoids collisions [1].
- **Camera-only policy inputs, with poses given on the floor below the head,** so human and robot
  data match and an error in head height does not move the hands' frame [1].

## Related robots

- [TidyBot++](tidybot.md): the offset-caster base Pixel argues against. [YOR](yor.md): the paper's
  workspace test puts it close behind, 89.8% against 91.0% overlap with a person's [1].
- [UMI gripper](umi-gripper.md): the handheld data gripper that Pixel's wearable undercuts in
  weight, 386 against 780 g [1].
- [AgileX PiPER](agilex-piper.md): whose gripper it was tested against. [ROBOTIS AI
  Worker](robotis-ai-worker.md): a commercial robot of the same shape.

## Sources

1. [Pixel: A Co-Designed Full-Stack Robot System for Learning General-Purpose Mobile Manipulation (version 1, 2026-11-02)](https://arxiv.org/abs/2611.03648), accessed 2026-11-05
2. [Pixel project page and its 3D model](https://pixel-robot.com/pixel/), accessed 2026-11-04
