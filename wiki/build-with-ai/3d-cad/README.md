---
type: ai-design
name: Model parts in 3D with AI
summary: Every way to make a 3D model of a part with AI in December 2026 - agents that write FreeCAD, build123d or OpenSCAD, the AI links of Fusion, Onshape and SolidWorks, text-to-CAD services and mesh generators - compared, and which is better for whom.
tags: [ai-agents, freecad, benchmark, 3d-printed]
keywords: [cad, 3d-model, build123d, cadquery, openscad, fusion, onshape, solidworks, mcp, claude-code, codex, text-to-cad, zoo, claude-3d-builds, meshy, 3d-printing, parametric, step]
job: 3d-model
answer: An AI agent that writes the part as a script from sizes you measured, in FreeCAD for a whole robot or in build123d or OpenSCAD for a single part, and a small test print before the real one. Mesh generators are for looks only.
ways: 8
tools: 18
evidence: researched
last_verified: 2026-12-23
---

# Model parts in 3D with AI

For anyone who wants AI to help model a bracket, a case, a gripper or a whole robot. This page compares the ways. How to do it, from a
caliper to a part that fits, is in [the steps](steps.md), and what was really made is in [the tests](tests.md). Everything was read on
2026-12-23.

## Short answer

- **Best for robot parts: an AI agent that writes the CAD as a script.** All sizes stand in one file, a change rebuilds everything, and a
  program can check the result. Take **FreeCAD** for a whole robot, and **build123d** or **OpenSCAD** for a single part.
