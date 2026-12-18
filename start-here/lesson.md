# Start Here: Python from Zero

This page is for you if you have never written a line of code. It explains, in plain words, what Python is, how it runs your instructions, and what every basic word means: program, variable, function, method, object, module, `import`, library, pip and more. You do not need to remember it all. Read it once, press **Run** on the examples, and come back whenever a word feels unfamiliar. Each section ends with a link to the day that teaches the idea properly.

**Time:** about 1 to 2 hours. Nothing to install.

---

## 1. What Is a Program?

A **program** is a list of instructions that a computer follows exactly, one after another. The computer does not guess and does not fill in gaps. It does precisely what is written, in the order it is written.

![A program is like a recipe. On the left, a chai recipe has three steps: boil water, add tea leaves and milk, pour into a cup. On the right, the program has three matching lines: print("Boil water"), print("Add tea leaves and milk") and print("Pour into a cup"). Both are followed from top to bottom, exactly as written.](images/start-program-recipe.svg)

Think of a recipe for chai: boil water, add tea leaves and milk, pour into a cup. A cook follows the steps from top to bottom. If a step is missing or unclear, such as "add some stuff", the chai comes out wrong. A computer is a cook that follows every step literally and never asks what you meant.

The instructions in a program are called **code**. Writing code is called programming, or coding. A single complete instruction is called a **statement**. Here is a program with three statements:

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

The computer ran the three lines in order and showed each message on the screen. You will see what `print` means in Section 5.

On [Day 1](../week-1-basics/day-01-hello-python/lesson.md) you learn this properly.

---

## 2. What Is Python?

**Python** is a programming language: a way of writing instructions that both people and computers can read. Computers work only with numbers; people think in words. A programming language sits in the middle: strict enough for a computer to follow, and close enough to English for a person to read.

Think of Python as a very small, very strict form of English. English has thousands of words and lets you be vague. Python has a few dozen special words, such as `if`, `for` and `import`, and every symbol has exactly one meaning. These grammar rules are called **syntax**. A missing bracket is a syntax mistake, and Python refuses to continue until it is fixed.

Here is the same idea in English and in Python:

| English | Python |
|---|---|
| Show the word Namaste on the screen. | `print("Namaste")` |
| Remember that Riya is 24 years old. | `age = 24` |
| If the bill is Rs. 500 or more, say "Free delivery". | `if bill >= 500: print("Free delivery")` |

Python is one of the most popular languages in the world. It is easy to read, it is free, and people have already written ready-made code for it, called **libraries**, for almost every task. Most data science and artificial intelligence (AI) work today is done in Python, which is why this course teaches it.

On [Day 1](../week-1-basics/day-01-hello-python/lesson.md) you learn this properly.

---

## 3. How Python Runs Your Code

You write Python code as plain text. A program called the Python **interpreter** reads that text from top to bottom, one line at a time, and carries out each instruction before moving to the next. Anything your program shows on the screen is called its **output**.

![Top: your code, three print lines, goes into the Python interpreter, which reads it line by line, top to bottom, and produces the output Line 1 runs first, Line 2 runs second, Line 3 runs last. Bottom: when line 2, print(step_two), has a mistake, line 1 runs and prints Step 1, line 2 stops the program with a NameError, and line 3, print("Step 3"), never runs.](images/start-interpreter.svg)

Think of a translator reading a letter aloud: the first line, then the next, never jumping ahead. The interpreter does the same with your code: read a line, do it, then move on.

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

When the interpreter meets a line it cannot carry out, it stops and prints an **error** message that says what went wrong and on which line. Lines above the mistake have already run. Lines below it never run. In this example, line 2 uses a name, `step_two`, that was never created:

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

`Step 1` was printed, then Python stopped at line 2, so `Step 3` never appeared. An error is Python telling you exactly where to look. Section 16 shows how to read it.

On [Day 1](../week-1-basics/day-01-hello-python/lesson.md) you learn how the interpreter works, and on [Day 7](../week-1-basics/day-07-review/lesson.md) you learn to read errors.

---

## 4. Where You Write and Run Code

You can run Python in two places: on this website, and on your own computer. Both use the same Python language and give the same results.

![Two places to run Python. On this website: an example in the page with a Run button; pressing Run shows the output under it, with nothing to install. On your computer: you write hello.py in a code editor such as VS Code, then type python hello.py in the terminal (python3 on macOS), and the output appears in the terminal.](images/start-where-code-runs.svg)

**On this website.** Every example has a **Run** button that runs it inside your web browser, with nothing to install. **Edit** lets you change the example first. The **Playground** (in the menu at the top of the site) is an empty page for your own experiments.

