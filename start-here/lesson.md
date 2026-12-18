# Start Here: Python from Zero

This page is for you if you have never written code. It explains the basic ideas and words of Python in plain language. You do not need to remember it all. Read it once, press **Run** on the examples, and come back when a word feels unfamiliar. Each section links to the day that teaches the idea properly.

**Time:** about 1 hour. Nothing to install.

---

## 1. What Is a Program?

A **program** is a list of instructions that a computer follows exactly, from top to bottom. The computer does not guess what you meant.

![A program is like a recipe. On the left, a chai recipe has three steps: boil water, add tea leaves and milk, pour into a cup. On the right, the program has three matching lines: print("Boil water"), print("Add tea leaves and milk") and print("Pour into a cup"). Both are followed from top to bottom, exactly as written.](images/start-program-recipe.svg)

It is like a recipe for chai. A cook follows the steps in order. If a step is missing or unclear, the chai comes out wrong.

The instructions are called **code**. One complete instruction is called a **statement**. This program has three statements:

```python
print("Boil water")
print("Add tea leaves and milk")
print("Pour into a cup")
```

Output:

```text
Boil water
Add tea leaves and milk
Pour into a cup
```

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 2. What Is Python?

**Python** is a programming language: a way of writing instructions that both people and computers can read. It looks a little like English, but its rules are strict. These rules are called **syntax**. A missing bracket is a syntax mistake, and Python will not run the code until you fix it.

| English | Python |
|---|---|
| Show the word Namaste on the screen. | `print("Namaste")` |
| Remember that Riya is 24 years old. | `age = 24` |
| If the bill is Rs. 500 or more, say "Free delivery". | `if bill >= 500: print("Free delivery")` |

Python is free, easy to read, and very popular. It has ready-made code, called **libraries**, for almost every task. Most data science and AI work is done in Python.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 3. How Python Runs Your Code

A program called the Python **interpreter** reads your code and runs it one line at a time, from top to bottom. Whatever the program shows on the screen is its **output**.

![Top: your code, three print lines, goes into the Python interpreter, which reads it line by line, top to bottom, and produces the output Line 1 runs first, Line 2 runs second, Line 3 runs last. Bottom: when line 2, print(step_two), has a mistake, line 1 runs and prints Step 1, line 2 stops the program with a NameError, and line 3, print("Step 3"), never runs.](images/start-interpreter.svg)

```python
print("Line 1 runs first")
print("Line 2 runs second")
print("Line 3 runs last")
```

Output:

```text
Line 1 runs first
Line 2 runs second
Line 3 runs last
```

If Python cannot carry out a line, it stops there and shows an **error** message. Lines above the mistake have already run. Lines below it do not run. Here, line 2 uses the name `step_two`, which was never created:

```python
print("Step 1")
print(step_two)
print("Step 3")
```

Output (the file path is shortened):

```text
Step 1
Traceback (most recent call last):
  File ".../steps.py", line 2, in <module>
    print(step_two)
          ^^^^^^^^
NameError: name 'step_two' is not defined
```

`Step 3` never appears. Section 16 shows how to read an error.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md) and [Day 7](../week-1-basics/day-07-review/lesson.md).

---

## 4. Where You Write and Run Code

You can run Python in two places: on this website and on your own computer. The results are the same.

![Two places to run Python. On this website: an example in the page with a Run button; pressing Run shows the output under it, with nothing to install. On your computer: you write hello.py in a code editor such as VS Code, then type python hello.py in the terminal (python3 on macOS), and the output appears in the terminal.](images/start-where-code-runs.svg)

**On this website**, every example has a **Run** button. **Edit** lets you change the example first. The **Playground**, in the menu at the top, is an empty page for your own code.

**On your computer**, you need two tools:

- A **code editor**, where you write code. The course uses **VS Code**, which is free. An editor with extra tools for running and checking code is called an **IDE**.
- A **terminal**, a window where you type commands and press `Enter` to run them.

