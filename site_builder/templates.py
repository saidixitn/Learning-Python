"""HTML templates for every page type. Plain f-strings, no template engine."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from html import escape as e
from pathlib import Path

ART_DIR = Path(__file__).resolve().parent / "assets" / "art"


@lru_cache(maxsize=None)
def art(name: str) -> str:
    """Inline one ink illustration so it follows the page theme."""
    svg = (ART_DIR / f"{name}.svg").read_text(encoding="utf-8")
    return re.sub(r'\swidth="\d+" height="\d+"', "", svg, count=1)

ICON_LOGO = '<svg class="logo" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#1f6fd1"/><path d="M22 20 10 32l12 12M42 20l12 12-12 12M35.5 15l-7 34" fill="none" stroke="#fff" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
ICON_SUN = '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_MENU = '<svg class="i-menu" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><svg class="i-close" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_LIST = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>'
ICON_PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_INFO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5 18.5 12 8 18.5Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
ICON_TABLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10" stroke="currentColor" stroke-width="1.7"/></svg>'
ICON_TEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 18 8.5 6 13 18M5.6 14h5.8M15 12.5c.6-1 1.6-1.5 2.8-1.5 1.7 0 2.7 1 2.7 2.7V18m0-3.2c-.9-.6-1.8-.8-2.9-.8-1.5 0-2.6.7-2.6 2 0 1.2.9 2 2.3 2 1.5 0 2.6-.8 3.2-2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_TAGS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h10M4 12h16M4 18h7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_STATUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12 4a8 8 0 0 1 0 16Z" fill="currentColor"/></svg>'

# Line drawings for the four parts of the course.
WEEK_ICONS = {
    1: '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="6" y="26" width="16" height="16"/><rect x="26" y="26" width="16" height="16"/><rect x="16" y="6" width="16" height="16"/></svg>',
    2: '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 8c-5 0-6 3-6 7v4c0 3-2 5-4 5 2 0 4 2 4 5v4c0 4 1 7 6 7M34 8c5 0 6 3 6 7v4c0 3 2 5 4 5-2 0-4 2-4 5v4c0 4-1 7-6 7"/><rect x="17" y="17" width="14" height="14"/></svg>',
    3: '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="6" y="8" width="36" height="32"/><path d="M6 18h36M6 29h36M18 8v32M30 8v32"/></svg>',
    4: '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6v36h36"/><path d="m12 32 8-9 7 5 11-14"/><circle cx="12" cy="32" r="2"/><circle cx="20" cy="23" r="2"/><circle cx="27" cy="28" r="2"/><circle cx="38" cy="14" r="2"/></svg>',
}
FEATURE_ICONS = [
    '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M24 12c-5-4-12-4-18-3v28c6-1 13-1 18 3 5-4 12-4 18-3V9c-6-1-13-1-18 3Z"/><path d="M24 12v28"/></svg>',
    '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="9" width="38" height="30" rx="3"/><path d="M5 16h38M13 24l5 4-5 4M22 32h10"/></svg>',
    '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 34h12M19 39h10M24 6a12 12 0 0 0-7 21.7c1 .8 1.5 2 1.5 3.3h11c0-1.3.5-2.5 1.5-3.3A12 12 0 0 0 24 6Z"/></svg>',
]
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}

# Light by default; remember the reader's choice.
THEME_BOOT = "<script>(function(){var t=null;try{t=localStorage.getItem('lp-theme')}catch(e){}document.documentElement.dataset.theme=t||'light'})()</script>"


def day_label(d) -> str:
    """ "Day 3", "Days 29-30" or "Topic 3" for the DSA track."""
    return d.get("label") or ("Days 29-30" if d["num"] == 29 else f"Day {d['num']}")


ICON_DSA = '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="9" r="5"/><circle cx="12" cy="27" r="5"/><circle cx="36" cy="27" r="5"/><circle cx="6" cy="42" r="3.5"/><circle cx="20" cy="42" r="3.5"/><path d="m20.5 12.5-5.5 10M27.5 12.5l5.5 10M10 31.5l-2.5 7M14 31.5l4 7.5"/></svg>'


def layout(*, site, title: str, description: str, path: str, body: str, page: str = "page", attrs: str = "", runner: bool = False, extra: str = "") -> str:
    base = site["base"]
    url = site["url"] + path
    runner_js = f'<script src="{base}assets/runner.js?v={site["v"]}" defer></script>' if runner else ""
    auth_on = bool(site.get("auth"))
    lp_cfg = json.dumps({**(site.get("auth") or {}), "days": site.get("days", {})}, separators=(",", ":")).replace("</", "<\\/")
    people_nav = f'<a href="{base}people/" data-nav="people">People</a>' if auth_on else ""
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{site['url']}/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="learningpython: Learn Python, from zero to AI-ready."><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{site['url']}/assets/og-image.png">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{base}assets/favicon.ico" sizes="any"><link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="{base}assets/favicon-32.png" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="{base}assets/apple-touch-icon.png">
{THEME_BOOT}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Architects+Daughter&family=Instrument+Sans:wght@400..700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{base}assets/style.css?v={site['v']}">
<script>window.LP_CFG={lp_cfg}</script>
<script src="{base}assets/app.js?v={site['v']}" defer></script><script src="{base}assets/account.js?v={site['v']}" defer></script><script src="{base}assets/explain.js?v={site['v']}" defer></script>{runner_js}
</head>
<body data-page="{page}" data-base="{base}"{attrs}>
<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="{base}" aria-label="learningpython home">{ICON_LOGO}<span>learningpython</span></a>
<nav class="nav" id="nav" aria-label="Main">
<a href="{base}start/" data-nav="start">Start here</a>
<a href="{base}#parts" data-nav="course">Course</a>
<a href="{base}dsa/" data-nav="dsa">DSA</a>
<a href="{base}playground/" data-nav="playground">Playground</a>
<a href="{base}how-to-study/" data-nav="how-to-study">How to study</a>
<a href="{base}setup/" data-nav="setup">Setup</a>
{people_nav}
<a href="{base}glossary/" data-nav="glossary">Glossary</a>
</nav>
<div class="hd-act">
<button class="ibtn sbtn" type="button" data-search-open aria-label="Search the course">{ICON_SEARCH}<span>Search</span><kbd>Ctrl K</kbd></button>
<button class="ibtn" type="button" data-theme-toggle aria-label="Switch between light and dark theme">{ICON_MOON}{ICON_SUN}</button>
<a class="prog-pill" href="{base}#tracker" data-progress-pill title="Your course progress"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15" fill="none" stroke="currentColor" stroke-opacity=".18" stroke-width="4"/><circle class="prog-ring" cx="18" cy="18" r="15" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="0 100" transform="rotate(-90 18 18)"/></svg><span class="prog-txt"><span data-progress-count>0</span><span class="prog-of">/30<span class="prog-days"> days</span></span></span><span class="sr"> done. Open the course tracker</span></a>
<div class="acct" data-acct hidden></div>
<button class="ibtn menu-btn" type="button" aria-controls="nav" aria-expanded="false" data-menu aria-label="Open menu">{ICON_MENU}</button>
</div>
</div></header>
<main id="main">
{body}
</main>
<footer class="ft"><div class="wrap ft-in">
<div><a class="brand" href="{base}">{ICON_LOGO}<span>learningpython</span></a>
<p>A 30-day Python course for future AI engineers. Written lessons, hint-only practice, and Python that runs in your browser.</p></div>
<div class="ft-cols">
<div><span class="lbl">Course</span><a href="{base}week-1-basics/">I. Python Fundamentals</a><a href="{base}week-2-structured-programs/">II. Structured Programs</a><a href="{base}week-3-professional-practices-data/">III. Practices and Data</a><a href="{base}week-4-visualisation-ml-project/">IV. ML and Project</a></div>
<div><span class="lbl">Tools</span><a href="{base}dsa/">DSA for interviews</a><a href="{base}playground/">Playground</a><a href="{base}glossary/">Glossary</a><a href="{base}datasets/">Datasets</a>{f'<a href="{base}people/">People board</a>' if auth_on else ""}</div>
<div><span class="lbl">Guides</span><a href="{base}start/">Start here: Python from zero</a><a href="{base}setup/">Setup</a><a href="{base}how-to-study/">How to study</a><a href="{site['repo']}">Source on GitHub</a></div>
</div>
</div></footer>
{extra}
<div class="search" id="search" hidden role="dialog" aria-modal="true" aria-label="Search">
<div class="search-box">
<div class="search-in">{ICON_SEARCH}<input type="search" placeholder="Search lessons, sections and terms" aria-label="Search" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div>
<div class="search-res" role="listbox"></div>
</div>
</div>
</body>
</html>
"""


