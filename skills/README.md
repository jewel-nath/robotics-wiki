# Skills

How an agent does the work. Each skill is a folder with a `SKILL.md` in the
[Agent Skills](https://agentskills.io) format, written from
[templates/skill/SKILL.md](../templates/skill/SKILL.md).

**Flat folders with a category prefix.** That is the layout agents discover reliably.

| Prefix | Area |
|---|---|
| `ros2-` | ROS 2 core, control, robot description, web bridge |
| `sim-` | MuJoCo, Gazebo, sim-to-real |
| `cad-` | FreeCAD scripting and build systems, 3D printing |
| `pcb-` | KiCad schematics, layout, manufacturing |
| `fw-` | Microcontrollers, RTOS, micro-ROS, serial and CAN |
| `perception-` | Cameras, lidar, SLAM |
| `nav-` | Nav2, path planning |
| `manip-` | MoveIt 2, grasping |
| `learn-` | Robot learning, edge deployment |
| `arch-` | Robot architecture, safety |
| `ops-` | Bringup, fleets, Docker and CI |
| `video-` | Pictures, films and web models of a robot |
| `diagram-` | Diagrams and figures |
| `wiki-` | The wiki itself: how to look something up |

- Every skill lists the registry ids it was taken or distilled from in `metadata.sources`, and a
  skill that keeps upstream files has an `upstream.md`.
- Keep `SKILL.md` short; move long reference material into `references/` beside it.
- **Named in some skills, but not written yet:** `fw-motor-control`, `fw-peripherals`, `fw-drivers` and `control-systems`. Until then:
  [PID control](../wiki/concepts/pid-control.md), [choose a joint motor](../wiki/guides/choose-a-joint-motor.md) and the pages of the
  [motor drivers](../wiki/components/motor-drivers/README.md) and [sensors](../wiki/components/sensors/README.md).
- A ROS 2 skill is written for Jazzy (supported until May 2029) and says where Lyrical (May 2026) differs.
- Skills that only one project needs live in that project's `.claude/skills/`, not here.

## Set up

**First the skills.** Install the wiki as a plugin: [two lines](../README.md#use-it), once for each project. Each skill then loads by itself
when its work comes up. Without the plugin, open the skill's `SKILL.md` yourself before the work.

**Then the program behind a skill,** once on each computer. The last column proves that it works:

| Skills | Install | Check |
|---|---|---|
| `cad-freecad-scripting`, `cad-freecad-parametric`, `cad-design-checks` | [FreeCAD](https://www.freecad.org/downloads.php) 26.3 | [run-recipes.py](cad-freecad-scripting/SKILL.md#checks) and [test-library.py](cad-freecad-parametric/SKILL.md#checks) |
| `cad-freecad-mcp` | the server and its add-on: [mcp/freecad.md](../mcp/freecad.md) | `check-freecad.py` ends with `ready` |
| `cad-drawings-and-checks` | `uv tool install cad==0.11.16`, then [one line more](cad-drawings-and-checks/SKILL.md#quick-start) | its [known cases](cad-drawings-and-checks/SKILL.md#checks) |
| `pcb-kicad-mcp`, `pcb-kicad-checks`, `pcb-freeze-gate` | KiCad 10, and Copperpour for the edits: [mcp/copperpour.md](../mcp/copperpour.md) | `check-kicad.py` ends with `ready` |
| `pcb-design-review` | [kicad-happy](pcb-design-review/SKILL.md#quick-start), a folder of scripts | it reads your board |
| `sim-mujoco` | `pip install mujoco numpy Pillow` | [check-tilt-table.py](sim-mujoco/SKILL.md#quick-start) and `check-run-time.py` end with `0 wrong` |
| `video-blender` | [Blender](https://www.blender.org/download/) 5.3 | [lighten-glb.py](video-blender/SKILL.md#checks) with `--self-test` |
| `diagram-figures` | diagram-design, another maker's skill: [two lines](diagram-figures/SKILL.md#set-up-diagram-design) | its `self_check.py` on its own examples |
| `ros2-`, `nav-`, `perception-`, `manip-`, `ops-`, `sim-gazebo` | [ROS 2](../wiki/software/ros2/ros2.md) Jazzy on Ubuntu 24.04 | the skill's own checks |
| `fw-`, `learn-` | the tools its Quick start names | the skill's own checks |

The others (`arch-`, `pcb-datasheets`, `pcb-esp32-board`, `cad-design-for-printing`, `sim-to-real`, `wiki-lookup`) need no program, at most a
Python package that they name. Many scripts run with [uv](https://docs.astral.sh/uv/), which fetches what a script needs and installs nothing else.

## Index

Read a skill's `SKILL.md` before you start the work. `built` means that its commands were run here;
`researched` means that they come from the documentation.

<!-- index:start -->
| Skill | What it does | Evidence | Verified |
|---|---|---|---|
| [arch-robot-architecture](arch-robot-architecture/SKILL.md) | Structure a ROS 2 Jazzy robot's software | researched | 2026-11-25 |
| [arch-safety](arch-safety/SKILL.md) | Plan and check the safety and security layers of a ROS 2 Jazzy robot | researched | 2026-11-25 |
| [cad-design-checks](cad-design-checks/SKILL.md) | Prove with measured checks that a robot's CAD fits, clears, balances and sees | built | 2026-12-23 |
| [cad-design-for-printing](cad-design-for-printing/SKILL.md) | Design FDM-printed robot parts, mostly in PETG | researched | 2026-12-23 |
| [cad-drawings-and-checks](cad-drawings-and-checks/SKILL.md) | Make a dimensioned PDF drawing of a part, check a part for 3D printing, laser cutting or sheet bending, and test a part's strength, from the STEP and DXF files your CAD already writes, with text-to-cad's `cad` command | built | 2026-12-24 |
| [cad-freecad-mcp](cad-freecad-mcp/SKILL.md) | Drive FreeCAD from an agent through the freecad-mcp server | built | 2026-12-24 |
| [cad-freecad-parametric](cad-freecad-parametric/SKILL.md) | Keep a robot's CAD as scripts in git | built | 2026-12-24 |
| [cad-freecad-scripting](cad-freecad-scripting/SKILL.md) | Write and debug FreeCAD Python scripts run headless by freecadcmd | built | 2026-12-23 |
| [diagram-figures](diagram-figures/SKILL.md) | Choose how to draw a robot's figure | built | 2026-12-24 |
| [fw-mcu](fw-mcu/SKILL.md) | Build, flash and debug robot MCU firmware from the shell with PlatformIO, arduino-cli, ESP-IDF idf.py, STM32CubeMX + CMake, the Pico SDK, Zephyr west, esptool, picotool, OpenOCD, probe-rs and SWD | researched | 2026-11-27 |
| [fw-rtos-micro-ros](fw-rtos-micro-ros/SKILL.md) | Split robot MCU firmware into FreeRTOS or Zephyr tasks and put it on ROS 2 Jazzy with micro-ROS | researched | 2026-11-27 |
| [fw-serial-can](fw-serial-can/SKILL.md) | Build and check the wire between boards and a ROS 2 Jazzy computer | researched | 2026-11-27 |
| [learn-edge-deployment](learn-edge-deployment/SKILL.md) | Run trained policies and detectors on the robot's computer | researched | 2026-11-25 |
| [learn-robot-learning](learn-robot-learning/SKILL.md) | Teach a robot a task from data | researched | 2026-11-25 |
| [manip-grasping](manip-grasping/SKILL.md) | Pick and place with a ROS 2 Jazzy arm | researched | 2026-11-25 |
| [manip-measure-an-arm](manip-measure-an-arm/SKILL.md) | Measure a small robot arm with cheap tools | researched | 2026-12-27 |
| [manip-moveit2](manip-moveit2/SKILL.md) | Set up and use MoveIt 2 on ROS 2 Jazzy for a robot arm | researched | 2026-11-25 |
| [nav-nav2](nav-nav2/SKILL.md) | Bring up Nav2 on a ROS 2 Jazzy mobile robot | researched | 2026-11-24 |
| [nav-planning](nav-planning/SKILL.md) | Choose, configure and tune Nav2 global planners, controllers and smoothers per drive type | researched | 2026-11-24 |
| [ops-bringup](ops-bringup/SKILL.md) | Bring a ROS 2 Jazzy robot up reliably | researched | 2026-11-25 |
| [ops-docker-ci](ops-docker-ci/SKILL.md) | Containerise, test and ship a ROS 2 workspace | researched | 2026-11-18 |
| [ops-fleet](ops-fleet/SKILL.md) | Run ROS 2 Jazzy on several robots | researched | 2026-11-25 |
| [pcb-datasheets](pcb-datasheets/SKILL.md) | Fetch and read makers' datasheets as data | built | 2026-12-23 |
| [pcb-design-review](pcb-design-review/SKILL.md) | Get a second opinion on a KiCad schematic and board from the kicad-happy analyzers | built | 2026-12-23 |
| [pcb-esp32-board](pcb-esp32-board/SKILL.md) | Put an ESP32-S3 module on a circuit board of your own | researched | 2026-12-24 |
| [pcb-freeze-gate](pcb-freeze-gate/SKILL.md) | The ordered gate a robot's circuit board passes before anyone orders it | built | 2026-12-23 |
| [pcb-kicad-checks](pcb-kicad-checks/SKILL.md) | Check a KiCad 10 schematic and board with scripts that catch what ERC and DRC pass | built | 2026-12-23 |
| [pcb-kicad-mcp](pcb-kicad-mcp/SKILL.md) | Edit a KiCad 10 schematic or board through the Copperpour MCP server without damaging it | built | 2026-12-23 |
| [perception-camera](perception-camera/SKILL.md) | Cameras on ROS 2 Jazzy | researched | 2026-11-23 |
| [perception-lidar](perception-lidar/SKILL.md) | 2D and 3D lidar on ROS 2 Jazzy | researched | 2026-11-23 |
| [perception-slam](perception-slam/SKILL.md) | Localize and map a ROS 2 robot | researched | 2026-11-23 |
| [ros2-control](ros2-control/SKILL.md) | Set up ros2_control on ROS 2 Jazzy | researched | 2026-11-18 |
| [ros2-core](ros2-core/SKILL.md) | Write and debug everyday ROS 2 code | researched | 2026-11-18 |
| [ros2-robot-description](ros2-robot-description/SKILL.md) | Write and check a ROS 2 robot description | researched | 2026-11-18 |
| [ros2-web-bridge](ros2-web-bridge/SKILL.md) | Connect a ROS 2 Jazzy robot to a browser or a non-ROS program | researched | 2026-11-18 |
| [sim-gazebo](sim-gazebo/SKILL.md) | Run a ROS 2 Jazzy robot in Gazebo Harmonic | researched | 2026-11-19 |
| [sim-mujoco](sim-mujoco/SKILL.md) | Simulate a wheeled or two-armed robot in MuJoCo from its CAD | built | 2026-12-24 |
| [sim-to-real](sim-to-real/SKILL.md) | Take a controller or learned policy from simulation to a real robot | researched | 2026-11-19 |
| [video-blender](video-blender/SKILL.md) | Make a robot's GLB light enough for a web page, and render studio pictures and films of a robot, with Blender run from scripts and no window | built | 2026-12-24 |
| [wiki-lookup](wiki-lookup/SKILL.md) | Look up robots, components, bench tools, software and ways to build with AI in the Robotics Wiki that comes with this skill | built | 2026-12-25 |
<!-- index:end -->
