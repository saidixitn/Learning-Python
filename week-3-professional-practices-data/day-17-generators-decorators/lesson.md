# Day 17: Iterators, Generators and Decorators

This lesson explains two mechanisms you have already used without seeing how they work: the iteration protocol behind every `for` loop, and the decorators you placed above definitions with `@dataclass` and `@pytest.fixture`.

- **Iterators and generators** produce values one at a time instead of building a complete collection in memory. This is how Python code processes multi-gigabyte log files, large query results and streamed API responses.
- **Decorators** are functions that take a function and return a modified version of it. They add behaviour such as timing, logging, retrying and caching without changing the original function. Web frameworks such as FastAPI (Day 27) use them to register request handlers, for example `@app.get("/")`.

**Time:** about 3 to 4 hours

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

Iterables and iteration were covered on Day 4; list, dict and set comprehensions, `map()`, `*args` and `**kwargs` on Day 9; files on Day 11; classes on Day 13; and decorator syntax with `@property` and `@dataclass` on Day 14.

| Term | Meaning | Example |
|---|---|---|
| **Iterable** | An object that can return an iterator when passed to `iter()`; it can be looped over any number of times | a list, a string, a `range` |
| **Iterator** | An object that returns the items of a sequence one at a time through `next()` and keeps track of its position | `iter([1, 2, 3])` |
| **`iter()`** | A built-in function that returns an iterator for an iterable | `iter(payments)` |
| **`next()`** | A built-in function that returns the next item from an iterator | `next(iterator)` |
| **`StopIteration`** | The exception an iterator raises when it has no items left; loops treat it as the normal end of the data | the end of a `for` loop |
| **Iterator protocol** | The two special methods that make an object an iterator: `__iter__()` and `__next__()` | a `Countdown` class |
| **Exhausted** | Describes an iterator that has returned all its items; it returns nothing further | a `map` object after one loop |
| **Lazy evaluation** | Computing each value only when it is requested, instead of computing all values in advance | a generator |
| **Generator function** | A function whose body contains `yield`; calling it returns a generator object instead of running the body | `def countdown(n): yield n` |
| **`yield`** | A keyword that returns a value to the caller and suspends the generator until the next request | `yield start` |
| **Generator object** | The iterator returned by calling a generator function or evaluating a generator expression | `countdown(3)` |
| **Generator expression** | A comprehension in parentheses that creates a generator object instead of a list | `(n * n for n in nums)` |
| **Pipeline** | A chain of processing steps in which the output of each step is the input of the next | read, parse, filter, count |
| **`yield from`** | Yields every item of another iterable in turn | `yield from order` |
| **`itertools`** | A standard-library module of efficient functions for working with iterators | `itertools.batched` |
| **First-class function** | A function treated as an ordinary object: it can be assigned, passed as an argument and returned | `calculate = with_gst` |
| **Higher-order function** | A function that takes a function as an argument or returns one | `map()`, `sorted(key=...)` |
| **Nested function** | A function defined inside the body of another function | `wrapper` inside `timer` |
| **Closure** | A nested function that keeps access to variables of the enclosing function after that function has returned | `discount` keeps `percent` |
| **Decorator** | A callable that takes a function and returns a replacement function, usually adding behaviour around the original | `@timer` |
| **Wrapper function** | The replacement function a decorator returns; it calls the original function | `def wrapper(*args, **kwargs):` |
| **`functools.wraps`** | A decorator that copies the original function's metadata (name, docstring, module) onto the wrapper | `@wraps(function)` |
| **Decorator factory** | A function that takes configuration arguments and returns a decorator | `@retry(attempts=3)` |
| **`time.perf_counter()`** | Returns the value of a high-resolution clock in seconds; the difference between two readings is the elapsed time | `end - start` |
| **Recursion** | A function calling itself to solve a smaller instance of the same problem | `fib(n - 1) + fib(n - 2)` |
| **Memoization** | Storing a function's results by argument, so a repeated call with the same arguments returns the stored result | `@functools.cache` |
| **Streaming** | Processing data in pieces as it arrives, instead of waiting for all of it | a model reply displayed as it is generated |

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

