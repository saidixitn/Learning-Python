"""Draw the lesson diagrams as SVG files in a hand-drawn ink style.

Run:  python -m site_builder.diagrams
Each diagram is saved to <day folder>/images/<name>.svg and linked from the lesson
right after the section it explains. Colours come from CSS variables with fallbacks,
so the files look right on GitHub and follow the site's light and dark themes.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HAND = '"Architects Daughter","Segoe Print","Comic Sans MS",cursive'
MONO = '"JetBrains Mono",ui-monospace,Consolas,monospace'


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class D:
    """A tiny drawing surface. Shapes go into a wobbled group, text stays crisp."""

    def __init__(self, name: str, w: int, h: int, alt: str):
        self.name, self.w, self.h, self.alt = name, w, h, alt
        self.shapes: list[str] = []
        self.texts: list[str] = []
        self.dots = f"url(#dt-{name})"

    # ---- text ----
    def text(self, x, y, s, size=15, anchor="middle", lh=19):
        lines = s.split("\n")
        y0 = y - (len(lines) - 1) * lh / 2
        for i, line in enumerate(lines):
            # Words in backticks are code (mono, case kept); the rest is hand lettering in capitals.
            spans = []
            for j, seg in enumerate(line.split("`")):
                if not seg:
                    continue
                if j % 2:
                    spans.append(f'<tspan class="dg-m" font-size="{size - 1.5}">{esc(seg)}</tspan>')
                else:
                    spans.append(f'<tspan class="dg-t" font-size="{size}">{esc(seg.upper())}</tspan>')
            self.texts.append(f'<text x="{x}" y="{y0 + i * lh:.1f}" dy=".35em" text-anchor="{anchor}" xml:space="preserve">{"".join(spans)}</text>')

    def title(self, s, y=34):
        self.text(self.w / 2, y, s, size=21)

    # ---- shapes ----
    def _shape(self, tag, attrs, fill=False, paper=True):
        out = []
        if paper:
            out.append(f'<{tag} {attrs} class="dg-p"/>')
        if fill:
            out.append(f'<{tag} {attrs} fill="{self.dots}"/>')
        out.append(f'<{tag} {attrs} class="dg-s"/>')
        self.shapes.extend(out)

    def box(self, x, y, w, h, label=None, fill=False, r=3, size=15, dashed=False):
        attrs = f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
        if dashed:
            self.shapes.append(f'<rect {attrs} class="dg-s" stroke-dasharray="6 6"/>')
        else:
            self._shape("rect", attrs, fill)
        if label:
            self.text(x + w / 2, y + h / 2, label, size)

    def circle(self, cx, cy, r, label=None, fill=False, size=15):
        self._shape("circle", f'cx="{cx}" cy="{cy}" r="{r}"', fill)
        if label:
            self.text(cx, cy, label, size)

    def diamond(self, cx, cy, w, h, label=None, fill=False, size=14):
        pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
        self._shape("polygon", f'points="{pts}" stroke-linejoin="round"', fill)
        if label:
            self.text(cx, cy, label, size)

    def hexagon(self, cx, cy, r, label=None, fill=False, size=15):
        pts = " ".join(f"{cx + dx * r:.1f},{cy + dy * r:.1f}" for dx, dy in ((0, -1), (.866, -.5), (.866, .5), (0, 1), (-.866, .5), (-.866, -.5)))
        self._shape("polygon", f'points="{pts}"', fill)
        if label:
            self.text(cx, cy, label, size)

    def triangle(self, cx, cy, s, label=None, fill=False, size=15):
        pts = f"{cx},{cy - s * .6} {cx + s * .58},{cy + s * .4} {cx - s * .58},{cy + s * .4}"
        self._shape("polygon", f'points="{pts}"', fill)
        if label:
            self.text(cx, cy + s * .12, label, size)

    def disc(self, cx, cy, r, colour):
        """A solid colour circle, like the accent dots in the illustrations."""
        self.shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}"/><circle cx="{cx}" cy="{cy}" r="{r}" class="dg-s"/>')

    def line(self, *pts, dashed=False):
        d = " ".join(f"{x},{y}" for x, y in pts)
        extra = ' stroke-dasharray="5 6"' if dashed else ""
        self.shapes.append(f'<polyline points="{d}" class="dg-s"{extra}/>')

    def arrow(self, *pts, both=False, dashed=False):
        d = " ".join(f"{x},{y}" for x, y in pts)
        extra = ' stroke-dasharray="5 6"' if dashed else ""
        start = f' marker-start="url(#ah-{self.name})"' if both else ""
        self.shapes.append(f'<polyline points="{d}" class="dg-s" marker-end="url(#ah-{self.name})"{start}{extra}/>')

    def path(self, d, fill=False, paper=False):
        self._shape("path", f'd="{d}"', fill, paper)

    def bracket(self, x, y1, y2, side="right", label=None, size=14):
        k = 12 if side == "right" else -12
        self.line((x, y1), (x + k, y1), (x + k, y2), (x, y2))
        if label:
            self.text(x + k + (14 if k > 0 else -14), (y1 + y2) / 2, label, size, anchor="start" if k > 0 else "end")

    def hbracket(self, x1, x2, y, label=None, down=True, size=14):
        k = 10 if down else -10
        self.line((x1, y), (x1, y + k), (x2, y + k), (x2, y))
        if label:
            self.text((x1 + x2) / 2, y + k + (16 if down else -16), label, size)

    def grid(self, x, y, rows, cell_w, cell_h, fill_cells=(), size=14):
        """rows: list of lists of labels. fill_cells: set of (r, c) to stipple."""
        for r, row in enumerate(rows):
            for c, val in enumerate(row):
                self.box(x + c * cell_w, y + r * cell_h, cell_w, cell_h, str(val) if val != "" else None, fill=(r, c) in fill_cells, r=0, size=size)

    def svg(self) -> str:
        n = self.name
        defs = (
            f'<defs><pattern id="dt-{n}" width="5" height="5" patternUnits="userSpaceOnUse">'
            f'<circle class="dg-d" cx="1.3" cy="1.3" r=".8"/><circle class="dg-d" cx="3.8" cy="3.8" r=".8"/></pattern>'
            f'<filter id="wb-{n}" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="2.4"/></filter>'
            f'<marker id="ah-{n}" viewBox="0 0 12 12" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
            f'<path d="M2,1.5 L10,6 L2,10.5" class="dg-s"/></marker></defs>'
        )
        style = (
            "<style>"
            ".dg-s{fill:none;stroke:var(--dg-ink,#1b1b1a);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}"
            ".dg-p{fill:var(--dg-paper,#fff)}.dg-d{fill:var(--dg-ink,#1b1b1a);opacity:.62}"
            f".dg-t{{fill:var(--dg-ink,#1b1b1a);font-family:{HAND};letter-spacing:.05em}}"
            f".dg-m{{fill:var(--dg-ink,#1b1b1a);font-family:{MONO};font-variant-ligatures:none}}"
            "</style>"
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{esc(self.alt)}">'
            f"<title>{esc(self.alt)}</title>{style}{defs}"
            f'<g filter="url(#wb-{n})">{"".join(self.shapes)}</g>{"".join(self.texts)}</svg>\n'
        )


# ------------------------------------------------------------------ diagrams
# Each entry: (day folder glob, heading prefix to place it under, builder function)
REGISTRY: list[tuple[str, str, object]] = []


def diagram(day: str, heading: str):
    def wrap(fn):
        REGISTRY.append((day, heading, fn))
        return fn
    return wrap


@diagram("day-01-*", "## 1. What a Program Is")
def program_flow():
    d = D("program-flow", 720, 250, "A program runs in three steps: your code file, the Python interpreter reading it line by line, and the output it prints.")
    d.title("How a program runs")
    d.box(30, 80, 190, 100, "Source code\n`hello.py`")
    d.box(265, 80, 190, 100, "Python\ninterpreter", fill=True)
    d.box(500, 80, 190, 100, "Output\n`Namaste, Asha`")
    d.arrow((222, 130), (262, 130))
    d.arrow((457, 130), (497, 130))
    d.hbracket(265, 455, 196, "Reads top to bottom, one line at a time")
    return d


@diagram("day-01-*", "## 4. Variables and Assignment")
def variables():
    d = D("variables", 720, 300, "Three variables. The names city, price and in_stock each point to a value: the text Pune, the whole number 250 and the boolean True.")
    d.title("A variable is a name for a value")
    rows = [("`city`", '`"Pune"`', "str"), ("`price`", "`250`", "int"), ("`in_stock`", "`True`", "bool")]
    for i, (name, val, kind) in enumerate(rows):
        y = 80 + i * 70
        d.box(110, y, 150, 46, name, r=23)
        d.arrow((262, y + 23), (352, y + 23))
        d.box(356, y, 170, 46, val, fill=True)
        d.text(560, y + 23, kind, anchor="start")
    d.text(185, 278, "Name", size=13)
    d.text(441, 278, "Value", size=13)
    d.text(560, 278, "Type", size=13, anchor="start")
    return d


@diagram("day-02-*", "## 1. Data Types")
def data_types():
    d = D("data-types", 720, 280, "The four basic data types: int for whole numbers like 42, float for decimals like 3.14, str for text like chai, and bool for True or False.")
    d.title("Four basic data types")
    d.box(55, 85, 100, 100, "`42`")
    d.circle(275, 135, 52, "`3.14`", fill=True)
    d.box(395, 100, 150, 70, '`"chai"`')
    d.diamond(625, 135, 120, 100, "`True`", fill=True)
    for x, s in ((105, "int\nwhole number"), (275, "float\ndecimal"), (470, "str\ntext"), (625, "bool\ntrue or false")):
        d.text(x, 236, s, size=14)
    return d


@diagram("day-02-*", "## 6. Type Conversion")
def type_conversion():
    d = D("type-conversion", 720, 250, "input() always returns text. The text 42 must be converted with int() before you can do maths with it, giving the number 42 and then 84.")
    d.title("input() always gives you text")
    d.box(20, 90, 120, 60, "`input()`")
    d.box(180, 90, 110, 60, '`"42"`')
    d.box(330, 90, 110, 60, "`int()`", fill=True)
    d.box(480, 90, 90, 60, "`42`")
    d.box(610, 90, 90, 60, "`84`")
    for a, b in ((142, 177), (292, 327), (442, 477), (572, 607)):
        d.arrow((a, 120), (b, 120))
    d.text(235, 172, "str", size=14)
    d.text(525, 172, "int", size=14)
    d.text(589, 100, "`* 2`", size=13)
    d.hbracket(180, 290, 196, "Text, not a number", size=13)
    return d


@diagram("day-03-*", "## 5. `elif`: More Than Two Branches")
def elif_flow():
    d = D("elif-flow", 720, 600, "An if, elif, else chain checked from top to bottom with score equal to 72. 72 is not 90 or more, not 75 or more, but is 60 or more, so grade C runs and the rest are skipped.")
    d.title("Python checks each condition in order")
    d.box(150, 62, 160, 42, "`score = 72`", r=21)
    conds = [("`score >= 90`", "Grade A"), ("`score >= 75`", "Grade B"), ("`score >= 60`", "Grade C")]
    y = 165
    d.arrow((230, 106), (230, y - 38))
    for i, (cond, grade) in enumerate(conds):
        d.diamond(230, y, 210, 74, cond)
        taken = grade == "Grade C"
        d.arrow((336, y), (436, y))
        d.text(386, y - 14, "yes", size=13)
        d.box(440, y - 22, 150, 44, grade, fill=taken)
        d.line((590, y), (650, y))
        d.arrow((230, y + 38), (230, y + 72))
        d.text(250, y + 55, "no", size=13, anchor="start")
        y += 110
    d.box(150, y - 36, 160, 44, "else: Grade D")
    d.line((650, 165), (650, 568))
    d.arrow((650, 568), (312, 568))
    d.arrow((230, y + 9), (230, 546))
    d.box(150, 548, 160, 40, "Continue", r=20)
    d.text(515, 424, "72 takes this branch", size=13)
    return d


@diagram("day-04-*", "## 1. What a Loop Is")
def loop_flow():
    d = D("loop-flow", 720, 400, "A loop flowchart. Python checks whether there are items left. If yes it runs the loop body and comes back to check again. If no, it leaves the loop and continues.")
    d.title("A loop repeats until there is nothing left")
    d.box(250, 62, 200, 42, "`for item in items:`", r=21)
    d.arrow((350, 106), (350, 134))
    d.diamond(350, 175, 210, 76, "Items left?")
    d.arrow((350, 214), (350, 256))
    d.text(366, 236, "yes", size=13, anchor="start")
    d.box(250, 258, 200, 64, "Run the\nloop body", fill=True)
    d.line((250, 290), (150, 290), (150, 175))
    d.arrow((150, 175), (243, 175))
    d.text(120, 232, "next item", size=13, anchor="end")
    d.arrow((456, 175), (536, 175))
    d.text(496, 160, "no", size=13)
    d.box(540, 150, 150, 50, "After the loop")
    d.hbracket(250, 450, 340, "Each pass is one iteration", size=13)
    return d


@diagram("day-05-*", "## 2. Indexing")
def list_index():
    d = D("list-index", 720, 300, "The list scores holds 87, 45, 92, 60 and 71. Positive indexes count from 0 on the left. Negative indexes count from -1 on the right. The slice scores[1:4] takes positions 1, 2 and 3.")
    d.title("Indexing a list")
    vals = [87, 45, 92, 60, 71]
    x0, cw = 135, 90
    d.text(x0 - 18, 140, "`scores`", anchor="end")
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, 110, cw, 60, f"`{v}`", fill=1 <= i <= 3, r=0)
        d.text(x0 + i * cw + cw / 2, 90, f"`{i}`", size=14)
        d.text(x0 + i * cw + cw / 2, 190, f"`{i - 5}`", size=14)
    d.text(x0 + 5 * cw + 18, 90, "From the left", size=13, anchor="start")
    d.text(x0 + 5 * cw + 18, 190, "From the right", size=13, anchor="start")
    d.hbracket(x0 + cw, x0 + 4 * cw, 212, "`scores[1:4]` stops before index 4", size=14)
    return d


@diagram("day-05-*", "## 9. Aliasing and Copying")
def aliasing():
    d = D("aliasing", 720, 300, "Left: after b = a, both names point to the same list, so a change through b shows in a. Right: after b = a.copy(), b points to a separate list.")
    d.text(180, 34, "`b = a`", size=18)
    d.text(540, 34, "`b = a.copy()`", size=18)
    d.box(40, 80, 70, 40, "`a`", r=20)
    d.box(40, 170, 70, 40, "`b`", r=20)
    d.box(190, 120, 140, 50, "`[1, 2, 3]`", fill=True)
    d.arrow((112, 100), (188, 135))
    d.arrow((112, 190), (188, 155))
    d.text(180, 245, "One list, two names", size=14)
    d.line((360, 60), (360, 270), dashed=True)
    d.box(400, 80, 70, 40, "`a`", r=20)
    d.box(400, 170, 70, 40, "`b`", r=20)
    d.box(540, 75, 140, 50, "`[1, 2, 3]`")
    d.box(540, 165, 140, 50, "`[1, 2, 3]`", fill=True)
    d.arrow((472, 100), (537, 100))
    d.arrow((472, 190), (537, 190))
    d.text(540, 245, "Two separate lists", size=14)
    return d


@diagram("day-06-*", "## 1. What a Dictionary Is")
def dict_diagram():
    d = D("dict", 720, 320, "A dictionary named student. Each key points to its value: name to Asha, age to 21 and city to Pune. You look values up by key, not by position.")
    d.title("A dictionary maps keys to values")
    d.box(140, 62, 440, 226, None, dashed=True)
    d.text(160, 80, "`student`", anchor="start", size=15)
    rows = [('`"name"`', '`"Asha"`'), ('`"age"`', "`21`"), ('`"city"`', '`"Pune"`')]
    for i, (k, v) in enumerate(rows):
        y = 105 + i * 60
        d.box(175, y, 140, 42, k, fill=True)
        d.arrow((317, y + 21), (397, y + 21))
        d.box(400, y, 145, 42, v)
    d.text(245, 300, "Keys: unique", size=13)
    d.text(472, 300, "Values: anything", size=13)
    d.bracket(592, 105, 267, label="Lookup by\nkey, not\nposition", size=13)
    return d


@diagram("day-06-*", "## 7. Sets")
def sets_venn():
    d = D("sets-venn", 720, 320, "Two overlapping sets. a holds python, sql and excel. b holds sql, excel and tableau. The shaded overlap, sql and excel, is the intersection a & b. Both circles together are the union a | b.")
    d.title("Set operations")
    n = d.name
    d.shapes.append(f'<clipPath id="cp-{n}"><circle cx="290" cy="175" r="110"/></clipPath>')
    d.circle(290, 175, 110)
    d.circle(430, 175, 110)
    d.shapes.append(f'<circle cx="430" cy="175" r="110" fill="{d.dots}" clip-path="url(#cp-{n})"/>')
    d.shapes.append('<circle cx="290" cy="175" r="110" class="dg-s"/><circle cx="430" cy="175" r="110" class="dg-s"/>')
    d.text(235, 175, '`"python"`')
    d.text(360, 160, '`"sql"`')
    d.text(360, 190, '`"excel"`')
    d.text(488, 175, '`"tableau"`')
    d.text(195, 70, "`a`", size=18)
    d.text(525, 70, "`b`", size=18)
    d.text(360, 306, "`a & b`  overlap      `a | b`  everything      `a - b`  only in a", size=14)
    return d


@diagram("day-07-*", "## 6. A Five-Step Debugging Method")
def debugging():
    d = D("debugging", 720, 260, "Five debugging steps in a loop: read the error, find the line, check the values, fix one thing, run again. If it is still broken, go back to step one.")
    d.title("Debugging is a loop")
    steps = ["Read the\nerror", "Find the\nline", "Check the\nvalues", "Fix one\nthing", "Run it\nagain"]
    for i, s in enumerate(steps):
        x = 20 + i * 140
        d.box(x, 85, 115, 80, s, fill=i == 2, size=14)
        d.text(x + 57, 70, f"`{i + 1}`", size=14)
        if i < 4:
            d.arrow((x + 117, 125), (x + 137, 125))
    d.line((637, 167), (637, 215), (77, 215))
    d.arrow((77, 215), (77, 170))
    d.text(357, 232, "Still broken? Start again", size=13)
    return d


@diagram("day-08-*", "## 2. Defining and Calling a Function")
def function_box():
    d = D("function", 720, 250, "A function takes input, does work and gives output. Calling area(3, 4) sends 3 and 4 into the function, which returns 3 times 4, which is 12.")
    d.title("A function: input, work, output")
    d.box(30, 90, 150, 70, "`area(3, 4)`", r=35)
    d.box(240, 70, 240, 110, "`def area(w, h):`\n`return w * h`", fill=True)
    d.box(540, 90, 150, 70, "`12`")
    d.arrow((182, 125), (237, 125))
    d.arrow((482, 125), (537, 125))
    for x, s in ((105, "Arguments in"), (360, "The body runs"), (615, "Return value out")):
        d.text(x, 210, s, size=14)
    return d


@diagram("day-08-*", "## 8. Scope: Local and Global Variables")
def scope():
    d = D("scope", 720, 320, "Global scope holds rate equal to 8. Inside it, the local scope of calc holds total. Code inside calc can read rate, but code outside cannot see total.")
    d.title("Local scope sits inside global scope")
    d.box(40, 60, 640, 245, None)
    d.text(60, 84, "Global scope", anchor="start")
    d.text(60, 122, "`rate = 8`", anchor="start", size=16)
    d.box(320, 100, 340, 185, None, fill=True)
    d.text(336, 120, "Local scope of `calc()`", anchor="start", size=14)
    d.box(336, 140, 308, 128, None)
    d.text(352, 168, "`def calc(units):`", anchor="start", size=15)
    d.text(352, 200, "`    total = units * rate`", anchor="start", size=15)
    d.text(352, 232, "`    return total`", anchor="start", size=15)
    d.arrow((344, 200), (150, 134))
    d.text(60, 200, "Local code can\nread global names", anchor="start", size=13)
    d.text(60, 272, "`print(total)` outside:\n`NameError`", anchor="start", size=13)
    return d


@diagram("day-09-*", "## 6. Scope in Depth: The LEGB Rule")
def legb():
    d = D("legb", 720, 360, "The LEGB rule. Python looks for a name in four nested scopes, from the inside out: Local, then Enclosing, then Global, then Built-in.")
    d.title("Python searches for a name inside out")
    d.box(60, 60, 470, 280, None)
    d.box(90, 100, 410, 220, None)
    d.box(120, 140, 350, 160, None)
    d.box(150, 180, 290, 100, None, fill=True)
    d.text(75, 80, "B  Built-in: print, len", anchor="start", size=14)
    d.text(105, 120, "G  Global: the module", anchor="start", size=14)
    d.text(135, 160, "E  Enclosing: outer function", anchor="start", size=14)
    d.box(170, 207, 250, 46, "L  Local", size=15)
    d.arrow((445, 230), (560, 230), (560, 80), (535, 80))
    d.text(575, 150, "1 L\n2 E\n3 G\n4 B", anchor="start", size=15, lh=24)
    return d


@diagram("day-10-*", "## 4. `else` and `finally`")
def try_flow():
    d = D("try-flow", 720, 440, "How try, except, else and finally run. Python runs the try block. If an error happens, except runs. If not, else runs. finally runs in both cases.")
    d.title("try, except, else, finally")
    d.box(260, 60, 200, 50, "`try:` block", r=25)
    d.arrow((360, 112), (360, 142))
    d.diamond(360, 182, 200, 76, "Error raised?")
    d.arrow((260, 182), (170, 182), (170, 236))
    d.text(215, 168, "yes", size=13)
    d.arrow((460, 182), (550, 182), (550, 236))
    d.text(505, 168, "no", size=13)
    d.box(90, 240, 160, 56, "`except:`\nhandle it")
    d.box(470, 240, 160, 56, "`else:`\nall went well")
    d.line((170, 298), (170, 330), (300, 330))
    d.line((550, 298), (550, 330), (420, 330))
    d.box(270, 310, 180, 56, "`finally:`\nalways runs", fill=True)
    d.arrow((360, 368), (360, 398))
    d.text(360, 418, "Program continues", size=14)
    return d


@diagram("day-10-*", "## 5. The Exception Hierarchy")
def exception_tree():
    d = D("exception-tree", 720, 380, "Part of the exception family tree. BaseException is at the top. Exception sits under it, with ValueError, TypeError, LookupError and OSError below. KeyError and IndexError are kinds of LookupError. FileNotFoundError is a kind of OSError.")
    d.title("Exceptions form a family tree")
    d.box(260, 58, 200, 42, "`BaseException`")
    d.box(110, 140, 170, 42, "`Exception`", fill=True)
    d.box(460, 140, 200, 42, "`KeyboardInterrupt`")
    d.line((360, 100), (360, 120), (195, 120), (195, 138))
    d.line((360, 120), (560, 120), (560, 138))
    kids = [("`ValueError`", 20), ("`TypeError`", 190), ("`LookupError`", 360), ("`OSError`", 540)]
    d.line((195, 182), (195, 202))
    d.line((90, 202), (620, 202))
    for label, x in kids:
        d.line((x + 75, 202), (x + 75, 220))
        d.box(x, 222, 150, 42, label)
    d.line((435, 264), (435, 284), (345, 284), (345, 300))
    d.line((435, 284), (520, 284), (520, 300))
    d.box(280, 302, 130, 40, "`KeyError`")
    d.box(455, 302, 130, 40, "`IndexError`")
    d.line((615, 264), (615, 352), (600, 352))
    d.text(595, 352, "`FileNotFoundError`", anchor="end", size=13)
    d.text(20, 330, "Catch a parent,\ncatch its children", anchor="start", size=13, lh=18)
    return d


@diagram("day-11-*", "## 3. Opening a File: `open()`, Modes and the `with` Statement")
def with_open():
    d = D("with-open", 720, 250, "The with statement opens a file, lets you read or write it, then closes it automatically, even if an error happens in the middle.")
    d.title("with open() closes the file for you")
    d.box(30, 100, 170, 64, "Open the file\n`open(path)`")
    d.box(270, 100, 180, 64, "Read or write\n`f.read()`", fill=True)
    d.box(520, 100, 170, 64, "Close the file\nautomatically")
    d.arrow((202, 132), (267, 132))
    d.arrow((452, 132), (517, 132))
    d.hbracket(30, 690, 88, "`with open(path) as f:`", down=False, size=15)
    d.text(360, 205, "Closes even when an error happens inside", size=14)
    return d


@diagram("day-12-*", "## 8. Virtual Environments")
def venv():
    d = D("venv", 720, 330, "One Python on your computer, two projects. Each project has its own .venv folder with its own packages, so project A can use pandas 2 while project B uses pandas 3.")
    d.title("Each project gets its own environment")
    d.box(220, 58, 280, 46, "Python on your computer")
    d.line((360, 104), (360, 125), (185, 125), (185, 146))
    d.line((360, 125), (535, 125), (535, 146))
    for x, proj, pk in ((60, "Project A", "`pandas 2.2`"), (410, "Project B", "`pandas 3.0`")):
        d.box(x, 148, 250, 150, None)
        d.text(x + 20, 170, proj, anchor="start")
        d.box(x + 20, 190, 210, 90, None, fill=True)
        d.box(x + 40, 215, 170, 44, pk)
        d.text(x + 125, 202, "`.venv`", size=13)
    d.text(360, 316, "Installing in one never breaks the other", size=14)
    return d


@diagram("day-12-*", "## 12. Git: Version Control Basics")
def git_flow():
    d = D("git-flow", 720, 250, "The Git workflow. git add moves changes from your working folder to the staging area. git commit saves them in your local repository. git push sends them to GitHub.")
    d.title("From your folder to GitHub")
    d.box(20, 95, 130, 70, "Working\nfolder")
    d.box(205, 95, 130, 70, "Staging\narea")
    d.box(390, 95, 140, 70, "Local\nrepository", fill=True)
    d.circle(640, 130, 58, "GitHub")
    for a, b, cmd in ((152, 202, "`add`"), (337, 387, "`commit`"), (532, 579, "`push`")):
        d.arrow((a, 130), (b, 130))
        d.text((a + b) / 2, 112, cmd, size=13)
    d.hbracket(20, 530, 180, "On your computer", size=14)
    return d


@diagram("day-13-*", "## 1. Why Classes Exist")
def class_objects():
    d = D("class-objects", 720, 330, "A class is a blueprint. The BankAccount class describes owner, balance and deposit. Three objects made from it each hold their own data: Asha with 5000, Ravi with 1200 and Meera with 800.")
    d.title("One class, many objects")
    d.box(220, 58, 280, 104, "`class BankAccount`\nowner, balance\n`deposit()`", fill=True)
    d.text(520, 110, "The blueprint", anchor="start", size=14)
    people = [("Asha", "5000"), ("Ravi", "1200"), ("Meera", "800")]
    for i, (nm, bal) in enumerate(people):
        x = 40 + i * 230
        d.arrow((360, 164), (x + 95, 218))
        d.box(x, 220, 190, 70, f'`owner = "{nm}"`\n`balance = {bal}`')
    d.text(360, 312, "Objects: each holds its own data", size=14)
    return d


@diagram("day-14-*", "## 2. Inheritance: Reusing and Specialising a Class")
def inheritance():
    d = D("inheritance", 720, 300, "Inheritance. SavingsAccount and CurrentAccount are both kinds of Account. They inherit deposit and withdraw from Account and add their own features: interest for savings, an overdraft limit for current.")
    d.title("A child class is a kind of its parent")
    d.box(250, 60, 220, 74, "`Account`\n`deposit()` `withdraw()`", fill=True)
    d.box(60, 200, 240, 74, "`SavingsAccount`\n+ `add_interest()`")
    d.box(420, 200, 240, 74, "`CurrentAccount`\n+ overdraft limit")
    d.arrow((180, 198), (180, 166), (330, 166), (330, 137))
    d.arrow((540, 198), (540, 166), (390, 166), (390, 137))
    d.text(360, 186, "is a", size=13)
    return d


@diagram("day-15-*", "## 1. Clients, Servers and HTTP")
def http():
    d = D("http", 720, 280, "Your Python program is the client. It sends an HTTP request, GET /weather?city=Pune, to a server. The server sends back a response with status 200 OK and JSON data.")
    d.title("Request out, response back")
    d.circle(120, 150, 72, "Client\n`your code`")
    d.box(540, 85, 140, 130, "Server\n`api`", fill=True)
    d.arrow((198, 118), (535, 118))
    d.arrow((535, 186), (198, 186))
    d.text(366, 100, "Request: `GET /weather?city=Pune`", size=14)
    d.text(366, 206, "Response: `200 OK` + JSON", size=14)
    d.text(360, 258, "Every API call is this round trip", size=14)
    return d


@diagram("day-15-*", "## 2. Anatomy of a URL")
def url():
    d = D("url", 720, 170, "The parts of a URL: the scheme https, the host api.example.com, the path /v1/weather, and the query string city=Pune&units=metric after the question mark.")
    d.title("The parts of a URL")
    s = "https://api.example.com/v1/weather?city=Pune&units=metric"
    cw = 19.5 * 0.6
    x0 = (720 - len(s) * cw) / 2
    d.text(x0, 95, f"`{s}`", anchor="start", size=19.5)
    parts = [("scheme", 0, 5), ("host", 8, 23), ("path", 23, 34), ("query", 35, len(s))]
    for label, a, b in parts:
        d.hbracket(x0 + a * cw, x0 + b * cw, 116, label, size=14)
    return d


@diagram("day-16-*", "## 12. Test-Driven Development")
def tdd():
    d = D("tdd", 720, 340, "The test-driven development cycle. Red: write a test that fails. Green: write just enough code to pass it. Refactor: clean the code while the test stays green. Then repeat.")
    d.title("Red, green, refactor")
    d.circle(360, 120, 62, "Red\nwrite a\nfailing test", size=13)
    d.circle(530, 255, 62, "Green\nmake it\npass", fill=True, size=13)
    d.circle(190, 255, 62, "Refactor\nclean it\nup", size=13)
    d.arrow((418, 140), (500, 200))
    d.arrow((466, 262), (256, 262))
    d.arrow((215, 198), (300, 140))
    return d


@diagram("day-17-*", "## 7. Generator Pipelines")
def gen_pipeline():
    d = D("gen-pipeline", 720, 250, "A generator pipeline. Lines flow one at a time from read_lines, through only_errors, through parse, into the final count. The whole file is never held in memory.")
    d.title("A pipeline passes one item at a time")
    stages = ["`read_lines()`", "`only_errors()`", "`parse()`", "`Counter`"]
    for i, s in enumerate(stages):
        x = 20 + i * 178
        d.box(x, 95, 150, 60, s, fill=i == 3)
        if i < 3:
            d.arrow((x + 152, 125), (x + 175, 125))
    d.text(360, 200, "Memory holds one line, not the whole file", size=14)
    return d


@diagram("day-17-*", "## 10. Decorators")
def decorator():
    d = D("decorator", 720, 300, "A decorator wraps a function. @timer adds code before the call, starting a clock, and after it, printing the time taken. The original function inside is unchanged.")
    d.title("A decorator wraps a function")
    d.box(150, 60, 420, 210, None, fill=True)
    d.text(170, 82, "`@timer` wrapper", anchor="start", size=15)
    d.box(210, 125, 300, 70, "`load_data()`\nyour function, unchanged")
    d.text(360, 108, "Before: start the clock", size=13)
    d.text(360, 222, "After: print the time taken", size=13)
    return d


@diagram("day-18-*", "## 3. The ndarray and Its Attributes")
def ndarray():
    d = D("ndarray", 720, 320, "A 2-D NumPy array with 3 rows and 4 columns. Its shape is (3, 4), ndim is 2 and size is 12. Every value has the same dtype.")
    d.title("A 2-D array has rows and columns")
    rows = [[12, 7, 3, 9], [5, 14, 8, 2], [6, 1, 11, 4]]
    d.grid(200, 80, [[f"`{v}`" for v in r] for r in rows], 70, 52)
    d.text(380, 64, "4 columns", size=14)
    d.bracket(482, 80, 236, label="3 rows", size=14)
    d.text(80, 92, "`axis 0`", size=13)
    d.arrow((80, 104), (80, 220))
    d.arrow((200, 268), (480, 268))
    d.text(340, 290, "`axis 1`", size=13)
    d.text(560, 110, "`shape (3, 4)`\n`ndim  2`\n`size  12`", anchor="start", size=14, lh=24)
    return d


@diagram("day-19-*", "## 2. Aggregating Along an Axis")
def axis_sum():
    d = D("axis-sum", 720, 350, "sum with axis=0 adds down each column and gives one total per column: 23, 22, 22, 15. sum with axis=1 adds across each row and gives one total per row: 31, 29, 22.")
    d.title("axis=0 goes down, axis=1 goes across")
    rows = [[12, 7, 3, 9], [5, 14, 8, 2], [6, 1, 11, 4]]
    x0, y0, cw, ch = 160, 70, 66, 48
    d.grid(x0, y0, [[f"`{v}`" for v in r] for r in rows], cw, ch)
    cols = [23, 22, 22, 15]
    for c in range(4):
        cx = x0 + c * cw + cw / 2
        d.arrow((cx, y0 + 3 * ch + 6), (cx, y0 + 3 * ch + 40))
        d.box(x0 + c * cw, y0 + 3 * ch + 44, cw, 44, f"`{cols[c]}`", fill=True, r=0)
    d.text(x0 + 2 * cw, 330, "`a.sum(axis=0)`", size=14)
    for r, tot in enumerate((31, 29, 22)):
        cy = y0 + r * ch + ch / 2
        d.arrow((x0 + 4 * cw + 6, cy), (x0 + 4 * cw + 50, cy))
        d.box(x0 + 4 * cw + 54, y0 + r * ch, 66, ch, f"`{tot}`", fill=True, r=0)
    d.text(x0 + 4 * cw + 87, y0 + 3 * ch + 22, "`a.sum(axis=1)`", size=14)
    return d


@diagram("day-19-*", "## 4. Broadcasting")
def broadcasting():
    d = D("broadcasting", 720, 280, "Broadcasting. Adding a row of three numbers, 10, 20 and 30, to a 3 by 3 array. NumPy stretches the row down to match the array, without copying it, then adds element by element.")
    d.title("Broadcasting stretches the smaller array")
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    d.grid(30, 80, [[f"`{v}`" for v in r] for r in m], 50, 44)
    d.text(205, 146, "+", size=26)
    d.grid(240, 80, [["`10`", "`20`", "`30`"]], 50, 44)
    for r in (1, 2):
        for c in range(3):
            d.box(240 + c * 50, 80 + r * 44, 50, 44, None, dashed=True)
            d.text(240 + c * 50 + 25, 80 + r * 44 + 22, f"`{(c + 1) * 10}`", size=12)
    d.text(425, 146, "=", size=26)
    res = [[11, 22, 33], [14, 25, 36], [17, 28, 39]]
    d.grid(460, 80, [[f"`{v}`" for v in r] for r in res], 56, 44, fill_cells={(r, c) for r in range(3) for c in range(3)})
    d.text(315, 236, "Dashed: stretched, not copied", size=13)
    d.text(544, 236, "Shape (3, 3)", size=13)
    return d


@diagram("day-20-*", "## 4. The DataFrame")
def dataframe():
    d = D("dataframe", 720, 345, "The parts of a DataFrame. Column names run along the top, the index runs down the left side, each row is one record, and each single column is a Series.")
    d.title("The parts of a DataFrame")
    head = ["", "`city`", "`orders`", "`rating`"]
    body = [["`0`", "`Pune`", "`120`", "`4.3`"], ["`1`", "`Delhi`", "`95`", "`4.1`"], ["`2`", "`Goa`", "`40`", "`4.6`"], ["`3`", "`Mumbai`", "`150`", "`3.9`"]]
    x0, y0, cw, ch = 170, 100, 110, 42
    d.grid(x0, y0, [head] + body, cw, ch, fill_cells={(r, 0) for r in range(1, 5)} | {(r, 2) for r in range(1, 5)})
    d.hbracket(x0 + cw, x0 + 4 * cw, y0 - 4, "Columns", down=False, size=14)
    d.bracket(x0 - 4, y0 + ch, y0 + 5 * ch, side="left", label="Index", size=14)
    d.hbracket(x0 + 2 * cw, x0 + 3 * cw, y0 + 5 * ch + 4, "One column = a Series", size=14)
    d.arrow((x0 + 4 * cw + 70, y0 + 2.5 * ch), (x0 + 4 * cw + 8, y0 + 2.5 * ch))
    d.text(x0 + 4 * cw + 76, y0 + 2.5 * ch, "A row", anchor="start", size=14)
    return d


@diagram("day-21-*", "## 8. Group-By Aggregation with `groupby()`")
def groupby():
    d = D("groupby", 720, 360, "groupby works in three steps. Split the rows into groups by city. Apply a function, here the mean, to each group. Combine the results into one small table: Delhi 4.0, Goa 4.6, Pune 4.4.")
    d.title("Split, apply, combine")
    rows = [("Pune", "4.3"), ("Goa", "4.6"), ("Delhi", "4.1"), ("Pune", "4.5"), ("Delhi", "3.9")]
    d.grid(20, 80, [["`city`", "`rating`"]] + [[f"`{a}`", f"`{b}`"] for a, b in rows], 80, 38)
    groups = [("Delhi", ["4.1", "3.9"]), ("Goa", ["4.6"]), ("Pune", ["4.3", "4.5"])]
    y = 70
    for i, (g, vals) in enumerate(groups):
        h = 30 * len(vals)
        d.arrow((185, 180), (262, y + h / 2))
        d.grid(265, y, [[f"`{g}`", f"`{v}`"] for v in vals], 75, 30)
        d.arrow((418, y + h / 2), (478, y + h / 2))
        d.text(448, y + h / 2 - 12, "`mean`", size=12)
        y += h + 34
    d.grid(560, 115, [["`Delhi`", "`4.0`"], ["`Goa`", "`4.6`"], ["`Pune`", "`4.4`"]], 75, 40, fill_cells={(0, 1), (1, 1), (2, 1)})
    d.line((482, 100), (520, 100), (520, 280), (482, 280))
    d.arrow((520, 175), (556, 175))
    for x, s in ((100, "Split"), (340, "Apply"), (635, "Combine")):
        d.text(x, 335, s, size=15)
    return d


@diagram("day-21-*", "## 9. Combining Tables with `merge()`")
def merge():
    d = D("merge", 720, 300, "merge joins two tables on a shared key column. Orders has order_id and cust_id. Customers has cust_id and name. Matching rows on cust_id gives one table with order_id, cust_id and name.")
    d.title("merge() matches rows on a key")
    d.text(105, 66, "orders", size=14)
    d.grid(25, 80, [["`order_id`", "`cust_id`"], ["`101`", "`C1`"], ["`102`", "`C2`"], ["`103`", "`C1`"]], 80, 36, fill_cells={(r, 1) for r in range(4)})
    d.text(310, 66, "customers", size=14)
    d.grid(230, 80, [["`cust_id`", "`name`"], ["`C1`", "`Asha`"], ["`C2`", "`Ravi`"]], 80, 36, fill_cells={(r, 0) for r in range(3)})
    d.arrow((400, 150), (445, 150))
    d.grid(450, 80, [["`order_id`", "`cust_id`", "`name`"], ["`101`", "`C1`", "`Asha`"], ["`102`", "`C2`", "`Ravi`"], ["`103`", "`C1`", "`Asha`"]], 85, 36, fill_cells={(r, 1) for r in range(4)})
    d.text(360, 256, "`pd.merge(orders, customers, on=\"cust_id\")`", size=14)
    return d


@diagram("day-22-*", "## 2. The Figure and the Axes")
def figure_axes():
    d = D("figure-axes", 720, 400, "A Matplotlib figure is the whole canvas. The axes inside it is the chart area, with a title, x axis label, y axis label, tick marks and a legend.")
    d.title("Figure and axes")
    d.box(120, 60, 480, 310, None)
    d.text(135, 80, "Figure", anchor="start", size=15)
    d.box(185, 110, 380, 210, None, fill=False)
    d.text(375, 128, "Title", size=14)
    d.path("M200 300 L245 268 L290 280 L335 225 L380 238 L425 190 L470 205 L515 160 L550 150")
    for x in range(220, 560, 60):
        d.line((x, 320), (x, 328))
    d.text(375, 348, "x label", size=13)
    d.text(160, 215, "y\nlabel", size=13)
    d.box(470, 236, 80, 40, None, fill=True)
    d.text(510, 256, "legend", size=12)
    d.arrow((640, 150), (568, 150))
    d.text(645, 150, "Axes:\nthe chart", anchor="start", size=13)
    d.arrow((640, 330), (602, 330))
    d.text(645, 330, "Ticks", anchor="start", size=13)
    return d


@diagram("day-24-*", "## 2. The EDA Workflow")
def eda_flow():
    d = D("eda-flow", 720, 290, "The eight EDA steps: write the questions, first look, quality checks, clean and log, univariate analysis, bivariate analysis, segments, and write the findings.")
    d.title("The EDA workflow")
    steps = ["Write the\nquestions", "First\nlook", "Quality\nchecks", "Clean and\nlog it", "One column\nat a time", "Two columns\ntogether", "Segments", "Write the\nfindings"]
    for i, s in enumerate(steps):
        row, col = divmod(i, 4)
        col = col if row == 0 else 3 - col
        x, y = 20 + col * 175, 70 + row * 110
        d.box(x, y, 150, 70, s, fill=i == 7, size=13)
        d.text(x + 10, y + 12, f"`{i + 1}`", anchor="start", size=12)
    for c in range(3):
        d.arrow((20 + c * 175 + 152, 105), (20 + (c + 1) * 175 - 2, 105))
        d.arrow((20 + (3 - c) * 175 - 2, 215), (20 + (2 - c) * 175 + 152, 215))
    d.arrow((620, 142), (620, 178))
    return d


@diagram("day-25-*", "## 1. What Machine Learning Is")
def ml_vs_rules():
    d = D("ml-vs-rules", 720, 290, "Traditional programming: you write the rules, give data, and get answers. Machine learning: you give data and the answers, and training produces the rules, called a model.")
    d.title("Rules you write, or rules it learns")
    d.text(20, 90, "Traditional", anchor="start", size=14)
    d.box(150, 70, 130, 44, "Rules")
    d.box(150, 122, 130, 44, "Data")
    d.box(340, 90, 140, 56, "`program`")
    d.box(540, 90, 150, 56, "Answers")
    d.line((282, 92), (310, 92), (310, 144), (282, 144))
    d.arrow((310, 118), (337, 118))
    d.arrow((482, 118), (537, 118))
    d.text(20, 220, "Machine\nlearning", anchor="start", size=14)
    d.box(150, 182, 130, 44, "Data")
    d.box(150, 234, 130, 44, "Answers")
    d.box(340, 202, 140, 56, "Training")
    d.hexagon(615, 230, 52, "Model", fill=True)
    d.line((282, 204), (310, 204), (310, 256), (282, 256))
    d.arrow((310, 230), (337, 230))
    d.arrow((482, 230), (560, 230))
    return d


@diagram("day-25-*", "## 4. Training Set and Test Set")
def train_test():
    d = D("train-test", 720, 285, "train_test_split divides the rows: 80 percent for training, which the model learns from with fit, and 20 percent for testing, which it never sees until you score it.")
    d.title("Hold back data the model never sees")
    for i in range(10):
        d.box(60 + i * 60, 105, 60, 60, None, fill=i >= 8, r=0)
    d.hbracket(60, 540, 89, "Train 80%", down=False, size=14)
    d.hbracket(540, 660, 89, "Test 20%", down=False, size=14)
    d.arrow((300, 167), (300, 207))
    d.box(220, 211, 160, 44, "`model.fit()`")
    d.arrow((600, 167), (600, 207))
    d.box(510, 211, 180, 44, "`model.score()`")
    d.text(200, 233, "Learn", anchor="end", size=13)
    d.text(495, 233, "Check", anchor="end", size=13)
    return d


@diagram("day-26-*", "## 3. Overfitting and Underfitting")
def fit_curves():
    d = D("fit-curves", 720, 280, "Three models on the same points. Underfitting: a straight line misses the curve. A good fit follows the trend. Overfitting: a wiggly line passes through every point, including the noise.")
    pts = [(20, 150), (45, 118), (70, 104), (95, 88), (120, 92), (145, 76), (170, 82)]
    labels = ["Underfit", "Good fit", "Overfit"]
    for i, lab in enumerate(labels):
        ox = 30 + i * 235
        d.line((ox, 50), (ox, 220), (ox + 200, 220))
        for x, y in pts:
            d.circle(ox + x, y + 40, 4.5, fill=True)
        if i == 0:
            d.line((ox + 10, 175), (ox + 190, 120))
        elif i == 1:
            d.path(f"M{ox + 12} {196} C{ox + 60} {140} {ox + 110} {128} {ox + 188} {116}")
        else:
            d.path(f"M{ox + 14} {194} C{ox + 30} {150} {ox + 40} {150} {ox + 45} {158} S{ox + 60} {140} {ox + 70} {144} S{ox + 85} {125} {ox + 95} {128} S{ox + 110} {140} {ox + 120} {132} S{ox + 135} {110} {ox + 145} {116} S{ox + 160} {130} {ox + 172} {122} L{ox + 190} {108}")
        d.text(ox + 100, 250, lab, size=15)
    return d


@diagram("day-26-*", "## 5. Pipelines")
def ml_pipeline():
    d = D("ml-pipeline", 720, 240, "A pipeline chains steps into one object. Raw data goes through a scaler, then into the model. Calling fit or predict on the pipeline runs every step in order.")
    d.title("A pipeline is one object with many steps")
    d.box(20, 100, 120, 60, "Raw data")
    d.box(210, 100, 140, 60, "`StandardScaler`")
    d.box(400, 100, 140, 60, "`Ridge`", fill=True)
    d.box(600, 100, 100, 60, "Prediction")
    d.arrow((142, 130), (207, 130))
    d.arrow((352, 130), (397, 130))
    d.arrow((542, 130), (597, 130))
    d.box(190, 76, 370, 108, None, dashed=True)
    d.text(375, 210, "`pipe.fit(X, y)`   `pipe.predict(X_new)`", size=14)
    return d


@diagram("day-26-*", "## 8. Cross-Validation")
def cross_val():
    d = D("cross-val", 720, 330, "Five-fold cross-validation. The data is cut into five folds. Each round, a different fold is the test set and the other four train the model. The five scores are averaged.")
    d.title("5-fold cross-validation")
    for r in range(5):
        y = 70 + r * 46
        d.text(40, y + 19, f"Round {r + 1}", anchor="start", size=13)
        for c in range(5):
            d.box(140 + c * 70, y, 70, 38, None, fill=c == r, r=0)
        d.arrow((496, y + 19), (540, y + 19))
        d.text(552, y + 19, f"Score {r + 1}", anchor="start", size=13)
    d.bracket(640, 70, 292, label="", size=13)
    d.text(560, 314, "Average = final score", size=14)
    d.text(315, 314, "Dotted: the test fold", size=13)
    return d


@diagram("day-27-*", "## 1. What an API Server Does")
def api_server():
    d = D("api-server", 720, 330, "A prediction API. The client sends JSON to POST /predict. FastAPI checks it with a Pydantic model, sends bad input back as a 422 error, passes good input to the trained model, and returns the prediction as JSON.")
    d.title("What your API does with a request")
    d.circle(95, 150, 65, "Client")
    d.box(250, 70, 220, 170, None)
    d.text(360, 92, "FastAPI app", size=15)
    d.box(270, 112, 180, 50, "Pydantic:\ncheck input", fill=True, size=13)
    d.box(270, 175, 180, 50, "`POST /predict`", size=13)
    d.hexagon(600, 150, 56, "Model", fill=True)
    d.arrow((162, 130), (247, 130))
    d.text(205, 112, "JSON", size=12)
    d.arrow((472, 150), (540, 150))
    d.arrow((247, 200), (162, 172))
    d.text(205, 210, "result", size=12)
    d.line((360, 242), (360, 280))
    d.text(360, 298, "Bad input: 422 error, explained", size=13)
    return d


@diagram("day-28-*", "## 3. Big O Notation")
def big_o():
    d = D("big-o", 720, 340, "How running time grows as input size n grows. O(1) stays flat. O(log n) grows slowly. O(n) grows in a straight line. O(n squared) climbs steeply.")
    d.title("How work grows with input size")
    d.line((120, 60), (120, 290), (600, 290))
    d.text(360, 318, "Input size n", size=14)
    d.text(80, 175, "Time", size=14)
    d.path("M120 290 C 240 286 300 270 340 210 S 380 100 400 62")
    d.path("M120 290 L 560 110")
    d.path("M120 276 C 200 236 300 222 560 206")
    d.path("M120 272 L 560 272")
    d.text(412, 66, "`O(n²)`", anchor="start", size=15)
    d.text(570, 108, "`O(n)`", anchor="start", size=15)
    d.text(570, 204, "`O(log n)`", anchor="start", size=15)
    d.text(570, 268, "`O(1)`", anchor="start", size=15)
    return d


@diagram("day-28-*", "## 8. Pattern 3: Two Pointers")
def two_pointers():
    d = D("two-pointers", 720, 260, "Two pointers on a sorted list. Left starts at the smallest value and right at the largest. If the sum is too small, move left inward. If it is too big, move right inward.")
    d.title("Two pointers walk toward each other")
    vals = [1, 3, 4, 6, 8, 11, 15]
    x0, cw = 115, 70
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, 112, cw, 56, f"`{v}`", fill=i in (0, 6), r=0)
    d.arrow((x0 + 35, 214), (x0 + 35, 174))
    d.text(x0 + 35, 232, "left", size=14)
    d.arrow((x0 + 6 * cw + 35, 214), (x0 + 6 * cw + 35, 174))
    d.text(x0 + 6 * cw + 35, 232, "right", size=14)
    d.arrow((x0 + 20, 94), (x0 + 110, 94))
    d.arrow((x0 + 7 * cw - 20, 94), (x0 + 7 * cw - 110, 94))
    d.text(360, 66, "Sum too small: move left in.   Too big: move right in.", size=13)
    return d


@diagram("day-29-30-*", "## 3. Project Structure")
def capstone():
    d = D("capstone", 720, 470, "How the capstone fits together. used_cars.csv feeds train.py, which cleans the data, builds features and trains a pipeline. It saves model.joblib. app.py loads that file and serves predictions at POST /predict. Tests check both the model and the API.")
    d.title("Used car price estimator")
    d.text(30, 94, "Where people use it", anchor="start", size=13)
    d.circle(320, 94, 36, "`curl`", fill=True, size=13)
    d.box(394, 60, 70, 70, "`docs`", fill=True, size=13)
    d.triangle(540, 104, 80, "app", fill=True, size=12)
    for x in (320, 429, 540):
        d.arrow((x, 134 if x != 320 else 132), (x, 168))
    d.box(260, 170, 330, 56, "`app.py`  FastAPI  `POST /predict`")
    d.arrow((425, 284), (425, 230))
    d.text(437, 257, "loads", anchor="start", size=12)
    d.box(260, 286, 330, 44, "`models/model.joblib`", fill=True)
    d.arrow((425, 386), (425, 334))
    d.text(437, 360, "saves", anchor="start", size=12)
    d.box(260, 388, 330, 56, "`train.py`  clean, features, pipeline")
    d.text(30, 416, "Data", anchor="start", size=13)
    d.box(90, 396, 130, 40, "`used_cars.csv`", size=12)
    d.arrow((222, 416), (257, 416))
    d.bracket(606, 170, 444, label="`tests/`\nchecks both", size=13)
    return d



# ------------------------------------------------------------------ site illustrations
# Drawn in the same ink style, saved to site_builder/assets/art/ and inlined by the templates.
BLUE, RED, YELLOW = "var(--dg-blue,#2f7de1)", "var(--dg-red,#ef5a3c)", "var(--dg-yellow,#f6c445)"
ART: list = []


def art(fn):
    ART.append(fn)
    return fn


@art
def hero():
    d = D("hero", 520, 420, "An ink drawing of a laptop showing Python code, a cup of chai, a stack of books, a light bulb and a ticked box.")
    d.circle(275, 215, 150, fill=True)
    d.disc(92, 92, 58, RED)
    d.circle(92, 84, 22)
    d.box(83, 106, 18, 14, r=2)
    d.line((86, 113), (98, 113))
    d.line((86, 84), (92, 92), (98, 84))
    d.disc(452, 330, 56, BLUE)
    d.box(430, 308, 44, 44, r=4)
    d.line((439, 330), (449, 341), (466, 316))
    d.box(140, 112, 262, 176, r=10)
    d.box(153, 125, 236, 148, r=4)
    d.text(168, 152, "`for day in range(30):`", anchor="start", size=15)
    d.text(168, 178, "`    learn(day)`", anchor="start", size=15)
    d.text(168, 204, "`    practise(day)`", anchor="start", size=15)
    d.box(168, 222, 9, 16, r=0, fill=True)
    d.path("M108 288 L434 288 L456 312 L86 312 Z", paper=True)
    d.line((240, 300), (300, 300))
    d.path("M398 150 L462 150 L455 204 Q452 214 442 214 L418 214 Q408 214 405 204 Z", fill=True, paper=True)
    d.path("M460 160 Q486 164 476 188 Q470 198 456 196")
    d.shapes.append('<ellipse cx="430" cy="218" rx="46" ry="8" class="dg-p"/><ellipse cx="430" cy="218" rx="46" ry="8" class="dg-s"/>')
    for x in (418, 432, 446):
        d.path(f"M{x} 138 q-7 -9 0 -17 q7 -9 0 -18")
    d.box(30, 334, 128, 22, r=2)
    d.box(42, 356, 112, 22, r=2, fill=True)
    d.box(24, 378, 140, 24, r=2)
    d.text(94, 345, "Python", size=12)
    d.text(94, 390, "pandas", size=12)
    for x1, y1, x2, y2 in ((500, 90, 512, 80), (492, 70, 494, 56), (512, 104, 520, 104)):
        d.line((x1, y1), (x2, y2))
    return d


@art
def playground_art():
    d = D("playground-art", 520, 330, "An ink drawing of a code window running pandas, with an arrow to a chart window showing bars and a line.")
    d.box(16, 36, 262, 196, r=8)
    d.line((16, 66), (278, 66))
    for x in (34, 50, 66):
        d.circle(x, 51, 5)
    d.text(36, 96, "`import pandas as pd`", anchor="start", size=14)
    d.text(36, 122, "`df = pd.read_csv(path)`", anchor="start", size=14)
    d.text(36, 148, "`df.plot(kind=\"bar\")`", anchor="start", size=14)
    d.shapes.append(f'<rect x="36" y="180" width="96" height="34" rx="17" fill="{BLUE}"/><rect x="36" y="180" width="96" height="34" rx="17" class="dg-s"/>')
    d.shapes.append('<path d="M74 188 L92 197 L74 206 Z" class="dg-p"/><path d="M74 188 L92 197 L74 206 Z" class="dg-s"/>')
    d.arrow((292, 140), (330, 140))
    d.box(340, 70, 166, 170, r=8)
    d.line((360, 92), (360, 216), (490, 216))
    for i, h in enumerate((44, 78, 60, 104)):
        d.box(372 + i * 28, 216 - h, 20, h, fill=True, r=0)
    d.path("M366 196 L392 170 L420 182 L448 138 L478 120")
    d.disc(470, 282, 26, YELLOW)
    d.line((462, 282), (468, 289), (480, 274))
    d.text(140, 276, "Press run, see the result", size=14)
    return d


def _thumb(name, alt):
    return D(name, 200, 120, alt)


@art
def t_variables():
    d = _thumb("t-variables", "A name tag pointing to a value box.")
    d.box(18, 44, 64, 32, r=16)
    d.arrow((84, 60), (116, 60))
    d.box(120, 38, 62, 44, fill=True)
    return d


@art
def t_loops():
    d = _thumb("t-loops", "A box with an arrow looping around it.")
    d.box(72, 40, 56, 40, fill=True)
    d.path("M60 36 A52 36 0 1 1 52 70")
    d.arrow((56, 64), (52, 72))
    return d


@art
def t_lists():
    d = _thumb("t-lists", "A row of five list cells, two of them shaded.")
    for i in range(5):
        d.box(25 + i * 30, 42, 30, 36, fill=i in (1, 2), r=0)
    for i in range(5):
        d.line((40 + i * 30, 30), (40 + i * 30, 36))
    return d


@art
def t_functions():
    d = _thumb("t-functions", "Arrows going into a shaded box and one arrow coming out.")
    d.arrow((14, 46), (66, 54))
    d.arrow((14, 76), (66, 66))
    d.box(70, 34, 62, 52, fill=True)
    d.arrow((134, 60), (184, 60))
    return d


@art
def t_classes():
    d = _thumb("t-classes", "A shaded blueprint box linked to three smaller boxes.")
    d.box(70, 14, 60, 36, fill=True)
    for x in (24, 82, 140):
        d.line((100, 50), (x + 18, 74))
        d.box(x, 74, 36, 30)
    return d


@art
def t_pandas():
    d = _thumb("t-pandas", "A small table with a shaded header row and a shaded column.")
    cells = {(0, 0), (0, 1), (0, 2), (0, 3), (1, 2), (2, 2), (3, 2)}
    for r in range(4):
        for c in range(4):
            d.box(40 + c * 30, 22 + r * 20, 30, 20, fill=(r, c) in cells, r=0)
    return d


@art
def t_charts():
    d = _thumb("t-charts", "A small chart with shaded bars and a rising line.")
    d.line((36, 18), (36, 100), (170, 100))
    for i, h in enumerate((30, 52, 40, 68)):
        d.box(50 + i * 28, 100 - h, 18, h, fill=True, r=0)
    d.path("M44 88 L72 64 L100 72 L128 40 L160 26")
    return d


@art
def t_ml():
    d = _thumb("t-ml", "Scattered points with a straight line fitted through them.")
    d.line((30, 16), (30, 102), (176, 102))
    for x, y in ((48, 86), (62, 80), (78, 72), (92, 74), (108, 60), (124, 56), (138, 44), (156, 38)):
        d.circle(x, y, 4, fill=True)
    d.line((40, 92), (170, 32))
    return d


# ------------------------------------------------------------------ write + link
def lesson_path(day_glob: str) -> Path:
    return next(ROOT.glob(f"week-*/{day_glob}/lesson.md"))


def place(md: str, heading: str, link: str) -> str:
    """Put the image after the first paragraph under the heading (or right under it)."""
    if link in md:
        return md
    lines = md.split("\n")
    try:
        h = next(i for i, l in enumerate(lines) if l.strip() == heading)
    except StopIteration:
        raise SystemExit(f"heading not found: {heading}")
    i = h + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    first = lines[i] if i < len(lines) else ""
    if first and not first.startswith(("```", "|", "#", ">", "-", "*", "1.", "<")):
        while i < len(lines) and lines[i].strip():
            i += 1
        insert_at = i
    else:
        insert_at = h + 1
    lines[insert_at:insert_at] = ["", link]
    return "\n".join(lines)


EXTRA_MODULES = ("diagrams_w1", "diagrams_w2", "diagrams_w3")


def all_diagrams() -> list:
    """The diagrams in this file plus those in the extra modules (one per group of lessons)."""
    import importlib
    base = importlib.import_module("site_builder.diagrams")  # the same registry the extra modules add to
    for name in EXTRA_MODULES:
        if (Path(__file__).parent / f"{name}.py").exists():
            importlib.import_module(f"site_builder.{name}")
    return base.REGISTRY


def main() -> None:
    by_file: dict[Path, list] = {}
    for day_glob, heading, fn in all_diagrams():
        d = fn()
        lesson = lesson_path(day_glob)
        img_dir = lesson.parent / "images"
        img_dir.mkdir(exist_ok=True)
        (img_dir / f"{d.name}.svg").write_text(d.svg(), encoding="utf-8")
        link = f"![{d.alt}](images/{d.name}.svg)"
        by_file.setdefault(lesson, []).append((heading, link, d.name))
    for lesson, items in by_file.items():
        md = lesson.read_text(encoding="utf-8")
        for heading, link, name in items:
            md = re.sub(rf"\n\n!\[[^\]]*\]\(images/{re.escape(name)}\.svg\)", "", md)  # refresh alt text
            md = place(md, heading, link)
        lesson.write_text(md, encoding="utf-8")
    art_dir = Path(__file__).resolve().parent / "assets" / "art"
    art_dir.mkdir(exist_ok=True)
    for fn in ART:
        d = fn()
        (art_dir / f"{d.name}.svg").write_text(d.svg(), encoding="utf-8")
    print(f"Drew {sum(len(v) for v in by_file.values())} diagrams in {len(by_file)} lessons and {len(ART)} site illustrations")


if __name__ == "__main__":
    main()
