# Day 17: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 17 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- Every function you write today must have type hints and a docstring (Day 16). Every decorator must use `@wraps`.
- Times measured with `time.perf_counter()` will differ on your computer.

---

## Level 1: Fundamentals

### Exercise 1: Step through an iterator

```python
transactions = [499, 1250, 80]
```

Using `iter()` and `next()`, print the first two transactions with labels. Then use a `for` loop **on the same iterator** to print the remaining ones. Finally, call `next()` once more with a default value so that no exception is raised.

Expected output:

```
First: 499
Second: 1250
Remaining: 80
No more transactions
```

<details><summary>Hint</summary>

A `for` loop over an iterator continues from the iterator's current position, not from the beginning. `next(iterator, default)` returns `default` when the iterator is exhausted.
</details>

---

### Exercise 2: A generator function

Write a generator function `squares_up_to(limit: int)` that yields the squares `1, 4, 9, ...` as long as the square is not greater than `limit`. Print `list(squares_up_to(50))` and `sum(squares_up_to(1000))`.

Expected output:

```
[1, 4, 9, 16, 25, 36, 49]
10416
```

<details><summary>Hint</summary>

Keep a counter `n` that starts at 1. Use a `while` loop whose condition checks `n * n` against the limit, yield the square, then increase `n`. You do not know in advance how many squares there will be, which is why a `while` loop fits better than `for ... in range(...)`.
</details>

---

### Exercise 3: Generator expressions only

```python
orders = [("Pune", 450), ("Delhi", 1200), ("Pune", 300), ("Mumbai", 800), ("Delhi", 150)]
```

Produce each line below with a single expression that uses a generator expression. Do not create any list, and do not write a `for` statement on its own line. "Big orders" are orders above 500; the last line lists their cities in the order they appear.

Expected output:

```
Total: 2900
Orders above 500: 2
Largest Pune order: 450
Any order below 200: True
Big orders from: Delhi, Mumbai
```

<details><summary>Hint 1</summary>

Unpack each tuple inside the expression: `for city, amount in orders`. A condition can be added at the end with `if`.
</details>

<details><summary>Hint 2</summary>

Counting is `sum(1 for ... if ...)`. The last line uses `", ".join(...)` with a generator expression as its argument.
</details>

---

## Level 2: Application

### Exercise 4: The disappearing average

This code is meant to print the highest mark and the average mark:

```python
marks = map(int, ["78", "92", "65", "88"])
print("Highest:", max(marks))
print("Average:", sum(marks) / 4)
```

Actual output:

```
Highest: 92
Average: 0.0
```

In a comment at the top of your file, explain in two sentences why the average is `0.0` and why no error was raised. Then fix the code. Also replace the hard-coded `4` with something that stays correct if marks are added.

Expected output after the fix:

```
Highest: 92
Average: 80.75
```

<details><summary>Hint</summary>

What type of object does `map()` return, and what happens to it after `max()` has looped over it? `len()` does not work on that type, so the fix also solves the second problem.
</details>

---

### Exercise 5: Transaction log pipeline

Create `transactions.log` with this content (the empty line is intentional):

```
2026-12-18 09:15 TXN1001 450 SUCCESS
2026-12-18 09:17 TXN1002 1200 FAILED
2026-12-18 09:20 TXN1003 75 SUCCESS

2026-12-18 09:24 TXN1004 3000 FAILED
2026-12-18 09:31 TXN1005 640 SUCCESS
```

Write three generator functions and connect them into a pipeline:

| Function | Yields |
|---|---|
| `read_lines(path)` | each line of the file, stripped, skipping empty lines |
| `parse(lines)` | a dict per line with the keys `id`, `amount` (an `int`) and `status` |
| `only_status(records, status)` | only the records with the given status |

Print each failed transaction, then the total amount of failed transactions.

Expected output:

```
TXN1002 failed: Rs. 1200
TXN1004 failed: Rs. 3000
Failed total: Rs. 4200
```

<details><summary>Hint 1</summary>

`read_lines` opens the file with `with` and loops over the file object, yielding inside the `with` block. The file stays open while the generator is paused, and closes when the generator finishes.
</details>

