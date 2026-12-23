"""Does this CAD library still work on the installed FreeCAD? Run it after every FreeCAD update.

    "<FreeCAD>/bin/freecadcmd.exe" test-library.py

Each check in cad_checks.py must pass on a good shape and fail on a bad one; the other cases compare
with a number worked out by hand. The last line says "N case(s), M failed": read that, because
freecadcmd's exit code is 0 either way.
"""
import os
import sys
import tempfile
import traceback
import zipfile

import FreeCAD as App
import Part
from FreeCAD import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cad_checks as C  # noqa: E402
import glb_writer  # noqa: E402
from fcstd_gui import model_bbox, write_gui_document  # noqa: E402

results = []


def case(name, ok, got=""):
    results.append(bool(ok))
    print("%s %s%s" % ("ok   " if ok else "WRONG", name, "  " + str(got) if got != "" else ""))


def main(tmp):
    box = Part.makeBox(30, 20, 10)
    far, hit = (Part.makeBox(30, 20, 10, Vector(x, 0, 0)) for x in (40, 29))
    plate = Part.makeBox(60, 30, 4).cut(Part.makeCylinder(3.2, 4, Vector(30, 15, 0)))
    pairs = [
        ("single_solid", C.single_solid("s", box), C.single_solid("s", Part.makeCompound([box, far]))),
        ("bounds", C.bounds("b", box, [30, 20, 10], [0, 0, 0]), C.bounds("b", box, [30, 20, 11])),
        ("fits_within", C.fits_within("f", box, [10, 30, 20]), C.fits_within("f", box, [29, 20, 10])),
        ("no_overlap", C.no_overlap("n", box, far), C.no_overlap("n", box, hit)),
        ("clearance", C.clearance("c", box, far, 10), C.clearance("c", box, far, 10.1)),
        ("clearance with a maximum", C.clearance("c", box, far, 0, 10), C.clearance("c", box, far, 0, 9)),
        ("contains", C.contains("i", Part.makeBox(40, 40, 40), box), C.contains("i", Part.makeBox(20, 40, 40), box)),
        ("bore", C.bore("h", plate, (30, 15, 4), (0, 0, -1), 6.4, 4, 3), C.bore("h", plate, (30, 15, 4), (0, 0, -1), 8, 4, 3)),
        ("bore, no hole there", C.bore("h", plate, (30, 15, 4), (0, 0, -1), 6.4, 4, 3), C.bore("h", box, (15, 10, 10), (0, 0, -1), 6.4, 4, 3)),
    ]
    for name, good, bad in pairs:
        case("%s passes a good shape and fails a bad one" % name, good.ok and not bad.ok)
    torus = Part.makeTorus(35, 3)
    case("bounds uses the tight box", C.bounds("t", torus, [76, 76, 6]).ok, "BoundBox alone reads %.2f mm" % torus.BoundBox.XLength)
    kg, cg = C.mass_cg([(box, 1.27), (far, 1.27)])
    case("mass_cg", abs(kg - 0.01524) < 1e-6 and abs(cg.x - 35) < 1e-6)
    post = Part.makeBox(10, 17.6, 40, Vector(95, -8.8, 0))       # 5 degrees each side, seen from the origin
    seen = C.blocked_sectors([post], (0, 0), 10, 20, 30, 120)
    case("blocked_sectors sees a post", len(seen) == 1 and -7 < seen[0][0] < -4 and 4 < seen[0][1] < 7, seen)
    case("blocked_sectors ignores one below the band", not C.blocked_sectors([post], (0, 0), 50, 60, 30, 120))
    case("step_roundtrip", C.step_roundtrip("r", plate, os.path.join(tmp, "p.step")).ok)
    glb = os.path.join(tmp, "p.glb")
    triangles = glb_writer.write(glb, [("plate", plate, "#d03030", None)], title="test")
    with open(glb, "rb") as f:
        head = f.read(4)
    case("glb_writer", triangles > 12 and head == b"glTF", "%d triangles" % triangles)

    # both files are saved before either is opened: zipfile first stops later saves on FreeCAD 26.3.0
    paths = []
    for name in ("plain", "shown"):
        doc = App.newDocument(name)
        doc.addObject("Part::Feature", "plate").Shape = plate
        doc.recompute()
        paths.append(os.path.join(tmp, name + ".FCStd"))
        doc.saveAs(paths[-1])
        bbox = model_bbox(doc)
        App.closeDocument(doc.Name)
    with zipfile.ZipFile(paths[0]) as z:
        case("a console-built file has no GuiDocument.xml", "GuiDocument.xml" not in z.namelist())
    write_gui_document(paths[1], ["plate"], bbox, transparency={"plate": 40}, colours={"plate": "#d03030"})
    with zipfile.ZipFile(paths[1]) as z:
        gui = z.read("GuiDocument.xml").decode() if "GuiDocument.xml" in z.namelist() else ""
    case("fcstd_gui writes one, with the colour and transparency", "3492819199" in gui and '<Integer value="40"/>' in gui)
    again = App.openDocument(paths[1])
    case("and the file still opens", abs(again.Objects[0].Shape.Volume - plate.Volume) < 1e-6)
    App.closeDocument(again.Name)


try:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        main(folder)
except Exception:
    results.append(False)
    print(traceback.format_exc())       # left alone, freecadcmd hides it and runs the file again
print("FreeCAD %s: %d case(s), %d failed" % (".".join(App.Version()[:3]), len(results), results.count(False)))
sys.stdout.flush()
