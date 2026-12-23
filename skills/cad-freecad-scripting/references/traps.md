# FreeCAD traps

Each trap gives what goes wrong, the number seen where there is one, and the fix. All were seen with `freecadcmd` on
Windows: 1 to 24 on FreeCAD 1.1.4 (2026-11-03), the rest as marked. The [recipes](recipes.md) assert most of them, and
run on 26.3.0 too (2026-12-23), as trap 1 does.

## Running under freecadcmd

1. **An exception exits 0, and the file runs twice.** An uncaught exception,
   an `assert` included, prints one line, `Exception while processing file:
   NAME [message]`, with no traceback, then freecadcmd runs the file a second
   time and exits 0. A side-effect counter read 2 runs. A script that
   succeeds runs once. Fix: the guarded `main()` in SKILL.md.
2. **`sys.exit()` drops unflushed output.** With stdout sent to a file or a
   pipe, `print` lines before `sys.exit(3)` were lost. Call
   `sys.stdout.flush()` first.
3. **`__name__` is the file's name, not `"__main__"`.** A file `t01_env.py`
   saw `__name__ == "t01_env"`, so an `if __name__ == "__main__":` block never
   runs. Call `main()` at module level.
4. **Arguments are risky.** A plain word reaches `sys.argv`, but a word that
   names a `.py` file runs that file too, after the script, and an
   option-like word (`--layout`) makes freecadcmd refuse to start (exit 1,
   script not run). `script.py --pass --layout v2` hands everything after
   `--pass` through in `sys.argv`. An environment variable is the safer way to pass a
   choice.
5. **`freecadcmd -c "code"` behaves differently:** an exception there prints
   a traceback and exits 1.
6. **Console noise.** A recompute prints `Recompute...... (50 %)` progress,
   `exportStep` prints an OpenCASCADE statistics banner, some exports print
   `saving...... (0 %)` progress, and stdout and stderr interleave out of
   order. A script
   whose printed figures are parsed should print its own lines in a fixed
   format and let the reader skip the rest.

## GUI pieces in a console

7. **PySide2 is gone.** `import PySide2` fails; `PySide6` loads, and FreeCAD's
   `PySide` shim maps to Qt 6.8.3. Upstream examples written for PySide2
   (`exec_()`, `from PySide2 import ...`) need porting.
8. **No view objects.** `App.GuiUp` is `0`, `obj.ViewObject` is `None`, and
   `import ImportGui` raises "Cannot load Gui module in console application"
   (so STEP colours do not import). `import FreeCADGui` succeeds, but
   `GuiUp` stays 0. Colour and visibility of a console-built file go through
   [fcstd_gui.py](../../cad-freecad-parametric/scripts/fcstd_gui.py).

## Shapes

9. **Booleans return a Compound.** `cut`, `common` and `fuse` gave
   `ShapeType == "Compound"` even for one solid; `extrude` gave a `Solid`. A
   Compound has no `CenterOfMass`. Take `result.Solids[0]`, or weight several
   solids by volume.
10. **`Part.Face([outer, hole])` makes a bad face.** It kept the hole wire's
    direction: `isValid()` False, `check()` "Bad orientation of sub-shape",
    and the area 878.54 instead of 721.46 mm² (the hole added, not removed).
    `face.cutHoles([hole])` gave the same wrong area. Use
    `Part.makeFace([outer, hole], "Part::FaceMakerBullseye")` (or
    `"Part::FaceMakerCheese"`), or `Part.Face(outer).cut(Part.Face(hole))`.
    An upstream example shows the bad form.
11. **Moving a shape only sets its Placement.** `translate`, `rotate`,
    `translated` and `transformShape` change the shape's Placement, not its
    geometry. Assigned to a `Part::Feature`, that Placement becomes
    `obj.Placement`, and setting `obj.Placement` later throws the move away
    (X 20 became 0). `transformGeometry(matrix)`, a boolean result, or a
    shape made in place keep it (X stayed 20).
