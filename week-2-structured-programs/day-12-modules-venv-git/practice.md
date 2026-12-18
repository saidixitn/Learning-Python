# Day 12: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 12 review`.
- Save Python exercises in `my-code/` as `ex1.py`, `ex2.py`, and so on. Exercises 3, 4 and 8 use several files; create a subfolder for each (`my-code/ex3/`, `my-code/ex4/`, `my-code/ex8/`) and run the main file from there, for example `cd my-code\ex3` then `python use_converters.py` (on macOS, `cd my-code/ex3`).
- Exercises 5 and 7 are terminal exercises. Do them in folders **outside** the course repository, as described, so that they do not interfere with it.
- Complete Section 13 of the lesson (the setup for Weeks 3 and 4) before the project.
- Never name a file after a module you import (`random.py`, `statistics.py`, `json.py`).

---

## Level 1: Fundamentals

### Exercise 1: Dice simulator with a seed

Use the `random` module. Set the seed to `2026`, then roll two six-sided dice five times. Print each roll and, at the end, the average total.

Expected output:

```
Roll 1: 1 + 3 = 4
Roll 2: 5 + 5 = 10
Roll 3: 6 + 1 = 7
Roll 4: 2 + 5 = 7
Roll 5: 5 + 5 = 10
Average total: 7.6
```

Run the program three times: the output must be identical each time. Then remove the seed line and run it again to see the difference.

<details><summary>Hint 1</summary>

Call `random.seed(2026)` once, before the loop. Inside the loop, call `random.randint(1, 6)` twice per roll, first die first.
</details>

<details><summary>Hint 2</summary>

Keep a running total of all five roll totals (the accumulator pattern) and divide it by 5 after the loop.
</details>

---

### Exercise 2: Course countdown

Use `date` and `timedelta` from the `datetime` module. The course started on 8 December 2026. To make the output predictable, treat "today" as the fixed date 19 December 2026 (do not use `date.today()` yet). Day 1 is the start date itself, and the course has 30 days.

Expected output:

```
Course started : 08 December 2026
Today is day   : 12
Days remaining : 18
Course ends    : Wednesday, 06 January 2027
```

When it works, replace the fixed date with `date.today()` and check your own progress.

<details><summary>Hint 1</summary>

Subtracting two dates gives a `timedelta`; its `.days` attribute is a whole number. On the start date itself, the difference is 0, but it is day 1.
</details>

<details><summary>Hint 2</summary>

Day 30 is 29 days after day 1. In `strftime()`, `%A` gives the full weekday name, `%d` the day with two digits, `%B` the full month name and `%Y` the year.
</details>

---

### Exercise 3: Your own module

In `my-code/ex3/`, create a module `converters.py` with three functions:

- `celsius_to_fahrenheit(celsius)`: returns `celsius * 9 / 5 + 32`
- `km_to_miles(km)`: returns the distance in miles (1 km = 0.621371 miles), rounded to 2 decimal places
- `kg_to_pounds(kg)`: returns the weight in pounds (1 kg = 2.20462 lb), rounded to 2 decimal places

Add a main guard at the end of `converters.py` that prints one quick check of each function. Then create `use_converters.py` in the same folder, import the module with the alias `conv`, and print:

```
0 C = 32.0 F
25 C = 77.0 F
37 C = 98.6 F
100 C = 212.0 F
42.2 km = 26.22 miles
70 kg = 154.32 lb
```

The quick checks from the main guard must **not** appear in this output. Run `converters.py` directly to confirm that they appear there.

<details><summary>Hint 1</summary>

`import converters as conv`, then `conv.celsius_to_fahrenheit(25)`. Use a `for` loop over the list `[0, 25, 37, 100]` for the temperatures.
</details>

<details><summary>Hint 2</summary>

Everything inside `if __name__ == "__main__":` runs only when the file itself is run, because only then is `__name__` equal to `"__main__"`.
</details>

---

## Level 2: Application

### Exercise 4: A text analysis package

In `my-code/ex4/`, create a package named `textkit` with this structure:

```
ex4/
├── analyse.py
└── textkit/
    ├── __init__.py
    ├── cleaning.py
    └── stats.py
```

