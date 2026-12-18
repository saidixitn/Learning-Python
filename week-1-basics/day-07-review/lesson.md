# Day 7: Review, Exceptions and Debugging

This lesson consolidates Week 1 and introduces the skills you need when code fails. It shows how the six Week 1 topics combine in one program, how to read the error report Python prints when a program stops, and a repeatable method for finding the cause of a bug. The only new syntax is the `!r` conversion flag in f-strings (Section 6).

Debugging is a large share of day-to-day programming work, in scripts, data pipelines and production services alike. A systematic method is faster and more reliable than changing code until the error disappears, and it is a skill worth building from the start.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain how the topics of Days 1 to 6 combine in one program
- Read a traceback from the bottom up and locate the line that failed
- Distinguish a `SyntaxError` from an exception raised while the program runs
- Recognise the eight most common exception types and their usual causes
- Debug with a five-step method: read, reproduce, inspect, reduce, explain
- Find logic errors, which produce wrong results without an error message
- Pass the Week 1 test

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Bug** | A defect in code that makes a program stop or produce wrong results | a missing `:` |
| **Exception** | An object Python creates when an operation fails at run time; if no code handles it, the program stops | `KeyError` |
| **Raise** | To signal an exception; execution of the current statement stops at that point | `10 / 0` raises `ZeroDivisionError` |
| **Traceback** | The report Python prints when an unhandled exception stops a program: where it happened and what went wrong | `Traceback (most recent call last): ...` |
| **Call stack** | The chain of active function calls at a given moment; a traceback lists it, one entry (frame) per call | `in <module>` is the top-level frame |
| **Exception type** | The class name of the exception, which identifies the kind of problem | `TypeError` |
| **Error message** | The text after the exception type that describes the specific problem | `list index out of range` |
| **`SyntaxError`** | An error found while Python parses the file, before any statement runs | a missing `)` |
| **Runtime exception** | An exception raised while the program is executing, at the statement that fails | `ZeroDivisionError` on `10 / 0` |
| **Crash** | A program stopping because an exception was not handled | any traceback |
| **Logic error** | A bug that produces a wrong result without raising an exception | an average calculated inside the loop |
| **Debugging** | Finding the cause of a bug and correcting it | |
| **Reproducing a bug** | Finding the exact input or steps that trigger the bug every time | entering `abc` at a number prompt |
| **Print debugging** | Adding temporary `print()` calls to inspect the values and types of variables | `print(f"DEBUG: {total!r}")` |
| **Conversion flag** | A marker after an expression in an f-string that changes how the value is converted to text | `!r` in `{value!r}` |
| **`repr`** | The representation of a value as it would be written in code; strings keep their quotes | `'500'` versus `500` |
| **Minimal reproducible example** | The smallest piece of code that still shows the bug | three lines instead of three hundred |
| **Rubber duck debugging** | Explaining code line by line, aloud or in writing, to expose the gap between what it does and what you intended | |
| **Attribute** | A name accessed with a dot after a value, such as a method | `upper` in `"hi".upper()` |
| **Parsing** | The stage in which Python reads the whole file and checks its syntax before executing anything | a `SyntaxError` is reported during parsing |
| **Infinite loop** | A loop whose condition never becomes false, so it never ends | `while True:` with no `break` |

## Recall

Answer these questions from Days 4 to 6 before you continue.

1. What does `range(2, 10, 3)` produce?
2. What does `"chai" in {"chai": 20}` evaluate to, and what does `20 in {"chai": 20}` evaluate to?
3. Why is `total = 0` written before a loop and not inside it?

<details>
<summary>Answers</summary>

1. `2, 5, 8`. It starts at 2, increases by 3, and stops before 10.
2. `True` and `False`. The `in` operator on a dictionary checks keys only.
3. Inside the loop, `total` would be reset to `0` on every iteration, so it would never accumulate.

</details>

---

## 1. Week 1 on One Page

