---
type: playbook
name: Software
summary: How to bring up the ROS 2 side of a robot at the desk, with the motors off - description, sensors, frames, map, driving and the layers that stop it - until one command starts everything.
tags: [ros2, nav2, slam, lidar, micro-ros]
keywords: [playbook, checklist, software, workspace, urdf, tf, launch, navigation, cmd-vel, raspberry-pi, ubuntu]
done: One command starts everything at the desk, the scan on the screen is the room, and each order for the wheels comes from one place
evidence: researched
last_verified: 2026-12-25
---

# Software

**Stage 6 of 12.** A board that listens goes in. A robot comes out that sees the room and would drive, if the motors had power.

**In your hand at the end:** a workspace in Git that starts with one command, tested at the desk and in simulation.

**Who can do it:** you and an AI agent, if you know what a topic and a frame are. If not, first [Robot Software with ROS 2](../wiki/education/robot-software.md) in Education.

## Before you start

- The gate of [stage 5](firmware.md) is passed. Without a board you can do all of this in simulation: then [stage 7](simulation.md) runs beside it.
- The robot's computer on a 5 V supply of its own at the desk, and a PC to look at the pictures. **Motor power is off** in this whole stage.

## Checklist

1. [ ] **Install the same ROS 2 on the robot and the PC:** Jazzy on Ubuntu 24.04. On Windows or macOS take [Pixi](../wiki/software/ros2/pixi.md) for the PC. [ROS 2](../wiki/software/ros2/ros2.md), [Raspberry Pi](../wiki/components/computers/raspberry-pi.md#using-it).
2. [ ] **Let both see each other:** a message sent on one arrives on the other. [Choose a middleware](../wiki/guides/choose-a-ros2-middleware.md).
3. [ ] **Install the package that you chose,** or lay out your own. A fresh copy builds without an error. [Packages and launch files](../skills/arch-robot-architecture/references/packages-launch.md).

   *With an AI agent:* it works in its own branch, takes a known package before it writes one, and says of each result: built, simulated or seen on the robot. [Rules to give it](../wiki/build-with-ai/robot-software/steps.md#rules-to-give-the-agent).
4. [ ] **Describe the robot:** wheels, body, place of each sensor, from the CAD. The check finds no error, and the viewer shows your robot. [From CAD to a robot model](../wiki/guides/get-from-cad-to-a-robot-model.md).
5. [ ] **Connect the board,** and turn a wheel by hand: the robot on the screen rolls the same way. [The micro-ROS agent](../skills/fw-rtos-micro-ros/references/agent.md), or [ros2_control](../skills/ros2-control/SKILL.md).
6. [ ] **Start each sensor alone.** The scan is the room, a wall on the left is on the left. [Lidar](../skills/perception-lidar/SKILL.md), [camera](../skills/perception-camera/SKILL.md).
7. [ ] **Look at the tree of frames:** one tree, and each frame has one owner. [Who owns which frame](../skills/arch-robot-architecture/SKILL.md#workflow), step 5.
8. [ ] **Set the layers that stop it:** a time limit on each hop, one giver of wheel speeds, a zone in front in which it stops. [Limits and time limits](../skills/arch-safety/references/software-layers.md).
9. [ ] **Map and drive in simulation,** with your robot's own size in the settings. [Nav2](../skills/nav-nav2/SKILL.md). An arm: [MoveIt 2](../skills/manip-moveit2/SKILL.md) in its place.
10. [ ] **One launch file for all,** which waits until each part is ready. [Bring a robot up](../skills/ops-bringup/SKILL.md).

## Gate

- One command starts everything, three times in a row, without an error in the log.
- Each sensor comes at the rate that its maker names, and the tree of frames has no gap.
- `ros2 topic info -v /cmd_vel` names one publisher. With a joystick beside the navigation, a chooser between them is that one.
- A planted fault, such as the lidar's plug pulled, is reported within seconds, and the simulated robot stops.

## The example robot

- **Base:** linorobot2 with its settings for two wheels and the RPLIDAR; map by SLAM Toolbox, driving by Nav2. Its own figure for the robot's radius is 0.22 m, ours is 0.10 m plus a little air: change it.
- **Power for the lidar:** a Raspberry Pi 5 on a converter does not know that 5 A are there, and gives its USB plugs only 0.6 A. One line in its boot file changes that: `usb_max_current_enable=1`, [when you are sure of the converter](../wiki/components/computers/raspberry-pi.md#using-it).
- **The board** sits on USB and speaks micro-ROS. It takes `cmd_vel` and gives back its counted way and the turning of its motion sensor.
- **Speed limits,** set in Nav2 and once more in the firmware: 0.3 m/s forwards, 60° a second in a turn.

## What goes wrong most

- [A topic is there, but nothing arrives](../wiki/guides/find-a-fault.md#the-topic-is-there-but-nothing-arrives)
- [The laptop does not see the robot](../wiki/guides/find-a-fault.md#my-laptop-does-not-see-the-robots-topics)
- [The viewer says "No transform"](../wiki/guides/find-a-fault.md#rviz-says-no-transform-or-shows-the-robot-in-pieces)
- [The lidar turns, but shows no scan](../wiki/guides/find-a-fault.md#the-lidar-turns-but-rviz-shows-no-scan)

## If you go back

The line to the board is silent or garbled: [stage 5](firmware.md). The computer is full before the robot drives: the split of work in [stage 2](architecture.md).

Next: [Simulation](simulation.md), if it did not run beside this one.
