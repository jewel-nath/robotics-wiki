---
name: diagram-figures
description: >-
  Choose how to draw a robot's figure - block diagram, power tree, wiring, state machine, exploded view, data flow,
  chart - and keep it true: which tool fits, the rules for names, numbers and status, and how to check the picture. Use
  when asked to draw, diagram or illustrate something for a robot's documents, paper or web page, before loading a
  drawing skill, or before saving a figure.
license: Apache-2.0
metadata:
  sources: [diagram-design, architecture-diagram]
  evidence: researched
  last_verified: 2026-12-23
---

# Figures for a robot

## When to use

- A figure is wanted for a document, a paper or a page, and it has to stay true as the robot changes.

## Quick start: pick the tool

| Figure | Draw it with | You get |
|---|---|---|
| One that lasts: block diagram, power tree, states, layers, exploded view, sequence | [diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT, an agent skill) | one HTML or SVG file, with geometry and accessibility checks |
| How the robot works, step by step: lidar to map to `/cmd_vel`, simulated or real | [architecture-diagram](https://github.com/konraddzbik/architecture-diagram-skill) (MIT, an agent skill) | a page to click through |
| A chart of computed or measured numbers | a Python script beside the study, reading the study's own numbers | an SVG the script writes again when a number changes |
| A board's drawing, a cable's wiring | a script that reads the design files | the same |
| A sketch drawn in chat that is worth keeping | [chat-figure.py](scripts/chat-figure.py), which embeds the chat's styles | an SVG or HTML file that stands alone |
| What the robot looks like | a [render of the CAD](../cad-freecad-parametric/SKILL.md#the-library), never drawn by hand | a PNG |

Neither drawing skill has been used here yet: this is from reading them (2026-11-10). A third, coleam00's excalidraw skill, was
turned down: it has no licence and does not check its own geometry. Install one from its own repository, and read its scripts
before running them.

## Workflow

1. **Look names up, do not make them up:** real topics with their message types, real pins, rails and part numbers.
2. **Each number carries its status:** computed, measured, assumed or open. An assumed mass must not look measured.
3. **Draw only what is decided.** What is open is dashed and says so.
4. **One idea a figure.** About nine boxes and twelve arrows at most; draw an overview and details instead of one crowded picture.
5. **Keep the source beside the picture,** and a line in the folder's README: what it shows, how it was made, the date.

## Traps

- **A chart placed by hand goes out of date and nobody notices.** Let a script draw every chart of numbers.
- **A scenes-and-glow style suits a page to click through, not a paper.**
- **PyMuPDF paints a translucent fill written as `#rrggbbaa` solid.** Use `fill-opacity`.

## Checks

Render the figure to PNG and look for text on text and text on lines:

```python
import pymupdf
pymupdf.open("figure.svg")[0].get_pixmap(dpi=110).save("figure.png")
```

## Related

- [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md): pictures and web models from the CAD
