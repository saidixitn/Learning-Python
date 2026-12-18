# Day 3: Making Decisions

Until now, every script has run each statement once, from top to bottom. Today's topic is **conditional execution**: running a statement only when a condition holds. Validation rules, pricing rules, access checks and data-cleaning steps are all written this way.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Compare values with comparison operators and read the Boolean result
- Write `if`, `if`/`else` and `if`/`elif`/`else` statements with correct indentation
- Order `elif` branches so that each one can be reached
- Combine conditions with `and`, `or` and `not`, and explain short-circuit evaluation
- Write nested `if` statements, and flatten them where possible
- Use truthiness to test for empty values
- Use a `match` statement to compare one value against several literal options
- Write a conditional expression

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Boolean** (`bool`) | The type with exactly two values, `True` and `False` | `is_paid = True` |
| **Comparison operator** | An operator that compares two values and returns a Boolean | `==`, `!=`, `>`, `<=` |
| **Equality operator** (`==`) | Returns `True` when two values are equal | `age == 20` |
| **Boolean expression** | An expression that evaluates to `True` or `False` | `total >= 199` |
| **Condition** | The Boolean expression that decides whether a block runs | `age >= 18` in `if age >= 18:` |
| **`if` statement** | A compound statement that runs its block only when its condition is true | `if age >= 18:` |
| **Header** | The first line of a compound statement; it ends with a colon | `if age >= 18:` |
| **Block** | The statements that belong to a header, marked by the same indentation | the lines under `if` |
| **Indentation** | Leading spaces on a line; Python uses them to decide which block a statement belongs to | 4 spaces per level |
| **Branch** | One of the alternative paths in an `if` statement | the `else` block |
| **`elif`** | Short for "else if"; a further condition tested only when all earlier conditions were false | `elif temp >= 30:` |
| **`else`** | The branch that runs when no earlier condition was true; it has no condition | `else:` |
| **Logical operator** | `and`, `or` and `not`, which combine or negate conditions | `a and b` |
| **Short-circuit evaluation** | `and` and `or` stop evaluating as soon as the result is known | in `False and x`, `x` is never evaluated |
| **Chained comparison** | Several comparisons written in one expression, commonly a range check | `18 <= age <= 60` |
| **Nested `if`** | An `if` statement inside the block of another `if` statement | an `if` inside an `if` |
| **Truthiness** | Whether a value counts as true or false when used as a condition | `bool("")` is `False` |
| **Truthy** | A value that counts as true in a condition | `"Riya"`, `5` |
| **Falsy** | A value that counts as false in a condition | `""`, `0`, `None` |
| **`None`** | The single value of type `NoneType`, used to mean "no value" | `discount_code = None` |
| **`match` statement** | A statement that compares one value against a series of patterns | `match day:` |
| **Subject** | The value after `match` that the patterns are tested against | `day` in `match day:` |
| **Pattern** | What follows `case`; the subject is tested against it | `case "sat" \| "sun":` |
| **Wildcard** (`case _`) | A pattern that matches any value; placed last as the default | `case _:` |
| **Conditional expression** | An expression that evaluates to one of two values depending on a condition | `"Adult" if age >= 18 else "Minor"` |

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
3. `f"Rs. {price:.2f}"`. The `.2f` format specifier shows two decimal places.

</details>

---

## 1. Decisions in Real Applications

Most business rules are conditions. A payment service declines a transaction when the balance is lower than the amount. A food delivery app waives the delivery fee when the order total is Rs. 199 or more. A login system locks an account after three failed attempts. A data pipeline drops a row when a required field is empty.

Each of these rules reduces to a question with a yes-or-no answer. In Python, that answer is a Boolean value, and the rule is written as an `if` statement that runs code only when the answer is `True`.

---

## 2. Booleans and Comparison Operators

A **Boolean** is a value of type `bool`, which has exactly two values: `True` and `False`. Both are keywords and must be written with a capital first letter; `true` is an ordinary name, and using it gives a `NameError`. Booleans are the result of every comparison and the input to every `if` statement.

