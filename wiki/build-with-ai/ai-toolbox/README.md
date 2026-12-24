# AI Toolbox

MCP servers, skill sets, plugins and AI apps that help an agent to build robots, sorted by the job they do. **A row is not a
recommendation:** most of these tools were not tried here, only read about on their own pages.

Which way of working is better for whom is on the page of each job: [PCB design](../pcb-design/README.md), [3D CAD](../3d-cad/README.md),
[2D drawing](../2d-drawing/README.md) and [simulation](../simulation/README.md).

## How to read it

"Proof" says how far a result was proved. Where the word is a link, it leads to the skill that says what was tried here:

| Proof | Means |
|---|---|
| **Measured** | somebody built it and measured it |
| **Made** | it was built, and it worked |
| **Checked** | it was run here, and passed the software's own checks only |
| **Claimed** | only the maker says so, or somebody else tried it: then the page of the job tells of it |

- **Price** is that of the tool alone. The AI agent that uses it may cost money too. "Free with paid parts" means that some of its
  functions use a service or a plan that can cost money.
- **Last check** is the day when somebody last read its page, its licence and its newest version.
- **Tested here** is the version that was run for this wiki. Without one, none was.
- **The pictures** on the website are the makers' own: [whose each is, and its licence](../../../pictures/credits.yaml).

## Before you use one

A tool like these runs as you, with your files. They change every week, so check the one you want first, in the wiki's folder:

```bash
uv run tools/check_sources.py --before-use ID
```

The ID stands behind or under the name when it differs from it. Nothing new: go on. A newer version: read its release notes, and stay on the
version tested here until somebody has tried the new one. For a tool that nobody tried here, first go through
[Before you take something from outside](../../../sources/README.md#before-you-take-something-from-outside).

<!-- index:start -->
**28 tools.** One that does several jobs stands at each of them.

## CAD and drawings

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | Skill set | Draws block, state, layer and exploded diagrams as one web page or SVG, and checks their geometry and contrast | Claude Code, Codex, Cursor, draw.io | Free | MIT | [Checked](../../../skills/diagram-figures/SKILL.md) | 2026-12-24 | 2.6.153 |
| [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) `freecad-mcp` | MCP server | Lets an agent build and change a model in the open FreeCAD, look at it, run Python scripts and start a strength check | FreeCAD, any MCP client | Free | MIT | [Checked](../../../skills/cad-freecad-mcp/SKILL.md) | 2026-12-24 | 0.1.28 |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) `awesome-copilot` | Skill set | A large collection of add-ons for coding agents. For robots: a skill for FreeCAD scripts and one for parts to print | GitHub Copilot, FreeCAD | Free | MIT | Claimed | 2026-12-24 | — |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) `cli-anything` | Skill set | Gives desktop programs a command line that an agent can use, with a ready skill for each: FreeCAD, Blender, draw.io, 3MF files | FreeCAD, Blender, draw.io, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [Interactive Architecture Diagrams](https://github.com/konraddzbik/architecture-diagram-skill) `architecture-diagram` | Skill set | Makes a page that plays a system's data flow step by step, to click through; can be exported to Mermaid and draw.io | Claude Code, Gemini CLI, GitHub Copilot | Free | MIT | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## PCB design

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Copperpour](https://github.com/Copperpour/Copperpour) `copperpour` | MCP server | Lets an agent draw schematics, place and route the open board, run ERC and DRC, find JLCPCB parts and write factory files | KiCad 10, any MCP client | Free | AGPL-3.0 | [Checked](../../../skills/pcb-kicad-mcp/SKILL.md) | 2026-12-24 | 0.21.1 |
| [kicad-happy](https://github.com/aklofas/kicad-happy) | Skill set | Reviews a KiCad design before the order: supply voltages, filters, EMC risks; also finds parts, prices and datasheets | KiCad, Claude Code, Codex, GitHub Copilot | Free | MIT | [Checked](../../../skills/pcb-design-review/SKILL.md) | 2026-12-24 | 3.0.2 |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) | Skill set | Eight skills and about 40 scripts that lead an agent from the brief to Gerbers, with 72 mistakes made on a real robot board | KiCad 10, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) `openpe` | AI app | A desktop program for power electronics where you and an agent edit the schematic and the board, and simulate the circuit | KiCad 10 files, Codex, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [PCBL](https://github.com/dberget/pcbl) `pcbl` | AI app | A small language for circuit boards: the agent writes text, a compiler places and routes it, and a separate program checks it | KiCad files, Linux | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## Firmware and debugging

_No tool here yet._

## ROS 2

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## Simulation

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) `openpe` | AI app | A desktop program for power electronics where you and an agent edit the schematic and the board, and simulate the circuit | KiCad 10 files, Codex, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## Driving real robots

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |

## Robot learning

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## 3D printing

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) `awesome-copilot` | Skill set | A large collection of add-ons for coding agents. For robots: a skill for FreeCAD scripts and one for parts to print | GitHub Copilot, FreeCAD | Free | MIT | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |

