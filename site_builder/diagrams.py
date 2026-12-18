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


# Soft colour fills. Meaning, used the same way in every diagram:
#   blue = code, names and inputs     green = results, output, correct
#   yellow = the one thing to look at red = errors, wrong, removed
#   purple = classes, types, structure orange = a step or action
#   gray = neutral containers
# The site overrides these through CSS variables, so dark mode gets darker versions.
TONES = {
    "blue": "#dceafb", "green": "#dcf0e0", "yellow": "#fdf0bf", "red": "#fbdcd8",
    "purple": "#ebe2f7", "orange": "#fde5cc", "gray": "#efefed",
}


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
    def _shape(self, tag, attrs, fill=False, paper=True, tone=None):
        """tone: a soft colour fill (see TONES). fill: the dotted stipple, drawn on top."""
        out = []
        if tone:
            assert tone in TONES, f"unknown tone {tone!r}"
            out.append(f'<{tag} {attrs} class="dg-{tone}"/>')
        elif paper:
            out.append(f'<{tag} {attrs} class="dg-p"/>')
        if fill:
            out.append(f'<{tag} {attrs} fill="{self.dots}"/>')
        out.append(f'<{tag} {attrs} class="dg-s"/>')
        self.shapes.extend(out)

    def box(self, x, y, w, h, label=None, fill=False, r=3, size=15, dashed=False, tone=None):
        attrs = f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
        if dashed:
            if tone:
                self.shapes.append(f'<rect {attrs} class="dg-{tone}"/>')
            self.shapes.append(f'<rect {attrs} class="dg-s" stroke-dasharray="6 6"/>')
        else:
            self._shape("rect", attrs, fill, tone=tone)
        if label:
            self.text(x + w / 2, y + h / 2, label, size)

    def circle(self, cx, cy, r, label=None, fill=False, tone=None, size=15):
        self._shape("circle", f'cx="{cx}" cy="{cy}" r="{r}"', fill, tone=tone)
        if label:
            self.text(cx, cy, label, size)

    def diamond(self, cx, cy, w, h, label=None, fill=False, tone=None, size=14):
        pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
        self._shape("polygon", f'points="{pts}" stroke-linejoin="round"', fill, tone=tone)
        if label:
            self.text(cx, cy, label, size)

    def hexagon(self, cx, cy, r, label=None, fill=False, tone=None, size=15):
        pts = " ".join(f"{cx + dx * r:.1f},{cy + dy * r:.1f}" for dx, dy in ((0, -1), (.866, -.5), (.866, .5), (0, 1), (-.866, .5), (-.866, -.5)))
        self._shape("polygon", f'points="{pts}"', fill, tone=tone)
        if label:
            self.text(cx, cy, label, size)

    def triangle(self, cx, cy, s, label=None, fill=False, tone=None, size=15):
        pts = f"{cx},{cy - s * .6} {cx + s * .58},{cy + s * .4} {cx - s * .58},{cy + s * .4}"
        self._shape("polygon", f'points="{pts}"', fill, tone=tone)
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

    def path(self, d, fill=False, paper=False, tone=None):
        self._shape("path", f'd="{d}"', fill, paper, tone)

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

    def grid(self, x, y, rows, cell_w, cell_h, fill_cells=(), size=14, tones=None):
        """rows: list of lists of labels. fill_cells: set of (r, c) to stipple. tones: {(r, c): tone}."""
        tones = tones or {}
        for r, row in enumerate(rows):
            for c, val in enumerate(row):
                self.box(x + c * cell_w, y + r * cell_h, cell_w, cell_h, str(val) if val != "" else None,
                         fill=(r, c) in fill_cells, r=0, size=size, tone=tones.get((r, c)))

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
            ".dg-p{fill:var(--dg-paper,#fff)}"
            + "".join(f".dg-{t}{{fill:var(--dg-c-{t},{c})}}" for t, c in TONES.items())
            + ".dg-d{fill:var(--dg-ink,#1b1b1a);opacity:.62}"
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