**On your computer.** From Day 1 you also write code on your own computer, as professionals do. That needs two tools:

- A **code editor**: a program for writing code, like a notebook made for programmers. The course uses **VS Code**, which is free. A code editor with extra tools for running and checking code is often called an **IDE** (integrated development environment).
- A **terminal**: a window where you type commands for the computer, one line at a time, and press `Enter` to run each one. It is how you tell the computer to run your Python files.

Think of the editor as the notebook where you write the recipe, and the terminal as the button that tells the cook to start cooking.

Python code is saved in a **file** whose name ends in `.py`, such as `hello.py`. A file that holds a program is often called a **script**. Files live in **folders**, and the written location of a file, such as `my-code/hello.py`, is called its **path**. To run the file, you open the terminal in the folder that holds it and type `python` followed by the file name:

```text
# Type this in the terminal on Windows, in the folder that holds hello.py
python hello.py
# On macOS, type this instead
python3 hello.py
```

[SETUP.md](../SETUP.md) shows how to install Python and VS Code, step by step. You need it before the practice exercises on [Day 1](../week-1-basics/day-01-hello-python/lesson.md), but not for this page.

---

## 5. Your First Instructions: print, Text and Comments

The first instruction everyone learns is `print()`. It shows a value on the screen. Whatever you put between the brackets is what appears.

Text in Python is always written inside quotes, either double quotes `"like this"` or single quotes `'like this'`. A piece of text in quotes is called a **string**. The quotes tell Python "this is text to keep as it is, not an instruction to follow". Without quotes, Python thinks a word is a name it should look up.

Notice the difference between text in quotes and a calculation without quotes:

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

The quotes do not appear on the screen. `"2 + 3"` is text, so it is printed exactly as written. `2 + 3` without quotes is a calculation, so Python works it out and prints `5`.

A **comment** is a note for people, not for the computer. It starts with `#`. Python ignores everything from `#` to the end of the line. Comments explain why the code exists, for anyone who reads it later, including you.

```python
# Greeting shown when the shop opens
print("Welcome to Asha's shop")  # this part is also ignored
```

Output:

```text
Welcome to Asha's shop
```

On [Day 1](../week-1-basics/day-01-hello-python/lesson.md) you learn this properly.

---

## 6. Values and Types

A **value** is a single piece of data, such as the number `24` or the text `"Riya"`. Every value has a **type**, which says what kind of data it is and what you can do with it. You can add two numbers, and you can make text uppercase, but you cannot make a number uppercase.

![Each value has a type. 24 is an int, a whole number. 99.5 is a float, a number with a decimal point. "Riya" is a str, text. True is a bool, yes or no. ["rice", "dal", "milk"] is a list, an ordered collection. {"name": "Riya", "city": "Pune"} is a dict, values stored under keys.](images/start-value-types.svg)

Think of the containers in a kitchen. Rice goes in a jar, milk in a bottle, eggs in a tray. The container tells you what is inside and how to use it. A type does the same for a value.

These are the four basic types:

| Type | Name in Python | What it holds | Examples |
|---|---|---|---|
| **Integer** | `int` | whole numbers, with no decimal point | `24`, `-7`, `0` |
| **Float** | `float` | numbers with a decimal point | `99.5`, `3.0` |
| **String** | `str` | text, written in quotes | `"Riya"`, `"Pune"` |
| **Boolean** | `bool` | one of exactly two values: yes or no | `True`, `False` |

The built-in `type()` tells you the type of any value:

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

Read `<class 'int'>` as "this value is of type `int`". (The word class is explained in Section 13.)

Two more types hold many values at once. A **list** is an ordered collection of values in square brackets, like a shopping list: `["rice", "dal", "milk"]`. A **dictionary** stores values under labels called keys, in curly braces, like a contact card: `{"name": "Riya", "city": "Pune"}`.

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

On [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) you learn numbers and text properly, lists on [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md), and dictionaries on [Day 6](../week-1-basics/day-06-dicts-sets/lesson.md).

---

## 7. Variables: Names for Values

A **variable** is a name that refers to a value, so you can use the value again later. You create one by writing a name, an `=` sign and a value.

![A variable is a label on a value. name points to "Riya", age points to 24 and city points to "Pune". Then age = 25 moves the label age to the new value 25, and the old value 24 is forgotten.](images/start-variable-label.svg)

Think of a label stuck on a jar. The label says `sugar`, and the jar holds the sugar. A variable is the label, and the value is what is in the jar. You can move the label to a different jar at any time.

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

