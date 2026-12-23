"""Read KiCad footprints (.kicad_mod) as data: description, attributes, pads, rule areas and the
courtyard.

Read-only. KiCad's own files change only through KiCad or its MCP server; this module only reads them,
for check-footprints.py, check-placed-footprints.py and part-sizes.py. Standard library only.
"""
import math
import os
import re

KICAD_FOOTPRINTS = os.environ.get("KICAD10_FOOTPRINT_DIR",
                                  "C:/Program Files/KiCad/10.0/share/kicad/footprints")
TOKEN = re.compile(r'[()]|"(?:[^"\\]|\\.)*"|[^\s()]+')
JOIN = 0.005  # mm: courtyard line ends this close are the same point


def parse(text):
    """S-expression text to nested lists; strings lose their quotes."""
    stack, current = [], []
    for token in TOKEN.findall(text):
        if token == "(":
            stack.append(current)
            current = []
        elif token == ")":
            done, current = current, stack.pop()
            current.append(done)
        elif token.startswith('"'):
            current.append(token[1:-1].replace('\\"', '"'))
        else:
            current.append(token)
    return current[0]


def children(node, key):
    return [c for c in node if isinstance(c, list) and c and c[0] == key]


def first(node, key):
    found = children(node, key)
    return found[0] if found else None


def footprint_from_text(text):
    """{'descr', 'attr', 'pads', 'zones'}; each pad has number, type, shape, x, y, rotation, w, h,
    layers, drill (the raw drill list or None) and rratio (None unless roundrect). Each zone has
    name, layers, keepout (a rule area's {item: 'allowed' or 'not_allowed'}, else None) and outline
    (its points)."""
    root = parse(text)
    descr, attr = first(root, "descr"), first(root, "attr")
    pads = []
    for p in children(root, "pad"):
        at, size = first(p, "at")[1:], first(p, "size")[1:]
        drill, rratio = first(p, "drill"), first(p, "roundrect_rratio")
        pads.append({
            "number": p[1], "type": p[2], "shape": p[3],
            "x": float(at[0]), "y": float(at[1]), "rotation": float(at[2]) if len(at) > 2 else 0.0,
            "w": float(size[0]), "h": float(size[1]),
            "layers": first(p, "layers")[1:],
            "drill": drill[1:] if drill else None,
            "rratio": float(rratio[1]) if rratio else None,
        })
    zones = []
    for z in children(root, "zone"):
        layers, name, keepout = first(z, "layers") or first(z, "layer"), first(z, "name"), first(z, "keepout")
        zones.append({
            "name": name[1] if name else "",
            "layers": layers[1:] if layers else [],
            "keepout": {k[0]: k[1] for k in keepout[1:] if isinstance(k, list)} if keepout else None,
            "outline": [xy(p) for poly in children(z, "polygon") for p in children(first(poly, "pts"), "xy")],
        })
    return {"descr": descr[1] if descr else "", "attr": attr[1:] if attr else [], "pads": pads, "zones": zones}


def has_copper(pad):
    return any(layer.endswith(".Cu") for layer in pad["layers"])


# --- courtyard area --------------------------------------------------------------------------
def xy(node):
    return float(node[1]), float(node[2])


def arc_points(start, mid, end, steps=16):
    """Points along the circular arc from start through mid to end."""
    (ax, ay), (bx, by), (cx, cy) = start, mid, end
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-12:
        return [start, end]
    a2, b2, c2 = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    ux = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / d
    uy = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / d
    r = math.hypot(ax - ux, ay - uy)
    a0, a1, a_end = (math.atan2(p[1] - uy, p[0] - ux) for p in (start, mid, end))
    sweep = (a_end - a0) % (2 * math.pi)
    if (a1 - a0) % (2 * math.pi) > sweep:  # mid lies the other way round
        sweep -= 2 * math.pi
    inner = [(ux + r * math.cos(a0 + sweep * i / steps), uy + r * math.sin(a0 + sweep * i / steps))
             for i in range(1, steps)]
    return [start] + inner + [end]