Week 1 covered the core of the language: values and names, types and operators, conditional execution, iteration, and the four built-in collection types. Almost every Python program, from a ten-line script to a data pipeline, is assembled from these parts.

![Week 1 summarised as six topics, each with its core syntax. Day 1, names and output: name = value binds a name to an object, and print(f"{name}") displays it. Day 2, types and input: int, float, str and bool, and input() returns a str that int() or float() converts. Day 3, conditions: if, elif and else, where only the first true branch runs. Day 4, loops: for item in iterable, and while condition. Day 5, sequences: list is ordered and mutable, tuple is ordered and immutable, indexes start at 0. Day 6, mappings and sets: dict maps keys to values, set holds unique items. The topics are grouped as values, control flow and collections.](images/week1-map.svg)

| Day | Topic | Core idea |
|---|---|---|
| 1 | `print()`, variables, f-strings | `=` binds a name to a value. An f-string inserts the values of expressions into text. |
| 2 | Types, arithmetic, strings, `input()` | `input()` always returns a `str`. Convert it with `int()` or `float()` before doing arithmetic. |
| 3 | `if` / `elif` / `else` | Conditions are evaluated in order. Only the first branch whose condition is true runs. |
| 4 | `for` and `while` loops | `for` iterates over a sequence. `while` repeats as long as a condition is true. |
| 5 | Lists and tuples | Ordered sequences indexed from 0. Lists are mutable; tuples are immutable. |
| 6 | Dictionaries and sets | A dictionary maps keys to values. A set holds unique items and supports fast membership tests. |

---

## 2. Everything in One Program

The program below is a small order-entry tool for a food counter. It reads item names from the user, validates them against a menu, and prints the total with a discount for larger orders. Each line is annotated with the day that introduced it.

![Control flow of the order-entry program. Inside while True (Day 4) it prints the menu, reads choice with input().strip().lower() (Day 2) and checks choice == "done" (Day 3). If not done and choice is in menu (Day 6), it runs cart.append(choice) (Day 5) and loops again. On done, break leaves the loop: if cart (Day 3), it adds up total (Day 4), applies total *= 0.9 when total >= 300 (Day 2) and prints the total. In the sample run the user adds wrap twice, so the total of 300 becomes 270.0 and the program prints 2 items. Total: Rs. 270.00.](images/food-app-flow.svg)

```python
# Order entry for a food counter: all of Week 1 in one program
menu = {"burger": 120, "fries": 80, "coke": 40, "wrap": 150}   # Day 6: dict
cart = []                                                       # Day 5: list

print("Order entry")                                            # Day 1
while True:                                                     # Day 4
    print("\nMenu:")
    for item, price in menu.items():                            # Day 4 + Day 6
        print(f"  {item:<7} Rs. {price}")
    choice = input("Add item (or 'done'): ").strip().lower()    # Day 2

    if choice == "done":                                        # Day 3
        break
    elif choice in menu:
        cart.append(choice)
        print(f"{choice} added. Cart has {len(cart)} item(s).")
    else:
        print("That item is not on the menu.")

if cart:                                                        # Day 3: truthiness
    total = 0
    for item in cart:
        total += menu[item]                                     # Day 4: running total
    if total >= 300:
        total *= 0.9                                            # Day 2: arithmetic
        print("10% discount applied to orders of Rs. 300 or more.")
    print(f"{len(cart)} items. Total: Rs. {total:.2f}")
else:
    print("The cart is empty. No order placed.")
```

Sample run (the user enters `wrap`, then `Wrap`, then `done`):

```
Order entry

Menu:
  burger  Rs. 120
  fries   Rs. 80
  coke    Rs. 40
  wrap    Rs. 150
Add item (or 'done'): wrap
wrap added. Cart has 1 item(s).

Menu:
  burger  Rs. 120
  fries   Rs. 80
  coke    Rs. 40
  wrap    Rs. 150
Add item (or 'done'): Wrap
wrap added. Cart has 2 item(s).

Menu:
  burger  Rs. 120
  fries   Rs. 80
  coke    Rs. 40
  wrap    Rs. 150
Add item (or 'done'): done
10% discount applied to orders of Rs. 300 or more.
2 items. Total: Rs. 270.00
```

