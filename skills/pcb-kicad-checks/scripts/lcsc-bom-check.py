"""Check a KiCad BOM's LCSC numbers before an order: does each part exist, who makes it, in which
package, which JLCPCB class it is, and is there stock for the build.

    "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe" sch export bom --output bom.csv \
        --fields "Reference,Value,Footprint,LCSC,${QUANTITY}" --labels "Refs,Value,Footprint,LCSC,Qty" \
        --group-by "Value,Footprint,LCSC" --ref-range-delimiter "" ROOT.kicad_sch
    python lcsc-bom-check.py bom.csv [--boards 10]
    python lcsc-bom-check.py --self-test

Three public pages, read with curl (Python's urllib gets HTTP 403 from JLCSearch):
- LCSC's product page (https://www.lcsc.com/product-detail/C<n>.html): the maker, the maker's part
  number, the package and LCSC's own stock.
- JLCPCB's part page (https://jlcpcb.com/partdetail/C<n>): JLCPCB's own stock, which is what an
  assembly order draws from, and its library class (basic or extended). The two stocks differ: on
  2026-11-19 the TI buffer C7484 showed 0 at LCSC and 30,184 at JLCPCB.
- JLCSearch (tscircuit, unofficial): only the "preferred" flag, which
  JLCPCB's page leaves undefined. JLCPCB's FAQ says a preferred extended part carries no feeder
  loading fee in its Economic assembly; JLCSearch's copy can be stale, so the quote decides.
Every page also lists other parts, so each field is read from the part's own record.
These are unofficial readings of public pages and can change shape; JLCPCB's order page wins.
One part at a time, a second apart.

Prints a Markdown table, then the problems: a number LCSC or JLCPCB does not show, JLCPCB stock
under the build's need, a chip size that differs between the footprint and LCSC's package, and a
part with no JLCPCB class. Notes list LCSC stock under the need, which matters only for hand
assembly. Then the distinct parts in each class, and the lines still without a number.
Exit codes: 0 no problem, 1 problems, 2 unreadable input. Standard library only.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
import time

LCSC_PAGE = "https://www.lcsc.com/product-detail/%s.html"
JLC_PAGE = "https://jlcpcb.com/partdetail/%s"
JLCSEARCH = "https://jlcsearch.tscircuit.com/api/search?q=%s&limit=5"
CHIP_SIZES = ("0201", "0402", "0603", "0805", "1206", "1210", "1812", "2010", "2512")
LCSC_FIELDS = {"mpn": "productModel", "maker": "brandNameEn", "package": "encapStandard", "stock": "stockNumber"}
JLC_CLASSES = {"base": "basic", "expand": "extended"}
# JLCPCB's page streams its data in script chunks that can split a value in two
# (3,003,711 once read as 30, 2026-11-19); the chunks are joined before reading.
JLC_CHUNK_BREAK = re.compile(r'"\]\)</script><script>self\.__next_f\.push\(\[1,"')


def fetch(url):
    """The body of url as text, or '' when curl fails."""
    done = subprocess.run(["curl", "-s", "-L", "--max-time", "40", url], capture_output=True)
    return done.stdout.decode("utf-8", errors="replace") if done.returncode == 0 else ""


def number(text):
    return int(text) if (text or "").isdigit() else None


def parse_lcsc_page(html, code):
    """Fields of part `code` from an LCSC product page, or None when the page does not show it."""
    start = html.find('"productCode":"%s"' % code)
    if start < 0:
        return None
    end = html.find('"productCode":"', start + 20)
    segment = html[start:end if end > 0 else start + 4000]
    out = {}
    for name, key in LCSC_FIELDS.items():
        m = re.search(r'"%s":"?([^",}]*)' % key, segment)
        out[name] = m.group(1) if m else ""
    out["stock"] = number(out["stock"])
    return out


def own_field(text, code, key):
    """The first value of `key` whose nearest componentCode before it is the part's own."""
    own = '"componentCode":"%s"' % code
    for m in re.finditer(r'"%s":"?([^",}]*)' % key, text):
        owner = text.rfind('"componentCode":"', 0, m.start())
        if owner >= 0 and text.startswith(own, owner):
            return m.group(1)
    return None


def parse_jlc_page(html, code):
    """JLCPCB's stock and class for part `code`, or None when the page does not show it."""
    text = JLC_CHUNK_BREAK.sub("", html).replace('\\"', '"')  # one escaped-JSON stream
    stock, library = own_field(text, code, "overseasStockCount"), own_field(text, code, "componentLibraryType")
    if stock is None and library is None:
        return None
    return {"stock": number(stock), "class": JLC_CLASSES.get(library, "")}