# The lesson diagrams themselves live in diagrams_w1.py (Days 1-7), diagrams_w2.py (Days 8-17)
# and diagrams_w3.py (Days 18-29).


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
    """day_glob is a day folder ("day-28-*") or a DSA topic folder ("topic-03-*")."""
    for pattern in (f"week-*/{day_glob}/lesson.md", f"dsa/{day_glob}/lesson.md", f"{day_glob}/lesson.md"):
        for path in ROOT.glob(pattern):
            return path
    raise SystemExit(f"lesson not found for {day_glob}")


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
    # After any diagrams already placed there, so several diagrams keep their registry order.
    while insert_at + 1 < len(lines) and not lines[insert_at].strip() and lines[insert_at + 1].startswith("![") and "](images/" in lines[insert_at + 1]:
        insert_at += 2
    lines[insert_at:insert_at] = ["", link]
    return "\n".join(lines)


# One file per group of lessons, plus one per DSA topic (diagrams_dsa_01.py ... diagrams_dsa_15.py).
# diagrams_extra_*.py hold diagrams added later, one file per group of lessons.
EXTRA_MODULES = ("diagrams_w1", "diagrams_w2", "diagrams_w3") + tuple(
    sorted(p.stem for p in Path(__file__).parent.glob("diagrams_dsa_*.py"))) + tuple(
    sorted(p.stem for p in Path(__file__).parent.glob("diagrams_extra_*.py")))


def all_diagrams() -> list:
    """The diagrams in this file plus those in the extra modules (one per group of lessons)."""
    import importlib
    base = importlib.import_module("site_builder.diagrams")  # the same registry the extra modules add to
    for name in EXTRA_MODULES:
        if (Path(__file__).parent / f"{name}.py").exists():
            importlib.import_module(f"site_builder.{name}")
    return base.REGISTRY


def main(argv: list[str] | None = None) -> None:
    """--only MODULE draws just that module's diagrams and edits only the lessons they belong to
    (safe while other lessons are being edited). --days GLOB,GLOB limits it to those lessons.
    Without either, everything is redrawn."""
    import sys
    argv = sys.argv[1:] if argv is None else argv
    only = argv[argv.index("--only") + 1] if "--only" in argv else None
    # --days day-15-*,day-16-* draws only the diagrams of those lessons (by their registry glob).
    days = set(argv[argv.index("--days") + 1].split(",")) if "--days" in argv else None
    by_file: dict[Path, list] = {}
    for day_glob, heading, fn in all_diagrams():
        if only and fn.__module__.rsplit(".", 1)[-1] != only:
            continue
        if days is not None and day_glob not in days:
            continue
        d = fn()
        lesson = lesson_path(day_glob)
        img_dir = lesson.parent / "images"
        img_dir.mkdir(exist_ok=True)
        (img_dir / f"{d.name}.svg").write_text(d.svg(), encoding="utf-8")
        link = f"![{d.alt}](images/{d.name}.svg)"
        by_file.setdefault(lesson, []).append((heading, link, d.name))
    for lesson, items in by_file.items():
        md = lesson.read_text(encoding="utf-8")
        # Take this run's links out first, then put them back in order: the result is the same every run.
        for heading, link, name in items:
            md = re.sub(rf"\n\n!\[[^\n]*?\]\(images/{re.escape(name)}\.svg\)", "", md)  # alt text may contain ]
        for heading, link, name in items:
            md = place(md, heading, link)
        lesson.write_text(md, encoding="utf-8")
    art_dir = Path(__file__).resolve().parent / "assets" / "art"
    art_dir.mkdir(exist_ok=True)
    for fn in ([] if only or days is not None else ART):
        d = fn()
        (art_dir / f"{d.name}.svg").write_text(d.svg(), encoding="utf-8")
    print(f"Drew {sum(len(v) for v in by_file.values())} diagrams in {len(by_file)} lessons and {len(ART)} site illustrations")


if __name__ == "__main__":
    main()
