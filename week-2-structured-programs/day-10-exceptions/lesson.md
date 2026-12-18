# Day 10: Exception Handling

On Day 7 you learned to read a traceback after a crash. Today you learn to stop the crash from happening.

Real programs meet problems they cannot control: a user types letters instead of a number, a file is missing, a network request times out. **Exception handling** means catching the error while the program runs and responding to it, for example by showing a clear message or asking again.

You will also raise exceptions yourself and define your own exception types.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Handle exceptions with `try` and `except`, catching only the types you expect
- Use `as`, `else` and `finally`
- Explain why a bare `except:` hides problems
- Follow an exception up through function calls
- Raise, re-raise and chain exceptions, and define your own
- Write an input loop that never crashes
- Choose between checking first (LBYL) and trying first (EAFP)

## Key Terms

Terms from earlier days used today: exception, `ValueError` and `TypeError` (Day 2), `KeyboardInterrupt` (Day 4), `IndexError` (Day 5), `KeyError` (Day 6), traceback (Day 7), early return (Day 8).

| Term | Meaning | Example |
|---|---|---|
| **Exception handling** | Catching an exception while the program runs and responding to it instead of crashing | `try: ... except ValueError: ...` |
| **`try` block** | The code under `try:` that might raise an exception | `age = int(text)` |
| **`except` clause** | A block that runs when the `try` block raises the type it names | `except ValueError:` |
| **Exception object** | The object that describes one error, including its message; `as` gives it a name | `except ValueError as error:` |
| **`ZeroDivisionError`** | The exception raised when a number is divided by zero | `10 / 0` |
| **`else` clause** | Runs only if the `try` block raised no exception | `else: print("Saved.")` |
| **`finally` clause** | Always runs, whether or not an exception happened | `finally: print("Closed.")` |
| **Exception hierarchy** | The family tree of exception types; a general (base) class includes its more specific subclasses | `LookupError` includes `KeyError` |
| **Bare `except`** | An `except` with no type; it catches everything, even `Ctrl + C` | `except:` |
| **Propagation** | An uncaught exception moving up the chain of function calls (the call stack) | a `ValueError` passing from `parse_quantity()` to `checkout()` |
| **`raise` statement** | Raises an exception on purpose | `raise ValueError("Amount must be positive")` |
| **Guard clause** | A check at the start of a function that stops early when the input is invalid | `if amount <= 0: raise ValueError(...)` |
| **Custom exception** | An exception class you define for your own program | `class InsufficientFundsError(Exception):` |
| **Exception chaining** | Raising a new exception that records the original one as its cause | `raise ConfigError("...") from error` |
| **`EOFError`** | Raised by `input()` when the input ends (`Ctrl + D` on macOS and Linux, `Ctrl + Z` then `Enter` on Windows) | closing the input of a menu program |
| **LBYL** | "Look Before You Leap": check first, then act | `if item in prices:` |
| **EAFP** | "Easier to Ask Forgiveness than Permission": act first, then handle the failure | `try: prices[item]` |

## Recall

1. Which line of a traceback should you read first, and what two things does it tell you?
2. With `nums = [3, -1, 0, 5]`, what does `[n for n in nums if n > 0]` produce?
3. What happens when a function runs a `return` statement in the middle of its body?

<details>
<summary>Answers</summary>

1. The last line. It gives the error type (for example `ValueError`) and the error message (Day 7).
2. `[3, 5]`. The `if` at the end keeps only the positive numbers (Day 9).
3. The function ends at once and sends the value back. The rest of the body does not run (Day 8).

</details>

---

## 1. Why Handle Exceptions

Look at this line from a sign-up form:

```python
age = int("twenty")
print("Saved.")
```

Output (last line of the error):

```
ValueError: invalid literal for int() with base 10: 'twenty'
```

One bad value stops the whole program.

| Without exception handling | With exception handling |
|---|---|
| The program stops at the first problem | The program responds and carries on |
| The user sees a traceback | The user sees a clear message, such as `Enter the age as a number` |
| One bad record stops a batch of 10,000 | The bad record is reported, and the other 9,999 are processed |

