# Day 16: Testing, Type Hints and Docstrings

Until now you have checked programs by running them and reading the output. That is adequate for a short script, but in a project with many functions a change in one place can break behaviour elsewhere without any visible error.

This lesson covers three practices that keep a codebase reliable as it grows:

- **Type hints** declare the types a function expects and returns.
- **Docstrings** document what a function does, inside the code itself.
- **Automated tests** verify, in seconds, that every function still behaves as specified.

All three are standard in professional Python code. Libraries also rely on them: FastAPI (Day 27) reads type hints to validate incoming data.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Add type hints to variables, parameters and return values, including collections and optional values
- Write docstrings that document arguments, return values and exceptions, and read them with `help()`
- Use the `assert` statement and explain when not to use it
- Install pytest, write test functions and run them from the terminal
- Read pytest's output, including a failing test
- Test exceptions with `pytest.raises` and floats with `pytest.approx`
- Run one test against many inputs with `@pytest.mark.parametrize`
- Share test data with fixtures, and test file code with `tmp_path`
- Write tests before the code (test-driven development)

## Key Terms

Functions, parameters, return values and default parameter values were covered on Day 8, exceptions and `raise` on Day 10, modules and `import` on Day 12, and decorator syntax such as `@dataclass` on Day 14.

| Term | Meaning | Example |
|---|---|---|
| **Type hint** | An annotation that declares the expected type of a variable, parameter or return value; also called a type annotation | `price: float` |
| **Return annotation** | The type hint for a function's return value, written after `->` | `-> float` |
| **Union type** | A type hint that allows one of several types, written with `\|` | `int \| None` |
| **Static type checker** | A tool that reads type hints and reports mismatches without running the program | mypy |
| **Docstring** | A string literal placed as the first statement of a function, class or module that documents it | `"""Return the price after GST."""` |
| **`assert` statement** | A statement that raises `AssertionError` if its condition is false | `assert total >= 0` |
| **`AssertionError`** | The exception raised when an `assert` condition is false | `AssertionError: balance is negative` |
| **Automated test** | Code that calls other code and checks the result, with no person reading the output | `test_add_gst()` |
| **Unit test** | An automated test of one small unit of code, usually one function | testing `apply_discount` alone |
| **pytest** | A third-party Python test framework that discovers tests, runs them and reports the results | `python -m pytest` |
| **Test function** | A function whose name starts with `test_` and that contains assertions | `def test_add_gst():` |
| **Test discovery** | pytest's automatic search for files named `test_*.py` and functions named `test_*` | `collected 3 items` |
| **Regression** | A bug in behaviour that used to work, introduced by a later change | a fix to GST breaks discounts |
| **Edge case** | An input at the limit of what a function accepts | `0`, an empty list, exactly `100` percent |
| **`pytest.raises`** | A context manager that passes only if the code inside it raises the given exception | `with pytest.raises(ValueError):` |
| **`pytest.approx`** | A helper that compares floats with a small tolerance | `0.1 + 0.2 == pytest.approx(0.3)` |
| **Parametrize** | Running one test function several times with different inputs | `@pytest.mark.parametrize(...)` |
| **Fixture** | A function marked `@pytest.fixture` that prepares data or resources for tests | `sample_cart` |
| **`tmp_path`** | A built-in pytest fixture that gives each test a new, empty temporary folder | `tmp_path / "receipt.json"` |
| **Arrange-Act-Assert** | A test structure: prepare the inputs, call the code, check the result | three blocks in one test |
| **Pure function** | A function whose result depends only on its arguments and that has no side effects such as printing, saving files or calling an API | `format_report(place, forecast)` |
| **Test-driven development (TDD)** | Writing a failing test first, then the code that makes it pass, then improving the code | red, green, refactor |
| **Short-circuit evaluation** | The rule that `and` and `or` stop evaluating their operands as soon as the result is known | `len(t) == 6 and t[0] != "0"` |

## Recall

1. What is the difference between `raise ValueError("...")` and `except ValueError:`? (Day 10)
2. What does the `if __name__ == "__main__":` block do, and why is it useful when another file imports your module? (Day 12)
3. A request returned status `500`. Which method converts that status into an exception, and which exception does it raise? (Day 15)

<details>
<summary>Answers</summary>

1. `raise` creates and throws an exception, signalling that something went wrong. `except ValueError:` catches a `ValueError` that was raised in the matching `try` block and handles it.
2. The code inside it runs only when the file is run directly (`python file.py`), not when the file is imported. This lets other files, including test files, import your functions without running your program.
3. `response.raise_for_status()`, which raises `requests.exceptions.HTTPError`.

</details>

---

## 1. Why Test Code Automatically

An **automated test** is code that calls your code with known inputs and checks that the result equals the expected value. A **unit test** is an automated test of one small unit, usually a single function. Tests run in milliseconds, so you can run all of them after every change.

