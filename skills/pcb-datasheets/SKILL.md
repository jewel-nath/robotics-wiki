---
name: pcb-datasheets
description: >-
  Fetch and read makers' datasheets as data: find the PDF behind an LCSC part page, scan it, take its text and tables with
  PyMuPDF, read a curve or a safe-operating-area chart from the PDF's own lines instead of by eye, and record the
  revision. Use when a check needs a maker's limit, tolerance, curve or rating, when a maker's site refuses a download, or
  when noting which revision was read.
license: Apache-2.0
metadata:
  sources: []
  evidence: built
  last_verified: 2026-12-23
---

# Makers' datasheets as data

Every limit in a check comes from the maker's own document. Say how each number was read: **documented** (a table or text),
**graph reading** (from a curve), or **assumed**. The recipes were run on Windows in 2026-12 with curl and PyMuPDF 1.28.

## When to use

- A capacitor's value under voltage, a clamp's pulse curve, a transistor's safe area, a resistor's drift with heat.
- Two copies of a datasheet disagree.

## Quick start

LCSC's `/datasheet/<C number>.pdf` answers with a web page, not the PDF. The PDF's address is in the page's `previewPdfUrl`, and its
title names the maker and part:

```python
import os, re, subprocess

def fetch_lcsc(code, folder):
    os.makedirs(folder, exist_ok=True)
    page, pdf = os.path.join(folder, "page.html"), os.path.join(folder, code + ".pdf")
    subprocess.run(["curl", "-sS", "-L", "-o", page, "https://www.lcsc.com/datasheet/%s.pdf" % code], check=True)
    text = open(page, encoding="utf-8", errors="replace").read()
    subprocess.run(["curl", "-sS", "-L", "-o", pdf, re.search(r'"previewPdfUrl":"([^"]+)"', text).group(1)], check=True)
    return re.search(r"<title>([^<]+)</title>", text).group(1)
```

```python
import pymupdf, sys
for i, page in enumerate(pymupdf.open(sys.argv[1])):
    print("===== page %d =====" % (i + 1))
    print(page.get_text())
```

## Workflow

1. **One new folder a part,** outside your project. Scan the file with your virus scanner before opening it.
2. **Check the revision.** A shop's copy can be older than the maker's. Texas Instruments serves its own at
   `https://www.ti.com/lit/ds/symlink/<part>.pdf`.
3. **Read tables as text:** each cell comes on a line of its own, so join the lines of a row first.
4. **Read curves from the PDF's lines** (below).
5. **Record** the document, revision, page, table or figure, and what was read.

### A curve from the PDF's own lines

Most charts are drawn as lines, not pictures. Take the axes from the tick labels' positions, and the curve from the path that is
neither horizontal nor vertical:

```python
pg = pymupdf.open(pdf)[page_index]
for b in pg.get_text("dict")["blocks"]:
    for l in b.get("lines", []):
        for s in l["spans"]:
            print([round(v, 1) for v in s["bbox"]], ascii(s["text"]))
for d in pg.get_drawings():
    segs = [(it[1].x, it[1].y, it[-1].x, it[-1].y) for it in d["items"] if it[0] in ("l", "c")]
    if segs and not all(abs(a[1] - a[3]) < 0.2 or abs(a[0] - a[2]) < 0.2 for a in segs):
        print(d.get("width"), segs)
```

- On logarithmic axes, work from the distance between decades.
- **Check the reading against a number in the table.** Calibrate on the grid and on the labels: on one chart the two differed by
  10 %. Report both and use the safer one.
- **Look before calling a chart a picture:** count `pg.get_images()` and `pg.get_drawings()`, and render the page.
- A true picture has no lines: render it large, read it against two ticks an axis, and call it a graph reading.

## Traps

- **When a site refuses a script, stop.** Do not pretend to be a browser. Take the shop's copy, or ask a person to save the file.
- **The micro sign can turn into an "m".** `pdftotext` made -250 µA into -250 mA in two makers' sheets. Check units against the test
  conditions.
- **Some makers keep curves in the page's data.** Samsung's capacitor pages hold each curve as JSON (`"graphType"`).
- **A maker's encrypted simulation model** is not to be opened. Its plain header says what it does and does not model.
- **`python -I` hides packages installed for your user,** PyMuPDF among them.
- **The Windows console cannot print every sign:** print `ascii()` of the text.

## Checks

- Read one number twice, by two ways, before a design rests on it.
- An old note marked "documented" can still be wrong: one resistance had no such figure in the sheet at all.

## Related

- [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md): where the limits are used
