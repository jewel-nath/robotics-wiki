---
type: ai-design
name: Simulate with AI
summary: Every way to simulate a robot, a circuit, a part or firmware with AI in December 2026 - agents that write MuJoCo, Gazebo, SPICE and stress models, servers for running simulators, ready skills, text to scene and learning in simulation - compared, and which is better for whom.
tags: [ai-agents, mujoco, isaac-sim, gazebo, benchmark, robot-models]
keywords: [simulation, spice, ngspice, fea, finite-element, calculix, wokwi, firmware, sim-to-real, urdf, mjcf, ros-mcp, claude-code, codex, robotics-antigravity-plugin]
job: simulation
answer: An agent that writes the simulation as a script from the numbers in your CAD or schematic, with the limits written down before the run, a sum by hand beside it, and a second agent that tests it. Then build it and measure.
ways: 8
tools: 14
evidence: built
last_verified: 2026-12-23
---

# Simulate with AI

For anyone who wants AI to test a robot, a circuit, a part or firmware before building it. This page compares the ways. How to do it so that
the result can be trusted is in [the steps](steps.md), and what simulations have really shown is in [the tests](tests.md). Everything was
read on 2026-12-23.

## Short answer

- **Best: an agent that writes the simulation as a script,** from the numbers your CAD or schematic already holds. MuJoCo for how a robot
  moves, Gazebo for a whole ROS 2 robot, ngspice for a circuit, `cad` for the strength of a part.