How it works:

- `while True:` repeats until `break` runs. Without the `break`, it would be an **infinite loop**.
- `.strip().lower()` normalises the input, so `Wrap` and ` wrap ` both match the key `"wrap"`. Normalising user input before comparing it is standard practice in any program that accepts text.
- `if cart:` relies on truthiness: a non-empty list is true and an empty list is false.
- `total *= 0.9` turns the integer `300` into the float `270.0`. The format specifier `:.2f` displays it with two decimal places, as is usual for currency.

---

## 3. Exceptions and Tracebacks

An **exception** is an object Python creates when a statement cannot be executed, for example when an operation receives a value of the wrong type. Python **raises** the exception at that statement and stops executing it. If no code handles the exception, the program terminates, which is called a **crash**, and Python prints a **traceback**: a report of where the exception occurred and what went wrong. Day 10 covers handling exceptions with `try` and `except` so a program can recover.

![shop.py runs from the top. Lines 1 to 6 run normally and line 2 prints Shop calculator. Line 7, total = price * qty, raises a TypeError, so the program stops there. Line 8, print(total), never runs.](images/crash-stops.svg)

A traceback is the primary source of information when a program fails, whether it is a script on your machine or a service whose logs you are reading. Consider the file `shop.py`:

```python
# Shop calculator
print("Shop calculator")

price = "500"
qty = "2"

total = price * qty
print(total)
```

Output:

```
Shop calculator
Traceback (most recent call last):
  File "C:\...\my-code\shop.py", line 7, in <module>
    total = price * qty
            ~~~~~~^~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

`Shop calculator` was printed, so lines 1 to 6 executed normally. The exception was raised only when line 7 ran, and line 8 never executed.

### Reading a traceback from the bottom up

![The traceback from shop.py. The File line shows the file and line number, line 7. The next line shows the statement that failed, total = price * qty. The last line, the exception type TypeError and its message, is the part to read first.](images/traceback-parts.svg)

| Part | Meaning |
|---|---|
| `TypeError` | the **exception type**: the kind of problem |
| `can't multiply sequence by non-int of type 'str'` | the **error message**: the specific problem |
| `line 7` | the line where the exception was raised |
| `total = price * qty` | the source code on that line |
| `~~~~~~^~~~~` | markers pointing at the operation that failed (here, `*`) |
| `in <module>` | the code was at the top level of the file, not inside a function |
| `Traceback (most recent call last)` | the header; when functions call other functions, the traceback lists every call on the **call stack**, with the most recent call at the bottom |

Read the **last line first**. It names the exception type and the message, which is often enough to identify the cause. Here, a string such as `"500"` can be multiplied only by an integer, and `qty` is also a string. The fix is to convert both values with `int()` before multiplying.

### `SyntaxError` versus runtime exceptions

Python processes a file in two stages, and the stage at which an error appears tells you a lot about it.

![Python works in two stages. A file with a syntax error, such as for i in range(3) without its colon, fails at the parsing stage with a SyntaxError, so nothing runs and there is no output. shop.py passes parsing, then runs: lines 1 to 6 run and print Shop calculator, and line 7 raises a TypeError.](images/parse-then-run.svg)

1. **Parsing.** Python reads the whole file and checks that it follows the language's grammar. If it does not, Python reports a **`SyntaxError`** (or its subclass `IndentationError`) and executes **nothing**, not even the first line.
2. **Execution.** Python runs the statements in order. A **runtime exception**, such as `TypeError` or `KeyError`, is raised only when the failing statement executes. Every statement before it has already run, and any output it produced is visible.

This is why `Shop calculator` appeared above, and why a file containing a syntax error produces no output at all.

---

## 4. Common Exception Types

The eight types below account for most errors in beginner and everyday code. Recognising the type immediately narrows down the cause.

