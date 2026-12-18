# Day 4: Loops

This lesson covers how to make Python repeat a block of code. You will learn the `for` loop, the `range()` function, the `while` loop, the `break` and `continue` statements, the `for-else` construct, and nested loops. You will also learn two patterns that appear in almost every program: the accumulator and the counter. Repetition is what lets a short program process a thousand orders, a million rows of data, or every example in an AI training set.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a loop, an iteration and an iterable are
- Write `for` loops over `range()` and over strings
- Use `range()` with a start, stop and step value
- Write `while` loops and recognise and stop an infinite loop
- Use the accumulator and counter patterns to total and count values
- Control a loop with `break`, `continue` and `for-else`
- Build a menu loop with `while True` and `break`
- Write nested loops and align output with format width specifiers

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Loop** | A statement that runs a block of code repeatedly | `for`, `while` |
| **Iteration** | One single pass through the loop body | the third time the body runs |
| **Iterate** | To go through items one at a time | iterate over a string |
| **Loop body** | The indented block that runs on each iteration | the lines under `for ...:` |
| **for loop** | A loop that runs its body once for each item of an iterable | `for ch in "abc":` |
| **Loop variable** | The name that receives the current item on each iteration | `ch` in `for ch in "abc":` |
| **Iterable** | Any object that can give its items one at a time | a string, a `range`, a list |
| **range()** | A built-in function that produces a sequence of integers | `range(1, 6)` gives 1 to 5 |
| **Start / stop / step** | The three arguments of `range()`: first value, end limit (excluded), gap between values | `range(0, 20, 5)` |
| **Exclusive stop** | The stop value is never included in the result | `range(5)` ends at 4 |
| **while loop** | A loop that repeats as long as its condition is `True` | `while count <= 3:` |
| **Loop condition** | The Boolean expression a `while` loop checks before every iteration | `count <= 3` |
| **Infinite loop** | A loop whose condition never becomes `False`, so it never ends | `while True:` with no `break` |
| **KeyboardInterrupt** | The exception raised when you press `Ctrl + C` to stop a running program | stopping a stuck loop |
| **Accumulator pattern** | Start a variable before the loop and add to it on each iteration | `total += price` |
| **Counter pattern** | Start a variable at 0 and add 1 each time a condition is met | `count += 1` |
| **break** | A statement that exits the loop immediately | stop after finding a match |
| **continue** | A statement that skips the rest of the current iteration and moves to the next | skip invalid items |
| **for-else** | An `else` block after a loop that runs only if the loop ended without `break` | "not found" message |
| **Sentinel value** | A special input that signals the loop to stop | typing `quit` |
| **Nested loop** | A loop placed inside the body of another loop | rows and columns of a table |
| **Format width specifier** | A number after `:` in an f-string that sets the minimum width of the output | `{x:3}`, `{x:>9,}` |
| **Compound growth** | Growth in which each period's interest is added to the balance, so later interest is also earned on earlier interest | a monthly SIP |

## Recall

Answer these questions from Day 3 before you continue.

1. What is the difference between `=` and `==`?
2. What does `print(10 > 5 and 3 > 7)` display?
3. Why is `if answer == "yes" or "y":` incorrect, and how do you fix it?

<details>
<summary>Answers</summary>

1. `=` is the assignment operator; it binds a name to a value. `==` is the equality operator; it compares two values and returns `True` or `False`.
2. `False`. The `and` operator returns `True` only when both operands are `True`, and `3 > 7` is `False`.
3. The right operand `"y"` is a non-empty string, which is always truthy, so the condition is always `True`. Write the comparison in full: `if answer == "yes" or answer == "y":`.

</details>

---

## 1. What a Loop Is

So far, every statement in your scripts has run exactly once, from top to bottom. A **loop** is a statement that runs a block of code repeatedly. You write the instructions once, and Python repeats them as many times as needed.

