# Robotics Wiki: the plan

What this wiki is for, what comes next, and why things are as they are. **Two minutes take you through the roadmap; the rest is there to look things
up.** How to use the wiki stands in the [README](../README.md), how to change it in [AGENTS.md](../AGENTS.md). The long plan of November and December 2026, with every phase and list, is in Git: `git show 5193158:docs/plan.md`.

**State on 2026-12-25:** all that was planned so far is written, and the website shows it. New work goes to the branch `restructure` first; a push to `main` publishes it, on the owner's word.

## What it is for

Everybody who builds a robot looks up the same things: which robot to copy, which motor, which board, which simulator, what it costs. This wiki
does that work once, carefully, and pairs it with skills that let an AI agent help. It is for:

- **builders,** from the first soldering iron to a robot that learns;
- **AI agents** that work with them, which read the same files;
- **makers of open robots and parts,** whose work is shown well, with a link to them.

## Its parts

| Group in the website's bar | Holds |
|---|---|
| Robots | [Robots](../wiki/robots/README.md) |
| Hardware | [Components](../wiki/components/README.md), [Lab Tools](../wiki/lab-tools/README.md) |
| Build with AI | [the jobs and the AI toolbox](../wiki/build-with-ai/README.md), [Skills](../skills/README.md), [Connections](../mcp/README.md) |
| Software | [Software](../wiki/software/README.md), [Robot Learning](../wiki/robot-learning/README.md) |
| Learn | [Education](../wiki/education/README.md), [Concepts](../wiki/concepts/README.md), [Papers](../wiki/papers/README.md), [Guides](../wiki/guides/README.md), [Playbooks](../playbooks/README.md), [Applications](../wiki/applications/README.md) |

Behind them: [sources](../sources/README.md), which records everything taken from outside, [tools](../tools/README.md), the scripts and tests, and
[templates](../templates/README.md), which say where a new thing goes. A robot itself has [a repository of its own](../projects/README.md).

## Principles

- **Choose, do not collect.** One question decides: would a builder or an agent do something better because of it?
- **Right beats much.** A source, a date and a word for how sure it is stand behind every fact. A gap is said, never filled with a guess.
- **One thing, one place.** A price, a fact or a rule stands once; lists are made from it by script.
- **Our own words, and a link.** Other people's files stay where they are, under their licence.
- **Prefer what an agent can drive by script** to what only a mouse can.
- **Nothing private,** and nothing that says "safe" where only a margin was computed.

## What is done

| When | What |
|---|---|
| 12 to 27 November | the structure, the scripts and the first lists read; robots, software, robot learning; the skills for ROS 2 and firmware |
| 23 December | the plugin for Claude Code and Codex, the website, the AI test; the skills for CAD, circuit boards and MuJoCo |
| 24 and 25 December | new names and groups, components, lab tools, AI toolbox, design programs ([restructure](robotics-wiki-restructure.md)); pictures, filters and 3D ([website](robotics-wiki-website-redesign.md)); courses, papers, concepts with calculators, faults, playbooks ([education and papers](robotics-wiki-education-and-papers.md)) |

## Roadmap

In this order. One step at a time, each with the checks of `AGENTS.md` and one commit.