The `=` sign does **not** mean "is equal to", as it does in mathematics. In Python, `=` means "store": take the value on the right and give it the name on the left. Creating or changing a variable this way is called **assignment**. `age = 25` moves the label `age` to the new value `25`, so the old value `24` is forgotten.

Variable names use lowercase words joined by underscores, such as `total_price`. They cannot contain spaces or start with a digit. Choose names that say what the value means: `total_price` is clearer than `tp` or `x`.

On [Day 1](../week-1-basics/day-01-hello-python/lesson.md) you learn this properly.

---

## 8. Calculations and Comparisons

Python can do arithmetic, like a calculator. The symbols that do the work, such as `+` and `*`, are called **operators**. Python also compares values and answers with `True` or `False`.

![Left: quantity = 3 stores the value 3 under the name quantity. Right: quantity == 3 asks a question. Python looks up quantity, compares 3 == 3, and answers True without changing anything.](images/start-assign-vs-compare.svg)

Think of a shopkeeper's calculator and a weighing scale. The calculator works out totals. The scale answers a yes-or-no question: is this heavier than one kilo?

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` | add, subtract | `250 + 50` | `300` |
| `*` | multiply | `250 * 3` | `750` |
| `/` | divide (always gives a decimal) | `10 / 4` | `2.5` |
| `//` | divide and drop the remainder | `10 // 4` | `2` |
| `%` | the remainder after dividing | `10 % 4` | `2` |
| `**` | to the power of | `2 ** 3` | `8` |
| `==` | is equal to | `3 == 3` | `True` |
| `!=` | is not equal to | `3 != 3` | `False` |
| `>` `<` `>=` `<=` | greater than, less than, or equal | `250 > 200` | `True` |

A piece of code that Python works out to produce a value, such as `price * quantity`, is called an **expression**.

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

Do not mix up `=` and `==`. One `=` stores a value under a name. Two `==` ask a question: "are these two values equal?" `quantity = 3` changes `quantity`. `quantity == 3` only checks it and gives `True` or `False`.

On [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) you learn calculations properly, and comparisons on [Day 3](../week-1-basics/day-03-decisions/lesson.md).

---

## 9. Making Decisions: if, elif and else

A program often has to choose what to do. The `if` statement runs some lines only when a condition is `True`. `elif` (short for "else if") checks another condition, and `else` covers every other case.

![A fork in the road for total = 650. The first question, total >= 500, is True, so Python prints Free delivery and skips the rest. If it were False, the next question, total >= 300, would decide between Delivery fee: Rs. 20 and, through else, Delivery fee: Rs. 40. Every road then joins and prints Thank you for your order.](images/start-if-fork.svg)

Think of a fork in the road. A sign says "orders of Rs. 500 or more, turn left: free delivery. Rs. 300 or more, go straight: Rs. 20 fee. Everyone else, turn right: Rs. 40 fee." You read the signs from the top and take the first road that matches. You never take two roads.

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

`650 >= 500` is `True`, so Python runs the first indented line and skips the rest of the choice. The last line is not indented, so it runs whatever the total is. Change `total` to `350` or `100` and run it again to see the other roads.

Two details matter. Each `if`, `elif` and `else` line ends with a colon `:`, and the lines that belong to it are pushed in by four spaces. Those spaces are called **indentation**, and a group of lines indented together is called a **block**. Python uses indentation where many languages use brackets. Wrong indentation either stops Python with an `IndentationError` or runs the wrong lines.

On [Day 3](../week-1-basics/day-03-decisions/lesson.md) you learn this properly.

---

## 10. Repeating: for and while Loops

A **loop** runs the same lines many times. Computers are good at repetition: they never get bored and never lose count.

![The for loop goes round once for each name in the list "Riya", "Asha", "Arjun". Each time round, it takes the next name, stores it in name, and runs the indented line, which prints Good morning, Riya, then Asha, then Arjun. When no names are left, the loop ends.](images/start-loop-circle.svg)

Think of a teacher taking attendance: for each name in the register, read it aloud. That is a `for` loop: do this once for each item. Now think of filling a bucket: keep filling while it is not full. That is a `while` loop: keep going as long as a condition is `True`.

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

Read the first line as "for each name in this list". The variable `name` holds `"Riya"` the first time round, then `"Asha"`, then `"Arjun"`. Each pass through the loop is called an **iteration**. The `f` before the quotes makes an **f-string**: Python replaces `{name}` with the value of `name`.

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

The `while` loop checks `count > 0` before every pass. After three passes `count` is `0`, the condition is `False`, and the loop ends. If nothing inside the loop ever made the condition `False`, it would run forever, so a `while` loop must always change something.

