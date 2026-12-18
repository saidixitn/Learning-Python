# Commit History

## 2026-12-19 — Realistic time labels, an output checker and a Supabase keep-alive

- **What:**
  - Time labels match lesson length (3, 3 to 4, or 4 hours; Day 12 4 to 5 hours; Start here about 2 hours). The home page says three to four hours.
  - `python -m site_builder verify` runs every lesson's examples in order and checks they still print their Output blocks. Not yet part of the deploy.
  - `Keep Supabase awake` workflow calls a new `ping()` database function every three days, so the free project is not paused. Migration `20261219000000_ping.sql` (applied).
  - Small fixes: Day 11 "Saved 1 tasks" now "Tasks saved: 1"; Day 15 URL diagram brackets line up with the URL; two exercise titles reworded.
- **Why:** issues found in a review of the site.
- **Checks:** the site builds 103 pages with 0 broken links; `ping()` answers with HTTP 200.

## 2026-12-19 — Professional-guide rewrite of every page, technical diagrams instead of analogies

- **What:** every page (Start here, all 30 days, all 15 DSA topics, guides, glossary) rewritten in a professional-guide tone: each concept opens with a precise definition, then why it matters in real work, then code and rules. Correct technical terms are used and explained once. Stories, analogies and condescending filler removed; realistic examples (orders, invoices, logs) replace playful ones.
  - "What is Python?" now opens with a definition: a high-level, interpreted language, why it is widely used, and what it is not.
  - `import` is explained as it actually works: check `sys.modules`, search `sys.path`, run the module once and cache it, bind the name.
  - Analogy diagrams redrawn as technical ones: program flow, variables and namespaces, function calls and local scope, classes and instances, import steps, pip and site-packages, generators, decorators, arrays in memory, hashing, stacks and queues, linked lists, recursion, sorting, priority queues, DP tables, greedy traces, tries and union-find. DSA section headings that named analogies were renamed.
  - Wrong content fixed, including: assignment described as "copying" (it binds a name), arguments "copied" into parameters, OOP said to prevent typos in attribute names, exception propagation direction, Day 9 keyword-only example, Day 15 diagrams showing a different API, Day 17 pipeline order and a Summary SyntaxError, Day 21 text-number sums, capstone missing `import pandas`, three Week 4 diagrams showing the wrong model, request order and file names.
  - `python -m site_builder.diagrams --days GLOB,GLOB` redraws only the named lessons.
- **Why:** the owner found the simplified text too childish and asked for clear definitions with real context.
- **Checks:** every lesson's code blocks re-run in page order with matching Output blocks (timings, memory addresses and placeholder cheat sheets excepted); 596 diagrams redrawn, each linked once; the site builds 103 pages with 0 broken links.

## 2026-12-19 — Simpler text everywhere, and fixes to wrong or bad-practice content

- **What:** a simplicity pass over every page: Start here, all 30 days (lessons and practice), all 15 DSA topics, the guides and the glossary.
  - Shorter sentences, plain words, one idea per paragraph; repeated explanations, asides, hype ("interviewers love", "trick") and odd examples removed. Start here went from about 6,200 to 3,200 words.
  - Code follows good habits: clear names instead of single letters, no `global` outside the lessons that teach it, `with open(..., encoding="utf-8")`, specific exceptions, no names that hide built-ins. Deliberately wrong examples are labelled as the wrong way, with the right way next to them.
  - Every practice exercise says exactly what to write and what it should print.
  - Wrong content fixed, including: a Start here example that printed a value instead of the error it described; Day 7's `IndentationError` line number; Day 6 printing a set (order changes); Day 12 printing an API key and macOS commands; Day 13 project hint contradicting its sample; Day 14 date check; Day 15 retry waits and an unstable output; Day 17 timing claim; Day 28 outputs for Python 3.14; the capstone choosing a model by test score; JSON listed under Day 6; three facts in DSA Graphs; DSA Topic 1 complexity guesser; DSA Topic 4 space complexity.
  - The error hints under Run output now point to the likely cause (spelling, a missing import) instead of only to the browser or earlier blocks.
  - Day 1 links to Start here for people who have never coded.