![What an automated test does. The test line assert apply_discount(1000, 10) == 900.0 first calls the function with 1000 and 10. The function returns 900.0. The test compares it with the expected 900.0: if they match the test passes, otherwise it fails and reports the actual value. It runs in milliseconds, after every change.](images/test-checks-code.svg)

The main problem tests prevent is a **regression**: a bug in behaviour that used to work, introduced by a later change. Consider an online store that calculates discounts and GST (an 18% tax on many products in India). A developer edits the GST function, runs the program once, and the output looks correct. The same change also breaks the refund calculation, which nobody checked, and the error reaches customers two weeks later.

Manual checking does not prevent this, for three reasons:

- It is slow, so it is skipped under time pressure.
- It is incomplete: people check the typical case and miss the unusual ones.
- It is not repeated: nobody re-runs the same 40 checks after every small change.

A test suite has none of these weaknesses. If every test passes after a change, the change has not broken any behaviour the tests cover. Tests also serve as documentation: a test named `test_apply_discount_rejects_negative_price` states precisely how the function must behave.

---

## 2. Type Hints

A **type hint** (or type annotation) is a declaration of the type a variable, parameter or return value is expected to have. For a parameter, write a colon and the type after its name. The **return annotation** follows `->`, before the colon that ends the `def` line:

![The signature def apply_discount(price: float, percent: float) -> float: with labels. price: float and percent: float are parameters with type hints, and -> float is the return annotation. Below: the hints are read by you, by your editor, by a static type checker such as mypy, and by Pydantic and FastAPI. Python itself does not check them when the code runs.](images/type-hint-anatomy.svg)

```python
def apply_discount(price: float, percent: float) -> float:
    return round(price * (1 - percent / 100), 2)


print(apply_discount(1000, 10))
print(apply_discount.__annotations__)
```

Output:

```
900.0
{'price': <class 'float'>, 'percent': <class 'float'>, 'return': <class 'float'>}
```

The signature reads: "`apply_discount` takes a float `price` and a float `percent`, and returns a float." By convention a `float` hint also accepts an `int`, so the arguments `1000` and `10` match the hints.

### Python does not enforce type hints

Type hints are metadata for people and tools. Python stores them in the function's `__annotations__` dictionary but does **not** check them at run time:

```python
def label(count: int) -> str:
    return "items: " + str(count)


print(label(3))
print(label("three"))
```

Output:

```
items: 3
items: three
```

`label("three")` violates the hint, yet runs without error. When a wrong type does cause a failure, the error comes from an operation inside the function, not from the hint. Calling `apply_discount("1000", 10)` fails like this (last line of the error):

```
TypeError: can't multiply sequence by non-int of type 'float'
```

Hints are still worth writing, because several tools use them:

- **Readability.** The signature states what to pass and what comes back, without reading the body.
- **Editors.** VS Code and similar editors use hints for autocompletion and to underline mismatched types as you type.
- **Static type checkers.** A **static type checker**, such as mypy, analyses the hints and reports mismatches without running the program. It reports `label("three")` as an error.
- **Runtime validation in libraries.** Pydantic and FastAPI (Day 27) *do* check values against hints. If a request sends `"abc"` where the hint says `int`, FastAPI rejects it with a descriptive error.

### Hints for variables and collections

Variables can be annotated as well; in practice this is done mainly when the type is not obvious from the assigned value. For collections, the item type goes in square brackets:

```python
city: str = "Pune"
temperatures: list[float] = [31.0, 31.4, 31.9]
prices: dict[str, int] = {"chai": 40, "samosa": 25}
location: tuple[float, float] = (18.52, 73.86)


def find_price(menu: dict[str, int], item: str) -> int | None:
    return menu.get(item)


print(find_price(prices, "chai"))
print(find_price(prices, "dosa"))
```

Output:

```
40
None
```

| Hint | Meaning |
|---|---|
| `list[float]` | a list whose items are floats |
| `dict[str, int]` | a dict with `str` keys and `int` values |
| `tuple[float, float]` | a tuple of exactly two floats |
| `list[dict[str, float]]` | a list of dicts, each mapping strings to floats |
| `int \| None` | either an `int` or `None` |
| `-> None` | the function returns no value; it is called for its side effect, such as printing or saving a file |

`int | None` is a **union type**: the value may be of either type. It is the usual return type for a lookup that can find nothing, such as `dict.get()`. A `| None` in a return type tells the caller to check for `None` before using the result. For example, `fetch_json()` from Day 15 would be annotated as `def fetch_json(url: str, params: dict | None = None, timeout: float = 10) -> dict | None:`.

The `X | Y` syntax requires Python 3.10 or newer. Older code writes `Optional[int]` and `List[float]`, imported from the `typing` module; they mean the same thing.

