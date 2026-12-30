# FreeCAD recipes

Every block below is a whole script, and its `assert` lines are the test. [run-recipes.py](../scripts/run-recipes.py)
takes each one out of this page and runs it with `freecadcmd`. All 14 but the last FEA check (13) pass on FreeCAD
26.3.0 (2026-12-23); 1 to 13 passed on 1.1.4 (2026-11-03). Copy a function, not the demo lines around it. Units are millimetres.

1. [Solids from primitives and profiles](#1-solids-from-primitives-and-profiles)
2. [Booleans](#2-booleans)
3. [Placement and rotation](#3-placement-and-rotation)
4. [A constrained sketch, headless](#4-a-constrained-sketch-headless)
5. [Shape health check](#5-shape-health-check)
6. [Clearance, interference and containment](#6-clearance-interference-and-containment)
7. [Mass properties](#7-mass-properties)
8. [Document: recompute, failed features, save](#8-document-recompute-failed-features-save)
9. [STEP export with a read-back check](#9-step-export-with-a-read-back-check)
10. [STL export at a stated deviation](#10-stl-export-at-a-stated-deviation)
11. [DXF from a flat face](#11-dxf-from-a-flat-face)
12. [Vendor STEP import](#12-vendor-step-import)
13. [A short linear FEA](#13-a-short-linear-fea)
14. [Sweep, loft and hollow](#14-sweep-loft-and-hollow)

## 1. Solids from primitives and profiles

```python
import math

import Part
from FreeCAD import Vector

# size first, then base point, then axis direction
plate = Part.makeBox(100, 60, 10, Vector(-50, -30, 0))
axle = Part.makeCylinder(4, 30, Vector(0, 0, 5), Vector(1, 0, 0))   # along +X
assert abs(plate.BoundBox.XMin + 50) < 1e-9 and abs(axle.BoundBox.XLength - 30) < 1e-9

# closed polygon -> face -> solid; repeat the first point to close it
pts = [Vector(0, 0, 0), Vector(40, 0, 0), Vector(40, 20, 0), Vector(0, 20, 0)]
outline = Part.makePolygon(pts + [pts[0]])
block = Part.Face(outline).extrude(Vector(0, 0, 5))
assert block.ShapeType == "Solid" and abs(block.Volume - 4000) < 1e-6

# a face with holes: let a face maker decide which wire is a hole
hole = Part.Wire(Part.makeCircle(5, Vector(20, 10, 0)))
holed = Part.makeFace([outline, hole], "Part::FaceMakerBullseye")
assert holed.isValid() and abs(holed.Area - (800 - math.pi * 25)) < 1e-6

# revolve a profile drawn in the XZ plane about Z
profile = Part.Face(Part.makePolygon([Vector(10, 0, 0), Vector(12, 0, 0), Vector(12, 0, 8),
                                      Vector(10, 0, 8), Vector(10, 0, 0)]))
ring = profile.revolve(Vector(0, 0, 0), Vector(0, 0, 1), 360)
assert abs(ring.Volume - math.pi * (12 ** 2 - 10 ** 2) * 8) < 1e-6

# fillet only the vertical edges
box = Part.makeBox(10, 10, 10)
vertical = [e for e in box.Edges
            if abs(e.Vertexes[0].Point.z - e.Vertexes[1].Point.z) > 1e-9]
assert len(vertical) == 4 and box.makeFillet(2, vertical).isValid()

# loose edges in any order -> groups that each make one wire
groups = Part.sortEdges([outline.Edges[i] for i in (2, 0, 3, 1)])
assert len(groups) == 1 and Part.Wire(groups[0]).isClosed()
```

## 2. Booleans

```python
import math

import Part
from FreeCAD import Vector

box = Part.makeBox(100, 60, 10)
pin = Part.makeCylinder(4, 30, Vector(50, 30, -10))
drilled, inter, joined = box.cut(pin), box.common(pin), box.fuse(pin)
assert all(s.ShapeType == "Compound" for s in (drilled, inter, joined))
part = drilled.Solids[0]                  # the solid itself, for CenterOfMass and export
assert len(drilled.Solids) == 1 and part.isValid()
assert abs(inter.Volume - math.pi * 16 * 10) < 1e-6
assert abs(part.Volume + inter.Volume - box.Volume) < 1e-6

# several tools in one call
holes = [Part.makeCylinder(3, 10, Vector(x, 30, 0)) for x in (20, 40, 60, 80)]
plate = box.cut(holes)
assert abs(plate.Volume - (box.Volume - 4 * math.pi * 9 * 10)) < 1e-6
stack = box.multiFuse([Part.makeBox(10, 10, 10, Vector(0, 0, 10)),
                       Part.makeBox(10, 10, 10, Vector(90, 0, 10))])
assert len(stack.Solids) == 1

# two boxes side by side fuse into one solid with split faces; removeSplitter joins them
merged = Part.makeBox(10, 10, 10).fuse(Part.makeBox(10, 10, 10, Vector(10, 0, 0)))
assert len(merged.Faces) == 10 and len(merged.removeSplitter().Faces) == 6
```

## 3. Placement and rotation

```python
import FreeCAD as App
import Part
from FreeCAD import Placement, Rotation, Vector


def near(a, b):
    return (a - b).Length < 1e-9


x = Vector(1, 0, 0)
assert near(Rotation(Vector(0, 0, 1), 90).multVec(x), Vector(0, 1, 0))   # axis, degrees
# Rotation(yaw, pitch, roll): about Z, then the new Y, then the new X
assert near(Rotation(90, 90, 0).multVec(x),
            Rotation(Vector(0, 0, 1), 90).multiply(Rotation(Vector(0, 1, 0), 90)).multVec(x))

# Placement(base, rotation): rotate about the origin, then move by base
p = Placement(Vector(100, 0, 0), Rotation(Vector(0, 0, 1), 90))
assert near(p.multVec(Vector(10, 0, 0)), Vector(100, 10, 0))
# Placement(base, rotation, centre): rotate about centre instead
pc = Placement(Vector(0, 0, 0), Rotation(Vector(0, 0, 1), 90), Vector(10, 0, 0))
assert near(pc.multVec(Vector(20, 0, 0)), Vector(10, 10, 0))
# a.multiply(b) applies b first, then a
move, turn = Placement(Vector(50, 0, 0), Rotation()), Placement(Vector(), Rotation(Vector(0, 0, 1), 90))
assert near(move.multiply(turn).multVec(x), Vector(50, 1, 0))

# translated()/rotated() return a moved copy; translate()/rotate() move in place.
# Both only change the shape's Placement, not its geometry.
box = Part.makeBox(10, 10, 10)
moved = box.translated(Vector(20, 0, 0))
assert box.BoundBox.XMin == 0 and moved.BoundBox.XMin == 20
baked = Part.makeBox(10, 10, 10).transformGeometry(Placement(Vector(20, 0, 0), Rotation()).toMatrix())

# A Part::Feature takes the shape's Placement as its own; a later obj.Placement replaces it
doc = App.newDocument("placement_demo")
for shape, x_after in ((moved, 0.0), (baked, 20.0)):
    obj = doc.addObject("Part::Feature", "Part")
    obj.Shape = shape
    obj.Placement = Placement(Vector(0, 0, 5), Rotation())
    assert abs(obj.Shape.BoundBox.XMin - x_after) < 1e-9
App.closeDocument(doc.Name)
```

## 4. A constrained sketch, headless

```python
import FreeCAD as App
import Part
import Sketcher
from FreeCAD import Vector


def plate_sketch(doc, name, w, h, hole_r):
    """A w x h rectangle on XY with its corner on the origin and a centred hole."""
    sk = doc.addObject("Sketcher::SketchObject", name)
    p = [Vector(0, 0, 0), Vector(w, 0, 0), Vector(w, h, 0), Vector(0, h, 0)]
    for i in range(4):
        sk.addGeometry(Part.LineSegment(p[i], p[(i + 1) % 4]), False)
    c = sk.addGeometry(Part.Circle(Vector(w / 2, h / 2, 0), Vector(0, 0, 1), hole_r), False)
    con = Sketcher.Constraint
    for i in range(4):                      # point 2 = end, 1 = start, 3 = centre
        sk.addConstraint(con("Coincident", i, 2, (i + 1) % 4, 1))
    for i, kind in enumerate(("Horizontal", "Vertical", "Horizontal", "Vertical")):
        sk.addConstraint(con(kind, i))
    sk.addConstraint(con("Coincident", 0, 1, -1, 1))      # geometry -1 = the axes, 1 = origin
    width = sk.addConstraint(con("DistanceX", 0, 1, 0, 2, w))
    sk.addConstraint(con("DistanceY", 1, 1, 1, 2, h))
    sk.addConstraint(con("Radius", c, hole_r))
    sk.addConstraint(con("DistanceX", -1, 1, c, 3, w / 2))
    sk.addConstraint(con("DistanceY", -1, 1, c, 3, h / 2))
    sk.renameConstraint(width, "width")
    return sk


doc = App.newDocument("sketch_demo")
sk = plate_sketch(doc, "Plate", 80.0, 50.0, 6.0)
assert sk.solve() == 0 and sk.DoF == 0 and sk.FullyConstrained
assert sk.Shape.isNull()                    # no shape until the document recomputes
doc.recompute()
want = 80 * 50 * 4 - 3.141592653589793 * 36 * 4

# plain Part: a face from the sketch's wires, extruded
solid = Part.makeFace(sk.Shape.Wires, "Part::FaceMakerBullseye").extrude(Vector(0, 0, 4))
assert abs(solid.Volume - want) < 1e-3

# PartDesign: a Body and a Pad stay editable in the saved file
body = doc.addObject("PartDesign::Body", "Body")
sk2 = plate_sketch(doc, "PadSketch", 80.0, 50.0, 6.0)
body.addObject(sk2)
pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile, pad.Length = sk2, 4.0
doc.recompute()
assert abs(pad.Shape.Volume - want) < 1e-3
sk2.setDatum("width", App.Units.Quantity("100 mm"))   # change a named dimension
doc.recompute()
assert abs(pad.Shape.Volume - (want + 20 * 50 * 4)) < 1e-3
App.closeDocument(doc.Name)
```

`Part::Extrusion` with `Base = sketch`, `DirMode = "Normal"`, `LengthFwd`,
`Solid = True` also works headless (1.1.4).

## 5. Shape health check

```python
import Part
from FreeCAD import Vector


def shape_problems(shape):
    """Why a shape is unfit to measure or export; [] when sound."""
    if shape.isNull():
        return ["null shape"]
    problems = []
    if not shape.isValid():
        problems.append("isValid() is False")
    try:
        shape.check(True)                   # deep check; raises with the reason
    except Exception as exc:
        problems.append("check(): " + str(exc).strip().splitlines()[0])
    if not shape.Solids:
        problems.append("no solid")
    elif shape.Volume <= 0:
        problems.append("volume %.3f" % shape.Volume)
    return problems


assert shape_problems(Part.makeBox(10, 10, 10)) == []

# negative: a bow-tie outline makes a self-intersecting face
bowtie = Part.Face(Part.makePolygon([Vector(0, 0, 0), Vector(10, 10, 0), Vector(10, 0, 0),
                                     Vector(0, 10, 0), Vector(0, 0, 0)]))
assert "check(): Self-intersecting wire" in shape_problems(bowtie)

# negative: Part.Face([outer, hole]) keeps the hole's direction, so the face is bad
outer = Part.makePolygon([Vector(0, 0, 0), Vector(40, 0, 0), Vector(40, 20, 0),
                          Vector(0, 20, 0), Vector(0, 0, 0)])
hole = Part.Wire(Part.makeCircle(5, Vector(20, 10, 0)))
bad = Part.Face([outer, hole]).extrude(Vector(0, 0, 3))
assert "isValid() is False" in shape_problems(bad)
```

## 6. Clearance, interference and containment

```python
import Part
from FreeCAD import Vector

TOUCH = 1e-3   # mm3; less shared volume than this is a face contact, not a clash


def gap(a, b):
    """Closest distance, mm. 0 for touching, overlapping AND (for solids) nested parts."""
    return a.distToShape(b)[0]


def overlap(a, b):
    """Shared volume, mm3. Boxes that miss cannot clash, so test them first."""
    if not a.BoundBox.intersect(b.BoundBox):
        return 0.0
    return a.common(b).Volume


def outside(payload, room):
    """Volume of payload outside room, mm3; room must be a solid, not a shell."""
    return payload.cut(room).Volume


base = Part.makeBox(100, 100, 10)
assert abs(gap(base, Part.makeBox(10, 10, 10, Vector(0, 0, 15))) - 5) < 1e-9
touching = Part.makeBox(10, 10, 10, Vector(0, 0, 10))
assert gap(base, touching) == 0 and overlap(base, touching) < TOUCH
# negative: a part pushed 2 mm into the base is caught by overlap, not by gap
clash = Part.makeBox(10, 10, 10, Vector(0, 0, 8))
assert gap(base, clash) == 0 and abs(overlap(base, clash) - 200) < 1e-6

# a part wholly inside a SOLID reads 0; inside a shell or a compound it reads the
# distance to the nearest face - only overlap() sees it
inner = Part.makeBox(2, 2, 2, Vector(40, 40, 4))
assert gap(base, inner) == 0
assert abs(gap(base.Shells[0], inner) - 4) < 1e-9
assert abs(gap(Part.Compound([base]), inner) - 4) < 1e-9
assert abs(overlap(Part.Compound([base]), inner) - 8) < 1e-6

room = Part.makeBox(50, 50, 50)
assert outside(Part.makeBox(10, 10, 10, Vector(5, 5, 5)), room) < TOUCH
assert abs(outside(Part.makeBox(10, 10, 10, Vector(45, 5, 5)), room) - 500) < 1e-6


def bore_ok(shape, entry, axis, r, depth, wall, tol=0.02):
    """The bore is empty AND material surrounds it; an empty probe in air fails."""
    start = entry + axis * tol
    core = Part.makeCylinder(r - tol, depth - 2 * tol, start, axis)
    ring = Part.makeCylinder(r + wall, depth - 2 * tol, start, axis).cut(
        Part.makeCylinder(r + tol, depth - 2 * tol, start, axis))
    return shape.common(core).Volume < TOUCH and ring.cut(shape).Volume < TOUCH


plate = Part.makeBox(40, 40, 6)
drilled = plate.cut(Part.makeCylinder(3.2, 6, Vector(20, 20, 0)))
z = Vector(0, 0, 1)
assert bore_ok(drilled, Vector(20, 20, 0), z, 3.2, 6, 2)
assert not bore_ok(plate, Vector(20, 20, 0), z, 3.2, 6, 2)      # no hole drilled
assert not bore_ok(drilled, Vector(80, 80, 0), z, 3.2, 6, 2)    # probe in air
```

## 7. Mass properties

```python
import Part
from FreeCAD import Vector


def mass_kg(shape, density_kg_m3):
    return shape.Volume * density_kg_m3 * 1e-9          # mm3 -> m3


def centre(solids):
    """Volume-weighted centre of several solids of one density."""
    vol = sum(s.Volume for s in solids)
    c = Vector(0, 0, 0)
    for s in solids:
        c += s.CenterOfMass * (s.Volume / vol)
    return c


a, b, c = 10.0, 20.0, 30.0
box = Part.makeBox(a, b, c)
v = a * b * c
assert (box.CenterOfMass - Vector(5, 10, 15)).Length < 1e-9
# MatrixOfInertia is about the centre of mass, per unit density: multiply by density
inertia = box.MatrixOfInertia
assert abs(inertia.A11 - v * (b * b + c * c) / 12) < 1e-6
assert abs(inertia.A33 - v * (a * a + b * b) / 12) < 1e-6
assert abs(box.PrincipalProperties["Moments"][0] - inertia.A11) < 1e-6
assert abs(mass_kg(box, 2700) - 0.0162) < 1e-9

# a Compound has no CenterOfMass - and every boolean result is a Compound
other = Part.makeBox(10, 10, 10, Vector(100, 0, 0))
joined = box.fuse(other)
assert joined.ShapeType == "Compound" and not hasattr(joined, "CenterOfMass")
assert (centre(joined.Solids) - centre([box, other])).Length < 1e-9
```

A printed part is not solid: weigh it by a rule for its walls, infill and material, not by volume times density.

## 8. Document: recompute, failed features, save

```python
import os
import tempfile

import FreeCAD as App
import Part


def broken_features(doc):
    """Recompute, then list features that failed. A failed feature KEEPS its old shape."""
    doc.recompute()
    return ["%s: %s" % (o.Name, o.getStatusString()) for o in doc.Objects
            if not o.isValid() or "Invalid" in o.State or "Touched" in o.State]


doc = App.newDocument("doc_demo")
box = doc.addObject("Part::Box", "Box")
box.Length, box.Width, box.Height = 20, 10, 5           # properties are Quantity, in mm
assert broken_features(doc) == [] and box.Length == 20 and float(box.Length) == 20.0

# negative: an impossible size fails, and the old shape stays behind
box.Length = 0
assert broken_features(doc) == ["Box: Length of box too small"]
assert abs(box.Shape.Volume - 1000) < 1e-6
box.Length = 20

# negative: a fillet too big for a 5 mm plate "succeeds" with a bad shape
fil = doc.addObject("Part::Fillet", "Fillet")
fil.Base = box
fil.Edges = [(i + 1, 4.0, 4.0) for i in range(12)]
assert broken_features(doc) == []                       # the recompute does not see it
assert not fil.Shape.isValid() and fil.Shape.Volume > box.Shape.Volume
doc.removeObject("Fillet")

plain = doc.addObject("Part::Feature", "Plain")         # holds a finished shape
plain.Shape = Part.makeCylinder(3, 10)
doc.recompute()
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "demo.FCStd")
    doc.saveAs(path)
    doc.save()                                          # saving over a file...
    assert any(f.endswith(".FCBak") for f in os.listdir(tmp))   # ...leaves a dated backup
    App.closeDocument(doc.Name)
    again = App.openDocument(path)
    assert [o.Name for o in again.Objects] == ["Box", "Plain"]
    assert again.getObject("Plain").ViewObject is None  # no GUI in freecadcmd
    App.closeDocument(again.Name)
```

## 9. STEP export with a read-back check

```python
import os
import tempfile

import FreeCAD as App
import Import
import Part
from FreeCAD import Vector


def write_step(shape, path, tol=1e-3):
    """Write STEP, read it back, fail if a solid, the size, the place or the volume moved."""
    shape.exportStep(path)
    back = Part.read(path)
    a, b = shape.BoundBox, back.BoundBox
    drift = max(abs(a.XMin - b.XMin), abs(a.YMin - b.YMin), abs(a.ZMin - b.ZMin),
                abs(a.XMax - b.XMax), abs(a.YMax - b.YMax), abs(a.ZMax - b.ZMax))
    assert back.isValid() and len(back.Solids) == len(shape.Solids), "STEP lost a solid"
    assert drift < tol, "STEP moved %g mm" % drift
    assert abs(back.Volume - shape.Volume) < max(tol, shape.Volume * 1e-6), "STEP volume changed"
    return back


def product_names(path):
    return [ln.split("'")[1] for ln in open(path, encoding="latin-1")
            if ln.startswith("#") and "PRODUCT('" in ln]


bracket = Part.makeBox(60, 40, 5).fuse(Part.makeBox(5, 40, 30, Vector(0, 0, 5)))
bracket = bracket.removeSplitter().cut(Part.makeCylinder(3.2, 5, Vector(30, 20, 0))).Solids[0]
with tempfile.TemporaryDirectory() as tmp:
    p = os.path.join(tmp, "bracket.step")
    write_step(bracket, p)
    assert "AUTOMOTIVE_DESIGN" in open(p, encoding="latin-1").read(2000)   # AP214

    # several objects: Import.export keeps their names, Part.export does not
    doc = App.newDocument("step_demo")
    for name, shape in (("Bracket", bracket), ("Spacer", Part.makeCylinder(5, 10, Vector(100, 0, 0)))):
        doc.addObject("Part::Feature", name).Shape = shape
    doc.recompute()
    named, plain = os.path.join(tmp, "named.step"), os.path.join(tmp, "plain.step")
    Import.export(doc.Objects, named)
    Part.export(doc.Objects, plain)
    assert {"Bracket", "Spacer"} <= set(product_names(named))
    assert "Bracket" not in product_names(plain)
    App.closeDocument(doc.Name)
```

## 10. STL export at a stated deviation

```python
import math
import os
import tempfile

import Mesh
import MeshPart
import Part
from FreeCAD import Vector


def write_stl(shape, path, deviation=0.05, angle_deg=10):
    """Mesh at a chosen deviation (mm), write, read back, and require a closed mesh."""
    mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=deviation,
                                  AngularDeflection=math.radians(angle_deg), Relative=False)
    mesh.write(path)                        # binary STL
    back = Mesh.Mesh(path)
    assert back.CountFacets > 0 and back.isSolid(), "STL is not a closed mesh"
    bb, mb = shape.BoundBox, back.BoundBox
    worst = max(abs(bb.XLength - mb.XLength), abs(bb.YLength - mb.YLength),
                abs(bb.ZLength - mb.ZLength))
    assert worst <= 2 * deviation + 1e-6, "STL size off by %.3f mm" % worst
    return back


part = Part.makeBox(60, 40, 5).cut(Part.makeCylinder(3.2, 5, Vector(30, 20, 0))).Solids[0]
with tempfile.TemporaryDirectory() as tmp:
    fine = write_stl(part, os.path.join(tmp, "part.stl"), deviation=0.01)
    assert abs(fine.Volume - part.Volume) < 1.0
    coarse = MeshPart.meshFromShape(Shape=Part.makeCylinder(20, 10), LinearDeflection=1.0,
                                    AngularDeflection=math.radians(30), Relative=False)
    assert coarse.CountFacets < 200
    # negative: an open shell is refused
    try:
        write_stl(Part.Shell(part.Faces[:-1]), os.path.join(tmp, "open.stl"))
        raise SystemExit("open shell passed the closed-mesh check")
    except AssertionError:
        pass
```

## 11. DXF from a flat face

```python
import os
import tempfile

import FreeCAD as App
import importDXF
import Part
from FreeCAD import Vector

outer = Part.makePolygon([Vector(0, 0, 0), Vector(80, 0, 0), Vector(80, 50, 0),
                          Vector(0, 50, 0), Vector(0, 0, 0)])
holes = [Part.Wire(Part.makeCircle(3.2, Vector(x, 25, 0))) for x in (15, 65)]
face = Part.makeFace([outer] + holes, "Part::FaceMakerBullseye")

doc = App.newDocument("dxf_demo")
obj = doc.addObject("Part::Feature", "PlateCut")       # the object name becomes the layer
obj.Shape = face                                       # pass a flat face, not the solid
doc.recompute()
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "plate.dxf")
    importDXF.export([obj], path)
    lines = [ln.strip() for ln in open(path, encoding="latin-1")]
    assert lines[lines.index("$ACADVER") + 2] == "AC1014"     # R14
    ents = lines[lines.index("ENTITIES"):]
    assert ents.count("LINE") == 4 and ents.count("CIRCLE") == 2 and "PlateCut" in ents

    back = App.newDocument("dxf_back")
    importDXF.insert(path, back.Name)
    back.recompute()
    edges = [e for o in back.Objects if hasattr(o, "Shape") for e in o.Shape.Edges]
    assert abs(sum(e.Length for e in edges) - sum(e.Length for e in face.Edges)) < 1e-6
    App.closeDocument(back.Name)
App.closeDocument(doc.Name)
```

A laser cutter that asks for another DXF version or for a layer of its own needs its own writer: this exporter gives neither.

## 12. Vendor STEP import

Headless only: a heavy vendor file blocks FreeCAD's window for minutes ([cad-freecad-mcp](../../cad-freecad-mcp/SKILL.md)).

```python
import os

import FreeCAD as App
import Import
import Part

path = os.environ["FC_STEP"]                      # a STEP file, by environment variable

# Part.read: one shape, fast, no names or colours - enough for an envelope
shape = Part.read(path)
loose, tight = shape.BoundBox, shape.optimalBoundingBox()
print("%s: %d solids, valid %s, %.0f mm3, tight box %.2f x %.2f x %.2f (loose %.2f wide)"
      % (os.path.basename(path), len(shape.Solids), shape.isValid(), shape.Volume,
         tight.XLength, tight.YLength, tight.ZLength, loose.YLength))

# Import.insert: one object per body, with the file's names, inside App::Part groups
doc = App.newDocument("vendor")
Import.insert(path, doc.Name)
inside = {c.Name for o in doc.Objects for c in (getattr(o, "Group", None) or [])}
roots = [o for o in doc.Objects if o.Name not in inside and hasattr(o, "Shape")]
root_volume = sum(o.Shape.Volume for o in roots if not o.Shape.isNull())
assert abs(root_volume - shape.Volume) < 1e-3 * shape.Volume   # count root objects only
App.closeDocument(doc.Name)
```

## 13. A short linear FEA

A cantilever checked against beam theory, in seconds. For a quick check, not a design's proof.

**FreeCAD 1.1 only.** On 26.3.0 the meshing step was rebuilt: `working_dir` is gone, and from a console `create_mesh()`
returns no error and leaves an empty mesh (2026-12-23). Check `mesh.FemMesh.VolumeCount` before solving anything.

```python
import os
import shutil
import tempfile

import FreeCAD as App
import ObjectsFem
import Part
from femmesh.gmshtools import GmshTools
from femtools import ccxtools

L, W, H, F, E = 100.0, 10.0, 10.0, 100.0, 70000.0      # mm, mm, mm, N, MPa


def face_at_x(obj, x):
    """'FaceN' of the face lying flat at X = x."""
    for i, f in enumerate(obj.Shape.Faces):
        if abs(f.BoundBox.XMin - x) < 1e-6 and abs(f.BoundBox.XMax - x) < 1e-6:
            return "Face%d" % (i + 1)
    raise ValueError("no face at X=%g" % x)


work = tempfile.mkdtemp()
doc = App.newDocument("fem_demo")
beam = doc.addObject("Part::Feature", "Beam")
beam.Shape = Part.makeBox(L, W, H)
analysis = ObjectsFem.makeAnalysis(doc, "Analysis")
solver = ObjectsFem.makeSolverCalculiXCcxTools(doc, "Solver")
analysis.addObject(solver)
mat = ObjectsFem.makeMaterialSolid(doc, "Aluminium")
m = mat.Material
m.update({"Name": "Al", "YoungsModulus": "%g MPa" % E, "PoissonRatio": "0.33",
          "Density": "2700 kg/m^3"})
mat.Material = m
analysis.addObject(mat)
fixed = ObjectsFem.makeConstraintFixed(doc, "Fixed")
fixed.References = [(beam, face_at_x(beam, 0.0))]
analysis.addObject(fixed)
load = ObjectsFem.makeConstraintForce(doc, "Load")
load.References = [(beam, face_at_x(beam, L))]
load.Force = "%g N" % F
load.Direction = (beam, ["Edge1"])                     # Edge1 of makeBox runs along Z
load.Reversed = True                                   # so the load points down
analysis.addObject(load)
mesh = ObjectsFem.makeMeshGmsh(doc, "Mesh")
mesh.Shape = beam
mesh.CharacteristicLengthMax = "3 mm"
mesh.ElementOrder = "2nd"
analysis.addObject(mesh)
doc.recompute()

tool = GmshTools(mesh)
err = tool.create_mesh()
shutil.rmtree(tool.working_dir, ignore_errors=True)   # gmsh leaves %TEMP%/fcfem_* otherwise
assert not err, err
fea = ccxtools.FemToolsCcx(analysis, solver)
fea.update_objects()
fea.setup_working_dir(work)
fea.setup_ccx()
assert not fea.check_prerequisites()
fea.write_inp_file()
fea.ccx_run()
fea.load_results()
res = [o for o in doc.Objects if o.isDerivedFrom("Fem::FemResultObject")][0]
tip = max(abs(d.z) for d in res.DisplacementVectors)
theory = F * L ** 3 / (3 * E * W * H ** 3 / 12)
print("tip %.4f mm, beam theory %.4f mm" % (tip, theory))
assert abs(tip / theory - 1) < 0.02
App.closeDocument(doc.Name)
shutil.rmtree(work, ignore_errors=True)
```

## 14. Sweep, loft and hollow

```python
import math

import Part
from FreeCAD import Vector

# a round cable along a path; transition 1 = right corner, 2 = round corner
prof = Part.Wire(Part.makeCircle(4, Vector(0, 0, 0), Vector(0, 0, 1)))
path = Part.Wire(Part.makePolygon([Vector(0, 0, 0), Vector(0, 0, 50), Vector(30, 0, 50)]))
tube = path.makePipeShell([prof], True, False, 1)          # solid, not Frenet
want = math.pi * 16 * (50 + 30)                            # area x path length
assert abs(tube.Volume - want) < 0.02 * want
# negative: the default transition sweeps only the first leg, and still says valid
short = path.makePipeShell([prof], True, False)
assert short.isValid() and short.Volume < 0.8 * want


def square(side, z):
    h = side / 2
    p = [Vector(-h, -h, z), Vector(h, -h, z), Vector(h, h, z), Vector(-h, h, z)]
    return Part.Wire(Part.makePolygon(p + [p[0]]))


frustum = Part.makeLoft([square(20, 0), square(10, 15)], True, False)      # solid, not ruled
assert abs(frustum.Volume - 15 / 3 * (400 + 200 + 100)) < 1e-6

# an open box: the top face removed, 3 mm walls grown inward (negative)
box = Part.makeBox(30, 20, 10)
top = [f for f in box.Faces if abs(f.normalAt(0, 0).z - 1) < 1e-9]
tray = box.makeThickness(top, -3, 1e-3)
assert abs(abs(tray.Volume) - (30 * 20 * 10 - 24 * 14 * 7)) < 0.5
```

## 15. The floor of a case for a bought board

A floor with walls, a post under each hole and an opening for the plug, from the numbers of a board. Tried once on 2026-12-29 with FreeCAD 26.3.0, for
a Raspberry Pi Pico: the board of the maker's own STEP lay in it without touching the walls. Nothing was printed. How to get the numbers and what to
decide first: [A case for a bought board](../SKILL.md#a-case-for-a-bought-board).

```python
import FreeCAD as App
import Part

# from wiki/components/cad/README.md, or from the JSON of scripts/measure-step.py. Here a Raspberry Pi Pico
board = {"board_mm": [21, 51, 1], "holes": [[2.1, 4.8, 2], [2.1, 16.2, 2], [2.1, 4.8, 49], [2.1, 16.2, 49]],
         "above_mm": 2.73, "below_mm": 0, "out_mm": {"lower": 1.3}}
FIT = 0.2                         # mm a side round the board, more when your printer needs it
FLOOR, WALL = 2.0, 2.52           # six lines of 0.42 mm
STANDOFF, PILOT = 4.0, 1.6        # mm: outside, and the hole that an M2 screw cuts its thread into. Both grow with a larger screw
UNDER = 3.0                       # mm of air under the board: more than below_mm, and room for solder and pins
PLUG_LOW = 2.5                    # mm: how far the housing of the cable's plug reaches below the top of the board
# every plug: its edge, its middle along that edge from the left or from below, and the width of the cable's housing. The board's
# numbers name only the edge: read the place in the maker's drawing or in the flat shape
PLUGS = [("lower", 10.5, 12.0)]

wide, long, thick = board["board_mm"]
top = FLOOR + UNDER + thick       # the upper side of the board
room = Part.makeBox(wide + 2 * FIT, long + 2 * FIT, top, App.Vector(-FIT, -FIT, FLOOR))
case = Part.makeBox(wide + 2 * (FIT + WALL), long + 2 * (FIT + WALL), top, App.Vector(-FIT - WALL, -FIT - WALL, 0)).cut(room)
for hole, x, y in board["holes"]:
    assert PILOT < hole and STANDOFF / 2 <= min(x, y, wide - x, long - y) + FIT, "a standoff of this size runs into the wall"
    post = Part.makeCylinder(STANDOFF / 2, UNDER, App.Vector(x, y, FLOOR))
    case = case.fuse(post).cut(Part.makeCylinder(PILOT / 2, UNDER + 1, App.Vector(x, y, FLOOR - 1)))
for edge, middle, housing in PLUGS:  # open the wall for the plug of the cable, not only for the socket
    if edge in ("lower", "upper"):
        gap = Part.makeBox(housing, WALL + 1, top, App.Vector(middle - housing / 2, -FIT - WALL - 1 if edge == "lower" else long + FIT, top - PLUG_LOW))
    else:
        gap = Part.makeBox(WALL + 1, housing, top, App.Vector(-FIT - WALL - 1 if edge == "left" else wide + FIT, middle - housing / 2, top - PLUG_LOW))
    case = case.cut(gap)
case = case.removeSplitter()

stand_in = Part.makeBox(wide, long, thick, App.Vector(0, 0, FLOOR + UNDER))
for hole, x, y in board["holes"]:
    stand_in = stand_in.cut(Part.makeCylinder(hole / 2, thick, App.Vector(x, y, FLOOR + UNDER)))
assert {edge for edge, out in board["out_mm"].items() if out > 0.05} <= {edge for edge, *_ in PLUGS}, "something stands out at an edge without an opening"
assert case.isValid() and len(case.Solids) == 1, "the case is not one body"
assert case.common(stand_in).Volume < 1e-6, "the board does not fit"
for hole, x, y in board["holes"]:  # a screw goes through the board into the post
    screw = Part.makeCylinder(PILOT / 2 - 0.01, UNDER + thick, App.Vector(x, y, FLOOR))
    assert screw.common(stand_in).Volume < 1e-6 and screw.common(case).Volume < 1e-6, "a hole is not over its post"
    post = Part.makeCylinder(STANDOFF / 2, UNDER, App.Vector(x, y, FLOOR)).cut(Part.makeCylinder(PILOT / 2, UNDER, App.Vector(x, y, FLOOR)))
    assert post.cut(case).Volume < 1e-6, "a post is cut into"
```

Then hold the maker's own shape against it. These lines go at the end of the same script. With the Pico's USB plug at the wrong end they said 0.24 mm³:

```python
part = Part.read("flat.brep")     # what scripts/measure-step.py wrote with FC_FLAT
part.translate(App.Vector(0, 0, FLOOR + UNDER))
shared = [case.common(solid) for solid in part.Solids]
# paint under the board, drawn thinner than 0.1 mm, may lie on the posts
assert not [clash for clash in shared if clash.Volume > 1e-3 and clash.BoundBox.ZLength > 0.1], "the maker's part touches the case"
case.exportStep("floor.step")
```