![A loop flowchart. Python checks whether there are items left. If yes it runs the loop body and comes back to check again. If no, it leaves the loop and continues.](images/loop-flow.svg)

Each single pass through the loop is called an **iteration**. To **iterate** over a collection means to go through its items one at a time.

Loops appear in nearly every real application:

- A music app plays each song in a playlist, one after another.
- A banking app asks for the PIN until the correct one is entered.
- A payroll system calculates the salary of every employee in a file.
- A machine learning model processes its training data in many repeated passes.

Python has two kinds of loop:

| Loop | Use it when | Example |
|---|---|---|
| `for` | you know the items or the number of repetitions in advance | send a message to 500 contacts |
| `while` | you repeat until a condition changes, and you do not know when that will happen | ask for the PIN until it is correct |

---

## 2. The `for` Loop and `range()`

A **for loop** runs its body once for each item produced by an iterable. The simplest source of items is the built-in function **`range()`**, which produces a sequence of integers.

![for i in range(5) runs the body 5 times. On pass 1 i is 0 and it prints Hello 0. Then i is 1, 2, 3 and 4, printing Hello 1 to Hello 4. After 4, range(5) has no values left and the loop ends.](images/for-range-trace.svg)

```python
for i in range(5):
    print("Hello", i)
```

Output:

```
Hello 0
Hello 1
Hello 2
Hello 3
Hello 4
```

How it works:

| Part | Name | Meaning |
|---|---|---|
| `for` | keyword | starts the loop |
| `i` | **loop variable** | receives the next value on each iteration |
| `in` | keyword | separates the loop variable from the iterable |
| `range(5)` | iterable | produces `0, 1, 2, 3, 4` |
| `:` | colon | marks the start of the loop body |
| indented lines | **loop body** | the block that runs on every iteration |

On the first iteration `i` is `0`, on the second `i` is `1`, and so on. When `range(5)` has no more values, the loop ends and Python continues with the first statement after the loop body.

### Start, stop and step

`range()` accepts up to three arguments: `range(start, stop, step)`.

![Number boxes 0 to 6. range(1, 6) starts at 1 and stops before 6, so it gives 1, 2, 3, 4 and 5. The stop value 6 is not included.](images/range-stop.svg)

- **start** is the first value. It defaults to `0`.
- **stop** is the limit. It is **exclusive**: the sequence ends before reaching it.
- **step** is the gap between values. It defaults to `1`. A negative step counts down.

| Code | Values produced | Read it as |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | five values, starting at 0 |
| `range(1, 6)` | 1 2 3 4 5 | from 1, stop before 6 |
| `range(0, 20, 5)` | 0 5 10 15 | from 0, in steps of 5 |
| `range(10, 0, -1)` | 10 9 8 7 6 5 4 3 2 1 | count down from 10, stop before 0 |

The exclusive stop is a rule you will see throughout Python, including in list slicing tomorrow. A useful way to remember it: `range(1, 6)` contains `6 - 1 = 5` values.

`range()` returns a `range` object, not a list. It produces each number only when the loop asks for it, which saves memory. To see all the values at once, convert it to a list with `list()`: `print(list(range(1, 6)))` displays `[1, 2, 3, 4, 5]`. A list is an ordered collection of values written in square brackets; you will study lists tomorrow.

### Example: a countdown

```python
for second in range(5, 0, -1):
    print(f"{second}...")
print("Liftoff")
```

Output:

```
5...
4...
3...
2...
1...
Liftoff
```

The final `print()` is not indented, so it is outside the loop body. It runs once, after the loop has finished.

---

## 3. Iterating Over a String

An **iterable** is any object that can give its items one at a time. A `range` is an iterable, and so is a string: it gives its characters in order.

```python
for letter in "PYTHON":
    print(letter)
```

Output:

```
P
Y
T
H
O
N
```

### Example: counting vowels

