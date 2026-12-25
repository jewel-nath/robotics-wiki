---
type: ai-design
name: Write robot software with AI
summary: Every way to write and test a robot's ROS 2 software with an AI agent in December 2026 - in the workspace, with ready skills, from an example robot, in simulation, on the running robot by terminal or MCP server - compared, and which is better for whom.
tags: [ai-agents, ros2, nav2, gazebo, moveit, benchmark]
keywords: [robot-software, ros, colcon, launch-testing, rosbridge, mcp, openrua, robium, bagel, rosbag, claude-code, codex, coding-agent, debugging, bringup]
job: robot-software
answer: An AI agent in your ROS 2 workspace with a terminal, which builds, starts the nodes and tests that messages arrive, first in a simulation. On the robot it looks first and moves later, slowly, with a person at the emergency stop.
ways: 9
tools: 17
evidence: researched
last_verified: 2026-12-25
---

# Write robot software with AI

For anyone who wants AI to help with the programs on the robot's computer: drivers, launch files, navigation, arms, start-up. ROS 2 is what nearly all tools here
are made for. This page compares the ways. How to do it is in [the steps](steps.md), and what was really shown is in [the tests](tests.md). Everything was read on
2026-12-25. **Nothing was run for it here,** and the wiki's own ROS 2 skills are read, not tried.

## Short answer

- **Best: an agent in your workspace that may build, start and test.** Code that nobody started is worth little: in a test with 108 tasks more than half of all
  answers were built without an error and then failed when they ran [1].
- **Let it repair.** The best model was right in 10.9 % of the first answers, and in 49.1 % after three rounds with the errors in front of it [1].
- **Start from a robot that works,** and change one thing at a time. An empty folder is the harder way.
- **Good tests of parts do not make a robot.** One builder had lidar, maps and camera running and tested, and the robot still never drove by itself [4].
- **On the real robot the agent looks first.** Motion needs your yes, a low speed, and your hand on a stop that works without any program.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent in the workspace** | it writes packages, builds with colcon, starts nodes and reads the errors | your repository | **Checked:** 49.1 % of the tasks after three rounds of repair (authors) [1] | always |
| **2. With ready skills** | written steps and checks for ROS 2 that the agent follows | your repository | **Claimed.** Two makers say themselves that they have no fair comparison yet [5][6] | your agent mixes versions of ROS, or forgets QoS |
| **3. From an example robot** | it starts with one that runs in simulation, and changes it | a project that worked on day one | **Claimed** by the makers | a new robot with common parts |
| **4. Test first** | you or the agent write the test, then code until it passes | the tests | **Checked:** more reliable controllers than in one go, in a simulator (authors) [7] | always |
| **5. In simulation, then on the robot** | what went wrong on the robot goes back into the simulation | a skill and a better simulation | **Made:** whole-body tasks on a Unitree G1 (authors) [3] | the robot can fall, or break something |
| **6. A terminal on the running robot** | the agent uses `ros2` commands and writes small programs to see and move | programs and notes | **Made:** 23 of 30 tries at ten tasks with a Franka arm (authors) [2] | trying things on a table, finding a fault |
| **7. An MCP server for ROS** | topics, services and actions become tools of the agent | nothing | **Claimed** by the makers | asking a robot questions, with rights you can limit |
| **8. An AI that reads the recordings** | you ask about a bag file in words | the answer and the query behind it | **Claimed** by the maker | "why did it stop at 14:03?" |
| **9. Plain chat** | you copy code and errors | the code | **Checked:** one answer without running it, 5.7 to 10.9 % right (authors) [1] | learning |

