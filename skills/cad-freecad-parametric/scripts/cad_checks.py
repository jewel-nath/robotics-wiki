"""Measured checks on CAD shapes: fit, clearance, overlap, bores, mass, view.

Every check returns a Result and prints nothing; the assembly script decides
what to do with failures. Distances are mm, volumes mm3, density g/cm3.

The limits a check is given must come from the brief or from a measurement of
the real part, never from reading the same solid back: a check whose limit was
copied from the construction parameters cannot fail. A reference shape (board,
connector, keep-out, swept volume) is only as good as its own dimensions, so
check those too, or a pass against a shrunken reference proves nothing.
"""
from collections import namedtuple

import Part
from FreeCAD import Vector

Result = namedtuple("Result", "id ok measured limit reason")

TOL = 0.02          # mm; a measurement allowance, not a manufacturing tolerance
TOL_VOL = 1e-5      # mm3


def _box(shape):
    # Shape.BoundBox is built from the control hull and overstates curved faces.
    return shape.optimalBoundingBox()


def format_result(r):
    return "%s %-18s measured %s, limit %s  (%s)" % (
        "PASS" if r.ok else "FAIL", r.id, r.measured, r.limit, r.reason)


def single_solid(id, shape, reason="one closed, valid solid"):
    """A part someone has to make: valid, one connected solid, positive volume."""
    ok = (shape.isValid() and len(shape.Solids) == 1 and shape.Volume > 0
          and shape.isClosed())
    measured = "valid=%s solids=%d volume=%.1f" % (
        shape.isValid(), len(shape.Solids), shape.Volume)
    return Result(id, ok, measured, "valid, 1 solid, closed", reason)


def bounds(id, shape, size, origin=None, tol=TOL, reason=""):
    """Size [x, y, z] and, if given, the minimum corner [x, y, z], in world axes."""
    b = _box(shape)
    got = [b.XLength, b.YLength, b.ZLength]
    ok = all(abs(g - s) <= tol for g, s in zip(got, size))
    if origin is not None:
        lo = [b.XMin, b.YMin, b.ZMin]
        ok = ok and all(abs(g - o) <= tol for g, o in zip(lo, origin))
    measured = "size %s" % [round(g, 3) for g in got]
    limit = "size %s%s" % (list(size), "" if origin is None else " at %s" % list(origin))
    return Result(id, ok, measured, limit, reason)


def fits_within(id, shape, envelope, tol=TOL, reason=""):
    """Every solid of `shape` fits the envelope [x, y, z] in some axis-aligned
    orientation (a print bed, a bay). Uses each solid's own bounding box, so a
    part that only fits tilted on the diagonal is reported as not fitting."""
    env = sorted(envelope)
    worst, ok = None, True
    for s in shape.Solids:
        b = _box(s)
        dims = sorted([b.XLength, b.YLength, b.ZLength])
        if all(d <= e + tol for d, e in zip(dims, env)):
            continue
        ok = False
        worst = dims
    measured = ("largest misfit solid %s" % [round(d, 2) for d in worst]
                if worst else "%d solid(s) fit" % len(shape.Solids))
    return Result(id, ok, measured, "within %s in some orientation" % list(envelope), reason)


def overlap_volume(a, b):
    return a.common(b).Volume


def no_overlap(id, a, b, tol_vol=TOL_VOL, reason=""):
    """Touching faces are allowed; shared volume is not."""
    v = overlap_volume(a, b)
    return Result(id, v <= tol_vol, "overlap %.5f mm3" % v, "<= %g mm3" % tol_vol, reason)


def clearance(id, a, b, minimum, maximum=None, tol=TOL, reason=""):
    """Closest surface distance, and no shared volume. Touching is distance 0."""
    v = overlap_volume(a, b)
    d = a.distToShape(b)[0]
    ok = v <= TOL_VOL and d >= minimum - tol and (maximum is None or d <= maximum + tol)
    measured = "gap %.3f mm, overlap %.5f mm3" % (d, v)
    limit = ">= %g mm" % minimum + ("" if maximum is None else ", <= %g mm" % maximum)
    return Result(id, ok, measured, limit, reason)


