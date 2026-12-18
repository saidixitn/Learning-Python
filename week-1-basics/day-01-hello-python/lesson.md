# Day 1: Your First Programs, Variables and f-strings

This lesson covers how Python runs your code, how to display output with `print()`, how to write comments, how to store values in variables, and how to build text from values with f-strings. Variables and output are part of every program you will ever write, so this lesson is the base for everything that follows.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a program, a statement and the Python interpreter are
- Write and run a Python script from the terminal
- Use `print()` with multiple arguments and the `sep` and `end` keyword arguments
- Write useful comments
- Create and update variables, following Python naming rules
- Combine text and values with f-strings

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Program** | A set of instructions that a computer follows in order | a `.py` file |
| **Script** | A file containing Python code, usually ending in `.py` | `hello.py` |
| **Interpreter** | The program that reads your Python code and executes it line by line | the `python` command |
| **Statement** | One complete instruction that Python executes | `print("Hi")` |
| **Expression** | A piece of code that Python **evaluates** to produce a value | `3 + 4` evaluates to `7` |
| **Value** | A piece of data | `42`, `"Riya"` |
| **Literal** | A value written directly in the code | `"Hello"`, `250` |
| **String** (`str`) | A sequence of characters (text), written in quotes | `"Pune"` |
| **Function** | A named, reusable block of code that performs a task | `print` |
| **Function call** | Running a function by writing its name followed by parentheses | `print("Hi")` |
| **Argument** | A value you pass to a function inside the parentheses | `"Hi"` in `print("Hi")` |
| **Keyword argument** | An argument passed with a name | `sep="-"` |
| **Built-in function** | A function that comes with Python, ready to use | `print`, `len` |
| **Comment** | Text after `#` that Python ignores; written for human readers | `# total includes GST` |
| **Commenting out** | Putting `#` in front of a line of code so that Python skips it | `# print(total)` |
| **Variable** | A name that refers to a value stored in memory | `age` |
| **Assignment** | Binding a name to a value using `=`, the assignment operator | `age = 24` |
| **Reassignment** | Giving an existing variable a new value; the old value is replaced | `followers = 1521` |
| **Identifier** | The name you give to a variable (or function, class, etc.) | `total_price` |
| **Keyword** | A word reserved by Python for its own syntax; cannot be used as a name | `if`, `for`, `class` |
| **Escape sequence** | A backslash followed by a character; together they stand for one special character | `"\n"` is a line break |
| **snake_case** | The PEP 8 naming style for variables: lowercase words joined by underscores | `total_price` |
| **f-string** | A string prefixed with `f` that can embed expressions inside `{ }` | `f"Hi {name}"` |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` |
| **Repetition** | Multiplying a string by a whole number to repeat it | `"=" * 3` gives `===` |
| **Syntax** | The grammar rules of the language | a missing `)` is a syntax mistake |

---

## 1. What a Program Is

A **program** is a list of instructions that a computer follows exactly, from top to bottom. The computer does not guess what you meant. It does precisely what is written.

![A program runs in three steps: your code file hello.py, the Python interpreter reading it line by line, and the output it prints, starting with Hello, world.](images/program-flow.svg)

Each complete instruction is called a **statement**. Python reads a script and executes its statements one after another. The software that does this reading and executing is called the **interpreter**. When you type `python hello.py` in the terminal, you are asking the interpreter to run the file `hello.py`.

Python is widely used in data science and artificial intelligence because its syntax is close to plain English and it has a large collection of libraries (ready-made code written by others) for these fields.

---

## 2. Displaying Output with `print()`

`print()` is a **built-in function**: it comes with Python and is always available. It displays values on the screen.

![The call print("Hello, world.") has three parts: print is the function name, the parentheses make the call and hold the argument, and the argument is the string "Hello, world.". The screen shows Hello, world. without the quotes.](images/print-anatomy.svg)

If you have not set up Python and VS Code yet, follow [SETUP.md](../../SETUP.md) first.

In VS Code, create a new file named `hello.py` inside this lesson's `my-code` folder (right-click the folder, select **New File**). Type the following lines into the file and save it with `Ctrl + S` (`Cmd + S` on macOS):

```python
print("Hello, world.")
print("I am learning Python.")
print("This is my first script.")
```

Open the terminal in VS Code (**View > Terminal**), move into the `my-code` folder with `cd`, and run the file:

```powershell
cd week-1-basics\day-01-hello-python\my-code
python hello.py
```

`cd` (change directory) moves the terminal into a folder. The terminal starts in the main `Learning-Python` folder, so the path above leads from there to `my-code`. You only need `cd` once per terminal session. On macOS and Linux, use forward slashes in the path and type `python3` instead of `python`.

Output:

```
Hello, world.
I am learning Python.
This is my first script.
```

How it works:

| Part | Name | Meaning |
|---|---|---|
| `print` | function name | the function being called |
| `( )` | parentheses | they perform the **function call** and hold the arguments |
| `"Hello, world."` | string literal | the **argument**: the value given to the function |

A **string** is a sequence of characters. You can write a string with double quotes (`"text"`) or single quotes (`'text'`). The opening and closing quote must match.

### Passing multiple arguments

`print()` accepts any number of arguments, separated by commas. By default, it places a single space between them and a newline at the end.

![print("2026", "12", "18", sep="-") puts the sep text "-" between the three values and the end text, a new line, after the last one, giving 2026-12-18.](images/print-sep-end.svg)

```python
print("Virat", "Kohli")
print("2026", "12", "18", sep="-")
print("Loading", end="...")
print("done")
```

Output:

```
Virat Kohli
2026-12-18
Loading...done
```

`sep` and `end` are **keyword arguments**: arguments passed by name.

| Keyword argument | Controls | Default value |
|---|---|---|
| `sep` | what is placed **between** the arguments | a single space `" "` |
| `end` | what is placed **after** the last argument | a newline `"\n"` |

`"\n"` is an **escape sequence** that represents a line break. Because the default `end` is `"\n"`, every `print()` normally starts a new line. Setting `end="..."` replaces that newline, so the next output continues on the same line.

Before running it, predict the output of `print("A", "B", "C", sep="")`. Then run it and check.

---

## 3. Comments

A **comment** begins with `#`. Python ignores everything from `#` to the end of the line. Comments are written for people who read the code, including you in the future.

