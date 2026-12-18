# Day 17: Iterators, Generators and Decorators

You have written hundreds of `for` loops, and you have placed `@dataclass` and `@pytest.fixture` above definitions. This lesson explains the machinery behind both. The first half covers iterators and generators: how Python produces items one at a time, and how to write functions that produce large or endless streams of data without loading everything into memory. This is how large files, datasets and the streamed replies of AI models are processed. The second half covers decorators: functions that wrap other functions to add behaviour such as timing, logging, retrying and caching. FastAPI, which you will use on Day 27, is built around decorators such as `@app.get("/")`.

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

On Day 4 you learned that an iterable is any object you can loop over: a list, a string, a dictionary, a `range`, a file. An iterable is a source of items. It does not, by itself, remember where a loop has reached.

![For payments = [250, 1200, 75], each call to next(iterator) takes one item: 250, then 1200, then 75. A fourth call finds nothing left and raises StopIteration.](images/iterator-next.svg)

An **iterator** is the object that does the walking. It produces the items one at a time and remembers its position. You get an iterator from an iterable with the built-in function **`iter()`**, and request the next item with **`next()`**:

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

- `iter(payments)` returns a `list_iterator` that points before the first item.
- Each `next()` call returns one item and moves the position forward.
- When there are no items left, the iterator raises **`StopIteration`**. This exception is not a bug. It is the signal that the sequence has ended.

`next()` accepts a default value as its second argument. It is returned instead of raising `StopIteration`: `next(iterator, None)`.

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

The `for` loop calls `iter()` once, then calls `next()` repeatedly, and stops quietly when it receives `StopIteration`. Any object that supports this process can be used in a `for` loop, in `sum()`, in `list()`, in `zip()` and in every other function that accepts an iterable.

### The iterator protocol

An object is an iterator if it has two special methods (Day 13):

| Method | Called by | Must |
|---|---|---|
| `__iter__()` | `iter(obj)` | return the iterator itself |
| `__next__()` | `next(obj)` | return the next item, or raise `StopIteration` |

These two methods are the **iterator protocol**. Here is a class that implements it:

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

The object stores its position in `self.current`. This works, but it takes a class, two special methods and manual state for a very simple job. Section 4 shows a much shorter way to write the same thing.

---

## 3. Iterators Are Used Up

A list can be looped over any number of times. An iterator cannot. Once it has produced all its items, it is **exhausted**, and it produces nothing more. This causes a common silent bug, because no error is raised:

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

The first `sum()` consumed every item. The second `sum()` received an exhausted iterator and returned `0`, which looks like a valid answer. `map()` (Day 9) returns an iterator, and so do `zip()`, `filter()`, `enumerate()`, `reversed()` and file objects.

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

The last line shows why a list can be looped over again: each loop calls `iter(names)`, which creates a **new** iterator starting from the beginning. An iterator's `iter()` returns itself, at its current position.

**Rule:** if you need the items more than once, convert the iterator to a list once (`numbers = list(map(int, prices))`), or create a new iterator for each use.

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

Calling `countdown(3)` does **not** run the body. It returns a **generator object**, which is an iterator. The body runs only when items are requested, and `yield` sends one value out and then pauses.

### How a generator pauses and resumes

The `print()` calls inside this generator show exactly when each part of the body runs. Real-world example: a food delivery app tracking the stages of an order.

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
2. The first `next()` runs the body from the top until the first `yield`, then pauses and returns `"Placed"`.
3. Each later `next()` resumes **exactly where the generator paused**, with all local variables intact, and runs until the next `yield`.
4. After the last `yield`, the body reaches its end, and the generator raises `StopIteration`. Here `next()` was given a default, so it returned `"No more updates"` instead.

| `return` in a normal function | `yield` in a generator function |
|---|---|
| sends back one value and the function ends | sends back one value and the function pauses |
| local variables are discarded | local variables are kept until the next request |
| the caller gets the value | the caller gets a generator object that produces values on request |

---

## 5. Lazy Evaluation and Memory

A generator produces each value only when it is requested. This is called **lazy evaluation**. A list is the opposite: it creates and stores every value in advance.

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

