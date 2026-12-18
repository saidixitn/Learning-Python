# Day 17: Iterators, Generators and Decorators

You have written many `for` loops, and you have put `@dataclass` and `@pytest.fixture` above definitions. This lesson explains how both work.

- The first half covers **iterators and generators**: how Python gives you items one at a time. This lets you handle large files and endless data without loading everything into memory.
- The second half covers **decorators**: functions that wrap other functions to add behaviour, such as timing, retrying and caching. FastAPI (Day 27) uses decorators such as `@app.get("/")`.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain the difference between an iterable and an iterator, and use `iter()` and `next()`
- Describe what a `for` loop does internally, and why an iterator can be used only once
- Write generator functions with `yield`, and generator expressions
- Explain lazy evaluation and when it saves memory
- Build a data pipeline from several generators, and use `itertools` helpers
- Treat functions as objects: pass them, return them, and create closures
- Write decorators, including one that times a function with `time.perf_counter()`
- Preserve a function's name and docstring with `functools.wraps`
- Write a decorator that takes arguments, and use `functools.cache`

## Key Terms

Iterables and iteration were covered on Day 4, list, dict and set comprehensions, `map()`, `*args` and `**kwargs` on Day 9, files on Day 11, classes on Day 13, and decorator syntax with `@property` and `@dataclass` on Day 14.

| Term | Meaning | Example |
|---|---|---|
| **Iterator** | An object that produces the items of a sequence one at a time and remembers its position | `iter([1, 2, 3])` |
| **`iter()`** | A built-in function that returns an iterator for an iterable | `iter(payments)` |
| **`next()`** | A built-in function that returns the next item from an iterator | `next(iterator)` |
| **`StopIteration`** | The exception an iterator raises when it has no more items | the end of a `for` loop |
| **Iterator protocol** | The two methods that make an object an iterator: `__iter__()` and `__next__()` | a `Countdown` class |
| **Exhausted** | Describes an iterator that has produced all its items; it produces nothing more | a `map` object after one loop |
| **Lazy evaluation** | Producing each value only when it is requested, instead of all values in advance | a generator |
| **Generator function** | A function that contains `yield`; calling it returns a generator object | `def countdown(n): yield n` |
| **`yield`** | A keyword that sends a value out of a generator and pauses it until the next request | `yield start` |
| **Generator object** | The iterator returned by calling a generator function | `countdown(3)` |
| **Generator expression** | A comprehension in parentheses that produces a generator instead of a list | `(n * n for n in nums)` |
| **Pipeline** | A chain of steps where the output of one step is the input of the next | read, parse, filter, count |
| **`yield from`** | Yields every item of another iterable, one by one | `yield from order` |
| **`itertools`** | A standard-library module of fast tools for working with iterators | `itertools.batched` |
| **First-class function** | A function that can be assigned, passed as an argument and returned, like any other object | `calculate = with_gst` |
| **Higher-order function** | A function that takes a function as an argument or returns one | `map()`, `sorted(key=...)` |
| **Nested function** | A function defined inside another function | `wrapper` inside `timer` |
| **Closure** | A nested function that remembers variables from the function that created it | `discount` remembers `percent` |
| **Decorator** | A function that takes a function and returns a new function with added behaviour | `@timer` |
| **Wrapper function** | The new function a decorator returns; it calls the original function | `def wrapper(*args, **kwargs):` |
| **`functools.wraps`** | A decorator that copies the original function's name and docstring onto the wrapper | `@wraps(function)` |
| **Decorator factory** | A function that takes arguments and returns a decorator | `@retry(attempts=3)` |
| **`time.perf_counter()`** | Returns a high-precision clock reading in seconds, used to measure elapsed time | `end - start` |
| **Recursion** | A function calling itself to solve a smaller version of the same problem | `fib(n - 1) + fib(n - 2)` |
| **Memoization** | Caching a function's results so that a repeated call with the same arguments returns the saved result | `@functools.cache` |
| **Streaming** | Receiving or processing data piece by piece as it arrives, instead of all at once | an AI reply arriving word by word |

## Recall

1. What list does `[n * 2 for n in range(6) if n % 2 == 0]` produce? (Day 9)
2. In `def log(*args, **kwargs):`, what type of object is `args`, and what type is `kwargs`? (Day 9)
3. What does `@property` above a method in a class do? (Day 14)

<details>
<summary>Answers</summary>

1. `[0, 4, 8]`. The condition keeps `0`, `2` and `4`, and each is doubled.
2. `args` is a tuple of the positional arguments. `kwargs` is a dictionary of the keyword arguments.
3. It lets the method be read like an attribute, without parentheses: `account.balance` instead of `account.balance()`.

</details>