A **comparison operator** compares two values and returns a Boolean. An expression that evaluates to a Boolean is called a **Boolean expression**.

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
print("pune" == "Pune")
print(type(age >= 18))
```

Output:

```
True
False
<class 'bool'>
```

String comparison is case-sensitive, so `"pune"` and `"Pune"` are different values. When comparing text typed by a user or read from a file, normalise it first, for example with `.strip().lower()`.

### `=` and `==` are different operators

`=` is the assignment operator: it binds a name to a value and produces no result. `==` is a comparison operator: it evaluates both sides and returns `True` or `False` without changing anything.

![Left: age = 20 is assignment. It binds the name age to the value 20. Right: age == 20 is a comparison. Python looks up age, evaluates 20 == 20 and returns the Boolean True without changing anything.](images/assign-vs-equals.svg)

- `age = 20` makes the name `age` refer to `20`.
- `age == 20` asks whether `age` currently equals `20`.

Writing `if age = 20:` is a `SyntaxError`, because an assignment statement cannot be used as a condition.

---

## 3. The `if` Statement

An **`if` statement** runs a block of code only when its **condition** evaluates to `True`. When the condition is `False`, Python skips the block and continues with the next statement after it.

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

With `order_total = 150`, the condition is `False`, the indented line is skipped, and only `Thank you for your order` is printed.

### Blocks and indentation

An `if` statement is a **compound statement**: a header line followed by a block. The **header** starts with the keyword `if`, contains the condition, and ends with a colon. The **block** is the group of statements that runs when the condition is true.

![The if statement from the lesson. The header if order_total >= 199: ends with a colon. The two print lines below it are indented by 4 spaces, so they form the block that runs only when the condition is True. print("Done") is back at the left edge, so it is outside the if and always runs.](images/if-block.svg)

```python
if order_total >= 199:          # header: ends with a colon
    print("Free delivery")      # indented: part of the block
    print("Saving Rs. 30")      # same indentation: same block
print("Done")                   # back at the left margin: outside the if
```

| Part | Meaning |
|---|---|
| `if` | the keyword that starts the statement |
| `order_total >= 199` | the condition |
| `:` | ends the header; it is required |
| the indented lines | the **block** that runs when the condition is true |

Python uses **indentation**, the spaces at the start of a line, to decide which block a statement belongs to. PEP 8, the official style guide, specifies 4 spaces per level. The block ends at the first line that returns to the previous indentation level.

Indentation is part of Python's syntax, not formatting. Inconsistent indentation causes an `IndentationError`, and a line indented to the wrong level silently changes what the program does. Editors such as VS Code insert 4 spaces automatically after a line that ends with a colon.

---

## 4. `else`: The Alternative Branch

An `if` statement can include an **`else`** clause, whose block runs when the condition is `False`. Each possible path through the statement is called a **branch**. With `if` and `else`, exactly one of the two branches runs.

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

`else` has no condition of its own. It covers every case that the `if` condition does not.

---

## 5. `elif`: More Than Two Branches

![The weather if, elif, else chain checked from top to bottom with temperature equal to 38. 38 is not 40 or more, but it is 30 or more, so the Hot day branch runs. The rest are skipped, even though 38 is also 20 or more.](images/elif-flow.svg)

**`elif`** (short for "else if") adds another condition to an `if` statement. Python tests the conditions from top to bottom, runs the block of the **first** condition that is true, and skips all remaining branches. An optional `else` at the end handles the case where none of the conditions is true.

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

`38 >= 20` is also true, but `Pleasant weather.` is not printed, because the chain stops after the first true condition. This is why the order of the branches matters.

### Ordering branches correctly

When conditions overlap, put the narrowest one first. The following code is the wrong way round:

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

The `Distinction` branch can never run. Every mark of 90 or more is also 40 or more, so for those marks the first condition is already true and the chain stops there. The correct order tests `marks >= 90` before `marks >= 40`. Code like this raises no error, so the only way to catch it is to test each branch with suitable input.

---

## 6. Logical Operators: `and`, `or`, `not`

A **logical operator** combines conditions (`and`, `or`) or negates one (`not`). They let one `if` statement express rules such as "the user is verified and the cart is not empty".

![A truth table for a and b, a or b, and not a. a and b is True only when both are True. a or b is True when at least one is True. not a flips a.](images/logic-truth-table.svg)

| Operator | Result is `True` when | Real-world example |
|---|---|---|
| `and` | both conditions are true | refund: the order was delivered **and** the request is within 7 days |
| `or` | at least one condition is true | concession: the customer is a student **or** a senior citizen |
| `not` | the condition is false; it inverts the value | `not is_blocked` |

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

Each operand of `and` and `or` is a complete Boolean expression. Python evaluates each operand to `True` or `False`, then combines the results.

![Left: the refund check with status = "delivered" and days_since_delivery = 3. status == "delivered" is True and days_since_delivery <= 7 is True, so True and True gives True and Refund approved prints. Right: the discount check with is_student = False and age = 67. is_student is False and 67 >= 60 is True, so False or True gives True and 50% discount applied prints.](images/and-or-steps.svg)

```python
status = "delivered"
days_since_delivery = 3

