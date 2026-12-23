"""Measure every solder-mask web in an exported mask Gerber, from the Gerber itself.

KiCad's board-side checks see pads; the fab sees the Gerber. This reads the mask openings KiCad wrote
(flashes of C, R, O and KiCad's RoundRect macro, and G36/G37 regions) and measures the web between
every pair, exactly: each flashed opening is a convex core grown by a radius (a point for a circle, a
segment for an obround, the corner polygon for a RoundRect), so the web is the distance between cores
less both radii. Regions are polygons, their arcs sampled every 5 degrees.

  python check-gerber-mask-webs.py BOARD-F_Mask.gts [--min 0.10] [--window X0,Y0,X1,Y1]

Coordinates are KiCad's page mm (y down), as the board file and DRC report them, which holds while the
drill and place origin is unset. The run fails when any web is under --min. Openings that touch or
overlap are one opening on the film: they are listed as merged, not as webs.
"""
import argparse
import itertools
import math
import re
import sys


def seg_seg(a, b, c, d):
    """Least distance between segments ab and cd (either may be a point)."""
    def point_seg(p, s, e):
        vx, vy = e[0] - s[0], e[1] - s[1]
        n = vx * vx + vy * vy
        t = 0.0 if n == 0 else max(0.0, min(1.0, ((p[0] - s[0]) * vx + (p[1] - s[1]) * vy) / n))
        return math.hypot(p[0] - s[0] - t * vx, p[1] - s[1] - t * vy)

    def cross(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])

    if a != b and c != d:
        d1, d2, d3, d4 = cross(c, d, a), cross(c, d, b), cross(a, b, c), cross(a, b, d)
        if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)) and 0 not in (d1, d2, d3, d4):
            return 0.0
    return min(point_seg(a, c, d), point_seg(b, c, d), point_seg(c, a, b), point_seg(d, a, b))


def inside(p, poly):
    if len(poly) < 3:
        return False
    hit = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1):
            hit = not hit
    return hit


def edges(poly):
    return list(zip(poly, poly[1:] + poly[:1])) if len(poly) > 2 else [(poly[0], poly[-1])]


def web(a, b):
    """Mask between openings a and b: (core polygon, radius) each; 0 or less means one opening."""
    if inside(a[0][0], b[0]) or inside(b[0][0], a[0]):
        return -1.0
    core = min(seg_seg(p, q, r, s) for p, q in edges(a[0]) for r, s in edges(b[0]))
    return core - a[1] - b[1]


