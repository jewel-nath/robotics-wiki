"""Drawing check: no text on a schematic sheet overlaps another text, and no wire runs through one.

    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export svg -o OUTDIR ROOT.kicad_sch
    python check-schematic-text.py OUTDIR/*.svg
    python check-schematic-text.py --self-test

KiCad's SVG export writes one file per sheet and draws every text as strokes, in a group of class
"stroked-text" whose <desc> holds the string. A text's box is the extent of its own strokes, so it
is exact at any rotation. The SVG files are read as data; the schematic itself is never touched.

Hits:
1. two texts whose boxes overlap: a value over a reference, a label over a pin number, a symbol's
   pin names over each other;
2. a text that a wire runs through (KiCad's default wire colour, #009600).
ERC and Konnect's check_schematic_overlaps see neither: they check connections and symbol bodies,
not where the texts landed.

Exit codes: 0 no hits, 1 hits, 2 unreadable input. Standard library only.
"""
import argparse
import glob
import itertools
import os
import re
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
WIRE = "#009600"
NUMBER = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def polylines(d):
    """The polylines of an SVG path drawn with M, L and Z only, as KiCad writes lines and text."""
    if re.search(r"[A-KN-Ya-z]", d.replace("e", "")):
        raise ValueError("path command other than M, L, Z: %r" % d[:60])
    lines, current = [], []
    for command, args in re.findall(r"([MLZ])([^MLZ]*)", d):
        values = [float(v) for v in NUMBER.findall(args)]
        points = list(zip(values[0::2], values[1::2]))
        if command == "M":
            if len(current) > 1:
                lines.append(current)
            current = points  # pairs after the first are implicit line-tos
        elif command == "L":
            current = current + points
        elif current:
            current = current + [current[0]]
    if len(current) > 1:
        lines.append(current)
    return lines


def read_sheet(source):
    """(texts, wires) of one KiCad SVG: texts as (string, [x0, y0, x1, y1]) in mm, wires as segments."""
    root = ET.parse(source).getroot()
    texts, wires = [], []

    def walk(node, stroke, transformed):
        found = re.search(r"stroke:\s*(#[0-9A-Fa-f]{6})", node.get("style", ""))
        if found:
            stroke = found.group(1).upper()
        transformed = transformed or node.get("transform") is not None
        if node.tag == SVG + "g" and node.get("class") == "stroked-text":
            if transformed:
                raise ValueError("stroked text under a transform: its coordinates are not absolute")
            desc = node.find(SVG + "desc")
            points = [p for path in node.iter(SVG + "path") for line in polylines(path.get("d", ""))
                      for p in line]
            if points:
                xs, ys = [p[0] for p in points], [p[1] for p in points]
                texts.append(((desc.text or "") if desc is not None else "", [min(xs), min(ys), max(xs), max(ys)]))
            return
        if node.tag == SVG + "path" and stroke == WIRE:
            if transformed:
                raise ValueError("wire under a transform: its coordinates are not absolute")
            for line in polylines(node.get("d", "")):
                wires.extend(zip(line, line[1:]))
        for child in node:
            walk(child, stroke, transformed)

    walk(root, None, False)
    # KiCad draws some texts twice in the same place (a symbol's pin texts, power-symbol values)
    unique, seen = [], set()
    for s, box in texts:
        key = (s, tuple(round(v, 2) for v in box))
        if key not in seen:
            seen.add(key)
            unique.append((s, box))
    return unique, wires


def boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def segment_crosses_box(p, q, box):
    """True when the segment p-q passes through the inside of the box (Liang-Barsky clipping)."""
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for edge_p, edge_q in ((-dx, p[0] - box[0]), (dx, box[2] - p[0]), (-dy, p[1] - box[1]), (dy, box[3] - p[1])):
        if edge_p == 0:
            if edge_q <= 0:
                return False
        else:
            t = edge_q / edge_p
            if edge_p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 >= t1:
                return False
    return True


