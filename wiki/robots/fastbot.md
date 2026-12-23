---
type: robot
name: FastBot
summary: The Construct's small two-wheeled ROS 2 teaching robot with a Raspberry Pi, an Arduino Nano and a Leishen N10 lidar, sold as a €489 kit; one builder's open workspaces give it Nav2, Cartographer, Gazebo, Docker and a web app.
tags: [raspberry-pi, arduino-nano, ros-arduino-bridge, differential-drive, lidar, leishen-n10, ros2-humble, nav2, cartographer, gazebo-classic, docker, kit, education]
category: mobile-base
tier: B
openness: partial
maker: The Construct (kit); Dmitri Manajev (open workspaces)
year:
license: {hardware: , software: MIT AND GPL-3.0-or-later AND BSD-2-Clause, docs: MIT}
links: {repo: "https://github.com/legalaspro/fastbot_ros2", docs: "https://github.com/legalaspro/fastbot_ros2/tree/main/docs", cad: "https://cad.onshape.com/documents/b0b371ba1d3a5a7dc9377afc/w/c05bdd60c2cf92ba7ce8d44b/e/d3e2768fac589891cdd620be", paper: , site: "https://www.theconstruct.ai/fastbot/"}
specs: {dof: 2, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "2 DC gear motors with encoders (6 V TT motors in the open build, 12 V in the kit) on an L298N driver", mcu: "Arduino Nano running ros_arduino_bridge", compute: "Raspberry Pi 4 or 5", sensors: ["Leishen N10 2D lidar", "Raspberry Pi camera", "wheel encoders"], sim_models: ["URDF with Gazebo Classic plugins (fastbot_ros2)", "URDF with Gazebo Classic plugins (fastbot)"], ros2: community}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2025-12-23, stars: 2, active: false}
use_cases: [education, navigation, hobby]
evidence: researched
last_verified: 2026-12-14
sources:
  - {url: "https://github.com/legalaspro/fastbot_ros2", title: "fastbot_ros2: robot workspace and build guide", accessed: 2026-12-14}
  - {url: "https://github.com/legalaspro/fastbot", title: "fastbot: Docker, SLAM, Nav2 and web app workspace", accessed: 2026-12-14}
  - {url: "https://github.com/joshnewans/ros_arduino_bridge", title: "ros_arduino_bridge motor firmware (joshnewans fork)", accessed: 2026-12-14}
  - {url: "https://www.theconstruct.ai/wp-content/uploads/2025/05/FastBot-User-Manual.pdf", title: "The Construct: FastBot user manual (PDF)", accessed: 2026-12-14}
  - {url: "https://www.theconstruct.ai/fastbot/", title: "The Construct: FastBot product page", accessed: 2026-12-14}
---

# FastBot

FastBot is The Construct's small ROS 2 robot kit, sold beside the company's online courses [5]. The
open files come from one builder, who made their own and published its workspace, a build guide and a
Docker environment [1][2]. It is the classic layout at its smallest: a Raspberry Pi on the robot runs
the lidar and ROS 2, and an Arduino only turns the wheels. Read it as a compact Nav2 example, and as a
lesson in what happens when one number lives in five files.

## Specs

Figures are the open build's; the kit's are marked.

