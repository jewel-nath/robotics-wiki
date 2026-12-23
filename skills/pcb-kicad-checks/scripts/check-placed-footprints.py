"""Placed footprints against their library copies: what a footprint takes to the fab must be what
its library has.

    python check-placed-footprints.py BOARD.kicad_pcb [--fp-lib-table PROJECT/fp-lib-table]
    python check-placed-footprints.py --self-test

Read-only. A tool that places footprints through KiCad's IPC API can drop what the API does not
carry. Seen on 2026-11-20 with Copperpour 0.16.1 on KiCad 10.0.8: a footprint's zone (the ESP32
module's antenna keep-out), pad fabrication properties and pad zone connections. KiCad's DRC flags
some of that as lib_footprint_mismatch, but not all: the lost zone connections passed it.
Copperpour 0.17.0 (2026-11-24) keeps the pad settings; a footprint's zone is still lost, though
its sync now names it first (not_carried).

Per placed footprint, this compares with the library footprint:
  - every pad: number, type, shape, place and turn in the footprint, and all its settings (size,
    drill, layers in any order, fabrication property, zone connection, thermal relief, clearance and
    margins, corner ratios, custom shapes); a setting left unwritten counts as KiCad's default;
  - the footprint's zones and 3D models, its type and its own settings.
Left out: nets and pin names, which come from the schematic; the BOM and position-file flags,
which the schematic sets; texts, which KiCad turns into fields; drawings, which KiCad may write in
another but equal form. Footprints on the back are skipped with a note.

Footprints are read from the project's fp-lib-table, then KiCad's own folder (kicad_footprint.py).
Exit codes: 0 every footprint matches, 1 a difference, 2 unreadable input. Standard library only.
"""
import argparse
import math
import os
import sys

from kicad_footprint import Libraries, children, first, parse

IGNORED_PAD = {"at", "net", "uuid", "tstamp", "pinfunction", "pintype", "teardrops"}
PAD_DEFAULTS = {"remove_unused_layers": ("no",), "keep_end_layers": ("no",)}   # KiCad's when unwritten
SCHEMATIC_FLAGS = {"exclude_from_bom", "exclude_from_pos_files", "dnp"}
OWN_SETTINGS = ("zone_connect", "clearance", "solder_mask_margin", "solder_paste_margin",
                "solder_paste_margin_ratio", "solder_paste_ratio", "thermal_width", "thermal_gap",
                "net_tie_pad_groups", "private_layers")


def number(token):
    try:
        return round(float(token), 6)
    except ValueError:
        return token


def normal(node):
    """A parsed node with its numbers as numbers, so 0.2 equals 0.20."""
    if isinstance(node, list):
        return tuple(normal(c) for c in node)
    return number(node)


def turn(point, angle):
    """A footprint-frame point turned by KiCad's angle: degrees, counter-clockwise on the page, y down."""
    a = math.radians(angle)
    c, s = round(math.cos(a), 12), round(math.sin(a), 12)
    return point[0] * c + point[1] * s, -point[0] * s + point[1] * c


def pose_of(fp):
    at = first(fp, "at")
    return float(at[1]), float(at[2]), float(at[3]) if len(at) > 3 else 0.0


def reference(fp):
    for p in children(fp, "property"):
        if p[1] == "Reference":
            return p[2]
    text = [t for t in children(fp, "fp_text") if t[1] == "reference"]
    return text[0][2] if text else "?"


def pads(fp, fp_angle):
    """{(number, type, shape, x, y): [settings, ...]}; a placed pad's turn is stored whole, so the
    footprint's own turn comes off."""
    out = {}
    for pad in children(fp, "pad"):
        at = first(pad, "at")
        settings = dict(PAD_DEFAULTS)
        settings.update({c[0]: normal(c[1:]) for c in pad[4:] if isinstance(c, list) and c and c[0] not in IGNORED_PAD})
        if "layers" in settings:
            settings["layers"] = tuple(sorted(settings["layers"]))
        flags = tuple(c for c in pad[4:] if not isinstance(c, list))
        if flags:
            settings["flags"] = flags
        settings["turn"] = round(((float(at[3]) if len(at) > 3 else 0.0) - fp_angle) % 360, 6)
        key = (pad[1], pad[2], pad[3], number(at[1]), number(at[2]))
        out.setdefault(key, []).append(settings)
    return out


