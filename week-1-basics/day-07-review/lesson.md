# Day 7: Review, Exceptions and Debugging

Today has almost no new code. The only new piece is `!r` in f-strings (Section 6). The day has two goals:

1. See how all six Week 1 topics fit together in one program.
2. Learn to read error messages and fix bugs step by step.

Every programmer spends a lot of time fixing bugs. A calm, step-by-step method is one of the most useful skills you can learn early.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain how the topics of Days 1 to 6 work together in one program
- Read a traceback from the bottom up and find the line that failed
- Tell a `SyntaxError` apart from an error that happens while the program runs
- Recognise the eight most common error types and their usual causes
- Fix bugs with five steps: read, reproduce, print, reduce, explain
- Find logic errors, which give wrong results without any error message
- Pass the Week 1 test

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Bug** | A mistake that makes a program stop or give wrong results | a missing `:` |
| **Exception** | What Python creates when something goes wrong while code runs; if nothing handles it, the program stops | `KeyError` |
| **Raise** | To signal an error; Python stops the current line when it raises an exception | `10 / 0` raises `ZeroDivisionError` |
| **Traceback** | The error report Python prints when an exception stops a program | `Traceback (most recent call last): ...` |
| **Error type** | The name of the exception; it tells you the kind of problem | `TypeError` |
| **Error message** | The text after the error type that describes the problem | `list index out of range` |
| **`SyntaxError`** | An error found while Python reads the code, before any line runs | a missing `)` |
| **Runtime exception** | An exception raised while the program is running, when one line executes | `ZeroDivisionError` on `10 / 0` |
| **Crash** | A program stopping because of an exception that nothing handled | any traceback |
| **Logic error** | A bug that gives a wrong result without any error message | an average worked out inside the loop |
| **Debugging** | Finding the cause of a bug and fixing it | |
| **Reproducing a bug** | Finding the exact input that makes the bug happen every time | typing `abc` at a number prompt |
| **Print debugging** | Adding temporary `print()` calls to see what variables hold | `print(f"DEBUG: {total!r}")` |
| **Conversion flag** | A marker after a value in an f-string that changes how it is shown | `!r` in `{value!r}` |
| **`repr`** | A value shown the way you would type it in code; text keeps its quotes | `'500'` versus `500` |
| **Minimal reproducible example** | The smallest piece of code that still shows the bug | three lines instead of three hundred |
| **Rubber duck debugging** | Explaining your code out loud, line by line, to spot the mistake | |
| **Attribute** | A name you reach with a dot after a value, such as a method | `upper` in `"hi".upper()` |
| **Parsing** | Python reading the whole file and checking its grammar before running anything | a `SyntaxError` is found while parsing |
| **Infinite loop** | A loop that never ends because its condition never becomes false | `while True:` with no `break` |

## Recall

Answer these questions from Days 4 to 6 before you continue.

1. What does `range(2, 10, 3)` produce?
2. What does `"chai" in {"chai": 20}` give, and what does `20 in {"chai": 20}` give?
3. Why is `total = 0` written before a loop and not inside it?

<details>
<summary>Answers</summary>

1. `2, 5, 8`. It starts at 2, goes up by 3, and stops before 10.
2. `True` and `False`. `in` on a dictionary checks the keys only.
3. Inside the loop, `total` would go back to `0` on every pass and never add up.

</details>

---

## 1. Week 1 on One Page

![Week 1 as six building blocks. Day 1: print() and variables, a name holds a value. Day 2: types, maths and input(), which gives a str. Day 3: if, elif and else, the first true branch runs. Day 4: for and while loops repeat a block. Day 5: lists and tuples, ordered and indexed from 0. Day 6: dictionaries and sets, look up values by key. Real programs combine them all.](images/week1-map.svg)

| Day | Topic | Core idea |
|---|---|---|
| 1 | `print()`, variables, f-strings | `=` gives a name to a value. An f-string puts values into text. |
| 2 | Types, maths, strings, `input()` | `input()` always gives a `str`. Convert it with `int()` or `float()`. |
| 3 | `if` / `elif` / `else` | Conditions are checked in order. Only the first true branch runs. |
| 4 | `for` and `while` loops | `for` goes through a sequence. `while` repeats until a condition changes. |
| 5 | Lists and tuples | Ordered, indexed from 0. Lists can change; tuples cannot. |
| 6 | Dictionaries and sets | A dictionary maps keys to values. A set keeps unique items. |

---

## 2. Everything in One Program

Every line below uses something from Week 1. Before you read each comment, try to name the day it comes from.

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
        total += menu[item]                                     # Day 4: running total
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

- `while True:` repeats until `break` runs. Without `break` it would be an **infinite loop**.
- `.strip().lower()` cleans the input, so `Wrap` and ` wrap ` both match the key `"wrap"`.
- `if cart:` is true when the list has items and false when it is empty.
- `total *= 0.9` turns the whole number `300` into the decimal `270.0`. `:.2f` shows it with two decimal places.

Real programs are made from these same few building blocks. You now know all of them.

---

## 3. Exceptions and Tracebacks

