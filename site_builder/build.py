"""Build the course website from the Markdown notes.

Usage:
    python -m site_builder build            # output in _site/, for GitHub Pages
    python -m site_builder build --base /   # for a local preview server
    python -m site_builder check            # find broken internal links in _site/

The site has two tracks: the 30-day Python course (week-*/day-*/) and the
DSA interview track (dsa/topic-*/). Both use the same lesson and practice pages.
"""
from __future__ import annotations

import hashlib
import html
import fnmatch
import json
import os
import posixpath
import re
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from dataclasses import replace

from . import templates as T
from .render import render_markdown
from .terms import Glossary
from .xref import Xref

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "assets"
OUT = ROOT / "_site"
SITE_URL = "https://saidixitn.github.io/Learning-Python"
REPO = "https://github.com/saidixitn/Learning-Python"
DATA_EXT = {".csv", ".json", ".txt"}
WEEK_THEMES = {
    1: ("Python Fundamentals", "Variables, decisions, loops and the four built-in collections."),
    2: ("Structured Programs", "Functions, errors, files, modules, virtual environments, Git and classes."),
    3: ("Practices and Data", "APIs, testing, generators, then NumPy and pandas for real data."),
    4: ("ML and Project", "Charts, exploratory analysis, scikit-learn, FastAPI and a capstone."),
}
# Day number -> (project you build, tools it uses as (name, colour group)).
PROJECTS = {
    1: ("Profile Card", [("print", "core"), ("f-strings", "core")]),
    2: ("Bill Splitter", [("input", "core"), ("int / float", "core")]),
    3: ("Movie Ticket Counter", [("if / elif", "core")]),
    4: ("Number Guessing Game", [("for", "core"), ("while", "core")]),
    5: ("Shopping List Manager", [("list", "core"), ("tuple", "core")]),
    6: ("Contact Book", [("dict", "core"), ("set", "core")]),
    7: ("Python Quiz Game", [("try / except", "test"), ("review", "skill")]),
    8: ("Contact Book v2", [("def", "core"), ("return", "core")]),
    9: ("Order Data Cleaner", [("*args", "core"), ("comprehensions", "core")]),
    10: ("Safe Calculator", [("exceptions", "test")]),
    11: ("Expense Tracker", [("csv", "data"), ("json", "data")]),
    12: ("Expense Tracker, Organised", [("venv", "tooling"), ("pip", "tooling"), ("git", "tooling")]),
    13: ("Bank Account System", [("class", "core"), ("objects", "core")]),
    14: ("Expense Tracker", [("inheritance", "core"), ("review", "skill")]),
    15: ("Weather Report CLI", [("requests", "api"), ("JSON", "data")]),
    16: ("Tested Expense Toolkit", [("pytest", "test"), ("type hints", "tooling")]),
    17: ("Server Log Analyzer", [("generators", "core"), ("decorators", "core")]),
    18: ("Air Quality Statistics", [("NumPy", "data")]),
    19: ("Image Filter Lab", [("NumPy", "data"), ("broadcasting", "data")]),
    20: ("Cuisine Snapshot Tool", [("pandas", "data")]),
    21: ("Restaurant Scorecard", [("pandas", "data"), ("groupby", "data")]),
    22: ("Class Report Chart", [("Matplotlib", "viz")]),
    23: ("What Drives Final Scores", [("Seaborn", "viz")]),
    24: ("Data Job Market Report", [("pandas", "data"), ("EDA", "viz")]),
    25: ("House Price Predictor", [("scikit-learn", "ml"), ("regression", "ml")]),
    26: ("Premium Listing Classifier", [("scikit-learn", "ml"), ("classification", "ml")]),
    27: ("Wine Class Prediction API", [("FastAPI", "api"), ("Pydantic", "api")]),
    28: ("Timed Problem Set", [("interviews", "skill"), ("debugging", "test")]),
    29: ("Used Car Price Estimator", [("pandas", "data"), ("scikit-learn", "ml"), ("FastAPI", "api")]),
}
HERO_CODE = """scores = [78, 92, 65, 88, 71]
scores.sort(reverse=True)

top_three = scores[:3]
average = sum(scores) / len(scores)

print(f"Top three: {top_three}")
print(f"Class average: {average:.1f}")"""