Python code is saved in a **file** whose name ends in `.py`, such as `hello.py`. The location of a file, such as `my-code/hello.py`, is its **path**. To run the file, open the terminal in its folder and type:

```text
# Windows
python hello.py
# macOS
python3 hello.py
```

[SETUP.md](../SETUP.md) shows how to install Python and VS Code. You need it for the practice on [Day 1](../week-1-basics/day-01-hello-python/lesson.md), but not for this page.

---

## 5. Your First Instructions: print, Text and Comments

`print()` shows a value on the screen.

Text goes inside quotes, `"like this"` or `'like this'`. Text in quotes is called a **string**. Without quotes, Python treats a word as a name or a calculation.

```python
print("Hello, Riya")
print("2 + 3")
print(2 + 3)
```

Output:

```text
Hello, Riya
2 + 3
5
```

`"2 + 3"` is text, so it is printed as it is. `2 + 3` is a calculation, so Python prints `5`.

A **comment** starts with `#`. It is a note for people, and Python ignores it.

```python
# Greeting shown when the shop opens
print("Welcome to Asha's shop")
```

Output:

```text
Welcome to Asha's shop
```

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 6. Values and Types

A **value** is one piece of data, such as `24` or `"Riya"`. Every value has a **type**, which says what kind of data it is.

![Each value has a type. 24 is an int, a whole number. 99.5 is a float, a number with a decimal point. "Riya" is a str, text. True is a bool, yes or no. ["rice", "dal", "milk"] is a list, an ordered collection. {"name": "Riya", "city": "Pune"} is a dict, values stored under keys.](images/start-value-types.svg)

| Type | Name in Python | What it holds | Examples |
|---|---|---|---|
| **Integer** | `int` | whole numbers | `24`, `-7`, `0` |
| **Float** | `float` | numbers with a decimal point | `99.5`, `3.0` |
| **String** | `str` | text, in quotes | `"Riya"`, `"Pune"` |
| **Boolean** | `bool` | `True` or `False` | `True`, `False` |

`type()` tells you the type of a value:

```python
print(type(24))
print(type(99.5))
print(type("Riya"))
print(type(True))
```

Output:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

Two more types hold many values. A **list** keeps values in order, in square brackets. A **dictionary** stores values under names called keys, in curly braces.

```python
cart = ["rice", "dal", "milk"]
profile = {"name": "Riya", "city": "Pune"}

print(cart)
print(profile["city"])
```

Output:

```text
['rice', 'dal', 'milk']
Pune
```

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md), [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md) (lists) and [Day 6](../week-1-basics/day-06-dicts-sets/lesson.md) (dictionaries).

---

## 7. Variables: Names for Values

A **variable** is a name for a value, so you can use the value later. You create one with a name, `=`, and a value.

![A variable is a label on a value. name points to "Riya", age points to 24 and city points to "Pune". Then age = 25 moves the label age to the new value 25, and the old value 24 is forgotten.](images/start-variable-label.svg)

```python
name = "Riya"
age = 24
city = "Pune"

print(name)
print(age)
age = 25
print(age)
```

Output:

```text
Riya
24
25
```

In Python, `=` means "store this value under this name". This is called **assignment**. `age = 25` gives `age` a new value, and the old value `24` is gone.

Use lowercase words joined by underscores, such as `total_price`. Choose names that say what the value means.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 8. Calculations and Comparisons

Python can calculate, like a calculator. Symbols such as `+` and `*` are called **operators**. Python can also compare values, and the answer is `True` or `False`.

![Left: quantity = 3 stores the value 3 under the name quantity. Right: quantity == 3 asks a question. Python looks up quantity, compares 3 == 3, and answers True without changing anything.](images/start-assign-vs-compare.svg)

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` | add, subtract | `250 + 50` | `300` |
| `*` | multiply | `250 * 3` | `750` |
| `/` | divide (always gives a decimal) | `10 / 4` | `2.5` |
| `//` | divide and drop the remainder | `10 // 4` | `2` |
| `%` | remainder | `10 % 4` | `2` |
| `**` | power | `2 ** 3` | `8` |
| `==` | is equal to | `3 == 3` | `True` |
| `!=` | is not equal to | `3 != 3` | `False` |
| `>` `<` `>=` `<=` | greater than, less than, or equal | `250 > 200` | `True` |