- `cleaning.py`: a function `clean_words(text)` that lowercases the text, splits it into words, removes punctuation from both ends of each word, and returns the list of non-empty words.
- `stats.py`: a function `top_words(words, n)` that returns the `n` most common words as `(word, count)` tuples, and a function `average_word_length(words)` rounded to 2 decimal places.
- `analyse.py`: reads `day-11-files/sample-files/article.txt` (build the path from `Path(__file__)`) and prints the report below.

Expected output (when two words have the same count, they appear in the order they first occur in the text, which is what `Counter` gives you):

```
Words: 55
Unique words: 43
Average word length: 5.33
Top 3 words:
  is: 4
  python: 3
  it: 2
```

<details><summary>Hint 1</summary>

The `string` module has a constant `string.punctuation` that contains every punctuation character. `word.strip(string.punctuation)` removes them from both ends.
</details>

<details><summary>Hint 2</summary>

`collections.Counter` has a method that does exactly what `top_words()` needs. In `analyse.py`, use `from textkit.cleaning import clean_words` and `from textkit import stats`.
</details>

<details><summary>Hint 3</summary>

`Path(__file__).parent` is the `ex4` folder itself. From there, go up three more levels to reach `week-2-structured-programs`, the folder that contains `day-11-files`: `ex4` to `my-code` to `day-12-modules-venv-git` to `week-2-structured-programs`. Each `.parent` goes up one level.
</details>

---

### Exercise 5: Virtual environment drill

This exercise is done in the terminal, in a practice folder outside the course repository. Perform each step and check the expected result before moving on. Write the commands you used in `my-code/ex5_notes.txt`. The paths below are for Windows; the macOS version is in brackets.

1. Create the folder `Documents\venv-practice` (macOS: `Documents/venv-practice`) and move into it with `cd`.
2. Create a virtual environment named `.venv`. Confirm that the folder `.venv\Scripts` contains `python.exe` and `Activate.ps1` (macOS: `.venv/bin` contains `python` and `activate`).
3. Activate it. The prompt must start with `(.venv)`.
4. Run `python -c "import sys; print(sys.prefix)"`. The path must end in `venv-practice\.venv` (macOS: `venv-practice/.venv`).
5. Install `requests` version `2.34.2`. The last line must start with `Successfully installed`.
6. Run `python -m pip list`. You should see `requests` and its four dependencies, plus `pip`.
7. Save the installed packages to `requirements.txt` with `pip freeze`, using the UTF-8 form from the lesson (on macOS, the `>` form is fine). Open the file and confirm that it contains a line `requests==2.34.2`.
8. Deactivate. Run `python -c "import requests"` and note what happens (the result depends on whether `requests` is installed globally on your computer).
9. Delete the `.venv` folder, create a new environment, activate it, and install everything from `requirements.txt` with one command. Confirm with `python -m pip list` that the same packages are back.

Step 9 is the most important: an environment is disposable, and `requirements.txt` recreates it exactly.

<details><summary>Hint 1</summary>

All the commands are in Sections 8, 9 and 10 of the lesson. Use `python -m pip`, not `pip`.
</details>

<details><summary>Hint 2</summary>

To delete a folder in PowerShell: `Remove-Item -Recurse -Force .venv`. On macOS: `rm -rf .venv` (this deletes immediately, without the Trash, so check the folder name before pressing Enter). Deactivate first, otherwise Windows may refuse to delete files that are in use.
</details>

---

### Exercise 6: Settings from a `.env` file

Make sure the course environment is active (this exercise needs `python-dotenv`). In the **root of the course repository** (the `Learning-Python` folder), create a `.env` file:

```
STUDENT_NAME=Arjun
DAILY_GOAL_HOURS=3
SECRET_TOKEN=practice-token-not-real
```

Write `my-code/ex6.py` that loads the file with `load_dotenv()` and prints the settings. The token must never be printed in full: show only its first 4 characters, followed by one `*` for each remaining character.

Expected output (with the values above):

```
Student: Arjun
Daily goal: 3 hours
30-day total: 90 hours
Token: prac*******************
```

