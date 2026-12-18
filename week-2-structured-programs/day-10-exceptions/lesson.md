# Day 10: Exception Handling

On Day 7 you learned to read a traceback after a program crashed. Today you learn to prevent the crash. Real programs constantly meet situations they cannot control: a user types letters where a number is expected, a file is missing, a network request times out, a payment is declined. **Exception handling** means detecting an exception while the program runs and responding to it deliberately (showing a clear message, asking again, using a default value or retrying) instead of stopping. You will also learn to raise exceptions yourself, to reject invalid data, and to define your own exception types. This matters directly for AI engineering: calls to a model's API can fail with timeouts or rate limits, and datasets contain invalid rows. Reliable code handles each of these cases on purpose.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain the difference between a crash and a handled exception
- Handle exceptions with `try` and `except`, catching only the types you expect
- Handle several exception types, and read the exception object with `as`
- Use `else` and `finally`, and state exactly when each one runs
- Read the exception hierarchy, and explain why a bare `except:` hides problems
- Explain how an exception travels up through function calls, and read a traceback that spans several functions
- Raise exceptions with `raise` to reject invalid data, re-raise them and chain them
- Define custom exception classes for your own programs
- Validate user input with a loop that never crashes
- Choose between checking first (LBYL) and trying first (EAFP)

## Key Terms

Terms from earlier days used today: exception, `ValueError` and `TypeError` (Day 2), `KeyboardInterrupt` (Day 4), `IndexError` (Day 5), `KeyError` (Day 6), traceback, crash, error type and error message (Day 7), early return (Day 8).

| Term | Meaning | Example |
|---|---|---|
| **Exception handling** | Detecting an exception while the program runs and responding to it instead of crashing | `try: ... except ValueError: ...` |
| **`try` statement** | A compound statement that runs a block of code and handles exceptions raised inside it | `try:` |
| **`try` block** | The indented block under `try:`, containing the code that might raise an exception | `age = int(text)` |
| **`except` clause** | A block that runs when the `try` block raises an exception of the type it names | `except ValueError:` |
| **Catch** | To intercept an exception in an `except` clause, so that it does not crash the program | catching a `ValueError` |
| **Exception handler** | The code inside an `except` clause | `print("Enter a number.")` |
| **Exception object** | The object that describes one error, including its message; `as` gives it a name | `except ValueError as error:` |
| **`ZeroDivisionError`** | The exception raised when a number is divided by zero | `10 / 0` |
| **`else` clause** | A block of a `try` statement that runs only if the `try` block raised no exception | `else: print("Saved.")` |
| **`finally` clause** | A block of a `try` statement that always runs, whether or not an exception occurred | `finally: print("Closed.")` |
| **Clean-up action** | Code that releases a resource, such as a file or a network connection, whatever happens | closing a connection in `finally` |
| **Exception hierarchy** | The tree of exception classes, in which a general class includes more specific ones | `LookupError` includes `KeyError` |
| **Base class** | A general class from which more specific classes are derived; catching it also catches its subclasses | `Exception` |
| **Subclass** | A more specific class derived from a base class | `KeyError` is a subclass of `LookupError` |
| **Bare `except`** | An `except` clause without an exception type; it catches everything, including `Ctrl + C` | `except:` |
| **Call stack** | The chain of function calls that are active at a given moment; a traceback prints it | `checkout()` called `order_total()` |
| **Propagation** | The movement of an unhandled exception from the function that raised it up through its callers | a `ValueError` passing from `parse_quantity()` to `checkout()` |
| **`raise` statement** | A statement that raises an exception deliberately | `raise ValueError("Amount must be positive")` |
| **Guard clause** | A check at the start of a function that raises or returns immediately when the input is invalid | `if amount <= 0: raise ValueError(...)` |
| **Re-raise** | Raising the same exception again from inside an `except` clause, after partly handling it | `raise` |
| **Custom exception** | An exception class you define for errors specific to your program | `class InsufficientFundsError(Exception):` |
| **Exception chaining** | Raising a new exception inside an `except` clause and linking it to the original cause | `raise ConfigError("...") from error` |
| **Input validation** | Checking that data meets the program's rules before using it | an age between 0 and 120 |
| **`EOFError`** | The exception `input()` raises when the input stream ends, for example after `Ctrl + Z` then `Enter` on Windows | closing the input of a menu program |
| **LBYL** | "Look Before You Leap": check that an operation can succeed before attempting it | `if item in prices:` |
| **EAFP** | "Easier to Ask Forgiveness than Permission": attempt the operation and handle the exception if it fails | `try: prices[item]` |

## Recall