When Python cannot do an instruction, it **raises** an **exception**: it stops at that line and reports what went wrong. If nothing handles the exception, the whole program stops. This is a **crash**. Python then prints a **traceback**, a report of where and why. (Day 10 shows how to handle exceptions so the program keeps going.)

![shop.py runs from the top. Lines 1 to 6 run normally and line 2 prints Shop calculator. Line 7, total = price * qty, raises a TypeError, so the program stops there. Line 8, print(total), never runs.](images/crash-stops.svg)

A traceback is not a sign that you failed. It is a helpful report that tells you where to look. Here is the file `shop.py`:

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

`Shop calculator` was printed. Lines 1 to 6 ran normally. The error happened only when line 7 ran.

### Reading a traceback from the bottom up

![The traceback from shop.py. The File line shows which file and line, line 7. The next line shows the code that failed, total = price * qty. The last line, TypeError and its message, is the part to read first.](images/traceback-parts.svg)

| Part | Meaning |
|---|---|
| `TypeError` | the **error type**: the kind of problem |
| `can't multiply sequence by non-int of type 'str'` | the **error message**: what exactly went wrong |
| `line 7` | the line where the error happened |
| `total = price * qty` | the code on that line |
| `~~~~~~^~~~~` | markers pointing at the part that failed (here, `*`) |
| `in <module>` | the code was in the main file, not inside a function |
| `Traceback (most recent call last)` | the header; once you write functions, it lists each call that led to the error, newest at the bottom |

Always read the **last line first**. It often tells you enough. Here, text such as `"500"` can only be multiplied by a whole number, but `qty` is also text. The fix is to convert both values with `int()`.

### `SyntaxError` versus runtime exceptions

Python runs a file in two stages:

![Python works in two stages. A file with a syntax error, such as for i in range(3) without its colon, fails at the parsing stage with a SyntaxError, so nothing runs and there is no output. shop.py passes parsing, then runs: lines 1 to 6 run and print Shop calculator, and line 7 raises a TypeError.](images/parse-then-run.svg)

1. **Parsing.** Python reads the whole file and checks the grammar. If something is wrong, it reports a **`SyntaxError`** (or an `IndentationError`) and runs **nothing**, not even the first line.
2. **Running.** Python runs the lines one by one. A **runtime exception**, such as `TypeError` or `KeyError`, happens only when the bad line runs. Every line before it has already run.

That is why `Shop calculator` was printed above, and why a file with a syntax error prints nothing at all.

---

## 4. Common Exception Types

These eight types cover most of the errors you will see at first.

![Four runtime errors. IndexError: scores holds 90, 85 and 77 at indexes 0 to 2, so scores[3] points past the end. KeyError: user has the key "name", so user["Name"] with a capital N is not found. TypeError: "Age: " + 5 tries to add text and a number. ValueError: int("12.5") gets a string, but its content is not a whole number.](images/error-types.svg)

| Error type | Meaning | Typical cause | Example | Error message |
|---|---|---|---|---|
| `SyntaxError` | the code breaks Python's grammar | missing `:`, `)` or quote | `if age > 18` | `expected ':'` |
| `IndentationError` | the indentation is wrong | no indented line after a `:` | `if ready:` followed by a line that is not indented | `expected an indented block after 'if' statement on line 1` |
| `NameError` | the name does not exist | a typo, or using a variable before creating it | `pritn("hi")` | `name 'pritn' is not defined. Did you mean: 'print'?` |
| `TypeError` | the operation does not work on this type | joining text and a number | `"Age: " + 5` | `can only concatenate str (not "int") to str` |
| `ValueError` | the type is right, but the value is not usable | converting text that is not a whole number | `int("12.5")` | `invalid literal for int() with base 10: '12.5'` |
| `IndexError` | there is no item at that position | an index as large as the length, or larger | `[1, 2][5]` | `list index out of range` |
| `KeyError` | the key is not in the dictionary | a missing or misspelled key | `user["emial"]` | `'emial'` |
| `AttributeError` | the value has no method with that name | using a method from another type | `[1, 2].upper()` | `'list' object has no attribute 'upper'` |

An **attribute** is a name you reach with a dot, such as `upper` in `"text".upper()`. Strings have `upper`; lists do not.

Newer Python versions add hints such as `Did you mean: 'print'?`. Read them; they are usually right.

---

## 5. Practice: Identify the Error

For each snippet, name the error type and the cause before you open the answer.

**A.**

```python
age = input("Age: ")
print(age + 1)
```

<details>
<summary>Answer</summary>

`TypeError: can only concatenate str (not "int") to str`. `input()` gives text, and `+` cannot join text and a number. Fix: `int(age) + 1`.

</details>

**B.**

```python
scores = [90, 85, 77]
print(scores[3])
```

<details>
<summary>Answer</summary>

`IndexError: list index out of range`. A list of three items has indexes 0, 1 and 2 only.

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

`SyntaxError: expected ':'`. A line that starts a block (`for`, `while`, `if`, `elif`, `else`) must end with a colon. Because it is a syntax error, no line of the file runs.

</details>

---

