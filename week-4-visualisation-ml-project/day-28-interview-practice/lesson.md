# Day 28: Interview Practice and Debugging

A Python technical interview assesses three abilities: knowledge of the language, solving an unfamiliar problem while explaining your reasoning, and finding bugs in code you did not write. This lesson covers a repeatable method for solving coding problems, Big O notation for describing performance, four common algorithm patterns, the standard concept questions, and a systematic approach to debugging. The same skills apply in everyday work: replacing a list lookup with a set lookup can reduce a job that takes minutes to one that takes milliseconds.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Describe the usual stages of a Python technical interview
- Solve a coding problem with a six-step method, starting from a brute-force solution
- Explain time complexity with Big O notation and estimate it for your own code
- Measure the difference between O(n) and O(1) lookups, and between O(n^2) and O(n) algorithms
- Apply the hash map, counting, two-pointer and sliding window patterns
- Answer common Python, data and machine learning concept questions clearly
- Debug systematically, and use `breakpoint()` and the `pdb` debugger to inspect a running program
- Recognise the bugs that appear most often in interview code

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Technical interview** | An interview in which you answer technical questions and write code while explaining your reasoning | a 45-minute live coding round |
| **Clarifying question** | A question you ask to remove ambiguity before you start solving a problem | "Can the list be empty?" |
| **Edge case** | An unusual input at the limits of what a function must handle | an empty list, one item, duplicates |
| **Brute-force solution** | A straightforward solution that tries every possibility; correct but often slow | checking every pair with two loops |
| **Algorithm** | A precise sequence of steps that solves a problem | binary search |
| **Time complexity** | How the running time of an algorithm grows as the input size grows | linear, quadratic |
| **Big O notation** | A notation that describes the growth rate of time or memory, ignoring constants | O(n), O(n^2) |
| **Constant time, O(1)** | Running time that does not depend on the input size | a dictionary lookup |
| **Linear time, O(n)** | Running time proportional to the input size | one loop over a list |
| **Quadratic time, O(n^2)** | Running time proportional to the square of the input size | two nested loops over a list |
| **Logarithmic time, O(log n)** | Running time that grows by one step each time the input doubles | binary search |
| **Space complexity** | How the extra memory an algorithm uses grows with the input size | a `seen` set is O(n) space |
| **Hash map pattern** | Storing items in a dictionary or set so later lookups take O(1) time | Two Sum with a dict |
| **`Counter`** | A dictionary subclass in the `collections` module that counts hashable items | `Counter("banana")` |
| **Two-pointer technique** | Moving two indexes through a sequence, often from both ends, to avoid a nested loop | palindrome check |
| **Sliding window** | Keeping a running result over a fixed-size range of a sequence and updating it as the range moves | best 3-day total |
| **Stack** | A collection where the last item added is the first one removed (last in, first out) | matching brackets |
| **Mutable default argument** | A default parameter value such as `[]` that is created once and shared by every call | `def f(cart=[])` |
| **Identity** | Whether two names refer to the same object, tested with `is` | `a is b` |
| **Shallow copy** | A new outer container whose items are still shared with the original | `orders.copy()` |
| **Deep copy** | A fully independent copy, including all nested objects | `copy.deepcopy(orders)` |
| **Debugger** | A tool that pauses a running program so you can inspect variables and run it line by line | `pdb` |
| **`pdb`** | The Python debugger, part of the standard library | `(Pdb) p total` |
| **Breakpoint** | A marked line where the debugger pauses the program | `breakpoint()` |
| **Off-by-one error** | A bug in which a loop or index goes one step too far or stops one step too early | `range(1, len(x))` that skips index 0 |

Terms used from earlier days: debugging, bug, logic error, print debugging, minimal reproducible example, reproducing a bug and rubber duck debugging (Day 7); aliasing and copy (Day 5); hashable (Day 6); generator, iterator and decorator (Day 17); overfitting, data leakage, `Pipeline` and cross-validation (Day 26).

## Recall

1. Why is `"pune" in cities` faster when `cities` is a set than when it is a list?
2. What does a generator expression such as `(n * n for n in range(10))` produce, and when are its values computed?
3. What is overfitting?

<details>
<summary>Answers</summary>

1. A set stores items by their hash, so Python jumps directly to the right place. A list must compare items one by one from the start (Day 6).
2. A generator object. Its values are computed one at a time, only when they are requested, for example by a `for` loop or `sum()` (Day 17).
3. A model that has learned the training data too closely, including its noise, so it scores well on training data and poorly on new data (Day 26).