On [Day 4](../week-1-basics/day-04-loops/lesson.md) you learn this properly.

---

## 11. Functions: Named, Reusable Actions

A **function** is a named action that you can use again and again. You have already used one: `print`. Running a function is called **calling** it. You call a function by writing its name followed by round brackets.

![A function is a machine. The argument 100 goes into add_gst. Inside, the parameter amount holds 100 and the body runs return round(amount * 1.18, 2). The return value 118.0 comes out, and add_gst(100) is replaced by 118.0.](images/start-function-machine.svg)

Think of a mixer grinder: tomatoes and onions go in, it does its job, and a paste comes out. You do not need to know how the motor works to use it. A function is the same: values go in, and a result comes out.

The values you put in the brackets are called **arguments**. The result a function gives back is called its **return value**. Functions that come with Python and are always available are called **built-in functions**:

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

`len("Riya")` takes the argument `"Riya"` and returns `4`, its number of characters. `max` returns the largest number in the list. `round` rounds `99.567` to one decimal place. `print` then shows each return value.

You can also make your own functions with the keyword `def` (short for define):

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

Here is what each part means:

- `def add_gst(amount):` creates a function named `add_gst`. Nothing is calculated yet; Python only remembers the recipe.
- `amount` is a **parameter**: a name, inside the function, that receives the argument. When you call `add_gst(100)`, `amount` holds `100`.
- The indented line is the function's body. `return` sends a value back to whoever called the function.
- `add_gst(100)` calls the function. The body runs with `amount` as `100`, and the call is replaced by the return value `118.0`.

You write the logic once, give it a clear name, and use it anywhere. If the GST rate changes, you fix one line, not fifty.

On [Day 8](../week-2-structured-programs/day-08-functions/lesson.md) you learn this properly.

---

## 12. Methods and the Dot

A **method** is a function that belongs to a value. You call it by writing the value, a dot `.`, and the method's name with brackets: `"riya".upper()`. The dot means "use the tool that belongs to this value".

![The dot means "use the tool that belongs to this value". name.upper(): the value name, which is "riya sharma", then the dot, then its method upper(), gives "RIYA SHARMA". cart.append("milk"): the list cart, then the dot, then its method append, adds "milk", so cart becomes rice, dal, milk.](images/start-method-dot.svg)

Think of a phone: it comes with its own camera and its own torch, and you use this phone's camera, not "a camera" in general. In the same way, every string comes with its own text tools, and every list with its own list tools. The dot is how you reach them.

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

`name.upper()` gives back a new string in capital letters. `name.title()` capitalises the first letter of each word. `cart.append("milk")` adds an item to the end of that list. Strings have `upper` and lists have `append` because each type brings its own methods. A list has no `upper`, and a string has no `append`.

Compare a function and a method: `len(cart)` puts the value inside the brackets; `cart.append("milk")` puts the value before the dot. Both are actions; a method is simply an action that belongs to a type of value.

On [Day 2](../week-1-basics/day-02-numbers-text-input/lesson.md) you learn string methods, and list methods on [Day 5](../week-1-basics/day-05-lists-tuples/lesson.md).

---

## 13. Objects and Classes

In Python, every value is an **object**: a piece of data together with its type and the methods that come with that type. The string `"Riya"` is an object of type `str`. The list `["rice", "dal"]` is an object of type `list`. When people say "everything in Python is an object", this is all they mean.

![A class is a blueprint, and objects are the houses built from it. The class MetroCard describes an owner and a balance. Two separate objects are built from it: riya_card, with owner "Riya" and balance 200, and asha_card, with owner "Asha" and balance 500.](images/start-class-blueprint.svg)

A **class** is the blueprint that describes a type of object: what data it holds and what it can do. Think of an architect's blueprint for a house. You cannot live in a blueprint, but from one blueprint a builder can make many separate houses. The class is the blueprint; each object made from it is one house, also called an **instance** of that class.

`str`, `int` and `list` are classes that come with Python. That is why `type()` printed `<class 'str'>` in Section 6. You can also write your own classes. Here is a small preview; you do not need to understand every line yet:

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

`MetroCard` is the blueprint. `riya_card` and `asha_card` are two separate objects built from it, each with its own owner and balance. The dot works here too: `riya_card.owner` means "the owner that belongs to this card".

On [Day 13](../week-2-structured-programs/day-13-oop-part-1/lesson.md) you learn this properly.

---

## 14. Modules and import

A **module** is a file of Python code that someone has already written, full of ready-made functions and values that you can use in your own program. Python comes with hundreds of them: `math` holds mathematical tools, `random` picks random numbers and `datetime` works with dates. To use a module, you first bring it into your program with the word **`import`**.