<details><summary>Hint 2</summary>

The pipeline is exhausted after the first loop. For the total, build a new pipeline and pass it to `sum()` with a generator expression.
</details>

---

### Exercise 6: A logging decorator

Write a decorator `log_call` that prints the function name with its arguments before each call, and the return value after it. Use `repr()` for argument values, write keyword arguments as `name=value`, and use `@wraps`. Apply it to:

```python
@log_call
def add_to_cart(cart: list[str], item: str, price: float) -> int:
    """Add item to cart and return the number of items."""
    cart.append(item)
    return len(cart)
```

Call it twice, then print the function's name.

```python
cart = []
add_to_cart(cart, "chai", price=20)
add_to_cart(cart, "samosa", price=15)
print("Name kept:", add_to_cart.__name__)
```

Expected output:

```
-> add_to_cart([], 'chai', price=20)
<- add_to_cart returned 1
-> add_to_cart(['chai'], 'samosa', price=15)
<- add_to_cart returned 2
Name kept: add_to_cart
```

<details><summary>Hint 1</summary>

Build a list of strings: one `repr(value)` for each item in `args`, and one `f"{name}={value!r}"` for each pair in `kwargs.items()`. Then join them with `", "`.
</details>

<details><summary>Hint 2</summary>

The arguments are printed before the call, so the second line shows the cart as it was before `"samosa"` was added. Remember to return the result from the wrapper.
</details>

---

## Level 3: Challenge

### Exercise 7: A configurable retry decorator

Write a decorator factory `retry(attempts: int, delay: float, exceptions: tuple)`:

- If the function raises one of the listed exception types, print a message, wait `delay` seconds with `time.sleep()`, and try again. The delay doubles after each failure.
- If the last attempt also fails, re-raise that exception.
- Any other exception type is **not** retried: it passes straight through to the caller.
- On success, print which attempt succeeded and return the result.

Test it with this simulated stock-quote function, which fails twice and then succeeds:

```python
calls = 0


@retry(attempts=3, delay=0.5, exceptions=(ConnectionError, TimeoutError))
def fetch_quote(symbol: str) -> float:
    """Pretend to fetch a share price; fails on the first two calls."""
    global calls
    calls += 1
    if calls == 1:
        raise TimeoutError("no response")
    if calls == 2:
        raise ConnectionError("connection reset")
    return 2450.75


print("Quote:", fetch_quote("ACME"))
```

Then decorate a second function, `bad_input(symbol)`, with the same `@retry(...)` line. It always raises `ValueError("symbol must not be empty")`. Call it inside `try`/`except ValueError as error:` and print `f"ValueError: {error}"`. Because `ValueError` is not in the `exceptions` tuple, it must not be retried, so no retry message appears.

Expected output:

```
fetch_quote attempt 1 failed (TimeoutError). Retrying in 0.5 s.
fetch_quote attempt 2 failed (ConnectionError). Retrying in 1.0 s.
fetch_quote succeeded on attempt 3
Quote: 2450.75
ValueError: symbol must not be empty
```

<details><summary>Hint 1</summary>

`except exceptions as error:` works with a tuple of exception classes. Any exception not in the tuple is not caught by that block, so it leaves the wrapper automatically.
</details>

<details><summary>Hint 2</summary>

Inside the `except` block, check whether this was the last attempt. If it was, a bare `raise` re-raises the exception that is currently being handled. Keep the current delay in a local variable inside the wrapper and double it after each sleep.
</details>

---

### Exercise 8: Measure a cache

Combine `@timer` (Section 11 of the lesson) and `@cache` on a function that simulates a slow API call:

```python
@timer
@cache
def slow_square(n: int) -> int:
    """Return n squared after a simulated 0.2-second delay."""
    time.sleep(0.2)
    return n * n


print(slow_square(4))
print(slow_square(4))
print(slow_square(5))
```

Sample output (the times will differ):

```
slow_square took 200.32 ms
16
slow_square took 0.00 ms
16
slow_square took 200.30 ms
25
```

