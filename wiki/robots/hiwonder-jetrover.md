---
type: robot
name: Hiwonder JetRover, LanderPi and ROSOrin Pro
summary: Three finished small robots with wheels, a five-joint arm and gripper, lidar and depth camera, for ROS 2 lessons. JetRover lifts 500 g and LanderPi 100 g by the maker's own pages; the ROS code is under the MIT licence, and no LeRobot support by the maker was found.
tags: [ros2, nav2, slam, grasping, raspberry-pi, jetson]
keywords: [hiwonder, jetrover, landerpi, rosorin-pro, mobile-manipulator, mecanum, ackermann, tank, dabai, aurora-930, stl-19p, d500, eai-g4, coin-d6, openclaw, kit]
types: [mobile-manipulator]
tier: B
drive: [mecanum, ackermann, tracks]
openness: software-only
maker: Hiwonder
year:
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/Hiwonder/JetRover", docs: "https://docs.hiwonder.com/projects/JetRover/en/jetson-orin-nano/", cad: , paper: , site: "https://www.hiwonder.com/products/jetrover", shop: "https://www.hiwonder.com/products/jetrover"}
specs: {arms: 1, dof: 10, payload_kg: 0.5, reach_mm: 300, mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "4 geared motors with encoders; six serial bus servos of 35 kg·cm in the arm", mcu: , compute: [raspberry-pi, nvidia-jetson-orin, "Raspberry Pi 5, Jetson Nano, Orin Nano or Orin NX"], sensors: [2d-lidar, "Slamtec A1 or EAI G4 lidar", "Orbbec DaBai depth camera at the wrist"], ros2: official}
models:
  - {format: [urdf], shows: "JetRover on mecanum wheels, Ackermann and tracks", url: "https://github.com/Hiwonder/JetRover/tree/Jetson_nano_ros1/ros_ws/src/hiwonder_simulations/hiwonder_description/urdf", license: MIT}
  - {format: [urdf], shows: "LanderPi; its masses add up to a fraction of the robot's", url: "https://github.com/Hiwonder/LanderPi/tree/main/src/simulations/landerpi_description/urdf", license: MIT}
cost: {type: retail, usd: 1607.99, as_of: 2026-12-28, source: "https://ozrobotics.com/shop/robot-car-with-robotic-arm-powered-by-ros-jetrover-and-jetson-nano-developer-kit-mecanum-a1-lidar/"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-14, stars: 8, active: true}
use_cases: [education, manipulation, navigation]
evidence: vendor-claim
last_verified: 2026-12-28
---

# Hiwonder JetRover, LanderPi and ROSOrin Pro

One maker's three answers to "drive there and pick it up": the small LanderPi, the strong JetRover and the newer ROSOrin Pro [1]. All come built, with
lidar, a depth camera at the wrist and lessons. They show what a buyer gets for the money today, and where such robots stop.

## Specs

The header describes JetRover. The maker's claims, unless the source column says otherwise.

| What | LanderPi | JetRover | ROSOrin Pro | Source |
|---|---|---|---|---|
| Base | mecanum, Ackermann or tracks | the same, or all three in one | mecanum on swinging arms | [1] |
| Strongest servo in the arm | 6 kg·cm | 35 kg·cm | 21 kg·cm | [1] |
| Load of the arm | **100 g** | **500 g** | 500 g | [2][3][11] |
| Radius in which it grasps | 230 mm | 300 mm | 300 mm | [2][3][11] |
| First axis of the arm over the floor, mecanum | 123 mm | 194 mm | not found | computed from [4][5] |
| Shoulder over the floor | 155 mm | 227 mm | not found | computed from [4][5] |
| Lidar | STL-19P | Slamtec A1 or EAI G4 | COIN-D6 | [1] |
| Depth camera | Aurora 930 Pro | Orbbec DaBai | Aurora 930 Pro | [1] |
| Computer | Raspberry Pi 5 | Raspberry Pi 5 or Jetson | Raspberry Pi 5 or Jetson | [1] |
| Battery | 7.4 V 2.2 Ah, 16 Wh | 11.1 V 6 Ah, 67 Wh | 11.1 V 6 Ah, 67 Wh | [1], Wh computed |

At what reach the arms hold their load is not said. LanderPi's load is told in two ways: 100 g in its lessons [3], and a 500 g weight in the gripper in the
maker's own article [6]. Take the lower one. Mass and size are only in shops that we could not open.

## How it works