- **Why:** the owner asked for simple, clean explanations, and for any wrong, odd or bad-practice text to be fixed.
- **Checks:** every changed example was re-run and its Output block matches (except timings and memory addresses, which change every run); all 25 Start here examples run in the browser; 596 diagrams redrawn with every one linked once and in the same section; the site builds 103 pages with 0 broken links.

## 2026-12-18 — Hover help everywhere, 157 new diagrams, and a full text review
- What changed:
  - **Start here: Python from zero** (`/start/`, first in the menu, and the home page's second button): what a program is, what Python is, how code runs, where to write it, values, variables, decisions, loops, functions, methods, objects, `import` and modules, libraries and pip, errors, one complete program read line by line, and the words you will hear. Each idea has a picture and a runnable example.
  - **Hover help in code.** Hovering a built-in, method, keyword, module, operator, error or imported name inside any example (or your own code in an editor) explains it in plain English, with an example and a link to the day that teaches it (59 built-ins, 310 methods, 53 modules, 39 keywords, 31 operators, 51 errors, 50 imported names). Names the lessons define themselves, such as `self.head` in a linked list, are left alone. Slices (`[::-1]`, `[1:4]`), 2-D indexing (`marks[1:3, 0:2]`, `df.loc[...]`), colons, `=` in calls, numbers like `1_000_000`, and f-string format codes (`{price:>8.2f}`, `{name!r}`, `{total=}`, `%5.2f`) are explained piece by piece. On phones, tap instead of hover.
  - **Output linked to code.** After Run, hovering a line of output lights up the line of code that printed it, and the reverse. In an error, "line 3" lights up line 3.
  - **Values after Run.** Hovering a variable after running shows its value, and every value it took in a loop or function (for example `song`: 'Kesariya' → 'Believer' → 'Naatu Naatu'). Timing examples are left alone so their numbers stay honest.
  - **Error names explain themselves** in printed output and tracebacks: what the error means and the usual fix.
  - **References are links with previews.** Plain "Day 7", "Topic 3", "Section 5", "Day 9, Section 4" in the text are now links (465 in the course), and hovering any link to another page or section shows its title and first paragraph.
  - **Diagrams talk to code.** Hovering a part of a diagram highlights the same code in the examples of that section, and hovering code highlights it in the diagram.
  - **157 new diagrams** (Week 1: 42, Week 2: 40, Week 3: 45, Week 4: 30), and 13 Week 1 diagrams corrected to match the lesson code. The lessons now have 293 diagrams.
  - **Full text review** of every lesson, practice page and guide (Weeks 1-4, DSA Topics 1-15, README, SETUP, HOW-TO-STUDY, GLOSSARY): wrong day references, terms used before they were taught, undefined words, unclear exercises, a few wrong outputs and code bugs. SETUP.md now covers macOS as well as Windows. The glossary has 21 new terms and meanings that cover both senses of words like Regression and Index.
  - The header's "Start Day 1" button is gone from every page; a progress ring (days done out of 30) takes its place. Navigation order is now Course, DSA, Playground, How to study, Setup, People, Glossary. The home page has a "How each day works" section.
  - Practice pages now link "Claude" to the guide that explains it, every DSA topic has its `my-code/` folder, and `.env.example` is no longer hidden by `.gitignore`.
  - Guide pages (Setup, How to study, Datasets, Start here) had an empty browser-tab title; they now show their name. The header no longer overflows by a few pixels on wide screens now that the menu has one more link.
  - The diagram script places several diagrams under one heading in a fixed order (it used to swap them on every run) and copes with `]` in alt text.
- Why: You asked for hover explanations like the glossary everywhere they help, for more pictures, and for every page to be reviewed from a beginner's point of view.
- Files: start-here/ (new), site_builder/diagrams_extra_start.py (new), site_builder/assets/explain.js (new), site_builder/xref.py (new), site_builder/pyref.py (new), site_builder/diagrams_extra_w1.py ... _w4.py (new), site_builder/render.py, site_builder/build.py, site_builder/diagrams.py, site_builder/diagrams_w1.py, site_builder/assets/runner.js, site_builder/assets/style.css, site_builder/templates.py, every lesson.md and practice.md, README.md, SETUP.md, HOW-TO-STUDY.md, GLOSSARY.md, .gitignore
- Checked:
  - The site builds 103 pages with 0 broken links (also with the deploy's /Learning-Python/ base); every lesson image link points to a file and none is duplicated; redrawing every diagram twice gives identical lessons.
  - In the browser: slice, index, colon, keyword-argument, number and format-code tooltips; values after Run (lesson blocks and the editor); output-to-line and traceback-to-line highlights; error-name tooltips; day and section previews; diagram-to-code highlights; no console errors.

## 2026-12-18 — Accounts, the People board, and button and layout fixes
- What changed:
  - **Accounts.** New Sign in page (`/login/`) with Create account and Forgot password, using email and password through Supabase. The header shows a Sign in button, or once signed in, your initial with a menu: People board, My progress, Sign out.
  - **Saved progress.** "Mark day complete" now also saves to your account, so progress follows you to any device. Days ticked before signing in are merged in. Signing out clears this browser.
  - **People board** (`/people/`): every learner's name, the page they are on now, days done out of 30 with a progress bar, DSA topics done, and when they were last active. It also shows totals (learners, active today and this week, finished), your own card with a Continue button, search by name, sort, and Refresh. It updates every minute. Only signed-in learners can see it, and emails are never shown.
  - Accounts run on a Supabase project (`learning-python`) created with the Supabase CLI. Its public URL and publishable key are in `site_builder/auth_config.json`; without them the site works as before, with no accounts. The table and security rules are in `supabase/migrations/`, the auth settings in `supabase/config.toml`, and the steps in `supabase/README.md`.
  - **Fixes:**
    - On phones, the home page sections and every page title touched the screen edge, and the home page scrolled sideways.
    - After un-marking every day, the header button kept saying "Continue Day 2". On lesson pages, "Continue Day N" linked back to Day 1.
    - The phone menu now closes when you tap outside it, shows a close icon, and includes the Start/Continue button, which was hidden on phones.
    - Between 860px and 1100px wide, the header no longer overflows: the links move into the menu and Search becomes an icon.
    - A lesson example's "Edit" button turned into a dead "Editing" label. It is now "Restore", which puts the original example back.
    - The Playground's Clear button wiped your code with no undo. It now shows "Undo" for 6 seconds.
- Why: You asked for user login, saved progress and a dashboard of everyone's progress and where they are now, and for broken buttons and layout to be found and fixed.
- Files: site_builder/assets/account.js (new), site_builder/auth_config.json (new), supabase/migrations/ (new), supabase/config.toml (new), supabase/README.md (new), .gitignore, site_builder/assets/app.js, site_builder/assets/runner.js, site_builder/assets/style.css, site_builder/templates.py, site_builder/build.py, README.md
- Checked:
  - The site builds 102 pages with 0 broken links.
  - Using a stand-in for Supabase in the browser, these all worked:
    - Create account (including the "passwords differ" message) and a wrong password.
    - Forgot password with an empty email.
    - Signing in returns you to the page you came from.
    - Progress merges at sign-in, saves when you mark a day, and comes back after signing out and in again.
    - "Where they are now" updates on lesson pages.
    - The board's search, sort and "My progress" work. Names with HTML in them show as text, and a `javascript:` link is not made clickable.
    - Phone width (375px), 1024px, and dark mode, with no sideways scroll on any page type.
  - Not yet tested against a real Supabase project: that needs the URL and key from step 3 of `supabase/README.md`.

## 2026-12-18 — DSA Topics 2-15 finished
- What changed:
  - Added the other 14 DSA topics, so the track now has all 15. The new ones are arrays and strings, hash maps, two pointers and sliding window, stacks and queues, linked lists, recursion and backtracking, sorting, binary search, trees, heaps, graphs, dynamic programming, greedy and intervals, and tries and union-find.
  - Each topic has a lesson with real-world examples and runnable Python, and a practice page with 8 hint-only exercises and a project.
  - 268 new diagrams, 16 to 23 per topic. They show each structure, each step of each algorithm, and a real-world picture.
- Why: You asked for the main interview topics, with many pictures and real-world examples.
- Files: dsa/topic-02-* to dsa/topic-15-* (lesson.md, practice.md, images/), site_builder/diagrams_dsa_02.py to diagrams_dsa_15.py
- Checked:
  - All 314 code examples in the 14 new lessons run and print the outputs shown.
  - Every practice "Expected output" was checked against worked solutions, which are not in the repo.
  - Every diagram passed the overlap check and was looked at.
  - The site builds 100 pages with 0 broken links.

## 2026-12-18 — DSA section for interviews, with Topic 1
- What changed:
  - New "DSA" link in the navbar and footer, and a DSA home page at `/dsa/` that lists the topics.
  - DSA topics use the same Lesson and Practice pages as the Python days, with Previous/Next, search and a "Mark topic complete" button. Finished topics do not count toward the 30-day course progress.
  - Topic 1, Big O and Complexity, is complete: 15 sections, 18 diagrams, 8 hint-only exercises and a project.
  - Topics 2-15 are still being written. Each one gets a lesson, a practice page and at least 12 diagrams. Each topic's folder (`dsa/topic-02-...` to `dsa/topic-15-...`) and diagram file is being added as it is written. They are not checked or published yet.
  - The site builder and the diagram script now find the `dsa/` folder. Each topic's diagrams live in their own file, `site_builder/diagrams_dsa_NN.py`.
  - Nav links and the "Ctrl K" hint no longer wrap onto two lines.
- Why: You asked for a DSA section with the main interview topics, many pictures and real-world examples, in the same style as the Python lessons.
- Files: site_builder/build.py, site_builder/templates.py, site_builder/diagrams.py, site_builder/diagrams_dsa_01.py, site_builder/assets/app.js, site_builder/assets/style.css, dsa/README.md, dsa/topic-01-big-o/lesson.md, dsa/topic-01-big-o/practice.md, dsa/topic-01-big-o/images/*.svg, README.md
- Checked: All Topic 1 code runs and prints the outputs shown. All 18 diagrams were checked for overlaps. The site builds with 0 broken links. The navbar was checked at desktop width, and the menu at 375px phone width with no sideways scroll.

## 2026-12-18 — New logo, favicon and share image
- What changed:
  - New logo mark: a blue tile with a white `</>`, in the home page blue. It appears in the header next to "learningpython".
  - The favicon uses the same mark, in SVG, ICO and 32px PNG, plus a 180px icon for phones.
  - Added a 1200x630 share image, so a shared link shows the logo, the headline and the hero drawing.
- Why: You asked for a logo and favicon.
- Files: site_builder/templates.py, site_builder/assets/style.css, site_builder/assets/favicon.svg, favicon.ico, favicon-32.png, apple-touch-icon.png, og-image.png
- Checked: 0 broken links. All five icon and image files load. The logo looks right in light and dark themes.

## 2026-12-18 — Coloured, simpler diagrams, and 43 more of them
- What changed:
  - Diagrams now use soft colours, and each colour has one meaning everywhere:
    - blue: code and names
    - green: results
    - yellow: the one thing to look at
    - red: errors
    - purple: types and classes
    - orange: actions
    - gray: containers
  - Each diagram uses at most 3 colours. The dotted shading is gone almost everywhere. Dark mode gets darker versions of the same colours.
  - All 93 existing diagrams were recoloured and simplified. Long labels were shortened, and a few layout bugs were fixed (text running off the edge in dataframe, figure-axes, capstone and list-index).
  - Added 43 new simple diagrams, for 136 in total:
    - Days 1-7 (14): print sep/end, comments, naming rules, operator precedence, if/else, match, accumulator, while, for-else, list methods, tuples, dict changes, choosing a data structure, logic errors.
    - Days 8-17 (15): positional/keyword arguments, defaults, shared lists, *args, **kwargs, lambda, sort keys, raise, file modes, CSV DictReader, .env secrets, class vs instance attributes, super(), HTTP methods, yield.
    - Days 18-29 (14): list vs array, arange/linspace, joining arrays, random seeds, selecting columns, fill or drop missing values, .str cleaning, MAE, ColumnTransformer, saving with joblib, HTTP 404, response models, problem-solving steps, the debugging method.
  - The Day 7 debugging diagram now shows the lesson's own five steps.
  - The diagrams now live in three files by day: diagrams_w1.py, diagrams_w2.py and diagrams_w3.py.
- Why: You asked for simpler, clearer pictures, with colour that stays minimal and is not messy.
- Files: site_builder/diagrams.py, site_builder/diagrams_w1.py, site_builder/diagrams_w2.py, site_builder/diagrams_w3.py, site_builder/assets/art/*.svg, lesson.md files and their images/ folders
- Checked:
  - Every diagram was drawn to a picture file and looked at.
  - A clean copy of the site was built with all 136 diagrams and 0 broken links.
  - Checked in light and dark themes.
  - None of the 68 pages scrolls sideways at phone width.

## 2026-12-18 — 50 more lesson diagrams, and the Day 28 lesson page fixed
- What changed:
  - Added 50 new hand-drawn diagrams, so lessons now have 93 in all. Each one sits next to the idea it explains. Examples:
    - Days 1-7: f-strings, floor division and remainder, truth tables, truthy and falsy values, `range()`, `break` and `continue`, nested loops, `sort()` vs `sorted()`, `split()` and `join()`, the counting pattern, lists of dictionaries, reading a traceback.
    - Days 8-17: parameters and arguments, `print()` vs `return`, `map`/`filter`/`zip`, list comprehensions, the call stack, paths, JSON, modules, the main guard, `__init__` and `self`, composition, polymorphism, status codes, JSON responses, parametrize, fixtures, iterators, lazy generators.
    - Days 18-29: vectorised maths, 2-D indexing, boolean masks, reshape, the dot product, Series, `loc`/`iloc`, the cleaning workflow, pivot tables, features and target, `predict_proba`, the confusion matrix, feature scaling, one-hot encoding, URL parameters, Pydantic validation, two-sum with a dict, the sliding window, the two-day capstone plan.
  - The drawing script now loads extra diagram files, one for each group of lessons.
  - Fixed a bug: Day 28's folder is named "...interview-practice". The builder took its lesson page for a practice page, so the lesson page showed the practice content. The builder now records which kind of page each one is instead of guessing from the address.
- Why: You asked for more pictures to make the ideas easier to understand. The bug hid the whole Day 28 lesson.
- Files: site_builder/diagrams.py, site_builder/diagrams_w1.py, site_builder/diagrams_w2.py, site_builder/diagrams_w3.py, site_builder/build.py, 26 lesson.md files and their images/ folders
- Checked:
  - Every new diagram was drawn to a picture file and checked for text that overlaps or gets cut off.
  - All 93 show on the site, with 0 broken links.
  - Checked in light and dark themes.
  - None of the 68 pages scrolls sideways at phone width.
  - The Day 28 lesson now has its own title, its diagrams and its 7 runnable examples.

## 2026-12-18 — Colours for Common Errors tables and code in text
- What changed: In Common Errors tables, the wrong code is red, the error message is orange, the cause is purple and the fix is green. The column titles use the same colours. Code words in normal text and in other tables use the soft blue from the home page.
- Why: You asked for these to use the home page colours instead of plain grey.
- Files: site_builder/render.py, site_builder/assets/style.css
- Checked: 28 Common Errors tables changed. Checked on the Day 3 page in light and dark themes.

## 2026-12-18 — Colour-coded Key Terms tables
- What changed: In every Key Terms table, each row has its own colour from the home page tags (blue, green, purple, orange, pink, yellow). The code examples in the row use that colour, and a small dot of the same colour sits before each term.
- Why: The tables were all one grey and hard to scan.
- Files: site_builder/render.py, site_builder/assets/style.css
- Checked: 29 Key Terms tables changed. Checked on the Day 2 page in light and dark themes.

## 2026-12-18 — Calmer heading sizes and spacing on day pages
- What changed: The page title is a little smaller and less tightly spaced. Section titles ("Instructions", "5.2 Indexing") are now smaller than the page title and use a medium weight, with less empty space around them. The "Press Run" note uses the interface font instead of the reading font. There is more even spacing between the title, tabs and details line. "1 runnable examples" now reads "1 runnable example".
- Why: The section titles were bigger than the page title, and the fonts and spacing clashed.
- Files: site_builder/assets/style.css, site_builder/templates.py
- Checked: 0 broken links. Checked the Day 1 practice page at desktop and 375px width, with no sideways scroll.

## 2026-12-18 — Terminal commands in the code panel
- What changed: Blocks that hold only terminal commands now appear in the dark code panel, with a "Terminal" label and a Copy button. Examples are `pip install ...`, activating `.venv` and `python -c ...`. Comment lines such as "# Windows (PowerShell)" are shown in grey italics. Error messages and program output keep the light box.
- Why: Commands looked like program output. They should look like code that you copy and run.
- Files: site_builder/render.py
- Checked: 0 broken links. 24 command blocks across the course now use the code panel. Checked on the Day 20 page.

## 2026-12-18 — Folder layouts in the code panel
- What changed: Blocks that show a folder layout now appear in the dark code panel, with a "Folders" label and a Copy button. Notes such as "<- your script" are shown in grey italics. Program output still uses the light box.
- Why: The folder layouts looked like program output. They are something to read and copy.
- Files: site_builder/render.py, site_builder/assets/style.css
- Checked: 0 broken links. The folder layouts on 5 pages now use the code panel, including Day 20.

## 2026-12-18 — Academy-style home page, chapter-style sections, tick boxes, better dark mode
- What changed:
  - The home page now follows a learning-academy layout:
    - the headline on the left with a hand-drawn illustration on the right
    - a row of course numbers and quick-link cards
    - the four parts as grey cards
    - a "Run Python in your browser" section with its own drawing
    - eight featured lessons as cards with small line drawings
    - the course tracker, then "Keep learning" cards
  - Main buttons are blue.
  - Each lesson section now opens like a book chapter: a small number such as "5.2" above a large centred title, with wide space above and below.
  - Lesson text uses the Source Serif 4 font with more space between paragraphs.
  - Checklists ("[ ]") are now tick boxes that remember what you ticked.
  - Dark mode uses softer text, calmer tags and a code panel that stands apart from the page.
  - Fixed three contrast and spacing issues from the design scan.
- Why: You shared Notion pages as references for the layout, section headings and text, and said dark mode looked bad.
- Files: site_builder/templates.py, site_builder/build.py, site_builder/render.py, site_builder/diagrams.py, site_builder/assets/style.css, site_builder/assets/app.js, site_builder/assets/art/*.svg
- Checked: 0 broken links. Checked at 1024px and 375px wide in light and dark themes. None of the 68 pages scrolls sideways on a phone. 38 tick boxes on the Day 14 practice page work and are saved. The design scan is clean.

## 2026-12-18 — Dark editor-style code blocks
- What changed: Code blocks, practice editors and the Playground are now a dark editor panel with bright syntax colours, in both light and dark themes. Output boxes are white with a thin border, so results stand apart from code. The warm beige greys are now neutral greys.
- Why: You said the beige code block colour looked bad.
- Files: site_builder/assets/style.css, site_builder/editor/entry.js, site_builder/assets/editor.js
- Checked: Build has 0 broken links. Day 5 code runs, and the result shows inside the dark panel. Checked the Playground editor and both themes.

## 2026-12-18 — Calmer inline code and the old logo
- What changed: Code inside sentences (like `pd`) now uses the normal text colour instead of red, is sized to match the lesson font, and has tighter padding, so it no longer leaves a gap before punctuation. Removed the extra "Output" label inside output boxes, because the lesson already says "Output:" just above them. Brought back the old `</>` learningpython logo.
- Why: You said inline code looked bad in paragraphs and preferred the old logo.
- Files: site_builder/assets/style.css, site_builder/templates.py
- Checked: Build has 0 broken links. Checked in light and dark themes on Day 20.

## 2026-12-18 — Notion-style redesign and lesson diagrams
- What changed: Redesigned the whole website in a calm, document style. It is light by default, with a dark theme. It uses three fonts: Instrument Sans for the interface, the Newsreader serif for lesson text, and JetBrains Mono for code. The home page has a centred headline, a working lesson preview in an app window, three features with line icons, a book-style Contents in four parts (I to IV), and a course tracker table with coloured tags and a status for each day. Lesson pages open like a book chapter: the day number, a large centred title, and Lesson/Practice tabs. Notes are now grey callouts, tables are clean database tables, and a floating pill at the bottom shows the section you are reading, opens a list of all sections, and moves to the previous or next day. The code editor and code blocks use light and dark colour themes. Added 43 diagrams across 28 lessons (flowcharts, memory boxes, data grids, charts), drawn in a hand-drawn ink style with dotted shading and hand-lettered labels. They are drawn by `site_builder/diagrams.py`, saved as SVG files next to each lesson (so they show on GitHub too), and drawn inline on the site so they follow dark mode. Code no longer shows font ligatures (`>=` stays as typed).
- Why: You asked for a Notion-like page style and for diagrams that explain each idea with pictures.
- Files: site_builder/assets/style.css, site_builder/templates.py, site_builder/build.py, site_builder/assets/app.js, site_builder/editor/entry.js, site_builder/assets/editor.js, site_builder/diagrams.py, week-*/day-*/lesson.md, week-*/day-*/images/*.svg, README.md, .impeccable/config.json
- Checked: Build takes about 2 seconds for 69 pages, with 0 broken links. Checked at 1280px and 375px wide, in light and dark themes. All 68 pages fit a phone screen. Code runs on lesson pages, the Playground draws a chart, the 9 practice editors load, and Mark complete updates the Continue button. The design scan is clean.

## 2026-12-18 — Website design review fixes
- What changed: Removed the small uppercase labels above page titles and section headings (the breadcrumb and tabs already say where you are). Quote boxes now use a full border instead of a side bar. Small labels are at least 12px. Comments in PowerShell blocks have stronger contrast. Heading sizes step up more clearly on phones. Recorded two design-check exceptions in .impeccable/config.json: the Plus Jakarta Sans font (chosen to match free-dev-tools) and a table-padding false positive.
- Why: Fixes from the automated design check.
- Files: site_builder/templates.py, site_builder/build.py, site_builder/assets/style.css, .impeccable/config.json

## 2026-12-18 — Course website on GitHub Pages
- What changed: Added a website built from the notes, in the free-dev-tools design (dark and light themes, Plus Jakarta Sans and JetBrains Mono). Every Python example has Run, Edit and Copy buttons and runs in the browser with Pyodide (Python 3.14, NumPy, pandas, Matplotlib, Seaborn, scikit-learn). Charts appear under the code, `input()` opens a box, course datasets load on their own, and runaway loops stop after 10 seconds. Practice pages have a code editor under each exercise that saves as you type. Added a Playground with a CodeMirror editor (colours, line numbers, auto-indent, bracket matching), a filterable glossary, Ctrl+K search, progress tracking with "Mark day complete", a link checker, and a GitHub Actions workflow that builds and publishes the site.
- Why: Read the course as a website and practise without installing anything first.
- Files: site_builder/*, .github/workflows/deploy.yml, requirements-site.txt, .gitignore, README.md
- Checked: Build takes about 2 seconds for 69 pages; 0 broken links. In the browser, the Day 4, 20, 22, 23 and 25 examples were run in order: outputs matched the lesson text, charts rendered, and the only errors were the lessons' own error demos and template blocks.

## 2026-12-18 — Final fixes for Days 27–30
- What changed: Small corrections to the Day 27, Day 28 and Days 29–30 lessons, found during the final checks of their code examples.
- Why: Make every shown output match what the code really prints. Terms already taught on Days 25–26 were removed from the Days 27–30 Key Terms tables (they now point back), and the glossary was rebuilt.
- Files: GLOSSARY.md, week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md, day-28-interview-practice/lesson.md, day-29-30-capstone/lesson.md

## 2026-12-18 — Weeks 2 to 4 written (Days 8–30)
- What changed: Wrote all lessons and practice files for Days 8–30 in the same style as Week 1. Week 2: functions, comprehensions, exceptions, files, modules, virtual environment and Git setup, classes. Week 3: APIs, testing, generators and decorators, NumPy, pandas. Week 4: Matplotlib, Seaborn, an EDA project, scikit-learn, FastAPI, interview practice, and a two-day capstone. Added six practice datasets in datasets/ with a README, real chart images for the chart and ML days, and overview pages for Weeks 2–4. GLOSSARY.md was rebuilt and now has 676 terms. The project names in the week overviews match the practice files.
- Why: Complete the full 30-day course before the learner installs anything. Day 12 teaches the install steps.
- Files: README.md, GLOSSARY.md, datasets/*, week-1-basics/day-07-review/practice.md, week-2-structured-programs/**, week-3-professional-practices-data/**, week-4-visualisation-ml-project/**
- Checked: Every lesson example was run (Python 3.13 with the pinned library versions) and the shown outputs match. Practice expected outputs were checked against reference solutions, which are not in the repo. No emojis; all links work.

## 2026-12-18 — Rewrite notes in a clear, professional style
- What changed: Removed emojis and playful wording. Added correct Python terms, each defined the first time it appears, and a Key Terms table to each lesson. Added a writing style guide. Rewrote all of Week 1 (Days 1–7, lessons and practice), the main README, SETUP, HOW-TO-STUDY and the Week 1 overview. Added GLOSSARY.md with all 151 terms, each linked to the day it is taught. Currency now shows as "Rs." instead of the rupee symbol.
- Why: The learner asked for proper technical vocabulary, explained clearly, with no fun-style text.
- Files: docs/STYLE-GUIDE.md, GLOSSARY.md, README.md, SETUP.md, HOW-TO-STUDY.md, week-1-basics/README.md, week-1-basics/day-01 to day-07 (lesson.md and practice.md)
- Checked: All lesson examples were run on Python 3.13; shown outputs match. No emojis remain; all links work.

## 2026-12-18 — Week 1 notes and repo setup
- What changed: Created the course repo. Added main README with a 30-day progress tracker, SETUP guide, HOW-TO-STUDY guide (daily routine, rules, mistakes to avoid), and full Week 1 (Days 1–7). Each day has `lesson.md` (notes, real-world examples, mistakes, cheat sheet, quiz), `practice.md` (8 exercises with hints only + a mini build), and an empty `my-code/` folder.
- Why: Learn Python from zero in 30 days without videos, then move into AI/ML libraries. Week 1 is ready for review before Weeks 2–4 are written.
- Files: README.md, SETUP.md, HOW-TO-STUDY.md, .gitignore, commit_history.md, week-1-basics/**
- Checked: Every runnable lesson example was executed with Python 3.13 and its output matched the notes.
