# Day 3: Making Decisions

So far, Python has run every line of your scripts from top to bottom. Today you will make a program choose which lines to run, based on a condition. This lets a program react differently to different data.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Compare values and get `True` or `False`
- Write `if`, `if`/`else` and `if`/`elif`/`else` statements with correct indentation
- Put `elif` branches in the right order
- Combine conditions with `and`, `or` and `not`
- Use nested `if` statements, and flatten them where you can
- Use truthy and falsy values to check for empty input
- Use a `match` statement to compare one value against several options
- Write a one-line conditional expression

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Boolean** (`bool`) | A type with only two values, `True` and `False` | `is_paid = True` |
| **Comparison operator** | Compares two values and gives a Boolean | `==`, `!=`, `>`, `<=` |
| **Equality operator** (`==`) | Checks whether two values are equal | `age == 20` |
| **Condition** | An expression that is true or false | `age >= 18` |
| **`if` statement** | Runs a block only when its condition is true | `if age >= 18:` |
| **Block** | Lines that belong together, marked by the same indentation | the lines under `if` |
| **Indentation** | Spaces at the start of a line; they show which block a line belongs to | 4 spaces |
| **Branch** | One possible path through an `if` statement | the `else` block |
| **`elif`** | Short for "else if"; checks another condition when the earlier ones were false | `elif temp >= 30:` |
| **`else`** | The branch that runs when no earlier condition was true | `else:` |
| **Logical operator** | Combines or flips Boolean values: `and`, `or`, `not` | `a and b` |
| **Chained comparison** | Two comparisons written together, often to check a range | `18 <= age <= 60` |
| **Nested `if`** | An `if` inside the block of another `if` | an `if` inside an `if` |
| **Truthy** | A value Python treats as true in a condition | `"Riya"`, `5` |
| **Falsy** | A value Python treats as false in a condition | `""`, `0`, `None` |
| **`None`** | A special value meaning "no value yet" | `result = None` |
| **`match` statement** | Compares one value against a list of options | `match day:` |
| **Subject** | The value after `match` that is being checked | `day` in `match day:` |
| **Pattern** | The option written after `case` | `case "sat" \| "sun":` |
| **Wildcard** (`case _`) | A pattern that matches any value; used last, as the default | `case _:` |
| **Conditional expression** | A one-line expression that picks one of two values | `"Adult" if age >= 18 else "Minor"` |

---

## Recall

Answer these questions from Days 1 and 2 before you continue.

1. What type of value does `input()` always return?
2. What are the results of `20 // 6` and `20 % 6`?
3. Given `price = 49.5`, write an f-string that displays `Rs. 49.50`.

<details>
<summary>Answers</summary>

1. A string (`str`).
2. `3` (floor division) and `2` (the remainder).
3. `f"Rs. {price:.2f}"`. The `.2f` shows two decimal places.

</details>

---

## 1. Decisions in Real Applications

Apps make decisions all the time:

- If your account balance is less than the amount, the payment is declined.
- If a food order is Rs. 199 or more, delivery is free.
- If the password is wrong three times, the account is locked.

Each rule is a yes-or-no question. In Python, the answer is a Boolean, and the rule is written with an `if` statement.

---

## 2. Booleans and Comparison Operators

A **Boolean** has only two possible values: `True` and `False`. Always write them with a capital first letter. Lowercase `true` is not a Boolean, and Python gives a `NameError`.

A **comparison operator** compares two values and gives a Boolean.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `>` | greater than | `10 > 3` | `True` |
| `<` | less than | `10 < 3` | `False` |
| `>=` | greater than or equal to | `18 >= 18` | `True` |
| `<=` | less than or equal to | `17 <= 18` | `True` |

```python
age = 20
print(age >= 18)
print("chai" == "Chai")
print(type(age >= 18))
```

Output:

```
True
False
<class 'bool'>
```

Text comparison is case-sensitive, so `"chai"` and `"Chai"` are not equal.

### `=` and `==` are different operators

![Left: age = 20 is assignment. It stores 20 under the name age. Right: age == 20 is a comparison. Python looks up age, compares 20 == 20 and gives the Boolean True without changing anything.](images/assign-vs-equals.svg)

- `=` stores a value: `age = 20`.
- `==` compares two values and gives `True` or `False`: `age == 20`.

Mixing them up is a very common mistake. If you write `if age = 20:`, Python gives a `SyntaxError`.

---

## 3. The `if` Statement

An **`if` statement** runs some lines only when a **condition** is true.