An **iterable** is any object that can produce an iterator: lists, strings, dictionaries, `range` objects and files are all iterables (Day 4). An **iterator** is the object that performs the iteration: it returns the items one at a time through `next()` and keeps track of its current position. The distinction matters in practice because an iterable can be traversed many times, while an iterator is consumed as it is used.

![For payments = [250, 1200, 75], each call to next(iterator) returns the next item: 250, then 1200, then 75. A fourth call finds no items left and raises StopIteration.](images/iterator-next.svg)

Use **`iter()`** to get an iterator from an iterable, and **`next()`** to request the next item:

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

- `iter(payments)` returns a `list_iterator` positioned before the first item.
- Each `next()` call returns one item and advances the position.
- When no items remain, the iterator raises **`StopIteration`**. This exception is the normal end-of-data signal, not a fault in your code. `for` loops and functions such as `sum()` catch it for you.

`next()` accepts an optional default as its second argument, which it returns instead of raising `StopIteration`: `next(iterator, None)`.

| | Iterable | Iterator |
|---|---|---|
| What it is | a source of items | an object that returns the items one at a time and tracks its position |
| Examples | `list`, `str`, `dict`, `range` | the result of `iter(...)`, `map(...)`, `zip(...)`, a file object, a generator |
| Works with `next()` | no | yes |
| Can be looped over many times | yes | **no**, only once |

---

## 2. What a for Loop Does

A `for` loop is built on `iter()` and `next()`. It calls `iter()` once on the object you loop over, then calls `next()` repeatedly until `StopIteration` is raised. This is why the same loop syntax works over lists, files, database cursors and generators: each of them supplies an iterator.

![What for amount in payments does internally. Step 1: it calls iter(payments) once to get an iterator. Step 2: it calls next(iterator). If an item comes back, step 3 runs the loop body, which prints Rs. 250, and the loop goes back to step 2. When next() raises StopIteration, the loop catches it and ends without an error. The output is Rs. 250, Rs. 1200 and Rs. 75.](images/for-loop-steps.svg)

This loop:

```python
for amount in payments:
    print(f"Rs. {amount}")
```

is equivalent to the following code:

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

The loop calls `iter()` once, calls `next()` until `StopIteration` is raised, and catches that exception to end without an error. Any object that follows this protocol works with `for`, `sum()`, `list()`, `zip()` and every other function that accepts an iterable.

### The iterator protocol

An object is an iterator if it implements two special methods (Day 13):

| Method | Called by | Must |
|---|---|---|
| `__iter__()` | `iter(obj)` | return the iterator itself |
| `__next__()` | `next(obj)` | return the next item, or raise `StopIteration` |

Together, these two methods form the **iterator protocol**. The following class implements it:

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

The object stores its position in `self.current`, and `__next__()` raises `StopIteration` when the count reaches zero. The class is correct but verbose for such a simple sequence. Section 4 shows how a generator function expresses the same logic in a few lines.

---

## 3. Iterators Are Used Up

An iterator is **exhausted** once it has returned all its items: further calls to `next()` raise `StopIteration` immediately, and a second loop over it produces nothing. Because no error is raised, code that reuses an iterator can return wrong results without any warning.

![numbers = map(int, prices) is an iterator over 450, 120 and 980. The first sum(numbers) consumes all three and returns 1550, leaving the iterator at the end. The second sum(numbers) finds nothing left and returns 0, and list(numbers) returns an empty list. No error is raised, so the bug goes unnoticed.](images/iterator-used-up.svg)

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

The first `sum()` consumed every item. The second `sum()` received an exhausted iterator and returned `0`, which looks like a valid total. `map()` (Day 9) returns an iterator, as do `zip()`, `filter()`, `enumerate()`, `reversed()` and file objects.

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

