"""Compare two KiCad XML netlists: proof that a drawing-only edit changed no connection.

    python compare-netlists.py BEFORE.xml AFTER.xml
    python compare-netlists.py --fields-may-change BEFORE.xml AFTER.xml
    python compare-netlists.py --self-test

Export each netlist with
    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export netlist --format kicadxml -o X.xml ROOT.kicad_sch

Errors:
1. a part added or removed;
2. a part whose value, footprint, symbol, sheet or any field changed;
3. a change in connectivity: the pins are grouped by net, and every group before must be a group
   after (so KiCad's automatic names, Net-(...) and unconnected-(...), may change freely);
4. a named net whose name changed or that is gone.
Warning: a net that gained a name it did not have before.

Use it around any edit meant to move only the drawing: a tidy pass, a symbol update, restoring
footprint metadata (pcb-freeze-gate step 8).

With --fields-may-change, for an edit meant to change parts but not connections (the sourcing
audit's values, footprints and LCSC numbers, gate step 4): a part's value, footprint and field
changes are listed as CHANGED instead of errors, for checking against the plan line by line. A
part added or removed, a symbol or sheet change, and rules 3 and 4 are still errors.

With --plan PLAN.json, for an edit meant to change connections (the ratings check's changes, gate
step 5, or a footprint pass, gate step 6). The plan names the parts it adds or changes, with the
properties they must have, and where each pin it touches must land: a net name, "=REF.PIN" for
the same net as another pin, or null for a pin that must be gone.

    {"parts": {"R232": {"value": "100R", "field LCSC": "C22775"},
               "J21": {"symbol": "Connector_Generic:Conn_01x04"}},
     "pins": {"R232.1": "tof-i2c-sda", "R232.2": "=J22.3", "J22.3": "=R232.2", "J21.MP": null}}

Every pin of an added part must be in the plan. A changed part may differ only in the properties
the plan names. Rules 3 and 4 then run on the nets with the planned pins taken out, so any
connection the plan does not name is still an error.

Exit codes: 0 no errors, 1 errors, 2 unreadable input. Standard library only.
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET

AUTO_NET = re.compile(r"^(Net-\(|unconnected-\()")


def is_auto(full_name):
    """KiCad's automatic names (Net-(...), unconnected-(...)) carry no sheet path, but may hold a
    slash from a pin name: Net-(U30-EN/UVLO)."""
    return bool(AUTO_NET.match(full_name))


def load(xml_text):
    """Returns (parts, nets): parts[ref] = {property: value}; nets[full name] = frozenset((ref, pin))."""
    root = ET.fromstring(xml_text)
    parts = {}
    for comp in root.iter("comp"):
        props = {"value": comp.findtext("value") or "", "footprint": comp.findtext("footprint") or ""}
        lib = comp.find("libsource")
        if lib is not None:
            props["symbol"] = "%s:%s" % (lib.get("lib"), lib.get("part"))
        sheet = comp.find("sheetpath")
        if sheet is not None:
            props["sheet"] = sheet.get("names")
        for field in comp.iter("field"):
            props["field " + field.get("name")] = field.text or ""
        parts[comp.get("ref")] = props
    nets = {net.get("name"): frozenset((n.get("ref"), n.get("pin")) for n in net.iter("node"))
            for net in root.iter("net")}
    return parts, nets


def pins_text(pins, limit=6):
    shown = sorted("%s.%s" % p for p in pins)
    return ", ".join(shown[:limit]) + (" ..." if len(shown) > limit else "")


def is_field(key):
    """A part property a sourcing edit may change: its value, its footprint, or a field."""
    return key in ("value", "footprint") or key.startswith("field ")


def split_pin(text):
    """'R14.1' -> ('R14', '1')."""
    ref, _, pin = text.rpartition(".")
    return ref, pin


def without(nets, pins):
    """Each net's pins minus the given ones; a net left empty drops out."""
    return {name: rest for name, rest in ((n, p - pins) for n, p in nets.items()) if rest}


