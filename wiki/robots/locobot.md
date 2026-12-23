---
type: robot
name: Interbotix LoCoBot
summary: Trossen Robotics' ready-built ROS mobile manipulator for teaching and research, with a Create 3 or Kobuki base, an Intel NUC, a depth camera, an optional lidar and a small Dynamixel arm. Open software, closed hardware, and apparently no longer sold.
tags: [trossen, interbotix, locobot, create3, kobuki, dynamixel, widowx, pincherx, pyrobot, nav2, moveit, realsense, rplidar]
category: mobile-manipulator
tier: B
openness: software-only
maker: Trossen Robotics (Interbotix)
year: 2019
license: {hardware: , software: BSD-3-Clause, docs: }
links: {repo: "https://github.com/Interbotix/interbotix_ros_rovers", docs: "https://docs.trossenrobotics.com/interbotix_xslocobots_docs/", cad: , paper: "https://arxiv.org/abs/1906.08236", site: "https://www.trossenrobotics.com/"}
specs: {dof: 11, payload_kg: 0.25, reach_mm: , mass_kg: , size_mm: , speed_mps: 0.46, runtime_h: }
stack: {actuators: "arm of DYNAMIXEL X-series servos (WidowX 250 6DOF: 7 x XM430-W350, 2 x XL430-W250); 2XL430-W250 camera pan-tilt; iRobot Create 3 two-wheel base (Yujin Kobuki on older units)", mcu: "iRobot Create 3 base controller; ROBOTIS U2D2 adapter for the servos", compute: "Intel NUC8i3BEH, Core i3, 8 GB RAM, 240 GB SSD", sensors: ["Intel RealSense D435 on a pan-tilt", "SLAMTEC RPLidar A2 (optional)", "Create 3 IMU, optical floor sensor, wheel encoders, cliff sensors, bumper and IR sensors"], sim_models: ["URDF/xacro (interbotix_xslocobot_descriptions)", "Gazebo Classic (interbotix_ros_rovers, humble branch)"], ros2: official}
cost: {type: retail, usd: 6449.95, as_of: 2026-05-10, source: "https://www.trossenrobotics.com/"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2023-05-18, stars: 48, active: false}
use_cases: [research, education, navigation, manipulation, teleop]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://docs.trossenrobotics.com/interbotix_xslocobots_docs/", title: "Trossen docs: X-Series LoCoBots", accessed: 2026-12-18}
  - {url: "https://github.com/Interbotix/interbotix_ros_rovers", title: "interbotix_ros_rovers repository (main branch, ROS 1)", accessed: 2026-12-18}
  - {url: "https://github.com/Interbotix/interbotix_ros_rovers/tree/humble", title: "interbotix_ros_rovers, humble branch (ROS 2)", accessed: 2026-12-18}
  - {url: "https://iroboteducation.github.io/create3_docs/", title: iRobot Create 3 documentation, accessed: 2026-12-18}
  - {url: "https://docs.trossenrobotics.com/interbotix_xsarms_docs/specifications.html", title: "Trossen docs: X-Series arm specifications", accessed: 2026-12-18}
  - {url: "https://www.trossenrobotics.com/", title: "Trossen Robotics store, live catalogue and Internet Archive captures of LoCoBot listings (2022 to 2026)", accessed: 2026-12-18}
  - {url: "https://arxiv.org/abs/1906.08236", title: "Murali et al.: PyRobot paper (arXiv:1906.08236)", accessed: 2026-12-18}
  - {url: "https://github.com/facebookresearch/pyrobot", title: PyRobot repository README, accessed: 2026-12-18}
  - {url: "https://github.com/Interbotix/interbotix_ros_rovers/issues", title: interbotix_ros_rovers issues and pull requests, accessed: 2026-12-18}
  - {url: "https://github.com/huggingface/lerobot", title: LeRobot 0.7.2 repository, accessed: 2026-12-18}
---

# Interbotix LoCoBot

