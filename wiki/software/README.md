# Software

The programs and platforms you design, simulate, program and build in, from [FreeCAD](design/freecad.md) and [KiCad](design/kicad.md) to a
[slicer](design/slicers.md), and the libraries, frameworks and ROS 2 packages to build a
robot's software on: navigation, SLAM, motion planning, perception, control and firmware (including on-chip speech with [ESP-SR](firmware/esp-sr.md) and [Edge Impulse keyword spotting](firmware/edge-impulse-kws.md)). To choose between them, start with the
[guides](../guides/README.md). `first-class` tools also have skills and a tested set-up here; `documented` ones have their page only.

<!-- index:start -->
| Name | Kind | Area | Support | Licence | Tested | Agent access | Verified |
|---|---|---|---|---|---|---|---|
| [Autodesk Fusion (Fusion 360)](design/fusion.md) | tool | cad | documented | proprietary | — | mcp | 2026-12-25 |
| [build123d](design/build123d.md) | library | cad | documented | Apache-2.0 | — | script | 2026-12-25 |
| [CadQuery](design/cadquery.md) | library | cad | documented | Apache-2.0 | — | script | 2026-12-25 |
| [FreeCAD](design/freecad.md) | tool | cad | first-class | LGPL-2.1-or-later | 26.3.0 | script | 2026-12-25 |
| [Onshape](design/onshape.md) | tool | cad | documented | proprietary | — | mcp | 2026-12-25 |
| [onshape-to-robot](design/onshape-to-robot.md) | tool | cad | documented | MIT | — | cli | 2026-12-25 |
| [OpenSCAD](design/openscad.md) | tool | cad | documented | GPL-2.0 | — | cli | 2026-12-25 |
| [RobotCAD](design/robotcad.md) | tool | cad | documented | LGPL-2.1 | — | mcp | 2026-12-25 |
| [Slicers: OrcaSlicer, PrusaSlicer, Bambu Studio](design/slicers.md) | tool | cad | documented | AGPL-3.0 | — | cli | 2026-12-25 |
| [SolidWorks](design/solidworks.md) | tool | cad | documented | proprietary | — | api | 2026-12-25 |
| [CasADi](manipulation/casadi.md) | library | control | — | LGPL-3.0-or-later | 3.8.2 | script | 2026-12-25 |
| [ros2_control](manipulation/ros2-control.md) | framework | control | — | Apache-2.0 | — | script | 2026-11-18 |
| [Arduino](firmware/arduino.md) | framework | firmware | — | LGPL-2.1-or-later | — | cli | 2026-11-27 |
| [ArduPilot](firmware/ardupilot.md) | framework | firmware | — | GPL-3.0-or-later | — | cli | 2026-11-27 |
| [can-utils and SocketCAN](firmware/can-utils.md) | tool | firmware | documented | (GPL-2.0-only OR BSD-3-Clause) AND GPL-2.0-only AND LGPL-2.0-only | — | cli | 2026-11-27 |
| [CANopenNode](firmware/canopennode.md) | library | firmware | — | Apache-2.0 | — | cli | 2026-11-27 |
| [Edge Impulse keyword spotting](firmware/edge-impulse-kws.md) | tool | firmware | documented | BSD-3-Clause-Clear for inferencing-sdk-cpp; proprietary Studio and EON Compiler (free Developer plan restricts commercial deployment) | — | cli | 2026-12-31 |
| [ESP-IDF](firmware/esp-idf.md) | framework | firmware | — | Apache-2.0 | — | cli | 2026-11-27 |
| [ESP-SR](firmware/esp-sr.md) | library | firmware | — | Espressif MIT, only on Espressif's chips | — | cli | 2026-12-31 |
| [FreeRTOS](firmware/freertos.md) | library | firmware | — | MIT | — | cli | 2026-11-27 |
| [LVGL](firmware/lvgl.md) | library | firmware | — | MIT | — | cli | 2026-12-24 |
| [micro-ROS](firmware/micro-ros.md) | framework | firmware | — | Apache-2.0 | — | cli | 2026-12-30 |
| [PlatformIO](firmware/platformio.md) | tool | firmware | documented | Apache-2.0 | — | cli | 2026-11-27 |
| [PX4](firmware/px4.md) | framework | firmware | — | BSD-3-Clause | — | cli | 2026-11-27 |
| [python-can](firmware/python-can.md) | library | firmware | — | LGPL-3.0-only | — | script | 2026-11-27 |
| [RoboEyes](firmware/roboeyes.md) | library | firmware | — | GPL-3.0 | — | cli | 2026-12-25 |
| [ros2_canopen](firmware/ros2-canopen.md) | library | firmware | — | Apache-2.0 AND LGPL-3.0-only | — | cli | 2026-11-27 |
| [xiaozhi-esp32](firmware/xiaozhi-esp32.md) | framework | firmware | — | MIT | — | cli | 2026-12-24 |
| [Zephyr](firmware/zephyr.md) | framework | firmware | — | Apache-2.0 | — | cli | 2026-11-27 |
| [cuRobo](manipulation/curobo.md) | library | manip | — | Apache-2.0 | — | script | 2026-11-25 |
| [Drake](manipulation/drake.md) | library | manip | — | BSD-3-Clause | — | script | 2026-11-25 |
| [MoveIt 2](manipulation/moveit2.md) | framework | manip | — | BSD-3-Clause | — | cli | 2026-11-25 |
| [OMPL](manipulation/ompl.md) | library | manip | — | BSD-3-Clause | — | script | 2026-11-25 |
| [Pinocchio](manipulation/pinocchio.md) | library | manip | — | BSD-2-Clause | — | script | 2026-11-25 |
| [Robotics Toolbox for Python](manipulation/robotics-toolbox-python.md) | library | manip | — | MIT | — | script | 2026-11-25 |
| [Autoware](navigation/autoware.md) | framework | nav | — | Apache-2.0 | — | cli | 2026-11-24 |
| [BehaviorTree.CPP](navigation/behaviortree-cpp.md) | library | nav | — | MIT | — | cli | 2026-11-24 |
| [grid_map](navigation/grid-map.md) | library | nav | — | BSD-3-Clause | — | cli | 2026-11-24 |
| [linorobot2](navigation/linorobot2.md) | framework | nav | — | Apache-2.0 | — | cli | 2026-12-25 |
| [Nav2](navigation/nav2.md) | framework | nav | — | Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-or-later AND MIT | — | cli | 2026-11-24 |
| [Open-RMF](navigation/open-rmf.md) | framework | nav | — | Apache-2.0 | — | script | 2026-11-25 |
| [PythonRobotics](navigation/pythonrobotics.md) | library | nav | — | MIT | — | script | 2026-11-24 |
| [EasyEDA](design/easyeda.md) | tool | pcb | documented | proprietary | — | cli | 2026-12-25 |
| [KiCad](design/kicad.md) | tool | pcb | first-class | GPL-3.0-or-later | 10.0.8 | cli | 2026-12-25 |
| [AprilTag](perception/apriltag.md) | library | perception | — | BSD-2-Clause | — | cli | 2026-11-23 |
| [Cartographer](perception/cartographer.md) | library | perception | — | Apache-2.0 | — | cli | 2026-11-23 |
| [CloudCompare](perception/cloudcompare.md) | tool | perception | documented | GPL-2.0-or-later | — | cli | 2026-11-23 |
| [GTSAM](perception/gtsam.md) | library | perception | — | BSD-3-Clause | — | script | 2026-11-23 |
| [image_pipeline](perception/image-pipeline.md) | library | perception | — | BSD-3-Clause AND Apache-2.0 | — | cli | 2026-11-23 |
| [Kalibr](perception/kalibr.md) | tool | perception | — | BSD-4-Clause AND LGPL-3.0-or-later | — | cli | 2026-11-23 |
| [KISS-ICP](perception/kiss-icp.md) | library | perception | — | MIT | — | cli | 2026-11-23 |
| [LIO-SAM](perception/lio-sam.md) | library | perception | — | BSD-3-Clause | — | cli | 2026-11-23 |
| [nvblox](perception/nvblox.md) | library | perception | — | Apache-2.0 | — | cli | 2026-12-29 |
| [OctoMap](perception/octomap.md) | library | perception | — | BSD-3-Clause | — | cli | 2026-11-23 |
| [Open3D](perception/open3d.md) | library | perception | — | MIT | — | script | 2026-11-23 |
| [OpenCV](perception/opencv.md) | library | perception | — | Apache-2.0 | — | script | 2026-11-23 |
| [OpenVINS](perception/openvins.md) | library | perception | — | GPL-3.0-or-later | — | cli | 2026-11-23 |
| [ORB-SLAM3](perception/orb-slam3.md) | library | perception | — | GPL-3.0-or-later | — | cli | 2026-11-23 |
| [PCL (Point Cloud Library)](perception/pcl.md) | library | perception | — | BSD-3-Clause | — | cli | 2026-11-23 |
| [robot_localization](perception/robot-localization.md) | library | perception | — | BSD-3-Clause | — | cli | 2026-11-23 |
| [RTAB-Map](perception/rtab-map.md) | library | perception | — | BSD-3-Clause | — | cli | 2026-11-23 |
| [SLAM Toolbox](perception/slam-toolbox.md) | library | perception | — | LGPL-2.1-only AND LGPL-3.0-or-later | — | cli | 2026-11-23 |
| [VINS-Fusion](perception/vins-fusion.md) | library | perception | — | GPL-3.0-only | — | cli | 2026-11-23 |
| [colcon](ros2/colcon.md) | tool | ros2 | documented | Apache-2.0 | — | cli | 2026-11-18 |
| [Cyclone DDS](ros2/cyclone-dds.md) | library | ros2 | — | EPL-2.0 OR BSD-3-Clause | — | cli | 2026-11-18 |
| [Docker](ros2/docker.md) | tool | ros2 | documented | Apache-2.0 | — | cli | 2026-11-25 |
| [Fast DDS](ros2/fast-dds.md) | library | ros2 | — | Apache-2.0 | — | cli | 2026-11-18 |
| [Foxglove](ros2/foxglove.md) | tool | ros2 | documented | — | — | mcp | 2026-11-18 |
| [jetson-containers](ros2/jetson-containers.md) | tool | ros2 | documented | MIT | — | cli | 2026-11-25 |
| [MAVROS](ros2/mavros.md) | library | ros2 | — | BSD-3-Clause OR GPL-3.0-only OR LGPL-3.0-only | — | cli | 2026-11-18 |
| [Pixi (with RoboStack)](ros2/pixi.md) | tool | ros2 | documented | BSD-3-Clause | — | cli | 2026-11-18 |
| [PlotJuggler](ros2/plotjuggler.md) | tool | ros2 | documented | MPL-2.0 | — | gui-only | 2026-11-18 |
| [Rerun](ros2/rerun.md) | tool | ros2 | documented | MIT OR Apache-2.0 | — | api | 2026-11-18 |
| [rmw_zenoh](ros2/rmw-zenoh.md) | library | ros2 | — | Apache-2.0 | — | cli | 2026-11-18 |
| [ROS 2](ros2/ros2.md) | framework | ros2 | first-class | Apache-2.0 | — | cli | 2026-11-18 |
| [rosbridge_suite](ros2/rosbridge-suite.md) | library | ros2 | — | BSD-3-Clause | — | api | 2026-11-18 |
| [SROS2](ros2/sros2.md) | tool | ros2 | — | Apache-2.0 | — | cli | 2026-11-25 |
| [tf2](ros2/tf2.md) | library | ros2 | — | BSD-3-Clause | — | cli | 2026-11-18 |
| [URDF and xacro](ros2/urdf.md) | library | ros2 | — | BSD-3-Clause | — | script | 2026-11-18 |
| [CARLA](simulation/carla.md) | tool | sim | documented | MIT | — | script | 2026-11-19 |
| [CoppeliaSim](simulation/coppeliasim.md) | tool | sim | documented | GPL-3.0-or-later | — | script | 2026-11-19 |
| [Gazebo](simulation/gazebo.md) | tool | sim | first-class | Apache-2.0 | — | cli | 2026-11-19 |
| [Genesis](simulation/genesis.md) | library | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
| [Habitat](simulation/habitat.md) | library | sim | documented | MIT | — | script | 2026-11-19 |
| [Isaac Sim](simulation/isaac-sim.md) | tool | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
| [MuJoCo](simulation/mujoco.md) | library | sim | first-class | Apache-2.0 | — | script | 2026-11-19 |
| [Newton](simulation/newton.md) | library | sim | documented | Apache-2.0 | — | script | 2026-12-25 |
| [PyBullet](simulation/pybullet.md) | library | sim | documented | Zlib | — | script | 2026-11-19 |
| [Webots](simulation/webots.md) | tool | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
<!-- index:end -->