![Four runtime exceptions. IndexError: scores holds 90, 85 and 77 at indexes 0 to 2, so scores[3] is past the end. KeyError: user has the key "name", so user["Name"] with a capital N is not found. TypeError: "Age: " + 5 applies + to a str and an int, which is not supported. ValueError: int("12.5") receives a str, the correct type, but its content is not an integer.](images/error-types.svg)

| Exception type | Meaning | Typical cause | Example | Error message |
|---|---|---|---|---|
| `SyntaxError` | the code does not follow Python's grammar | missing `:`, `)` or quote | `if age > 18` | `expected ':'` |
| `IndentationError` | the indentation is invalid | no indented line after a `:` | `if ready:` followed by a line that is not indented | `expected an indented block after 'if' statement on line 1` |
| `NameError` | the name is not defined | a typo, or using a variable before assigning it | `pritn("hi")` | `name 'pritn' is not defined. Did you mean: 'print'?` |
| `TypeError` | the operation is not supported for this type | concatenating a string and a number | `"Age: " + 5` | `can only concatenate str (not "int") to str` |
| `ValueError` | the type is correct, but the value is not acceptable | converting text that is not an integer | `int("12.5")` | `invalid literal for int() with base 10: '12.5'` |
| `IndexError` | the index is outside the sequence | an index equal to or greater than the length | `[1, 2][5]` | `list index out of range` |
| `KeyError` | the key is not in the dictionary | a missing or misspelled key | `user["emial"]` | `'emial'` |
| `AttributeError` | the object has no attribute with that name | calling a method that belongs to another type | `[1, 2].upper()` | `'list' object has no attribute 'upper'` |

An **attribute** is a name accessed with a dot, such as the method `upper` in `"text".upper()`. Strings have an `upper` method; lists do not, so the call raises `AttributeError`.

Recent Python versions add suggestions such as `Did you mean: 'print'?` to some messages. They are usually correct and worth reading.

---

## 5. Practice: Identify the Error

For each snippet, name the exception type and its cause before opening the answer.

**A.**

```python
age = input("Age: ")
print(age + 1)
```

<details>
<summary>Answer</summary>

`TypeError: can only concatenate str (not "int") to str`. `input()` returns a string, and `+` cannot combine a string with an integer. Fix: `int(age) + 1`.

</details>

**B.**

```python
scores = [90, 85, 77]
print(scores[3])
```

<details>
<summary>Answer</summary>

`IndexError: list index out of range`. A list of three items has valid indexes 0, 1 and 2 only.

</details>

**C.**

```python
user = {"name": "Riya"}
print(user["Name"])
```

<details>
<summary>Answer</summary>

`KeyError: 'Name'`. Dictionary keys are case-sensitive, so `"Name"` and `"name"` are different keys.

</details>

**D.**

```python
for i in range(3)
    print(i)
```

<details>
<summary>Answer</summary>

`SyntaxError: expected ':'`. A statement that opens a block (`for`, `while`, `if`, `elif`, `else`) must end with a colon. Because this is a syntax error, no line of the file runs.

</details>

---

## 6. A Five-Step Debugging Method

![The five debugging steps from the lesson: read the error, reproduce the bug, inspect the values, reduce the problem, and explain the code. If the bug remains, repeat the cycle.](images/debugging.svg)

**Debugging** is the process of finding the cause of a bug and correcting it. Changing code at random is slow and risky: it can hide the original bug and introduce new ones. The five steps below give a structured approach that works for crashes and for wrong results.

### Step 1: Read the error

Read the last line of the traceback: the exception type and message. Then open the file at the line number it reports. For a crash, this step alone often identifies the cause.

### Step 2: Reproduce the bug

Find the exact input or sequence of steps that triggers the bug every time. A reproducible bug can be studied, and after the fix you can rerun the same input to confirm it is gone. A bug that occurs "sometimes" usually depends on an input or condition you have not yet identified.

### Step 3: Inspect the values

