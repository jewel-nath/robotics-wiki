---
type: robot
name: OHHO OmniBot
summary: ROS 2 Jazzy mobile manipulator from OHHO Robotics, one SO-101 arm on a bought mecanum chassis with a Raspberry Pi 5. A complete open software stack with careful safety gates, but navigation and learned policies have run only in simulation, partly on a sensor the real robot does not carry.
tags: [mecanum, holonomic, ros2, jazzy, nav2, slam-toolbox, moveit2, so-101, yahboom, raspberry-pi-5, gazebo, docker, vla, smolvla, openvla]
category: mobile-manipulator
tier: B
openness: software-only
maker: OHHO ROBOTICS LTD
year: 2026
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/ohho-robotics/ohho-omnibot", docs: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/architecture.md", cad: , paper: , site: "https://ohho-robotics.com"}
specs: {dof: 10, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: 0.12, runtime_h: }
stack: {actuators: "4 mecanum wheels on geared DC motors with encoders (model not named); Feetech STS3215 servos in the SO-101 arm", mcu: "Yahboom ROS expansion board (STM32) with an MPU9250 IMU", compute: "Raspberry Pi 5 on the robot; optional GPU PC for learned policies", sensors: ["Orbbec Astra Pro RGB-D camera, facing backward", "4 OV9732 USB cameras around the base", "OV9732 wrist camera", "MPU9250 IMU", "wheel encoders"], sim_models: ["URDF/xacro (omnibot_description)", "Gazebo Harmonic worlds and Docker image (same repo)"], ros2: official}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-01, stars: 9, active: true}
use_cases: [research, teleop, manipulation, navigation, data-collection]
evidence: researched
last_verified: 2026-12-18
sources:
  - {url: "https://github.com/ohho-robotics/ohho-omnibot", title: OmniBot repository README, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/architecture.md", title: "OmniBot architecture, with known limitations", accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/frame-launch.md", title: OmniBot launch architecture and evaluation status, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/safety.md", title: OmniBot command and policy safety, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_navigation/docs/SENSOR_INTEGRATION.md", title: OmniBot sensor integration guide, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_description/urdf/omnibot.urdf.xacro", title: OmniBot URDF, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_driver/scripts/yahboom_controller_node.py", title: OmniBot base driver, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/vla-gazebo-eval.md", title: OmniBot policy tests in Gazebo, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/vr-vs-leader-quality.md", title: OmniBot dataset quality note, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/issues", title: OmniBot issues, accessed: 2026-12-18}
  - {url: "https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_bringup/launch/master/omnibot_pi.launch.py", title: OmniBot Raspberry Pi launch file, accessed: 2026-12-18}
---

# OHHO OmniBot

The open reference robot of OHHO ROBOTICS LTD: one [SO-101](so-101.md) arm on a bought four-wheel mecanum
chassis, a Raspberry Pi 5 on board and an optional GPU PC, all under ROS 2 Jazzy [1]. Its value is the
software: command switches, safety gates, Nav2, MoveIt 2 and a policy runner, under Apache-2.0 [1].

**Read its claims by where they ran.** Navigation, mapping and learned policies have run in simulation
only; the README says of Nav2 that nothing was run on the real robot [1][2].

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 10 counted: 4 wheels, 5 arm joints, gripper | [6] |
| Drive | 4 mecanum wheels of 80 mm, 215 mm apart across and 165 mm along; holonomic | [1][6] |
| Speed | The base driver clips every command to 0.12 m/s and 0.5 rad/s. Nav2 and the teleoperation gate are set to 0.20 m/s and 1.0 rad/s | [1][4][7] |
| Chassis | Two aluminium plates, 265 x 250 mm; arm mounted 242 mm above the floor (from the model) | [6] |
| Motor board | Yahboom expansion board, USB serial at 115200 baud | [1][7] |
| Depth camera | Orbbec Astra Pro, facing backward, 60° wide, 0.6 to 8 m | [6] |
| Other sensors | Four base cameras and a wrist camera (USB), IMU, wheel encoders. No lidar on the real robot | [3][5] |
| Mass | Never weighed; the model's 4.87 kg is a sum of the maker's estimates | [6] |
| Motors, gear ratio, battery, runtime, payload | Not documented | [1][6] |

## How it works

The arm's shoulder axis stands about 11 mm past the front wheel axle (computed from [6]), so every forward
reach loads the tipping edge. The chassis is not named; the driver's car type "Mecanum X3", the wheel size
and the camera suggest Yahboom's ROSMASTER X3 kit (an inference).

The Pi runs the base and arm drivers, five USB cameras, the depth camera, state estimation, mapping, Nav2
and the command switches; a GPU PC runs the learned policies [3]. The depth camera driver alone takes
about 70% of the CPU (maker's note) [11]. The base board, two arm boards and six cameras make nine USB
devices for the Pi's four ports, and no hub is listed (counted from [1][3]).

Teleoperation commands pass a gate that caps speed and starts locked. Behind it, one switch for the base
and one for the arm let one source through, set by a control mode [4]. The emergency stop is a software
topic that stops the base and drops the arm's torque [4]; no fuse or hardware stop is documented [1].

**What has run where**

| Function | In simulation | On the real robot |
|---|---|---|
| [Nav2](../software/nav2.md) on a [slam_toolbox](../software/slam-toolbox.md) map | 15 of 15 runs reached their waypoint, in 8 to 22 s [1] | Not run [1][2] |
| SmolVLA and OpenVLA, public weights without fine-tuning | 0 of 10 cube picks each [8] | Not run; a planned 20-trial test has not happened [3] |
| Teleoperation, cameras, arm | Gazebo profile [1] | Drivers, launch files, photos and short clips, but no log, map or measured run [1] |

Two things make the simulated result hard to transfer. The simulated robot carries a 360° lidar, while the
real `/scan` topic would come from the backward-facing depth camera [5][6]. And the simulation slides the
base over the floor without wheel physics; tried once with it, Nav2 did not start [1][2].

## What it is used for

- Trying the stack without a robot: a CPU-only Docker image shows Gazebo in a browser [1].
- Studying how to put teleoperation, navigation and learned policies behind one set of safety checks [4].
- Recording LeRobot v2 datasets, in principle: fifty real episodes are still to be recorded [9].

## Cost and BOM

No cost can be given. Every price in the parts list is "TBD", and battery, wiring and mounts are "not
documented yet", although the README invites you to build the robot at home [1]. A priced BOM is an open
issue (#19) [10].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS 2 packages, drivers, simulation | Python, C++, URDF, Docker | [ohho-omnibot](https://github.com/ohho-robotics/ohho-omnibot) [1] | Apache-2.0 |
| Yahboom serial protocol | Python driver, worked out by the maker | `yahboom-python-driver/` [1] | Apache-2.0 |
| Hardware | None: bought chassis, SO-101 arm, no CAD of its own | — | — |
| Quest app, later OhhO OS versions | — | Not in the repository [1] | Proprietary |

## Strengths and limits

- **Strengths:** a broad, tested ROS 2 Jazzy code base that labels what needs a robot and what does not
  [1]; safety rules written down and unit-tested [4].
- **Limits:** unproven on hardware (above); it cannot be built from its documents [1]; one maintainer and
  no outside reports [10]. The MuJoCo and Isaac Sim launch files are stubs [2].
- **Files that disagree:** the README calls 0.20 m/s the driver's limit, but the driver stops at 0.12 m/s
  [1][7]. Its joystick speeds were halved "for structural safety", with no explanation [7].
- **Two traps:** the Pi's full launch starts the base in `nav2` mode, not in teleoperation [11]. If no
  joystick was ever connected, the driver repeats its last command for ever; only the gate and the switch
  time out [4].

## What to reuse

- One switch per actuator with a control mode, which sends a zero on every change of source [4].
- A gate that starts locked, needs a reset, and stops the base 300 ms after the last heartbeat [4].
- Refusing late inferences and black camera frames. In Gazebo this guard dropped all 768 OpenVLA actions,
  because each took longer than its 100 ms limit [8].
- Feeding only wheel speeds, not wheel position, to the state filter when the wheels slip [5].
- Its list of Nav2 traps on Jazzy: renamed plugin classes, and a `min_y_velocity_threshold` above
  `max_vel_y` that silently cancels every sideways command [1].

## Related robots

- [LeKiwi](lekiwi.md): the same arm on omni wheels, driven through LeRobot instead of ROS 2.
- [MOSS](moss.md): an SO-101 rover that navigates with a real lidar, without ROS.
- [Haller](haller.md): two SO-101 arms with ROS 2 and a lidar planned for a base that is not built.
- [Yahboom MicroROS cars](yahboom-microros-cars.md): other bases from the maker of its motor board.

## Sources

1. [OmniBot repository README](https://github.com/ohho-robotics/ohho-omnibot), accessed 2026-12-18
2. [OmniBot architecture, with known limitations](https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/architecture.md), accessed 2026-12-18
3. [OmniBot launch architecture and evaluation status](https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/frame-launch.md), accessed 2026-12-18
4. [OmniBot command and policy safety](https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/safety.md), accessed 2026-12-18
5. [OmniBot sensor integration guide](https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_navigation/docs/SENSOR_INTEGRATION.md), accessed 2026-12-18
6. [OmniBot URDF](https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_description/urdf/omnibot.urdf.xacro), accessed 2026-12-18
7. [OmniBot base driver](https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_driver/scripts/yahboom_controller_node.py), accessed 2026-12-18
8. [OmniBot policy tests in Gazebo](https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/vla-gazebo-eval.md), accessed 2026-12-18
9. [OmniBot dataset quality note](https://github.com/ohho-robotics/ohho-omnibot/blob/main/docs/vr-vs-leader-quality.md), accessed 2026-12-18
10. [OmniBot issues](https://github.com/ohho-robotics/ohho-omnibot/issues), accessed 2026-12-18
11. [OmniBot Raspberry Pi launch file](https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_bringup/launch/master/omnibot_pi.launch.py), accessed 2026-12-18
