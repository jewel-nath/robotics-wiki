# Robotics Wiki

> **The open-source LLM wiki for robotics and physical AI agents.**

Every robotics developer re-researches the same things: which open robot to copy, what it costs,
which motor, which MCU, which simulator. Robotics Wiki does that research once, carefully, in a
form AI agents can read, and pairs it with the skills and tool setups that let an agent help you
build your own robot: planning, mechanical design, electronics, firmware, ROS 2, simulation, robot
learning, and the videos that explain it.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

## Status

**Being redesigned (November 2026).** The structure, templates, source registry, scripts and
commands are done (Phases 0 and 1). The [Robot Atlas](wiki/robots/README.md) has 103 robots:
21 full profiles and 82 short cards (Phase 3, and the studies of private builds). Phase 4 covered ROS 2, simulation,
perception, navigation, manipulation, operations and learning: 93 [tool](wiki/tools/README.md),
[software](wiki/software/README.md) and [learning](wiki/learning/README.md) pages, guides to
[choosing a middleware](wiki/guides/choose-a-ros2-middleware.md),
[a simulator](wiki/guides/choose-a-simulator.md),
[a SLAM system](wiki/guides/choose-a-slam-system.md),
[a Nav2 planner and controller](wiki/guides/choose-a-nav2-planner-and-controller.md),
[an arm motion planner](wiki/guides/choose-an-arm-motion-planner.md),
[a deployment method](wiki/guides/choose-a-deployment-method.md) and
[a robot learning policy](wiki/guides/choose-a-robot-learning-policy.md), and twenty
[skills](skills/). Phase 5 ([plan](docs/plan.md#phase-5-plan)) covers firmware, parts,
control, CAD, PCB and CAD-to-sim; its firmware batch added 12 software and tool pages, the
first six [part pages](wiki/parts/README.md), a guide to
[choosing an MCU and firmware stack](wiki/guides/choose-an-mcu-and-firmware-stack.md) and
three firmware skills. [Design with AI](wiki/design-with-ai/README.md) compares every way to do a design
job with an AI agent: [circuit boards](wiki/design-with-ai/circuit-boards.md),
[3D models](wiki/design-with-ai/3d-models.md), [2D drawings](wiki/design-with-ai/2d-drawings.md) and
[simulation](wiki/design-with-ai/simulation.md). A guide compares the
[AI companies' own tools for robot hardware](wiki/guides/choose-ai-tools-for-robot-hardware.md). [Application pages](wiki/applications/README.md) survey the problems,
products, gaps and project ideas in eight areas, from
[agriculture](wiki/applications/agriculture.md) and [defense](wiki/applications/defense.md) to
health, disaster and water, cities, industry, the home and
[desktop pets](wiki/applications/desktop-pets.md). Content arrives phase by phase; the [roadmap](docs/plan.md#12-roadmap) says in what order. The rest of the
previous skill library is kept in [legacy/](legacy/) until it is re-filed.

## What it will hold

| Part | What | Where |
|---|---|---|
| Robot Atlas | A researched profile of every notable open-source robot: specs, how it works, uses, cost, build effort, what to reuse | [wiki/robots/](wiki/robots/) |
| Parts and tools | Actuators, MCUs, drivers, sensors, compute, power; CAD, EDA, simulators, ROS 2 | [wiki/](wiki/) |
| Design with AI | Every way to make a circuit board, a 3D model, a drawing or a simulation with an AI agent, compared, with the steps and the faults to look for | [wiki/design-with-ai/](wiki/design-with-ai/) |
| Knowledge | Software, robot learning, concepts, decision guides, application areas | [wiki/](wiki/) |
| Skills and MCP | How an agent does the work, and the MCP servers that let it drive the tools | [skills/](skills/), [mcp/](mcp/) |
| Playbooks | Idea → requirements → design → build → simulation → bringup → learning | [playbooks/](playbooks/) |
| Video studio | Turning robots, concepts, CAD and tutorials into narrated videos | [docs/plan.md](docs/plan.md#10-video-track) |

Everything taken from outside is recorded in the [source registry](sources/README.md), with its
version and condition.

## Use it

```bash
git clone https://github.com/jewel-nath/robotics-wiki.git
```

Open it in Claude Code (or any agent that reads `AGENTS.md`) and brainstorm. Your robot is its own
git repo, so your work stays yours while the wiki stays the shared brain. Keep it where it suits you:

- **inside the wiki**, in [projects/](projects/README.md);
- **with the wiki inside it**: clone the wiki into your project's folder;
- **beside it**, both in one workspace folder.

A project made from the template finds the wiki in all three, and helps you
[give back](CONTRIBUTING.md) what you learn while you build.

## For agents and contributors

- [AGENTS.md](AGENTS.md) — how the repo works and where everything goes
- [docs/plan.md](docs/plan.md) — the design and roadmap
- [docs/frontmatter.md](docs/frontmatter.md) — page fields
- [templates/](templates/) — page, skill and project templates
- [CONTRIBUTING.md](CONTRIBUTING.md)

## License

[Apache License 2.0](LICENSE). Credits for adapted material are in [NOTICE](NOTICE).
