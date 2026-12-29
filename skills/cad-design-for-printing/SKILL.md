---
name: cad-design-for-printing
description: >-
  Design FDM-printed robot parts, mostly in PETG: wall thickness, layer direction, overhangs, heat-set inserts and
  bolts through plastic, fits, splitting a part for the bed, and which test pieces to print before trusting a number.
  Use when drawing or changing a printed part, choosing how a part is fastened, setting a clearance or hole size, or
  deciding what to print first.
license: Apache-2.0
metadata:
  sources: []
  evidence: researched
  last_verified: 2026-12-23
---

# Designing for FDM printing

**None of these figures was measured on a printed part.** They are marked so that a guess is never read as a fact:
**design** = chosen or computed for a private 28 kg robot in 2026 and never tested; **general** = common practice, to
confirm on your printer.

## When to use

- Before drawing the first printed part: settle the printer's numbers.
- When a joint, a wall or a fit needs a number.

## Quick start

1. Put the [printer](../../wiki/lab-tools/3d-printing/fdm-printer.md) in `params.py`: bed, nozzle, line width, layer height, material and density.
2. Print the [test pieces](#checks) and replace the figures below with your own.
3. Check every part with `fits_within` ([cad-design-checks](../cad-design-checks/SKILL.md)). One that does not fit is split
   or redrawn, not squeezed.

Start from a 0.4 mm nozzle, 0.42 mm lines, 0.20 mm layers and PETG at 1.27 g/cm³ (design).

## Workflow

### Walls

- **Make a wall a whole number of lines.** At 0.42 mm, 2.4 to 3 mm is six or seven lines, so the lines fill it and there
  is no infill (design). Tell the slicer to fill walls with lines.
- Below about two lines a wall is a skin, not structure (general).
- **More walls beat more infill.** On the arms of an XLeRobot in PLA, 4 walls with 15 % infill bore 18.5 N before the joint gave way, 2 walls with 50 % infill 12.0 N and 2 walls with 15 % 11.1 N, five tries each; the
  4 walls weighed 16 % less than the 50 % infill. All three bent by about 2 mm: more walls made the part stronger, not measurably stiffer (measured, [Shaw and others, fig. 7](https://arxiv.org/abs/2603.09051)).
- A solid block prints hollow. Weigh it by its skins, walls and infill, not by volume times density.

### Layer direction

- **Layers hold to each other less well than along themselves.** Assume half: 25 MPa across against 45 to 53 MPa along
  for PETG (design). Lay the part so that loads run along the layers and never peel them apart.
- A panel printed standing and bent across its layers is the weak case. A computed 3 mm wall of that kind yielded, and
  4 mm was simpler than ribs (design).
- **Write each part's printing direction beside its dimensions** and design to it.
- Overhangs past about 45° need support (general). A chamfer beats a flat underside.
- PETG warps less than ABS but still lifts large flat parts: round the corners (general).

### Thin, light parts

For a drone's arm or guard, where each gram counts. Read on 2026-12-28, nothing printed.

- **A print service raises the thinnest wall with the size of the part.** [JLC3DP](https://jlc3dp.com/help/article/3d-printing-design-guideline) asks for nylon walls of 1.0 mm at 5 x 5 mm, 1.5 at 50 x 50 and 2.0 at 100 x 100. The "1 mm" on the material's own page holds for small
  parts. Ask before you count the grams.
- **Stiffness by the data sheets:** PLA 2.2 to 2.4 GPa, PETG 1.5 GPa, TPU 95A 9 MPa. TPU bends some 250 times more than PLA: good for a bumper, never for an arm.
- **Work out how an arm swings.** 5 x 5 mm, 45 mm long, with a motor of 6 g at its end: 129 Hz in PLA, 104 in PETG, 8 in TPU (computed: f = √(3·E·b·h³ / (12·L³·m)) / 2π). Height counts three times: 6 wide and 8 high in PETG gives 231 Hz.
- **Leave the seat of a small motor open at the bottom.** In a closed one a blow on the shaft drives it into the motor.

### Fastening into plastic

Decide first what the joint is for:

| Joint | Carries | Fasten with |
|---|---|---|
| Clamped | a clamping load | metal through the plastic: a sleeve with a nut on the far side, or a rivet nut in sheet metal |
| Locating | only its place | an M3 brass heat-set insert, tightened to 0.2 N·m at most (design, provisional) |

- A bolt cannot be tightened properly into a printed wall. An insert holds only part of the bolt's load, and PETG creeps
  under it. Predicted for M3: strips near 697 N, holds about 232 N once crept (design).
- A small robot's joints are mostly locating. Classify each one; do not copy a big robot's scheme.
- Insert boss: twice the insert's outside diameter, 2 mm of material under it, and a pocket 1 mm deeper than the insert
  for the melted plastic (design).

| Thread | Insert outside | Insert length | Pocket |
|---|---|---|---|
| M3 | 4.6 mm | 5.7 mm | 4.0 mm |
| M4 | 6.0 mm | 8.1 mm | 5.6 mm |
| M5 | 7.1 mm | 9.5 mm | 6.4 mm |
| M6 | 8.2 mm | 12.7 mm | 8.0 mm |

One typical insert a size. Read your insert's own datasheet before drawing the pocket.

### Fits

- A clearance or sliding fit: 0.2 mm a side. A pocket that only locates: 0.1 mm a side (design). Replace both with what your
  fit piece shows.
- Do not draw a hole at the bolt's own size: use the clearance size plus the fit.
- Where a motor shaft drives a wheel, prefer a metal hub.

### Splitting for the bed

Split along a line the shape already has, so that the seam is not a new feature. Keep the overlap inside the bed, and
work out the strength of the part again with its seam.

## Traps

- **Infill inside a thin wall** leaves gaps in the only structure the part has.
- **A nut nobody can reach:** if a joint needs one, keep it reachable from both sides.
- **A computed mass or strength is not a weighed or tested one.** Say which it is.

## Checks

Print these before trusting a number, and write down the date and the printer's settings:

| Test piece | It settles |
|---|---|
| holes and slides at several clearances | the 0.2 and 0.1 mm a side |
| M3 inserts: tightened to failure, pulled out, left under load, printed in the part's direction | the 0.2 N·m limit |
| the hub on the real motor shaft | the shaft's fit |
| the bare chassis with dead weights | that printed mounts hold the wheels true |

## Related

- [cad-design-checks](../cad-design-checks/SKILL.md)
- [A case for a bought board](../cad-freecad-scripting/SKILL.md#a-case-for-a-bought-board), from the maker's CAD file
- [Checks to keep before printing](../../wiki/guides/choose-ai-tools-for-robot-hardware.md#checks-to-keep-whichever-tool-you-use)