def auth_config() -> dict | None:
    """Supabase project URL and public (anon / publishable) key, from auth_config.json or the
    SUPABASE_URL and SUPABASE_KEY environment variables. Empty means accounts are switched off."""
    cfg = {}
    path = Path(__file__).resolve().parent / "auth_config.json"
    if path.is_file():
        cfg = json.loads(path.read_text(encoding="utf-8"))
    url = (os.environ.get("SUPABASE_URL") or cfg.get("supabase_url") or "").strip().rstrip("/")
    key = (os.environ.get("SUPABASE_KEY") or cfg.get("supabase_key") or "").strip()
    if key.startswith("sb_secret_") or '"role":"service_role"' in key:
        raise SystemExit("auth_config: that is a SECRET key. Use the anon or publishable key; the site ships it to every browser.")
    return {"url": url, "key": key} if url and key else None


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def make_rewriter(src: Path, routes: dict, base: str):
    src_dir = posixpath.dirname(src.relative_to(ROOT).as_posix())

    def rewrite(url: str) -> str:
        if not url or url.startswith(("#", "http://", "https://", "mailto:", "data:")):
            return url
        path, _, frag = url.partition("#")
        rel = posixpath.normpath(posixpath.join(src_dir, path)).rstrip("/")
        frag = f"#{frag}" if frag else ""
        if rel in routes:
            return base + routes[rel] + frag
        if (ROOT / rel).is_file():
            if rel.endswith(".md"):
                return f"{REPO}/blob/main/{rel}{frag}"
            return base + rel + frag  # copied asset (image, data file)
        return f"{REPO}/tree/main/{rel}{frag}"
    return rewrite


SVG_IMG = re.compile(r'<p>\s*<img alt="([^"]*)" src="([^"]+/images/[^"/]+\.svg)"\s*/?>\s*</p>')


def _inline_diagrams(html_text: str, base: str) -> str:
    """Draw lesson diagrams inline so they use the page's fonts and theme colours."""
    def swap(m: re.Match) -> str:
        path = ROOT / m.group(2)[len(base):]
        if not path.is_file():
            return m.group(0)
        svg = path.read_text(encoding="utf-8")
        svg = re.sub(r'\swidth="\d+" height="\d+"', "", svg, count=1)
        return f'<figure class="dg">{svg}</figure>'
    return SVG_IMG.sub(swap, html_text)


H2_RE = re.compile(r'<h2 id="([^"]+)">(.*?)</h2>', re.S)


def _openers(html_text: str, day: str) -> str:
    """Section headings open like book chapters: a small "5.2" above a large centred title."""
    def swap(m: re.Match) -> str:
        hid, inner = m.groups()
        num = re.match(r"(\d+)\.\s*(.*)", inner, re.S)
        label, title = (f"{day}.{num.group(1)}", num.group(2)) if num else ("", inner)
        n = f'<span class="sec-n">{label}</span>' if label else ""
        return f'<h2 id="{hid}" class="opener">{n}{title}</h2>'
    return H2_RE.sub(swap, html_text)


def _render_job(job):
    rel, routes, base = job
    src = ROOT / rel
    r = render_markdown(src.read_text(encoding="utf-8"), make_rewriter(src, routes, base))
    r.html = _inline_diagrams(r.html, base)
    day = re.search(r"/(?:day|topic)-(\d+)", rel)
    if day:
        r.html = _openers(r.html, str(int(day.group(1))))
    return rel, r


