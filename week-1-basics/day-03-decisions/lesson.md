# Day 3: Making Decisions

Until now, Python has executed every statement in your scripts from top to bottom. This lesson teaches you how to make a program choose which statements to run, based on conditions. It covers Boolean values, comparison operators, the `if`, `elif` and `else` statements, the logical operators `and`, `or` and `not`, truthy and falsy values, the `match` statement, and the one-line conditional expression. Decision-making is what allows a program to respond differently to different data.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Compare values with comparison operators and explain the result as a Boolean
- Write `if`, `if`/`else` and `if`/`elif`/`else` statements with correct indentation
- Order `elif` branches correctly so that each one can be reached
- Combine conditions with `and`, `or` and `not`, and write chained comparisons
- Use nested `if` statements, and flatten them where possible
- Explain truthy and falsy values and use them to test for empty input
- Use a `match` statement to compare one value against several patterns
- Write a conditional expression on one line

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Boolean** (`bool`) | A data type with exactly two values, `True` and `False` | `is_paid = True` |
| **Comparison operator** | An operator that compares two values and returns a Boolean | `==`, `!=`, `>`, `<=` |
| **Equality operator** (`==`) | The comparison operator that tests whether two values are equal | `age == 20` |
| **Condition** | An expression that Python evaluates as true or false to make a decision | `age >= 18` |
| **`if` statement** | A statement that runs a block only when its condition is true | `if age >= 18:` |
| **Block** | A group of statements that belong together, marked by the same indentation | the lines under `if` |
| **Indentation** | Spaces at the start of a line; in Python they define which block a line belongs to | 4 spaces |
| **Branch** | One of the possible paths through an `if` statement | the `else` block |
| **`elif`** | Short for "else if"; checks another condition when the previous ones were false | `elif temp >= 30:` |
| **`else`** | The branch that runs when no earlier condition was true | `else:` |
| **Logical operator** | An operator that combines or inverts Boolean values: `and`, `or`, `not` | `a and b` |
| **Chained comparison** | Several comparisons written together, such as a range check | `18 <= age <= 60` |
| **Nested `if`** | An `if` statement placed inside the block of another `if` statement | an `if` inside an `if` |
| **Truthy** | A value that Python treats as true in a condition | `"Riya"`, `5` |
| **Falsy** | A value that Python treats as false in a condition | `""`, `0`, `None` |
| **`None`** | A special value that represents "no value" or "nothing yet" | `result = None` |
| **`match` statement** | A statement that compares one value against a series of patterns | `match day:` |
| **Subject** | The value written after `match` that is compared with each pattern | `day` in `match day:` |
| **Pattern** | The value or shape written after `case` that the subject is compared with | `case "sat" \| "sun":` |
| **Wildcard** (`case _`) | A pattern that matches any value; used as the final, default case | `case _:` |
| **Conditional expression** | A one-line expression that selects one of two values based on a condition | `"Adult" if age >= 18 else "Minor"` |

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
3. `f"Rs. {price:.2f}"`. The format specifier `.2f` shows two decimal places.

</details>

---

## 1. Decisions in Real Applications

Most of the behaviour you see in everyday applications is the result of a decision in code:

- If the UPI account balance is less than the amount, the payment is declined.
- If a food order is Rs. 199 or more, delivery is free.
- If the password is entered incorrectly three times, the account is locked.
- If demand is high, a ride-hailing app shows a higher fare.

Each of these rules is written in Python with an `if` statement. Every `if` statement depends on a question with a yes or no answer. In Python, that answer is a Boolean.

---

## 2. Booleans and Comparison Operators

A **Boolean** is a value of type `bool`. There are exactly two Boolean values: `True` and `False`. They are keywords and are always written with a capital first letter: `true` (lowercase) is not a Boolean, and Python reports a `NameError` for it.

A **comparison operator** compares two values and returns a Boolean.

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

String comparison is case-sensitive, so `"chai"` and `"Chai"` are not equal.

### `=` and `==` are different operators

![Left: age = 20 is assignment. It stores 20 under the name age. Right: age == 20 is a comparison. Python looks up age, compares 20 == 20 and gives the Boolean True without changing anything.](images/assign-vs-equals.svg)

- `=` is the **assignment operator**. It binds a name to a value: `age = 20`.
- `==` is the **equality operator**. It compares two values and returns `True` or `False`: `age == 20`.

Confusing these two is one of the most common mistakes in programming. If you write `=` where a comparison is expected, such as `if age = 20:`, Python reports a `SyntaxError`.