def check_plan(plan, parts_a, parts_b, nets_b):
    """The plan's own checks. Returns (errors, planned pins, planned parts)."""
    errors = []
    planned_parts = plan.get("parts", {})
    added = set(planned_parts) - set(parts_a)
    pins = {split_pin(key): want for key, want in plan.get("pins", {}).items()}
    for ref in sorted(set(planned_parts) - set(parts_b)):
        errors.append("part %s is in the plan but not in the netlist" % ref)
    for ref in sorted(set(planned_parts) & set(parts_b)):
        for key, want in sorted(planned_parts[ref].items()):
            if parts_b[ref].get(key) != want:
                errors.append("part %s: %s is %r, the plan says %r" % (ref, key, parts_b[ref].get(key), want))
    net_of = {pin: name for name, members in nets_b.items() for pin in members}
    for pin in sorted(p for p in net_of if p[0] in added and p not in pins):
        errors.append("pin %s.%s of a new part is not in the plan" % pin)
    for pin, want in sorted(pins.items()):
        net = net_of.get(pin)
        if want is None:
            if net is not None:
                errors.append("pin %s.%s is on %s, the plan removes it" % (pin + (net,)))
        elif net is None:
            errors.append("planned pin %s.%s is not in the netlist" % pin)
        elif want.startswith("="):
            if split_pin(want[1:]) not in nets_b[net]:
                errors.append("pin %s.%s is on %s, the plan says with %s" % (pin + (net, want[1:])))
        elif net != want and net.rsplit("/", 1)[-1] != want:
            errors.append("pin %s.%s is on %s, the plan says %s" % (pin + (net, want)))
    return errors, set(pins), planned_parts


def compare(before_xml, after_xml, fields_may_change=False, plan=None):
    """Returns (errors, warnings, changed); `changed` stays empty unless fields_may_change."""
    errors, warnings, changed = [], [], []
    parts_a, nets_a = load(before_xml)
    parts_b, nets_b = load(after_xml)
    planned, planned_parts = set(), {}
    if plan is not None:
        errors, planned, planned_parts = check_plan(plan, parts_a, parts_b, nets_b)
        nets_a, nets_b = without(nets_a, planned), without(nets_b, planned)

    # 1, 2: parts and their properties (a property the plan names was checked against it above)
    for ref in sorted(set(parts_a) - set(parts_b)):
        errors.append("part %s (%s) is gone" % (ref, parts_a[ref]["value"]))
    for ref in sorted(set(parts_b) - set(parts_a) - set(planned_parts)):
        errors.append("part %s (%s) is new" % (ref, parts_b[ref]["value"]))
    for ref in sorted(set(parts_a) & set(parts_b)):
        a, b = parts_a[ref], parts_b[ref]
        for key in sorted(set(a) | set(b)):
            if key in planned_parts.get(ref, {}):
                continue
            if a.get(key) != b.get(key):
                line = "part %s: %s changed from %r to %r" % (ref, key, a.get(key), b.get(key))
                (changed if fields_may_change and is_field(key) else errors).append(line)

    # 3: connectivity as groups of pins, whatever the nets are called
    groups_a = {pins: name for name, pins in nets_a.items() if pins}
    groups_b = {pins: name for name, pins in nets_b.items() if pins}
    for pins in sorted(set(groups_a) - set(groups_b), key=pins_text):
        errors.append("connection changed: net %s (%s) is not one net after" % (groups_a[pins], pins_text(pins)))
    for pins in sorted(set(groups_b) - set(groups_a), key=pins_text):
        errors.append("connection changed: net %s (%s) did not exist before" % (groups_b[pins], pins_text(pins)))

    # 4: named nets keep their names
    for name, pins in sorted(nets_a.items()):
        if is_auto(name):
            continue
        if name not in nets_b:
            now = groups_b.get(pins)
            errors.append("named net %s is gone%s" % (name, " (its pins are now %s)" % now if now else ""))
        elif nets_b[name] != pins and pins in groups_b:
            errors.append("named net %s now holds other pins" % name)
    for name, pins in sorted(nets_b.items()):
        old = groups_a.get(pins)
        if not is_auto(name) and name not in nets_a and old is not None and is_auto(old):
            warnings.append("net %s gained the name %s" % (old, name))
    return errors, warnings, changed


# --- negative cases: each rule must be seen to fail ------------------------------------------
def netlist(parts, nets):
    comps = "".join('<comp ref="%s"><value>%s</value><footprint>%s</footprint>'
                    '<fields><field name="LCSC">%s</field></fields>'
                    '<libsource lib="Device" part="R"/><sheetpath names="/power/"/></comp>'
                    % (ref, value, fp, lcsc) for ref, (value, fp, lcsc) in parts.items())
    body = "".join('<net code="%d" name="%s">%s</net>' % (
        i, name, "".join('<node ref="%s" pin="%s"/>' % n for n in nodes))
        for i, (name, nodes) in enumerate(nets.items(), 1))
    return "<export><components>%s</components><nets>%s</nets></export>" % (comps, body)


