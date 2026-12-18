# Day 1: Your First Programs, Variables and f-strings

This lesson covers the building blocks that every Python program uses: running a script, writing output with `print()`, comments, variables, and f-strings for building text from values. Later lessons assume you can read and write all of these without looking them up.

New to programming? Read [Start here: Python from zero](../../start-here/lesson.md) first. It takes about two hours.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a program, a statement and the interpreter are
- Write and run a Python script from the terminal
- Use `print()` with several arguments, and with `sep` and `end`
- Write comments that explain intent
- Create and reassign variables, and choose clear names
- Build text from values with f-strings

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Program** | A sequence of instructions that a computer executes in order | a `.py` file |
| **Script** | A plain-text file of Python code with the `.py` extension, run by the interpreter | `hello.py` |
| **Interpreter** | The program that reads Python source code, compiles it to bytecode and executes it | the `python` command |
| **Bytecode** | The internal, lower-level form the interpreter translates your code into before running it | created automatically |
| **Statement** | One complete instruction that Python executes | `print("Hi")` |
| **Expression** | Code that Python evaluates to produce a value | `3 + 4` evaluates to `7` |
| **Object** | A value in memory; every object has a type, such as `int` or `str` | `42`, `"Riya"` |
| **Literal** | A value written directly in the source code | `"Hello"`, `250` |
| **String** (`str`) | A sequence of characters, written inside single or double quotes | `"Pune"` |
| **Function** | A named block of code that performs a task when called | `print` |
| **Function call** | Running a function: its name followed by parentheses holding the arguments | `print("Hi")` |
| **Argument** | A value passed to a function inside the parentheses of a call | `"Hi"` in `print("Hi")` |
| **Keyword argument** | An argument passed by name, in the form `name=value` | `sep="-"` |
| **Built-in function** | A function that is available in every Python program without an import | `print`, `len` |
| **Comment** | Text from `#` to the end of the line; the interpreter ignores it | `# total includes GST` |
| **Commenting out** | Adding `#` before a line of code so that it does not run | `# print(total)` |
| **Variable** | A name that refers to an object | `age` |
| **Assignment** | A statement that binds a name to the value of an expression, using `=` | `age = 24` |
| **Reassignment** | Binding an existing name to a different object | `stock = 115` |
| **Identifier** | The name of a variable, function or other object in code | `total_price` |
| **Keyword** | A word reserved by the language; it cannot be used as an identifier | `if`, `for`, `class` |
| **Escape sequence** | A backslash followed by a character, which together stand for one special character | `"\n"` is a newline |
| **snake_case** | The naming style for variables and functions: lowercase words joined by underscores | `total_price` |
| **f-string** | A string literal prefixed with `f`; expressions inside `{ }` are evaluated and inserted | `f"Hi {name}"` |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` |
| **Repetition** | Multiplying a string by an integer, which repeats it that many times | `"=" * 3` gives `===` |
| **Syntax** | The rules that define how valid Python code is written | a missing `)` is a syntax error |

---

## 1. What a Program Is

Python is a high-level, interpreted programming language. You write instructions in a `.py` file, and the Python interpreter executes them.

![The script hello.py goes to the Python interpreter, which compiles it to bytecode and executes its statements from top to bottom. The result is the output the script prints, starting with Hello, world.](images/program-flow.svg)

A **program** is a sequence of instructions that the computer executes in order. In Python, a program is stored in a **script**: a plain-text file with the `.py` extension. Each complete instruction in the script is a **statement**, such as `print("Hello, world.")` or `total = 250 * 3`.

The **interpreter** is the program that runs your script. When you type `python hello.py` in the terminal, the interpreter reads `hello.py`, translates it into an internal form called **bytecode**, and executes the statements from top to bottom. It does exactly what the code says: if a statement is invalid or fails, it stops and prints an error message rather than guessing what you meant.

"High-level" means you work with names, numbers, text and lists, not with memory addresses or processor instructions. "Interpreted" means there is no separate compile step that produces an executable file; you edit the script and run it again.

Why Python is widely used:

- Readable syntax, so code is easy to review and maintain.
- A large standard library and over 500,000 third-party packages on PyPI, the Python Package Index.
- The main language for data analysis and machine learning (NumPy, pandas, scikit-learn, PyTorch).

What it is not: Python is not the fastest language. Heavy numeric work runs in libraries written in C, which Python calls for you. This is why data and machine learning code can be both short to write and fast to run.

---

## 2. Displaying Output with `print()`

`print()` is a **built-in function** that writes values to the screen, followed by a newline. A **function** is a named block of code that performs a task; you run it with a **function call**, which is the function name followed by parentheses. The values inside the parentheses are the **arguments**.

![The call print("Hello, world.") has three parts: print is the function name, the parentheses make the call and hold the argument, and the argument is the string "Hello, world.". The output is Hello, world. without the quotes.](images/print-anatomy.svg)

In real scripts, `print()` is how a program reports results, progress and diagnostic values while you develop it. If you have not installed Python and VS Code yet, follow [SETUP.md](../../SETUP.md) first.

In VS Code, right-click this lesson's `my-code` folder and choose **New File**. Name it `hello.py`, type these lines and save with `Ctrl + S` (`Cmd + S` on macOS):

```python
print("Hello, world.")
print("I am learning Python.")
print("This is my first script.")
```

Open the terminal (**View > Terminal**), move into the `my-code` folder with `cd`, and run the file:

```powershell
cd week-1-basics\day-01-hello-python\my-code
python hello.py
```

`cd` (change directory) sets the folder the terminal works in. The terminal starts in the main `Learning-Python` folder, so you need this `cd` command once per terminal session. On macOS and Linux, use forward slashes (`/`) in the path and type `python3` instead of `python`.

Output:

```
Hello, world.
I am learning Python.
This is my first script.
```

The parts of the call:

| Part | Name | Meaning |
|---|---|---|
| `print` | function name | the function being called |
| `( )` | parentheses | they make the **function call** and hold the arguments |
| `"Hello, world."` | string | the **argument**: the value passed to the function |

A **string** is a sequence of characters, such as a word, a sentence or an empty piece of text. Write it in double quotes (`"text"`) or single quotes (`'text'`); the opening and closing quotes must match. The quotes mark where the string starts and ends in the code, so they are not part of the output.

### Passing multiple arguments

`print()` accepts any number of arguments, separated by commas. It writes them in order with a single space between them and ends with a newline.

![print("2026", "12", "18", sep="-") puts the sep text "-" between the three values and the end text, a new line, after the last one, giving 2026-12-18.](images/print-sep-end.svg)

```python
print("Asha", "Patel")
print("2026", "12", "18", sep="-")
print("Loading", end="...")
print("done")
```

Output:

```
Asha Patel
2026-12-18
Loading...done
```

`sep` and `end` are **keyword arguments**: arguments passed by name, in the form `name=value`. They change how `print()` formats its output without changing the values themselves.

| Keyword argument | Controls | Default value |
|---|---|---|
| `sep` | the text placed **between** the arguments | a single space `" "` |
| `end` | the text placed **after** the last argument | a newline `"\n"` |

`"\n"` is an **escape sequence**: a backslash followed by a character, which together represent one special character, here a line break. Because `end` defaults to `"\n"`, each `print()` call finishes its line. With `end="..."`, the next output continues on the same line.

Before running it, predict the output of `print("A", "B", "C", sep="")`, then run it to check.

---

## 3. Comments

A **comment** is text that starts with `#`. The interpreter ignores everything from `#` to the end of the line, so comments affect only the people who read the code, including you when you return to it months later.

