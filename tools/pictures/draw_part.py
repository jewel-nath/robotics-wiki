"""Draw the sheet of one printed part, the upper arm of the SO-101, for pictures/sections/2d-drawing.webp.

  uv run tools/pictures/render_robots.py 3d-cad        fetches the part, and photographs it for sections/3d-cad
  cad server start
  cad run tools/pictures/draw_part.py                  writes vendor/pictures/2d-drawing.pdf
  uv run tools/pictures/finish_section.py vendor/pictures/2d-drawing.pdf vendor/pictures/2d-drawing.webp

`cad` is text-to-cad, see skills/cad-drawings-and-checks. Every measure comes from the STEP file, and no number is typed.
"""

from pathlib import Path

import build123d as bd
from cad import step
from cad.eng_drawing import Sheet, eng_drawing

VENDOR = Path(__file__).resolve().parents[2] / "vendor"
PART = step.read(VENDOR / "models" / "3d-cad" / "STEP" / "SO101" / "Upper_arm_SO101.step").solids()[0]
BOX = PART.bounding_box()


def holes(diameter: float) -> list[tuple[float, float]]:
    """The centres of the holes of this diameter through the upper side."""
    found = {}
    for face in PART.faces():
        if face.geom_type == bd.GeomType.CYLINDER and abs(2 * face.radius - diameter) < 0.01 and abs(face.axis_of_rotation.direction.Z) > 0.99:
            axis = face.axis_of_rotation.position
            if face.center().Z > 0:
                found[round(axis.X, 2), round(axis.Y, 2)] = (axis.X, axis.Y)
    return sorted(found.values())


def fork() -> float:
    """Half the way between the two flat faces that hold the motor of the elbow."""
    flat = [face for face in PART.faces() if face.geom_type == bd.GeomType.PLANE and abs(face.normal_at().Z) > 0.99 and face.bounding_box().max.X > 70]
    return min(abs(face.center().Z) for face in flat)


@eng_drawing(out=VENDOR / "pictures" / "2d-drawing.pdf")
def upper_arm() -> Sheet:
    horn, pivot = holes(3), holes(3.2)
    screws = [hole for hole in holes(4) if -60 < hole[0] < -30]  # the other round shapes of 4 mm are edges
    assert (len(horn), len(pivot), len(screws)) == (4, 1, 2), "the part is not the one that this sheet was made for"
    sheet = Sheet("A4", scale=0.8, text_height=5, title="SO-101 UPPER ARM", part_number="Upper_arm_SO101", material="PLA+, 3D PRINTED", author="ROBOTICS WIKI")
    top = sheet.view(PART, "top", at=(104, 162), hidden=False, label=" ")
    front = sheet.view(PART, "front", at=(104, 84), hidden=False, label=" ")
    sheet.view(PART, "iso", at=(236, 122), hidden=False, centre_marks=False, scale=0.6, label=" ")
    top.overall()
    top.dim((*screws[0], BOX.max.Z), (*screws[1], BOX.max.Z), offset=-26)
    top.dim((*screws[1], BOX.max.Z), (*pivot[0], BOX.max.Z), offset=-26)
    top.hole((*horn[-1], BOX.max.Z), 3, thru=True, count=len(horn))
    front.dim((BOX.min.X, 0, BOX.min.Z), (BOX.min.X, 0, BOX.max.Z), orientation="v", offset=-14)
    front.dim((BOX.max.X - 12, 0, -fork()), (BOX.max.X - 12, 0, fork()), orientation="v")
    return sheet


if __name__ == "__main__":
    upper_arm()
