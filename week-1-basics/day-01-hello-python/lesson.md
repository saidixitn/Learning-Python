# Day 1: Your First Programs, Variables and f-strings

Today you will run your first Python program. You will show text on the screen with `print()`, write comments, store values in variables, and build text with f-strings. Every program uses these ideas, so take your time with them.

Never written code before? Read [Start here: Python from zero](../../start-here/lesson.md) first. It takes about an hour.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a program, a statement and the interpreter are
- Write and run a Python script from the terminal
- Use `print()` with several values, and with `sep` and `end`
- Write useful comments
- Create and change variables, using good names
- Combine text and values with f-strings

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Program** | A list of instructions the computer follows in order | a `.py` file |
| **Script** | A file of Python code, ending in `.py` | `hello.py` |
| **Interpreter** | The program that reads your code and runs it, line by line | the `python` command |
| **Statement** | One complete instruction | `print("Hi")` |
| **Expression** | Code that Python works out to get a value | `3 + 4` evaluates to `7` |
| **Value** | A piece of data | `42`, `"Riya"` |
| **Literal** | A value written directly in the code | `"Hello"`, `250` |
| **String** (`str`) | Text, written inside quotes | `"Pune"` |
| **Function** | A named piece of code that does a task | `print` |
| **Function call** | Running a function: its name followed by `( )` | `print("Hi")` |
| **Argument** | A value you give to a function inside the `( )` | `"Hi"` in `print("Hi")` |
| **Keyword argument** | An argument given with a name | `sep="-"` |
| **Built-in function** | A function that comes with Python | `print`, `len` |
| **Comment** | Text after `#` that Python ignores; it is for people | `# total includes GST` |
| **Commenting out** | Putting `#` before a line so Python skips it | `# print(total)` |
| **Variable** | A name that points to a value | `age` |
| **Assignment** | Giving a name a value with `=` | `age = 24` |
| **Reassignment** | Giving a variable a new value; the old one is replaced | `followers = 1521` |
| **Identifier** | The name you give to a variable or function | `total_price` |
| **Keyword** | A word Python keeps for itself; you cannot use it as a name | `if`, `for`, `class` |
| **Escape sequence** | A backslash and a letter that stand for one special character | `"\n"` is a line break |
| **snake_case** | The usual style for variable names: lowercase words joined by `_` | `total_price` |
| **f-string** | A string that starts with `f` and can hold values inside `{ }` | `f"Hi {name}"` |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` |
| **Repetition** | Multiplying a string by a whole number repeats it | `"=" * 3` gives `===` |
| **Syntax** | The grammar rules of Python | a missing `)` is a syntax mistake |

---

## 1. What a Program Is

A **program** is a list of instructions. The computer follows them exactly, from top to bottom. It does not guess what you meant.

![A program runs in three steps: your code file hello.py, the Python interpreter reading it line by line, and the output it prints, starting with Hello, world.](images/program-flow.svg)

Each complete instruction is a **statement**. The **interpreter** is the program that reads your file and runs its statements one by one. When you type `python hello.py` in the terminal, the interpreter runs the file `hello.py`.

Python reads almost like plain English. It also has many ready-made tools (called libraries) for data science and AI, which is why it is so popular in those fields.

---

## 2. Displaying Output with `print()`

`print()` is a **built-in function**: it comes with Python. It shows values on the screen.

![The call print("Hello, world.") has three parts: print is the function name, the parentheses make the call and hold the argument, and the argument is the string "Hello, world.". The screen shows Hello, world. without the quotes.](images/print-anatomy.svg)

If you have not set up Python and VS Code yet, follow [SETUP.md](../../SETUP.md) first.

In VS Code, right-click this lesson's `my-code` folder and choose **New File**. Name it `hello.py`. Type these lines and save with `Ctrl + S` (`Cmd + S` on macOS):

```python
print("Hello, world.")
print("I am learning Python.")
print("This is my first script.")
```

Open the terminal (**View > Terminal**), go into the `my-code` folder with `cd`, and run the file:

```powershell
cd week-1-basics\day-01-hello-python\my-code
python hello.py
```

`cd` means "change directory". It moves the terminal into a folder. The terminal starts in the main `Learning-Python` folder, and you only need `cd` once. On macOS and Linux, use forward slashes (`/`) in the path and type `python3` instead of `python`.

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
| `( )` | parentheses | they make the **function call** and hold the arguments |
| `"Hello, world."` | string | the **argument**: the value given to the function |

A **string** is a piece of text. Write it in double quotes (`"text"`) or single quotes (`'text'`). The opening and closing quotes must match.

### Passing multiple arguments

`print()` can take many values, separated by commas. It puts a space between them and starts a new line at the end.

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

`sep` and `end` are **keyword arguments**: arguments given by name.

| Keyword argument | Controls | Default value |
|---|---|---|
| `sep` | what is placed **between** the arguments | a single space `" "` |
| `end` | what is placed **after** the last argument | a newline `"\n"` |

`"\n"` is an **escape sequence** that means "new line". Because `end` is `"\n"` by default, each `print()` ends the line. With `end="..."`, the next output stays on the same line.

Before running it, predict the output of `print("A", "B", "C", sep="")`. Then run it and check.

---

## 3. Comments

A **comment** starts with `#`. Python ignores everything from `#` to the end of the line. Comments are notes for people who read the code, including you later.

