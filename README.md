# Robotics Wiki

> **The open wiki for building robots with AI.**

Everybody who builds a robot looks up the same things: which open robot to copy, what it costs, which motor, which board, which
simulator. This wiki does that work once, with a source behind every number, and writes it so that people and AI agents can both
use it. Beside the pages are skills: steps that let an agent help you with CAD, circuit boards, firmware, ROS 2, simulation and
robot learning.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

## What is in it

<!-- index:start -->
| Part | Holds | What you find |
|---|---|---|
| [Robots](wiki/robots/README.md) | 103 robots | what each one is, how it works and moves, what it costs, what to copy from it |
| [Design with AI](wiki/design-with-ai/README.md) | 4 jobs | every way to make a circuit board, a 3D model, a drawing or a simulation with an AI agent, compared, with the steps and the faults to look for |
| [Guides](wiki/guides/README.md) | 12 guides | which arm, microcontroller, simulator, SLAM system, planner or policy to take, and why |
| [Tools](wiki/tools/README.md), [software](wiki/software/README.md), [learning](wiki/learning/README.md) | 105 pages | simulators, ROS 2 packages, firmware, libraries, policies, models and datasets |
| [Parts](wiki/parts/README.md) | 6 pages | microcontrollers so far; motors, sensors and power come next |
| [Applications](wiki/applications/README.md) | 8 areas | problems, products, gaps and project ideas, from farming to desk pets |
| [Skills](skills/README.md) | 36 skills | steps an agent follows, many of them with tested scripts |
| [Connections](mcp/README.md) | FreeCAD, KiCad | how to let an agent work in the real program |
<!-- index:end -->

A page says how sure it is: `built` means that somebody built or ran it, `researched` that it was read in the repository, the
documents or the paper, and `vendor-claim` that only the maker says so. Every page has the date when it was last checked.

## Use it

```bash
git clone https://github.com/jewel-nath/robotics-wiki.git
```

Open the folder in Claude Code, Codex or any other agent that reads `AGENTS.md`, and ask. For example:

- "Which open two-armed robots cost less than $2,000 in parts, and how do they move?"
- "Which AI tool should I use to design my circuit board?"
- "Make a drawing of this STEP file for a workshop."

Your own robot is a git repository of its own, so your work stays yours. Keep it inside the wiki, around it or beside it:
[projects/](projects/README.md) explains the three.

## Give back

A part's real price, a tool's trap and its fix, a robot that deserves a page: the best contributions come from people who are building.
[CONTRIBUTING.md](CONTRIBUTING.md) shows how, and [the plan](docs/plan.md) says what comes next. Everything taken from outside is
recorded in the [source registry](sources/README.md).

## Licence

[Apache License 2.0](LICENSE). Credits for adapted material are in [NOTICE](NOTICE).