```python
price = 250
quantity = 3
total = price * quantity

print(total)
print(10 / 4)
print(total > 500)
print(quantity == 3)
```

Output:

```text
750
2.5
True
True
```

Do not mix up `=` and `==`. `quantity = 3` stores a value. `quantity == 3` asks a question and gives `True` or `False`.

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) and [Day 3](../week-1-basics/day-03-decisions/lesson.md).

---

## 9. Making Decisions: if, elif and else

`if` runs some lines only when a condition is `True`. `elif` (else if) checks another condition. `else` covers every other case. Python checks from the top and runs only the first part that matches.

![A fork in the road for total = 650. The first question, total >= 500, is True, so Python prints Free delivery and skips the rest. If it were False, the next question, total >= 300, would decide between Delivery fee: Rs. 20 and, through else, Delivery fee: Rs. 40. Every road then joins and prints Thank you for your order.](images/start-if-fork.svg)

```python
total = 650

if total >= 500:
    print("Free delivery")
elif total >= 300:
    print("Delivery fee: Rs. 20")
else:
    print("Delivery fee: Rs. 40")

print("Thank you for your order")
```

Output:

```text
Free delivery
Thank you for your order
```

`650 >= 500` is `True`, so Python prints `Free delivery` and skips the rest. The last line is not indented, so it always runs. Change `total` to `350` or `100` and run it again.

Each `if`, `elif` and `else` line ends with a colon `:`. The lines under it are moved in by four spaces. This is called **indentation**, and lines indented together form a **block**.

Learn more on [Day 3](../week-1-basics/day-03-decisions/lesson.md).

---

## 10. Repeating: for and while Loops

A **loop** runs the same lines many times. A `for` loop runs once for each item in a list. A `while` loop runs as long as a condition is `True`.

![The for loop goes round once for each name in the list "Riya", "Asha", "Arjun". Each time round, it takes the next name, stores it in name, and runs the indented line, which prints Good morning, Riya, then Asha, then Arjun. When no names are left, the loop ends.](images/start-loop-circle.svg)

```python
for name in ["Riya", "Asha", "Arjun"]:
    print(f"Good morning, {name}")
```

Output:

```text
Good morning, Riya
Good morning, Asha
Good morning, Arjun
```

Each time round, `name` holds the next item in the list. The `f` before the quotes makes an **f-string**: Python puts the value of `name` where `{name}` is.

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Go")
```

Output:

```text
3
2
1
Go
```

The loop stops when `count > 0` becomes `False`. A `while` loop must change something inside it, or it never stops.

Learn more on [Day 4](../week-1-basics/day-04-loops/lesson.md).

---

## 11. Functions: Named, Reusable Actions

A **function** is a named action you can use many times. `print` is a function. Using a function is called **calling** it: write its name and round brackets.

![A function is a machine. The argument 100 goes into add_gst. Inside, the parameter amount holds 100 and the body runs return round(amount * 1.18, 2). The return value 118.0 comes out, and add_gst(100) is replaced by 118.0.](images/start-function-machine.svg)

The values inside the brackets are **arguments**. The result the function gives back is its **return value**. Functions that come with Python are called **built-in functions**:

```python
print(len("Riya"))
print(max([120, 45, 250, 80]))
print(round(99.567, 1))
```

Output:

```text
4
250
99.6
```

`len` counts the characters, `max` finds the largest number, and `round` rounds to one decimal place.

You can write your own function with `def`:

```python
def add_gst(amount):
    return round(amount * 1.18, 2)

