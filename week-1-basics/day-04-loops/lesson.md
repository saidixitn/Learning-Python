# Day 4: Loops

Today you will make Python repeat code. You will learn the `for` loop, `range()`, the `while` loop, `break`, `continue`, `for-else` and nested loops. You will also learn two patterns used in almost every program: the accumulator and the counter.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a loop, an iteration and an iterable are
- Write `for` loops over `range()` and over strings
- Use `range()` with a start, stop and step value
- Write `while` loops, and stop a loop that never ends
- Use the accumulator and counter patterns to total and count values
- Control a loop with `break`, `continue` and `for-else`
- Build a menu loop with `while True` and `break`
- Write nested loops and line up output with format widths

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Loop** | Code that runs a block again and again | `for`, `while` |
| **Iteration** | One pass through the loop body | the third time the body runs |
| **Iterate** | To go through items one at a time | iterate over a string |
| **Loop body** | The indented block that runs on each pass | the lines under `for ...:` |
| **for loop** | A loop that runs its body once for each item | `for ch in "abc":` |
| **Loop variable** | The name that holds the current item | `ch` in `for ch in "abc":` |
| **Iterable** | Anything that can give its items one at a time | a string, a `range`, a list |
| **range()** | A built-in function that gives a sequence of whole numbers | `range(1, 6)` gives 1 to 5 |
| **Start / stop / step** | The three arguments of `range()`: first value, end limit (not included), gap between values | `range(0, 20, 5)` |
| **Exclusive stop** | The stop value is never included | `range(5)` ends at 4 |
| **while loop** | A loop that repeats while its condition is `True` | `while count <= 3:` |
| **Loop condition** | The check a `while` loop makes before each pass | `count <= 3` |
| **Infinite loop** | A loop whose condition never becomes `False`, so it never ends | `while True:` with no `break` |
| **KeyboardInterrupt** | What Python reports when you press `Ctrl + C` to stop a program | stopping a stuck loop |
| **Accumulator pattern** | Set a variable before the loop and add to it on each pass | `total += price` |
| **Counter pattern** | Start a variable at 0 and add 1 each time a condition is met | `count += 1` |
| **break** | Leaves the loop at once | stop after finding a match |
| **continue** | Skips the rest of this pass and moves to the next | skip invalid items |
| **for-else** | An `else` block after a loop that runs only if the loop ended without `break` | "not found" message |
| **Sentinel value** | A special input that tells the loop to stop | typing `quit` |
| **Nested loop** | A loop inside another loop | rows and columns of a table |
| **Format width specifier** | A number after `:` in an f-string that sets the minimum width | `{x:3}`, `{x:>9,}` |
| **Compound growth** | Interest is added to the balance, so later interest is also earned on earlier interest | a monthly SIP |

## Recall

Answer these questions from Day 3 before you continue.

1. What is the difference between `=` and `==`?
2. What does `print(10 > 5 and 3 > 7)` display?
3. Why is `if answer == "yes" or "y":` wrong, and how do you fix it?

<details>
<summary>Answers</summary>

1. `=` stores a value under a name. `==` compares two values and gives `True` or `False`.
2. `False`. `and` is `True` only when both sides are `True`, and `3 > 7` is `False`.
3. `"y"` on its own is a non-empty string, which is always truthy, so the condition is always `True`. Write both comparisons in full: `if answer == "yes" or answer == "y":`.

</details>

---

## 1. What a Loop Is

So far, every line in your scripts has run once. A **loop** runs a block of code again and again. You write the steps once, and Python repeats them.

![A loop flowchart. Python checks whether there are items left. If yes it runs the loop body and comes back to check again. If no, it leaves the loop and continues.](images/loop-flow.svg)

One pass through the loop is called an **iteration**. To **iterate** means to go through items one at a time.

Loops are everywhere:

- A music app plays each song in a playlist.
- A banking app asks for the PIN until it is correct.
- A payroll system works out the salary of every employee.

Python has two kinds of loop:

| Loop | Use it when | Example |
|---|---|---|
| `for` | you know the items or the number of repeats in advance | send a message to 500 contacts |
| `while` | you repeat until something changes, and you do not know when | ask for the PIN until it is correct |