## 6. A Five-Step Debugging Method

When code does not work, do not change things at random. Random changes can hide the first bug and add new ones. Follow these five steps instead.

![The five debugging steps from the lesson: read the error, reproduce the bug, inspect the values, reduce the problem, and explain the code aloud. If the bug is still there, start again.](images/debugging.svg)

### Step 1: Read the error

Read the last line of the traceback: the error type and message. Then go to the line number it gives. For a crash, this step alone often shows the cause.

### Step 2: Reproduce the bug

Find the exact input that makes the bug happen every time. Then you can study it, and after the fix you can test it again. A bug that happens "sometimes" usually depends on an input you have not found yet.

### Step 3: Inspect the values

Most bugs come from a variable holding a different value, or a different type, than you think. **Print debugging** means adding temporary `print()` calls to see the real values:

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

The second debug line shows the cause: one price is the text `'250'`, not the number `250`.

`!r` inside the braces is a **conversion flag**. It shows the value's **repr**: the value as you would type it in code. Text gets quotes; numbers do not.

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

Without `!r`, the text `"500"` and the number `500` look the same. With `!r`, you can see the difference. It also shows hidden spaces: `"Riya "` appears as `'Riya '`.

Start debug lines with `DEBUG:` so they are easy to find and delete after the fix.

### Step 4: Reduce the problem

Remove or comment out code until you have the smallest piece that still shows the bug. This is a **minimal reproducible example**. It separates the cause from everything else. It is also what to share when you ask someone for help, because a short example gets a clear answer.

### Step 5: Explain the code aloud

Explain your code out loud, line by line, to anyone, or even to an object on your desk. This is called **rubber duck debugging**. Saying what each line really does, not what you meant it to do, often shows you the mistake.

---

## 7. Logic Errors

A **logic error** gives a wrong result without any error message. It is harder to find than a crash, because there is no traceback to start from.

![The average of 80, 90 and 70. Left: the average is printed inside the loop, so it prints 26.67, 56.67 and 80.0, and the first two are wrong. Right: printed after the loop, it prints only the correct 80.0.](images/logic-error.svg)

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

It prints three values, and the first two are wrong. The average is worked out and printed **inside** the loop, before all marks are added. The right way moves those two lines out of the loop:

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

To catch logic errors, test with small inputs where you already know the answer. You know the average of 80, 90 and 70 is 80, so any other result means a bug.

---

## Common Errors

These are the most common Week 1 bugs.

| Code | Error | Cause | Fix |
|---|---|---|---|
| `age = input("Age: ")` then `age + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` always gives text | `age = int(input("Age: "))` |
| `total = 0` inside the loop | no error, wrong total | the total goes back to 0 on every pass | write `total = 0` before the loop |
| `if marks >= 60:` before `elif marks >= 90:` | no error, wrong branch | the first true condition wins, so the wider one hides the narrower one | check the narrowest condition first |
| `while cmd != "q":` but the input is saved in `command` | infinite loop | the variable in the condition never changes | save the input in the variable the condition checks |
| `counts[word] = 1` inside a counting loop | no error, every count is 1 | the old count is replaced, not increased | `counts[word] = counts.get(word, 0) + 1` |
| `print(scores[len(scores)])` | `IndexError: list index out of range` | the last index is `len(scores) - 1` | `scores[-1]` |
| `print(f"{value}")` while looking for a type problem | no error, but confusing output | `"5"` and `5` look the same | `print(f"{value!r}")` |

---

## Summary

```python
# Reading a traceback
#   1. Last line: error type and message
#   2. File and line number: where it happened
#   3. Code line and ^ markers: which part failed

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

This test covers all of Week 1. Write your answers on paper first, then open the answers. Pass mark: 8 out of 10.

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

1. `333`. Multiplying text by a whole number repeats the text.
2. `big odd`. `17 % 2` is `1`, so the first condition is false. `17 > 10` is true, so the `elif` branch runs and `else` is skipped.
3. Three times. `range(2, 10, 3)` gives `2`, `5` and `8`.
4. `[5, 3, 2]`. After `append` the list is `[3, 1, 2, 5]`. Sorted in reverse it is `[5, 3, 2, 1]`. `pop()` removes the last item, `1`.
5. `3`. `b = a` gives the same list a second name, so a change made through `a` is also seen through `b`.
6. `{'b': 1, 'a': 3, 'n': 2}`. This is the counting pattern. Keys appear in the order they were first added.
7. `ValueError: could not convert string to float: 'abc'`. The type (text) is fine, but the text is not a number.
8. `XOF`. `words[-1]` is `"fox"`, `[::-1]` reverses it to `"xof"`, and `.upper()` makes it uppercase.
9. The input is saved in `command`, but the condition checks `cmd`. `cmd` never changes, so the loop never ends. Use the same name in both places.
10. `{2, 3} 4`. The items in both sets are `{2, 3}`. All items together are `{1, 2, 3, 4}`, which is four items.

</details>

With 8 or more correct, you have completed Week 1. Continue with [practice.md](practice.md).

With fewer than 8, go back to the section for each question you missed, then try again.
