---
type: ai-design
name: Simulate with AI
summary: Every way to simulate a robot, a circuit, a part or firmware with AI in December 2026 - agents that write MuJoCo, Gazebo, SPICE and stress models, servers for running simulators, ready skills, text to scene and learning in simulation - what each has really shown, which is better for whom, and how to know when a simulation can be trusted.
tags: [simulation, mujoco, gazebo, isaac-sim, spice, ngspice, fea, finite-element, calculix, wokwi, firmware, sim-to-real, urdf, mjcf, ros-mcp, claude-code, codex, robotics-antigravity-plugin, benchmark]
job: simulation
answer: An agent that writes the simulation as a script from the numbers in your CAD or schematic, with the limits written down before the run, a sum by hand beside it, and a second agent that tests it. Then build it and measure.
ways: 8
tools: 14
evidence: built
last_verified: 2026-12-23
sources:
  - {url: "https://people.ee.ethz.ch/~atuzlak/ai-hardware/", title: "A. Tuzlak: Can an AI design real hardware? A measured test (December 2026)", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2609.38982", title: "SimEX: Simulation-Integrated Robotics AutoResearch, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2406.01967", title: "DrEureka: Language Model Guided Sim-To-Real Transfer, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2611.21176", title: "Scientific Coding with LLMs: Evidence from Finite Element Analysis, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2603.21011", title: "ALL-FEM: agents that write finite element code, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2504.06260", title: "FEABench: language models driving COMSOL, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2612.06015", title: "CADAgentBench, abstract", accessed: 2026-12-23}
  - {url: "https://icml.cc/virtual/2026/77908", title: "EDA Bench (ICML 2026), abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2605.14700", title: "SR-Platform: MuJoCo scenes from plain English, abstract", accessed: 2026-12-23}
  - {url: "https://github.com/google-deepmind/robotics-antigravity-plugin", title: "Google DeepMind: robotics plugins 0.2.0 at d4a1de7", accessed: 2026-12-23}
  - {url: "https://github.com/openai/community-plugins", title: "OpenAI community-plugins at a90599f: Physical Engineering 0.5.0-preview.3", accessed: 2026-12-23}
  - {url: "https://docs.isaacsim.omniverse.nvidia.com/6.3.0/development_tools/isaac_sim_mcp.html", title: "NVIDIA: Isaac Sim MCP server", accessed: 2026-12-23}
  - {url: "https://github.com/robotmcp/ros-mcp-server", title: "ROS-MCP-Server README (3.1.2)", accessed: 2026-12-23}
  - {url: "https://docs.wokwi.com/wokwi-ci/mcp-support", title: "Wokwi: MCP support", accessed: 2026-12-23}
  - {url: "https://github.com/earthtojake/text-to-cad/tree/main/skills/fea", title: "text-to-cad: the stress-check skill", accessed: 2026-12-23}
  - {url: "https://claude.com/resources/articles/claude-3d-builds", title: "Anthropic: Claude 3D Builds", accessed: 2026-12-23}
---

# Simulate with AI

For anyone who wants AI to test a robot, a circuit, a part or firmware before building it. Everything was read on 2026-12-23. The
stress check marked "run here" was run for this wiki that day and can be
[run again](../../skills/cad-drawings-and-checks/SKILL.md#checks).

## Short answer

- **Best: an agent that writes the simulation as a script,** from the numbers your CAD or schematic already holds. MuJoCo for how a robot
  moves, Gazebo for a whole ROS 2 robot, ngspice for a circuit, `cad` for the strength of a part.
- **It can predict the real thing.** For an audio board designed by AI, the simulated noise was −116.7 to −115.3 dBu before the order.
  The finished board measured −116.7 ± 0.3 [1].
- **Write the limits before the run,** and do one sum by hand beside every simulation.
- **Let a second agent test it.** In a study of stress and structure code, one agent that wrote and another that tested did best [4].
- **Check the masses first.** In six open robots of this wiki, the published model weighed something quite different from the robot
  ([list](#masses-in-published-robot-models)).
- **A pass is a reason to build and measure.** It is not a result.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent that writes a script** | it writes the model and the test, runs both, and reads the numbers | the script, with its limits | **Measured:** the audio board above [1] | nearly always |
| **2. An agent in an open simulator** | it works by tool calls in Gazebo, Isaac Sim or Wokwi | a scene or a test | **Claimed** by the makers | you already use that simulator |
| **3. Ready skills from AI companies** | written procedures and scripts that your agent follows | your files, made their way | **Claimed** by the makers [10][11] | you start in MuJoCo, or have an SO-101 |
| **4. Text to scene** | you describe a room; it returns a scene with a robot in it | a scene file | **Checked:** scenes with five objects in about 50 seconds (authors) [9] | many rooms for robot learning |
| **5. Learn in simulation, then correct** | the agent experiments in simulation, and a few real trials correct the simulator | a skill, and a better simulator | **Made:** folding a towel, scanning a barcode and handling plates, with 10 minutes on the real robot (authors) [2] | you have the robot on your desk |
| **6. A simulation inside a CAD service** | Claude 3D Builds, SolidWorks and others test the model they made | its report | **Claimed** by the makers | a first look at one part |
| **7. An AI that tests the simulation** | it plants faults, repeats the sum and looks for missing cases | a list of findings | **Checked:** right three times out of three in 88.8 % of cases, against 78.8 % at best without a separate tester [4] | always |
| **8. Plain chat** | you ask for the formula and do the sum | your notes | not tested | a first estimate |

**Measured:** the real thing was built and measured. **Made:** it worked in reality. **Checked:** it passed tests on a computer.
**Claimed:** only the maker says so.

## Which is better for you

| Your question | Use | Why |
|---|---|---|
| Will it tip, slip, reach or lift? | MuJoCo by script ([skill](../../skills/sim-mujoco/SKILL.md)) | good contacts, no graphics card needed, and a plain text model |
| Do my ROS 2 nodes, Nav2 and SLAM work together? | Gazebo ([skill](../../skills/sim-gazebo/SKILL.md)) | it speaks ROS 2 and has the sensors |
| I need camera pictures, or thousands of robots at once | [Isaac Sim](../tools/isaac-sim.md) | made for both; needs a strong NVIDIA card |
| Is my circuit quiet, stable and inside its limits? | ngspice by script, with parts that vary | it is how the measured board was checked [1] |
| Will the bracket hold? | `cad step solve` and a sum by hand ([skill](../../skills/cad-drawings-and-checks/SKILL.md)) | a first answer in seconds |
| Does my firmware start, connect and react? | Wokwi | ESP32 and other boards without hardware |
| Heat, air, vibration, impact, fatigue | a person who knows the field | none of the checks here covers them |

More on the choice of a robot simulator: [Choose a robot simulator](../guides/choose-a-simulator.md).

## The tools

The numbers are those of the ways above. Versions are the newest found on 2026-12-23.

### 1. For an agent that writes scripts

| Tool | For | Licence | Know before you start |
|---|---|---|---|
| [MuJoCo](../tools/mujoco.md) | robots, contacts, control | Apache-2.0 | the wiki's [skill](../../skills/sim-mujoco/SKILL.md) has tested scripts and a long list of traps |
| [Gazebo](../tools/gazebo.md) | ROS 2 robots with sensors | Apache-2.0 | each ROS 2 version has its own Gazebo |
| [ngspice](https://ngspice.sourceforge.io/) | circuits | BSD | built into KiCad; an agent can also run it from a text file |
| [`cad`](https://github.com/earthtojake/text-to-cad) 0.11 | strength of a part or of bonded parts | MIT | uses CalculiX. One steady push only: no buckling, vibration, impact or fatigue [15] |

### 2. For an agent in an open simulator

| Tool | Simulator | Know before you start |
|---|---|---|
| [ROS-MCP-Server](https://github.com/robotmcp/ros-mcp-server) 3.1 | anything that speaks ROS, Gazebo among them | Apache-2.0. It reads and drives a **real** robot in the same way, so check which one is connected [13] |
| [NVIDIA's Isaac Sim server](https://docs.isaacsim.omniverse.nvidia.com/6.3.0/development_tools/isaac_sim_mcp.html) | Isaac Sim | made by NVIDIA. It helps the agent find the right documents and examples; it does not drive the simulator [12] |
| [isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) 0.3 | Isaac Sim | by volunteers; this one does drive it |
| [Wokwi's server](https://docs.wokwi.com/wokwi-ci/mcp-support) | Wokwi | made by Wokwi, "experimental"; needs a token from its site [14] |
| SPICE servers | ngspice, LTspice | several, by single authors; none was tried here |

### 3. Ready skills

| Tool | Licence | What it holds |
|---|---|---|
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) 0.2 | Apache-2.0 | 28 skills in five plugins, among them MuJoCo model checks, fair tests of two controllers, and fitting a model to a real arm. Made for Google's Antigravity, but each skill is a plain folder [10] |
| [OpenAI's Physical Engineering](https://github.com/openai/community-plugins/blob/main/plugins/physical-engineering/README.md), preview | Apache-2.0 | links each simulation result to the files it came from, and shows its failures [11] |
| This wiki's [skills](../../skills/README.md) | Apache-2.0 | `sim-mujoco`, `sim-gazebo`, `sim-to-real`, `cad-drawings-and-checks` |

The first two are compared in [Choose AI tools for robot hardware](../guides/choose-ai-tools-for-robot-hardware.md).

### 4 and 6. Scenes, and tests inside a CAD service

[SR-Platform](https://arxiv.org/abs/2605.14700) turns a sentence into a MuJoCo scene [9]. NVIDIA describes
[agents that prepare a Blender scene](https://developer.nvidia.com/blog/how-to-use-ai-agents-to-prepare-3d-scenes-for-simulation/) for Isaac Sim.
[Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) lets you push a model in a physics scene and gives an early
estimate of where a part may bend or break [16].

## What tests show

### Compared with the real thing

| Simulation | Who and how | Result |
|---|---|---|
| Audio board: 14 ngspice files with 158 limits, and 100 boards with varied parts [1] | Claude, before the order | **Measured.** Noise −116.7 ± 0.3 dBu, simulated −116.7 to −115.3. Gain range 38.8 dB, simulated 38.8 to 41.3. One supply was 0.08 V outside its limits |
| Towel, barcode and plates [2] | a coding agent, first in simulation, then on a robot | **Made,** with 10 minutes of real trials and no demonstrations (authors) |
| Four-legged robot on a yoga ball [3] | a language model wrote the goals and the random changes for training | **Made** (authors, 2024) |
| A bar held at one end, 100 N at the other | `cad` 0.11.16, run here | **Checked** by hand: it bends 0.572 mm, by hand 0.571; stress 57.7 to 63.3 MPa, by hand 60.0 |

### Simulations that proved less than they seem

| Robot | What happened |
|---|---|
| [OHHO OmniBot](../robots/ohho-omnibot.md) | 15 of 15 drives succeeded, but the simulated base slides without wheel physics and carries a lidar that the real robot does not have |
| [MABEL](../robots/mabel.md) | in the published controller tests, 25 of 346 failed on a clean computer, and the simulator needed packages that nobody had listed |

### Benchmarks

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Finite element code [4] | 17 tasks | the best agent was right at least once in three tries in 96.5 %, but in **all three** in 77.1 %. With a separate tester: 97.6 and 88.8 %. In 28.5 % of the failures, the agent's own test had the same mistake as its code |
| ALL-FEM [5] | 39 problems | 71.79 % right |
| FEABench [6] | problems in COMSOL | 88 % of the commands ran; running is not yet right (2025) |
| CADAgentBench [7] | design a part that carries a load | agents pass the checks they can see, then fail the judge's hidden ones |
| EDA Bench [8] | boards judged by circuit simulation | 4.58 %: a clean board file often does not work as a circuit |

### What they agree on

1. **Running is not right.** A simulation that ends without an error may still answer the wrong question.
2. **One try is luck.** Let the agent do it again from the start, and compare.
3. **Its own test shares its own mistake.** Give the test to somebody else, with the question and not the answer.
4. **Narrow questions with real numbers work.** The audio board had 158 limits, each one a number.

## Step by step

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Question | turns it into one number to compare | ask one thing: "does it tip when it brakes at 1 m/s²?" | the answer can be yes or no |
| 2. Numbers | takes masses, sizes and values from the CAD or the schematic | mark every guess as a guess | nothing was typed twice |
| 3. By hand | works out the simplest case on paper | check that sum | you know roughly what to expect |
| 4. Limits | writes them into the test before the first run | agree to them | they are in the file |
| 5. Small model | builds the simplest version and runs it | compare with step 3 | they agree, or you know why not |
| 6. A planted fault | swaps two motors, or doubles a mass | see that the test fails | the test can fail |
| 7. Doubt | halves the time step or the mesh; varies the parts and the friction | look at how far the answer moves | it moves less than your margin |
| 8. Second tester | another agent gets the question, the numbers and the script | judge its findings | each is fixed or answered |
| 9. Reality | writes the measuring plan | build, measure, and put the difference back into the model | the next prediction is better |

**Rules to give the agent**

- It may not move a limit to pass.
- It says for every number: measured, from a datasheet, computed or assumed.
- It never drives a real robot from a simulation session.
- It reports what the model leaves out.

## Masses in published robot models

Look at the masses before you trust any simulation of tipping or lifting.

| Robot | Its model weighs | The robot |
|---|---|---|
| [LeKiwi](../robots/lekiwi.md) | 17.3 kg, because most parts have the density of steel | about 2.3 to 2.9 kg, estimated |
| [AlohaMini2](../robots/alohamini.md) | 75.5 kg, because six links each repeat a 10.1 kg base | about 12.4 kg without the copies |
| [XLeRobot 0.4](../robots/xlerobot.md) | 13.8 kg, 10 of them a placeholder; another model says 79 kg | not published |
| [AhaRobot](../robots/aharobot.md) | 21.9 kg | 51 kg in the paper |
| [OpenAMRobot](../robots/openamrobot.md), base | 6.7 kg, left from an older export | "under 120 kg gross" for the whole robot |
| [AM-ARM200](../robots/am-arm200.md) | 2.54 kg, half of it a camera | not published |

A good example is [Nori A3](../robots/nori-a3.md): since December 2026 its parts are weighed, and they add up to the whole robot.

## Faults to look for

| Look for | What happens |
|---|---|
| wrong masses | see the table above |
| hollow parts | a tray or a gripper closes up, because each shape is wrapped in a tight skin. Split it, and test that something still falls in |
| wheels that slide | a robot that drives without wheel physics proves nothing about its wheels |
| degrees and radians, metres and millimetres | the model loads, and moves in a strange way |
| two motors swapped | plant this fault once, and see that a test finds it |
| a sensor the real robot lacks | navigation works only in simulation |
| perfect parts | real resistors, printed holes and floors vary: run a hundred versions |
| a test that cannot fail | it proves nothing |

The wiki's [MuJoCo traps](../../skills/sim-mujoco/references/traps.md) and [sim-to-real skill](../../skills/sim-to-real/SKILL.md) go further.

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
3. [DrEureka, abstract](https://arxiv.org/abs/2406.01967), accessed 2026-12-23
4. [Scientific Coding with LLMs: Evidence from Finite Element Analysis, abstract](https://arxiv.org/abs/2611.21176), accessed 2026-12-23
5. [ALL-FEM, abstract](https://arxiv.org/abs/2603.21011), accessed 2026-12-23
6. [FEABench, abstract](https://arxiv.org/abs/2504.06260), accessed 2026-12-23
7. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
8. [EDA Bench (ICML 2026), abstract](https://icml.cc/virtual/2026/77908), accessed 2026-12-23
9. [SR-Platform, abstract](https://arxiv.org/abs/2605.14700), accessed 2026-12-23
10. [Google DeepMind: robotics plugins 0.2.0 at d4a1de7](https://github.com/google-deepmind/robotics-antigravity-plugin), accessed 2026-12-23
11. [OpenAI: Physical Engineering 0.5.0-preview.3 at a90599f](https://github.com/openai/community-plugins), accessed 2026-12-23
12. [NVIDIA: Isaac Sim MCP server](https://docs.isaacsim.omniverse.nvidia.com/6.3.0/development_tools/isaac_sim_mcp.html), accessed 2026-12-23
13. [ROS-MCP-Server README (3.1.2)](https://github.com/robotmcp/ros-mcp-server), accessed 2026-12-23
14. [Wokwi: MCP support](https://docs.wokwi.com/wokwi-ci/mcp-support), accessed 2026-12-23
15. [text-to-cad: the stress-check skill](https://github.com/earthtojake/text-to-cad/tree/main/skills/fea), accessed 2026-12-23
16. [Anthropic: Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds), accessed 2026-12-23