- **You already work in Fusion, Onshape or SolidWorks:** stay there. Fusion and Onshape have their own link for an AI agent, and
  SolidWorks has AI built in. The limits of their cheap plans: [Fusion](../../software/design/fusion.md#price-and-terms), [Onshape](../../software/design/onshape.md#price-and-terms),
  [SolidWorks](../../software/design/solidworks.md#price-and-terms).
- **You want a first shape and install nothing:** a text-to-CAD service such as Zoo or Claude 3D Builds.
- **Mesh generators such as Meshy are for figures and covers,** not for parts that must fit [5].
- **Give sizes, not photos.** In the clearest test, a hook modelled from photos looked nothing like the real one, and the one from
  measured sizes was used [3].
- **One part at a time.** Agents do single parts much better than assemblies [2].

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent that writes a script** | it writes Python or OpenSCAD, runs it, measures the part and looks at pictures of it | the script, with every size in it | **Made:** a shelf hook in use [3]; a small batch of a desktop device (maker) [4] | the part must fit, and will change |
| **2. An agent inside your CAD program** | it works in the open program by tool calls | your normal project | **Claimed** by the makers | your team already uses that program |
| **3. A text-to-CAD service** | you describe the part on a website | an editable model in Zoo; a solid without its history from Claude 3D Builds | **Claimed** by the makers | a first shape, a jig, a stand |
| **4. AI built into a big CAD program** | it suggests mates, finishes features, writes macros | your files | **Claimed** by the makers | you have the licence |
| **5. A mesh generator** | text or a picture becomes a mesh of triangles | a mesh; no sizes to change | **Checked:** a 25 mm cube with text on it was 2.9 mm wider than deep; a plain one was 0.008 mm off [5] | figures, covers, decoration |
| **6. From a drawing** | the agent reads a part drawing and rebuilds the part | the script or the model | **Checked:** 84.66 % of the points on 40 drawings, in FreeCAD [1] | you have the drawing and not the model |
| **7. An AI or a script that checks** | it measures walls, overhangs, overlaps and gaps | your model, unchanged | **Checked:** refused a 0.4 mm wall and a 0.1 mm slot, as it should (private build, 2026-11) | always |
| **8. Plain chat** | you ask, and draw it yourself | everything | not tested | choosing a material, a fit or a screw |

Made, checked and claimed are three of [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved.
No part was found that AI designed and somebody measured against its drawing.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A whole robot, with many revisions | FreeCAD, written by an agent as scripts | assemblies, drawings and strength checks are in one free program, and you can open the result in its window |
| One printed part today | build123d or OpenSCAD with an agent | short scripts, quick to change |
| You use Fusion or Onshape | its own AI link | your project keeps its history |
| Nothing to install | Zoo, or Claude 3D Builds if you have a Claude plan | runs in the browser |
| A broken part to replace | a caliper first, then a script | photos give the idea, not the sizes [3] |
| A figure, a cover, a character's face | a mesh generator | looks matter and sizes do not |
| A part that holds weight or protects a person | a qualified person, and a real test | AI may help to draw it, not to approve it |

### FreeCAD, build123d or OpenSCAD?

| Item | FreeCAD | build123d | OpenSCAD |
|---|---|---|---|
| You write | Python, or work in its window | Python | its own small language |
| Gives STEP for a workshop | yes | yes | no, meshes only |
| A person can go on by hand | yes, in its window | only in code | only in code |
| Assemblies, drawings, strength | built in | through other tools, such as text-to-cad | no |
| For an agent | longer scripts and more [traps](../../../skills/cad-freecad-scripting/references/traps.md); one benchmark runs in it [1] | reads well, on the same geometry kernel as FreeCAD | the simplest; used for the hook [3] |

FreeCAD and build123d share a kernel (OpenCASCADE), so a STEP file passes between them without loss.

### Scripts or tool calls?

For a robot, prefer scripts run without a window. The same script gives the same part next year: in a private build, three robots' CAD was
rebuilt after FreeCAD went from 1.1 to 26.3, and every number stayed the same (2026-12). Tool calls into an open window are good for
looking, and for finishing by hand.

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#cad-and-drawings), with what it does, its price, licence and last
check. Here stands what matters for a part. A program that is no AI tool has its own link and licence here. The numbers are those of the
ways above, and versions are the newest found on 2026-12-23.

### 1. For an agent that writes scripts

| Tool | Know before you start |
|---|---|
| [FreeCAD](../../software/design/freecad.md) 26.3 (LGPL-2.1-or-later) | runs scripts without a window. The wiki has tested recipes for [parts](../../../skills/cad-freecad-scripting/SKILL.md) and [whole robots](../../../skills/cad-freecad-parametric/SKILL.md) |
| [build123d](../../software/design/build123d.md) (Apache-2.0) | real CAD solids from short Python |
| [CadQuery](../../software/design/cadquery.md) 2.8.0 (Apache-2.0) | its older relative; most research tests use it |
| [OpenSCAD](../../software/design/openscad.md) (GPL-2.0) | the last stable release is from 2021, so the hook was made with a daily build [3]; the next one is a [release candidate](../../software/design/openscad.md#setup) (2026-12-25) |
| [text-to-cad](../ai-toolbox/README.md#text-to-cad) 0.11.30 | writes build123d, shows the part, and checks it for printing and cutting. Its installer adds itself to every agent it finds and turns on automatic updates, and it reports usage counts until you turn that off [6] |
| [build123d-mcp](../ai-toolbox/README.md#build123d-mcp) 0.3.93 | builds in small steps and measures each. Its maker reports valid parts going from 88 to 100 % on a public test [7] |

### 2. For an agent inside your CAD program

| Tool | Program | Know before you start |
|---|---|---|
| [FreeCAD MCP](../ai-toolbox/README.md#freecad-mcp) | FreeCAD | works in the open window or without one. 0.1.28 was tested here; 0.1.35 is the newest (2026-12-24). [Set-up](../../../mcp/freecad.md) |
| [Autodesk's Fusion servers](../ai-toolbox/README.md#fusion-mcp) | Autodesk Fusion | one drives the open program, one reads project data [8], and [a third](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_autodesk_fusion_compute_mcp_html.html) runs Fusion in Autodesk's cloud |
| [Onshape's FeatureScript MCP](../ai-toolbox/README.md#onshape-featurescript-mcp) | Onshape | from its early-access programme: the AI writes custom features as code [9] |
| [SolidCraft](../ai-toolbox/README.md#solidcraft) 0.70 | itself | an open CAD program with an agent link built in. Only begun in October 2026, with new versions every few days. MIT or Apache-2.0, at your choice |
| [Adam](../ai-toolbox/README.md#adam) | Fusion, Inventor, Onshape, SolidWorks and others | a commercial agent with a small free plan, then [$40 or $200 a month](https://adam.new/pricing) (2026-12-24). Only its maker's claims were found |

### 3. Text-to-CAD services

| Tool | Price | What you get |
|---|---|---|
| [Zoo Design Studio](../ai-toolbox/README.md#zoo-zookeeper) with its agent Zookeeper [11] | [free with 20 minutes of the agent a month](https://zoo.dev/pricing), but then Zoo may train on your data; from $20 a month you can refuse (2026-12-24) | an editable model, written in Zoo's own open language; reads and writes STEP |
| [Claude 3D Builds](../ai-toolbox/README.md#claude-3d-builds) | in Claude's Pro, Max and Ultra plans; beta | parts, a physics scene, an early stress estimate, print files and steps. STEP comes without its feature history [12] |

### 4. Built into a big CAD program

[SolidWorks](../ai-toolbox/README.md#solidworks-ai-companions) has two companions, AURA for questions and LEO for engineering work, metered
by use [10]. Fusion has an AI assistant of its own [8]. No independent test of either was found.

### 5. Mesh generators

[Meshy](../ai-toolbox/README.md#meshy), [Tripo](../ai-toolbox/README.md#tripo) and Tencent's Hunyuan3D are the best known. A reviewer of
Meshy concluded that it cannot make dimensionally precise parts, and that some meshes need repair before printing [5].

## When the answer changes

- **Agents do assemblies as well as single parts,** or somebody measures AI-made parts against their drawings: trust them with more.
- **Fusion's or Onshape's link gets an independent test:** it may become the better choice for a team.
- **OpenSCAD makes a new stable release:** its daily build is no longer needed.

## Looked at and left out

| Tool | Why |
|---|---|
| Other FreeCAD servers | compared in the [set-up guide](../../../mcp/freecad.md#others-looked-at) |
| [CADAM](../ai-toolbox/README.md#cadam) | from Adam's makers. It writes OpenSCAD and gives meshes and DXF, no STEP. Read on 2026-12-24, not tried |
| Leo AI, Backflip | named in other lists; not read |

For the AI companies' own plugins for hardware work, see
[Choose AI tools for robot hardware](../../guides/choose-ai-tools-for-robot-hardware.md).

## Sources

1. [Parametric CAD Bench v3, abstract](https://arxiv.org/abs/2611.02659), accessed 2026-12-23
2. [P3D-Bench, abstract](https://arxiv.org/abs/2606.11152), accessed 2026-12-23
3. [Classmethod: a printed hook with Claude Code and OpenSCAD](https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/), August 2026, accessed 2026-12-23
4. [OpenAI: Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/), 2026-11-03, accessed 2026-12-23
5. [3D Printing Industry: Meshy tested in six tasks](https://3dprintingindustry.com/news/review-meshy-ai-tested-across-six-practical-3d-modelling-tests-254447/), accessed 2026-12-23
6. [text-to-cad](https://github.com/earthtojake/text-to-cad): README, skills and privacy policy, accessed 2026-12-23
7. [build123d-mcp README](https://github.com/pzfreo/build123d-mcp), the maker's figures from June 2026, accessed 2026-12-23
8. [Autodesk: Fusion's MCP servers](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm), accessed 2026-12-23
9. [Onshape: FeatureScript MCP server](https://www.onshape.com/en/features/featurescript-mcp), accessed 2026-12-23
10. [SolidWorks: AI Virtual Companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions), accessed 2026-12-23
11. [Zoo: announcing Zookeeper](https://zoo.dev/blog/announcing-zookeeper), accessed 2026-12-23
12. [Anthropic: Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds), accessed 2026-12-23