Most bugs come from a variable holding a different value, or a different type, than you assumed. **Print debugging** means adding temporary `print()` calls that show the actual values at the point of failure:

![The debug print inside the loop over prices [500, "250", 120]. Pass 1: price is 500, an int, and total goes from 0 to 500. Pass 2: price shows as '250' with quotes, a str, and total += price raises a TypeError. Pass 3 never runs. The !r flag makes the quotes visible.](images/debug-print-trace.svg)

```python
prices = [500, "250", 120]
total = 0
for price in prices:
    print(f"DEBUG: price={price!r}, type={type(price)}, total={total}")
    total += price
print(total)
```

Output:

```
DEBUG: price=500, type=<class 'int'>, total=0
DEBUG: price='250', type=<class 'str'>, total=500
Traceback (most recent call last):
  File "C:\...\my-code\debug_demo.py", line 5, in <module>
    total += price
TypeError: unsupported operand type(s) for +=: 'int' and 'str'
```

The second debug line shows the cause: one price is the string `'250'`, not the integer `250`. Mixed types of this kind are common when data comes from CSV files, forms or APIs, where numbers often arrive as text.

`!r` inside the braces is a **conversion flag**. It formats the value with its **repr**, the representation you would write in code: strings appear with quotes, numbers without.

```python
value = "500"
print(f"{value}")
print(f"{value!r}")
print(f"{500!r}")
```

Output:

```
500
'500'
500
```

Without `!r`, the string `"500"` and the integer `500` print identically. With `!r`, the difference is visible, and so is surrounding whitespace: `"Riya "` appears as `'Riya '`.

Prefix debug lines with `DEBUG:` so they are easy to find and remove once the bug is fixed.

### Step 4: Reduce the problem

Remove or comment out code until you have the smallest program that still shows the bug. This is a **minimal reproducible example**. Reducing the code separates the cause from unrelated details, and the result is what you should include when you ask a colleague or post a question online, because a short example gets a precise answer.

### Step 5: Explain the code aloud

Explain the code line by line, stating what each line actually does rather than what you intended it to do. This technique is known as **rubber duck debugging**; the listener can be a colleague or no one at all. Putting each step into words forces you to check assumptions you would otherwise skip, and the mismatch between intention and behaviour often becomes obvious.

---

## 7. Logic Errors

A **logic error** is a bug that produces a wrong result without raising an exception. It is harder to find than a crash because there is no traceback to point at the faulty line, and in data work it can silently produce incorrect reports.

![The average of 80, 90 and 70. Left: the average is calculated and printed inside the loop, so the program prints 26.67, 56.67 and 80.0, and the first two values are wrong. Right: calculated after the loop, it prints only the correct 80.0.](images/logic-error.svg)

The wrong way:

```python
# Goal: print the average of the marks
marks = [80, 90, 70]
total = 0
for mark in marks:
    total += mark
    average = total / len(marks)
    print(average)
```

Output:

```
26.666666666666668
56.666666666666664
80.0
```

The program prints three values, and the first two are wrong. The average is calculated and printed **inside** the loop, before all the marks have been added. The right way moves those two lines out of the loop body:

```python
total = 0
for mark in marks:
    total += mark
average = total / len(marks)
print(average)
```

Output:

```
80.0
```

To catch logic errors, test with small inputs whose correct result you already know. The average of 80, 90 and 70 is 80, so any other output indicates a bug. This is the same principle behind the automated tests you will write in later weeks.

---

## Common Errors

These are the most frequent Week 1 bugs.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `age = input("Age: ")` then `age + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` always returns a string | `age = int(input("Age: "))` |
| `total = 0` inside the loop | no error, wrong total | the total is reset to 0 on every iteration | assign `total = 0` before the loop |
| `if marks >= 60:` before `elif marks >= 90:` | no error, wrong branch | the first true condition wins, so the broader condition hides the narrower one | test the narrowest condition first |
| `while cmd != "q":` but the input is stored in `command` | infinite loop | the variable in the condition never changes | store the input in the variable the condition tests |
| `counts[word] = 1` inside a counting loop | no error, every count is 1 | the old count is overwritten instead of incremented | `counts[word] = counts.get(word, 0) + 1` |
| `print(scores[len(scores)])` | `IndexError: list index out of range` | the last valid index is `len(scores) - 1` | `scores[-1]` |
| `print(f"{value}")` while investigating a type problem | no error, but misleading output | `"5"` and `5` print identically | `print(f"{value!r}")` |

