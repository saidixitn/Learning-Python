# Learning Python: 30 Days from Zero to AI-Ready

A self-study course that teaches Python from the beginning, without videos. Each day contains written notes, practice exercises with hints, and a small project. The first two weeks cover the core language. The last two weeks cover the libraries used in data science and AI: NumPy, pandas, Matplotlib, Seaborn, scikit-learn and FastAPI.

By Day 30 you should be able to write Python programs on your own, analyse data, train a simple machine learning model, and serve it through an API.

**Read it as a website:** [saidixitn.github.io/Learning-Python](https://saidixitn.github.io/Learning-Python/). Every example has a Run button: Python runs in your browser, with no install. There is also a Playground for your own experiments, a searchable glossary, and a **Mark day complete** button. Create a free account to keep your progress on any device and to see where other learners are on the People board.

---

## Course Outline

| Week | Theme | Outcome |
|---|---|---|
| [Week 1](week-1-basics/) | Python Fundamentals | Store data, make decisions, repeat actions, and build small command-line programs |
| [Week 2](week-2-structured-programs/) | Structured Programs | Functions, files, exceptions and classes: code that is organised and reusable |
| [Week 3](week-3-professional-practices-data/) | Professional Practices and Data | APIs, testing, NumPy and pandas |
| [Week 4](week-4-visualisation-ml-project/) | Visualisation, Machine Learning and Final Project | Matplotlib, Seaborn, scikit-learn, FastAPI, and a portfolio project |

**Interview track: [DSA for interviews](dsa/).** 15 topics on data structures and algorithms, from Big O to graphs and dynamic programming. Each has a lesson full of diagrams, runnable Python and real-world examples, plus hint-only interview practice. You can start it any time after Week 2, alongside the main course or after it.

---

## Repository Structure

```
Learning-Python/
├── README.md            Course overview and progress tracker
├── SETUP.md             Installation steps (complete this first)
├── HOW-TO-STUDY.md      Daily routine, study rules, and common mistakes
├── GLOSSARY.md          Every technical term in the course, with definitions
├── commit_history.md    Record of every change to this repository
├── docs/
│   └── STYLE-GUIDE.md   How the lessons are written
├── datasets/            CSV files used in Weeks 3 and 4
├── dsa/                 DSA interview track: README.md plus topic-01-big-o/ ... topic-15-tries-union-find/,
│                        each with lesson.md, practice.md and images/ (create a my-code/ folder for your code)
├── site_builder/        Builds the website from these notes (see below)
├── requirements-site.txt  Libraries needed only to build the website
├── supabase/            Accounts and the People board: migrations, config and setup steps
├── week-1-basics/
│   ├── README.md        Week overview
│   └── day-01-hello-python/
│       ├── lesson.md    Notes: explanations, examples, key terms, self-check
│       ├── practice.md  Exercises with hints, and a project
│       ├── images/      Diagrams used in the lesson
│       └── my-code/     Your own code
├── week-2-structured-programs/
├── week-3-professional-practices-data/
└── week-4-visualisation-ml-project/
```

**Libraries:** Week 1 needs only Python. On Day 12 you create a virtual environment and install the libraries used in Weeks 3 and 4 (NumPy, pandas, Matplotlib, Seaborn, scikit-learn, FastAPI and others). The lesson gives every step.

Each day has the same three parts:

1. **`lesson.md`**: the notes. Read them and type every example yourself.
2. **`practice.md`**: eight exercises at three levels of difficulty, with hints but no solutions, followed by a project.
3. **`my-code/`**: where you save your work. Commit and push it every day.

---

## The Website

The website is built from the Markdown notes by a small Python script, `site_builder/`. GitHub Actions rebuilds and publishes it on every push to `main` (`.github/workflows/deploy.yml`). You only ever edit the `.md` files.

| Part | What it does |
|---|---|
| `site_builder/build.py` | Turns every `.md` file into a page, plus search, sitemap and the link check |
| `site_builder/render.py` | Markdown to HTML, colour-coded code, Run buttons |
| `site_builder/templates.py` | The HTML for each page type |
| `site_builder/diagrams.py` | Draws the lesson diagrams (SVG, hand-drawn ink style) into each day's `images/` folder and links them in the lesson. Run `python -m site_builder.diagrams` after changing one |
| `site_builder/diagrams_dsa_NN.py` | The diagrams for DSA topic NN, one file per topic, drawn by the same command |
| `site_builder/diagrams_extra_wN.py` | More diagrams for Week N, drawn by the same command. `python -m site_builder.diagrams --only MODULE` redraws one file and touches only its lessons |
| `site_builder/assets/` | Styles, scripts, and `runner.js`, which runs Python in the browser with Pyodide |
| `site_builder/editor/` | Source for `assets/editor.js`, the code editor (CodeMirror 6). Rebuild it only to change the editor: `npm ci && npm run build` |
| `site_builder/terms.py` | Turns glossary terms in the text into dotted-underlined words that explain themselves on hover |
| `site_builder/xref.py` | Turns plain "Day 7", "Topic 3" and "Section 5" into links, and writes the short previews shown when you hover a link to another page |
| `site_builder/pyref.py` | Plain-English help for every built-in, method, keyword, operator, module and error used in the course, shown when you hover it inside code |
| `site_builder/assets/explain.js` | The hover help in code, format codes, slices, error names in output, variable values after Run, output-to-line links, link previews, and diagram-to-code highlights |
| `site_builder/assets/account.js` | Sign in, saved progress and the People board, using Supabase. Off until `site_builder/auth_config.json` has a project URL and key: see [supabase/README.md](supabase/README.md) |

To preview it on your own computer (after Day 12):

```powershell
pip install -r requirements-site.txt
python -m site_builder build --base /
python -m http.server 8000 --directory _site
```

Then open http://localhost:8000. Run `python -m site_builder check` to find broken links.

---

## How to Begin

1. Complete [SETUP.md](SETUP.md) (about 30 minutes). To start reading straight away, open the website; you need the setup before the first practice exercises.
2. Read [HOW-TO-STUDY.md](HOW-TO-STUDY.md).
3. Start [Day 1](week-1-basics/day-01-hello-python/lesson.md).

When you need a code review, send your code to Claude with `Day N review` (see [Working with Claude as your tutor](HOW-TO-STUDY.md#working-with-claude-as-your-tutor)). You will receive feedback and hints, not complete answers.

---

## Progress Tracker

A day is complete when you have finished its practice and scored at least 4 out of 5 on its self-check. On the website, select **Mark day complete** at the end of the day. In your own copy of this file, change `[ ]` to `[x]`.

### Week 1: Python Fundamentals
- [ ] Day 1: Your First Programs, Variables and f-strings
- [ ] Day 2: Numbers, Text and User Input
- [ ] Day 3: Making Decisions
- [ ] Day 4: Loops
- [ ] Day 5: Lists and Tuples
- [ ] Day 6: Dictionaries and Sets
- [ ] Day 7: Review, Exceptions and Debugging

### Week 2: Structured Programs
- [ ] Day 8: Functions
- [ ] Day 9: Advanced Function Arguments and Comprehensions
- [ ] Day 10: Exception Handling
- [ ] Day 11: File Input and Output (Text, CSV, JSON)
- [ ] Day 12: Modules, Packages, Virtual Environments and Git
- [ ] Day 13: Object-Oriented Programming, Part 1
- [ ] Day 14: Object-Oriented Programming, Part 2, and Week 2 Review

### Week 3: Professional Practices and Data
- [ ] Day 15: Working with APIs
- [ ] Day 16: Testing, Type Hints and Docstrings
- [ ] Day 17: Iterators, Generators and Decorators
- [ ] Day 18: NumPy, Part 1
- [ ] Day 19: NumPy, Part 2
- [ ] Day 20: pandas, Part 1
- [ ] Day 21: pandas, Part 2

### Week 4: Visualisation, Machine Learning and Final Project
- [ ] Day 22: Data Visualisation with Matplotlib
- [ ] Day 23: Statistical Visualisation with Seaborn
- [ ] Day 24: Exploratory Data Analysis Project
- [ ] Day 25: Machine Learning with scikit-learn, Part 1
- [ ] Day 26: Machine Learning with scikit-learn, Part 2
- [ ] Day 27: FastAPI and Pydantic
- [ ] Day 28: Interview Practice and Debugging
- [ ] Days 29–30: Capstone Project: Used Car Price Estimator
