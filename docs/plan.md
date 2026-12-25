# Robotics Wiki — Plan

Status: **Phases 0 and 1 done, 2026-11-17; Phase 2 deferred; Phase 3 done, 2026-11-18; Phase 4
done, 2026-11-25; Phase 5 under way since 2026-11-26.** This plan replaces the old "Agentic
Robotics" layout. Phase 0 built the structure, templates, frontmatter and source registry;
Phase 1 built the scripts and commands that keep them consistent; Phase 3 wrote the Robot
Atlas's 79 pages (17 profiles, 62 cards). Phase 4 triaged its lists and wrote all seven batches:
ROS 2 core and tooling, simulation, perception and SLAM, navigation, manipulation, operations
and architecture, and learning ([progress](#phase-4-plan)). The [Phase 5 plan](#phase-5-plan)
covers firmware, parts, control, CAD, PCB and CAD-to-sim; its triage and firmware batch are
done. The [roadmap](#12-roadmap) says what comes after.

## Contents

1. [Vision](#1-vision)
2. [Principles](#2-principles)
3. [The six parts](#3-the-six-parts)
4. [Repository layout](#4-repository-layout)
5. [Projects](#5-projects)
6. [Robot Atlas](#6-robot-atlas)
7. [Tool support tiers](#7-tool-support-tiers)
8. [Curation rules](#8-curation-rules)
9. [Source registry](#9-source-registry)
10. [Video track](#10-video-track)
11. [Migration](#11-migration)
12. [Roadmap](#12-roadmap)
13. [Decisions](#13-decisions)
14. [Open questions](#14-open-questions)

---

## 1. Vision

**Robotics Wiki is the open-source LLM wiki for robotics and physical AI agents.**

Every robotics developer re-researches the same things: which open robot to copy, what it costs, which
motor, which MCU, which simulator. Robotics Wiki does that research once, carefully, in a form AI
agents can read, and pairs it with the skills and tools that let an agent help you build your own
robot: planning, mechanical design (skeleton, CAD, 3D printing), electronics (schematic, PCB),
firmware, ROS 2, simulation, robot learning, and the videos that explain it all.

Clone it, open it in Claude Code (or any agent that reads Markdown), and brainstorm. Your robot lives
in its own project repo, inside the wiki, around it or beside it. **Shared knowledge stays in the
wiki; project-specific work stays in the project;** what a project learns that helps others comes
back to the wiki.

## 2. Principles

- **Curate, don't mirror.** Sources such as the awesome lists are raw material. Only what helps a
  builder gets in; everything else is one line in the index or a Rejected entry.
- **Accuracy beats volume.** An agent trusts what it reads. Every claim has a source, an evidence
  label and a date.
- **Write our own words, link the files.** Profiles summarise facts in our words; other people's CAD,
  meshes and firmware stay at their source, under their licence.
- **Agents work best in code.** Prefer tools an agent can drive by script (FreeCAD Python, KiCad with
  an MCP server, MuJoCo) over GUI-only or cloud tools.
- **Everything is traceable.** Every outside skill, tool or resource we take is registered with its
  version, so we can see its present condition and measure whether a new version is better.
- **Generated, not hand-kept.** Index tables, comparison tables, the toolkit page and NOTICE credits
  are generated from frontmatter and the registry, so they cannot drift.

## 3. The six parts

| Part | What it holds | Lives in |
|---|---|---|
| **Robot Atlas** | A research profile of every notable open-source robot: specs, how it works, uses, cost, build effort, what to reuse. Commercial robots as reference benchmarks | `wiki/robots/` |
| **Parts and tools** | Profiles of actuators, MCUs, drivers, sensors, compute, power, materials; the engineering tools. Linked both ways: a motor page lists every robot that uses it | `wiki/parts/`, `wiki/tools/` |
| **Knowledge** | Software and libraries, learning (policies, foundation models, datasets), concepts, decision guides, application areas (existing products, gaps and project ideas) | `wiki/software/`, `wiki/learning/`, `wiki/concepts/`, `wiki/guides/`, `wiki/applications/` |
| **Skills and MCP** | How the agent does the work, and the MCP servers that let it drive the tools | `skills/`, `mcp/` |
| **Playbooks** | Idea → requirements → mechanical → electronics → firmware → software → simulation → bringup → learning, with a checklist per stage | `playbooks/` |
| **Video studio** | Skills and tools that turn Atlas profiles, concepts, CAD and tutorials into narrated videos | `skills/video-*`, `wiki/tools/video/` |

Your own robots sit beside these in `projects/` (see [Projects](#5-projects)). What they learn flows
back into the Atlas, and once a project is public it gets its own profile with `evidence: built`.

## 4. Repository layout

```
robotics-wiki/
├── CLAUDE.md                ← agent entry: how to navigate, ingest, query, lint, commit
├── AGENTS.md                ← the same for Cursor, Codex and other agents
├── README.md
├── .claude-plugin/, .agents/, plugin.json   ← the same folder as a plugin for Claude Code and Codex
├── .mcp.example.json        ← copied to .mcp.json (gitignored, machine-specific paths)
├── wiki/
│   ├── robots/              ← Robot Atlas: one profile per robot + generated index
│   ├── parts/               ← actuators, mcu, drivers, sensors, compute, power, materials
│   ├── tools/               ← freecad, kicad, mujoco, ros2, video/ … (fusion360, easyeda: documented)
│   ├── software/            ← ROS 2 packages, SLAM, planners, libraries, mjlab
│   ├── learning/            ← policies, foundation models, datasets
│   ├── concepts/            ← kinematics, PID, power budget, design-for-print
│   ├── guides/              ← choose-an-actuator, choose-an-MCU, robot cost ranges
│   ├── design-with-ai/      ← circuit boards, 3D models, 2D drawings, simulation: every way with AI, compared
│   └── applications/        ← agriculture, defense: existing products, gaps, project ideas
├── sources/                 ← source registry, triage notes, benchmarks, check reports
├── skills/                  ← flat, prefixed: cad-freecad, pcb-kicad, fw-esp32, sim-mujoco, video-…
├── mcp/                     ← one setup guide per MCP server
├── playbooks/               ← the robot lifecycle and its stage checklists
├── templates/               ← page templates (robot, part, tool, source) and the project scaffold
├── tools/                   ← runnable scripts: calculators, index generator, lint, source checks
├── .claude/                 ← commands, agents, rules for this wiki
├── docs/                    ← this plan and other docs about the wiki itself
└── projects/                ← gitignored; each project is its own git repo
```

Notes:

- **Skills are flat with a category prefix.** That is the layout Claude Code discovers reliably;
  nested category folders are not.
- **The repo is also a plugin** for Claude Code (`.claude-plugin/`) and Codex (`plugin.json`, `.agents/plugins/`), so its skills
  load in any project, with the pages beside them ([how to install](../README.md#use-it)).
- **MCP config is per machine.** `.mcp.json` holds local paths (for example where `copperpour.exe` is),
  so only `.mcp.example.json` and the setup guides in `mcp/` are committed.

## 5. Projects

Each project is its own git repo. It can sit in one of three places, and its agent finds the wiki
in each with one lookup ([projects/README.md](../projects/README.md) is the how-to):

| Setup | Folders | The wiki, seen from the project |
|---|---|---|
| Project inside the wiki | `robotics-wiki/projects/<name>/` | `../..` |
| Wiki inside the project | `<name>/robotics-wiki/` | `./robotics-wiki` |
| Side by side | `<workspace>/robotics-wiki/` and `<workspace>/<name>/` | `../robotics-wiki` |

```
<project>/
├── PROJECT.md               ← the card: goal, stage, stack, wiki pages and skills used, open questions
├── CLAUDE.md                ← project rules and the wiki lookup
├── .claude/skills/          ← skills only this project needs (its paths, params, versions)
└── docs/ cad/ pcb/ firmware/ ros2_ws/ sim/ videos/
```

- **The lookup:** the `wiki:` path in `PROJECT.md` when set, then `./robotics-wiki`,
  `../robotics-wiki` and `../..`. The first folder that holds `wiki/`, `skills/` and an
  `AGENTS.md` starting `# Robotics Wiki — agent guide` is the wiki, so a wrong folder never passes.
- **Neither repo tracks the other:** the wiki ignores `projects/*` except `projects/README.md`, and
  the project template ignores `robotics-wiki/`.
- **The card lives inside the project repo** (`PROJECT.md`), so it is versioned and travels with the
  project. Projects inside the wiki are found by reading `projects/*/PROJECT.md`.
- **No git submodules:** they would put private repo URLs into the public wiki.
- **MCP servers** are configured in the folder you open in your agent ([mcp/README.md](../mcp/README.md)).
- `/new-project <name> [parent folder]` scaffolds a project from `templates/project/`.

**Where a change is committed:**

| Change | Repo |
|---|---|
| A project's CAD, BOM, plans, firmware, decisions, video sources | that project's repo |
| A general lesson: a FreeCAD trap, a motor finding, a cost, a new MCP server, robot research | the wiki |
| Machine-specific tool config | nowhere (gitignored) |

Before any commit, the agent checks which repo each changed file belongs to.

**Contributing from a project.** The project's agent notes general findings under "Lessons to
promote" as it works. `/promote` writes them into the wiki on a `promote/<slug>` branch, with the
project's names removed and the project cited as evidence, and the person opens a pull request
([CONTRIBUTING.md](../CONTRIBUTING.md)).

## 6. Robot Atlas

### Profile frontmatter

Machine-readable, so comparison tables are generated, never hand-edited.

```yaml
type: robot
name:
category: arm            # arm | mobile-base | mobile-manipulator | humanoid | legged | social | gripper
openness: full           # full | partial | software-only | closed-reference
license: {hardware: , software: , docs: }
links: {repo: , docs: , cad: , paper: }
drive: []                # how it moves: differential, omni, swerve, legs …
specs: {arms: , dof: , payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: , mcu: , compute: , sensors: [], ros2: }
cost: {type: bom, usd: , as_of: , source: }   # type: bom | kit | retail
build: {difficulty: , hours: , print_hours: }  # difficulty 1–5
maturity: {last_commit: , stars: , active: }
use_cases: []            # teleop, imitation-learning, education, research …
evidence: researched     # built | researched | vendor-claim
last_verified:
```

### Profile body

1. Summary — what it is, who made it, why it matters
2. Specs
3. How it works — mechanics, actuation, electronics, firmware, software, simulation
4. What it is used for — use cases, projects and papers that used it
5. Cost and BOM
6. Building it — difficulty, printing, tools, time, common failures
7. What is open — CAD format, PCB, firmware, URDF/MJCF, datasets
8. Strengths and limits
9. What to reuse — design ideas worth copying
10. Related robots
11. Sources

### Rules

- Every number has a source and an evidence label: `built`, `researched` or `vendor-claim`.
- Every cost is dated and typed (BOM, kit or retail, in USD). Prices drift fast.
- Robots seen only through datasheets share one note per group, as vendor claims.
- `/compare` answers questions such as "SO-101 vs Koch on cost and payload" from the frontmatter.

### Depth tiers

| Tier | Which robots | Depth |
|---|---|---|
| A | Open hardware with files and a BOM, still active | Full profile |
| B | Partly open, older but important, or commercial references | Short card |
| C | Everything else from the sources | One index row, or a Rejected entry with the reason |

## 7. Tool support tiers

| Tier | Meaning | Tools |
|---|---|---|
| **First-class** | Skills, tested setup, MCP where one exists | FreeCAD Python (headless `freecadcmd` build scripts; FreeCAD MCP for live GUI work), KiCad with the Copperpour MCP, MuJoCo, Gazebo, ROS 2 |
| **Documented** | A wiki page only | Fusion 360, EasyEDA, build123d, CadQuery, OpenSCAD, Isaac Sim |
| **Video** | See [Video track](#10-video-track) | explainroo and video-director (core), huashu-motion and HyperFrames (trial), earshot and claude-video (later) |

The FreeCAD standard is the pattern OrbiBot already uses: FreeCAD 1.1 Python scripts run headless,
shared geometry in `params.py`, one module per part, explicit layout versions, guards and a build
recorder, STEP/STL/DXF export with a read-back, and CalculiX for FEA.

**MuJoCo** gets a skill (the old `skills/mujoco` merged with the general parts of OrbiBot's
`mujoco-sim`), wiki pages (versions and install on Windows and WSL, mjlab, MuJoCo MCP servers and how
they were judged) and a **CAD-to-sim pipeline**: FreeCAD `params.py` → meshes and inertia from mass
properties → generated MJCF → MuJoCo checks for tip-over, reach and stability.

## 8. Curation rules

An entry gets into the wiki only if it is:

- useful to someone building a robot;
- maintained, or historically important;
- under a usable licence;
- written with why it matters and where the facts come from.

Everything else gets a one-line **Rejected** entry with its reason and date, so nobody researches it
again. Awesome lists are cited from their upstream GitHub repos, not from mirror sites.

## 9. Source registry

Every outside source we take a skill, tool or resource from is recorded, so we can see its present
condition and measure whether a new version is better. It generalises what OrbiBot keeps by hand in
`docs/ai-toolkit.md` and `diagram-design/upstream.md`.

```
sources/
├── registry.yaml            ← one entry per outside source; the single source of truth
├── README.md                ← generated: in use · trial · planned · watching · rejected
├── <list>.md                ← one triage note per awesome list or other research source
├── benchmarks/<id>/         ← a fixed test per adopted source, with results per version
└── reports/<date>.md        ← output of each check
skills/<name>/upstream.md    ← for copied or adapted skills: kept · changed · added · left out · how to update
tools/check_sources.py       ← compares each source today against what we recorded
```

### Entry

```yaml
- id: explainroo
  url: https://github.com/vincentsch/explainroo
  kind: skill            # skill | mcp | tool | research-source | dataset | model
  area: video
  relation: installed    # installed | distilled | copied | referenced
  status: planned        # planned | trial | in-use | watching | rejected | retired
  license: MIT
  pinned: {version: 0.6.0, commit: }
  baseline: {stars: 1245, last_push: 2026-11-10}
  used_in: [skills/video-robot-explainer]
  install: /plugin install explainroo@explainroo
  benchmark: benchmarks/explainroo/
  last_checked: 2026-11-12
  history:
    - {date: 2026-11-12, event: planned, note: core video tool}
```

### How each relation is updated

| Relation | Meaning | Examples | Updating means |
|---|---|---|---|
| installed | Used as-is at a pinned version | explainroo, huashu-motion, earshot, freecad-mcp, Konnect | Move the pin, re-run the benchmark, compare |
| distilled | We wrote our own skill from it | `robotics-agent-skills`, behind several ROS 2 skills | Diff upstream since our commit, carry over improvements |
| copied | Files kept as-is under their licence | diagram-design's reference files | Diff, re-copy, re-run the checks |
| referenced | Only summarised and linked | awesome lists | Health check only |

### Present condition

`tools/check_sources.py` reports for each source: new releases or commits since our pin; archived,
moved or deleted repos; licence changes; no activity for more than 6 months; the star trend. With
`--pages` it checks each Robot Atlas page against its `links.repo` the same way. It reads a GitHub
token from an environment variable, which is never committed.

### Is it better?

Every source in `trial` or `in-use` has a fixed benchmark, re-run on each version bump. Results are
kept as numbers per version (never as MP4s or other large outputs), so "v0.6 vs v0.7" is a
measurement. Example: explainroo and video-director render the same 60-second PID brief each time,
recording video-director's and `explainroo check`'s QA numbers (text size, black frames, loudness,
misheard words), render time and a 1–10 human score.

### Review

`/review-sources`, weekly (OrbiBot's `toolkit-review`, generalised): run the check; for each flag,
read the changelog and decide — update and re-benchmark, carry over, keep watching, or retire. The
registry records the decision with the date. Nothing updates on its own.

### Two-way links

Every skill's frontmatter lists `sources: [ids]`; every registry entry lists `used_in`. The lint
checks both sides agree. `NOTICE` is generated from the copied and distilled entries, so Apache-2.0
credits stay correct.

### First entries

- **Video tools** (2026-11-12): explainroo, video-director, huashu-motion, earshot as `planned`;
  take-one and reanimate as `rejected` (reasons in [Video track](#10-video-track)).
- **MCP servers in `.mcp.example.json`** (2026-11-12): freecad-mcp and Konnect, as used by OrbiBot.
- **Sources of the first skills**, from `NOTICE`: `arpitg1304/robotics-agent-skills` and
  `harunkurtdev/ros2-claude-code-template`, both Apache-2.0. No commit was recorded when they were
  taken, so their baseline starts at registration.
- **OrbiBot's toolkit page**: 6 sources taken, 8 watched, 10 rejected — moved when OrbiBot moves
  in (deferred).
- **The 14 awesome lists** as `referenced`, each added when it is researched.

## 10. Video track

Videos planned: explanations of open-source robots, control concepts such as PID, OrbiBot part by
part in exploded views, ROS 2 tutorials, and a way for builders to make videos of their own projects.

### Tools

| Tool | Role | Status | Notes |
|---|---|---|---|
| [explainroo](https://github.com/vincentsch/explainroo) | Narrated explainers and tutorials: local voice (Kokoro), word timing (Whisper), charts, math, code steps, screen recordings, `cut` by words, subtitles and chapters | planned, core | MIT; Node 20.11+, ffmpeg, Chrome; tested on Windows in CI; no 3D of its own |
| [video-director](https://github.com/win4r/video-director) | Directing method and QA scripts (timeline check, render QA) for any renderer | planned, core | MIT; Python with numpy and Pillow, ffmpeg |
| [huashu-motion](https://github.com/alchaincyf/huashu-motion) | Promo and launch films as one HTML file (GSAP, Three.js), local music, point-at-frame editor, 12 templates | planned, trial | MIT (+ GSAP licence); Node 22+; tested on macOS only |
| [earshot](https://github.com/Leonxlnx/earshot) | Sound critique, sync checks, 252 code-made sound effects, MCP server | planned, later | MIT; uv, ~1.1 GB models; check torch on Python 3.14 |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | HTML, GSAP and Three.js rendered to MP4 frame by frame, so a GLB animation is deterministic | planned, trial (V3) | Apache-2.0; Node 22+, ffmpeg, Chrome; Windows render CI; telemetry on by default; pre-1.0 |
| [claude-video](https://github.com/bradautomates/claude-video) | Lets an agent watch a video: frames plus a transcript, for a visual check of renders and for robot demo videos as sources | planned, later | MIT; Python, ffmpeg, yt-dlp; CI on Windows; local engine only, no Gemini key |
| [take-one](https://github.com/talsiach/take-one) | One-line ad and music-video studio | rejected 2026-11-12 | Overlaps huashu-motion; product-ad focus; 1–2 h per 30 s; pushes paid services; macOS only |
| [reanimate](https://github.com/NiazMorshed2007/reanimate) | Clones web UI animations into code | rejected 2026-11-12 | Not a video maker; needs Bun; Windows untested |

This machine already has Node 22.23, ffmpeg 8.1, Chrome, uv and Python (checked 2026-11-12).

A second review on 2026-11-19 read ten more repos, one of them a list of 526 video skills
([triage note](../sources/awesome-claude-video-skills.md)). Besides HyperFrames and claude-video
above, seven are `watching` in the registry: manim-skill (kinematics clips),
claude-animation-skills (a labelled exploded view), make-blender-education-video-skill (the Blender
path), agent-screenplay (re-recordable tutorials), makemyclip-editor (builders' footage), and
claude-video-vision and video-use. Six are rejected: the four built on Remotion (its licence),
fal-skills (paid generated media) and video-editor-skills (paid DaVinci Resolve Studio,
non-commercial licence). Nothing was installed.

### Video type → tool chain

| Video | Chain |
|---|---|
| Open-source robot explainer | Atlas profile → script → explainroo (spec cards, how-it-works diagram, cost chart) → video-director QA |
| Control concepts (PID, kinematics, filters) | explainroo with the math computed in `scenes.js`, so plots are real step responses |
| OrbiBot exploded view | FreeCAD → one GLB per part → Three.js explode/assemble animation (huashu-motion or HyperFrames, V3 decides) → clip inside an explainroo narration |
| ROS 2 tutorial | Screen recording (`explainroo record` or OBS) → `explainroo cut` → narration with code steps |
| A builder's project video | `/make-video` playbook reading `PROJECT.md`, CAD and photos; huashu-motion for promos |

### Skills we build

- `video-robot-explainer` — Atlas profile → a standard video structure, so every robot gets a
  consistent video.
- `video-cad-exploded` — FreeCAD → GLB → exploded or assembly animation → clip.
- `video-control-explainer` — PID, kinematics and filters with simulated plots.
- `video-ros2-tutorial` — record, cut, narrate.
- A **house look**: one explainroo look file (colours, fonts) so every video reads as one channel.

Methods from the 2026-11-19 review to write into these skills in our own words (the registry
entry named is where each came from):

- Drive every animation from the frame number, never a clock, so renders do not flicker
  (`remotion-skills`).
- Keep a claim ledger: every fact on screen tied to a source, and one approved still before the
  full render (`make-blender-education-video-skill`).
- Cut by word timestamps, not loudness, with short pads around words and shorter pauses in
  tutorials than in vlogs (`video-editor-skills`).
- In ffmpeg, extract each segment, join them without re-encoding, fade briefly at cuts and burn
  subtitles last, timed on the output; check a filmstrip-and-waveform image at each cut, with a cap
  on retries (`video-use`).
- Check a shot spec, cameras included, before rendering; after it, check for frozen frames,
  loudness and layout (`claude-code-video-toolkit`).
- Write each shot as a card: its intent, the motion, and a table of parameters with typical values
  and what each changes (`video-shotcraft`).
- For the house look: eased or spring motion, never linear; staggered entrances; one theme file
  (`claude-remotion-skill`).

### Where things live

- Third-party video tools are installed from upstream at user level, pinned, and recorded in the
  registry and `wiki/tools/video/`. They are not copied in; they release almost daily.
- Our video skills: `skills/video-*`.
- The videos: a videos project in `projects/`, its own repo. Sources (`script.md`, `scenes.js`,
  `video.json`) are committed; MP4s go to YouTube or GitHub Releases, never into git.

### Caveats

- These tools are weeks or months old and change fast — pin versions and benchmark each bump.
- explainroo adds an "explainroo.com" corner mark (`"watermark": false` turns it off; its author asks
  to keep it). huashu-motion ends films with "Made with huashu-motion" (can be turned off).
- Kokoro has no Bangla voice. Bangla narration needs a recorded voice (Whisper still times the words)
  or a paid voice service that supports it — not yet checked. Two leads from the 2026-11-19
  review, also unchecked: OmniVoice (AGPL; Linux and an NVIDIA GPU) and Sarvam AI (paid).
- Remotion is source-available, not open source: a for-profit company of four or more people needs a
  paid Company License, so no core tool here may depend on it.

## 11. Migration

### The first version of this repo

Before November 2026 this repository was a library of 29 long skills, six guides and six rule files. They were kept in `legacy/`
while the phases rewrote them, and deleted on 2026-12-23, because an agent that searched the wiki kept landing in them. Git still has
them at commit `099fb17`. What nobody has rewritten yet:

| Old text | Lines | Becomes | Phase |
|---|---|---|---|
| [control-systems](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/skills/control-systems/SKILL.md) | 788 | the skill `control-systems`, which owns PID, and the first concept pages | 5, control |
| [realtime-motor-control](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/skills/realtime-motor-control/SKILL.md) | 909 | the skill `fw-motor-control` | 5, motors |
| [gpio-i2c-spi](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/skills/gpio-i2c-spi/SKILL.md) | 1,265 | the skill `fw-peripherals` | 5, sensors |
| [sensor-actuator-drivers](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/skills/sensor-actuator-drivers/SKILL.md) | 1,267 | the skill `fw-drivers` | 5, sensors |
| [mujoco](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/skills/mujoco/SKILL.md) | 988 | what `sim-mujoco` still lacks: MPC, learning, system identification | 5, CAD to simulation |
| The guides on [bringup](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/guides/robot-bringup.md), [hardware integration](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/guides/hardware-integration.md), [calibration](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/guides/sensor-calibration.md), [deployment](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/guides/production-deployment.md) and [testing](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/guides/testing-strategy.md), and the [testing rules](https://github.com/jewel-nath/robotics-wiki/blob/099fb17/legacy/rules/robotics-testing.md) | 3,200 | playbooks, done 2026-12-25 | 6 |

They were never checked line by line, mix ROS 2 versions and use one robot as their example, so rewrite them and copy nothing.

### OrbiBot

**Deferred on 2026-11-17:** OrbiBot stays in its own folder for now. When it moves, this is how.

OrbiBot moves into `projects/orbibot/`: push everything, fresh-clone it there, verify, then archive
the old folder (moving it directly would break its `.claude/worktrees` paths). Renaming the GitHub
repo from `orbibot-workspace` to `orbibot` is optional.

| From OrbiBot | To |
|---|---|
| `freecad-scripting-reference` (tested recipes and traps) | `skills/cad-freecad-scripting` |
| `freecad-build-scripts` | `skills/cad-freecad-build` (the pattern); OrbiBot paths and versions stay in the project |
| `freecad-mcp-bridge` | `skills/cad-freecad-mcp` |
| `kicad-project-rules` | `skills/pcb-kicad` + `mcp/konnect.md`; where OrbiBot's board lives stays in the project |
| `mujoco-sim` | merged into `skills/sim-mujoco` + `wiki/tools/mujoco.md`; the twin stays in the project |
| `part-drawings-and-checks` | `skills/cad-drawings-and-checks` |
| `blender-scripts` | `skills/video-blender` |
| `diagram-design` | `skills/diagram-figures`: how to set the maker's own skill up in your colours; the coloured copy stays in the project |
| `toolkit-review` + `docs/ai-toolkit.md` | `/review-sources`, the source registry and [what to look at before you take something](../sources/README.md#before-you-take-something-from-outside) |
| `.mcp.json` (Konnect, freecad-mcp) | `mcp/` guides + `.mcp.example.json` |
| Robot studies in `research/` and `references/robots/*` | first Atlas profiles (linking to the original repos, not copying them) |
| `research/motor-research.md`, `base-drive-options.md` | `wiki/parts/`, `wiki/guides/` |
| `research/*-power.py`, `*-battery.py`, `*-estop.py` | `tools/calc/`, made general |
| OrbiBot plans, model-specific research, private material | stay in the OrbiBot repo |

## 12. Roadmap

| Phase | Goal | Done when |
|---|---|---|
| **0. Redesign** ✅ 2026-11-12 | Skeleton; templates (robot, part, tool, concept, guide, source, skill, project); frontmatter schema; CLAUDE.md and AGENTS.md; projects setup; registry schema and first entries; legacy audit; new README | An agent opening the repo knows where everything goes |
| **1. Tooling** ✅ 2026-11-17 | `/ingest`, `/new-project`, `/promote`, `/compare`, `/review-sources`; `check_sources.py`; benchmark setup; index generator; lint and CI | Research and reviews produce consistent, checked output |
| **2. OrbiBot** — deferred 2026-11-17 | Move it into `projects/`; general skills, calculators, Atlas profiles; its registry entries. Legacy re-filing moved to Phases 4–5 | OrbiBot works from `projects/orbibot` and its general knowledge is in the wiki |
| **3. Robot Atlas** ✅ 2026-11-18 | The robot entries of awesome-robot-descriptions, robotics-projects, ros-mobile-robot and social-robots | Every robot entry triaged; tier A/B profiles with generated comparison tables |
| **4. Software and learning** ✅ 2026-11-25 | robotics-libraries, robotic-tooling, robot-learning, foundation models, datasets, robotics-3D, mobile-robotics, manipulation, the general awesome-robotics list, and the non-robot sections of the Phase 3 lists; ROS 2 from its official docs; rewrite the 21 old ROS 2, simulation, perception, navigation, manipulation, learning and operations skills ([Phase 4 plan](#phase-4-plan)) | Every Phase 4 list triaged; software and learning pages with a decision guide per topic; those old skills rewritten |
| **5. Gaps** | Firmware and MCUs, motors and controllers, sensor, compute and power parts, control, FreeCAD and KiCad skills, CAD-to-MuJoCo, known-good combinations; rewrite the old firmware, control and MuJoCo skills ([Phase 5 plan](#phase-5-plan)) | Every deferred row and new list triaged; each batch's pages, guide and skills written |
| **6. Playbooks** ✅ 2026-12-25 | The idea-to-robot lifecycle with a checklist per stage | A new project can follow it end to end |
| **7. Distribution** — brought forward 2026-12-23 | Less to read, a fixed test, a plugin for Claude Code and Codex, a website, contributor guide ([Phase 7 plan](#phase-7-plan)) | Others can install and contribute |
| **8. Restructure** — approved 2026-12-24 | New names and groups, components and lab tools with prices, one list of AI tools, a check before use ([plan](robotics-wiki-restructure.md)) | Its eleven steps are done |
| **9. Website redesign** — approved 2026-12-24 | A bright look with a picture of every robot, cards and filters, a search window, a robot that turns in 3D ([plan](robotics-wiki-website-redesign.md)) | Its steps W0 to W10 are done |
| **Video track** | V1 PID pilot (explainroo + video-director) → V2 huashu-motion trial with an OrbiBot teaser → V3 `video-cad-exploded` (after the FreeCAD skills, Phase 5) → V4 robot explainers (after Phase 3) → V5 earshot | Starts after Phase 1, so its first benchmark lands in the registry |

### Phase 4 plan

Planned 2026-11-18. Sizes are rough counts of linked lines in each README on that day.

| List | Upstream | Last commit | Size | Holds |
|---|---|---|---|---|
| awesome-robotic-tooling | Ly0n/awesome-robotic-tooling | 2023-04-30 | ~940 | Development tools, ROS, simulation, perception, ops |
| awesome-mobile-robotics | mathiasmantelli/awesome-mobile-robotics | 2026-08-03 | ~530 | Courses, software, papers, datasets |
| Awesome-Robotics-Manipulation | BaiShuanghao/Awesome-Robotics-Manipulation | 2026-10-29 | ~4,100 papers | Manipulation papers with code links, in the README and five `contents/` files |
| awesome-robotics-libraries | jslee02/awesome-robotics-libraries | 2026-10-26 | ~230 | Simulators, kinematics, planning, math libraries |
| awesome-robotics | kiloreux/awesome-robotics | 2024-09-22 | ~150 | General: courses, books, software, competitions |
| Awesome-Robotics-Foundation-Models | robotics-survey/Awesome-Robotics-Foundation-Models | 2024-10-07 | ~110 papers | Foundation-model papers |
| Awesome-Robotics-3D | zubair-irshad/Awesome-Robotics-3D | 2025-12-17 | ~95 papers | 3D vision for robotics |
| awesome-robotics-datasets | mint-lab/awesome-robotics-datasets | 2021-08-27 | ~80 | Datasets |
| Awesome-Robot-Learning | RayYoh/Awesome-Robot-Learning | 2026-08-20 | ~75 | Surveys, policies, benchmarks |

Plus the sections each Phase 3 triage note left for Phase 4. ROS 2 pages come from docs.ros.org
and ROS Index instead of a list (see Decisions).

**Steps.**

1. **Triage every list** with `/ingest`, in parallel by list, before writing any page. Sections
   that hold only papers get one index row each, with the paper count; models, policies, datasets,
   benchmarks, tools and code repos get their own rows. Each "Waiting for a page" row names its
   topic batch.
2. **Write by topic.** Each batch writes its pages (tools and libraries in `wiki/tools/` and
   `wiki/software/`, policies, models and datasets in `wiki/learning/`, ideas in
   `wiki/concepts/`), one decision guide in `wiki/guides/`, and rewrites its old skills:

   | Batch | Old skills rewritten |
   |---|---|
   | ROS 2 core and tooling | `ros2-core`, `ros2-control`, `ros2-web-bridge`, `ros2-robot-description`, `ops-docker-ci` |
   | Simulation | `sim-gazebo`, `sim-to-real`; Isaac Sim to `wiki/tools/` |
   | Perception and SLAM | `perception-camera`, `perception-lidar`, `perception-slam` |
   | Navigation | `nav-nav2`, `nav-planning` |
   | Manipulation | `manip-moveit2`, `manip-grasping` |
   | Learning: policies, foundation models, datasets | `learn-robot-learning`, `learn-edge-deployment` |
   | Operations and architecture | `ops-bringup`, `ops-fleet`, `arch-robot-architecture`, `arch-safety` |

3. **Each batch** ends with the index generator, the lint and one commit. The MuJoCo, control and
   firmware skills wait for Phase 5.

**Progress.**

| Step | Done | Result |
|---|---|---|
| Triage | 2026-11-18 | 2,488 new rows; 92 pages wait in seven batches |
| ROS 2 core and tooling | 2026-11-18 | 14 pages (6 profiles, 8 cards, with rmw_zenoh from the ROS docs), the [middleware guide](../wiki/guides/choose-a-ros2-middleware.md), 5 skills re-filed |
| Simulation | 2026-11-19 | 9 pages (Gazebo, MuJoCo and Isaac Sim profiles, 6 cards), the [simulator guide](../wiki/guides/choose-a-simulator.md), 2 skills re-filed, `isaac-sim` moved to the wiki |
| Perception and SLAM | 2026-11-23 | 24 pages (8 profiles, 16 cards: libraries, SLAM and odometry, calibration, four models and two datasets in `wiki/learning/`), the [SLAM guide](../wiki/guides/choose-a-slam-system.md), 3 skills re-filed |
| Navigation | 2026-11-24 | 6 pages (Nav2 and BehaviorTree.CPP profiles; grid_map, linorobot2, Autoware and PythonRobotics cards), the [planner and controller guide](../wiki/guides/choose-a-nav2-planner-and-controller.md), 2 skills re-filed |
| Manipulation | 2026-11-25 | 8 pages (MoveIt 2, OMPL, Drake and Pinocchio profiles; cuRobo, Robotics Toolbox for Python, Contact-GraspNet and GraspNet-1Billion cards), the [arm motion planner guide](../wiki/guides/choose-an-arm-motion-planner.md), 2 skills re-filed |
| Operations and architecture | 2026-11-25 | 4 cards (Docker, jetson-containers, Open-RMF, SROS2), the [deployment guide](../wiki/guides/choose-a-deployment-method.md), 4 skills re-filed |
| Learning | 2026-11-25 | 28 pages (9 profiles, 19 cards: policies, VLA models, datasets, frameworks, benchmarks in `wiki/learning/`, and TensorRT), the [policy guide](../wiki/guides/choose-a-robot-learning-policy.md), 2 skills re-filed |

### Phase 5 plan

Planned 2026-11-26. Phase 5 covers what the Phase 4 lists only name or miss: firmware and MCUs,
motors and their controllers, sensor, compute and power parts, control, CAD, PCB, and the way
from CAD to a MuJoCo model. It ends with the part stacks that are known to work together.

**Inputs.**

| Input | What it gives |
|---|---|
| 121 rows that Phase 4 triage notes deferred | [awesome-robotic-tooling](../sources/awesome-robotic-tooling.md) 71 (firmware, CAD and EDA, CAN, EtherCAT, FPGA, optimisation, vendor sensor drivers); [awesome-robotics-libraries](../sources/awesome-robotics-libraries.md) 33 (control, optimisation, CAD exporters); [awesome-ros-mobile-robot](../sources/awesome-ros-mobile-robot.md) 11 and [awesome-mobile-robotics](../sources/awesome-mobile-robotics.md) 4 (parts and vendors); [awesome-robotics-projects](../sources/awesome-robotics-projects.md) and [awesome-robotics](../sources/awesome-robotics.md) 1 each |
| The `stack` of the 79 Atlas pages | The parts builders really use. A keyword count on 2026-11-26: Raspberry Pi in 13 robots, Dynamixel X-series servos in 12, ESP32 boards, RealSense cameras and Jetson modules in 9 each, BNO055 or BNO08x IMUs in 8, Feetech serial-bus servos and hobby PWM servos in 6 each |
| Upstream docs, datasheets and vendor pages | Versions, specs and dated prices, read upstream as in Phase 4 |
| New lists | The areas no Phase 4 list covers (below) |
| Eight old skills | `microcontrollers`, `serial-can-protocols` and `rtos-micro-ros`, rewritten since; [the other five](#the-first-version-of-this-repo) are in git only |

**New lists.** Checked on 2026-11-26 from their github.com pages (GitLab for KiCad's index); sizes
are rough counts of list items. `/ingest` registers each one and records its commit.

| List | Upstream | Last commit | Size | Licence | For |
|---|---|---|---|---|---|
| awesome-embedded-software | iDoka/awesome-embedded-software | 2026-11-17 | ~320 | CC0 | MCU libraries: RTOS, bootloaders, CAN, USB, sensor drivers |
| awesome-canbus | iDoka/awesome-canbus | 2026-11-17 | ~290 | CC0 | CAN tools, DBC formats, CAN hardware; the "awesome CAN" row deferred above |
| awesome-kicad | joanbono/awesome-kicad | 2026-11-25 | ~85 | GPL-3.0 | KiCad plugins, libraries and tools; linked, never copied |
| KiCad PCM index | gitlab.com/kicad/addons/metadata | 2026-11-15 | 150 packages | GPL-3.0 | What installs through KiCad's Plugin and Content Manager |
| FreeCAD Addons index | FreeCAD/Addons | 2026-11-19 | 182 addons | CC0 (data) | The live Addon Manager index |
| cool-code-cad | kylegrover/cool-code-cad | 2026-09-06 | ~260 | CC0 | Code CAD (B-rep, CSG, SDF), CAM and G-code |
| MuJoCo Menagerie | google-deepmind/mujoco_menagerie | 2026-11-23 | 73 models | per model (Apache-2.0, BSD, MIT) | Curated MJCF robot models |
| list_of_robot_electronics | cajt/list_of_robot_electronics | 2025-07-26 | ~65 | BSD-2-Clause | Motor drivers, actuators, BMS and bus systems: the only parts list found |

Checked and left out: nhivp/Awesome-Embedded (mostly courses and tutorials), the Zephyr lists (the
official docs cover the core), the CadQuery, build123d and OpenSCAD lists (small, or no commit for
15 months), gbionics/awesome-urdf (URDF libraries, one exporter), and older lists with no commit
since 2024. No maintained list was found for EtherCAT, BLDC and FOC motor control, actuators,
MuJoCo, FreeCAD or STM32 and RP2040 boards; those come from their official docs.

**Steps.**

1. **Triage first,** before any page. Each deferred row moves, in its own triage note, to
   "Waiting for a page" (naming its batch), "Index only" or "Rejected", and the note's counts
   follow; new lists go through `/ingest`. A vendor's sensor driver goes on its part's page when
   the part earns one and is an index row otherwise; a tool that serves only ROS 1 is an index
   row unless nothing replaces it.
2. **Write by topic,** in this order. Page names are examples; triage sets the list.

   | Batch | Pages | Guide | Skills |
   |---|---|---|---|
   | Firmware and MCU | micro-ROS, FreeRTOS, Zephyr, ESP-IDF, Arduino, PlatformIO; CAN and EtherCAT tools (can-utils, python-can, ros2_canopen, CANopenNode); PX4 and ArduPilot; MCU boards in `wiki/parts/mcu/` (ESP32-S3, RP2040, STM32, Teensy) | Choose an MCU and firmware stack | `microcontrollers` → `fw-mcu`, `rtos-micro-ros` → `fw-rtos-micro-ros`, `serial-can-protocols` → `fw-serial-can` |
   | Control and optimisation | The deferred solvers and toolboxes (CasADi, OSQP, Ipopt, Crocoddyl, OCS2, ProxSuite); the first `wiki/concepts/` pages: PID, feedforward, state space and LQR, MPC, trajectory generation, system identification | Choose a controller: PID, LQR or MPC | `control-systems` → `control-systems`, which owns PID |
   | Actuators and motor control | Smart servos (Dynamixel X, Feetech STS), hobby PWM servos, BLDC motors and controllers (ODrive, moteus, VESC, SimpleFOC), bus adapters (U2D2, Waveshare); the servo SDKs; a torque-sizing concept and calculator | Choose an actuator | `realtime-motor-control` → `fw-motor-control` |
   | Sensors, compute and power | IMUs, depth cameras, 2D and 3D lidars, Raspberry Pi, Jetson modules, mini PCs; batteries, BMS, regulators, e-stop parts; power-budget, battery-runtime and wire-gauge concepts and calculators | Choose a robot computer | `gpio-i2c-spi` → `fw-peripherals`, `sensor-actuator-drivers` → `fw-drivers` |
   | CAD | FreeCAD (first-class); OpenSCAD, CadQuery, build123d, Fusion 360 (documented); `mcp/freecad.md` | Choose a CAD tool | new: `cad-freecad-scripting`, `cad-freecad-build`, `cad-freecad-mcp` |
   | PCB and electronics | KiCad (first-class), EasyEDA (documented), KiCad helpers (PcbDraw, KiBot), ngspice, WireViz; the `mcp/` guide for the chosen KiCad MCP server | Choose a KiCad MCP server | new: `pcb-kicad` |
   | MuJoCo and CAD-to-sim | MuJoCo Menagerie, mjlab, MuJoCo MCP servers; CAD exporters (onshape-to-robot, phobos, a FreeCAD route) | Choose a way from CAD to a simulation model | `mujoco` → `sim-mujoco`, with the pipeline in [§7](#7-tool-support-tiers) |
   | Known-good combinations | — | One guide per robot class (desktop arm, small mobile base, small legged robot), from the stacks Atlas robots prove | — |

   Firmware goes first: it rewrites three old skills and needs nothing else. Control comes
   before motor control, which links to its PID; CAD before the CAD-to-sim pipeline, which uses
   the FreeCAD skills; the parts batches before the known-good combinations. The CAD batch also
   unblocks the video track's V3.
3. **Parts.** A part earns a page when two or more Atlas robots use it or a Phase 5 guide
   compares it. A page covers one model, or one product line when its models share a datasheet
   and a protocol. Prices are retail, in USD, dated, from the maker or a main reseller. When a
   part page is written, each Atlas page that uses the part gets its slug in `stack`, in a list
   beside the free-text detail (`actuators: [feetech-sts3215, "6 per arm"]`), so the parts index
   fills its "Used in" column.
4. **Konnect.** Its upstream was archived on 2026-11-02, so v0.13.0 is final. The PCB batch
   compares it with its successor and the other KiCad MCP servers before writing the guide, and
   the registry records the choice. Settled 2026-12-23: Copperpour, its open fork, used on a real board.
5. **Moved upstreams.** Cite the new homes: micro-ROS's docs moved to micro.vulcanexus.org
   (micro.ros.org redirects there), xesscorp/kicad-3rd-party-tools to devbisme, and FreeCAD's
   addon index to FreeCAD/Addons (FreeCAD-addons is the index from before FreeCAD 1.0). The
   micro-ROS site and `micro_ros_setup` list different boards, so the firmware batch checks both.
   `micro_ros_setup` lists Jazzy as supported, so the `fw-` skills default to Jazzy like the
   other re-filed skills.
6. **Each batch** ends with the index generator, the lint and one commit, as in Phase 4, with the
   same rules for pages, guides and skills: the length limits, `evidence: researched` and an
   empty `version.tested` until we run it.

**Progress.**

| Step | Done | Result |
|---|---|---|
| Triage | 2026-11-26 | The 121 deferred rows decided and the eight new lists read (1,270 rows); 43 pages wait across seven batches (firmware 10, control 5, actuators 4, sensors 3, CAD 7, PCB 9, CAD-to-sim 5), plus the pages below |
| Firmware and MCU | 2026-11-27 | 12 tool pages (micro-ROS, FreeRTOS, Zephyr, ESP-IDF, Arduino, PlatformIO, PX4, ArduPilot, can-utils, python-can, CANopenNode, ros2_canopen), the first 6 part pages (ESP32-S3, RP2040, Teensy 4.1, Nucleo-F446RE, Arduino Mega 2560, OpenCR) linked from 11 Atlas robots, the [MCU and firmware guide](../wiki/guides/choose-an-mcu-and-firmware-stack.md), 3 skills re-filed |
| CAD, PCB and MuJoCo skills | 2026-12-23 | 12 skills with tested scripts and two MCP guides, promoted from private robot builds: five `cad-`, five `pcb-`, `sim-mujoco` and `diagram-figures`. Tool pages, part pages and guides for these areas are still to write |
| Old files | 2026-12-23 | `legacy/` deleted: the rule files are covered by the ROS 2 skills, and [the table above](#the-first-version-of-this-repo) lists what is still to be rewritten |
| Actuators, sensors, compute and power | 2026-12-23 | 22 part pages, written from makers' pages and the day's prices and linked from 60 robots, and six guides: [base and motors](../wiki/guides/choose-a-base-and-its-motors.md), [joint motor](../wiki/guides/choose-a-joint-motor.md), [lidar and depth camera](../wiki/guides/choose-a-lidar-and-a-depth-camera.md), [computer](../wiki/guides/choose-a-robot-computer.md), [lift](../wiki/guides/choose-a-lift.md), [power and emergency stop](../wiki/guides/size-the-power-and-the-emergency-stop.md). They took in the two concepts and calculators on torque and power planned below. Still open: the skills `fw-motor-control`, `fw-peripherals` and `fw-drivers`, the servo SDKs, and the page on the U2D2 and other bus adapters |
| PCB and electronics, first page | 2026-12-23 | A guide to designing a PCB with an AI agent, written ahead of the batch; two sources registered. The same day it became [Make a circuit board with AI](../wiki/build-with-ai/pcb-design/README.md), which also compares the KiCad MCP servers. The batch still owes its nine tool pages |
| The last skills of the private builds | 2026-12-24 | The general part of every skill the private builds had is here now, once. New: `video-blender`, with two tested scripts; in `sim-mujoco`, how to make a motor limp or a floor slippery while the robot runs, and a check for parts that cannot collide; bent sheet in `cad-drawings-and-checks`; how to set up each skill's program ([Set up](../skills/README.md#set-up)) |
| Lessons of two private builds | 2026-12-24 | A talking desk gadget with its server, and a learning board. Five guides: [make or buy a board](../wiki/guides/make-or-buy-a-controller-board.md), [voice firmware](../wiki/guides/choose-voice-firmware.md), [a device and its server](../wiki/guides/connect-a-device-to-the-cloud.md), [import into Bangladesh](../wiki/guides/import-electronics-into-bangladesh.md), [licences](../wiki/guides/choose-a-licence-for-an-open-robot.md); the application page on [education](../wiki/applications/education.md); the skill [pcb-esp32-board](../skills/pcb-esp32-board/SKILL.md); pages for [one board](../wiki/components/microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md), [xiaozhi-esp32](../wiki/software/firmware/xiaozhi-esp32.md) and [LVGL](../wiki/software/firmware/lvgl.md). The pin checker learned Espressif's rule for analog pins at the start. Still open: pages for ESP-SR and RoboEyes |

**Pages with no list row.** Written from official docs and the Atlas survey, as ROS 2 was in
Phase 4. Robot counts are Atlas pages whose `stack` names the part, on 2026-11-26.

| Batch | From docs | Parts from the Atlas |
|---|---|---|
| Firmware and MCU | ESP-IDF, Arduino, PlatformIO | ESP32-S3 (4 robots; the classic ESP32 in 4 more), Arduino Mega 2560 (3), RP2040 (2), Teensy 4.1 and an STM32 Nucleo board (the guide compares them; the Atlas has older Teensys and several STM32 chips) |
| Control and optimisation | The concept pages in the batch table | — |
| Actuators and motor control | Torque-sizing concept and calculator | Dynamixel X-series (XL330 in 6, XL430 in 4, XM430 in 7, XC330 in 3), Feetech STS3215 (3), U2D2 (4), Waveshare bus servo adapter (4), T-Motor Antigravity 4004 (2), hobby PWM servos (6, mixed models: one card or a concept page) |
| Sensors, compute and power | Power-budget, battery-runtime and wire-gauge concepts and calculators | BNO055 (3), BNO08x (5), OAK-D (2); the Raspberry Pi page decides whether to split by model (Pi 4 in 3, Zero 2 W in 2, CM4 in 2, Pi 5 in 1) |
| CAD | `mcp/freecad.md`, after comparing freecad-mcp with freecad-mcp-bridge and ClaudeCodeWB | — |
| PCB and electronics | The KiCad MCP comparison (step 4); kicad-happy reviewed as a source for `pcb-kicad` | — |
| MuJoCo and CAD-to-sim | freecad.cross and RobotCAD (read from their repos), mjlab; the missing Menagerie models added to four Atlas pages' `sim_models` | — |

### Phase 7 plan

Brought forward on 2026-12-23. The question was which design lets Claude, ChatGPT and other AIs use this wiki best. A first test
answered most of it: the smallest Claude model, which had never seen the wiki, answered 8 of 8 builder's questions from its files in
52 seconds, opening one to three pages for most of them. So the design stays, and these steps take away what slowed it down.

| # | Step | Why | Done when | State |
|---|---|---|---|---|
| 1 | **Less to read:** delete `legacy/`, list each page's sources once, make `AGENTS.md` start with where to look, list the skills and how each robot moves | the test's searches landed in `legacy/`; a page gave its source list twice; a fifth of `AGENTS.md` was a status report; nothing listed the skills, or the robots by their drive | the folder is gone, the lint knows one list, and a new agent finds its page from the first screen | **done 2026-12-23:** a page is 15 % shorter (2,364 tokens on average, was 2,793), `AGENTS.md` 34 % (1,512, was 2,287), and `legacy/` took 72,000 with it |
| 2 | **A fixed test:** 20 questions with checked answers, for Claude and for ChatGPT's Codex ([tools/ai-test](../tools/ai-test/README.md)) | without it, "better for AI" is an opinion | the questions, the answers and the results are in `tools/ai-test/`, and it runs after every large change | **done 2026-12-23:** small models of both companies answer 16 to 20 of 20 in half a minute. The first runs found four gaps in the pages, all closed: the licence of a model's weights, the number of arms, a simulated value and the thickness missing from a DXF |
| 3 | **A plugin** for Claude Code and Codex: the repository itself, so an installed copy holds the skills and every page | the skills load only when somebody opens this folder | installed from this repository, a skill loads in a project somewhere else | **done 2026-12-23:** both programs install it from GitHub, in 14 s and 10 s. From an empty folder, Claude's smallest model answered a question about swerve robots from that copy in 19 s, and one about ordering a board from the skill in 6 s. Codex gives its model all 37 skills; an answer from it with the plugin is still to be tried |
| 4 | **A website** from the same files, on GitHub Pages ([build_site.py](../tools/build_site.py)) | an AI in a browser finds pages by searching the web, not by cloning a repository | every page is there as HTML and as plain Markdown, with a search and a sitemap, and each push updates it | **done 2026-12-23:** online at <https://jewel-nath.github.io/robotics-wiki/>: 437 pages, no broken link, nothing loaded from another site. Lighthouse gives 100 for search engines, best practices and accessibility. Every push to `main` updates it ([site.yml](../.github/workflows/site.yml)) |

**Decided with it:**

- **The whole repository is the plugin,** 5 MB, not a folder with a copy of the skills. The skills link to the pages, and an agent in a
  project can open both. It carries no version number, so every push is an update. It starts no MCP server and has no hooks, and the lookup
  skill does not ask for the right to read every file: Claude asks the person once per session instead.
- **A page lists its sources once,** in the numbered list at its end that the `[1]` in the text points to. The header held the same list,
  with the same dates, on all 238 pages. The lint now checks the numbers, links, dates and every citation.
- **The website is made by one script of our own,** about 500 lines of Python, one stylesheet and one small script, instead of a website
  framework. The pages are plain Markdown with a header, so little is needed, and a framework would bring its own updates. The lists put
  their table first and their rules last, for the site's visitors and for AIs alike.
- **The name stays Robotics Wiki.** It says what this is, to people and to AI. "Vault" was considered and sounds private. The name is
  common, so it is always shown with one line: "The open wiki for building robots with AI".
- **The format stays plain Markdown with ordinary links,** not an Obsidian vault. A vault is a folder of Markdown files, so anybody can open
  this one in Obsidian as it is; Obsidian's own `[[links]]` would not work on GitHub.
- **No `llms.txt` for now.** Of 137,000 sites, [97 % of these files got no request in a month](https://ahrefs.com/blog/llmstxt-study/), while on
  [one measured site](https://evilmartians.com/chronicles/which-ai-actually-reads-your-site-two-months-of-llm-traffic-measured) 56 % of the requests
  from AI agents went to plain Markdown pages. So the website serves those.

## 13. Decisions

All dated 2026-11-12.

- The repo is the open-source LLM Wiki for robotics (formerly agentic-robotics); renamed Robotics Wiki on 2026-12-14.
- **Full redesign.** The old layout was set aside, audited and rewritten piece by piece.
- **Projects** live in `projects/`, gitignored, each its own git repo with a `PROJECT.md` card.
- **OrbiBot** is private now and public later. Its general research and skills move to the
  wiki; private material does not.
- **CAD:** FreeCAD Python is first-class. **Fusion 360 and EasyEDA are documented only.**
- **MuJoCo** is a first-class simulator, with a skill and a CAD-to-sim pipeline.
- **No garbage:** curation rules plus a Rejected log.
- **Robot Atlas** is the centrepiece: one researched profile per robot, with dated costs.
- **Video:** explainroo and video-director are core, huashu-motion is a trial, earshot comes later;
  take-one and reanimate are rejected. Plan only — nothing is installed yet.
- **Every outside source** goes into the source registry with its version, condition and benchmark.
- **AGENTS.md is the agent guide** for every tool; CLAUDE.md imports it and adds Claude Code notes.
- **2026-11-17: Phase 2 is deferred.** OrbiBot is not brought into `projects/` for now. The FreeCAD,
  KiCad and MuJoCo skills are written in Phase 5 instead of being taken from OrbiBot first.
- **2026-11-17: scripts run with `uv run`.** Each declares its dependencies inline (PEP 723), so
  there is nothing to install beyond uv. Allowed frontmatter values live in `tools/schema.yaml`.
- **2026-11-17: NOTICE is generated** from the registry's `notice` fields.
- **2026-11-17: Phase 3 covers robots only.** awesome-mobile-robotics and
  Awesome-Robotics-Manipulation hold courses, software, papers and datasets but no robots, so they
  move to Phase 4, as do the software sections of the Phase 3 lists. Their triage notes say which
  sections are still open. Registry sources that feed the Atlas use the area `robots`.
- **2026-11-17: Atlas robots are not registry entries.** A robot page's own frontmatter (`links`,
  `license`, `maturity`) is its baseline, so a registry entry per robot would only repeat it. The
  registry keeps the lists they came from. `tools/check_sources.py --pages` is the page health
  check (repo moved, archived, licence changed, stale `maturity`), run by `/review-sources`.
- **2026-11-18: awesome-ros2 is dropped.** Its upstream, fkromer/awesome-ros2, returned 404 on
  2026-11-18, and the live fork (floesche) has had no commit since 2021. ROS 2 pages are written
  from docs.ros.org, ROS Index and the ROS sections of awesome-ros-mobile-robot.
- **2026-11-18: paper sections are triaged by section.** A section that holds only papers is one
  index row with its paper count. Entries with a model, policy, dataset, benchmark, tool or code
  repo are still triaged one by one.
  Changed on 2026-12-25: a paper whose idea a builder can use gets a row of its own
  ([education and papers](robotics-wiki-education-and-papers.md), step E1).
- **2026-11-18: re-filed skills default to ROS 2 Jazzy** (LTS to May 2029) and note where Lyrical
  (the May 2026 LTS) differs.
- **2026-11-18: the architecture and safety skills join Phase 4's operations batch.**
- **2026-11-18: the ROS 2 page lives in `wiki/tools/`,** as §7 makes ROS 2 a first-class tool; its
  packages and middleware go in `wiki/software/`.
- **2026-11-18: tool pages have length limits:** a tier-A page at most 180 lines and 14 sources, a
  tier-B card at most 90 lines and 8 sources. `version.tested` stays empty until we run it.
- **2026-11-19: Gazebo is first-class** beside MuJoCo: it is the simulator paired with ROS 2, has
  the `sim-gazebo` skill, and the Nav2 and ros2_control tutorials run in it.
- **2026-11-19: an old skill that falls to the documented tier becomes a wiki page** within the
  length limits above, not a copy of the long text: `isaac-sim` became `wiki/tools/isaac-sim.md`.
- **2026-11-19: no core video tool depends on Remotion.** Its licence charges any for-profit
  company of four or more people, and the video track is meant for any builder. HyperFrames is
  added as a trial for exploded views and claude-video for later; nothing is installed before the
  V1 pilot.
- **2026-11-26: Phase 5 is written from upstream docs, datasheets and vendor pages.** OrbiBot
  stays out while Phase 2 is deferred, and so do its research and parts notes; its lessons come in
  through `/promote` once they are cleared for publishing.
- **2026-11-26: part pages are written in their topic batch,** not in one catalogue batch, so
  each Phase 5 guide has its options as pages. A part earns a page when two or more Atlas robots
  use it or a guide compares it; robot pages link to it by slug in `stack`.
- **2026-11-26: the old guides wait for Phase 6,** which turns them into playbooks. Done on 2026-12-25: what was good in them, checks in an order
  and a sheet of numbers, is in the twelve [playbooks](../playbooks/README.md); no text or value was copied.
- **2026-11-29: application research lives in `wiki/applications/`,** one page per application
  area: the problems with sourced local numbers, the products and projects that exist, where the
  area is crowded or thin, the gaps, and project ideas in three budget tiers
  (≤ $100, ≤ $500, ≤ $1,500), read at the idea stage of a project. Agriculture and defense came first; health and
  care, disaster and water, cities and transport, industry, and home and daily life followed the
  same day, then desktop pets and focus companions (the ESP-MiniPet research), and education,
  learning boards and kits on 2026-12-24. Problems use Bangladesh's numbers
  first, then similar countries. Defense pages are non-lethal only: no weapons, targeting or armed
  payloads. Products are table rows, not Atlas pages; an open project that earns a page gets one
  in `wiki/robots/` or `wiki/tools/`. A page is at most 320 lines with 24 sources in its
  list; inline links source the table rows.
- **2026-12-14: the repo is Robotics Wiki** (`jewel-nath/robotics-wiki`), an independent
  open-source project for robotics and physical AI agents, with no company's name in it.
- **2026-12-14: projects can sit in three places:** inside the wiki, holding the wiki, or beside
  it in a workspace folder (§5). A project finds the wiki by one lookup with a `wiki:` override in
  `PROJECT.md`. A fixed path per project was rejected because it breaks when either folder moves;
  the plugin (Phase 7) can come on top, but a read-only plugin cannot take contributions.
- **2026-12-14: contributions come from projects.** A project's agent notes general findings,
  `/promote` writes them into the wiki on a `promote/<slug>` branch with the project's names
  removed, and the person opens a pull request, from a fork without write access. Maintainers may
  push straight to `main` once the index and lint pass.
- **2026-12-23: the Atlas also takes robots from private builds' studies,** not only from source lists: 24 pages that day.
  Such a page cites the robot's public sources, never the study, and each robot was checked again upstream before it was
  published, because five of them had changed within weeks. Robots that were read and get no page are listed with the
  reason in the Atlas's own [README](../wiki/robots/README.md#looked-at-no-page).
- **2026-12-23: how to do a job with AI has its own section,** `wiki/design-with-ai/`, one page per job. Builders ask
  "what are all the ways, and which is better?", and neither a tool page nor a decision guide answers both. Each
  page compares every way, from an agent in the real tool down to plain chat, says how far each was proved
  (measured, made, checked or claimed), and gives the steps and the faults to look for. The AI PCB guide became the
  first page; 3D models, 2D drawings and simulation followed the same day. Firmware is next.

  A page is at most 320 lines with 24 sources in its list, and the lint asks for a new check after 90 days.

- **2026-12-24: a cloud service gets a row in a guide, not a tool page.** It is not a robotics tool, its prices change often, and the
  builder's question is "which way", not "what is it". Local rules, such as a country's import tax, get a guide when a builder there
  has to work them out from many sources.

## 14. Open questions

- **Video language:** English, Bangla, or both?
- **Review day** for `/review-sources` (OrbiBot uses Friday).
- **GitHub token** for the source checks: which account, kept in an environment variable.
