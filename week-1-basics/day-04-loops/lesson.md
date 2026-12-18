# Day 4: Loops

This lesson covers repetition in Python: the `for` loop, `range()`, the `while` loop, `break`, `continue`, `for-else` and nested loops. It also introduces the accumulator and counter patterns, which you will use whenever a program totals, counts or summarises a set of values.

Most data work is repetition. The same steps are applied to every row of a file, every record returned by an API, or every line of a log. Loops are how Python expresses that.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a loop, an iteration and an iterable are
- Write `for` loops over `range()` and over strings
- Use `range()` with a start, stop and step value
- Write `while` loops, and stop a loop that does not end
- Use the accumulator and counter patterns to total and count values
- Control a loop with `break`, `continue` and `for-else`
- Read input until a sentinel value with `while True` and `break`
- Write nested loops and align output with format widths

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Loop** | A statement that executes a block of code repeatedly | `for`, `while` |
| **Iteration** | One execution of the loop body | the third pass through the body |
| **Iterate** | To process the items of a collection one at a time, in order | iterate over a string |
| **Loop body** | The indented block that runs on each iteration | the lines under `for ...:` |
| **for loop** | A loop that runs its body once for each item of an iterable | `for ch in "abc":` |
| **Loop variable** | The name that the `for` statement binds to the current item on each iteration | `ch` in `for ch in "abc":` |
| **Iterable** | An object that can return its items one at a time | a string, a `range`, a list |
| **range()** | A built-in that returns a range object: a sequence of integers produced on demand | `range(1, 6)` gives 1 to 5 |
| **Start / stop / step** | The three arguments of `range()`: the first value, the limit (excluded), and the difference between consecutive values | `range(0, 20, 5)` |
| **Exclusive stop** | The stop value is not part of the sequence | `range(5)` ends at 4 |
| **while loop** | A loop that repeats its body as long as its condition evaluates to `True` | `while count <= 3:` |
| **Loop condition** | The expression a `while` loop evaluates before each iteration | `count <= 3` |
| **Infinite loop** | A loop whose condition never becomes `False` and that has no reachable `break` | `while True:` with no `break` |
| **KeyboardInterrupt** | The exception Python raises when you press `Ctrl + C`; it stops the running program | stopping a stuck loop |
| **Accumulator pattern** | Initialise a variable before the loop and update it on each iteration to build a result | `total += price` |
| **Counter pattern** | An accumulator that starts at 0 and increases by 1 each time a condition holds | `count += 1` |
| **break** | A statement that ends the innermost loop immediately | stop after finding a match |
| **continue** | A statement that skips the rest of the current iteration and starts the next one | skip invalid records |
| **for-else** | An `else` block after a loop that runs only if the loop ended without `break` | a "not found" message |
| **Sentinel value** | A special input value that marks the end of the data and stops the loop | typing `done` |
| **Nested loop** | A loop inside the body of another loop | rows and columns of a table |
| **Format width specifier** | A number after `:` in an f-string field that sets the minimum width of the result | `{x:3}`, `{x:>9,}` |
| **Compound growth** | Growth in which each period's return is added to the balance and earns returns in later periods | a monthly SIP |

## Recall

Answer these questions from Day 3 before you continue.

1. What is the difference between `=` and `==`?
2. What does `print(10 > 5 and 3 > 7)` display?
3. Why is `if answer == "yes" or "y":` wrong, and how do you fix it?

<details>
<summary>Answers</summary>

1. `=` is assignment: it binds a name to a value. `==` is a comparison: it evaluates to `True` or `False`.
2. `False`. `and` is `True` only when both operands are `True`, and `3 > 7` is `False`.
3. `"y"` on its own is a non-empty string, which is always truthy, so the condition is always `True`. Write both comparisons in full: `if answer == "yes" or answer == "y":`.

</details>

---

## 1. What a Loop Is

A **loop** is a statement that executes a block of code repeatedly. You write the steps once, and Python runs them for each item in a collection, or until a condition changes. Each execution of the loop body is one **iteration**, and to **iterate** over a collection means to process its items one at a time, in order.

![A loop flowchart. Python checks whether there are items left. If yes it runs the loop body and comes back to check again. If no, it leaves the loop and continues.](images/loop-flow.svg)

Without loops, a program could only handle as much data as you wrote lines for. Typical uses in real projects:

- Apply the same calculation to every row of a sales file.
- Retry a network request until it succeeds or a limit is reached.
- Scan the lines of a server log and count the errors.