def read_gerber(text):
    fs = re.search(r"%FSLAX(\d)(\d)Y(\d)(\d)\*%", text)
    scale = 10 ** int(fs.group(2))
    if "%MOMM*%" not in text:
        sys.exit("only millimetre Gerbers are read")
    apertures = {}
    for m in re.finditer(r"%ADD(\d+)([A-Za-z_][A-Za-z_0-9]*),?([^*%]*)\*%", text):
        apertures[int(m.group(1))] = (m.group(2), [float(v) for v in m.group(3).split("X") if v])
    body = re.sub(r"%[^%]*%", "", text)
    openings, region, pts, cur, x, y, mode = [], False, [], None, 0, 0, "G01"

    def flash(px, py):
        kind, p = apertures[cur]
        if kind == "C":
            core, r = [(px, py)], p[0] / 2
        elif kind == "R":
            core, r = [(px - p[0] / 2, py - p[1] / 2), (px + p[0] / 2, py - p[1] / 2),
                       (px + p[0] / 2, py + p[1] / 2), (px - p[0] / 2, py + p[1] / 2)], 0.0
        elif kind == "O":
            r = min(p[0], p[1]) / 2
            dx, dy = (p[0] / 2 - r, 0) if p[0] >= p[1] else (0, p[1] / 2 - r)
            core = [(px - dx, py - dy), (px + dx, py + dy)]
        elif kind == "RoundRect":
            r, rot = p[0], math.radians(p[9])
            c, s = math.cos(rot), math.sin(rot)
            core = [(px + c * p[i] - s * p[i + 1], py + s * p[i] + c * p[i + 1]) for i in (1, 3, 5, 7)]
        else:
            sys.exit(f"aperture D{cur} is {kind}, which this check does not read")
        openings.append((core, r))

    for cmd in re.findall(r"([^*]+)\*", body):
        cmd = cmd.strip()
        if cmd in ("G01", "G02", "G03"):
            mode = cmd
            continue
        if cmd == "G36":
            region, pts = True, []
            continue
        if cmd == "G37":
            openings.append((pts, 0.0))
            region = False
            continue
        m = re.match(r"^D(\d+)$", cmd)
        if m and int(m.group(1)) >= 10:
            cur = int(m.group(1))
            continue
        m = re.match(r"^(G0[123])?(?:X(-?\d+))?(?:Y(-?\d+))?(?:I(-?\d+))?(?:J(-?\d+))?D0([123])$", cmd)
        if not m:
            continue
        mode = m.group(1) or mode
        nx = int(m.group(2)) / scale if m.group(2) else x
        ny = int(m.group(3)) / scale if m.group(3) else y
        op = m.group(6)
        if region and op == "1" and mode in ("G02", "G03"):
            ci, cj = int(m.group(4) or 0) / scale, int(m.group(5) or 0) / scale
            cx, cy = x + ci, y + cj
            a0, a1 = math.atan2(y - cy, x - cx), math.atan2(ny - cy, nx - cx)
            sweep = a1 - a0
            if mode == "G03" and sweep <= 0:
                sweep += 2 * math.pi
            if mode == "G02" and sweep >= 0:
                sweep -= 2 * math.pi
            rad = math.hypot(x - cx, y - cy)
            n = max(2, int(abs(sweep) / math.radians(5)))
            pts += [(cx + rad * math.cos(a0 + sweep * k / n), cy + rad * math.sin(a0 + sweep * k / n)) for k in range(1, n + 1)]
        elif region and op in ("1", "2"):
            if op == "2" and pts:
                sys.exit("a region with more than one contour: not read")
            pts.append((nx, ny))
        elif op == "3":
            flash(nx, ny)
        x, y = nx, ny
    # Gerber y is up; KiCad's page is y down
    return [([(px, -py) for px, py in core], r) for core, r in openings]


def bbox(o):
    xs, ys = [p[0] for p in o[0]], [p[1] for p in o[0]]
    return min(xs) - o[1], min(ys) - o[1], max(xs) + o[1], max(ys) + o[1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("gerber")
    ap.add_argument("--min", type=float, default=0.10, help="least web allowed, mm (JLCPCB's green: 0.10)")
    ap.add_argument("--window", help="X0,Y0,X1,Y1 in page mm: report only openings inside it")
    args = ap.parse_args()
    openings = read_gerber(open(args.gerber, encoding="utf-8").read())
    if args.window:
        x0, y0, x1, y1 = (float(v) for v in args.window.split(","))
        openings = [o for o in openings if x0 <= bbox(o)[0] and bbox(o)[2] <= x1 and y0 <= bbox(o)[1] and bbox(o)[3] <= y1]
    print(f"{len(openings)} mask openings{' in the window' if args.window else ''}")
    centre = lambda o: tuple(round((a + b) / 2, 3) for a, b in zip(bbox(o)[:2], bbox(o)[2:]))
    webs, merged = [], []
    for a, b in itertools.combinations(openings, 2):
        ba, bb = bbox(a), bbox(b)
        if ba[0] - 1 > bb[2] or bb[0] - 1 > ba[2] or ba[1] - 1 > bb[3] or bb[1] - 1 > ba[3]:
            continue    # more than 1 mm apart
        w = web(a, b)
        (merged if w <= 1e-9 else webs).append((w, centre(a), centre(b)))
    webs.sort()
    for w, ca, cb in webs[:8]:
        print(f"  web {w:.4f} mm between openings at {ca} and {cb}")
    for w, ca, cb in merged:
        print(f"  merged: openings at {ca} and {cb} touch or overlap")
    under = [w for w, _, _ in webs if w < args.min - 1e-6]
    least = webs[0][0] if webs else math.inf
    print(f"least web {least:.4f} mm; {len(under)} under {args.min} mm; {len(merged)} pair(s) merged")
    sys.exit(1 if under else 0)


if __name__ == "__main__":
    main()
