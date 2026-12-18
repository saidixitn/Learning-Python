# Start Here: Python from Zero

This page introduces the core ideas and vocabulary of Python for readers who have not programmed before. Each section defines one concept, explains where it is used in real work, and shows a short example that you can execute with the **Run** button. The Day lessons cover each topic in depth, and every section ends with a link to the relevant day.

**Time:** about 2 hours, including running the examples. Nothing to install.

You do not need to memorise this page. Read it once, run the examples, and return to it as a reference when a term in a later lesson is unclear.

---

## 1. What Is a Program?

A **program** is a sequence of instructions that a computer executes in a defined order. The instructions are written as **source code**, usually shortened to **code**: text that follows the rules of a programming language.

![A program runs its statements in order, top to bottom. Statement 1, subtotal = 1200, makes the name subtotal refer to 1200. Statement 2, gst = subtotal * 0.18, uses that value and makes gst refer to 216.0. Statement 3, print("Total:", subtotal + gst), writes Total: 1416.0 to the output. Statement 2 depends on statement 1, so the order matters.](images/start-program-recipe.svg)

Each complete instruction is called a **statement**. Python executes statements one after another, from the top of the file to the bottom, unless a statement such as `if` or `for` (Sections 9 and 10) changes that order. The computer does not infer intent. It does exactly what the code says, so a statement with a wrong value or in the wrong place produces a wrong result or an error.

```python
subtotal = 1200
gst = subtotal * 0.18
print("Total:", subtotal + gst)
```

Output:

```text
Total: 1416.0
```

The first statement stores the number 1200 under the name `subtotal`. The second calculates 18% GST from it, and the third displays the total. The order matters: the second statement uses the result of the first, so if the two were swapped, Python would stop with an error because `subtotal` would not exist yet. A data-cleaning script or a web API is built from the same kind of statements, only many more of them.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 2. What Is Python?

**Python** is a high-level, interpreted programming language. You write instructions in a `.py` file, and the Python **interpreter** executes them.

*High-level* means the language takes care of machine details such as memory management, so your code describes the task rather than the hardware. *Interpreted* means you run the source file directly with the interpreter, without a separate step that first builds a standalone executable. Section 3 explains what the interpreter does.

Why it is widely used:

- **Readable syntax**, so code is easy to review and maintain. **Syntax** is the set of rules that defines how valid code is written. Python's rules are strict: code that breaks them does not run.
- **A large standard library** that ships with Python, and over 500,000 third-party packages on **PyPI**, the Python Package Index.
- **The main language for data analysis and machine learning**, through libraries such as NumPy, pandas, scikit-learn and PyTorch. It is also widely used for web back ends, automation scripts and testing.

What it is not: Python is not the fastest language. Heavy numeric work runs in libraries written in C, which Python calls for you. This is why NumPy and pandas can process millions of values quickly: the repeated work runs in compiled C code, not line by line in Python.

A few instructions and the Python statements that express them:

| Instruction | Python |
|---|---|
| Display the text Namaste. | `print("Namaste")` |
| Store the number 24 under the name `age`. | `age = 24` |
| If the bill is Rs. 500 or more, display "Free delivery". | `if bill >= 500: print("Free delivery")` |

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 3. How Python Runs Your Code

The **interpreter** is the program that reads Python source code and executes it. When you run a file, the interpreter first checks the whole file against Python's syntax and translates it into **bytecode**, a compact set of low-level instructions. It then executes the bytecode statement by statement, from top to bottom. Anything the program displays is its **output**.

![Top: your code, three print lines, goes into the Python interpreter, which compiles it to bytecode and executes it statement by statement, top to bottom, producing the output Line 1 runs first, Line 2 runs second, Line 3 runs last. Bottom: when line 2, print(step_two), uses an undefined name, line 1 has already run and printed Step 1, line 2 raises a NameError that stops the program, and line 3, print("Step 3"), never runs.](images/start-interpreter.svg)

The interpreter you install from python.org is called **CPython**, because it is written in C.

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

Errors stop a program at two different moments:

- A **syntax error** is detected before anything runs. If any line in the file breaks Python's grammar, no statement executes.
- A **runtime error**, called an **exception** in Python, happens while the program runs. Statements before it have already executed; statements after it do not.

