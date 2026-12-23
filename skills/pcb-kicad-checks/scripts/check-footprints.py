"""Gate step 6: every part has a footprint, every symbol pin a copper pad, every copper pad a pin,
and every footprint fits its symbol's footprint filters.

    python check-footprints.py NETLIST.xml --fp-lib-table PROJECT/fp-lib-table [--allow REF.PAD ...]
    python check-footprints.py --self-test

NETLIST.xml is KiCad's XML export, read-only (never the .kicad_sch itself):
    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export netlist --format kicadxml -o X.xml ROOT.kicad_sch
Footprints are read, read-only, from the libraries in the project's fp-lib-table and from KiCad's
own folder (KICAD10_FOOTPRINT_DIR, by default C:/Program Files/KiCad/10.0/share/kicad/footprints).

Errors:
1. a part with no footprint, or a footprint that is not found;
2. a symbol pin with no copper pad of its number: that pin gets no copper;
3. a numbered copper pad with no symbol pin: it gets no net. A mechanical pad, such as a switch's
   shield tab, is allowed one by one with --allow REF.PAD, its reason written in the step-6 record.
Pads with no number, and paste-only or mask-only apertures, are not pins and are ignored.

Warnings: a footprint outside its symbol's filters (KiCad's ERC skips that check by default; each
one is written down with its reason), and an --allow entry that matched nothing.

Exit codes: 0 no errors, 1 errors, 2 unreadable input. Standard library only.
"""
import argparse
import fnmatch
import os
import sys
import xml.etree.ElementTree as ET

from kicad_footprint import Libraries, footprint_from_text, has_copper


def symbols_of(root):
    """symbols['Lib:Part'] = (pin numbers, footprint filters), from the netlist's libparts."""
    out = {}
    for lp in root.iter("libpart"):
        key = "%s:%s" % (lp.get("lib"), lp.get("part"))
        out[key] = ({pin.get("num") for pin in lp.iter("pin")}, [fp.text for fp in lp.iter("fp") if fp.text])
    return out


def check(netlist_xml, load, allowed=()):
    """load('Lib:Name') returns the footprint as data or None. Returns (errors, warnings, footprints)."""
    root = ET.fromstring(netlist_xml)
    symbols = symbols_of(root)
    errors, warnings, cache, used = [], [], {}, set()
    for comp in root.iter("comp"):
        ref, fpid = comp.get("ref"), comp.findtext("footprint") or ""
        src = comp.find("libsource")
        sym = "%s:%s" % (src.get("lib"), src.get("part"))
        if not fpid:
            errors.append("%s has no footprint" % ref)
            continue
        if fpid not in cache:
            cache[fpid] = load(fpid)
        fp = cache[fpid]
        if fp is None:
            errors.append("%s: footprint %s not found" % (ref, fpid))
            continue
        pins, filters = symbols.get(sym, (set(), []))
        copper = {p["number"] for p in fp["pads"] if p["number"] and has_copper(p)}
        for pin in sorted(pins - copper):
            errors.append("%s pin %s has no copper pad in %s" % (ref, pin, fpid))
        for pad in sorted(copper - pins):
            key = "%s.%s" % (ref, pad)
            if key in allowed:
                used.add(key)
            else:
                errors.append("%s pad %s of %s has no symbol pin" % (ref, pad, fpid))
        name = fpid.split(":", 1)[-1]
        if filters and not any(fnmatch.fnmatchcase(fpid if ":" in f else name, f) for f in filters):
            warnings.append("%s: %s is outside %s's filters %s" % (ref, fpid, sym, filters))
    for key in sorted(set(allowed) - used):
        warnings.append("--allow %s matched no pad" % key)
    return errors, warnings, len(cache)


# --- negative cases: each rule must be seen to fail ------------------------------------------
def fixture_footprint(pads):
    """A .kicad_mod text with the given (number, type, layers, extra) pads."""
    body = "".join('(pad "%s" %s rect (at 0 0) (size 1 1) (layers %s)%s)'
                   % (num, kind, " ".join('"%s"' % l for l in layers), extra) for num, kind, layers, extra in pads)
    return '(footprint "X" (descr "a \\"quoted\\" word") (attr smd) %s)' % body


SMD = ("F.Cu", "F.Paste", "F.Mask")
TWO = [("1", "smd", SMD, ""), ("2", "smd", SMD, "")]
FOOTPRINTS = {
    "Lib:Two": TWO,
    "Lib:TwoAperture": TWO + [("", "smd", ("F.Paste",), ""), ("", "smd", ("F.Mask",), "")],
    "Lib:TwoMP": TWO + [("MP", "smd", SMD, "")],
    "Lib:TwoMaskOnly3": TWO + [("3", "smd", ("F.Mask",), "")],
    "Lib:TwoTHT3": TWO + [("3", "thru_hole", ("*.Cu", "*.Mask"), " (drill 0.8)")],
}