The last line explains why a list can be looped over repeatedly: each loop calls `iter(names)`, which creates a **new** iterator that starts at the first item.

**Rule:** if you need the items more than once, convert the iterator to a list once (`numbers = list(map(int, prices))`), or create a new iterator for each use.

---

## 4. Generator Functions

A **generator function** is a function whose body contains the keyword **`yield`**. Calling it does not run the body; it returns a **generator object**, which is an iterator. Each `next()` call runs the body up to the next `yield`, returns the yielded value and suspends the function with its local variables intact. Generator functions are the standard way to write iterators in Python.

![order_stages() has three yield statements. Each next(tracker) call resumes the body, runs it to the next yield, returns that value to the caller (Placed, then Preparing, then Out for delivery) and suspends the function there until the next call.](images/yield-pause.svg)

The `Countdown` class from Section 2 can be rewritten as a generator function:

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

`countdown(3)` returns a generator object without executing any line of the body. Python implements `__iter__()` and `__next__()` for you, and saves the function's state between calls, so there is no class and no manual position tracking.

### How a generator pauses and resumes

The following generator reports the stages of a food delivery order. Its `print()` calls show exactly when each part of the body executes.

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

1. `order_stages()` creates the generator object. No line of the body has run.
2. The first `next()` runs the body up to the first `yield`, suspends it and returns `"Placed"`.
3. Each later `next()` resumes **exactly where the function was suspended**, with its local variables preserved, and runs to the next `yield`.
4. After the last `yield`, the body reaches its end and the generator raises `StopIteration`. Here `next()` was given a default, so it returned `"No more updates"` instead.

| `return` in a normal function | `yield` in a generator function |
|---|---|
| returns one value and the function ends | returns one value and the function is suspended |
| local variables are discarded | local variables are kept until the next request |
| the caller receives the value | the caller receives a generator object that produces values on request |

---

## 5. Lazy Evaluation and Memory

Generators use **lazy evaluation**: each value is computed only when it is requested. A generator stores its current state, not its results. A list is eager: it computes and stores every value when it is created. For large or unbounded data, this difference determines whether a program fits in memory.

![The list squares_list computes all one million values up front and stores a reference to each, taking 8,448,728 bytes. The generator object squares_gen stores only its paused frame: the expression n * n, the range iterator and the current n. Each next() call computes one value. It takes 208 bytes.](images/lazy-memory.svg)

