"""Draw a part from its STEP file: three views, overall sizes, the hole pitch and a hole callout, on an A4 PDF.

    cad run known-cases.py       writes plate.step, among the other test files
    cad run plate-drawing.py     writes plate-drawing.pdf beside it

Both use the folder in CAD_EXAMPLES_OUT, or the system's temporary folder. For your own part, change PART, HOLE_D and the
title. Every measured value comes from the geometry, so a moved hole moves its dimension.
"""
import os
import tempfile
from pathlib import Path

import build123d as bd
from cad import step
from cad.build123d import leaves
from cad.eng_drawing import Sheet, eng_drawing

OUT = Path(os.environ.get("CAD_EXAMPLES_OUT", tempfile.gettempdir()))
PART = OUT / "plate.step"
HOLE_D = 6.6


def round_holes(shape, diameter):
    """Centres of the holes of one diameter, one for each hole, though the kernel may split a hole into two faces.

    Take the axis: face.center() is a point on the hole's wall, one radius away from the centre.
    """
    centres = {}
    for face in shape.faces():
        if face.geom_type == bd.GeomType.CYLINDER and abs(2 * face.radius - diameter) < 1e-3:
            c = face.axis_of_rotation.position
            centres[(round(c.X, 2), round(c.Y, 2))] = c
    return sorted(centres.values(), key=lambda c: (c.Y, c.X))


@eng_drawing(out=str(OUT / "plate-drawing.pdf"))
def plate_drawing():
    part = list(leaves(step.read(PART)))[0]
    box = part.bounding_box()
    holes = round_holes(part, HOLE_D)
    assert len(holes) == 4, "expected 4 holes of %g mm, found %d" % (HOLE_D, len(holes))
    assert [(round(h.X, 3), round(h.Y, 3)) for h in holes] == [(-50, -30), (50, -30), (-50, 30), (50, 30)], holes
    z = box.max.Z

    sheet = Sheet("A4", scale=0.4, title="TEST PLATE", part_number="PLATE-001", material="5052-H32 ALUMINIUM 6 MM",
                  author="ROBOTICS WIKI", notes=["LASER CUT FROM THE DXF.", "SIZES WITHOUT A TOLERANCE ARE NOMINAL."])
    top, front, right, iso = sheet.three_views(part, iso=True)
    top.overall()
    # name the two holes a dimension joins: a wrong pair still prints a true number, of the wrong thing
    top.dim((holes[0].X, holes[0].Y, z), (holes[1].X, holes[1].Y, z))
    top.hole((holes[-1].X, holes[-1].Y, z), HOLE_D, thru=True, count=len(holes))
    front.dim((box.max.X, box.min.Y, box.min.Z), (box.max.X, box.min.Y, box.max.Z))
    print("pitch along X: %g mm, thickness %g mm" % (holes[1].X - holes[0].X, box.size.Z))
    return sheet


if __name__ == "__main__":
    plate_drawing()
