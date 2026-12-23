# Tools

The programs and platforms you design, simulate, program and build in. `first-class` tools also have skills and a tested set-up here;
`documented` ones have their page only.

<!-- index:start -->
| Name | Kind | Area | Support | Licence | Tested | Agent access | Verified |
|---|---|---|---|---|---|---|---|
| [can-utils and SocketCAN](can-utils.md) | tool | firmware | documented | (GPL-2.0-only OR BSD-3-Clause) AND GPL-2.0-only AND LGPL-2.0-only | — | cli | 2026-11-27 |
| [PlatformIO](platformio.md) | tool | firmware | documented | Apache-2.0 | — | cli | 2026-11-27 |
| [CloudCompare](cloudcompare.md) | tool | perception | documented | GPL-2.0-or-later | — | cli | 2026-11-23 |
| [colcon](colcon.md) | tool | ros2 | documented | Apache-2.0 | — | cli | 2026-11-18 |
| [Docker](docker.md) | tool | ros2 | documented | Apache-2.0 | — | cli | 2026-11-25 |
| [Foxglove](foxglove.md) | tool | ros2 | documented | — | — | mcp | 2026-11-18 |
| [jetson-containers](jetson-containers.md) | tool | ros2 | documented | MIT | — | cli | 2026-11-25 |
| [Pixi (with RoboStack)](pixi.md) | tool | ros2 | documented | BSD-3-Clause | — | cli | 2026-11-18 |
| [PlotJuggler](plotjuggler.md) | tool | ros2 | documented | MPL-2.0 | — | gui-only | 2026-11-18 |
| [Rerun](rerun.md) | tool | ros2 | documented | MIT OR Apache-2.0 | — | api | 2026-11-18 |
| [ROS 2](ros2.md) | framework | ros2 | first-class | Apache-2.0 | — | cli | 2026-11-18 |
| [CARLA](carla.md) | tool | sim | documented | MIT | — | script | 2026-11-19 |
| [CoppeliaSim](coppeliasim.md) | tool | sim | documented | GPL-3.0-or-later | — | script | 2026-11-19 |
| [Gazebo](gazebo.md) | tool | sim | first-class | Apache-2.0 | — | cli | 2026-11-19 |
| [Genesis](genesis.md) | library | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
| [Habitat](habitat.md) | library | sim | documented | MIT | — | script | 2026-11-19 |
| [Isaac Sim](isaac-sim.md) | tool | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
| [MuJoCo](mujoco.md) | library | sim | first-class | Apache-2.0 | — | script | 2026-11-19 |
| [PyBullet](pybullet.md) | library | sim | documented | Zlib | — | script | 2026-11-19 |
| [Webots](webots.md) | tool | sim | documented | Apache-2.0 | — | script | 2026-11-19 |
<!-- index:end -->

## How this list is kept

- Template: [templates/tool.md](../../templates/tool.md). Name a file after the tool: `gazebo.md`, `mujoco.md`.
- First-class are FreeCAD (Python), KiCad (with Copperpour), MuJoCo, Gazebo and ROS 2 ([why](../../docs/plan.md#7-tool-support-tiers)).
- Record the version you tested and the date; tools move fast.
- A tool we install or take from has an entry in the [source registry](../../sources/registry.yaml), and its page names that entry in
  `registry`.
- Video tools go in `video/` once the video track starts.