Then swap the two decorator lines, so that `@cache` is on top, and run the program again. In a comment, explain why the output changes, using the rule that decorators are applied from the bottom up.

<details><summary>Hint</summary>

Write out the equivalent assignment for each order, for example `slow_square = timer(cache(slow_square))`. Then ask: when a result comes from the cache, is the timing wrapper still called?
</details>

---

## Project: Server Log Analyzer

Analyse a web server log with 200,000 lines using a generator pipeline, without ever loading the whole file into memory.

**Setup.** Save this script as `my-code/make_log.py` and run it once. It creates `access.log` (about 7 MB) with simulated requests. It is setup code, not part of the exercise, so you may copy it. Add `access.log` to your `.gitignore`.

```python
"""Create access.log: 200,000 simulated web server requests (setup script)."""
import random
from pathlib import Path

rng = random.Random(42)
PATHS = ["/menu", "/order", "/track", "/login", "/payment"]
PATH_WEIGHTS = [40, 25, 20, 10, 5]
STATUSES = [200, 201, 400, 404, 500]
STATUS_WEIGHTS = [80, 10, 4, 4, 2]

with Path("access.log").open("w", encoding="utf-8") as file:
    for number in range(200_000):
        minute = number // 1000
        clock = f"{9 + minute // 60:02d}:{minute % 60:02d}"
        path = rng.choices(PATHS, PATH_WEIGHTS)[0]
        status = rng.choices(STATUSES, STATUS_WEIGHTS)[0]
        duration = rng.randint(10, 300)
        if path == "/payment":
            duration += rng.randint(100, 900)
        if status == 500:
            duration = rng.randint(2000, 5000)
        file.write(f"2026-12-18 {clock} {path} {status} {duration}ms\n")

print("Created access.log")
```

Each line looks like this:

```
2026-12-18 09:00 /order 200 150ms
```

Because the random generator is created with a fixed seed (`42`), your file will contain exactly the same lines as the sample, so your numbers should match the sample output below.

**Requirements** (in `my-code/log_analyzer.py`)

- [ ] `read_lines(path)` and `parse(lines)` are generator functions; no line of your code calls `read()` or `readlines()`
- [ ] One function `analyze(path)` makes a **single pass** over the pipeline and collects: the number of requests, the count per status code, the average response time per path, and the number of `5xx` errors per minute
- [ ] A `@timer` decorator (with `@wraps` and `time.perf_counter()`) reports how long `analyze` took
- [ ] The report prints the error count and percentage (`4xx` and `5xx` together), the counts by status in ascending order, the average time per path from slowest to fastest, and the minute with the most server errors
- [ ] Use `itertools.batched` to take the first 1,000 parsed records and print the slowest response among them
- [ ] All functions have type hints and docstrings

**Sample run** (the `analyze took` time will differ)

```
analyze took 323 ms
Requests : 200,000
Errors   : 19,981 (10.0%)
By status:
  200: 159,783
  201: 20,236
  400: 8,041
  404: 7,972
  500: 3,968
Average response time by path:
  /payment    713.4 ms
  /menu       222.8 ms
  /track      221.9 ms
  /order      220.4 ms
  /login      218.0 ms
Most server errors in one minute: 31 at 10:39
First batch: 1000 records, slowest 4996 ms
```

**Extensions**

- Write a second version of `analyze` that uses `file.readlines()` and a list of parsed dicts. Time both versions, and compare their peak memory with the standard-library module `tracemalloc` (`tracemalloc.start()`, then `tracemalloc.get_traced_memory()`). Write the results in a comment.
- Add `def slow_requests(records, threshold_ms: int)` as one more pipeline step, and print the first five requests slower than 3,000 ms using `islice`.
- Write pytest tests (Day 16) for `parse()` using a short list of strings instead of the file.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Server Log Analyzer project completed, with numbers matching the sample
- [ ] You can explain, without notes, why a generator can be looped over only once
- [ ] Every decorator you wrote uses `@wraps`
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub (with `access.log` ignored)

Next: [Day 18: NumPy, Part 1](../day-18-numpy-part-1/lesson.md)
