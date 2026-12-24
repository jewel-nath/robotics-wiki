---
type: tool
name: build123d
summary: A free Python library that makes exact CAD parts from short scripts and writes STEP; the best choice for a single part that an AI agent writes and a workshop or a printer makes.
tags: [ai-agents, python, 3d-printed]
keywords: [cad, code-cad, cad-as-code, step, stl, 3mf, opencascade, brep, parametric, ocp, text-to-cad]
kind: library
area: cad
support: documented
license: Apache-2.0
links: {repo: "https://github.com/build123d/build123d", docs: "https://build123d.readthedocs.io/", site: }
version: {tested: , latest: 0.15.0, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# build123d

CAD without a window: a Python script builds the part, and out comes a real solid with exact faces, for a printer, a milling machine or a laser [1]. It
stands on Open Cascade, the geometry kernel that [FreeCAD](freecad.md) uses too.

## When to use it

- **A single part that an AI agent writes,** and that must fit. The sizes are Python variables, so a change is one line.
- **Parts by the dozen** that differ in one size, or parts in the same repository as the robot's code.
- **Not for somebody who wants to draw by hand,** and not for a whole robot with drawings: FreeCAD does both.

## Setup

`pip install build123d`, with Python 3.12 or newer. 0.15.0 is from 2026-12-18 [2]. A script shows nothing by itself: people add a viewer to VS Code,
an agent writes a picture.

## Files for a robot

It writes STEP, and STL or 3MF for the printer [3]. A workshop and every CAD program read the STEP.

## How an agent works with it

- **Plain Python is enough.** For pictures, checks before printing and drawings, [text-to-cad](../../build-with-ai/ai-toolbox/README.md#text-to-cad)
  works on it. Its checks were [tried here](../../../skills/cad-drawings-and-checks/SKILL.md), the modelling was not.
- An [MCP server](../../build-with-ai/ai-toolbox/README.md#build123d-mcp) by a volunteer builds in small steps and measures each. Only its maker's claims are known.
- How it compares: [3D CAD with AI](../../build-with-ai/3d-cad/README.md#freecad-build123d-or-openscad).

## Traps

- **The number before the dot is still 0.** Names change between versions, and an agent may write the old ones. Pin the version, and give the agent the
  [cheat sheet](https://build123d.readthedocs.io/en/latest/reference/cheat_sheet.html).
- **Older notes link to `gumyr/build123d`.** The project moved to its own organisation; the old address leads there.
- **A shape that looks right can be a skin without thickness.** Ask for one closed solid and its volume.

## Alternatives

[CadQuery](cadquery.md), its older relative: more examples, and used in most research tests. [OpenSCAD](openscad.md) is simpler, without STEP.

## Sources

1. [build123d repository: README and LICENSE](https://github.com/build123d/build123d), accessed 2026-12-25
2. [build123d on PyPI](https://pypi.org/project/build123d/), accessed 2026-12-25
3. [build123d documentation: import and export](https://build123d.readthedocs.io/en/latest/reference/import_export.html), accessed 2026-12-25