def parse_jlcsearch(text, code):
    """True when JLCSearch lists the part as preferred, False when it lists it otherwise, None when not at all."""
    try:
        rows = json.loads(text).get("components", [])
    except (ValueError, AttributeError):
        return None
    for row in rows:
        if "C%s" % row.get("lcsc") == code:
            return bool(row.get("is_preferred"))
    return None


def jlc_class(jlc, preferred):
    """basic, preferred or extended; '' when JLCPCB's page gave no class."""
    if not jlc or not jlc["class"]:
        return ""
    return "preferred" if jlc["class"] == "extended" and preferred else jlc["class"]


def chip_size(text):
    for size in CHIP_SIZES:
        if size in text:
            return size
    return ""


def check_line(row, lcsc, jlc, cls, boards):
    """(problems, notes) for one BOM line, given what the pages said."""
    code, need = row["LCSC"].strip(), int(row["Qty"]) * boards
    who = "%s %s" % (row["Refs"], code)
    problems, notes = [], []
    if lcsc is None:
        problems.append("%s (%s): not found on LCSC" % (who, row["Value"]))
    if jlc is None:
        problems.append("%s (%s): not found on JLCPCB" % (who, row["Value"]))
    elif jlc["stock"] is None:
        problems.append("%s: JLCPCB's page shows no stock figure" % who)
    elif jlc["stock"] < need:
        problems.append("%s: JLCPCB stock %d, under the %d this build needs" % (who, jlc["stock"], need))
    if jlc is not None and not cls:
        problems.append("%s: JLCPCB's page gives no class" % who)
    if lcsc is not None:
        fp, pkg = chip_size(row["Footprint"]), chip_size(lcsc["package"])
        if fp and pkg and fp != pkg:
            problems.append("%s: footprint is %s but the part is %s" % (who, fp, pkg))
        if lcsc["stock"] is not None and lcsc["stock"] < need:
            notes.append("%s: LCSC stock %d, under %d (matters only for hand assembly)" % (who, lcsc["stock"], need))
    return problems, notes


def run(rows, boards, get=fetch, pause=1.0):
    """Check every numbered line. Returns the table rows, problems, notes, lines still without a
    number, and the distinct LCSC numbers in each JLCPCB class."""
    table, problems, notes, todo = [], [], [], []
    classes = {"basic": set(), "preferred": set(), "extended": set(), "": set()}
    for row in rows:
        code = row["LCSC"].strip()
        if not re.fullmatch(r"C\d+", code):
            todo.append("%s (%s, %s)" % (row["Refs"], row["Value"], row["Footprint"].split(":")[-1]))
            continue
        lcsc = parse_lcsc_page(get(LCSC_PAGE % code), code)
        jlc = parse_jlc_page(get(JLC_PAGE % code), code)
        cls = jlc_class(jlc, parse_jlcsearch(get(JLCSEARCH % code), code))
        line_problems, line_notes = check_line(row, lcsc, jlc, cls, boards)
        problems += line_problems
        notes += line_notes
        classes[cls].add(code)
        p = lcsc or {"maker": "?", "mpn": "?", "package": "?", "stock": None}
        stock = lambda n: "?" if n is None else "{:,}".format(n)
        table.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            row["Refs"], row["Qty"], row["Value"], code, p["maker"], p["mpn"], p["package"],
            stock(jlc["stock"] if jlc else None), stock(p["stock"]), cls or "?"))
        time.sleep(pause)
    return table, problems, notes, todo, classes


# --- negative cases: each rule must be seen to fail ------------------------------------------
LCSC_HTML = ('<script>{"productCode":"C14663","productModel":"CC0603KRX7R9BB104","x":1,'
             '"brandNameEn":"YAGEO","encapStandard":"0603","stockNumber":948300},'
             '{"productCode":"C99","productModel":"OTHER","brandNameEn":"CLONE","encapStandard":"0805",'
             '"stockNumber":5}</script>')


def jlc_html(code="C14663", stock=500000, library="base", split=False):
    """A JLCPCB page as it comes: escaped JSON in script chunks, a neighbour's record before the
    part's own; `split` breaks the chunk inside the stock figure, as the real pages do."""
    data = ('{"componentCode":"C99","overseasStockCount":3,"componentLibraryType":"expand"},'
            '{"componentCode":"%s","componentName":"x","overseasStockCount":%d,"componentLibraryType":"%s"}'
            % (code, stock, library)).replace('"', '\\"')
    if split:
        cut = data.find("overseasStockCount", data.find(code)) + len('overseasStockCount\\":') + 2
        data = data[:cut] + '"])</script><script>self.__next_f.push([1,"' + data[cut:]
    return '<script>self.__next_f.push([1,"%s"])</script>' % data


