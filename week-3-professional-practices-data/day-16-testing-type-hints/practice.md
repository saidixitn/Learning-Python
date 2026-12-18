# Day 16: Practice

## Instructions

- Type every line yourself rather than copying and pasting.
- Work on each exercise for at least 20 minutes before opening a hint.
- Hints are provided, not solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 16 review`.
- Save each exercise in `my-code/`. From Exercise 3 onward, each exercise has two files: the module (for example `temperature.py`) and its test file (`test_temperature.py`).
- Activate your virtual environment and install pytest if it is not installed yet: `pip install pytest==9.2.0`.
- Run tests from inside `my-code/` with `python -m pytest`. To run one file only: `python -m pytest -q test_temperature.py`.
- Every function you write today must have type hints and a docstring.
- The times in pytest's output (`in 0.02s`) will differ on your computer.

---

## Level 1: Fundamentals

### Exercise 1: Document a function

The two functions below are correct but have unclear parameter names and no documentation. Rewrite them with type hints and docstrings. Rename `w` and `h` to `weight_kg` and `height_m`, so the names state the units. Give `bmi` a full Google-style docstring (summary, `Args:`, `Returns:`) and `bmi_category` a one-line docstring.

```python
def bmi(w, h):
    return round(w / h ** 2, 1)


def bmi_category(value):
    if value < 18.5:
        return "Underweight"
    if value < 25:
        return "Normal"
    if value < 30:
        return "Overweight"
    return "Obese"
