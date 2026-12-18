# Day 12: Modules, Packages, Virtual Environments and Git

Until now, each program has been a single file that uses only what ships with Python. Production code is organised differently: it is split across many files, depends on libraries written by other people, keeps its configuration and secrets outside the source code, and records every change in version control. This lesson covers the standard Python tooling for each of those needs:

- **modules and packages**, to divide code into files and folders with clear responsibilities
- **`pip` and virtual environments**, to install third-party libraries per project without conflicts
- **`.env` files**, to keep API keys and other secrets out of the code
- **Git**, to record the history of a project and share it on GitHub

The lesson ends with the setup of the data and machine learning libraries used in Weeks 3 and 4.

**Time:** about 4 to 5 hours, plus 15 to 30 minutes for the setup at the end (mostly download time)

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
| **Module** | A file of Python code (`.py`) whose functions, classes and variables other code can import | `math`, `pricing.py` |
| **`import` statement** | A statement that finds a module, executes it on first import, and binds a name to it in the current namespace | `import math` |
| **`sys.path`** | The list of folders Python searches, in order, when it imports a module | `print(sys.path)` |
| **`sys.modules`** | The dictionary of modules already imported in the running program; a repeated import is served from it | `"math" in sys.modules` |
| **Standard library** | The modules that are installed together with Python and need no separate installation | `math`, `json`, `csv`, `random` |
| **Namespace** | A mapping from names to objects; each module has its own, so the same name in two modules does not clash | `math.pi` |
| **Alias** | An alternative name bound to an imported module or object with `as` | `import pandas as pd` |
| **Seed** | The initial value of a pseudo-random number generator; the same seed always produces the same sequence | `random.seed(42)` |
| **Shadowing** | A file or variable with the same name as a module, which makes `import` or later code find it instead of that module | a file named `random.py` |
| **`__name__`** | A variable that Python sets in every module: the module's name when imported, `"__main__"` when the file is run directly | `print(__name__)` |
| **Main guard** | The block `if __name__ == "__main__":`; its code runs when the file is run directly and is skipped when the file is imported | quick tests at the end of a module |
| **Entry point** | The file (or function) that starts a program | `main.py` |
| **Package** | A folder of modules, marked by an `__init__.py` file and imported with dotted names | `toolkit.money` |
| **`__init__.py`** | The file that marks a folder as a regular package; it is executed when the package is first imported | `toolkit/__init__.py` |
| **`__pycache__`** | A folder where Python caches the compiled bytecode of imported modules, so later imports skip the compile step | `__pycache__/pricing.cpython-313.pyc` |
| **Third-party package** | A package published by someone other than the Python core developers and installed separately | pandas, requests |
| **PyPI** | The Python Package Index, the official public repository of third-party Python packages | pypi.org |
| **pip** | The standard package installer for Python; it downloads packages from PyPI and installs them | `python -m pip install requests` |
| **Dependency** | A package that a project (or another package) needs in order to run | pandas in a data project |
| **Virtual environment** | A folder with its own Python executable and its own `site-packages`, so one project's packages are isolated from every other project's | `.venv` |
| **Activate** | To change the current terminal session so that `python` and `pip` refer to a virtual environment's copies | `.venv\Scripts\Activate.ps1` |
| **Execution policy** | A PowerShell security setting that controls whether script files (`.ps1`) may run | `RemoteSigned` |
| **`requirements.txt`** | A text file that lists a project's dependencies, one per line, for `pip install -r` | `pandas==3.1.2` |
| **Version pinning** | Specifying the exact version of each dependency with `==`, so every installation is identical | `numpy==2.5.5` |
| **Semantic versioning** | The version scheme `MAJOR.MINOR.PATCH`; a new MAJOR number signals changes that can break existing code | `2.5.5` |
| **Environment variable** | A named string value that the operating system passes to a running program, set outside the program's code | `os.getenv("API_KEY")` |
| **`.env` file** | A local, uncommitted text file of `NAME=value` lines that holds configuration and secrets such as API keys | `WEATHER_API_KEY=abc123` |
| **`python-dotenv`** | A third-party package that reads a `.env` file and sets its values as environment variables | `load_dotenv()` |
| **Version control** | A system that records every change to a set of files, so you can review the history and restore any earlier state | Git |
| **Git** | A distributed version control system, and the most widely used one | `git commit` |
| **Repository** | A project folder tracked by Git, together with its complete history (stored in `.git`) | `Learning-Python` |
| **Commit** | A recorded snapshot of the staged changes, with a message, an author, a date and a unique ID | `git commit -m "Add CSV export"` |
| **Staging area** | The set of changes selected for the next commit (also called the index) | `git add report.py` |
| **Remote** | A copy of the repository hosted elsewhere, usually on GitHub, that you push to and pull from | `origin` |
| **Push** | To upload local commits to a remote repository | `git push` |
| **`.gitignore`** | A file of patterns for files and folders that Git must not track | `.venv/`, `.env` |
| **Project layout** | The conventional arrangement of folders and files in a project | `src/`, `tests/`, `README.md` |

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