Python has two loop statements. The choice depends on whether you know, before the loop starts, what it will repeat over.

| Loop | Use it when | Example |
|---|---|---|
| `for` | the items, or the number of repetitions, are known in advance | process each of 500 invoices |
| `while` | the loop must continue until a condition changes, and the number of passes is not known | ask for a PIN until it is correct |

---

## 2. The `for` Loop and `range()`

A **for loop** runs its body once for each item of an iterable. Before each pass, it binds the **loop variable** to the next item. The simplest iterable to start with is the one returned by **`range()`**, a sequence of integers.

![for i in range(5) runs the body 5 times. On pass 1, i is 0 and it prints Batch 0. Then i is 1, 2, 3 and 4, printing Batch 1 to Batch 4. After 4, range(5) has no values left and the loop ends.](images/for-range-trace.svg)

```python
for i in range(5):
    print("Batch", i)
```

Output:

```
Batch 0
Batch 1
Batch 2
Batch 3
Batch 4
```

The parts of the `for` statement:

| Part | Name | Meaning |
|---|---|---|
| `for` | keyword | starts the loop |
| `i` | **loop variable** | bound to the next value on each pass |
| `in` | keyword | separates the loop variable from the iterable |
| `range(5)` | iterable | produces `0, 1, 2, 3, 4` |
| `:` | colon | ends the loop header |
| indented lines | **loop body** | the block that runs on every pass |

On the first pass `i` is `0`, on the second it is `1`, and so on. When `range(5)` has no values left, the loop ends and Python continues with the first statement after the loop body. A single-letter name such as `i` is conventional when the variable is only a counter; when it holds meaningful data, give it a descriptive name.

### Start, stop and step

`range()` accepts up to three arguments: `range(start, stop, step)`. It returns a **range object**, which produces its integers one at a time as the loop asks for them rather than storing them all in memory.

![Number boxes 0 to 6. range(1, 6) starts at 1 and stops before 6, so it gives 1, 2, 3, 4 and 5. The stop value 6 is not included.](images/range-stop.svg)

- **start** is the first value. The default is `0`.
- **stop** is the limit, and it is **exclusive**: the sequence ends just before it.
- **step** is the difference between consecutive values. The default is `1`, and a negative step counts down.

| Code | Values produced | Read it as |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | five values, starting at 0 |
| `range(1, 6)` | 1 2 3 4 5 | from 1, stop before 6 |
| `range(0, 20, 5)` | 0 5 10 15 | from 0, in steps of 5 |
| `range(10, 0, -1)` | 10 9 8 7 6 5 4 3 2 1 | from 10 down, stop before 0 |

With a step of 1, `range(start, stop)` produces `stop - start` values, so `range(1, 6)` has 5. The same exclusive-stop rule applies to list slicing on Day 5. To see all the values at once, convert the range to a list: `print(list(range(1, 6)))` shows `[1, 2, 3, 4, 5]`.

### Example: a countdown

```python
for seconds_left in range(3, 0, -1):
    print(f"Retrying in {seconds_left} s")
print("Retrying now")
```

Output:

```
Retrying in 3 s
Retrying in 2 s
Retrying in 1 s
Retrying now
```

The last `print()` is not indented, so it is not part of the loop body. It runs once, after the loop ends. Indentation is the only thing that defines where the body stops.

---

## 3. Iterating Over a String

An **iterable** is any object that can return its items one at a time. A range object is iterable, and so is a string: iterating over it gives its characters in order.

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

The keyword `in` has two roles here. In the `for` header it separates the loop variable from the iterable. In the `if` condition it is the membership operator: `character in "aeiou"` evaluates to `True` when the character occurs in that string. The same check, applied to each line of a log file, is how you would count lines that mention `ERROR`.

---

## 4. The Accumulator and Counter Patterns

Most loops that process data exist to produce one result from many values: a total, a count, a maximum. Two patterns cover the majority of these cases.

### The accumulator pattern

The **accumulator pattern** builds a result across iterations. It always has three parts:

![The accumulator pattern in three steps: set total = 0 before the loop, run total += number inside the loop 100 times, then print(total) after the loop, which shows 5050.](images/accumulator.svg)

1. Initialise the variable **before** the loop.
2. Update it **inside** the loop body.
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

`total += number` is augmented assignment, short for `total = total + number`. A frequent mistake is to place `total = 0` inside the loop: the variable is then reset on every pass, and the final value is only the last item.

### The counter pattern

The **counter pattern** is an accumulator that starts at `0` and increases by `1` each time a condition holds. It answers questions of the form "how many items satisfy this rule".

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

