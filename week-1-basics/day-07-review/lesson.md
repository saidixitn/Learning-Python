# Day 7: Review, Exceptions and Debugging

This lesson introduces almost no new syntax (only the `!r` marker for f-strings in Section 6). It has two goals. The first is to connect everything from Week 1 into a single picture, using one program that combines all six topics. The second is to learn how to read error messages and how to find and fix bugs methodically. Professional developers spend a large share of their working time debugging, so a calm, systematic method is one of the most valuable skills you can build early.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain how the topics of Days 1 to 6 combine in a complete program
- Read a traceback from the bottom up and locate the failing line
- Distinguish a `SyntaxError` from an exception raised while the program runs
- Recognise the eight most common exception types and their usual causes
- Debug a program with a five-step method: read, reproduce, print, reduce, explain
- Find logic errors that produce wrong results without any error message
- Pass the Week 1 test

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Bug** | A mistake in a program that makes it crash or behave incorrectly | a missing `:` |
| **Exception** | An object Python creates, or raises, when something goes wrong while code runs; if nothing handles it, the program stops | `KeyError` |
| **Raise** | To signal an error by creating an exception; Python stops the current line when it does this | `10 / 0` raises `ZeroDivisionError` |
| **Traceback** | The report Python prints when an exception stops a program; it shows where the error happened and why | `Traceback (most recent call last): ...` |
| **Error type** | The name of the exception, which tells you the category of the problem | `TypeError` |
| **Error message** | The text after the error type that describes the specific problem | `list index out of range` |
| **`SyntaxError`** | An error found while Python reads the code, before any line runs | a missing `)` |
| **Runtime exception** | An exception raised while the program is running, when a specific line executes | `ZeroDivisionError` on `10 / 0` |
| **Crash** | A program stopping because of an unhandled exception | any traceback |
| **Logic error** | A bug that produces a wrong result without raising any exception | an average computed inside the loop |
| **Debugging** | The process of finding the cause of a bug and fixing it | |
| **Reproducing a bug** | Finding the exact input or steps that make the bug happen every time | typing `abc` at a number prompt |
| **Print debugging** | Adding temporary `print()` calls to inspect variable values while the program runs | `print(f"DEBUG: {total!r}")` |
| **Conversion flag** | A marker after an expression in an f-string that changes how the value is converted to text | `!r` in `{value!r}` |
| **`repr`** | The unambiguous representation of an object, as you would type it in code; `!r` in an f-string shows it | `'500'` versus `500` |
| **Minimal reproducible example** | The smallest piece of code that still shows the bug | three lines instead of three hundred |
| **Rubber duck debugging** | Explaining your code aloud, line by line, to find the flaw in your own reasoning | |
| **Attribute** | A name attached to an object and accessed with a dot, such as a method | `upper` in `"hi".upper()` |
| **Parsing** | The stage in which Python reads the whole file and checks its grammar before running anything | a `SyntaxError` is found while parsing |
| **Infinite loop** | A loop whose condition never becomes false, so it never ends | `while True:` with no `break` |

## Recall

Answer these questions from Days 4 to 6 before you continue.

1. What does `range(2, 10, 3)` produce?
2. What does `"chai" in {"chai": 20}` evaluate to, and what does `20 in {"chai": 20}` evaluate to?
3. Why is `total = 0` placed before a loop rather than inside it?

<details>
<summary>Answers</summary>

1. `2, 5, 8`. It starts at 2, steps by 3, and stops before 10.
2. `True` and `False`. A membership test on a dictionary checks keys only.
3. Inside the loop, `total` would be reset to `0` on every iteration and would never accumulate.

</details>

---

## 1. Week 1 on One Page

![Week 1 as six building blocks. Day 1: print() and variables, a name holds a value. Day 2: types, maths and input(), which gives a str. Day 3: if, elif and else, the first true branch runs. Day 4: for and while loops repeat a block. Day 5: lists and tuples, ordered and indexed from 0. Day 6: dictionaries and sets, look up values by key. Real programs combine them all.](images/week1-map.svg)

| Day | Topic | Core idea |
|---|---|---|
| 1 | `print()`, variables, f-strings | Assignment binds a name to a value. An f-string inserts values into text. |
| 2 | Types, arithmetic, strings, `input()` | `input()` always returns a `str`; convert it with `int()` or `float()`. |
| 3 | `if` / `elif` / `else` | Conditions are checked in order. The first true branch runs; the rest are skipped. |
| 4 | `for` and `while` loops | Use `for` to iterate over a known sequence, and `while` to repeat until a condition changes. |
| 5 | Lists and tuples | Ordered sequences, indexed from 0. Lists are mutable; tuples are immutable. |
| 6 | Dictionaries and sets | A dictionary maps keys to values. A set stores unique items. |

---

