---
type: tool
name: "Slicers: OrcaSlicer, PrusaSlicer, Bambu Studio"
summary: The program between a 3D model and the printer, and which of the three common free ones to take - OrcaSlicer for most printers, PrusaSlicer for Prusa and for scripts, Bambu Studio for a Bambu Lab printer over its cloud.
tags: [3d-printed, beginner-friendly]
keywords: [slicer, orcaslicer, orca-slicer, prusaslicer, bambu-studio, cura, g-code, gcode, 3mf, stl, 3d-printing, bambu-connect, klipper]
kind: tool
area: cad
support: documented
license: AGPL-3.0
links: {repo: "https://github.com/OrcaSlicer/OrcaSlicer", docs: "https://www.orcaslicer.com/wiki/", site: "https://www.orcaslicer.com/"}
version: {tested: , latest: 2.5.4, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# Slicers: OrcaSlicer, PrusaSlicer, Bambu Studio

A slicer cuts a 3D model into layers and writes the movements of the printer. All three here are free and open, under AGPL-3.0, and run on Windows, macOS and
Linux [1][2][3]. They are one family: Bambu Studio was made from PrusaSlicer, and OrcaSlicer from both [1].

## When to use it

| Your case | Take | Why |
|---|---|---|
| Most printers: Creality, Voron, QIDI, or several makes | **OrcaSlicer** 2.5.4 (2026-12-14) | ready settings for many printers, and test prints that find the right ones [1] |
| A Prusa printer, or slicing in a script | **PrusaSlicer** 2.9.8 (2026-12-10) | made by the printer's maker, for other printers too, with a command line [2] |
| A Bambu Lab printer, sent over its cloud | **Bambu Studio** 2.9.2 (2026-12-08) | the only one that newer printers obey without a detour [3][4] |

**Not sure? Take the one that your printer's maker names,** and change later. The model stays the same.

## Setup

Use only these addresses: [orcaslicer.com](https://www.orcaslicer.com/), the [releases of PrusaSlicer](https://github.com/prusa3d/PrusaSlicer/releases) and
the [releases of Bambu Studio](https://github.com/bambulab/BambuStudio/releases).

## Files for a robot

- **3MF is better than STL:** it knows its unit and can carry the settings. Many robots here give one, such as [SO-101](../../robots/so-101.md).
- **Bambu Studio reads STEP too** [3], so you can print a part without making a mesh first.

## How an agent works with it

**Not tried here.** OrcaSlicer and Bambu Studio slice from the command line, with the settings of the printer, the print and the filament as files [5][6];
PrusaSlicer has a command line as well [2]. An agent can then say how long a part takes and how heavy it gets. Servers that also start the printer are in the
[AI toolbox](../../build-with-ai/ai-toolbox/README.md#3d-printing). **Do not let an agent start a print that nobody sees:** a printer is hot.

## Traps

- **False sites.** OrcaSlicer's makers warn of copies of their site that lead to dangerous downloads [1].
- **Bambu Lab printers check who gives the order.** With the newer firmware, other programs start a print only through Bambu Connect, or in Developer Mode, which works only in
  your own network and without the cloud [4]. A print from the memory card works always [4].
- **Bambu's network plug-in is not open,** also when OrcaSlicer uses it [1][3].
- **AGPL counts on a server too.** Somebody who builds a service on a changed slicer owes its source. Your printed parts are not touched by it.
- **Look at the layers before you print.** Walls that are too thin are missing there first.

## Alternatives

UltiMaker Cura 5.14.1 (LGPL-3.0, 2026-12-08) [7], the usual one for UltiMaker printers. Which printer to buy:
[FDM printer](../../lab-tools/3d-printing/fdm-printer.md). How to draw parts that print well:
[the skill](../../../skills/cad-design-for-printing/SKILL.md).

## Sources

1. [OrcaSlicer: README](https://github.com/OrcaSlicer/OrcaSlicer), accessed 2026-12-25
2. [PrusaSlicer: README](https://github.com/prusa3d/PrusaSlicer), accessed 2026-12-25
3. [Bambu Studio: README](https://github.com/bambulab/BambuStudio), accessed 2026-12-25
4. [Bambu Lab wiki: third-party integration](https://wiki.bambulab.com/en/software/third-party-integration), accessed 2026-12-25
5. [OrcaSlicer wiki: actions of the command line](https://www.orcaslicer.com/wiki/cli/cli_actions.html), accessed 2026-12-25
6. [Bambu Studio wiki: command line](https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage), accessed 2026-12-25
7. [UltiMaker Cura: releases](https://github.com/Ultimaker/Cura/releases), accessed 2026-12-25