1. Which line of a traceback should you read first, and which two pieces of information does it contain?
2. With `nums = [3, -1, 0, 5]`, what does `[n for n in nums if n > 0]` produce?
3. What happens when a function executes a `return` statement in the middle of its body?

<details>
<summary>Answers</summary>

1. The last line. It contains the error type (for example `ValueError`) and the error message, which describes the specific problem (Day 7).
2. `[3, 5]`. The `if` clause at the end keeps only the positive numbers (Day 9).
3. The function ends immediately and sends the value back to the caller. The rest of the body does not run (Day 8).

</details>

---

## 1. Why Handle Exceptions

Consider this line from a sign-up form:

```python
age = int("twenty")
print("Saved.")
```

Output (last line of the error):

```
ValueError: invalid literal for int() with base 10: 'twenty'
```

One unexpected value stops the whole program. In a script you run yourself, that is acceptable. In an application used by other people, it is not: the user loses everything they had entered and sees a technical report they cannot understand.

| Without exception handling | With exception handling |
|---|---|
| The program stops at the first problem | The program responds and continues |
| The user sees a traceback | The user sees a clear message, such as `Enter the age as a number` |
| One bad record stops a batch of 10,000 | The bad record is reported, and the other 9,999 are processed |

Real-world example: when a payment fails in a banking app, the app does not close. It shows "Payment failed. Please try again." The code that sends the payment raised an exception, and another part of the program caught it and turned it into a message.

---

## 2. `try` and `except`

The **`try` statement** runs a block of code and specifies what to do if that block raises an exception:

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

1. Python runs the **`try` block**, the indented code under `try:`.
2. `int(text)` raises a `ValueError`. Python stops the `try` block **at that line**: `print(f"Age: {age}")` never runs.
3. Python looks for an **`except` clause** that names the type of the exception. `except ValueError:` matches, so its block runs. The exception has been **caught**, and the code in the clause is called the **exception handler**.
4. After the handler, execution continues with the first line after the whole `try` statement.

With valid input, the `except` clause is skipped completely:

```python
text = "24"

try:
    age = int(text)
    print(f"Age: {age}")
except ValueError:
    print("Enter the age as a number, for example 24.")

print("Program continues.")
```

Output:

```
Age: 24
Program continues.
```

### Only the named type is caught

An `except` clause catches only the type it names (and its subclasses, explained in section 5). Any other exception still crashes the program:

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

A **`ZeroDivisionError`** is raised when a number is divided by zero. It is not a `ValueError`, so the handler does not run. This behaviour is useful. You catch the exceptions you expect and know how to handle; anything unexpected still produces a traceback, which shows you a bug you did not anticipate.

---

## 3. Handling Several Exception Types

A `try` statement can have several `except` clauses. Python checks them from top to bottom and runs **only the first one** that matches.

![The loop runs three entries through the same try statement. ("1200", "4") raises nothing and prints Average: 300.0. ("1200", "zero") raises ValueError, which the first except clause matches, printing Not a number: 'zero'. ("1200", "0") raises ZeroDivisionError, which skips the first clause and matches the second, printing The item count cannot be zero.](images/except-order.svg)

Real-world example: a shop form calculates the average price per item from two text fields.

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

When two exception types need the same response, list them in a tuple (Day 5). Always write the parentheses: Python 3.12 and 3.13 reject the line without them, and every version rejects it when `as error` follows:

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

Every exception is an object. Writing `as name` binds the **exception object** to a name, so the handler can read its type and message:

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

How it works:

- `type(error)` returns the class of the exception, and `.__name__` is its name as a string.
- Converting the object to text, as an f-string does, gives the error message.
- The usual names are `error`, `exc` or `e`. This course uses `error`, because it reads clearly.

Python deletes this name when the `except` clause ends. Using it afterwards raises `NameError: name 'error' is not defined`. If you need the message later, assign it to another variable inside the handler.

---

## 4. `else` and `finally`

The complete `try` statement has four parts:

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

Real-world example: a payment screen that must always be closed, whatever happens.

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

The charge could have been written inside the `try` block, directly after `int()`. Placing it in the **`else` clause** keeps the `try` block small: it contains only the line you expect to fail. If the code in `else` raised a `ValueError` of its own (because of a bug), it would not be caught and hidden by the handler meant for the conversion. The rule is: **put only the statements that can raise the expected exception inside `try`.**

### Why use `finally`

The **`finally` clause** runs in every case: after success, after a handled exception, after an unhandled exception, and even when the `try` block executes `return`. This makes it the place for **clean-up actions**: closing a file, releasing a database connection, stopping a timer.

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