def contains(id, container, payload, tol_vol=TOL_VOL, reason=""):
    """Volume of the payload outside the container. Use a SOLID available-space
    shape as the container, not a hollow shell."""
    v = payload.cut(container).Volume
    return Result(id, v <= tol_vol, "outside %.5f mm3" % v, "<= %g mm3" % tol_vol, reason)


def bore(id, shape, origin, axis, diameter, length, wall, tol=TOL, reason=""):
    """A real through-hole: the axial cylinder is empty AND a ring of material
    `wall` thick surrounds it along `length`. Empty space alone is not a hole.
    `origin` is on the entry surface, `axis` points through the material."""
    o, ax = Vector(*origin), Vector(*axis)
    ax.normalize()
    r = diameter / 2.0
    probe = Part.makeCylinder(r - tol, length, o, ax)
    ring = Part.makeCylinder(r + wall, length, o, ax).cut(
        Part.makeCylinder(r + tol, length, o, ax))
    empty = probe.common(shape).Volume
    filled = ring.common(shape).Volume / ring.Volume
    ok = empty <= TOL_VOL and filled >= 1.0 - 1e-6
    measured = "material in bore %.4f mm3, wall ring filled %.1f%%" % (empty, 100 * filled)
    return Result(id, ok, measured, "bore empty, wall %g mm solid" % wall, reason)


def mass_cg(parts):
    """parts: iterable of (shape, density g/cm3). Returns (kg, CG as Vector, mm)."""
    total = 0.0
    moment = Vector(0, 0, 0)
    for shape, density in parts:
        m = shape.Volume / 1000.0 * density / 1000.0
        total += m
        moment += shape.CenterOfMass * m
    return total, (moment * (1.0 / total) if total else Vector(0, 0, 0))


def blocked_sectors(shapes, centre, z0, z1, r_min, r_max, step=1.0, tol_vol=TOL_VOL):
    """Angular intervals (degrees, from +X, counter-clockwise) in which something
    stands between r_min and r_max from `centre` within the height band z0..z1,
    so a scanner at `centre` cannot see through them. Rays are 1 mm wide.
    Returns [(start, end), ...], merged; empty means a clear view all round."""
    cx, cy = centre[0], centre[1]
    near = [s for s in shapes
            if _box(s).ZMax >= z0 and _box(s).ZMin <= z1]
    blocked = []
    n = int(round(360.0 / step))
    for i in range(n):
        ray = Part.makeBox(r_max - r_min, 1.0, z1 - z0, Vector(r_min, -0.5, z0))
        ray.rotate(Vector(0, 0, 0), Vector(0, 0, 1), i * step)
        ray.translate(Vector(cx, cy, 0))
        hit = any(ray.common(s).Volume > tol_vol for s in near)
        if hit:
            blocked.append(i * step)
    # merge consecutive sample angles into intervals
    out = []
    for deg in blocked:
        if out and deg - out[-1][1] <= step + 1e-9:
            out[-1][1] = deg
        else:
            out.append([deg, deg])
    # an interval that crosses +X is sampled as two pieces; join them
    if len(out) > 1 and out[0][0] == 0 and out[-1][1] + step >= 360 - 1e-9:
        out[0][0] = out.pop()[0] - 360
    return [(s, e + step) for s, e in out]


def step_roundtrip(id, shape, path, tol=TOL, reason="survives STEP export and re-import"):
    """Export to `path`, read it back, compare volume, size and position."""
    shape.exportStep(path)
    back = Part.read(path)
    a, b = _box(shape), _box(back)
    dv = abs(shape.Volume - back.Volume)
    dpos = max(abs(a.XMin - b.XMin), abs(a.YMin - b.YMin), abs(a.ZMin - b.ZMin),
               abs(a.XLength - b.XLength), abs(a.YLength - b.YLength),
               abs(a.ZLength - b.ZLength))
    ok = dv <= max(1e-6 * shape.Volume, TOL_VOL) and dpos <= tol
    return Result(id, ok, "volume diff %.6f mm3, size/position diff %.4f mm" % (dv, dpos),
                  "<= 1e-6 relative, <= %g mm" % tol, reason)