![Importing is bringing a toolbox onto your desk. The cupboard, the standard library, holds toolboxes called math, random, datetime and statistics. Your program, the desk, starts with only everyday tools such as print and len. The line import math brings the math toolbox, which holds sqrt, pi and ceil, onto the desk. Then math.sqrt(16) reaches inside it for sqrt and gives 4.0.](images/start-import-toolbox.svg)

Think of your desk and a cupboard full of toolboxes. Your desk is your program: only a few everyday tools, such as `print` and `len`, are always on it. The cupboard holds toolboxes for maths, dates, random numbers and much more. You do not pile them all onto your desk; you fetch one when you need it. `import math` means exactly that: "fetch the toolbox called `math`".

### Using a module: import math

After `import math`, the name `math` refers to the whole toolbox. To take one tool out of it, write `math`, a dot, and the tool's name:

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

`math.sqrt(16)` reads as "from the `math` toolbox, use `sqrt` on 16". It returns the square root, `4.0`. `math.pi` is a value stored in the module, the number pi. `math.ceil(4.2)` rounds up to the next whole number, `5`.

The dot here means the same as in Section 12: "the thing that belongs to this". `"riya".upper()` is the `upper` that belongs to a string; `math.sqrt` is the `sqrt` that belongs to the `math` module. Because you always say whose `sqrt` you mean, it can never be confused with anything else called `sqrt`.

Imports go at the top of the file, because the name `math` does not exist until the import has run.

### Taking out only the tools you need: from ... import

Sometimes you use one or two tools often and would rather not write `math.` every time. `from math import sqrt` takes the `sqrt` tool out of the box and puts it directly on your desk:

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

Now you write `sqrt(25)`, not `math.sqrt(25)`. The trade-off: with this form, the name `math` itself is not available, and a reader cannot immediately see where `sqrt` came from. Beginners should mostly use plain `import math`.

### Two more standard modules: random and datetime

The `random` module makes random choices, which is useful for games, quizzes and test data:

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

`random.randint(1, 6)` rolls a dice: a whole number from 1 to 6. `random.choice` picks one item from a list. `random.seed(1)` fixes the starting point, so the "random" results are the same on every run and the example is easy to check. Remove that line and run it a few times to see the results change.

The `datetime` module works with dates and times:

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

`datetime.date` reads as "the `date` tool inside the `datetime` module". It creates a date from a year, a month and a day. Subtracting two dates gives the gap between them, and `.days` gives that gap in days. (`datetime.date.today()` gives the real date today; it is not used here because its result changes daily.)

### Nicknames with as

`import ... as ...` brings in a module under a shorter name, called an **alias**:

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

From that line on, `stats` means the `statistics` module. Aliases matter most for the data libraries in Weeks 3 and 4: everyone in data science writes `import pandas as pd` and `import numpy as np`. It is only a nickname, agreed by the community, so that code stays short and every programmer recognises `pd` at a glance. When you see `pd.` in a tutorial, it means "a tool from the pandas library".

### Standard library, third-party and your own modules

Modules come from three places:

![Modules come from three places, and all are used with import. The standard library, such as math, random and datetime, comes with Python. Third-party libraries, such as pandas, numpy and requests, are downloaded once from PyPI with pip. Your own module is a file you wrote, such as pricing.py, in the same folder. All three arrows end at your program, shop.py.](images/start-module-sources.svg)

| Where it comes from | What it means | Examples | How you get it |
|---|---|---|---|
| **Standard library** | modules that come with Python | `math`, `random`, `datetime`, `statistics`, `json` | already installed: just `import` it |
| **Third-party library** | code written and shared by other people | pandas, NumPy, requests, scikit-learn | download it once with pip (Section 15), then `import` it |
| **Your own module** | a `.py` file you wrote | `pricing.py` | put it in the same folder, then `import pricing` |

The standard library is often described as "batteries included": many everyday tasks need no download at all.

Any `.py` file you write is also a module. If you put useful functions in one file, another file in the same folder can import them by the file name, without the `.py`. Here are two files that sit together in one folder; you would run `shop.py` on your computer:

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

Running `python shop.py` prints `1475.0` and then `0.18`. `import pricing` found `pricing.py` next to `shop.py`, and `pricing.add_gst` reaches inside it, exactly as `math.sqrt` reaches inside `math`. This is how large programs are organised: each file holds one kind of work, and files import from each other.

### What happens when you import

When Python reaches the line `import math`, it does three things:

![What import math does, in three steps. Step 1, find the file: Python looks in your program's folder, then the standard library, then the installed libraries, and uses the first match. Step 2, run it once: the module's code runs top to bottom and creates sqrt, pi and ceil. Step 3, give you a name: the name math now refers to the module, so math.sqrt(16) gives 4.0.](images/start-import-steps.svg)

1. **Finds the file.** It looks first in the folder of the program you are running, then in the standard library, then in the folder where downloaded libraries are installed. It uses the first match it finds.
2. **Runs it once.** It runs the module's code from top to bottom, which creates all of its functions and values. If you import the same module again, Python reuses the first one instead of running it again.
3. **Gives you a name.** It creates the name `math` in your program. Through that name and a dot, you reach everything inside: `math.sqrt`, `math.pi`, `math.ceil`.

The order in step 1 explains a confusing beginner mistake, shown in the table below: if you name your own file `random.py`, Python finds your file first and never reaches the real `random` module.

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

There is no module called `maths`; the name is `math`. A **`ModuleNotFoundError`** means Python searched every place in step 1 and found no file with that name.

```python
import math

print(sqrt(16))
```

Output (the file path is shortened):

```text
Traceback (most recent call last):
  File ".../no_prefix.py", line 3, in <module>
    print(sqrt(16))
          ^^^^
NameError: name 'sqrt' is not defined
```

`import math` gives you the name `math`, not `sqrt`. Write `math.sqrt(16)`, or use `from math import sqrt`.

| What you wrote | Error | Cause | Fix |
|---|---|---|---|
| `import maths` | `ModuleNotFoundError: No module named 'maths'` | a typo in the module name | `import math` |
| `sqrt(16)` after `import math` | `NameError: name 'sqrt' is not defined` | forgot the `math.` in front | `math.sqrt(16)` |
| `math.sqrt(16)` with no import | `NameError: name 'math' is not defined. Did you forget to import 'math'?` | the `import` line is missing or comes later | put `import math` at the top |
| `math.squareroot(16)` | `AttributeError: module 'math' has no attribute 'squareroot'` | the module has no tool with that name | check the name: `math.sqrt` |
| `import pandas` before installing it | `ModuleNotFoundError: No module named 'pandas'` | a third-party library that is not installed yet | install it with pip (Section 15) |
| a file of yours named `random.py` that runs `import random` | `AttributeError: module 'random' has no attribute 'randint'` (Python 3.13 and newer add: consider renaming your file) | Python found your file first, not the real module | rename your file, for example `dice_game.py` |

On [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md) you learn this properly: every form of import, a tour of the standard library, and writing your own modules.

---

## 15. Libraries, Packages, pip and Virtual Environments

The standard library covers everyday tasks. For bigger jobs, such as analysing a spreadsheet with a million rows or training an AI model, people use **third-party libraries**: code written by other programmers and shared for free. This section explains the words around them.