`finally` ran before the function actually returned its value.

When the exception is not caught, `finally` still runs, and then the exception continues on its way:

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

On Day 11, the `with` statement will close files for you automatically, using the same mechanism.

| Clause | No exception | Exception caught | Exception not caught |
|---|---|---|---|
| `try` block | runs completely | runs up to the failing line | runs up to the failing line |
| `except` | skipped | runs | skipped |
| `else` | runs | skipped | skipped |
| `finally` | runs | runs | runs, then the exception continues |

---

## 5. The Exception Hierarchy

Exception types are classes. A class is a type of object, in the same way that `int` and `str` are types; Day 13 explains classes in detail. Exception classes are organised as a tree. A general class sits above more specific ones. This is a simplified part of the **exception hierarchy**:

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

A class higher in the tree is a **base class** of the classes below it, and those are its **subclasses**. `KeyError` is a subclass of `LookupError`, which is a subclass of `Exception`.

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

`except LookupError` would also have caught an `IndexError` from `orders[5]`. The built-in function `issubclass()` confirms these relationships:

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

Almost every exception is a subclass of `Exception`. Catching `Exception` therefore catches your **bugs** as well:

```python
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

The name `prcies` is a typo, so the function raises a `NameError`. `except Exception` catches it and returns `0`. The program prints a wrong total with no traceback: a crash has been turned into a silent logic error, which is far harder to find.

A **bare `except`** (`except:` with no type) is worse. It catches everything under `BaseException`, including `KeyboardInterrupt`. A loop protected by a bare `except` cannot even be stopped with `Ctrl + C`.

The rules:

1. Catch the most specific exception type you can handle.
2. Never write a bare `except:`, and never write `except Exception: pass`.
3. When you have several `except` clauses, place specific types before general ones. If `except Exception` comes first, the clauses after it never run.
4. `except Exception as error:` is acceptable in one place only: the top level of a long-running program, such as a web server, where an unexpected error must be recorded without stopping the service. Even there, the error must be recorded, never ignored.

---

## 6. How Exceptions Travel: The Call Stack

When one function calls another, which calls another, the chain of active calls is called the **call stack**. If a function raises an exception and does not handle it, the exception moves up to the function that called it, then to that function's caller, and so on. This is **propagation**. If no function on the way catches it, the program crashes and the traceback prints the whole chain.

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

- The last line, as always, gives the error type and message.
- The entries above it are the call stack, **oldest call at the top, most recent at the bottom** (hence "most recent call last"). The top level (`<module>`) called `checkout()`, which called `order_total()`, which called `parse_quantity()`, where `int()` failed.
- The bottom entry shows **where** the exception was raised. The entries above it show **how the program got there**. The real cause is often higher up: here, the bad data `"three"` came from the cart passed to `checkout()`.

### Where to handle an exception

Propagation means you can choose where to catch an exception. Handle it at the level that knows what to do about it. `parse_quantity()` cannot know whether it runs in a mobile app, a web page or a batch job, so it should not decide how to inform the user. The code that controls the user interaction can:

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

The exception was raised two calls deeper, in `parse_quantity()`, and propagated up to this loop, where it was caught.

---

## 7. Raising Exceptions

So far, Python has raised every exception. Your own functions can raise exceptions too, with the **`raise` statement**. This is how a function refuses to continue with invalid data.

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

- `ValueError(...)` creates an exception object with a message. `raise` raises it, exactly as if Python had raised it.
- The two `if` statements at the start of the function are **guard clauses**: checks that reject invalid input before any real work is done. They follow the early-return idea from Day 8, but they raise instead of returning.

### Why raise instead of printing or returning a special value

| Approach | Problem |
|---|---|
| `print("Insufficient balance")` | The caller cannot detect the failure and continues with wrong data |
| `return -1` or `return None` | The caller may forget to check; `-1` could be mistaken for a real balance, and `None` causes a `TypeError` far from the real cause |
| `raise ValueError("Insufficient balance")` | The failure cannot be ignored by accident; the message travels with it; the caller decides how to respond |

This separates two responsibilities. The function that **detects** a problem raises an exception. The code that knows **how to respond** (show a message, retry, skip the record) catches it.

Choose the built-in type that matches the problem: `ValueError` when the type is right but the value is not acceptable, `TypeError` when the type is wrong, `KeyError` or `LookupError` when an item is missing. Always include a message that says what was wrong and what was expected.

### Re-raising an exception

Sometimes a function needs to react to an exception (for example, record it) but cannot fully handle it. A `raise` statement with nothing after it, inside an `except` clause, **re-raises** the current exception so that it continues to propagate:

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

Built-in exception types describe general problems. Your programs have specific ones: insufficient funds, a seat already booked, an invalid phone number. A **custom exception** is an exception class you define for such a problem.

![The payment exception family. PaymentError is a subclass of Exception, and InsufficientFundsError and DailyLimitError are subclasses of PaymentError. ValueError is a built-in subclass of Exception. With a balance of 5000: pay(5000, 500) raises nothing; pay(5000, 8000) raises InsufficientFundsError and prints Declined; pay(5000, 250000) raises DailyLimitError, caught by except PaymentError, and prints Blocked; pay(5000, -20) raises ValueError and prints Invalid.](images/custom-hierarchy.svg)

```python
class InsufficientFundsError(Exception):
    """Raised when the balance is lower than the requested amount."""