![Two runs of the free delivery check. With order_total = 250, 250 >= 199 is True, so Free delivery applied prints, then Thank you for your order. With order_total = 150, 150 >= 199 is False, the indented block is skipped and only Thank you for your order prints.](images/if-two-runs.svg)

```python
order_total = 250

if order_total >= 199:
    print("Free delivery applied")

print("Thank you for your order")
```

Output:

```
Free delivery applied
Thank you for your order
```

If `order_total` were `150`, the condition would be `False`, and only the last line would print.

### Blocks and indentation

![The if statement from the lesson. The header if order_total >= 199: ends with a colon. The two print lines below it are indented by 4 spaces, so they form the block that runs only when the condition is True. print("Done") is back at the left edge, so it is outside the if and always runs.](images/if-block.svg)

```python
if order_total >= 199:          # the header ends with a colon
    print("Free delivery")      # indented: part of the if block
    print("Saving Rs. 30")      # same indentation: same block
print("Done")                   # back at the left edge: outside the if
```

| Part | Meaning |
|---|---|
| `if` | the keyword that starts the statement |
| `order_total >= 199` | the condition |
| `:` | the colon that ends the header line; it is required |
| the indented lines | the **block**: the lines that run when the condition is true |

A **block** is a group of lines that belong together. Python marks a block with **indentation**: spaces at the start of the line. Use 4 spaces, the standard in PEP 8. The block ends at the first line that moves back to the left.

In Python, indentation is part of the code, not just layout. Wrong indentation gives an `IndentationError` or changes what the program does. VS Code adds the 4 spaces for you when you press Enter after a colon.

---

## 4. `else`: The Alternative Branch

An `if` statement can have an **`else`** part. Its block runs when the condition is false. Each possible path is called a **branch**.

![With balance 500 and amount 800, the check balance >= amount is False, so the else branch runs and prints Payment declined. The if branch is skipped.](images/if-else-fork.svg)

```python
balance = 500
amount = 800

if balance >= amount:
    print("Payment successful")
else:
    print("Payment declined: insufficient balance")
```

Output:

```
Payment declined: insufficient balance
```

With `if` and `else`, exactly one of the two branches runs. `else` has no condition of its own.

---

## 5. `elif`: More Than Two Branches

![The weather if, elif, else chain checked from top to bottom with temperature equal to 38. 38 is not 40 or more, but it is 30 or more, so the Hot day branch runs. The rest are skipped, even though 38 is also 20 or more.](images/elif-flow.svg)

**`elif`** means "else if". It checks another condition when the earlier ones were false. Python checks the conditions from top to bottom, runs the **first** one that is true, and skips the rest.

### Real-world example: a weather message

```python
temperature = 38

if temperature >= 40:
    print("Extreme heat. Stay indoors.")
elif temperature >= 30:
    print("Hot day. Drink plenty of water.")
elif temperature >= 20:
    print("Pleasant weather.")
else:
    print("Cool day. Take a jacket.")
```

Output:

```
Hot day. Drink plenty of water.
```

`38` is also 20 or more, but "Pleasant weather." does not print. Once one branch runs, the rest are skipped. So the order of branches matters.

### Ordering branches correctly

The wrong way:

![marks = 95. Wrong order: marks >= 40 is tested first. It is True, so Pass prints and the Distinction branch is never reached. Right order: marks >= 90 is tested first, so Distinction prints. A number line shows why: every mark of 90 or more is also 40 or more.](images/branch-order.svg)

```python
marks = 95

if marks >= 40:
    print("Pass")
elif marks >= 90:
    print("Distinction")
```

Output:

```
Pass
```

The second branch can never run. Every mark of 90 or more is also 40 or more, so the first branch always wins. The right way is to check the narrower condition first: test `marks >= 90` before `marks >= 40`.

---

## 6. Logical Operators: `and`, `or`, `not`

![A truth table for a and b, a or b, and not a. a and b is True only when both are True. a or b is True when at least one is True. not a flips a.](images/logic-truth-table.svg)

**Logical operators** combine or flip Boolean values.

| Operator | Result is `True` when | Real-world example |
|---|---|---|
| `and` | both conditions are true | login: the username is correct **and** the password is correct |
| `or` | at least one condition is true | discount: the customer is a student **or** a senior citizen |
| `not` | the condition is false (it flips the value) | `not is_blocked` |

```python
print(True and False)
print(True or False)
print(not True)
```

Output:

```
False
True
False
```

### Examples

![Left: the login check. username == "riya" is True and password == "chai@123" is True, so True and True gives True and Welcome back, Riya. prints. Right: the discount check with is_student = False and age = 67. is_student is False and 67 >= 60 is True, so False or True gives True and 50% discount applied prints.](images/and-or-steps.svg)

