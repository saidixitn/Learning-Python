# Day 12: Modules, Packages, Virtual Environments and Git

Until now, each program has been a single file that uses only what Python provides by default. Professional projects are different. They are split into several files, they use libraries written by other people, such as pandas and scikit-learn, and their history is tracked with Git. This lesson teaches the tools that make that possible: modules and packages for organising code, `pip` and virtual environments for installing libraries safely, `.env` files for keeping secrets out of code, and Git for saving and sharing your work. At the end of the lesson you will create the virtual environment and install the libraries you need for Weeks 3 and 4.

**Time:** about 3 hours, plus 15 to 30 minutes for the setup at the end (mostly download time)

## Objectives

By the end of this lesson you will be able to:

- Import modules in three ways and explain what a namespace is
- Use common standard library modules: `math`, `random`, `statistics`, `datetime` and `collections`
- Split a program into your own modules and packages
- Explain `if __name__ == "__main__":` and use it correctly
- Create, activate and deactivate a virtual environment, in PowerShell on Windows or in the Terminal on macOS
- Install packages with `pip` and record them in a `requirements.txt` file with pinned versions
- Keep API keys out of your code with a `.env` file and `python-dotenv`
- Use the basic Git workflow: `init`, `status`, `add`, `commit`, `push`, and `.gitignore`
- Organise a small project in a standard layout

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Module** | A Python file whose functions, classes and variables can be used by other code | `math`, `pricing.py` |
| **`import` statement** | A statement that loads a module and makes its contents available | `import math` |
| **Standard library** | The collection of modules that is installed together with Python | `math`, `json`, `csv`, `random` |
| **Namespace** | A collection of names that belong to one module; you reach them with a dot, so names from different modules never clash | `math.pi` |
| **Alias** | An alternative name given to a module or name with `as` | `import pandas as pd` |
| **Seed** | The starting value of a random number generator; the same seed always produces the same sequence | `random.seed(42)` |
| **Shadowing** | A file or variable with the same name as a module hides that module from `import` | a file named `random.py` |
| **`__name__`** | A special variable that holds a module's name, or `"__main__"` when the file is run directly | `print(__name__)` |
| **Main guard** | The block `if __name__ == "__main__":`, whose code runs only when the file is run directly, not when it is imported | quick tests at the end of a module |
| **Entry point** | The file you run to start a program | `main.py` |
| **Package** | A folder that contains modules and an `__init__.py` file, imported with dotted names | `toolkit.money` |
| **`__init__.py`** | A file that marks a folder as a regular package; it runs when the package is first imported | `toolkit/__init__.py` |
| **`__pycache__`** | A folder where Python stores compiled versions of imported modules so that they load faster next time | `__pycache__/pricing.cpython-313.pyc` |
| **Third-party package** | A package written by someone other than the Python core team, installed separately | pandas, requests |
| **PyPI** | The Python Package Index: the official online repository of third-party packages | pypi.org |
| **pip** | The standard tool that downloads and installs packages from PyPI | `python -m pip install requests` |
| **Dependency** | A package that your project needs in order to run | pandas in a data project |
| **Virtual environment** | An isolated folder with its own Python executable and its own installed packages, used by one project | `.venv` |
| **Activate** | To switch the current terminal to a virtual environment's `python` and `pip` | `.venv\Scripts\Activate.ps1` |
| **Execution policy** | A PowerShell security setting that decides whether script files are allowed to run | `RemoteSigned` |
| **`requirements.txt`** | A text file that lists a project's dependencies, one per line | `pandas==3.1.2` |
| **Version pinning** | Fixing the exact version of each dependency with `==`, so every installation is identical | `numpy==2.5.5` |
| **Semantic versioning** | A version format `MAJOR.MINOR.PATCH`, where a change in MAJOR signals changes that can break existing code | `2.5.5` |
| **Environment variable** | A named text value set outside the program, by the operating system or the terminal, that the program can read | `os.getenv("API_KEY")` |
| **`.env` file** | A local text file of `NAME=value` lines that holds environment variables such as API keys; never committed | `WEATHER_API_KEY=abc123` |
| **`python-dotenv`** | A third-party package that loads the variables in a `.env` file into the environment | `load_dotenv()` |
| **Version control** | A system that records changes to files over time, so you can review the history and return to any earlier state | Git |
| **Git** | The most widely used version control system | `git commit` |
| **Repository** | A project folder tracked by Git, including its complete history | `Learning-Python` |
| **Commit** | A saved snapshot of the staged changes, with a message, an author and a date | `git commit -m "Add CSV export"` |
| **Staging area** | The set of changes selected for the next commit | `git add report.py` |
| **Remote** | A copy of the repository stored on another computer, usually GitHub | `origin` |
| **Push** | To upload your local commits to the remote | `git push` |
| **`.gitignore`** | A file that lists patterns of files and folders that Git should not track | `.venv/`, `.env` |
| **Project layout** | The standard arrangement of folders and files in a project | `src/`, `tests/`, `README.md` |

## Recall

1. What does `{name: len(name) for name in ["Riya", "Arjun"]}` produce?
2. In a `try` statement, when does the `else` block run?
3. Why do you pass `newline=""` when you open a file for the `csv` module?

<details>
<summary>Answers</summary>

1. `{'Riya': 4, 'Arjun': 5}`. It is a dict comprehension that maps each name to its length.
2. Only when the `try` block finished without raising an exception.
3. The `csv` module writes its own line endings. Without `newline=""`, Windows converts them again, and each row ends with `\r\r\n`, which appears as an empty row between data rows.

</details>

---

## 1. Modules and the `import` Statement

A **module** is a Python file whose functions, classes and variables can be used by other code. Python comes with hundreds of modules, called the **standard library**. You have already used three of them on Day 11: `json`, `csv` and `pathlib`.

![The math module holds sqrt(), pi and ceil(). The line import math brings the module into your program, which then calls math.sqrt(144) and gets 12.0.](images/import-module.svg)

![Three forms of import and the names each one gives you. import math gives the name math, so you write math.sqrt(81). from math import sqrt, ceil gives the names sqrt and ceil but not math, so you write sqrt(81). import statistics as stats gives the alias stats, so you write stats.mean(marks).](images/import-forms.svg)

The **`import` statement** loads a module:

```python
import math

print(math.sqrt(144))
print(math.pi)
print(math.ceil(4.2))
print(math.floor(4.8))
```

Output:

```
12.0
3.141592653589793
5
4
```

How it works:

- `import math` runs the `math` module once and binds the name `math` to the module object.
- `math.sqrt` uses dot notation: "the name `sqrt` inside the module `math`".
- `ceil()` rounds up to the nearest integer and `floor()` rounds down.

Each module has its own **namespace**: a separate collection of names. The `sqrt` inside `math` cannot clash with a variable called `sqrt` in your own code, because you always reach it as `math.sqrt`. This is the main reason modules exist: large programs contain thousands of names, and namespaces keep them apart.

### Three forms of import

**1. Import the module** (the safest and clearest form):

```python
import math
math.sqrt(81)
```

**2. Import specific names** from a module:

```python
from math import sqrt, ceil

print(sqrt(81))
print(ceil(7 / 2))
```

Output:

```
9.0
4
```

The names `sqrt` and `ceil` are now available directly, without the `math.` prefix. The name `math` itself is not defined.

**3. Import with an alias.** An **alias** is an alternative name given with `as`:

```python
import statistics as stats

marks = [72, 85, 91, 64, 85]

print(stats.mean(marks))
print(stats.median(marks))
print(stats.mode(marks))
```

Output:

```
79.4
85
85
```

Aliases are used mainly to shorten long names. The data science libraries have standard aliases that every developer recognises, and you should always use them:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

### Which form to use

| Form | Use when | Example |
|---|---|---|
| `import module` | most of the time; it is always clear where a name comes from | `import json` |
| `from module import name` | you use one or two names often and their meaning is obvious | `from pathlib import Path` |
| `import module as alias` | the community has a standard alias | `import pandas as pd` |
| `from module import *` | **never** in your own code | |

`from module import *` copies every public name of a module into your namespace. It can silently replace your own variables, and a reader can no longer see where a name comes from.

### Where imports go

By convention (PEP 8), all imports go at the top of the file, in three groups separated by a blank line: standard library modules, third-party packages, and your own modules.

```python
import csv
import json
from pathlib import Path

import pandas as pd

import pricing
```

---

## 2. A Tour of the Standard Library

The standard library is often described as "batteries included": many common tasks need no installation at all.

| Module | Purpose | Example |
|---|---|---|
| `math` | mathematical functions and constants | `math.sqrt(2)` |
| `random` | random numbers, random choices, shuffling | `random.randint(1, 6)` |
| `statistics` | mean, median, mode, standard deviation | `statistics.mean(marks)` |
| `datetime` | dates, times and durations | `date(2026, 12, 18)` |
| `collections` | specialised containers such as `Counter` | `Counter(words)` |
| `pathlib` | file system paths | `Path(__file__).parent` |
| `csv`, `json` | reading and writing CSV and JSON | `json.load(file)` |
| `os` | operating system services, including environment variables | `os.getenv("API_KEY")` |
| `sys` | information about the Python interpreter | `sys.version` |
| `time` | measuring time and pausing | `time.perf_counter()` |

### `random` and the seed

```python
import random

random.seed(42)

print(random.randint(1, 6))
print(random.choice(["chai", "coffee", "juice"]))
print(random.sample(range(1, 50), 6))

players = ["Riya", "Arjun", "Meera", "Kabir"]
random.shuffle(players)
print(players)
```

Output:

```
6
chai
[2, 48, 18, 16, 15, 9]
['Arjun', 'Kabir', 'Meera', 'Riya']
```

How it works:

- `randint(1, 6)` returns a random integer from 1 to 6, **including** both ends (unlike `range()`).
- `choice()` picks one item; `sample()` picks several different items; `shuffle()` reorders a list in place.
- Computers generate "random" numbers with a formula. The **seed** is the starting value of that formula. With the same seed, the sequence is always the same, so you get exactly the output above. Remove the `random.seed(42)` line and the output changes on every run.

Seeds matter a great deal in machine learning. Splitting data into training and test sets, and initialising a model, both involve randomness. Fixing the seed makes an experiment reproducible: anyone who runs your code gets the same result. You will set seeds in NumPy on Day 19 and in scikit-learn on Day 25.

### `datetime`: dates and durations

```python
from datetime import date, timedelta

start = date(2026, 12, 18)
finish = start + timedelta(days=30)

print(start)
print(finish)
print(finish.strftime("%d %B %Y"))
print((finish - start).days)
print(start.weekday())
```

Output:

```
2026-12-18
2027-01-17
17 January 2027
30
4
```

How it works:

- A `date` object represents a calendar date. A `timedelta` represents a duration.
- Adding a `timedelta` to a date handles month and year boundaries correctly, which is difficult to do by hand.
- Subtracting two dates gives a `timedelta`; its `.days` attribute is the number of days.
- `strftime()` ("string format time") formats a date as text. `%d` is the day, `%B` the full month name and `%Y` the four-digit year.
- `weekday()` returns 0 for Monday up to 6 for Sunday, so `4` means Friday.

Real-world use: a loan app calculates due dates with `timedelta`, and a train booking system checks whether a travel date falls inside its booking window by subtracting dates. For the current date and time, use `date.today()` and `datetime.now()`; their output depends on when you run the code.

### `collections.Counter`

On Day 6 you wrote the counting pattern by hand. `Counter` does the same in one step:

```python
from collections import Counter

words = "chai coffee chai tea chai coffee".split()
counts = Counter(words)

print(counts)
print(counts["chai"])
print(counts.most_common(2))
```

Output:

```
Counter({'chai': 3, 'coffee': 2, 'tea': 1})
3
[('chai', 3), ('coffee', 2)]
```

A `Counter` is a dictionary that maps items to counts. `most_common(n)` returns the `n` most frequent items as `(item, count)` tuples.

### Reading the documentation

Every standard library module is documented at docs.python.org (open **Library Reference**). You can also ask Python directly by running these two lines as a script:

```python
import math
help(math.ceil)
```

Output (start):

```
Help on built-in function ceil in module math:

ceil(x, /)
    Return the ceiling of x as an Integral.
```

When the help text is longer than the terminal window, it opens in a simple text viewer. Press Space to see more and `q` to return to the prompt.

Reading official documentation is a core professional skill. Before searching the web for how a function works, read its documentation first.

---

## 3. Writing Your Own Module

Any `.py` file is a module. To use functions from one file in another, put both files in the same folder and import the first one by its file name without `.py`.

Create `my-code/pricing.py`:

```python
"""Helper functions for prices in rupees."""

GST_RATE = 0.18


def add_gst(amount):
    """Return the amount with GST added, rounded to paise."""
    return round(amount * (1 + GST_RATE), 2)


def format_rupees(amount):
    """Return the amount as text, for example 'Rs. 1,250.00'."""
    return f"Rs. {amount:,.2f}"
```

Create `my-code/shop.py` in the same folder:

```python
import pricing

subtotal = 1250
total = pricing.add_gst(subtotal)

print(pricing.format_rupees(subtotal))
print(pricing.format_rupees(total))
print(pricing.GST_RATE)
```

Run `shop.py` (in the terminal, from inside `my-code`: `python shop.py`; on macOS, `python3 shop.py` if `python` is not found):

```
Rs. 1,250.00
Rs. 1,475.00
0.18
```

How it works:

- `import pricing` finds `pricing.py`, runs it from top to bottom, and creates a module object. Running the module defines the constant `GST_RATE` and the two functions.
- In `shop.py`, those names live in the `pricing` namespace: `pricing.add_gst`, `pricing.GST_RATE`.
- The format specifier `:,.2f` adds commas as thousands separators and shows two decimal places.

The other import forms work in the same way:

```python
from pricing import add_gst, format_rupees

print(format_rupees(add_gst(499)))
```

Output:

```
Rs. 588.82
```

### How Python finds a module

When you write `import pricing`, Python searches these locations in order and uses the first match:

1. The folder that contains the script you ran (here, `my-code/`)
2. The standard library
3. The `site-packages` folder, where `pip` installs third-party packages

This order explains two things. Your own modules must be in the same folder as the script you run (or in a package, Section 6). And a file of yours can accidentally hide a standard library module (Section 5).

After the first import, you may see a new folder named **`__pycache__`** next to `pricing.py`. It contains a compiled version of the module: Python has already translated the code into a lower-level form, called bytecode, and reuses it so that the next import is faster. You can ignore it; it is listed in `.gitignore` so that it is never committed.

### Why split code into modules

| Benefit | Explanation |
|---|---|
| Organisation | Each file has one job: `storage.py` reads and writes files, `reports.py` calculates totals |
| Reuse | `pricing.py` can be imported by the shop, the invoice generator and the tests |
| Readability | A 150-line file is easy to read; a 3000-line file is not |
| Teamwork | Several people can work on different files at the same time |

---

## 4. `__name__` and the Main Guard

Every module has a special variable called **`__name__`**. Python sets it automatically:

![Running python pricing.py sets __name__ to "__main__", so the code under the main guard runs. When shop.py runs import pricing, __name__ is "pricing", so the guarded code is skipped.](images/main-guard.svg)

- When you **run** a file directly, its `__name__` is the string `"__main__"`.
- When a file is **imported**, its `__name__` is the module's name, for example `"pricing"`.

To see this, add one line at the end of `pricing.py`:

```python
print(f"pricing.py is running. __name__ is {__name__!r}")
```

The `!r` conversion flag (Day 7) prints the value with its quotes, so you can see that `__name__` holds a string. Run `pricing.py` directly:

```
pricing.py is running. __name__ is '__main__'
```

Change `shop.py` to the two lines below and run it:

```python
import pricing

print(pricing.format_rupees(pricing.add_gst(1250)))
```

Output:

```
pricing.py is running. __name__ is 'pricing'
Rs. 1,475.00
```

The problem is visible: importing a module runs all of its top-level code, so the `print()` in `pricing.py` also runs inside `shop.py`. Any test code or demonstration you leave at the bottom of a module will run every time another file imports it.

### The main guard

The solution is the **main guard**: put code that should run only when the file is run directly inside `if __name__ == "__main__":`. Replace the `print()` line at the end of `pricing.py` with:

```python
if __name__ == "__main__":
    # Quick checks that run only when this file is run directly
    print(add_gst(100))
    print(format_rupees(1234567.5))
```

Run `pricing.py` directly:

```
118.0
Rs. 1,234,567.50
```

Run `shop.py`:

```
Rs. 1,475.00
```

The checks run when you run `pricing.py`, and they are skipped when `shop.py` imports it. You will see this pattern at the bottom of almost every Python program. The file you run to start a program is called its **entry point**, and it usually ends like this:

```python
def main():
    ...


if __name__ == "__main__":
    main()
```

---

## 5. Shadowing: Do Not Name Files After Modules

Because Python searches the script's own folder first, a file of yours with the same name as a module hides that module. This is called **shadowing**. It is one of the most confusing beginner errors, because the code looks correct.

