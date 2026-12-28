---
type: stage
name: Driving
summary: How a robot measures its way, makes a map with a lidar, finds itself in it and drives to a goal round obstacles, first with a TurtleBot3 in simulation and then with a base for about $150.
tags: [nav2, slam, lidar, ros2, sensor-fusion]
keywords: [learn, course, navigation, mobile-robot, odometry, map, localization, amcl, path-planning, costmap, obstacle-avoidance, vacuum]
picks: [articulated-robotics, nav2-docs, stachniss-slam]
build: Map your rooms with a robot and send it from one to the other, first in simulation and then with a small real base
build_with: [robots/turtlebot3, robots/makerspet, software/navigation/nav2, software/perception/slam-toolbox]
evidence: researched
last_verified: 2026-12-25
---

# Driving

Here a robot goes where you point. You need [Robot Software](robot-software.md) first, and for a real robot [Motion](motion.md).

## What to know

- **Odometry:** counting the turns of the wheels tells where the robot is. Each slip adds an error, and it never goes away by itself. [The formulas](../concepts/wheels-and-odometry.md) for
  each kind of base, and [how a filter joins other sensors](../concepts/kalman-filter.md).
- **Lidar:** measures the distance all round, many times a second. It sees neither glass nor a table top above it.
- **Map:** a picture with free, blocked and unknown squares. [SLAM](../guides/choose-a-slam-system.md) makes it while the robot does not know yet where it is.
- **Finding itself:** later the robot compares the scan with the map. Tell it once where it starts.
- **Two planners:** one finds the way through the whole map, the other steers round the chair that was not there yesterday. How hard may it brake? [Tipping](../concepts/tipping-and-braking.md).
- **Costmap:** walls with a soft border round them, so that the robot does not scrape along.
- **Nav2** joins all this in ROS 2, and [behaviour trees](../software/navigation/behaviortree-cpp.md) say what to do when the way is blocked.

<!-- index:start -->
## Learn it from

- **Start with [Build a Mobile Robot with ROS](https://articulatedrobotics.xyz/tutorials/)** by Josh Newans, Articulated Robotics. One small robot from the drawing to lidar, map and Nav2, in simulation first and then for real. Take it when you want to build a robot that drives by itself, and see each part and each decision. *Tutorial; intermediate; free; a real robot.* No robot is needed for most of it. Its commands name ROS 2 Foxy; put your version in their place and expect small changes.
- **Then, or instead: [Nav2 documentation](https://docs.nav2.org/jazzy/getting_started/index.html)** by The Nav2 project. Send a simulated TurtleBot to a goal, then maps, forbidden areas, docking and plugins of your own. Take it when you know what a topic is, and your robot shall find its way. *Tutorial; intermediate; free; a simulated robot; from 2026.*
- **Then, or instead: [Mobile Sensing and Robotics 2](https://www.ipb.uni-bonn.de/msr2-2021/)** by Cyrill Stachniss, University of Bonn. How a robot makes a map and finds itself in it, with short films of five minutes before the long lectures. Take it when the map comes out wrong and you want to know why. *Videos; advanced; free; no robot; from 2021.*

[8 more for this stage](courses/README.md#driving) in the list of courses.
<!-- index:end -->

## Build this

**First on the screen.** The [TurtleBot3](../robots/turtlebot3.md) that you started in the stage before has a house to drive in. Steer it through all rooms while
[slam_toolbox](../software/perception/slam-toolbox.md) or the maker's SLAM draws the map [1]. Save the map, start [Nav2](../software/navigation/nav2.md), and
click on a goal in another room. Then put a box in its way.

**Then on the floor.** A [Makerspet Mini](../robots/makerspet.md) is a kit of up to $150 with a lidar; the PC does the thinking
([what to order](../guides/parts-for-a-small-driving-robot.md)). Or build on wheels that you
have: [which base and motors](../guides/choose-a-base-and-its-motors.md).

**A robot that drives can fall and can hurt.** Close the stairs, keep small children and pets away, drive slowly, and have
[a way to stop it](../guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop) that does not need the program.

**With an AI agent:** the skills [perception-slam](../../skills/perception-slam/SKILL.md) and [nav-nav2](../../skills/nav-nav2/SKILL.md) hold settings and known faults.

## Then put an arm on it

Driving there and picking a thing up is more than both together: the robot stops a little wrong each time, and the arm moves its balance. Courses that make this their subject, opened on 2026-12-28:

| Course | What one does | Robot | Mind |
|---|---|---|---|
| [TurtleBot3 Home Service Challenge](https://emanual.robotis.com/docs/en/platform/turtlebot3/home_service_challenge/) by ROBOTIS | drive to a room, park at a printed marker, take a thing, bring it to another place; first in Gazebo, then for real | [TurtleBot3](../robots/turtlebot3.md) with OpenMANIPULATOR-X | an example to run rather than a course; written for ROS 2 Humble |
| [16-762 Mobile Manipulation](https://zackory.com/mm2026/) by Zackory Erickson, Carnegie Mellon | fifteen weeks: kinematics, planning, perception, visual servoing, navigation, whole-body control, simulation, robot learning, force; five labs on real robots, a project of one's own | the university's | the page shows the plan; we found no links to the labs or slides |
| [Mobile Manipulation exercise](https://jderobot.github.io/RoboticsAcademy/exercises/IndustrialRobots/mobile_manipulation) by JdeRobot | program a robot that fetches things and carries them through a warehouse | simulated: [XLeRobot](../robots/xlerobot.md), a Neobotix MMO-500, an Elephant myAGV; free | the true place is given, so arriving wrongly is left out |
| [Modern Robotics, course 6](https://www.coursera.org/learn/modernrobotics-course6) by Kevin Lynch, Northwestern | the mathematics of moving wheels and arm at once, in four milestones, about 20 hours | KUKA youBot, simulated | wheels that go sideways |
| [Mastering ROS 2 Mobile Manipulators](https://theconstruct.ai/?p=35378) by The Construct | Nav2, MoveIt 2, grasping, behavior trees, then a real robot from afar | RB-KAIROS+ | live training, paid, was full |
| [Mobile Robot Full-Stack Development](https://wiki.seeedstudio.com/jetson_mobile_robot_course_overview/) by Seeed Studio | sensors, SLAM, Nav2, vision and language, in eleven modules | base with a Jetson AGX Orin | the modules on the arm and on whole projects were still "planned" |

**None of them measures where the robot stands when it has arrived, and what the grasp forgives.** That is the first thing to find out on your own robot: [join navigation and a learned arm](../guides/join-navigation-and-a-learned-arm.md).

## Ready when

These marks are our own judgement, not a standard:

- The map has straight walls, and a room that you entered twice stands there once.
- The robot reaches a goal in another room nine times out of ten, within 20 cm.
- You put a box in its way, and it goes round or stops, and never pushes it.
- You lift it and set it down in another place, and you know how to tell it where it is.

## Sources

1. [ROBOTIS: SLAM with the simulated TurtleBot3](https://docs.robotis.com/docs/systems/turtlebot3/simulation/slam_simulation/), accessed 2026-12-25
