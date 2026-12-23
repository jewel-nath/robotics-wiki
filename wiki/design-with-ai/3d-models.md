---
type: ai-design
name: Model parts in 3D with AI
summary: Every way to make a 3D model of a part with AI in December 2026 - agents that write FreeCAD, build123d or OpenSCAD, the AI links of Fusion, Onshape and SolidWorks, text-to-CAD services and mesh generators - what each has really shown, which is better for whom, and the steps from a caliper to a part that fits.
tags: [cad, 3d-model, freecad, build123d, cadquery, openscad, fusion, onshape, solidworks, mcp, claude-code, codex, text-to-cad, zoo, claude-3d-builds, meshy, 3d-printing, parametric, step, benchmark]
job: 3d-model
answer: An AI agent that writes the part as a script from sizes you measured, in FreeCAD for a whole robot or in build123d or OpenSCAD for a single part, and a small test print before the real one. Mesh generators are for looks only.
ways: 8
tools: 18
evidence: researched
last_verified: 2026-12-23
sources:
  - {url: "https://arxiv.org/abs/2611.02659", title: "Parametric CAD Bench v3 (agents working in FreeCAD), abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2612.06015", title: "CADAgentBench: LLM agents on whole mechanical engineering tasks, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2605.18430", title: "Text2CAD-Bench, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2605.10865", title: "BenchCAD, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2606.11152", title: "P3D-Bench, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2605.07807", title: "Text-to-CAD Evaluation with CADTests, abstract", accessed: 2026-12-23}
  - {url: "https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/", title: "Classmethod: a printed hook with Claude Code and OpenSCAD (August 2026)", accessed: 2026-12-23}
  - {url: "https://openai.com/index/accelerating-engineering-for-the-physical-world/", title: "OpenAI: Accelerating engineering for the physical world (2026-11-03)", accessed: 2026-12-23}
  - {url: "https://3dprintingindustry.com/news/review-meshy-ai-tested-across-six-practical-3d-modelling-tests-254447/", title: "3D Printing Industry: Meshy tested in six tasks", accessed: 2026-12-23}
  - {url: "https://vibehackers.io/blog/vibe-3d-printing", title: "Vibehackers: from prompt to plastic, a gyroid lamp", accessed: 2026-12-23}
  - {url: "https://github.com/earthtojake/text-to-cad", title: "text-to-cad: README, skills and privacy policy", accessed: 2026-12-23}
  - {url: "https://github.com/pzfreo/build123d-mcp", title: "build123d-mcp README", accessed: 2026-12-23}
  - {url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm", title: "Autodesk: Fusion's MCP servers", accessed: 2026-12-23}
  - {url: "https://www.onshape.com/en/features/featurescript-mcp", title: "Onshape: FeatureScript MCP server", accessed: 2026-12-23}
  - {url: "https://www.solidworks.com/product/solidworks-design/ai-virtual-companions", title: "SolidWorks: AI Virtual Companions", accessed: 2026-12-23}
  - {url: "https://zoo.dev/blog/announcing-zookeeper", title: "Zoo: announcing Zookeeper", accessed: 2026-12-23}
  - {url: "https://claude.com/resources/articles/claude-3d-builds", title: "Anthropic: Claude 3D Builds", accessed: 2026-12-23}
  - {url: "https://github.com/openai/community-plugins", title: "OpenAI community-plugins at a90599f: Physical Engineering 0.5.0-preview.3, with its drone example", accessed: 2026-12-23}
---

# Model parts in 3D with AI

For anyone who wants AI to help model a bracket, a case, a gripper or a whole robot. This page lists the ways to do
it in December 2026, what each has really shown, and which is better for whom. Everything was read on 2026-12-23.
Some results come from private builds that keep their CAD as scripts written by an agent; they say so.

## Short answer

- **Best for robot parts: an AI agent that writes the CAD as a script.** All sizes stand in one file, a change
  rebuilds everything, and a program can check the result. Take **FreeCAD** for a whole robot, and **build123d** or
  **OpenSCAD** for a single part.
- **You already work in Fusion, Onshape or SolidWorks:** stay there. Fusion and Onshape have their own link for an
  AI agent, and SolidWorks has AI built in.
- **You want a first shape and install nothing:** a text-to-CAD service such as Zoo or Claude 3D Builds.
- **Mesh generators such as Meshy are for figures and covers,** not for parts that must fit [9].
- **Give sizes, not photos.** In the clearest test, a hook modelled from photos looked nothing like the real one, and
  the one from measured sizes was used [7].
- **One part at a time.** Agents do single parts much better than assemblies [5].

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent that writes a script** | it writes Python or OpenSCAD, runs it, measures the part and looks at pictures of it | the script, with every size in it | **Made:** a shelf hook in use [7]; a small batch of a desktop device (maker) [8] | the part must fit, and will change |
| **2. An agent inside your CAD program** | it works in the open program by tool calls | your normal project | **Claimed** by the makers | your team already uses that program |
| **3. A text-to-CAD service** | you describe the part on a website | an editable model in Zoo; a solid without its history from Claude 3D Builds | **Claimed** by the makers | a first shape, a jig, a stand |
| **4. AI built into a big CAD program** | it suggests mates, finishes features, writes macros | your files | **Claimed** by the makers | you have the licence |
| **5. A mesh generator** | text or a picture becomes a mesh of triangles | a mesh; no sizes to change | **Checked:** a 25 mm cube with text on it was 2.9 mm wider than deep; a plain one was 0.008 mm off [9] | figures, covers, decoration |
| **6. From a drawing** | the agent reads a part drawing and rebuilds the part | the script or the model | **Checked:** 84.66 % of the points on 40 drawings, in FreeCAD [1] | you have the drawing and not the model |
| **7. An AI or a script that checks** | it measures walls, overhangs, overlaps and gaps | your model, unchanged | **Checked:** refused a 0.4 mm wall and a 0.1 mm slot, as it should (private build, 2026-11) | always |
| **8. Plain chat** | you ask, and draw it yourself | everything | not tested | choosing a material, a fit or a screw |

**Made:** it was built, and it worked. **Checked:** it passed the software's own checks only. **Claimed:** only the
maker says so. No part was found that AI designed and somebody measured against its drawing.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A whole robot, with many revisions | FreeCAD, written by an agent as scripts | assemblies, drawings and strength checks are in one free program, and you can open the result in its window |
| One printed part today | build123d or OpenSCAD with an agent | short scripts, quick to change |
| You use Fusion or Onshape | its own AI link | your project keeps its history |
| Nothing to install | Zoo, or Claude 3D Builds if you have a Claude plan | runs in the browser |
| A broken part to replace | a caliper first, then a script | photos give the idea, not the sizes [7] |
| A figure, a cover, a character's face | a mesh generator | looks matter and sizes do not |
| A part that holds weight or protects a person | a qualified person, and a real test | AI may help to draw it, not to approve it |

### FreeCAD, build123d or OpenSCAD?

| | FreeCAD | build123d | OpenSCAD |
|---|---|---|---|
| You write | Python, or work in its window | Python | its own small language |
| Gives STEP for a workshop | yes | yes | no, meshes only |
| A person can go on by hand | yes, in its window | only in code | only in code |
| Assemblies, drawings, strength | built in | through other tools, such as text-to-cad | no |
| For an agent | longer scripts and more [traps](../../skills/cad-freecad-scripting/references/traps.md); one benchmark runs in it [1] | reads well, on the same geometry kernel as FreeCAD | the simplest; used for the hook [7] |

FreeCAD and build123d share a kernel (OpenCASCADE), so a STEP file passes between them without loss.

### Scripts or tool calls?

For a robot, prefer scripts run without a window. The same script gives the same part next year: in a private build,
three robots' CAD was rebuilt after FreeCAD went from 1.1 to 26.3, and every number stayed the same (2026-12). Tool
calls into an open window are good for looking, and for finishing by hand.

## The tools

The numbers are those of the ways above. Versions are the newest found on 2026-12-23.

### 1. For an agent that writes scripts

| Tool | Licence | Know before you start |
|---|---|---|
| [FreeCAD](https://github.com/FreeCAD/FreeCAD) 26.3 | LGPL-2.1-or-later | runs scripts without a window. The wiki has tested recipes for [parts](../../skills/cad-freecad-scripting/SKILL.md) and [whole robots](../../skills/cad-freecad-parametric/SKILL.md) |
| [build123d](https://github.com/gumyr/build123d) | Apache-2.0 | real CAD solids from short Python |
| [CadQuery](https://github.com/CadQuery/cadquery) 2.8.0 | Apache-2.0 | its older relative; most research tests use it |
| [OpenSCAD](https://github.com/openscad/openscad) | GPL-2.0 | the last stable release is from 2021, so the hook was made with a daily build [7] |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) 0.11.30 | MIT | a plugin for Claude Code, Codex and many other agents. Writes build123d, shows the part, checks it for printing and cutting, and makes drawings. Its installer adds itself to every agent it finds and turns on automatic updates, and it reports usage counts until you turn that off [11] |
| [build123d-mcp](https://github.com/pzfreo/build123d-mcp) 0.3.93 | Apache-2.0 | the agent builds in small steps and measures each. Its maker reports valid parts going from 88 to 100 % on a public test [12] |

### 2. For an agent inside your CAD program

| Tool | Program | Know before you start |
|---|---|---|
| [freecad-mcp](https://github.com/neka-nat/freecad-mcp) 0.1.28 | FreeCAD | MIT. Works in the open window or without one. [Set-up](../../mcp/freecad.md) |
| [Fusion MCP servers](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm) | Autodesk Fusion | from Autodesk: one drives the open program, one reads project data, and [a third](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_autodesk_fusion_compute_mcp_html.html) runs Fusion in Autodesk's cloud |
| [FeatureScript MCP](https://www.onshape.com/en/features/featurescript-mcp) | Onshape | from Onshape's early-access programme: the AI writes custom features as code, with Claude, ChatGPT or Gemini [14] |
| [SolidCraft](https://github.com/tangency-labs/solidcraft) 0.70 | itself | an open CAD program with an agent link built in, MIT or Apache-2.0. Only begun in October 2026, with new versions every few days |
| [Adam](https://adam.new/) | Fusion, Inventor, Onshape, SolidWorks and others | a commercial agent that works in the program you have; only its maker's claims were found |

### 3. Text-to-CAD services

| Tool | Price | What you get |
|---|---|---|
| [Zoo Design Studio](https://zoo.dev/pricing) with its agent Zookeeper | free with a monthly allowance; the first paid plan was $20 a month at its launch [16] | an editable model, written in Zoo's own open language; reads and writes STEP |
| [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) | in Claude's Pro, Max and Ultra plans; beta | parts, a physics scene, an early stress estimate, print files and steps. STEP comes without its feature history [17] |

### 4. Built into a big CAD program

SolidWorks has two companions, AURA for questions and LEO for engineering work, metered by use [15]. Fusion has an AI
assistant of its own [13]. No independent test of either was found.

### 5. Mesh generators

[Meshy](https://www.meshy.ai/), [Tripo](https://www.tripo3d.ai/) and Tencent's Hunyuan3D are the best known. A reviewer of
Meshy concluded that it cannot make dimensionally precise parts, and that some meshes need repair before printing [9].

## What tests show

### Parts made with AI

| Part | AI and tools | Result | What a person did |
|---|---|---|---|
| Hook for a shelf, printed in PETG [7] | Claude Code, OpenSCAD | **Made.** From photos it failed and was thrown away. From measured sizes it was right, but its screw holes were too tight, twice | measured with a caliper, judged the pictures, drilled the holes out |
| Desktop device: case, board and firmware [8] | OpenAI's model | **Made** (maker), in a small batch. It took several rounds, because production limits, tolerances and assembly were not reliably respected | two people worked on it for under a week |
| Gyroid lamp, 90 mm [10] | Claude Code, build123d | **Checked.** The first version was a surface without thickness; the agent read the error and gave it a 1.5 mm wall | asked for it |
| Three robots as FreeCAD scripts (private build, 2026-12) | Claude Code | **Checked.** Over 200 checks pass, on two FreeCAD versions, with the same numbers | set the sizes and limits |

### Benchmarks

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Parametric CAD Bench v3 [1] | 100 tasks in FreeCAD: make a part, change it, rebuild it from a drawing | the best of 13 systems, Claude Code with Claude Opus 5.5, got 61.03 % of the points |
| CADAgentBench [2] | 200 tasks: rebuild real parts, and design parts that carry a load | the best of 11 agents got 75.0 % |
| Text2CAD-Bench [3] | 600 parts in three levels | general models failed to give a valid part in 4 to 20 % of the basic tasks, and all systems in 35 to 89 % of the advanced ones |
| BenchCAD [4] | 106 families of industrial parts | the outside is often right; fine structure is missing |
| P3D-Bench [5] | single parts and assemblies | assemblies are much harder: the parts do not come together |
| CADTests [6] | tests written for each request | a simple method that was guided by the tests beat the text-to-CAD methods of the day |

### What they agree on

1. **The shape is easy, the details are not.** Fillets, shells, lofts and sweeps fail or are swapped for plain
   extrusions [3][4].
2. **A valid part is not the right part.** Compare its sizes with your list, not only its picture.
3. **Checks help, and agents learn to please them.** In one test, designs passed the agent's own checks and then failed
   the judge's hidden ones [2]. Keep a few checks that the agent does not see.
4. **The printer has the last word.** Holes came out 0.2 mm too small, and a hole printed on its side needed still more
   room [7].

## Step by step

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Measure | asks for what is missing | measure every mating size with a caliper; say what the part does, what it touches, and how it will be made | each size is a number |
| 2. One file of sizes | gives every size a name in one place | read the list | no size is typed twice |
| 3. One part at a time | writes it, builds it, measures it back | look at pictures from several sides | it is one closed solid with the right outside sizes |
| 4. Together | places the parts and tests every pair for overlap and contact | ask how each part goes in, and with which tool | nothing overlaps, each part touches what holds it, and a screwdriver reaches each screw |
| 5. For the printer or the laser | checks walls, overhangs and the bed | choose the direction it is printed in | no wall is thinner than your printer can make |
| 6. A test piece | cuts out only the pocket or the hole, in the same direction | try the real part in it | it fits |
| 7. Print, measure, correct | puts the difference back into the file of sizes | measure the print | the next one fits without a drill |

The wiki's skills cover these steps: [FreeCAD by script](../../skills/cad-freecad-scripting/SKILL.md),
[a whole robot in scripts](../../skills/cad-freecad-parametric/SKILL.md), [design checks](../../skills/cad-design-checks/SKILL.md),
[design for printing](../../skills/cad-design-for-printing/SKILL.md) and
[FreeCAD through its server](../../skills/cad-freecad-mcp/SKILL.md).

**Rules to give the agent**

- Every size comes from the one file. The script is the source; STEP and STL are only its products.
- It measures the file it saved, not what it meant to draw.
- It may not change a limit so that a check passes.
- After any local fix, it runs all the checks again.

## Faults to look for

| Look for | What happened |
|---|---|
| a surface instead of a solid | the first lamp had no thickness at all [10] |
| holes that are too small | a 4.8 mm rod did not go into a 4.9 mm hole, only into a 5.0 mm one [7] |
| a shape copied from photos | it looked nothing like the real hook [7] |
| details swapped for simpler ones | sweeps and twists became plain extrusions [4] |
| a check that passes because a part is missing | a part that is not there overlaps nothing, so [test for contact too](../../skills/cad-design-checks/SKILL.md) (private build) |
| a fix that breaks something else | a wider propeller guard cut into a power lead, and only a check of the whole assembly showed it [18] |
| a script that fails in silence | FreeCAD's console can report success after a script has failed ([traps](../../skills/cad-freecad-scripting/references/traps.md)) |

## When the answer changes

- **Agents do assemblies as well as single parts,** or somebody measures AI-made parts against their drawings: trust
  them with more.
- **Fusion's or Onshape's link gets an independent test:** it may become the better choice for a team.
- **OpenSCAD makes a new stable release:** its daily build is no longer needed.

## Looked at and left out

| Tool | Why |
|---|---|
| Other FreeCAD servers | compared in the [set-up guide](../../mcp/freecad.md#others-looked-at) |
| CADAM | an open text-to-CAD app from Adam's makers (GPL-3.0); not read yet |
| Leo AI, Backflip | named in other lists; not read |

For the AI companies' own plugins for hardware work, see
[Choose AI tools for robot hardware](../guides/choose-ai-tools-for-robot-hardware.md).

## Sources

1. [Parametric CAD Bench v3, abstract](https://arxiv.org/abs/2611.02659), accessed 2026-12-23
2. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
3. [Text2CAD-Bench, abstract](https://arxiv.org/abs/2605.18430), accessed 2026-12-23
4. [BenchCAD, abstract](https://arxiv.org/abs/2605.10865), accessed 2026-12-23
5. [P3D-Bench, abstract](https://arxiv.org/abs/2606.11152), accessed 2026-12-23
6. [Text-to-CAD Evaluation with CADTests, abstract](https://arxiv.org/abs/2605.07807), accessed 2026-12-23
7. [Classmethod: a printed hook with Claude Code and OpenSCAD](https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/), August 2026, accessed 2026-12-23
8. [OpenAI: Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/), 2026-11-03, accessed 2026-12-23
9. [3D Printing Industry: Meshy tested in six tasks](https://3dprintingindustry.com/news/review-meshy-ai-tested-across-six-practical-3d-modelling-tests-254447/), accessed 2026-12-23
10. [Vibehackers: from prompt to plastic](https://vibehackers.io/blog/vibe-3d-printing), accessed 2026-12-23
11. [text-to-cad](https://github.com/earthtojake/text-to-cad): README, skills and privacy policy, accessed 2026-12-23
12. [build123d-mcp README](https://github.com/pzfreo/build123d-mcp), the maker's figures from June 2026, accessed 2026-12-23
13. [Autodesk: Fusion's MCP servers](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm), accessed 2026-12-23
14. [Onshape: FeatureScript MCP server](https://www.onshape.com/en/features/featurescript-mcp), accessed 2026-12-23
15. [SolidWorks: AI Virtual Companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions), accessed 2026-12-23
16. [Zoo: announcing Zookeeper](https://zoo.dev/blog/announcing-zookeeper), accessed 2026-12-23
17. [Anthropic: Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds), accessed 2026-12-23
18. [OpenAI community-plugins at a90599f](https://github.com/openai/community-plugins): Physical Engineering 0.5.0-preview.3, with its drone example, accessed 2026-12-23