---

## 2. The `for` Loop and `range()`

A **for loop** runs its body once for each item. The simplest source of items is **`range()`**, which gives a sequence of whole numbers.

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
| `i` | **loop variable** | holds the next value on each pass |
| `in` | keyword | separates the loop variable from the items |
| `range(5)` | iterable | gives `0, 1, 2, 3, 4` |
| `:` | colon | marks the start of the loop body |
| indented lines | **loop body** | the block that runs on every pass |

On the first pass `i` is `0`, on the second `i` is `1`, and so on. When `range(5)` has no values left, the loop ends. Python then runs the first line after the loop body.

### Start, stop and step

`range()` takes up to three arguments: `range(start, stop, step)`.

![Number boxes 0 to 6. range(1, 6) starts at 1 and stops before 6, so it gives 1, 2, 3, 4 and 5. The stop value 6 is not included.](images/range-stop.svg)

- **start** is the first value. The default is `0`.
- **stop** is the limit. It is **exclusive**: the numbers end just before it.
- **step** is the gap between values. The default is `1`. A negative step counts down.

| Code | Values produced | Read it as |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | five values, starting at 0 |
| `range(1, 6)` | 1 2 3 4 5 | from 1, stop before 6 |
| `range(0, 20, 5)` | 0 5 10 15 | from 0, in steps of 5 |
| `range(10, 0, -1)` | 10 9 8 7 6 5 4 3 2 1 | count down from 10, stop before 0 |

You will see this "stop is not included" rule again tomorrow, with lists. A tip: `range(1, 6)` has `6 - 1 = 5` values.

To see all the values at once, wrap the range in `list()`: `print(list(range(1, 6)))` shows `[1, 2, 3, 4, 5]`. You will learn about lists tomorrow.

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

The last `print()` is not indented, so it is outside the loop. It runs once, after the loop ends.

---

## 3. Iterating Over a String

An **iterable** is anything that can give its items one at a time. A `range` is an iterable. So is a string: it gives its characters in order.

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

`character in "aeiou"` is `True` when the character appears in `"aeiou"`. Note that `in` has two jobs. In a `for` line it separates the loop variable from the items. In a condition it checks whether something is inside something else.

---

## 4. The Accumulator and Counter Patterns

These two patterns appear in almost every program.

### The accumulator pattern

The **accumulator pattern** builds up a result, one pass at a time. It has three steps:

![The accumulator pattern in three steps: set total = 0 before the loop, run total += number inside the loop 100 times, then print(total) after the loop, which shows 5050.](images/accumulator.svg)

1. Create the variable **before** the loop, with a starting value.
2. Update it **inside** the loop.
3. Use the result **after** the loop.

```python
total = 0                       # 1. set before the loop

for number in range(1, 101):
    total += number             # 2. update inside the loop

print(total)                    # 3. use after the loop
```

Output:

```
5050
```

`total += number` is short for `total = total + number`.

A common mistake is to put `total = 0` inside the loop. Then it is reset to `0` on every pass, and the result is wrong.

### The counter pattern

The **counter pattern** is a kind of accumulator. The variable starts at `0` and goes up by `1` each time a condition is met.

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

A shop's billing software works the same way. It adds up each item's price (accumulator) and counts the items on offer (counter).

---

## 5. The `while` Loop

A **while loop** repeats its body as long as its **loop condition** is `True`. Python checks the condition before every pass.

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

1. Python checks `count <= 3`.
2. If it is `True`, Python runs the body, then goes back to step 1.
3. If it is `False`, Python skips the body and moves on.

On the fourth check, `count` is `4`, the condition is `False`, and the loop ends.

### Real-world example: PIN entry

Use a `while` loop when you do not know how many passes you need. This loop repeats until the user types the correct PIN.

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

The PIN is a string because `input()` always returns a string.

### The infinite loop

An **infinite loop** is a loop whose condition never becomes `False`. This is the wrong way. Do not run it.