![The loop goes through programming one character at a time. The vowels o, a and i are in aeiou, so vowel_count goes up by 1 at each of them: 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3. The program prints 'programming' has 3 vowels.](images/vowel-count-trace.svg)

```python
word = "programming"
vowel_count = 0

for character in word:
    if character in "aeiou":
        vowel_count += 1

print(f"'{word}' has {vowel_count} vowels")
```

Output:

```
'programming' has 3 vowels
```

`character in "aeiou"` uses the **membership operator** `in`, which you met on Day 2. It returns `True` if the character appears in the string `"aeiou"`. Notice that `in` has two roles: in a `for` statement it separates the loop variable from the iterable, and in an expression it tests membership.

Tomorrow you will iterate over lists, such as playlists, shopping carts and exam scores. The `for` loop works in exactly the same way.

---

## 4. The Accumulator and Counter Patterns

Two loop patterns appear in almost every program. Learn them well.

### The accumulator pattern

The **accumulator pattern** builds up a result across iterations. It has three steps:

![The accumulator pattern in three steps: set total = 0 before the loop, run total += number inside the loop 100 times, then print(total) after the loop, which shows 5050.](images/accumulator.svg)

1. Create the variable **before** the loop, with a starting value.
2. Update it **inside** the loop.
3. Use the result **after** the loop.

```python
total = 0                       # 1. initialise before the loop

for number in range(1, 101):
    total += number             # 2. update inside the loop

print(total)                    # 3. use after the loop
```

Output:

```
5050
```

`total += number` is the augmented assignment you learned on Day 2. It means `total = total + number`.

### The counter pattern

The **counter pattern** is a special case of the accumulator: the variable starts at `0` and increases by `1` each time a condition is met.

```python
# How many numbers from 1 to 50 are divisible by 7?
count = 0

for number in range(1, 51):
    if number % 7 == 0:
        count += 1

print(count)
```

Output:

```
7
```

### Real-world example: a bill total

A shop's billing software uses the accumulator pattern to add up the price of every item scanned, and the counter pattern to count how many items qualify for a discount. The structure is identical to the examples above; only the data changes.

A common mistake is to place `total = 0` inside the loop. The variable is then reset to `0` on every iteration, and after the loop it holds only the last value added.

---

## 5. The `while` Loop

A **while loop** repeats its body as long as its **loop condition** is `True`. The condition is a Boolean expression that Python evaluates before every iteration.

![The while loop checks count <= 3 before every pass. For count 1, 2 and 3 the check is True and it prints Round 1 to Round 3. When count is 4 the check is False, the loop ends and Done is printed.](images/while-check.svg)

```python
count = 1

while count <= 3:
    print(f"Round {count}")
    count += 1

print("Done")
```

Output:

```
Round 1
Round 2
Round 3
Done
```

How it works:

1. Python evaluates the condition `count <= 3`.
2. If it is `True`, Python runs the loop body, then returns to step 1.
3. If it is `False`, Python skips the body and continues after the loop.

On the fourth check, `count` is `4`, the condition is `False`, and the loop ends.

### Real-world example: PIN entry

A `while` loop is the right choice when you cannot know in advance how many iterations are needed. Here the loop repeats until the user enters the correct PIN.

![The PIN loop with correct_pin "4321" and the sample run. The user types 1111: 1111 != 4321 is True, so it asks again. 2222: True, so it asks again. 4321: the check is False, so the loop ends and Unlocked prints.](images/pin-while-trace.svg)

```python
correct_pin = "4321"
pin = input("Enter PIN: ")

while pin != correct_pin:
    print("Incorrect PIN. Try again.")
    pin = input("Enter PIN: ")

print("Unlocked")
```

Sample run:

```
Enter PIN: 1111
Incorrect PIN. Try again.
Enter PIN: 2222
Incorrect PIN. Try again.
Enter PIN: 4321
Unlocked
```

The PIN is stored as a string because `input()` always returns a string.

### The infinite loop

