"""Convert one course Markdown file into HTML.

Handles fenced code (with Run/Copy/Edit controls for Python), <details> blocks
with Markdown inside, tables, heading ids, and link rewriting.
"""
from __future__ import annotations

import html
import re
import textwrap
import warnings
from dataclasses import dataclass, field

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

FENCE_RE = re.compile(r"^(?P<indent>[ \t]*)```(?P<lang>[\w+-]*)[ \t]*\n(?P<body>.*?)\n(?P=indent)```[ \t]*$", re.S | re.M)
DETAILS_RE = re.compile(r"<details>\s*<summary>(?P<summary>.*?)</summary>(?P<body>.*?)</details>", re.S)
TOKEN_RE = re.compile(r"(?:<p>)?LPZQ(?P<kind>[CD])(?P<num>\d+)QZPL(?:</p>)?")  # letters only: Markdown keeps them

# Modules that cannot run in the browser: these blocks get "Run on your computer".
LOCAL_ONLY = re.compile(r"^\s*(?:from|import)\s+(fastapi|uvicorn|starlette|dotenv|subprocess)\b", re.M)
FORMATTER = HtmlFormatter(nowrap=True)
_LEXERS: dict = {}
_INNER_MD = markdown.Markdown(extensions=["tables", "sane_lists"])  # reused: building a parser is slow
_PAGE_MD = markdown.Markdown(extensions=["tables", "sane_lists", "toc"], extension_configs={"toc": {"toc_depth": "2-3"}})


def _lexer(lang: str):
    if lang not in _LEXERS:
        try:
            _LEXERS[lang] = get_lexer_by_name(lang) if lang else None
        except ClassNotFound:
            _LEXERS[lang] = None
    return _LEXERS[lang]


def _md(engine: markdown.Markdown, text: str) -> str:
    return engine.reset().convert(text)


@dataclass
class Rendered:
    html: str
    toc: list[tuple[str, str]] = field(default_factory=list)  # (id, text) for h2 headings
    title: str = ""
    runnable: int = 0


def _is_tree(code: str) -> bool:
    """True for a folder layout: it starts with a folder name and lists at least one more folder."""
    lines = [ln.rstrip() for ln in code.splitlines() if ln.strip()]
    return bool(lines) and lines[0].endswith("/") and any(ln.endswith("/") for ln in lines[1:])


CMD_RE = re.compile(
    r"^(?:(?:Windows|macOS|Linux)[^:\n]*:\s+)?"
    r"(?:\.venv[\\/]|(?:pip3?|python3?|py|source|cd|git|uvicorn|pytest|mkdir|deactivate|curl|code|ls|dir)(?:\s|$))",
    re.I,
)


def _is_commands(code: str) -> bool:
    """True when every line is a terminal command or a # comment (not output or an error message)."""
    lines = [ln.strip() for ln in code.splitlines() if ln.strip()]
    cmds = [ln for ln in lines if not ln.startswith("#")]
    return bool(cmds) and all(CMD_RE.match(ln) and " : " not in ln for ln in cmds)


def _code_html(lang: str, code: str) -> tuple[str, bool]:
    """Return the HTML for one fenced block and whether it got a Run button."""
    lang = lang.lower()
    lexer = _lexer(lang)
    body = highlight(code, lexer, FORMATTER) if lexer else html.escape(code)
    if lang != "python":
        kind = "out" if not lang or lang == "text" else "plain"
        label = {"powershell": "PowerShell", "json": "JSON", "markdown": "Markdown"}.get(lang, "")
        if kind == "out" and _is_tree(code):
            # A folder layout is something to read and copy, not program output: show it in the code panel.
            kind, label = "plain tree", "Folders"
            body = re.sub(r"(&lt;-.*)$", r'<span class="tree-note">\1</span>', body, flags=re.M)
        elif kind == "out" and _is_commands(code):
            # Commands to type in a terminal: same code panel, with comment lines dimmed.
            kind, label = "plain", "Terminal"
            body = re.sub(r"^(\s*#.*)$", r'<span class="tree-note">\1</span>', body, flags=re.M)
        bar = f'<div class="code-bar"><span class="lang">{label}</span><button class="cb copy" type="button">Copy</button></div>' if label else ""
        return f'<div class="code {kind}">{bar}<pre><code>{body}</code></pre></div>', False

    # One span per line (Pygments closes its spans at each line end), so the page can
    # highlight a line: hovering output shows the line that printed it, and the reverse.
    body = "\n".join(f'<span class="ln" data-l="{i}">{line}</span>' for i, line in enumerate(body.rstrip("\n").split("\n"), 1))
    reason = ""
    if LOCAL_ONLY.search(code):
        reason = "local"
    else:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                compile(code, "<lesson>", "exec")
        except SyntaxError:
            reason = "summary"
    runnable = not reason
    needs_input = "input(" in code
    buttons = '<button class="cb copy" type="button">Copy</button>'
    if runnable:
        buttons += '<button class="cb edit" type="button">Edit</button><button class="cb run" type="button">Run</button>'
    elif reason == "local":
        buttons += '<span class="cb-note">Run on your computer (Day 12 setup)</span>'
    attrs = f' data-input="1"' if needs_input and runnable else ""
    src = f'<textarea class="src" hidden spellcheck="false">{html.escape(code)}</textarea>' if runnable else ""
    return (
        f'<div class="code py{" runnable" if runnable else ""}"{attrs}>'
        f'<div class="code-bar"><span class="lang">Python</span>{buttons}</div>'
        f"<pre><code>{body}</code></pre>{src}</div>",
        runnable,
    )


