---
type: tool
name: OpenSCAD
summary: A free program that turns a short script of boxes, cylinders and holes into a printable part; easy for a person or an AI agent to write, but it gives meshes and no STEP file.
tags: [ai-agents, 3d-printed, beginner-friendly]
keywords: [cad, code-cad, scad, csg, stl, 3mf, parametric, manifold, open-source, customizer]
kind: tool
area: cad
support: documented
license: GPL-2.0
links: {repo: "https://github.com/openscad/openscad", docs: "https://openscad.org/documentation.html", site: "https://openscad.org/"}
version: {tested: , latest: "2021.01", as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# OpenSCAD

You do not draw. You write what the part is, such as "a box, less a cylinder", and the program shows it [1]. Its language is small, so the text of a
bracket fits on one screen.

## When to use it

- **One printed part with a few sizes that change:** a hook, a holder, a spacer, a box.
- **Many models on the web can be changed by their sizes,** because their `.scad` text is shared.
- **Not for a part that a workshop makes, and not for a whole robot:** it has no STEP, no joints between parts and no drawings with
  measures. Take [build123d](build123d.md) or [FreeCAD](freecad.md).

## Setup

It runs on Windows, macOS and Linux [1]. **The stable version is from January 2021.** Its successor is nearly there: release candidate 1 of 2026.11 came out on
2026-12-15 [2]. Until then the project itself says to try the nightly build and to switch on its new engine, Manifold, which is much faster [3].

## Files for a robot

STL and OFF for the printer, DXF for flat shapes [1]. There is no way back: another CAD program sees triangles, not holes and faces.

## How an agent works with it

It reads one text file and writes one mesh, without a window: `openscad -o part.stl part.scad`. No server is needed. In the clearest test that
was found, an agent made a shelf hook this way, and it is in use: [the test](../../build-with-ai/3d-cad/tests.md#parts-made-with-ai).
**Not tried here.** What stays your job is on [the page of the steps](../../build-with-ai/3d-cad/steps.md).

## Traps

- **Round holes are polygons.** With few sides a hole comes out too small. Set `$fn` higher for holes that must fit.
- **A script for the nightly build** may not run in the version of 2021. Write down which one you used.
- **Two faces in the same place** leave a thin skin. Let a cutter stand out a little on both sides.

## Alternatives

[build123d](build123d.md) and [CadQuery](cadquery.md): Python instead of a language of its own, and STEP files.

## Sources

1. [OpenSCAD repository: README and COPYING](https://github.com/openscad/openscad), accessed 2026-12-25
2. [OpenSCAD: news](https://openscad.org/news.html), accessed 2026-12-25
3. [OpenSCAD: downloads](https://openscad.org/downloads.html), accessed 2026-12-25