The difference can be measured directly:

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
Generator:       208 bytes
True
```

How it works:

- `sys.getsizeof()` returns the size of an object in bytes. The list object alone needs about 8 MB to hold references to one million values; the integer objects themselves take additional memory.
- The generator needs about 200 bytes regardless of how many values it will produce, because it stores only its paused state.
- `(n * n for n in ...)` is a generator expression, covered in Section 6.
- The underscores in `1_000_000` are digit separators for readability. Python ignores them.

### Large files are processed lazily

A file object is an iterator over its lines (Day 11). Looping over it reads one line at a time, so memory use stays constant whatever the size of the file. `file.read()` and `file.readlines()` load the entire file at once and are unsuitable for large files.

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

`next(file)` read only the first line, which is a common way to skip a header row. The `for` loop then continued from the second line, because the file iterator keeps its position.

### Streaming in AI applications

**Streaming** means processing data in pieces as it arrives rather than waiting for the complete result. Chat interfaces for language models use it to display a reply while it is still being generated. Client libraries expose a streamed reply as an iterator, so you process it with an ordinary `for` loop.

### Lazy does not mean faster

Generators reduce memory use, not execution time; Section 11 measures this. Use a generator when the data is large, unbounded or arrives over time. Use a list when you need the items more than once, or need `len()` or indexing.

---

## 6. Generator Expressions

A **generator expression** has the same syntax as a list comprehension (Day 9) but uses parentheses instead of square brackets. It creates a generator object rather than a list, so each value is computed only when the consumer requests it.

![For the cart chai 20 times 3, samosa 15 times 4 and vada pav 25 times 2, a list comprehension in square brackets builds the whole list of subtotals 60, 60 and 50 first, then sum adds them: 170. A generator expression in round brackets creates a generator object. sum() calls next() on it and receives one subtotal at a time, 60, then 60, then 50, keeping a running total of 60, 120, 170. No list of subtotals is built.](images/genexp-vs-list.svg)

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

- When a generator expression is the only argument of a function call, the extra parentheses can be omitted: `sum(price for price in prices)`, not `sum((price for price in prices))`.
- `sum()` consumes each value as it is produced, so no list of subtotals is created.
- The first `list()` call exhausted `expensive`, so the second call returned `[]`.
- `any()` returns `True` as soon as it finds one true value and stops consuming the generator.

| Syntax | Produces | Use when |
|---|---|---|
| `[expr for item in items]` | a list, built immediately | you need the values more than once, or need `len()` or indexing |
| `(expr for item in items)` | a generator, values on request | you pass the values directly to `sum()`, `max()`, `any()`, `"".join()` or a loop |

On Day 15 you wrote `",".join(str(lat) for lat, lon in cities.values())`. The argument to `join()` there is a generator expression.

---

## 7. Generator Pipelines

A **pipeline** is a chain of processing steps in which the output of one step is the input of the next. Built from generators, each step is a function that consumes an iterator and yields results, and items pass through the whole chain one at a time. This structure is common in log processing and ETL jobs: each step has a single responsibility and can be tested on its own.

![A generator pipeline. The for loop requests one item from only_errors(), which requests records from parse(), which takes one line at a time from log_lines and yields a dict. only_errors() passes on only records with status 400 or higher. One record moves through the chain at a time, and no list of parsed records is built.](images/gen-pipeline.svg)

A web server writes one line per request to its access log. The following steps parse the lines and keep only failed requests (status 400 or higher):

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

- Calling `parse(log_lines)` and `only_errors(records)` performs no work. Each call only creates a generator object.
- The `for` loop requests an item from `only_errors`, which requests records from `parse` until one matches. Each line passes through the whole chain before the next line is read.
- `str.removesuffix("ms")` removes the suffix `ms` from the end of the string.
- `sum(1 for ... if ...)` counts matching items without building a list.
- `parse()` is called a second time for the count, because the first generator was exhausted.

Because each step is a separate function, each can be unit tested with a short list of strings (Day 16). If you pass an open file object instead of `log_lines`, the same pipeline processes a file of any size with constant memory.

---

## 8. Useful Tools: itertools and yield from

The standard-library module **`itertools`** provides efficient building blocks for working with iterators. Three of them cover most everyday needs:

```python
from itertools import batched, count, islice


def order_ids(prefix: str):
    """Yield order IDs indefinitely: ORD-1001, ORD-1002, ..."""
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
| `count(start)` | counts upward without end: `1001, 1002, 1003, ...` |
| `islice(iterator, n)` | takes the first `n` items from any iterator, including an infinite one |
| `batched(iterable, n)` | groups items into tuples of `n` (Python 3.12 and later); the last group may be shorter |

`order_ids()` is an infinite generator: its loop never ends. This is safe because the generator is lazy and produces an ID only on request. `list(order_ids("ORD"))`, however, would never finish, so always bound an infinite generator with `islice()`, `next()` or a `break`.

Batching is common in data and machine learning work. Models are trained on mini-batches of examples, and many APIs (Day 15) accept several items per request, which reduces the number of network round trips. A hand-written version of `batched()` shows how such a generator works:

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

The final `if batch:` yields the remaining items; without it, `'ok'` would be lost. Edge cases like this are good candidates for a unit test.

### yield from

**`yield from`** delegates to another iterable: it yields each of its items in turn. It replaces a `for` loop whose only purpose is to yield:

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