---

## 3. The `if` Statement

An **`if` statement** runs a group of statements only when a **condition** is true. A condition is any expression that Python can evaluate as true or false.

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

If `order_total` were `150`, the condition would be `False`, and only the last line would be printed.

### Blocks and indentation

The anatomy of an `if` statement:

![The if statement from the lesson. The header if order_total >= 199: ends with a colon. The two print lines below it are indented by 4 spaces, so they form the block that runs only when the condition is True. print("Done") is back at the left edge, so it is outside the if and always runs.](images/if-block.svg)

```python
if order_total >= 199:          # the header ends with a colon
    print("Free delivery")      # indented: part of the if block
    print("Saving Rs. 30")      # same indentation: same block
print("Done")                   # back at the left margin: outside the if
```

| Part | Meaning |
|---|---|
| `if` | the keyword that starts the statement |
| `order_total >= 199` | the condition |
| `:` | the colon that ends the header line; it is required |
| the indented lines | the **block**: the statements that run when the condition is true |

A **block** is a group of statements that belong together. In Python, a block is defined by **indentation**: the spaces at the start of each line. Every line in a block must have the same indentation. The standard, defined in PEP 8, is 4 spaces. The block ends at the first line that returns to the previous level of indentation.

Many languages use braces `{ }` to mark blocks and treat indentation as optional formatting. In Python, indentation is part of the syntax. If it is wrong, the program either fails with an `IndentationError` or runs with different logic from what you intended. VS Code inserts the 4 spaces automatically when you press Enter after a colon.

---

## 4. `else`: The Alternative Branch

An `if` statement can have an **`else`** clause. Its block runs when the condition is false. Each possible path through the statement is called a **branch**.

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

With `if` and `else`, exactly one of the two branches runs: never both, and never neither. `else` has no condition of its own.

---

## 5. `elif`: More Than Two Branches

![The weather if, elif, else chain checked from top to bottom with temperature equal to 38. 38 is not 40 or more, but it is 30 or more, so the Hot day branch runs. The rest are skipped, even though 38 is also 20 or more.](images/elif-flow.svg)

**`elif`** is short for "else if". It adds another condition to check when the earlier conditions were false. Python tests the conditions from top to bottom, runs the block of the **first** condition that is true, and skips all the remaining branches.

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

`38` is also greater than or equal to `20`, but "Pleasant weather." is not printed. Once a branch has run, Python skips the rest of the statement. This is why the order of the branches matters.

### Ordering branches correctly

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

The second branch can never run: every value that is `>= 90` is also `>= 40`, so the first branch always matches first. When conditions overlap, put the most specific (the narrowest) condition first. Here, that means testing `marks >= 90` before `marks >= 40`.

---

## 6. Logical Operators: `and`, `or`, `not`

![A truth table for a and b, a or b, and not a. a and b is True only when both are True. a or b is True when at least one is True. not a flips a.](images/logic-truth-table.svg)

**Logical operators** combine or invert Boolean values.

| Operator | Result is `True` when | Real-world example |
|---|---|---|
| `and` | both conditions are true | login: the username is correct **and** the password is correct |
| `or` | at least one condition is true | discount: the customer is a student **or** a senior citizen |
| `not` | the condition is false (it inverts the value) | `not is_blocked` |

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

Each side of `and` and `or` must be a complete condition. `choice == "yes" or "y"` does not mean "choice is yes or y". See the Common Errors table for why.

### Chained comparisons

To test whether a value lies within a range, Python lets you write a **chained comparison**, just as in mathematics:

```python
age = 25

if 18 <= age <= 60:
    print("Working age")
```

Output:

```
Working age
```

`18 <= age <= 60` is evaluated as `18 <= age and age <= 60`. The chained form is shorter and easier to read.

---

## 7. Nested `if` Statements

A **nested `if`** is an `if` statement placed inside the block of another `if` statement. The inner condition is checked only when the outer condition is true.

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

Each level of nesting adds 4 more spaces of indentation. Code with three or more levels becomes hard to read. Where possible, combine conditions with `and` to keep the structure flat.

---

## 8. Truthy and Falsy Values

A condition does not have to be a Boolean. Python can evaluate any value in a condition. Values that are treated as true are called **truthy**. Values that are treated as false are called **falsy**.

![Falsy values: False, 0, 0.0, the empty string and None. Truthy values: True, 1, -5, "hi", a string with one space and the string "0".](images/truthy-falsy.svg)