A ready-built mobile manipulator for teaching and research from Trossen Robotics' Interbotix brand: a
round robot-vacuum base, an aluminium tower with an Intel NUC, a depth camera on a pan-tilt, an optional
lidar and one small Dynamixel arm, all run by ROS [1][2]. The name goes back to PyRobot, a 2019 Python
interface from Facebook Research that was paired with low-cost robots such as this one [7][8].

**It is probably discontinued.** That is an inference, not an announcement: on 2026-12-18 Trossen's store
listed no LoCoBot, and the archived listings of 2026-05-10 were all out of stock [6]. Trossen ended its
older hardware lines in July 2025 ([its arms](interbotix-x-series-arms.md) among them), in a notice that
does not name the LoCoBot. Read it as a worked example of navigation and manipulation on one robot, not as
something to buy.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | "LoCoBot V4": Create 3 base, WidowX 250 6DOF arm, no lidar. Reach and mass stay empty, because Trossen's own figures disagree | [6] |
| Degrees of freedom | 11 counted: 2 wheels, camera pan and tilt, 6 arm joints, gripper | [1][3] |
| Base | iRobot Create 3, or Yujin Kobuki on older units; two driven wheels, 233 mm track on the Create 3 | [1][3] |
| Speed | 0.306 m/s with the base's safety on, 0.46 m/s with it off, which is Trossen's default (maker's claims) | [1][4] |
| Base payload | 9 kg directly above the centre of gravity (iRobot's claim) | [4] |
| Mass | 11.25 kg in Trossen's table, which dates from the Kobuki version; the Create 3 model with lidar sums to 10.09 kg | [1][3] |
| Sensors | RealSense D435 on the pan-tilt; optional RPLidar A2 on top of the tower, 657 mm above the floor (computed from the model) | [1][3] |
| Computer | Intel NUC8i3BEH: Core i3, 8 GB RAM, 240 GB SSD | [1] |
| Power | 26 Wh pack in the Create 3; a separate "50,000mAh" power bank for all the rest | [1][4] |
| Runtime | 90 minutes for the Kobuki version; about 4 h for the power bank alone (maker's claims). Not stated for the Create 3 version | [1][6] |

| Arm option | Joints | Working payload | Reach in the LoCoBot table | Reach in the arm docs | Source |
|---|---|---|---|---|---|
| PincherX 100 | 4 + gripper | 50 g | 300 mm | 335 mm | [1][5] |
| WidowX 200 | 5 + gripper | 200 g | 550 mm | 580 mm | [1][5] |
| WidowX 250 6DOF | 6 + gripper | 250 g | 750 mm | 679 mm | [1][5] |

## How it works

The deck is 3 mm aluminium plate on T-slot extrusion [1]. The arm stands 92 mm in front of the wheel axle,
with the tower and battery behind it [3]. There is no lift. The robot is heavy for its arm: with the
WidowX 250 stretched level straight ahead, it takes about 1.45 kg at the gripper to tip it over the front
caster (computed from the masses in [3], standing still). The base is the part near its limit, carrying
about 7.2 kg, 80% of iRobot's rating (computed from [3][4]).

The NUC runs everything: servo driver, camera, lidar, MoveIt and navigation [1]. The Create 3 runs its own
ROS 2 nodes and joins through a USB-to-Ethernet adapter [1]. The `main` branch holds the ROS 1 Noetic
packages [2]; ROS 2 lives on `humble`, last changed on 2025-02-04, and there is no Jazzy branch [3].

On `humble`, [Nav2](../software/nav2.md) drives on maps from RTAB-Map or
[slam_toolbox](../software/slam-toolbox.md), and MoveIt 2 plans the arm [3]. The two are separate: Nav2
sees a circle of 0.25 m radius, while the WidowX 250 can reach about 0.75 m ahead of the axle (computed
from [3]). So the arm has to be folded into its cradle before driving.

## What it is used for

- Courses and research that need navigation and manipulation on one robot, under ROS 1 or ROS 2 [1].
- PyRobot, now archived, aimed it at machine-learning researchers new to robotics [7][8].

## Cost and BOM

Sold assembled; no BOM is published. The last listings found are Internet Archive captures of 2026-05-10,
all out of stock [6]:

| Model | Without lidar (USD, retail) | With lidar (USD, retail) |
|---|---|---|
| Base with camera and NUC, no arm | 3,435.95 | 3,939.95 |
| PincherX 100 | 3,759.95 | 4,269.95 |
| WidowX 200 | 5,699.95 | 6,199.95 |
| WidowX 250 6DOF | 6,449.95 | 6,959.95 (ROS 1 listing) |

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS packages | ROS 1 and ROS 2 (Galactic, Humble) | [interbotix_ros_rovers](https://github.com/Interbotix/interbotix_ros_rovers) [2][3] | BSD-3-Clause |
| Robot model | URDF/xacro, STL meshes | `interbotix_xslocobot_descriptions` [2] | BSD-3-Clause |
| Documentation | Website | [1] | Copyright Trossen, no licence |
| Hardware | No CAD, no BOM; base, NUC, camera, lidar and servos are bought products | — | Closed |

## Strengths and limits

- **Strengths:** autonomous navigation and arm planning on one machine, with the maker's own ROS 1 and
  ROS 2 packages [2][3]; it stands firm at its rated payload (computed above); thorough documentation [1].
- **Limits, hardware:** probably no longer sold [6]; closed design; two batteries with two chargers [1].
  Trossen's default setting turns off the Create 3's cliff stop, backup limit and bumper reflexes, and no
  hardware stop switch is described [1].
- **Limits, software:** it ends at Humble, where the perception, landmark and MoveIt-interface packages
  are switched off, so those work under ROS 1 only [3]. Open reports say that Nav2's planner hangs (#58),
  that nothing starts after following the ROS 2 navigation page (#60) and that the base drifts in Gazebo
  (#46); a user's Nav2 fixes (#35) were never merged [9]. The ROS 2 navigation README still names
  `move_base`, and the ROS 2 setup page asks for Ubuntu 20.04 [1][3]. LeRobot has no driver for it [10].

## What to reuse

- One Python object for the whole robot, so students can script it without knowing ROS [1][2].
- One launch argument that points MoveIt at the real arm, at Gazebo or at a fake arm [3].
- A small skid 2 mm off the floor behind the wheels, which catches the robot if it tips back [3].
- One documentation page per package, with a node diagram and a table of every launch argument [1].

## Related robots

- [Interbotix X-Series arms](interbotix-x-series-arms.md): the arm family it carries, itself discontinued.
- [TurtleBot](turtlebot.md): TurtleBot 4 uses the same Create 3 base with a lidar and no arm.
- [Hello Robot Stretch](hello-robot-stretch.md): a larger single-arm research robot that is still sold.
- [LeKiwi](lekiwi.md): a printed mobile manipulator for a small part of the price, without navigation.

## Sources

1. [Trossen docs: X-Series LoCoBots](https://docs.trossenrobotics.com/interbotix_xslocobots_docs/), accessed 2026-12-18
2. [interbotix_ros_rovers repository (main branch, ROS 1)](https://github.com/Interbotix/interbotix_ros_rovers), accessed 2026-12-18
3. [interbotix_ros_rovers, humble branch (ROS 2)](https://github.com/Interbotix/interbotix_ros_rovers/tree/humble), accessed 2026-12-18
4. [iRobot Create 3 documentation](https://iroboteducation.github.io/create3_docs/), accessed 2026-12-18
5. [Trossen docs: X-Series arm specifications](https://docs.trossenrobotics.com/interbotix_xsarms_docs/specifications.html), accessed 2026-12-18
6. [Trossen Robotics store, live catalogue and Internet Archive captures of LoCoBot listings (2022 to 2026)](https://www.trossenrobotics.com/), accessed 2026-12-18
7. [Murali et al.: PyRobot paper (arXiv:1906.08236)](https://arxiv.org/abs/1906.08236), accessed 2026-12-18
8. [PyRobot repository README](https://github.com/facebookresearch/pyrobot), accessed 2026-12-18
9. [interbotix_ros_rovers issues and pull requests](https://github.com/Interbotix/interbotix_ros_rovers/issues), accessed 2026-12-18
10. [LeRobot 0.7.2 repository](https://github.com/huggingface/lerobot), accessed 2026-12-18