![An infinite loop. count starts at 1. The check count <= 3 is True, so the body prints count. The body has no count += 1, so count stays 1 and the check is True every time. The way out of the loop is never reached. Press Ctrl + C to stop it.](images/infinite-loop.svg)

```python
count = 1
while count <= 3:
    print(count)
    # count is never updated, so count <= 3 is always True
```

This prints `1` forever. If a program gets stuck like this, press **`Ctrl + C`** in the terminal. Python stops and prints a short error report that ends with `KeyboardInterrupt`. That is expected.

The right way: the loop body must change something so the condition can become `False` (here, `count += 1`), or use `break` (Section 6).

---

## 6. `break` and `continue`

These two statements change the normal flow of a loop:

![Top, continue: the loop over 1 to 10 skips 3, 6 and 9, so it prints 1 2 4 5 7 8 10. Bottom, break: the search checks 101, 102 and 103, finds that 104 divides by 13, prints Found: 104 and stops, so 105 to 199 are never checked.](images/break-continue.svg)

| Statement | Effect | Real-world example |
|---|---|---|
| `break` | leaves the loop at once | stop searching once the item is found |
| `continue` | skips the rest of this pass and moves to the next | skip cancelled orders in a report |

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

Without `break`, the loop would go on to `199` and print every multiple of 13. `break` stops as soon as the answer is found.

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

When `number` is `3`, `6` or `9`, `continue` jumps back to the top of the loop, so `print()` is skipped.

---

## 7. `while True` with `break`: The Menu Loop

`while True:` makes a loop whose condition is always `True`. With a `break` inside, it becomes a very common pattern: keep going until a certain input says stop.

![The menu loop. while True: repeats forever. Each pass reads command with input().strip().lower(). If command == "quit" is True, it prints Goodbye and break leaves the loop. Otherwise it prints You typed: and the command, then goes back to the top. In the sample run, hello is echoed, and QUIT becomes quit, which ends the loop.](images/menu-loop.svg)

That stopping input is called a **sentinel value**. Here it is the word `quit`.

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

`.strip().lower()` removes spaces at the ends and makes the text lowercase. So `QUIT`, `Quit` and ` quit ` all work.

Most projects in this course use this pattern: show a menu, let the user pick, and repeat until they choose to exit.

---

## 8. The `for-else` Construct

A loop can have an `else` block. It runs only if the loop finished normally, that is, **without** `break`. This is called **for-else**.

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

Sample run with the right PIN on the second attempt:

```
Attempt 1/3 - PIN: 1111
Incorrect PIN
Attempt 2/3 - PIN: 4321
Unlocked
```

In the second run, `break` ends the loop, so the `else` block is skipped. Note that `else` lines up with `for`, not with `if`. Read it as "if the loop never hit `break`".

---

## 9. Nested Loops

A **nested loop** is a loop inside another loop. For each pass of the outer loop, the inner loop runs all the way through.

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

The outer loop runs 3 times. Each time, the inner loop runs 3 times. So the inner body runs 3 x 3 = 9 times. The empty `print()` ends each row.

### Format width specifiers

In `{row * col:3}`, the `3` after the colon is a **format width specifier**. It sets the minimum width in characters. Numbers line up on the right by default, so `{7:3}` gives `  7` (two spaces, then `7`). This keeps columns lined up.

![Format widths drawn as character boxes, where an empty box is a space. f"{7:3}" fills 3 boxes: two spaces, then 7. f"{'ab':>5}" puts ab at the right of 5 boxes, and f"{'ab':<5}" puts it at the left. In the grid, {row * col:3} gives each number 3 boxes, so row 1 prints as two spaces and 1, two spaces and 2, two spaces and 3, and the columns line up.](images/format-width.svg)

| Specifier | Meaning | Example | Result |
|---|---|---|---|
| `{x:3}` | minimum width 3 | `f"{7:3}"` | `  7` |
| `{x:>5}` | right-align in width 5 | `f"{'ab':>5}"` | `   ab` |
| `{x:<5}` | left-align in width 5 | `f"{'ab':<5}"` | `ab   ` |
| `{x:,}` | add thousands separators | `f"{1234567:,}"` | `1,234,567` |
| `{x:>9,}` | right-align in width 9, with separators | `f"{60000:>9,}"` | `   60,000` |
| `{x:,.0f}` | separators, no decimal places | `f"{64047.3:,.0f}"` | `64,047` |

