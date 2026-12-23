---
type: robot
name: Robonine parallel gripper for SO-ARM100 and SO-ARM101
summary: Printed parallel-jaw gripper that replaces the SO-101's swinging jaw, one STS3215 servo driving two racks for an 84 mm stroke; about $50 in parts, permissively licensed, strong enough to crack its own clamps and heavy enough to cost the arm payload.
tags: [gripper, parallel-jaw, rack-and-pinion, feetech, sts3215, so-101, so-100, 3d-printed, low-cost, end-effector]
category: gripper
tier: B
openness: full
maker: Robonine (Robo9)
year: 2025
license: {hardware: CERN-OHL-P-2.0, software: Apache-2.0, docs: CC-BY-4.0}
links: {repo: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper", docs: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/docs", cad: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/models", paper: , site: "https://robonine.com"}
specs: {dof: 1, payload_kg: 0.3, reach_mm: , mass_kg: 0.17, size_mm: "128 x 130.5 x 109", speed_mps: , runtime_h: }
stack: {actuators: "1 x Feetech STS3215 (ST-3215-C018, 12 V)", mcu: "none; it joins the arm's servo bus", compute: "the arm's host PC", sensors: ["servo encoder", "optional USB or depth camera on the holder"], sim_models: ["URDF/Xacro (SO-101 with this gripper, in the repo's ROS 2 Humble package)"], ros2: "simulation package only (Humble)"}
cost: {type: bom, usd: 50, as_of: 2026-01-01, source: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/bom.md"}
build: {difficulty: 2, hours: 0.75, print_hours: 4}
maturity: {last_commit: 2026-11-18, stars: 230, active: true}
use_cases: [manipulation, teleop, imitation-learning, education]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper", title: "Robonine parallel gripper: repository README and product drawings", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/specifications.md", title: "Parallel gripper specifications", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/bom.md", title: "Parallel gripper bill of materials", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/assembly-guide.md", title: "Parallel gripper assembly guide", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/models", title: "Parallel gripper models: STL and STEP files, print settings", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/RELICENSING.md", title: "Parallel gripper relicensing record", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/issues", title: "Parallel gripper issues and pull requests", accessed: 2026-12-18}
  - {url: "https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/simulation", title: "Parallel gripper simulation package and status table", accessed: 2026-12-18}
  - {url: "https://github.com/TheRobotStudio/SO-ARM100", title: "SO-ARM100 repository: SO-101 URDF", accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot/blob/main/src/lerobot/robots/so_follower/so_follower.py", title: "LeRobot 0.7.2: SO follower driver", accessed: 2026-12-18}
---

# Robonine parallel gripper for SO-ARM100 and SO-ARM101

A printed gripper that bolts to the wrist of an [SO-101](so-101.md) or SO-100 in place of its
swinging jaw. One servo turns a pinion between two racks, so both jaws slide together and the grasp
stays centred [1]. Choose it for wide or flat-sided objects and a proper camera holder. Know the two
prices first: it grips hard enough to break its own printed parts [7], and its extra weight costs
the arm payload.

## Specs

| Item | Value | Source |
|---|---|---|
| Stroke | 84 mm, two moving jaws | [2] |
| Gripping force | 120 N maximum (maker's claim, no test conditions) | [2] |
| Speed | 14 mm/s maximum (maker's claim) | [2] |
| Repeatability | 0.5 mm (maker's claim, no method) | [2] |
| Payload | 0.3 kg, on the maker's drawing | [1] |
| Mass | 170 g, printed in PLA at 30% infill | [2] |
| Size (W x D x H) | 128 x 130.5 x 109 mm | [2] |
| Mount | Ø20 mm flange, 7 mm bore, four 3.2 mm holes | [2] |
| Servo | Feetech STS3215 at 12 V, 30 kg·cm stall | [2][3] |

## How it works

The servo carries a printed pinion with a rack above and below it. Each rack is fixed to one jaw,
and the jaws slide on two 6 mm rods of carbon, aluminium or steel; a small flanged bearing sits
behind each rack [3][4]. The gripper joins the arm's own bus, board and supply [4]. The listed servo
is the 12 V one [3], but an SO-101 built from its own parts list runs 7.4 V servos on 5 V [9]: match
the servo to the arm.

**Force.** The pinion has 18 teeth of module 0.8, a 7.2 mm pitch radius (read from the STL [5]). At
the servo's 30 kg·cm stall each jaw could push 204 N before friction (2.94 N·m ÷ 14.4 mm, computed
from [2][5]). The assembly guide sets the servo's torque limit to 500, half of its range [4], and
LeRobot writes the same limit when it connects [10]. That leaves about 102 N per jaw at best. The
maker does not say whether its 120 N is per jaw, or at which limit it was reached.

**What it costs the arm.** The SO-101's own gripper and jaw weigh 99 g in its URDF [9], so this one
adds about 71 g at the hand. With the arm stretched level, a 12 V SO-101's shoulder then needs 1.10
N·m to hold the empty arm, more than its 0.98 N·m rated torque, and the load it holds at half stall
falls from 0.15 kg to 0.09 kg (computed from [2][9]).

**Software.** The repository has a small Python script on Feetech's SDK and no LeRobot set-up of its
own [1]. The gripper answers as servo 6 like the original, but its opening is a width, not a jaw
angle, so SO-101 recordings made with the swinging jaw do not match it on that channel.

## What it is used for

A wrist upgrade for SO-100 and SO-101 arms, with holders for small USB cameras, the Orbbec Gemini 2
and RealSense D405, D435 and D455 [2]. A community version carries microscope slides [1]. The
[SO-ARM 102](so-arm-102.md)'s gripper grew from it; the files here are for the older arms.

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| One gripper: servo 29, printing 12, rods 4, fasteners 3, bearings 2 | about 50 | BOM | January 2026 | [3] |
| The same, buying full packs of small parts | about 84 | BOM | January 2026 | [3] |

## Building it

**Difficulty 2:** printed parts, a servo, two rods, two bearings and a few screws; no soldering. The
maker estimates 2 to 4 hours of printing and 30 to 45 minutes of assembly [1].

- **Print the newer parts.** The README and BOM list clamp `RB9.01.062.020` and rack `.030`, but the
  assembly guide uses `.021` and `.031` with two printed nails, `.100` [1][3][4]. `models/` holds
  both.
- **Ignore the assembly PDF.** It shows an older design with LM6UU linear bearings that the BOM does
  not have; the Markdown guide is the current one [1][4][7].
- **Test the rods first.** Holes came out too tight for 6 mm rods in PETG [7]. A test plate and
  clamps bored at 6.0 to 6.3 mm are supplied [5].
- **Print gear and racks solid.** The model notes say 30% infill in one line and 100% in another;
  the README says 100% [1][5].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD and print files | STEP, STL | [models/](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/models) | CERN-OHL-P-2.0 |
| Control script, simulation package | Python, Xacro | [software/](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/software), [simulation/](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/simulation) | Apache-2.0; arm meshes are TheRobotStudio's |
| BOM, guides, drawings | Markdown, PDF | [docs/](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/docs) | CC-BY-4.0 |

Releases up to v0.3.1 were GPL-3.0 and stay so. The change of licence was merged on 2026-08-24 [7],
while its own record still reads "IN PROGRESS" and waits for three contributors' consent [6].

## Strengths and limits

- **Strengths:** a constant grasp centre and an 84 mm opening from one servo; about $50; holders for
  common cameras; full CAD under a permissive hardware licence.
- **It can break itself.** One user warned that the force risks the printed parts; another snapped a
  thin clamp on a chess piece and saw tall round objects slip on the small contact area [7].
- **A D435 sits too close:** the closed jaws leave its view [7].
- **Simulation is partly untested.** The maker marks Gazebo and MuJoCo ready, Webots unstable,
  CoppeliaSim and Isaac Sim not tested [8]. An open issue reports a misaligned link [7].

## What to reuse

- One pinion between two racks: two moving jaws and a fixed grasp centre from one servo.
- A small rod-fit test plate printed before the real parts [5].

## Related robots

- [SO-101](so-101.md), [SO-ARM 102](so-arm-102.md), [Robotiq 2F-85](robotiq-2f-85.md) (the
  industrial 85 mm gripper) and [UMI gripper](umi-gripper.md). When it is worth fitting: [Choose a
  low-cost arm](../guides/choose-a-low-cost-arm.md).

## Sources

1. [Robonine parallel gripper: repository README and product drawings](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper), accessed 2026-12-18
2. [Parallel gripper specifications](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/specifications.md), accessed 2026-12-18
3. [Parallel gripper bill of materials](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/bom.md), accessed 2026-12-18
4. [Parallel gripper assembly guide](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/docs/assembly-guide.md), accessed 2026-12-18
5. [Parallel gripper models: STL and STEP files, print settings](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/models), accessed 2026-12-18
6. [Parallel gripper relicensing record](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/blob/main/RELICENSING.md), accessed 2026-12-18
7. [Parallel gripper issues and pull requests](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/issues), accessed 2026-12-18
8. [Parallel gripper simulation package and status table](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper/tree/main/simulation), accessed 2026-12-18
9. [SO-ARM100 repository: SO-101 URDF](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-12-18
10. [LeRobot 0.7.2: SO follower driver](https://github.com/huggingface/lerobot/blob/main/src/lerobot/robots/so_follower/so_follower.py), accessed 2026-12-18