| # | Step | Done when |
|---|---|---|
| 1 | **Run the [AI test](../tools/ai-test/README.md) as a whole.** **Done on 2026-12-25,** with 40 questions | two runs each with a small model of both companies stand in its table, and what they could not find is mended. Codex has also answered once from the installed plugin |
| 2 | **Close the small gaps** that the playbooks showed. **Done on 2026-12-25;** what is still open is [listed below](#small-gaps) with the reason | each has its row, page or answer, or the reason why not |
| 3 | **Build the example robot** of the [playbooks](../playbooks/README.md), or another one by them, such as one of the three lists of step 5. Nobody has yet, and 25 of 39 skills were only read together, not run | its measured numbers stand beside the computed ones, and the skills it used say `built` |
| 4 | **Four skills that others name already:** `fw-motor-control`, `fw-peripherals`, `fw-drivers`, `control-systems` | each was run on a real board, and no skill says "later" |
| 5 | **Parts that work together,** a guide each for [a desk arm](../wiki/guides/parts-for-a-desk-arm.md), [a small driving robot](../wiki/guides/parts-for-a-small-driving-robot.md) and [a small walking one](../wiki/guides/parts-for-a-small-walking-robot.md), from what the robots here use. **Done on 2026-12-25,** from data sheets, drawings and programs; nobody of this wiki has built one of the three | a beginner can order one list without choosing |
| 6 | **The 23 pages that wait** in the [notes on lists](../sources/README.md#triage-notes): helpers for KiCad and FreeCAD, solvers for control, three motor controllers, exporters. **Done on 2026-12-25:** three pages, on [CasADi](../wiki/software/manipulation/casadi.md), [moteus](../wiki/components/motor-drivers/mjbots-moteus.md) and [VESC](../wiki/components/motor-drivers/vesc.md); one refused; the others are lines on pages that stand, most of them run on KiCad 10 or FreeCAD 26.3 | each is a page or a row, or is refused with its reason. Several may be a line on a page that stands |
| 7 | **Films,** by [the plan for videos](../sources/awesome-claude-video-skills.md#the-plan-for-videos). **The first film was made and measured on 2026-12-25** ([what it showed](../sources/benchmarks/pid-60s/run.md#what-the-first-run-showed)) | the first film on PID is made and measured |

**Again and again,** when somebody asks for it: the [check of the sources](../sources/README.md#checking-sources) each week, and prices older than
90 days with `uv run tools/lint.py --old-prices`.

## Small gaps

- **A policy that drives:** the [script](../skills/learn-robot-learning/references/ros2.md) makes a dataset from a driving base now, checked with made recordings. The node that runs a policy on the robot still sends joint positions only, and no real robot's recording went through the script.
- **21 of 426 components have no price.** Fourteen got one on 2026-12-25. The note of each row that is left says why: no longer sold, made to a drawing, sold in euros only, or a shop that refuses to be read by a script.

**Old texts for step 4 of the roadmap:** the first version of this repository had long texts on the subjects of those four skills and on MuJoCo: `git show 099fb17:legacy/skills/control-systems/SKILL.md`,
and beside it `realtime-motor-control`, `gpio-i2c-spi`, `sensor-actuator-drivers`, `mujoco`. Nobody checked them, so take ideas from them and copy nothing.

## Decisions

Those that still hold and that the wiki itself does not explain. The other plans have their own:
[restructure](robotics-wiki-restructure.md#decisions-made-on-the-way), [website](robotics-wiki-website-redesign.md#decisions-made-on-the-way),
[education and papers](robotics-wiki-education-and-papers.md#10-decisions-made-on-the-way).

| Date | Decision | Why |
|---|---|---|
| 2026-11-12 | A robot is a repository of its own, and `projects/` is ignored by Git. No submodules | a submodule would put private addresses into a public wiki |
| 2026-11-12 | FreeCAD, KiCad, MuJoCo, ROS 2 and, since 19 November, Gazebo are first-class: with skills and a tested set-up. Other design programs have a page only | an agent can drive these by script, and they are free |
| 2026-11-17 | Scripts run with `uv run` and name what they need in their own head | nothing to install but uv |
| 2026-11-17 | A robot has no entry in the source registry | its page's header is its baseline already |
| 2026-11-18 | ROS 2 pages come from the official documents, and skills are written for Jazzy | the list "awesome-ros2" is gone; Jazzy is supported until May 2029 |
| 2026-11-19 | No film may depend on Remotion | a company of four or more people must pay for it |
| 2026-11-29 | Applications take local numbers first, those of Bangladesh, then of similar countries. Defense is non-lethal only | an idea needs a user whom the builder can reach; no weapons, no targeting |
| 2026-12-14 | The name is Robotics Wiki, with no company in it, always beside the line "The open wiki for building robots with AI" | it says what it is; "Vault" sounded private |
| 2026-12-14 | A project may lie inside the wiki, around it or beside it, and finds it by one lookup | a fixed path breaks when a folder moves |
| 2026-12-14 | Contributions come from projects through `/promote`, on a branch, without the project's name | what helps others comes back, and nothing private does |
| 2026-12-23 | The whole repository is the plugin, without a version number, MCP server or hook | skills link to pages, so both must be there; every push is an update; nothing runs unasked |
| 2026-12-23 | The website is made by one script of our own, without a framework | the pages are plain Markdown, and a framework brings its own updates |
| 2026-12-23 | Plain Markdown with ordinary links, no Obsidian vault | `[[links]]` do not work on GitHub, and Obsidian opens the folder as it is |
| 2026-12-23 | No `llms.txt`; each page is served as Markdown too | [97 % of such files got no request in a month](https://ahrefs.com/blog/llmstxt-study/) (read 2026-12-23) |
| 2026-12-24 | A cloud service gets a row in a guide, and in the AI toolbox when it is made for agents, but no page | its price changes often, and the question is "which way" |
| 2026-12-24 | Nothing checks or updates by itself | it would use up tokens unseen, and a person decides |
| 2026-12-26 | The website has an address of its own, `robotics-wiki.jewelnath.dev`, and counts how often a page is opened, with GoatCounter | links hold wherever the pages are hosted, and one sees which pages help. No cookie, no name, no script from another server |

## Open questions

- **Films:** English, Bangla or both? [Three Bangla voices](../wiki/robot-learning/models/piper-tts.md#bangla) that run on one's own computer were found on 2026-12-29. A native speaker has to judge whether one is good enough.
- **GitHub token** for the weekly check: whose account? Without one it stops after 60 calls an hour and goes on next time.
- **What only the owner can do:** [two things from the education plan](robotics-wiki-education-and-papers.md#11-what-waits-for-the-owner), and from the
  [website's checks](robotics-wiki-website-redesign.md#10-checks) a look in Firefox and Safari, and at the 3D robots on a real phone.