- `sys.getsizeof()` returns the size of an object in bytes. The list needs about 8 MB just to hold references to one million numbers, before counting the number objects themselves.
- The generator needs about 200 bytes whether it will produce one thousand values or one billion, because it stores only its current state, not the values.
- The second line uses a generator expression, explained in Section 6.
- Underscores in `1_000_000` only make the number easier to read; Python ignores them.

### Large files are processed lazily

A file object is an iterator over its lines (Day 11). A `for` loop over a file reads one line at a time, so a 10 GB log file can be processed on a laptop with 8 GB of memory. Calling `file.readlines()` or `file.read()` would try to load all of it at once.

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

`next(file)` read only the first line (a common way to skip a header line). The `for` loop then continued from the second line, because the file iterator remembers its position.

### Streaming in AI applications

When you ask an AI model a long question in a chat application, the answer appears a few words at a time instead of all at once. This is **streaming**: the server sends the reply in small pieces as they are generated. The Python libraries for AI model APIs expose a streamed reply as an iterator, and you process it with an ordinary `for` loop, printing each piece as it arrives. Everything in this lesson applies to it directly.

### Lazy does not mean faster

Generators save memory. They do not necessarily save time, and Section 11 measures a case where a generator is slower than a plain loop. Choose a generator when the data is large, endless, or arriving over time; choose a list when you need the items more than once, need `len()`, or need indexing.

---

## 6. Generator Expressions

A **generator expression** looks like a list comprehension (Day 9), but uses parentheses instead of square brackets. It produces a generator instead of a list:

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

- When a generator expression is the only argument of a function call, the extra parentheses can be left out: `sum(x for x in items)` instead of `sum((x for x in items))`.
- `sum()` takes each value as it is produced, so no temporary list of subtotals is ever built.
- `expensive` was exhausted by the first `list()` call, so the second call returned `[]`.
- `any()` returns `True` as soon as it finds one true value, and stops consuming the generator at that point.

| Syntax | Produces | Use when |
|---|---|---|
| `[expr for x in items]` | a list, built at once | you need the values more than once, or need `len()` or indexing |
| `(expr for x in items)` | a generator, values on request | you pass the values straight into `sum()`, `max()`, `any()`, `"".join()` or a loop |

On Day 15 you used `",".join(str(lat) for lat, lon in cities.values())`. The argument of `join()` there is a generator expression.

---

## 7. Generator Pipelines

Generators can be connected so that each one consumes the output of the previous one. This is a **pipeline**. Each step does one job, and items flow through the whole chain one at a time.

![A generator pipeline. Lines flow one at a time from read_lines, through only_errors, through parse, into the final count. The whole file is never held in memory.](images/gen-pipeline.svg)

Real-world example: a web server writes one line per request to a log file. The steps below parse the lines and keep only the failed requests:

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
        date, time, method, path, status, duration = line.split()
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

- `parse(log_lines)` and `only_errors(records)` do no work when they are called. They only create generator objects.
- The `for` loop asks `only_errors` for an item. `only_errors` asks `parse` for records until one matches, and `parse` reads lines from the list as needed. Each line passes through the whole chain before the next line is read.
- `str.removesuffix("ms")` removes the text `ms` from the end of the string, if it is there.
- `sum(1 for ... if ...)` counts matching items without building a list.
- `parse()` was called a second time for the count, because the first generator was exhausted.

Because each step is a separate function, each can be tested on its own (Day 16), and replacing `log_lines` with an open file object makes the same pipeline work on a file of any size. The data-loading tools in machine learning libraries work on the same principle, feeding training data in pieces instead of loading it all at once.

---

## 8. Useful Tools: itertools and yield from

The standard-library module **`itertools`** contains fast, well-tested tools for iterators. Three are especially useful:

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

`order_ids()` is an infinite generator: its loop never ends. This is safe because it is lazy: it produces an ID only when one is requested. Calling `list(order_ids("ORD"))` would never finish, so always limit an infinite generator with `islice()`, `next()` or a `break`.

Batching is common in AI work. Models are trained on mini-batches of examples, and APIs (as you saw on Day 15) are cheaper and faster when you send many items in one request. Before `batched()` existed, people wrote it themselves. Writing it is a good generator exercise:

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

