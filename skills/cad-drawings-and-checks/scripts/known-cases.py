"""Write test files whose answers are known: a good plate and bracket, three parts built to fail, and a bar for a stress check.

    cad run known-cases.py

The files go to the folder in CAD_EXAMPLES_OUT, or to the system's temporary folder. SKILL.md, "Known cases", gives the
commands and what each must report. Run them after installing or updating cad.
"""
import os
import tempfile
from pathlib import Path

import build123d as bd
from cad import model

OUT = Path(os.environ.get("CAD_EXAMPLES_OUT", tempfile.gettempdir()))
CENTRE_BASE = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
CORNER_BASE = (bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)
SHEET, BEND = 2.0, 2.0          # mm: the bracket's thickness and the inside radius of its bend


@model
def plate():
    # 120 x 80 x 6 mm, four 6.6 mm holes on a 100 x 60 mm pattern, a 30 mm hole in the middle
    part = bd.Box(120, 80, 6, align=CENTRE_BASE) - bd.Pos(0, 0, 3) * bd.Cylinder(15, 6)
    for x in (-50, 50):
        for y in (-30, 30):
            part -= bd.Pos(x, y, 3) * bd.Cylinder(3.3, 6)
    part.label = "plate"
    return part


@model
def thin_wall_box():
    # a 30 mm cup with 0.4 mm walls: under the 0.8 mm that filament printing needs
    part = bd.Box(30, 30, 20, align=CENTRE_BASE) - bd.Pos(0, 0, 2) * bd.Box(29.2, 29.2, 20, align=CENTRE_BASE)
    part.label = "thin_wall_box"
    return part


@model
def narrow_slot_plate():
    # a 100 x 60 mm outline with a 0.1 mm slot: narrower than a 0.2 mm cut
    return bd.Rectangle(100, 60) - bd.SlotCenterToCenter(30, 0.1)


def legs():
    # two legs of 2 mm sheet, 60 and 30 mm long, with a sharp corner between them
    return bd.Box(60, 40, SHEET, align=CORNER_BASE) + bd.Box(SHEET, 40, 30, align=CORNER_BASE)


@model
def sharp_bracket():
    # no brake bends a sharp corner
    part = legs()
    part.label = "sharp_bracket"
    return part


@model
def bracket():
    # the same with a real bend: an inside and an outside radius about one axis
    part = legs()
    along = part.edges().filter_by(bd.Axis.Y)
    inside = [e for e in along if abs(e.center().X - SHEET) < 1e-6 and abs(e.center().Z - SHEET) < 1e-6]
    outside = [e for e in along if abs(e.center().X) < 1e-6 and abs(e.center().Z) < 1e-6]
    part = part.fillet(BEND, inside).fillet(BEND + SHEET, outside)
    part.label = "bracket"
    return part


@model
def cantilever():
    # a 100 x 10 x 10 mm bar along X: held at x = 0, loaded at x = 100
    bar = bd.Box(100, 10, 10, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER))
    bar.label = "bar"
    return bar


if __name__ == "__main__":
    plate().export(str(OUT / "plate.step"))
    thin_wall_box().export(str(OUT / "thin-wall-box.step"))
    narrow_slot_plate().export(str(OUT / "narrow-slot.dxf"))
    sharp_bracket().export(str(OUT / "sharp-bracket.step"))
    bracket().export(str(OUT / "bracket.step"))
    cantilever().export(str(OUT / "cantilever.step"))