def crumbs(items) -> str:
    parts = []
    for label, href in items:
        parts.append(f'<li><a href="{href}">{e(label)}</a></li>' if href else f'<li aria-current="page">{e(label)}</li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def chapter_rows(base, days) -> str:
    return "".join(
        f'<li class="ch" data-day-row="{d["id"]}"><a href="{base}{d["path"]}"><span class="ch-t">{e(d["title"])}</span>'
        f'<span class="ch-n">{day_label(d)}</span></a></li>'
        for d in days
    )


def chip_nav(base, toc, prev, nxt, here: str, links) -> str:
    """Floating pill: previous, current section (opens a menu), next."""
    secs = "".join(f'<a href="#{e(i)}" data-sec="{e(i)}">{e(t)}</a>' for i, t in toc)
    extra = "".join(f'<a href="{href}">{e(label)}</a>' for label, href in links)
    prev_a = f'<a href="{base}{prev[1]}" aria-label="Previous: {e(prev[0])}" title="{e(prev[0])}">{ICON_PREV}</a>' if prev else '<a aria-disabled="true" aria-label="No previous chapter">' + ICON_PREV + "</a>"
    next_a = f'<a href="{base}{nxt[1]}" aria-label="Next: {e(nxt[0])}" title="{e(nxt[0])}">{ICON_NEXT}</a>' if nxt else '<a aria-disabled="true" aria-label="No next chapter">' + ICON_NEXT + "</a>"
    return (
        f'<nav class="chip-nav" aria-label="Chapter navigation">{prev_a}'
        f'<button class="chip-cur" type="button" aria-expanded="false" aria-controls="chip-pop" data-chip>{ICON_LIST}<span data-chip-label>{e(here)}</span></button>'
        f"{next_a}</nav>"
        f'<div class="chip-pop" id="chip-pop" hidden>{"<span class=lbl>On this page</span>" + secs if secs else ""}'
        f'<hr><span class="lbl">Chapter</span>{extra}</div>'
    )


def day_page(*, site, day, kind, rendered, prev, nxt):
    """Returns (body, extra) for a lesson or practice page."""
    base = site["base"]
    is_lesson = kind == "lesson"
    label = day_label(day)
    dsa = day.get("track") == "dsa"
    if dsa:
        part, part_href, unit = "DSA", base + "dsa/", "topic"
        meta = "Data Structures and Algorithms"
    else:
        week = day["week"]
        part, part_href, unit = f"{ROMAN[week['num']]}. {week['theme']}", base + week["path"], "day"
        meta = f'{ROMAN[week["num"]]}. {e(week["theme"])}'
    seg = (
        f'<div class="seg" role="tablist">'
        f'<a role="tab" href="{base}{day["path"]}" aria-selected="{str(is_lesson).lower()}">Lesson</a>'
        f'<a role="tab" href="{base}{day["path"]}practice/" aria-selected="{str(not is_lesson).lower()}">Practice</a></div>'
    )
    if rendered.runnable:
        meta += f" &middot; {rendered.runnable} runnable example{'' if rendered.runnable == 1 else 's'}"
    notice = ""
    if rendered.runnable:
        notice = (
            f'<div class="notice">{ICON_INFO}<span>Press Run under any example to try it. Words with a dotted underline explain themselves: hover or tap them. '
            f'Examples on this page share variables, like a notebook, so run them in order.</span>'
            f'<button class="cb" type="button" data-reset>Reset</button></div>'
        )
    pager = '<nav class="pager" aria-label="Lesson navigation">'
    pager += f'<a class="pg prev" href="{base}{prev[1]}"><span class="lbl">Previous</span><span>{e(prev[0])}</span></a>' if prev else "<span></span>"
    if nxt:
        pager += f'<a class="pg next" href="{base}{nxt[1]}"><span class="lbl">Next</span><span>{e(nxt[0])}</span></a>'
    pager += "</nav>"
    done = (
        f'<div class="done-box"><div><strong>Finished {label}?</strong><p>Mark it complete when the practice is done and you scored 4 out of 5 or more on the self-check.</p></div>'
        f'<button class="btn btn-pri btn-done" type="button" data-done="{day["id"]}" data-unit="{unit}">{ICON_CHECK}<span>Mark {unit} complete</span></button></div>'
    )
    title = rendered.title or day["title"]
    body = f"""
<header class="ch-head wrap">
{crumbs([("Home", base), (part, part_href), (label, None)])}
<span class="ch-num">{label}{"" if is_lesson else " &middot; Practice"}</span>
<h1>{e(title)}</h1>
{seg}
<p class="ch-meta">{meta}</p>
</header>
<div class="doc">
<article class="prose">
{notice}
{rendered.html}
</article>
{done}
{pager}
</div>"""
    links = [("Lesson", base + day["path"]), ("Practice", base + day["path"] + "practice/"),
             ("All topics", base + "dsa/") if dsa else ("All chapters", base + "#parts")]
    extra = chip_nav(base, rendered.toc, prev, nxt, f"{label}: {day['title']}", links)
    return body, extra


def simple_page(*, site, rendered, crumb: str, extra_top: str = "", lead: str = "") -> str:
    base = site["base"]
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""
<header class="page-hd wrap">
{crumbs([("Home", base), (crumb, None)])}
<h1>{e(rendered.title)}</h1>
{lead_html}
{extra_top}
</header>
<div class="doc">
<article class="prose">
{rendered.html}
</article>
</div>"""


def week_page(*, site, week, rendered) -> str:
    base = site["base"]
    first, last = week["days"][0]["num"], week["days"][-1]["num"]
    last = 30 if last == 29 else last
    return f"""
<header class="ch-head wrap">
{crumbs([("Home", base), (f"Part {ROMAN[week['num']]}", None)])}
<span class="wk-icon">{WEEK_ICONS[week["num"]]}</span>
<span class="ch-num">Part {ROMAN[week["num"]]} &middot; Days {first}-{last}</span>
<h1>{e(week["theme"])}</h1>
<p class="lead" style="margin:0 auto">{e(week["blurb"])}</p>
</header>
<div class="wrap">
<div class="wk-list">
<p class="divider">Chapters</p>
<ol class="ch-list">{chapter_rows(base, week["days"])}</ol>
</div>
</div>
<div class="doc">
<article class="prose">{rendered.html}</article>
</div>"""


def dsa_page(*, site, topics, rendered) -> str:
    base = site["base"]
    return f"""
<header class="ch-head wrap">
{crumbs([("Home", base), ("DSA", None)])}
<span class="wk-icon">{ICON_DSA}</span>
<span class="ch-num">Interview track &middot; {len(topics)} topics</span>
<h1>Data Structures and Algorithms</h1>
<p class="lead" style="margin:0 auto">The topics coding interviews test, taught in Python, one picture at a time.</p>
</header>
<div class="wrap">
<div class="wk-list">
<p class="divider">Topics</p>
<ol class="ch-list">{chapter_rows(base, topics)}</ol>
</div>
</div>
<div class="doc">
<article class="prose">{rendered.html}</article>
</div>"""


TAG_COLOURS = {
    "core": "gray", "tooling": "orange", "data": "blue", "viz": "purple", "ml": "green", "api": "yellow", "test": "pink", "skill": "brown",
}
WEEK_TAG = {1: "gray", 2: "brown", 3: "blue", 4: "green"}


FEATURED = [
    (1, "t-variables", "Store values in variables and build clear output with f-strings."),
    (4, "t-loops", "Repeat work with for and while loops, and stop them at the right time."),
    (5, "t-lists", "Keep items in order, then index, slice, sort and copy them safely."),
    (8, "t-functions", "Package logic into reusable functions with inputs and return values."),
    (13, "t-classes", "Model real things as objects with their own data and behaviour."),
    (20, "t-pandas", "Load a CSV into a DataFrame, then select, filter and sort the rows."),
    (22, "t-charts", "Turn numbers into line, bar and scatter charts with Matplotlib."),
    (25, "t-ml", "Train your first model with scikit-learn and measure how good it is."),
]
ICON_BOOK = FEATURE_ICONS[0]
ICON_TERM = FEATURE_ICONS[1]
ICON_GLOSS = '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="12"/><path d="m30 30 11 11"/></svg>'
ICON_GEAR = '<svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="6"/><path d="M24 5v7M24 36v7M5 24h7M36 24h7M10.6 10.6l5 5M32.4 32.4l5 5M10.6 37.4l5-5M32.4 15.6l5-5"/></svg>'


def home(*, site, weeks, stats, sample_code, topics=()) -> str:
    base = site["base"]
    days = {d["num"]: d for w in weeks for d in w["days"]}
    quick = [
        (ICON_BOOK, "Lessons", base + "week-1-basics/day-01-hello-python/"),
        (ICON_TERM, "Playground", base + "playground/"),
        (FEATURE_ICONS[2], "How to study", base + "how-to-study/"),
        (ICON_GLOSS, "Glossary", base + "glossary/"),
    ]
    quick_html = "".join(f'<a class="qcard" href="{h}">{i}<span>{t}</span></a>' for i, t, h in quick)

    def path_card(w):
        first, last = w["days"][0]["num"], w["days"][-1]["num"]
        last = 30 if last == 29 else last
        return (
            f'<a class="pcard" href="{base}{w["path"]}"><span class="pcard-i">{WEEK_ICONS[w["num"]]}</span>'
            f'<h3>{ROMAN[w["num"]]}. {e(w["theme"])} <span aria-hidden="true">&rarr;</span></h3>'
            f'<p>{e(w["blurb"])}</p><span class="meta">{len(w["days"])} lessons &middot; Days {first}-{last}</span></a>'
        )
    paths = "".join(path_card(w) for w in weeks)

    feat = "".join(
        f'<a class="fcard" href="{base}{days[n]["path"]}"><span class="fcard-art">{art(name)}</span>'
        f'<span class="fcard-n">Day {n}</span><h3>{e(days[n]["title"])}</h3><p>{e(text)}</p><span class="meta">About 3 hours</span></a>'
        for n, name, text in FEATURED
    )

    rows = []
    for w in weeks:
        for d in w["days"]:
            tags = "".join(f'<span class="tag {TAG_COLOURS[c]}">{e(n)}</span>' for n, c in d["tags"])
            rows.append(
                f'<tr data-day-row="{d["id"]}"><td class="t-day"><a href="{base}{d["path"]}">{day_label(d)}</a></td>'
                f'<td>{e(d["project"])}</td><td><div class="t-tags">{tags}</div></td>'
                f'<td><span class="tag {WEEK_TAG[w["num"]]}">{ROMAN[w["num"]]}. {e(w["theme"])}</span></td>'
                f'<td><span class="tag gray status" data-day-status><span class="dot"></span>Not started</span></td></tr>'
            )
    nums = [("30", "days"), (str(stats["exercises"]), "exercises"), (str(stats["runnable"]), "runnable examples"), (str(stats["terms"]), "glossary terms")]
    nums_html = "".join(f'<div><strong>{n}</strong><span>{l}</span></div>' for n, l in nums)
    return f"""
<section class="hero wrap">
<div class="hero-txt">
<h1>Learn Python, from zero to AI-ready.</h1>
<p class="lead">A free 30-day course in written lessons. Every example runs right here in your browser, from <code>print()</code> to pandas and scikit-learn.</p>
<div class="cta-row"><a class="btn btn-pri btn-lg" href="{base}week-1-basics/day-01-hello-python/" data-continue>Start the course</a><a class="btn btn-sec btn-lg" href="{base}start/">New to coding? Start here</a></div>
</div>
<div class="hero-art">{art("hero")}</div>
</section>

<section class="wrap strip">
<p class="strip-t">What is inside</p>
<div class="nums">{nums_html}</div>
<div class="quick">{quick_html}</div>
</section>

<section class="sec wrap how" id="how">
<div class="sec-hd"><h2>New to programming? Here is how each day works</h2><p>No experience needed. Until Day 12 you only need this website: no installs, no setup.</p></div>
<ol class="steps">
<li><span class="step-n">1</span><h3>Read the lesson</h3><p>Three to four hours of clear written notes. Press <strong>Run</strong> under any example to see what it does, then change it and run it again. Words with a dotted underline explain themselves when you hover or tap them.</p></li>
<li><span class="step-n">2</span><h3>Do the practice</h3><p>Eight exercises and a small project, each with an editor right below it. Try for 20 minutes before opening a hint. There are no answers to copy: the code is yours.</p></li>
<li><span class="step-n">3</span><h3>Check yourself</h3><p>Every lesson ends with five self-check questions. Score 4 or more, then press <strong>Mark day complete</strong>. If you score less, reread the sections you missed.</p></li>
<li><span class="step-n">4</span><h3>Keep your progress</h3><p>Progress saves in this browser. {"Sign in to keep it on every device and see where everyone else is on the People board." if site.get("auth") else "Use the same browser each day."}</p></li>
</ol>
<p class="how-more">Stuck or unsure how to study? Read <a href="{base}how-to-study/">How to study</a>. Reached Day 12? <a href="{base}setup/">Set up your computer</a>.</p>
</section>

<section class="sec wrap" id="parts">
<div class="sec-hd"><h2>Four parts, thirty days</h2><p>Take them in order. Each part ends with a review and a project that uses everything so far.</p></div>
<div class="pgrid">{paths}</div>
</section>

<section class="sec wrap split">
<div>
<h2>Run Python in your browser</h2>
<p>Every example has a Run button. Python, pandas, Matplotlib and scikit-learn load right in the page, so you can try code before you install anything. Change it, break it, run it again.</p>
<a class="btn btn-pri" href="{base}playground/">Open the Playground</a>
</div>
<div class="split-art">{art("playground-art")}</div>
</section>

<section class="sec wrap" id="featured">
<div class="sec-hd row"><div><h2>Featured lessons</h2><p>Eight days that teach the ideas you will use most.</p></div><a class="btn btn-pri btn-sm" href="{base}#tracker">View all</a></div>
<div class="fgrid">{feat}</div>
</section>

<section class="sec wrap" id="tracker">
<div class="sec-hd"><h2>Course tracker</h2><p>Every project you will build, with the tools it uses. Mark a day complete and it updates here. Progress saves in this browser{" and, once you sign in, to your account" if site.get("auth") else ""}.</p></div>
<div class="db">
<div class="db-bar"><span class="db-view">{ICON_TABLE}All projects</span><span class="db-count"><span data-progress-count>0</span> of 30 days done</span></div>
<div class="db-scroll"><table>
<thead><tr><th>{ICON_TEXT}Day</th><th>{ICON_TEXT}Project</th><th>{ICON_TAGS}Uses</th><th>{ICON_TAGS}Part</th><th>{ICON_STATUS}Status</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table></div>
</div>
</section>

{dsa_section(base, topics)}
<section class="sec wrap last">
<div class="sec-hd"><h2>Keep learning</h2></div>
<div class="kgrid">
<a class="kcard" href="{base}how-to-study/"><h3>How to study</h3><p>A daily routine for the three hours, how to use hints, and what to do when you get stuck.</p><span class="more">Read the guide &rarr;</span></a>
<a class="kcard" href="{base}glossary/"><h3>Glossary</h3><p>Every term from the course, {stats["terms"]} in all, each with a plain definition and an example.</p><span class="more">Look up a term &rarr;</span></a>
<a class="kcard" href="{base}setup/"><h3>Set up your computer</h3><p>Install Python, VS Code and Git when you reach Day 12, so you can run code outside the browser.</p><span class="more">Start setup &rarr;</span></a>
</div>
</section>
"""


def dsa_section(base, topics) -> str:
    if not topics:
        return ""
    half = (len(topics) + 1) // 2
    cols = "".join(f'<ol class="ch-list">{chapter_rows(base, part)}</ol>' for part in (topics[:half], topics[half:]))
    return f"""
<section class="sec wrap" id="dsa">
<div class="sec-hd row"><div><h2>After the course: DSA for interviews</h2><p>{len(topics)} topics that coding interviews test, from Big O to graphs and dynamic programming. Every idea has a picture, a real-world example and runnable Python.</p></div><a class="btn btn-pri btn-sm" href="{base}dsa/">Open DSA</a></div>
<div class="dsa-cols">{cols}</div>
</section>"""


def playground(*, site) -> str:
    base = site["base"]
    return f"""
<header class="page-hd wrap">
{crumbs([("Home", base), ("Playground", None)])}
<h1>Playground</h1>
<p class="lead">Write and run any Python in your browser. Your code saves as you type. NumPy, pandas, Matplotlib, Seaborn and scikit-learn load when you import them.</p>
</header>
<section class="wrap pg-wrap">
<div class="code py runnable playground" data-input="1" data-playground>
<div class="code-bar"><span class="pg-dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="lang"><span class="pg-file">main.py</span></span>
<label class="sr" for="pg-ex">Load an example</label>
<select id="pg-ex" class="cb pg-ex" data-pg-example>
<option value="">Examples</option>
<option value="hello">Hello, variables</option>
<option value="loops">Loops and lists</option>
<option value="dicts">Dictionaries</option>
<option value="input">Reading input</option>
<option value="pandas">pandas: load a dataset</option>
<option value="chart">Matplotlib: a chart</option>
<option value="ml">scikit-learn: a model</option>
</select>
<button class="cb" type="button" data-pg-clear>Clear</button><button class="cb run" type="button">Run</button></div>
<textarea class="src editor" spellcheck="false" aria-label="Python code"></textarea>
</div>
<aside class="pg-side">
<div class="pg-card"><span class="lbl">Shortcuts</span>
<ul class="keys"><li><kbd>Ctrl</kbd><kbd>Enter</kbd><span>Run</span></li><li><kbd>Tab</kbd><span>Indent 4 spaces</span></li><li><kbd>Shift</kbd><kbd>Tab</kbd><span>Remove indent</span></li><li><kbd>Ctrl</kbd><kbd>Z</kbd><span>Undo</span></li><li><kbd>Ctrl</kbd><kbd>/</kbd><span>Comment line</span></li></ul></div>
<div class="pg-card"><span class="lbl">Datasets</span>
<p>Read any course dataset by its path:</p>
<p><code>pd.read_csv("datasets/house_prices.csv")</code></p>
<p class="muted">food_orders, restaurants, student_performance, job_postings, house_prices, used_cars</p></div>
<div class="pg-card"><span class="lbl">Needs your computer</span>
<p class="muted">Web servers (FastAPI), <code>.env</code> files, <code>pip</code> and <code>git</code>. You set these up on Day 12.</p></div>
</aside>
</section>"""


AUTH_OFF = ('<div class="auth-off" data-auth-off hidden><strong>Accounts are not switched on for this copy of the site.</strong>'
            '<p>Add your Supabase project URL and key to <code>site_builder/auth_config.json</code>, then rebuild. '
            'The steps are in <code>supabase/README.md</code>.</p></div>')


def login_page(*, site) -> str:
    base = site["base"]
    return f"""
<section class="auth wrap" data-login>
<div class="auth-card">
<a class="brand auth-brand" href="{base}">{ICON_LOGO}<span>learningpython</span></a>
<h1>Your account</h1>
<p class="muted auth-sub">Save your progress, pick up on any device, and see where everyone is on the People board.</p>
{AUTH_OFF}
<p class="auth-msg" data-auth-msg role="alert" hidden></p>
<div data-auth-forms data-auth-on>
<div class="seg auth-tabs" role="tablist" data-auth-tabs>
<button type="button" role="tab" aria-selected="true" data-auth-tab="signin">Sign in</button>
<button type="button" role="tab" aria-selected="false" data-auth-tab="signup">Create account</button>
</div>
<form id="signin-form" class="auth-form" data-auth-panel="signin" novalidate>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Password<input type="password" name="password" autocomplete="current-password" required minlength="8"></label>
<button class="btn btn-pri btn-lg" type="submit">Sign in</button>
<button class="link-btn" type="button" data-forgot>Forgot password?</button>
</form>
<form id="signup-form" class="auth-form" data-auth-panel="signup" hidden>
<label><span>Your name <span class="muted small">(shown on the People board)</span></span><input type="text" name="display_name" autocomplete="nickname" required maxlength="40"></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label><span>Password <span class="muted small">(8 or more characters)</span></span><input type="password" name="password" autocomplete="new-password" required minlength="8"></label>
<label>Type the password again<input type="password" name="password2" autocomplete="new-password" required minlength="8"></label>
<button class="btn btn-pri btn-lg" type="submit">Create account</button>
<p class="muted small">Your email stays private. Other learners only see your name and progress.</p>
</form>
<form id="reset-form" class="auth-form" data-auth-panel="reset" hidden>
<label><span>New password <span class="muted small">(8 or more characters)</span></span><input type="password" name="password" autocomplete="new-password" required minlength="8"></label>
<label>Type it again<input type="password" name="password2" autocomplete="new-password" required minlength="8"></label>
<button class="btn btn-pri btn-lg" type="submit">Save new password</button>
</form>
</div>
<div class="auth-done" data-auth-done hidden>
<p>You are signed in as <strong data-auth-name></strong>.</p>
<div class="cta-row"><a class="btn btn-pri" href="{base}people/" data-auth-next>Continue</a><button class="btn btn-sec" type="button" data-signout>Sign out</button></div>
</div>
</div>
</section>"""


def people_page(*, site, units: dict) -> str:
    base = site["base"]
    data = json.dumps(units, separators=(",", ":")).replace("</", "<\\/")
    return f"""
<header class="page-hd wrap">
{crumbs([("Home", base), ("People", None)])}
<h1>People board</h1>
<p class="lead">Everyone taking the course, how far they have got, and the page they are on right now.</p>
</header>
<section class="wrap people" data-people>
<script type="application/json" id="lp-units">{data}</script>
{AUTH_OFF}
<p class="muted people-loading" data-people-loading data-auth-on>Loading the board&hellip;</p>
<div class="people-out" data-people-out hidden>
<p><strong>Sign in to see the board.</strong> Only learners with an account can see each other's progress.</p>
<div class="cta-row"><a class="btn btn-pri" href="{base}login/?next={base}people/">Sign in</a><a class="btn btn-sec" href="{base}login/?next={base}people/#create">Create account</a></div>
</div>
<div data-people-in hidden>
<div class="me-card" data-people-me hidden></div>
<div class="nums people-nums" data-people-stats></div>
<div class="db">
<div class="db-bar">
<span class="db-view">{ICON_TABLE}<span data-people-count>Loading</span></span>
<input class="people-filter" type="search" placeholder="Find a name" aria-label="Find a learner by name" data-people-filter>
<label class="sr" for="people-sort">Sort by</label>
<select id="people-sort" class="people-sort" data-people-sort><option value="progress">Most progress</option><option value="recent">Recently active</option><option value="name">Name</option></select>
<span class="db-count muted small" data-people-updated></span>
<button class="btn btn-sec btn-sm" type="button" data-people-refresh>Refresh</button>
</div>
<p class="auth-msg err" data-people-err hidden></p>
<div class="db-scroll"><table class="people-table">
<thead><tr><th>#</th><th>{ICON_TEXT}Name</th><th>{ICON_LIST}Where they are now</th><th>{ICON_STATUS}Course</th><th>{ICON_TAGS}DSA</th><th>{ICON_STATUS}Last active</th></tr></thead>
<tbody data-people-body><tr><td colspan="6" class="muted empty">Loading the board&hellip;</td></tr></tbody>
</table></div>
</div>
</div>
</section>"""