PARTS = {"R1": ("10k", "R_0603", "TBD"), "R2": ("1k", "R_0603", "C21190")}
NETS = {"vbat-raw": [("R1", "1")], "Net-(R1-Pad2)": [("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]}

CASES = [
    ("the same netlist passes", PARTS, NETS, "ok", None),
    ("an automatic net name may change", PARTS,
     {"vbat-raw": [("R1", "1")], "Net-(R2-Pad1)": [("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]}, "ok", None),
    ("an automatic name with a slash from a pin name may change", PARTS,
     {"vbat-raw": [("R1", "1")], "Net-(U30-EN/UVLO)": [("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]},
     "ok", None),
    ("a pin on another net is an error", PARTS,
     {"vbat-raw": [("R1", "1"), ("R2", "1")], "Net-(R1-Pad2)": [("R1", "2")], "GND": [("R2", "2")]},
     "error", "connection changed"),
    ("two nets merged is an error", PARTS,
     {"vbat-raw": [("R1", "1"), ("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]}, "error", "connection changed"),
    ("a renamed net is an error", PARTS,
     {"/power/vbat-raw": [("R1", "1")], "Net-(R1-Pad2)": [("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]},
     "error", "named net vbat-raw is gone"),
    ("a changed value is an error", dict(PARTS, R1=("4.7k", "R_0603", "TBD")), NETS, "error", "value changed"),
    ("a changed field is an error", dict(PARTS, R2=("1k", "R_0603", "C25804")), NETS, "error", "field LCSC"),
    ("a missing part is an error", {"R1": PARTS["R1"]}, NETS, "error", "part R2 (1k) is gone"),
    ("a new name on an unnamed net only warns", PARTS,
     {"vbat-raw": [("R1", "1")], "vbat-fused": [("R1", "2"), ("R2", "1")], "GND": [("R2", "2")]},
     "ok", "gained the name vbat-fused"),
    # --fields-may-change: part fields are listed, connections still checked
    ("fields may change: a new value and LCSC number are listed, not errors",
     dict(PARTS, R1=("4.7k", "R_0603", "C23162")), NETS, "ok", "part R1: value changed", True),
    ("fields may change: a pin on another net is still an error", dict(PARTS, R1=("4.7k", "R_0603", "C23162")),
     {"vbat-raw": [("R1", "1"), ("R2", "1")], "Net-(R1-Pad2)": [("R1", "2")], "GND": [("R2", "2")]},
     "error", "connection changed", True),
    ("fields may change: a missing part is still an error", {"R1": PARTS["R1"]}, NETS, "error",
     "part R2 (1k) is gone", True),
]

# --plan: R3 goes in series between R1 and R2
SERIES_PARTS = dict(PARTS, R3=("100R", "R_0603", "C22775"))
SERIES_NETS = {"vbat-raw": [("R1", "1")], "Net-(R1-Pad2)": [("R1", "2"), ("R3", "1")],
               "Net-(R2-Pad1)": [("R3", "2"), ("R2", "1")], "GND": [("R2", "2")]}
PLAN = {"parts": {"R3": {"value": "100R"}}, "pins": {"R3.1": "=R1.2", "R3.2": "=R2.1", "R2.1": "=R3.2"}}

PLAN_CASES = [
    ("plan: a resistor put in series passes", SERIES_PARTS, SERIES_NETS, PLAN, "ok", None),
    ("plan: a pin moved to the named net it gives passes", PARTS,
     {"vbat-raw": [("R1", "1"), ("R2", "1")], "Net-(R1-Pad2)": [("R1", "2")], "GND": [("R2", "2")]},
     {"pins": {"R2.1": "vbat-raw"}}, "ok", None),
    ("plan: a pin it does not name is still checked", SERIES_PARTS,
     dict(SERIES_NETS, **{"vbat-raw": [], "GND": [("R2", "2"), ("R1", "1")]}), PLAN, "error",
     "connection changed"),
    ("plan: a planned pin on another net is an error", SERIES_PARTS,
     {"vbat-raw": [("R1", "1")], "Net-(R1-Pad2)": [("R1", "2"), ("R3", "1")], "Net-(R3-Pad2)": [("R3", "2")],
      "GND": [("R2", "2"), ("R2", "1")]}, PLAN, "error", "pin R2.1 is on GND, the plan says with R3.2"),
    ("plan: a part it does not name is still new", dict(SERIES_PARTS, R4=("1k", "R_0603", "C21190")),
     dict(SERIES_NETS, **{"Net-(R4-Pad1)": [("R4", "1")], "Net-(R4-Pad2)": [("R4", "2")]}), PLAN, "error",
     "part R4 (1k) is new"),
    ("plan: a new part's value must match it", dict(PARTS, R3=("1k", "R_0603", "C21190")), SERIES_NETS, PLAN,
     "error", "the plan says '100R'"),
    ("plan: a new part's pin left out of it is an error", SERIES_PARTS, SERIES_NETS,
     {"parts": PLAN["parts"], "pins": {"R3.1": "=R1.2", "R2.1": "=R3.2"}}, "error",
     "pin R3.2 of a new part is not in the plan"),
    ("plan: a change to a part it names passes", dict(PARTS, R2=("1k", "R_0603", "C25804")), NETS,
     {"parts": {"R2": {"field LCSC": "C25804"}}}, "ok", None),
    ("plan: a change to a part must match it", dict(PARTS, R2=("1k", "R_0603", "C25804")), NETS,
     {"parts": {"R2": {"field LCSC": "C21190"}}}, "error", "the plan says 'C21190'"),
    ("plan: a pin it removes passes when gone", PARTS,
     {"vbat-raw": [("R1", "1")], "Net-(R1-Pad2)": [("R1", "2"), ("R2", "1")], "GND": []},
     {"pins": {"R2.2": None}}, "ok", None),
    ("plan: a pin it removes must be gone", PARTS, NETS, {"pins": {"R2.2": None}}, "error",
     "the plan removes it"),
]


def self_test():
    failed = 0
    before = netlist(PARTS, NETS)
    runs = [(label, parts, nets, want, needle, {"fields_may_change": bool(fields)})
            for label, parts, nets, want, needle, *fields in CASES]
    runs += [(label, parts, nets, want, needle, {"plan": plan})
             for label, parts, nets, plan, want, needle in PLAN_CASES]
    for label, parts, nets, want, needle, options in runs:
        errors, warnings, changed = compare(before, netlist(parts, nets), **options)
        got = "error" if errors else "ok"
        text = "\n".join(errors + warnings + changed)
        ok = got == want and (needle is None or needle in text)
        failed += not ok
        print("%-4s %s" % ("PASS" if ok else "FAIL", label))
        if not ok:
            print("     " + (text or "(nothing reported)").replace("\n", "\n     "))
    print("%d case(s), %d failed" % (len(runs), failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("before", nargs="?")
    ap.add_argument("after", nargs="?")
    ap.add_argument("--fields-may-change", action="store_true",
                    help="list part value, footprint and field changes instead of failing on them")
    ap.add_argument("--plan", metavar="PLAN.json",
                    help="the parts an edit adds and where each pin it touches must land")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        sys.exit(self_test())
    if not (args.before and args.after):
        ap.error("give BEFORE.xml and AFTER.xml (or --self-test)")
    try:
        texts = []
        for path in (args.before, args.after):
            with open(path, encoding="utf-8") as f:
                texts.append(f.read())
        plan = None
        if args.plan:
            with open(args.plan, encoding="utf-8") as f:
                plan = json.load(f)
        errors, warnings, changed = compare(*texts, fields_may_change=args.fields_may_change, plan=plan)
    except (OSError, ET.ParseError, ValueError) as e:
        print("could not read the input: %s" % e, file=sys.stderr)
        sys.exit(2)
    for line in errors:
        print("ERROR  " + line)
    for line in warnings:
        print("WARN   " + line)
    for line in changed:
        print("CHANGED " + line)
    parts, nets = load(texts[1])
    pins = sum(len(p) for p in nets.values())
    print("\n%d error(s), %d warning(s), %d field change(s); after: %d parts, %d nets, %d pins"
          % (len(errors), len(warnings), len(changed), len(parts), len(nets), pins))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