---

## 3. Docstrings

A **docstring** is a string literal placed as the first statement of a function, class or module. Python stores it in the object's `__doc__` attribute, and `help()` displays it. Docstrings are the documentation a user of your code reads: editors show them on hover, and documentation generators build reference pages from them.

```python
def add_gst(price: float, rate: float = 18.0) -> float:
    """Return the price including GST at the given rate, rounded to 2 decimals."""
    return round(price * (1 + rate / 100), 2)


print(add_gst.__doc__)
help(add_gst)
```

Output:

```
Return the price including GST at the given rate, rounded to 2 decimals.
Help on function add_gst in module __main__:

add_gst(price: float, rate: float = 18.0) -> float
    Return the price including GST at the given rate, rounded to 2 decimals.

```

The conventions come from PEP 257, Python's docstring guide:

- Use triple double quotes `"""`, even for a single line.
- The first line is a one-line summary in the imperative mood: "Return the price...", not "This function returns...".
- In a longer docstring, leave a blank line after the summary, then give the details.

### Multi-line docstrings

When a function has several parameters or can raise exceptions, document them in separate sections. The layout below is the widely used Google style. Create `my-code/pricing.py`; the rest of the lesson tests this file:

```python
"""Price calculations for an online store."""

GST_RATE = 18.0


def apply_discount(price: float, percent: float) -> float:
    """Return the price after a percentage discount, rounded to 2 decimals.

    Args:
        price: The original price in rupees. Must not be negative.
        percent: The discount, from 0 to 100.

    Returns:
        The discounted price.

    Raises:
        ValueError: If price is negative or percent is outside 0 to 100.
    """
    if price < 0:
        raise ValueError("price cannot be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)


def add_gst(price: float, rate: float = GST_RATE) -> float:
    """Return the price including GST at the given rate, rounded to 2 decimals."""
    return round(price * (1 + rate / 100), 2)


def cart_total(items: list[dict[str, float]]) -> float:
    """Return the sum of price times quantity for every item in the cart."""
    total = 0.0
    for item in items:
        total += item["price"] * item["quantity"]
    return round(total, 2)
```

The first line of the file is a module docstring, which describes the module as a whole. Any code that imports the module can now read its documentation without opening the source file. Create `my-code/helpdemo.py`:

```python
from pricing import apply_discount

help(apply_discount)
```

Output:

```
Help on function apply_discount in module pricing:

apply_discount(price: float, percent: float) -> float
    Return the price after a percentage discount, rounded to 2 decimals.

    Args:
        price: The original price in rupees. Must not be negative.
        percent: The discount, from 0 to 100.

    Returns:
        The discounted price.

    Raises:
        ValueError: If price is negative or percent is outside 0 to 100.

```

### Docstrings versus comments

| | Docstring | Comment |
|---|---|---|
| Written for | people **using** the function | people **reading or changing** the code |
| Explains | what it does, what it takes, what it returns | why a line is written a certain way |
| Available at run time | yes, via `help()` and `__doc__` | no, the interpreter discards comments |

The libraries used later in this course (pandas, scikit-learn, FastAPI) document every public function this way. On Day 20, `help(pd.read_csv)` shows a long example.

---

## 4. The assert Statement

The **`assert` statement** evaluates a condition and raises an **`AssertionError`** if the condition is false. If the condition is true, execution continues with the next line. An optional message after a comma becomes the text of the exception:

![assert condition, message. If the condition is True, nothing happens and the next line runs: assert balance >= 0 passes, so Check passed is printed. If it is False, Python raises AssertionError with the message: assert withdrawal <= balance fails because 800 is not at most 500, giving AssertionError: cannot withdraw 800, balance is 500.](images/assert-flow.svg)

```python
balance = 500
assert balance >= 0
print("Check passed")

withdrawal = 800
assert withdrawal <= balance, f"cannot withdraw {withdrawal}, balance is {balance}"
print("This line is not reached")
```

Output (last line of the error):

```
Check passed
AssertionError: cannot withdraw 800, balance is 500
```

An `assert` expresses a condition that must hold at that point in the program. pytest tests are written as `assert` statements.

### Do not use assert to validate input

Running Python with the `-O` (optimise) option **removes every `assert` statement** from the compiled code. A check such as `assert amount > 0` would then disappear without any warning. Each kind of check therefore has its own tool:

| Purpose | Use |
|---|---|
| Rejecting bad input from users, files or APIs | `if ...: raise ValueError("...")` (Day 10) |
| Checking results inside tests | `assert` |

### A common mistake: parentheses around assert

`assert` is a statement, not a function. The following is the wrong way, because the parentheses turn the condition and message into a single tuple:

```python
quantity = 5
assert (quantity == 1, "quantity must be 1")
print("still running")
```

Output:

