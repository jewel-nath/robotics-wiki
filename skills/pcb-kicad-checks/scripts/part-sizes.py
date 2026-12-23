"""How much board a schematic's parts take: the courtyard of each part's footprint and, read with
FreeCAD, the height of its 3D model above and below the board.

    python part-sizes.py NETLIST.xml --fp-lib-table PROJECT/fp-lib-table [--top N]
    "<FreeCAD>/bin/python.exe" part-sizes.py NETLIST.xml --fp-lib-table PROJECT/fp-lib-table --heights
    python part-sizes.py --self-test

NETLIST.xml is KiCad's XML export, read-only (never the .kicad_sch itself):
    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export netlist --format kicadxml -o X.xml ROOT.kicad_sch
Footprints are found as check-footprints.py finds them: the project's fp-lib-table first, then
KiCad's own folder.

Courtyard: the footprint's F.CrtYd outline, read by kicad_footprint.courtyard(). Rectangles,
polygons and circles count as drawn; lines and arcs are joined end to end into closed outlines. A
courtyard that does not close is measured by its bounding box and marked "box". Totals are kept by
sheet, so a sheet that is its own board (a break-off board on the same panel) shows apart.

Heights (--heights, run with FreeCAD's Python): each visible 3D model (STEP) is read with FreeCAD's
Part module, given the scale, rotation and offset KiCad's 3D viewer applies, and measured along Z from
the board's top face: "top" is its highest point, "below" its deepest point under the board (the
leads of a through-hole part). A model rotated about X or Y is marked "*": check it by eye.

Exit codes: 0 every part measured, 1 a part with no footprint or no courtyard, 2 unreadable input.
Standard library only, except --heights.
"""
import argparse
import itertools
import math
import os
import sys
import xml.etree.ElementTree as ET

from kicad_footprint import Libraries, children, courtyard, first, parse

MODELS = os.environ.get("KICAD10_3DMODEL_DIR", "C:/Program Files/KiCad/10.0/share/kicad/3dmodels")


# --- model heights ---------------------------------------------------------------------------
def xyz(model, key, default):
    node = first(model, key)
    return tuple(float(v) for v in first(node, "xyz")[1:]) if node else default


def models(fp, project_dir):
    """Each visible 3D model: (path, offset, scale, rotate)."""
    out = []
    for m in children(fp, "model"):
        hide = first(m, "hide")
        if "hide" in m[2:] or (hide is not None and (len(hide) < 2 or hide[1] == "yes")):
            continue
        path = m[1].replace("${KICAD10_3DMODEL_DIR}", MODELS).replace("${KIPRJMOD}", project_dir)
        out.append((path, xyz(m, "offset", (0.0, 0.0, 0.0)), xyz(m, "scale", (1.0, 1.0, 1.0)),
                    xyz(m, "rotate", (0.0, 0.0, 0.0))))
    return out


def z_range(box, offset, scale, rotate):
    """Z range of a model box (xmin, ymin, zmin, xmax, ymax, zmax) placed as KiCad's 3D viewer places
    it: scaled, turned about X and then Y by minus the given degrees, then offset. Turning about Z
    leaves Z alone."""
    rx, ry = math.radians(-rotate[0]), math.radians(-rotate[1])
    zs = []
    for corner in itertools.product(*zip(box[:3], box[3:])):
        x, y, z = (c * s for c, s in zip(corner, scale))
        y, z = y * math.cos(rx) - z * math.sin(rx), y * math.sin(rx) + z * math.cos(rx)
        x, z = x * math.cos(ry) + z * math.sin(ry), -x * math.sin(ry) + z * math.cos(ry)
        zs.append(z + offset[2])
    return min(zs), max(zs)


def step_reader():
    """box_of(path) for --heights: the STEP model's tight bounding box, read with FreeCAD."""
    sys.path.append(os.path.dirname(sys.executable))
    import FreeCAD  # noqa: F401  FreeCAD's Python only; it adds the module paths Part needs
    import Part
    cache = {}

    def box_of(path):
        if path not in cache:
            if not os.path.isfile(path):
                cache[path] = None
            else:
                b = Part.read(path).optimalBoundingBox()
                cache[path] = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
        return cache[path]
    return box_of