```

Then print the BMI and category for 68 kg and 1.72 m, the annotations of `bmi`, and the docstring of `bmi_category`. Finally, call `help(bmi)` and check that it shows your signature and docstring.

Expected output (before the `help()` text):

```
23.0 Normal
{'weight_kg': <class 'float'>, 'height_m': <class 'float'>, 'return': <class 'float'>}
Return the BMI category name for a BMI value.
```

<details><summary>Hint</summary>

Annotations are stored in the function's `__annotations__` attribute and the docstring in `__doc__`. The summary line of a docstring is written as a command: "Return ...".
</details>

---

### Exercise 2: Assertions

Write a function `is_even(number: int) -> bool`. Below it, write four `assert` statements that check it with `4`, `0`, `7` and `-3`. Then print `All checks passed`.

Next, after the `print()` call, add a fifth assertion that is deliberately wrong: it claims `is_even(7)` is `True`, with the message `is_even(7) should be True`. Run the file again.

Expected output (last line of the error):

```
All checks passed
AssertionError: is_even(7) should be True
```

Then remove the incorrect assertion so the file runs without errors.

<details><summary>Hint</summary>

To check that something is false, assert `not is_even(7)` or `is_even(7) is False`. The message goes after a comma, with no parentheses around the assertion.
</details>

---

### Exercise 3: Your first test file

Create `temperature.py` with two functions: `celsius_to_fahrenheit(celsius: float) -> float` and `fahrenheit_to_celsius(fahrenheit: float) -> float`. Do not round the results.

Create `test_temperature.py` with four tests:

| Test | Check |
|---|---|
| freezing point | `0` C is `32` F |
| boiling point | `100` C is `212` F |
| fever | `36.6` C is `97.88` F |
| reverse | `212` F is `100` C |

Expected output of `python -m pytest -q test_temperature.py`:

```
....                                                                     [100%]
4 passed in 0.02s
```

<details><summary>Hint 1</summary>

The formula is `celsius * 9 / 5 + 32`.
</details>

<details><summary>Hint 2</summary>

One of the four tests fails with `==` because of float rounding. Run the tests, read the failure report, and decide which comparison needs `pytest.approx`.
</details>

---

## Level 2: Application

### Exercise 4: Testing exceptions

Create `bank.py` with `withdraw(balance: float, amount: float) -> float`, which returns the new balance. It must raise `ValueError("amount must be positive")` if `amount` is zero or negative, and `ValueError("insufficient balance")` if `amount` is greater than `balance`.

Write five tests in `test_bank.py`: a normal withdrawal, withdrawing the exact balance (an edge case), a zero amount, a negative amount, and an amount larger than the balance. The three error tests must use `pytest.raises` with `match=`.

Expected output of `python -m pytest -q test_bank.py`:

```
.....                                                                    [100%]
5 passed in 0.01s
```

Then break the function deliberately (remove the balance check) and confirm that exactly one test fails with `DID NOT RAISE`. Restore the check afterwards.

<details><summary>Hint</summary>

`match=` searches the error message for the given text, so `match="insufficient"` is sufficient. Withdrawing exactly the balance must succeed and return `0`, so the condition is `>`, not `>=`.
</details>

---

### Exercise 5: Boundaries with parametrize

Create `grades.py` with `grade(marks: int) -> str`:

| Marks | Grade |
|---|---|
| 90 to 100 | `A` |
| 75 to 89 | `B` |
| 60 to 74 | `C` |
| 40 to 59 | `D` |
| 0 to 39 | `F` |
| below 0 or above 100 | raise `ValueError` |

In `test_grades.py`, write **two** parametrized tests:

- one that checks ten valid marks, at both edges of every grade: `100`, `90`, `89`, `75`, `74`, `60`, `59`, `40`, `39`, `0`
- one that checks that `-1` and `101` raise `ValueError`

Expected output of `python -m pytest -q test_grades.py`:

```
............                                                             [100%]
12 passed in 0.02s
```

<details><summary>Hint 1</summary>

The list for the first test contains tuples such as `(90, "A")`. The second test needs only one parameter name, so its list can contain plain values: `[-1, 101]`.
</details>

<details><summary>Hint 2</summary>

Run with `-v` to list each case with its inputs, such as `test_grade[89-B]`.
</details>

---

### Exercise 6: A fixture for order data

Create `orders.py` for a food delivery dashboard, with the four functions below. Each takes a list of order dictionaries. Only orders with the status `"delivered"` count towards revenue.

| Function | Returns |
|---|---|
| `total_revenue(orders)` | the sum of the delivered amounts |
| `average_order_value(orders)` | the average delivered amount, rounded to 2 decimals; `0.0` if there are no delivered orders |
| `orders_by_status(orders, status)` | a list of the order IDs with that status |
| `revenue_by_restaurant(orders)` | a dict of delivered revenue per restaurant |

In `test_orders.py`, create a fixture named `orders` that returns this data. Write one test per function that uses it, plus a fifth test for `average_order_value([])`:

```python
[
    {"id": 1, "restaurant": "Spice Route", "amount": 450.0, "status": "delivered"},
    {"id": 2, "restaurant": "Dosa Corner", "amount": 180.0, "status": "cancelled"},
    {"id": 3, "restaurant": "Spice Route", "amount": 320.0, "status": "delivered"},
    {"id": 4, "restaurant": "Tandoor House", "amount": 610.0, "status": "delivered"},
    {"id": 5, "restaurant": "Dosa Corner", "amount": 240.0, "status": "on the way"},
]
```

The expected values: total revenue `1380.0`, average `460.0`, `orders_by_status(orders, "cancelled")` gives `[2]`, revenue by restaurant `{"Spice Route": 770.0, "Tandoor House": 610.0}`.

Expected output of `python -m pytest -q test_orders.py`:

```
.....                                                                    [100%]
5 passed in 0.01s
```

<details><summary>Hint</summary>

The type hint for the parameter can be `list[dict]`. For `revenue_by_restaurant`, use the group-by pattern from Day 6. For the empty case, check whether the list of delivered amounts is empty before dividing.
</details>

---

## Level 3: Challenge

### Exercise 7: Test first, then code

A UPI ID is the payment address used by India's Unified Payments Interface, in the form `riya.sharma@okbank`. For this exercise, a valid ID follows these rules:

- It contains exactly one `@`.
- The username (before `@`) has at least 3 characters, and uses only letters, digits, `.`, `-` and `_`.
- The handle (after `@`) has at least 2 characters, and uses only letters.

Follow the TDD cycle:

1. Write `test_upi.py` first, with two parametrized tests. Valid IDs: `riya.sharma@okbank`, `9876543210@upi`, `arjun_99@paybank`. Invalid IDs: `riya@`, `@okbank`, `ri@okbank`, `riya sharma@okbank`, `riya@@okbank`, `riya@ok1bank`, `riyaokbank`.
2. Create `upi.py` with `is_valid_upi_id(text: str) -> bool` that only returns `False`. Run the tests and confirm that the valid cases fail (red).
3. Write the real logic. Run the tests and confirm that they all pass (green).

Expected output at step 2 (`python -m pytest -q --tb=no test_upi.py`):

```
FFF.......                                                               [100%]
=========================== short test summary info ===========================
FAILED test_upi.py::test_valid[riya.sharma@okbank] - AssertionError: assert F...
FAILED test_upi.py::test_valid[9876543210@upi] - AssertionError: assert False...
FAILED test_upi.py::test_valid[arjun_99@paybank] - AssertionError: assert Fal...
3 failed, 7 passed in 0.02s
```

Expected output at step 3:

```
..........                                                               [100%]
10 passed in 0.02s
```

<details><summary>Hint 1</summary>

Check the number of `@` characters first with `text.count("@")`. Only after that check is it safe to split the text into exactly two parts.
</details>

<details><summary>Hint 2</summary>

For the username, build a set of allowed characters and check that `set(username) <= allowed` (`<=` means "is a subset of" for sets). For the handle, the string method `isalpha()` does the whole check.
</details>

---

### Exercise 8: Catch the bugs with tests

This function splits a restaurant bill between several people. It contains more than one bug. Copy it into `bill.py` unchanged:

```python
def split_bill(total, people, tip_percent=0):
    """Return each person's share of the bill including the tip, rounded to 2 decimals.

    Raises ValueError if people is less than 1 or total is negative.
    """
    tip = total * tip_percent / 100
    return round(total + tip / people, 2)
