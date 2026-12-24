---
name: cad-freecad-parametric
description: >-
  Keep a robot's CAD as scripts in git: one parameters module that holds every dimension, part modules, one assembly
  script that places, weighs, checks and saves, run headless by freecadcmd, with a small library for checks, colours,
  pictures and web models. Use when starting or changing a mechanical model, adding a part, changing a dimension,
  making a console-built .FCStd open visibly, drawing pictures or a GLB without FreeCAD's window, or deciding where a
  number or file belongs.
license: Apache-2.0
metadata:
  sources: [freecad, openharness]
  evidence: built
  last_verified: 2026-12-24
---

# Parametric CAD as scripts

**The script is the model. The `.FCStd` is a build product.** Change the script and rebuild; an edit made in the
window is lost on the next build. Anyone can run a script from git, and nobody can rebuild a file someone clicked
together. Used for three small robots and two large ones (private builds, 2026); rebuilt on FreeCAD 26.3.0 on
2026-12-23, three of them gave the same numbers as on 1.1.4, byte for byte.

## When to use

- Starting a robot's CAD, or changing any part or dimension in one kept this way.
- A file built by a script opens blank, or needs colours.
- Pictures or a 3D web page are wanted, and no one is there to click.

## Quick start

```
<robot>/mechanical/
  lib/params.py        every dimension, in one place (importable, so snake_case)
  lib/paths.py         where the folders are; no script joins its own __file__
  parts/               vendor and derived models, named <type>-<model>, never edited
  build/               build-<name>.py (the assembly) and one module per family of parts
  cad/                 the .FCStd files the build writes (not in git)
  out/                 the measured results as JSON (in git: a change in a number shows in the diff)
```

```bash
PYTHONDONTWRITEBYTECODE=1 "<FreeCAD>/bin/freecadcmd.exe" <robot>/mechanical/build/build-<name>.py
```

## Workflow

1. **One home for every number.** Frame, wheels, track, heights and hole sizes live in `params.py`; a part module
   imports them and never repeats one. In one build a slot was 18 mm in one file and 12 mm in another until a
   review caught it.
2. **Say what each number is** beside it: known (from a datasheet or a [caliper](../../wiki/lab-tools/hand-tools/README.md#caliper)), assumed, or to be decided. Keep
   vendor ratings apart from your own decisions.
3. **Put the standard tables there too:** clearance and tap sizes, inserts, washers, so a hole and its bolt cannot
   disagree.
4. **Use ROS's frame:** X forward, Y left, Z up, the origin on the floor under the drive axle. The same numbers then
   feed the URDF without a transform.
5. **Part modules draw shapes and return them.** They add nothing to a document, weigh nothing and print nothing.
6. **The assembly script does the rest:** adds the parts in a fixed order, applies the mass rule, runs the
   [checks](../cad-design-checks/SKILL.md), saves the file and writes the JSON. A part cannot be drawn one way and
   weighed another, because one place does both.
7. **A failed build must not replace the last good file.** Save it as `<name>.candidate.FCStd` until every check passes.
8. **Give a layout an explicit version** before a printed or cut part changes shape.
9. **Measure a heavy vendor model once,** into JSON that the builds read. Reading one robot's whole STEP took 9 to 14 minutes,
   too long for every build.
10. **Hold the documents to the numbers.** Keep a list of each figure a document quotes and the output it comes from, and a check that
    fails when the two differ. Without it the README keeps last month's weight.

A spreadsheet inside FreeCAD is a poor master: studies, checks and the simulation must read the numbers with no CAD
running. Write one from `params.py` if someone wants a table to look at, never the reverse.

## The library

In [scripts/](scripts/): put that folder on `sys.path` in the build script, after the robot's own `lib/`.

| Module | Does |
|---|---|
| `cad_checks.py` | measured checks: bounds, clearance, overlap, containment, bores, mass and centre, a scanner's view |
| `fcstd_gui.py` | makes a console-built `.FCStd` open visibly, with colours and transparency |
| `picture.py` | shaded pictures of shapes and meshes without FreeCAD's window (needs matplotlib) |
| `glb_writer.py` | writes the parts as one binary glTF for a web page, with frames a page can turn, such as an arm's joints |
| `so101_arm.py` | an [SO-101](../../wiki/robots/so-101.md) arm posed by its joints from its URDF and meshes, with fast kinematics for reach studies |

```python
from fcstd_gui import model_bbox, write_gui_document
doc.saveAs(path)
write_gui_document(path, [o.Name for o in doc.Objects], model_bbox(doc),
                   transparency={"lid": 40}, colours={"wheel": "#d03030"})
```

## Traps

- **A console-built file opens blank.** `freecadcmd` writes no `GuiDocument.xml`, so every object is hidden: a full
  tree above an empty view, and a status bar such as `10.53 mm x 4.14 mm`, which is the camera and not the model.
  `write_gui_document` fixes it, and is the only way a console script sets a colour.
- **FreeCAD does not read an open file again.** After a rebuild, close it, or reload it through the
  [MCP server](../cad-freecad-mcp/SKILL.md).
- **Several solids in one shape are several parts to a workshop.** Record how many there are, and each one's box.
- **An old dimension comes back** from a cached `.pyc` written in the same second as the edit: turn bytecode off.
- **More, with the numbers seen:** [cad-freecad-scripting's traps](../cad-freecad-scripting/references/traps.md).

## Checks

After a FreeCAD update, test the library, then rebuild and compare `out/*.json` with git:

```bash
"<FreeCAD>/bin/freecadcmd.exe" scripts/test-library.py
```

The last line must say `18 case(s), 0 failed`; the exit code is 0 either way. Pictures and GLB files change with the
version even when no number does.

## Related

- [cad-design-checks](../cad-design-checks/SKILL.md), [cad-design-for-printing](../cad-design-for-printing/SKILL.md),
  [cad-freecad-scripting](../cad-freecad-scripting/SKILL.md)
- [ros2-robot-description](../ros2-robot-description/SKILL.md) and [sim-mujoco](../sim-mujoco/SKILL.md), which read
  the same numbers
