---
type: robot
name: Yahboom ROSMASTER M3 Pro
summary: Yahboom's mobile robot with a six-joint arm, two lidars and a depth camera, taught step by step up to picking things from the floor; a finished mobile manipulator for lessons from $1,444, with code that has no licence.
tags: [ros2, moveit, nav2, slam, grasping, raspberry-pi]
keywords: [yahboom, rosmaster, rosmaster-m3-pro, mobile-manipulator, mecanum, dofbot-pro, dabai-dcw2, two-lidars, yolov8, openclaw, voice, kit, humble]
types: [mobile-manipulator]
tier: B
drive: [mecanum]
openness: closed-reference
maker: Yahboom
year:
license: {hardware: , software: , docs: }
links: {repo: "https://github.com/YahboomTechnology/ROSMASTER-M3PRO", docs: "https://www.yahboom.net/study/ROSMASTER-M3PRO", cad: , paper: , site: "https://www.yahboom.store/products/rosmaster-m3-pro", shop: "https://www.yahboom.store/products/rosmaster-m3-pro"}
specs: {arms: 1, dof: 10, payload_kg: 0.41, reach_mm: 300, mass_kg: 3.33, size_mm: "277 x 212 x 572", speed_mps: , runtime_h: 6.4}
stack: {actuators: [dc-gear-motor, "4 x 520 gear motors with encoders; bus servos in the arm"], mcu: "Yahboom's control board", compute: [raspberry-pi-5-8gb, nvidia-jetson-orin-nano-super-kit, "Raspberry Pi 5, Jetson Orin Nano Super or Orin NX"], sensors: [2d-lidar, "two time-of-flight lidars, front left and rear right", "Orbbec Dabai DCW2 depth camera on the arm"], ros2: official}
models: []
cost: {type: kit, usd: 1444, as_of: 2026-12-25, source: "https://www.yahboom.store/products/rosmaster-m3-pro"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-11, stars: 1, active: true}
use_cases: [education, manipulation, navigation, research]
evidence: vendor-claim
last_verified: 2026-12-28
---

# Yahboom ROSMASTER M3 Pro

Wheels, arm, eyes and a course, in one box. The robot drives to a thing, looks at it with the depth camera on its arm, and picks it up; the lessons
build that up from the first motor command [1][2]. What is missing is a
licence for the code, as with the maker's other robots.

## Specs

| Item | Value | Source |
|---|---|---|
| Size | 277 x 212 mm, 572 mm high with the arm straight up (maker's drawing) | [1] |
| Mass | 3.33 kg; 4.12 kg with the display (maker's claims) | [1] |
| Arm | "6DOF" by the maker; in the drawing that seems to count the gripper. `dof: 10` is that and the four wheels | [1] |
| Battery | 12.6 V, 9600 mAh; 6.4 hours, "varies" (maker's claim) | [1] |
| Lidar | Two, front left and rear right, put together to one scan all round | [1][2] |
| ROS 2 | Humble; in a container on the Raspberry Pi | [1] |
| Load and reach of the arm | At most 410 g; takes things within 300 mm of the arm's axis. At which reach it holds the 410 g is not said (maker's claims) | [4] |
| Highest point of the gripper | 552 mm over `base_link` with the arm straight up, so a table of 740 mm is out of reach or nearly so (the height of `base_link` is not given) | [5] |
| At power-up | The arm is limp on purpose until a program holds it | [5] |

A robot of this size with a Jetson does not run 6.4 hours of real work on about 120 Wh (computed from 12.6 V and 9.6 Ah): that would be 19 W on average.
Take it for standing still.

## How it works

Four mecanum wheels carry it, the rear pair on a swinging axle so that all four stay on the ground [1]. Two lidars at the corners see round the
arm's base; the course shows how their scans are joined [2]. For grasping, a network or a marker finds the thing in the colour picture, the depth camera
gives its place in space, and the arm goes there [2]. [slam_toolbox](../software/perception/slam-toolbox.md),
[RTAB-Map](../software/perception/rtab-map.md) and [Nav2](../software/navigation/nav2.md) are in the lessons [2].

## What it is used for

Teaching: mapping, navigation, sorting by colour, shape or height, following a line and clearing it, and voice commands with language models [2].

## Cost and BOM

**$1,444** with a Raspberry Pi 5 (8 GB) and without a display; $1,784 with a Jetson Orin Nano Super, up to $2,614 with an Orin NX and display (type `kit`,
2026-12-25) [1].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Course | Web | [yahboom.net](https://www.yahboom.net/study/ROSMASTER-M3PRO) [2] | None stated |
| Repository | Lessons and links | [ROSMASTER-M3PRO](https://github.com/YahboomTechnology/ROSMASTER-M3PRO) [3] | No licence file |

Learn from it, write your own code for anything you pass on.

## Strengths and limits

- **Strengths:** base, arm, two lidars and depth camera that already fit together [1]; a long, ordered course [2].
- **Limits:** no licence [3]; works on the floor and on low boxes, not on a table [5]; no LeRobot in the course [2].
- **Safety:** the arm swings over a moving base. Keep hands and faces out of its circle, and lift the wheels off the table for the first tests.

## What to reuse

Two small lidars at opposite corners in place of one on top: nothing on the robot blocks the view, and the arm has room.

## Related robots

- [LeKiwi](lekiwi.md) and [XLeRobot](xlerobot.md): open and printed, made for learning from demonstrations.
- [ROSMASTER X3](yahboom-rosmaster-x3.md): the same maker's car without an arm.
- [ROBOTIS's OpenManipulator-X](openmanipulator-x.md) on a [TurtleBot3](turtlebot3.md): the same idea with open documents.

## Sources

1. [Yahboom: ROSMASTER M3 Pro, shop page with drawing and options](https://www.yahboom.store/products/rosmaster-m3-pro), accessed 2026-12-25
2. [Yahboom: ROSMASTER M3 Pro course](https://www.yahboom.net/study/ROSMASTER-M3PRO), accessed 2026-12-25
3. [ROSMASTER-M3PRO repository: README, no licence file, last push](https://github.com/YahboomTechnology/ROSMASTER-M3PRO), accessed 2026-12-25
4. [Yahboom on Hackster: unboxing ROSMASTER M3 Pro, with parts and arm](https://www.hackster.io/yahboomtechnology/unboxing-and-reviewing-rosmaster-m3-pro-ros2-robot-with-d7e89a), accessed 2026-12-28
5. [ROSMASTER-M3PRO repository: PDF lessons, arm solution and questions](https://github.com/YahboomTechnology/ROSMASTER-M3PRO), accessed 2026-12-28
