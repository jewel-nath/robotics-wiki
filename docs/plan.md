# Robotics Wiki: the plan

What this wiki is for, what comes next, and why things are as they are. **Two minutes take you through the roadmap; the rest is there to look things
up.** How to use the wiki stands in the [README](../README.md), how to change it in [AGENTS.md](../AGENTS.md). The long plan of November and December 2026, with every phase and list, is in Git: `git show 5193158:docs/plan.md`.

**State on 2026-12-25:** all that was planned so far is written, on the branch `restructure`. The website still shows the state of `main`.

## What it is for

Everybody who builds a robot looks up the same things: which robot to copy, which motor, which board, which simulator, what it costs. This wiki
does that work once, carefully, and pairs it with skills that let an AI agent help. It is for:

- **builders,** from the first soldering iron to a robot that learns;
- **AI agents** that work with them, which read the same files;
- **makers of open robots and parts,** whose work is shown well, with a link to them.

## Its parts

| Group in the website's bar | Holds |
|---|---|
| Robots | [Robots](../wiki/robots/README.md), [Applications](../wiki/applications/README.md) |
| Hardware | [Components](../wiki/components/README.md), [Lab Tools](../wiki/lab-tools/README.md) |
| Build with AI | [the jobs and the AI toolbox](../wiki/build-with-ai/README.md), [Skills](../skills/README.md), [Connections](../mcp/README.md) |
| Software | [Software](../wiki/software/README.md), [Robot Learning](../wiki/robot-learning/README.md) |
| Learn | [Education](../wiki/education/README.md), [Concepts](../wiki/concepts/README.md), [Papers](../wiki/papers/README.md), [Guides](../wiki/guides/README.md), [Playbooks](../playbooks/README.md) |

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
| 1 | **Run the [AI test](../tools/ai-test/README.md) as a whole.** It has 38 questions now, and its last full runs had 20 | two runs each with a small model of both companies stand in its table, and what they could not find is mended. Codex has also answered once from the installed plugin, which nobody has tried |
| 2 | **Publish the branch,** on the owner's word | the website shows it, and old addresses lead to the new pages |
| 3 | **Close the small gaps** that the playbooks showed, [listed below](#small-gaps) | each has its row, page or answer, or the reason why not |
| 4 | **Build the example robot** of the [playbooks](../playbooks/README.md), or another one by them. Nobody has yet, and 25 of 39 skills were only read together, not run | its measured numbers stand beside the computed ones, and the skills it used say `built` |
| 5 | **Four skills that others name already:** `fw-motor-control`, `fw-peripherals`, `fw-drivers`, `control-systems` | each was run on a real board, and no skill says "later" |
| 6 | **Parts that work together,** a guide each for a desk arm, a small driving robot and a small walking one, from what the robots here use | a beginner can order one list without choosing |
| 7 | **The 23 pages that wait** in the [notes on lists](../sources/README.md#triage-notes): helpers for KiCad and FreeCAD, solvers for control, three motor controllers, exporters | each is a page or a row, or is refused with its reason. Several may be a line on a page that stands |
| 8 | **Films,** by [the plan for videos](../sources/awesome-claude-video-skills.md#the-plan-for-videos) | the first film on PID is made and measured |

**Again and again,** when somebody asks for it: the [check of the sources](../sources/README.md#checking-sources) each week, and prices older than
90 days with `uv run tools/lint.py --old-prices`.

## Small gaps

- **No row in the components** for a relay with a 12 V coil, a start button for it, and a diode for a coil or motor. The [electronics playbook](../playbooks/electronics.md) needs all three for its red button.
- **Waveshare's General Driver:** its row does not say the current of each motor output, what works on USB alone, and whether it measures the battery.
- **linorobot2:** does its firmware stop the motors when no command comes? Its [page](../wiki/software/navigation/linorobot2.md) does not say. Until somebody
  has read the code, test it yourself with the wheels in the air.
- **Cameras in a home:** no page on privacy: what a robot may record, where it goes, who must be asked.
- **Recordings of a driving robot:** the [script](../skills/learn-robot-learning/references/ros2.md) that makes a LeRobot dataset is for joints. For a base it has one line of advice.
- **35 of 396 components have no price,** mostly because none in dollars could be read.
- **Two pages promised:** ESP-SR and RoboEyes, for robots with a voice and a face.

**Old texts for step 5 of the roadmap:** the first version of this repository had long texts on the subjects of those four skills and on MuJoCo: `git show 099fb17:legacy/skills/control-systems/SKILL.md`,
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

## Open questions

- **Films:** English, Bangla or both? No voice that runs on one's own computer was found for Bangla.
- **GitHub token** for the weekly check: whose account? Without one it stops after 60 calls an hour and goes on next time.
- **What only the owner can do:** [three things from the education plan](robotics-wiki-education-and-papers.md#11-what-waits-for-the-owner), and from the
  [website's checks](robotics-wiki-website-redesign.md#10-checks) a look in Firefox and Safari, and at the 3D robots on a real phone.