In this example, line 2 refers to the name `step_two`, which was never defined:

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

Line 1 has already run, so `Step 1` is printed. Line 2 raises a `NameError`, and line 3 never runs. The error report is called a traceback; Section 16 explains how to read it.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md) and [Day 7](../week-1-basics/day-07-review/lesson.md).

---

## 4. Where You Write and Run Code

You can run Python in two places: in your browser on this website, or with Python installed on your own computer. Both run the same language and produce the same output.

![Two places to run Python. On this website: an example in the page with a Run button; pressing Run shows the output under it, with nothing to install. On your computer: you write hello.py in a code editor such as VS Code, then type python hello.py in the terminal (python3 on macOS), and the output appears in the terminal.](images/start-where-code-runs.svg)

**On this website**, each example has a **Run** button, which executes the code in your browser using Pyodide, a version of CPython built to run in web pages. **Edit** lets you change the code before running it, and the **Playground**, in the top menu, is an empty editor for your own experiments.

**On your computer**, you work with two tools, the same ones used in professional development:

- A **code editor**, the program in which you write code. The course uses VS Code, which is free. An editor with built-in tools for running, testing and debugging code is called an **IDE** (integrated development environment).
- A **terminal**, a text window in which you type commands and press `Enter` to run them. Developers use it to run scripts, install packages and work with Git.

Python code is saved in a **file** with the `.py` extension, such as `hello.py`. A file that you run directly is often called a **script**. The location of a file, such as `my-code/hello.py`, is its **path**. To run a script, open the terminal in the file's folder and type:

```text
# Windows
python hello.py
# macOS
python3 hello.py
```

[SETUP.md](../SETUP.md) shows how to install Python and VS Code. You need it for the practice on [Day 1](../week-1-basics/day-01-hello-python/lesson.md), but not for this page.

---

## 5. Your First Instructions: print, Text and Comments

`print()` is a built-in function that writes one or more values to the output, followed by a new line. Developers use it constantly to check values while writing and debugging code.

A **string** is a sequence of characters written inside single or double quotes, such as `"Hello"` or `'Hello'`. Its type is `str`. The quotes mark the text as data. Without them, Python reads a word as a name, or as part of an **expression**: a piece of code that produces a value, such as `2 + 3`.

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

`"2 + 3"` is a string, so it is printed exactly as written. `2 + 3` is an expression, so Python evaluates it and prints the result, `5`.

A **comment** is text that starts with `#` and continues to the end of the line. Python ignores comments. They are written for people reading the code, and are most useful when they explain *why* the code does something that is not obvious from the code itself.

```python
# Printed at the top of every receipt
print("Asha Stores, Pune")
```

Output:

```text
Asha Stores, Pune
```

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 6. Values and Types

A **value** is a single piece of data, such as `24` or `"Riya"`. Every value has a **type**, which determines what data it can represent and which operations work on it: you can divide one number by another, but not one string by another.

![Each value has a type. 24 is an int, a whole number. 99.5 is a float, a number with a decimal point. "Riya" is a str, text. True is a bool, a truth value: True or False. Collections hold many values: ["rice", "dal", "milk"] is a list, an ordered sequence, and {"name": "Riya", "city": "Pune"} is a dict, a set of key-value pairs.](images/start-value-types.svg)

| Type | Name in Python | What it holds | Examples |
|---|---|---|---|
| **Integer** | `int` | whole numbers | `24`, `-7`, `0` |
| **Float** | `float` | numbers with a decimal point | `99.5`, `3.0` |
| **String** | `str` | text, written in quotes | `"Riya"`, `"Pune"` |
| **Boolean** | `bool` | a truth value | `True`, `False` |

The built-in function `type()` returns the type of a value:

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

The output says `class` because in Python every type is a class (Section 13). Types matter in everyday data work: a price typed by a user or read from a text file arrives as the string `"250"`, not the number `250`, and must be converted with `int()` or `float()` before you can calculate with it.

**Collections** are types that hold several values. A **list** is an ordered sequence of values that can be changed after it is created, written in square brackets. A **dictionary** (`dict`) stores **key-value pairs**: each value is stored under a unique key and retrieved by that key. Dictionaries are written in curly braces.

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