</details>

---

## 1. How Python Interviews Are Structured

Interviews for Python, data and junior AI roles usually combine several of these stages:

| Stage | What happens | What is assessed |
|---|---|---|
| Screening quiz or call | short questions on Python basics | core knowledge |
| Live coding | one or two problems solved in an editor while you talk | problem solving and communication |
| Debugging or code review | you are given broken or poor code and asked to fix or improve it | reading code, finding bugs |
| Data and ML questions | questions on pandas, NumPy, model evaluation | applied knowledge |
| Project discussion | you explain a project from your portfolio | depth and honesty |

In a live coding round, the interviewer assesses the process as well as the result. Explaining each step, testing with examples and correcting your own mistakes usually scores better than a correct answer written in silence. Describe your reasoning aloud as you work, the same practice as rubber duck debugging (Day 7).

In the project stage you are asked about portfolio work, such as the Days 29 and 30 capstone. Build it so that you can justify every design decision.

---

## 2. A Method for Solving Coding Problems

A problem-solving method is a fixed sequence of steps you apply to any unfamiliar problem. It prevents two common failures: writing code before the problem is understood, and stopping at the first working solution without considering its cost. Apply these six steps each time.

![Six steps for a coding problem: understand it and ask questions, write examples with edge cases, describe a brute force, improve it with a better data structure, write clean code, and test it and state the Big O.](images/solve-steps.svg)

| Step | Action | Example for "find two prices that add up to a budget" |
|---|---|---|
| 1. Understand | Restate the problem in your own words. Ask **clarifying questions**: questions that remove ambiguity. | "Return the two positions? What if no pair exists? Can I use the same item twice?" |
| 2. Examples | Write two or three small inputs with their expected outputs, including **edge cases**: unusual inputs at the limits. | `[450, 1200, 799, 350, 2100, 650]`, budget 1000 gives `(3, 5)`; an empty list gives `None` |
| 3. Brute force | Describe the simplest correct solution, even if it is slow. | try every pair with two loops |
| 4. Improve | Ask: which work is repeated? Which data structure removes it? | a dictionary of prices already seen |
| 5. Code | Write clean code with clear names. | see Section 6 |
| 6. Test | Run your examples, including edge cases. State the time and space complexity. | O(n) time, O(n) space |

A **brute-force solution** tries every possibility. It is often too slow for large inputs, but it is still worth stating: it shows that you understand the problem, it is usually correct, and it provides reference answers against which to check a faster version. Mention it before you optimise.

Edge cases to check in almost every problem:

- an empty input: `[]`, `""`, `{}`
- a single item
- all items the same, or duplicates
- negative numbers or zero
- very large inputs (does the solution still finish quickly?)

---

## 3. Big O Notation

![How running time grows as input size n grows. O(1) stays flat. O(log n) grows slowly. O(n) grows in a straight line. O(n squared) climbs steeply.](images/big-o.svg)

**Time complexity** describes how the running time of an **algorithm** (a precise list of steps that solves a problem) grows as the input grows. **Big O notation** is the standard way to write it. It answers one question: if the input becomes ten times larger, roughly how much longer does the program take? Big O describes the rate of growth, not the absolute time, so it ignores constant factors and the speed of the machine.

| Big O | Name | Ten times more input means | Example |
|---|---|---|---|
| O(1) | **constant time** | the same time | `d[key]`, `x in my_set`, `my_list[5]` |
| O(log n) | **logarithmic time** | a few more steps | binary search in a sorted list |
| O(n) | **linear time** | ten times longer | one loop over the list, `x in my_list`, `sum()` |
| O(n log n) | linearithmic time | a little more than ten times longer | `sorted()`, `list.sort()` |
| O(n^2) | **quadratic time** | one hundred times longer | two nested loops over the same list |

Here `n` is the size of the input, such as the number of items in a list.

### How to estimate Big O

1. Count the loops. One loop over `n` items is O(n). A loop inside a loop, both over `n` items, is O(n x n) = O(n^2).
2. Know the cost of each operation inside the loop (table below). A loop that runs `x in my_list` on every iteration is O(n) x O(n) = O(n^2), even though only one loop is visible.
3. Keep only the fastest-growing term and drop constants. Two separate loops are O(n + n) = O(2n), which is written O(n). A loop followed by a sort is O(n + n log n), which is written O(n log n).

Costs of common Python operations:

| Operation | Cost |
|---|---|
| `my_list[i]`, `my_list.append(x)`, `my_list.pop()` | O(1) |
| `x in my_list`, `my_list.index(x)`, `my_list.remove(x)`, `my_list.insert(0, x)` | O(n) |
| `min()`, `max()`, `sum()` | O(n) |
| `len()` | O(1) |
| `sorted(my_list)`, `my_list.sort()` | O(n log n) |
| `d[key]`, `d[key] = value`, `key in d` | O(1) on average |
| `x in my_set`, `my_set.add(x)` | O(1) on average |
| slicing `my_list[a:b]` | O(b - a): it copies that many items |

**Space complexity** describes how the extra memory grows with the input. A function that builds a `seen` set of up to `n` items uses O(n) space. A function that keeps only a few variables uses O(1) space. Be ready to state both.

---

## 4. Measuring Complexity

Big O predictions can be checked by timing code. This script measures membership tests on a list and on a set, using the last item as the target, which is the worst case for the list:

![Searching for the last item. target in numbers_list checks the items one by one, 0, 1, 2 and so on up to the end: O(n), 682.420 milliseconds for 100 checks at n = 1,000,000 in the sample run. target in numbers_set hashes the target and jumps straight to its slot: O(1), 0.010 milliseconds.](images/list-vs-set.svg)

```python
import time

sizes = [1_000, 10_000, 100_000, 1_000_000]
for size in sizes:
    numbers_list = list(range(size))
    numbers_set = set(numbers_list)
    target = size - 1                      # worst case for the list: the last item

    start = time.perf_counter()
    for _ in range(100):
        target in numbers_list
    list_ms = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    for _ in range(100):
        target in numbers_set
    set_ms = (time.perf_counter() - start) * 1000

    print(f"n = {size:>9,}   list: {list_ms:9.3f} ms   set: {set_ms:6.3f} ms")
```

Sample output (times will differ on your computer):

```
n =     1,000   list:     0.617 ms   set:  0.006 ms
n =    10,000   list:     6.209 ms   set:  0.006 ms
n =   100,000   list:    62.179 ms   set:  0.009 ms
n = 1,000,000   list:   682.420 ms   set:  0.010 ms
```

Each time `n` grows ten times, the list time grows about ten times: that is O(n). The set time stays almost the same: that is O(1). The format `:,` adds thousands separators. `_` is the usual name for a loop variable you do not use.

Now compare two ways to check whether a list contains a duplicate:

```python
import time


def has_duplicate_slow(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False


def has_duplicate_fast(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False


for size in [1_000, 2_000, 4_000]:
    data = list(range(size))               # no duplicates: the worst case
    start = time.perf_counter()
    has_duplicate_slow(data)
    slow_ms = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    has_duplicate_fast(data)
    fast_ms = (time.perf_counter() - start) * 1000
    print(f"n = {size:>5}   nested loops: {slow_ms:8.1f} ms   set: {fast_ms:5.2f} ms")
```

Sample output (times will differ):

```
n =  1000   nested loops:     14.4 ms   set:  0.07 ms
n =  2000   nested loops:     57.7 ms   set:  0.15 ms
n =  4000   nested loops:    248.9 ms   set:  0.23 ms
```

When `n` doubles, the nested-loop version takes about four times longer (2 x 2): that is O(n^2). The set version takes about twice as long: O(n). At one million items, the nested loops would take hours; the set takes well under a second. The fast version uses O(n) extra memory for the set. Using extra memory to save time in this way is one of the most frequent optimisations, both in interview problems and in production code.

---

## 5. Choosing the Right Data Structure

Choosing a data structure determines the cost of the operations your code performs most often. Most optimisations in interview problems replace a repeated slow operation with a fast one:

| If your code repeatedly... | Use instead | Effect |
|---|---|---|
| checks `x in some_list` | a set | O(n) becomes O(1) per check |
| searches a list for a matching record | a dict keyed by the field you search on | O(n) becomes O(1) per lookup |
| counts items with `list.count(x)` inside a loop | one pass with a dict or `Counter` | O(n^2) becomes O(n) |
| inserts or removes at the front of a list | `collections.deque` | O(n) becomes O(1) |
| re-sums a range that moved by one position | a running total (sliding window) | O(n x k) becomes O(n) |

A **stack** is a collection in which the last item added is the first one removed: last in, first out (LIFO). A Python list works as a stack: `append()` pushes an item onto the top and `pop()` removes the top item, both in O(1) time. Stacks are used to match brackets, evaluate expressions and track nested structures such as HTML tags; the practice project uses one to validate brackets.