---

## 1. Iterables and Iterators

On Day 4 you learned that an iterable is anything you can loop over: a list, a string, a dictionary, a `range`, a file. An iterable is a source of items. It does not remember where a loop has reached.

![For payments = [250, 1200, 75], each call to next(iterator) takes one item: 250, then 1200, then 75. A fourth call finds nothing left and raises StopIteration.](images/iterator-next.svg)

An **iterator** does the walking. It gives the items one at a time and remembers its position. You get an iterator from an iterable with **`iter()`**, and ask for the next item with **`next()`**:

```python
payments = [250, 1200, 75]

iterator = iter(payments)
print(type(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output (last line of the error):

```
<class 'list_iterator'>
250
1200
75
StopIteration
```

How it works:

- `iter(payments)` returns an iterator that starts before the first item.
- Each `next()` call returns one item and moves forward.
- When no items are left, the iterator raises **`StopIteration`**. This is not a bug. It is the signal that the items have run out.

`next()` can take a default value as its second argument, returned instead of raising `StopIteration`: `next(iterator, None)`.

| | Iterable | Iterator |
|---|---|---|
| What it is | a source of items | a cursor that walks through the items |
| Examples | `list`, `str`, `dict`, `range` | the result of `iter(...)`, `map(...)`, `zip(...)`, a file object, a generator |
| Works with `next()` | no | yes |
| Can be looped over many times | yes | **no**, only once |

---

## 2. What a for Loop Does

A `for` loop is built on `iter()` and `next()`. This loop:

![What for amount in payments does behind the scenes. Step 1: it calls iter(payments) once to get an iterator. Step 2: it calls next(iterator). If an item comes back, step 3 runs the loop body, which prints Rs. 250, and the loop goes back to step 2. When next() raises StopIteration, the loop ends quietly. The output is Rs. 250, Rs. 1200 and Rs. 75.](images/for-loop-steps.svg)

```python
for amount in payments:
    print(f"Rs. {amount}")
```

does the same as this code:

```python
payments = [250, 1200, 75]

iterator = iter(payments)
while True:
    try:
        amount = next(iterator)
    except StopIteration:
        break
    print(f"Rs. {amount}")
```

Output:

```
Rs. 250
Rs. 1200
Rs. 75
```

The `for` loop calls `iter()` once, then calls `next()` again and again, and stops quietly at `StopIteration`. Any object that works this way can be used in a `for` loop, `sum()`, `list()`, `zip()` and so on.

### The iterator protocol

An object is an iterator if it has two special methods (Day 13):

| Method | Called by | Must |
|---|---|---|
| `__iter__()` | `iter(obj)` | return the iterator itself |
| `__next__()` | `next(obj)` | return the next item, or raise `StopIteration` |

These two methods are the **iterator protocol**. Here is a class that has them:

```python
class Countdown:
    """Count down from start to 1, one number per call to next()."""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for number in Countdown(3):
    print(number)
```

Output:

```
3
2
1
```

The object stores its position in `self.current`. This works, but it is a lot of code for a simple job. Section 4 shows a much shorter way.

---

## 3. Iterators Are Used Up

You can loop over a list many times, but not over an iterator. Once it has given all its items, it is **exhausted** and gives nothing more. This causes a common bug, because no error is raised:

![numbers = map(int, prices) is an iterator over 450, 120 and 980. The first sum(numbers) walks through all three and returns 1550, leaving the position at the end. The second sum(numbers) finds nothing left and returns 0, and list(numbers) returns an empty list. No error is raised, so the bug is silent.](images/iterator-used-up.svg)

```python
prices = ["450", "120", "980"]
numbers = map(int, prices)

print(type(numbers))
print(sum(numbers))
print(sum(numbers))
print(list(numbers))
```

Output:

```
<class 'map'>
1550
0
[]
```

The first `sum()` used up every item. The second `sum()` got an exhausted iterator and returned `0`, which looks like a real answer. `map()` (Day 9) returns an iterator, and so do `zip()`, `filter()`, `enumerate()`, `reversed()` and file objects.

```python
names = ["Riya", "Arjun"]
scores = [88, 92]
pairs = zip(names, scores)

for name, score in pairs:
    print(name, score)

print(list(pairs))
print(iter(names) is iter(names))
```

Output:

```
Riya 88
Arjun 92
[]
False
```

The last line shows why you can loop over a list again: each loop calls `iter(names)`, which makes a **new** iterator from the start.

**Rule:** if you need the items more than once, turn the iterator into a list (`numbers = list(map(int, prices))`), or make a new iterator for each use.

---

## 4. Generator Functions

A **generator function** is a function that contains the keyword **`yield`**. It is the short way to write an iterator. The `Countdown` class from Section 2 becomes:

![order_stages() has three yield lines. Each next(tracker) runs the body down to the next yield, hands out its value (Placed, then Preparing, then Out for delivery) and pauses there until the next call.](images/yield-pause.svg)

```python
def countdown(start: int):
    """Yield numbers from start down to 1."""
    while start > 0:
        yield start
        start -= 1