![Python skips a full comment line and the comment after print("Welcome"). Only print("Welcome") runs, so the output is Welcome.](images/comments.svg)

```python
# Calculates the delivery fee for an order
print("Welcome")  # greeting shown on startup
```

A good comment explains **why** the code exists, not **what** it does. The code already shows what it does.

```python
# Poor: multiply price by 1.18
# Good: prices include 18% GST, as required on customer invoices
```

You can also place `#` in front of a line to disable it temporarily while testing. This is called **commenting out** a line.

---

## 4. Variables and Assignment

A **variable** is a name that refers to a value stored in the computer's memory. You create one with an **assignment statement**:

![Three variables from the lesson. The names name, age and city each point to a value: the text Riya, the whole number 24 and the text Hyderabad.](images/variables.svg)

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

Read `name = "Riya"` as: "bind the name `name` to the value `"Riya"`."
The `=` sign is the **assignment operator**. It does not mean "is equal to" as in mathematics. It means "store the value on the right under the name on the left." Python always evaluates the right-hand side first, then assigns the result to the name on the left.

### Real-world example: a user profile

Every application stores its data in variables. A social media profile could be represented like this:

```python
username = "riya.codes"
followers = 1520
following = 310
is_verified = False
bio = "Learning Python. Based in Pune."
```

### Reassignment

A variable can be given a new value at any time. This is called **reassignment**. The old value is replaced.

![followers starts as 1520. followers = 1521 replaces it, so the old 1520 is gone. followers = followers + 1 works out the right side first: it reads 1521, adds 1 to get 1522, then stores 1522 in followers, replacing 1521.](images/reassignment-steps.svg)

```python
followers = 1520
print(followers)

followers = 1521
print(followers)

followers = followers + 1
print(followers)
```

Output:

```
1520
1521
1522
```

The statement `followers = followers + 1` is read from right to left:

1. Python evaluates the **expression** `followers + 1`. The current value is `1521`, so the result is `1522`.
2. Python assigns `1522` to `followers`.

This "read the old value, compute, store the new value" pattern is used constantly in programming.

### Assigning one variable to another

![Three snapshots. After a = 10, a holds 10. After b = a, b also holds 10. After a = 99, a holds 99 but b still holds 10, so print(b) shows 10.](images/copy-value.svg)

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

`b = a` gives `b` the value that `a` had **at that moment** (`10`). Reassigning `a` afterwards does not change `b`.

---

## 5. Naming Rules and Conventions

The name of a variable is called an **identifier**. Python enforces these rules:

![Valid and invalid variable names: user_name is fine but user-name is not, price2 is fine but 2price is not, city is fine but class is not, because class is a keyword.](images/naming-rules.svg)