print(add_gst(100))
print(add_gst(250))
```

Output:

```text
118.0
295.0
```

- `def add_gst(amount):` creates a function named `add_gst`. Nothing runs yet.
- `amount` is a **parameter**: the name that receives the argument.
- `return` sends the result back.
- `add_gst(100)` calls the function with `amount` as `100`, and gives `118.0`.

Write the logic once and use it anywhere. If the GST rate changes, you change one line.

Learn more on [Day 8](../week-2-structured-programs/day-08-functions/lesson.md).

---

## 12. Methods and the Dot

A **method** is a function that belongs to a value. You call it with a dot: `name.upper()`. Each type has its own methods.

![The dot means "use the tool that belongs to this value". name.upper(): the value name, which is "riya sharma", then the dot, then its method upper(), gives "RIYA SHARMA". cart.append("milk"): the list cart, then the dot, then its method append, adds "milk", so cart becomes rice, dal, milk.](images/start-method-dot.svg)

```python
name = "riya sharma"
print(name.upper())
print(name.title())

cart = ["rice", "dal"]
cart.append("milk")
print(cart)
```

Output:

```text
RIYA SHARMA
Riya Sharma
['rice', 'dal', 'milk']
```

`upper()` gives the text in capital letters. `title()` capitalises each word. `append()` adds an item to the end of a list. Strings have `upper`, lists have `append`, and not the other way round.

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) and [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md).

---

## 13. Objects and Classes

In Python, every value is an **object**: data together with the methods of its type. A **class** is the blueprint for a type of object. An object made from a class is called an **instance**.

![A class is a blueprint, and objects are the houses built from it. The class MetroCard describes an owner and a balance. Two separate objects are built from it: riya_card, with owner "Riya" and balance 200, and asha_card, with owner "Asha" and balance 500.](images/start-class-blueprint.svg)

`str`, `int` and `list` are classes that come with Python. You can also write your own. You do not need to understand every line of this preview yet:

```python
class MetroCard:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

riya_card = MetroCard("Riya", 200)
asha_card = MetroCard("Asha", 500)

print(riya_card.owner, riya_card.balance)
print(asha_card.owner, asha_card.balance)
print(type(riya_card))
```

Output:

```text
Riya 200
Asha 500
<class '__main__.MetroCard'>
```

`MetroCard` is the blueprint. `riya_card` and `asha_card` are two separate objects, each with its own owner and balance.

Learn more on [Day 13](../week-2-structured-programs/day-13-oop-part-1/lesson.md).

---

## 14. Modules and import

A **module** is a file of ready-made Python code: functions and values you can use. Python comes with many modules, such as `math`, `random` and `datetime`. To use one, bring it into your program with **`import`**.

![Importing is bringing a toolbox onto your desk. The cupboard, the standard library, holds toolboxes called math, random, datetime and statistics. Your program, the desk, starts with only everyday tools such as print and len. The line import math brings the math toolbox, which holds sqrt, pi and ceil, onto the desk. Then math.sqrt(16) reaches inside it for sqrt and gives 4.0.](images/start-import-toolbox.svg)

Think of a cupboard of toolboxes. A few tools, such as `print` and `len`, are always on your desk. For anything else, you fetch a toolbox. `import math` fetches the `math` toolbox.

### Using a module: import math

After `import math`, write `math`, a dot, and the tool's name:

```python
import math

print(math.sqrt(16))
print(math.pi)
print(math.ceil(4.2))
```

Output:

```text
4.0
3.141592653589793
5
```

`math.sqrt(16)` means "use `sqrt` from `math`". It gives the square root, `4.0`. `math.pi` is the number pi. `math.ceil(4.2)` rounds up to `5`.

Put imports at the top of the file. The name `math` does not exist until the import runs.

### Taking out only the tools you need: from ... import

`from ... import` brings single tools straight in, so you do not write `math.` each time:

```python
from math import sqrt, pi

