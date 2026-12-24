---
name: cad-drawings-and-checks
description: >-
  Make a dimensioned PDF drawing of a part, check a part for 3D printing, laser cutting or sheet bending, and test a
  part's strength (FEA), from the STEP and DXF files your CAD already writes, with text-to-cad's `cad` command. Use when
  somebody needs a drawing for a workshop, before printing, cutting or bending a part, when asking whether a part will hold
  a load, or when setting up or updating `cad`.
license: Apache-2.0
metadata:
  sources: [text-to-cad]
  evidence: built
  last_verified: 2026-12-24
---

# Drawings and checks from STEP and DXF files

[text-to-cad](https://github.com/earthtojake/text-to-cad)'s `cad` command reads what your CAD writes, from FreeCAD, build123d
or anything else, and makes three things from it: a drawing, a check for making the part, and a stress check. This skill
does not model. Change a part in its own source, export it again, then draw and check again.

**Verified** here means run on Windows 11 with `cad` 0.11.16 on 2026-12-23 and 24. The newest release then was 0.11.30.

## When to use

- A workshop, a teacher or a teammate needs a part on paper, with sizes.
- Before printing a part, bending one from sheet, or sending a DXF to a laser cutter.
- You want a first answer to "will it hold?" before making it.

## Before use

Check that one source, in the wiki's folder, two levels above this skill's own:

```bash
uv run tools/check_sources.py --before-use text-to-cad
```

Nothing new: go on. A newer version: read its release notes, say what changed, and stay on the version tested here until somebody has
tried the new one. No network: say that it was not checked.
Without the wiki's folder, compare [its releases](https://github.com/earthtojake/text-to-cad/releases) with the version above.

## Quick start

Install it pinned, and by hand. Its own installer adds a plugin to every AI agent it finds and turns on automatic updates.

```bash
uv tool install cad==0.11.16
```

```bash
cad telemetry off && cad update auto off && cad plugin update auto off
```

Start its local server once, and stop it when you are done (`cad server stop`). The first run downloads its geometry kernel,
and the first stress check a mesher and CalculiX: about 820 MB in all, in `~/.cache/cad`.

```bash
cad server start
```

Then, in [scripts/](scripts/), write the test files and draw the first one. Both use the folder in `CAD_EXAMPLES_OUT`.

```bash
cad run known-cases.py && cad run plate-drawing.py
```

## Workflow

| You want | Command | Read |
|---|---|---|
| A drawing | `cad run plate-drawing.py`, changed for your part | the PDF, as a picture |
| A check before printing | `cad step dfm part.step --process printing --technology fdm --material petg` | walls, overhangs, sharp edges. It judges the part as it lies in the file; `--candidates` ranks other directions |
| A check before laser cutting | `cad dxf dfm part.dxf --thickness 3 --kerf 0.2` | features narrower than the cut. Without `--kerf` the cut's width is not judged. **A DXF does not hold the thickness or the material,** so write both in the file's name and in the order |
| A check before bending sheet | `cad step dfm part.step --process sheet --material aluminum --thickness 2 --bend-radius 2 --k-factor 0.42` | sharp corners, short flanges, holes too near a bend, and the size of the flat piece. Take the radius and K from the shop's table: with another K the flat piece has another size |
| A stress check | `cad step solve part.step` lists the faces; put them in a study like [cantilever-study.json](scripts/cantilever-study.json); add `--study study.json --out fea --json` | `result.json`: largest stress, bending, safety factor |

Exit 0 means it passed, 1 failed, 2 a wrong command, and **3 "not checked", which is never a pass.**

The makers' own pages, at the version used here: [every call for a drawing](https://github.com/earthtojake/text-to-cad/blob/1dba9d3/skills/engineering-drawing/references/sheet-api.md),
[the rules for sheet metal](https://github.com/earthtojake/text-to-cad/blob/1dba9d3/skills/cad/references/manufacturing-sheet-metal.md) and
[the study file for a stress check](https://github.com/earthtojake/text-to-cad/blob/1dba9d3/skills/fea/references/study-file.md).

**For a drawing**

1. Take every point from the geometry, never from a typed number, so a moved hole moves its dimension.
2. Assert what you expect, such as four holes at these centres. The script then stops when the part changes.
3. Turn the PDF into a picture and look at it (the text is drawn as lines, so it cannot be searched):

```bash
uv run --with pymupdf python -c "import fitz; fitz.open('plate-drawing.pdf')[0].get_pixmap(dpi=110).save('plate-drawing.png')"
```

**For a stress check**

1. Work out a simple case by hand first, such as a bar held at one end.
2. A STEP file holds no material: give stiffness, Poisson's ratio, yield strength and density from the datasheet. Units are
   mm, N, MPa and t/mm³.
3. Printed parts are weaker between their layers. Call the answer rough and keep a larger margin.

**To keep a drawing,** keep its script beside the part's and the PDF in git. The same part gives the same file, byte for byte, so the PDF
changes only when the part does. After a change, export the STEP again first: a drawing of an old STEP is wrong and does not say so.

## Traps

- **A true number can measure the wrong thing.** A dimension prints the distance between the two points it is given. In one
  drawing it joined the wrong pair of holes and printed a correct, useless 278.2 mm.
- **`face.center()` of a round hole is a point on its wall,** not the centre. The number between two such points can be right
  while its lines stand one radius off. Use `face.axis_of_rotation.position` (found here by looking at the picture).
- **Text can cross the frame.** Only views that leave the sheet stop the run. Look at the outer dimensions and at the label of the
  small 3D view; take a smaller scale or a larger sheet.
- **Only straight views:** no sections and no details. A sloped face looks shorter than it is.
- **A long title is cut without a warning.**
- **The limits in the checks are general practice,** from published guides, not your printer's or your cutter's.
- **The stress check is a first pass:** one push that does not move. No buckling, fatigue, impact or sliding contact.
- **`the cad server is not running`:** run `cad server start` first.

## Checks

Known cases. Run them after installing or updating `cad`; each must report this (verified 2026-12-23):

| Command | Must report |
|---|---|
| `cad step dfm thin-wall-box.step --process printing --technology fdm --material petg` | FAILED: 4 × `printing.wall_supported`, walls 0.4 mm |
| `cad step dfm plate.step --process printing --technology fdm --material petg` | OK, walls 6 mm |
| `cad dxf dfm narrow-slot.dxf --thickness 3 --kerf 0.2` | FAILED: `sheet.under_kerf` |
| `cad step dfm bracket.step --process sheet --material aluminum --thickness 2 --bend-radius 2 --k-factor 0.42` | OK: 1 bend, flat 86.4611 x 40 mm; by hand 56 + 26 + π/2 × (2 + 0.42 × 2) = 86.461 |
| the same for `sharp-bracket.step` | FAILED: `sheet.sharp_bend` |
| `cad step solve cantilever.step --study cantilever-study.json --out fea --json` | bending 0.572 mm; by hand 0.571 (F L³ / 3 E I). Stress 57.7 MPa inside and 63.3 at the held corner; by hand 60.0 |
| `cad run plate-drawing.py` | "pitch along X: 100 mm, thickness 6 mm", and the lines of the 100 through the holes' centres |

## Related

- [Make 2D drawings with AI](../../wiki/build-with-ai/2d-drawing/README.md) and [Simulate with AI](../../wiki/build-with-ai/simulation/README.md):
  the other ways, compared.
- [cad-design-checks](../cad-design-checks/SKILL.md): do parts fit, touch and go together?
- [cad-design-for-printing](../cad-design-for-printing/SKILL.md): walls, fits and inserts.
- [cad-freecad-scripting](../cad-freecad-scripting/SKILL.md): writing the STEP and DXF files from FreeCAD.