Then:

1. Run `git status` and confirm that `.env` does **not** appear. If it does, stop and fix `.gitignore` before committing anything.
2. Create `.env.example` in the repository root with the same names and placeholder values, and confirm that it **does** appear in `git status`.
3. Remove the `DAILY_GOAL_HOURS` line from `.env` and make your program fall back to a default of 2 hours.

<details><summary>Hint 1</summary>

`os.getenv()` always returns a string or `None`. Convert the hours with `int()` before multiplying.
</details>

<details><summary>Hint 2</summary>

Slicing gives the first 4 characters: `token[:4]`. String repetition gives the stars: `"*" * count`, where `count` is the length of the token minus 4.
</details>

---

## Level 3: Challenge

### Exercise 7: Git from the beginning

Create the folder `Documents\git-practice` (macOS: `Documents/git-practice`), outside the course repository, and open a terminal in it. Never run `git init` inside `Learning-Python` or any of its subfolders: that would create a repository inside a repository.

1. Run `git init`.
2. Create `.gitignore` first, containing `.venv/`, `__pycache__/` and `.env`.
3. Create `greet.py` with a function `greet(name)` that returns `f"Hello, {name}"`, and a main guard that prints `greet("Riya")`.
4. Run `git status`, stage both files, and commit with the message `Add greet function and gitignore`.
5. Change the greeting to `f"Hello, {name}. Welcome back."`. Run `git diff` and read the output: lines starting with `-` were removed and lines starting with `+` were added. Commit with a message that describes the change.
6. Create a `.env` file with any content. Run `git status` and confirm that Git does not list it.
7. Add a `README.md` with two lines: what the project does and how to run it. Commit it.
8. Run `git log --oneline`. You should see three commits, newest first.

Sample output of step 8 (your commit IDs and messages will differ):

```
4c1e9a2 Add README with run instructions
b7d03f5 Change greeting to welcome returning users
e19a6c8 Add greet function and gitignore
```

Optional: create an empty repository on GitHub and push this practice repository to it with the three commands from "Connecting to GitHub" in Section 12.

<details><summary>Hint 1</summary>

`git status` is your guide. Run it before and after every `git add` and `git commit` to see how the files move between "untracked", "staged" and "committed".
</details>

<details><summary>Hint 2</summary>

If `git commit` reports `Please tell me who you are`, you have not set `user.name` and `user.email` yet. See "One-time setup" in Section 12.
</details>

---

### Exercise 8: Fix the imports

Create this structure in `my-code/ex8/`:

```
ex8/
├── main.py
├── score_tools.py
├── statistics.py
└── formatting/
    ├── __init__.py      (empty)
    └── report.py
```

`score_tools.py`:

```python
def average(scores):
    return sum(scores) / len(scores)


def grade(score):
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    return "C"


print("Testing score_tools")
print(average([10, 20, 30]))
```

`statistics.py`:

```python
def spread(scores):
    return max(scores) - min(scores)
```

`formatting/report.py`:

```python
def line(name, value):
    return f"{name:<10}{value:>8}"
```

`main.py`:

```python
import statistics

from Formatting.report import line
from score_tools import averge, grade
from statistics import spread

scores = [72, 85, 91, 64, 85]

print(line("Average", averge(scores)))
print(line("Median", statistics.median(scores)))
print(line("Spread", spread(scores)))
print(line("Grade", grade(averge(scores))))
```

The program contains **four** bugs. Three raise exceptions; the fourth prints lines that do not belong in the output. Run `main.py`, read the last line of each error, fix one bug at a time, and run again.

Expected output after all fixes:

```
Average       79.4
Median          85
Spread          27
Grade            B
```

<details><summary>Hint 1</summary>

Import names are case-sensitive, even on Windows, where file names are not.
</details>

<details><summary>Hint 2</summary>

`main.py` needs the standard library `statistics` module (for `median`) and also the local `spread` function. Both cannot be called `statistics`. Rename the local file, update the import, and delete the `__pycache__` folder.
</details>

<details><summary>Hint 3</summary>

