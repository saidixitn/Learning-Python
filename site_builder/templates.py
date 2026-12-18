"""HTML templates for every page type. Plain f-strings, no template engine."""
from __future__ import annotations

from html import escape as e

ICON_LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7 3 12l5 5M16 7l5 5-5 5M13.5 4.5l-3 15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
ICON_SUN = '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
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
    return "Days 29-30" if d["num"] == 29 else f"Day {d['num']}"


def layout(*, site, title: str, description: str, path: str, body: str, page: str = "page", attrs: str = "", runner: bool = False, extra: str = "") -> str:
    base = site["base"]
    url = site["url"] + path
    runner_js = f'<script src="{base}assets/runner.js?v={site["v"]}" defer></script>' if runner else ""
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
{THEME_BOOT}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Architects+Daughter&family=Instrument+Sans:wght@400..700&family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{base}assets/style.css?v={site['v']}">
<script src="{base}assets/app.js?v={site['v']}" defer></script>{runner_js}
</head>
<body data-page="{page}" data-base="{base}"{attrs}>
<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="{base}" aria-label="learningpython home">{ICON_LOGO}<span>learningpython</span></a>
<nav class="nav" id="nav" aria-label="Main">
<a href="{base}#contents" data-nav="course">Course</a>
<a href="{base}playground/" data-nav="playground">Playground</a>
<a href="{base}glossary/" data-nav="glossary">Glossary</a>
<a href="{base}setup/" data-nav="setup">Setup</a>
<a href="{base}how-to-study/" data-nav="how-to-study">How to study</a>
</nav>
<div class="hd-act">
<button class="ibtn sbtn" type="button" data-search-open aria-label="Search the course">{ICON_SEARCH}<span>Search</span><kbd>Ctrl K</kbd></button>
<button class="ibtn" type="button" data-theme-toggle aria-label="Switch between light and dark theme">{ICON_MOON}{ICON_SUN}</button>
<a class="btn btn-pri hd-cta" href="{base}week-1-basics/day-01-hello-python/" data-continue>Start Day 1</a>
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
<div><span class="lbl">Tools</span><a href="{base}playground/">Playground</a><a href="{base}glossary/">Glossary</a><a href="{base}datasets/">Datasets</a></div>
<div><span class="lbl">Guides</span><a href="{base}setup/">Setup</a><a href="{base}how-to-study/">How to study</a><a href="{site['repo']}">Source on GitHub</a></div>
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
    week = day["week"]
    is_lesson = kind == "lesson"
    label = day_label(day)
    seg = (
        f'<div class="seg" role="tablist">'
        f'<a role="tab" href="{base}{day["path"]}" aria-selected="{str(is_lesson).lower()}">Lesson</a>'
        f'<a role="tab" href="{base}{day["path"]}practice/" aria-selected="{str(not is_lesson).lower()}">Practice</a></div>'
    )
    meta = f'{ROMAN[week["num"]]}. {e(week["theme"])}'
    if rendered.runnable:
        meta += f" &middot; {rendered.runnable} runnable examples"
    notice = ""
    if rendered.runnable:
        notice = (
            f'<div class="notice">{ICON_INFO}<span>Press Run under any example to try it. '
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
        f'<button class="btn btn-pri btn-done" type="button" data-done="{day["id"]}">{ICON_CHECK}<span>Mark day complete</span></button></div>'
    )
    title = rendered.title or day["title"]
    body = f"""
<header class="ch-head wrap">
{crumbs([("Home", base), (f"{ROMAN[week['num']]}. {week['theme']}", base + week["path"]), (label, None)])}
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
    links = [("Lesson", base + day["path"]), ("Practice", base + day["path"] + "practice/"), ("All chapters", base + "#contents")]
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


TAG_COLOURS = {
    "core": "gray", "tooling": "orange", "data": "blue", "viz": "purple", "ml": "green", "api": "yellow", "test": "pink", "skill": "brown",
}
WEEK_TAG = {1: "gray", 2: "brown", 3: "blue", 4: "green"}


def home(*, site, weeks, stats, sample_code) -> str:
    base = site["base"]
    w1 = weeks[0]
    side = "".join(
        f'<a href="{base}{d["path"]}"{" class=on" if d["num"] == 5 else ""}><span class="n">{d["num"]:02d}</span>{e(d["title"])}</a>'
        for d in w1["days"]
    )
    feats = [
        ("Written, not recorded", "Lessons you read at your own pace. Every Python term is defined the first time it appears, with a real example."),
        ("Runs in your browser", "Press Run under any example. Python, pandas and scikit-learn load right in the page, with nothing to install."),
        ("Hints, never answers", f"{stats['exercises']} exercises with hints that open one at a time. The solution is always yours to write."),
    ]
    features = "".join(f'<div class="feature">{FEATURE_ICONS[i]}<h2>{t}</h2><p>{p}</p></div>' for i, (t, p) in enumerate(feats))

    def part(w):
        first, last = w["days"][0]["num"], w["days"][-1]["num"]
        last = 30 if last == 29 else last
        return (
            f'<section class="part"><h3 class="part-t"><a href="{base}{w["path"]}">{ROMAN[w["num"]]}. {e(w["theme"])}</a>'
            f'<span class="tag {WEEK_TAG[w["num"]]}">Days {first}-{last}</span></h3>'
            f'<ol class="ch-list">{chapter_rows(base, w["days"])}</ol></section>'
        )
    contents = f'<div>{part(weeks[0])}{part(weeks[1])}</div><div>{part(weeks[2])}{part(weeks[3])}</div>'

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
    return f"""