print(type(countdown(3)))
for number in countdown(3):
    print(number)
```

Output:

```
<class 'generator'>
3
2
1
```

Calling `countdown(3)` does **not** run the body. It returns a **generator object**, which is an iterator. The body runs only when you ask for items. `yield` sends one value out and then pauses.

### How a generator pauses and resumes

This generator tracks the stages of a food delivery order. Its `print()` calls show when each part of the body runs.

```python
def order_stages():
    print("  [order placed]")
    yield "Placed"
    print("  [restaurant accepted]")
    yield "Preparing"
    print("  [rider picked up]")
    yield "Out for delivery"
    print("  [generator finished]")


tracker = order_stages()
print("Generator created, nothing has run yet")
print(next(tracker))
print(next(tracker))
print(next(tracker))
print(next(tracker, "No more updates"))
```

Output:

```
Generator created, nothing has run yet
  [order placed]
Placed
  [restaurant accepted]
Preparing
  [rider picked up]
Out for delivery
  [generator finished]
No more updates
```

How it works:

1. `order_stages()` creates the generator. No line of the body has run.
2. The first `next()` runs the body until the first `yield`, then pauses and returns `"Placed"`.
3. Each later `next()` continues **exactly where it paused**, with its local variables kept, and runs until the next `yield`.
4. After the last `yield`, the body ends and the generator raises `StopIteration`. Here `next()` had a default, so it returned `"No more updates"` instead.

| `return` in a normal function | `yield` in a generator function |
|---|---|
| sends back one value and the function ends | sends back one value and the function pauses |
| local variables are discarded | local variables are kept until the next request |
| the caller gets the value | the caller gets a generator object that gives values when asked |

---

## 5. Lazy Evaluation and Memory

A generator makes each value only when it is asked for. This is called **lazy evaluation**. A list is the opposite: it makes and stores every value in advance.

![The list squares_list makes and stores all one million values at once and takes 8,448,728 bytes. The generator squares_gen is a small recipe that makes one value only when asked and takes 200 bytes.](images/lazy-memory.svg)

The difference matters when there is a lot of data:

```python
import sys

squares_list = [n * n for n in range(1_000_000)]
squares_gen = (n * n for n in range(1_000_000))

print(f"List:      {sys.getsizeof(squares_list):>9,} bytes")
print(f"Generator: {sys.getsizeof(squares_gen):>9,} bytes")
print(sum(squares_list) == sum(squares_gen))
```

Output (the exact sizes depend on your Python version):

```
List:      8,448,728 bytes
Generator:       200 bytes
True
```

How it works:

- `sys.getsizeof()` returns the size of an object in bytes. The list needs about 8 MB for one million numbers.
- The generator needs about 200 bytes, however many values it will make, because it stores only where it is, not the values.
- `(n * n for n in ...)` is a generator expression, explained in Section 6.
- Underscores in `1_000_000` only make the number easier to read. Python ignores them.

### Large files are processed lazily

A file object is an iterator over its lines (Day 11). A `for` loop over a file reads one line at a time, so even a huge file fits in memory. `file.read()` or `file.readlines()` would load all of it at once.

```python
from pathlib import Path

log_path = Path("server.log")
log_path.write_text(
    "INFO user login\n"
    "ERROR payment timeout\n"
    "INFO page view\n"
    "ERROR database unreachable\n",
    encoding="utf-8",
)

with log_path.open(encoding="utf-8") as file:
    print(next(file), end="")
    for line in file:
        if line.startswith("ERROR"):
            print(line.strip())
```

Output:

```
INFO user login
ERROR payment timeout
ERROR database unreachable
```

`next(file)` read only the first line (a common way to skip a header). The `for` loop then went on from the second line, because the file iterator remembers its position.

### Streaming in AI applications

In an AI chat app, the answer appears a few words at a time. This is **streaming**: the server sends the reply in small pieces. AI libraries give you a streamed reply as an iterator, and you print each piece in an ordinary `for` loop.

### Lazy does not mean faster

Generators save memory, not time. Section 11 measures this. Use a generator when the data is large, endless, or arrives over time. Use a list when you need the items more than once, or need `len()` or indexing.

---

## 6. Generator Expressions

A **generator expression** looks like a list comprehension (Day 9), but uses round brackets instead of square brackets. It gives a generator instead of a list:

![For the cart chai 20 times 3, samosa 15 times 4 and vada pav 25 times 2, a list comprehension in square brackets builds the whole list of subtotals 60, 60 and 50 first, then sum adds them: 170. A generator expression in round brackets hands sum one subtotal at a time, 60, then 60, then 50, and sum keeps a running total 60, 120, 170. No list of subtotals is built.](images/genexp-vs-list.svg)

```python
cart = [("chai", 20, 3), ("samosa", 15, 4), ("vada pav", 25, 2)]