## 2. Everything in One Program

Read this program slowly. Every line uses something from Week 1. For each line, name the day it comes from before reading the comment.

![The food ordering app as a flowchart. Inside while True (Day 4) it prints the menu, reads choice with input().strip().lower() (Day 2) and checks choice == "done" (Day 3). If not done and choice is in menu (Day 6), it runs cart.append(choice) (Day 5) and loops again. When done, break leaves the loop: if cart (Day 3), it adds up total (Day 4), applies total *= 0.9 when total >= 300 (Day 2) and prints the total. In the sample run the user adds wrap twice, so total 300 becomes 270.0 and the app prints 2 items. Total: Rs. 270.00.](images/food-app-flow.svg)

```python
# Mini food ordering app: all of Week 1 in one program
menu = {"burger": 120, "fries": 80, "coke": 40, "wrap": 150}   # Day 6: dict
cart = []                                                       # Day 5: list

print("Welcome to the food counter.")                           # Day 1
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
        total += menu[item]                                     # Day 4: accumulator
    if total >= 300:
        total *= 0.9                                            # Day 2: arithmetic
        print("10% discount applied to orders of Rs. 300 or more.")
    print(f"{len(cart)} items. Total: Rs. {total:.2f}")
else:
    print("Your cart is empty. Goodbye.")
```

Sample run (the user types `wrap`, then `Wrap`, then `done`):

```
Welcome to the food counter.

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

- `while True:` creates a loop that runs until `break` executes. Without the `break`, it would be an **infinite loop**.
- `.strip().lower()` normalises the input, so `Wrap` and ` wrap ` both match the key `"wrap"`.
- `if cart:` relies on truthiness: an empty list is treated as false, and a non-empty list as true.
- `total *= 0.9` turns the integer `300` into the float `270.0`, which is why the output uses `:.2f`.

Real programs are not built from special tricks. They are built from these same few building blocks, combined carefully. You now know all of them.

---

## 3. Exceptions and Tracebacks

When Python cannot carry out an instruction, it **raises** an exception: it signals the error and stops running the current line. An **exception** is an object that describes what went wrong. If nothing in the program handles the exception, the program stops. This is called a **crash**, and Python prints a **traceback**: a report of where the error happened and why. (Handling exceptions so the program does not stop is the topic of Day 10.)

![shop.py runs from the top. Lines 1 to 6 run normally and line 2 prints Shop calculator. Line 7, total = price * qty, raises a TypeError, so the program stops there. Line 8, print(total), never runs.](images/crash-stops.svg)

A traceback is not a failure on your part. It is a detailed bug report that Python writes for you. Here is a real one. The file `shop.py` contains:

```python
# Simple shop calculator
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

Notice that `Shop calculator` was printed. Lines 1 to 6 ran normally; the exception was raised only when line 7 executed.

### Reading a traceback from the bottom up

![The traceback from shop.py. The File line shows which file and line, line 7. The next line shows the code that failed, total = price * qty. The last line, TypeError and its message, is the part to read first.](images/traceback-parts.svg)

| Part | Meaning |
|---|---|
| `TypeError` | the **error type**: the category of the problem |
| `can't multiply sequence by non-int of type 'str'` | the **error message**: the specific problem |
| `line 7` | the line number where the exception was raised |
| `total = price * qty` | the source code of that line |
| `~~~~~~^~~~~` | markers that point at the exact operation that failed (here, `*`) |
| `in <module>` | the code was at the top level of the file, not inside a function |
| `Traceback (most recent call last)` | the header; once you use functions, the traceback lists every call that led to the error, with the most recent call at the bottom |

Always read the **last line first**. It contains the error type and message, and it is often enough to identify the problem. Here, a sequence (the string `"500"`) can only be multiplied by an integer, but `qty` is also a string. The fix is to convert both values with `int()`.

### `SyntaxError` versus runtime exceptions

Python processes a script in two stages:

![Python works in two stages. A file with a syntax error, such as for i in range(3) without its colon, fails at the parsing stage with a SyntaxError, so nothing runs and there is no output. shop.py passes parsing, then runs: lines 1 to 6 run and print Shop calculator, and line 7 raises a TypeError.](images/parse-then-run.svg)

1. **Parsing.** Python reads the whole file and checks that it follows the language's grammar. If it does not, Python reports a **`SyntaxError`** (or its subtype `IndentationError`) and runs **nothing**, not even the first line.
2. **Execution.** Python runs the statements one by one. A **runtime exception**, such as `TypeError` or `KeyError`, is raised only when the faulty line actually executes. Every line before it has already run.

This explains why `Shop calculator` appeared in the output above, and why a program with a syntax error produces no output at all.

---

## 4. Common Exception Types

These eight types account for most of the errors you will see in your first months.

