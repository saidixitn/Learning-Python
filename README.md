# Learning Python: 30 Days from Zero to AI-Ready

A free, self-study course that teaches Python from zero, with written notes instead of videos. Each day has notes, practice exercises with hints, and a small project. Weeks 1 and 2 teach the Python language. Weeks 3 and 4 teach the libraries used in data science and AI: NumPy, pandas, Matplotlib, Seaborn, scikit-learn and FastAPI.

By Day 30 you can write Python programs on your own, analyse data, train a simple machine learning model, and share it through an API.

**Read it as a website:** [saidixitn.github.io/Learning-Python](https://saidixitn.github.io/Learning-Python/). Every example has a **Run** button, so you can run Python in your browser without installing anything. The site also has a Playground, a searchable glossary and a **Mark day complete** button. A free account saves your progress on any device and shows you on the People board.

If you have not programmed before, read [Start Here: Python from Zero](start-here/lesson.md) first. It defines the core concepts and terms that the daily lessons build on.

---

## Course Outline

| Week | Theme | Outcome |
|---|---|---|
| [Week 1](week-1-basics/) | Python Fundamentals | Store data, make decisions, repeat actions, and build small command-line programs |
| [Week 2](week-2-structured-programs/) | Structured Programs | Functions, files, exceptions and classes: code that is organised and reusable |
| [Week 3](week-3-professional-practices-data/) | Professional Practices and Data | APIs, testing, NumPy and pandas |
| [Week 4](week-4-visualisation-ml-project/) | Visualisation, Machine Learning and Final Project | Matplotlib, Seaborn, scikit-learn, FastAPI, and a portfolio project |

**Interview track: [DSA for interviews](dsa/).** 15 topics on data structures and algorithms, from Big O to graphs and dynamic programming. Each topic has a lesson with diagrams and runnable code, and practice with hints. Start it any time after Week 2.

---

## Repository Structure

```
Learning-Python/
├── README.md            Course overview and progress tracker
├── SETUP.md             Installation steps (complete this first)
├── HOW-TO-STUDY.md      Daily routine, study rules, and common mistakes
├── start-here/          Core concepts and terms, for readers new to programming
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

**Libraries:** Week 1 needs only Python. On Day 12 you install the libraries for Weeks 3 and 4, step by step.

Each day has three parts:

1. **`lesson.md`**: the notes. Type every example yourself.
2. **`practice.md`**: eight exercises with hints (no solutions), then a project.
3. **`my-code/`**: your own code. Commit and push it every day.

---

## The Website

This section is for people who maintain the course. Learners can skip it.

`site_builder/` turns the Markdown notes into the website. GitHub Actions rebuilds and publishes it on every push to `main` (`.github/workflows/deploy.yml`). To change the course, edit the `.md` files.

| Part | What it does |
|---|---|
| `site_builder/build.py` | Turns every `.md` file into a page, plus search, sitemap and the link check |
| `site_builder/render.py` | Markdown to HTML, colour-coded code, Run buttons |
| `site_builder/templates.py` | The HTML for each page type |
| `site_builder/diagrams.py` | Draws the lesson diagrams (SVG) into each day's `images/` folder. Run `python -m site_builder.diagrams` after changing one |
| `site_builder/diagrams_dsa_NN.py` | The diagrams for DSA topic NN, drawn by the same command |
| `site_builder/diagrams_extra_wN.py` | More diagrams for Week N. `python -m site_builder.diagrams --only MODULE` redraws one file |
| `site_builder/assets/` | Styles, scripts, and `runner.js`, which runs Python in the browser with Pyodide |
| `site_builder/editor/` | Source for `assets/editor.js`, the code editor (CodeMirror 6). Rebuild it only to change the editor: `npm ci && npm run build` |
| `site_builder/terms.py` | Underlines glossary terms in the text and shows their meaning on hover |
| `site_builder/xref.py` | Turns plain "Day 7", "Topic 3" and "Section 5" into links, with a preview on hover |
| `site_builder/pyref.py` | Plain-English help for the built-ins, methods, keywords, modules and errors in the course, shown on hover in code |
| `site_builder/verify.py` | Runs every lesson's examples and checks they still print what the page shows (`python -m site_builder verify`) |
| `site_builder/assets/explain.js` | The hover help in code and output, variable values after Run, and links between diagrams and code |
| `site_builder/assets/account.js` | Sign in, saved progress and the People board, using Supabase. Off until `site_builder/auth_config.json` has a project URL and key: see [supabase/README.md](supabase/README.md) |

To preview it on your own computer (after Day 12):

```powershell
pip install -r requirements-site.txt
python -m site_builder build --base /
python -m http.server 8000 --directory _site
```

Then open http://localhost:8000. Run `python -m site_builder check` to find broken links, and `python -m site_builder verify` to check that every example still prints its stated output.

---

## How to Begin

1. If you have not programmed before, read [Start Here](start-here/lesson.md).
2. Complete [SETUP.md](SETUP.md) (about 30 minutes). You can read the website without it, but you need it for the practice exercises.
3. Read [HOW-TO-STUDY.md](HOW-TO-STUDY.md).
4. Start [Day 1](week-1-basics/day-01-hello-python/lesson.md).

For a code review, send your code to Claude with `Day N review` (see [Working with Claude as your tutor](HOW-TO-STUDY.md#working-with-claude-as-your-tutor)). You get feedback and hints, not full answers.

---

## Progress Tracker

A day is complete when you finish its practice and score at least 4 out of 5 on its self-check. Then select **Mark day complete** on the website, or change `[ ]` to `[x]` in your own copy of this file.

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
