---
name: cad-freecad-scripting
description: >-
  Write and debug FreeCAD Python scripts run headless by freecadcmd: Part solids, booleans, fillets, sketches,
  sweeps, placement, shape checks, clearance and overlap, mass, STEP, STL and DXF export with a read-back, vendor
  STEP import, a case for a bought board from its CAD file, documents and a short FEA, with 15 tested recipes and
  30 traps. Use when writing a FreeCAD script, when drawing a case, bracket or mount for a bought part,
  when a boolean, sketch, export or clearance number looks wrong, before trusting freecadcmd's exit code, and
  after a FreeCAD update, to test that the recipes still hold.
license: Apache-2.0
metadata:
  sources: [freecad, awesome-copilot, openharness, cli-anything]
  evidence: built
  last_verified: 2026-12-29
---

# FreeCAD scripting

How to call FreeCAD correctly from a script. How to organise a whole robot's CAD as scripts is
[cad-freecad-parametric](../cad-freecad-parametric/SKILL.md). Run on FreeCAD 1.1.4 and 26.3.0, Windows.

- [references/recipes.md](references/recipes.md): 15 whole scripts, each with asserts.
- [references/traps.md](references/traps.md): what goes wrong, the number seen, and the fix.

## When to use

- A new part module, geometry check or export.
- A shape comes out valid but with the wrong volume, a clearance reads 0, a file opens blank.
- FreeCAD was updated: run the recipes before trusting an old script's result.

## Quick start

```bash
"<FreeCAD>/bin/freecadcmd.exe" script.py                 # Windows; freecadcmd on Linux
MY_CHOICE=v2 "<FreeCAD>/bin/freecadcmd.exe" script.py    # pass choices by environment variable
"<FreeCAD>/bin/freecadcmd.exe" -c "import FreeCAD; print(FreeCAD.Version()[:3])"
```

Start every script from this skeleton:

```python
"""What this script makes and checks. Run it with freecadcmd."""
import sys
import traceback

import FreeCAD as App
import Part


def main():
    shape = Part.makeBox(10, 20, 30)
    assert shape.isValid(), "bad shape"
    print("volume %.1f mm3, FreeCAD %s" % (shape.Volume, ".".join(App.Version()[:3])))


# At module level: freecadcmd names the module after the file, so an
# `if __name__ == "__main__":` block would never run.
try:
    main()
except Exception:
    traceback.print_exc()   # unguarded, freecadcmd prints one line, exits 0 and runs the file again
    sys.stdout.flush()      # sys.exit drops unflushed stdout when output is piped
    sys.exit(1)
```

## Rules that keep the numbers right

- **Compare a volume you worked out** with `shape.Volume`. A shape can be valid and wrong: a sweep round a sharp
  corner loses a leg and still says valid (trap 25).
- **Check every shape you measure or export:** `isValid()`, `check(True)`, at least one solid, volume above 0
  (recipe 5).
- **After `doc.recompute()`, read `obj.State`.** A failed feature keeps its old shape, so its volume still looks
  right (recipe 8).
- **A clash needs `common()`.** `distToShape` reads 0 for touching and overlapping parts alike. Use it for gaps, and
  `common().Volume` above a small threshold for clashes (recipe 6).
- **Measure with `optimalBoundingBox()`.** The plain `BoundBox` of a torus 76 mm across reads 82.26.
- **Booleans return a Compound.** Take `.Solids[0]`, and count the solids when one part is meant (recipe 2).
- **Faces with holes:** `Part.makeFace(wires, "Part::FaceMakerBullseye")`, never `Part.Face([outer, hole])`.
- **Select edges and faces by geometry,** not by index: indices change when the shape does.
- **`copy()` before moving** a shape you still need: `rotate` and `translate` change it in place.
- **Export, then read back** (recipes 9 and 10).
- **Vendor STEP headless only,** and expect some of it to be invalid (recipe 12).
- **GUI code needs PySide6.** Upstream examples written for PySide2 fail.

Prefer plain `Part` shapes stored in `Part::Feature` objects: the script is the record. Use Sketcher and PartDesign
only when a person must edit the saved file (recipe 4).

## A case for a bought board

Tried once from start to end, on 2026-12-29 with FreeCAD 26.3.0: a floor with four posts for a Raspberry Pi Pico. Nothing was printed.

1. **Find the file.** In the wiki's folder, two levels above this skill's own: `grep -i "raspberry-pi-pico" wiki/components/cad/README.md`. It gives a line for each board with
   that name: take the one of yours. It has the link to the STEP file, often in a `.zip` to unpack, and often the outline, the holes and the heights already. A link to `github.com/.../blob/...` is a page: take
   `raw.githubusercontent.com/...` without `/blob` for the file. A file behind a login is for the person to fetch.
2. **Ask the person to measure the real part first:** length and width, the distance of two holes, the highest part on both sides, and what is
   soldered on it, such as pin headers. Raspberry Pi writes beside its files that they are only a guide, and boards change without a new name.
3. **Measure the file.** It says which plate it took for the board: look whether that is right.

   ```bash
   FC_STEP=board.step FC_JSON=board.json FC_FLAT=flat.brep "<FreeCAD>/bin/freecadcmd.exe" scripts/measure-step.py
   ```

   `flat.brep` is the whole part laid flat, its lower left corner at 0, 0, as the numbers say. It comes only when a board was found. Use it and not the file as it came: many have their
   height along y, and turning one by hand put the USB plug of the Pico at the wrong end.
4. **Decide the room.** A side: 0.2 mm (chosen, not measured: [designing for printing](../cad-design-for-printing/SKILL.md#fits) says how to find
   your printer's). Under the board: more than the parts there, and about 3 mm where pins or solder come through. At each plug: the housing
   of the cable's plug, which is larger than the socket, and the bend of the cable behind it. Above: the highest part, and a hand's room
   where somebody plugs in wires.
   The numbers say at which edge a plug stands out, not where along it: read that in the maker's drawing or in `flat.brep`.
5. **Draw it** with [recipe 15](references/recipes.md). Its posts must keep clear of the walls and of the parts under the board.
6. **Check it against the part:** `common()` of the case and each solid of `flat.brep` is 0. Then look at a picture from
   [picture.py](../cad-freecad-parametric/scripts/picture.py): the first opening for the plug had cut into two posts, which no number had said.
7. **Say what is not checked:** the numbers are those of a drawing. Print the floor alone first and lay the board on it.

## Checks

After every FreeCAD update, before trusting an old result:

```bash
python scripts/run-recipes.py "<FreeCAD>/bin/freecadcmd.exe"
```

Each recipe runs in a process of its own; the whole set takes under a minute. On 26.3.0 all but the FEA pass.

## Related

- [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md), [cad-design-checks](../cad-design-checks/SKILL.md),
  [cad-freecad-mcp](../cad-freecad-mcp/SKILL.md)