```
...: SyntaxWarning: assertion is always true, perhaps remove parentheses?
  assert (quantity == 1, "quantity must be 1")
still running
```

A non-empty tuple is truthy (Day 3), so the assertion always passes, even though `quantity` is not 1. Python prints a warning with the file name and line number (shortened to `...` above). The right way is `assert quantity == 1, "quantity must be 1"`.

---

## 5. Installing and Running pytest

A **test framework** is a tool that discovers tests, runs each one in isolation and reports the results. A plain script of `assert` lines is not enough, because the first failing assertion stops the script and hides every later result. **pytest** is the framework most Python projects use: each test function runs separately, so one failure does not prevent the others from running.

![python -m pytest searches the my-code folder. It skips pricing.py and helpdemo.py because their names do not start with test_. It opens test_pricing.py and collects the three functions whose names start with test_: test_apply_discount_ten_percent, test_apply_discount_zero_percent and test_add_gst_default_rate. Each runs on its own and prints a dot when it passes: 3 passed.](images/test-discovery.svg)

Install it in your virtual environment (Day 12) and add the pinned version to `requirements.txt`:

```
pip install pytest==9.2.0
```

### Naming rules

**Test discovery** is pytest's automatic search for tests. It identifies them by name alone:

| What | Rule | Example |
|---|---|---|
| Test file | starts with `test_` (or ends with `_test.py`) | `test_pricing.py` |
| **Test function** | starts with `test_` | `def test_add_gst_default_rate():` |

Files and functions with any other name are ignored without a warning, so a misnamed test never runs.

### Your first test file

Create `my-code/test_pricing.py` next to `pricing.py`:

```python
from pricing import add_gst, apply_discount


def test_apply_discount_ten_percent():
    assert apply_discount(1000, 10) == 900.0


def test_apply_discount_zero_percent():
    assert apply_discount(499, 0) == 499.0


def test_add_gst_default_rate():
    assert add_gst(100) == 118.0
```

Each test calls the code under test and asserts what the result must be. A test passes if it finishes without an exception, and fails if any exception is raised, including `AssertionError`.

Name tests `test_<function>_<situation>`. A failure report then identifies the broken behaviour from the name alone.

### Running the tests

In the terminal, change into the `my-code` folder and run:

```
python -m pytest
```

Output:

```
============================= test session starts =============================
platform win32 -- Python 3.13.2, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\you\Learning-Python\week-3-professional-practices-data\day-16-testing-type-hints\my-code
collected 3 items

test_pricing.py ...                                                      [100%]

============================== 3 passed in 0.05s ==============================
```

Your `platform` line, `rootdir` folder and timing will differ, and you may see an extra `plugins:` line. The remaining lines mean:

| Line | Meaning |
|---|---|
| `collected 3 items` | test discovery found 3 test functions |
| `test_pricing.py ...` | one character per test: `.` passed, `F` failed, `E` error outside the test body |
| `[100%]` | progress through all tests |
| `3 passed in 0.05s` | the final result |

Prefer `python -m pytest` to the shorter `pytest` command. It runs pytest with the interpreter of your active virtual environment, and it adds the current folder to the import path, so `from pricing import ...` resolves.

### Useful options

| Command | Effect |
|---|---|
| `python -m pytest -v` | verbose: one line per test, with its name and result |
| `python -m pytest -q` | quiet: dots and the summary only |
| `python -m pytest -x` | stop at the first failure |
| `python -m pytest -k gst` | run only tests whose names contain `gst` |
| `python -m pytest test_pricing.py` | run only one file |

With `-v`, the result lines look like this:

```
test_pricing.py::test_apply_discount_ten_percent PASSED                  [ 33%]
test_pricing.py::test_apply_discount_zero_percent PASSED                 [ 66%]
test_pricing.py::test_add_gst_default_rate PASSED                        [100%]

============================== 3 passed in 0.05s ==============================
```

With `-q`:

```
...                                                                      [100%]
3 passed in 0.01s
```

---

## 6. Reading a Failing Test

A test has value only if it fails when the code is wrong. To see a failure, introduce a bug deliberately: in `pricing.py`, change the last line of `add_gst` to `return round(price * rate / 100, 2)`, which returns only the tax instead of the price plus tax. Run the tests again:

![The important lines of a pytest failure report, numbered. 1: test_pricing.py ..F means the third test failed. 2: the heading names the test, test_add_gst_default_rate. 3: the line marked > is the assert that failed. 4: the E line assert 18.0 == 118.0 shows the actual value 18.0 against the expected 118.0, where 18.0 = add_gst(100). 5: test_pricing.py:13 gives the file and line number.](images/failure-report.svg)