total = sum(price * quantity for item, price, quantity in cart)
print(total)

expensive = (item for item, price, quantity in cart if price > 18)
print(type(expensive))
print(list(expensive))
print(list(expensive))

print(max(len(item) for item, price, quantity in cart))
print(any(quantity > 3 for item, price, quantity in cart))
```

Output:

```
170
<class 'generator'>
['chai', 'vada pav']
[]
8
True
```

How it works:

- When a generator expression is the only argument of a function, you can drop the extra brackets: `sum(price for price in prices)`, not `sum((price for price in prices))`.
- `sum()` takes each value as it is made, so no list of subtotals is built.
- The first `list()` call exhausted `expensive`, so the second call returned `[]`.
- `any()` returns `True` as soon as it finds one true value, and stops there.

| Syntax | Produces | Use when |
|---|---|---|
| `[expr for item in items]` | a list, built at once | you need the values more than once, or need `len()` or indexing |
| `(expr for item in items)` | a generator, values when asked | you pass the values straight into `sum()`, `max()`, `any()`, `"".join()` or a loop |

On Day 15 you used `",".join(str(lat) for lat, lon in cities.values())`. That was a generator expression.

---

## 7. Generator Pipelines

Generators can be connected, so each one takes the output of the one before. This is a **pipeline**. Each step does one job, and items flow through the chain one at a time.

![A generator pipeline. Lines flow one at a time from read_lines, through only_errors, through parse, into the final count. The whole file is never held in memory.](images/gen-pipeline.svg)

A web server writes one line per request to a log file. The steps below parse the lines and keep only the failed requests:

```python
log_lines = [
    "2026-12-18 10:01 GET /menu 200 45ms",
    "2026-12-18 10:02 POST /order 201 180ms",
    "2026-12-18 10:02 GET /menu 200 38ms",
    "2026-12-18 10:03 POST /order 500 2100ms",
    "2026-12-18 10:04 GET /track 404 12ms",
    "2026-12-18 10:05 POST /order 201 210ms",
]


def parse(lines):
    for line in lines:
        date, time_of_day, method, path, status, duration = line.split()
        yield {"path": path, "status": int(status), "ms": int(duration.removesuffix("ms"))}


def only_errors(records):
    for record in records:
        if record["status"] >= 400:
            yield record


records = parse(log_lines)
errors = only_errors(records)

for error in errors:
    print(f"{error['status']} on {error['path']} ({error['ms']} ms)")

slow = sum(1 for record in parse(log_lines) if record["ms"] > 200)
print(f"Slow requests: {slow}")
```

Output:

```
500 on /order (2100 ms)
404 on /track (12 ms)
Slow requests: 2
```

How it works:

- `parse(log_lines)` and `only_errors(records)` do no work when called. They only create generator objects.
- The `for` loop asks `only_errors` for an item. `only_errors` asks `parse` for records until one matches. Each line passes through the whole chain before the next line is read.
- `str.removesuffix("ms")` removes `ms` from the end of the text.
- `sum(1 for ... if ...)` counts matching items without building a list.
- `parse()` is called a second time for the count, because the first generator was exhausted.

Each step is a separate function, so each can be tested on its own (Day 16). If you pass an open file instead of `log_lines`, the same pipeline works on a file of any size.

---

## 8. Useful Tools: itertools and yield from

The built-in module **`itertools`** has ready-made tools for iterators. Three are very useful:

```python
from itertools import batched, count, islice


def order_ids(prefix: str):
    """Yield order IDs forever: ORD-1001, ORD-1002, ..."""
    for number in count(1001):
        yield f"{prefix}-{number}"


ids = order_ids("ORD")
print(next(ids))
print(list(islice(ids, 3)))

reviews = ["good", "late", "cold", "great", "fresh", "slow", "ok"]
for batch in batched(reviews, 3):
    print(batch)