In Python, a function is an object in the same sense as a number, a string or a list. It can be assigned to a variable, stored in a data structure, passed as an argument and returned from another function. Functions with these properties are called **first-class functions**, and decorators depend on them.

![Each call to make_discounter(percent) creates a new discount function object. make_discounter(20) returns festival_sale, whose closure cell holds percent = 20, and make_discounter(5) returns member_price, whose closure cell holds percent = 5. festival_sale(1000) returns 800.0 and member_price(1000) returns 950.0. A nested function that keeps variables from its enclosing scope is a closure.](images/closure-memory.svg)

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

- `calculate = with_gst` has no parentheses, so the function is **not called**. `calculate` becomes a second name for the same function object.
- `apply_to_all` receives a function and calls it. A function that takes or returns another function is a **higher-order function**. `map()`, `filter()`, and `sorted()` or `max()` with `key=` are built-in examples.

### Returning a function: closures

A **nested function** is a function defined inside another function. When the outer function returns the nested function, the nested function keeps access to the outer function's local variables, even though the outer call has finished. Such a function is a **closure**.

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

`festival_sale` and `member_price` are two separate function objects created from the same `def`. Each keeps its own value of `percent` (20 and 5). A decorator's wrapper is a closure of this kind: it keeps a reference to the function it wraps.

---

## 10. Decorators

A **decorator** is a callable that takes a function and returns a replacement function, which usually adds behaviour before or after the original call. The replacement is called the **wrapper function**. Decorators let you apply the same concern, such as logging, timing, access checks or retries, to many functions without editing each of them.

![Calling a decorated function. The caller calls the name, which now refers to wrapper. wrapper runs its code before the call, calls the original function with the same arguments, runs its code after the call and returns the original result to the caller. The original function is not modified.](images/decorator.svg)

![Before: the name send_otp refers to the original function, which prints OTP sent to registered mobile number. After send_otp = announce(send_otp), the name send_otp refers to the wrapper instead. The wrapper prints Calling send_otp, calls the original function, which it holds in its closure as function, then prints Finished send_otp. The original function is not modified.](images/rebind-name.svg)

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

1. `announce(send_otp)` defines `wrapper`, a closure that holds the original function as `function`, and returns it.
2. `send_otp = announce(send_otp)` rebinds the name `send_otp` to the wrapper.
3. Calling `send_otp()` now runs the wrapper, which prints a message, calls the original function and prints again.

The original function was not modified. The new behaviour was added around it.

### The @ syntax

Writing `send_otp = announce(send_otp)` after every definition is repetitive and error-prone. The `@` syntax expresses the same thing directly above the `def`:

```python
@announce
def send_otp():
    print("OTP sent to registered mobile number")
```

`@announce` above a `def` is exactly equivalent to `send_otp = announce(send_otp)` immediately after it. You have already used this syntax with `@dataclass` (Day 14) and `@pytest.fixture` (Day 16).

### A wrapper for any function

The wrapper above accepts no arguments, so it works only for functions without parameters. A general-purpose wrapper accepts any arguments with `*args` and `**kwargs` (Day 9), forwards them to the original function and returns its result:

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

- `*args` collects the positional arguments `(500, 'riya')`, and `**kwargs` collects the keyword arguments `{'note': 'lunch'}`. `function(*args, **kwargs)` forwards both to the original function.
- `return result` is required. Without it, the wrapper returns `None` and the decorated function loses its return value.

The last two lines show a side effect: the decorated function now reports the wrapper's name, and its docstring is lost. `functools.wraps` fixes this.

### Preserving the name and docstring with functools.wraps

**`functools.wraps`** is a decorator applied to the wrapper. It copies the original function's metadata, including `__name__`, `__doc__` and `__module__`, onto the wrapper:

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

Without `@wraps`, `help()`, tracebacks, log messages and tools such as pytest show the name `wrapper` for every decorated function, which makes debugging harder. Use it in every decorator you write. All decorators in the rest of this course follow this template:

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