def zones(fp, pose, absolute):
    """Each zone's layers on this board, rule-area settings and outline, the outline in the
    board's frame: library outlines are moved and turned by the pose; placed ones are stored there."""
    out = []
    for z in children(fp, "zone"):
        layers = first(z, "layers") or first(z, "layer")
        pts = []
        for poly in children(z, "polygon"):
            for p in children(first(poly, "pts"), "xy"):
                x, y = float(p[1]), float(p[2])
                if not absolute:
                    tx, ty = turn((x, y), pose[2])
                    x, y = tx + pose[0], ty + pose[1]
                pts.append((round(x, 3), round(y, 3)))
        out.append((frozenset(layers[1:]) if layers else frozenset(), normal(first(z, "keepout")), frozenset(pts)))
    return out


def models(fp):
    return sorted(repr(normal(m[1:])) for m in children(fp, "model"))


def own(fp):
    """The footprint's type and flags, less the schematic's, and its own settings."""
    attr = first(fp, "attr")
    flags = tuple(sorted(a for a in (attr[1:] if attr else []) if a not in SCHEMATIC_FLAGS))
    return {"attr": flags, **{k: normal(first(fp, k)[1:]) for k in OWN_SETTINGS if first(fp, k)}}


def compare(placed, library, copper_layers):
    """The differences between a placed footprint and its library footprint, as text lines."""
    pose, lines = pose_of(placed), []
    got, want = pads(placed, pose[2]), pads(library, 0.0)
    for key in sorted(set(got) | set(want), key=repr):
        mine, theirs = got.get(key, []), want.get(key, [])
        if len(mine) != len(theirs):
            lines.append("pad %s at (%s, %s): %d placed, %d in the library" % (key[0], key[3], key[4], len(mine), len(theirs)))
            continue
        for a, b in zip(sorted(mine, key=repr), sorted(theirs, key=repr)):
            for k in sorted(set(a) | set(b)):
                if a.get(k) != b.get(k):
                    lines.append("pad %s at (%s, %s): %s is %s, the library has %s" % (
                        key[0], key[3], key[4], k, a.get(k, "missing"), b.get(k, "missing")))
    placed_zones = zones(placed, pose, absolute=True)
    library_zones = [(layers & copper_layers if any(l.endswith(".Cu") for l in layers) else layers, keepout, pts)
                     for layers, keepout, pts in zones(library, pose, absolute=False)]
    placed_zones = [(layers & copper_layers if any(l.endswith(".Cu") for l in layers) else layers, keepout, pts)
                    for layers, keepout, pts in placed_zones]
    if sorted(map(repr, placed_zones)) != sorted(map(repr, library_zones)):
        lines.append("zones: %d placed, %d in the library%s" % (
            len(placed_zones), len(library_zones), "" if len(placed_zones) != len(library_zones) else ", set differently"))
    if models(placed) != models(library):
        lines.append("3D models differ: %s placed, %s in the library" % (models(placed), models(library)))
    if own(placed) != own(library):
        lines.append("footprint settings %s, the library has %s" % (own(placed), own(library)))
    return lines


def check(board, libs):
    """[(reference, footprint id, lines)] for each footprint that differs, and the notes."""
    copper_layers = frozenset(layer[1] for layer in first(board, "layers")[1:]
                              if isinstance(layer, list) and len(layer) > 1 and str(layer[1]).endswith(".Cu"))
    found, notes = [], []
    for fp in children(board, "footprint"):
        ref, fpid = reference(fp), fp[1]
        if (first(fp, "layer") or [None, "F.Cu"])[1] != "F.Cu":
            notes.append("%s is on the back: not compared" % ref)
            continue
        library = libs.tree(fpid)
        if library is None:
            found.append((ref, fpid, ["the library footprint is not found"]))
            continue
        lines = compare(fp, library, copper_layers)
        if lines:
            found.append((ref, fpid, lines))
    return found, notes


# --- self-test: each rule must be seen to work, and to fail where it should ------------------
LIBRARY = '''(footprint "Q" (layer "F.Cu") (attr smd)
  (pad "1" smd rect (at -1 0) (size 1 1) (layers "F.Cu" "F.Mask"))
  (pad "2" thru_hole circle (at 1 0 90) (size 0.6 0.6) (drill 0.3) (property pad_prop_heatsink)
    (layers "*.Cu" "F.Mask") (zone_connect 2))
  (zone (layers "F.Cu" "B.Cu" "In30.Cu") (keepout (tracks not_allowed))
    (polygon (pts (xy 0 -1) (xy 2 -1) (xy 2 -3) (xy 0 -3))))
  (model "q.step" (offset (xyz 0 0 0))))'''