- **It can predict the real thing.** The noise of an audio board designed by AI [measured as the simulation had said](tests.md#compared-with-the-real-thing)
  before the order [1].
- **Write the limits before the run,** and do one sum by hand beside every simulation.
- **Let a second agent test it.** In a study of stress and structure code, one agent that wrote and another that tested did best [3].
- **Check the masses first.** In six open robots of this wiki, the published model weighed something quite different from the robot
  ([list](tests.md#masses-in-published-robot-models)).
- **A pass is a reason to build and measure.** It is not a result.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent that writes a script** | it writes the model and the test, runs both, and reads the numbers | the script, with its limits | **Measured:** the audio board above [1] | nearly always |
| **2. An agent in an open simulator** | it works by tool calls in Gazebo, Isaac Sim or Wokwi | a scene or a test | **Claimed** by the makers | you already use that simulator |
| **3. Ready skills from AI companies** | written procedures and scripts that your agent follows | your files, made their way | **Claimed** by the makers [5][6] | you start in MuJoCo, or have an SO-101 |
| **4. Text to scene** | you describe a room; it returns a scene with a robot in it | a scene file | **Checked:** scenes with five objects in about 50 seconds (authors) [4] | many rooms for robot learning |
| **5. Learn in simulation, then correct** | the agent experiments in simulation, and a few real trials correct the simulator | a skill, and a better simulator | **Made:** folding a towel, scanning a barcode and handling plates (authors) [2] | you have the robot on your desk |
| **6. A simulation inside a CAD service** | Claude 3D Builds, SolidWorks and others test the model they made | its report | **Claimed** by the makers | a first look at one part |
| **7. An AI that tests the simulation** | it plants faults, repeats the sum and looks for missing cases | a list of findings | **Checked:** with a separate tester, right three times out of three in 88.8 % of cases; without one, less often [3] | always |
| **8. Plain chat** | you ask for the formula and do the sum | your notes | not tested | a first estimate |

Measured, made, checked and claimed are [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved.

## Which is better for you

| Your question | Use | Why |
|---|---|---|
| Will it tip, slip, reach or lift? | MuJoCo by script ([skill](../../../skills/sim-mujoco/SKILL.md)) | good contacts, no graphics card needed, and a plain text model |
| Do my ROS 2 nodes, Nav2 and SLAM work together? | Gazebo ([skill](../../../skills/sim-gazebo/SKILL.md)) | it speaks ROS 2 and has the sensors |
| I need camera pictures, or thousands of robots at once | [Isaac Sim](../../software/simulation/isaac-sim.md) | made for both; needs a strong NVIDIA card |
| Is my circuit quiet, stable and inside its limits? | ngspice by script, with parts that vary | it is how the measured board was checked [1] |
| Will the bracket hold? | `cad step solve` and a sum by hand ([skill](../../../skills/cad-drawings-and-checks/SKILL.md)) | a first answer in seconds |
| Does my firmware start, connect and react? | Wokwi, or Renode for other chips ([compared](../firmware/README.md#the-tools)) | ESP32 and other boards without hardware |
| Heat, air, vibration, impact, fatigue | a person who knows the field | none of the checks here covers them |

More on the choice of a robot simulator: [Choose a robot simulator](../../guides/choose-a-simulator.md).

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#simulation), with what it does, its price, licence and last check. Here
stands what matters for a simulation. Tools that [move a real robot](../ai-toolbox/README.md#driving-real-robots) or
[train one](../ai-toolbox/README.md#robot-learning) are there too. A program that is no AI tool has its own link and licence here. The numbers
are those of the ways above, and versions are the newest found on 2026-12-23.

### 1. For an agent that writes scripts

| Tool | For | Know before you start |
|---|---|---|
| [MuJoCo](../../software/simulation/mujoco.md) (Apache-2.0) | robots, contacts, control | the wiki's [skill](../../../skills/sim-mujoco/SKILL.md) has tested scripts and a long list of traps |
| [Gazebo](../../software/simulation/gazebo.md) (Apache-2.0) | ROS 2 robots with sensors | each ROS 2 version has its own Gazebo |
| [ngspice](https://ngspice.sourceforge.io/) (BSD) | circuits | built into KiCad; an agent can also run it from a text file |
| `cad` in [text-to-cad](../ai-toolbox/README.md#text-to-cad) 0.11 | strength of a part or of bonded parts | uses CalculiX. One steady push only: no buckling, vibration, impact or fatigue [10] |

### 2. For an agent in an open simulator

| Tool | Simulator | Know before you start |
|---|---|---|
| [ROS-MCP-Server](../ai-toolbox/README.md#ros-mcp-server) 3.1 | anything that speaks ROS, Gazebo among them | it reads and drives a **real** robot in the same way, so check which one is connected [8] |
| [NVIDIA's Isaac Sim server](../ai-toolbox/README.md#isaac-sim-docs-mcp) | Isaac Sim | helps the agent find the right documents and examples; it does not drive the simulator [7]. You build it with Docker, and it needs [an NVIDIA key](https://github.com/NVIDIA-Omniverse/kit-usd-agents/blob/main/source/mcp/isaacsim_mcp/README.md) (2026-12-24) |
| [isaac-sim-mcp](../ai-toolbox/README.md#isaac-sim-mcp) 0.3 | Isaac Sim | by volunteers; this one does drive it. Its README is written for Isaac Sim 4.2, and 6.3 is the newest (2026-12-24) |
| [Wokwi's server](../ai-toolbox/README.md#wokwi-mcp) | Wokwi | "experimental"; needs a token from its site [9] |
| SPICE servers | ngspice, LTspice | several, by single authors; none was tried here |

### 3. Ready skills

| Tool | What it holds for a simulation |
|---|---|
| [Google DeepMind's robotics plugins](../ai-toolbox/README.md#robotics-antigravity-plugin) 0.2 | 28 skills, among them MuJoCo model checks, fair tests of two controllers, and fitting a model to a real arm. Made for Google's Antigravity, but each skill is a plain folder [5] |
| OpenAI's [Physical Engineering](https://github.com/openai/community-plugins/blob/main/plugins/physical-engineering/README.md), in its [community plugins](../ai-toolbox/README.md#openai-community-plugins) | a preview. Links each simulation result to the files it came from, and shows its failures [6] |
| This wiki's [skills](../../../skills/README.md) (Apache-2.0) | `sim-mujoco`, `sim-gazebo`, `sim-to-real`, `cad-drawings-and-checks` |

The first two are compared in [Choose AI tools for robot hardware](../../guides/choose-ai-tools-for-robot-hardware.md).

### 4 and 6. Scenes, and tests inside a CAD service

[SR-Platform](https://arxiv.org/abs/2605.14700) turns a sentence into a MuJoCo scene [4]. NVIDIA describes
[agents that prepare a Blender scene](https://developer.nvidia.com/blog/how-to-use-ai-agents-to-prepare-3d-scenes-for-simulation/) for Isaac
Sim. [Claude 3D Builds](../ai-toolbox/README.md#claude-3d-builds) lets you push a model in a physics scene and gives an early estimate of
where a part may bend or break [11].

## When the answer changes

- **Somebody measures a robot that AI simulated first,** as was done for the audio board: this page can then say more about robots.
- **Two agents become normal,** one to write and one to test: single tries will look old.
- **NVIDIA's or Wokwi's server leaves its trial state** and gets an independent test.

## Looked at and left out

| Tool | Why |
|---|---|
| Gazebo servers for agents | the ones found were at an early stage; use ROS-MCP-Server |
| SPICEBridge, spicelib-mcp, ltspice-mcp | by single authors; a script needs no server |
| VFEAgent | reports a "high success rate" without a figure in its abstract |

## Sources

1. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), December 2026, accessed 2026-12-23
2. [SimEX, abstract](https://arxiv.org/abs/2609.38982), accessed 2026-12-23
3. [Scientific Coding with LLMs: Evidence from Finite Element Analysis, abstract](https://arxiv.org/abs/2611.21176), accessed 2026-12-23
4. [SR-Platform, abstract](https://arxiv.org/abs/2605.14700), accessed 2026-12-23
5. [Google DeepMind: robotics plugins 0.2.0 at d4a1de7](https://github.com/google-deepmind/robotics-antigravity-plugin), accessed 2026-12-23
6. [OpenAI: Physical Engineering 0.5.0-preview.3 at a90599f](https://github.com/openai/community-plugins), accessed 2026-12-23
7. [NVIDIA: Isaac Sim MCP server](https://docs.isaacsim.omniverse.nvidia.com/6.3.0/development_tools/isaac_sim_mcp.html), accessed 2026-12-23
8. [ROS-MCP-Server README (3.1.2)](https://github.com/robotmcp/ros-mcp-server), accessed 2026-12-23
9. [Wokwi: MCP support](https://docs.wokwi.com/wokwi-ci/mcp-support), accessed 2026-12-23
10. [text-to-cad: the stress-check skill](https://github.com/earthtojake/text-to-cad/tree/main/skills/fea), accessed 2026-12-23
11. [Anthropic: Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds), accessed 2026-12-23