```
============================= test session starts =============================
platform win32 -- Python 3.13.2, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\you\Learning-Python\week-3-professional-practices-data\day-16-testing-type-hints\my-code
collected 3 items

test_pricing.py ..F                                                      [100%]

================================== FAILURES ===================================
__________________________ test_add_gst_default_rate __________________________

    def test_add_gst_default_rate():
>       assert add_gst(100) == 118.0
E       assert 18.0 == 118.0
E        +  where 18.0 = add_gst(100)

test_pricing.py:13: AssertionError
=========================== short test summary info ===========================
FAILED test_pricing.py::test_add_gst_default_rate - assert 18.0 == 118.0
========================= 1 failed, 2 passed in 0.16s =========================
```

Read a failure report from the top:

1. `..F`: the third test failed.
2. The heading names the failing test: `test_add_gst_default_rate`.
3. The `>` marks the line that failed.
4. The `E` lines show the values: `add_gst(100)` returned `18.0`, but the test expected `118.0`.
5. `test_pricing.py:13` gives the file and line number.

Together these lines state what was expected, what actually happened and where. Revert the change and confirm that all three tests pass again.

When a test fails, first establish which is wrong, the code or the test. Never change an expected value only to make a test pass.

---

## 7. Testing Exceptions with pytest.raises

![with pytest.raises(ValueError): wraps the call apply_discount(-50, 10). Left: the function raises ValueError, pytest.raises catches it, and the test passes. Right: if the function forgot its check and returned normally, no exception reaches pytest.raises and the test fails with Failed: DID NOT RAISE ValueError.](images/pytest-raises.svg)

**`pytest.raises`** is a context manager, used with a `with` statement (Day 11), that passes only if the code inside the block raises the given exception. It is how you test the error paths of a function: `apply_discount` is specified to reject invalid input with `ValueError`, and that behaviour needs tests as much as the normal result does.

Add these tests to `test_pricing.py`, with `import pytest` at the top of the file:

```python
import pytest

from pricing import add_gst, apply_discount


def test_apply_discount_rejects_negative_price():
    with pytest.raises(ValueError):
        apply_discount(-50, 10)


def test_apply_discount_rejects_percent_above_100():
    with pytest.raises(ValueError, match="between 0 and 100"):
        apply_discount(500, 120)
```

Run `python -m pytest -q`:

```
.....                                                                    [100%]
5 passed in 0.01s
```

The behaviour in detail:

- If `apply_discount(-50, 10)` raises `ValueError`, `pytest.raises` catches it and the test passes.
- If no exception is raised, the test fails with `Failed: DID NOT RAISE ValueError`.
- `match=` additionally checks that the error message contains the given text (it is a regular-expression search). This confirms that the intended check raised the error, not some other one.

Production input includes negative amounts, empty fields and malformed values, so every validation rule deserves its own test.

---

## 8. Comparing Floats with pytest.approx

**`pytest.approx`** wraps an expected number so that `==` compares within a small tolerance instead of exactly. It is needed because floats are stored in binary and many decimal values cannot be represented exactly (Day 2), so a test that compares floats with plain `==` can fail even when the calculation is correct:

```python
import pytest


def test_float_exact():
    assert 0.1 + 0.2 == 0.3


def test_float_approx():
    assert 0.1 + 0.2 == pytest.approx(0.3)
```

Output of `python -m pytest -q test_float.py` (the summary lines):

```
FAILED test_float.py::test_float_exact - assert (0.1 + 0.2) == 0.3
1 failed, 1 passed in 0.09s
```

`0.1 + 0.2` evaluates to `0.30000000000000004`. By default `pytest.approx` accepts a relative difference of one part in a million, so the second test passes.

The functions in `pricing.py` round to 2 decimal places, so `==` is reliable for them. For unrounded results, such as averages or ratios, use `pytest.approx`.

---

## 9. Many Cases with parametrize

![One test function, test_apply_discount_cases, gets a table of five cases of price, percent and expected, such as 1000, 10, 900.0 and 299, 15, 254.15. Each row runs as its own test and is reported as PASSED.](images/parametrize-cases.svg)

**Parametrizing** a test means running one test function several times, once for each set of inputs in a table. Thorough testing of `apply_discount` needs many input combinations, and writing a separate function for each would repeat the same body many times:

```python
@pytest.mark.parametrize(
    "price, percent, expected",
    [
        (1000, 10, 900.0),
        (1000, 0, 1000.0),
        (1000, 100, 0.0),
        (299, 15, 254.15),
        (0, 50, 0.0),
    ],
)
def test_apply_discount_cases(price, percent, expected):
    assert apply_discount(price, percent) == expected
```

The parts of the decorator:

- `@pytest.mark.parametrize` is a decorator, like `@dataclass` on Day 14. Day 17 explains how decorators work.
- The first argument is a string naming the parameters: `"price, percent, expected"`.
- The second argument is a list of tuples, one per test case. The values in each tuple are bound to the parameters in order.
- The function's parameter names must match the names in the string exactly.