```python
username = "riya"
password = "chai@123"

if username == "riya" and password == "chai@123":
    print("Welcome back, Riya.")
else:
    print("Incorrect username or password")
```

Output:

```
Welcome back, Riya.
```

(Real apps never store passwords in the code like this. It is only a small example of `and`.)

```python
age = 67
is_student = False

if is_student or age >= 60:
    print("50% discount applied")
```

Output:

```
50% discount applied
```

```python
is_logged_in = False

if not is_logged_in:
    print("Please log in first")
```

Output:

```
Please log in first
```

Each side of `and` and `or` must be a full condition. `choice == "yes" or "y"` does not mean "choice is yes or y". The Common Errors table below explains why.

### Chained comparisons

To check whether a value is inside a range, write a **chained comparison**, as in maths:

```python
age = 25

if 18 <= age <= 60:
    print("Working age")
```

Output:

```
Working age
```

`18 <= age <= 60` means `18 <= age and age <= 60`, written more shortly.

---

## 7. Nested `if` Statements

A **nested `if`** is an `if` inside another `if`. The inner condition is checked only when the outer one is true.

![The ATM example with pin_is_correct = True, balance = 3000 and withdrawal = 5000. The outer if checks pin_is_correct, which is True, so the inner if checks withdrawal <= balance. 5000 <= 3000 is False, so the inner else prints Insufficient balance. Incorrect PIN and Please collect your cash are not printed.](images/nested-if-atm.svg)

### Real-world example: an ATM withdrawal

```python
pin_is_correct = True
balance = 3000
withdrawal = 5000

if pin_is_correct:
    if withdrawal <= balance:
        print("Please collect your cash")
    else:
        print("Insufficient balance")
else:
    print("Incorrect PIN")
```

Output:

```
Insufficient balance
```

Each level of nesting adds 4 more spaces. Deep nesting is hard to read. Where you can, join conditions with `and` to keep the code flat.

---

## 8. Truthy and Falsy Values

A condition does not have to be a Boolean. Python can test any value. Values treated as true are **truthy**. Values treated as false are **falsy**.

![Falsy values: False, 0, 0.0, the empty string and None. Truthy values: True, 1, -5, "hi", a string with one space and the string "0".](images/truthy-falsy.svg)

| Falsy values | Truthy values |
|---|---|
| `False` | `True` |
| `0` and `0.0` | every other number, including negative numbers |
| `""` (the empty string) | every non-empty string, including `" "` and `"0"` |
| `None` | most other values |

`bool()` shows how Python treats a value:

```python
print(bool(0))
print(bool(""))
print(bool("0"))
print(bool(None))
```

Output:

```
False
False
True
False
```

**`None`** is a special value that means "no value". For example, `discount_code = None` means there is no code yet. `None` is always falsy.

### Real-world example: checking for empty input

```python
name = input("Your name: ")

if name:
    print(f"Hello, {name}.")
else:
    print("No name was entered.")
```

Sample run (the user pressed Enter without typing):

```
Your name: 
No name was entered.
```

If the user presses Enter without typing, `input()` returns `""`. The empty string is falsy, so the `else` branch runs.

---

## 9. The `match` Statement

When you compare one value against several exact options, a **`match` statement** is often clearer than a long `if`/`elif` chain. It needs Python 3.10 or newer.

![match day with day equal to "sat". Python tests the cases from top to bottom. The first case, "sat" or "sun", matches, so it prints Weekend and the other cases are skipped.](images/match-cases.svg)

```python
day = "sat"

match day:
    case "sat" | "sun":
        print("Weekend")
    case "mon":
        print("Start of the working week")
    case _:
        print("Working day")
```

Output:

```
Weekend
```

How it works:

| Part | Meaning |
|---|---|
| `match day:` | `day` is the **subject**: the value being checked |
| `case "sat" \| "sun":` | a **pattern**; `\|` means "or", so this case matches either value |
| `case "mon":` | another pattern, checked only if the earlier cases did not match |
| `case _:` | the **wildcard**; it matches any value, like `else` |

Python checks the cases from top to bottom and runs only the first match. Always put `case _` last.

Use `match` to compare one value with exact options. Use `if`/`elif` for ranges and for conditions on several variables.

---

## 10. Conditional Expressions

When a decision only picks one of two values, you can write it on one line with a **conditional expression**:

![The conditional expression status = "Adult" if age >= 18 else "Minor" with age = 16. Python checks the condition first: 16 >= 18 is False, so it takes the value after else, and status becomes "Minor". "Adult" is not used.](images/conditional-expression.svg)

