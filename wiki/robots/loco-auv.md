---
type: robot
name: LoCO AUV
summary: The University of Minnesota's open underwater robot for one person to carry, two tubes with a camera each and three thrusters, for about $4,000 in parts; worth copying for its body and guides, with software of the ROS 1 years.
tags: [ros1, jetson, raspberry-pi, computer-vision, gazebo, 3d-printed]
keywords: [underwater, auv, water-robot, loco, irvlab, university-of-minnesota, ardusub, pixhawk, jetson-tx2, diver-following, gestures, t200]
types: [water-robot]
tier: B
drive: [thrusters]
openness: full
maker: Interactive Robotics and Vision Lab, University of Minnesota
year: 2020
license: {hardware: CC-BY-SA-4.0, software: GPL-3.0, docs: CC-BY-SA-4.0}
links: {repo: "https://github.com/LoCO-AUV/loco_config", docs: "https://github.com/LoCO-AUV/loco_config/wiki", cad: , paper: "https://arxiv.org/abs/2003.09041", site: "https://loco-auv.github.io/", shop: }
specs: {arms: , dof: 3, payload_kg: , reach_mm: , mass_kg: 12.47, size_mm: , speed_mps: 1.5, runtime_h: }
stack: {actuators: "3 x Blue Robotics T100 thrusters; the authors name the T200 for new builds", mcu: "Pixhawk with ArduSub; Adafruit Trinket Pro for the small display", compute: [raspberry-pi-4-4gb, "NVIDIA Jetson TX2 for neural networks", "Raspberry Pi 4 (4 GB) for control"], sensors: [usb-camera, "two cameras, one in each tube", "Bar30 depth sensor", "BNO055 IMU"], ros2: none}
models:
  - {format: [sim], shows: "Gazebo, ROS 1", url: "https://github.com/LoCO-AUV/loco_gazebo", license: GPL-3.0}
cost: {type: bom, usd: 4000, as_of: 2026-12-25, source: "https://loco-auv.github.io/"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2025-07-01, stars: 16, active: false}
use_cases: [research, education, hri]
evidence: researched
last_verified: 2026-12-25
---

# LoCO AUV

LoCO is short for low-cost and open. A university lab made it for schools and groups that cannot pay for a research robot under water, and
gives the plans, a long building guide and the code [1][2]. It swims without a cable. Its place in the wiki is for the body and the guides:
the software and the main computer are old by now.

## Specs

| Item | Value | Source |
|---|---|---|
| Mass | 12.47 kg | [3] |
| Speed | 1.5 m/s | [3] |
| Depth | 100 m by its parts' rating; the guide says "nominally" | [2][3] |
| Thrusters | 3: two at the back, one between the tubes for the pitch; `dof: 3` counts them | [3] |
| Batteries | Four 3S, 8000 mAh LiPo packs, two in each tube | [4] |
| Parts | About $4,000 | [1] |

## How it works

Two clear tubes lie side by side, each with a flat window and a camera. The left one holds a Raspberry Pi 4 and the Pixhawk with ArduSub, the
right one a Jetson TX2 that runs the neural networks; a network cable joins them [3]. It moves forward, turns and pitches, but cannot go
sideways. The lab showed it following a diver and obeying hand signs and printed tags [2][3].

The lab says itself that the diver following is rather poor, that the position is a best guess, and that the two cameras do not take their
pictures at the same moment [2].

## What it is used for

Research on how divers and robots work together, and teaching [3].

## Cost and BOM

About **$4,000** for bought and made parts, by the project's own front page, which has no date (type `bom`) [1]. The robot dates from 2020, so
expect other prices. The Jetson TX2 and the T100 thruster need replacing: the T200 has the same size [3].

## Building it

The wiki on GitHub goes from power and thrusters to ballast and work in the field [2]. Known trouble: printed outer parts soak up water and
change the balance [2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Design documents and guides | Wiki | [loco_config wiki](https://github.com/LoCO-AUV/loco_config/wiki) [2] | CC BY-SA 4.0 |
| Code, Gazebo model | ROS 1 packages | [LoCO-AUV on GitHub](https://github.com/LoCO-AUV) [5] | GPL-3.0 for most; a few small ones differ |

## Safety

- Four large LiPo packs in closed tubes: never below 3 V a cell, which spoils them, and a voltage alarm on each tube, as the lab does [4].
- Its networks were not made to keep people safe. If somebody dives with it, that person needs a way to stop it.

## Strengths and limits

- **Strengths:** a full guide with ballast, field work and traps [2]; free licences [2]; a published paper [3].
- **Limits:** ROS 1 and a Jetson of an old family; the last change was on 2025-07-01 [5]; no way to hold its place sideways.

## What to reuse

- Two tubes: more room, a steady body and a camera pair, from standard parts.
- The checklist for work in the field [2].

## Related robots

- [OpenMantaClaus](openmantaclaus.md): newer, cheaper, with ROS 2.
- [BlueROV2](bluerov2.md): the finished kit with the same family of thrusters.

## Sources

1. [LoCO AUV project page](https://loco-auv.github.io/), accessed 2026-12-25
2. [LoCO AUV wiki: building, capabilities and limits, licences](https://github.com/LoCO-AUV/loco_config/wiki), accessed 2026-12-25
3. [Edge et al.: Design and Experiments with LoCO AUV, 2020](https://arxiv.org/abs/2003.09041), accessed 2026-12-25
4. [LoCO AUV wiki: batteries](https://github.com/LoCO-AUV/loco_config/wiki/Batteries), accessed 2026-12-25
5. [LoCO-AUV repositories: licences and last push](https://github.com/LoCO-AUV), accessed 2026-12-25