PLACED = '''(footprint "L:Q" (layer "F.Cu") (at 10 20 90) (attr smd exclude_from_bom)
  (property "Reference" "Q1")
  (pad "1" smd rect (at -1 0 90) (size 1.0 1) (layers "F.Cu" "F.Mask") (net 1 "GND"))
  (pad "2" thru_hole circle (at 1 0 180) (size 0.6 0.6) (drill 0.3) (property pad_prop_heatsink)
    (layers "*.Cu" "F.Mask") (zone_connect 2) (net 2 "VCC"))
  (zone (layers "F.Cu" "B.Cu") (keepout (tracks not_allowed))
    (polygon (pts (xy 9 20) (xy 9 18) (xy 7 18) (xy 7 20))))
  (model "q.step" (offset (xyz 0 0 0))))'''


def self_test():
    cases = []

    def case(name, ok):
        cases.append((name, ok))

    class Libs:
        def tree(self, fpid):
            return parse(LIBRARY) if fpid == "L:Q" else None

    def board_with(placed):
        return parse('(kicad_pcb (layers (0 "F.Cu" signal) (2 "B.Cu" signal)) %s)' % placed)

    found, _ = check(board_with(PLACED), Libs())
    case("a turned copy with nets, fields and the BOM flag matches", found == [])
    lost = PLACED.replace(" (zone_connect 2) (net 2", " (net 2")
    found, _ = check(board_with(lost), Libs())
    case("a lost pad zone connection is caught", len(found) == 1 and any("zone_connect" in l for l in found[0][2]))
    lost = PLACED.replace("(property pad_prop_heatsink)\n", "\n")
    found, _ = check(board_with(lost), Libs())
    case("a lost pad property is caught", len(found) == 1 and any("property" in l for l in found[0][2]))
    start, end = PLACED.index("  (zone"), PLACED.index("  (model")
    found, _ = check(board_with(PLACED[:start] + PLACED[end:]), Libs())
    case("a lost zone is caught", len(found) == 1 and any("zones: 0 placed, 1" in l for l in found[0][2]))
    moved = PLACED.replace("(xy 9 20) (xy 9 18)", "(xy 9 21) (xy 9 18)")
    found, _ = check(board_with(moved), Libs())
    case("a zone drawn elsewhere is caught", len(found) == 1 and any("set differently" in l for l in found[0][2]))
    found, _ = check(board_with(PLACED.replace('(model "q.step" (offset (xyz 0 0 0)))', "")), Libs())
    case("a lost 3D model is caught", len(found) == 1 and any("3D models" in l for l in found[0][2]))
    found, _ = check(board_with(PLACED.replace("(at 1 0 180)", "(at 1 0 90)")), Libs())
    case("a pad turned in its footprint is caught", len(found) == 1 and any("turn" in l for l in found[0][2]))
    found, _ = check(board_with(PLACED.replace("(size 1.0 1)", "(size 1.2 1)")), Libs())
    case("a resized pad is caught", len(found) == 1 and any("size" in l for l in found[0][2]))
    found, _ = check(board_with(PLACED.replace('"L:Q"', '"L:Gone"')), Libs())
    case("a footprint missing from the library is caught", len(found) == 1 and "not found" in found[0][2][0])
    found, notes = check(board_with(PLACED.replace('(layer "F.Cu") (at', '(layer "B.Cu") (at')), Libs())
    case("a footprint on the back is noted, not compared", found == [] and len(notes) == 1)

    for name, ok in cases:
        print("%s  %s" % ("ok  " if ok else "FAIL", name))
    failed = sum(not ok for _, ok in cases)
    print("\n%d of %d self-test case(s) failed" % (failed, len(cases)))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("board", nargs="?", help="the .kicad_pcb, read only")
    ap.add_argument("--fp-lib-table", help="the project's fp-lib-table (default: the one beside the board)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.board:
        ap.error("BOARD.kicad_pcb is needed")
    table = a.fp_lib_table or os.path.join(os.path.dirname(os.path.abspath(a.board)), "fp-lib-table")
    try:
        with open(a.board, encoding="utf-8") as f:
            board = parse(f.read())
    except OSError as e:
        print("cannot read %s: %s" % (a.board, e), file=sys.stderr)
        return 2
    found, notes = check(board, Libraries(table if os.path.isfile(table) else None))
    total = len(children(board, "footprint"))
    for ref, fpid, lines in sorted(found):
        print("%s (%s):" % (ref, fpid))
        for line in lines[:12]:
            print("  " + line)
        if len(lines) > 12:
            print("  ... and %d more" % (len(lines) - 12))
    for note in notes:
        print("note: " + note)
    print("\n%d footprint(s) compared, %d differ from their library footprint" % (total - len(notes), len(found)))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