```
value_if_true if condition else value_if_false
```

```python
age = 16
status = "Adult" if age >= 18 else "Minor"
print(status)
```

Output:

```
Minor
```

This does the same as these four lines:

```python
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
```

Use the one-line form only for a simple choice between two values. For anything more, use a full `if` statement.

---

## 11. Combined Example: Food Delivery Fee

This program works out a delivery fee with these rules:

- Gold members pay no delivery fee.
- Orders of Rs. 199 or more within 5 km have free delivery.
- Other orders within 5 km pay Rs. 30.
- Beyond 5 km, each extra kilometre adds Rs. 8 to the Rs. 30.

```python
order_total = float(input("Order total (Rs.): "))
is_gold_member = input("Gold member? (yes/no): ").strip().lower() == "yes"
distance = float(input("Distance (km): "))

if is_gold_member:
    fee = 0
elif order_total >= 199 and distance <= 5:
    fee = 0
elif distance <= 5:
    fee = 30
else:
    fee = 30 + (distance - 5) * 8

print(f"Delivery fee: Rs. {fee:.2f}")
print(f"You pay: Rs. {order_total + fee:.2f}")
```

Sample run:

```
Order total (Rs.): 150
Gold member? (yes/no): no
Distance (km): 7
Delivery fee: Rs. 46.00
You pay: Rs. 196.00
```

How it works:

1. Line 2 reads the answer, cleans it with `.strip().lower()`, and compares it with `"yes"`. The comparison gives `True` or `False`, which is stored in `is_gold_member`.
2. The user is not a Gold member and the distance is more than 5 km, so the `else` branch runs.
3. The fee is `30 + (7 - 5) * 8`, which is `46`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `if x = 5:` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | `=` stores a value; it cannot compare | `if x == 5:` |
| `if x == 5` | `SyntaxError: expected ':'` | the colon at the end of the header is missing | `if x == 5:` |
| a block line not indented | `IndentationError: expected an indented block after 'if' statement on line N` | the block after `:` has no indentation | indent the block by 4 spaces |
| lines in one block with different indentation | `IndentationError: unindent does not match any outer indentation level` | all lines in a block need the same indentation | use exactly 4 spaces per level |
| `if age > 18:` when 18 should count | no error, but 18 is rejected | `>` leaves out the boundary value | use `>=` |
| `if choice == "yes" or "y":` | no error, but the condition is always true | `"y"` on its own is a non-empty string, which is truthy | `if choice == "yes" or choice == "y":` |
| `if input("Number: ") == 5:` | no error, but the condition is always false | `input()` returns a string, and `"5"` is not equal to `5` | `if int(input("Number: ")) == 5:` |
| a broad condition before a narrow one in `elif` | no error, but later branches never run | the first true branch wins | put the narrowest condition first |

About the `or "y"` mistake: Python reads `choice == "yes" or "y"` as `(choice == "yes") or ("y")`. The string `"y"` is truthy, so the whole condition is always true.

---

## Summary

```python
==  !=  >  <  >=  <=          # comparison operators; each gives True or False
and  or  not                  # logical operators
18 <= age <= 60               # chained comparison

if condition:                 # header ends with a colon
    ...                       # block indented by 4 spaces
elif other_condition:
    ...
else:
    ...

if text:                      # truthy test: True when the string is not empty
    ...

match value:                  # compare one value with patterns
    case "a" | "b":
        ...
    case _:                   # wildcard: any other value
        ...

label = "Adult" if age >= 18 else "Minor"   # conditional expression
```

Falsy values: `False`, `0`, `0.0`, `""`, `None`. Almost everything else is truthy.

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
score = 15
if score > 10:
    print("A")
elif score > 5:
    print("B")
else:
    print("C")
```

**2.** What is the difference between `=` and `==`?

**3.** This code prints `Continuing` even when the user types `no`. Why?

```python
answer = input("Continue? ")
if answer == "yes" or "y":
    print("Continuing")
```

**4.** What are the values of `True and False`, `True or False`, and `not True`?

**5.** Is `""` truthy or falsy? What about `"0"`?

<details>
<summary>Answers</summary>

1. `A`. `15 > 10` is true, so the first branch runs and the rest are skipped, even though `15 > 5` is also true.
2. `=` stores a value under a name. `==` checks whether two values are equal and gives a Boolean.
3. Python reads it as `(answer == "yes") or ("y")`. The string `"y"` is truthy, so the condition is always true. Fix: `answer == "yes" or answer == "y"`.
4. `False`, `True`, `False`.
5. `""` is falsy because it is empty. `"0"` is truthy because it is a non-empty string.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