12. **A tight fillet "succeeds".** A 4 mm fillet on every edge of a 5 mm
    plate recomputed without error; its shape was invalid ("Self-intersecting
    wire") with 1329 mm³ on a 1000 mm³ box. Only a shape check catches it.
13. **`BoundBox` is loose on curves.** The hub-motor STEP read 179.68 mm
    across a 173.00 mm tyre; `optimalBoundingBox()` gave 173.00.

## Checks

14. **`distToShape` cannot see a clash.** It returns 0 for touching and for
    overlapping parts alike. For a part nested wholly inside a **Solid** it
    returns 0, but inside a **Shell** or a **Compound** (even one holding that
    solid) it returns the distance to the nearest face, 4.000 mm in the test.
    Pair it with `common().Volume`.
15. **A failed feature keeps its old shape.** `Part::Box` with `Length = 0`
    went `['Touched', 'Invalid']` ("Length of box too small") and still held
    the 1000 mm³ shape. Check `obj.State` after `doc.recompute()`.
16. **A sketch has no shape until the document recomputes.** After
    `sketch.solve()` returned 0, `sketch.Shape.isNull()` was True, and
    `Part.makeFace(sketch.Shape.Wires, ...)` raised "result shape is null".
17. **Vendor STEP can be invalid.** One hub motor's STEP imported with
    `isValid()` False; its driver's was valid. Do not trust a boolean
    against an invalid import; use its tight box as an envelope.
18. **`Import.insert` counts bodies twice.** It builds `App::Part` groups,
    origins and datum planes (272 objects for the 66-solid driver STEP).
    Summing every object's volume gave 340 639 mm³ against 155 038 mm³ from
    `Part.read`; root objects only gave 155 038.

## Export

19. **STL density is not stable by default.** For one r 20 x 10 mm
    cylinder, `Mesh.export` gave 500 facets and `shape.exportStl` 912; after
    a 0.01 mm `meshFromShape` on the same shape, `exportStl` reused that mesh
    (572 facets). `exportStl` writes ASCII STL, `Mesh` writes binary. Mesh
    with `MeshPart.meshFromShape` at a stated deviation.
20. **`Part.export` loses names.** Its STEP names the product "Open CASCADE
    STEP translator 7.8 2"; `Import.export` keeps each object's name. Both
    write AP214 (`AUTOMOTIVE_DESIGN`).
21. **`importDXF.export` writes R14 with the object name as the layer.** It
    works headless in 1.1.4. Given a 3D solid it writes every edge (28 lines
    and 8 circles for a two-hole plate), not a profile; pass the flat face.
22. **Saving over a file leaves a backup.** A second save wrote
    `NAME.YYYYMMDD-HHMMSS.FCBak` beside the `.FCStd`.

## FEM

23. **A renamed solver helper.** The upstream example calls
    `ObjectsFem.makeSolverCalculixCcxTools`; 1.1 has
    `makeSolverCalculiXCcxTools` (capital X) and `makeSolverCalculiX`.
24. **gmsh leaves temporary files, and 26.3 may leave no mesh.** On 1.1.4 each mesh
    leaves a `%TEMP%/fcfem_*` folder: remove `GmshTools(mesh).working_dir` after
    `create_mesh()`. On 26.3.0 that name is gone, and from a console
    `create_mesh()` returned no error with an empty mesh: check
    `mesh.FemMesh.VolumeCount` before solving.

## Also

25. **A sweep round a sharp corner loses a leg.** With the default transition, a
    50 + 30 mm path gave 2513 mm3 instead of 4021 and `isValid()` stayed True.
    Pass transition 1 or 2, and compare the volume with area times path length
    (recipe 14; 1.1.4 and 26.3.0).
26. **Reading a saved file with `zipfile` stops every later save (26.3.0).** Once a
    script had opened a saved `.FCStd` with Python's `zipfile`, each later
    `saveAs` in that run failed: "Failed to write all data to file Permission
    denied". Six saves without it worked, and so did a plain `open().read()`.
    Closing the document did not help. Save every document first, then read or
    change the files (seen 2026-12-23; not tried on 1.1).
27. **FreeCAD's own `python.exe` runs an ordinary script** with its own arguments, but
    `import Part` alone fails there. Append `os.path.dirname(sys.executable)` to
    `sys.path`, then `import FreeCAD` before `import Part` (1.1.4).
28. **A cached `.pyc` can bring an old dimension back:** one written in the same second as
    the edit is taken as current. Run builds with `PYTHONDONTWRITEBYTECODE=1`, though
    FreeCAD's own Python ignores it and leaves `__pycache__` folders (1.1.4).
29. **A STEP export can print warnings that change nothing (26.3.0):** `Cannot find RI for
    TopoDS_TSolid`, 273 times for one module, whose file read back as the same 308 valid
    solids. Believe the read-back (recipe 9), not the messages (seen 2026-12-23).
30. **Sizes move in their last places from one version to the next.** With the same solids,
    26.3.0 put a tight box up to 0.0003 mm, a loose box 0.012 mm and an area 0.0000007 cm2
    away from 1.1.4. Compare two versions within a tolerance, never for equality.