The two patterns are often combined in one loop. A billing system, for example, adds each line item's price to a running total (accumulator) and counts the items that qualify for a discount (counter).

---

## 5. The `while` Loop

A **while loop** repeats its body as long as its **loop condition** evaluates to `True`. The condition is checked before every iteration, including the first, so the body may run zero times.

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

The execution order:

1. Python evaluates `count <= 3`.
2. If it is `True`, Python runs the body, then returns to step 1.
3. If it is `False`, Python skips the body and continues after the loop.

On the fourth check `count` is `4`, the condition is `False`, and the loop ends. Note that the body is responsible for changing `count`. A `while` loop does not advance anything by itself.

### Real-world example: PIN entry

Use a `while` loop when the number of passes depends on something that happens at run time, such as user input or the response from a server. This loop repeats until the user enters the correct PIN.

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

`correct_pin` is a string because `input()` always returns a string, and the two values must have the same type to compare equal. A PIN is also an identifier rather than a quantity: a PIN such as `0421` would lose its leading zero if converted to `int`.

### The infinite loop

An **infinite loop** is a loop whose condition never becomes `False`. The code below is the wrong way to write a `while` loop. Do not run it.

![An infinite loop. count starts at 1. The check count <= 3 is True, so the body prints count. The body has no count += 1, so count stays 1 and the check is True every time. The way out of the loop is never reached. Press Ctrl + C to stop it.](images/infinite-loop.svg)

```python
count = 1
while count <= 3:
    print(count)
    # count is never updated, so count <= 3 is always True
```

This prints `1` until the program is stopped. If a program hangs like this, press **`Ctrl + C`** in the terminal. Python raises a `KeyboardInterrupt` exception, prints a short traceback and exits; this is the expected way to stop it.

The right way: the body must change something the condition depends on (here, `count += 1`), or the loop must contain a reachable `break` (Section 6).

---

## 6. `break` and `continue`

`break` and `continue` change the normal flow of a loop. Both apply to the innermost loop that contains them.

![Top, continue: the loop over 1 to 10 skips 3, 6 and 9, so it prints 1 2 4 5 7 8 10. Bottom, break: the search checks 101, 102 and 103, finds that 104 divides by 13, prints Found: 104 and stops, so 105 to 199 are never checked.](images/break-continue.svg)

| Statement | Effect | Real-world example |
|---|---|---|
| `break` | ends the loop immediately | stop searching once the record is found |
| `continue` | skips the rest of this iteration and starts the next | skip cancelled orders in a sales report |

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

Without `break`, the loop would continue to `199` and print every multiple of 13. Stopping at the first match avoids unnecessary work, which matters when each check is expensive, such as a database query or an HTTP request.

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

When `number` is `3`, `6` or `9`, `continue` returns control to the loop header, so the `print()` call is skipped for that value. Using `continue` to reject invalid items early keeps the main logic of the body less deeply nested and easier to read.

---

## 7. `while True` with `break`: The Menu Loop

`while True:` creates a loop whose condition is always `True`, so the only way out is a `break` inside the body. This is the standard pattern for reading input until the user signals the end, and for the menu-driven programs you will build in later projects.

![The input loop. while True: repeats until break. Each pass reads entry with input().strip().lower(). If entry == "done" is True, break leaves the loop and the total is printed. Otherwise total += float(entry) adds the amount and the loop goes back to the top. In the sample run, 450 and 1200.50 are added, and DONE becomes done, which ends the loop with Total: Rs. 1,650.50.](images/menu-loop.svg)

The input that signals the end is called a **sentinel value**. In the example below it is the word `done`.

```python
total = 0.0

while True:
    entry = input("Amount in Rs. (or 'done'): ").strip().lower()
    if entry == "done":
        break
    total += float(entry)

print(f"Total: Rs. {total:,.2f}")
```

Sample run:

```
Amount in Rs. (or 'done'): 450
Amount in Rs. (or 'done'): 1200.50
Amount in Rs. (or 'done'): DONE
Total: Rs. 1,650.50
```

`.strip().lower()` removes surrounding whitespace and converts the text to lowercase, so `DONE`, `Done` and ` done ` are all recognised. The sentinel check comes before the conversion: `float("done")` would raise a `ValueError`. The loop combines two ideas from this lesson, a sentinel-controlled `while` loop and an accumulator.

---

## 8. The `for-else` Construct

A loop can have an `else` block. It runs only if the loop finished normally, that is, without executing `break`. This construct is called **for-else** (a `while` loop can have an `else` block with the same rule).

