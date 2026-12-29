# Sources

Every outside source we take a skill, tool or resource from is recorded here, so we can see its
present condition and measure whether a new version is better. [registry.yaml](registry.yaml) is
the single source of truth; this page explains it and shows the generated summary.

```
sources/
├── registry.yaml          ← one entry per outside source
├── makers.yaml            ← each company that makes components, once; fields in docs/frontmatter.md
├── README.md              ← this page; the summary below is generated
├── <source>.md            ← one triage note per research source (template: templates/source.md)
├── candidates/            ← papers, courses and models that wait for a row or a page, and those refused
├── benchmarks/<id>/       ← a fixed test per adopted source, with results per version
└── reports/<date>.md      ← output of each check
```

## Entry fields

| Field | Meaning |
|---|---|
| `id` | Short kebab-case name, used by skills and wiki pages to refer to it |
| `url` | Upstream repo or site (never a mirror) |
| `kind` | `skill`, `mcp`, `plugin` (skills, commands or servers in one package for one agent), `app` (made for an AI agent to work with, or with an agent inside), `tool` (any other program or library), `research-source`, `dataset`, `model`. It decides how often the source is checked |
| `area` | As for tools in [docs/frontmatter.md](../docs/frontmatter.md), plus `robots` for sources that feed the Robot Atlas |
| `relation` | How we use it — see below |
| `status` | `planned`, `trial`, `in-use`, `watching`, `rejected`, `retired` |
| `license` | SPDX id, as upstream states it |
| `toolbox` | Only for `skill`, `mcp`, `plugin` and `app`, and there always, except when rejected or retired: its row in the [AI toolbox](#the-ai-toolbox) |
| `pinned` | `{version, commit}` we use or took from; empty until adopted |
| `package` | `{pypi: <name>}` or `{npm: <name>}`, when people install it from there. Its version then counts as the newest one, not the release on GitHub. Open the package's page first: another project may have the same name |
| `baseline` | `{as_of, commit, commit_date, release, stars, archived}` read when last recorded |
| `used_in` | Paths in this repo that depend on it |
| `benchmark` | `{path, status}` of its fixed test, for sources in `trial` or `in-use`. `status` is `planned` or `run` |
| `install` | How to install it, when we install it |
| `last_checked` | Date of the last check |
| `notes` | Why it is here, and anything a reviewer must know |
| `history` | `{date, event, note}`, appended on every change |
| `notice` | For `distilled` and `copied` sources: who made it and what we took, for `NOTICE` |

Commit ids are quoted (`commit: "0272906"`), so YAML never reads one as a number.

## Candidates

What a list gave us and nobody has written up yet waits in one plain file for each kind:

| File | Waits for | A row or page goes to |
|---|---|---|
| [papers.yaml](candidates/papers.yaml) | papers whose idea a builder can use, by topic. It also says which robots of the wiki have a paper of their own | `wiki/papers/` |
| [education.yaml](candidates/education.yaml) | courses, books, videos, tutorials and competitions, by stage | `wiki/education/` |
| [robot-learning.yaml](candidates/robot-learning.yaml) | models, frameworks, datasets, benchmarks, ways to test a policy, and tools for robot models | `wiki/robot-learning/`, `wiki/software/` |

- **Written:** delete the entry. **Not good enough after all:** move it to `refused` with the reason and the date.
- **Before you read a list again,** look here and in the note of that list: what is refused stays out unless something changed.
- **Every `why` is a hint** from an abstract, a README or a list, not a checked fact. Open the source before you write.
- `tools/lint.py` checks the fields and words, and names an entry that stands there twice or has its row already.

## The AI toolbox

The block `toolbox` makes an entry's row in [the AI toolbox](../wiki/build-with-ai/ai-toolbox/README.md):

```yaml
    toolbox: {name: FreeCAD MCP, job: [cad], does: "Lets an agent build and change a model in the open FreeCAD", works_with: [FreeCAD], price: free, proof: checked}
```

| Field | Values |
|---|---|
| `job` | one or more words from `toolbox_jobs` in [tools/words.yaml](../tools/words.yaml), the main one first |
| `does` | what it does, in our own words, 60 to 140 letters |
| `works_with` | the programs and agents it works with, as readers write them |
| `price` | `free`, `free-paid-parts`, `paid` or `not-stated`: of the tool alone, without the AI agent |
| `proof` | `measured`, `made` or `checked` only for what was tried here and stands in a skill that `used_in` names, or in a `benchmark` that was run. All else is `claimed` |
| `name` | only when readers know it by another name than its `id` |
| `care` | only for a tool that can move real hardware, write to a chip, put voltage on a board, or train on your design on its free plan: what a builder must know before use, at most 90 letters, from `notes`. It shows on its card and in its row |

**The picture comes with the row:** `pictures/programs/<id>.webp`, one still picture of the program at work from its own repository or
documents, otherwise its logo, otherwise `how: none` with the reason in [credits.yaml](../pictures/credits.yaml). No people, no private
data, and no other product's mark as its main subject.
[prepare.py](../tools/pictures/prepare.py) with `--programs` makes the size.

## How each relation is updated

| Relation | Meaning | Updating means |
|---|---|---|
| `installed` | Used as-is at a pinned version | Move the pin, re-run the benchmark, compare |
| `distilled` | We wrote our own skill or page from it | Diff upstream since our commit; carry over what is better |
| `copied` | Files kept as-is under their licence | Diff, re-copy, re-run the checks; record in the skill's `upstream.md` |
| `referenced` | Only summarised and linked | Health check only |

## Rules

- **Nothing outside comes in unregistered.** Taking a skill, installing a tool, or copying a file
  means adding an entry first.
- **Rejected entries stay**, with the reason and date, so nobody reviews the same thing twice.
- **Skills and registry agree:** a skill's `metadata.sources` lists the ids it uses, and those
  entries list the skill in `used_in`. `tools/lint.py` checks both sides.
- **Nothing updates on its own.** `/review-sources` runs `tools/check_sources.py`; a person decides.
- **`NOTICE` is generated** by `tools/build_index.py` from the `notice` of each `copied` and
  `distilled` entry. Edit the registry, never `NOTICE`.

## Before you take something from outside

A skill, an MCP server or a script runs as you, with your files. For each one:

1. **Read the facts at its source,** not on a list: licence, last change, archived or not, newest release.
2. **Download it into a new, empty folder and do not run it.** Read it for calls to the network and where they go, shell commands, `eval`,
   `exec` and `pickle`, hooks, files written outside its own folder, and installers piped into a shell (`curl | sh`, `irm | iex`).
3. **Pin the version,** and switch off its automatic updates and its telemetry.
4. **Run every command you mean to keep** on a copy of your work. Where a check says it finds a fault, keep a case it must find.
5. **Write your own short skill from it.** Do not paste. A reference too large to rewrite may stay as its makers wrote it, at one commit,
   with an `upstream.md` that says what was kept, changed and left out.
6. **Turned it down?** Say why in the registry, so nobody reads it twice.

## Checking sources

**One source, before an agent works with it:** the version tested here, the newest one, and the release notes between them.

```bash
uv run tools/check_sources.py --before-use copperpour
```

**Every week, when somebody asks for it:** what is due, and one line for each source that changed.

```bash
uv run tools/check_sources.py --due --changed --report --record
```

```bash
uv run tools/check_sources.py --pages --due --changed --report
```

`--due` takes what was not checked for the days of its kind: `check_days` in [schema.yaml](../tools/schema.yaml). Without it, all are checked.
`--changed` names what differs from the baseline, and what could not be checked, with the reason. Without it, the whole table is printed.
Both, and `--before-use`, end with exit code 0 for nothing new, 1 for something to read, 2 for a wrong command, and 3 when something was not
checked.

The first weekly command compares each GitHub source with its baseline (new commits and releases, archived,
moved, licence changes, no push for 180 days), reads the version of a `package` from PyPI or npm, writes `reports/<date>.md`, and sets
`last_checked`. `--rebaseline <id>` records today's upstream state once a change is accepted.

Robot Atlas pages are not registry entries: a page's own frontmatter is its baseline. The second
command checks each page in `wiki/robots/` against its `links.repo`: moved or deleted, archived, a
GitHub licence that is neither the page's `license.software` nor `license.hardware` (`NOASSERTION`
is ignored), commits newer than `maturity.last_commit`, and `maturity.active` against the last
push. It adds its own section to the same report and changes no page unless given
`--record-pages`, which writes today's `maturity.last_commit`, `stars` and `active`;
`last_verified` stays for a person to set once the page's facts are re-checked.