### Example: a triangle pattern

For simple patterns, string repetition from Day 1 can replace the inner loop:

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

A Systematic Investment Plan (SIP) invests a fixed amount every month. Each month, the balance and the new deposit both earn interest. This is **compound growth**. A loop fits well, because the same step repeats every month.

```python
# Invest Rs. 5,000 every month at a 12% yearly return
monthly_deposit = 5000
yearly_rate = 12
years = int(input("Years: "))

monthly_rate = yearly_rate / 12 / 100
balance = 0

for month in range(1, years * 12 + 1):
    balance = (balance + monthly_deposit) * (1 + monthly_rate)
    if month % 12 == 0:                       # report once per year
        invested = monthly_deposit * month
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

- `range(1, years * 12 + 1)` gives one value per month. The `+ 1` is needed because the stop value is not included.
- `balance` is an accumulator. Each month, the deposit is added and the total grows by the monthly rate.
- `month % 12 == 0` is `True` only for months 12, 24, 36 and so on, so a line prints once a year.
- The format widths keep the columns lined up.

After three years, Rs. 180,000 invested has grown to about Rs. 217,538. The extra comes from compounding.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `for i in range(1, 10):` expecting 1 to 10 | no error, but stops at 9 | the stop value is not included | `range(1, 11)` |
| `total = 0` inside the loop | no error, but the total is wrong | the total is reset on every pass | set it before the loop |
| `while count <= 3:` with no update | infinite loop | the condition never becomes `False` | update the variable in the body; press `Ctrl + C` to stop |
| `print(total)` indented inside the loop | no error, but prints on every pass | the line is part of the loop body | remove the indentation so it runs once after the loop |
| `for i in range(5)` (no colon) | `SyntaxError: expected ':'` | a loop header must end with a colon | `for i in range(5):` |
| loop body not indented | `IndentationError: expected an indented block after 'for' statement on line N` | the body must be indented under the header | indent the body by 4 spaces |
| changing `i` inside `for i in range(5):` | no error, but the next pass ignores it | the loop sets `i` again from the range on each pass | use a `while` loop if you need to control the value |

---

## Summary

```python
for i in range(5):              # 0, 1, 2, 3, 4
for i in range(1, 6):           # 1 to 5 (stop is not included)
for i in range(10, 0, -1):      # 10 down to 1
for character in "text":        # go through a string

while condition:                # repeat while the condition is True
while True:                     # repeat until break runs

break                           # leave the loop at once
continue                        # skip to the next pass
for ... else:                   # else runs only if there was no break

total = 0                       # accumulator: set before the loop
total += value                  #   update inside the loop
count = 0                       # counter: set before the loop
count += 1                      #   add 1 when a condition is met

f"{x:3}"  f"{x:>9,}"            # format width specifiers
```

Stop a running program: `Ctrl + C` (shows `KeyboardInterrupt`)

---

## Self-Check

Answer each question before opening the answers.

**1.** What values does `range(2, 10, 3)` produce?

**2.** What does this code print?

```python
total = 0
for number in range(1, 5):
    total += number
print(total)
```

**3.** What is wrong with this code?

```python
countdown = 10
while countdown > 0:
    print(countdown)
```

**4.** What does this code print?

```python
for number in range(1, 6):
    if number == 3:
        break
    print(number)
```

**5.** When does the `else` block of a `for` loop run?

<details>
<summary>Answers</summary>

1. `2, 5, 8`. It starts at 2 and goes up by 3. The next value, 11, is past the stop value of 10.
2. `10`. It adds 1 + 2 + 3 + 4. The stop value 5 is not included.
3. It never ends. `countdown` never changes, so `countdown > 0` is always `True`. Add `countdown -= 1` inside the loop.
4. `1` and `2`, each on its own line. When `number` is 3, `break` leaves the loop before `print(number)` runs.
5. Only when the loop finishes normally, without `break`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