Lists hold sequences, such as the prices in an order or the lines of a file. Dictionaries hold records, such as one customer or one JSON response from a web API, and are among the most frequently used types in Python.

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md), [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md) (lists) and [Day 6](../week-1-basics/day-06-dicts-sets/lesson.md) (dictionaries).

---

## 7. Variables: Names for Values

A **variable** is a name that refers to an object in memory. You create one with an **assignment** statement: a name, the `=` sign, and an expression. Python evaluates the expression on the right, then binds the name on the left to the resulting object.

![A variable is a name that refers to an object. Left: the namespace holds the names name, age and city, which refer to the objects "Riya", 24 and "Pune". Right: after age = 25, the name age refers to a new object, 25. The object 24 is not changed, and no name refers to it any more.](images/start-variable-label.svg)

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

In Python, every value is an **object** (Section 13), and a variable does not contain the object: it refers to it. The set of names defined in a program, together with the objects they refer to, is called a **namespace**. `age = 25` does not modify the object `24`. It rebinds the name `age` to a different object, `25`. When no name refers to an object any more, Python can reclaim its memory automatically.

Naming rules: a name may contain letters, digits and underscores, cannot start with a digit, and is case-sensitive, so `Total` and `total` are different names. By convention, Python variable names are lowercase words joined by underscores, such as `total_price`; this style is called **snake_case**. Choose names that state what the value means: `unit_price` is clear to anyone reviewing your code, `x` or `data2` is not. Do not use the names of built-in functions, such as `list`, `sum` or `max`, as variable names, because the variable would hide the built-in function for the rest of the program.

Learn more on [Day 1](../week-1-basics/day-01-hello-python/lesson.md).

---

## 8. Calculations and Comparisons

An **operator** is a symbol that performs an operation on values, such as `+` for addition or `>` for comparison. Arithmetic operators produce numbers. Comparison operators produce a Boolean value, `True` or `False`.

![Left: quantity = 3 is an assignment that binds the name quantity to the object 3. Right: quantity == 3 is a comparison. Python looks up quantity, evaluates 3 == 3, and returns True without changing anything.](images/start-assign-vs-compare.svg)

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` | addition, subtraction | `250 + 50` | `300` |
| `*` | multiplication | `250 * 3` | `750` |
| `/` | division; always returns a float | `10 / 4` | `2.5` |
| `//` | floor division: divides and rounds down to a whole number | `10 // 4` | `2` |
| `%` | remainder (modulo) | `10 % 4` | `2` |
| `**` | exponent (power) | `2 ** 3` | `8` |
| `==` | equal to | `3 == 3` | `True` |
| `!=` | not equal to | `3 != 3` | `False` |
| `>` `<` `>=` `<=` | greater than, less than, greater than or equal to, less than or equal to | `250 > 200` | `True` |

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

`=` and `==` are different operators. `quantity = 3` is an assignment: it binds the name `quantity` to `3`. `quantity == 3` is a comparison: it evaluates to `True` or `False` and changes nothing. Writing `=` where a comparison is expected, for example in an `if` condition, is a `SyntaxError`.

Comparisons are the basis of every rule a program applies: selecting orders above a certain value, flagging sensor readings outside a safe range, or checking that a password is long enough.

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) and [Day 3](../week-1-basics/day-03-decisions/lesson.md).

---

## 9. Making Decisions: if, elif and else

An `if` statement runs a block of code only when its **condition**, an expression that evaluates to `True` or `False`, is true. `elif` (short for "else if") adds further conditions, and `else` handles every case not matched above it. Python tests the conditions from top to bottom and runs only the block of the first condition that is true.

![A flowchart for total = 650. The first condition, total >= 500, is True, so Python prints Free delivery and skips the other branches. If it were False, the next condition, total >= 300, would choose between Delivery fee: Rs. 20 and, through else, Delivery fee: Rs. 40. Every branch then continues to the unindented line, which prints Thank you for your order.](images/start-if-fork.svg)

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

`650 >= 500` is `True`, so Python runs the first block and skips the `elif` and `else` blocks without testing them. The last `print` is not indented, so it is outside the `if` statement and always runs. Change `total` to `350` or `100` and run the code again to see the other branches.

**Indentation** is the whitespace at the start of a line. In Python it is part of the syntax: the lines indented under a statement that ends with a colon `:` form a **block**, and that block belongs to the statement. The standard is four spaces per level. Many other languages mark blocks with braces `{}`; Python uses indentation instead, so inconsistent indentation changes what the program does or prevents it from running.