<section class="hero wrap">
<h1>Learn Python, from zero to AI-ready.</h1>
<p class="lead">A 30-day course in written lessons. Every example runs right here in your browser, from <code>print()</code> to pandas and scikit-learn.</p>
<div class="cta-row"><a class="btn btn-pri btn-lg" href="{base}week-1-basics/day-01-hello-python/" data-continue>Start Day 1</a><a class="btn btn-sec btn-lg" href="{base}playground/">Open the Playground</a></div>
<p class="hero-meta">Free &middot; {stats["runnable"]} runnable examples &middot; {stats["terms"]} glossary terms</p>
</section>

<div class="wrap">
<div class="showcase" aria-label="Preview of a lesson page">
<div class="window">
<div class="win-bar"><span class="win-dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-tab">Day 5: Lists and Tuples</span><span class="win-path">I. Python Fundamentals / Day 5</span></div>
<div class="win-body">
<nav class="win-side" aria-label="Part I chapters"><span class="lbl">I. Python Fundamentals</span>{side}</nav>
<div class="win-page">
<p class="win-h">Lists and Tuples</p>
<div class="props"><span>Part</span><div><span class="tag gray">I. Fundamentals</span></div><span>Uses</span><div><span class="tag gray">list</span><span class="tag gray">tuple</span><span class="tag gray">sort</span></div><span>Project</span><div>Shopping List Manager</div></div>
<p>A list keeps items in order. You can sort it, slice it and loop over it. Try it: press Run.</p>
<div class="code py runnable"><div class="code-bar"><span class="lang">Python</span><button class="cb edit" type="button">Edit</button><button class="cb run" type="button">Run</button></div>
<pre><code>{sample_code[0]}</code></pre><textarea class="src" hidden spellcheck="false">{e(sample_code[1])}</textarea></div>
</div>
</div>
</div>
</div>
<div class="features">{features}</div>
</div>

<section class="sec wrap" id="contents">
<div class="sec-hd"><h2>Contents</h2><p>Four parts, thirty days. Each chapter is one day: a lesson, eight exercises and a project.</p></div>
<div class="contents">{contents}</div>
</section>

<section class="sec wrap" id="tracker">
<div class="sec-hd"><h2>Course tracker</h2><p>Every project you will build, with the tools it uses. Mark a day complete and it updates here. Progress saves in this browser.</p></div>
<div class="db">
<div class="db-bar"><span class="db-view">{ICON_TABLE}All projects</span><span class="db-count"><span data-progress-count>0</span> of 30 days done</span></div>
<div class="db-scroll"><table>
<thead><tr><th>{ICON_TEXT}Day</th><th>{ICON_TEXT}Project</th><th>{ICON_TAGS}Uses</th><th>{ICON_TAGS}Part</th><th>{ICON_STATUS}Status</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table></div>
</div>
</section>

<section class="closing wrap">
<h2>Start with Day 1.</h2>
<p>It takes about three hours. All you need is this browser.</p>
<a class="btn btn-pri btn-lg" href="{base}week-1-basics/day-01-hello-python/" data-continue>Start Day 1</a>
</section>
"""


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