Real-world example: when a payment fails in a banking app, the app does not close. It catches the exception and shows "Payment failed. Please try again."

---

## 2. `try` and `except`

A `try` statement runs some code and says what to do if that code raises an exception:

![The same try statement run with two inputs. With text = "twenty": age = int(text) fails, so print(f"Age: {age}") is skipped, the except ValueError block runs, and the output is Enter the age as a number, for example 24. then Program continues. With text = "24": the whole try block runs, the except block is skipped, and the output is Age: 24 then Program continues.](images/try-skip.svg)

```python
text = "twenty"

try:
    age = int(text)
    print(f"Age: {age}")
except ValueError:
    print("Enter the age as a number, for example 24.")

print("Program continues.")
```

Output:

```
Enter the age as a number, for example 24.
Program continues.
```

How it works:

1. Python runs the **`try` block**. `int(text)` raises a `ValueError`, so Python stops there. `print(f"Age: {age}")` never runs.
2. The **`except` clause** names `ValueError`, so its block runs. The exception is **caught**.
3. The program continues after the `try` statement.

With `text = "24"`, the whole `try` block runs and the `except` clause is skipped. The output is `Age: 24`, then `Program continues.`

### Only the named type is caught

An `except` clause catches only the type it names (and its subclasses, see section 5). Any other exception still crashes the program:

```python
try:
    result = 10 / 0
except ValueError:
    print("Invalid value.")
```

Output (last line of the error):

```
ZeroDivisionError: division by zero
```

Dividing by zero raises a **`ZeroDivisionError`**, not a `ValueError`, so the handler does not run. This is good: you catch the errors you expect, and anything unexpected still shows a traceback.

---

## 3. Handling Several Exception Types

A `try` statement can have several `except` clauses. Python checks them from top to bottom and runs **only the first one** that matches.

![The loop runs three entries through the same try statement. ("1200", "4") raises nothing and prints Average: 300.0. ("1200", "zero") raises ValueError, which the first except clause matches, printing Not a number: 'zero'. ("1200", "0") raises ZeroDivisionError, which skips the first clause and matches the second, printing The item count cannot be zero.](images/except-order.svg)

Example: a shop form works out the average price per item.

```python
entries = [("1200", "4"), ("1200", "zero"), ("1200", "0")]

for total_text, count_text in entries:
    try:
        average = int(total_text) / int(count_text)
        print(f"Average: {average}")
    except ValueError:
        print(f"Not a number: {count_text!r}")
    except ZeroDivisionError:
        print("The item count cannot be zero.")
```

Output:

```
Average: 300.0
Not a number: 'zero'
The item count cannot be zero.
```

When two types need the same response, list them in a tuple. Always write the parentheses:

```python
for count_text in ["zero", "0"]:
    try:
        print(1200 / int(count_text))
    except (ValueError, ZeroDivisionError):
        print(f"Invalid item count: {count_text!r}")
```

Output:

```
Invalid item count: 'zero'
Invalid item count: '0'
```

### The exception object

Every exception is an object. Writing `as error` gives it a name, so you can read its type and message:

```python
try:
    int("12.5")
except ValueError as error:
    print(f"Error type: {type(error).__name__}")
    print(f"Message: {error}")
```

Output:

```
Error type: ValueError
Message: invalid literal for int() with base 10: '12.5'
```

`type(error).__name__` gives the type's name, and `{error}` gives the message. The name `error` exists only inside the `except` clause. Python deletes it when the clause ends.

---

## 4. `else` and `finally`

The full `try` statement has four parts:

![How try, except, else and finally run. Python runs the try block. If an error happens, except runs. If not, else runs. finally runs in both cases.](images/try-flow.svg)

```
try:
    code that might raise an exception
except SomeError:
    runs if SomeError was raised in the try block
else:
    runs only if the try block raised no exception
finally:
    always runs, last
```

Example: a payment screen that must always be closed.