**`time.perf_counter()`** returns the value of a high-resolution clock in seconds. A single reading has no meaning on its own; the difference between two readings is the elapsed time. Performance work starts with measurement: time the code before and after a change, and keep the change only if the measurement shows an improvement. A timing decorator applies this measurement to any function without editing it.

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

- `start` is read immediately before the call and `elapsed` immediately after it, so only the function's own work is measured.
- `elapsed * 1000:.2f` converts seconds to milliseconds and formats the value with two decimal places.
- Use `time.perf_counter()` for measuring durations, not `time.time()`. The wall clock can jump when the operating system adjusts it.

The result shows that the generator version is **not faster** than the plain loop, and on some machines it is slightly slower. Generators save memory (Section 5), not time. Measure rather than assume, and repeat each measurement a few times, because other processes on the machine affect the numbers.

On Day 18 you will compare a Python loop with NumPy, where the difference is much larger.

---

## 12. Decorators with Arguments

A **decorator factory** is a function that takes configuration arguments and returns a decorator. It is needed when a decorator has settings, such as the number of retry attempts. `@retry(attempts=3)` first calls `retry(attempts=3)`, and the decorator returned by that call is then applied to the function, which adds one more level of nesting.

![A decorator factory has three levels, one inside the other. retry(attempts) receives the setting and returns decorator. decorator(function) receives the function being decorated and returns wrapper. wrapper(*args, **kwargs) receives the arguments of each call. With @retry(attempts=3), fetch_rate fails on attempt 1 and attempt 2 with server not reachable, then attempt 3 returns 83.25.](images/decorator-factory.svg)

The following factory retries a function when it raises `ConnectionError`:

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
    """Simulate an exchange-rate API call that fails twice, then succeeds."""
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

- `@retry(attempts=3)` calls `retry(3)`, then applies the returned `decorator` to `fetch_rate`.
- Inside the loop, `return function(...)` exits the wrapper as soon as a call succeeds.
- `fetch_rate` simulates an unreliable server. Each call takes the next answer from the iterator `server_answers`: two failures, then a rate.

If every attempt fails, the loop ends and the wrapper raises a final `ConnectionError`, so the caller is informed. A retry decorator must never hide a failure. For example, a function `always_down` that always raises, decorated with `@retry(attempts=2)`, produces this (last line of the error):

```
Attempt 1 failed: server not reachable
Attempt 2 failed: server not reachable
ConnectionError: always_down failed after 2 attempts
```

In the Day 15 practice (Exercise 8) you wrote retry logic inside a single function. As a decorator, the same logic can be applied to any function with one line.

---

## 13. Decorators You Will Use

The standard library and the frameworks in this course provide many ready-made decorators. This section covers result caching with `functools.cache`, and the order in which stacked decorators are applied.

![How @cache works on fib_cached(n). Each call first looks up n in the cache, a dictionary keyed by the arguments. On a hit it returns the stored result without running the function. On a miss it runs the function, stores the result and returns it. For fib_cached(32), each value from 0 to 32 is computed once: 33 misses and 30 hits, compared with more than 7 million calls for the plain fib(32).](images/cache-lookup.svg)

### functools.cache

**Memoization** is storing a function's results by argument: when the function is called again with the same arguments, the stored result is returned instead of being recomputed. `functools.cache` adds memoization to any function whose arguments are hashable (Day 6), using a dictionary keyed by the arguments.

The Fibonacci sequence, in which each number is the sum of the two before it, shows the effect clearly. The direct recursive version below recomputes the same values millions of times:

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

- `fib` calls itself, which is called **recursion**. `fib(32)` makes more than 7 million calls, because it recomputes the same smaller values repeatedly.
- `fib_cached` computes each value from `0` to `32` once (33 misses) and reuses stored results 30 times. Here it is thousands of times faster.
- Use `@cache` only on **pure functions** (Day 8), whose result depends only on their arguments. A cached function that fetches a live exchange rate would keep returning the first value it fetched.
- `functools.lru_cache(maxsize=128)` keeps only the 128 most recently used results, which bounds memory use.

