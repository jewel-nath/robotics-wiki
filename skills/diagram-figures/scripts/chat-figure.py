"""Turn a diagram drawn in chat into a file that stands on its own.

Diagrams drawn in chat lean on the chat's stylesheet: text classes (t, ts, th), boxes and
arrows (box, arr, leader), colour ramps (c-gray, c-teal, ...) and CSS variables. This embeds
those styles, in light mode, so the figure shows the same in a browser, the paper or the
website. An SVG becomes an .svg; an interactive widget (HTML) becomes a small .html page.
Chat-only click handlers are dropped.

    python chat-figure.py <widget.svg|widget.html> <figure.svg|figure.html>
"""

import re
import sys

# The chat's colour ramps: (fill, stroke, title text, subtitle text) in light mode
RAMPS = {
    "purple": ("#EEEDFE", "#534AB7", "#3C3489", "#534AB7"),
    "teal": ("#E1F5EE", "#0F6E56", "#085041", "#0F6E56"),
    "coral": ("#FAECE7", "#993C1D", "#712B13", "#993C1D"),
    "pink": ("#FBEAF0", "#993556", "#72243E", "#993556"),
    "gray": ("#F1EFE8", "#5F5E5A", "#444441", "#5F5E5A"),
    "blue": ("#E6F1FB", "#185FA5", "#0C447C", "#185FA5"),
    "green": ("#EAF3DE", "#3B6D11", "#27500A", "#3B6D11"),
    "amber": ("#FAEEDA", "#854F0B", "#633806", "#854F0B"),
    "red": ("#FCEBEB", "#A32D2D", "#791F1F", "#A32D2D"),
}

VARIABLES = """--p:#1f1e1d;--s:#5f5e5a;--t:#888780;--b:#d3d1c7;--bg2:#f7f6f2;
--text-primary:#1f1e1d;--text-secondary:#5f5e5a;--text-muted:#888780;
--text-accent:#185FA5;--bg-accent:#E6F1FB;--border-accent:#185FA5;
--border:#d3d1c7;--border-strong:#b4b2a9;--surface-1:#f7f6f2;--surface-2:#fff;--radius:8px;"""

BASE = """text{font-family:Helvetica,Arial,sans-serif}
.t{font-size:14px;fill:#1f1e1d}.ts{font-size:12px;fill:#5f5e5a}
.th{font-size:14px;font-weight:500;fill:#1f1e1d}
.box{fill:#f7f6f2;stroke:#b4b2a9}
.arr{stroke:#73726c;stroke-width:1.5;fill:none}
.leader{stroke:#888780;stroke-width:0.5;stroke-dasharray:3 3;fill:none}"""


def styles():
    out = [BASE]
    for name, (fill, stroke, title, sub) in RAMPS.items():
        shapes = ", ".join(s % name for s in (".c-%s > rect", ".c-%s > circle", ".c-%s > ellipse",
                                              "rect.c-%s", "circle.c-%s", "ellipse.c-%s"))
        out.append("%s{fill:%s;stroke:%s}" % (shapes, fill, stroke))
        out.append(".c-%s > .th, .c-%s > .t{fill:%s}.c-%s > .ts{fill:%s}" % (name, name, title, name, sub))
    return "\n".join(out)


def clean(code):
    """Drop the chat's click handlers and hover class."""
    code = re.sub(r'\s+onclick="[^"]*"', "", code)
    return re.sub(r'class="node( |")', lambda m: 'class="' if m.group(1) == " " else "", code)


def standalone_svg(code):
    code = clean(code).strip()
    if 'xmlns="http://www.w3.org/2000/svg"' not in code:
        code = code.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    head_end = code.index(">") + 1
    style = "<style>svg{%s background:#fff}\n%s</style>" % (VARIABLES, styles())
    return code[:head_end] + style + code[head_end:] + "\n"


def standalone_html(code, title):
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            "<title>%s</title>\n<style>:root{%s}\nbody{font-family:Helvetica,Arial,sans-serif;"
            "max-width:720px;margin:24px auto;padding:0 16px;background:#fff;color:#1f1e1d}\n"
            ".sr-only{position:absolute;left:-9999px}\n%s</style></head><body>\n%s\n</body></html>\n"
            % (title, VARIABLES, styles(), clean(code).strip()))


def main(src, dst):
    code = open(src, encoding="utf-8").read()
    if dst.endswith(".svg"):
        out = standalone_svg(code)
    else:
        m = re.search(r"<title>(.*?)</title>", code)
        out = standalone_html(code, m.group(1) if m else "Figure")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