```python
def process_payment(amount_text):
    print(f"Processing {amount_text!r}")
    try:
        amount = int(amount_text)
    except ValueError:
        print("  except : invalid amount")
    else:
        print(f"  else   : charged Rs. {amount}")
    finally:
        print("  finally: payment screen closed")


process_payment("499")
process_payment("4ninety9")
```

Output:

```
Processing '499'
  else   : charged Rs. 499
  finally: payment screen closed
Processing '4ninety9'
  except : invalid amount
  finally: payment screen closed
```

### Why use `else`

Putting the charge in `else` keeps the `try` block small. Then a bug in the charge code cannot be hidden by the handler meant for `int()`. The rule: **put only the lines that can fail inside `try`.**

### Why use `finally`

`finally` runs in every case, even after `return`. Use it for clean-up, such as closing a file or a connection.

```python
def fetch_report():
    try:
        return "report data"
    finally:
        print("Connection closed")


print(fetch_report())
```

Output:

```
Connection closed
report data
```

When the exception is not caught, `finally` still runs, and then the exception carries on:

```python
try:
    print("Connecting to the database")
    result = 10 / 0
finally:
    print("Connection closed")
```

Output (the printed lines, then the last line of the error):

```
Connecting to the database
Connection closed
ZeroDivisionError: division by zero
```

On Day 11, the `with` statement uses the same idea to close files for you.

| Clause | No exception | Exception caught | Exception not caught |
|---|---|---|---|
| `try` block | runs completely | runs up to the failing line | runs up to the failing line |
| `except` | skipped | runs | skipped |
| `else` | runs | skipped | skipped |
| `finally` | runs | runs | runs, then the exception continues |

---

## 5. The Exception Hierarchy

Each exception type is a class (a type, like `int` or `str`). The classes form a family tree, with general classes above specific ones:

![Part of the exception family tree. BaseException is at the top. Exception sits under it, with ValueError, TypeError, LookupError and OSError below. KeyError and IndexError are kinds of LookupError. FileNotFoundError is a kind of OSError.](images/exception-tree.svg)

```
BaseException
 +-- KeyboardInterrupt
 +-- SystemExit
 +-- Exception
      +-- ArithmeticError
      |    +-- ZeroDivisionError
      +-- LookupError
      |    +-- IndexError
      |    +-- KeyError
      +-- NameError
      |    +-- UnboundLocalError
      +-- OSError
      |    +-- FileNotFoundError
      +-- AttributeError
      +-- TypeError
      +-- ValueError
```

A class higher up is a **base class** of the ones below it, and those are its **subclasses**. `KeyError` is a subclass of `LookupError`.

**An `except` clause catches the named class and all of its subclasses.**

```python
stock = {"rice": 40}
orders = ["rice", "sugar"]

try:
    print(stock[orders[1]])
except LookupError as error:
    print(f"Lookup failed: {type(error).__name__} {error}")
```

Output:

```
Lookup failed: KeyError 'sugar'
```

`except LookupError` would also catch an `IndexError`. The function `issubclass()` checks these links:

```python
print(issubclass(KeyError, LookupError))
print(issubclass(ZeroDivisionError, ArithmeticError))
print(issubclass(KeyboardInterrupt, Exception))
```

Output:

```
True
True
False
```

### Why broad catches cause problems

Almost every exception is a subclass of `Exception`. So catching `Exception` also catches your **bugs**. Wrong way:

```python
# Wrong: except Exception hides the typo prcies
def get_total(prices):
    try:
        return sum(prcies)
    except Exception:
        return 0


print(get_total([120, 80]))
```

Output:

```
0
```

`prcies` is a typo, so Python raises a `NameError`. `except Exception` catches it and returns `0`: a wrong total with no traceback. Right way: remove the `try` statement, see the traceback, and fix the typo to `sum(prices)`.

A **bare `except`** (`except:` with no type) is worse. It also catches `KeyboardInterrupt`, so `Ctrl + C` cannot stop the program.

The rules:

1. Catch the most specific type you can handle.
2. Never write a bare `except:`, and never write `except Exception: pass`.
3. With several `except` clauses, put specific types before general ones. If `except Exception` comes first, the clauses after it never run.
4. `except Exception as error:` is fine only at the top level of a long-running program, such as a web server. Even there, record the error.

---

## 6. How Exceptions Travel: The Call Stack

When functions call other functions, the chain of active calls is the **call stack**. If a function does not catch an exception, the exception moves up to the function that called it, and so on. This is **propagation**. If nothing catches it, the program crashes and the traceback shows the whole chain.

![The call stack for checkout.py: module calls checkout, which calls order_total, which calls parse_quantity. int("three") fails there, and the ValueError travels back down through each caller. With no try anywhere, the program stops with a traceback.](images/call-stack.svg)

![The fixed version of checkout. The loop calls order_total(80, "three"), which calls parse_quantity("three"), where int(text) raises ValueError. The exception travels back down to the loop, where try and except ValueError catch it. The output is 240, then Skipped item: quantity 'three' is not a number, then 45: the loop moves on to the next item.](images/caught-in-loop.svg)

Save this as `my-code/checkout.py` and run it:

```python
def parse_quantity(text):
    return int(text)


def order_total(price, quantity_text):
    quantity = parse_quantity(quantity_text)
    return price * quantity


def checkout(cart):
    total = 0
    for price, quantity_text in cart:
        total += order_total(price, quantity_text)
    return total


print(checkout([(120, "2"), (80, "three")]))
```

Output (on Windows; on macOS the file paths start with `/Users/` instead):

```
Traceback (most recent call last):
  File "C:\...\my-code\checkout.py", line 17, in <module>
    print(checkout([(120, "2"), (80, "three")]))
          ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\...\my-code\checkout.py", line 13, in checkout
    total += order_total(price, quantity_text)
             ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "C:\...\my-code\checkout.py", line 6, in order_total
    quantity = parse_quantity(quantity_text)
  File "C:\...\my-code\checkout.py", line 2, in parse_quantity
    return int(text)
ValueError: invalid literal for int() with base 10: 'three'
```

How to read it:

- The last line gives the error type and message.
- Above it is the call stack, **oldest call at the top, newest at the bottom**: `checkout()` called `order_total()`, which called `parse_quantity()`, where `int()` failed.
- The real cause is often higher up. Here, the bad data `"three"` came from the cart.

### Where to handle an exception

Catch an exception where the code knows what to do about it. `parse_quantity()` cannot know what to tell the user. The loop that handles the cart can:

```python
cart = [(120, "2"), (80, "three"), (45, "1")]

for price, quantity_text in cart:
    try:
        print(order_total(price, quantity_text))
    except ValueError:
        print(f"Skipped item: quantity {quantity_text!r} is not a number")
```

Output:

```
240
Skipped item: quantity 'three' is not a number
45
```

The exception was raised in `parse_quantity()` and travelled up to this loop, where it was caught.

---

## 7. Raising Exceptions

Your own functions can raise exceptions too, with the **`raise` statement**. This is how a function refuses bad data.

![withdraw checks amount > balance first. If it is true, raise ValueError stops the function with the message Insufficient balance. If not, it returns balance minus amount: withdraw(1000, 300) gives 700, while withdraw(1000, 5000) raises.](images/raise-guard.svg)

```python
def withdraw(balance, amount):
    """Return the balance after withdrawing the amount."""
    if amount <= 0:
        raise ValueError(f"Amount must be greater than zero, got {amount}")
    if amount > balance:
        raise ValueError(f"Insufficient balance: Rs. {balance}")
    return balance - amount


print(withdraw(1000, 300))
print(withdraw(1000, 5000))
```

Output (the printed line, then the last line of the error):

```
700
ValueError: Insufficient balance: Rs. 1000
```

How it works:

- `ValueError(...)` creates an exception with a message, and `raise` raises it.
- The two `if` checks at the top are **guard clauses**. They reject bad input before any real work, like the early return from Day 8.

### Why raise instead of printing or returning a special value

