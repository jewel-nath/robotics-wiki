"""What a case needs to know from the STEP file of a board: its outer size, its holes, how high the parts stand on both sides, and what sticks out.

    FC_STEP=board.step "<FreeCAD>/bin/freecadcmd.exe" measure-step.py

    FC_JSON=board.json    beside it writes the same as JSON
    FC_FLAT=flat.brep     beside it writes the whole part laid flat: the lower left corner of the board at 0, 0, its underside at height 0, the
                          higher parts up. So it lies as the numbers say, whichever way the maker's file had it. Check a case against it

It takes as the board the largest flat plate, 0.4 to 3.2 mm thick. Look whether it is one: the floor of a housing is such a plate too. Places are
in millimetres from the board's left and lower edge, seen from the side where the higher parts stand. A hole counts when it is round all the way
and goes through the whole board, so half holes at an edge are left out, and so are slots. No plate in the file, as in a servo or a camera in its
housing? Then it gives the outer size alone.

These are the numbers of the drawing. Measure the real part before you print.
"""
import json
import math
import os
import sys
import traceback

import FreeCAD as App
import Part

THICK = (0.4, 3.2)  # mm: what may be a circuit board
LARGE = 0.3  # of the whole outline: a smaller plate is no board but a part of something
FLAT = 0.98  # how straight a face must look along the axis


def tight(shape):
    box = shape.optimalBoundingBox(True, False)  # from the triangles: exact enough, and a file with many free surfaces takes seconds, not hours
    return [box.XMin, box.YMin, box.ZMin], [box.XMax, box.YMax, box.ZMax]


def flat_faces(shape):
    """The flat faces that look along an axis: {(axis, up or down): {height: [(area, face), ...]}}."""
    found = {}
    for face in shape.Faces:
        if not isinstance(face.Surface, Part.Plane):
            continue
        first, last, bottom, top = face.ParameterRange
        outward = tuple(face.normalAt((first + last) / 2, (bottom + top) / 2))
        axis = max(range(3), key=lambda i: abs(outward[i]))
        if abs(outward[axis]) > FLAT:
            height = round(tuple(face.CenterOfMass)[axis], 2)
            found.setdefault((axis, outward[axis] > 0), {}).setdefault(height, []).append((face.Area, face))
    return found


def find_board(shape):
    """The axis across the board and its two corners: the two largest flat sides that look away from each other. A maker's file may hold the
    board and its parts as one solid, so whole solids do not tell."""
    faces, best = flat_faces(shape), None
    low, high = tight(shape)
    for axis in range(3):
        a, b = [i for i in range(3) if i != axis]
        room = (high[a] - low[a]) * (high[b] - low[b])
        # only a side that covers much of the outline can be one of the board
        sides = [{height: same for height, same in faces.get((axis, up), {}).items() if sum(area for area, _ in same) > LARGE * room} for up in (True, False)]
        for top, over in sides[0].items():
            for bottom, under in sides[1].items():
                area = min(sum(area for area, _ in over), sum(area for area, _ in under))
                if THICK[0] <= top - bottom <= THICK[1] and (best is None or area > best[0]):
                    largest = max(area for area, _ in over + under)
                    boxes = [tight(face) for area, face in over + under if area > 0.2 * largest]
                    corner = [min(box[0][i] for box in boxes) for i in range(3)], [max(box[1][i] for box in boxes) for i in range(3)]
                    best = (area, axis, *corner)
    return best and best[1:]


def round_holes(shape, axis, low, high):
    """[(diameter, place along the first other axis, along the second)] of the round holes through the whole board."""
    a, b = [i for i in range(3) if i != axis]
    found = {}
    for face in shape.Faces:
        surface = face.Surface
        if not isinstance(surface, Part.Cylinder) or abs(tuple(surface.Axis)[axis]) < FLAT:
            continue
        first, last, bottom, top = face.ParameterRange
        middle = tuple(face.valueAt((first + last) / 2, (bottom + top) / 2))
        outward = tuple(face.normalAt((first + last) / 2, (bottom + top) / 2))
        centre = tuple(surface.Center)
        if (centre[a] - middle[a]) * outward[a] + (centre[b] - middle[b]) * outward[b] <= 0:  # a round corner or a pin, no hole
            continue
        if not (low[a] < centre[a] < high[a] and low[b] < centre[b] < high[b]):
            continue
        inside = min(top, bottom), max(top, bottom)  # along the hole's own axis
        ends = sorted(tuple(face.valueAt(first, at))[axis] for at in inside)
        length = min(ends[1], high[axis]) - max(ends[0], low[axis])
        if length > 0:
            key = (round(surface.Radius * 2, 2), round(centre[a], 2), round(centre[b], 2))
            found[key] = found.get(key, 0) + (last - first) * length
    whole = 2 * math.pi * (high[axis] - low[axis])
    return [key for key, turned in found.items() if turned > 0.97 * whole]


