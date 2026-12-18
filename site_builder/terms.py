"""Hover explanations: link glossary terms in lesson text to a short definition.

GLOSSARY.md is a table: | **Term** | Meaning | Example | [Day N](path/lesson.md) |.
On every lesson, practice and guide page, the first mention of each term (outside code
blocks, headings, tables, links and bold definitions) becomes
    <a class="term" href="/glossary/#t-slug" data-term="slug">word</a>
and app.js shows the meaning from assets/terms.json when the reader hovers or taps it.
A lesson does not link the terms it teaches itself: it defines them right there in bold.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROW = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|(.*?)\|(.*?)\|(.*?)\|\s*$")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
# Ordinary English words that are also glossary terms: linking them in normal prose would
# mostly be wrong ("copy the file", "the size of"). They stay in the glossary.
STOP = {
    "bin", "block", "bug", "call", "copy", "file", "fold", "host", "hue", "item", "key", "label", "line",
    "list", "loop", "mean", "mode", "order", "path", "port", "print", "push", "range", "return", "seed",
    "set", "size", "test", "tick", "type", "value", "input", "output", "element", "axis", "axes", "row",
    "column", "name", "object", "step", "state", "result", "record", "field", "node", "edge", "level",
    "case", "data", "table", "view", "shape", "scale", "target", "feature", "model", "fit", "score",
    "error", "warning", "note", "check", "match", "split", "join", "slice", "index", "count", "sum",
    "activate", "alpha", "alias", "baseline", "branch", "break", "catch", "caveat", "channel", "client",
    "continue", "crash", "difference", "embedding", "exhausted", "figure", "finding", "fitting", "flatten",
    "header", "identity", "inference", "intersection", "legend", "marker", "merge", "parse", "pattern",
    "permutation", "persistence", "precision", "program", "property", "recall", "reference", "remote",
    "request", "response", "sample", "segment", "sequence", "session", "streaming", "theme", "union",
    "training", "condition", "comment", "constant", "literal", "scope", "stack", "series", "pipeline",
}
SKIP_TAGS = {"pre", "code", "a", "h1", "h2", "h3", "h4", "h5", "h6", "table", "summary", "strong", "b",
             "button", "textarea", "svg", "figure", "script", "style", "kbd", "label", "select", "dt"}
VOID = {"br", "img", "hr", "input", "wbr", "meta", "link", "source", "col"}
MAX_PER_PAGE = 60


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


class Glossary:
    def __init__(self, path: Path, url_for):
        """url_for(md_link) -> site URL of the lesson the term is first taught in (or None)."""
        self.terms: dict[str, dict] = {}       # slug -> {t, m, e, d, u}
        self.source: dict[str, str] = {}       # slug -> repo path of the lesson that teaches it
        text_alias: dict[str, str] = {}        # lowercase phrase -> slug
        code_alias: dict[str, str] = {}        # exact inline code -> slug
        for line in path.read_text(encoding="utf-8").splitlines():
            m = ROW.match(line)
            if not m:
                continue
            raw, meaning, example, taught = (x.strip() for x in m.groups())
            plain = raw.replace("`", "")
            s = slug(plain)
            link = LINK.search(taught)
            day, src = (link.group(1), link.group(2)) if link else (taught, "")
            self.terms[s] = {"t": plain, "m": meaning, "e": example.strip("`") if example.count("`") == 2 and example.startswith("`") and example.endswith("`") else example,
                             "d": day, "u": url_for(src) if src else None}
            self.source[s] = src
            for alias, is_code in self._aliases(raw):
                if is_code:
                    code_alias.setdefault(alias, s)
                elif alias.lower() not in STOP and len(alias) >= 3 and '"' not in alias:
                    text_alias.setdefault(alias.lower(), s)
        self.code_alias = code_alias
        self.text_alias = text_alias
        words = sorted(text_alias, key=len, reverse=True)
        # Longest phrases first, so "list comprehension" wins over "list"; optional plural ending.
        self.text_re = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in words) + r")(?:e?s)?(?![\w-])", re.I) if words else None

    @staticmethod
    def _aliases(raw: str):
        """'Boolean (`bool`)' -> ('Boolean', text), ('bool', code); '`*args`' -> ('*args', code)."""
        out = []
        main, _, extra = raw.partition(" (")
        parts = [main] + ([extra.rstrip(")")] if extra else [])
        if "," in main and not extra:  # "Constant time, O(1)"
            parts = [main.split(",")[0]]
        for p in parts:
            p = p.strip()
            if not p:
                continue
            if p.startswith("`") and p.endswith("`") and p.count("`") == 2:
                out.append((p[1:-1], True))
            elif "`" in p:
                continue  # mixed, such as "`else` clause": the HTML splits it, so skip it
            elif re.fullmatch(r"[\w.]+\(\)", p):
                out.append((p, True))  # enumerate()
            else:
                out.append((p, False))
        return out

    def link(self, html_text: str, base: str, exclude_src: str = "") -> str:
        """Wrap the first mention of each term on the page. exclude_src: this page's lesson.md path."""
        if not self.terms:
            return html_text
        href = base + "glossary/#t-"
        used: set[str] = set()
        out: list[str] = []
        stack: list[str] = []
        tokens = re.split(r"(<[^>]+>)", html_text)
        i = 0

        def allowed(s: str) -> bool:
            return s not in used and len(used) < MAX_PER_PAGE and (not exclude_src or self.source.get(s) != exclude_src)

        def wrap(s: str, inner: str) -> str:
            used.add(s)
            return f'<a class="term" href="{href}{s}" data-term="{s}">{inner}</a>'

        def text_sub(m: re.Match) -> str:
            word = m.group(0)
            s = self.text_alias.get(m.group(1).lower())
            if not s or not allowed(s):
                return word
            # Acronyms only match in capitals: "API", not "api" inside a sentence.
            if m.group(1).isupper() is False and self.terms[s]["t"].isupper():
                return word
            return wrap(s, word)

        while i < len(tokens):
            tok = tokens[i]
            if tok.startswith("<"):
                name = re.match(r"</?\s*([a-zA-Z0-9]+)", tok)
                tag = name.group(1).lower() if name else ""
                closing = tok.startswith("</")
                # Inline code that is exactly a code term: <code>enumerate()</code>.
                if tag == "code" and not closing and not stack and i + 2 < len(tokens) and tokens[i + 2].lower() == "</code>":
                    inner = html.unescape(tokens[i + 1])
                    s = self.code_alias.get(inner)
                    if s and allowed(s):
                        out.append(wrap(s, tok + tokens[i + 1] + tokens[i + 2]))
                        i += 3
                        continue
                if tag in SKIP_TAGS and tag not in VOID and not tok.endswith("/>"):
                    if closing:
                        if tag in stack:
                            while stack and stack.pop() != tag:
                                pass
                    else:
                        stack.append(tag)
                out.append(tok)
            elif stack or not tok.strip() or self.text_re is None:
                out.append(tok)
            else:
                out.append(self.text_re.sub(text_sub, tok))
            i += 1
        return "".join(out)