## How this list is kept

| Folder | Holds, by the page's `area` |
|---|---|
| `ros2/` | `ros2`: ROS 2, its middleware, and the tools to build, run and look at it |
| `simulation/` | `sim`: simulators |
| `perception/` | `perception`: cameras, point clouds, SLAM and odometry |
| `navigation/` | `nav`: planners, behaviour trees and stacks for robots that drive |
| `manipulation/` | `manip` and `control`: arm motion planning, dynamics and ros2_control |
| `firmware/` | `firmware`: frameworks, RTOSes, CAN tools and autopilots for the robot's boards |
| `design/` | `cad` and `pcb`: programs to design parts and circuit boards |

- Template: [templates/tool.md](../../templates/tool.md) with `kind: tool`, `kind: library` or `kind: framework`. Name a file after
  the tool or package: `gazebo.md`, `nav2.md`, `slam-toolbox.md`.
- First-class are FreeCAD (Python), KiCad (with Copperpour), MuJoCo, Gazebo and ROS 2, because an agent can drive them by script
  ([the decisions](../../docs/plan.md#decisions)).
- Record the version you tested and the date; tools move fast. Say which ROS 2 distros a package supports and which one was tested.
- When several packages solve one problem, compare them in a guide and link to it.
- A tool we install or take from has an entry in the [source registry](../../sources/registry.yaml), and its page names that entry in
  `registry`.
