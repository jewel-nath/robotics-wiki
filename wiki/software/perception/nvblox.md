---
type: tool
name: nvblox
summary: NVIDIA's library that turns depth pictures or a 3D lidar into a 3D map around the robot on the graphics chip, with the distance to the nearest obstacle for Nav2 and for arms; needs a Jetson Orin, Thor or NVIDIA card. It is a map for the next few metres, not for the building - it forgets on purpose and cannot mend itself after a loop closure.
tags: [nav2, depth-vision, jetson, ros2, nvidia-gpu, motion-planning]
keywords: [nvblox, isaac-ros-nvblox, isaac-ros, tsdf, esdf, costmap, nvblox-nav2, nvblox-torch, voxel, 3d-mapping, reconstruction, mesh, people-segmentation, dynamic-obstacles, curobo, realsense, zed, nvidia, orin, thor]
kind: library
area: perception
support:
license: Apache-2.0
links: {repo: "https://github.com/nvidia-isaac/nvblox", docs: "https://nvidia-isaac-ros.github.io/concepts/scene_reconstruction/nvblox/index.html", site: "https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_nvblox/index.html"}
version: {tested: , latest: 0.0.10, as_of: 2026-12-29}
platforms: [linux]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-29
---

# nvblox

nvblox cuts the space round the robot into small cubes, 5 cm by default, and writes into each how far the nearest surface is. From that it makes a flat map of distances for [Nav2](../navigation/nav2.md) and a coloured mesh to look at [1].
A robot with a depth camera so avoids table tops and open drawers that a flat lidar does not see. The ROS packages are called Isaac ROS Nvblox.

## When to use it

| Your robot | Take |
|---|---|
| has a Jetson Orin or Thor, one to four depth cameras, and Nav2's own layers eat the processor | nvblox |
| drives slowly with one depth camera, on any computer | Nav2's voxel layer: it needs no graphics chip and no Isaac ROS. Try it first |
| has an arm and MoveIt | [OctoMap](octomap.md), which MoveIt reads by itself. With an NVIDIA chip and NVIDIA's planner Isaac ROS cuMotion: nvblox [10] |
| has an arm and [cuRobo](../manipulation/curobo.md) | no nvblox: since v0.8.0 cuRobo makes its own map from depth pictures [11]. Only the old v0.7 needs `nvblox_torch` |
| needs a map of the whole house | [RTAB-Map](rtab-map.md) or [SLAM Toolbox](slam-toolbox.md) for that map, and nvblox only for what stands near |

What to take is our own judgement; we have not run it.

**It does not know where it is.** Something else must give the pose: wheels and IMU, or camera SLAM such as cuVSLAM in NVIDIA's examples [1]. A pose that drifts smears walls.

## How fast, and on what

NVIDIA's times for one step, cubes of 5 cm, data set Replica [1]:

| Step | Thor | AGX Orin | Orin Nano |
|---|---|---|---|
| put a depth picture into the map | 0.4 ms | 0.8 ms | 2.1 ms |
| distances (ESDF) | 1.0 ms | 1.7 ms | 6.2 ms |
| mesh, only to look at | 1.4 ms | 2.3 ms | 13 ms |
| see moving things | 1.4 ms | 2.0 ms | not possible |

| Computer | Tested by NVIDIA with [2] |
|---|---|
| Orin with 64 GB | 4 RealSense at 30 Hz, also with moving things and people (3 with people cut out exactly); or 1 ZED, still things only |
| **Orin Nano 8 GB** | 1 RealSense at 30 Hz, still things only |
| PC with a camera on it | 1 RealSense or 1 ZED |

**Memory:** about 64 KB for each cubic metre in cubes of 5 cm, says one of its makers, for the layer that takes the most [3]. In cubes of 1 cm it is 125 times as much, 8 MB (computed).

## Setup

| Isaac ROS | ROS 2 | JetPack |
|---|---|---|
| 5.2 (December 2026) | Lyrical | 7.2.1, on Orin and Thor [1] |
| 4.6 | Jazzy | 7.2 |
| 3.2 | Humble | 6.1, 6.2 |

