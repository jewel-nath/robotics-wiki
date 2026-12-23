"""Gate step 2: the schematic's nets equal the pin map.

    python check-schematic-labels.py PIN_MAP.json NETLIST.xml
    python check-schematic-labels.py --self-test

The netlist is KiCad's XML export, read-only (never the .kicad_sch itself):

    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export netlist --format kicadxml -o out.xml X.kicad_sch

What it checks, against the map read by check-esp32s3-pin-map.py:

1. every entry of `signals` is a net of that name, and the net reaches the module's pad for its
   GPIO (pin names IOn, TXD0 for GPIO43, RXD0 for GPIO44: ESP32-S3-WROOM-1 datasheet v1.8,
   table 3-1);
2. no module GPIO pad carries a net the map does not give it;
3. every entry of `expander` reaches the expander's pin for its port (P00 to P17);
4. no named net outside the map, `schematic_nets.power` and `schematic_nets.internal` (a warning:
   drift or a typo; KiCad's automatic names Net-(...) and unconnected-(...) are ignored).

The rule (pcb-freeze-gate step 2): the pin map is the one source, so the
schematic and the firmware cannot drift apart. Exit codes: 0 no errors, 1 errors, 2 unreadable
input. Standard library only.
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET

AUTO_NET = re.compile(r"^(Net-\(|unconnected-\()")


def pad_name(gpio):
    """Pin name of a GPIO on the WROOM-1 symbol and in its datasheet table."""
    return {43: "TXD0", 44: "RXD0"}.get(gpio, "IO%d" % gpio)


def short(net_name):
    """KiCad prefixes local and hierarchical nets with their sheet path; global nets have none.
    Automatic names carry no path but may hold a slash from a pin name (Net-(U30-EN/UVLO))."""
    return net_name.rsplit("/", 1)[-1] if net_name.startswith("/") else net_name


def norm(pin_name):
    return re.sub(r"[^A-Z0-9]", "", pin_name.upper())


def pin_function(node):
    """The pin's name. KiCad 10.0.5 writes it as name_number (IO0_27); older exports, the bare name."""
    func, pin = node.get("pinfunction") or "", node.get("pin") or ""
    suffix = "_" + pin
    return func[:-len(suffix)] if pin and func.endswith(suffix) else func


def load_netlist(xml_text):
    """Returns (parts, nets): parts[ref] = value; nets[full name] = [(ref, pin number, pin name)]."""
    root = ET.fromstring(xml_text)
    parts = {c.get("ref"): (c.findtext("value") or "") for c in root.iter("comp")}
    nets = {}
    for net in root.iter("net"):
        nets[net.get("name")] = [(n.get("ref"), n.get("pin"), pin_function(n)) for n in net.iter("node")]
    return parts, nets


def find_part(parts, needle):
    found = [ref for ref, value in parts.items() if needle.upper() in value.upper()]
    return found[0] if len(found) == 1 else None, found


def check(pin_map, xml_text):
    errors, warnings = [], []
    parts, nets = load_netlist(xml_text)
    by_short = {}
    for full, nodes in nets.items():
        by_short.setdefault(short(full), []).append((full, nodes))

    module, all_modules = find_part(parts, "ESP32-S3")
    if module is None:
        return ["expected one ESP32-S3 module in the netlist, found %s" % (all_modules or "none")], warnings

    def nodes_of(name):
        hits = by_short.get(name, [])
        return [n for _, nodes in hits for n in nodes], [full for full, _ in hits]

    # 1. each signal reaches its pad
    wanted = {}
    for sig in pin_map.get("signals", []):
        name, gpio = sig["name"], sig["gpio"]
        wanted[norm(pad_name(gpio))] = name
        nodes, fulls = nodes_of(name)
        if not fulls:
            errors.append("%s: no net of this name in the schematic (GPIO%d)" % (name, gpio))
        elif not any(ref == module and norm(func) == norm(pad_name(gpio)) for ref, _, func in nodes):
            errors.append("%s: the net exists but does not reach %s pin %s (GPIO%d)"
                          % (name, module, pad_name(gpio), gpio))

    # 2. no module pad carries a net the map does not give it
    for full, nodes in nets.items():
        for ref, pin, func in nodes:
            key = norm(func)
            if ref == module and key in wanted and short(full) != wanted[key]:
                errors.append("%s pin %s is on net %s; the map says %s" % (module, func, full, wanted[key]))

    # 3. expander ports
    entries = {k: v for k, v in pin_map.get("expander", {}).items() if not k.startswith("_")}
    expander_nets = [entry["net"] for entry in entries.values()]
    if entries:
        expander, all_exp = find_part(parts, "TCA9555")
        if expander is None:
            errors.append("expected one TCA9555 in the netlist, found %s" % (all_exp or "none"))
        else:
            for port, entry in entries.items():
                name = entry["net"]
                nodes, fulls = nodes_of(name)
                if not fulls:
                    errors.append("%s: no net of this name in the schematic (expander %s)" % (name, port))
                elif not any(ref == expander and norm(func) == norm(port) for ref, _, func in nodes):
                    errors.append("%s: the net exists but does not reach the expander %s at pin %s"
                                  % (name, expander, port))

    # 4. named nets nobody declared
    sch = pin_map.get("schematic_nets", {})
    known = ({s["name"] for s in pin_map.get("signals", [])} | set(expander_nets)
             | set(sch.get("power", [])) | set(sch.get("internal", [])))
    for full in sorted(nets):
        if not AUTO_NET.match(short(full)) and short(full) not in known:
            warnings.append("net %s is not in the map or its schematic_nets lists: drift, or a typo?" % full)
    return errors, warnings


