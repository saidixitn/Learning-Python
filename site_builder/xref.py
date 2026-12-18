"""Cross-references and hover previews.

Plain mentions such as "Day 7", "Topic 3", "Section 5", "Day 9, Section 4" or
"Section 2 of Topic 8" in page text become links, and assets/previews.json holds a short
preview of every page and section (title and first paragraph). app.js-side code (explain.js)
shows that preview when the reader hovers any link to a course page, so they can see what
a reference is about without leaving the page.
"""
from __future__ import annotations

import html
import re

SKIP_TAGS = {"pre", "code", "a", "h1", "h2", "h3", "h4", "h5", "h6", "summary", "button", "textarea",
             "svg", "figure", "script", "style", "kbd", "label", "select", "dt", "strong", "b"}
VOID = {"br", "img", "hr", "input", "wbr", "meta", "link", "source", "col"}
UNIT = r"(Day|Topic)\s(\d{1,2})"
REF = re.compile(
    rf"\b{UNIT},?\s(?:Section|section)\s(\d{{1,2}})\b"          # Day 9, Section 4
    rf"|\b(?:Section|section)\s(\d{{1,2}})\sof\s{UNIT}\b"         # Section 2 of Topic 8
    rf"|\b{UNIT}(?![\d-]|\s(?:to|and|-|–)\s\d)\b"                 # Day 7 (not "Day 8 to 14")
    r"|\b(?:Section|section)\s(\d{1,2})\b"                        # Section 5 (this lesson)
)
TAG = re.compile(r"<[^>]+>")


def _text(fragment: str, limit: int = 230) -> str:
    text = html.unescape(TAG.sub("", fragment))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rsplit(" ", 1)[0] + "…"


class Xref:
    def __init__(self, base: str, days: list[dict], topics: list[dict], rendered: dict, routes: dict):
        self.base = base
        self.unit_url: dict[tuple[str, int], str] = {}
        self.unit_rel: dict[tuple[str, int], str] = {}
        for d in days:
            rel = d["dir"].relative_to(d["dir"].parents[1]).as_posix() + "/lesson.md"
            for n in ((29, 30) if d["num"] == 29 else (d["num"],)):
                self.unit_url[("Day", n)] = base + d["path"]
                self.unit_rel[("Day", n)] = rel
        for t in topics:
            self.unit_url[("Topic", t["num"])] = base + t["path"]
            self.unit_rel[("Topic", t["num"])] = f"dsa/{t['dir'].name}/lesson.md"
        # Section number -> heading id, per lesson file ("## 5. Title" -> "5-title").
        self.sections: dict[str, dict[int, str]] = {}
        for rel, r in rendered.items():
            secs = {}
            for hid, text in r.toc:
                m = re.match(r"(\d+)\.", text)
                if m:
                    secs.setdefault(int(m.group(1)), hid)
            self.sections[rel] = secs
        self.previews = self._previews(rendered, routes)

    # ---------- previews ----------
    def _previews(self, rendered: dict, routes: dict) -> dict:
        out = {}
        for rel, r in rendered.items():
            if rel not in routes:
                continue
            body = r.html
            first = re.search(r"<p>(.*?)</p>", body, re.S)
            sec = {}
            for m in re.finditer(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>(.*?)(?=<h2 |\Z)', body, re.S):
                hid, head, rest = m.groups()
                head = re.sub(r'<span class="sec-n">[^<]*</span>', "", head)
                p = re.search(r"<p>(.*?)</p>", rest, re.S)
                sec[hid] = [_text(head, 90), _text(p.group(1)) if p else ""]
            title = r.title or self._h1(rel)
            if rel.endswith("practice.md") and "practice" not in title.lower():
                title = "Practice: " + title
            out[self.base + routes[rel]] = {"t": title, "s": _text(first.group(1)) if first else "", "h": sec}
        return out

    @staticmethod
    def _h1(rel: str) -> str:
        from pathlib import Path
        path = Path(__file__).resolve().parent.parent / rel
        try:
            first = path.read_text(encoding="utf-8").split("\n", 1)[0]
        except OSError:
            return ""
        return re.sub(r"[`*]", "", first.lstrip("# ").strip())

    # ---------- links ----------
    def link(self, html_text: str, page_rel: str, page_url: str) -> str:
        """page_rel: this page's Markdown file. "Section N" alone means a section of this page's
        lesson (on a practice page, the lesson next to it)."""
        own_lesson = re.sub(r"practice\.md$", "lesson.md", page_rel)
        own_url = self.base + page_url

        def unit_href(kind: str, n: int, sec: int | None = None) -> str | None:
            url = self.unit_url.get((kind, n))
            if not url:
                return None
            if sec is None:
                return None if url == own_url else url
            hid = self.sections.get(self.unit_rel[(kind, n)], {}).get(sec)
            return f"{url}#{hid}" if hid else url

        def sub(m: re.Match) -> str:
            g = m.groups()
            href = None
            if g[0]:                      # Day 9, Section 4
                href = unit_href(g[0], int(g[1]), int(g[2]))
            elif g[3]:                    # Section 2 of Topic 8
                href = unit_href(g[4], int(g[5]), int(g[3]))
            elif g[6]:                    # Day 7
                href = unit_href(g[6], int(g[7]))
            elif g[8]:                    # Section 5
                hid = self.sections.get(own_lesson, {}).get(int(g[8]))
                if hid:
                    href = (own_url if own_lesson == page_rel else self.unit_url_for(own_lesson)) + "#" + hid
            if not href:
                return m.group(0)
            return f'<a class="xref" href="{href}">{m.group(0)}</a>'

        out, stack = [], []
        for tok in re.split(r"(<[^>]+>)", html_text):
            if tok.startswith("<"):
                name = re.match(r"</?\s*([a-zA-Z0-9]+)", tok)
                tag = name.group(1).lower() if name else ""
                if tag in SKIP_TAGS and tag not in VOID and not tok.endswith("/>"):
                    if tok.startswith("</"):
                        if tag in stack:
                            while stack and stack.pop() != tag:
                                pass
                    else:
                        stack.append(tag)
                out.append(tok)
            elif stack or not tok.strip():
                out.append(tok)
            else:
                out.append(REF.sub(sub, tok))
        return "".join(out)

    def unit_url_for(self, lesson_rel: str) -> str:
        for key, rel in self.unit_rel.items():
            if rel == lesson_rel:
                return self.unit_url[key]
        return ""