The arm stands on the deck and works round the robot's front. **By its geometry JetRover's highest tool point is about 0.62 m above the floor and LanderPi's about
0.43 m** (computed from [4][5], arm straight up). So neither takes a thing from a table of 0.74 m; they work on the floor and on boxes. The wrist camera sees the thing, and the depth
picture gives its place.

Hiwonder itself puts LanderPi forward for learning ROS 2 and arm kinematics, JetRover for heavier loads and better maps, and ROSOrin Pro for language models [1].

## What it is used for

Lessons: mapping, navigation, colour sorting, carrying small blocks, voice commands with language models [1][2][3].

## Cost and BOM

At one reseller on 2026-12-28 (type `retail`): JetRover with a Jetson Nano and mecanum wheels $1,607.99 [7], LanderPi with a Raspberry Pi 5 $911.99 [8]. In the maker's shop LanderPi costs from $429.99 without a Pi to $789.99 with a 4 GB Pi and the largest kit, all in stock [12].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| JetRover | ROS 1 and ROS 2 branches, URDF | [JetRover](https://github.com/Hiwonder/JetRover) [4] | MIT |
| LanderPi | ROS 2, URDF | [LanderPi](https://github.com/Hiwonder/LanderPi) [5] | MIT |
| Boards, chassis | closed | | |

## Strengths and limits

- **Strengths:** everything fits together on the first day; MIT code; in JetRover, stronger servos than in its two sisters [1].
- **Limits:** a table is out of reach; LanderPi's battery is that of a toy car; no LeRobot support by the maker was found for these three.
- **Simulation:** a user added up LanderPi's URDF and found 3.7 to 7 times less than the robot weighs (issue 2, December 2026) [9]. Put real masses in before you believe a simulated tip.
- **Support:** a buyer got a memory card with another robot's software and called the lessons incomplete (issue 1) [10].

## Related robots

- [Yahboom ROSMASTER M3 Pro](yahboom-rosmaster-m3-pro.md): the same class with two lidars.
- [Waveshare UGV Rover](waveshare-ugv-rover.md): with an arm of three joints, and cheaper.
- [Hiwonder MentorPi](hiwonder-mentorpi.md): the same maker's car without an arm.
- [LeKiwi](lekiwi.md): open, printed, and made for LeRobot.

## Sources

1. [Hiwonder's forum: LanderPi, JetRover or ROSOrin Pro, with a table (2026-09-23)](https://forum.hiwonder.com/raw/279), accessed 2026-12-28
2. [Hiwonder: JetRover, arm control course](https://docs.hiwonder.com/projects/JetRover/en/jetson-orin-nano/docs/7.Robot_Arm_Control_Course.html), accessed 2026-12-28
3. [Hiwonder: LanderPi, arm basic control](https://wiki.hiwonder.com/projects/LanderPi/en/latest/docs/9_Robotic_Arm_Basic_Control.html), accessed 2026-12-28
4. [JetRover repository: URDF, licence, last push](https://github.com/Hiwonder/JetRover), accessed 2026-12-28
5. [LanderPi repository: URDF, licence](https://github.com/Hiwonder/LanderPi), accessed 2026-12-28
6. [Hiwonder on Hackster: five design innovations of LanderPi](https://www.hackster.io/HiwonderRobot/5-design-innovations-that-define-landerpi-s-embodied-ai-cd5bf1), accessed 2026-12-28
7. [Oz Robotics: JetRover, Jetson Nano, mecanum, A1](https://ozrobotics.com/shop/robot-car-with-robotic-arm-powered-by-ros-jetrover-and-jetson-nano-developer-kit-mecanum-a1-lidar/), accessed 2026-12-28
8. [Oz Robotics: LanderPi Standard, Raspberry Pi 5 4 GB](https://ozrobotics.com/?p=207693), accessed 2026-12-28
9. [LanderPi issue 2: the URDF's mass](https://github.com/Hiwonder/LanderPi/issues/2), accessed 2026-12-28
10. [LanderPi issue 1: wrong memory card](https://github.com/Hiwonder/LanderPi/issues/1), accessed 2026-12-28
11. [Hiwonder: ROSOrin Pro, arm motion control](https://wiki.hiwonder.com/projects/rosorin-pro/en/latest/docs/8_Robotic_Arm_Motion_Control.html), accessed 2026-12-28
12. [Hiwonder: LanderPi, variants and prices](https://www.hiwonder.com/products/landerpi.js), accessed 2026-12-28