---

## Summary

```python
# Reading a traceback
#   1. Last line: exception type and message
#   2. File and line number: where it was raised
#   3. Source line and ^ markers: which operation failed

# SyntaxError / IndentationError -> nothing runs; fix the syntax
# Runtime exception              -> earlier lines ran; the reported line failed

# Common types: SyntaxError, IndentationError, NameError, TypeError,
#               ValueError, IndexError, KeyError, AttributeError

# Debugging method
#   1. Read the error   2. Reproduce it   3. Inspect the values
#   4. Reduce to a minimal reproducible example   5. Explain the code

print(f"DEBUG: {value!r} {type(value)}")   # print debugging with repr

# Logic errors: no traceback; test with inputs whose result you already know
```

---

## Self-Check: Week 1 Test

This test covers all of Week 1. Write your answers down first, then open the answers. Pass mark: 8 out of 10.

**1.** What does this code print?

```python
text = "3"
count = 3
print(text * count)
```

**2.** What does this code print?

```python
number = 17
if number % 2 == 0:
    print("even")
elif number > 10:
    print("big odd")
else:
    print("small odd")
```

**3.** How many times is `"hi"` printed?

```python
for i in range(2, 10, 3):
    print("hi")
```

**4.** What is the value of `nums` at the end?

```python
nums = [3, 1, 2]
nums.append(5)
nums.sort(reverse=True)
nums.pop()
```

**5.** What does this code print?

```python
a = [1, 2]
b = a
a.append(3)
print(len(b))
```

**6.** What is the value of `counts` at the end?

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
```

**7.** Which exception is raised, and why?

```python
price = float(input("Price: "))   # the user types: abc
```

**8.** What does this code print?

```python
words = "the quick brown fox".split()
print(words[-1][::-1].upper())
```

**9.** Find the bug. The program should stop when the user types `q`, but it never stops.

```python
cmd = ""
while cmd != "q":
    command = input("> ")
```

**10.** What does this code print?

```python
first = {1, 2, 3}
second = {2, 3, 4}
print(first & second, len(first | second))
```

<details>
<summary>Answers</summary>

1. `333`. Multiplying a string by an integer repeats it.
2. `big odd`. `17 % 2` is `1`, so the first condition is false. `17 > 10` is true, so the `elif` branch runs and `else` is skipped.
3. Three times. `range(2, 10, 3)` produces `2`, `5` and `8`.
4. `[5, 3, 2]`. After `append` the list is `[3, 1, 2, 5]`. Sorted in reverse it is `[5, 3, 2, 1]`. `pop()` removes the last item, `1`.
5. `3`. `b = a` binds a second name to the same list object, so a change made through `a` is visible through `b`.
6. `{'b': 1, 'a': 3, 'n': 2}`. This is the counting pattern. Keys keep the order in which they were first inserted.
7. `ValueError: could not convert string to float: 'abc'`. The type (`str`) is acceptable to `float()`, but the content is not a number.
8. `XOF`. `words[-1]` is `"fox"`, `[::-1]` reverses it to `"xof"`, and `.upper()` converts it to uppercase.
9. The input is stored in `command`, but the condition tests `cmd`. `cmd` never changes, so the loop never ends. Use the same name in both places.
10. `{2, 3} 4`. The intersection is `{2, 3}`. The union is `{1, 2, 3, 4}`, which has four items.

</details>

With 8 or more correct, you have completed Week 1. Continue with [practice.md](practice.md).

With fewer than 8, review the section for each question you missed, then retake the test.