print(sqrt(25))
print(round(pi, 2))
```

Output:

```text
5.0
3.14
```

This is shorter, but a reader cannot see at once where `sqrt` came from. As a beginner, prefer `import math`.

### Two more standard modules: random and datetime

`random` makes random choices:

```python
import random

random.seed(1)
print(random.randint(1, 6))
print(random.choice(["Riya", "Asha", "Arjun"]))
```

Output:

```text
2
Arjun
```

`randint(1, 6)` gives a whole number from 1 to 6. `choice` picks one item from a list. `random.seed(1)` makes the results the same on every run, so you can check them. Remove that line to get different results each time.

`datetime` works with dates:

```python
import datetime

today = datetime.date(2026, 12, 18)
exam = datetime.date(2027, 1, 15)
days_left = exam - today

print(days_left.days)
print(exam.year)
```

Output:

```text
28
2027
```

`datetime.date(year, month, day)` creates a date. Subtracting two dates gives the gap, and `.days` gives it in days.

### Nicknames with as

`import ... as ...` gives a module a shorter name, called an **alias**:

```python
import statistics as stats

marks = [72, 85, 91, 64, 85]
print(stats.mean(marks))
print(stats.median(marks))
```

Output:

```text
79.4
85
```

In Weeks 3 and 4 you will write `import pandas as pd` and `import numpy as np`. Everyone uses these short names, so `pd.` always means "from pandas".

### Standard library, third-party and your own modules

![Modules come from three places, and all are used with import. The standard library, such as math, random and datetime, comes with Python. Third-party libraries, such as pandas, numpy and requests, are downloaded once from PyPI with pip. Your own module is a file you wrote, such as pricing.py, in the same folder. All three arrows end at your program, shop.py.](images/start-module-sources.svg)

| Where it comes from | What it means | Examples | How you get it |
|---|---|---|---|
| **Standard library** | modules that come with Python | `math`, `random`, `datetime`, `statistics` | already there: just `import` it |
| **Third-party library** | code shared by other people | pandas, NumPy, requests | install it once with pip (Section 15), then `import` it |
| **Your own module** | a `.py` file you wrote | `pricing.py` | keep it in the same folder, then `import pricing` |

Any `.py` file you write is a module. Another file in the same folder can import it by its name, without `.py`. Here are two files in one folder:

```text
my-code/pricing.py
------------------
GST_RATE = 0.18

def add_gst(amount):
    return round(amount * (1 + GST_RATE), 2)


my-code/shop.py
---------------
import pricing

print(pricing.add_gst(1250))
print(pricing.GST_RATE)
```

Running `python shop.py` prints `1475.0` and then `0.18`. `pricing.add_gst` works just like `math.sqrt`. Large programs are split into files like this.

### What happens when you import

When Python runs `import math`, it:

![What import math does, in three steps. Step 1, find the file: Python looks in your program's folder, then the standard library, then the installed libraries, and uses the first match. Step 2, run it once: the module's code runs top to bottom and creates sqrt, pi and ceil. Step 3, give you a name: the name math now refers to the module, so math.sqrt(16) gives 4.0.](images/start-import-steps.svg)

1. **Finds the file.** It looks in your program's folder first, then the standard library, then installed libraries.
2. **Runs it once.** This creates the module's functions and values. Importing it again reuses it.
3. **Gives you a name.** `math` now refers to the module, so `math.sqrt` works.

Because your folder is searched first, do not name your own file `random.py` or `math.py`. Python would import your file instead of the real module.

### Common import errors

```python
import maths
```

Output (the file path is shortened):

```text
Traceback (most recent call last):
  File ".../typo.py", line 1, in <module>
    import maths
ModuleNotFoundError: No module named 'maths'
```

The module is called `math`, not `maths`. **`ModuleNotFoundError`** means Python could not find a module with that name.

```python
import math

print(ceil(4.2))
```

Output (the file path is shortened):

```text
Traceback (most recent call last):
  File ".../no_prefix.py", line 3, in <module>
    print(ceil(4.2))
          ^^^^
