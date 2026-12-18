# Day 10: Practice

## Instructions

- Type the code yourself instead of copying it. Writing it out is how the syntax becomes familiar.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are given, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 10 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- Rule for today: no bare `except:` and no `except Exception:`. Catch only the specific types you expect.

---

## Level 1: Fundamentals

### Exercise 1: Safe conversion

Define `to_int(text)`. It returns the text converted to an `int`, or `None` if the conversion fails. This is a common helper when cleaning imported data, where some fields are blank or malformed. Call it on each value in `["42", " 7 ", "-3", "4.5", "abc", ""]` and print the value and the result.

Expected output:

```
'42' -> 42
' 7 ' -> 7
'-3' -> -3
'4.5' -> None
'abc' -> None
'' -> None
```

<details><summary>Hint</summary>

Put `return int(text)` in the `try` block and `return None` in the `except` clause. Which exception does `int()` raise for bad text? Use `!r` in the f-string to show the quotes.

</details>

---

### Exercise 2: Unit price calculator

An order form provides the total price and the number of units as text. For each pair, convert both to `int` and print the unit price, or an error message. Handle `ZeroDivisionError` and `ValueError` in **separate** `except` clauses. For `ValueError`, print the exception's own message.

```python
entries = [("500", "4"), ("500", "0"), ("five hundred", "4"), ("500", "")]
```

Expected output:

```
500 / 4 = 125.0
Error: cannot divide by zero
Error: invalid literal for int() with base 10: 'five hundred'
Error: invalid literal for int() with base 10: ''
```

<details><summary>Hint</summary>

`except ValueError as error:` gives you the exception object. In an f-string, `{error}` shows its message.

</details>

---

### Exercise 3: Predict the flow

Read the code and write down exactly what it prints. Then run it and compare the result with your prediction.

```python
def check(text):
    try:
        number = int(text)
    except ValueError:
        print("A", end=" ")
        return "invalid"
    else:
        print("B", end=" ")
    finally:
        print("C", end=" ")
    return number * 2


for text in ["5", "x"]:
    print(check(text))
```

<details><summary>Expected output (open after predicting)</summary>

```
B C 10
A C invalid
```

</details>

<details><summary>Hint</summary>

For `"x"`, the `except` clause runs `return "invalid"`. Does `finally` still run before the function returns? See section 4 of the lesson.

</details>

---

## Level 2: Application

### Exercise 4: Price input that never crashes

Define `read_price(prompt)`. It asks repeatedly until the user enters a valid price, then returns it as a `float`. A valid price is a number that is zero or more. Use one message for text that is not a number and another for a negative number. After the function returns, print the price with two decimal places.

Sample run:

```
Price: abc
  'abc' is not a number. Try again.
Price: -20
  The price cannot be negative.
Price:
  '' is not a number. Try again.
Price: 149.50
Saved price: Rs. 149.50
```

<details><summary>Hint 1</summary>

Follow `read_int()` in section 9 of the lesson: `while True`, a small `try` block around the conversion, `continue` after a failed conversion, and `return` only when every rule is met.

</details>

<details><summary>Hint 2</summary>

`float()` raises the same exception type as `int()` when the text is not a number.

</details>

---

### Exercise 5: Guard clauses that raise

Define `create_user(username, age)`. It returns a dictionary `{"username": ..., "age": ...}`, or raises a `ValueError` with the message shown below when:

- the username is shorter than 3 or longer than 15 characters
- the username contains anything other than letters and digits
- the age is outside the range 13 to 100

Loop over the list below. Print `Error: ` and the message for a failure, and use an `else` clause to print the success message.

```python
signups = [("riya24", 24), ("ab", 30), ("arjun mehta", 22), ("meera", 12), ("kabir", 35)]
```

Expected output:

```
Created user riya24 (24)
Error: Username must be 3 to 15 characters, got 'ab'
Error: Username must contain only letters and digits, got 'arjun mehta'
Error: Age must be from 13 to 100, got 12
Created user kabir (35)
```