![The interpreter skips the full comment line and the comment after print("Welcome"). Only print("Welcome") runs, so the output is Welcome.](images/comments.svg)

```python
# Calculates the delivery fee for an order
print("Welcome")  # greeting shown on startup
```

A useful comment explains **why** the code does something, such as a business rule or a decision that is not obvious. It should not repeat **what** the code does, because the code already states that.

```python
# Poor: multiply price by 1.18
# Good: prices include 18% GST, as required on customer invoices
```

Placing `#` in front of a line of code stops it from running without deleting it. This is called **commenting out**, and it is a common way to test a script with one step disabled.

---

## 4. Variables and Assignment

A **variable** is a name that refers to an object. An **object** is a value stored in memory, such as the number `24` or the text `"Riya"`, and every object has a type. You create a variable with an **assignment** statement:

![The names name, age and city in the script's namespace each refer to an object in memory: the str object "Riya", the int object 24 and the str object "Hyderabad".](images/variables.svg)

```python
name = "Riya"
age = 24
city = "Hyderabad"

print(name)
print(age)
print(city)
```

Output:

```
Riya
24
Hyderabad
```

The `=` sign is the assignment operator, not a statement of mathematical equality. Python first evaluates the expression on the right, which produces an object, and then binds the name on the left to that object. The set of names a script has defined is called its **namespace**; a variable exists from the moment it is assigned.

Variables let you compute a value once, give it a meaningful name, and use it wherever it is needed. If the value changes, you update it in one place.

### Real-world example: an order record

Application code stores the fields of a record in variables before saving, validating or displaying them. A single online order could be represented like this:

```python
order_id = 10452
customer = "Asha Patel"
city = "Pune"
amount = 1249.50
is_paid = False
```

`False` is a Boolean value: one of the two values `True` and `False`, covered with the other data types on Day 2. Day 6 shows how to group fields like these into one dictionary.

### Reassignment

![Three assignments to stock. stock = 120 binds stock to 120. stock = 115 binds it to 115, and 120 is no longer referenced. stock = stock - 3 evaluates the right side first: it reads 115, computes 112, then binds stock to 112.](images/reassignment-steps.svg)

**Reassignment** binds an existing name to a different object. After it, the name refers only to the new object; the previous object is no longer reachable through that name.

```python
stock = 120
print(stock)

stock = 115
print(stock)

stock = stock - 3
print(stock)
```

Output:

```
120
115
112
```

In `stock = stock - 3`, the right side is evaluated before the name is rebound:

1. Python evaluates `stock - 3`. `stock` currently refers to `115`, so the result is `112`.
2. Python binds `stock` to `112`.

This read-compute-rebind pattern is how counters, running totals and stock levels are updated in real programs. When an object is no longer referenced by any name, Python frees its memory automatically.

### Assigning one variable to another

![Three snapshots. After a = 10, a refers to the object 10. After b = a, b refers to the same object. After a = 99, a refers to a new object 99, while b still refers to 10, so print(b) shows 10.](images/copy-value.svg)

```python
a = 10
b = a
a = 99
print(b)
```

Output:

```
10
```

`b = a` does not copy the value. It binds `b` to the object that `a` refers to **at that moment**, the integer `10`. The later statement `a = 99` rebinds only `a`, so `b` still refers to `10`.

Numbers and strings cannot be modified in place, so for them this behaves like a copy. Day 5 shows the case where the difference matters: two names that refer to the same list.

---

## 5. Naming Rules and Conventions

An **identifier** is the name of a variable, function or other object in your code. Python accepts an identifier only if it follows these rules:

![Valid and invalid identifiers: user_name is valid but user-name is not, price2 is valid but 2price is not, city is valid but class is not, because class is a keyword.](images/naming-rules.svg)

| Rule | Valid | Invalid |
|---|---|---|
| Letters, digits and underscores only | `user_name` | `user-name`, `user name` |
| Cannot start with a digit | `price2` | `2price` |
| Cannot be a keyword | `city` | `class`, `if`, `for` |
| Case-sensitive | `name` and `Name` are two different variables | |

A **keyword** is a word reserved by the language for its own syntax, such as `if`, `for`, `while`, `class`, `True` and `None`. Using one as a variable name is a syntax error.

Beyond these rules, Python code follows conventions from **PEP 8**, the official style guide. Variable and function names use **snake_case**: lowercase words joined by underscores.

```python
total_price = 499   # follows PEP 8
TotalPrice = 499    # valid, but this style is reserved for class names
tp = 499            # valid, but the meaning is unclear
```

Choose names that state what the value represents. `total_price` tells a reader what the number is; `tp` or `x` forces them to work it out from the surrounding code, which makes reviews slower and bugs easier to miss.

---

## 6. f-strings: Building Text from Values

An **f-string** (formatted string literal) is a string literal with the prefix `f`. Each expression inside curly braces `{ }` is evaluated when the line runs, converted to text and inserted at that position.

![An f-string with the variables customer and items. Python evaluates each pair of braces and inserts the result, giving the text Riya ordered 3 items.](images/f-string.svg)

```python
customer = "Riya"
items = 3

print(f"{customer} ordered {items} items")
```

Output:

```
Riya ordered 3 items
```

f-strings are the standard way to build messages, report lines, file names and log entries from data. The braces can hold any expression, including a calculation:

```python
price = 250
quantity = 3
print(f"Total: Rs. {price * quantity}")
```

Output:

```
Total: Rs. 750
```

### Comparison with concatenation

![Two ways to build the text Total: Rs. 750 from price 250 and quantity 3. Concatenation joins "Total: Rs. " with str(price * quantity), which converts 750 to the string "750". An f-string does the same in one step. Without str(), joining a string and a number raises a TypeError.](images/concat-vs-fstring.svg)

**Concatenation** joins strings end to end with `+`. The `+` operator joins a string only to another string, so a number must first be converted to a string with `str()` (covered on Day 2):

```python
print("Total: Rs. " + str(price * quantity))
```

The output is the same, but the code is longer, harder to read, and fails with a `TypeError` if you forget `str()`. Prefer f-strings.

---

## 7. Combined Example: A Formatted Report

The script below prints an invoice summary. It uses variables for the data, f-strings for each line, a calculation inside braces, and string repetition for the borders.

```python
# Invoice summary printed at checkout
customer = "Asha Patel"
item = "Wireless mouse"
unit_price = 799
quantity = 2

print("=" * 30)
print(f"Customer : {customer}")
print(f"Item     : {item}")
print(f"Quantity : {quantity}")
print(f"Total    : Rs. {unit_price * quantity}")
print("=" * 30)
```

Output:

```
==============================
Customer : Asha Patel
Item     : Wireless mouse
Quantity : 2
Total    : Rs. 1598
==============================
```

`"=" * 30` repeats the string `"="` 30 times. Multiplying a string by an integer is called **repetition**, and it is a common way to draw separators in terminal output. The labels are padded with spaces so that the colons line up; Day 4 shows how to do this alignment with format specifiers instead.

---

## Common Errors

These are the errors you are most likely to see in the first week. The last line of an error message names the error type and the cause, and it is usually enough to locate the problem.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `Print("hi")` | `NameError: name 'Print' is not defined` | names are case-sensitive; `Print` does not exist | `print("hi")` |
| `print("hi)` | `SyntaxError: unterminated string literal` | the closing quote is missing | `print("hi")` |
| `print(name)` before `name = ...` | `NameError: name 'name' is not defined` | the name is used before it is assigned | assign it first |
| `print "hi"` | `SyntaxError` | a function call needs parentheses | `print("hi")` |
| `print("Hi {name}")` | no error, but prints `{name}` literally | the `f` prefix is missing | `print(f"Hi {name}")` |
| ` print("hi")` (space at the start) | `IndentationError: unexpected indent` | a top-level statement must start at the left margin | remove the space |

Reproduce each one in a test file, run it and read the message. Recognising these messages on sight saves time when they appear in larger scripts.

---

## Summary

```python
print("text")                  # display a value
print("a", "b", sep="-")       # a-b
print("same line", end="")     # no newline at the end
# comment                      # ignored by Python
name = "Riya"                  # assignment
count = 0                      # assignment
count = count + 1              # reassignment using the current value
print(f"Hello, {name}")        # f-string
print("-" * 20)                # string repetition
```

Run a script: `python filename.py`

---

## Self-Check

Answer each question before you open the answers.

**1.** What does this code print?

```python
score = 5
score = score + 2
print(score)
```

**2.** Which of these is a valid identifier: `my score`, `2nd_place`, `top_score`, `for`?

**3.** What does this code print?

```python
a = "Hi"
b = a
a = "Bye"
print(b)
```

**4.** The code `city = "Pune"` is followed by `print(f"I live in {City}")`. What happens, and why?

**5.** What does `print("ab" * 3, end="!")` display?

<details>
<summary>Answers</summary>

1. `7`. Python evaluates `score + 2` with the current value `5`, then binds `score` to `7`.
2. `top_score`. Identifiers cannot contain spaces, cannot start with a digit, and cannot be keywords.
3. `Hi`. `b = a` binds `b` to the string `a` referred to at that moment. `a = "Bye"` rebinds only `a`.
4. `NameError`. Names are case-sensitive, so `City` and `city` are different names, and `City` was never assigned.
5. `ababab!`. The string is repeated three times, and `end` writes `!` instead of a newline.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