Add it to `test_pricing.py` and run `python -m pytest -v test_pricing.py`. The result lines:

```
test_pricing.py::test_apply_discount_ten_percent PASSED                  [ 10%]
test_pricing.py::test_apply_discount_zero_percent PASSED                 [ 20%]
test_pricing.py::test_add_gst_default_rate PASSED                        [ 30%]
test_pricing.py::test_apply_discount_rejects_negative_price PASSED       [ 40%]
test_pricing.py::test_apply_discount_rejects_percent_above_100 PASSED    [ 50%]
test_pricing.py::test_apply_discount_cases[1000-10-900.0] PASSED         [ 60%]
test_pricing.py::test_apply_discount_cases[1000-0-1000.0] PASSED         [ 70%]
test_pricing.py::test_apply_discount_cases[1000-100-0.0] PASSED          [ 80%]
test_pricing.py::test_apply_discount_cases[299-15-254.15] PASSED         [ 90%]
test_pricing.py::test_apply_discount_cases[0-50-0.0] PASSED              [100%]

============================= 10 passed in 0.07s ==============================
```

Each case is reported on its own line, with its inputs in square brackets. If one case fails, the others still run, and the report shows exactly which inputs broke the function.

### Choosing test cases

A good set of test cases covers three groups:

| Group | Purpose | Examples for `apply_discount` |
|---|---|---|
| Normal cases | typical input | `(1000, 10)`, `(299, 15)` |
| **Edge cases** | inputs at the limits of what is allowed | `0` percent, `100` percent, a price of `0` |
| Error cases | bad input that must be rejected | a negative price, `120` percent |

Bugs cluster at the boundaries, typically from a `<` written where `<=` was meant. A function that is correct for 10 percent can still be wrong for exactly 100 percent.

---

## 10. Fixtures

A **fixture** is a function marked with `@pytest.fixture` that prepares data or resources for tests. A test requests a fixture by declaring a parameter with the fixture's name; pytest then calls the fixture and passes its return value in. Fixtures remove duplicated setup code when several tests need the same input:

![The sample_cart fixture returns a list of three cart items. test_cart_total and test_cart_total_after_discount ask for it by naming sample_cart as a parameter, and each gets a fresh copy. test_cart_total_empty does not ask for it.](images/fixtures.svg)

```python
@pytest.fixture
def sample_cart():
    return [
        {"price": 250.0, "quantity": 2},
        {"price": 99.5, "quantity": 1},
        {"price": 40.0, "quantity": 3},
    ]


def test_cart_total(sample_cart):
    assert cart_total(sample_cart) == 719.5


def test_cart_total_after_discount(sample_cart):
    total = cart_total(sample_cart)
    assert apply_discount(total, 10) == 647.55


def test_cart_total_empty():
    assert cart_total([]) == 0.0
```

Add these to `test_pricing.py` (and add `cart_total` to the import line). Running `python -m pytest -q test_pricing.py` now gives:

```
.............                                                            [100%]
13 passed in 0.04s
```

The mechanics:

- `test_cart_total(sample_cart)` never calls `sample_cart()` itself. pytest reads the parameter name, runs the fixture with that name and passes in the result.
- By default the fixture runs again for every test, so each test receives a **fresh** list. A change one test makes to the list cannot affect another. Tests must be independent of each other and of the order they run in.
- `test_cart_total_empty` covers the edge case of an empty cart and needs no fixture.

### Testing files with tmp_path

A test must not overwrite real files or leave files behind. **`tmp_path`** is a built-in pytest fixture that gives each test a new, empty temporary folder as a `Path` object (Day 11).

Create `my-code/receipts.py`:

```python
import json
from pathlib import Path


def save_receipt(path: Path, items: list[dict[str, float]]) -> None:
    """Write the cart items to a JSON file."""
    with path.open("w", encoding="utf-8") as file:
        json.dump(items, file, indent=2)


def load_receipt(path: Path) -> list[dict[str, float]]:
    """Read cart items from a JSON file."""
    with path.open(encoding="utf-8") as file:
        return json.load(file)
```

And `my-code/test_receipts.py`:

```python
from receipts import load_receipt, save_receipt


def test_save_and_load_receipt(tmp_path):
    # Arrange
    items = [{"price": 250.0, "quantity": 2}, {"price": 99.5, "quantity": 1}]
    path = tmp_path / "receipt.json"

    # Act
    save_receipt(path, items)

    # Assert
    assert path.exists()
    assert load_receipt(path) == items
```

Output of `python -m pytest -q test_receipts.py`:

```
.                                                                        [100%]
1 passed in 0.21s
```

This is a round-trip test: data that is saved must load back unchanged. The comments mark the **Arrange-Act-Assert** structure, the standard layout for a readable test:

1. **Arrange**: prepare the inputs.
2. **Act**: call the code under test, usually a single line.
3. **Assert**: check the result.

---

## 11. Writing Code That Is Easy to Test

A **pure function** is a function whose result depends only on its arguments and that has no side effects: it does not print, write files or call a network service. Pure functions are straightforward to test, because the same input always produces the same output. Functions that perform input/output (I/O) are harder: a function from the Day 15 weather project that calls the API, formats the text and prints it needs a network connection to test, and its output changes every hour.

![Split code into two kinds. A pure function such as format_report(place, forecast) -> str takes data and returns data, with no network, files or printing, so a test passes a small dictionary and checks the returned text. An input/output function such as get_forecast(latitude, longitude) -> dict communicates with an external system, here a weather API over the internet, so its result changes every hour: keep it small.](images/pure-vs-io.svg)

The standard design is to separate the two kinds of code:

| Kind | Example | Testing |
|---|---|---|
| **Pure function**: data in, data out; no network, files or printing | `format_report(place, forecast) -> str` | pass a small dictionary, assert on the returned text |
| I/O function: communicates with an external system | `get_forecast(latitude, longitude) -> dict` | kept as small as possible; checked manually or in separate integration tests |

Most of the program then consists of pure logic, which you test with small hand-written dictionaries shaped like the API response. Unit tests must be fast and deterministic (same result on every run), so they should never call live APIs.

Type hints make this separation visible: `def format_report(place: dict, forecast: dict) -> str:` shows from the signature alone that the function takes data and returns text.

---

## 12. Test-Driven Development

![The test-driven development cycle. Red: write a test that fails. Green: write the minimum code that makes it pass. Refactor: improve the code while the test stays green. Then repeat.](images/tdd.svg)

**Test-driven development (TDD)** is a workflow in which you write a failing test before the code that makes it pass. It reverses the order used so far in this lesson, and is repeated in short cycles:

1. **Red**: write a test for behaviour the code does not have yet. Run it and confirm that it fails.
2. **Green**: write the simplest code that makes the test pass.
3. **Refactor**: improve the code's structure, running the tests after each change.

Writing the test first forces you to specify exactly what the function must do, including edge cases, before any implementation exists.

Example: an Indian PIN code (postal code) has exactly 6 digits and does not start with 0. Before writing any logic, write the tests in `my-code/test_pincode.py`:

```python
import pytest

from pincode import is_valid_pincode


@pytest.mark.parametrize("text", ["411001", "560034", "110001"])
def test_valid_pincodes(text):
    assert is_valid_pincode(text) is True


@pytest.mark.parametrize("text", ["011001", "41100", "4110011", "41100A", "", " 411001"])
def test_invalid_pincodes(text):
    assert is_valid_pincode(text) is False
```

The invalid cases cover a leading zero, too short, too long, a letter, an empty string and a leading space.

**Red.** Create `my-code/pincode.py` containing only the signature, the docstring and a placeholder return value:

```python
def is_valid_pincode(text: str) -> bool:
    """Return True if text is a valid 6-digit Indian PIN code."""
    return False
```

Run `python -m pytest -q --tb=no test_pincode.py` (`--tb=no` hides the long failure details):

```
FFF......                                                                [100%]
=========================== short test summary info ===========================
FAILED test_pincode.py::test_valid_pincodes[411001] - AssertionError: assert ...
FAILED test_pincode.py::test_valid_pincodes[560034] - AssertionError: assert ...
FAILED test_pincode.py::test_valid_pincodes[110001] - AssertionError: assert ...
3 failed, 6 passed in 0.02s
```

The three valid PIN codes fail, as expected. Seeing a test fail first proves that it can detect the missing behaviour; a test that has never failed may be passing for the wrong reason.

**Green.** Replace the placeholder with the real logic:

```python
def is_valid_pincode(text: str) -> bool:
    """Return True if text is a valid 6-digit Indian PIN code."""
    return len(text) == 6 and text.isdigit() and text[0] != "0"
```

Run the tests again:

```
.........                                                                [100%]
9 passed in 0.02s
```

The order of the conditions matters because of **short-circuit evaluation**: `and` stops at the first false operand and does not evaluate the rest. For the empty string, `len(text) == 6` is false, so `text[0]`, which would raise `IndexError`, is never evaluated.

**Refactor.** This function is already minimal. In larger functions, this step is where you rename variables and remove duplication, while the passing tests confirm that the behaviour is unchanged.

### Project layout for tests

In this lesson the tests sit next to the code in `my-code/`. Larger projects keep them in a separate folder:

```
weather-app/
    weather.py
    tests/
        test_weather.py
```