def check(texts, wires):
    """List of hit lines for one sheet."""
    hits = []
    for (s1, b1), (s2, b2) in itertools.combinations(texts, 2):
        if boxes_overlap(b1, b2):
            hits.append("text over text: %r at (%.1f, %.1f) and %r at (%.1f, %.1f)" % (s1, b1[0], b1[1], s2, b2[0], b2[1]))
    for s, b in texts:
        if any(segment_crosses_box(p, q, b) for p, q in wires):
            hits.append("wire through text: %r at (%.1f, %.1f)" % (s, b[0], b[1]))
    return hits


def run(paths):
    total = 0
    for path in paths:
        texts, wires = read_sheet(path)
        hits = check(texts, wires)
        total += len(hits)
        print("%s: %d texts, %d wire segments, %d hit(s)" % (os.path.basename(path), len(texts), len(wires), len(hits)))
        for hit in hits:
            print("  " + hit)
    print("\n%d hit(s) in %d sheet(s)" % (total, len(paths)))
    return 1 if total else 0


def self_test():
    def text(s, x0, y0, x1, y1):
        # strokes drawn as two diagonals, so the box is exactly (x0, y0)-(x1, y1)
        return ('<g class="stroked-text"><desc>%s</desc><path d="M%g %g\nL%g %g" />'
                '<path d="M%g %g\nL%g %g" /></g>' % (s, x0, y0, x1, y1, x0, y1, x1, y0))

    def sheet(body):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
                '<g style="fill:none; stroke:#006464;">%s</g></svg>' % body)

    wire = '<g style="fill:none; \nstroke:#009600; stroke-width:0.1524;">%s</g>'
    body_line = '<g style="stroke:#840000;">%s</g>'
    cases = [
        ("overlapping texts", text("R1", 10, 10, 12, 11) + text("100k", 11.5, 10.5, 14, 11.5), "", 1),
        ("texts side by side", text("R1", 10, 10, 12, 11) + text("100k", 12.5, 10, 15, 11), "", 0),
        ("wire through a text", text("C1", 20, 20, 22, 21), wire % '<path d="M21 15\nL21 25" />', 1),
        ("wire beside a text", text("D1", 40, 40, 42, 41), wire % '<path d="M38 42\nL45 42" />', 0),
        ("wire ending short of a text", text("D2", 40, 40, 42, 41), wire % '<path d="M38 40.5\nL39.9 40.5" />', 0),
        ("body line through a text is not a wire", text("U1", 30, 30, 32, 31), body_line % '<path d="M31 25\nL31 35" />', 0),
        ("polyline wire in comma form", text("L1", 50, 50, 52, 51), wire % '<path d="M 49,50.5\n53,50.5 Z" />', 1),
        ("a text drawn twice in one place counts once", text("GND", 70, 70, 73, 71) + text("GND", 70, 70, 73, 71), "", 0),
        ("rotated invisible text is ignored, its strokes count",
         '<g transform="rotate(-90 60 60)"><text x="60" y="60">VDD</text></g>' + text("VDD", 59.5, 57, 60.5, 61)
         + text("GND", 59.7, 60.5, 60.3, 63), "", 1),
    ]
    failed = 0
    for name, texts_svg, wires_svg, expected in cases:
        path = os.path.join(os.environ.get("TEMP", "."), "check-schematic-text-self-test.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(sheet(texts_svg + wires_svg))
        try:
            hits = check(*read_sheet(path))
        finally:
            os.remove(path)
        ok = len(hits) == expected
        failed += not ok
        print("%s %s: %d hit(s), expected %d" % ("PASS" if ok else "FAIL", name, len(hits), expected))
    try:
        polylines("M0 0 A 1 1 0 0 1 2 2")
        print("FAIL an arc in a checked path is refused")
        failed += 1
    except ValueError:
        print("PASS an arc in a checked path is refused")
    print("\n%d of %d self-test case(s) failed" % (failed, len(cases) + 1))
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("svg", nargs="*", help="the SVG files kicad-cli exported, one per sheet")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    paths = [p for pattern in args.svg for p in (sorted(glob.glob(pattern)) or [pattern])]
    if not paths:
        parser.error("give the exported SVG files, or --self-test")
    try:
        return run(paths)
    except (OSError, ET.ParseError, ValueError) as error:
        print("unreadable input: %s" % error)
        return 2


if __name__ == "__main__":
    sys.exit(main())