# --- negative cases: each rule must be seen to fail ------------------------------------------
def netlist(nets):
    body = "".join('<net code="%d" name="%s">%s</net>' % (
        i, name, "".join('<node ref="%s" pin="%s" pinfunction="%s"/>' % n for n in nodes))
        for i, (name, nodes) in enumerate(nets.items(), 1))
    comps = ('<comp ref="U1"><value>ESP32-S3-WROOM-1</value></comp>'
             '<comp ref="U2"><value>TCA9555PWR</value></comp>')
    return "<export><components>%s</components><nets>%s</nets></export>" % (comps, body)


MAP = {"signals": [{"name": "motor-left-pwm", "gpio": 11}, {"name": "expansion-uart-tx", "gpio": 43}],
       "expander": {"P00": {"net": "lidar-power-enable"}},
       "schematic_nets": {"power": ["GND"], "internal": ["vsys-pre"]}}
GOOD = {"motor-left-pwm": [("U1", "19", "IO11")], "expansion-uart-tx": [("U1", "37", "TXD0")],
        "lidar-power-enable": [("U2", "4", "P00")], "GND": [("U1", "1", "GND")],
        "/power/vsys-pre": [("R1", "1", "")], "Net-(R1-Pad2)": [("R1", "2", "")]}
# The same schematic as KiCad 10.0.5 exports it: pin names carry their number (verified 2026-11-18).
GOOD_10 = {"motor-left-pwm": [("U1", "19", "IO11_19")], "expansion-uart-tx": [("U1", "37", "TXD0_37")],
           "lidar-power-enable": [("U2", "4", "P00_4")], "GND": [("U1", "1", "GND_1")],
           "/power/vsys-pre": [("R1", "1", "1_1")], "Net-(R1-Pad2)": [("R1", "2", "2_2")]}

CASES = [
    ("a matching schematic passes", GOOD, "ok", None),
    ("KiCad 10's name_number pin names pass", GOOD_10, "ok", None),
    ("a wrong pad with KiCad 10's pin names is an error",
     dict(GOOD_10, **{"motor-left-pwm": [("U1", "20", "IO12_20")]}), "error", "does not reach"),
    ("a missing signal net is an error", {k: v for k, v in GOOD.items() if k != "motor-left-pwm"},
     "error", "no net of this name"),
    ("a signal on the wrong pad is an error", dict(GOOD, **{"motor-left-pwm": [("U1", "20", "IO12")]}),
     "error", "does not reach"),
    ("a pad on another net is an error", dict(GOOD, **{"stray": [("U1", "19", "IO11")]}),
     "error", "the map says"),
    ("an expander port on the wrong pin is an error",
     dict(GOOD, **{"lidar-power-enable": [("U2", "5", "P01")]}), "error", "expander"),
    ("an undeclared named net warns", dict(GOOD, **{"motor-left-pmw": [("R9", "1", "")]}),
     "ok", "drift, or a typo"),
    ("an automatic name with a slash from a pin name passes",
     dict(GOOD, **{"Net-(U30-EN/UVLO)": [("U30", "6", "EN/UVLO_6"), ("R302", "2", "2_2")]}), "ok", None),
]


def self_test():
    failed = 0
    for label, nets, want, needle in CASES:
        errors, warnings = check(MAP, netlist(nets))
        got = "error" if errors else "ok"
        text = "\n".join(errors + warnings)
        ok = got == want and (needle is None or needle in text) and (needle is not None or not warnings)
        failed += not ok
        print("%-4s %s" % ("PASS" if ok else "FAIL", label))
    print("%d case(s), %d failed" % (len(CASES), failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("map", nargs="?")
    ap.add_argument("netlist", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        sys.exit(self_test())
    if not (args.map and args.netlist):
        ap.error("give PIN_MAP.json and NETLIST.xml (or --self-test)")
    try:
        with open(args.map, encoding="utf-8") as f:
            pin_map = json.load(f)
        with open(args.netlist, encoding="utf-8") as f:
            xml_text = f.read()
        errors, warnings = check(pin_map, xml_text)
    except (OSError, ValueError, ET.ParseError) as e:
        sys.exit("could not read the input: %s" % e)
    for line in errors:
        print("ERROR  " + line)
    for line in warnings:
        print("WARN   " + line)
    print("\n%d error(s), %d warning(s)" % (len(errors), len(warnings)))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