| Approach | Problem |
|---|---|
| `print("Insufficient balance")` | The caller cannot tell that it failed, and carries on with wrong data |
| `return -1` or `return None` | The caller may forget to check; `-1` looks like a real balance, and `None` causes a confusing error later |
| `raise ValueError("Insufficient balance")` | The failure cannot be missed, the message comes with it, and the caller decides what to do |

The function that **finds** a problem raises. The code that knows **what to do** catches.

Pick the type that fits: `ValueError` for a wrong value, `TypeError` for a wrong type, `KeyError` for a missing key. Always add a message that says what was wrong.

### Re-raising an exception

Sometimes a function wants to note an exception but let the caller handle it. Inside an `except` clause, a plain `raise` **re-raises** the same exception:

```python
def load_price(prices, item):
    try:
        return prices[item]
    except KeyError:
        print(f"Log: price lookup failed for {item!r}")
        raise


try:
    load_price({"chai": 20}, "coffee")
except KeyError as error:
    print(f"Caller handled the missing key: {error}")
```

Output:

```
Log: price lookup failed for 'coffee'
Caller handled the missing key: 'coffee'
```

---

## 8. Custom Exceptions

A **custom exception** is an exception class you define for a problem in your own program, such as not enough money or a seat already booked.

![The payment exception family. PaymentError is a subclass of Exception, and InsufficientFundsError and DailyLimitError are subclasses of PaymentError. ValueError is a built-in subclass of Exception. With a balance of 5000: pay(5000, 500) raises nothing; pay(5000, 8000) raises InsufficientFundsError and prints Declined; pay(5000, 250000) raises DailyLimitError, caught by except PaymentError, and prints Blocked; pay(5000, -20) raises ValueError and prints Invalid.](images/custom-hierarchy.svg)

```python
class InsufficientFundsError(Exception):
    """Raised when the balance is lower than the requested amount."""
```

That is the whole definition. `(Exception)` makes it a subclass of `Exception`, so it works like any other exception. The docstring is the body, so no `pass` is needed. By convention, the name ends in `Error`. (Day 13 covers classes in full.)

### A family of your own

Give your program one base exception and build the specific ones from it. Callers can then catch one specific error, or all of them at once.

```python
class PaymentError(Exception):
    """Base class for all payment errors."""


class InsufficientFundsError(PaymentError):
    """Raised when the balance is lower than the requested amount."""


class DailyLimitError(PaymentError):
    """Raised when a payment exceeds the daily limit."""


DAILY_LIMIT = 100000


def pay(balance, amount):
    """Return the new balance after paying the amount."""
    if amount <= 0:
        raise ValueError(f"Amount must be positive, got {amount}")
    if amount > DAILY_LIMIT:
        raise DailyLimitError(f"Rs. {amount} exceeds the daily limit of Rs. {DAILY_LIMIT}")
    if amount > balance:
        raise InsufficientFundsError(f"Balance Rs. {balance} is less than Rs. {amount}")
    return balance - amount


for amount in [500, 8000, 250000, -20]:
    try:
        new_balance = pay(5000, amount)
        print(f"Paid Rs. {amount}. New balance: Rs. {new_balance}")
    except InsufficientFundsError as error:
        print(f"Declined: {error}")
    except PaymentError as error:
        print(f"Blocked: {error}")
    except ValueError as error:
        print(f"Invalid: {error}")
```

Output:

```
Paid Rs. 500. New balance: Rs. 4500
Declined: Balance Rs. 5000 is less than Rs. 8000
Blocked: Rs. 250000 exceeds the daily limit of Rs. 100000
Invalid: Amount must be positive, got -20
```

`DailyLimitError` does not match the first clause, but it is a `PaymentError`, so the second clause catches it. The `ValueError` is not a `PaymentError`, so the third clause catches it.

### Exception chaining

A function can catch a technical exception and raise a clearer one instead. `raise ... from error` is **exception chaining**: the new exception keeps the original as its cause.

Save this as `my-code/chain.py` and run it:

```python
class ConfigError(Exception):
    """Raised when a configuration value is invalid."""


def read_port(settings):
    try:
        return int(settings["port"])
    except (KeyError, ValueError) as error:
        raise ConfigError("The port setting is missing or not a number") from error


read_port({"port": "eighty"})
```

Output (on Windows; on macOS the file paths start with `/Users/` instead):

```
Traceback (most recent call last):
  File "C:\...\my-code\chain.py", line 7, in read_port
    return int(settings["port"])
ValueError: invalid literal for int() with base 10: 'eighty'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\...\my-code\chain.py", line 12, in <module>
    read_port({"port": "eighty"})
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "C:\...\my-code\chain.py", line 9, in read_port
    raise ConfigError("The port setting is missing or not a number") from error
ConfigError: The port setting is missing or not a number
```

The traceback shows both: the original `ValueError` and the clearer `ConfigError`. Read the last line first, then read up for the cause.

---

## 9. Validating User Input

![How read_int keeps asking. Each pass reads text = input(prompt).strip(). If int(text) fails, the except ValueError block prints a message and continue goes back to ask again: this happens for twenty. If the number is outside minimum <= value <= maximum, a range message is printed and the loop asks again: this happens for 150. When both checks pass, return value ends the loop: this happens for 24.](images/retry-loop.svg)

**Input validation** means checking data before using it. For keyboard input, use a loop that repeats until the input is valid:

```python
def read_int(prompt, minimum, maximum):
    """Ask until the user enters a whole number in the given range."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print(f"  {text!r} is not a whole number. Try again.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"  Enter a number from {minimum} to {maximum}.")


age = read_int("Age: ", 0, 120)
print(f"Saved age: {age}")
```

Sample run (the user types `twenty`, then `150`, then `24`):

```
Age: twenty
  'twenty' is not a whole number. Try again.
Age: 150
  Enter a number from 0 to 120.
Age: 24
Saved age: 24
```

How it works:

- `while True:` repeats until `return` ends the function. Only valid input reaches `return`.
- The `try` block holds only `int(text)`. `continue` (Day 4) goes back to ask again.
- Each rule has its own message, so the user knows what to fix.

### LBYL and EAFP

**LBYL** ("Look Before You Leap") checks first, then acts:

```python
prices = {"chai": 20, "samosa": 15}
item = "coffee"

if item in prices:
    print(prices[item])
else:
    print(f"{item} is not on the menu")
```

Output:

```
coffee is not on the menu
```

**EAFP** ("Easier to Ask Forgiveness than Permission") acts first, then handles the failure:

```python
try:
    print(prices[item])
except KeyError:
    print(f"{item} is not on the menu")
```

Output:

```
coffee is not on the menu
```

Both are correct. EAFP is better when the check would have to copy the rules of the action. Converting text to a number is an example:

```python
for text in ["42", "-5", " 7"]:
    print(f"{text!r}: isdigit() is {text.isdigit()}, int() gives {int(text)}")
```

Output:

```
'42': isdigit() is True, int() gives 42
'-5': isdigit() is False, int() gives -5
' 7': isdigit() is False, int() gives 7
```

An `isdigit()` check would wrongly reject `-5` and ` 7`, which `int()` accepts. With EAFP, `int()` itself decides what is valid.

### Exiting cleanly on `Ctrl + C` and end of input

The user can also stop the program. `Ctrl + C` raises `KeyboardInterrupt` (Day 4). Ending the input (`Ctrl + D` on macOS and Linux, `Ctrl + Z` then `Enter` on Windows) makes `input()` raise **`EOFError`**. Catch both once, at the top of the program:

```python
def run_menu():
    """Show the menu until the user quits."""
    pass  # the menu loop goes here


def main():
    try:
        run_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting. Goodbye.")
```

Name both types. A bare `except:` would also hide every bug in `run_menu()`.

---

## 10. Combined Example: Ticket Booking Validator

A booking system checks a batch of requests. A bad request is rejected with a clear reason, and the batch carries on.