Set `GITHUB_TOKEN` for more than 60 API requests an hour. Without it a check stops near the limit and names
what it left out. `--due` begins with the most overdue, so the next run goes on from there.

## Summary

<!-- index:start -->
### In use (44)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [awesome-copilot](https://github.com/github/awesome-copilot) | skill | cad | distilled | MIT | 61fa1fa | 2026-12-24 | Only its freecad-scripts skill was used: the Part, Sketcher, mesh and FEM calls. |
| [cli-anything](https://github.com/HKUDS/CLI-Anything) | skill | cad | distilled | Apache-2.0 | 34f5195 | 2026-12-24 | Only its FreeCAD skill was used, as a checklist of features and export formats. |
| [cool-code-cad](https://github.com/kylegrover/cool-code-cad) | research-source | cad | referenced | CC0-1.0 | — | 2026-11-26 | A field guide to code CAD (B-rep, CSG, SDF), kernels, CAM, slicers, G-code tools and CNC firmware; one maintainer, its data in data.js. |
| [electronic-parts-3d](https://github.com/sin1n24/electronic-parts-3d) | dataset | cad | copied | CC-BY-4.0 | 1.15.0 | 2026-12-29 | 435 electronic parts in 3D, two days old when we took it. |
| [freecad](https://github.com/FreeCAD/FreeCAD) | tool | cad | installed | LGPL-2.1 | 26.3.0 | 2026-12-23 | The CAD tool behind the cad- skills. |
| [freecad-addons-index](https://github.com/FreeCAD/Addons) | research-source | cad | referenced | CC0-1.0 | — | 2026-11-26 | The Addon Manager index for FreeCAD 1.0 and later (Data/Index.json, 182 addons); data CC0-1.0, code LGPL-2.1. |
| [freecad-mcp](https://github.com/neka-nat/freecad-mcp) | mcp | cad | installed | MIT | 0.1.28 | 2026-12-24 | No GitHub releases; uvx installs the version from PyPI, and the addon comes from the same tag. |
| [openharness](https://github.com/autonomous-ai/openharness) | app | cad | distilled | MIT | 438a858 | 2026-12-24 | Only its FreeCAD skill was used: which checks a shape needs and how a bore is probed. |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | app | cad | installed | MIT | 0.11.16 | 2026-12-24 | Used for drawings, manufacturing checks and stress checks, never as a modeller. |
| [awesome-robotics-libraries](https://github.com/jslee02/awesome-robotics-libraries) | research-source | control | referenced | CC0-1.0 | — | 2026-11-18 | Robotics libraries and software - simulators, dynamics, kinematics, motion planning, optimisation, SLAM and vision. |
| [awesome-robotics](https://github.com/kiloreux/awesome-robotics) | research-source | docs | referenced | custom | — | 2026-11-18 | General robotics list - courses, books, software, competitions and companies. |
| [mona-sans](https://github.com/github/mona-sans) | tool | docs | copied | OFL-1.1 | v2.0.27 | 2026-12-24 | The font of the website, one variable file cut down to the letters and signs of the pages. |
| [three-js](https://github.com/mrdoob/three.js) | tool | docs | copied | MIT | r188 | 2026-12-24 | Draws the robots of the website that a reader can turn and move, one file with only the parts it needs. |
| [awesome-canbus](https://github.com/iDoka/awesome-canbus) | research-source | firmware | referenced | CC0-1.0 | — | 2026-11-26 | CAN bus tools, DBC tools, protocol libraries and USB-CAN, MCU, SBC and FPGA hardware, written for car reverse engineering; for robots its S… |
| [awesome-embedded-software](https://github.com/iDoka/awesome-embedded-software) | research-source | firmware | referenced | CC0-1.0 | — | 2026-11-26 | Microcontroller firmware libraries - RTOSes, storage, protocols, DSP, crypto, GUI, USB and CAN stacks, bootloaders and compilers; it leaves… |
| [ahundt-awesome-robotics](https://github.com/ahundt/awesome-robotics) | research-source | learning | referenced | CC-BY-4.0 | — | 2026-12-25 | Libraries and papers of about 2013 to 2020, looked at quickly and nearly all left out. |
| [awesome-humanoid-robot-learning](https://github.com/YanjieZe/awesome-humanoid-robot-learning) | research-source | learning | referenced | MIT | — | 2026-12-25 | Papers on humanoids. |
| [awesome-robot-learning](https://github.com/RayYoh/Awesome-Robot-Learning) | research-source | learning | referenced | MIT | — | 2026-11-18 | Robot learning resources, mainly for manipulation - surveys, policies, benchmarks and datasets. |
| [awesome-robotics-datasets](https://github.com/mint-lab/awesome-robotics-datasets) | research-source | learning | referenced | none | — | 2026-11-18 | Robotics datasets, mostly navigation, driving and SLAM. |
| [awesome-robotics-foundation-models](https://github.com/robotics-survey/Awesome-Robotics-Foundation-Models) | research-source | learning | referenced | MIT | — | 2026-11-18 | Papers on foundation models in robotics, the list behind the survey "Foundation Models in Robotics" (2023). |
| [keon-awesome-physical-ai](https://github.com/keon/awesome-physical-ai) | research-source | learning | referenced | CC0-1.0 | — | 2026-12-25 | Papers on VLA models and world models, with their code. |
| [natnew-awesome-physical-ai](https://github.com/natnew/awesome-physical-ai) | research-source | learning | referenced | MIT | — | 2026-12-25 | Simulators, data, tests, models, safety, courses and books for physical AI. |
| [robotics-coursework](https://github.com/mithi/robotics-coursework) | research-source | learning | referenced | Unlicense | — | 2026-12-25 | Courses, videos, books and builders' sites, strong on motion, arms and driving. |
| [awesome-robotics-manipulation](https://github.com/BaiShuanghao/Awesome-Robotics-Manipulation) | research-source | manip | referenced | MIT | — | 2026-11-18 | Robot manipulation papers with code and project links, grouped by method. |
| [awesome-mobile-robotics](https://github.com/mathiasmantelli/awesome-mobile-robotics) | research-source | nav | referenced | none | — | 2026-11-18 | Mobile robotics courses, books, software, papers and datasets. |
| [awesome-kicad](https://github.com/joanbono/awesome-kicad) | research-source | pcb | referenced | GPL-3.0 | — | 2026-11-26 | KiCad add-ons, libraries, tools and tutorials; also published as a third-party KiCad PCM repository. |
| [copperpour](https://github.com/Copperpour/Copperpour) | mcp | pcb | installed | AGPL-3.0 | 0.21.1 | 2026-12-24 | Open fork of Konnect, beta. |
| [jlcsearch](https://github.com/tscircuit/jlcsearch) | tool | pcb | referenced | MIT | — | 2026-12-23 | A free, unofficial web service over JLCPCB's catalogue. |
| [kicad](https://gitlab.com/kicad/code/kicad) | tool | pcb | installed | GPL-3.0-or-later | 10.0.8 | 2026-12-23 | Baseline read from its GitHub mirror, KiCad/kicad-source-mirror. |
| [kicad-happy](https://github.com/aklofas/kicad-happy) | skill | pcb | installed | MIT | 3.0.2 | 2026-12-24 | Read-only analyzers for KiCad files. |
| [kicad-pcm-index](https://gitlab.com/kicad/addons/metadata) | research-source | pcb | referenced | GPL-3.0 | — | 2026-11-26 | Metadata of KiCad's official Plugin and Content Manager - 150 packages (115 plugins, 17 libraries, 18 colour themes). |
| [list-of-robot-electronics](https://github.com/cajt/list_of_robot_electronics) | research-source | pcb | referenced | BSD-2-Clause | — | 2026-11-26 | Open robot electronics - motor drivers, actuators, BMS, FPGA, bus systems and sensors - plus open robot projects; mostly hardware from 2011… |
| [awesome-robotics-3d](https://github.com/zubair-irshad/Awesome-Robotics-3D) | research-source | perception | referenced | none | — | 2026-11-18 | Papers on 3D vision for robotics - policies, representations, pretraining and simulation. |
| [awesome-robot-descriptions](https://github.com/robot-descriptions/awesome-robot-descriptions) | research-source | robots | referenced | CC0-1.0 | — | 2026-11-17 | URDF, MJCF and Xacro models of about 160 robots, by type, with each model's licence. |
| [awesome-robotics-projects](https://github.com/mjyc/awesome-robotics-projects) | research-source | robots | referenced | CC0-1.0 | — | 2026-11-17 | Open-source and affordable robot projects, plus robotics software and companies. |
| [awesome-ros-mobile-robot](https://github.com/shannon112/awesome-ros-mobile-robot) | research-source | robots | referenced | CC0-1.0 | — | 2026-11-17 | ROS mobile robot resources; CC0 stated in its README only. |
| [awesome-social-robots](https://github.com/jcarolinares/awesome-social-robots) | research-source | robots | referenced | GPL-3.0 | — | 2026-11-17 | Open and closed social and companion robots, virtual pets, and learning material. |
| [awesome-robotic-tooling](https://github.com/Ly0n/awesome-robotic-tooling) | research-source | ros2 | referenced | CC0-1.0 | — | 2026-11-18 | Development tooling for robotics in C++ and Python, with ROS, simulation, perception, autonomous driving and operations sections. |
| [robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills) | skill | ros2 | distilled | Apache-2.0 | — | 2026-12-24 | The commit the old skills were adapted from was never recorded; this baseline is the upstream head at registration. |
| [awesome-urdf](https://github.com/gbionics/awesome-urdf) | research-source | sim | referenced | CC0-1.0 | — | 2026-12-25 | Libraries and tools for URDF, and the tags that simulators add to it. |
| [mujoco](https://github.com/google-deepmind/mujoco) | tool | sim | installed | Apache-2.0 | 4.0.1 | 2026-12-23 | The simulator behind skills/sim-mujoco. |
| [mujoco-menagerie](https://github.com/google-deepmind/mujoco_menagerie) | research-source | sim | referenced | Apache-2.0 | — | 2026-11-26 | DeepMind's curated MJCF robot models (73 in its gallery). |
| [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | research-source | video | referenced | CC0-1.0 | — | 2026-11-19 | A catalogue of 526 agent video skills, regenerated every 8 hours by its maintainer's Agent Skills Hub, so partly self-promotion. |
| [blender](https://projects.blender.org/blender/blender) | tool | video | installed | GPL-3.0-or-later | 5.3.1 | 2026-12-24 | Run without a window, for lighter web models and for stills and films. |

### Trial (2)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [explainroo](https://github.com/vincentsch/explainroo) | app | video | installed | MIT | 0.6.2 | 2026-12-24 | Core video tool for narrated explainers and tutorials. |
| [video-director](https://github.com/win4r/video-director) | skill | video | installed | MIT | 4ea7a14 | 2026-12-24 | Core directing method and QA scripts (check_timeline.py, qa_video.py), for any renderer. |

### Planned (4)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [claude-video](https://github.com/bradautomates/claude-video) | skill | video | installed | MIT | — | 2026-12-24 | Later, so an agent can watch a video, for a visual check of our renders and for reading robot demo videos as sources. |
| [earshot](https://github.com/Leonxlnx/earshot) | app | video | installed | MIT | — | 2026-12-24 | Later, for sound checks and code-made sound effects; has an MCP server. |
| [huashu-motion](https://github.com/alchaincyf/huashu-motion) | app | video | installed | MIT | — | 2026-12-24 | Trial for promo and 3D showcase films. |
| [hyperframes](https://github.com/heygen-com/hyperframes) | app | video | installed | Apache-2.0 | — | 2026-12-24 | Trial as the renderer for video-cad-exploded. |

### Watching (84)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [adam](https://adam.new/) | app | cad | referenced | proprietary | — | 2026-12-24 | Keeps your files and task history on its servers, and says that it does not train on them. |
| [autocad-mcp](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-AutoCADCivil3DMcp/files/ADSKMCP_AutoCADCivil3DMcp_autodesk_autocad_civil_3d_mcp_html.html) | mcp | cad | referenced | proprietary | — | 2026-12-24 | Works only inside Autodesk Assistant, not with another agent. |
| [build123d-mcp](https://github.com/pzfreo/build123d-mcp) | mcp | cad | referenced | Apache-2.0 | — | 2026-12-24 | Runs the agent's Python on your computer. |
| [cadam](https://github.com/Adam-CAD/CADAM) | app | cad | referenced | GPL-3.0 | — | 2026-12-24 | By the makers of Adam. |
| [claude-3d-builds](https://claude.com/resources/articles/claude-3d-builds) | app | cad | referenced | proprietary | — | 2026-12-24 | In beta since 2026-12-21, part of Claude's Pro, Max and Ultra plans. |
| [fusion-mcp](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm) | mcp | cad | referenced | proprietary | — | 2026-12-24 | The cloud servers need an Autodesk account and see your project data; the one that runs Fusion in the cloud needs a Fusion licence and is a… |
| [kiln](https://github.com/codeofaxel/Kiln) | mcp | cad | referenced | AGPL-3.0 | — | 2026-12-24 | It starts a real, hot printer. |
| [mcp-3d-printer-server](https://github.com/DMontgomery40/mcp-3D-printer-server) | mcp | cad | referenced | GPL-2.0 | — | 2026-12-24 | It starts a real, hot printer: look at the bed first, and do not leave it alone. |
| [meshy](https://www.meshy.ai/) | app | cad | referenced | proprietary | — | 2026-12-24 | Your pictures go to its servers. |
| [onshape-featurescript-mcp](https://www.onshape.com/en/features/featurescript-mcp) | mcp | cad | referenced | proprietary | — | 2026-12-24 | From Onshape Labs, an early-access programme. |
| [openai-community-plugins](https://github.com/openai/community-plugins) | plugin | cad | referenced | Apache-2.0 | — | 2026-12-24 | Codex plugins; of use here are Physical Engineering (a preview, tested on macOS), PCBA Engineering, Autodesk Fusion and Siemens NX. |
| [solidcraft](https://github.com/tangency-labs/solidcraft) | app | cad | referenced | Apache-2.0 | — | 2026-12-24 | MIT or Apache-2.0, at your choice; the name and the logo have a licence of their own. |
| [solidworks-ai-companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions) | app | cad | referenced | proprietary | — | 2026-12-24 | Comes with a SolidWorks Design subscription; its use is counted in tokens, and more can be bought. |
| [tripo](https://www.tripo3d.ai/) | app | cad | referenced | proprietary | — | 2026-12-24 | Your pictures go to its servers. |
| [zoo-zookeeper](https://zoo.dev/zookeeper) | app | cad | referenced | proprietary | — | 2026-12-24 | On the free plan Zoo may train on your data, with no way to refuse; from $20 a month you can switch that off. |
| [dimos](https://github.com/dimensionalOS/dimos) | app | control | referenced | Apache-2.0 | — | 2026-12-24 | It moves real robots; begin with its recorded or simulated run. |
| [mavlinkmcp](https://github.com/ion-g-ion/MAVLinkMCP) | mcp | control | referenced | MIT | — | 2026-12-24 | It can start a real drone. |
| [reachy-mini-mcp](https://github.com/jackccrawford/reachy-mini-mcp) | mcp | control | referenced | MIT | — | 2026-12-24 | What the robot hears goes to Deepgram, a service that needs a key; its voice comes from there or from xAI. |
| [stackchan-mcp](https://github.com/kisaragi-mochi/stackchan-mcp) | mcp | control | referenced | MIT | — | 2026-12-24 | You replace the robot's factory firmware with its own. |
| [unitree-go2-mcp-server](https://github.com/lpigeon/unitree-go2-mcp-server) | mcp | control | referenced | Apache-2.0 | — | 2026-12-24 | QUIET: no change since 2026-06-10. |
| [architecture-diagram](https://github.com/konraddzbik/architecture-diagram-skill) | skill | docs | referenced | MIT | — | 2026-12-24 | An agent skill for pages that show a data flow step by step. |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | skill | docs | referenced | MIT | 2.6.153 | 2026-12-24 | An agent skill for static figures with geometry and accessibility checks. |
| [drawio-mcp](https://github.com/jgraph/drawio-mcp) | mcp | docs | referenced | AGPL-3.0 | — | 2026-12-24 | With the hosted server the diagram goes to mcp.draw.io, which needs no account and says it stores nothing. |
| [mcp-excalidraw](https://github.com/yctimlin/mcp_excalidraw) | mcp | docs | referenced | MIT | — | 2026-12-24 | By a volunteer. |
| [arduino-mcp-server](https://github.com/hardware-mcp/arduino-mcp-server) | mcp | firmware | referenced | MIT | — | 2026-12-24 | By volunteers, not by Arduino. |
| [embedded-ai-harness](https://github.com/SensorsIot/Embedded-AI-Harness) | skill | firmware | referenced | MIT | — | 2026-12-24 | The agent flashes and tests real boards by itself, through a test bench that you build from a Raspberry Pi. |
| [embedded-debugger-mcp](https://github.com/Adancurusul/embedded-debugger-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | A stopped chip no longer controls its motors, so cut the motor power first. |
| [esp-idf-mcp](https://github.com/espressif/esp-idf) | mcp | firmware | referenced | Apache-2.0 | — | 2026-12-24 | Part of ESP-IDF since version 6.0; switch on the feature `mcp` when you install it. |
| [espressif-docs-mcp](https://mcp.espressif.com/) | mcp | firmware | referenced | proprietary | — | 2026-12-24 | Hosted by Espressif, so your questions go there. |
| [jlink-mcp](https://github.com/Klievan/jlink-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | Needs SEGGER's own software and an ARM Cortex-M chip. |
| [keysight-mcp](https://helpfiles.keysight.com/kmsic/English/keysight_mcp_for_instrument_control/Content/overview.html) | mcp | firmware | referenced | proprietary | — | 2026-12-24 | For Windows and Linux; on Linux only over the network. |
| [nordic-mcp](https://docs.nordicsemi.com/r/bundle/nordic-mcp/page/index.html) | mcp | firmware | referenced | proprietary | — | 2026-12-24 | Hosted by Nordic, so your questions go there. |
| [platformio-mcp](https://github.com/jl-codes/platformio-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | It writes to real boards; risky steps wait for a person's approval. |
| [rigol-mcp](https://github.com/erebusnz/rigol-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | By a volunteer, not by Rigol. |
| [saleae-mcp](https://docs.saleae.com/mcp/guides/getting-started) | mcp | firmware | referenced | proprietary | — | 2026-12-24 | Its maker calls it experimental. |
| [serial-mcp](https://github.com/qarnet/serial-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | It can write to any serial port, so a motor controller there obeys it too; its list of allowed ports limits that. |
| [siglent-sds-mcp](https://github.com/MagnusJohansson/siglent-sds-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | By a volunteer. |
| [sigrok-mcp-server](https://github.com/KenosInc/sigrok-mcp-server) | mcp | firmware | referenced | MIT | — | 2026-12-24 | The last change of its main branch is from 2026-05-20. |
| [stm32-mcp](https://github.com/shieldyguy/stm32-mcp) | mcp | firmware | referenced | MIT | — | 2026-12-24 | For macOS and Linux. |
| [wokwi-mcp](https://github.com/wokwi/wokwi-cli) | mcp | firmware | referenced | MIT | — | 2026-12-24 | Its maker calls it experimental. |
| [isaac-lab-skills](https://github.com/isaac-sim/IsaacLab) | skill | learning | referenced | BSD-3-Clause | — | 2026-12-24 | In the folder skills/ of Isaac Lab; its documents say not to copy them elsewhere. |
| [lerobot-mcp](https://github.com/noah-wardlow/lerobot-mcp) | mcp | learning | referenced | Apache-2.0 | — | 2026-12-24 | A small project by one person, checked by its maker with LeRobot 0.6.1; LeRobot is at 0.7.1. |
| [nvidia-skills](https://github.com/NVIDIA/skills) | skill | learning | referenced | Apache-2.0 | — | 2026-12-24 | Most of it is not about robots, so install single skills by name. |
| [nav2-mcp-server](https://github.com/ajtudela/nav2_mcp_server) | mcp | nav | referenced | Apache-2.0 | — | 2026-12-24 | QUIET: no change since 2026-05-22, and no release. |
| [backplane](https://github.com/BackplaneWorks/Backplane) | app | pcb | referenced | MIT | — | 2026-12-24 | Brings its own build of KiCad, and saves a format that stable KiCad 10 cannot open. |
| [cuprio](https://cuprio.dev/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Your design is on its servers. |
| [deeppcb](https://deeppcb.com/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Your board goes to its servers. |
| [drcy](https://allspice.io/drcy) | app | pcb | referenced | proprietary | — | 2026-12-24 | Part of AllSpice, a hosted service for hardware teams; prices only on request. |
| [easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent) | skill | pcb | referenced | MIT | — | 2026-12-24 | Its documents are in Chinese, with an English README. |
| [easyeda-api-skill](https://github.com/easyeda/easyeda-api-skill) | skill | pcb | referenced | none | — | 2026-12-24 | No licence found in its repository or its package file, so nothing of it may be copied. |
| [easyeda-cli-skill](https://github.com/easyeda/easyeda-cli-skill) | skill | pcb | referenced | Apache-2.0 | — | 2026-12-25 | Needs the desktop program of EasyEDA Pro, 4.1.70 or newer; the version in the browser has no command line. |
| [eda-agent](https://github.com/salitronic/eda-agent) | mcp | pcb | referenced | Apache-2.0 | — | 2026-12-24 | Its maker calls it experimental: some of its about 650 tools can crash Altium's script engine, so work on a copy. |
| [flux](https://www.flux.ai/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Your design is on its servers. |
| [heypcb-mcp](https://github.com/HeyPCB/heypcb-mcp) | mcp | pcb | referenced | MIT | — | 2026-12-24 | The checks run on your computer without an account. |
| [jitx](https://www.jitx.com/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Runs on your computer. |
| [kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) | mcp | pcb | referenced | AGPL-3.0 | — | 2026-12-24 | Its maker calls its signal, power and heat checks first estimates, no sign-off. |
| [kicad-mcp-server](https://github.com/mixelpixx/KiCAD-MCP-Server) | mcp | pcb | referenced | MIT | — | 2026-12-24 | It can write from the start. |
| [kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) | skill | pcb | referenced | MIT | — | 2026-12-24 | Eight agent skills and about 40 scripts for a KiCad board from spec to Gerbers, with 72 recorded mistakes from one two-layer robot controll… |
| [openpe](https://github.com/Open-Power-Electronics/OpenPE) | app | pcb | referenced | Apache-2.0 | — | 2026-12-24 | Open desktop workbench for power electronics on KiCad 10 files, with an agent, voltage drop, board heat, EMC screening and simulation. |
| [pcbl](https://github.com/dberget/pcbl) | app | pcb | referenced | Apache-2.0 | — | 2026-12-24 | A small language for circuit boards, made for AI agents, with a checker proved in Rattle. |
| [quilter](https://www.quilter.ai/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Free for personal and academic use, and for firms with fewer than 10 people and under $50,000 of sales a year. |
| [sheetsdata-mcp](https://github.com/octoco-ltd/sheetsdata-mcp) | mcp | pcb | referenced | MIT | — | 2026-12-24 | A hosted service; only its connectors are open. |
| [traceformer](https://traceformer.io/) | app | pcb | referenced | proprietary | — | 2026-12-24 | Your schematic goes to its servers; it says that it does not train on it. |
| [bagel](https://github.com/Extelligence-ai/bagel) | mcp | ros2 | referenced | Apache-2.0 | — | 2026-12-24 | It reads recordings on your computer and stays out of the robot's control loop. |
| [openrua](https://github.com/terminalworld/OpenRUA) | app | ros2 | referenced | Apache-2.0 | — | 2026-12-25 | By the authors of the paper of the same name (arXiv 2610.02459). |
| [robium](https://github.com/robium-ai/robium) | skill | ros2 | referenced | MIT | — | 2026-12-24 | Its setup makes a workspace with git checkouts and connects itself to the agents it finds. |
| [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) | mcp | ros2 | referenced | Apache-2.0 | — | 2026-12-24 | It moves a real robot in the same way as a simulated one, so check which one is connected, and keep a hand on the emergency stop. |
| [ros2-agent-kit](https://github.com/fujitatomoya/ros2-agent-kit) | skill | ros2 | referenced | Apache-2.0 | — | 2026-12-24 | A personal project of a ROS 2 maintainer, not an official one, and one month old when read. |
| [ros2-engineering-skills](https://github.com/dbwls99706/ros2-engineering-skills) | skill | ros2 | referenced | Apache-2.0 | — | 2026-12-24 | As a Claude Code plugin it adds hooks that run by themselves at each session; read hooks/hooks.json first. |
| [ros2-mcp](https://github.com/wise-vision/ros2_mcp) | mcp | ros2 | referenced | MPL-2.0 | — | 2026-12-24 | It can move a real robot. |
| [benchtop-mcp](https://github.com/4kwang17/benchtop-mcp) | mcp | sim | referenced | MIT | — | 2026-12-24 | One week old when read, by one person, without a release. |
| [isaac-sim-docs-mcp](https://github.com/NVIDIA-Omniverse/kit-usd-agents) | mcp | sim | referenced | Apache-2.0 | — | 2026-12-24 | In the folder source/mcp/isaacsim_mcp. |
| [isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) | mcp | sim | referenced | MIT | — | 2026-12-24 | By volunteers. |
| [isaac-sim-skills](https://github.com/isaac-sim/IsaacSim) | skill | sim | referenced | Apache-2.0 | — | 2026-12-24 | Comes with Isaac Sim in its folder skills/. |
| [mujoco-agent](https://github.com/agent-next/mujoco-agent) | mcp | sim | referenced | MIT | — | 2026-12-24 | Once called mujoco-mcp. |
| [robotics-antigravity-plugin](https://github.com/google-deepmind/robotics-antigravity-plugin) | plugin | sim | referenced | Apache-2.0 | — | 2026-12-24 | Google DeepMind's five robotics plugins for the Antigravity agent, 28 skills for MuJoCo, robot arms and printed hardware. |
| [agent-screenplay](https://github.com/gmpetrov/agent-screenplay) | app | video | referenced | MIT | — | 2026-12-24 | Scripted screen recordings from a JSON scenario, with zooms, callouts and captions, so a tutorial can be re-recorded when a ROS 2 distro ch… |
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | skill | video | referenced | MIT | — | 2026-12-24 | Its /breakdown skill is a labelled 3D exploded view (parts lift apart, leader lines to numbered labels) rendered through HyperFrames, a pat… |
| [claude-video-vision](https://github.com/jordanrendric/claude-video-vision) | mcp | video | referenced | MIT | — | 2026-12-24 | Same job as claude-video (an agent watches a video), as an MCP server. |
| [make-blender-education-video-skill](https://github.com/sunxiayi/make-blender-education-video-skill) | skill | video | referenced | MIT | — | 2026-12-24 | Mechanism explainers rendered in Blender, with a claim ledger for facts and one approved frame before the full render. |
| [makemyclip-editor](https://github.com/MakeMyClip/editor) | app | video | referenced | MIT | — | 2026-12-24 | Local footage clean-up (silences, retakes, transcript cuts, captions, loudness) with FCPXML export for the free DaVinci Resolve; no telemet… |
| [manim-skill](https://github.com/awesome-skills/manim-skill) | skill | video | referenced | MIT | — | 2026-12-24 | The lead for kinematics clips (frames, transforms, 3D orbits) in video-control-explainer, which explainroo cannot draw. |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | mcp | video | referenced | GPL-3.0 | — | 2026-12-24 | Once called blender-mcp. |
| [video-use](https://github.com/browser-use/video-use) | skill | video | referenced | MIT | — | 2026-12-24 | Edits real footage from word-level transcripts, with an edit list and a filmstrip-and-waveform check at each cut. |

### Rejected (8)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [claude-code-video-toolkit](https://github.com/digitalsamba/claude-code-video-toolkit) | app | video | referenced | MIT | — | 2026-11-19 | A workspace you clone and work inside, from script to MP4, built on Remotion with voices and models on paid cloud GPUs (Modal, RunPod, Elev… |
| [claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | skill | video | referenced | MIT | — | 2026-11-19 | Ten motion-design rules for Remotion films and a render-stills-and-look loop. |
| [fal-skills](https://github.com/fal-ai-community/skills) | skill | video | referenced | MIT | — | 2026-11-19 | Thirty-six skills for generating images, video, audio and 3D on fal.ai's paid hosted models; no local path; the genmedia CLI installs by cu… |
| [reanimate](https://github.com/NiazMorshed2007/reanimate) | skill | video | referenced | MIT | — | 2026-11-17 | Clones web UI animations into code; it does not make videos. |
| [remotion-skills](https://github.com/remotion-dev/skills) | skill | video | referenced | none | — | 2026-11-19 | Remotion's official skills, mirrored from the Remotion repo with no licence file of their own. |
| [take-one](https://github.com/talsiach/take-one) | skill | video | referenced | MIT | — | 2026-11-17 | Overlaps huashu-motion; aimed at product ads; 1-2 hours and 0.4-0.7M tokens per 30 s film; suggests paid services through affiliate links;… |
| [video-editor-skills](https://github.com/appariciojunior/video-editor-skills) | skill | video | referenced | CC-BY-NC-4.0 | — | 2026-11-19 | Twelve prose skills for editing talking-head videos through DaVinci Resolve Studio, which is paid (the free Resolve has no external scripti… |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | skill | video | referenced | Apache-2.0 | — | 2026-11-19 | Promo films of web and desktop products from 124 shot cards, built on Remotion. |

### Retired (2)

| Source | Kind | Area | Relation | Licence | Pinned | Checked | Notes |
|---|---|---|---|---|---|---|---|
| [konnect](https://github.com/mixelpixx/Konnect) | mcp | pcb | installed | AGPL-3.0 | v0.13.0 | 2026-12-23 | Upstream archived on 2026-11-02 and gone closed source, so v0.13.0 is the last open release. |
| [ros2-claude-code-template](https://github.com/harunkurtdev/ros2-claude-code-template) | skill | ros2 | distilled | Apache-2.0 | — | 2026-11-17 | Licence stated in its README only; the repo has no licence file GitHub recognises. |

### Triage notes

| Source | Read on | Entries | Pages | Waiting | Index only | Deferred | Rejected |
|---|---|---|---|---|---|---|---|
| [Awesome Robotics (ahundt)](ahundt-awesome-robotics.md) | 2026-12-25 | 120 | 11 | 1 | 0 | 0 | 108 |
| [Awesome CAN Bus](awesome-canbus.md) | 2026-11-26 | 255 | 3 | 0 | 56 | 0 | 196 |
| [awesome-claude-video-skills](awesome-claude-video-skills.md) | 2026-11-19 | 526 | 0 | 0 | 64 | 7 | 455 |
| [Awesome Embedded Resources for Developers](awesome-embedded-software.md) | 2026-11-26 | 268 | 3 | 0 | 141 | 0 | 124 |
| [Awesome Humanoid Robot Learning](awesome-humanoid-robot-learning.md) | 2026-12-25 | 174 | 4 | 18 | 0 | 0 | 152 |
| [Awesome Kicad](awesome-kicad.md) | 2026-11-26 | 87 | 11 | 0 | 46 | 0 | 30 |
| [Awesome Mobile Robotics](awesome-mobile-robotics.md) | 2026-11-18 | 533 | 23 | 0 | 441 | 0 | 69 |
| [Awesome Robot Descriptions](awesome-robot-descriptions.md) | 2026-11-17 | 161 | 54 | 0 | 54 | 0 | 4 |
| [Awesome Robot Learning](awesome-robot-learning.md) | 2026-11-18 | 56 | 12 | 0 | 35 | 0 | 9 |
| [awesome-robotic-tooling](awesome-robotic-tooling.md) | 2026-11-18 | 938 | 57 | 0 | 624 | 0 | 257 |
| [Awesome Robotics 3D](awesome-robotics-3d.md) | 2026-11-18 | 32 | 5 | 0 | 25 | 0 | 2 |
| [Awesome Robotics Datasets](awesome-robotics-datasets.md) | 2026-11-18 | 77 | 2 | 0 | 52 | 0 | 23 |
| [Awesome Robotics Foundation Models](awesome-robotics-foundation-models.md) | 2026-11-18 | 42 | 8 | 0 | 33 | 0 | 1 |
| [Awesome Robotics Libraries](awesome-robotics-libraries.md) | 2026-11-18 | 229 | 38 | 0 | 143 | 0 | 48 |
| [Awesome-Robotics-Manipulation](awesome-robotics-manipulation.md) | 2026-11-18 | 109 | 28 | 0 | 77 | 0 | 4 |
| [Awesome Robotics Projects](awesome-robotics-projects.md) | 2026-11-17 | 195 | 34 | 0 | 128 | 0 | 33 |
| [Awesome Robotics](awesome-robotics.md) | 2026-11-18 | 147 | 7 | 0 | 107 | 0 | 33 |
| [awesome-ros-mobile-robot](awesome-ros-mobile-robot.md) | 2026-11-17 | 191 | 34 | 0 | 128 | 0 | 29 |
| [Awesome Social Robots](awesome-social-robots.md) | 2026-11-17 | 92 | 11 | 0 | 45 | 0 | 36 |
| [Awesome URDF](awesome-urdf.md) | 2026-12-25 | 26 | 4 | 0 | 4 | 0 | 18 |
| [Cool Code CAD](cool-code-cad.md) | 2026-11-26 | 205 | 4 | 0 | 86 | 0 | 115 |
| [FreeCAD Addon Index](freecad-addons-index.md) | 2026-11-26 | 182 | 5 | 0 | 88 | 0 | 89 |
| [Awesome Physical AI (keon)](keon-awesome-physical-ai.md) | 2026-12-25 | 465 | 30 | 43 | 0 | 0 | 392 |
| [Official KiCad Addon Metadata Repository](kicad-pcm-index.md) | 2026-11-26 | 133 | 2 | 0 | 98 | 0 | 33 |
| [A list of resources, projects and products useful for robot electronics](list-of-robot-electronics.md) | 2026-11-26 | 66 | 5 | 0 | 39 | 0 | 22 |
| [MuJoCo Menagerie](mujoco-menagerie.md) | 2026-11-26 | 74 | 1 | 0 | 73 | 0 | 0 |
| [Awesome Physical AI (natnew)](natnew-awesome-physical-ai.md) | 2026-12-25 | 407 | 94 | 83 | 0 | 0 | 230 |
| [Robotics Coursework](robotics-coursework.md) | 2026-12-25 | 126 | 3 | 24 | 0 | 0 | 99 |
<!-- index:end -->
