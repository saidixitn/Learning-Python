"""HTML templates for every page type. Plain f-strings, no template engine."""
from __future__ import annotations

from html import escape as e

ICON_LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7 3 12l5 5M16 7l5 5-5 5M13.5 4.5l-3 15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
ICON_SUN = '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

THEME_BOOT = "<script>(function(){var t=localStorage.getItem('lp-theme');if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.dataset.theme=t})()</script>"


def layout(*, site, title: str, description: str, path: str, body: str, page: str = "page", attrs: str = "", runner: bool = False) -> str:
    base = site["base"]
    url = site["url"] + path
    runner_js = f'<script src="{base}assets/runner.js?v={site["v"]}" defer></script>' if runner else ""
    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#111111">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
{THEME_BOOT}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400..700&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{base}assets/style.css?v={site['v']}">
<script src="{base}assets/app.js?v={site['v']}" defer></script>{runner_js}
</head>
<body data-page="{page}" data-base="{base}"{attrs}>
<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="{base}" aria-label="learningpython home">{ICON_LOGO}<span>learningpython</span></a>
<nav class="nav" id="nav" aria-label="Main">
<a href="{base}#weeks" data-nav="course">Course</a>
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
<p class="muted">A 30-day Python course for future AI engineers. Written notes, hint-only practice, and Python that runs in your browser.</p></div>
<div class="ft-cols">
<div><span class="mono lbl">Course</span><a href="{base}week-1-basics/">Week 1: Fundamentals</a><a href="{base}week-2-structured-programs/">Week 2: Structured Programs</a><a href="{base}week-3-professional-practices-data/">Week 3: Practices and Data</a><a href="{base}week-4-visualisation-ml-project/">Week 4: ML and Project</a></div>
<div><span class="mono lbl">Tools</span><a href="{base}playground/">Playground</a><a href="{base}glossary/">Glossary</a><a href="{base}datasets/">Datasets</a></div>
<div><span class="mono lbl">Guides</span><a href="{base}setup/">Setup</a><a href="{base}how-to-study/">How to study</a><a href="{site['repo']}">Source on GitHub</a></div>
</div>
</div></footer>
<div class="search" id="search" hidden role="dialog" aria-modal="true" aria-label="Search">
<div class="search-box">
<div class="search-in">{ICON_SEARCH}<input type="search" placeholder="Search lessons, sections and terms" aria-label="Search" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div>
<div class="search-res" role="listbox"></div>
</div>
</div>
</body>
</html>
"""


def toc_html(toc) -> str:
    if not toc:
        return ""
    items = "".join(f'<li><a href="#{e(i)}">{e(t)}</a></li>' for i, t in toc)
    return f'<aside class="toc"><nav aria-label="On this page"><span class="mono lbl">On this page</span><ul>{items}</ul></nav></aside>'


def crumbs(items) -> str:
    parts = []
    for label, href in items:
        parts.append(f'<li><a href="{href}">{e(label)}</a></li>' if href else f'<li aria-current="page">{e(label)}</li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def day_page(*, site, day, kind, rendered, prev, nxt) -> str:
    base = site["base"]
    week = day["week"]
    is_lesson = kind == "lesson"
    tabs = (
        f'<div class="tabs" role="tablist">'
        f'<a role="tab" href="{base}{day["path"]}" aria-selected="{str(is_lesson).lower()}">Lesson</a>'
        f'<a role="tab" href="{base}{day["path"]}practice/" aria-selected="{str(not is_lesson).lower()}">Practice</a></div>'
    )
    run_note = ""
    if rendered.runnable:
        run_note = (
            f'<div class="runbar"><span class="dot"></span><span>{rendered.runnable} runnable examples. '
            f'Blocks on this page share variables, like a notebook: run them in order.</span>'
            f'<button class="cb" type="button" data-reset>Reset</button></div>'
        )
    label = "Days 29-30" if day["num"] == 29 else f"Day {day['num']:02d}"
    pager = '<nav class="pager" aria-label="Lesson navigation">'
    if prev:
        pager += f'<a class="pg prev" href="{base}{prev[1]}"><span class="mono lbl">Previous</span><span>{e(prev[0])}</span></a>'
    else:
        pager += "<span></span>"
    if nxt:
        pager += f'<a class="pg next" href="{base}{nxt[1]}"><span class="mono lbl">Next</span><span>{e(nxt[0])}</span></a>'
    pager += "</nav>"
    done = (
        f'<div class="done-box"><div><strong>Finished {label}?</strong><p class="muted">Mark it complete when the practice is done and you scored 4/5 or more on the self-check.</p></div>'
        f'<button class="btn btn-done" type="button" data-done="{day["id"]}">{ICON_CHECK}<span>Mark day complete</span></button></div>'
    )
    return f"""