An **infinite loop** is a loop whose condition never becomes `False`. Do not run the following code; it is shown only to illustrate the mistake.

![An infinite loop. count starts at 1. The check count <= 3 is True, so the body prints count. The body has no count += 1, so count stays 1 and the check is True every time. The way out of the loop is never reached. Press Ctrl + C to stop it.](images/infinite-loop.svg)

```python
count = 1
while count <= 3:
    print(count)
    # count is never updated, so count <= 3 is always True
```

This prints `1` forever. If a program gets stuck like this, press **`Ctrl + C`** in the terminal. Python stops the program by raising a **KeyboardInterrupt** exception. Python then prints a short error report (called a traceback, covered on Day 7) that ends with the line `KeyboardInterrupt`. This is expected and harmless.

Rule: every `while` loop body must contain something that can eventually make the condition `False`, or a `break` statement (Section 6).

---

## 6. `break` and `continue`

Two statements let you change the normal flow of a loop:

![Top, continue: the loop over 1 to 10 skips 3, 6 and 9, so it prints 1 2 4 5 7 8 10. Bottom, break: the search checks 101, 102 and 103, finds that 104 divides by 13, prints Found: 104 and stops, so 105 to 199 are never checked.](images/break-continue.svg)

| Statement | Effect | Real-world example |
|---|---|---|
| `break` | exits the loop immediately; no further iterations run | stop searching once the item is found |
| `continue` | skips the rest of the current iteration and moves to the next one | skip cancelled orders in a report |

### `break`

```python
# Find the first number after 100 that is divisible by 13
for number in range(101, 200):
    if number % 13 == 0:
        print(f"Found: {number}")
        break
```

Output:

```
Found: 104
```

Without `break`, the loop would continue to `199` and print every multiple of 13. `break` stops the search as soon as the answer is known, which also saves work.

### `continue`

```python
# Print 1 to 10, skipping multiples of 3
for number in range(1, 11):
    if number % 3 == 0:
        continue
    print(number, end=" ")
```

Output:

```
1 2 4 5 7 8 10
```

When `number` is `3`, `6` or `9`, `continue` sends Python straight back to the top of the loop, so the `print()` call is skipped for those values.

---

## 7. `while True` with `break`: The Menu Loop

`while True:` creates a loop whose condition is always `True`. On its own it would be an infinite loop. Combined with `break`, it becomes one of the most common structures in Python: a loop that keeps running until a specific input tells it to stop.

![The menu loop. while True: repeats forever. Each pass reads command with input().strip().lower(). If command == "quit" is True, it prints Goodbye and break leaves the loop. Otherwise it prints You typed: and the command, then goes back to the top. In the sample run, hello is echoed, and QUIT becomes quit, which ends the loop.](images/menu-loop.svg)

That stopping input is called a **sentinel value**. In the example below, the sentinel is the word `quit`.

```python
while True:
    command = input("Command (or 'quit'): ").strip().lower()
    if command == "quit":
        print("Goodbye")
        break
    print(f"You typed: {command}")
```

Sample run:

```
Command (or 'quit'): hello
You typed: hello
Command (or 'quit'): QUIT
Goodbye
```

`.strip().lower()` removes surrounding spaces and converts the text to lowercase, so `QUIT`, `Quit` and ` quit ` are all recognised. This is method chaining, from Day 2: each method is called on the result of the previous one.

You will use this structure for most of the projects in this course: a menu is shown, the user picks an option, and the loop repeats until the user chooses to exit.

---

## 8. The `for-else` Construct

A `for` loop (and a `while` loop) can have an `else` block. The `else` block runs only if the loop finished normally, meaning it was **not** ended by `break`. This construct is called **for-else**.

![Two runs of the PIN loop. Left: all three attempts are wrong, the loop ends normally and the else block runs: card blocked. Right: attempt 2 is right, break ends the loop and the else block is skipped.](images/for-else.svg)