NameError: name 'ceil' is not defined
```

`import math` gives you the name `math`, not `ceil`. Write `math.ceil(4.2)`.

| What you wrote | Error | Fix |
|---|---|---|
| `import maths` | `ModuleNotFoundError` | `import math` |
| `ceil(4.2)` after `import math` | `NameError: name 'ceil' is not defined` | `math.ceil(4.2)` |
| `math.sqrt(16)` with no import | `NameError: name 'math' is not defined` | put `import math` at the top |
| `math.squareroot(16)` | `AttributeError: module 'math' has no attribute 'squareroot'` | use the right name: `math.sqrt` |
| `import pandas` before installing it | `ModuleNotFoundError: No module named 'pandas'` | install it with pip (Section 15) |
| your own file named `random.py` | `AttributeError` when you use `random.randint` | rename your file, for example `dice_game.py` |

Learn more on [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md).

---

## 15. Libraries, Packages, pip and Virtual Environments

For bigger jobs, such as analysing large data, people use **third-party libraries**: free code shared by other programmers.

![pip downloads libraries from PyPI into one project's virtual environment. PyPI, at pypi.org, holds libraries such as requests, pandas and numpy. Typing python -m pip install requests in the terminal downloads requests into the .venv folder of project A, its private shelf. Project B has its own .venv shelf with its own libraries, so the two projects never clash.](images/start-pip-venv.svg)

- A **module** is one `.py` file.
- A **package** is a folder of related modules.
- A **library** is code shared for others to use, such as pandas. People often say "library" and "package" for the same thing.
- **PyPI** (pypi.org) is the website where libraries are published.
- **pip** is the tool that downloads and installs a library from PyPI.

pip is a terminal command, not Python code:

```text
# Type this in the terminal (on macOS, use python3)
python -m pip install requests
```

`python -m pip` makes sure the library is installed for the Python you are using. After that, `import requests` works.

A **virtual environment** is a private set of libraries for one project, kept in a folder called `.venv`. Each project gets its own, so projects do not clash.

```text
# Type these in the terminal, inside your project folder (on macOS, use python3 for the first one)
python -m venv .venv
python -m pip install pandas
```

The first command creates the environment. Before the second, you **activate** it; Day 12 shows how. You do not need this before Day 12.

Learn more on [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md).

---

## 16. Errors Are Normal

Every programmer sees errors every day. An error tells you what went wrong and where.

![Read a traceback from the bottom up. 1, the last line: NameError: name 'totl' is not defined. Did you mean: 'total'? says what went wrong. 2, the line above shows the code that failed, print(totl), with markers under totl. 3, the File line gives the line number, line 5. 4, the top line, Traceback (most recent call last), is only a heading. The fix is print(total).](images/start-traceback.svg)

An error that happens while the program runs is called an **exception**. Python then prints a **traceback**, a report of what happened and where:

```python
price = 250
quantity = 3
print("Working out the total")
total = price * quantity
print(totl)
```

Output (the file path is shortened):

```text
Working out the total
Traceback (most recent call last):
  File ".../shop.py", line 5, in <module>
    print(totl)
          ^^^^
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

Read a traceback **from the bottom up**:

1. **The last line** says what went wrong: `NameError`, and a hint, `Did you mean: 'total'?`
2. **The line above** shows the code that failed. The `^^^^` marks point at the problem.
3. **The `File` line** gives the line number: `line 5`.
4. **The top line** is only a heading.

The fix is `print(total)`. A mistake in code is a **bug**, and fixing it is **debugging**.

| Error | What it means | Example that causes it |
|---|---|---|
| `NameError` | Python does not know this name | `pritn("hi")` |
| `TypeError` | the action does not work on this type | `"Age: " + 5` |
| `ValueError` | the type is right, but the value is not | `int("abc")` |
| `SyntaxError` | the code breaks Python's grammar | `print("hi"` |
| `IndentationError` | the spaces at the start of a line are wrong | an `if` with no indented line under it |