def search_json(preferred=False):
    return json.dumps({"components": [{"lcsc": 14663, "is_basic": False, "is_preferred": preferred}]})


def fake_get(lcsc=LCSC_HTML, jlc=None, search=None):
    jlc = jlc_html() if jlc is None else jlc
    search = search_json() if search is None else search
    return lambda url: lcsc if "lcsc.com" in url else jlc if "jlcpcb.com" in url else search


def line(**kw):
    row = {"Refs": "C1", "Value": "100nF", "Footprint": "Capacitor_SMD:C_0603_1608Metric", "LCSC": "C14663", "Qty": "3"}
    row.update(kw)
    return row


# (label, rows, pages, expected "ok" or "error", text that must appear in the output)
CASES = [
    ("a good line passes", [line()], fake_get(), "ok", "| basic |"),
    ("LCSC fields come from the part's own entry, not a neighbour's", [line()], fake_get(), "ok", "YAGEO"),
    ("JLCPCB stock comes from the part's own record, not a neighbour's", [line()], fake_get(), "ok", "| 500,000 |"),
    ("a stock figure split across the page's chunks reads whole", [line()],
     fake_get(jlc=jlc_html(split=True)), "ok", "| 500,000 |"),
    ("a number missing from LCSC's page is an error", [line(LCSC="C12345")],
     fake_get(jlc=jlc_html("C12345")), "error", "not found on LCSC"),
    ("a number missing from JLCPCB's page is an error", [line()], fake_get(jlc="<html></html>"),
     "error", "not found on JLCPCB"),
    ("JLCPCB stock under the need is an error, whatever LCSC holds", [line()],
     fake_get(jlc=jlc_html(stock=20)), "error", "JLCPCB stock 20"),
    ("LCSC stock under the need with JLCPCB stock enough is only a note", [line(Qty="100000")],
     fake_get(jlc=jlc_html(stock=2000000)), "ok", "LCSC stock 948300"),
    ("a chip size that differs is an error", [line(Footprint="Capacitor_SMD:C_0805_2012Metric")], fake_get(),
     "error", "footprint is 0805"),
    ("an unknown JLCPCB class is an error", [line()], fake_get(jlc=jlc_html(library="other")),
     "error", "gives no class"),
    ("an extended part JLCSearch prefers reads as preferred", [line()],
     fake_get(jlc=jlc_html(library="expand"), search=search_json(True)), "ok", "| preferred |"),
    ("an extended part reads as extended", [line()], fake_get(jlc=jlc_html(library="expand")), "ok", "| extended |"),
    ("a line without a number is listed to choose", [line(LCSC="TBD")], fake_get(), "ok", "TBD-check"),
]


def self_test():
    failed = 0
    for label, rows, get, want, needle in CASES:
        table, problems, notes, todo, _ = run(rows, boards=10, get=get, pause=0)
        got = "error" if problems else "ok"
        if needle == "TBD-check":
            ok = got == want and todo and not table
        else:
            ok = got == want and needle in "\n".join(table + problems + notes)
        failed += not ok
        print("%-4s %s" % ("PASS" if ok else "FAIL", label))
    print("%d case(s), %d failed" % (len(CASES), failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bom", nargs="?")
    ap.add_argument("--boards", type=int, default=10, help="boards in the build (default 10)")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        sys.exit(self_test())
    if not args.bom:
        ap.error("give BOM.csv (or --self-test)")
    try:
        with open(args.bom, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if rows and not {"Refs", "Value", "Footprint", "LCSC", "Qty"} <= set(rows[0]):
            raise ValueError("the BOM needs the columns Refs, Value, Footprint, LCSC and Qty")
    except (OSError, ValueError) as e:
        sys.exit("could not read the input: %s" % e)
    table, problems, notes, todo, classes = run(rows, args.boards)
    print("| Refs | Qty | Value | LCSC | Maker | Maker part | Package | JLCPCB stock | LCSC stock | JLCPCB class |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(table))
    print("\nProblems (%d boards):" % args.boards)
    print("\n".join("- " + p for p in problems) or "- none")
    print("\nNotes:")
    print("\n".join("- " + n for n in notes) or "- none")
    print("\nDistinct parts by JLCPCB class:")
    for cls in ("basic", "preferred", "extended", ""):
        if classes[cls]:
            print("- %s: %d (%s)" % (cls or "unknown", len(classes[cls]), ", ".join(sorted(classes[cls]))))
    print("\nStill without an LCSC number (%d lines):" % len(todo))
    print("\n".join("- " + t for t in todo) or "- none")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