<section class="page-hd wrap">
{crumbs([("Home", base), (week["short"], base + week["path"]), (label, None)])}
<p class="eyebrow mono">{e(week["short"]).upper()} &middot; {label.upper()} &middot; {kind.upper()}</p>
<h1>{e(rendered.title or day["title"])}</h1>
{tabs}
{run_note}
</section>
<section class="wrap doc">
{toc_html(rendered.toc)}
<article class="prose">
{rendered.html}
{done}
{pager}
</article>
</section>"""


def simple_page(*, site, rendered, eyebrow: str, crumb: str, extra_top: str = "") -> str:
    base = site["base"]
    return f"""
<section class="page-hd wrap">
{crumbs([("Home", base), (crumb, None)])}
<p class="eyebrow mono">{e(eyebrow).upper()}</p>
<h1>{e(rendered.title)}</h1>
{extra_top}
</section>
<section class="wrap doc">
{toc_html(rendered.toc)}
<article class="prose">
{rendered.html}
</article>
</section>"""


def week_page(*, site, week, rendered) -> str:
    base = site["base"]
    rows = []
    for d in week["days"]:
        label = "29-30" if d["num"] == 29 else f"{d['num']:02d}"
        rows.append(
            f'<a class="day-row" href="{base}{d["path"]}" data-day-row="{d["id"]}">'
            f'<span class="mono day-n">{label}</span><span class="day-t">{e(d["title"])}</span>'
            f'<span class="day-s mono" data-day-status>Not started</span></a>'
        )
    return f"""
<section class="page-hd wrap">
{crumbs([("Home", base), (week["short"], None)])}
<p class="eyebrow mono">{e(week["short"]).upper()} &middot; DAYS {week["days"][0]["num"]}-{30 if week["days"][-1]["num"] == 29 else week["days"][-1]["num"]}</p>
<h1>{e(week["title"])}</h1>
<div class="day-list">{"".join(rows)}</div>
</section>
<section class="wrap doc">
{toc_html(rendered.toc)}
<article class="prose">{rendered.html}</article>
</section>"""


def home(*, site, weeks, stats, sample_code: str) -> str:
    base = site["base"]
    cards = []
    for i, w in enumerate(weeks, 1):
        days = "".join(
            f'<li data-day-row="{d["id"]}"><a href="{base}{d["path"]}"><span class="mono">{"29-30" if d["num"] == 29 else f"{d["num"]:02d}"}</span>{e(d["title"])}</a></li>'
            for d in w["days"]
        )
        cards.append(
            f'<article class="wk wk-{i}"><div class="wk-hd"><span class="mono lbl">Week {i}</span>'
            f'<span class="mono wk-p" data-week-progress="{i}"></span></div>'
            f'<h3><a href="{base}{w["path"]}">{e(w["theme"])}</a></h3><p class="muted">{e(w["blurb"])}</p><ol class="wk-days">{days}</ol></article>'
        )
    libs = [("print, loops, dicts", "1-7"), ("functions, classes", "8-14"), ("requests", "15"), ("pytest", "16"), ("numpy", "18-19"), ("pandas", "20-21"),
            ("matplotlib", "22"), ("seaborn", "23"), ("scikit-learn", "25-26"), ("fastapi", "27")]
    chips = "".join(f'<li><span class="mono">{e(n)}</span><span class="mono muted">Day {d}</span></li>' for n, d in libs)
    return f"""