The next four sections show the patterns behind these replacements.

---

## 6. Pattern 1: Hash Map

The **hash map pattern** stores items in a dictionary or set as you go, so that each later lookup takes O(1) time.

![two_sum walks the prices 450, 1200, 799, 350, 2100 and 650 with a budget of 1000, storing each price and its index in the dictionary seen. At index 5 the price is 650, so it needs 350. 350 is already in seen at index 3, so it returns (3, 5).](images/two-sum.svg)

Example: a shopping app suggests two products whose prices add up exactly to the value of a Rs. 1000 gift card. This is the standard interview problem known as Two Sum.

```python
def two_sum_brute_force(prices, budget):
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            if prices[i] + prices[j] == budget:
                return (i, j)
    return None


def two_sum(prices, budget):
    seen = {}                                  # price -> index where it was seen
    for index, price in enumerate(prices):
        needed = budget - price
        if needed in seen:
            return (seen[needed], index)
        seen[price] = index
    return None


prices = [450, 1200, 799, 350, 2100, 650]
print(two_sum_brute_force(prices, 1000))
print(two_sum(prices, 1000))
print(two_sum(prices, 1449))
print(two_sum(prices, 5000))
print(two_sum([], 100))
```

Output:

```
(3, 5)
(3, 5)
(2, 5)
None
None
```

How it works:

1. The brute-force version checks every pair: O(n^2) time, O(1) space.
2. The fast version makes one pass. For each price it works out the partner it **needs** (`budget - price`) and checks whether that partner was already seen. A dictionary lookup is O(1).
3. It stores the current price only after the check. This stops the same item being used twice.
4. The result is O(n) time and O(n) space.

A concise explanation for an interviewer: "Instead of searching for the partner every time, I keep the prices I have seen in a dictionary, so each search is a constant-time lookup."

---

## 7. Pattern 2: Counting

Many problems ask "how often", "which is most common" or "which appears only once". The counting pattern from Day 6 solves them in one pass. The standard library has a ready-made tool for it: **`Counter`**, a dictionary subclass in the `collections` module that counts hashable items.

![first_unique_order_id in two passes. Pass 1: Counter counts the order IDs 101, 102, 101, 103, 102, 104, giving 101: 2, 102: 2, 103: 1 and 104: 1. Pass 2 walks the list again in order and checks each count: 101 has 2, 102 has 2, 101 has 2, then 103 has 1, so the function returns 103.](images/counter-two-pass.svg)

```python
from collections import Counter

words = "to be or not to be that is the question".split()
counts = Counter(words)
print(counts)
print(counts["to"], counts["python"])
print(counts.most_common(2))
```

Output:

```
Counter({'to': 2, 'be': 2, 'or': 1, 'not': 1, 'that': 1, 'is': 1, 'the': 1, 'question': 1})
2 0
[('to', 2), ('be', 2)]
```

- `Counter(iterable)` counts every item in one O(n) pass.
- A missing key returns `0` instead of raising `KeyError`.
- `most_common(k)` returns the `k` most frequent items as `(item, count)` pairs.

Example: a delivery system receives order IDs from several sources, and you need the first ID that appears exactly once.

```python
from collections import Counter


def first_unique_order_id(order_ids):
    counts = Counter(order_ids)
    for order_id in order_ids:
        if counts[order_id] == 1:
            return order_id
    return None


print(first_unique_order_id([101, 102, 101, 103, 102, 104]))
print(first_unique_order_id([7, 7]))
```

Output:

```
103
None
```

Two passes over the list, each O(n), give O(n) in total. The naive version that calls `order_ids.count(order_id)` inside the loop is O(n^2), because `count()` scans the whole list each time. You may be asked to count with a plain dictionary instead of `Counter`, so practise both.

---

## 8. Pattern 3: Two Pointers

The **two-pointer technique** uses two indexes that move through a sequence, often one from each end, so that one pass replaces a nested loop.

![Two pointers on a sorted list. Left starts at the smallest value and right at the largest. If the sum is too small, move left inward. If it is too big, move right inward.](images/two-pointers.svg)

Example: check whether a phrase is a palindrome (reads the same forwards and backwards), ignoring case, spaces and punctuation.

```python
def is_palindrome(text):
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    left = 0
    right = len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


print(is_palindrome("Madam"))
print(is_palindrome("Never odd or even"))
print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("Python"))
print(is_palindrome(""))
```

