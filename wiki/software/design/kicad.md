---
type: tool
name: KiCad
summary: A free, open program for schematics and circuit boards of any size, with its own rule checks, a 3D view and a command line; the first choice for a robot's own board, with or without an AI agent.
tags: [kicad, ai-agents]
keywords: [pcb, circuit-board, schematic, eda, gerber, kicad-cli, drc, erc, bom, pick-and-place, spice, step, open-source]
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