A **module** is a file of Python code whose functions, classes and variables can be imported and used by other code. Every `.py` file you write is a module. Python also ships with several hundred modules, together called the **standard library**, which cover common tasks such as maths, dates, file formats and networking. You used three of them on Day 11: `json`, `csv` and `pathlib`.

![The steps of import math. 1: Python checks sys.modules; if math is already imported, it reuses that module object. 2: Otherwise it searches the folders in sys.path, in order. 3: It creates a module object, adds it to sys.modules and runs the module's code once. 4: It binds the name math in your namespace to that object. The module object holds sqrt, pi and ceil, so math.sqrt(144) looks up sqrt in it and returns 12.0.](images/import-module.svg)

![Three forms of import and the names each one gives you. import math gives the name math, so you write math.sqrt(81). from math import sqrt, ceil gives the names sqrt and ceil but not math, so you write sqrt(81). import statistics as stats gives the alias stats, so you write stats.mean(marks).](images/import-forms.svg)

Modules are how Python code is reused. A data pipeline imports `csv` and `json` from the standard library, `pandas` from a third-party package, and its own `cleaning.py` and `reports.py`, all with the same statement.

The **`import` statement** makes a module available in your file. On the first import in a program run, Python locates the module, creates a **module object**, stores it in a cache called `sys.modules`, and runs the module's code to fill the object with its functions and variables. It then binds a name, here `math`, in your file's namespace to the module object. Section 3 describes these steps in detail.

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

- `import math` binds the name `math` to the module object.
- `math.sqrt` is an attribute lookup: the name `sqrt` inside the module `math`.
- `ceil()` rounds up to the nearest integer and `floor()` rounds down.

A **namespace** is a mapping from names to objects. Each module has its own namespace, so the `sqrt` inside `math` cannot clash with a variable called `sqrt` in your code: you reach the module's version as `math.sqrt`. In a large program with dozens of modules, namespaces are what keep identical names such as `load`, `save` or `total` apart.

### Three forms of import

**1. Import the module.** This is the clearest form, because every use shows where the name comes from:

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

This form binds `sqrt` and `ceil` directly in your namespace, so you use them without the `math.` prefix. The name `math` itself is not defined.

**3. Import with an alias.** An **alias** is an alternative name bound with `as`, usually to shorten a long module name:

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

The main data science libraries have conventional aliases. Documentation, tutorials and colleagues' code all use them, so use them too:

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

`from module import *` binds every public name of a module in your namespace. It can silently overwrite your own variables, and a reader can no longer tell which module a name came from.

### Where imports go

PEP 8, the official Python style guide, puts all imports at the top of the file in three groups separated by blank lines: standard library, third-party packages, then your own modules. A reader can then see every dependency of the file at a glance.

```python
import csv
import json
from pathlib import Path

import pandas as pd

import pricing
```

---

## 2. A Tour of the Standard Library

The standard library is available on every Python installation, so code that uses only the standard library runs anywhere without installing anything. Check it before you add a third-party dependency. These modules appear regularly in data and scripting work:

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
print(random.choice(["Pune", "Mumbai", "Delhi"]))
print(random.sample(range(1, 50), 6))

players = ["Riya", "Arjun", "Meera", "Kabir"]
random.shuffle(players)
print(players)
```

Output:

```
6
Pune
[2, 48, 18, 16, 15, 9]
['Arjun', 'Kabir', 'Meera', 'Riya']
```

How it works:

- `randint(1, 6)` returns an integer from 1 to 6, **including** both ends (unlike `range()`).
- `choice()` returns one item, `sample()` returns several distinct items, and `shuffle()` reorders a list in place.
- The `random` module is a **pseudo-random number generator**: it computes a sequence of numbers with a deterministic algorithm. The **seed** is the initial value of that algorithm, so the same seed always produces the same sequence and you get exactly the output above. Without `random.seed(42)`, Python seeds the generator from the operating system and the output changes on every run.

Seeds matter in machine learning, where data is shuffled and split at random. Fixing the seed makes an experiment reproducible: a colleague who runs your code gets the same split and the same scores. You will set seeds in NumPy on Day 19 and in scikit-learn on Day 25.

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

- A `date` object represents a calendar date, and a `timedelta` object represents a duration.
- Adding a `timedelta` to a date handles month and year boundaries correctly.
- Subtracting two dates returns a `timedelta`, whose `.days` attribute is the number of days.
- `strftime()` formats a date as text: `%d` is the day, `%B` the full month name and `%Y` the four-digit year.
- `weekday()` returns 0 for Monday through 6 for Sunday, so `4` means Friday.

Date arithmetic of this kind is common in business code: invoice due dates, subscription renewals, and the number of days between an order and its delivery. Use `date.today()` for the current date and `datetime.now()` for the current date and time.

### `collections.Counter`

A `Counter` is a dictionary subclass that maps each item to the number of times it occurs. On Day 6 you wrote this counting loop by hand; `Counter` does it in one call. Here it summarises the status of a batch of payments:

```python
from collections import Counter

statuses = "paid failed paid refunded paid failed".split()
counts = Counter(statuses)

print(counts)
print(counts["paid"])
print(counts.most_common(2))
```

Output:

```
Counter({'paid': 3, 'failed': 2, 'refunded': 1})
3
[('paid', 3), ('failed', 2)]
```

`most_common(n)` returns the `n` most frequent items as `(item, count)` tuples. Counting categories like this is one of the first steps in exploring any dataset.

### Reading the documentation

Every standard library module is documented at docs.python.org, under **Library Reference**. The built-in `help()` function shows the same documentation from inside Python. Run these two lines as a script:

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

If the help text is longer than the window, it opens in a pager. Press Space to scroll and `q` to close it.

The official documentation is the authoritative description of a function's parameters, return value and exceptions. Read it before you search the web: forum answers are often written for older versions.


---

## 3. Writing Your Own Module

Any `.py` file is a module, and its file name without `.py` is the module name. Moving reusable functions into their own module lets several scripts share one tested copy instead of each keeping its own. The simplest setup is to put the module in the same folder as the script that imports it.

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

In the terminal, move into `my-code` and run `python shop.py` (on macOS, `python3 shop.py`):

```
Rs. 1,250.00
Rs. 1,475.00
0.18
```

How it works:

- `import pricing` finds `pricing.py` and executes it from top to bottom, which defines `GST_RATE` and the two functions in the module's namespace.
- `shop.py` reaches those names through the module: `pricing.add_gst`, `pricing.GST_RATE`.
- The format specifier `:,.2f` inserts thousands separators and shows two decimal places.

The other import forms work too:

```python
from pricing import add_gst, format_rupees

print(format_rupees(add_gst(499)))
```

Output:

```
Rs. 588.82
```

### How Python finds a module

`import pricing` works in four steps, the same ones shown for `math` in Section 1:

1. **Check the cache.** `sys.modules` is a dictionary of every module already imported in the running program. If `pricing` is there, Python reuses that module object and goes straight to step 4. A module's code therefore runs only once per program run, however many files import it.
2. **Find.** Otherwise Python searches the folders listed in **`sys.path`**, in order, and uses the first `pricing.py` it finds. By default `sys.path` starts with:
   1. the folder that contains the script you ran (here, `my-code/`)
   2. the standard library
   3. the `site-packages` folder, where `pip` installs third-party packages
3. **Execute.** Python creates a module object, adds it to `sys.modules`, and runs `pricing.py` from top to bottom to fill it.
4. **Bind the name.** Python binds the name `pricing` in the importing file's namespace to the module object.

The search order has two practical consequences. Your own modules must be in the folder of the script you run (or in a package there, Section 6), and a file of yours can hide a standard library module with the same name (Section 5).

After the first import, a folder named **`__pycache__`** may appear next to `pricing.py`. Python compiles each module to **bytecode**, a lower-level form of the code that the interpreter executes, and caches it there so that later imports skip the compile step. Python manages this folder itself; it is listed in `.gitignore`, so Git never records it.

### Why split code into modules

| Benefit | Explanation |
|---|---|
| Separation of concerns | Each file has one responsibility: `storage.py` reads and writes files, `reports.py` calculates totals |
| Reuse | `pricing.py` can be imported by the shop, the invoice generator and the tests |
| Readability | A 150-line module can be read in one sitting; a 3,000-line file cannot |
| Collaboration | Several people can change different modules at the same time with fewer conflicts in Git |


---

## 4. `__name__` and the Main Guard

Python sets a variable named **`__name__`** in every module before executing it. Its value tells the module how it is being used:

![Running python pricing.py sets __name__ to "__main__", so the code under the main guard runs. When shop.py runs import pricing, __name__ is "pricing", so the guarded code is skipped.](images/main-guard.svg)

- When you **run** a file directly, its `__name__` is the string `"__main__"`.
- When a file is **imported**, its `__name__` is the module's name, for example `"pricing"`.

To observe this, add one line at the end of `pricing.py`:

```python
print(f"pricing.py is running. __name__ is {__name__!r}")
```

The `!r` (Day 7) prints the value with its quotes, so you can see that `__name__` is a string. Run `pricing.py` directly:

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

This is the problem the main guard solves. Importing a module executes all of its top-level code, so the `print()` in `pricing.py` also runs when `shop.py` imports it. Any test code or demo output at the bottom of a module would run every time another file imports it.

### The main guard

The **main guard** is the block `if __name__ == "__main__":`. Its code runs only when the file is run directly, because only then is `__name__` equal to `"__main__"`. Replace the `print()` line at the end of `pricing.py` with:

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

The checks run when you run `pricing.py` and are skipped when `shop.py` imports it. The file you run to start a program is its **entry point**. By convention, an entry point puts its top-level logic in a `main()` function and calls it from the main guard, so the file can also be imported (by tests, for example) without starting the program:

```python
def main():
    ...


if __name__ == "__main__":
    main()
```

---

## 5. Shadowing: Do Not Name Files After Modules

A file **shadows** a module when it has the same name as that module. Because the script's own folder is first in `sys.path`, `import` finds your file instead of the module. The resulting error is hard to diagnose, because the code itself is correct.

![Shadowing. A file named random.py in my-code runs import random. Python searches the script's own folder first, finds that same random.py, and stops, so random.randint raises AttributeError. The real random module in the standard library, which has randint, is never reached. Renaming the file, for example to dice_game.py, fixes it.](images/shadowing.svg)


For example, save this as `my-code/random.py`:

```python
import random

print(random.randint(1, 6))
```

Output (last line, path shortened):

```
AttributeError: module 'random' has no attribute 'randint' (consider renaming '...\my-code\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```

`import random` found your own `random.py` first, and your file has no `randint`. Python 3.13 and newer add the suggested fix in brackets; older versions show only the first part of the message.

Third-party packages can be shadowed in the same way. A file named `pandas.py` that runs `import pandas as pd` and calls `pd.read_csv()` fails with:

```
AttributeError: module 'pandas' has no attribute 'read_csv' (consider renaming '...\pandas.py' if it has the same name as a library you intended to import)
```

Do not name your files `random.py`, `math.py`, `json.py`, `csv.py`, `statistics.py`, `test.py`, `numpy.py`, `pandas.py`, or after any other module you use. Descriptive names such as `dice_game.py` or `sales_analysis.py` avoid the problem and also say what the file does. After renaming a file, delete the `__pycache__` folder next to it so that no stale bytecode remains.

---

## 6. Packages

A **package** is a folder of related modules that is imported with dotted names such as `toolkit.money`. A regular package contains a file named **`__init__.py`**, which marks the folder as a package and is executed when the package is first imported. The file is often empty.

![Reading from toolkit.money import format_rupees. toolkit is the package folder, which contains __init__.py, money.py and text.py. money is the file money.py inside it. format_rupees is the function defined in money.py. The folder toolkit sits next to main.py inside my-code.](images/package-tree.svg)

Packages are the next level of organisation after modules. Once a project has more than a handful of modules, grouping them into a package gives the code one importable name and keeps its files together.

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

- `toolkit.money` refers to the module `money` inside the package `toolkit`.
- `from toolkit.money import format_rupees` imports one function from a module in the package.
- `from toolkit import text` imports a whole module, which you then use as `text.initials()`.
- Python finds `toolkit` because it is in the folder of the script you ran, the first entry of `sys.path`.

The libraries you use from next week are large packages built the same way. `matplotlib.pyplot` is the module `pyplot` inside the package `matplotlib`, and `sklearn.model_selection` is the module `model_selection` inside the package `sklearn`.


---

## 7. Third-Party Packages, PyPI and pip

A **third-party package** is a package published by someone other than the Python core developers, such as pandas or requests. Most are published on **PyPI**, the Python Package Index (pypi.org), which hosts several hundred thousand projects. **pip** is the standard installer: it downloads a package from PyPI, together with the packages it depends on, and installs them into the `site-packages` folder of a Python installation.

![python -m pip install requests asks PyPI, the Python Package Index at pypi.org, for requests. pip downloads requests and the four packages it depends on, urllib3, idna, certifi and charset-normalizer, and installs all five into the site-packages folder of the python you ran.](images/pip-pypi.svg)

The command looks like this. Do not run it yet: Section 9 installs packages inside a virtual environment, which is the correct place for them.

```powershell
python -m pip install requests
```

Write `python -m pip` rather than plain `pip`. A computer often has more than one Python installation, and the `pip` command on the path is not necessarily the one that belongs to the `python` you run. `python -m pip` runs pip as a module of that exact interpreter, so the package is installed where that interpreter looks for it.

A package that a project needs in order to run is a **dependency**. Packages have dependencies of their own: installing `requests` also installs `urllib3`, `idna`, `certifi` and `charset-normalizer`, because `requests` imports them.

### The problem with one shared install

Packages installed into the system-wide Python are shared by every project on the computer. This causes three problems:

- **Version conflicts.** An older project needs pandas 2 and a new one needs pandas 3, but only one version can be installed at a time.
- **Unintended breakage.** Upgrading a package for one project can break another project that relied on the old behaviour.
- **Unknown dependencies.** The shared install mixes the packages of every project, so you cannot tell which ones a given project needs, and reproducing it on another computer becomes guesswork.

The standard solution is a separate virtual environment for each project. (On recent macOS and Linux systems, Python installed with Homebrew or the system package manager refuses `pip install` outside a virtual environment for these reasons, with an `externally-managed-environment` error.)

---

## 8. Virtual Environments

A **virtual environment** is a folder that contains its own Python executable and its own `site-packages` folder. While it is active, `python` runs that executable and `pip` installs into that `site-packages`, so the packages of one project are isolated from those of every other project. The environment is created from a Python installation already on your computer (it links to or copies that interpreter), and the `venv` module that creates it is part of the standard library.

![One Python on your computer, two projects. Each project has its own .venv folder with its own packages, so project A can use pandas 2 while project B uses pandas 3.](images/venv.svg)

![What activating .venv changes. Before activation, the prompt has no prefix, python is the global Python on your computer, and packages install into its shared site-packages. After .venv\Scripts\Activate.ps1, the prompt starts with (.venv), python means .venv\Scripts\python.exe, and packages install into .venv\Lib\site-packages, for this project only. sys.prefix ends in .venv when it is active.](images/venv-activate.svg)

Virtual environments are standard practice for any Python project with dependencies. They also make a project reproducible: the environment contains exactly the packages listed in the project's `requirements.txt` (Section 10), and nothing else.

Create the environment inside the project folder and name it `.venv`. This is the conventional name: the leading dot marks it as a tool folder rather than source code, and VS Code and standard `.gitignore` templates recognise it.

The steps below are for PowerShell, the default terminal in VS Code on Windows; the macOS command follows each Windows one. Read the whole section before running anything. You will run the commands for the course repository in Section 13.

### Step 1: Create the environment

In the terminal, in the project's root folder, run:

```powershell
python -m venv .venv
```

On macOS, run this instead:

```bash
python3 -m venv .venv
```

On macOS the Python installer provides the command `python3`; plain `python` is usually not defined until an environment is active.

The command prints nothing when it succeeds, and a `.venv` folder appears in the VS Code Explorer. On Windows its structure is:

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

On macOS it has `bin/` (with `python`, `pip` and `activate`) instead of `Scripts/`, and `lib/python3.x/site-packages/` instead of `Lib/site-packages/`.

### Step 2: Activate it

To **activate** an environment is to change the current terminal session so that `python` and `pip` refer to the environment's copies. Activation puts the environment's `Scripts` folder (macOS: `bin`) at the front of the `PATH` variable, the list of folders the terminal searches for commands. On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS:

```bash
source .venv/bin/activate
```

When activation succeeds, the prompt starts with `(.venv)`. On Windows:

```
(.venv) PS C:\Users\Arjun\Documents\Learning-Python>
```

On macOS:

```
(.venv) arjun@MacBook Learning-Python %
```

Once the environment is active, `python` works on macOS too.

### If activation is blocked (Windows only)

On many Windows computers, the first attempt fails with this error:

```
.venv\Scripts\Activate.ps1 : File C:\Users\Arjun\Documents\Learning-Python\.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system. For more information, see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.
```

The cause is the PowerShell **execution policy**, a security setting that controls whether script files (`.ps1`) may run. On Windows desktop editions the default policy blocks all scripts, including `Activate.ps1`. Change the setting once for your user account:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

If PowerShell asks you to confirm, type `Y` and press Enter. Then run the activation command again.

What the command does:

- `RemoteSigned` allows scripts created on your computer to run, while scripts downloaded from the internet must be signed by a trusted publisher. This is the policy Microsoft recommends for developers.
- `-Scope CurrentUser` applies the change to your account only, so it does not require administrator rights.

### Step 3: Check which Python is active

This command is the same on Windows and macOS:

```powershell
python -c "import sys; print(sys.prefix)"
```

`python -c "..."` runs a line of Python code from the terminal. `sys.prefix` is the root folder of the Python installation that is running. Output when the environment is active (your path will differ):

```
C:\Users\Arjun\Documents\Learning-Python\.venv
```

On macOS the path looks like `/Users/arjun/Documents/Learning-Python/.venv`.

If the path does not end in `.venv`, the environment is not active, and anything you install goes into another Python installation.

### Step 4: Deactivate

This command is the same on Windows and macOS:

```powershell
deactivate
```

The `(.venv)` prefix disappears and `python` refers to the system Python again. Activation applies only to the current terminal session, so closing the terminal also ends it.

### Using the environment in VS Code

1. Press `Ctrl + Shift + P` (on macOS, `Cmd + Shift + P`), type **Python: Select Interpreter**, and press Enter.
2. Choose the entry that shows `.\.venv\Scripts\python.exe` (on macOS, `./.venv/bin/python`).

VS Code now runs your files with this environment and activates it in every new terminal. Close any open terminal and open a new one (**Terminal > New Terminal**) for the change to apply.

### Rules for virtual environments

| Rule | Reason |
|---|---|
| One environment per project, in the project's root folder, named `.venv` | Projects stay separate, and tools find it automatically |
| Activate it in every new terminal | Otherwise `python` is the system Python and imports of installed packages fail |
| Never commit `.venv` to Git | It is large and specific to your computer; others rebuild it from `requirements.txt` |
| Never move or rename `.venv` | It stores absolute paths; delete it and create a new one instead |
| Never put your own code inside `.venv` | The folder is disposable and may be deleted and rebuilt at any time |

On Windows Command Prompt (not PowerShell), activate with `.venv\Scripts\activate.bat`. Linux uses the same commands as macOS.

---

## 9. Installing Packages with pip

With the environment active, `python -m pip` installs packages into the environment's `site-packages`. The pip commands are the same on Windows and macOS. To install an exact version, add `==` and the version number:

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

The last line, `Successfully installed`, confirms the result: pip installed `requests` and the four packages it depends on.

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

The `Location` line confirms that the package is installed inside `.venv`.

The name you install (the distribution name on PyPI) is not always the name you import. You install `scikit-learn` but write `import sklearn`, and you install `python-dotenv` but write `import dotenv`. Copy the install name from the library's official documentation: attackers publish packages with names similar to popular ones (typosquatting), and a mistyped install can run malicious code.


---

## 10. `requirements.txt` and Version Pinning

A **`requirements.txt`** file lists a project's dependencies, one per line. It is committed to Git with the code, so anyone who clones the project, including a deployment server or a CI pipeline, can rebuild the same environment with one command:

![requirements.txt carries an environment to another computer. On your computer, .venv has pandas 3.1.2 and requests 2.34.2. requirements.txt lists pandas==3.1.2 and requests==2.34.2 and is committed to Git. On another computer, python -m pip install -r requirements.txt installs exactly the same versions.](images/requirements-flow.svg)

```powershell
python -m pip install -r requirements.txt
```

### Version pinning

Most Python packages follow **semantic versioning**, a version scheme of the form `MAJOR.MINOR.PATCH`, for example `2.5.5`. Each part signals what kind of change a release contains:

| Part | Changes when | Can it break your code? |
|---|---|---|
| MAJOR (`2`.5.5) | functions are removed or behave differently | Yes |
| MINOR (2.`5`.5) | new features are added | Rarely |
| PATCH (2.5.`5`) | bugs are fixed | Very rarely |

**Version pinning** is specifying the exact version of each dependency with `==`. Compare the three ways to list a package:

| Line | Meaning |
|---|---|
| `pandas` | any version; the latest at the time of installation |
| `pandas>=3.0` | version 3.0 or newer |
| `pandas==3.1.2` | exactly version 3.1.2 (pinned) |

Pin every version in an application. Without pins, a project that worked in December can break in June because a fresh install picked up a new major version. With pinned versions, every installation on every computer is identical, and an upgrade happens only when you change the file deliberately.

### Creating the file

There are two ways:

1. **Write it by hand.** List only the packages your code imports directly, each with a pinned version. The file stays short and readable. This course uses this approach.
2. **Generate it** with `pip freeze`, which lists every installed package, including indirect dependencies (the packages your packages need), all pinned.

   On macOS:

   ```bash
   python -m pip freeze > requirements.txt
   ```

   The `>` operator redirects a command's output into a file instead of the screen. On Windows, use the command below instead: in Windows PowerShell (the version installed with Windows), `>` writes the file as UTF-16, which Git treats as binary and cannot diff. `Out-File -Encoding utf8` writes UTF-8:

   ```powershell
   python -m pip freeze | Out-File -Encoding utf8 requirements.txt
   ```

### The course `requirements.txt`

These are the libraries for Weeks 3 and 4, pinned to the versions the course was tested with on Python 3.13. Lines that start with `#` are comments:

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

You will create this file and install it in Section 13.

---

## 11. Keeping Secrets Out of Code: `.env` and `python-dotenv`

An **API key** is a secret token that identifies your account to a web service. From Day 15 you will call services that require one. Anyone who obtains the key can use the service as you, and on a paid service the usage is billed to you. Your course repository is public, and automated scanners search public GitHub repositories for leaked keys continuously, so a key committed there is typically found within minutes.

![.env holds WEATHER_API_KEY=demo-key-123. load_dotenv() and os.getenv() read it into your code. .env is listed in .gitignore and never pushed; .env.example, with fake values, is pushed instead.](images/env-secrets.svg)

**Rule: never write a secret in your code.** Keep it in an environment variable instead. This separates configuration from code: the same code runs on your laptop and on a server, and only the environment differs.

### Environment variables

An **environment variable** is a named string value that the operating system passes to a program when it starts. It is set outside the program's code, by the operating system, the terminal or a deployment platform. Python reads it with `os.getenv()` from the `os` module:

```python
import os

api_key = os.getenv("WEATHER_API_KEY")
print(api_key is None)
```

Output (when the variable is not set):

```
True
```

If the variable is not set, `os.getenv()` returns `None`, or the default passed as the second argument: `os.getenv("APP_MODE", "production")`. A value that is set is always a string, so convert numbers with `int()` or `float()`.

### The `.env` file

Setting environment variables by hand in every terminal session is impractical. The common alternative in development is a **`.env` file**: a local text file of `NAME=value` lines in the project's root folder, which is never committed.

`.env`:

```
WEATHER_API_KEY=demo-key-123
APP_MODE=development
```

Format: one variable per line, no spaces around `=`, and no quotes. By convention, names are written in upper case.

Create the file in VS Code (**File > New File**, then save it as `.env` in the repository's root folder). Finder on macOS hides files whose names start with a dot, and File Explorer on Windows sometimes does too; VS Code always shows them.

The **`python-dotenv`** package reads this file and sets its values as environment variables of the running program. You install it in Section 13, so the example below works only after that setup.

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

- `load_dotenv()` looks for a `.env` file in the script's folder, then in each parent folder in turn, so one `.env` in the repository's root folder serves scripts in every day folder. By default it does not overwrite variables that are already set in the environment.
- `TIMEOUT_SECONDS` is not in the file, so `os.getenv()` returns the default `"10"`.
- The program prints facts about the key, never the key itself. Terminal output, screenshots and log files are routinely shared, so a secret must never appear in them.

### Protecting the `.env` file

1. List `.env` in `.gitignore` (Section 12) so Git never commits it.
2. Commit a file named `.env.example` instead. It contains the same variable names with placeholder values, so anyone who clones the project knows which variables to set:

   ```
   WEATHER_API_KEY=your-key-here
   APP_MODE=development
   ```

---

## 12. Git: Version Control Basics

A **version control** system records every change to a set of files, so you can review the history, see who changed what and why, and restore any earlier state. **Git** is a distributed version control system and the industry standard: each copy of a repository holds the complete history, and platforms such as GitHub host a shared copy for a team.

![The Git workflow. git add moves changes from your working folder to the staging area. git commit saves them in your local repository. git push sends them to GitHub.](images/git-flow.svg)

![How .gitignore filters git add .: the working folder holds shop.py, .env, pricing.py, .venv/, requirements.txt and __pycache__/. .gitignore lists .env, .venv/ and __pycache__/, so those are never staged or committed. Only shop.py, pricing.py and requirements.txt are staged.](images/gitignore-filter.svg)

In practice, Git is what lets several people work on one codebase, lets you undo a change that broke something, and documents why the code looks the way it does. You have been running three Git commands since Day 1; this section explains what they do. The Git commands are the same on Windows and macOS.

### The core ideas

A **repository** (repo) is a project folder tracked by Git, together with its full history, which Git stores in a hidden `.git` folder.

A **commit** is a recorded snapshot of the project, with a message, an author, a date and a unique ID. For each commit you can see exactly which lines changed, and you can restore the project to that state.

A change moves through these stages:

```
working folder  --git add-->  staging area  --git commit-->  local repository  --git push-->  remote (GitHub)
(files you edit)              (next snapshot)                (history on your PC)            (history online)
```

- The **staging area** (also called the index) holds the changes selected for the next commit. It lets you commit one logical change at a time, for example a finished bug fix but not the half-written feature in another file.
- A **remote** is a copy of the repository hosted elsewhere, usually on GitHub. The default remote is named `origin`.
- To **push** is to upload your local commits to the remote.

### One-time setup

Git records an author name and email in every commit. Set them once on each computer:

```powershell
git config --global user.name "Arjun Mehta"
git config --global user.email "arjun@example.com"
```

Use your own name and the email of your GitHub account. The commands can be run in any folder, because `--global` applies the setting to every repository on this computer. They print nothing when they succeed; to check, run `git config --global user.name`, which prints the name you set.

### Starting a new repository

For a new project, run these commands in a terminal inside the project folder. Do not run them inside `Learning-Python`: it is already a repository, and `git init` there would create a repository nested inside another, which Git does not track as normal files. Exercise 7 of today's practice uses a separate folder for this reason.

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

"Untracked" means the file has never been committed. "Modified" means a committed file has changed since the last commit.

### Connecting to GitHub

1. On GitHub, create a new repository and leave it empty: do not add a README, `.gitignore` or licence. Any of those would create a commit on GitHub that your local repository does not have, and the first push would be rejected.
2. Copy its URL and run these commands, with your own username and repository name:

```powershell
git remote add origin https://github.com/your-username/expense-tracker.git
git branch -M main
git push -u origin main
```

| Command | Effect |
|---|---|
| `git remote add origin URL` | registers the GitHub repository under the name `origin` |
| `git branch -M main` | renames the current branch to `main` (a branch is a named line of commits; every repository starts with one) |
| `git push -u origin main` | uploads the commits; `-u` sets `origin/main` as the upstream, so later a plain `git push` is enough |

The first push asks you to sign in to GitHub, usually in a browser window. When the push succeeds, the output includes a line ending in `main -> main`. Refresh the GitHub page to see your files.

### The daily workflow

```powershell
git status
git add .
git commit -m "Complete Day 12 exercises"
git push
```

Write each commit message in the imperative mood, stating what the commit does: `Add CSV export to expense tracker`, not `changes` or `done`. Six months later, the commit history is often the only record of why a line of code changed, and vague messages make it useless.

### `.gitignore`

A **`.gitignore`** file lists patterns for files and folders that Git must not track. Matching files do not appear in `git status`, and `git add .` skips them. Typical entries are generated files (`__pycache__/`), environments (`.venv/`), secrets (`.env`) and editor settings. This is the main part of the `.gitignore` in the root folder of this course repository:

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

Create `.gitignore` as the **first** file of every new project, before the first commit. `.gitignore` affects only untracked files: once a file has been committed, adding it to `.gitignore` neither stops Git tracking it nor removes it from the history.

### If you commit a secret by mistake

If a `.env` file or an API key reaches GitHub:

1. **Revoke the key immediately** on the service's website and create a new one. Assume the old key has already been copied.
2. Stop tracking the file: run `git rm --cached .env` (which removes it from Git but keeps it on disk), make sure `.env` is in `.gitignore`, then commit and push.

A new commit does not remove the file from earlier commits, which remain public. That is why revoking the key comes first.


---

## 13. Setup for Weeks 3 and 4

Complete this setup now. You create one virtual environment for the whole course repository, and every day folder uses it.

Type each command in the VS Code terminal. Windows commands come first; where macOS differs, the macOS command follows.

**Step 1.** Open the `Learning-Python` folder in VS Code (**File > Open Folder**) and open a terminal (**View > Terminal**). Check which folder you are in (same command on Windows and macOS):

```powershell
pwd
```

The path must end in `Learning-Python`. If it does not, change to that folder with `cd`, for example `cd $HOME\Documents\Learning-Python` on Windows or `cd ~/Documents/Learning-Python` on macOS, adjusted to where your copy of the course is.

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

The first command takes a few seconds and prints nothing. On Windows, if activation is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and activate again. The prompt must start with `(.venv)`. With the environment active, `python` works on macOS too, and the remaining commands are the same on both systems.

**Step 3.** Upgrade pip inside the environment:

```powershell
python -m pip install --upgrade pip
```

The last line either starts with `Successfully installed pip-...` or says `Requirement already satisfied`. Both mean the step succeeded.

**Step 4.** In VS Code, create a file named `requirements.txt` in the repository's root folder (next to `README.md`). Type the contents shown in Section 10 and save it.

**Step 5.** Install everything:

```powershell
python -m pip install -r requirements.txt
```

This downloads several hundred megabytes and can take 5 to 15 minutes. Wait until the last line starts with `Successfully installed`. If it stops with an error, read the last lines of the output: the usual causes are a dropped internet connection (run the command again) or an inactive environment (check for `(.venv)`).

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

How it works: the `import` lines confirm that each library can be imported, and `importlib.metadata.version()` reads the installed version of each package by its distribution (install) name. A `ModuleNotFoundError` means the environment is not active or the installation did not finish.

**Step 8.** Check that Git ignores the environment, then commit the requirements file:

```powershell
git status
```

`.venv` must **not** appear in the output, because `.gitignore` excludes it. `requirements.txt` should appear as an untracked file, along with any other files you have not committed yet, such as `check_setup.py`. Then commit and push the requirements file:

```powershell
git add requirements.txt
git commit -m "Add course requirements with pinned versions"
git push
```

**From now on, the environment must be active in every terminal you use for the course.** VS Code activates it automatically once the interpreter is selected. If you see `ModuleNotFoundError: No module named 'pandas'`, check for the `(.venv)` prefix first.

---

## 14. Project Layout

A **project layout** is the conventional arrangement of folders and files in a project. Following a common layout means that a colleague, a reviewer or a tool such as pytest can open the project and find the code, the tests and the setup instructions without being told where they are.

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
| `README.md` | The first file people read: what the project does, how to install it and how to run it |
| `src/` | Keeps the program's code separate from data, tests and configuration files |
| One package, several modules | Each module has one responsibility, so code is easy to locate and change |
| `main.py` as the entry point | One obvious file to run: `python src/main.py` |
| `data/` | Keeps data files apart from code |
| `tests/` | Keeps tests apart from the code they test |

Today's practice project uses this layout, and so does the final project on Days 29 and 30. Daily exercises stay in each day's `my-code` folder. Use this layout for any project of your own that grows beyond a single script.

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
| test code at the bottom of a module | no error, but the code runs on every import | the code is not inside a main guard | move it under `if __name__ == "__main__":` |
| `git push` after creating the GitHub repository with a README | `error: failed to push some refs to '...'` | the remote has a commit that your local repository does not have | run `git pull --rebase origin main`, then `git push`; next time, create the GitHub repository empty |
| `.env` committed to GitHub | no error, but the secret is public | `.env` was not in `.gitignore` before the first commit | revoke the key first; then `git rm --cached .env`, add it to `.gitignore`, commit and push |

---

## Summary

```python
import math                          # import a module; use math.sqrt()
from math import sqrt, ceil          # import names; use sqrt()
import pandas as pd                  # alias; use pd.read_csv()

import random
random.seed(42)                      # same seed, same pseudo-random sequence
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
python -m venv .venv                         # create a virtual environment (Windows)
python3 -m venv .venv                        # create a virtual environment (macOS)
.venv\Scripts\Activate.ps1                   # activate (Windows PowerShell)
source .venv/bin/activate                    # activate (macOS)
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned   # Windows, once, if activation is blocked
deactivate                                   # leave the environment
python -m pip install pandas==3.1.2          # install a pinned version
python -m pip install -r requirements.txt    # install everything in the file
python -m pip list                           # list installed packages
python -m pip freeze | Out-File -Encoding utf8 requirements.txt   # save list (Windows)
python -m pip freeze > requirements.txt      # save list (macOS)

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

Answer each question before you open the answers.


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
