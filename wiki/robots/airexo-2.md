---
type: robot
name: AirExo-2
summary: Shanghai Jiao Tong University's pair of exoskeleton arms without motors, on a rolling stand, that records how a person moves so that a robot can learn it; about $600 in parts without the camera, with CAD and code for non-commercial use.
tags: [3d-printed, low-cost, bimanual, leader-follower, action-policy, non-commercial]
keywords: [exoskeleton, wearable, airexo, teleoperation, in-the-wild, demonstration, rise-2, flexiv-rizon, robotiq-2f-85, realsense-d415, sjtu, corl-2025, physical-ai]
types: [exoskeleton]
tier: B
drive: []
openness: full
maker: Shanghai Jiao Tong University and Noematrix
year: 2025
license: {hardware: CC-BY-NC-SA-4.0, software: CC-BY-NC-SA-4.0, docs: }
links: {repo: "https://github.com/AirExo/AirExo-2", docs: "https://airexo.tech/airexo2/static/pdfs/installation-guide.pdf", cad: "https://github.com/AirExo/AirExo-2/tree/main/assets/models/AirExo-2", paper: "https://arxiv.org/abs/2503.03081", site: "https://airexo.tech/airexo2/", shop: }
specs: {arms: 2, dof: 14, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "none: the person moves it", mcu: , compute: "PC", sensors: ["an angle encoder at each joint", "Intel RealSense D415 depth camera on the stand"], sim_models: [], ros2: }
cost: {type: bom, usd: 600, as_of: 2025-03-05, source: "https://arxiv.org/abs/2503.03081"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-04-03, stars: 45, active: false}
use_cases: [data-collection, imitation-learning, teleop, manipulation, research]
evidence: researched
last_verified: 2026-12-25
---

# AirExo-2

An exoskeleton that helps a robot and not its wearer. Two arms hang on a stand; a person slips into them and does a task, and an encoder at every
joint writes down the movement [1]. No robot is needed while recording. Afterwards the software paints the person out of the picture and a robot in, so a
robot can learn from it [1]. It is in the wiki because data is what robot learning lacks, and this is one of the cheap ways to get it.

## Specs

| Item | Value | Source |
|---|---|---|
| Arms | Two, the size of the robot's own arms (1:1), with the same order of joints; `dof: 14` counts seven for each arm, without the grippers | [1][2] |
| Made for | Two Flexiv Rizon 4 arms with Robotiq 2F-85 grippers | [2][3] |
| Body | 20 x 20 mm aluminium profiles, joints printed in carbon-fibre PLA, stand on wheels | [1][3] |
| Camera | One RealSense D415 on top of the stand | [1] |
| Changing an encoder | 2 minutes, instead of 15 in the first AirExo (the makers' figure) | [1] |

## How it works

Each joint turns a disc whose gear drives an encoder at its side. The middle of the joint is hollow, so the wires are not pulled when it turns [1]. As
the arms have the shape of the robot's, joint angles go across one to one. A calibration first finds the zero of each joint and the place of the
camera [1][2]. The same arms can also steer a real robot directly, as a [leader arm](so-101.md) does [2].

The learning method that comes with it, RISE-2, takes colour and depth pictures. In the makers' own tests, a policy trained only on these recordings was
about as good as one trained with a steered robot [1].

## What it is used for

Collecting examples of work with two arms, away from the lab, and training policies on them [1].

## Cost and BOM

**$600** for both arms and the stand, without the camera, by the paper (type `bom`) [1]. The robot arms that it is made for cost many times more: the
paper counts about $60,000 for the robots of one steering station [1].

## Building it

- A good printer matters: the guide used a Bambu Lab X1C with carbon-fibre PLA and a second material for the supports [3].
- Cut the profiles to length, press in the bearings (F6805ZZ) and set each zero. The guide has eight pages with pictures [3].
- **Another robot?** Change the lengths of the links in the CAD [3]. The arms fit only a robot with the same order of joints.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD of all parts | SolidWorks, STEP | [assets/models](https://github.com/AirExo/AirExo-2/tree/main/assets/models/AirExo-2) [2] | CC BY-NC-SA 4.0 |
| Code | Python | [AirExo-2](https://github.com/AirExo/AirExo-2) [2] | CC BY-NC-SA 4.0 |

**Not for a product:** the licence forbids commercial use [2].

## Safety

It has no motors, so it cannot push its wearer. Two things remain. Fingers and hair can be pinched in the joints and grippers. And when it
steers a real robot, that robot moves as fast as the person: keep people out of its reach and a hand on its emergency stop. The authors have the robot
move slowly to the pose of the exoskeleton first, before it follows [2].

## Strengths and limits

- **Strengths:** cheap [1]; complete CAD [2]; records without a robot [1].
- **Limits:** only two-finger grippers [1]; the camera's view and the look of the scene must fit the robot; non-commercial [2]; no change since
  2026-04-03 [2].

## What to reuse

- The hollow joint with the encoder at its side, for any leader arm.
- The slow alignment before a robot follows a person.

## Related robots

- [UMI gripper](umi-gripper.md): the other way to record without a robot, a gripper in the hand with a camera.
- [ALOHA](aloha.md): steering with two leader arms.
- [SO-101](so-101.md): one cheap leader and follower.
- [OpenExo](openexo.md): an exoskeleton with motors.

<!-- papers:start -->
## Papers

- **[AirExo-2](../papers/data-collection.md#airexo-2),** 2025: Wear a copy of the robot's arms while you do the task, and paint the robot into the pictures before you train.
<!-- papers:end -->

## Sources

1. [Fang et al.: AirExo-2, 2025](https://arxiv.org/abs/2503.03081), accessed 2026-12-25
2. [AirExo-2 repository: README, LICENSE, CAD and last push](https://github.com/AirExo/AirExo-2), accessed 2026-12-25
3. [AirExo-2 installation guide](https://airexo.tech/airexo2/static/pdfs/installation-guide.pdf), accessed 2026-12-25