<details><summary>Hint 1</summary>

Each rule is one guard clause: `if <rule is broken>: raise ValueError(...)`. A chained comparison (Day 3) such as `13 <= age <= 100` checks a range.

</details>

<details><summary>Hint 2</summary>

`text.isalnum()` returns `True` only if every character is a letter or a digit. A space makes it `False`.

</details>

---

### Exercise 6: Bank account with custom exceptions

Define a base exception `BankError` and two subclasses, `InsufficientFundsError` and `InvalidAmountError`. Then define `deposit(balance, amount)` and `withdraw(balance, amount)`. Each returns the new balance, or raises `InvalidAmountError` for an amount of zero or less, and `withdraw()` raises `InsufficientFundsError` when the amount is more than the balance.

Store the two functions in a dictionary (a dispatch table, Day 9). Start from a balance of `0` and process the operations below. An unknown operation raises a `ValueError`.

```python
operations = [("deposit", 1000), ("withdraw", 300), ("withdraw", 5000),
              ("deposit", -50), ("transfer", 100)]
```

Expected output:

```
deposit 1000: balance Rs. 1000
withdraw 300: balance Rs. 700
withdraw 5000: failed (InsufficientFundsError: Balance Rs. 700 is less than Rs. 5000)
deposit -50: failed (InvalidAmountError: Amount must be positive, got -50)
transfer 100: failed (ValueError: Unknown operation 'transfer')
Final balance: Rs. 700
```

<details><summary>Hint 1</summary>

A custom exception needs only two lines: `class BankError(Exception):` and a docstring.

</details>

<details><summary>Hint 2</summary>

One `except (BankError, ValueError) as error:` clause can handle every failure. `type(error).__name__` gives the class name. A failed operation never reaches the assignment, so the balance stays the same.

</details>

---

## Level 3: Challenge

### Exercise 7: Report every problem in a form

A sign-up form should report **all** its problems at once, not only the first. Define a base exception `ValidationError` and three subclasses: `EmptyFieldError`, `InvalidPhoneError` and `InvalidEmailError`. Write one validator function per field, each raising the matching exception. Then write `validate_signup(form)`. It calls every validator, catches each `ValidationError` and returns a list of problem descriptions.

Rules: the name must not be empty or only spaces; the phone must be exactly 10 digits; the email must contain `@`.

```python
forms = [
    {"name": "Riya", "phone": "9876543210", "email": "riya@example.com"},
    {"name": "  ", "phone": "98765", "email": "riya.example.com"},
]
```

Expected output:

```
Form 1: valid
Form 2: 3 problem(s)
  - EmptyFieldError: name is required
  - InvalidPhoneError: phone must have 10 digits, got '98765'
  - InvalidEmailError: email must contain '@', got 'riya.example.com'
```

<details><summary>Hint 1</summary>

If all three validators run inside one `try` block, the first exception skips the other two. Each call needs its own `try` statement.

</details>

<details><summary>Hint 2</summary>

Functions are objects (Day 9). A list of `(validator, field_name)` pairs lets one loop call all three validators.

</details>

---

### Exercise 8: Repair the error handling

This function should average product ratings. It contains deliberate bugs: as written, it prints `0` for all three calls. Run it, then rewrite it so that:

- invalid ratings are skipped with the message `Skipping invalid rating: '<value>'`
- an empty list, or a list with no valid ratings, returns `None`
- there is no bare `except:`, and the `try` block contains only the conversion

```python
def average_rating(ratings):
    try:
        total = 0
        for rating in ratings:
            total += int(rating)
        return total / len(ratigns)
    except:
        return 0


print(average_rating(["4", "5", "3"]))
print(average_rating(["4", "five", "3"]))
print(average_rating([]))
```

Expected output after the repair:

```
4.0
Skipping invalid rating: 'five'
3.5
None
```