<section class="hero">
<div class="wrap hero-in">
<div class="hero-copy">
<p class="eyebrow mono"><span class="dot"></span>30-day course &middot; runs in your browser</p>
<h1>Python from zero to <span class="acc">AI-ready</span> in 30 days.</h1>
<p class="lead">Written lessons with real Python terms, explained plainly. Eight hint-only exercises and a project every day. Every example runs right here in the page, from <code>print()</code> to pandas and scikit-learn.</p>
<div class="cta-row"><a class="btn btn-pri btn-lg" href="{base}week-1-basics/day-01-hello-python/" data-continue>Start Day 1</a><a class="btn btn-sec btn-lg" href="{base}playground/">Open the Playground</a></div>
<dl class="stats">
<div><dt class="mono">Days</dt><dd>30</dd></div>
<div><dt class="mono">Exercises</dt><dd>{stats["exercises"]}</dd></div>
<div><dt class="mono">Runnable examples</dt><dd>{stats["runnable"]}</dd></div>
<div><dt class="mono">Glossary terms</dt><dd>{stats["terms"]}</dd></div>
</dl>
</div>
<div class="hero-card">
<div class="card-hd mono"><span class="dot"></span>day-05 &middot; lists &middot; try it</div>
<div class="code py runnable"><div class="code-bar"><span class="lang">Python</span><button class="cb edit" type="button">Edit</button><button class="cb run" type="button">Run</button></div>
<pre><code>{sample_code[0]}</code></pre><textarea class="src" hidden spellcheck="false">{e(sample_code[1])}</textarea></div>
<p class="card-ft mono muted">Press Run. Python loads once (about 10 seconds), then runs instantly.</p>
</div>
</div>
</section>

<section class="wrap band" id="progress-band" hidden>
<div class="prog-card">
<div><span class="mono lbl">Your progress</span><p class="prog-t"><strong data-progress-count>0</strong> of 30 days complete</p></div>
<div class="prog-bar" aria-hidden="true"><span data-progress-bar></span></div>
<a class="btn btn-pri" href="{base}week-1-basics/day-01-hello-python/" data-continue>Continue</a>
</div>
</section>

<section class="wrap band" id="weeks">
<div class="sec-hd"><p class="eyebrow mono">The course</p><h2>Four weeks, one skill at a time</h2>
<p class="muted">Week 1 needs only a browser. On Day 12 you set up Python on your own computer for the data and machine learning weeks.</p></div>
<div class="wk-grid">{"".join(cards)}</div>
</section>

<section class="wrap band">
<div class="sec-hd"><p class="eyebrow mono">Every day</p><h2>Read, practise, build</h2></div>
<ol class="steps">
<li><span class="mono step-n">01</span><h3>Lesson</h3><p class="muted">Key terms defined in plain words, worked examples with their real output, common errors with fixes, and a five-question self-check.</p></li>
<li><span class="mono step-n">02</span><h3>Practice</h3><p class="muted">Eight exercises across three levels. Hints open one at a time. There are no full solutions, so the thinking stays yours.</p></li>
<li><span class="mono step-n">03</span><h3>Project</h3><p class="muted">A small program with a requirements checklist and a sample run: a bill splitter on Day 2, a price-prediction API by Day 27.</p></li>
</ol>
</section>

<section class="wrap band">
<div class="sec-hd"><p class="eyebrow mono">What you will use</p><h2>The tools AI engineers use daily</h2></div>
<ul class="chips">{chips}</ul>
</section>
"""


def playground(*, site) -> str:
    return """
<section class="page-hd wrap">
<p class="eyebrow mono"><span class="dot"></span>PLAYGROUND &middot; PYTHON 3.14 IN YOUR BROWSER</p>
<h1>Write and run any Python</h1>
<p class="lead">Your code saves in this browser as you type. NumPy, pandas, Matplotlib, Seaborn and scikit-learn load when you import them.</p>
</section>
<section class="wrap pg-wrap">
<div class="code py runnable playground" data-input="1" data-playground>
<div class="code-bar pg-bar"><span class="pg-dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="lang pg-file">main.py</span>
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
<div class="pg-card"><span class="mono lbl">Shortcuts</span>
<ul class="keys"><li><kbd>Ctrl</kbd><kbd>Enter</kbd><span>Run</span></li><li><kbd>Tab</kbd><span>Indent 4 spaces</span></li><li><kbd>Shift</kbd><kbd>Tab</kbd><span>Remove indent</span></li><li><kbd>Ctrl</kbd><kbd>Z</kbd><span>Undo</span></li><li><kbd>Ctrl</kbd><kbd>/</kbd><span>Comment line</span></li></ul></div>
<div class="pg-card"><span class="mono lbl">Datasets</span>
<p class="small">Read any course dataset by its path:</p>
<p class="small"><code>pd.read_csv("datasets/house_prices.csv")</code></p>
<p class="small muted">food_orders, restaurants, student_performance, job_postings, house_prices, used_cars</p></div>
<div class="pg-card"><span class="mono lbl">Needs your computer</span>
<p class="small muted">Web servers (FastAPI), <code>.env</code> files, <code>pip</code> and <code>git</code>. Set these up on Day 12.</p></div>
</aside>
</section>"""