Output:

```
True
True
True
False
True
```

How it works:

- `ch.isalnum()` is `True` for letters and digits, so spaces and punctuation are removed.
- `left` starts at the first character and `right` at the last. They move towards each other, comparing one pair per step.
- The loop stops as soon as one pair differs, or when the pointers meet.
- Time is O(n). The shorter `cleaned == cleaned[::-1]` is also O(n) and is fine. Learn the pointer version too, because the same idea solves harder problems, such as merging two sorted lists (Practice Exercise 6).

---

## 9. Pattern 4: Sliding Window

A **sliding window** keeps a running result over a fixed-size range of a sequence. When the range moves one place, you add the item that enters and subtract the item that leaves, instead of starting again.

![A sliding window of 3 days over ten daily step counts. The first window, days 0 to 2, totals 18,800. Sliding one day adds 12,000 and subtracts 4,200, giving 26,600. The best window, days 5 to 7, shaded, totals 28,500.](images/sliding-window.svg)

Example: a fitness app reports a user's highest total step count over any `k` consecutive days.

```python
def best_streak_slow(daily_steps, k):
    best = None
    for start in range(len(daily_steps) - k + 1):
        total = sum(daily_steps[start:start + k])
        if best is None or total > best:
            best = total
    return best


def best_streak(daily_steps, k):
    if k > len(daily_steps):
        return None
    window = sum(daily_steps[:k])              # the first window
    best = window
    for i in range(k, len(daily_steps)):
        window = window + daily_steps[i] - daily_steps[i - k]   # slide by one day
        best = max(best, window)
    return best


steps = [4200, 8100, 6500, 12000, 3000, 9900, 11000, 7600, 5000, 10400]
print(best_streak_slow(steps, 3))
print(best_streak(steps, 3))
print(best_streak(steps, 1))
print(best_streak(steps, 20))
```

Output:

```
28500
28500
12000
None
```

How it works:

- The slow version re-sums `k` items for every starting position: O(n x k). For a 30-day window over several years of data, most of that work is repeated.
- The fast version sums the first window once. Then, for each new day `i`, it adds `daily_steps[i]` (the day entering) and subtracts `daily_steps[i - k]` (the day leaving). Each step is O(1), so the whole function is O(n).
- The best window here is days 5 to 7 (9900 + 11000 + 7600 = 28500).
- The check `if k > len(daily_steps)` handles an edge case: a window larger than the data.

The same idea gives moving averages, such as pandas `df["col"].rolling(7).mean()`.

---

## 10. Core Python Concept Questions

These questions come up in most Python interviews. Practise answering each one aloud in two or three sentences, with a small example.

### What is a mutable default argument, and why is it a problem?

The first function below contains the bug deliberately. The second shows the fix.

```python
def add_item(item, cart=[]):          # wrong: one list shared by every call
    cart.append(item)
    return cart


print(add_item("milk"))
print(add_item("bread"))


def add_item_fixed(item, cart=None):  # right: a new list on each call
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print(add_item_fixed("milk"))
print(add_item_fixed("bread"))
```

Output:

```
['milk']
['milk', 'bread']
['milk']
['bread']
```

Answer: default values are created **once**, when the `def` line runs, not on each call. So a **mutable default argument** such as `[]` is one shared list, and every call without `cart` changes that same list. The fix: use `None` as the default and create a new list inside the function.

### What is the difference between `==` and `is`?

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)
print(a is b)
print(a is c)
```

Output:

```
True
False
True
```

Answer: `==` tests **equality**: do two objects have the same value? `is` tests **identity**: do two names refer to the same object in memory? `a` and `b` are equal but are two separate lists. `c = a` creates an alias (Day 5), so `a is c` is `True`. In everyday code, use `is` only to compare with `None`: `if value is None:`.

### What is the difference between a shallow copy and a deep copy?

```python
import copy

orders = [["pizza", "coke"], ["dosa"]]
shallow = orders.copy()
deep = copy.deepcopy(orders)

orders[0].append("fries")
print(shallow)
print(deep)
```

Output:

```
[['pizza', 'coke', 'fries'], ['dosa']]
[['pizza', 'coke'], ['dosa']]
```

Answer: a **shallow copy** creates a new outer list, but its items are the same inner objects as the original. So a change to an inner list through `orders` also shows in `shallow`. A **deep copy**, made with `copy.deepcopy()`, copies every nested object, so it is fully independent. For a list of numbers or strings, which cannot change, a shallow copy is enough.

### Why use a generator instead of a list?

```python
import sys