### Stacking decorators

A function can have several decorators. They are applied from the bottom up: the decorator closest to the `def` wraps the function first, and each decorator above it wraps the result.

```python
from functools import wraps


def markdown_bold(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return f"**{function(*args, **kwargs)}**"
    return wrapper


def uppercase(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()
    return wrapper


@markdown_bold
@uppercase
def welcome_message(name: str) -> str:
    return f"welcome, {name}"


print(welcome_message("riya"))
```

Output:

```
**WELCOME, RIYA**
```

This is equivalent to `welcome_message = markdown_bold(uppercase(welcome_message))`. `uppercase` converts the text first, then `markdown_bold` adds the asterisks.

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

`@app.get("/predict")` is a decorator factory, like `@retry(attempts=3)`. It registers the function below it as the handler for requests to `/predict`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `next([1, 2, 3])` | `TypeError: 'list' object is not an iterator` | a list is an iterable, not an iterator | `next(iter([1, 2, 3]))` |
| `next(iterator)` after the last item | `StopIteration` | the iterator is exhausted | use a `for` loop, or `next(iterator, default)` |
| looping over a `map`, `zip` or generator a second time | no error, but nothing is produced (`sum()` returns `0`) | the iterator was exhausted by the first loop | convert it to a list once, or create a new iterator |
| `gen[0]` | `TypeError: 'generator' object is not subscriptable` | generators do not support indexing | `next(gen)`, or `list(gen)[0]` for small data |
| `len(gen)` | `TypeError: object of type 'generator' has no len()` | a generator does not know how many items it will produce | `sum(1 for _ in gen)`, or use a list |
| `list(order_ids("ORD"))` on an infinite generator | no error; the program never finishes | the generator never stops | bound it: `list(islice(order_ids("ORD"), 10))` |
| `@timer()` when `timer` takes the function | `TypeError: timer() missing 1 required positional argument: 'function'` | the parentheses call `timer` with no arguments | write `@timer` without parentheses |
| `@retry` when `retry` is a decorator factory | `TypeError: retry.<locals>.decorator() missing 1 required positional argument: 'function'` (on the first call) | the factory needs its arguments | write `@retry(attempts=3)` |
| `def wrapper():` used on a function with parameters | `TypeError: announce.<locals>.wrapper() takes 0 positional arguments but 1 was given` | the wrapper does not accept the arguments | `def wrapper(*args, **kwargs):` |
| wrapper calls `function(*args, **kwargs)` without `return` | no error, but the decorated function returns `None` | the result is discarded | `return function(*args, **kwargs)` |
| no `@wraps(function)` in the decorator | no error, but `__name__` is `'wrapper'` and the docstring is lost | the wrapper's own metadata is shown | add `@wraps(function)` above `def wrapper` |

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
        yield start             # return a value and suspend
        start -= 1

# Generator expression: lazy, single use
total = sum(price * quantity for item, price, quantity in cart)

# Pipeline: each step consumes the previous one
errors = only_errors(parse(log_lines))

# itertools and yield from
from itertools import batched, count, islice
islice(count(1001), 3)          # 1001, 1002, 1003
batched(reviews, 3)             # tuples of 3

def chain_all(*iterables):
    for iterable in iterables:
        yield from iterable     # yield every item of another iterable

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
2. The first is a list comprehension: it builds a list of all ten values immediately. The second is a generator expression: it computes each value on request, uses almost no memory, and can be consumed only once.
3. Three times. The fourth call resumes after the last `yield`, the function body ends, and `StopIteration` is raised.
4. `report = timer(report)`, placed immediately after the function definition.
5. Without `return`, the wrapper returns `None`, so every decorated function would lose its return value, even though the original function still runs.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
