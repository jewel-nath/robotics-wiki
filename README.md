# Robotics Wiki

> **The open wiki for building robots with AI.**

Everybody who builds a robot looks up the same things: which open robot to copy, what it costs, which motor, which board, which
simulator. This wiki does that work once, with a source behind every number, and writes it so that people and AI agents can both
use it. Beside the pages are skills: steps that let an agent help you with CAD, circuit boards, firmware, ROS 2, simulation and
robot learning.

**Read it on the web: [jewel-nath.github.io/robotics-wiki](https://jewel-nath.github.io/robotics-wiki/).** The same pages, with a
search and a slider that shows which robots you can build for your money.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

## What is in it

<!-- index:start -->
| Section | Holds | What you find |
|---|---|---|
| [Robots](wiki/robots/README.md) | 120 robots | what each one is, how it works and moves, what it costs, what to copy from it |
| [Build with AI](wiki/build-with-ai/README.md) | 6 jobs, 98 AI tools | every way to do PCB design, 3D CAD, 2D drawings, simulation, firmware and robot software with an AI agent, compared, with the steps and the faults to look for; and a toolbox of MCP servers, skill sets, plugins and AI apps |
| [Guides](wiki/guides/README.md) | 32 guides | which arm, base, motor, lidar, computer, simulator, SLAM system, planner or policy to take, and why; how to size the power; what a board of your own costs; how a robot gets a voice or a server; licences; from CAD to a robot model; what a robot must meet before it is sold; and what to check when something goes wrong |
| [Components](wiki/components/README.md) | 64 pages, 420 models | motors, drivers, sensors, computers, microcontrollers, power, CAN and radio, screens and sound, wheels and frames: figures, traps, today's price, and the robots that use each |
| [Lab Tools](wiki/lab-tools/README.md) | 40 tools, 92 models | what stays on the bench: tools to measure, solder, wire, print and test, a cheap and a better one of each with today's price, and sets that say what a job needs |
| [Software](wiki/software/README.md) | 86 pages | tools and libraries: CAD, circuit board and slicing programs, simulators, ROS 2 packages, perception, navigation, manipulation and firmware |
| [Robot Learning](wiki/robot-learning/README.md) | 49 pages | policies, models, datasets, frameworks and benchmarks |
| [Education](wiki/education/README.md) | 73 courses in 10 stages | how to learn robotics step by step, from the first program to a robot that learns: what to know, which course to take, what to build at each stage, and which mathematics you need for it; with a way through it for a pupil, a programmer, an engineer and somebody who builds with an AI agent |
| [Concepts](wiki/concepts/README.md) | 16 concepts | how things work, with formula, example and a calculator for your own numbers: drive motors, arm joints, gears, motor heat, batteries, wire and fuse, PID, wheels and odometry, quaternions, inverse kinematics, tipping, Kalman filter, bus speed, cameras, delay |
| [Papers](wiki/papers/README.md) | 120 papers | ideas worth borrowing from research, each in one sentence, with when to use it, what to watch out for, and whether its code and drawings may be used |
| [Applications](wiki/applications/README.md) | 9 areas | problems, products, gaps and project ideas, from farming to schools |
| [Playbooks](playbooks/README.md) | 12 stages | the path from an idea to a working robot |
| [Skills](skills/README.md) | 39 skills | steps an agent follows, many of them with tested scripts |
| [Connections](mcp/README.md) | FreeCAD, KiCad | how to let an agent work in the real program |
<!-- index:end -->

A page says how sure it is: `built` means that somebody built or ran it, `researched` that it was read in the repository, the
documents or the paper, and `vendor-claim` that only the maker says so. Every page has the date when it was last checked.

## Use it

**In your own project,** install it as a plugin. It brings the skills and every page of the wiki, runs no program by itself and
connects to nothing. In Claude Code, from your robot's folder:

```bash
claude plugin marketplace add jewel-nath/robotics-wiki
```

```bash
claude plugin install robotics-wiki@robotics-wiki --scope project
```

In Codex:

```bash
codex plugin marketplace add jewel-nath/robotics-wiki
```

```bash
codex plugin add robotics-wiki@robotics-wiki
```

Then ask as you would ask a colleague:

- "Which open two-armed robots cost less than $2,000 in parts, and how do they move?"
- "Which AI tool should I use to design my circuit board?"
- "My KiCad board passes DRC. What else has to be true before I order it?"

| Good to know | How it is |
|---|---|
| Permission | The first time, Claude asks to read the plugin's folder. Allow it for the session |
| Cost | The names of the skills take about 4,000 tokens of every session, so install it for the robot's project and not for everything |
| The wiki is on your computer already | Add its folder in place of the address: `claude plugin marketplace add ./robotics-wiki`. Claude Code then reads the skills from the folder itself: a change or a `git pull` is there in the next session, with no update to run. For several projects in one folder: [two small files](projects/README.md#all-the-skills-in-one-workspace) |
| Programs | A skill works with a program, such as FreeCAD, KiCad or MuJoCo. [Which skill needs what](skills/README.md#set-up), and how to check it |
| In a team | Each person runs the lines once, on their own computer. The second line also writes the plugin into the project's settings |
| Update in Claude Code | `claude plugin marketplace update robotics-wiki`, then `claude plugin update robotics-wiki@robotics-wiki` |
| Update in Codex | `codex plugin marketplace upgrade robotics-wiki`, then the `add` line again |

**Or open the wiki itself** in any agent that reads `AGENTS.md`:

```bash
git clone https://github.com/jewel-nath/robotics-wiki.git
```

Your own robot is a git repository of its own, so your work stays yours. Keep it inside the wiki, around it or beside it:
[projects/](projects/README.md) explains the three.

## Give back

A part's real price, a tool's trap and its fix, a robot that deserves a page: the best contributions come from people who are building.
[CONTRIBUTING.md](CONTRIBUTING.md) shows how, and [the plan](docs/plan.md) says what comes next. Everything taken from outside is
recorded in the [source registry](sources/README.md).

## Licence

[Apache License 2.0](LICENSE). Credits for adapted material are in [NOTICE](NOTICE).