![Four runtime errors. IndexError: scores holds 90, 85 and 77 at indexes 0 to 2, so scores[3] points past the end. KeyError: user has the key "name", so user["Name"] with a capital N is not found. TypeError: "Age: " + 5 tries to add text and a number. ValueError: int("12.5") gets a string, but its content is not a whole number.](images/error-types.svg)

| Error type | Meaning | Typical cause | Example | Error message |
|---|---|---|---|---|
| `SyntaxError` | the code breaks Python's grammar | missing `:`, `)` or quote | `if x > 5` | `expected ':'` |
| `IndentationError` | the indentation is wrong | no indented block after a `:` | `if x:` followed by an unindented line | `expected an indented block after 'if' statement on line 2` |
| `NameError` | the name has not been defined | a typo, or using a variable before assigning it | `pritn("hi")` | `name 'pritn' is not defined. Did you mean: 'print'?` |
| `TypeError` | the operation does not support this type | combining a string with a number | `"Age: " + 5` | `can only concatenate str (not "int") to str` |
| `ValueError` | the type is right, but the value is not acceptable | converting text that is not a number | `int("12.5")` | `invalid literal for int() with base 10: '12.5'` |
| `IndexError` | no item exists at that position | an index equal to or larger than the length | `[1, 2][5]` | `list index out of range` |
| `KeyError` | the key does not exist in the dictionary | a missing or misspelled key | `d["emial"]` | `'emial'` |
| `AttributeError` | the object has no attribute or method with that name | calling a method of another type | `[1, 2].upper()` | `'list' object has no attribute 'upper'` |

An **attribute** is a name attached to an object and accessed with a dot, such as the method `upper` in `"text".upper()`. Strings have an `upper` method; lists do not.

Recent Python versions add suggestions to some messages, such as `Did you mean: 'print'?`. Read them; they are usually correct.

---

## 5. Practice: Identify the Error

For each snippet, decide the error type and the cause before opening the answer.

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

`IndexError: list index out of range`. A list of three items has the indexes 0, 1 and 2 only.

</details>

**C.**

```python
user = {"name": "Riya"}
print(user["Name"])
```

<details>
<summary>Answer</summary>

`KeyError: 'Name'`. Keys are case-sensitive: `"Name"` and `"name"` are different keys.

</details>

**D.**

```python
for i in range(3)
    print(i)
```

<details>
<summary>Answer</summary>

`SyntaxError: expected ':'`. Every line that opens a block (`for`, `while`, `if`, `elif`, `else`) must end with a colon. Because this is a syntax error, no line of the file runs.

</details>

---

## 6. A Five-Step Debugging Method

![The five debugging steps from the lesson: read the error, reproduce the bug, inspect the values, reduce the problem, and explain the code aloud. If the bug is still there, start again.](images/debugging.svg)

**Debugging** is the process of finding the cause of a bug and fixing it. When code does not work, do not change things at random. Random changes can hide the original bug and introduce new ones. Follow these steps instead.

### Step 1: Read the error

Start with the last line of the traceback: the error type and message. Then go to the line number it reports. For crashes, this step alone often reveals the cause.

### Step 2: Reproduce the bug

**Reproducing a bug** means finding the exact input or sequence of steps that makes it happen every time. A bug you can trigger on demand can be studied and, after the fix, re-tested. A bug that appears "sometimes" usually depends on an input you have not yet identified.

### Step 3: Inspect the values

The most common cause of a bug is a variable that holds a different value, or a different type, than you assume. **Print debugging** means adding temporary `print()` calls to see the actual values while the program runs:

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

The second debug line shows the cause immediately: one price is the string `'250'`, not the integer `250`.

The `!r` inside the braces is a **conversion flag**. It tells the f-string to display the value's **repr**: its unambiguous representation, written the way you would type it in code. Strings are shown with quotes, numbers without:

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

Without `!r`, the string `"500"` and the integer `500` look identical. With `!r`, the difference is visible. The repr also reveals hidden whitespace: `"Riya "` is displayed as `'Riya '`, with the trailing space inside the quotes.

Prefix debug lines with `DEBUG:` so you can find and remove them easily once the bug is fixed.

### Step 4: Reduce the problem

Remove or comment out code until you have the smallest piece that still shows the bug. This is called a **minimal reproducible example**. It separates the cause from everything unrelated. It is also what you include when you ask for help, whether from a colleague, a forum or an AI assistant: a short example that reproduces the bug gets a precise answer.

### Step 5: Explain the code aloud

**Rubber duck debugging** means explaining your code, line by line, out loud, to any listener, even an object such as a rubber duck on your desk. Explaining forces you to state what each line actually does instead of what you intended it to do. The gap between the two is usually where the bug is. The technique is widely used by professional engineers.

---

## 7. Logic Errors