A PC needs an NVIDIA card from Ampere on with 8 GB, CUDA 13.2 and Ubuntu 24.04 [1]. It is not in the ROS list of packages: first add [NVIDIA's own](https://nvidia-isaac-ros.github.io/getting_started/index.html), then inside its environment:

```bash
sudo apt-get install -y ros-lyrical-isaac-ros-nvblox ros-lyrical-nav2-bringup
ros2 launch nvblox_examples_bringup realsense_example.launch.py      # also: zed_example, isaac_sim_example
```

## How an agent works with it

- **In Nav2's parameters** the layer is `nvblox::nav2::NvbloxCostmapLayer`, and it reads `/nvblox_node/static_map_slice` [4]. Without a picture, look first whether that topic has data.
- **What counts as an obstacle** is a slice of height: `static_mapper.esdf_slice_min_height` and `..._max_height`, by default 0 to 1 m, and -0.1 to 0.3 m in NVIDIA's file for RealSense, which says that you must set it yourself [5]. Set the lower one above the noise of your floor, the upper one to the height of the robot.
- **Look at it in RViz or Foxglove** (with a D455 on a Thor take RViz: for Isaac ROS 5.1 and 5.2 NVIDIA lists repeated errors with Foxglove [12]): the mesh should show straight walls that stand still while the robot turns. If not, mend the pose before you touch a parameter.

## Traps

- **A clear floor shown as blocked** comes up again and again in NVIDIA's forum. NVIDIA's answer: the lower height is too low, so the floor itself counts as an obstacle. Show the topic `/nvblox_node/esdf_slice_bounds` in RViz (the documents still call it `map_slice_bounds`) and lift the lower plane just above the floor [4]. For one user that was not enough, and the question stayed open [4]. Then our own suspect is the tilt of the camera: one degree wrong lifts the floor by 5 cm at 3 m (computed).
- **It forgets, and that is meant.** Cubes that are no longer seen fade, and everything outside a radius is wiped (5 m by default, 7 m in the examples) [5].
- **A loaded map vanishes.** One user loaded a saved map, got "success", and with a decay factor of 0.85 it was empty within a minute; 0.9999 kept it. Exactly 1.0 stops the program. The report was open on 2026-12-29 [6].
- **No loop closure.** When SLAM corrects the past path, the cubes stay where they were. NVIDIA's developer said in 2024: a finished map for the building, nvblox for what is near [3]. The default frame is still `odom` [5].
- **RealSense and topics:** the camera's driver writes `/camera0/camera/...`, NVIDIA's files expect `/camera0/...`; seen with 3.2 [7]. `ros2 topic info` shows it at once.
- **Isaac ROS 5.0 and a D455:** the RealSense example takes in no pictures and the map stays empty, a fault that NVIDIA lists for 5.0 and no longer for 5.1 [12].
- **The dots of the projector** disturb camera SLAM. NVIDIA's example switches them on and off from picture to picture and sorts the pictures, with its `realsense_splitter` [2]. With your own launch file you must do the same.
- **The Python wheels are for PCs only** (x86-64). On a Jetson you build `nvblox_torch` yourself [8].
- **Licence:** nvblox and its ROS packages are Apache-2.0, but the ROS node needs `isaac_ros_common`, whose licence allows use on NVIDIA hardware only [9].
- **Glass and black sofas** are missing in the map because they are missing in the depth: [a network can fill some of it](../../robot-learning/models/depth-from-pictures.md).

## Alternatives

[OctoMap](octomap.md) on any processor; Nav2's voxel layer; [Open3D](open3d.md) for a clean mesh after the drive. Which SLAM goes with it: [Choose a SLAM system](../../guides/choose-a-slam-system.md).

## Sources

1. [Isaac ROS Nvblox: overview, times, platforms, history](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_nvblox/index.html), accessed 2026-12-29
2. [Isaac ROS: nvblox, supported cameras](https://nvidia-isaac-ros.github.io/concepts/scene_reconstruction/nvblox/index.html) and [technical details](https://nvidia-isaac-ros.github.io/concepts/scene_reconstruction/nvblox/technical_details.html), accessed 2026-12-29
3. [isaac_ros_nvblox, issue 96: how large a map (March 2024)](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nvblox/issues/96), accessed 2026-12-29
4. NVIDIA forum: [map not accurate](https://forums.developer.nvidia.com/t/nav2-costmap-generation-not-accurate/339758), [clear path shown as blocked](https://forums.developer.nvidia.com/t/isaac-ros-nvblox-obtacle-detection-issue/287977), accessed 2026-12-29
5. [Isaac ROS Nvblox: parameters](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_nvblox/isaac_ros_nvblox/api/parameters.html) and [the values of the examples](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nvblox/tree/release-5.2/nvblox_examples/nvblox_examples_bringup/config/nvblox), accessed 2026-12-29
6. [isaac_ros_nvblox, issue 171: a loaded map decays (August 2026)](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nvblox/issues/171), accessed 2026-12-29
7. [isaac_ros_nvblox, issue 165: names of the topics (April 2026)](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nvblox/issues/165), accessed 2026-12-29
8. [nvblox: release 0.0.10 (2026-05-07)](https://github.com/nvidia-isaac/nvblox/releases), accessed 2026-12-29
9. [isaac_ros_common: licence](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common/blob/main/LICENSE), accessed 2026-12-29
10. [Isaac ROS cuMotion: overview](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_cumotion/index.html), accessed 2026-12-29
11. [cuRobo: technical reports](https://github.com/NVlabs/curobo/blob/main/docs/technical_reports.rst) and [changes in 0.8.0](https://github.com/NVlabs/curobo/blob/main/CHANGELOG.md), accessed 2026-12-29
12. [Isaac ROS: release notes, known limitations](https://nvidia-isaac-ros.github.io/releases/index.html), accessed 2026-12-29