def render_markdown(text: str, rewrite_url) -> Rendered:
    """Render course Markdown. rewrite_url(url) -> new url for relative links."""
    stash: dict[str, str] = {}
    runnable = 0

    def stash_put(kind: str, value: str) -> str:
        key = f"{kind}{len(stash)}"
        stash[key] = value
        return f"LPZQ{key}QZPL"

    def fence(m: re.Match) -> str:
        nonlocal runnable
        indent = m.group("indent")
        code = textwrap.dedent("\n".join(line[len(indent):] if line.startswith(indent) else line for line in m.group("body").split("\n")))
        block, ran = _code_html(m.group("lang"), code)
        runnable += ran
        return f"{indent}{stash_put('C', block)}"

    text = FENCE_RE.sub(fence, text)

    def details(m: re.Match) -> str:
        inner = _md(_INNER_MD, textwrap.dedent(m.group("body")).strip())
        summary = _md(_INNER_MD, m.group("summary").strip()).removeprefix("<p>").removesuffix("</p>")
        return "\n\n" + stash_put("D", f"<details><summary>{summary}</summary><div class=\"dt\">{inner}</div></details>") + "\n\n"

    text = DETAILS_RE.sub(details, text)

    md = _PAGE_MD
    out = _md(md, text)

    def unstash(m: re.Match) -> str:
        value = stash[m.group("kind") + m.group("num")]
        return TOKEN_RE.sub(unstash, value)  # details may contain code blocks

    out = TOKEN_RE.sub(unstash, out)

    def link(m: re.Match) -> str:
        attr, url = m.group(1), html.unescape(m.group(2))
        return f'{attr}="{html.escape(rewrite_url(url), quote=True)}"'

    # Only real <a>/<img> tags: text inside code is escaped (&lt;a ...) and must stay untouched.
    out = re.sub(r"<(?:a|img)\s[^>]*>", lambda tag: re.sub(r'\b(href|src)="([^"]*)"', link, tag.group(0)), out)
    out = re.sub(r"<table>", '<div class="tbl"><table>', out).replace("</table>", "</table></div>")
    # Key Terms tables get colour-coded rows, like the tags on the home page.
    out = re.sub(r'<div class="tbl">(<table>\s*<thead>\s*<tr>\s*<th>Term</th>)', r'<div class="tbl terms">\1', out)
    # Common Errors tables: wrong code red, the error orange, the fix green.
    out = re.sub(r'<div class="tbl">(<table>\s*<thead>\s*<tr>\s*<th>Code</th>\s*<th>Error</th>)', r'<div class="tbl errs">\1', out)
    # Task lists ("- [ ] ...") become tick boxes, like Notion to-dos.
    def _box(mark: str) -> str:
        return f'<input type="checkbox" class="todo-box" aria-label="Mark as done"{" checked" if mark.strip() else ""}>'
    out = re.sub(r"<li>\[([ xX])\]\s*", lambda m: f'<li class="todo">{_box(m.group(1))} ', out)
    out = re.sub(r"<li>(\s*<p>)\[([ xX])\]\s*", lambda m: f'<li class="todo">{m.group(1)}{_box(m.group(2))} ', out)

    title = ""
    toc: list[tuple[str, str]] = []
    for token in md.toc_tokens:
        if token["level"] == 1 and not title:
            title = html.unescape(token["name"])
            toc.extend((c["id"], html.unescape(c["name"])) for c in token["children"] if c["level"] == 2)
        elif token["level"] == 2:
            toc.append((token["id"], html.unescape(token["name"])))
    if not title:
        # The table of contents only covers h2-h3, so read the page title from the <h1> itself.
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", out, re.S)
        title = html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else ""
    # Drop the page's own <h1>; the template shows the title.
    out = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", out, count=1, flags=re.S)
    return Rendered(out, toc, title, runnable)