if status == "delivered" and days_since_delivery <= 7:
    print("Refund approved")
else:
    print("Refund not available")
```

Output:

```
Refund approved
```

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

A common mistake is to write `choice == "yes" or "y"` and expect it to mean "choice is yes or y". The right-hand operand must also be a full comparison: `choice == "yes" or choice == "y"`. The Common Errors table below explains what the incorrect version does.

### Short-circuit evaluation

`and` and `or` use **short-circuit evaluation**: they stop as soon as the result is known. In `A and B`, if `A` is false the whole expression is false, so `B` is never evaluated. In `A or B`, if `A` is true, `B` is never evaluated.

This is used to guard an operation that would otherwise fail:

```python
quantity = 0
total = 0

if quantity > 0 and total / quantity > 100:
    print("High average price")
else:
    print("No items, or average price is Rs. 100 or less")
```

Output:

```
No items, or average price is Rs. 100 or less
```

`quantity > 0` is `False`, so Python never evaluates `total / quantity`, and no `ZeroDivisionError` occurs. Put the guard condition first.

### Chained comparisons

A **chained comparison** writes several comparisons in one expression. It is the standard way to check that a value lies within a range:

```python
age = 25

if 18 <= age <= 60:
    print("Working age")
```

Output:

```
Working age
```

`18 <= age <= 60` is equivalent to `18 <= age and age <= 60`, but it is shorter and reads like the mathematical notation.

---

## 7. Nested `if` Statements

A **nested `if`** is an `if` statement inside the block of another `if` statement. The inner condition is evaluated only when the outer condition is true, which suits rules that have a natural order: first check access, then check the request.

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

Each level of nesting adds 4 spaces of indentation. More than two or three levels make code hard to read and review. When the branches do not need separate messages, combine the conditions with `and` to keep the code flat: `if pin_is_correct and withdrawal <= balance:`.

---

## 8. Truthy and Falsy Values

A condition does not have to be a Boolean. Python accepts any value as a condition and decides whether it counts as true or false; this property is called **truthiness**. Values that count as true are **truthy**, and values that count as false are **falsy**. The rule for the built-in types is that zero, empty and `None` are falsy.

![Falsy values: False, 0, 0.0, the empty string and None. Truthy values: True, 1, -5, "hi", a string with one space and the string "0".](images/truthy-falsy.svg)

| Falsy values | Truthy values |
|---|---|
| `False` | `True` |
| `0` and `0.0` | every other number, including negative numbers |
| `""` (the empty string) | every non-empty string, including `" "` and `"0"` |
| `None` | most other values |

Empty lists and dictionaries (Days 5 and 6) are also falsy. The built-in function `bool()` returns the truth value of any object:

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

**`None`** is a special value that represents the absence of a value. For example, `discount_code = None` records that no discount code was entered. `None` is always falsy.

### Real-world example: checking for empty input

```python
name = input("Your name: ").strip()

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

When the user presses Enter without typing, `input()` returns `""`. Calling `.strip()` first also turns input that contains only spaces into `""`. The empty string is falsy, so the `else` branch runs. `if name:` is the idiomatic way to write `if name != "":`.

---

## 9. The `match` Statement

A **`match` statement** compares one value, the **subject**, against a series of **patterns** and runs the block of the first pattern that matches. For one value checked against several literal options, it is clearer than a long `if`/`elif` chain. It requires Python 3.10 or newer.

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