The final `if batch:` yields the leftover items. Without it, `'ok'` would be lost: a typical edge case worth a test.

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

The second half of the lesson rests on one fact: in Python, a function is an object, like a number or a list. A **first-class function** can be assigned to a variable, passed as an argument and returned from another function.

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

- `calculate = with_gst` has no parentheses, so the function is **not called**. The name `calculate` now refers to the same function object.
- `apply_to_all` receives a function as an argument and calls it. A function that takes or returns a function is a **higher-order function**. You have already used several: `map()`, `filter()`, and `sorted()` or `max()` with `key=`.

### Returning a function: closures

A **nested function** is a function defined inside another function. If the outer function returns it, the nested function keeps access to the outer function's variables, even after the outer function has finished:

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

`festival_sale` and `member_price` are two separate `discount` functions. Each remembers its own value of `percent` (20 and 5). A nested function that remembers variables from the function that created it is called a **closure**. Closures are what make decorators possible.

---

## 10. Decorators

A **decorator** is a function that takes a function and returns a new function with added behaviour. The new function is called the **wrapper function**: it runs some code, calls the original function, and can run more code afterwards.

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

1. `announce(send_otp)` creates a `wrapper` closure that remembers the original `send_otp` in its variable `function`.
2. `send_otp = announce(send_otp)` rebinds the name `send_otp` to the wrapper.
3. Calling `send_otp()` now runs the wrapper, which prints, calls the original function, and prints again.

The original function was not edited. Its behaviour was extended from the outside.

### The @ syntax

Writing `send_otp = announce(send_otp)` after every definition is repetitive and easy to forget. The `@` syntax does the same thing at the point of definition:

```python
@announce
def send_otp():
    print("OTP sent to registered mobile number")
```

`@announce` above a `def` means exactly `send_otp = announce(send_otp)` immediately after it. You have used this syntax since Day 14 with `@dataclass` and on Day 16 with `@pytest.fixture`.

### A wrapper for any function

The wrapper above takes no arguments, so it works only for functions with no parameters. A general wrapper accepts any arguments with `*args` and `**kwargs` (Day 9), passes them on, and returns the original function's result:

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

- `*args` collects the positional arguments `(500, 'riya')` and `**kwargs` the keyword arguments `{'note': 'lunch'}`. `function(*args, **kwargs)` unpacks them again for the original call.
- `return result` is essential. Without it, the wrapper returns `None`, and every decorated function would lose its return value.

The last two lines reveal a problem: the decorated function now reports its name as `wrapper` and has lost its docstring. The next subsection fixes this.

### Preserving the name and docstring with functools.wraps

**`functools.wraps`** is a decorator for your wrapper. It copies the original function's name, docstring and other details onto the wrapper:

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

Without `@wraps`, `help()`, error messages, logs and tools such as pytest and FastAPI all see the name `wrapper`. Always use it. Every decorator in the rest of this course follows this template:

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

