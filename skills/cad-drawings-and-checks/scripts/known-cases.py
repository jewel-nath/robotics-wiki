"""Write test files whose answers are known: a good plate, two parts built to fail, and a bar with a hand-worked answer.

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
    cantilever().export(str(OUT / "cantilever.step"))