```

Output:

```
ORD-1001
['ORD-1002', 'ORD-1003', 'ORD-1004']
('good', 'late', 'cold')
('great', 'fresh', 'slow')
('ok',)
```

| Tool | What it does |
|---|---|
| `count(start)` | counts upward forever: `1001, 1002, 1003, ...` |
| `islice(iterator, n)` | takes the first `n` items from any iterator, even an endless one |
| `batched(iterable, n)` | groups items into tuples of `n` (Python 3.12 and later); the last group may be shorter |

`order_ids()` is an endless generator: its loop never stops. This is safe because it is lazy: it makes an ID only when asked. But `list(order_ids("ORD"))` would never finish, so always limit an endless generator with `islice()`, `next()` or a `break`.

Batching is common in AI work. Models train on small batches of examples, and APIs (Day 15) are faster when you send many items at once. Writing your own `batched()` is a good generator exercise:

```python
def batches(items, size):
    """Yield lists of at most size items."""
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


print(list(batches(reviews, 3)))
```

Output:

```
[['good', 'late', 'cold'], ['great', 'fresh', 'slow'], ['ok']]
```

The final `if batch:` yields the leftover items. Without it, `'ok'` would be lost. This is a typical edge case worth a test.

### yield from

**`yield from`** yields every item of another iterable, one at a time. It replaces a `for` loop that only yields:

```python
def all_items(*orders):
    for order in orders:
        yield from order


print(list(all_items(["chai", "samosa"], ["dosa"], ["idli", "vada"])))
```

Output:

```
['chai', 'samosa', 'dosa', 'idli', 'vada']
```

`yield from order` is equivalent to `for item in order: yield item`.

---

## 9. Functions Are Objects

The second half of the lesson rests on one fact: in Python, a function is an object, like a number or a list. So a function can be stored in a variable, passed as an argument and returned from another function. This is called a **first-class function**.

![make_discounter(percent) returns a new discount function each time it is called. make_discounter(20) gives festival_sale, which remembers percent = 20, and make_discounter(5) gives member_price, which remembers percent = 5. festival_sale(1000) returns 800.0 and member_price(1000) returns 950.0. A function that remembers variables like this is a closure.](images/closure-memory.svg)

```python
def with_gst(price: float) -> float:
    return round(price * 1.18, 2)


calculate = with_gst
print(calculate(100))
print(calculate.__name__)


def apply_to_all(function, prices):
    return [function(price) for price in prices]


print(apply_to_all(with_gst, [100, 250, 999]))
```

Output:

```
118.0
with_gst
[118.0, 295.0, 1178.82]
```

How it works:

- `calculate = with_gst` has no brackets, so the function is **not called**. `calculate` is now another name for the same function.
- `apply_to_all` receives a function and calls it. A function that takes or returns a function is a **higher-order function**. You have used `map()`, `filter()`, and `sorted()` or `max()` with `key=`.

### Returning a function: closures

A **nested function** is a function defined inside another function. If the outer function returns it, the nested function can still use the outer function's variables, even after the outer function has finished:

```python
def make_discounter(percent: float):
    """Return a function that applies a fixed percentage discount."""
    def discount(price: float) -> float:
        return round(price * (1 - percent / 100), 2)
    return discount


festival_sale = make_discounter(20)
member_price = make_discounter(5)

print(festival_sale(1000))
print(member_price(1000))
print(festival_sale.__name__)
```

Output:

```
800.0
950.0
discount
```

`festival_sale` and `member_price` are two separate `discount` functions. Each remembers its own `percent` (20 and 5). A nested function that remembers variables like this is a **closure**. Decorators are built on closures.

---

## 10. Decorators

A **decorator** is a function that takes a function and returns a new function with extra behaviour. The new function is the **wrapper function**. It runs some code, calls the original function, and can run more code after.

![A decorator wraps a function. @timer adds code before the call, starting a clock, and after it, printing the time taken. The original function inside is unchanged.](images/decorator.svg)

![Before: the name send_otp points to the original function, which prints OTP sent to registered mobile number. After send_otp = announce(send_otp), the name send_otp points to the wrapper instead. The wrapper prints Calling send_otp, calls the original function it remembers as function, then prints Finished send_otp. The original function is not edited.](images/rebind-name.svg)

### Decorating by hand

```python
def announce(function):
    def wrapper():
        print(f"Calling {function.__name__}")
        function()
        print(f"Finished {function.__name__}")
    return wrapper


def send_otp():
    print("OTP sent to registered mobile number")


send_otp = announce(send_otp)
send_otp()
```

Output:

```
Calling send_otp
OTP sent to registered mobile number
Finished send_otp
```

Step by step:

1. `announce(send_otp)` creates a `wrapper` closure that remembers the original `send_otp` as `function`.
2. `send_otp = announce(send_otp)` points the name `send_otp` at the wrapper.
3. Calling `send_otp()` now runs the wrapper, which prints, calls the original function, and prints again.

The original function was not edited. New behaviour was added from the outside.

### The @ syntax

Writing `send_otp = announce(send_otp)` after every definition is repetitive. The `@` syntax does the same thing, right above the `def`:

```python
@announce
def send_otp():
    print("OTP sent to registered mobile number")