Learn more on [Day 7](../week-1-basics/day-07-review/lesson.md) and [Day 10](../week-2-structured-programs/day-10-exceptions/lesson.md).

---

## 17. Putting It Together: One Small Program

This program uses most of this page: an import, a function, a list, a loop, a decision and output. It works out a shopping bill.

![How the shopping program runs, top to bottom. import math fetches the math toolbox. def add_gst defines the function, and nothing runs yet. prices holds 120, 45, 250 and 80. The for loop adds them, so total goes 120, 165, 415, 495. add_gst(495) returns 584.1, stored in final. The first print shows Items: 4, total with GST: Rs. 584.1. The if checks 584.1 >= 500, which is True, so it prints Free delivery. math.ceil(4 / 3) rounds 1.33 up to 2, and the last print shows Boxes needed: 2.](images/start-program-flow.svg)

Predict what it prints, then run it.

```python
import math

def add_gst(amount):
    return round(amount * 1.18, 2)

prices = [120, 45, 250, 80]  # cart prices in rupees
total = 0
for price in prices:
    total = total + price

final = add_gst(total)
print(f"Items: {len(prices)}, total with GST: Rs. {final}")

if final >= 500:
    print("Free delivery")
else:
    print("Delivery fee: Rs. 40")

boxes = math.ceil(len(prices) / 3)
print(f"Boxes needed: {boxes}")
```

Output:

```text
Items: 4, total with GST: Rs. 584.1
Free delivery
Boxes needed: 2
```

- The loop adds the prices, so `total` becomes `495`.
- `add_gst(495)` returns `584.1`, stored in `final`.
- `584.1 >= 500` is `True`, so it prints `Free delivery`.
- One box holds 3 items. `4 / 3` is `1.33`, and `math.ceil` rounds it up to `2`.

Change the prices so the total is below Rs. 500, or add a fifth price, and run it again.

Learn more on [Day 7](../week-1-basics/day-07-review/lesson.md).

---

## 18. Words You Will Hear

The [Glossary](../GLOSSARY.md) has every term in the course.

| Word | Meaning in plain English |
|---|---|
| **Program** | instructions a computer follows in order |
| **Code** | the instructions, written in a programming language |
| **Syntax** | the grammar rules of a language |
| **Interpreter** | the program that reads and runs your Python code |
| **Value** | one piece of data, such as `24` or `"Riya"` |
| **Type** | the kind of a value, such as `int` or `str` |
| **Variable** | a name for a value, such as `age` |
| **String** (`str`) | text in quotes: `"Pune"` |
| **List** | values in order, in square brackets: `[120, 45]` |
| **Dictionary** (`dict`) | values stored under keys: `{"name": "Riya"}` |
| **Function** | a named action you can reuse, such as `len` |
| **Argument** | a value you pass to a function: `"Riya"` in `len("Riya")` |
| **Return value** | the result a function gives back |
| **Method** | a function that belongs to a value: `name.upper()` |
| **Class** | the blueprint for a type of object |
| **Module** | a `.py` file you can import, such as `math` |
| **Import** | bringing a module into your program: `import math` |
| **Library** | shared code you install and import, such as pandas |
| **pip** | the tool that installs libraries |
| **Terminal** | a window where you type commands |
| **Error** | Python's message when it cannot run an instruction |
| **Bug** | a mistake in a program |

---

## 19. What Next

Go to [Day 1](../week-1-basics/day-01-hello-python/lesson.md) to write your first real programs. To write code on your own computer, follow [SETUP.md](../SETUP.md) first. [How to Study](../HOW-TO-STUDY.md) explains the daily routine.

While you read:

- **Run** runs an example. **Edit** lets you change it first. Predict the output before you press Run.
- **Dotted words** show a short meaning when you hover over them.
- **Hover over code** to see what each part means.
- **Mark day complete**, at the end of each lesson, saves your progress.

Come back to this page whenever a word is unclear.