The two extra lines at the top come from `score_tools.py`. Importing a module runs all of its top-level code. Which pattern from Section 4 prevents that?
</details>

---

## Project: Expense Tracker, Organised

Reorganise the Day 11 expense tracker into a professional project layout, with a package, an entry point, a pinned `requirements.txt`, a `.env` setting and a README. The program's behaviour stays almost the same; the structure changes.

Create the project in `my-code/expense-tracker/`. It is committed as part of the course repository, so do **not** run `git init` inside it.

**Target layout**

```
expense-tracker/
├── .env                    MONTHLY_BUDGET=5000 (not committed)
├── .env.example            MONTHLY_BUDGET=10000
├── README.md
├── requirements.txt        python-dotenv==1.2.4
├── data/                   created by the program; holds expenses.json and expenses.csv
└── src/
    ├── main.py             entry point: menu and user input
    └── expense_tracker/
        ├── __init__.py
        ├── storage.py      load_expenses(path), save_expenses(path, expenses), export_csv(path, expenses)
        └── reports.py      list_expenses(expenses), show_summary(expenses, budget)
```

**Requirements**

- [ ] The layout matches the target above
- [ ] `storage.py` and `reports.py` contain no `input()` calls; all user interaction happens in `main.py`
- [ ] The storage functions receive the file path as a parameter instead of building it themselves, so they can be reused and tested with any path
- [ ] `main.py` builds all paths from `Path(__file__)`, so `python src/main.py` works when run from the project folder and from any other folder
- [ ] `main.py` loads `MONTHLY_BUDGET` from `.env` with `python-dotenv`, with a default of `10000` if it is missing
- [ ] The summary shows the remaining budget
- [ ] `main.py` ends with a main guard that calls `main()`
- [ ] `save_expenses()` creates the `data` folder if it does not exist
- [ ] `.env` does not appear in `git status`; `.env.example` does
- [ ] `README.md` explains what the program does, how to set it up (`.env` from `.env.example`, install from `requirements.txt`) and how to run it

**Sample run** (from the `expense-tracker` folder, with two expenses saved earlier)

```
python src/main.py
```

```
Loaded 2 expenses. Monthly budget: Rs. 5000.00

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 1
Date (YYYY-MM-DD): 2026-12-18
Description: Lunch
Category: Food
Amount (Rs.): 180
Expense saved.

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 3
food       Rs.   820.00
travel     Rs.   200.00
total      Rs.  1020.00
Budget: Rs. 5000.00 | Remaining: Rs. 3980.00

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 4
Exported 3 expenses to data/expenses.csv

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 5
Goodbye.
```

<details><summary>Hint 1</summary>

Start by copying your Day 11 functions into the new files, then fix the imports. In `main.py`, `from expense_tracker import reports, storage` works because Python searches the folder of the script you run (`src/`) first.
</details>

<details><summary>Hint 2</summary>

`main.py` is in `src/`, so the project folder is `Path(__file__).parent.parent`. Build `PROJECT_ROOT / "data" / "expenses.json"` from it, and pass `PROJECT_ROOT / ".env"` to `load_dotenv()`.
</details>

<details><summary>Hint 3</summary>

`Path` objects have a method that creates a folder: `path.parent.mkdir(exist_ok=True)`. With `exist_ok=True`, it does nothing if the folder already exists.
</details>

**Extensions**

1. Add a `__version__ = "1.0.0"` constant to `expense_tracker/__init__.py` and print it in the first line of the program.
2. Add a `DATA_FILE` setting to `.env` so the file name of the expense data can be changed without editing code.
3. Move the menu code into its own module, `expense_tracker/cli.py`, so that `main.py` contains only the main guard and one function call.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Project completed and committed (without `.env`)
- [ ] Course virtual environment created in the repository root and selected in VS Code
- [ ] `requirements.txt` created in the repository root, installed, and committed
- [ ] `check_setup.py` prints `All libraries imported successfully`
- [ ] I can explain the difference between a module and a package, and between the standard library and a third-party package
- [ ] I can explain why `.venv` and `.env` are never committed
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

Next: [Day 13: Object-Oriented Programming, Part 1](../day-13-oop-part-1/lesson.md)