squares_list = [n * n for n in range(1_000_000)]
squares_gen = (n * n for n in range(1_000_000))
print(sys.getsizeof(squares_list))
print(sys.getsizeof(squares_gen))
print(sum(squares_gen) == sum(squares_list))
```

Output (the two sizes can differ slightly between Python versions):

```
8448728
208
True
```

Answer: a list stores every value in memory at once; here, about 8 MB for the list structure alone. A generator makes one value at a time, when asked, so it uses a small, fixed amount of memory (about 200 bytes) however many values it produces. Use a generator when you go through a large stream of data once, such as the lines of a big file (Day 17). You can loop over a generator only once.

### Other questions to prepare

Write your own two-to-three-sentence answer to each, then check it against the lesson named.

| Question | Key points | Day |
|---|---|---|
| List versus tuple? | list is mutable; tuple is immutable, hashable if its items are, used for fixed records | 5 |
| What are `*args` and `**kwargs`? | collect extra positional arguments into a tuple and extra keyword arguments into a dict | 9 |
| What does a decorator do? | takes a function and returns a new function that adds behaviour; `@functools.wraps` keeps the name and docstring | 17 |
| What is `if __name__ == "__main__":` for? | the block runs only when the file is run directly, not when it is imported | 12 |
| What do `else` and `finally` do in `try`? | `else` runs if no exception occurred; `finally` always runs, for clean-up | 10 |
| `__str__` versus `__repr__`? | `__str__` is readable text for users; `__repr__` is an unambiguous description for developers | 13 |
| What is a list comprehension? | a concise expression that builds a list from an iterable, with an optional filter | 9 |
| Why use a virtual environment? | isolates each project's packages and versions; recorded in `requirements.txt` | 12 |
| What is a dataclass? | a class whose `__init__`, `__repr__` and `__eq__` are generated from annotated fields | 14 |

---

## 11. Data and Machine Learning Questions

For data and AI roles, expect questions on the libraries from Weeks 3 and 4. Short sample answers:

| Question | Answer |
|---|---|
| Why is NumPy faster than a Python list for numeric work? | NumPy arrays store values of one type in a single block of memory, and operations run in compiled C code over the whole array (vectorisation) instead of a Python loop. |
| `loc` versus `iloc` in pandas? | `loc` selects by labels (index labels and column names); `iloc` selects by integer positions. |
| How do you handle missing values? | First find how many and where (`isna().sum()`). Then drop rows, fill with a statistic such as the median, or fill with a category such as `"Unknown"`, depending on how much is missing and why. |
| What is the difference between `apply` and vectorised operations? | `apply` calls a Python function once per row or value, which is slow; vectorised operations, such as `df["a"] * 2`, run on the whole column at once. |
| Why split data into training and test sets? | To measure performance on data the model has never seen, which estimates how it will perform on new, real data. |
| What is overfitting, and how do you detect it? | The model memorises the training data. Detect it with a large gap between training and test scores; reduce it with a simpler model (for example a smaller `max_depth`), better features or more data. |
| What is data leakage? | Information from the test set, or from the future, reaching the model during training. Example: fitting a scaler on the full dataset before splitting. It makes test scores look better than real performance. A `Pipeline` fitted only on training data prevents it. |
| Classification versus regression? | Classification predicts a category (spam or not); regression predicts a number (a price). |
| Precision versus recall? | Precision: of the items predicted positive, how many were correct. Recall: of the actual positives, how many were found. A fraud detector usually values recall; a spam filter usually values precision. |
| Why is accuracy misleading on imbalanced data? | If 99 percent of transactions are genuine, a model that always predicts "genuine" is 99 percent accurate but catches nothing. Use precision, recall and F1. |
| Why use a `Pipeline`? | It chains preprocessing and the model, so the same steps run in training and prediction, cross-validation is leak-free, and one object can be saved and served. |

Data leakage (Day 26) comes up often, because it produces models that look excellent in testing and then fail on real data.

---

## 12. A Systematic Debugging Method

Debugging by changing lines until the error disappears is slow and often introduces new bugs. A systematic method narrows down the cause with evidence at each step:

![Seven debugging steps: reproduce the bug, read the traceback, isolate it, form a hypothesis, test it and go back if it was wrong, fix it, and protect the fix with a test.](images/debug-method.svg)

| Step | Action |
|---|---|
| 1. Reproduce | Find an input that triggers the bug every time (Day 7). |
| 2. Read | Read the traceback from the last line upward: error type, message, then the line in **your** file. |
| 3. Isolate | Reduce the code to a minimal reproducible example: the smallest code that still fails. |
| 4. Hypothesise | State a specific cause: "I think `total` is missing the first mark." |
| 5. Test the hypothesis | Inspect the values with `print()`, an `assert`, or the debugger. |
| 6. Fix | Change only what the evidence points to. |
| 7. Protect | Add a test (Day 16) that fails with the bug and passes with the fix, so the bug can never return unnoticed. |

Step 7 is the step most often skipped. In an interview, stating that you would add a test for the failing case shows that you think about preventing the bug from returning, not only about the immediate fix.

---

## 13. Using the Debugger

Print debugging requires you to decide in advance what to print, and to remove the `print()` calls afterwards. A **debugger** is a tool that pauses a running program so you can inspect any variable and execute the code one line at a time. Python's standard debugger is **`pdb`**.

To start it, call the built-in function `breakpoint()` where you want the program to pause. That line becomes a **breakpoint**.

This function should return `80.0` for `[80, 90, 70]`, but it returns `53.333333333333336`. The bug is deliberate. Create `avg_bug.py`:

```python
def average(marks):
    total = 0
    for i in range(1, len(marks)):
        breakpoint()
        total += marks[i]
    return total / len(marks)