```

`@announce` above a `def` means exactly `send_otp = announce(send_otp)` right after it. You used this with `@dataclass` (Day 14) and `@pytest.fixture` (Day 16).

### A wrapper for any function

The wrapper above takes no arguments, so it only works for functions with no parameters. A general wrapper accepts any arguments with `*args` and `**kwargs` (Day 9), passes them on, and returns the original function's result:

```python
def announce(function):
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__} with {args} {kwargs}")
        result = function(*args, **kwargs)
        print(f"{function.__name__} returned {result!r}")
        return result
    return wrapper


@announce
def transfer(amount: float, to: str, note: str = "") -> str:
    """Transfer money and return a reference number."""
    return f"TXN-{to.upper()}-{int(amount)}"


reference = transfer(500, "riya", note="lunch")
print(reference)
print(transfer.__name__)
print(transfer.__doc__)
```

Output:

```
Calling transfer with (500, 'riya') {'note': 'lunch'}
transfer returned 'TXN-RIYA-500'
TXN-RIYA-500
wrapper
None
```

How it works:

- `*args` collects the positional arguments `(500, 'riya')` and `**kwargs` the keyword arguments `{'note': 'lunch'}`. `function(*args, **kwargs)` passes them on to the original function.
- `return result` is needed. Without it, the wrapper returns `None`, and the decorated function loses its return value.

The last two lines show a problem: the function's name is now `wrapper`, and its docstring is gone. The next part fixes this.

### Preserving the name and docstring with functools.wraps

**`functools.wraps`** is a decorator for your wrapper. It copies the original function's name and docstring onto the wrapper:

```python
from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__}")
        return function(*args, **kwargs)
    return wrapper


@announce
def transfer(amount: float, to: str) -> str:
    """Transfer money and return a reference number."""
    return f"TXN-{to.upper()}-{int(amount)}"


print(transfer.__name__)
print(transfer.__doc__)
```

Output:

```
transfer
Transfer money and return a reference number.
```

Without `@wraps`, `help()`, error messages and tools such as pytest all see the name `wrapper`. Always use it. Every decorator in the rest of this course follows this template:

```python
from functools import wraps


