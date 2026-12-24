---
type: tool
name: RobotCAD
summary: A free workbench for FreeCAD that adds joints, masses, sensors and controllers to a CAD model and writes a ROS 2 package with URDF for Gazebo and RViz.
tags: [freecad, robot-models, ros2, gazebo, ros2-control]
keywords: [robotcad, freecad-robotcad, cross, urdf, xacro, cad-to-sim, workbench, moveit, px4, robot-description]
kind: tool
area: cad
support: documented
license: LGPL-2.1
links: {repo: "https://github.com/drfenixion/freecad.robotcad", docs: "https://github.com/drfenixion/freecad.robotcad#readme", site: }
version: {tested: , latest: 12.11.2, as_of: 2026-12-25}
platforms: [windows, linux]
agent_access: mcp
registry:
evidence: researched
last_verified: 2026-12-25
---

# RobotCAD

[FreeCAD](freecad.md) knows shapes, not robots. This add-on gives it links and joints, works out mass and inertia from the material, adds sensors and
controllers, and writes a ROS 2 package that starts in Gazebo and RViz [1].

## When to use it

- **Your CAD is in FreeCAD and the robot runs ROS 2,** and you would rather click than write XML.
- **Your CAD is a script:** then let the script write the numbers too, as in
  [the skill on robot descriptions](../../../skills/ros2-robot-description/SKILL.md).

## Setup

Add its repository to FreeCAD's Addon Manager and install it from there; its makers name FreeCAD 1.1.4 and 26.3 as AppImages [1]. Or run their script, which brings
FreeCAD, ROS 2 and Gazebo in Docker, tested by them on Ubuntu 20.04 to 24.04 and on Windows 10 with WSL2 [1]. 12.11.2 is from 2026-12-22 [2].

## Files for a robot

A ROS 2 package with URDF or xacro, meshes, launch files, and the settings of the controllers [1].

## How an agent works with it

Its README names an MCP server for putting robots together [1]. **Not tried here,** and no test by anybody else was found.

## Traps

- **It does not run beside CROSS,** the older workbench for the same job. Take that out first [1].
- **Some functions leave your computer:** the larger code generator is a service of its makers [1]. Read what it sends before you use it for a private robot.
- **New versions come often.** Write down the one that made your URDF.
- **Weigh the robot.** A computed mass is only as good as the materials you chose.

## Alternatives

[onshape-to-robot](onshape-to-robot.md) for Onshape, the [exporters for SolidWorks](solidworks.md#files-for-a-robot), and
[CROSS](https://github.com/galou/freecad.cross).

## Sources

1. [RobotCAD repository: README and LICENSE](https://github.com/drfenixion/freecad.robotcad), accessed 2026-12-25
2. [RobotCAD: releases](https://github.com/drfenixion/freecad.robotcad/releases), accessed 2026-12-25