def shoelace(ring):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]))) / 2


def close_loops(paths):
    """Join open paths end to end into closed rings, or None when one does not close."""
    paths, rings = [list(p) for p in paths], []
    while paths:
        ring = paths.pop(0)
        while math.dist(ring[0], ring[-1]) > JOIN:
            for i, p in enumerate(paths):
                if math.dist(ring[-1], p[0]) <= JOIN:
                    ring += p[1:]
                elif math.dist(ring[-1], p[-1]) <= JOIN:
                    ring += p[-2::-1]
                else:
                    continue
                paths.pop(i)
                break
            else:
                return None
        rings.append(ring[:-1])
    return rings


def poly_points(pts):
    ring = []
    for p in pts[1:]:
        if p[0] == "xy":
            ring.append(xy(p))
        elif p[0] == "arc":
            ring += arc_points(xy(first(p, "start")), xy(first(p, "mid")), xy(first(p, "end")))
    return ring


def courtyard(fp, layer="F.CrtYd"):
    """The courtyard of a parsed footprint: (area mm2, (xmin, ymin, xmax, ymax), 'outline' or 'box'),
    or None with no courtyard. Rectangles, polygons and circles count as drawn; lines and arcs are
    joined end to end into closed outlines, and one that does not close is measured by its box."""
    area, points, paths = 0.0, [], []
    for item in fp:
        if not isinstance(item, list) or not item or (first(item, "layer") or [None, None])[1] != layer:
            continue
        kind = item[0]
        if kind == "fp_rect":
            (x0, y0), (x1, y1) = xy(first(item, "start")), xy(first(item, "end"))
            ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        elif kind == "fp_poly":
            ring = poly_points(first(item, "pts"))
        elif kind == "fp_circle":
            (cx, cy), end = xy(first(item, "center")), xy(first(item, "end"))
            r = math.dist((cx, cy), end)
            area += math.pi * r * r
            points += [(cx - r, cy - r), (cx + r, cy + r)]
            continue
        elif kind == "fp_line":
            paths.append([xy(first(item, "start")), xy(first(item, "end"))])
            continue
        elif kind == "fp_arc":
            paths.append(arc_points(xy(first(item, "start")), xy(first(item, "mid")), xy(first(item, "end"))))
            continue
        else:
            continue
        area += shoelace(ring)
        points += ring
    points += [p for path in paths for p in path]
    if not points:
        return None
    box = (min(x for x, _ in points), min(y for _, y in points),
           max(x for x, _ in points), max(y for _, y in points))
    rings = close_loops(paths)
    if rings is None:
        return (box[2] - box[0]) * (box[3] - box[1]), box, "box"
    return area + sum(shoelace(r) for r in rings), box, "outline"


class Libraries:
    """Finds 'Lib:Name': the project's libraries from its fp-lib-table first, then KiCad's own."""

    def __init__(self, fp_lib_table=None, kicad_dir=KICAD_FOOTPRINTS):
        self.kicad_dir = kicad_dir
        self.project = {}
        if fp_lib_table:
            here = os.path.dirname(os.path.abspath(fp_lib_table))
            with open(fp_lib_table, encoding="utf-8") as f:
                for lib in children(parse(f.read()), "lib"):
                    self.project[first(lib, "name")[1]] = first(lib, "uri")[1].replace("${KIPRJMOD}", here)

    def path(self, fpid):
        lib, _, name = fpid.partition(":")
        folder = self.project.get(lib, os.path.join(self.kicad_dir, lib + ".pretty"))
        return os.path.join(folder, name + ".kicad_mod")

    def load(self, fpid):
        """The footprint as data, or None when the file is not there."""
        path = self.path(fpid)
        if not os.path.isfile(path):
            return None
        with open(path, encoding="utf-8") as f:
            return footprint_from_text(f.read())

    def tree(self, fpid):
        """The footprint's parsed S-expression, for courtyard(), or None when the file is not there."""
        path = self.path(fpid)
        if not os.path.isfile(path):
            return None
        with open(path, encoding="utf-8") as f:
            return parse(f.read())