| Rule | Valid | Invalid |
|---|---|---|
| Letters, digits and underscores only | `user_name` | `user-name`, `user name` |
| Cannot start with a digit | `price2` | `2price` |
| Cannot be a keyword | `city` | `class`, `if`, `for` |
| Case-sensitive | `name` and `Name` are two different variables | |

A **keyword** is a word reserved by Python for its own syntax, such as `if`, `for`, `while`, `class`, `True` and `None`.

Beyond the rules, Python has a style convention described in **PEP 8**, the official Python style guide. Variable names use **snake_case**: lowercase words joined by underscores.

```python
total_price = 499   # follows PEP 8
TotalPrice = 499    # valid, but this style is reserved for class names
tp = 499            # valid, but the meaning is unclear
```

Choose names that describe the value. `total_price` is easier to understand than `tp` or `x`.

---

## 6. f-strings: Building Text from Values

An **f-string** (formatted string literal) is a string with the letter `f` before the opening quote. Inside it, any expression placed in curly braces `{ }` is evaluated and its result is inserted into the text.

![An f-string template with the variables name and followers. Python replaces each pair of braces with the value, giving the text Riya has 1520 followers.](images/f-string.svg)

```python
name = "Riya"
followers = 1520

print(f"{name} has {followers} followers")
```

Output:

```
Riya has 1520 followers
```

The braces can hold any expression, including calculations:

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

Joining strings with `+` is called **concatenation**. It works only between strings, so numbers must first be converted to text with the built-in function `str()` (Day 2 covers this in detail):

![Two ways to build the text Total: Rs. 750 from price 250 and quantity 3. Concatenation joins "Total: Rs. " with str(price * quantity), which turns 750 into the text "750". An f-string does the same in one step. Without str(), adding text and a number stops with a TypeError.](images/concat-vs-fstring.svg)

```python
print("Total: Rs. " + str(price * quantity))
```

This produces the same output but is harder to read and easier to get wrong. f-strings are the standard approach in modern Python.

---

## 7. Combined Example: A Formatted Report

```python
# Player summary for a game leaderboard
player = "ShadowNinja"
level = 42
coins = 1500
rank = "Diamond"

print("=" * 30)
print(f"Player : {player}")
print(f"Level  : {level}")
print(f"Coins  : {coins}")
print(f"Rank   : {rank}")
print("=" * 30)
```

Output:

```
==============================
Player : ShadowNinja
Level  : 42
Coins  : 1500
Rank   : Diamond
==============================
```

`"=" * 30` uses the `*` operator on a string. When a string is multiplied by a whole number (an **integer**, covered on Day 2), Python **repeats** the string that many times. This is called string **repetition**. It is a quick way to draw lines in text output.

---

## Common Errors

These errors are normal on the first day. Learn to recognise them.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `Print("hi")` | `NameError: name 'Print' is not defined` | Python is case-sensitive; `Print` does not exist | `print("hi")` |
| `print("hi)` | `SyntaxError: unterminated string literal` | the closing quote is missing | `print("hi")` |
| `print(name)` before `name = ...` | `NameError: name 'name' is not defined` | the variable is used before it is assigned | assign it first |
| `print "hi"` | `SyntaxError` | a function call needs parentheses | `print("hi")` |
| `print("Hi {name}")` | no error, but prints `{name}` literally | the `f` prefix is missing | `print(f"Hi {name}")` |
| ` print("hi")` (leading space) | `IndentationError: unexpected indent` | a top-level statement must start at the left margin | remove the space |

Practise deliberately: make each of these mistakes in a test file, run it, and read the error message. You will recognise these messages instantly from now on.

---

## Summary

```python
print("text")                  # display a value
print("a", "b", sep="-")       # a-b
print("same line", end="")     # no newline at the end
# comment                      # ignored by the interpreter
name = "Riya"                  # assignment
count = count + 1              # reassignment using the old value
print(f"Hello, {name}")        # f-string
print("-" * 20)                # string repetition
```

Run a script: `python filename.py`

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
x = 5
x = x + 2
print(x)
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

1. `7`. The expression `x + 2` is evaluated with the current value `5`, and the result is reassigned to `x`.
2. `top_score`. Identifiers cannot contain spaces, cannot start with a digit, and cannot be keywords.
3. `Hi`. `b` received the value of `a` at the time of assignment.
4. `NameError`. Identifiers are case-sensitive, so `City` and `city` are different names, and `City` was never assigned.
5. `ababab!`. The string is repeated three times, and `end` replaces the newline with `!`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