```

Do not read the function body yet. Write tests in `test_bill.py` from the **docstring only**, in the same way you would test a function written by someone else against its specification. Use these examples:

| Call | Expected |
|---|---|
| `split_bill(1200, 4)` | `300.0` |
| `split_bill(1000, 4, 10)` | `275.0` |
| `split_bill(999, 3)` | `333.0` |
| `split_bill(100, 3)` | `33.33` |
| `split_bill(500, 0)` | raises `ValueError` |
| `split_bill(-100, 2)` | raises `ValueError` |

Expected output of the first run (`python -m pytest -q --tb=no test_bill.py`):

```
FFFFFF                                                                   [100%]
=========================== short test summary info ===========================
FAILED test_bill.py::test_even - assert 1200.0 == 300.0
FAILED test_bill.py::test_tip - assert 1025.0 == 275.0
FAILED test_bill.py::test_three - assert 999.0 == 333.0
FAILED test_bill.py::test_round - assert 100.0 == 33.33
FAILED test_bill.py::test_zero_people - ZeroDivisionError: division by zero
FAILED test_bill.py::test_negative_total - Failed: DID NOT RAISE ValueError
6 failed in 0.02s
```

Your test names may differ. On Python 3.13 or older, the zero-people line says `float division by zero`.

Now use the failure messages to locate and fix every bug. Add type hints, and run the tests until all six pass.

<details><summary>Hint 1</summary>

Compare `1200.0` with the expected `300.0`: the total was not divided at all. Consider operator precedence (Day 2): which operation does Python evaluate first in `total + tip / people`?
</details>

<details><summary>Hint 2</summary>

The `ZeroDivisionError` shows that the input is never validated. Add checks at the top of the function that raise `ValueError` before any calculation.
</details>

---

## Project: Tested Expense Toolkit

Build a small, fully tested module for tracking expenses, in two files: `my-code/expenses.py` and `my-code/test_expenses.py`.

**Requirements for `expenses.py`**

- [ ] Every function has type hints and a docstring
- [ ] `parse_amount(text: str) -> float` converts text to a number. It accepts `"450"`, `"Rs. 450"`, `"Rs.75"`, `"1,250.50"` and `" 99 "`. It raises `ValueError` for text that is empty, not a number, zero or negative
- [ ] `make_expense(item: str, category: str, amount: float) -> dict` returns `{"item": ..., "category": ..., "amount": ...}`. It strips spaces, stores the category in lowercase, and raises `ValueError` for an empty item name
- [ ] `category_totals(expenses: list[dict]) -> dict[str, float]` returns the total per category
- [ ] `top_category(expenses: list[dict]) -> str | None` returns the category with the highest total, or `None` for an empty list
- [ ] `save_expenses(path: Path, expenses: list[dict]) -> None` and `load_expenses(path: Path) -> list[dict]`; loading a file that does not exist returns `[]`

**Requirements for `test_expenses.py`**

- [ ] At least 15 tests in total (each parametrized case counts as one)
- [ ] A parametrized test for valid amounts and another for invalid amounts
- [ ] A fixture with at least three sample expenses, used by several tests
- [ ] `pytest.raises` for every rule that rejects input
- [ ] A save-and-load round-trip test and a missing-file test, both using `tmp_path`
- [ ] All tests pass

**Sample run** (`python -m pytest -v`; your test names and count will differ)

```
test_expenses.py::test_parse_amount_valid[450-450.0] PASSED              [  5%]
test_expenses.py::test_parse_amount_valid[Rs. 450-450.0] PASSED          [ 11%]
test_expenses.py::test_parse_amount_valid[1,250.50-1250.5] PASSED        [ 17%]
test_expenses.py::test_parse_amount_valid[ 99 -99.0] PASSED              [ 23%]
test_expenses.py::test_parse_amount_valid[Rs.75-75.0] PASSED             [ 29%]
test_expenses.py::test_parse_amount_valid[0.5-0.5] PASSED                [ 35%]
test_expenses.py::test_parse_amount_invalid[abc] PASSED                  [ 41%]
test_expenses.py::test_parse_amount_invalid[] PASSED                     [ 47%]
test_expenses.py::test_parse_amount_invalid[-20] PASSED                  [ 52%]
test_expenses.py::test_parse_amount_invalid[0] PASSED                    [ 58%]
test_expenses.py::test_make_expense_normalises_category PASSED           [ 64%]
test_expenses.py::test_make_expense_rejects_empty_item PASSED            [ 70%]
test_expenses.py::test_category_totals PASSED                            [ 76%]
test_expenses.py::test_top_category PASSED                               [ 82%]
test_expenses.py::test_top_category_empty PASSED                         [ 88%]
test_expenses.py::test_save_and_load_round_trip PASSED                   [ 94%]
test_expenses.py::test_load_missing_file_returns_empty_list PASSED       [100%]

============================= 17 passed in 0.20s ==============================
```

**Extensions**

- Test your Day 15 weather project: move the text-building code into a pure function `format_report(place: dict, forecast: dict) -> str`, and test it with small hand-written dictionaries shaped like the API response. No test may call the internet.
- Add `def monthly_summary(expenses: list[dict]) -> str` that returns a formatted multi-line report, and test the exact text it returns.
- Run `python -m pytest --durations=3` to list your three slowest tests.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Tested Expense Toolkit project completed, with every test passing
- [ ] Every function written today has type hints and a docstring
- [ ] You have seen at least one test fail and used the report to locate the bug
- [ ] Self-check score of 4/5 or higher
- [ ] `pytest` added to `requirements.txt` with a pinned version
- [ ] Code committed and pushed to GitHub

Next: [Day 17: Iterators, Generators and Decorators](../day-17-generators-decorators/lesson.md)
