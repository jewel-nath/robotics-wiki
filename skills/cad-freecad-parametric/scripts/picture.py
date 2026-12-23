"""Shaded pictures of a robot's CAD, drawn without FreeCAD's window.

FreeCAD's console cannot take a screenshot, so this draws the parts itself: each part's
triangle mesh, every triangle filled with the part's colour and shaded by how squarely it faces
the light, drawn far to near in an orthographic view. Long triangles are halved first, so that
sorting by their centres does not draw a large face over a nearer small one. Triangles that cut
through each other can still show the wrong one in front at their crossing; for a picture of
whole parts that is rare.

A part may be a FreeCAD Mesh (an arm's STL meshes, say) as well as a Part shape; a mesh is drawn from
its own triangles.
"""

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402


AMBIENT = 0.38          # how lit a face turned away from the light still is
DETAIL = 0.0015         # mesh tolerance, as a share of the parts' overall size
LONGEST = 0.02          # longest triangle edge drawn, as a share of the parts' overall size
DPI = 200
INFINITE = 1e6          # mm; a datum's box is about 1e98
LABEL_PT = 8            # the labels' size
LABEL_LINE = "#666666"


def tight(shape):
    """The real extent: the loose BoundBox follows spline control points and can overshoot."""
    if _is_mesh(shape):
        return shape.BoundBox
    if shape is None or shape.isNull() or not shape.Faces:
        return None
    box = shape.optimalBoundingBox()
    if not box.isValid() or max(box.XLength, box.YLength, box.ZLength) > INFINITE:
        return None
    return box


def _is_mesh(shape):
    """A FreeCAD Mesh has Topology and no tessellate()."""
    return hasattr(shape, "Topology") and not hasattr(shape, "tessellate")