## Test instruments

_No tool here yet._

## Parts and datasheets

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Copperpour](https://github.com/Copperpour/Copperpour) `copperpour` | MCP server | Lets an agent draw schematics, place and route the open board, run ERC and DRC, find JLCPCB parts and write factory files | KiCad 10, any MCP client | Free | AGPL-3.0 | [Checked](../../../skills/pcb-kicad-mcp/SKILL.md) | 2026-12-24 | 0.21.1 |
| [kicad-happy](https://github.com/aklofas/kicad-happy) | Skill set | Reviews a KiCad design before the order: supply voltages, filters, EMC risks; also finds parts, prices and datasheets | KiCad, Claude Code, Codex, GitHub Copilot | Free | MIT | [Checked](../../../skills/pcb-design-review/SKILL.md) | 2026-12-24 | 3.0.2 |

## Pictures and films

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | Skill set | Fifteen commands, each for one style of short upright film, among them a device that comes apart with every part labelled | Claude Code, macOS, Linux | Free | MIT | Claimed | 2026-12-24 | — |
| [claude-video-vision](https://github.com/jordanrendric/claude-video-vision) | MCP server | Lets Claude watch a video: it picks the frames for your question and gets the speech as text, on your computer or in the cloud | Claude Code | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) `cli-anything` | Skill set | Gives desktop programs a command line that an agent can use, with a ready skill for each: FreeCAD, Blender, draw.io, 3MF files | FreeCAD, Blender, draw.io, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [earshot](https://github.com/Leonxlnx/earshot) | AI app | Makes sound effects for films from an agent's words, and listens to a sound file and describes what is in it | Claude Code, any MCP client, Python | Free | MIT | Claimed | 2026-12-24 | — |
| [explainroo](https://github.com/vincentsch/explainroo) | AI app | Turns a script by the agent into a narrated explainer film with drawings; voice, timing and pictures are made on your computer | Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [huashu-motion](https://github.com/alchaincyf/huashu-motion) | AI app | The agent makes a product film with music from your words, and you click on a frame and write what to change | Claude Code, Codex, macOS | Free | MIT | Claimed | 2026-12-24 | — |
| [HyperFrames](https://github.com/heygen-com/hyperframes) `hyperframes` | AI app | Renders a web page with moving text, pictures or 3D models to an MP4, frame by frame; the agent writes the page | Claude Code, Codex, Cursor, Three.js | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Make Blender Education Video](https://github.com/sunxiayi/make-blender-education-video-skill) `make-blender-education-video-skill` | Skill set | Leads an agent through a film in Blender about how a machine works: facts with sources, one approved frame, then the film | Blender, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [MakeMyClip Editor](https://github.com/MakeMyClip/editor) `makemyclip-editor` | AI app | Cleans up a recording on your computer: cuts pauses and repeated takes, adds captions, and hands over to a video editor | Claude Code, any MCP client, DaVinci Resolve | Free | MIT | Claimed | 2026-12-24 | — |
| [manim-skill](https://github.com/awesome-skills/manim-skill) | Skill set | Teaches an agent to animate formulas, graphs, processes and turning 3D axes with Manim, and to look at drafts first | Manim, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [Screenplay](https://github.com/gmpetrov/agent-screenplay) `agent-screenplay` | AI app | Films a website or a desktop program from a short list of steps, and adds zooms, pointers, captions and a voice | Claude Code, Codex, Cursor | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [video-director](https://github.com/win4r/video-director) | Skill set | Teaches an agent to plan a short film in numbers and write it as code; two scripts check the plan and the finished film | Claude Code | Free | MIT | Claimed | 2026-12-24 | — |
| [video-use](https://github.com/browser-use/video-use) | Skill set | Cuts your own footage by its words: takes out pauses and slips, adds subtitles and evens the colours, then checks each cut | Claude Code, Codex, ElevenLabs | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Watch (claude-video)](https://github.com/bradautomates/claude-video) `claude-video` | Skill set | Lets an agent look at a video, from a link or a file: single frames with their time, and what is said as text | Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
<!-- index:end -->
