---
type: stage
name: Robot Software with ROS 2
summary: How the programs of a robot talk to each other in ROS 2, what frames and a robot model are, and how to start a TurtleBot3 on your screen and write its first behaviour, without buying a robot.
tags: [ros2, visualization, robot-models, python]
keywords: [learn, course, ros, ros-2, jazzy, topic, node, service, launch, tf, urdf, rviz, turtlesim, ubuntu]
picks: [ros2-tutorials, ros2-essentials, eth-programming-ros]
build: Start a simulated TurtleBot3 in ROS 2 and write the program that stops it before a wall
build_with: [software/ros2/ros2, robots/turtlebot3, software/ros2/urdf]
evidence: researched
last_verified: 2026-12-25
---

# Robot Software with ROS 2

One program that does everything is impossible to repair. ROS 2 splits it into small ones that send each other messages. You need the terminal and
some Python from [Computer](computer.md).

## What to know

- **Node and topic:** a node is a program, a topic a channel with a name. The lidar's node sends on `/scan`, and whoever wants it listens.
- **Service and action:** a question with an answer, and a job that takes time, reports and can be cancelled.
- **Launch file:** starts all the programs of a robot with one command.
- **Frames:** where each part is, seen from the others. [tf2](../software/ros2/tf2.md) keeps count. [Which way x points, and what a
  quaternion is](../concepts/frames-units-and-rotations.md).
- **URDF:** the file that describes [links and joints](../software/ros2/urdf.md). Viewer, simulator and planner read the same one.
- **Record and replay:** a bag keeps every message of a run, so you look for a fault without the robot. [The usual ones](../guides/find-a-fault.md#ros-2): an empty topic, a missing frame, two computers that do not see each other.
- **One version for all:** ROS 2 has a release each year, and each belongs to an Ubuntu. This wiki takes
  [Jazzy on Ubuntu 24.04](../software/ros2/ros2.md). ROS 1 is over: leave guides with `roscore` or `catkin_make` alone.
  The free course Self-Driving Cars with Duckietown is one of them: its software still builds on ROS Noetic, which is ROS 1 [2]. Take the courses below.

<!-- index:start -->
## Learn it from

- **Start with [ROS 2 tutorials](https://docs.ros.org/en/jazzy/Tutorials.html)** by Open Robotics and the ROS community. Nodes, topics, services, parameters, launch files and frames, first with a turtle on the screen. Take it when you begin with ROS 2; do the two beginner parts in their order. *Tutorial; intermediate; free; a simulated robot; from 2026.* This address is for ROS 2 Jazzy. We read the same text in its repository, github.com/ros2/ros2_documentation.
- **Then, or instead: [Robotics and ROS 2 Essentials](https://github.com/henki-robotics/robotics_essentials_ros2)** by Henki Robotics and the University of Eastern Finland. From the first topic to a map, odometry and a planner of your own, in five exercises with slides. Take it when you want one short course that ends with a robot that finds its way. *Course; intermediate; free; a simulated robot; from 2025.* ROS 2 Humble in Docker, so nothing to install by hand. Written for Ubuntu 22.04.
- **Then, or instead: [Programming for Robotics, ROS](https://rsl.ethz.ch/education-students/lectures/ros.html)** by Robotic Systems Lab, ETH Zurich. ROS 2 in C++ in five days, with launch files, robot models, Gazebo, frames and a first controller. Take it when you write C++ and want the exercises of a university. *Course; intermediate; free; a simulated robot; from 2026.* The material of 2026 is one ZIP file on the page; the lectures themselves are not there.

[6 more for this stage](courses/README.md#robot-software-with-ros-2) in the list of courses.
<!-- index:end -->

## Build this

**Only looking?** Type the real commands in [ROS2Lab](courses/README.md#ros2lab), in the browser, and install later.

**All of it runs on your screen.** On Ubuntu install Jazzy; on Windows or macOS take [Pixi](../software/ros2/pixi.md), which puts ROS 2 into one folder.

1. Drive the turtle of the beginner tutorials in a square, with a program of yours.
2. Start the [TurtleBot3](../robots/turtlebot3.md) in Gazebo by [its maker's guide](https://docs.robotis.com/docs/systems/turtlebot3/simulation/gazebo_simulation/),
   with the tab Jazzy [1]. See its model, its frames and its scan in RViz.
3. Write a node that listens to `/scan` and sends speeds: straight on, and stop 30 cm before a wall. Then let it turn and go on.

**Then a real robot,** when you have one: the same node, first with the wheels in the air, and with a hand on the switch.

**With an AI agent:** the skills [ros2-core](../../skills/ros2-core/SKILL.md) and [ros2-robot-description](../../skills/ros2-robot-description/SKILL.md) hold
the commands and the known faults.

## Ready when

These marks are our own judgement, not a standard:

- One command starts the simulated robot, your node and the viewer.
- The robot runs for ten minutes among the walls and touches none.
- You stop your node while it drives, and you can say what the robot does then, and why.
- You add a camera to the model, and it stands at the right place in RViz.

## Sources

1. [ROBOTIS: TurtleBot3 in the Gazebo simulation](https://docs.robotis.com/docs/systems/turtlebot3/simulation/gazebo_simulation/), accessed 2026-12-25
2. [Duckietown: build file of dt-ros-commons](https://github.com/duckietown/dt-ros-commons/blob/ente/Dockerfile), accessed 2026-12-25