![Shadowing. A file named random.py in my-code runs import random. Python searches the script's own folder first, finds that same random.py, and stops, so random.randint raises AttributeError. The real random module in the standard library, which has randint, is never reached. Renaming the file, for example to dice_game.py, fixes it.](images/shadowing.svg)

Suppose you are practising and save this as `my-code/random.py`:

```python
import random

print(random.randint(1, 6))
```

Output (last line, path shortened):

```
AttributeError: module 'random' has no attribute 'randint' (consider renaming '...\my-code\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```

`import random` found your own `random.py` first, and your file has no `randint`. Python 3.13 and newer detect the situation and suggest the fix. Python 3.12 shows only the first part of the message.

The same happens with third-party packages. A file named `pandas.py` that runs `import pandas as pd` and calls `pd.read_csv()` fails with:

```
AttributeError: module 'pandas' has no attribute 'read_csv' (consider renaming '...\pandas.py' if it has the same name as a library you intended to import)
```

Never name your files `random.py`, `math.py`, `json.py`, `csv.py`, `statistics.py`, `test.py`, `numpy.py`, `pandas.py` or the name of any other module you use. Use descriptive names such as `dice_game.py` or `sales_analysis.py`. After renaming, also delete any `__pycache__` folder in the same directory.

---

## 6. Packages

A **package** is a folder that groups related modules. A folder becomes a regular package when it contains a file named **`__init__.py`**. The file can be empty; Python runs it when the package is first imported.

![Reading from toolkit.money import format_rupees. toolkit is the package folder, which contains __init__.py, money.py and text.py. money is the file money.py inside it. format_rupees is the function defined in money.py. The folder toolkit sits next to main.py inside my-code.](images/package-tree.svg)

Create this structure in `my-code/`:

```
my-code/
├── main.py
└── toolkit/
    ├── __init__.py
    ├── money.py
    └── text.py
```

`toolkit/__init__.py`:

```python
"""A small collection of helper modules."""
```

`toolkit/money.py`:

```python
def format_rupees(amount):
    """Return the amount as text, for example 'Rs. 1,250.00'."""
    return f"Rs. {amount:,.2f}"
```

`toolkit/text.py`:

```python
def initials(full_name):
    """Return the initials of a name, for example 'RS' for 'Riya Sharma'."""
    return "".join([part[0].upper() for part in full_name.split()])
```

`main.py`:

```python
from toolkit.money import format_rupees
from toolkit import text

print(format_rupees(84500))
print(text.initials("riya sharma"))
```

Run `main.py`:

```
Rs. 84,500.00
RS
```

How it works:

- A dotted name such as `toolkit.money` means "the module `money` inside the package `toolkit`".
- `from toolkit.money import format_rupees` imports one function from a module in the package.
- `from toolkit import text` imports a whole module from the package; you then write `text.initials()`.
- Python finds the `toolkit` folder because it is in the folder of the script you ran.

The libraries you will use next week are large packages. `sklearn.model_selection` is the module `model_selection` inside the package `sklearn`, and `matplotlib.pyplot` is the module `pyplot` inside `matplotlib`. The dotted names you will type every day follow exactly this structure.

---

## 7. Third-Party Packages, PyPI and pip

A **third-party package** is a package written by someone other than the Python core team, such as pandas or requests. They are published on **PyPI**, the Python Package Index (pypi.org), which hosts over half a million packages. **pip** is the standard tool that downloads packages from PyPI and installs them.

![python -m pip install requests asks PyPI, the Python Package Index at pypi.org, for requests. pip downloads requests and the four packages it depends on, urllib3, idna, certifi and charset-normalizer, and installs all five into the site-packages folder of the python you ran.](images/pip-pypi.svg)

```powershell
python -m pip install requests
```

Always run pip as `python -m pip` rather than just `pip`. A computer often has more than one Python installation. `python -m pip` runs the pip that belongs to the `python` you are using, so the package is installed exactly where your code will look for it.

A package that your project needs in order to run is called a **dependency**. Packages have their own dependencies: installing `requests` also installs `urllib3`, `idna`, `certifi` and `charset-normalizer`, because `requests` needs them.

### The problem with installing everything globally

If you install packages into your main Python installation, every project on your computer shares them. That causes conflicts:

- An older project needs pandas 2, and a new project needs pandas 3. Only one version can be installed at a time.
- You upgrade a package for one project and another project stops working.
- You cannot tell which packages a project actually needs, so it is difficult to run it on another computer.

The solution is a separate environment for each project.

---

## 8. Virtual Environments

A **virtual environment** is an isolated folder that contains its own Python executable (the program file that runs Python code) and its own `site-packages` folder. Packages installed while the environment is active go into that folder only. Each project has its own environment, so projects can never conflict.

![One Python on your computer, two projects. Each project has its own .venv folder with its own packages, so project A can use pandas 2 while project B uses pandas 3.](images/venv.svg)

![What activating .venv changes. Before activation, the prompt has no prefix, python is the global Python on your computer, and packages install into its shared site-packages. After .venv\Scripts\Activate.ps1, the prompt starts with (.venv), python means .venv\Scripts\python.exe, and packages install into .venv\Lib\site-packages, for this project only. sys.prefix ends in .venv when it is active.](images/venv-activate.svg)

The convention is to create the environment inside the project folder and to name it `.venv`. The leading dot marks it as a tool folder rather than your own code, and most editors and `.gitignore` templates recognise the name.

The steps below use PowerShell, the default terminal in VS Code on Windows; the macOS command is given after each Windows one. Do not run them yet: read the whole section first. You will perform them in Section 13.

### Step 1: Create the environment

In the terminal, in the project's root folder, run:

```powershell
python -m venv .venv
```

On macOS, run `python3 -m venv .venv` instead. On a Mac, `python3` is the name of the Python you installed; plain `python` often does not exist until an environment is active.

The command prints nothing when it succeeds, and a `.venv` folder appears in the VS Code Explorer. On Windows it has this structure:

```
.venv/
├── Include/
├── Lib/
│   └── site-packages/    packages installed into this environment
├── Scripts/
│   ├── python.exe        this environment's Python
│   ├── pip.exe
│   ├── Activate.ps1      activation script for PowerShell
│   ├── activate.bat      activation script for Command Prompt
│   └── deactivate.bat
└── pyvenv.cfg            records which Python created the environment
```

On macOS the layout differs slightly: `bin/` (with `python`, `pip` and `activate`) instead of `Scripts/`, and `lib/python3.x/site-packages/` instead of `Lib/site-packages/`.

### Step 2: Activate it

To **activate** an environment means to switch the current terminal so that the commands `python` and `pip` refer to the environment's copies.

```powershell
.venv\Scripts\Activate.ps1
```

You can also type `.venv\Scripts\activate`; PowerShell finds the same script. On macOS, run:

```bash
source .venv/bin/activate
```

When activation succeeds, the prompt starts with the environment name. On Windows:

```
(.venv) PS C:\Users\Arjun\Documents\Learning-Python>
```

On macOS:

```
(.venv) arjun@MacBook Learning-Python %
```

Once the environment is active, `python` works on macOS too, because it now refers to the environment's Python.

### If activation is blocked (Windows only)

On many Windows computers, the first attempt fails with a red error like this:

```
.venv\Scripts\Activate.ps1 : File C:\Users\Arjun\Documents\Learning-Python\.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system. For more information, see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.
```

The cause is the PowerShell **execution policy**: a security setting that decides whether script files may run. The default setting on Windows client computers blocks all scripts, including `Activate.ps1`. Change it once for your user account:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

If PowerShell asks for confirmation, type `Y` and press Enter. Then run the activation command again.

What this setting means:

- `RemoteSigned` allows scripts created on your computer to run. Scripts downloaded from the internet must be digitally signed by a trusted publisher.
- `-Scope CurrentUser` changes the setting only for your Windows account, so no administrator rights are needed and other users are not affected.

### Step 3: Check which Python is active

```powershell
python -c "import sys; print(sys.prefix)"
```

Output when the environment is active (your path will differ):

```
C:\Users\Arjun\Documents\Learning-Python\.venv
```

On macOS the path looks like `/Users/arjun/Documents/Learning-Python/.venv`.

If the path does not end in `.venv`, the environment is not active, and packages you install will go to the wrong place. `python -c "..."` runs one line of Python code directly from the terminal; `sys.prefix` is the folder of the Python installation that is running.

### Step 4: Deactivate

```powershell
deactivate
```

The command is the same on Windows and macOS. The `(.venv)` prefix disappears and `python` refers to the main installation again. Closing the terminal also ends the activation.

### Using the environment in VS Code

1. Press `Ctrl + Shift + P` (on macOS, `Cmd + Shift + P`), type **Python: Select Interpreter**, and press Enter.
2. Choose the entry that shows `.\.venv\Scripts\python.exe` (on macOS, `./.venv/bin/python`).

VS Code then uses this environment to run your files and activates it automatically in every new terminal you open (close the old terminal and open a new one with `` Ctrl + ` ``).

### Rules for virtual environments

| Rule | Reason |
|---|---|
| One environment per project, in the project root, named `.venv` | Projects stay isolated, and tools find it automatically |
| Activate it every time you open a new terminal | Otherwise `python` is the global installation and imports fail |
| Never commit `.venv` to Git | It is large (often hundreds of megabytes) and specific to your computer; others recreate it from `requirements.txt` |
| Never move or rename `.venv` | It contains absolute paths; delete it and create a new one instead |
| Never put your own code inside `.venv` | It is a disposable tool folder |

If you use Command Prompt instead of PowerShell on Windows, activate with `.venv\Scripts\activate.bat`. Linux uses the same commands as macOS.

---

## 9. Installing Packages with pip

With the environment active, pip installs packages into it.

```powershell
python -m pip install requests==2.34.2
```

Sample output (the exact lines and versions will differ):

```
Collecting requests==2.34.2
  Downloading requests-2.34.2-py3-none-any.whl.metadata (4.9 kB)
Collecting charset-normalizer<4,>=2 (from requests==2.34.2)
...
Installing collected packages: urllib3, idna, charset-normalizer, certifi, requests
Successfully installed certifi-2026.11.20 charset-normalizer-3.5.3 idna-3.22 requests-2.34.2 urllib3-2.8.1
```

The last line is the one that matters: `Successfully installed`. pip installed `requests` and the four packages it depends on.

### Common pip commands

| Command | Effect |
|---|---|
| `python -m pip install requests` | install the latest version |
| `python -m pip install requests==2.34.2` | install an exact version |
| `python -m pip install --upgrade requests` | upgrade to the latest version |
| `python -m pip uninstall requests` | remove a package |
| `python -m pip list` | list installed packages and their versions |
| `python -m pip show requests` | show details of one package, including its dependencies |
| `python -m pip freeze` | list installed packages in `requirements.txt` format |
| `python -m pip install -r requirements.txt` | install every package listed in a file |

Example of `pip show`:

```powershell
python -m pip show requests
```

Sample output (the location will differ):

```
Name: requests
Version: 2.34.2
Summary: Python HTTP for Humans.
...
Location: C:\Users\Arjun\Documents\Learning-Python\.venv\Lib\site-packages
Requires: certifi, charset_normalizer, idna, urllib3
Required-by:
```

The `Location` line confirms that the package is inside `.venv`, not in the global installation.

Note that the name you install is not always the name you import. You install `scikit-learn` but write `import sklearn`, and you install `python-dotenv` but write `import dotenv`. Always copy the install name from the library's official documentation; similar-looking names on PyPI may belong to unrelated or even malicious packages.

---

## 10. `requirements.txt` and Version Pinning

A **`requirements.txt`** file lists a project's dependencies, one per line. Anyone can recreate your environment from it with one command:

![requirements.txt carries an environment to another computer. On your computer, .venv has pandas 3.1.2 and requests 2.34.2. requirements.txt lists pandas==3.1.2 and requests==2.34.2 and is committed to Git. On another computer, python -m pip install -r requirements.txt installs exactly the same versions.](images/requirements-flow.svg)

```powershell
python -m pip install -r requirements.txt
```

### Version pinning

Versions use **semantic versioning**: `MAJOR.MINOR.PATCH`, for example `2.5.5`.

| Part | Changes when | Can it break your code? |
|---|---|---|
| MAJOR (`2`.5.5) | functions are removed or behave differently | Yes |
| MINOR (2.`5`.5) | new features are added | Rarely |
| PATCH (2.5.`5`) | bugs are fixed | Very rarely |

**Version pinning** means fixing the exact version with `==`:

| Line | Meaning |
|---|---|
| `pandas` | any version; the latest at the time of installation |
| `pandas>=3.0` | version 3.0 or newer |
| `pandas==3.1.2` | exactly version 3.1.2 (pinned) |

Pin every version. A project that worked in December can fail in June if a new major version of a library is released and installed automatically. With pinned versions, every installation, on every computer, is identical. This is called a reproducible environment, and employers expect it.

### Creating the file

There are two ways:

1. **Write it by hand**, listing only the packages you import directly, with pinned versions. This keeps the file short and readable. This course uses this method.
2. **Generate it** with `pip freeze`, which lists every installed package, including the dependencies of your dependencies:

   ```powershell
   python -m pip freeze > requirements.txt
   ```

   The `>` operator sends the output of a command into a file instead of the screen. On macOS this command works as shown. In Windows PowerShell 5.1 (the version included with Windows), `>` saves the file in UTF-16 encoding. pip can still read it, but Git and GitHub treat it as a binary file and cannot show its changes. Use this form instead, which saves it as UTF-8:

   ```powershell
   python -m pip freeze | Out-File -Encoding utf8 requirements.txt
   ```

### The course `requirements.txt`

These are the libraries for Weeks 3 and 4, pinned to the versions the course was tested with (Python 3.13):

```
# Data analysis
numpy==2.5.5
pandas==3.1.2

# Visualisation
matplotlib==3.11.2
seaborn==0.13.2

# Machine learning
scikit-learn==1.10.0

# APIs and configuration
requests==2.34.2
python-dotenv==1.2.4

# Testing
pytest==9.2.0

# Serving models with an API
fastapi==0.168.3
pydantic==2.14.4
uvicorn==0.58.0
httpx==0.29.0
```

| Package | Used on | Purpose |
|---|---|---|
| `numpy` | Days 18, 19 | fast numerical arrays |
| `pandas` | Days 20, 21, 24 | tables of data (DataFrames) |
| `matplotlib` | Day 22 | charts |
| `seaborn` | Day 23 | statistical charts built on Matplotlib |
| `scikit-learn` | Days 25, 26 | machine learning models (also installs `joblib`, used to save models) |
| `requests` | Day 15 | calling web APIs |
| `python-dotenv` | Days 12, 15 | loading `.env` files |
| `pytest` | Day 16 | automated tests |
| `fastapi`, `pydantic`, `uvicorn` | Day 27 | building and running an API server |
| `httpx` | Day 27 | required by FastAPI's test client |

Lines that start with `#` are comments; pip ignores them, as well as blank lines. You will create this file and install it in Section 13.

---

## 11. Keeping Secrets Out of Code: `.env` and `python-dotenv`

From Day 15 you will use API keys. An API key is a secret, like a password: anyone who has it can use the service in your name, and paid services bill you for that use. Your course repository is public. Automated programs scan public GitHub repositories continuously and find leaked keys within minutes.

![.env holds WEATHER_API_KEY=demo-key-123. load_dotenv() and os.getenv() read it into your code. .env is listed in .gitignore and never pushed; .env.example, with fake values, is pushed instead.](images/env-secrets.svg)

**Rule: never write a secret in your code.** Store it in an environment variable instead.

### Environment variables

An **environment variable** is a named text value set outside the program, by the operating system or the terminal. A program reads it with `os.getenv()` from the standard `os` module:

```python
import os

api_key = os.getenv("WEATHER_API_KEY")
print(api_key)
```

If the variable is not set, `os.getenv()` returns `None`. You can supply a default as the second argument: `os.getenv("APP_MODE", "production")`. The `os.getenv()` function always returns a string (or the default), so convert numbers with `int()`.

### The `.env` file

Setting environment variables by hand in every terminal is tedious. The usual solution is a **`.env` file**: a plain-text file of `NAME=value` lines in the project root.

`.env`:

```
WEATHER_API_KEY=demo-key-123
APP_MODE=development
```

Format rules: one variable per line, no spaces around `=`, and no quotes needed. Variable names are written in capital letters by convention.

Create the file in VS Code (**File > New File**, then save it as `.env` in the repository root). Files whose names start with a dot are hidden in Finder on macOS and sometimes in File Explorer on Windows, but VS Code always shows them.

The **`python-dotenv`** package reads this file and loads its values into the environment. It is in the course `requirements.txt`, so the example below runs only after you have completed the setup in Section 13.

```python
import os

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("WEATHER_API_KEY")
mode = os.getenv("APP_MODE", "production")
timeout = os.getenv("TIMEOUT_SECONDS", "10")

print(f"API key loaded: {api_key is not None}")
print(f"Key length: {len(api_key)}")
print(f"Mode: {mode}")
print(f"Timeout: {timeout}")
```

Output:

```
API key loaded: True
Key length: 12
Mode: development
Timeout: 10
```

How it works:

- `load_dotenv()` searches for a `.env` file, starting in the folder of the script and moving up through its parent folders. A single `.env` in the repository root is therefore found by scripts in any day folder.
- `TIMEOUT_SECONDS` is not in the file, so `os.getenv()` returns the default `"10"`.
- The program prints facts about the key, never the key itself. Never print or log a secret; terminal output and log files are often shared.

### Protecting the `.env` file

1. List `.env` in `.gitignore` (Section 12) so Git never commits it.
2. Commit a file named `.env.example` instead. It contains the same variable names with placeholder values, so other people know which variables to set:

   ```
   WEATHER_API_KEY=your-key-here
   APP_MODE=development
   ```

---

## 12. Git: Version Control Basics

![The Git workflow. git add moves changes from your working folder to the staging area. git commit saves them in your local repository. git push sends them to GitHub.](images/git-flow.svg)

![How .gitignore filters git add .: the working folder holds shop.py, .env, pricing.py, .venv/, requirements.txt and __pycache__/. .gitignore lists .env, .venv/ and __pycache__/, so those are never staged or committed. Only shop.py, pricing.py and requirements.txt are staged.](images/gitignore-filter.svg)

**Version control** is a system that records changes to files over time, so that you can review the history and return to any earlier state. **Git** is the most widely used version control system. Every software team uses it, and your GitHub profile, with its history of commits, is part of your portfolio as an engineer.

You have been running three Git commands since Day 1. This section explains what they do.

### The core ideas

A **repository** (repo) is a project folder tracked by Git, including its complete history. The history is stored in a hidden `.git` folder.

A **commit** is a saved snapshot of your project at one moment, with a message, an author and a date. Commits are permanent records: you can always see what changed in each one and return to it.

Changes travel through three places:

```
working folder  --git add-->  staging area  --git commit-->  local repository  --git push-->  remote (GitHub)
(files you edit)              (next snapshot)                (history on your PC)            (history online)
```

- The **staging area** is the set of changes selected for the next commit. It lets you choose exactly what goes into a snapshot, for example the finished exercise but not the half-written one.
- A **remote** is a copy of the repository stored on another computer, usually GitHub. Its default name is `origin`.
- To **push** is to upload your local commits to the remote.

### One-time setup

Git records an author name and email in every commit. Set them once per computer:

```powershell
git config --global user.name "Arjun Mehta"
git config --global user.email "arjun@example.com"
```

Run them in any terminal, in any folder: `--global` means the setting applies to every repository on this computer. They print nothing when they succeed. To check, run `git config --global user.name`; it prints the name you set. Use the email address of your GitHub account.

### Starting a new repository

For a new project folder, run these commands in a terminal inside that folder. Do not run them inside `Learning-Python`: it is already a repository, and `git init` there would create a repository inside a repository. Exercise 7 of today's practice uses a separate folder for this reason.

```powershell
git init
git status
git add .
git commit -m "Create project structure"
git log --oneline
```

| Command | Effect |
|---|---|
| `git init` | creates the `.git` folder; the folder is now a repository |
| `git status` | shows which files are new, changed or staged; run it before every commit |
| `git add .` | stages all changes in the current folder and its subfolders |
| `git add report.py` | stages one file |
| `git commit -m "message"` | records the staged changes as a commit |
| `git log --oneline` | lists the commits, one per line, newest first |
| `git diff` | shows the line-by-line changes that are not yet staged |

Sample output of `git status` after editing a file (details will differ):

```
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   pricing.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        shop.py
```

"Untracked" means Git has never stored this file. "Modified" means a tracked file has changed since the last commit.

### Connecting to GitHub

1. On GitHub, create a new repository. Leave it empty: do not add a README, `.gitignore` or licence, because those would create commits that your local repository does not have.
2. Copy its URL and run:

```powershell
git remote add origin https://github.com/your-username/expense-tracker.git
git branch -M main
git push -u origin main
```

| Command | Effect |
|---|---|
| `git remote add origin URL` | registers the GitHub repository under the name `origin` |
| `git branch -M main` | names the current branch `main`, the standard default name (a branch is a named line of commits; every repository starts with one) |
| `git push -u origin main` | uploads the commits; `-u` remembers the target, so next time `git push` alone is enough |

The first push from a computer asks you to sign in to GitHub, usually in a browser window. When the push succeeds, the last lines of the output mention `main -> main`, and the files appear on the repository's GitHub page when you refresh it.

### The daily workflow

```powershell
git status
git add .
git commit -m "Complete Day 12 exercises"
git push
```

Write commit messages that describe the change in the imperative mood, as if giving an instruction: `Add CSV export to expense tracker`, not `changes` or `done`. A good history lets you, and an interviewer reading your GitHub profile, understand how the project developed.

### `.gitignore`

A **`.gitignore`** file lists patterns of files and folders that Git should not track. Git does not show them in `git status` and `git add .` skips them. Open the `.gitignore` in the root of this course repository. Its main part looks like this:

```
# Python
__pycache__/
*.pyc
.venv/
venv/
.ipynb_checkpoints/

# Secrets — never commit these
.env
credentials.json
*.pem

# Editor / OS
.vscode/
.DS_Store
Thumbs.db
```

| Pattern | Matches |
|---|---|
| `.venv/` | the folder `.venv` and everything inside it |
| `*.pyc` | every file ending in `.pyc` (`*` matches any characters) |
| `.env` | every file named exactly `.env` |
| `# ...` | a comment |

Create `.gitignore` as the **first** file of every new project, before your first commit. Once a file has been committed, adding it to `.gitignore` does not remove it from the history.

### If you commit a secret by mistake

If a `.env` file or an API key reaches GitHub:

1. **Revoke the key immediately** in the service's dashboard and create a new one. Assume the old key has already been copied. This step is the one that actually protects you.
2. Stop tracking the file: run `git rm --cached .env`, make sure `.env` is in `.gitignore`, then commit and push.

Removing the file in a new commit does not remove it from the earlier commits, which are still public. That is why revoking the key comes first.

---

## 13. Setup for Weeks 3 and 4

Do this now. It prepares the virtual environment you will use for the rest of the course. You create one environment for the whole course repository, so every day folder uses the same libraries.

Type every command below in the VS Code terminal. Windows commands are shown first; where macOS differs, the macOS command follows.

**Step 1.** Open the `Learning-Python` folder in VS Code (**File > Open Folder**) and open a terminal (**View > Terminal**). Check that you are in the repository root:

```powershell
pwd
```

`pwd` ("print working directory") works in PowerShell and on macOS. The path it prints must end in `Learning-Python`. If it does not, move there with `cd`, for example `cd $HOME\Documents\Learning-Python` on Windows or `cd ~/Documents/Learning-Python` on macOS (use the folder where your copy of the course actually is).

**Step 2.** Create and activate the environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

On macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The first command takes a few seconds and prints nothing. On Windows, if activation is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and activate again. The prompt must start with `(.venv)`. From this step on, `python` works on macOS too.

**Step 3.** Upgrade pip inside the environment:

```powershell
python -m pip install --upgrade pip
```

The last line starts with `Successfully installed pip-...`, or says `Requirement already satisfied` if pip was already the newest version. Both mean success.

**Step 4.** In VS Code, create a new file named `requirements.txt` in the repository root (next to `README.md`). Type the contents shown in Section 10 and save it.

**Step 5.** Install everything:

```powershell
python -m pip install -r requirements.txt
```

This downloads several hundred megabytes and can take 5 to 15 minutes. Wait until the last line starts with `Successfully installed`. If the installation stops with an error, read the last lines of the output first; the most common causes are a lost internet connection (run the command again) and an inactive environment (check the `(.venv)` prefix).

**Step 6.** Select the interpreter in VS Code: `Ctrl + Shift + P` (macOS: `Cmd + Shift + P`), **Python: Select Interpreter**, then `.\.venv\Scripts\python.exe` (macOS: `./.venv/bin/python`).

**Step 7.** Verify the setup. Save this as `check_setup.py` in today's `my-code` folder (`week-2-structured-programs/day-12-modules-venv-git/my-code/`) and run it from the same terminal, with the environment still active:

```python
import sys
from importlib.metadata import version

import numpy
import pandas
import matplotlib
import seaborn
import sklearn
import requests
import dotenv
import pytest
import fastapi
import pydantic
import uvicorn
import httpx

packages = [
    "numpy", "pandas", "matplotlib", "seaborn", "scikit-learn", "requests",
    "python-dotenv", "pytest", "fastapi", "pydantic", "uvicorn", "httpx",
]

print(f"Python {sys.version.split()[0]}")
print(f"Running from: {sys.prefix}")
for name in packages:
    print(f"{name:<14} {version(name)}")
print("All libraries imported successfully")
```

Expected output (your Python version and path will differ; on macOS the path looks like `/Users/arjun/Documents/Learning-Python/.venv`):

```
Python 3.13.2
Running from: C:\Users\Arjun\Documents\Learning-Python\.venv
numpy          2.5.5
pandas         3.1.2
matplotlib     3.11.2
seaborn        0.13.2
scikit-learn   1.10.0
requests       2.34.2
python-dotenv  1.2.4
pytest         9.2.0
fastapi        0.168.3
pydantic       2.14.4
uvicorn        0.58.0
httpx          0.29.0
All libraries imported successfully
```

How it works: the `import` lines prove that each library can be loaded, and `importlib.metadata.version()` reads the installed version of each package by its install name. If any line raises `ModuleNotFoundError`, the environment is not active or the installation did not finish.

**Step 8.** Check that Git ignores the environment, then commit the requirements file:

```powershell
git status
```

`.venv` must **not** appear in the output. `requirements.txt` should appear as an untracked file, together with any exercise files you have not committed yet, such as `check_setup.py`. Then:

```powershell
git add requirements.txt
git commit -m "Add course requirements with pinned versions"
git push
```

**From now on, activate the environment every time you open a new terminal** (VS Code does this automatically once the interpreter is selected). If you ever see `ModuleNotFoundError: No module named 'pandas'`, the first thing to check is the `(.venv)` prefix.

---

## 14. Project Layout

A **project layout** is the standard arrangement of folders and files in a project. Using the same layout as other developers means that anyone can open your project and immediately find the code, the tests and the instructions.

A typical layout for a small Python project:

```
expense-tracker/
├── .venv/                  virtual environment (not committed)
├── .env                    secrets (not committed)
├── .env.example            variable names with placeholder values
├── .gitignore              files Git must ignore
├── README.md               what the project does, how to install and run it
├── requirements.txt        pinned dependencies
├── data/                   input and output data files
├── src/
│   ├── main.py             entry point
│   └── expense_tracker/    the package containing the program's code
│       ├── __init__.py
│       ├── storage.py      reading and writing files
│       └── reports.py      calculations and summaries
└── tests/                  automated tests (Day 16)
```

| Part | Why it is there |
|---|---|
| `README.md` | The first file anyone reads, on GitHub and in the folder. It answers: what is this, how do I install it, how do I run it. |
| `src/` | Keeps the program's code separate from data, tests and configuration files |
| One package, several modules | Each module has one job, so the code is easy to find and to change |
| `main.py` as the entry point | One obvious file to run: `python src/main.py` |
| `data/` | Data files are not mixed with code |
| `tests/` | Tests are kept separate from the code they test |

Today's practice project uses this layout, and so does the capstone project on Days 29 and 30. The daily exercises in between stay in each day's `my-code` folder, but any project you build on your own should follow it.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `import pandaz` | `ModuleNotFoundError: No module named 'pandaz'` | the name is misspelled | check the spelling; import names are case-sensitive (`import Pricing` also fails) |
| `import pandas` | `ModuleNotFoundError: No module named 'pandas'` | the package is not installed in the active Python, usually because the virtual environment is not active | activate `.venv` (check for the `(.venv)` prefix), or select the `.venv` interpreter in VS Code |
| `from pricing import add_tax` | `ImportError: cannot import name 'add_tax' from 'pricing' (...\pricing.py)` | the module has no name `add_tax` | check the spelling of the function name inside the module |
| `import math` then `sqrt(4)` | `NameError: name 'sqrt' is not defined` | `import math` binds only the name `math` | write `math.sqrt(4)`, or use `from math import sqrt` |
| a file named `random.py` that imports `random` | `AttributeError: module 'random' has no attribute 'randint' (consider renaming ...)` | your file shadows the standard library module | rename the file, and delete the `__pycache__` folder next to it |
| `.venv\Scripts\Activate.ps1` | `... cannot be loaded because running scripts is disabled on this system.` | the PowerShell execution policy blocks scripts (Windows) | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again |
| `python -m venv .venv` on macOS | `zsh: command not found: python` | on macOS the installed Python is called `python3` | use `python3 -m venv .venv`; after activation, `python` works |
| `pip install requests` | no error, but `import requests` still fails | `pip` belonged to a different Python installation | always use `python -m pip install ...` with the environment active |
| `len(os.getenv("WEATHER_API_KEY"))` | `TypeError: object of type 'NoneType' has no len()` | the variable is not set: `.env` is missing, has a different name, or `load_dotenv()` was not called | check the `.env` file and call `load_dotenv()` before `os.getenv()` |
| test code at the bottom of a module | no error, but the code runs on every import | the code is not inside a main guard | move it into `if __name__ == "__main__":` |
| `git push` after creating the GitHub repository with a README | `error: failed to push some refs to '...'` | the remote has a commit that your local repository does not have | run `git pull --rebase origin main`, then `git push`; next time, create the GitHub repository empty |
| `.env` committed to GitHub | no error, but the secret is public | `.env` was not in `.gitignore` before the first commit | revoke the key first; then `git rm --cached .env`, add it to `.gitignore`, commit and push |

---

## Summary

```python
import math                          # import a module; use math.sqrt()
from math import sqrt, ceil          # import names; use sqrt()
import pandas as pd                  # alias; use pd.read_csv()

import random
random.seed(42)                      # same seed, same "random" sequence
from datetime import date, timedelta
date(2026, 12, 18) + timedelta(days=30)
from collections import Counter
Counter(words).most_common(3)

import pricing                       # your own module: pricing.py in the same folder
from toolkit.money import format_rupees   # a module inside a package (folder with __init__.py)

if __name__ == "__main__":           # main guard: runs only when the file is run directly
    main()

import os
from dotenv import load_dotenv
load_dotenv()                        # loads .env into the environment
api_key = os.getenv("API_KEY")       # None if not set; never print it
```

```powershell
python -m venv .venv                         # create a virtual environment
.venv\Scripts\Activate.ps1                   # activate (Windows PowerShell)
source .venv/bin/activate                    # activate (macOS; create with python3 -m venv .venv)
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned   # once, if activation is blocked
deactivate                                   # leave the environment
python -m pip install pandas==3.1.2          # install a pinned version
python -m pip install -r requirements.txt    # install everything in the file
python -m pip list                           # list installed packages
python -m pip freeze | Out-File -Encoding utf8 requirements.txt

git init                                     # start a repository
git status                                   # what has changed
git add .                                    # stage all changes
git commit -m "Add CSV export"               # record a snapshot
git log --oneline                            # list commits
git remote add origin URL                    # connect to GitHub (once)
git push -u origin main                      # first push; later just: git push
```

---

## Self-Check

Answer each question before opening the answers.

**1.** After `import math`, how do you call the square root function? After `from math import sqrt`, how do you call it?

**2.** `pricing.py` ends with:

```python
if __name__ == "__main__":
    print("Testing pricing")
```

What is printed by this line when you run `python pricing.py`, and what is printed when `shop.py` runs `import pricing`?

**3.** Give two reasons for creating a separate virtual environment for each project.

**4.** Why should you write `pandas==3.1.2` in `requirements.txt` rather than just `pandas`?

**5.** You committed a `.env` file containing an API key and pushed it to a public repository. What must you do, and which step comes first?

<details>
<summary>Answers</summary>

1. `math.sqrt(16)` after `import math`; `sqrt(16)` after `from math import sqrt`.
2. Running it directly prints `Testing pricing`, because `__name__` is `"__main__"`. When it is imported, nothing is printed, because `__name__` is `"pricing"` and the condition is false.
3. Any two of: projects can use different versions of the same package without conflict; upgrading a package for one project cannot break another; the environment contains only the project's own dependencies, so `requirements.txt` describes it accurately; it can be deleted and recreated at any time without affecting the rest of the computer.
4. Without a pinned version, pip installs whatever version is newest at the time. A later major version can remove or change functions, and the project can stop working. A pinned version makes every installation identical and reproducible.
5. First, revoke the key in the service's dashboard and create a new one, because the old key is already public and stays in the Git history. Then stop tracking the file with `git rm --cached .env`, add `.env` to `.gitignore`, commit and push.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