# --- the netlist -----------------------------------------------------------------------------
def measure(netlist_root, tree_of, box_of=None, project_dir="."):
    """tree_of('Lib:Name') gives the parsed footprint or None; box_of(path) a model box or None.
    Returns (rows, problems); a row has ref, sheet, footprint, area, box, how, top, below, turned."""
    rows, problems, trees = [], [], {}
    for comp in netlist_root.iter("comp"):
        ref, fpid = comp.get("ref"), comp.findtext("footprint") or ""
        sheetpath = comp.find("sheetpath")
        sheet = (sheetpath.get("names") if sheetpath is not None else "/").strip("/") or "root"
        if not fpid:
            problems.append("%s has no footprint" % ref)
            continue
        if fpid not in trees:
            trees[fpid] = tree_of(fpid)
        fp = trees[fpid]
        if fp is None:
            problems.append("%s: footprint %s not found" % (ref, fpid))
            continue
        court = courtyard(fp)
        if court is None:
            problems.append("%s: %s has no F.CrtYd courtyard" % (ref, fpid))
            continue
        row = {"ref": ref, "sheet": sheet, "footprint": fpid, "area": court[0], "box": court[1],
               "how": court[2], "top": None, "below": None, "turned": False}
        if box_of:
            spans = []
            for path, offset, scale, rotate in models(fp, project_dir):
                box = box_of(path)
                if box is not None:
                    spans.append(z_range(box, offset, scale, rotate))
                    row["turned"] |= bool(rotate[0] or rotate[1])
            if spans:
                row["top"], row["below"] = max(s[1] for s in spans), max(0.0, -min(s[0] for s in spans))
        rows.append(row)
    return rows, problems


def report(rows, problems, top, heights):
    print("Largest courtyards (mm):")
    for r in sorted(rows, key=lambda r: -r["area"])[:top]:
        x0, y0, x1, y1 = r["box"]
        print("  %-6s %-10s %7.1f mm2  %5.1f x %-5.1f %-7s %s" % (
            r["ref"], r["sheet"], r["area"], x1 - x0, y1 - y0, r["how"], r["footprint"]))
    if heights:
        print("\nTallest models (mm above the board's top face; below = under it):")
        for r in sorted((r for r in rows if r["top"] is not None), key=lambda r: -r["top"])[:top]:
            print("  %-6s %-10s top %5.2f  below %5.2f %s %s" % (
                r["ref"], r["sheet"], r["top"], r["below"], "*" if r["turned"] else " ", r["footprint"]))
        missing = sorted({r["footprint"] for r in rows if r["top"] is None})
        print("\nNo 3D model found (%d footprints): %s" % (len(missing), ", ".join(missing) or "none"))
    print("\nBy sheet:")
    for sheet in sorted({r["sheet"] for r in rows}):
        part = [r for r in rows if r["sheet"] == sheet]
        print("  %-10s %4d parts %8.1f mm2" % (sheet, len(part), sum(r["area"] for r in part)))
    print("  %-10s %4d parts %8.1f mm2" % ("all", len(rows), sum(r["area"] for r in rows)))
    boxed = [r["ref"] for r in rows if r["how"] == "box"]
    if boxed:
        print("Measured by bounding box (courtyard not closed): " + ", ".join(boxed))
    for p in problems:
        print("problem: " + p)


# --- self-test: each rule must be seen to work, and to fail where it should ------------------
def fixture(*items):
    return parse('(footprint "T" %s)' % " ".join(items))


def line(x0, y0, x1, y1, layer="F.CrtYd"):
    return '(fp_line (start %g %g) (end %g %g) (layer "%s"))' % (x0, y0, x1, y1, layer)


