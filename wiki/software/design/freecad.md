---
type: tool
name: FreeCAD
summary: A free, open CAD program for parts, assemblies and drawings that runs on every system and can be driven by Python scripts without a window; the first choice when an AI agent keeps a whole robot's CAD.
tags: [freecad, ai-agents, python, 3d-printed]
keywords: [add-on, workbench, fasteners, screws, gears, sheet-metal, unfold, cad, 3d-model, parametric, freecadcmd, step, stl, dxf, opencascade, open-source, part-design, techdraw]
kind: tool
area: cad
support: first-class
license: LGPL-2.1-or-later
links: {repo: "https://github.com/FreeCAD/FreeCAD", docs: "https://wiki.freecad.org/", site: "https://www.freecad.org/"}
version: {tested: 26.3.0, latest: "26.3", as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: script
registry: freecad
evidence: built
last_verified: 2026-12-25
---

# FreeCAD

A parametric CAD program: you draw a sketch, give it sizes, and change the sizes later [1]. It costs nothing, has no account and no cloud,
and everything it does can also be done from Python [1].

## When to use it

- **For a whole robot that an AI agent helps to design.** Parts, assembly, drawings and checks are in one free program.
- **For a product.** Nothing in its licence limits what you do with the parts you draw.
- **Not for the quickest first part.** [Onshape](onshape.md) and [Fusion](fusion.md) are easier to begin with; their free plans have conditions.
- **Not when a team works on one file at the same time.** Onshape does that.

## Setup

Installers for Windows, macOS and Linux are on its [release page](https://github.com/FreeCAD/FreeCAD/releases/latest). 26.3 came out on
2026-12-03 [2].

## Files for a robot

| You need | In FreeCAD |
|---|---|
| a file for a workshop or another CAD program | STEP, in and out ([recipes](../../../skills/cad-freecad-scripting/references/recipes.md)) |
| a file for the printer or the laser | STL, DXF |
| a URDF for ROS 2 | not by itself: the add-on [RobotCAD](robotcad.md) |
| a model for MuJoCo | the add-on [Assembly2MuJoCo](../../guides/get-from-cad-to-a-robot-model.md#after-assembly2mujoco), then mend masses and contact |

## Add-ons for a robot

Install them from the Addon Manager in the Tools menu.

| Add-on | For | What came out here, on 26.3 |
|---|---|---|
| [Fasteners](https://github.com/shaise/FreeCAD_FastenersWB) 0.6.08 (LGPL-2.1 or later) | screws, nuts, washers, threaded rods, heat-set inserts and standoffs by their standard | an M3 × 10 socket screw with a head of 5.5 mm, its nut, washer and heat-set insert, all valid solids. The thread is left out until you switch it on, which keeps the file light |
| [Gears](https://github.com/looooo/freecad.gears) 1.4.0 (GPL-3.0 or later) | spur, helical, bevel, worm, planetary and cycloid gears, racks, and pulleys for GT2, GT3 and HTD belts | a spur gear, a GT2 pulley and a cycloid gear. Gears of 20 and 30 teeth turned into each other without overlap. Backlash is 0 until you set it: give printed gears some |
| [SheetMetal](https://github.com/shaise/FreeCAD_SheetMetal) 0.8.31 (LGPL-2.1 or later) | bent brackets and chassis, unfolded to the flat piece for the laser | a 60 mm plate of 2 mm with a 20 mm flange unfolded to 84.398 mm, as the formula says for radius 2 mm and K-factor 0.4. Take the K-factor from your workshop. To unfold it wants the Python package `networkx`, which FreeCAD does not bring along: say yes when the Addon Manager offers it |
| [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) 11.09.6 (AGPL-3.0) | a circuit board with its parts, to build the case around it | a KiCad 10 board of 16.5 × 40 mm came in at its true size, with its parts, and went out as STEP ([KiCad](kicad.md#helpers-for-one-job)). It opens several message windows, so a script must close them |

All but StepUp can also be driven by a script without a window. The Addon Manager installs the newest state of each, not a release, so note the date.

## How an agent works with it

**Tried here, on 1.1.4 and 26.3.** The best way is a script run without a window: the same script gives the same part next year.

- [Write and debug scripts](../../../skills/cad-freecad-scripting/SKILL.md), [keep a whole robot as scripts](../../../skills/cad-freecad-parametric/SKILL.md)
  and [prove that it fits](../../../skills/cad-design-checks/SKILL.md).
- For looking and finishing in the open window: the [MCP server](../../build-with-ai/ai-toolbox/README.md#freecad-mcp) and its
  [set-up](../../../mcp/freecad.md).
- Which way is better for which part: [3D CAD with AI](../../build-with-ai/3d-cad/README.md).

## Traps

- **A script that fails can look like one that worked:** `freecadcmd` ends with exit code 0 after an error. This and the others are in the list of
  [traps](../../../skills/cad-freecad-scripting/references/traps.md).
- **An add-on made for 1.1 may not run on 26.3.** Read which versions its maker names before you update.

## Alternatives

[build123d](build123d.md) and [CadQuery](cadquery.md) use the same geometry kernel without a window. [OpenSCAD](openscad.md) is simpler and gives
meshes. [Fusion](fusion.md), [Onshape](onshape.md) and [SolidWorks](solidworks.md) are commercial.

Robots designed in it: [Upkie](../../robots/upkie.md) and [Thor](../../robots/angellm-thor.md).

## Sources

1. [FreeCAD repository: README and LICENSE](https://github.com/FreeCAD/FreeCAD), accessed 2026-12-25
2. [FreeCAD 26.3, release page](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3), accessed 2026-12-25
