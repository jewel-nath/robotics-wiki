---
name: cad-freecad-scripting
description: >-
  Write and debug FreeCAD Python scripts run headless by freecadcmd: Part solids, booleans, fillets, sketches,
  sweeps, placement, shape checks, clearance and overlap, mass, STEP, STL and DXF export with a read-back, vendor
  STEP import, documents and a short FEA, with 14 tested recipes and 28 traps. Use when writing a FreeCAD script,
  when a boolean, sketch, export or clearance number looks wrong, before trusting freecadcmd's exit code, and
  after a FreeCAD update, to test that the recipes still hold.
license: Apache-2.0
metadata:
  sources: [freecad, awesome-copilot, openharness, cli-anything]
  evidence: built
  last_verified: 2026-12-23
---

# FreeCAD scripting

How to call FreeCAD correctly from a script. How to organise a whole robot's CAD as scripts is
[cad-freecad-parametric](../cad-freecad-parametric/SKILL.md). Run on FreeCAD 1.1.4 and 26.3.0, Windows.

- [references/recipes.md](references/recipes.md): 14 whole scripts, each with asserts.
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

## Checks

After every FreeCAD update, before trusting an old result:

```bash
python scripts/run-recipes.py "<FreeCAD>/bin/freecadcmd.exe"
```

Each recipe runs in a process of its own; the whole set takes under a minute. On 26.3.0 all but the FEA pass.

## Related

- [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md), [cad-design-checks](../cad-design-checks/SKILL.md),
  [cad-freecad-mcp](../cad-freecad-mcp/SKILL.md)