### Real-world example: three PIN attempts

An ATM gives three attempts. If all three fail, the card is blocked.

```python
correct_pin = "4321"

for attempt in range(1, 4):
    pin = input(f"Attempt {attempt}/3 - PIN: ")
    if pin == correct_pin:
        print("Unlocked")
        break
    print("Incorrect PIN")
else:
    print("Card blocked. Please contact your bank.")
```

Sample run with three wrong entries:

```
Attempt 1/3 - PIN: 1111
Incorrect PIN
Attempt 2/3 - PIN: 2222
Incorrect PIN
Attempt 3/3 - PIN: 3333
Incorrect PIN
Card blocked. Please contact your bank.
```

Sample run with a correct entry on the second attempt:

```
Attempt 1/3 - PIN: 1111
Incorrect PIN
Attempt 2/3 - PIN: 4321
Unlocked
```

In the second run, `break` ends the loop, so the `else` block is skipped. Note that `else` is aligned with `for`, not with `if`. Read it as "if the loop was never broken".

---

## 9. Nested Loops

A **nested loop** is a loop placed inside the body of another loop. For every single iteration of the outer loop, the inner loop runs completely.

![The 3 by 3 multiplication grid. The outer loop picks row 1, 2, 3 going down. For each row the inner loop runs col 1, 2, 3 across, printing row times col. The inner body runs 9 times.](images/nested-grid.svg)

```python
# A 3 x 3 multiplication grid
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row * col:3}", end="")
    print()
```

Output:

```
  1  2  3
  2  4  6
  3  6  9
```

The outer loop runs 3 times and the inner loop runs 3 times for each of those, so the inner body runs 3 x 3 = 9 times. The empty `print()` after the inner loop ends the current line, so each row starts on a new line.

### Format width specifiers

`{row * col:3}` contains a **format width specifier**. The number after the colon sets the minimum width of the output in characters. Numbers are right-aligned by default, so `{7:3}` produces `  7` (two spaces, then `7`). This keeps columns aligned regardless of how many digits each number has.

![Format widths drawn as character boxes, where an empty box is a space. f"{7:3}" fills 3 boxes: two spaces, then 7. f"{'ab':>5}" puts ab at the right of 5 boxes, and f"{'ab':<5}" puts it at the left. In the grid, {row * col:3} gives each number 3 boxes, so row 1 prints as two spaces and 1, two spaces and 2, two spaces and 3, and the columns line up.](images/format-width.svg)

| Specifier | Meaning | Example | Result |
|---|---|---|---|
| `{x:3}` | minimum width 3 | `f"{7:3}"` | `  7` |
| `{x:>5}` | right-align in width 5 | `f"{'ab':>5}"` | `   ab` |
| `{x:<5}` | left-align in width 5 | `f"{'ab':<5}"` | `ab   ` |
| `{x:,}` | add thousands separators | `f"{1234567:,}"` | `1,234,567` |
| `{x:>9,}` | right-align in width 9, with separators | `f"{60000:>9,}"` | `   60,000` |
| `{x:,.0f}` | separators, zero decimal places | `f"{64047.3:,.0f}"` | `64,047` |

### Example: a triangle pattern

String repetition from Day 1 can replace an inner loop in simple patterns:

```python
for i in range(1, 5):
    print("*" * i)
```

Output:

```
*
**
***
****
```

---

## 10. Combined Example: SIP Investment Growth

A Systematic Investment Plan (SIP) invests a fixed amount every month. Each month, the existing balance and the new deposit both earn interest. This is called **compound growth**. A loop is the natural way to calculate it, because the same calculation repeats every month.

```python
# Invest Rs. 5,000 every month at a 12% yearly return
monthly = 5000
yearly_rate = 12
years = int(input("Years: "))

monthly_rate = yearly_rate / 12 / 100
balance = 0

for month in range(1, years * 12 + 1):
    balance = (balance + monthly) * (1 + monthly_rate)
    if month % 12 == 0:                       # report once per year
        invested = monthly * month
        print(f"Year {month // 12:2}: invested Rs.{invested:>9,}  worth Rs.{balance:>12,.0f}")
```