![Two runs of the PIN loop. Left: all three attempts are wrong, the loop ends normally and the else block runs: card blocked. Right: attempt 2 is right, break ends the loop and the else block is skipped.](images/for-else.svg)

### Real-world example: three PIN attempts

An ATM allows three attempts. If all three fail, the card is blocked.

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

Sample run with the correct PIN on the second attempt:

```
Attempt 1/3 - PIN: 1111
Incorrect PIN
Attempt 2/3 - PIN: 4321
Unlocked
```

In the second run, `break` ends the loop, so the `else` block is skipped. The `else` is aligned with `for`, not with `if`; read it as "if the loop did not break". Without for-else, the same logic needs an extra flag variable such as `unlocked = False` that is set inside the loop and checked afterwards.

---

## 9. Nested Loops

A **nested loop** is a loop inside the body of another loop. On each iteration of the outer loop, the inner loop runs to completion. Nested loops are used to process two-dimensional data, such as the rows and columns of a table.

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

The outer loop runs 3 times, and on each pass the inner loop runs 3 times, so the inner body runs 3 x 3 = 9 times. The empty `print()` ends each row. The cost of nested loops multiplies in the same way: two loops over 10,000 items each run the inner body 100 million times, which is why nested loops over large data need care.

### Format width specifiers

In `{row * col:3}`, the `3` after the colon is a **format width specifier**. It sets the minimum width of the result in characters, padding with spaces. Numbers are right-aligned by default, so `{7:3}` gives `  7` (two spaces, then `7`), and the columns line up.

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

When the inner loop only repeats one character, string repetition from Day 1 can replace it:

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

A Systematic Investment Plan (SIP) invests a fixed amount every month. Each month the existing balance and the new deposit both earn a return, which is **compound growth**. The calculation is the same step repeated once per month, so it maps directly onto a loop with an accumulator.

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

- `range(1, years * 12 + 1)` produces one value per month. The `+ 1` is needed because the stop value is excluded.
- `balance` is an accumulator. Each month the deposit is added and the sum grows by the monthly rate.
- `month % 12 == 0` is `True` only for months 12, 24, 36 and so on, so one line is printed per year.
- The format widths keep the columns aligned.

After three years, Rs. 180,000 invested is worth about Rs. 217,538. The difference is the return, including returns earned on earlier returns. The model assumes a constant 12% yearly rate; real market returns vary from month to month.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `for i in range(1, 10):` expecting 1 to 10 | no error, but stops at 9 | the stop value is excluded | `range(1, 11)` |
| `total = 0` inside the loop | no error, but the total is wrong | the total is reset on every pass | initialise it before the loop |
| `while count <= 3:` with no update | infinite loop | the condition never becomes `False` | update the variable in the body; press `Ctrl + C` to stop |
| `print(total)` indented inside the loop | no error, but prints on every pass | the line is part of the loop body | remove the indentation so it runs once after the loop |
| `for i in range(5)` (no colon) | `SyntaxError: expected ':'` | a loop header must end with a colon | `for i in range(5):` |
| loop body not indented | `IndentationError: expected an indented block after 'for' statement on line N` | the body must be indented under the header | indent the body by 4 spaces |
| changing `i` inside `for i in range(5):` | no error, but the next pass ignores it | the `for` statement rebinds `i` to the next value from the range on each pass | use a `while` loop if you need to control the value |

---

## Summary

```python
for i in range(5):              # 0, 1, 2, 3, 4
for i in range(1, 6):           # 1 to 5 (stop is excluded)
for i in range(10, 0, -1):      # 10 down to 1
for character in "text":        # iterate over a string

while condition:                # repeat while the condition is True
while True:                     # repeat until break runs

break                           # end the loop immediately
continue                        # skip to the next iteration
for ... else:                   # else runs only if there was no break

total = 0                       # accumulator: initialise before the loop
total += value                  #   update inside the loop
count = 0                       # counter: initialise before the loop
count += 1                      #   add 1 when a condition holds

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

1. `2, 5, 8`. It starts at 2 and increases by 3. The next value, 11, is past the stop value of 10.
2. `10`. It adds 1 + 2 + 3 + 4. The stop value 5 is excluded.
3. It never ends. `countdown` never changes, so `countdown > 0` is always `True`. Add `countdown -= 1` to the loop body.
4. `1` and `2`, each on its own line. When `number` is 3, `break` ends the loop before `print(number)` runs.
5. Only when the loop finishes normally, without executing `break`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