print(average([80, 90, 70]))
```

Run it with `python avg_bug.py`. The program pauses and shows the `(Pdb)` prompt. Type the commands after each `(Pdb)` prompt (the first line shows the full path to your file):

```
> c:\...\my-code\avg_bug.py(4)average()
-> breakpoint()
(Pdb) p i
1
(Pdb) p total
0
(Pdb) p marks[i]
90
(Pdb) ll
  1     def average(marks):
  2         total = 0
  3         for i in range(1, len(marks)):
  4  ->         breakpoint()
  5             total += marks[i]
  6         return total / len(marks)
(Pdb) q
Quitting pdb will kill the process. Quit anyway? [y/n] y
```

The first pass already shows the bug: `i` is `1`, so the first value used is `90`, and `80` at index 0 is never added. The loop has an **off-by-one error**: it starts one place too late. The fix is `range(len(marks))`, or better, `for mark in marks:`, which cannot be off by one.

When you type `q`, pdb asks you to confirm. Type `y` to stop the program. (Older Python versions skip this question and may print a traceback ending in `bdb.BdbQuit`. This is expected.)

The essential `pdb` commands:

| Command | Meaning |
|---|---|
| `p expression` | print the value of any expression, such as `p total` or `p len(marks)` |
| `n` | next: run the current line and stop at the next line in this function |
| `s` | step: like `n`, but enter any function called on this line |
| `c` | continue: run until the next breakpoint |
| `l` / `ll` | list the code around the current line / the whole current function |
| `w` | where: show the call stack, which function called which |
| `q` | quit the debugger and stop the program (type `y` to confirm) |

Remove `breakpoint()` calls before committing code. Editors such as VS Code offer the same features with the mouse: click left of a line number to set a breakpoint, then press `F5` to start the debugger. The ideas (breakpoints, stepping, looking at variables) are the same.

---

## 14. Bugs That Appear Most Often

A small set of bugs accounts for a large share of the errors in interview code and in production code. Recognising them on sight saves debugging time.

| Bug | Symptom | Fix |
|---|---|---|
| Off-by-one in `range` or slicing | first or last item skipped, or `IndexError` | prefer `for item in items:`; check the start and stop values |
| Mutable default argument | data from an earlier call appears in a later call | default to `None`, create the list inside |
| `return` inside the loop | function returns after the first item | move `return` out of the loop (check indentation) |
| Missing `return` | the caller receives `None` | return the result explicitly |
| `x = x.append(...)` or `x = x.sort()` | `x` becomes `None` | these methods change the list in place and return `None`; call them without assignment |
| Comparing `input()` text with numbers | comparisons fail or raise `TypeError` | convert with `int()` or `float()` first (Day 2) |
| Shadowing a built-in name | `TypeError: 'list' object is not callable` | never name variables `list`, `dict`, `str`, `sum`, `max`, `input` |
| Changing a collection while iterating over it | skipped items or `RuntimeError` | iterate over a copy, or build a new collection |
| Comparing floats with `==` | `0.1 + 0.2 == 0.3` is `False` | `math.isclose(a, b)` or compare rounded values |
| Division by the length of an empty list | `ZeroDivisionError` | handle the empty case first |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `list = [3, 1, 2]` then `list(range(3))` | `TypeError: 'list' object is not callable` | the name `list` now refers to a list, hiding the built-in | rename the variable, such as `numbers` |
| `count += 1` inside a function, with `count` defined outside | `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value` | assignment makes `count` local to the function (Day 9) | pass the value in and return the new value |
| `sum(marks) / len(marks)` with `marks = []` | `ZeroDivisionError: division by zero` | an empty input was not handled | check `if not marks:` first |
| `items = items.append(5)` then `items.append(6)` | `AttributeError: 'NoneType' object has no attribute 'append'` | `append()` returns `None` | call `items.append(5)` without assignment |
| `print(nums[i + 1])` inside `for i in range(len(nums)):` | `IndexError: list index out of range` | off-by-one: the last `i + 1` is past the end | loop to `len(nums) - 1`, or use `zip(nums, nums[1:])` |
| `sorted([3, "10", 2])` | `TypeError: '<' not supported between instances of 'str' and 'int'` | mixed types cannot be ordered | convert all values to one type first |
| `scores.sort()[-1]` | `TypeError: 'NoneType' object is not subscriptable` | `sort()` returns `None` | `max(scores)`, or `sorted(scores)[-1]` |
| `del d[k]` inside `for k in d:` | `RuntimeError: dictionary changed size during iteration` | the dict changed while being iterated | `for k in list(d):` |
| `def f(n): return f(n - 1)` | `RecursionError: maximum recursion depth exceeded` | a recursive function with no stopping condition | add a base case, such as `if n == 0: return 0` |

---

## Summary

```python
# Problem-solving method
# 1 understand + clarifying questions  2 examples + edge cases  3 brute force
# 4 improve (which work repeats? which data structure removes it?)  5 code  6 test + Big O