def decorator_name(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        # code before the call
        result = function(*args, **kwargs)
        # code after the call
        return result
    return wrapper
```

---

## 11. A Timing Decorator

To make code faster, first measure how long it takes. Measure before and after a change, and keep the change only if it helped. **`time.perf_counter()`** returns a precise clock reading in seconds. One reading means nothing alone. The difference between two readings is the time taken.

```python
import time
from functools import wraps


def timer(function):
    """Print how long each call to function takes."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{function.__name__} took {elapsed * 1000:.2f} ms")
        return result
    return wrapper


@timer
def total_with_loop(n: int) -> int:
    total = 0
    for number in range(n):
        total += number * number
    return total


@timer
def total_with_generator(n: int) -> int:
    return sum(number * number for number in range(n))


print(total_with_loop(1_000_000))
print(total_with_generator(1_000_000))
```

Sample output (the times will differ on your computer):

```
total_with_loop took 60.12 ms
333332833333500000
total_with_generator took 60.47 ms
333332833333500000
```

How it works:

- `start` is read just before the call and `elapsed` just after it, so only the function's own work is measured.
- `elapsed * 1000:.2f` turns seconds into milliseconds, with two decimal places.
- Use `time.perf_counter()` to measure time, not `time.time()`. The normal clock can jump when the computer adjusts it.

Notice the result: the generator version is **not faster** than the plain loop. On some computers it is slower. Generators save memory (Section 5), not time. The only way to know which version is faster is to measure. Measure a few times, because other programs on your computer affect the numbers.

On Day 18 you will compare a Python loop with NumPy, and the difference there is far larger.

---

## 12. Decorators with Arguments

Some decorators need settings, such as how many times to retry. `@retry(attempts=3)` first **calls** `retry(attempts=3)`, and that call must return a decorator. A function that takes settings and returns a decorator is a **decorator factory**. It adds one more level of nesting:

![A decorator factory has three levels, one inside the other. retry(attempts) receives the setting and returns decorator. decorator(function) receives the function being decorated and returns wrapper. wrapper(*args, **kwargs) receives the arguments of each call. With @retry(attempts=3), fetch_rate fails on attempt 1 and attempt 2 with server not reachable, then attempt 3 returns 83.25.](images/decorator-factory.svg)

```python
from functools import wraps


def retry(attempts: int):
    """Retry the decorated function up to attempts times if it raises ConnectionError."""
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError as error:
                    print(f"Attempt {attempt} failed: {error}")
            raise ConnectionError(f"{function.__name__} failed after {attempts} attempts")
        return wrapper
    return decorator


server_answers = iter([None, None, 83.25])  # None means the server did not answer


@retry(attempts=3)
def fetch_rate() -> float:
    """Pretend to call an exchange-rate API that fails twice, then succeeds."""
    rate = next(server_answers)
    if rate is None:
        raise ConnectionError("server not reachable")
    return rate


print(fetch_rate())
```

Output:

```
Attempt 1 failed: server not reachable
Attempt 2 failed: server not reachable
83.25
```

How it works:

| Level | Receives | Returns |
|---|---|---|
| `retry(attempts)` | the setting | `decorator` |
| `decorator(function)` | the function being decorated | `wrapper` |
| `wrapper(*args, **kwargs)` | the arguments of each call | the original function's result |

- `@retry(attempts=3)` runs `retry(3)`, then applies the returned `decorator` to `fetch_rate`.
- Inside the loop, `return function(...)` leaves the wrapper as soon as a call succeeds.
- `fetch_rate` pretends to be an unreliable server. Each call takes the next answer from the iterator `server_answers`: two failures, then a rate.

If every attempt fails, the loop ends and the wrapper raises a final `ConnectionError`, so the caller knows. A retry decorator must never hide a failure. For example, a function `always_down`, decorated with `@retry(attempts=2)`, that never succeeds gives this (last line of the error):

```
Attempt 1 failed: server not reachable
Attempt 2 failed: server not reachable
ConnectionError: always_down failed after 2 attempts
```

In the Day 15 practice (Exercise 8) you wrote retry logic inside a function. As a decorator, you can add the same logic to any function with one line.

---

## 13. Decorators You Will Use

![How @cache works on fib_cached(n). Each call first checks whether the result for n is already saved. If yes, a hit, it returns the saved result at once. If no, a miss, it computes the result, saves it and returns it. For fib_cached(32), each value from 0 to 32 is computed once: 33 misses and 30 hits, compared with more than 7 million calls for the plain fib(32).](images/cache-lookup.svg)

### functools.cache

**Memoization** means saving a function's results. When the function is called again with the same arguments, it returns the saved result instead of working it out again. `functools.cache` adds this to any function whose arguments are hashable (Day 6).

The Fibonacci numbers (each number is the sum of the two before it) are a good example. The simple version below works out the same values millions of times:

```python
import time
from functools import cache


def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


@cache
def fib_cached(n: int) -> int:
    return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)


start = time.perf_counter()
print(fib(32))
print(f"Without cache: {time.perf_counter() - start:.3f} s")

start = time.perf_counter()
print(fib_cached(32))
print(f"With cache:    {time.perf_counter() - start:.6f} s")
print(fib_cached.cache_info())
```

Sample output (the times will differ on your computer):

```
2178309
Without cache: 0.526 s
2178309
With cache:    0.000051 s
CacheInfo(hits=30, misses=33, maxsize=None, currsize=33)
```

How it works:

- `fib` calls itself. This is called **recursion**. `fib(32)` makes more than 7 million calls, because it works out the same smaller values again and again.
- `fib_cached` works out each value from `0` to `32` once (33 misses) and reuses saved results 30 times. It is thousands of times faster here.
- Use `@cache` only for **pure functions** (Day 8): the result must depend only on the arguments. Caching a function that reads the current weather would return old data forever.
- `functools.lru_cache(maxsize=128)` keeps only the most recently used results, which limits memory use.

### Stacking decorators

You can put several decorators on one function. They apply from the bottom up: the one nearest the `def` wraps the function first.

```python
from functools import wraps


def bold(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return f"**{function(*args, **kwargs)}**"
    return wrapper


def shout(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()
    return wrapper


@bold
@shout
def greet(name: str) -> str:
    return f"welcome, {name}"


print(greet("riya"))
```

Output:

```
**WELCOME, RIYA**
```

This is `greet = bold(shout(greet))`. `shout` turns the text to upper case first, then `bold` adds the asterisks.

### Decorators across this course

| Decorator | From | Purpose |
|---|---|---|
| `@property` | built in | a method read like an attribute (Day 14) |
| `@dataclass` | `dataclasses` | generates `__init__`, `__repr__` and `__eq__` (Day 14) |
| `@staticmethod`, `@classmethod` | built in | methods that do not need an instance |
| `@pytest.fixture` | pytest | registers a fixture (Day 16) |
| `@pytest.mark.parametrize(...)` | pytest | a decorator factory that runs a test with many inputs (Day 16) |
| `@functools.cache` | `functools` | memoization |
| `@app.get("/predict")` | FastAPI | registers a function as the handler for a URL (Day 27) |

`@app.get("/predict")` is a decorator factory, like `@retry(attempts=3)`. It tells FastAPI that requests to `/predict` are handled by the function below it.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `next([1, 2, 3])` | `TypeError: 'list' object is not an iterator` | a list is an iterable, not an iterator | `next(iter([1, 2, 3]))` |
| `next(iterator)` after the last item | `StopIteration` | the iterator is exhausted | use a `for` loop, or `next(iterator, default)` |
| looping over a `map`, `zip` or generator a second time | no error, but nothing is produced (`sum()` returns `0`) | the iterator was exhausted by the first loop | convert it to a list once, or create a new iterator |
| `gen[0]` | `TypeError: 'generator' object is not subscriptable` | generators have no indexing | `next(gen)`, or `list(gen)[0]` for small data |
| `len(gen)` | `TypeError: object of type 'generator' has no len()` | a generator does not know how many items it will produce | `sum(1 for _ in gen)`, or use a list |
| `list(order_ids("ORD"))` on an infinite generator | no error; the program never finishes | the generator never stops | limit it: `list(islice(order_ids("ORD"), 10))` |
| `@timer()` when `timer` takes the function | `TypeError: timer() missing 1 required positional argument: 'function'` | the parentheses call `timer` with no arguments | write `@timer` without parentheses |
| `@retry` when `retry` is a decorator factory | `TypeError: retry.<locals>.decorator() missing 1 required positional argument: 'function'` (on the first call) | the factory needs its arguments | write `@retry(attempts=3)` |
| `def wrapper():` used on a function with parameters | `TypeError: announce.<locals>.wrapper() takes 0 positional arguments but 1 was given` | the wrapper does not accept the arguments | `def wrapper(*args, **kwargs):` |
| wrapper calls `function(*args, **kwargs)` without `return` | no error, but the decorated function returns `None` | the result is discarded | `return function(*args, **kwargs)` |
| no `@wraps(function)` in the decorator | no error, but `__name__` is `'wrapper'` and the docstring is lost | the wrapper's own details are shown | add `@wraps(function)` above `def wrapper` |

---

## Summary

```python
# Iterators
iterator = iter([250, 1200, 75])    # iterable -> iterator
next(iterator)                      # 250; StopIteration when exhausted
next(iterator, None)                # default instead of StopIteration
# map, zip, filter, enumerate, files and generators are iterators: one pass only

# Generator function
def countdown(start: int):
    while start > 0:
        yield start             # send a value out and pause
        start -= 1

# Generator expression: lazy, single use
total = sum(price * quantity for item, price, quantity in cart)

# Pipeline: each step consumes the previous one
errors = only_errors(parse(lines))

# itertools
from itertools import batched, count, islice
islice(count(1001), 3)          # 1001, 1002, 1003
batched(items, 3)               # tuples of 3
yield from other_iterable       # yield every item of another iterable

# Closure
def make_discounter(percent):
    def discount(price):
        return price * (1 - percent / 100)
    return discount

# Decorator template
import time
from functools import cache, wraps

def timer(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        print(f"{function.__name__} took {time.perf_counter() - start:.4f} s")
        return result
    return wrapper

# Decorator factory: one more level
def retry(attempts):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            ...
        return wrapper
    return decorator

@timer                          # same as: report = timer(report)
@retry(attempts=3)              # same as: report = retry(attempts=3)(report)
@cache                          # memoization for pure functions
def report(): ...
```

---

## Self-Check

Answer each question before you open the answers.

**1.** What does this code print?

```python
numbers = map(int, ["1", "2", "3"])
print(sum(numbers), sum(numbers))
```

**2.** What is the difference between `[n * n for n in range(10)]` and `(n * n for n in range(10))`?

**3.** A generator function contains three `yield` statements. How many times can you call `next()` on its generator object before `StopIteration` is raised?

**4.** What is `@timer` above `def report():` equivalent to?

**5.** Why must a wrapper function end with `return function(*args, **kwargs)` (or `return result`) rather than only calling the function?

<details>
<summary>Answers</summary>

1. `6 0`. `map()` returns an iterator. The first `sum()` exhausts it, so the second `sum()` receives no items.
2. The first is a list comprehension: it builds a list of all ten values at once. The second is a generator expression: it makes each value only when asked, uses almost no memory, and can be used only once.
3. Three times. The fourth call continues after the last `yield`, the function ends, and `StopIteration` is raised.
4. `report = timer(report)`, placed immediately after the function definition.
5. Without `return`, the wrapper returns `None`, so every decorated function would lose its return value, even though the original function still runs.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