```python
class BookingError(Exception):
    """Base class for booking errors."""


class InvalidRequestError(BookingError):
    """Raised when a request has a missing or invalid field."""


class SeatUnavailableError(BookingError):
    """Raised when the requested seat is already booked."""


SEAT_ROWS = "ABCDEF"


def parse_age(text):
    """Return the age as an int from 1 to 120."""
    try:
        age = int(text)
    except ValueError as error:
        raise InvalidRequestError(f"Age must be a whole number, got {text!r}") from error
    if not 1 <= age <= 120:
        raise InvalidRequestError(f"Age must be from 1 to 120, got {age}")
    return age


def check_seat(seat, booked):
    """Return the seat code in upper case if it exists and is free."""
    seat = seat.strip().upper()
    if len(seat) < 2 or seat[0] not in SEAT_ROWS or not seat[1:].isdigit():
        raise InvalidRequestError(f"Seat code {seat!r} is not valid")
    if seat in booked:
        raise SeatUnavailableError(f"Seat {seat} is already booked")
    return seat


def book(request, booked):
    """Check one request, reserve the seat and return a confirmation."""
    name = request.get("name", "").strip()
    if not name:
        raise InvalidRequestError("Name is required")
    age = parse_age(request.get("age", ""))
    seat = check_seat(request.get("seat", ""), booked)
    booked.add(seat)
    return f"{name} (age {age}) booked seat {seat}"


def main():
    """Process a batch of booking requests and print a summary."""
    booked = {"A1", "A2", "B5"}
    booking_requests = [
        {"name": "Riya", "age": "24", "seat": "c3"},
        {"name": "Arjun", "age": "twenty", "seat": "C4"},
        {"name": "", "age": "30", "seat": "D1"},
        {"name": "Meera", "age": "41", "seat": "B5"},
        {"name": "Kabir", "age": "35", "seat": "Z9"},
        {"name": "Zoya", "age": "29", "seat": "C3"},
        {"name": "Dev", "age": "52", "seat": "f12"},
    ]
    confirmed = 0
    for number, request in enumerate(booking_requests, start=1):
        try:
            message = book(request, booked)
        except SeatUnavailableError as error:
            print(f"{number}. Unavailable: {error}")
        except BookingError as error:
            print(f"{number}. Rejected: {error}")
        else:
            confirmed += 1
            print(f"{number}. Confirmed: {message}")
    print(f"{confirmed} of {len(booking_requests)} confirmed. Booked: {sorted(booked)}")


main()
```

Output:

```
1. Confirmed: Riya (age 24) booked seat C3
2. Rejected: Age must be a whole number, got 'twenty'
3. Rejected: Name is required
4. Unavailable: Seat B5 is already booked
5. Rejected: Seat code 'Z9' is not valid
6. Unavailable: Seat C3 is already booked
7. Confirmed: Dev (age 52) booked seat F12
2 of 7 confirmed. Booked: ['A1', 'A2', 'B5', 'C3', 'F12']
```

How it works:

1. `parse_age()` turns a `ValueError` into an `InvalidRequestError` with chaining, so `main()` only deals with booking errors.
2. The checking functions use guard clauses and never print. They raise; `main()` decides what to show.
3. `main()` catches `SeatUnavailableError` before its base class `BookingError`. The `else` clause counts only successful bookings.
4. Request 6 fails because request 1 booked seat C3 earlier in the batch.
5. A bug, such as a typo, would still show a traceback, because no clause catches `Exception`.

---

## 11. Exception Handling Guidelines

![except LookupError: catches LookupError and its subclasses KeyError and IndexError. ValueError and ZeroDivisionError are not subclasses of LookupError, so they pass through uncaught. In the lesson, stock[orders[1]] raises KeyError 'sugar', which is caught and printed as Lookup failed: KeyError 'sugar'.](images/catch-family.svg)