def fixture_netlist(parts, pins=("1", "2"), filters=("Lib:Two*",)):
    comps = "".join('<comp ref="%s"><value>x</value><footprint>%s</footprint>'
                    '<libsource lib="Device" part="X"/></comp>' % (ref, fp) for ref, fp in parts)
    libpart = ('<libpart lib="Device" part="X"><footprints>%s</footprints><pins>%s</pins></libpart>'
               % ("".join("<fp>%s</fp>" % f for f in filters), "".join('<pin num="%s"/>' % p for p in pins)))
    return "<export><components>%s</components><libparts>%s</libparts></export>" % (comps, libpart)


def fixture_load(fpid):
    pads = FOOTPRINTS.get(fpid)
    return footprint_from_text(fixture_footprint(pads)) if pads else None


CASES = [
    # (name, netlist, allow, expected: "ok" / "error" / "warning", text that must appear)
    ("matching pins and pads pass", fixture_netlist([("R1", "Lib:Two")]), (), "ok", None),
    ("unnumbered paste and mask apertures are not pins", fixture_netlist([("R1", "Lib:TwoAperture")]), (), "ok", None),
    ("a part with no footprint is an error", fixture_netlist([("R1", "")]), (), "error", "R1 has no footprint"),
    ("a footprint not found is an error", fixture_netlist([("R1", "Lib:Gone")]), (), "error", "not found"),
    ("a pin with no pad is an error", fixture_netlist([("R1", "Lib:Two")], pins=("1", "2", "3")), (), "error",
     "R1 pin 3 has no copper pad"),
    ("a mask-only pad is not copper for a pin", fixture_netlist([("R1", "Lib:TwoMaskOnly3")], pins=("1", "2", "3")),
     (), "error", "R1 pin 3 has no copper pad"),
    ("a through-hole pad on *.Cu is copper", fixture_netlist([("R1", "Lib:TwoTHT3")], pins=("1", "2", "3")), (),
     "ok", None),
    ("a copper pad with no pin is an error", fixture_netlist([("R1", "Lib:TwoMP")]), (), "error",
     "R1 pad MP of Lib:TwoMP has no symbol pin"),
    ("an allowed mechanical pad passes", fixture_netlist([("R1", "Lib:TwoMP")]), ("R1.MP",), "ok", None),
    ("an allow entry that matched nothing warns", fixture_netlist([("R1", "Lib:Two")]), ("R1.MP",), "warning",
     "matched no pad"),
    ("a footprint outside the filters warns", fixture_netlist([("R1", "Lib:Two")], filters=("SOT?23*",)), (),
     "warning", "outside"),
    ("a filter with a library matches Lib:Name", fixture_netlist([("R1", "Lib:Two")], filters=("Lib:T*",)), (),
     "ok", None),
]


def self_test():
    failed = 0
    for name, netlist, allow, expected, text in CASES:
        errors, warnings, _ = check(netlist, fixture_load, allow)
        got = "error" if errors else ("warning" if warnings else "ok")
        ok = got == expected and (text is None or any(text in line for line in errors + warnings))
        failed += not ok
        print("%s %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else " (got %s: %s)" % (got, errors + warnings)))
    descr = footprint_from_text(fixture_footprint(TWO))["descr"]
    ok = descr == 'a "quoted" word'
    failed += not ok
    print("%s an escaped quote in a string is read" % ("PASS" if ok else "FAIL"))
    print("%d case(s), %d failed" % (len(CASES) + 1, failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("netlist", nargs="?")
    ap.add_argument("--fp-lib-table", metavar="FILE", help="the project's fp-lib-table")
    ap.add_argument("--allow", action="append", default=[], metavar="REF.PAD",
                    help="a mechanical pad with no symbol pin, allowed by name")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.netlist:
        ap.error("give a netlist, or --self-test")
    try:
        with open(args.netlist, encoding="utf-8") as f:
            netlist = f.read()
        libraries = Libraries(args.fp_lib_table)
        errors, warnings, count = check(netlist, libraries.load, set(args.allow))
    except (OSError, ET.ParseError, IndexError, TypeError) as exc:
        print("cannot read input: %s" % exc, file=sys.stderr)
        return 2
    for line in errors:
        print("ERROR  " + line)
    for line in warnings:
        print("WARN   " + line)
    print("\n%d error(s), %d warning(s); %d footprints read" % (len(errors), len(warnings), count))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