| Falsy values | Truthy values |
|---|---|
| `False` | `True` |
| `0` and `0.0` | every other number, including negative numbers |
| `""` (the empty string) | every non-empty string, including `" "` and `"0"` |
| `None` | most other values |

The built-in function `bool()` shows how Python treats a value:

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

**`None`** is a special value that means "no value". Its type is `NoneType`. It is used, for example, for a variable that has not received real data yet: `discount_code = None`. `None` is always falsy.

### Real-world example: checking for empty input

Truthiness gives a short way to check whether the user left a field empty:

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

If the user presses Enter without typing anything, `input()` returns the empty string `""`, which is falsy, so the `else` branch runs. Forms in web and mobile applications use the same kind of check to reject empty required fields.

---

## 9. The `match` Statement

When you compare one value against several exact options, a **`match` statement** is often clearer than a long `if`/`elif` chain. It was added in Python 3.10.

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
| `match day:` | `day` is the **subject**: the value being tested |
| `case "sat" \| "sun":` | a **pattern**; `\|` means "or", so this case matches either value |
| `case "mon":` | another pattern, tested only if the previous cases did not match |
| `case _:` | the **wildcard** pattern; it matches any value, so it acts like `else` |

Python tests the cases from top to bottom and runs only the first one that matches. Always place `case _` last, because it matches everything.

Use `match` for one value compared with many exact options. Use `if`/`elif` for ranges and for conditions that combine several variables.

---

## 10. Conditional Expressions

Sometimes a decision only chooses between two values. For this, Python has the **conditional expression**, which fits on one line:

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

This is equivalent to the following four lines:

```python
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
```

Use a conditional expression only for a simple choice between two values. For anything longer, a full `if` statement is easier to read.

---

## 11. Combined Example: Food Delivery Fee

This program calculates a delivery fee using the rules of a food delivery app:

- Gold members pay no delivery fee.
- Orders of Rs. 199 or more within 5 km have free delivery.
- Other orders within 5 km pay Rs. 30.
- Beyond 5 km, each extra kilometre costs Rs. 8 on top of the Rs. 30.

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

1. In the second line, `input()` returns the text, method chaining with `.strip().lower()` cleans it, and `== "yes"` compares it. The result of the comparison is a Boolean, so `is_gold_member` holds `True` or `False` directly.
2. The branches are tested in order. The user is not a Gold member, and the distance is more than 5 km, so the `else` branch runs.
3. The fee is `30 + (7 - 5) * 8`, which is `46`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `if x = 5:` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | `=` assigns; it cannot be used as a comparison | `if x == 5:` |
| `if x == 5` | `SyntaxError: expected ':'` | the colon at the end of the header is missing | `if x == 5:` |
| a block line not indented | `IndentationError: expected an indented block after 'if' statement on line N` | the block after `:` has no indentation | indent the block by 4 spaces |
| lines in one block with different indentation | `IndentationError: unindent does not match any outer indentation level` | the lines of a block must all have the same indentation | use exactly 4 spaces per level |
| `if age > 18:` when 18 should qualify | no error, but 18 is rejected | `>` excludes the boundary value | use `>=` |
| `if choice == "yes" or "y":` | no error, but the condition is always true | `"y"` on its own is a non-empty string, which is truthy | `if choice == "yes" or choice == "y":` |
| `if input("Number: ") == 5:` | no error, but the condition is always false | `input()` returns a string, and `"5"` is not equal to `5` | `if int(input("Number: ")) == 5:` |
| a broad condition before a narrow one in `elif` | no error, but later branches never run | the first true branch wins | put the most specific condition first |

The `or "y"` mistake deserves attention. Python evaluates `choice == "yes" or "y"` as `(choice == "yes") or ("y")`. The right-hand side is the string `"y"`, which is truthy, so the whole condition is always true.

---

## Summary

```python
==  !=  >  <  >=  <=          # comparison operators; each returns True or False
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
x = 15
if x > 10:
    print("A")
elif x > 5:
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

1. `A`. `15 > 10` is true, so the first branch runs and the remaining branches are skipped, even though `15 > 5` is also true.
2. `=` is the assignment operator: it binds a name to a value. `==` is a comparison operator: it tests whether two values are equal and returns a Boolean.
3. The condition is evaluated as `(answer == "yes") or ("y")`. The string `"y"` is truthy, so the condition is always true. Fix: `answer == "yes" or answer == "y"`.
4. `False`, `True`, `False`.
5. `""` is falsy, because it is the empty string. `"0"` is truthy, because it is a non-empty string that contains the character zero.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