def _rgb(colour):
    colour = colour.lstrip("#")
    return np.array([int(colour[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def _unit(v):
    v = np.array([float(c) for c in v])     # a tuple or a FreeCAD vector
    return v / np.linalg.norm(v)


def _halve(t, limit):
    """Halve each triangle across its longest edge until none is longer than limit; the winding
    is kept, so each half faces the same way."""
    done = []
    while len(t):
        edges = np.stack([np.linalg.norm(t[:, (i + 1) % 3] - t[:, i], axis=1) for i in range(3)], axis=1)
        long = edges.max(axis=1) > limit
        done.append(t[~long])
        t, k = t[long], edges[long].argmax(axis=1)
        # turn each triangle's corners round so that its longest edge runs from corner 0 to corner 1
        t = np.take_along_axis(t, ((np.arange(3)[None, :] + k[:, None]) % 3)[:, :, None], axis=1)
        mid = (t[:, 0] + t[:, 1]) / 2
        t = np.concatenate([np.stack([t[:, 0], mid, t[:, 2]], axis=1), np.stack([mid, t[:, 1], t[:, 2]], axis=1)])
    return np.concatenate(done)


def _mesh(parts, size, look, light, cull, longest=LONGEST):
    """The parts' triangles, far first, and their shades."""
    tris, shades = [], []
    for shape, colour in parts:
        pts, faces = shape.Topology if _is_mesh(shape) else shape.tessellate(size * DETAIL)
        if not faces:
            continue
        p = np.array([(q.x, q.y, q.z) for q in pts])
        t = p[np.array(faces)]
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        keep = np.linalg.norm(n, axis=1) > 1e-12
        if cull:
            keep &= n @ look < 0
        t = _halve(t[keep], size * longest)
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1)[:, None]
        lit = AMBIENT + (1 - AMBIENT) * np.abs(n @ light)
        tris.append(t)
        shades.append(np.clip(lit[:, None] * _rgb(colour)[None, :], 0, 1))
    t = np.concatenate(tris)
    shade = np.concatenate(shades)
    order = np.argsort(-(t @ look).mean(axis=1))
    return t[order], shade[order]


def _place(labels, right, up, lo, hi, per_in):
    """Where each label goes: [(point's x, y, text's y, text, side)], and the two columns'
    widths, in inches. A label goes in the margin on its point's side, at its point's height
    unless that would put it on the one above."""
    mid = (lo[0] + hi[0]) / 2
    gap = LABEL_PT * 1.7 / 72 * per_in
    placed, widths = [], []
    for side in ("L", "R"):
        group = []
        for point, text in labels:
            p = np.array([float(c) for c in point])
            x, y = p @ right, p @ up
            if (x < mid) == (side == "L"):
                group.append((x, y, text))
        group.sort(key=lambda g: -g[1])
        ys = []
        for _x, y, _t in group:
            ys.append(min(y, ys[-1] - gap) if ys else y)
        for i in range(len(ys) - 1, -1, -1):        # those run off the bottom pushed back up
            ys[i] = max(ys[i], lo[1] if i == len(ys) - 1 else ys[i + 1] + gap)
        placed += [(x, y, ty, text, side) for (x, y, text), ty in zip(group, ys)]
        longest = max((len(t) for _x, _y, t in group), default=0)
        widths.append(longest * LABEL_PT * 0.56 / 72 + 0.3 if group else 0.0)
    return placed, widths


def draw(parts, path, view, up, width=2000, title=None, cull=False, overlay=(), longest=LONGEST,
         labels=()):
    """Draw parts, a list of (shape, "#rrggbb"), to a PNG at path.

    view is the direction the eye looks along, toward the parts; up is the direction that is up
    in the picture. width is in pixels. cull leaves out triangles that face away from the eye,
    which keeps thin walls from showing through; use it only for valid solids, whose faces all
    point outward. overlay is drawn last, over the parts, without its faces turned from the eye:
    a flat mark on a surface, such as a logo, which a sort by triangle centres would mix with the
    surface under it. Use it only in a view that sees the mark. longest is the longest triangle
    edge drawn, as a share of the parts' overall size. labels, a list of (point, text), puts
    each text in the margin on its point's side, joined to it by a thin line; the margins widen
    the picture, the parts keep their scale. Give each point on what it names, where the view
    sees it. Returns the number of triangles drawn."""
    look = _unit(view)
    up = _unit(up)
    up = _unit(up - np.dot(up, look) * look)
    right = np.cross(look, up)
    light = _unit(-look + 0.6 * up - 0.5 * right)

    # the tight boxes: a shape's loose box follows its spline control points until it is meshed,
    # so it would make the mesh coarser the first time a shape is drawn
    boxes = [tight(s) or s.BoundBox for s, _ in parts]
    size = max(max(b.XMax for b in boxes) - min(b.XMin for b in boxes),
               max(b.YMax for b in boxes) - min(b.YMin for b in boxes),
               max(b.ZMax for b in boxes) - min(b.ZMin for b in boxes))
    t, shade = _mesh(parts, size, look, light, cull, longest)
    if overlay:
        mark, mark_shade = _mesh(overlay, size, look, light, True, longest)
        t, shade = np.concatenate([t, mark]), np.concatenate([shade, mark_shade])
    flat = np.stack([t @ right, t @ up], axis=-1)

    lo, hi = flat.reshape(-1, 2).min(axis=0), flat.reshape(-1, 2).max(axis=0)
    span = hi - lo
    height = width * span[1] / span[0]
    pad = 0.03 * span.max()
    per_in = (span[0] + 2 * pad) / (width / DPI)        # mm a picture's inch
    placed, (left, right_in) = _place(labels, right, up, lo, hi, per_in) if labels else ([], (0, 0))
    fig = plt.figure(figsize=(width / DPI + left + right_in, height / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.add_collection(PolyCollection(flat, facecolors=shade, edgecolors=shade, linewidths=0.15))
    x0 = lo[0] - pad - left * per_in
    ax.set_xlim(x0, hi[0] + pad + right_in * per_in)
    ax.set_ylim(lo[1] - pad, hi[1] + pad)
    ax.set_aspect("equal")
    ax.axis("off")
    for x, y, ty, text, side in placed:
        tx = lo[0] - pad * 0.4 if side == "L" else hi[0] + pad * 0.4
        ax.plot([x, tx], [y, ty], color=LABEL_LINE, lw=0.5)
        ax.plot([x], [y], marker="o", ms=1.5, color=LABEL_LINE)
        ax.text(tx + (-0.06 if side == "L" else 0.06) * per_in, ty, text, fontsize=LABEL_PT,
                color="#222222", va="center", ha="right" if side == "L" else "left")
    if title:
        ax.text(x0 + pad * 0.5, hi[1] + pad * 0.4, title, fontsize=9, color="#333333", va="top")
    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)
    return len(t)