<details><summary>Hint 1</summary>

Before fixing anything, remove the `try` and `except` lines temporarily and run the function. The traceback shows a bug that the bare `except` was hiding. Describe it in a comment.

</details>

<details><summary>Hint 2</summary>

Collect the valid ratings in a list, with a `try` statement around each conversion inside the loop. After the loop, a guard clause handles the empty case before dividing.

</details>

---

## Project: Safe Calculator

Build `my-code/safe_calculator.py`, a command-line calculator that reads expressions such as `12 * 4`. It must handle **any** input without stopping on a traceback.

### Requirements

- [ ] An expression has exactly three parts separated by spaces: a number, an operator and a number. Convert both numbers with `float()`, so decimals work
- [ ] The operators `+`, `-`, `*`, `/`, `%` and `**` are stored in a dispatch table that maps each operator to a function
- [ ] Custom exceptions: a base class `CalculatorError` and the subclasses `InvalidNumberError`, `UnknownOperatorError` and `FormatError`
- [ ] `parse_expression(text)` returns `(number, operator, number)` or raises one of the custom exceptions. It never prints
- [ ] `calculate(a, operator, b)` returns the result. It converts `ZeroDivisionError` into a `CalculatorError` with the message `cannot divide by zero`, using exception chaining
- [ ] The command `history` lists the successful calculations; the command `quit` exits
- [ ] `Ctrl + C` and end of input exit with `Goodbye.` instead of a traceback
- [ ] The program contains no bare `except:` and no `except Exception:`

### Sample run

```
SAFE CALCULATOR
Enter: number operator number (for example 12 * 4)
Commands: history, quit
> 12 * 4
= 48.0
> 7 / 0
Error: cannot divide by zero
> 5 x 3
Error: unknown operator 'x'. Use one of: + - * / % **
> ten + 2
Error: 'ten' is not a number
> 8+2
Error: write the expression as: number operator number
> 2 ** 10
= 1024.0
> history
1. 12 * 4 = 48.0
2. 2 ** 10 = 1024.0
> quit
Goodbye.
```

<details><summary>Hint 1</summary>

`text.split()` splits on spaces. If the result does not have exactly three items, raise `FormatError`. Unpack the three items only after that check.

</details>

<details><summary>Hint 2</summary>

The dispatch table can map each operator to a lambda, for example `"+": lambda a, b: a + b`. Use `in` on the dictionary to spot an unknown operator, and `" ".join(OPERATIONS)` to list the valid ones.

</details>

<details><summary>Hint 3</summary>

In the main loop, one `except CalculatorError as error:` clause handles every expected problem. An `else` clause prints the result and adds it to the history. Wrap the whole loop in a second `try` statement that catches `(KeyboardInterrupt, EOFError)`.

</details>

### Testing checklist

Enter each of these and check that none produces a traceback: an empty line, `abc`, `1 + `, `1 + 2 + 3`, `5 / 0`, `5 % 0`, `2 ** -1`, `-3 * -3` and `1e3 + 1`. Then press `Ctrl + C`. The input `10 ** 1000` is covered in Extension 1.

### Extensions

1. `10 ** 1000` raises `OverflowError`, because the result is too large for a `float`. Catch it in `calculate()` and raise a `CalculatorError` with the message `the result is too large`.
2. Display whole-number results without `.0`, so that `12 * 4` shows `= 48`. Look up the float method `is_integer()`.
3. Allow the word `ans` in place of a number, meaning the previous result. If there is no previous result, raise a `CalculatorError` with a clear message.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with hints
- [ ] Exercise 8: the hidden bug found and described in a comment
- [ ] Safe Calculator built and every input in the testing checklist tried
- [ ] No bare `except:` anywhere in today's code
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send `Day 10 review` together with your code.

Next: [Day 11: File Input and Output (Text, CSV, JSON)](../day-11-files/lesson.md)