Measuring how long code takes is the first step of any optimisation: measure before and after a change, and keep the change only if it helped. The function **`time.perf_counter()`** returns a high-precision clock reading in seconds. The reading itself has no meaning; the difference between two readings is the elapsed time.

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
total_with_loop took 101.50 ms
333332833333500000
total_with_generator took 136.29 ms
333332833333500000
```

How it works:

- `start` is read just before the call and `elapsed` just after it, so only the function's own work is measured.
- `elapsed * 1000:.2f` converts seconds to milliseconds and shows two decimal places.
- Use `time.perf_counter()` for measuring durations, not `time.time()`. `time.time()` is the wall-clock time, which can jump when the system clock is adjusted, and has lower precision on some systems.

The result is worth noticing: on this computer, the generator version was **slower** than the plain loop, on every run. Generators save memory (Section 5), not necessarily time. The only reliable way to know which version is faster is to measure. Run each measurement a few times, because the first run and background activity on your computer affect the numbers.

On Day 18 you will use `time.perf_counter()` to compare a Python loop with NumPy, and the difference there will be far larger.

Real-world use: in a production AI application, a timing decorator on the function that calls the model API shows how long users wait for each answer, and which step to optimise first.

---

## 12. Decorators with Arguments

Some decorators need settings, such as how many times to retry. `@retry(attempts=3)` first **calls** `retry(attempts=3)`, and the result of that call must be a decorator. A function that takes arguments and returns a decorator is a **decorator factory**. It adds one more level of nesting:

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


calls = 0


@retry(attempts=3)
def fetch_rate() -> float:
    """Pretend to call an exchange-rate API that fails twice, then succeeds."""
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("server not reachable")
    return 83.25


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
- If every attempt fails, the loop ends and the wrapper raises a final `ConnectionError`, so the caller knows the call did not succeed. A retry decorator must never hide a failure.
- `fetch_rate` simulates an unreliable server with a counter. The `global` statement lets the function change the module-level variable `calls`. It is used here only to keep the simulation short; avoid `global` in real code.

If every attempt fails, the wrapper raises its final error. For example, a function named `always_down`, decorated with `@retry(attempts=2)`, that never succeeds produces this output (last line of the error):

```
Attempt 1 failed: server not reachable
Attempt 2 failed: server not reachable
ConnectionError: always_down failed after 2 attempts
```

In the Day 15 practice (Exercise 8) you wrote retry logic inside a function. As a decorator, the same logic can be added to any function with one line, and removed just as easily.

---

## 13. Decorators You Will Use

![How @cache works on fib_cached(n). Each call first checks whether the result for n is already saved. If yes, a hit, it returns the saved result at once. If no, a miss, it computes the result, saves it and returns it. For fib_cached(32), each value from 0 to 32 is computed once: 33 misses and 30 hits, compared with more than 7 million calls for the plain fib(32).](images/cache-lookup.svg)

### functools.cache

**Memoization** means saving a function's results so that a repeated call with the same arguments returns the saved result instead of computing it again. `functools.cache` adds memoization to any function whose arguments are hashable (Day 6).

The Fibonacci sequence (each number is the sum of the previous two) is a classic example, because the simple recursive version computes the same values millions of times:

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

- `fib` calls itself. A function that calls itself is called recursive, and the technique is called **recursion**. `fib(32)` makes more than 7 million calls, because it recomputes the same smaller values again and again.
- `fib_cached` computes each value from `0` to `32` once (33 misses) and reuses saved results 30 times, so it is about ten thousand times faster here.
- Use `@cache` only for **pure functions** (Day 8): the result must depend only on the arguments. Caching a function that reads the current weather would return stale data forever. For results that should expire, cache to a file with a timestamp, as in the Day 15 project extension.
- `functools.lru_cache(maxsize=128)` is a variant that keeps only the most recently used results, which limits memory use.

### Stacking decorators

Several decorators can be applied to one function. They are applied from the bottom up: the decorator nearest the `def` wraps the function first.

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

This is `greet = bold(shout(greet))`: `shout` converts the text to upper case first, then `bold` adds the asterisks around the result.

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

`@app.get("/predict")` is a decorator factory, exactly like `@retry(attempts=3)`. FastAPI's decorator records that requests to the path `/predict` should be handled by the function below it. When you write a FastAPI server on Day 27, you will know what that line does.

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
it = iter([250, 1200, 75])      # iterable -> iterator
next(it)                        # 250; StopIteration when exhausted
next(it, None)                  # default instead of StopIteration
# map, zip, filter, enumerate, files and generators are iterators: one pass only

# Generator function
def countdown(start: int):
    while start > 0:
        yield start             # send a value out and pause
        start -= 1

# Generator expression: lazy, single use
total = sum(price * qty for item, price, qty in cart)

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

@timer                          # same as: func = timer(func)
@retry(attempts=3)              # same as: func = retry(attempts=3)(func)
@cache                          # memoization for pure functions
def func(): ...
```

---

## Self-Check

Answer each question before opening the answers.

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
2. The first is a list comprehension: it builds a list of all ten values immediately. The second is a generator expression: it produces each value only when requested, uses almost no memory, and can be consumed only once.
3. Three times. The fourth call resumes the body after the last `yield`; the function ends, and `StopIteration` is raised.
4. `report = timer(report)`, placed immediately after the function definition.
5. Without `return`, the wrapper returns `None`, so every decorated function would lose its return value, even though the original function still runs.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