![pip downloads libraries from PyPI into one project's virtual environment. PyPI, at pypi.org, holds libraries such as requests, pandas and numpy. Typing python -m pip install requests in the terminal downloads requests into the .venv folder of project A, its private shelf. Project B has its own .venv shelf with its own libraries, so the two projects never clash.](images/start-pip-venv.svg)

Think of a public library: you do not write your own encyclopaedia, you borrow one. A Python library is code that someone else wrote and tested, which you borrow for your project.

- A **module** is one `.py` file.
- A **package** is a folder of modules that belong together, like a box of related toolboxes.
- A **library** is a package, or a set of packages, that people share for others to use, such as pandas or requests. People often use "library" and "package" to mean the same thing.
- **PyPI**, the Python Package Index (pypi.org), is the free online collection where these libraries are published.
- **pip** is the tool that downloads a library from PyPI and installs it on your computer.

You use pip by typing a command in the terminal. It is a terminal command, not Python code, so it never goes inside a `.py` file:

```text
# Type this in the terminal (on macOS, start it with python3)
python -m pip install requests
```

You will often see the short form `pip install requests`. The course uses `python -m pip install requests`, which means "use the pip that belongs to this Python", so the library is installed exactly where your code will look for it. After installing, `import requests` works in your code, just like `import math`.

One more idea. If every project on your computer shared one set of libraries, two projects that needed different versions of the same library would clash. A **virtual environment** solves this: a private shelf of libraries for one project, kept in a folder called `.venv` inside that project. Each project gets its own shelf, so projects never interfere with each other.

```text
# Type these in the terminal, inside your project folder (on macOS, use python3 for the first one)
python -m venv .venv
python -m pip install pandas
```

The first command creates the shelf. Before the second, you **activate** the environment, which switches the terminal to that shelf; Day 12 gives the exact steps for Windows and macOS. You need none of this before Day 12.

On [Day 12](../week-2-structured-programs/day-12-modules-venv-git/lesson.md) you learn this properly, and set up the environment for Weeks 3 and 4.

---

## 16. Errors Are Normal

Every programmer, beginner or expert, sees errors every day. An error does not mean you are bad at this. It means Python found something it cannot do and is telling you exactly what and where.

![Read a traceback from the bottom up. 1, the last line: NameError: name 'totl' is not defined. Did you mean: 'total'? says what went wrong. 2, the line above shows the code that failed, print(totl), with markers under totl. 3, the File line gives the line number, line 5. 4, the top line, Traceback (most recent call last), is only a heading. The fix is print(total).](images/start-traceback.svg)

Think of a car's dashboard warning light. It does not fix the car, but it tells you which part to check. An error message is Python's warning light.

An error that happens while the program is running is called an **exception**. When an exception stops the program, Python prints a **traceback**: a report of where the problem happened and why. Here is one:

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

1. **The last line** says what went wrong: the error type, `NameError`, and a message, `name 'totl' is not defined`. Python even suggests the fix: `Did you mean: 'total'?`
2. **The line above it** shows the code that failed, `print(totl)`, and the `^^^^` marks point at the exact part.
3. **The `File` line** says which file and which line number: `line 5`.
4. **The top line**, `Traceback (most recent call last)`, is only a heading.

The fix is to correct the typo: `print(total)`. Finding and fixing a mistake like this is called **debugging**, and the mistake itself is called a **bug**.

These five errors are the ones beginners meet most often:

| Error | What it means | Example that causes it | Message |
|---|---|---|---|
| `NameError` | Python does not know this name: a typo, or a variable used before it was created | `pritn("hi")` | `name 'pritn' is not defined. Did you mean: 'print'?` |
| `TypeError` | the operation does not work on this type of value | `"Age: " + 5` | `can only concatenate str (not "int") to str` |
| `ValueError` | the type is right, but the value makes no sense | `int("abc")` | `invalid literal for int() with base 10: 'abc'` |
| `SyntaxError` | the code breaks Python's grammar: a missing bracket, quote or colon | `print("hi"` | `'(' was never closed` |
| `IndentationError` | the spaces at the start of a line are wrong | `if` with no indented line under it | `expected an indented block after 'if' statement on line 1` |

A `SyntaxError` or `IndentationError` is found before anything runs, so the program prints nothing at all. The other three happen while the program runs, so the lines above the mistake have already run.

On [Day 7](../week-1-basics/day-07-review/lesson.md) you learn to read errors and debug properly, and on [Day 10](../week-2-structured-programs/day-10-exceptions/lesson.md) you learn to handle them so the program does not stop.

---

## 17. Putting It Together: One Small Program

Here is one small, complete program that uses almost everything on this page: an import, a function, a list, variables, a loop, a decision and output. It works out Riya's shopping bill.

![How the shopping program runs, top to bottom. import math fetches the math toolbox. def add_gst defines the function, and nothing runs yet. prices holds 120, 45, 250 and 80. The for loop adds them, so total goes 120, 165, 415, 495. add_gst(495) returns 584.1, stored in final. The first print shows Items: 4, total with GST: Rs. 584.1. The if checks 584.1 >= 500, which is True, so it prints Free delivery. math.ceil(4 / 3) rounds 1.33 up to 2, and the last print shows Boxes needed: 2.](images/start-program-flow.svg)

Think of it as a full recipe, now that you know what every ingredient is. Read it once, predict what it prints, then run it.

```python
import math

def add_gst(amount):
    return round(amount * 1.18, 2)

prices = [120, 45, 250, 80]  # Riya's cart, in rupees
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

Here is what happens, line by line:

| Code | What it does |
|---|---|
| `import math` | fetches the `math` toolbox so that `math.ceil` can be used later |
| `def add_gst(amount):` | defines a function named `add_gst` with one parameter, `amount`; nothing runs yet |
| `return round(amount * 1.18, 2)` | the body: adds 18% GST, rounds to 2 decimal places and returns the result |
| `prices = [120, 45, 250, 80]` | creates a list of four prices and names it `prices`; the `#` part is a comment |
| `total = 0` | creates a variable `total` that starts at `0` |
| `for price in prices:` | a loop: runs the indented line once for each price in the list |
| `total = total + price` | adds the current price to `total`; after four passes, `total` is `495` |
| `final = add_gst(total)` | calls the function with `495`; it returns `584.1`, stored in `final` |
| `print(f"Items: ...")` | an f-string: `len(prices)` gives `4`, and `{final}` puts in `584.1` |
| `if final >= 500:` | a decision: `584.1 >= 500` is `True`, so `Free delivery` is printed and the `else` part is skipped |
| `boxes = math.ceil(len(prices) / 3)` | one box holds 3 items: `4 / 3` is `1.33...`, and `math.ceil` rounds it up to `2` |
| `print(f"Boxes needed: {boxes}")` | shows the number of boxes |

Try changing the prices so that the total falls below Rs. 500, then add a fifth price and watch the number of boxes. Changing a working program and predicting the result is the fastest way to learn.

On [Day 7](../week-1-basics/day-07-review/lesson.md) you build a larger program like this from everything in Week 1.

---

## 18. Words You Will Hear

Here is every basic word from this page in one place. The [Glossary](../GLOSSARY.md) has every term in the course, with a link to the lesson that teaches it.

| Word | Meaning in plain English |
|---|---|
| **Program** | a list of instructions that a computer follows exactly, in order |
| **Code** | the instructions themselves, written in a programming language |
| **Syntax** | the grammar rules of a language; a missing bracket is a syntax mistake |
| **Statement** | one complete instruction, such as `print("Hi")` |
| **Expression** | code that Python works out to a value, such as `3 + 4`, which gives `7` |
| **Value** | one piece of data, such as `24` or `"Riya"` |
| **Type** | the kind of a value, which decides what you can do with it: `int`, `str` and so on |
| **Variable** | a name that refers to a value, such as `age` |
| **String** (`str`) | text, written in quotes: `"Pune"` |
| **Integer** (`int`) | a whole number: `42`, `-7` |
| **Float** (`float`) | a number with a decimal point: `99.5` |
| **Boolean** (`bool`) | one of two values, `True` or `False` |
| **List** | an ordered collection of values in square brackets: `[120, 45, 250]` |
| **Dictionary** (`dict`) | values stored under keys, in curly braces: `{"name": "Riya"}` |
| **Function** | a named, reusable action, such as `len` or your own `add_gst` |
| **Argument** | a value you pass into a function call: `"Riya"` in `len("Riya")` |
| **Parameter** | the name inside a function definition that receives the argument: `amount` in `def add_gst(amount):` |
| **Return value** | the result a function gives back: `len("Riya")` returns `4` |
| **Method** | a function that belongs to a value, called with a dot: `name.upper()` |
| **Object** | any value in Python, together with its type and methods |
| **Class** | the blueprint for a type of object; `str` and `MetroCard` are classes |
| **Module** | a `.py` file of code you can import and use: `math`, `pricing.py` |
| **Package** | a folder of related modules |
| **Library** | a package that people share for others to use, such as pandas |
| **Import** | bringing a module into your program so you can use what is inside: `import math` |
| **Standard library** | the modules that come with Python, such as `math` and `random` |
| **pip** | the tool that downloads and installs libraries from PyPI |
| **Virtual environment** | a private shelf of libraries for one project, usually in a `.venv` folder |
| **Interpreter** | the program that reads your Python code and runs it line by line |
| **Terminal** | a text window where you type commands, such as `python hello.py` |
| **Editor / IDE** | the program you write code in, such as VS Code |
| **File** | a named piece of stored data; Python code is saved in files ending in `.py` |
| **Folder / path** | a folder holds files; a path is the written location of a file, such as `my-code/hello.py` |
| **Bug** | a mistake in a program that makes it crash or give the wrong result |
| **Debugging** | finding the cause of a bug and fixing it |
| **Error / exception** | a problem Python reports when it cannot carry out an instruction |
| **Traceback** | the error report Python prints; read it from the bottom up |

---

## 19. What Next

You now know how the pieces fit together: the interpreter runs statements in order; values have types and variables name them; `if` chooses, loops repeat and functions package actions; methods and modules are reached with a dot; and `import` brings ready-made toolboxes onto your desk.

The next step is [Day 1](../week-1-basics/day-01-hello-python/lesson.md), where you write and run your first real programs. Before that, if you want to write code on your own computer, follow [SETUP.md](../SETUP.md). The course's [How to Study](../HOW-TO-STUDY.md) page explains the daily routine.

The website is built to help you while you read:

- **Run** runs any example in your browser. **Edit** lets you change it and run it again. Predict the output before you press Run.
- **Dotted words** in the text, such as variable or module, show a short definition when you hover over them.
- **Hover over code** to see what each part means: a function, a method, a keyword or an error name.
- **Mark day complete** at the end of each lesson records your progress.

Come back to this page whenever a word feels unclear. Nobody remembers everything on the first read, and you do not need to.
