---
type: tool
name: KiCad
summary: A free, open program for schematics and circuit boards of any size, with its own rule checks, a 3D view and a command line; the first choice for a robot's own board, with or without an AI agent.
tags: [kicad, ai-agents]
keywords: [pcb, circuit-board, plugin, add-on, panel, assembly, footprint, kikit, kibot, interactive-html-bom, jlcpcb, stepup, kicad-python, ipc-api, schematic, eda, gerber, kicad-cli, drc, erc, bom, pick-and-place, spice, step, open-source]
kind: tool
area: pcb
support: first-class
license: GPL-3.0-or-later
links: {repo: "https://gitlab.com/kicad/code/kicad", docs: "https://docs.kicad.org/", site: "https://www.kicad.org/"}
version: {tested: 10.0.8, latest: 10.0.9, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry: kicad
evidence: built
last_verified: 2026-12-25
---

# KiCad

Draws a schematic, turns it into a board, checks both, and writes the files a factory needs. Free, without an account or a limit on size, and
your files stay on your computer.

## When to use it

- **For a board that will change** or that others should be able to edit: motor driver, sensor board, robot controller.
- **For work with an AI agent:** it has the best proved results ([PCB design with AI](../../build-with-ai/pcb-design/README.md)).
- **Not for the shortest way to an assembled board.** [EasyEDA](easyeda.md) has parts, stock and ordering in one place.

## Setup

KiCad runs on Windows, macOS and Linux [1]. The newest stable version is 10.0.9, from 2026-12-12; a first release candidate of 11.0.0 came out on
2026-12-16 [2].

**What you may do with it:** the program is under GPL-3.0 or later [3]. Its libraries of symbols and footprints are under CC BY-SA 4.0, with an
exception for designs: you may sell a board made with them, keep it closed, and need not name KiCad. Only who passes on the libraries themselves
must keep their licence [4].

## Files for a robot

`kicad-cli` writes them without a window [5]:

| You need | Command |
|---|---|
| the files for the factory | `kicad-cli pcb export gerbers`, `pcb export drill` |
| the files for assembly | `kicad-cli sch export bom`, `pcb export pos` |
| the board as a 3D part for your CAD | `kicad-cli pcb export step` |

## Helpers for one job

Seven free programs around KiCad. We tried them on 2026-12-25 with KiCad 10.0.8 on Windows, on StickHub, a small USB hub that comes with KiCad as an example.

| You want to | Take | What came out here |
|---|---|---|
| **solder by hand** and find each part | [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom) 2.13.0 (MIT) | one web page with the parts list and both sides of the board, in a second. A click on a row shows its pads, and you tick off what is placed |
| **order at JLCPCB with assembly** | [kicad-jlcpcb-tools](https://github.com/Bouni/kicad-jlcpcb-tools) 2026.12.10 (MIT): choose LCSC parts inside KiCad, then get the files with JLCPCB's angles | its window was not opened. Of its own tests for the factory files 175 passed; 3 on odd file names failed on Windows. It is not in KiCad's list of add-ons: add [its maker's address](https://github.com/Bouni/kicad-jlcpcb-tools#installation-) there |
| **put several boards on one panel** | [KiKit](https://github.com/yaqwsx/KiKit) 1.8.1 (MIT). KiCad's list of add-ons had only 1.6.0 on 2026-11-26 | a panel of four in two seconds, and factory files for JLCPCB. Mind [the trap](#traps) |
| **make all files with one command,** the same each time | [KiBot](https://github.com/INTI-CMNB/KiBot) 1.9.1 (AGPL-3.0): one YAML file names every output | Gerbers, drill file, parts list, positions and STEP. It is made for Linux and Docker. On Windows it needed `pip install lxml`, `PYTHONUTF8=1`, and `export_3d` in place of `step` |
| **fit the board into its case** | [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) (AGPL-3.0), an add-on of [FreeCAD](freecad.md#add-ons-for-a-robot) | the board with its parts stood in FreeCAD 26.3 after 8 seconds. Only the way from KiCad was tried, not the outline back. For the way there alone `kicad-cli pcb export step` is enough |
| **make a footprint by script** | [kicad-library-tools](https://gitlab.com/kicad/libraries/kicad-library-tools) (GPL-3.0 or later), by the makers of KiCad's own library | 352 footprints of JST plugs in one second, each the same as the file that KiCad ships. Change its numbers for a plug that is missing |
| **drive the open KiCad from Python** | [kicad-python](https://gitlab.com/kicad/code/kicad-python) 0.9.3 (MIT), the official client | it read the open board and moved a part by 1 mm. Switch on the API server under Preferences > Plugins. It needs a running KiCad; from KiCad 11 on, `kicad-cli` can take its place |

The Python programs that load a board (InteractiveHtmlBom, KiKit, KiBot) must run with KiCad's own Python, or they do not find `pcbnew`. This keeps them apart from KiCad:

```bash
uv venv --python "C:/Program Files/KiCad/10.0/bin/python.exe" --system-site-packages kicad-env
uv pip install --python kicad-env/Scripts/python.exe kikit InteractiveHtmlBom
kicad-env/Scripts/generate_interactive_bom --no-browser board.kicad_pcb
```

Circuits written as Python are on the page for [boards as code](../../build-with-ai/pcb-design/README.md#2-for-the-board-as-code), cables on that for [diagrams](../../build-with-ai/2d-drawing/README.md#5-and-6-diagrams).

## How an agent works with it

**Tried here, on 10.0.8.**

- Edit through its [MCP server](../../build-with-ai/ai-toolbox/README.md#copperpour), never as text: [the skill](../../../skills/pcb-kicad-mcp/SKILL.md)
  and [set-up](../../../mcp/copperpour.md).
- [Check a board by script](../../../skills/pcb-kicad-checks/SKILL.md), [get a second opinion](../../../skills/pcb-design-review/SKILL.md), and pass
  [the gate before the order](../../../skills/pcb-freeze-gate/SKILL.md).

## Traps

- **A board that passes KiCad's checks can still be wrong.** They ask if it is legal, not if it works.
- **Wait before you open your board in 11.** Older versions of KiCad do not open files that a newer one has saved, and tools for agents
  need time to follow. Try a copy.
- **A panel can break rules that the board keeps.** StickHub alone had 0 errors in DRC, our panels of four 32 to 82, by their settings: the holes along which the boards break apart were too near to each other, to vias and to copper at the edge.
  The 3D view also showed a tall capacitor over the next board, which no rule reports. Run DRC on the panel, and look at it.
- **What uses `pcbnew` in Python stops with KiCad 11,** which drops that interface [6]. Of the helpers above that concerns InteractiveHtmlBom, KiKit, KiBot and kicad-jlcpcb-tools: look for a new version before you change.
- **A STEP file without parts:** a footprint without a 3D model leaves a gap in the case you design around it.

## Alternatives

[EasyEDA](easyeda.md); the electronics part of [Fusion](fusion.md), which is small in the free version; Altium for companies. Boards written
as code are compared on the [PCB page](../../build-with-ai/pcb-design/README.md#2-for-the-board-as-code).

Robots with KiCad boards: [JPL Open Source Rover](../../robots/jpl-open-source-rover.md), [MABEL](../../robots/mabel.md) and
[Microban](../../robots/microban.md).

## Sources

1. [KiCad: system requirements](https://www.kicad.org/help/system-requirements/), accessed 2026-12-25
2. [KiCad blog: releases](https://www.kicad.org/blog/), accessed 2026-12-25
3. [KiCad: licences](https://www.kicad.org/about/licenses/), accessed 2026-12-25
4. [KiCad: licence of the libraries](https://www.kicad.org/libraries/license/), accessed 2026-12-25
5. [KiCad 10 documentation: command line](https://docs.kicad.org/10.0/en/cli/cli.html), accessed 2026-12-25
6. [kicad-python, README: the old Python bindings and KiCad 11](https://gitlab.com/kicad/code/kicad-python), accessed 2026-12-25