A **logic error** produces a wrong result without raising any exception. It is harder to find than a crash, because Python gives you no traceback to start from.

![The average of 80, 90 and 70. Left: the average is printed inside the loop, so it prints 26.67, 56.67 and 80.0, and the first two are wrong. Right: printed after the loop, it prints only the correct 80.0.](images/logic-error.svg)

```python
# Goal: print the average of the marks
marks = [80, 90, 70]
total = 0
for m in marks:
    total += m
    average = total / len(marks)
    print(average)
```

Output:

```
26.666666666666668
56.666666666666664
80.0
```

The program prints three values, and the first two are wrong. The cause is indentation: the average is calculated and printed **inside** the loop, before all marks have been added. The fix is to move those two lines out of the loop:

```python
total = 0
for m in marks:
    total += m
average = total / len(marks)
print(average)
```

Output:

```
80.0
```

To catch logic errors, test with small inputs for which you already know the correct answer. If you know the average of 80, 90 and 70 is 80, any other output reveals a bug immediately.

---

## Common Errors

These are the Week 1 bugs that beginners make most often.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `age = input("Age: ")` then `age + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` always returns a string | `age = int(input("Age: "))` |
| `total = 0` inside the loop | no error, wrong total | the accumulator is reset on every iteration | assign `total = 0` before the loop |
| `if marks >= 60:` before `elif marks >= 90:` | no error, wrong branch | the first true condition wins, so the broader condition hides the narrower one | check the most specific condition first |
| `while cmd != "q":` but the input is stored in `command` | infinite loop | the variable in the condition never changes | assign the input to the same variable the condition checks |
| `counts[word] = 1` inside a counting loop | no error, every count is 1 | the old count is overwritten instead of increased | `counts[word] = counts.get(word, 0) + 1` |
| `print(scores[len(scores)])` | `IndexError: list index out of range` | the last index is `len(scores) - 1` | `scores[-1]` |
| `print(f"{value}")` while debugging a type problem | no error, but misleading output | `"5"` and `5` look identical | `print(f"{value!r}")` |

---

## Summary

```python
# Reading a traceback
#   1. Last line: error type and message
#   2. File and line number: where it happened
#   3. Source line and ^ markers: which operation failed

# SyntaxError / IndentationError -> nothing runs; fix the grammar
# Runtime exception              -> earlier lines ran; the reported line failed

# Common types: SyntaxError, IndentationError, NameError, TypeError,
#               ValueError, IndexError, KeyError, AttributeError

# Debugging method
#   1. Read the error   2. Reproduce it   3. Print the values
#   4. Reduce to a minimal reproducible example   5. Explain it aloud

print(f"DEBUG: {value!r} {type(value)}")   # print debugging with repr

# Logic errors: no traceback; test with inputs whose answer you already know
```

---

## Self-Check: Week 1 Test

This test covers all of Week 1. Write your answers on paper before opening the answers. Pass mark: 8 out of 10.

**1.** What does this code print?

```python
x = "3"
y = 3
print(x * y)
```

**2.** What does this code print?

```python
n = 17
if n % 2 == 0:
    print("even")
elif n > 10:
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

**6.** What is the value of `d` at the end?

```python
d = {}
for ch in "banana":
    d[ch] = d.get(ch, 0) + 1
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
s = {1, 2, 3}
t = {2, 3, 4}
print(s & t, len(s | t))
```

<details>
<summary>Answers</summary>

1. `333`. Multiplying a string by an integer repeats the string.
2. `big odd`. `17 % 2` is `1`, so the first condition is false; `17 > 10` is true, so the `elif` branch runs and the `else` is skipped.
3. Three times. `range(2, 10, 3)` produces `2`, `5` and `8`.
4. `[5, 3, 2]`. After `append`, the list is `[3, 1, 2, 5]`; after sorting in reverse it is `[5, 3, 2, 1]`; `pop()` removes the last item, `1`.
5. `3`. `b = a` binds a second name to the same list, so the change made through `a` is visible through `b`.
6. `{'b': 1, 'a': 3, 'n': 2}`. The counting pattern; keys appear in the order they were first added.
7. `ValueError: could not convert string to float: 'abc'`. The argument is a string, which is the right type, but its value is not a number.
8. `XOF`. `words[-1]` is `"fox"`, `[::-1]` reverses it to `"xof"`, and `.upper()` converts it to uppercase.
9. The input is assigned to `command`, but the loop condition checks `cmd`. `cmd` never changes, so the condition is always true and the loop is infinite. Use the same variable name in both places.
10. `{2, 3} 4`. The intersection is `{2, 3}`; the union is `{1, 2, 3, 4}`, which has four items.

</details>

With 8 or more correct answers, you have completed Week 1. Continue with [practice.md](practice.md).

With fewer than 8, return to the lesson for each question you missed and redo that section before continuing.