![Python skips a full comment line and the comment after print("Welcome"). Only print("Welcome") runs, so the output is Welcome.](images/comments.svg)

```python
# Calculates the delivery fee for an order
print("Welcome")  # greeting shown on startup
```

A good comment explains **why**, not **what**. The code already shows what it does.

```python
# Poor: multiply price by 1.18
# Good: prices include 18% GST, as required on customer invoices
```

You can also put `#` in front of a line of code so it does not run for now. This is called **commenting out** a line.

---

## 4. Variables and Assignment

A **variable** is a name for a value. You create one with an **assignment**:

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

Read `name = "Riya"` as "`name` now holds `"Riya"`".

The `=` sign does not mean "is equal to" as in maths. It means "store the value on the right under the name on the left". Python always works out the right side first.

### Real-world example: a user profile

Apps keep their data in variables. A social media profile could look like this:

```python
username = "riya.codes"
followers = 1520
following = 310
is_verified = False
bio = "Learning Python. Based in Pune."
```

### Reassignment

You can give a variable a new value at any time. This is **reassignment**. The old value is replaced.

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

Read `followers = followers + 1` from right to left:

1. Python works out `followers + 1`. The current value is `1521`, so the result is `1522`.
2. Python stores `1522` in `followers`.

This pattern (read the old value, change it, store it back) is very common.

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

`b = a` gives `b` the value `a` had **at that moment** (`10`). Changing `a` later does not change `b`.

---

## 5. Naming Rules and Conventions

The name of a variable is called an **identifier**. Names must follow these rules:

![Valid and invalid variable names: user_name is fine but user-name is not, price2 is fine but 2price is not, city is fine but class is not, because class is a keyword.](images/naming-rules.svg)

| Rule | Valid | Invalid |
|---|---|---|
| Letters, digits and underscores only | `user_name` | `user-name`, `user name` |
| Cannot start with a digit | `price2` | `2price` |
| Cannot be a keyword | `city` | `class`, `if`, `for` |
| Case-sensitive | `name` and `Name` are two different variables | |

A **keyword** is a word Python keeps for itself, such as `if`, `for`, `while`, `class`, `True` and `None`.

**PEP 8** is Python's official style guide. It says variable names should use **snake_case**: lowercase words joined by underscores.

```python
total_price = 499   # follows PEP 8
TotalPrice = 499    # works, but this style is for class names
tp = 499            # works, but the meaning is unclear
```

Choose names that say what the value is. `total_price` is clearer than `tp` or `x`.

---

## 6. f-strings: Building Text from Values

An **f-string** is a string with the letter `f` before the opening quote. Python works out whatever is inside curly braces `{ }` and puts the result into the text.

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

The braces can also hold a calculation:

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

Joining strings with `+` is called **concatenation**. `+` only joins text to text, so a number must first be turned into text with `str()` (more on this on Day 2):

![Two ways to build the text Total: Rs. 750 from price 250 and quantity 3. Concatenation joins "Total: Rs. " with str(price * quantity), which turns 750 into the text "750". An f-string does the same in one step. Without str(), adding text and a number stops with a TypeError.](images/concat-vs-fstring.svg)

```python
print("Total: Rs. " + str(price * quantity))
```

The output is the same, but this is harder to read and easier to get wrong. Use f-strings.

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

`"=" * 30` repeats the text `"="` 30 times. Multiplying a string by a whole number is called **repetition**. It is an easy way to draw a line.

---

## Common Errors

Everyone makes these mistakes at first. Learn to recognise them.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `Print("hi")` | `NameError: name 'Print' is not defined` | capital letters matter; `Print` does not exist | `print("hi")` |
| `print("hi)` | `SyntaxError: unterminated string literal` | the closing quote is missing | `print("hi")` |
| `print(name)` before `name = ...` | `NameError: name 'name' is not defined` | the variable is used before it has a value | assign it first |
| `print "hi"` | `SyntaxError` | a function call needs parentheses | `print("hi")` |
| `print("Hi {name}")` | no error, but prints `{name}` literally | the `f` prefix is missing | `print(f"Hi {name}")` |
| ` print("hi")` (space at the start) | `IndentationError: unexpected indent` | the line must start at the left edge | remove the space |

Try it: make each mistake in a test file, run it, and read the error message. Then you will know these messages when you see them.

---

## Summary

```python
print("text")                  # display a value
print("a", "b", sep="-")       # a-b
print("same line", end="")     # no newline at the end
# comment                      # ignored by Python
name = "Riya"                  # assignment
count = 0                      # assignment
count = count + 1              # reassignment using the old value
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

1. `7`. Python works out `score + 2` using the current value `5`, then stores `7` in `score`.
2. `top_score`. Names cannot contain spaces, cannot start with a digit, and cannot be keywords.
3. `Hi`. `b` got the value `a` had at that moment.
4. `NameError`. Capital letters matter, so `City` and `city` are different names. `City` was never given a value.
5. `ababab!`. The text is repeated three times, and `end` puts `!` at the end instead of a new line.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
