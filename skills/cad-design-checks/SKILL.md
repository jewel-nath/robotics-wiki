---
name: cad-design-checks
description: >-
  Prove with measured checks that a robot's CAD fits, clears, balances and sees: bounds, clearance, overlap, real
  bores, mass and centre, a lidar's view, STEP round trip, plus the faults an overlap check cannot see. Use when adding
  a check to a CAD build, choosing the limit a check should use, reviewing a layout before printing or cutting, or
  when a design looks fine and needs proof.
license: Apache-2.0
metadata:
  sources: [openharness, freecad]
  evidence: built
  last_verified: 2026-12-23
---

# CAD design checks

A model that looks right in the viewer proves nothing. Every claim a layout makes (it fits the bay, clears the wheel,
leaves the lidar's view open) becomes a check that **measures the shapes and can fail**. The checks are
[cad_checks.py](../cad-freecad-parametric/scripts/cad_checks.py), run inside FreeCAD by a build script
([cad-freecad-parametric](../cad-freecad-parametric/SKILL.md)). Each was seen to pass on a good shape and fail on a bad
one, on FreeCAD 1.1.4 and 26.3.0.

## When to use

- A build places parts, and someone will print, cut or buy from it.
- A review found a fault that every check had passed: add the check that would have caught it.

## Quick start

```python
import cad_checks as C
results = [
    C.fits_within("tub_on_bed", tub, [220, 220, 250], reason="the printer's bed"),
    C.clearance("wheel_to_body", wheel, body, 3.0, reason="tyre bulge and a stone"),
    C.no_overlap("battery_to_board", battery, board),
    C.bore("shaft_hole", hub, (0, 0, 10), (0, 0, -1), 6.1, 10, 3, reason="motor drawing: 6 mm shaft"),
]
for r in results:
    print(C.format_result(r))
ok = all(r.ok for r in results)
```

## The checks

| Function | Measures | Good to know |
|---|---|---|
| `single_solid` | valid, closed, one solid, volume above 0 | two separate boxes fail: a workshop sees two parts |
| `bounds` | size, and the corner's place if given | uses the tight box; the plain one overstates curves |
| `fits_within` | every solid fits an envelope in some straight orientation | a part that only fits diagonally counts as not fitting |
| `no_overlap` | shared volume | touching is allowed |
| `clearance` | closest distance **and** no shared volume | with a `maximum` it also proves that two parts touch |
| `contains` | volume of the payload outside the room | the room must be a solid, not a hollow shell |
| `bore` | the hole is empty **and** material surrounds it | fails for no hole, too small, too big, too near an edge |
| `mass_cg` | kg and centre of mass from volume and density | not for hollow prints: weigh those by a rule |
| `blocked_sectors` | the angles at which something stands in a scanner's height band | overstates each by up to one step, the safe way |
| `step_roundtrip` | size, place and volume survive an export | catches bad vendor and export geometry |

`bore` says nothing of threads, countersinks or tool access: model the access as a shape and use `no_overlap`.

**The lidar's view:** use the axis the lidar spins on as the centre, not the middle of its housing; the height band of
its window; and `r_min` at the housing's radius, so that it does not block itself. Give it every part, screws too.

## Rules that make a check worth having

1. **The limit comes from the brief or a measurement, never from the model.** A bore check whose diameter was read
   back from the bore cannot fail. Put the limit's source in `reason`.
2. **A reference shape is itself a claim.** Clearance to a board or motor proves nothing if the stand-in is smaller
   than the real part. Check the stand-in's size against the datasheet, and check the ends of a movement, not only the
   rest pose.
3. **Never loosen a tolerance to make a build pass.** `TOL = 0.02 mm` allows for measuring, not for making. Clearance for
   holes and prints belongs in the design.
4. **A pass means the listed checks passed,** not that the design is right.
5. **Never turn a failure into a pass by renaming it.** Leave it failing and visible, with its reason.

## Traps: what an overlap check cannot see

Three faults in one printed shell passed every overlap and clearance check, because a missing feature shares no volume:

| Fault | Why it passed | The check that catches it |
|---|---|---|
| mounting tabs were joined on, then removed by the next cut | a missing tab overlaps nothing | `clearance(part, shell, 0, maximum=0.05)`: it must touch; and the ring of material round each screw hole |
| motors could slide 10 mm along their axis | the saddle clears the motor, which is all that was asked | move the part 1 mm each way and require a hit |
| screw heads stood in the lidar's view | the screws were not modelled | fasteners are parts: draw them and pass them on |

- After joining and cutting in one function, test with `isInside` that a feature still exists.
- **Every held part gets a move-and-hit probe** in each direction it should be held.
- **After a local fix, run everything again:** the part you moved may now touch something else.

**Cost:** booleans are slow on dense shapes. Use plain stand-ins for vendor motors and boards, and keep the full STEP for
looking at.

## Checks

After a FreeCAD update, run
[test-library.py](../cad-freecad-parametric/scripts/test-library.py): each check must still pass and fail as it should.

## Related

- [cad-design-for-printing](../cad-design-for-printing/SKILL.md): walls, inserts, fits
- [cad-freecad-scripting](../cad-freecad-scripting/SKILL.md): clearance and overlap in plain FreeCAD (recipe 6)
- [Choose AI tools for robot hardware](../../wiki/guides/choose-ai-tools-for-robot-hardware.md#checks-to-keep-whichever-tool-you-use):
  what to check before printing, before power and before the first move