# Big O: O(1) < O(log n) < O(n) < O(n log n) < O(n^2)
# x in list O(n) | x in set / key in dict O(1) | sorted() O(n log n) | nested loops O(n^2)

seen = {}                                   # hash map: remember what you have seen
for index, price in enumerate(prices):
    if budget - price in seen: ...
    seen[price] = index

from collections import Counter             # counting
Counter(items).most_common(3)

left, right = 0, len(text) - 1              # two pointers
while left < right: ...

window = sum(data[:k])                      # sliding window
for i in range(k, len(data)):
    window += data[i] - data[i - k]

stack = []                                  # stack: last in, first out
stack.append(item)                          # push on top
stack.pop()                                 # remove from top

def add_item(item, cart=None):              # never use a mutable default
    if cart is None:
        cart = []

a == b                                      # equal values
a is None                                   # same object; use is only with None
copy.deepcopy(nested)                       # fully independent copy

breakpoint()                                # pause in pdb: p, n, s, c, ll, w, q
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the time complexity of this function, and why?

```python
def common_items(a, b):
    result = []
    for item in a:
        if item in b:          # b is a list
            result.append(item)
    return result
```

**2.** How would you make the function in Question 1 run in O(n) time?

**3.** What does this code print, and why?

```python
def log_event(event, history=[]):
    history.append(event)
    return len(history)

log_event("login")
print(log_event("logout"))
```

**4.** A function that should sum a list returns the wrong total, and you suspect the loop. Which `pdb` commands would you use to inspect the loop variable and the running total on each iteration?

**5.** A team scales all features with `StandardScaler` on the full dataset, then splits it into training and test sets. What is wrong?

<details>
<summary>Answers</summary>

1. O(n x m), or O(n^2) when both lists have similar length. The loop runs once per item of `a`, and `item in b` scans the list `b` each time.
2. Convert `b` to a set once before the loop: `b_set = set(b)`. Each membership test is then O(1), so the whole function is O(n + m).
3. `2`. The default list is created once and shared between calls, so it already contains `"login"` when `"logout"` is added.
4. Put `breakpoint()` inside the loop, then at each pause use `p` to print the variables (`p item`, `p total`) and `c` to continue to the next iteration. `n` steps one line at a time; `q` quits.
5. Data leakage. The scaler learned the mean and standard deviation from the test rows too, so test information reached training and the test score is too optimistic. Split first, then fit the scaler on the training set only, ideally inside a `Pipeline`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