Made, checked and claimed are three of [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A first mobile robot | an open one that drives already, such as [TurtleBot3](../../robots/turtlebot3.md) or [linorobot2](../../software/navigation/linorobot2.md), then way 1 | you compare with something that works |
| An arm that should pick things up | [MoveIt 2 or a learned policy](../../guides/README.md), ways 1 and 5 | the agent joins known parts; it does not invent planning |
| "Nothing arrives on this topic" | way 6 or 7, only reading | the running system shows more than the code |
| Old ROS 1 code | way 1, one package at a time, each with a test that starts the node | this is what the test with 108 tasks measured [1] |
| A robot that starts by itself each morning | way 1 with [the skill for start-up](../../../skills/ops-bringup/SKILL.md) | services, device names and clocks are where it breaks |
| A robot among people | a qualified person, and [safety in hardware](../../../skills/arch-safety/SKILL.md) | no program here is a safety device |

**In what order?** Way 1 with 4 first. Add 5 before anything moves. Add 6 or 7 when the robot stands on its blocks, first with reading only. Add a skill set when you see
the same mistake twice.

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#ros-2), with what it does, its price, licence and last check. Here stands what matters for robot
software. A program that is no AI tool has its own link and licence here. Versions are the newest found on 2026-12-25.

### 1 and 4. Build, start, test

| Tool | Know before you start |
|---|---|
| [ROS 2](../../software/ros2/ros2.md) and [colcon](../../software/ros2/colcon.md) | say the version in the first line: Jazzy, Lyrical, Humble. [Docker](../../software/ros2/docker.md) keeps it the same for you, the agent and the robot |
| [launch_testing](https://github.com/ros2/launch) (Apache-2.0) | part of ROS 2: starts the nodes, talks to them, and fails when one dies [8]. This is the test that catches what the compiler cannot see |
| This wiki's skills (Apache-2.0) | [ros2-core](../../../skills/ros2-core/SKILL.md), [ros2-control](../../../skills/ros2-control/SKILL.md), [nav-nav2](../../../skills/nav-nav2/SKILL.md), [manip-moveit2](../../../skills/manip-moveit2/SKILL.md) and others. Read in the sources, not run |

### 2 and 3. Skills and examples

| Tool | Know before you start |
|---|---|
| [ros2-engineering-skills](../ai-toolbox/README.md#ros2-engineering-skills) 1.12.1 | looks at the running system before it changes code. As a plugin it adds hooks that run by themselves |
| [ros2-agent-kit](../ai-toolbox/README.md#ros2-agent-kit) 0.4.2 | by a ROS 2 maintainer, for changes that others will accept. Its hooks can stop a commit |
| [Robotics Agent Skills](../ai-toolbox/README.md#robotics-agent-skills) 1.0.0 | 28 skills. Its own comparison with and without them judged two packages that nobody had built [6] |
| [Robium](../ai-toolbox/README.md#robium) 0.13.0 | ready example robots in simulation. No change since 2026-10-07 |

### 5. Simulation

[Gazebo](../../software/simulation/gazebo.md) for a whole ROS 2 robot ([skill](../../../skills/sim-gazebo/SKILL.md)), [MuJoCo](../../software/simulation/mujoco.md) for contacts
([skill](../../../skills/sim-mujoco/SKILL.md), tried here). More: [Simulate with AI](../simulation/README.md).

### 6 and 7. On the running robot

| Tool | Know before you start |
|---|---|
| [OpenRUA](../ai-toolbox/README.md#openrua) 0.33.3 | gives Claude Code or Codex a terminal with ROS 2 in Docker. The first motion waits for your word that the emergency stop is at hand [9] |
| [ros2_mcp](../ai-toolbox/README.md#ros2-mcp) | start it with `ROS2_MCP_READONLY=1`: then it can only look |
| [ROS-MCP-Server](../ai-toolbox/README.md#ros-mcp-server) 3.1.2 | through rosbridge, ROS 1 too. It moves a real robot like a simulated one |
| [Nav2 MCP server](../ai-toolbox/README.md#nav2-mcp-server) | sends a robot to a place. No change since May 2026 |
| [DimOS](../ai-toolbox/README.md#dimos) | a whole system for agents, with maps and grasping, in place of your own stack |

### 8. Recordings

[Bagel](../ai-toolbox/README.md#bagel) 2.5.21 answers questions about bag files on your computer and shows its query. [PlotJuggler](../../software/ros2/plotjuggler.md) and
[Foxglove](../../software/ros2/foxglove.md) show the same to your eyes.

## When the answer changes

- **Somebody lets agents build a whole robot's software, and measures how it drives:** then this page can compare more than parts.
- **A skill set gets a fair test,** the same tasks with and without it, on code that runs.
- **OpenRUA is tried by others** than its authors, on other arms and on wheels.

## Looked at and left out

| Tool | Why |
|---|---|
| Servers for one robot only (Unitree Go2, Reachy Mini, StackChan) and for drones | they are in the [toolbox](../ai-toolbox/README.md#driving-real-robots); they steer a robot, they do not write its software |
| RAI | a framework for agents on robots, from 2025; not read for this page |
| LeRobot and training | a job of its own: [the guide](../../guides/choose-a-robot-learning-policy.md) |

<!-- papers:start -->
## Papers

- **[CaP-X](../../papers/language.md#cap-x),** 2026: After each step tell the coding agent in words what changed in the picture; the raw picture itself made its programs worse.
- **[Contract for behavior trees](../../papers/language.md#contract-for-behavior-trees),** 2026: Let the agent ask the robot over MCP which skills it has, and let the robot check the behavior tree before it runs.
- **[OpenRUA](../../papers/language.md#openrua),** 2026: Try a strong coding agent with only a terminal, ROS 2 and its documents before you build special tools for it.
- **[ROSBag MCP Server](../../papers/language.md#rosbag-mcp-server),** 2025: Give the agent few tools with clear names and few arguments: the more that looked alike, the more often it called the wrong one.
<!-- papers:end -->

## Sources

1. [ROSTrans](https://arxiv.org/html/2610.41168v1), 108 tasks from ROS 1 to ROS 2, accessed 2026-12-25
2. [OpenRUA: trials on a real robot](https://anon-openrua.github.io), the authors' page, accessed 2026-12-25; [the paper, abstract](https://arxiv.org/abs/2610.02459)
3. [Body-of-Thought, abstract](https://arxiv.org/abs/2612.37604), accessed 2026-12-25
4. [T. Rossbottom: ROSMASTER M1 development using AI](https://hackaday.io/project/207301-rosmaster-m1-development-using-ai), 2026-11-06, accessed 2026-12-25
5. [ros2-engineering-skills: its maker's announcement](https://discourse.openrobotics.org/t/ros-2-engineering-skills-for-coding-agents-v1-5-0/58016), 2026-09-10, accessed 2026-12-25
6. [Robotics Agent Skills: README](https://github.com/arpitg1304/robotics-agent-skills), accessed 2026-12-25
7. [Test-Driven Agentic Framework for Reliable Robot Controller, abstract](https://arxiv.org/abs/2603.00455), accessed 2026-12-25
8. [launch_testing: README](https://github.com/ros2/launch/tree/rolling/launch_testing), accessed 2026-12-25
9. [OpenRUA: connect a real robot](https://github.com/terminalworld/OpenRUA/blob/main/docs/connect.md), accessed 2026-12-25