Learn more on [Day 3](../week-1-basics/day-03-decisions/lesson.md).

---

## 10. Repeating: for and while Loops

A **loop** is a statement that runs a block of code repeatedly. A `for` loop runs its block once for each item of an **iterable**, an object that can supply its items one at a time, such as a list, a string or an open file. A `while` loop runs its block for as long as a condition remains true.

![A for loop over the list "Riya", "Asha", "Arjun". On each iteration it gets the next item, binds it to the name name, and runs the indented body, which prints Good morning, Riya, then Asha, then Arjun. When no items are left, the loop ends.](images/start-loop-circle.svg)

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

On each **iteration**, one pass through the loop, the name `name` is bound to the next item of the list and the indented block runs. After the last item, the loop ends and the program continues with the next unindented line. The `f` before the opening quote makes an **f-string** (formatted string literal): Python evaluates each expression inside `{}` and inserts the result into the text.

`for` loops are used to process collections: every row of a dataset, every file in a folder, every record in an API response. A `while` loop is used when the number of repetitions is not known in advance, for example retrying a network request until it succeeds or a retry limit is reached.

```python
stock = 3
while stock > 0:
    print(f"Sold one item, {stock - 1} left")
    stock = stock - 1
print("Out of stock")
```

Output:

```text
Sold one item, 2 left
Sold one item, 1 left
Sold one item, 0 left
Out of stock
```

The loop checks `stock > 0` before each iteration and stops when it becomes `False`. The block must change something that the condition depends on, here `stock`. Otherwise the condition stays true and the loop never ends, which is called an **infinite loop**.

Learn more on [Day 4](../week-1-basics/day-04-loops/lesson.md).

---

## 11. Functions: Named, Reusable Actions

A **function** is a named block of code that performs one task. You define it once and run it whenever you need it by **calling** it: writing its name followed by parentheses. Functions are the main way to organise a program, because each one does a single job and the rest of the code uses it by name instead of repeating its logic.

![A function call. The caller runs price = add_gst(100) and passes the argument 100. Python creates a local scope for the call, binds the parameter amount to 100, and runs the body, return round(amount * 1.18, 2). The return value 118.0 goes back to the caller, where the name price is bound to it. The local scope exists only during the call.](images/start-function-machine.svg)

Values passed to a function in a call are its **arguments**. Inside the function, each argument is bound to a **parameter**, a name listed in the function's definition. The value the function sends back to the caller with `return` is its **return value**. You define a function with `def`:

```python
def add_gst(amount):
    return round(amount * 1.18, 2)

price = add_gst(100)
print(price)
print(add_gst(250))
```

Output:

```text
118.0
295.0
```

- `def add_gst(amount):` defines a function named `add_gst` with one parameter, `amount`. Defining a function does not run its body.
- `add_gst(100)` calls the function. Python creates a new **local scope** for the call, a separate namespace for the function's own names, binds `amount` to `100`, and runs the body.
- `return` ends the call and sends `118.0` back to the caller, where it is assigned to `price`.

Names created inside a function, including its parameters, exist only during the call, and code outside the function cannot see them. This isolation is what makes a function safe to reuse anywhere in a program. It also keeps changes local: if the GST rate changes, you edit one line in one function rather than every calculation in the program.

Python also provides **built-in functions**, which are always available without an import. You have already used `print` and `type`:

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

`len` returns the number of items in a value, here the number of characters. `max` returns the largest item, and `round` rounds a number to the given number of decimal places.

Learn more on [Day 8](../week-2-structured-programs/day-08-functions/lesson.md).

---

## 12. Methods and the Dot

A **method** is a function that is defined by a type and called on a particular object of that type, using a dot: `name.upper()`. The dot performs **attribute access**: `name.upper` looks up the attribute `upper` on the object that `name` refers to, and the parentheses call it. Each type defines its own methods, so strings have `upper` and lists have `append`, but not the other way round.

![Calling a method with the dot. name.upper(): on the string object "riya sharma", the method upper() returns a new string, "RIYA SHARMA", and name is unchanged. cart.append("milk"): on the list ['rice', 'dal'], the method append changes the same list in place, so cart becomes ['rice', 'dal', 'milk'].](images/start-method-dot.svg)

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