class Site:
    def __init__(self, base: str):
        self.base = base if base.endswith("/") else base + "/"
        self.cfg = {"base": self.base, "url": SITE_URL, "repo": REPO, "v": "", "auth": auth_config(), "days": {}}
        self.weeks: list[dict] = []
        self.days: list[dict] = []
        self.topics: list[dict] = []  # DSA track
        self.routes: dict[str, str] = {}  # repo-relative source path -> site path
        self.search: list[dict] = []
        self.pages_written = 0
        self.xref = None

    # ---------- discovery ----------
    def discover(self) -> None:
        for wnum, wdir in enumerate(sorted(ROOT.glob("week-*")), 1):
            readme = (wdir / "README.md").read_text(encoding="utf-8")
            title = readme.splitlines()[0].lstrip("# ").strip()
            theme, blurb = WEEK_THEMES[wnum]
            week = {"num": wnum, "dir": wdir, "path": f"{wdir.name}/", "title": title, "short": f"Week {wnum}", "theme": theme, "blurb": blurb, "days": []}
            self.routes[f"{wdir.name}/README.md"] = week["path"]
            self.routes[f"{wdir.name}"] = week["path"]
            for ddir in sorted(wdir.glob("day-*")):
                lesson = (ddir / "lesson.md").read_text(encoding="utf-8")
                h1 = lesson.splitlines()[0].lstrip("# ").strip()
                num = int(re.match(r"day-(\d+)", ddir.name).group(1))
                day = {"num": num, "id": f"d{num:02d}", "dir": ddir, "week": week, "path": f"{wdir.name}/{ddir.name}/",
                       "title": h1.split(":", 1)[1].strip() if ":" in h1 else h1, "track": "course",
                       "label": "Days 29-30" if num == 29 else f"Day {num}"}
                day["project"], day["tags"] = PROJECTS[num]
                week["days"].append(day)
                self.days.append(day)
                rel = f"{wdir.name}/{ddir.name}"
                self.routes[f"{rel}/lesson.md"] = day["path"]
                self.routes[f"{rel}/practice.md"] = day["path"] + "practice/"
                self.routes[rel] = day["path"]
            self.weeks.append(week)
        self.discover_dsa()
        self.cfg["days"] = {d["id"]: self.base + d["path"] for d in self.days}
        self.routes.update({"README.md": "", "SETUP.md": "setup/", "HOW-TO-STUDY.md": "how-to-study/",
                            "GLOSSARY.md": "glossary/", "datasets/README.md": "datasets/", "datasets": "datasets/",
                            "start-here/lesson.md": "start/", "start-here": "start/"})

    def discover_dsa(self) -> None:
        """The DSA track: dsa/README.md is its index, dsa/topic-NN-*/ hold lesson.md and practice.md."""
        root = ROOT / "dsa"
        if not root.is_dir():
            return
        self.routes.update({"dsa/README.md": "dsa/", "dsa": "dsa/"})
        for tdir in sorted(root.glob("topic-*")):
            if not (tdir / "lesson.md").is_file():
                continue
            h1 = (tdir / "lesson.md").read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
            num = int(re.match(r"topic-(\d+)", tdir.name).group(1))
            topic = {"num": num, "id": f"a{num:02d}", "dir": tdir, "path": f"dsa/{tdir.name}/", "track": "dsa",
                     "title": h1.split(":", 1)[1].strip() if ":" in h1 else h1, "label": f"Topic {num}"}
            self.topics.append(topic)
            rel = f"dsa/{tdir.name}"
            self.routes[f"{rel}/lesson.md"] = topic["path"]
            self.routes[f"{rel}/practice.md"] = topic["path"] + "practice/"
            self.routes[rel] = topic["path"]

    # ---------- output ----------
    def write(self, path: str, title: str, description: str, body: str, **kw) -> None:
        target = OUT / path / "index.html" if not path.endswith(".html") else OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(T.layout(site=self.cfg, title=title, description=description, path="/" + path.removesuffix("index.html"), body=body, **kw), encoding="utf-8")
        self.pages_written += 1

    def render(self, rel: str, link_terms: bool = True, own_lesson: str = ""):
        """The rendered page, with glossary terms turned into hover explanations."""
        r = self.rendered[rel]
        html_text = self.xref.link(r.html, rel, self.routes.get(rel, "")) if self.xref else r.html
        if not link_terms:
            return replace(r, html=html_text)
        return replace(r, html=self.glossary.link(html_text, self.base, exclude_src=own_lesson))

    def render_all(self) -> None:
        """Render every Markdown file once, in parallel (highlighting is CPU-heavy)."""
        rels = [f"{d['dir'].relative_to(ROOT).as_posix()}/{k}.md" for d in self.days + self.topics for k in ("lesson", "practice")]
        rels += ["dsa/README.md"] if self.topics else []
        rels += [f"{w['dir'].name}/README.md" for w in self.weeks]
        rels += ["SETUP.md", "HOW-TO-STUDY.md", "datasets/README.md", "GLOSSARY.md"]
        rels += ["start-here/lesson.md"] if (ROOT / "start-here" / "lesson.md").is_file() else []
        jobs = [(r, self.routes, self.base) for r in rels]
        with ProcessPoolExecutor() as pool:
            self.rendered = dict(pool.map(_render_job, jobs, chunksize=4))

    def add_search(self, title: str, url: str, kind: str, rendered=None, extra: str = "") -> None:
        self.search.append({"t": title, "u": url, "k": kind, "x": extra})
        if rendered:
            for hid, text in rendered.toc:
                self.search.append({"t": text, "u": f"{url}#{hid}", "k": "Section", "x": title})

    # ---------- page builders ----------
    def build_days(self) -> int:
        return self.build_track(self.days, "Lesson", "of a free 30-day Python course for future AI engineers")

    def build_topics(self) -> int:
        return self.build_track(self.topics, "DSA", "of a free DSA interview track in Python")

    def build_track(self, units: list[dict], search_kind: str, blurb: str) -> int:
        """Lesson and practice pages for one track, chained by Previous and Next."""
        order = []
        for d in units:
            order.append((f"{d['label']}: {d['title']}", d["path"], d, "lesson"))
            order.append((f"{d['label']} practice", d["path"] + "practice/", d, "practice"))
        runnable = 0
        # The kind is stored, not guessed from the URL: Day 28's folder name itself ends in "practice".
        for i, (_, path, d, kind) in enumerate(order):
            rel = d["dir"].relative_to(ROOT).as_posix() + f"/{kind}.md"
            r = self.render(rel, own_lesson=rel if kind == "lesson" else "")
            runnable += r.runnable
            prev = order[i - 1][:2] if i else None
            nxt = order[i + 1][:2] if i + 1 < len(order) else None
            label = d["label"]
            title = f"{label}: {d['title']}" if kind == "lesson" else f"{label} Practice: {d['title']}"
            desc = self.description(rel, f"{label} {blurb}: {d['title']}.")
            body, extra = T.day_page(site=self.cfg, day=d, kind=kind, rendered=r, prev=prev, nxt=nxt)
            attrs = f' data-day="{d["id"]}" data-kind="{kind}" data-track="{d["track"]}" data-cwd="{d["path"]}my-code"'
            self.write(path, f"{title} | Learning Python", desc, body, page=kind, attrs=attrs, runner=True, extra=extra)
            kind_name = ("Lesson" if kind == "lesson" else "Practice") if d["track"] == "course" else f"{search_kind} {kind}"
            self.add_search(title, self.base + path, kind_name, r)
        return runnable

    def build_dsa_index(self) -> None:
        if not self.topics:
            return
        r = self.render("dsa/README.md")
        body = T.dsa_page(site=self.cfg, topics=self.topics, rendered=r)
        desc = self.description("dsa/README.md", "Data structures and algorithms for coding interviews, taught in Python with pictures.")
        self.write("dsa/", "DSA for Coding Interviews, in Python | Learning Python", desc, body, page="dsa", attrs=' data-track="dsa"')
        self.add_search("Data Structures and Algorithms", self.base + "dsa/", "DSA", r)

    def description(self, rel: str, fallback: str) -> str:
        """First real paragraph of the file, cut to about 155 characters."""
        for block in (ROOT / rel).read_text(encoding="utf-8").split("\n\n")[1:4]:
            text = re.sub(r"[`*_\[\]]|\(.*?\)", "", block.strip())
            if text and not text.startswith(("#", "|", "-", "<", ">")):
                return text if len(text) <= 155 else text[:152].rsplit(" ", 1)[0] + "..."
        return fallback

    def build_weeks(self) -> None:
        for w in self.weeks:
            rel = f"{w['dir'].name}/README.md"
            r = self.render(rel)
            body = T.week_page(site=self.cfg, week=w, rendered=r)
            self.write(w["path"], f"{w['title']} | Learning Python", self.description(rel, w["blurb"]), body, page="week")
            self.add_search(w["title"], self.base + w["path"], "Week")

    def build_simple(self) -> None:
        pages = [("start-here/lesson.md", "start/", "Start here", "Guide")] if (ROOT / "start-here" / "lesson.md").is_file() else []
        pages += [("SETUP.md", "setup/", "Setup", "Guide"), ("HOW-TO-STUDY.md", "how-to-study/", "How to study", "Guide"),
                 ("datasets/README.md", "datasets/", "Datasets", "Reference")]
        for rel, path, crumb, kind in pages:
            r = self.render(rel)
            self.write(path, f"{r.title} | Learning Python", self.description(rel, r.title), T.simple_page(site=self.cfg, rendered=r, crumb=crumb), page="doc", runner=bool(r.runnable))
            self.add_search(r.title, self.base + path, kind, r)

    def build_glossary(self) -> int:
        r = self.render("GLOSSARY.md", link_terms=False)
        count = 0

        def row(m: re.Match) -> str:
            nonlocal count
            cell = re.sub(r"<[^>]+>", "", m.group(2))
            term = html.unescape(cell).strip()
            count += 1
            self.search.append({"t": term, "u": f"{self.base}glossary/#t-{slug(term)}", "k": "Term", "x": ""})
            return f'<tr id="t-{slug(term)}">{m.group(1)}{m.group(2)}'

        r.html = re.sub(r"<tr>(\s*<td[^>]*>)(.*?)</td>", lambda m: row(m) + "</td>", r.html, flags=re.S)
        filt = f'<div class="gl-filter"><input type="search" placeholder="Filter {count} terms" aria-label="Filter glossary terms" data-gl-filter><span class="mono muted" data-gl-count></span></div>'
        body = T.simple_page(site=self.cfg, rendered=r, crumb="Glossary", extra_top=filt, lead="Every term from the course in plain English. In the lessons, words with a dotted underline show their meaning from this page when you hover or tap them.")
        self.write("glossary/", f"Python Glossary: {count} Terms Explained | Learning Python", f"Every Python, data and machine learning term from the 30-day course, {count} in all, each with a plain definition and an example.", body, page="glossary")
        return count

    def build_home(self, stats: dict) -> None:
        from pygments import highlight
        from pygments.formatters import HtmlFormatter
        from pygments.lexers import PythonLexer
        sample = (highlight(HERO_CODE, PythonLexer(), HtmlFormatter(nowrap=True)), HERO_CODE)
        body = T.home(site=self.cfg, weeks=self.weeks, stats=stats, sample_code=sample, topics=self.topics)
        self.write("", "Learn Python in 30 Days: Free Course for AI Engineers", f"A free 30-day Python course with written lessons, {stats['exercises']} hint-only exercises and Python that runs in your browser, from basics to pandas, scikit-learn and FastAPI.", body, page="home")

    def build_extra(self) -> None:
        self.write("playground/", "Python Playground: Run Python in Your Browser | Learning Python", "Write and run Python in your browser with NumPy, pandas, Matplotlib and scikit-learn. No install needed. Course datasets included.", T.playground(site=self.cfg), page="playground", attrs=' data-cwd=""', runner=True)
        self.search.append({"t": "Playground", "u": self.base + "playground/", "k": "Tool", "x": "Run any Python"})
        units = {u["id"]: {"label": u["label"], "title": u["title"], "path": u["path"]} for u in self.days + self.topics}
        self.write("login/", "Sign in | Learning Python", "Sign in or create an account to save your progress and join the People board.", T.login_page(site=self.cfg), page="login")
        self.write("people/", "People board | Learning Python", "Everyone taking the course, how far they have got, and where they are now.", T.people_page(site=self.cfg, units=units), page="people")
        self.search.append({"t": "People board", "u": self.base + "people/", "k": "Tool", "x": "Everyone's progress"})
        self.search.append({"t": "Sign in", "u": self.base + "login/", "k": "Tool", "x": "Your account"})
        nf = f'<section class="page-hd wrap nf"><span class="ch-num">404</span><h1>This page does not exist.</h1><p class="lead">The link may be old, or the address has a typo.</p><div class="cta-row"><a class="btn btn-pri" href="{self.base}">Go to the course</a><button class="btn btn-sec" type="button" data-search-open>Search</button></div></section>'
        self.write("404.html", "Page not found | Learning Python", "This page does not exist.", nf, page="nf")

    # ---------- assets ----------
    def copy_assets(self) -> dict:
        data_files = {}
        for src in ROOT.rglob("*"):
            rel = src.relative_to(ROOT).as_posix()
            if not src.is_file() or rel.startswith((".", "_site", "site_builder", "docs/")) or "/." in rel:
                continue
            if src.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg", ".gif"} or src.suffix.lower() in DATA_EXT and rel != "requirements-site.txt":
                dest = OUT / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dest)
                if src.suffix.lower() in DATA_EXT:
                    data_files[rel] = src.stat().st_size
        out_assets = OUT / "assets"
        shutil.copytree(ASSETS, out_assets, dirs_exist_ok=True)
        digest = hashlib.sha1(b"".join(p.read_bytes() for p in sorted(ASSETS.rglob("*")) if p.is_file())).hexdigest()[:8]
        self.cfg["v"] = digest
        return data_files

    def pyref(self) -> dict:
        """Hover help for code: built-ins, methods, keywords, operators, modules and errors.
        Each "where" (a day or topic folder glob) becomes a link and a label such as "Day 5"."""
        try:
            from . import pyref as P
        except ImportError:
            return {}
        units = {d["dir"].name: (d["label"], self.base + d["path"]) for d in self.days}
        units.update({t["dir"].name: (f"DSA {t['label']}", self.base + t["path"]) for t in self.topics})

        def where(glob: str) -> list:
            if not glob:
                return []
            for name, (label, url) in units.items():
                if fnmatch.fnmatch(name, glob):
                    return [label, url]
            return []

        out = {"b": {}, "m": {}, "mod": {}, "k": {}, "o": {}, "e": {}, "i": {}}
        for k, (m, e, w) in getattr(P, "IMPORTED", {}).items():
            out["i"][k] = [m, e, *where(w)]
        for k, (m, e, w) in P.BUILTINS.items():
            out["b"][k] = [m, e, *where(w)]
        for k, senses in P.METHODS.items():
            out["m"][k] = [[kind, m, e, *where(w)] for kind, m, e, w in senses]
        for k, (m, e, w) in P.MODULES.items():
            out["mod"][k] = [m, e, *where(w)]
        for k, (m, e, w) in P.KEYWORDS.items():
            out["k"][k] = [m, e, *where(w)]
        for k, (m, e, w) in P.OPERATORS.items():
            out["o"][k] = [m, e, *where(w)]
        for k, (m, fix, e, w) in P.ERRORS.items():
            out["e"][k] = [m, fix, e, *where(w)]
        return out

    def build(self) -> None:
        t0 = time.perf_counter()
        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir()
        self.discover()
        self.glossary = Glossary(ROOT / "GLOSSARY.md", lambda src: self.base + self.routes[src] if src in self.routes else None)
        data_files = self.copy_assets()
        self.render_all()
        self.xref = Xref(self.base, self.days, self.topics, self.rendered, self.routes)
        (OUT / "assets" / "data-files.json").write_text(json.dumps(data_files, separators=(",", ":")), encoding="utf-8")
        runnable = self.build_days()
        runnable_dsa = self.build_topics()
        self.build_dsa_index()
        self.build_weeks()
        self.build_simple()
        terms = self.build_glossary()
        exercises = sum(len(re.findall(r"^### Exercise", (d["dir"] / "practice.md").read_text(encoding="utf-8"), re.M)) for d in self.days)
        self.build_home({"exercises": exercises, "runnable": runnable, "terms": terms})
        self.build_extra()
        (OUT / "assets" / "previews.json").write_text(json.dumps(self.xref.previews, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        (OUT / "assets" / "pyref.json").write_text(json.dumps(self.pyref(), separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        (OUT / "assets" / "terms.json").write_text(json.dumps(self.glossary.terms, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        (OUT / "assets" / "search.json").write_text(json.dumps(self.search, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        urls = [""] + [w["path"] for w in self.weeks] + [p for d in self.days for p in (d["path"], d["path"] + "practice/")] + ["start/", "setup/", "how-to-study/", "glossary/", "datasets/", "playground/"]
        if self.topics:
            urls += ["dsa/"] + [p for t in self.topics for p in (t["path"], t["path"] + "practice/")]
        sitemap = "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls)
        (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap}</urlset>', encoding="utf-8")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: {self.base}login/\nDisallow: {self.base}people/\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
        ms = (time.perf_counter() - t0) * 1000
        print(f"Built {self.pages_written} pages, {runnable} runnable examples (+{runnable_dsa} in {len(self.topics)} DSA topics), {terms} terms, {len(self.search)} search entries in {ms:.0f} ms -> {OUT.name}/")


def check(base: str) -> int:
    """Fail if any internal link, image or anchor in _site points nowhere."""
    t0 = time.perf_counter()
    pages = list(OUT.rglob("*.html"))
    ids = {}
    for page in pages:
        ids[page] = set(re.findall(r'\sid="([^"]+)"', page.read_text(encoding="utf-8")))
    bad = []
    for page in pages:
        tags = re.findall(r"<(?:a|img|link|script)\s[^>]*>", page.read_text(encoding="utf-8"))
        for url in (u for tag in tags for u in re.findall(r'\s(?:href|src)="([^"]+)"', tag)):
            url = html.unescape(url)
            if url.startswith("#"):
                if url[1:] and url[1:] not in ids[page]:
                    bad.append((page, url))
                continue
            if not url.startswith(base) or url.startswith("//"):
                continue
            path, _, frag = url[len(base):].split("?")[0].partition("#")
            target = OUT / path
            if target.is_dir() or path == "" or path.endswith("/"):
                target = target / "index.html"
            if not target.is_file():
                bad.append((page, url))
            elif frag and target.suffix == ".html" and frag not in ids.get(target, set()):
                bad.append((page, url))
    for page, url in bad[:40]:
        print(f"BROKEN {page.relative_to(OUT).as_posix()} -> {url}")
    print(f"Checked {len(pages)} pages in {(time.perf_counter() - t0) * 1000:.0f} ms: {len(bad)} broken links")
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("build", "check"):
        print(__doc__)
        return 1
    base = "/Learning-Python/"
    if "--base" in argv:
        base = argv[argv.index("--base") + 1]
    if argv[0] == "check":
        return check(base)
    Site(base).build()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