def self_test():
    cases = []

    def case(name, ok):
        cases.append((name, ok))

    rect = courtyard(fixture('(fp_rect (start -1 -0.5) (end 1 0.5) (layer "F.CrtYd"))'))
    case("rectangle 2 x 1 is 2 mm2", rect[2] == "outline" and abs(rect[0] - 2.0) < 1e-9)
    ell = courtyard(fixture('(fp_poly (pts (xy 0 0) (xy 2 0) (xy 2 1) (xy 1 1) (xy 1 2) (xy 0 2)) (layer "F.CrtYd"))'))
    case("L-shaped polygon is 3 mm2", abs(ell[0] - 3.0) < 1e-9)
    lines = courtyard(fixture(line(3, 0, 3, 2), line(0, 0, 3, 0), line(0, 2, 0, 0), line(0, 2, 3, 2)))
    case("four lines out of order close to 6 mm2", lines[2] == "outline" and abs(lines[0] - 6.0) < 1e-9)
    open_ = courtyard(fixture(line(0, 0, 3, 0), line(3, 0, 3, 2), line(3, 2, 0, 2)))
    case("three sides do not close: measured by box", open_[2] == "box" and abs(open_[0] - 6.0) < 1e-9)
    circle = courtyard(fixture('(fp_circle (center 0 0) (end 1 0) (layer "F.CrtYd"))'))
    case("circle of radius 1 is pi", abs(circle[0] - math.pi) < 1e-9)
    half = courtyard(fixture('(fp_arc (start 1 0) (mid 0 1) (end -1 0) (layer "F.CrtYd"))', line(-1, 0, 1, 0)))
    case("half disc from an arc and a line is pi/2 within 1 %", half[2] == "outline" and abs(half[0] / (math.pi / 2) - 1) < 0.01)
    case("a back-side courtyard alone is no courtyard", courtyard(fixture(line(0, 0, 1, 0, "B.CrtYd"))) is None)

    trees = {"L:Rect": fixture('(fp_rect (start 0 0) (end 2 1) (layer "F.CrtYd"))'), "L:Bare": fixture()}
    net = ET.fromstring(
        '<export><components>'
        '<comp ref="R1"><footprint>L:Rect</footprint><sheetpath names="/a/"/></comp>'
        '<comp ref="R2"><footprint>L:Rect</footprint><sheetpath names="/b/"/></comp>'
        '<comp ref="R3"><footprint>L:Rect</footprint><sheetpath names="/b/"/></comp>'
        '<comp ref="U1"><footprint>L:Gone</footprint><sheetpath names="/a/"/></comp>'
        '<comp ref="U2"><footprint>L:Bare</footprint><sheetpath names="/a/"/></comp>'
        '<comp ref="U3"><sheetpath names="/a/"/></comp>'
        '</components></export>')
    rows, problems = measure(net, trees.get)
    by_sheet = {s: sum(r["area"] for r in rows if r["sheet"] == s) for s in ("a", "b")}
    case("areas are kept by sheet", by_sheet == {"a": 2.0, "b": 4.0})
    case("a missing footprint, a bare courtyard and no footprint are each a problem",
         len(problems) == 3 and all(any(ref in p for p in problems) for ref in ("U1", "U2", "U3")))

    low, high = z_range((0, 0, 0, 1, 2, 3), (0, 0, 1), (1, 1, 1), (90, 0, 0))
    case("a model turned 90 degrees about X stands on its side",
         math.isclose(low, -1.0) and math.isclose(high, 1.0, abs_tol=1e-9))
    hidden = fixture('(model "a.step" (hide yes) (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))',
                     '(model "b.step" (offset (xyz 0 0 0.5)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))')
    found = models(hidden, ".")
    case("a hidden model is skipped", [m[0] for m in found] == ["b.step"] and found[0][1][2] == 0.5)

    for name, ok in cases:
        print("%s  %s" % ("ok  " if ok else "FAIL", name))
    failed = sum(not ok for _, ok in cases)
    print("\n%d of %d self-test case(s) failed" % (failed, len(cases)))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("netlist", nargs="?", help="KiCad XML netlist")
    ap.add_argument("--fp-lib-table", help="the project's fp-lib-table")
    ap.add_argument("--heights", action="store_true", help="measure the 3D models (FreeCAD's Python only)")
    ap.add_argument("--top", type=int, default=20, help="rows in each list (default 20)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.netlist:
        ap.error("NETLIST.xml is needed")
    try:
        root = ET.parse(a.netlist).getroot()
    except (OSError, ET.ParseError) as e:
        print("cannot read %s: %s" % (a.netlist, e), file=sys.stderr)
        return 2
    box_of = None
    if a.heights:
        try:
            box_of = step_reader()
        except ImportError:
            print('--heights needs FreeCAD\'s Python: "<FreeCAD>/bin/python.exe"', file=sys.stderr)
            return 2
    project_dir = os.path.dirname(os.path.abspath(a.fp_lib_table)) if a.fp_lib_table else "."
    rows, problems = measure(root, Libraries(a.fp_lib_table).tree, box_of, project_dir)
    report(rows, problems, a.top, a.heights)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