```

This is the complete definition:

- `class` defines a new class (a new type). Days 13 and 14 cover classes in depth; this two-line pattern is all you need for exceptions.
- `(Exception)` makes the new class a subclass of `Exception`. It inherits everything an exception needs, including its message. A class that is not a subclass of `BaseException` cannot be raised: Python reports `TypeError: exceptions must derive from BaseException`.
- The docstring is the body of the class, so no `pass` is needed.
- By convention, the name ends in `Error`.

### A hierarchy of your own

Give a program one base exception and derive the specific ones from it. Callers can then catch one specific error, or all of the program's errors at once.

Real-world example: a payment service with a balance check and a daily limit.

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

How it works:

- `InsufficientFundsError` is caught by the first clause, because it is listed first.
- `DailyLimitError` does not match the first clause, but it is a subclass of `PaymentError`, so the second clause catches it.
- The negative amount raises a built-in `ValueError`, which is not a `PaymentError`, so the third clause handles it.

Libraries follow the same design. On Day 15, the `requests` library raises `Timeout` or `ConnectionError` for specific network problems, and both are subclasses of its base class `RequestException`.

### Exception chaining

A function often catches a low-level exception and raises a more meaningful one in its place. Writing `raise ... from error` performs **exception chaining**: the new exception records the original one as its cause, so no information is lost.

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

The traceback shows both exceptions: the original `ValueError` (the technical cause) and the `ConfigError` (what it means for this program). Read the last line first, as always, then read upwards for the cause.

---

## 9. Validating User Input

![How read_int keeps asking. Each pass reads text = input(prompt).strip(). If int(text) fails, the except ValueError block prints a message and continue goes back to ask again: this happens for twenty. If the number is outside minimum <= value <= maximum, a range message is printed and the loop asks again: this happens for 150. When both checks pass, return value ends the loop: this happens for 24.](images/retry-loop.svg)

**Input validation** means checking that data meets the program's rules before using it. For keyboard input, the standard pattern is a loop that repeats until the input is valid:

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

- `while True:` repeats until `return` ends the function. Only valid input can reach the `return`.
- The `try` block contains only `int(text)`, the one line that can raise `ValueError`.
- `continue` (Day 4) skips the range check when the conversion failed.
- Two different rules produce two different messages. A message that says exactly what is wrong helps the user correct it on the next attempt.
- An empty input also fails the conversion, because `int("")` raises `ValueError`.

Write such a function once and reuse it for every numeric prompt in a program.

### LBYL and EAFP

There are two styles of dealing with operations that might fail.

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

Both are correct. EAFP is preferred whenever writing the check would mean repeating the rules of the operation itself. Number conversion is the classic case:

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

An `isdigit()` check would wrongly reject `-5` and ` 7`, which `int()` accepts. With EAFP, `int()` itself decides what is valid, so the check and the operation can never disagree. On Day 11 you will meet another reason to prefer EAFP: a file can be deleted between the moment you check that it exists and the moment you open it.

| | LBYL | EAFP |
|---|---|---|
| Approach | check first, then act | act, then handle the exception |
| Example | `if item in prices:` | `try: prices[item]` |
| Good choice when | the check is simple and clear | the check would duplicate the operation's own rules |

### Exiting cleanly on `Ctrl + C` and end of input

A program that "never crashes" must also handle the user stopping it. `Ctrl + C` raises `KeyboardInterrupt` (Day 4). Ending the input, which tells the program that no more typing will come (`Ctrl + Z` followed by `Enter` on Windows, `Ctrl + D` on macOS and Linux), makes `input()` raise **`EOFError`**. Catch both once, at the top level of the program:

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

Both types are named explicitly. A bare `except:` would catch them too, but it would also hide every bug in `run_menu()`.

---

## 10. Combined Example: Ticket Booking Validator

A booking system receives a batch of requests. Each one is validated, and an invalid request is rejected with a specific reason without stopping the batch.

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
    """Validate one request, reserve the seat and return a confirmation."""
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

1. Three exception classes form a small hierarchy under `BookingError`.
2. `parse_age()` converts a low-level `ValueError` into an `InvalidRequestError` with chaining, so the caller deals with booking errors only.
3. `parse_age()`, `check_seat()` and `book()` use guard clauses and never print. They raise; `main()` decides what to display.
4. In `main()`, the specific `SeatUnavailableError` is caught before its base class `BookingError`. The `else` clause counts only successful bookings.
5. Request 6 fails because request 1 booked seat C3 earlier in the same batch. The `booked` set is shared and updated as the batch runs.
6. A bug in this code, such as a `NameError` from a typo, would not be caught, because no clause catches `Exception`. It would crash with a traceback, which is the correct result for a bug.

---

## 11. Exception Handling Guidelines

![except LookupError: catches LookupError and its subclasses KeyError and IndexError. ValueError and ZeroDivisionError are not subclasses of LookupError, so they pass through uncaught. In the lesson, stock[orders[1]] raises KeyError 'sugar', which is caught and printed as Lookup failed: KeyError 'sugar'.](images/catch-family.svg)

| Do | Avoid |
|---|---|
| Catch the specific exception types you expect | a bare `except:`, or `except Exception:` deep inside the code |
| Keep each `try` block to the statements that can fail | wrapping a whole function in one `try` block |
| Write messages that say what was wrong and what is expected | `raise ValueError("error")` |
| Handle an exception where something useful can be done: ask again, use a default, skip and report | catching an exception only to print it and continue with invalid data |
| Raise exceptions from functions that detect problems; display messages in the code that talks to the user | printing error messages from calculation functions |
| Use `finally` (and, from Day 11, `with`) for clean-up | repeating clean-up code in every branch |
| Let unexpected exceptions produce a traceback while you develop | `except Exception: pass`, which hides bugs |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `try:` followed by code, with no `except` or `finally` | `SyntaxError: expected 'except' or 'finally' block` | a `try` block needs at least one `except` or a `finally` | add an `except` clause |
| `except ValueError, TypeError as error:` | `SyntaxError: multiple exception types must be parenthesized` (Python 3.14 adds `when using 'as'`) | several types must be written as a tuple | `except (ValueError, TypeError) as error:` |
| `except ValueError e:` | `SyntaxError: invalid syntax` | the keyword `as` is missing | `except ValueError as e:` |
| `except:` placed before `except ValueError:` | `SyntaxError: default 'except:' must be last` | a bare `except` must come last | catch specific types only |
| `raise "Invalid amount"` | `TypeError: exceptions must derive from BaseException` | only exception objects can be raised | `raise ValueError("Invalid amount")` |
| `class MyError: pass`, then `raise MyError()` | `TypeError: exceptions must derive from BaseException` | the class does not inherit from `Exception` | `class MyError(Exception):` |
| `print(error)` after the `except` clause | `NameError: name 'error' is not defined` | Python deletes the `as` name when the clause ends | use it inside the clause, or copy it to another variable |
| `print(n)` after `n = int("x")` failed | `NameError: name 'n' is not defined` | the assignment never happened | give `n` a value in the handler, or use it only in `else` |
| `except TypeError:` around `int("x")` | `ValueError: invalid literal for int() with base 10: 'x'` | the handler names the wrong type | catch the type shown in the traceback |
| `except Exception:` before `except ValueError:` | no error, but the `ValueError` handler never runs | the first matching clause wins | put specific types first |
| `except Exception: pass` | no error, but bugs are hidden | every exception is silently ignored | catch specific types; handle or re-raise |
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
# Hierarchy: BaseException > Exception > LookupError > KeyError
# Never use a bare except:; catch specific types, specific before general
# Input loop: while True + try/except + range check + return when valid
# Top level: except (KeyboardInterrupt, EOFError) for a clean exit
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
try:
    x = int("5")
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
2. It catches every exception, including the bugs in your own code (such as a `NameError` from a typo), which are then hidden. It also catches `KeyboardInterrupt`, so the user cannot stop the program with `Ctrl + C`.
3. A printed message cannot be detected by the caller, which would continue as if the withdrawal had succeeded. A raised exception cannot be ignored by accident, carries its message with it, and lets the caller decide how to respond.
4. `class ValidationError(Exception):` with a docstring as its body, then `class InvalidPhoneError(ValidationError):` with a docstring as its body.
5. `cleanup` and then `saved`. The `finally` clause runs before the function returns its value.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