`upper()` returns a new string in capital letters, and `title()` returns a new string with each word capitalised. The original string is unchanged, because strings are **immutable**: they cannot be changed after they are created. `append()` adds an item to the end of the list itself, because lists are **mutable**, and it returns `None`. This difference has a practical consequence: `name.upper()` on a line of its own has no lasting effect unless you store or print its result, while `cart.append("milk")` changes `cart` directly.

Learn more on [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) and [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md).

---

## 13. Objects and Classes

An **object** is a value in memory that has a type, data and behaviour. In Python every value is an object, including numbers, strings, lists and functions. A **class** defines a type: the data its objects hold and the methods they support. An object created from a class is called an **instance** of that class.

![A class and its instances. The class MetroCard is an object that defines the method __init__. Calling MetroCard("Riya", 200) creates the instance riya_card, with the attributes owner = "Riya" and balance = 200. Calling MetroCard("Asha", 500) creates a separate instance, asha_card, with owner = "Asha" and balance = 500. The type of each instance is MetroCard.](images/start-class-blueprint.svg)

`str`, `int` and `list` are built-in classes. You can define your own with the `class` statement, which is how programs model the things they work with, such as customers, orders or bank accounts. Day 13 teaches the syntax; this example shows the result:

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

Calling the class, as in `MetroCard("Riya", 200)`, creates a new instance and runs the class's `__init__` method to set up its **attributes**, the named values stored on the object. Inside the method, `self` refers to the instance being set up, so `self.owner = owner` stores the owner on that instance. `riya_card` and `asha_card` are separate instances, each with its own attribute values, and changing one does not affect the other. `type(riya_card)` shows that the instance's type is the class `MetroCard`, defined in the main program (`__main__`).

In data and machine learning work you use classes written by others all the time. A pandas `DataFrame` and a scikit-learn model are instances of classes, and calls such as `orders.head()` or `model.fit(X, y)` are method calls on those instances.

Learn more on [Day 13](../week-2-structured-programs/day-13-oop-part-1/lesson.md).

---

## 14. Modules and import

A **module** is a file of Python code whose functions, classes and variables other code can use. The **`import`** statement loads a module and binds a name in your program through which you use it. Python ships with many modules, such as `math`, `random` and `datetime`, and any `.py` file you write is also a module.

![What import math leaves in your program. The name math in your program's namespace refers to a module object. The module object holds the attributes created when the module's code ran, such as sqrt, pi and ceil. The expression math.sqrt(16) looks up the attribute sqrt on the module and calls it, giving 4.0.](images/start-import-toolbox.svg)

Modules let you reuse code instead of rewriting it, and split a large program into files that each have one purpose. Built-in functions such as `print` and `len` are available in every program without an import, but everything else in the standard library must be imported first. Every data project in this course starts with imports such as `import pandas as pd`.

### The import statement: import math

`import math` binds the name `math` to the module. You reach the module's contents with a dot, the same attribute access that is used for methods:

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

`math.sqrt(16)` calls the function `sqrt` defined in the `math` module and returns the square root as a float, `4.0`. `math.pi` is a variable in the module that holds the value of pi. `math.ceil(4.2)` rounds up to the nearest whole number, `5`.

Place imports at the top of the file. The name `math` does not exist until the `import` statement has run, and listing imports first shows a reader every dependency of the file at a glance.

### What happens when you import

An `import` statement performs four steps. With `import math` as the example:

![What import math does, in four steps. Step 1, check the cache: if math is already in sys.modules, reuse it and go to step 4. Step 2, find the module: Python checks the modules built into the interpreter, then each folder in sys.path in order: the script's folder, the standard library, then site-packages. Step 3, run it once: create the module object, add it to sys.modules, and run the module's code from top to bottom. Step 4, bind the name: assign the module object to the name math in your namespace. Then math.sqrt(16) gives 4.0. Because the script's folder is searched first, a file named random.py there hides the standard random module.](images/start-import-steps.svg)

1. **Check the module cache.** Python records every module it has already loaded in a dictionary called `sys.modules`. If `math` is already there, Python skips steps 2 and 3 and reuses the existing module.
2. **Find the module.** Python first checks the modules compiled into the interpreter itself, then searches the folders listed in `sys.path`, in order, and uses the first match. `sys.path` starts with the folder of the script you ran, followed by the standard library folders and then `site-packages`, the folder where pip installs third-party packages.
3. **Run the module once.** Python creates a new module object, stores it in `sys.modules`, and executes the module's code from top to bottom. Every function, class and variable that code defines becomes an attribute of the module object, such as `math.sqrt`.
4. **Bind the name.** Python assigns the module object to the name `math` in your program's namespace, in the same way that `=` binds a variable.

You can inspect both the cache and the result:

```python
import sys
import math

print("math" in sys.modules)
print(type(math))
```

Output:

```text
True
<class 'module'>
```

Because of the cache, a module's code runs only once per program, however many times and in however many files it is imported. Because the script's folder comes first in `sys.path`, a file of yours named `random.py` would be imported instead of the standard library module, and `random.randint` would then fail with an `AttributeError`. Do not give your files the names of standard library modules, such as `random.py`, `statistics.py` or `csv.py`. To see the search path on your own computer, run `print(sys.path)` after `import sys`.

### Importing specific names: from ... import

`from module import name` runs the same steps for the module, but binds the names you list directly in your namespace instead of binding the module's name:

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

After this import, `sqrt` and `pi` can be used without the `math.` prefix, but the name `math` itself is not defined. The trade-off is readability. In a long file, `math.sqrt` tells the reader where the function comes from, while a bare `sqrt` does not. Use `from ... import` for a few names you use often, and keep `import module` as the default. Avoid `from math import *`, which imports every public name of the module and makes it impossible to tell where a name came from.

### Aliases: import ... as

`import module as alias` binds the module to a different name, called an **alias**, which is usually shorter:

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

Some aliases are conventions shared across the Python community, and you will see them in almost all data code: `import numpy as np`, `import pandas as pd` and `import matplotlib.pyplot as plt`. Use these standard aliases rather than inventing your own, so that other people can read your code without looking up what `pd` means.

### Two more standard library modules: random and datetime

`random` generates pseudo-random numbers and choices:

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

`random.randint(1, 6)` returns a random integer from 1 to 6, including both ends. `random.choice` returns one item chosen at random from a list. `random.seed(1)` fixes the starting point of the random number generator, so the same results are produced on every run. Data scientists set a seed to make experiments **reproducible**. Remove the `seed` line to get different results on each run.

`datetime` represents dates and times:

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

`datetime.date(year, month, day)` creates a date object. Subtracting one date from another produces a `timedelta`, which represents a duration, and its `days` attribute is the length in days. Date arithmetic like this is common when working with order dates, deadlines and time series.

### Standard library, third-party and your own modules

Modules come from three sources. All three are imported in the same way; they differ in where the files are stored and how they get onto your computer.

![Modules come from three places, and all are imported the same way. The standard library, such as math, random and datetime, ships with Python and is stored in the standard library folder. Third-party libraries, such as pandas, numpy and requests, are installed from PyPI with pip into site-packages. Your own module, such as pricing.py, is a file you wrote, stored in your script's folder. All three are imported in your program, shop.py.](images/start-module-sources.svg)

| Where it comes from | What it means | Examples | How you get it |
|---|---|---|---|
| **Standard library** | modules distributed with Python | `math`, `random`, `datetime`, `statistics`, `csv`, `json` | already installed: `import` it |
| **Third-party library** | packages written by other developers and published on PyPI | pandas, NumPy, requests | install it once with pip (Section 15), then `import` it |
| **Your own module** | a `.py` file in your project | `pricing.py` | keep it in the same folder as the script that imports it, then `import pricing` |

Any `.py` file is a module. A script can import another file in the same folder by its name without `.py`, because the script's folder is the first entry in `sys.path`. Here are two files in one folder:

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

Running `python shop.py` prints `1475.0` and then `0.18`. `pricing.add_gst` is accessed in exactly the same way as `math.sqrt`. Real projects are organised like this: shared logic such as pricing rules, data cleaning or database access lives in its own module, and several scripts import it.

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

**`ModuleNotFoundError`** means Python searched every location in its search path and found no module with that name. Here the name is misspelled: the module is `math`, not `maths`.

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

`import math` binds only the name `math`, not the names inside the module. Write `math.ceil(4.2)`, or import the name directly with `from math import ceil`.

| What you wrote | Error | Fix |
|---|---|---|
| `import maths` | `ModuleNotFoundError` | `import math` |
| `ceil(4.2)` after `import math` | `NameError: name 'ceil' is not defined` | `math.ceil(4.2)` |
| `math.sqrt(16)` with no import | `NameError: name 'math' is not defined` | put `import math` at the top of the file |
| `math.squareroot(16)` | `AttributeError: module 'math' has no attribute 'squareroot'` | use the correct name: `math.sqrt` |
| `import pandas` before installing it | `ModuleNotFoundError: No module named 'pandas'` | install it with pip (Section 15) |
| a file of your own named `random.py` | `AttributeError` when you call `random.randint` | rename the file, for example to `draw_winner.py` |

Learn more on [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md).

---

## 15. Libraries, Packages, pip and Virtual Environments

A **third-party library** is reusable code written by other developers and published for anyone to install, such as pandas for data analysis or requests for calling web APIs. Most real Python projects depend on several of them.

![pip installs packages from PyPI into one project's virtual environment. PyPI, at pypi.org, hosts packages such as requests, pandas and numpy. Running python -m pip install requests in the terminal, with project A's environment active, installs requests into project A's .venv folder, under site-packages. Project B has its own .venv with its own packages, so the two projects' versions never conflict.](images/start-pip-venv.svg)

- A **module** is a single `.py` file.
- A **package** is a folder of modules imported under one name. For example, scikit-learn is imported as `sklearn`, and `sklearn.linear_model` is a module inside that package.
- **Library** is the general term for reusable code published for others to use. In practice, "library" and "package" are often used for the same thing.
- **PyPI**, the Python Package Index at pypi.org, is the public repository where packages are published.
- **pip** is the command-line tool that downloads packages from PyPI and installs them.

pip is run in the terminal, not inside Python code:

```text
# Type this in the terminal (on macOS, use python3)
python -m pip install requests
```

`python -m pip` runs pip with the same interpreter that the `python` command starts, which guarantees that the package is installed where that interpreter will look for it. After installation, `import requests` works.

A **virtual environment** is an isolated Python environment for one project, stored in a folder that is usually named `.venv`. Packages installed while it is active go into that folder only. Different projects often need different packages, or different versions of the same package, and separate environments keep them from conflicting. A `requirements.txt` file lists the packages a project needs, so that anyone can recreate its environment.

```text
# Type these in the terminal, inside your project folder (on macOS, use python3 for the first one)
python -m venv .venv
python -m pip install pandas
```

The first command creates the environment. Before running the second, you **activate** the environment, so that `python` refers to the environment's interpreter; Day 12 shows the commands for Windows and macOS. You do not need a virtual environment before Day 12.

Learn more on [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md).

---

## 16. Errors Are Normal

An **exception** is an error that occurs while a program runs. If the program does not handle the exception, Python stops it and prints a **traceback**: a report of where the error happened and what kind of error it was.

![Read a traceback from the bottom up. 1, the last line: NameError: name 'totl' is not defined. Did you mean: 'total'? gives the exception type and message. 2, the line above shows the source line that failed, print(totl), with markers under totl. 3, the File line gives the line number, line 5. 4, the top line, Traceback (most recent call last), is a heading. The fix is print(total).](images/start-traceback.svg)

Errors are a routine part of programming at every level of experience, and the traceback usually contains enough information to find the cause quickly. This example has a misspelled name on line 5:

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

1. **The last line** gives the exception type and message: `NameError`, followed by a suggestion, `Did you mean: 'total'?`
2. **The line above it** shows the source line that failed. The `^^^^` markers point to the exact expression.
3. **The `File` line** gives the file name and line number, here `line 5`. In larger programs a traceback lists several `File` lines, one for each function call that led to the error; the last one is where the error occurred.
4. **The first line**, `Traceback (most recent call last):`, is a heading.

The fix is `print(total)`. A defect in code is called a **bug**, and finding and fixing it is called **debugging**. Day 10 shows how to handle exceptions with `try` and `except`, so that a program can respond to an error instead of stopping.

| Error | What it means | Example that causes it |
|---|---|---|
| `NameError` | a name is used that has not been defined | `pritn("hi")` |
| `TypeError` | an operation is applied to a value of the wrong type | `"Age: " + 5` |
| `ValueError` | the type is correct, but the value is not acceptable | `int("abc")` |
| `SyntaxError` | the code breaks Python's grammar, so nothing runs | `print("hi"` |
| `IndentationError` | a line's indentation is wrong (a kind of `SyntaxError`) | an `if` with no indented block under it |

Learn more on [Day 7](../week-1-basics/day-07-review/lesson.md) and [Day 10](../week-2-structured-programs/day-10-exceptions/lesson.md).

---

## 17. Putting It Together: One Small Program

This program combines most of the ideas on this page: an import, a function, a list, a `for` loop, an `if` statement and formatted output. It calculates the bill for a cart of four items.

![How the shopping program runs, top to bottom. import math imports the math module. def add_gst defines the function; its body does not run yet. prices holds 120, 45, 250 and 80. The for loop adds them, so total goes 120, 165, 415, 495. add_gst(495) returns 584.1, which is assigned to final. The first print shows Items: 4, total with GST: Rs. 584.1. The if checks 584.1 >= 500, which is True, so it prints Free delivery. math.ceil(4 / 3) rounds 1.33 up to 2, and the last print shows Boxes needed: 2.](images/start-program-flow.svg)

Predict the output before you run it.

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

- The loop adds each price to `total`, which ends at `495`. In practice you would write `sum(prices)`; the loop is used here to show iteration.
- `add_gst(495)` returns `584.1`, which is assigned to `final`.
- `584.1 >= 500` is `True`, so the program prints `Free delivery`.
- A delivery box holds up to 3 items. `4 / 3` is about `1.33`, and `math.ceil` rounds it up to `2` boxes.

Change the prices so that the total is below Rs. 500, or add a fifth price, and run the program again.

Learn more on [Day 7](../week-1-basics/day-07-review/lesson.md).

---

## 18. Words You Will Hear

The [Glossary](../GLOSSARY.md) defines every term in the course.

| Word | Meaning |
|---|---|
| **Program** | a sequence of instructions that a computer executes in order |
| **Code** | the text of a program, written in a programming language |
| **Statement** | one complete instruction, such as `age = 24` |
| **Expression** | code that produces a value, such as `price * quantity` |
| **Syntax** | the rules that define how valid code is written |
| **Interpreter** | the program that reads and executes Python code |
| **Value** | a single piece of data, such as `24` or `"Riya"` |
| **Type** | the kind of a value, which determines its operations, such as `int` or `str` |
| **Object** | a value in memory with a type, data and methods; every Python value is one |
| **Variable** | a name that refers to an object, such as `age` |
| **String** (`str`) | a sequence of characters in quotes: `"Pune"` |
| **List** | an ordered, changeable sequence of values: `[120, 45]` |
| **Dictionary** (`dict`) | a collection of key-value pairs: `{"name": "Riya"}` |
| **Function** | a named block of code that performs one task, such as `len` |
| **Argument** | a value passed to a function in a call: `"Riya"` in `len("Riya")` |
| **Return value** | the value a function sends back to its caller |
| **Method** | a function defined by a type and called on an object: `name.upper()` |
| **Class** | a definition of a type of object: its data and its methods |
| **Module** | a file of Python code that can be imported, such as `math` |
| **Import** | loading a module and binding a name to it: `import math` |
| **Library** | reusable code published for others to install and import, such as pandas |
| **pip** | the tool that installs packages from PyPI |
| **Terminal** | a text window for typing and running commands |
| **Exception** | an error that occurs while a program runs |
| **Bug** | a defect in a program that makes it behave incorrectly |

---

## 19. What Next

Continue with [Day 1](../week-1-basics/day-01-hello-python/lesson.md), where you write your first programs. To run code on your own computer, complete [SETUP.md](../SETUP.md) first. [How to Study](../HOW-TO-STUDY.md) describes the daily routine.

Features of this website that you will use in every lesson:

- **Run** executes an example in the browser, and **Edit** lets you change it first. Predict the output before you press Run.
- **Terms with a dotted underline** show their definition when you hover over them or tap them.
- **Hovering over code** shows what each built-in function, method and keyword does.
- **Mark day complete**, at the end of each lesson, saves your progress.