Sample run:

```
Years: 3
Year  1: invested Rs.   60,000  worth Rs.      64,047
Year  2: invested Rs.  120,000  worth Rs.     136,216
Year  3: invested Rs.  180,000  worth Rs.     217,538
```

How it works:

- `range(1, years * 12 + 1)` produces one value per month. The `+ 1` is needed because the stop value is exclusive.
- `balance` is an accumulator. On each iteration, the deposit is added and the whole amount grows by the monthly rate.
- `month % 12 == 0` is `True` only for months 12, 24, 36 and so on, so the report prints once per year.
- `{month // 12:2}`, `{invested:>9,}` and `{balance:>12,.0f}` use format width specifiers to keep the columns aligned.

After three years, Rs. 180,000 invested has grown to about Rs. 217,538. The difference is the effect of compounding.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `for i in range(1, 10):` expecting 1 to 10 | no error, but stops at 9 | the stop value is exclusive | `range(1, 11)` |
| `total = 0` inside the loop | no error, but the total is wrong | the accumulator is reset on every iteration | initialise it before the loop |
| `while count <= 3:` with no update | infinite loop | the condition never becomes `False` | update the variable in the body; press `Ctrl + C` to stop |
| `print(total)` indented inside the loop | no error, but prints on every iteration | the statement is part of the loop body | remove the indentation so it runs once after the loop |
| `for i in range(5)` (no colon) | `SyntaxError: expected ':'` | a loop header must end with a colon | `for i in range(5):` |
| loop body not indented | `IndentationError: expected an indented block after 'for' statement on line N` | the body must be indented under the header | indent the body by 4 spaces |
| changing `i` inside `for i in range(5):` | no error, but no effect on the next iteration | the loop variable is reassigned from the iterable each time | use a `while` loop if you need manual control |

---

## Summary

```python
for i in range(5):              # 0, 1, 2, 3, 4
for i in range(1, 6):           # 1 to 5 (stop is exclusive)
for i in range(10, 0, -1):      # 10 down to 1
for character in "text":        # iterate over a string

while condition:                # repeat while the condition is True
while True:                     # repeat until a break statement runs

break                           # exit the loop immediately
continue                        # skip to the next iteration
for ... else:                   # else runs only if no break occurred

total = 0                       # accumulator: initialise before the loop
total += value                  #   update inside the loop
count = 0                       # counter: initialise before the loop
count += 1                      #   add 1 when a condition is met

f"{x:3}"  f"{x:>9,}"            # format width specifiers
```

Stop a running program: `Ctrl + C` (raises `KeyboardInterrupt`)

---

## Self-Check

Answer each question before opening the answers.

**1.** What values does `range(2, 10, 3)` produce?

**2.** What does this code print?

```python
total = 0
for n in range(1, 5):
    total += n
print(total)
```

**3.** What is wrong with this code?

```python
x = 10
while x > 0:
    print(x)
```

**4.** What does this code print?

```python
for n in range(1, 6):
    if n == 3:
        break
    print(n)
```

**5.** When does the `else` block of a `for` loop run?

<details>
<summary>Answers</summary>

1. `2, 5, 8`. The sequence starts at 2 and increases by 3. The next value, 11, would pass the stop value of 10.
2. `10`. The accumulator adds 1 + 2 + 3 + 4. The stop value 5 is excluded.
3. It is an infinite loop. `x` is never updated, so the loop condition `x > 0` is always `True`. Add `x -= 1` inside the loop body.
4. `1` and `2`, each on its own line. When `n` is 3, `break` exits the loop before `print(n)` runs.
5. Only when the loop finishes normally, without being ended by a `break` statement.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