def laid_flat(shape, axis, flipped, mirrored, low, high):
    """The part turned and moved so that it lies as the numbers say."""
    a, b = [i for i in range(3) if i != axis]
    turn = [[0.0] * 4 for _ in range(3)]
    turn[0][a], turn[0][3] = (-1.0, high[a]) if mirrored else (1.0, -low[a])
    turn[1][b], turn[1][3] = 1.0, -low[b]
    turn[2][axis], turn[2][3] = (-1.0, high[axis]) if flipped else (1.0, -low[axis])
    flat = shape.copy()
    flat.Placement = App.Placement(App.Matrix(*turn[0], *turn[1], *turn[2], 0, 0, 0, 1)).multiply(flat.Placement)
    return flat


def measure(path, flat=None):
    shape = Part.read(path)
    if not shape.Faces:
        raise RuntimeError("no surface in the file")
    shape.tessellate(0.02)
    low, high = tight(shape)
    result = {"file": os.path.basename(path), "solids": len(shape.Solids), "size_mm": [round(high[i] - low[i], 2) for i in range(3)]}
    best = find_board(shape)
    if best is None:
        return result
    axis, board_low, board_high = best
    a, b = [i for i in range(3) if i != axis]
    over, under = high[axis] - board_high[axis], board_low[axis] - low[axis]
    flipped = under > over  # look from the side with the higher parts
    # seen from +axis the first other axis runs right and the second up, or the other way round for y
    mirrored = flipped != (axis == 1)

    def place(at_a, at_b):
        return (round(board_high[a] - at_a if mirrored else at_a - board_low[a], 2), round(at_b - board_low[b], 2))

    left, right = board_low[a] - low[a], high[a] - board_high[a]
    result["board_mm"] = [round(board_high[i] - board_low[i], 2) for i in (a, b)] + [round(board_high[axis] - board_low[axis], 2)]
    result["above_mm"], result["below_mm"] = round(max(over, under), 2), round(max(min(over, under), 0), 2)
    result["out_mm"] = {side: round(max(value, 0), 2) for side, value in zip(("left", "right", "lower", "upper"), (*((right, left) if mirrored else (left, right)), board_low[b] - low[b], high[b] - board_high[b]))}
    if flat:
        laid_flat(shape, axis, flipped, mirrored, board_low, board_high).exportBrep(flat)
    result["holes"] = sorted([diameter, *place(at_a, at_b)] for diameter, at_a, at_b in round_holes(shape, axis, board_low, board_high))
    return result


def told(result):
    lines = ["%s: %d solids, outer size %s mm" % (result["file"], result["solids"], " x ".join("%g" % side for side in result["size_mm"]))]
    if "board_mm" not in result:
        return lines + ["no circuit board found in it"]
    lines.append("board %s mm, parts %g mm above and %g mm below it" % (" x ".join("%g" % side for side in result["board_mm"]), result["above_mm"], result["below_mm"]))
    lines.append("beyond its edges: " + (", ".join("%s %g mm" % (side, value) for side, value in result["out_mm"].items() if value > 0.05) or "nothing"))
    by_size = {}
    for diameter, x, y in result["holes"]:
        by_size.setdefault(diameter, []).append((x, y))
    for diameter in sorted(by_size, reverse=True):
        places = by_size[diameter]
        lines.append("%d hole(s) of %g mm: %s%s" % (len(places), diameter, " ".join("(%g, %g)" % at for at in places[:8]), " ..." if len(places) > 8 else ""))
    return lines


def main():
    path = os.environ.get("FC_STEP")
    if not path:
        raise RuntimeError("say which file: FC_STEP=board.step")
    result = measure(path, os.environ.get("FC_FLAT"))
    print("\n".join(told(result)))
    if os.environ.get("FC_JSON"):
        with open(os.environ["FC_JSON"], "w", encoding="utf-8") as file:
            json.dump(result, file)
    sys.stdout.flush()


try:
    main()
except Exception:
    traceback.print_exc()
    sys.stdout.flush()
    sys.exit(1)