Run `python -m pytest` from the project folder (`weather-app/`), not from inside `tests/`. pytest searches all subfolders, and the project folder is then on the import path, so `import weather` works.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| test file named `pricing_tests.py` | `no tests ran in 0.01s` | the file name does not match `test_*.py` or `*_test.py` | rename it to `test_pricing.py` |
| `def check_discount():` in a test file | the test is silently skipped | test functions must start with `test_` | rename it to `test_discount` |
| running `pytest` (not `python -m pytest`) with tests in a `tests/` folder | `E   ModuleNotFoundError: No module named 'pricing'` | the project folder is not on the import path | run `python -m pytest` from the project folder |
| `assert 0.1 + 0.2 == 0.3` | `assert (0.1 + 0.2) == 0.3` (test fails) | floats are not exact | `assert 0.1 + 0.2 == pytest.approx(0.3)` |
| `with pytest.raises(ValueError):` around code that does not raise | `Failed: DID NOT RAISE ValueError` | the function accepted invalid input | add the missing check in the function, or fix the test's input |
| `sample_cart()` called inside a test | `Fixture "sample_cart" called directly. Fixtures are not meant to be called directly, ...` | fixtures are requested, not called | add `sample_cart` as a parameter of the test function |
| `@pytest.mark.parametrize("price, expected", ...)` with `def test_gst(price, expectd):` | `In test_param.py::test_gst: function uses no argument 'expected'` | the parameter names do not match the string | use exactly the same names in both places |
| `assert (quantity == 1, "quantity must be 1")` | `SyntaxWarning: assertion is always true, perhaps remove parentheses?` | the parentheses create a non-empty tuple, which is always truthy | `assert quantity == 1, "quantity must be 1"` |
| `def label(count: int)` called with `"three"` | no error | type hints are not checked at runtime | validate input with `if`/`raise`, or use a static type checker |
| `assert amount > 0` to validate user input | no error when run with `python -O` | `-O` removes all `assert` statements | `if amount <= 0: raise ValueError(...)` |

---

## Summary

```python
# Type hints and a docstring
def find_price(menu: dict[str, int], item: str) -> int | None:
    """Return the price of item, or None if it is not on the menu.

    Args:
        menu: Item names mapped to prices in rupees.
        item: The item to look up.

    Returns:
        The price, or None.
    """
    return menu.get(item)

help(find_price)                     # shows the signature and docstring
find_price.__annotations__           # the hints as a dict

# assert: for tests, not for input validation
assert total >= 0, "total must not be negative"

# test_pricing.py
import pytest
from pricing import apply_discount

def test_apply_discount_ten_percent():                   # name starts with test_
    assert apply_discount(1000, 10) == 900.0

def test_rejects_negative_price():
    with pytest.raises(ValueError, match="negative"):    # must raise
        apply_discount(-50, 10)

def test_average():
    assert 10 / 3 == pytest.approx(3.3333333)            # float tolerance

@pytest.mark.parametrize("price, percent, expected", [(1000, 10, 900.0), (0, 50, 0.0)])
def test_cases(price, percent, expected):
    assert apply_discount(price, percent) == expected

@pytest.fixture
def sample_cart():
    return [{"price": 250.0, "quantity": 2}]

def test_total(sample_cart):                             # fixture requested by name
    ...

def test_save(tmp_path):                                 # built-in temporary folder
    path = tmp_path / "file.json"
```

```
python -m pytest            run all tests in this folder and below
python -m pytest -v         one line per test
python -m pytest -q         quiet output
python -m pytest -x         stop at the first failure
python -m pytest -k gst     only tests whose names contain "gst"
```

---

## Self-Check

Answer each question before you open the answers.

**1.** A function is defined as `def area(width: float, height: float) -> float:`. What happens when you call `area("5", 2)`?

**2.** Which of these will pytest discover and run: `test_cart.py::test_total`, `cart_test.py::test_total`, `cart_tests.py::test_total`, `test_cart.py::total_test`?

**3.** Why should you not use `assert` to check that a user entered a positive amount?

**4.** Write a test that checks that `int("abc")` raises a `ValueError`.

**5.** In TDD, why must you watch a new test fail before writing the code?

<details>
<summary>Answers</summary>

1. Python does not check type hints, so the call runs. If the body is `return width * height`, then `"5" * 2` returns `"55"` with no error. Hints alone do not validate input.
2. `test_cart.py::test_total` and `cart_test.py::test_total`. `cart_tests.py` does not match either file pattern, and `total_test` does not start with `test_`.
3. Running Python with the `-O` option removes all `assert` statements, so the check would disappear. Input validation belongs in an `if` statement that raises an exception such as `ValueError`.
4. ```python
   import pytest

   def test_int_rejects_letters():
       with pytest.raises(ValueError):
           int("abc")
   ```
5. A failing test proves that the test can detect the missing behaviour. A test that passes before the code exists either checks nothing useful or contains a mistake of its own.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
