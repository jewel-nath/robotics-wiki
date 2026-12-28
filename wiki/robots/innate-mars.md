---
type: robot
name: Innate MARS
summary: Small two-wheeled robot with a five-joint arm, a lidar, a stereo camera and a Jetson, sold with an app, navigation and a LeRobot plugin. Its hardware and software are open, but the maker has paused production. Close to a model of what a learning robot on wheels can be.
tags: [ros2, nav2, slam, lerobot, jetson, action-policy]
keywords: [innate, mars, maurice, innate-os, mobile-manipulator, differential-drive, ddsm210, hub-motor, dynamixel, xl430, xl330, rplidar-a1, oak-d, zenoh, leader-arm, agent]
types: [mobile-manipulator]
tier: B
drive: [differential]
openness: full
maker: Innate
year: 2025
license: {hardware: CERN-OHL-S-2.0, software: Apache-2.0, docs: }
links: {repo: "https://github.com/innate-inc/innate-os", docs: "https://docs.innate.bot/robots/mars.md", cad: "https://github.com/innate-inc/mars", paper: , site: "https://www.innate.bot/mars"}
specs: {arms: 1, dof: 8, payload_kg: 0.25, reach_mm: 400, mass_kg: , size_mm: , speed_mps: 0.4, runtime_h: }
stack: {actuators: [waveshare-ddsm210, "2 x Waveshare DDSM210 hub motors; arm and head on 7 Dynamixel servos: 2 XL430, 1 XC430, 4 XL330"], mcu: "the maker's own board, KiCad files published", compute: [nvidia-jetson-orin-nano-super-kit, "Jetson Orin Nano Super 8 GB"], sensors: [slamtec-rplidar, "Slamtec A1M8 lidar", "Luxonis OAK-D W stereo camera on a tilting head", "Arducam wide camera at the wrist"], ros2: official}
models:
  - {format: [urdf], shows: "robot; its masses add up to far less than the parts weigh", url: "https://github.com/innate-inc/innate-os/tree/main/ros2_ws/src/mars_bot/mars_description/urdf", license: Apache-2.0}
cost: {type: retail, usd: 995, as_of: 2026-12-28, source: "https://docs.innate.bot"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-12-02, stars: , active: true}
use_cases: [research, imitation-learning, navigation, education, data-collection]
evidence: researched
last_verified: 2026-12-28
---

# Innate MARS

A robot of knee height that maps a flat, drives to a place and grasps with a small arm. It is run from a phone or a language model, and learns from a leader arm [1][2].
**It cannot be ordered now:** "We've paused production to build our next robot" [3]. Its files stay useful, for few robots of this size have navigation, a learned arm and open hardware together.

## Specs

| Item | Value | Source |
|---|---|---|
| Drive | two hub motors and a 3/4 inch ball caster; 0.4 m/s, 0.8 m/s in the fastest mode; held at 0.26 m/s while it records | [4][5] |
| Arm | five joints and a gripper. 400 mm and 250 g in the documents, 254 mm and 200 g in the repository | [1][6] |
| Arm's height | first joint 40 mm, shoulder 85 mm over the floor (computed from the URDF) | [7] |
| Lidar | 2D, 172 mm up and behind the arm; used to 6 m | [1][7] |
| Computer | Jetson Orin Nano Super, 1 TB of memory | [1] |
| Battery | 8 Ah; 5 hours idle, 3 hours moving, says a founder; "about 5 hours with all systems running", says the README | [6][8] |
| ROS 2 | Humble, over Zenoh | [9] |
| Mass | not found | |

## How it works

**The arm stands low and in front.** With its first joint 40 mm up, it works on the floor without bending far. The price is height: with the arm straight up the hand ends near 0.50 m (computed from [7]), so a table is out of reach.

**Two ways to a policy.** On the robot, a skill trained in the maker's cloud runs next to navigation, and an agent can call it. Or [LeRobot](../robot-learning/frameworks/lerobot.md) runs on a computer beside it: `--robot.type=mars` talks over WiFi to a
bridge and never touches ROS [2]. Its action holds the six arm positions, `x.vel` and `theta.vel`, at 30 Hz [7]. **There is no `y.vel`,** because two wheels cannot drive sideways: a pattern to copy for any robot of this kind.

## What it is used for

Household tasks shown by a person and learned by policies such as ACT or SmolVLA; mapping and spatial memory; student projects [1][2][10].

## Cost and BOM

The documents still show $995 [9], two years after the first robot, Maurice. The parts list names $249 for the Jetson, $450 for the depth camera, $100 for the lidar and $24 for each wheel motor [4]; it leaves out what the two circuit boards and the printing cost.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Printed parts, boards | STEP, KiCad | [innate-inc/mars](https://github.com/innate-inc/mars) [4][6] | CERN-OHL-S-2.0, strongly reciprocal |
| Innate OS, URDF, LeRobot plugin | ROS 2, Python | [innate-inc/innate-os](https://github.com/innate-inc/innate-os) [7] | Apache-2.0 |

## Strengths and limits

- **Strengths:** navigation and learned grasping on one real, sold robot; honest speed modes; the software is still being mended after production stopped [7].
- **Limits:** no table; a small load. A student team found the arm too weak for a scoop of dog food and the robot swerving until they added a controller [10].
- **Orders:** in November 2026 a buyer waited for two orders without an answer (issue 7) [11].
- **A warning from its history:** in December 2026 a fix ended a fault in which stuck wheel readings could make the robot reverse for metres [7]. Limit distance and time of every motion, not only its speed.

## What to reuse

- A drive that is held slow while data is recorded [5].
- One file that names what the robot observes and does, read by recording, conversion and playback [7].
- The arm folds itself to rest after a start and whenever its torque returns [7].

## Related robots

- [LLMy](llmy.md): the same drive with bus servos, under MIT.
- [LeKiwi](lekiwi.md): the LeRobot robot on three omni wheels, without a lidar.
- [Hiwonder JetRover](hiwonder-jetrover.md): a finished robot of this size that can be bought.

## Sources

1. [Innate: MARS hardware](https://docs.innate.bot/robots/mars.md), accessed 2026-12-28
2. [Innate: train with LeRobot](https://docs.innate.bot/training/lerobot.md), accessed 2026-12-28
3. [Innate: MARS, production paused](https://www.innate.bot/mars), accessed 2026-12-28
4. [MARS: bill of materials](https://github.com/innate-inc/mars/blob/main/BOM.md), accessed 2026-12-28
5. [Innate: driving, speed modes and navigation modes](https://docs.innate.bot/robots/mars/control-and-connectivity.md), accessed 2026-12-28
6. [MARS repository: README and licences](https://github.com/innate-inc/mars), accessed 2026-12-28
7. [Innate OS: URDF, LeRobot plugin, commits](https://github.com/innate-inc/innate-os), accessed 2026-12-28
8. [A founder on Hacker News (2025-10-07)](https://hn.algolia.com/api/v1/items/45504127), accessed 2026-12-28
9. [Innate: documentation, front page](https://docs.innate.bot), accessed 2026-12-28
10. [A student team's project with MARS: challenges (autumn 2025)](https://gedostyle.github.io/Robotics_website/challenges.html), accessed 2026-12-28
11. [MARS issue 7: order status (November 2026)](https://github.com/innate-inc/mars/issues/7), accessed 2026-12-28