| Part | Meaning |
|---|---|
| `match day:` | `day` is the **subject**: the value being tested |
| `case "sat" \| "sun":` | a **pattern**; `\|` combines alternatives, so this case matches either value |
| `case "mon":` | another pattern, tested only if the earlier cases did not match |
| `case _:` | the **wildcard**; it matches any value, so it acts as the default |

Python tests the cases from top to bottom and runs only the first match. `case _` must come last, because any case after it can never be reached.

Use `match` to compare one value against exact options, such as a command name or a status code. Use `if`/`elif` for ranges and for conditions that involve several variables.

---

## 10. Conditional Expressions

A **conditional expression** evaluates to one of two values depending on a condition. Because it is an expression, it can be used on the right side of an assignment, as a function argument or inside an f-string.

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

Python evaluates the condition first and then evaluates only the selected value. The example is equivalent to this `if` statement:

```python
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
```

Use a conditional expression only for a simple choice between two values. When either branch needs more than one value or statement, use a full `if` statement.

---

## 11. Combined Example: Food Delivery Fee

This program calculates a delivery fee from these rules:

- Gold members pay no delivery fee.
- Orders of Rs. 199 or more within 5 km have free delivery.
- Other orders within 5 km pay Rs. 30.
- Beyond 5 km, each additional kilometre adds Rs. 8 to the Rs. 30.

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

1. Line 2 normalises the answer with `.strip().lower()` and compares it with `"yes"`. The comparison returns a Boolean, which is stored in `is_gold_member`. Storing a condition in a well-named variable makes the `if` statement that uses it easier to read.
2. The customer is not a Gold member and the distance is more than 5 km, so the first three conditions are false and the `else` branch runs.
3. The fee is `30 + (7 - 5) * 8`, which is `46.0`.

The rules are tested in order of priority: the membership rule overrides the others, so it comes first.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `if x = 5:` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | `=` is assignment, which cannot be used as a condition | `if x == 5:` |
| `if x == 5` | `SyntaxError: expected ':'` | the header is missing its colon | `if x == 5:` |
| a block line not indented | `IndentationError: expected an indented block after 'if' statement on line N` | the block after the colon has no indentation | indent the block by 4 spaces |
| lines in one block with different indentation | `IndentationError: unindent does not match any outer indentation level` | every statement in a block needs the same indentation | use exactly 4 spaces per level |
| `if age > 18:` when 18 should qualify | no error, but 18 is rejected | `>` excludes the boundary value | use `>=` |
| `if choice == "yes" or "y":` | no error, but the condition is always true | `"y"` on its own is a non-empty string, which is truthy | `if choice == "yes" or choice == "y":` |
| `if input("Number: ") == 5:` | no error, but the condition is always false | `input()` returns a string, and `"5"` is not equal to `5` | `if int(input("Number: ")) == 5:` |
| a broad condition before a narrow one in an `elif` chain | no error, but later branches never run | only the first true branch runs | test the narrowest condition first |

Python reads `choice == "yes" or "y"` as `(choice == "yes") or ("y")`. When the comparison is false, `or` evaluates its right operand, the string `"y"`, which is truthy, so the `if` block always runs.

---

## Summary

```python
==  !=  >  <  >=  <=          # comparison operators; each returns True or False
and  or  not                  # logical operators; and/or short-circuit
18 <= age <= 60               # chained comparison

if condition:                 # header ends with a colon
    ...                       # block indented by 4 spaces
elif other_condition:         # tested only if every earlier condition was false
    ...
else:                         # runs when no condition was true
    ...

if text:                      # truthiness test: True when the string is not empty
    ...

match value:                  # compare one value against patterns
    case "a" | "b":
        ...
    case _:                   # wildcard: any other value
        ...

label = "Adult" if age >= 18 else "Minor"   # conditional expression
```

Falsy values: `False`, `0`, `0.0`, `""`, `None`, and empty containers. Almost everything else is truthy.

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
2. `=` binds a name to a value. `==` compares two values and returns a Boolean.
3. Python reads the condition as `(answer == "yes") or ("y")`. The string `"y"` is truthy, so the condition is always true. Fix: `answer == "yes" or answer == "y"`.
4. `False`, `True`, `False`.
5. `""` is falsy because it is empty. `"0"` is truthy because it is a non-empty string; its content does not matter.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