| Do | Avoid |
|---|---|
| Catch the specific types you expect | a bare `except:` or `except Exception: pass` |
| Keep each `try` block to the lines that can fail | wrapping a whole function in one `try` |
| Write messages that say what was wrong | `raise ValueError("error")` |
| Catch where you can do something useful: ask again, use a default, skip | catching only to print and carry on with bad data |
| Raise in functions that find problems; print in the code that talks to the user | printing error messages from calculation functions |
| Use `finally` (and, from Day 11, `with`) for clean-up | repeating clean-up code in every branch |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `try:` followed by code, with no `except` or `finally` | `SyntaxError: expected 'except' or 'finally' block` | a `try` block needs at least one `except` or a `finally` | add an `except` clause |
| `except ValueError, TypeError as error:` | `SyntaxError: multiple exception types must be parenthesized` (newer versions add `when using 'as'`) | several types must be written as a tuple | `except (ValueError, TypeError) as error:` |
| `except ValueError error:` | `SyntaxError: invalid syntax` | the keyword `as` is missing | `except ValueError as error:` |
| `raise "Invalid amount"` | `TypeError: exceptions must derive from BaseException` | only exception objects can be raised | `raise ValueError("Invalid amount")` |
| `print(error)` after the `except` clause | `NameError: name 'error' is not defined` | Python deletes the `as` name when the clause ends | use it inside the clause, or copy it to another variable |
| `print(n)` after `n = int("x")` failed | `NameError: name 'n' is not defined` | the assignment never happened | give `n` a value in the handler, or use it only in `else` |
| `except TypeError:` around `int("x")` | `ValueError: invalid literal for int() with base 10: 'x'` | the handler names the wrong type | catch the type shown in the traceback |
| `except Exception:` before `except ValueError:` | no error, but the `ValueError` handler never runs | the first matching clause wins | put specific types first |
| a bare `except:` inside an input loop | no error, but `Ctrl + C` cannot stop the program | `KeyboardInterrupt` is caught too | `except ValueError:` |

---

## Summary

```python
try:
    value = int(text)                     # only the line that can fail
except ValueError as error:               # specific type; error is the object
    print(f"Invalid: {error}")
except (TypeError, ZeroDivisionError):    # several types in a tuple
    print("Another problem")
else:
    print("Runs only if nothing was raised")
finally:
    print("Always runs: clean-up goes here")


class AppError(Exception):                # custom base exception
    """Base class for this program's errors."""


class InvalidAmountError(AppError):       # specific custom exception
    """Raised when an amount is not valid."""


def pay(amount):
    if amount <= 0:                       # guard clause
        raise InvalidAmountError(f"Amount must be positive, got {amount}")
    return amount


try:
    pay(-5)
except AppError as error:                 # catches every subclass of AppError
    print(error)

# raise          -> re-raise the current exception inside an except clause
# raise X from e -> exception chaining: X records e as its cause
# Never use a bare except:; put specific types before general ones
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
try:
    number = int("5")
except ValueError:
    print("A")
else:
    print("B")
finally:
    print("C")
```

**2.** Why is a bare `except:` a bad idea? Give two reasons.

**3.** A function `withdraw(balance, amount)` finds that the amount is larger than the balance. Why should it raise an exception instead of printing a message?

**4.** Write the definitions for a custom exception `InvalidPhoneError` that is a subclass of your own base class `ValidationError`.

**5.** What does this code print?

```python
def save():
    try:
        return "saved"
    finally:
        print("cleanup")


print(save())
```

<details>
<summary>Answers</summary>

1. `B` and then `C`. No exception was raised, so `except` is skipped, `else` runs, and `finally` always runs.
2. It catches every exception, including bugs in your own code (such as a `NameError` from a typo), which are then hidden. It also catches `KeyboardInterrupt`, so the user cannot stop the program with `Ctrl + C`.
3. The caller cannot detect a printed message, so it would carry on as if the withdrawal worked. A raised exception cannot be missed, carries its message, and lets the caller decide what to do.
4. `class ValidationError(Exception):` with a docstring as its body, then `class InvalidPhoneError(ValidationError):` with a docstring as its body.
5. `cleanup` and then `saved`. The `finally` clause runs before the function returns its value.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