| Item | Value | Source |
|---|---|---|
| Drive | Two driven wheels and a ball caster; DOF counts the two wheels | [1][4] |
| Wheels | 65 mm across, 25 mm wide (code and model) | [1][2] |
| Motors | 6 V TT motors with encoders; the kit has 12 V angled motors. Gear ratio not published | [1][4] |
| Motor control | Arduino Nano and an L298N driver | [1][3] |
| Computer | Raspberry Pi 4 or 5, Ubuntu Server 22.04; the kit has a Pi 4 with 2 GB | [1][5] |
| Lidar | Leishen N10 over USB serial at 230400 baud; 10 Hz (the guide's claim) | [1] |
| Other sensors | Raspberry Pi camera, run at 320 x 240; no IMU, bumper or distance sensor | [1][2] |
| Battery | 11.1 V (3S) LiPo, 2200 mAh; the kit's page claims about 2 h | [1][4][5] |
| Nav2 settings | Footprint 0.22 x 0.18 m, at most 0.5 m/s and 1.0 rad/s | [2] |
| Size, mass, top speed | Not published | |

## How it works

**Hardware.** Lidar and Nano plug into the Pi over USB [1]. The Nano runs `ros_arduino_bridge`: short
text commands at 57600 baud, a wheel-speed PID at 30 Hz, and a stop 2 s after the last command [3]. A
Python node on the Pi turns `cmd_vel` into encoder counts and reads the encoders at 10 Hz [1].

**ROS 2 Humble in Docker.** One container on the Pi runs the drivers. A second starts
[Cartographer](../software/cartographer.md) only when `/fastbot/scan` exists [2]. AMCL and
[Nav2](../software/nav2.md) (DWB at 10 Hz, NavFn) can run on another computer, joined by ordinary DDS
over WiFi or a VPN, so the scan needs no micro-ROS [2]. At start a script asks AMCL to search the whole
map, then turns the robot for 10 s at 0.4 rad/s to help it find its place [2]. A Vue 2 web page shows
the map, path and camera and sends goals [2].

**One robot, several numbers.** The files do not agree on the robot they describe:

| Number | What the files say |
|---|---|
| Distance between the wheels | 0.17 m in the motor node of the real robot; 0.12 m in the Gazebo plugins; 0.17186 m in a plugin file nothing loads; 0.0862 m and 0.0958 m between the wheel joints of the two URDFs (computed from [1][2]) |
| Encoder counts per wheel turn | 1920 in the guide, 2500 in the motor launch file, 2550 in the bringup file the real robot uses [1] |
| Lidar range | 12 m in the driver, 15 and 20 m in the two simulations; Cartographer cuts it at 7 m, AMCL at 10 m [1][2] |
| Lidar link | Ethernet in the guide, a serial port in the driver's settings [1] |

In the CAD meshes the tyre centres are 0.121 m apart (computed from [1]), which fits the simulation and
not the real robot's setting. At 0.17 m a turn command drives the wheels 1.4 times as fast as in
Gazebo (0.17 / 0.12, computed), so tuning does not carry over. Measure your own robot and set
`wheel_separation` and `encoder_cpr` before you tune anything.

## What it is used for

- The Construct's courses, from a first ROS 2 robot to Nav2 and perception [5].
- A pattern for a containerised robot: images for the robot, SLAM, a remote PC and simulation, and four
  VS Code dev containers with a desktop in the browser [2].

## Cost and BOM

The kit with a Raspberry Pi 4 costs €489; shipping from Shenzhen is $25 to $45, free over $300 (maker's
page, 2026-12-14, read through a summarising tool, so check it) [5]. Neither repository has a priced
parts list [1][2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Motor node, launch files, URDF, build guide | ROS 2, Python, Markdown | [fastbot_ros2](https://github.com/legalaspro/fastbot_ros2) [1] | MIT |
| SLAM and Nav2 settings, Docker files, web app | YAML, Lua, JavaScript | [fastbot](https://github.com/legalaspro/fastbot) [2] | MIT; two package manifests still say "TODO" |
| Lidar driver, bundled in both | ROS 2, C++ | `Lslidar_ROS2_driver/` [1][2] | GPL-3.0-or-later in the source headers; no licence file |
| `tf2_web_republisher_py`, bundled | ROS 2, Python | [2] | BSD-2-Clause |
| Motor firmware | Arduino | [ros_arduino_bridge](https://github.com/joshnewans/ros_arduino_bridge) [3] | A two-clause BSD notice in the sketch; no licence file |
| CAD | Onshape, STL, printable cover (3MF) | Files and links in [1] | The package is marked MIT; nothing is said about the Onshape originals |
| Gazebo room models | DAE, SDF | [2] | None stated; most name The Construct's staff as authors |
| The kit, its manual and course | PDF, web | [4][5] | Page says "fully open-source"; not confirmed |

## Strengths and limits

- **Strengths:** a whole small robot in the open, from motor node to web page [1][2]; a five-step
  build guide with wiring tables and a test at each step [1].
- **`fastbot_ros2` publishes no odometry:** the call is commented out in its motor node. The copy in
  `fastbot` publishes it with the `odom` transform; take that one for SLAM and Nav2 [1][2].
- **Power.** A full 3S pack is 12.6 V (3 x 4.2 V, computed from [4]), above the 12 V maximum the guide
  gives for its power module. The same pack feeds the 6 V motors through the L298N [1]. No fuse, battery
  monitor or stop switch was found [1][2][4].
- **README traps.** One clone command names a repository that does not exist, the SLAM README misspells
  a launch file, and the udev note makes `/dev/arduino` where the launch file wants `/dev/arduino_nano` [2].
- **Ageing:** Gazebo Classic has [reached end of life](../tools/gazebo.md), and the last commits are from
  2025-12-23 and 2026-01-20 [1][2].

## What to reuse

- A container health check on the scan topic, so SLAM never starts without data [2].
- Global localisation and a slow turn at start, so nobody has to click a first pose [2].
- Testing motors and encoders with typed serial commands before ROS comes in [1].

## Related robots

- [TurtleBot3](turtlebot3.md): a bought robot with the same split of Pi and motor board.
- [Makerspet](makerspet.md), [ROSMO](rosmo.md) and [Yahboom's micro-ROS cars](yahboom-microros-cars.md):
  the same job without a computer on the robot.
- [linorobot2](../software/linorobot2.md): a maintained ROS 2 stack for a base of your own.

## Sources

1. [fastbot_ros2: robot workspace and build guide](https://github.com/legalaspro/fastbot_ros2), accessed 2026-12-14
2. [fastbot: Docker, SLAM, Nav2 and web app workspace](https://github.com/legalaspro/fastbot), accessed 2026-12-14
3. [ros_arduino_bridge motor firmware (joshnewans fork)](https://github.com/joshnewans/ros_arduino_bridge), accessed 2026-12-14
4. [The Construct: FastBot user manual (PDF)](https://www.theconstruct.ai/wp-content/uploads/2025/05/FastBot-User-Manual.pdf), accessed 2026-12-14
5. [The Construct: FastBot product page](https://www.theconstruct.ai/fastbot/), accessed 2026-12-14
