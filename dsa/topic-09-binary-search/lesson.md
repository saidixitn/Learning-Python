# Topic 9: Binary Search

Binary search is an algorithm for finding a value in sorted data. It compares the target with the middle element of the remaining range and discards the half that cannot contain the target. A sorted list of `n` items therefore needs O(log n) comparisons, where a linear scan needs O(n).

The same technique solves more than lookups. It finds boundaries (the first and last order on a given date), insertion points, the minimum of a rotated list, and the smallest parameter that satisfies a condition, such as the lowest truck capacity that meets a delivery deadline. The loop is short but prone to off-by-one errors, so this topic traces it step by step and gives two templates that avoid them.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why binary search requires sorted data, and what happens when that requirement is not met
- Write the classic loop with `low`, `high` and `mid`, and trace it by hand
- Explain why binary search takes O(log n) time in the worst case and O(1) extra space
- Avoid off-by-one errors by following one of two templates
- Find the first and last position of a value with lower bound and upper bound
- Use `bisect_left`, `bisect_right` and `insort` from the `bisect` module
- Search a rotated sorted list and find a peak element in O(log n)
- Apply binary search on the answer, for example to find the smallest truck capacity that meets a deadline
- Search a 2-D sorted matrix with two different methods
- Compare recursive and iterative binary search in time and space

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Binary search** | An algorithm that finds a target in sorted data by comparing it with the middle element and discarding the half that cannot contain it | `binary_search(prices, 45)` |
| **Search space** | The range of positions or values that can still contain the answer | indexes `low` to `high` |
| **low, high** | The two ends of the search space | `low = 0`, `high = len(items) - 1` |
| **mid** | The position between `low` and `high` that is compared next | `(low + high) // 2` |
| **Precondition** | A condition that must hold before an algorithm is guaranteed to work | the list is sorted |
| **Invariant** | A condition that holds before and after every iteration of a loop | "if the target is present, it is between `low` and `high`" |
| **Off-by-one error** | A bug where an index or bound is one too large or one too small | `mid` instead of `mid - 1` |
| **Lower bound** | The first position whose value is greater than or equal to the target | `bisect_left` |
| **Upper bound** | The first position whose value is strictly greater than the target | `bisect_right` |
| **Insertion point** | The position where a value would go to keep the list sorted | `bisect.insort` uses it |
| **Rotated sorted list** | A sorted list split at one position, with the two parts swapped | `[40, 50, 10, 20, 30]` |
| **Peak** | An element greater than its neighbours | `7` in `[1, 3, 7, 4]` |
| **Monotonic** | Changing in one direction only: never decreasing, or never increasing | "is capacity enough?" gives no, no, no, yes, yes |
| **Binary search on the answer** | Binary search over the range of possible answers rather than over a list | the smallest truck capacity that meets a deadline |
| **Feasibility check** | A function that reports whether one candidate answer satisfies the constraints | `days_needed(weights, capacity) <= days` |
| **Staircase search** | A search of a row- and column-sorted grid that starts at a corner and removes one row or column per step | start at the top-right corner |

Terms used from earlier days and topics: integer division `//` (Day 2); `while` loops (Day 4); O(log n) and halving (Topic 1, Section 7); recursion and the call stack (Topic 7); sorting and its cost (Topic 8).

## Recall

1. What is the time complexity of sorting a list of `n` items with `sorted()`?
2. How many times can you halve 1,000,000 before you reach 1?
3. Why does a recursive function use memory even if it creates no lists?

<details>
<summary>Answers</summary>

1. O(n log n) (Topic 8).
2. About 20, because `2^20` is about one million (Topic 1).
3. Every call that has not finished keeps a frame on the call stack, so a recursion `d` calls deep uses O(d) memory (Topic 7).

</details>

---

## 1. What Binary Search Is

![Binary search for 73 in the integers 1 to 100. Compare 50: 73 is larger, so low becomes 51. Compare 75: smaller, high becomes 74. Compare 62: larger, low becomes 63. Compare 68: larger, low becomes 69. Compare 71: larger, low becomes 72. Compare 73: found. The range shrinks from 100 candidates to 50, 24, 12, 6 and 3, so 6 comparisons were needed.](images/guess-number.svg)

**Binary search** finds a target in a sorted range by comparing it with the middle element, then continuing in the half that can still contain it. Every comparison removes at least half of the remaining candidates, so a range of `n` values needs at most `floor(log2(n)) + 1` comparisons.

The standard example is a number-guessing game. One side picks an integer from 1 to 100; the other guesses, and each answer is "higher", "lower" or "correct". Guessing the midpoint of the remaining range every time is binary search over the integers 1 to 100.

```python
def guess_number(secret, low=1, high=100):
    guesses = 0
    while low <= high:
        guess = (low + high) // 2
        guesses += 1
        if guess == secret:
            print(f"guess {guess}: correct")
            return guesses
        if guess < secret:
            print(f"guess {guess}: higher")
            low = guess + 1
        else:
            print(f"guess {guess}: lower")
            high = guess - 1

print(guess_number(73), "guesses")
```

Output:

```
guess 50: higher
guess 75: lower
guess 62: higher
guess 68: higher
guess 71: higher
guess 73: correct
6 guesses
```

The number of candidates goes 100, 50, 24, 12, 6, 3. Seven guesses are always enough for 100 values, because `2^7 = 128` is at least 100. A linear scan from 1 upwards would need up to 100.

### Searching sorted strings

Binary search needs only an ordering and a comparison, so it works on any type Python can compare, not only numbers. Strings compare lexicographically, character by character by Unicode code point, so a sorted list of names can be searched with the same loop.

![Binary search for Jaipur in the sorted list Agra, Bhopal, Chennai, Delhi, Goa, Jaipur, Kochi, Mumbai, Pune. Step 1: low 0, high 8, mid 4 is Goa, which sorts before Jaipur, so low becomes 5. Step 2: low 5, high 8, mid 6 is Kochi, which sorts after Jaipur, so high becomes 5. Step 3: low and high are 5, mid 5 is Jaipur: found after 3 comparisons.](images/dictionary-search.svg)

```python
cities = ["Agra", "Bhopal", "Chennai", "Delhi", "Goa", "Jaipur", "Kochi", "Mumbai", "Pune"]
target = "Jaipur"
low, high = 0, len(cities) - 1
while low <= high:
    mid = (low + high) // 2
    print(mid, cities[mid])
    if cities[mid] == target:
        break
    if cities[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
```

Output:

```
4 Goa
6 Kochi
5 Jaipur
```

Every binary search depends on two properties:

- The data is **in order** under the comparison you use: numbers ascending, strings in lexicographic order.
- One comparison with the middle element tells you **which side** the target is on.

Lexicographic order is case-sensitive: every uppercase letter sorts before every lowercase one, so `"Zebra" < "apple"` is `True`. If the data mixes case, sort and search with the same normalisation, for example `str.lower`.

---

## 2. The Classic Loop

The classic loop searches a sorted list with two positions, `low` and `high`, and maintains one **invariant**: a condition that holds at the start of every iteration. Here the invariant is "if the target is in the list, its index is between `low` and `high`". Each iteration compares the target with `items[mid]`:

![The three cases of the classic loop. Compare items[mid] with the target. If they are equal, return mid. If items[mid] is smaller, the left half including mid cannot contain the target and low moves to mid plus 1. If it is larger, the right half including mid is discarded and high moves to mid minus 1.](images/three-cases.svg)

- If `items[mid]` equals the target, return `mid`.
- If `items[mid]` is smaller, the target can only be to the right, so set `low = mid + 1`.
- If `items[mid]` is larger, the target can only be to the left, so set `high = mid - 1`.

When `low` becomes greater than `high`, the search space is empty and the target is not in the list.

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1                # the target is to the right
        else:
            high = mid - 1               # the target is to the left
    return -1

prices = [3, 8, 12, 17, 23, 31, 38, 45, 52]
print(binary_search(prices, 45))
print(binary_search(prices, 20))
```

Output:

```
7
-1
```

The best case is O(1), when the first `mid` is the target. The worst and average cases are O(log n). The loop stores three integers, so the extra space is O(1).

### Tracing low, high and mid

Printing `low`, `high` and `mid` on each iteration is the most reliable way to understand the loop and to debug a variant of it. Here is the search for 45.

![Searching for 45 in 3, 8, 12, 17, 23, 31, 38, 45, 52. Step 1: low 0, high 8, mid 4 holds 23, smaller than 45, so low moves right. Step 2: low 5, high 8, mid 6 holds 38, still smaller, so low moves right again. Step 3: low 7, high 8, mid 7 holds 45: found. Grey cells are outside the search space.](images/trace-found.svg)

```python
def binary_search_trace(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        print(f"low={low} high={high} mid={mid} items[mid]={items[mid]}")
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    print(f"low={low} high={high}: low passed high, stop")
    return -1

print(binary_search_trace(prices, 45))
```

Output:

```
low=0 high=8 mid=4 items[mid]=23
low=5 high=8 mid=6 items[mid]=38
low=7 high=8 mid=7 items[mid]=45
7
```

### When the target is missing

When the target is absent, the search space shrinks until `low` is one greater than `high`. At that point `low` is the position where the target would be inserted to keep the list sorted. Section 8 relies on this property.

![Searching for 20, which is not in the list. mid 4 holds 23, too large, so high moves left. mid 1 holds 8, too small, so low moves right. mid 2 holds 12, low moves right. mid 3 holds 17, low moves right. Now low is 4 and high is 3: the search space is empty and the function returns minus 1. low, 4, is the index where 20 would be inserted.](images/trace-missing.svg)

```python
print(binary_search_trace(prices, 20))
```

Output:

```
low=0 high=8 mid=4 items[mid]=23
low=0 high=3 mid=1 items[mid]=8
low=2 high=3 mid=2 items[mid]=12
low=3 high=3 mid=3 items[mid]=17
low=4 high=3: low passed high, stop
-1
```

`low` ends at 4, and 20 belongs at index 4, between 17 and 23.

---

## 3. The Precondition: Sorted Data

A **precondition** is a condition that must hold before an algorithm is guaranteed to produce a correct result. For binary search, the precondition is that the data is sorted. The step "the middle is too small, so the target is to the right" is valid only when every element to the right is larger. On unsorted data the loop can discard the half that contains the target.

![Top: binary search for 12 on the unsorted list 31, 8, 52, 17, 3, 45, 23, 12, 38 compares 3, then 23, then 45, and reports not found, although 12 is at index 7: the comparison with 23 discarded it. Bottom: on the sorted list it compares 23, then 8, then 12 and finds it at index 2.](images/needs-sorted.svg)

```python
shuffled = [31, 8, 52, 17, 3, 45, 23, 12, 38]
print(binary_search(shuffled, 12))           # 12 is at index 7
print(binary_search(sorted(shuffled), 12))
```

Output:

```
-1
2
```

The first search compared 3, moved right, then compared 23, concluded that 12 must be to the left, and discarded index 7, where 12 actually is. No exception was raised; the result was wrong. This makes the bug hard to detect, so check where your data comes from. Rows from a CSV file or an API response are usually unsorted unless the source guarantees an order, for example an SQL query with `ORDER BY`.

Sorting only to search once is not worth it. Sorting costs O(n log n), while a linear scan finds one item in O(n). Sorting pays off when you search **many times**: sort once in O(n log n), then answer each search in O(log n).

---

## 4. Why It Is O(log n)

Each iteration halves the search space: `n` candidates, then about `n / 2`, `n / 4`, `n / 8`, down to 1. The number of iterations is the number of times `n` can be halved before reaching 1, which is `log2(n)`. More precisely, the classic loop makes at most `floor(log2(n)) + 1` comparisons.

![Left: halving one million items gives 500,000, 250,000, 125,000, 62,500 and so on, reaching 1 item after 20 halvings. Right: the worst-case number of comparisons is 7 for 100 items, 10 for 1,000, 20 for a million and 30 for a billion.](images/log-steps.svg)

| Items | Worst-case comparisons |
|---|---|
| 100 | 7 |
| 1,000 | 10 |
| 1,000,000 | 20 |
| 1,000,000,000 | 30 |

Doubling `n` adds one comparison. This growth rate is why database indexes, which use the same principle in a B-tree, can locate one row among billions with a handful of page reads.

A `range` object supports O(1) indexing without building a list, so the worst case can be measured for very large `n`:

```python
import math

def count_steps(items, target):
    low, high, steps = 0, len(items) - 1, 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if items[mid] == target:
            return steps
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return steps

for n in (100, 1_000, 1_000_000, 1_000_000_000):
    worst = count_steps(range(n), n)         # n is not in range(n): the worst case
    print(f"{n:>13,} items: {worst} steps, log2 = {math.log2(n):.1f}")
```

Output:

```
          100 items: 7 steps, log2 = 6.6
        1,000 items: 10 steps, log2 = 10.0
    1,000,000 items: 20 steps, log2 = 19.9
1,000,000,000 items: 30 steps, log2 = 29.9
```

Space is O(1): the loop keeps three integers regardless of the size of the list.

---

## 5. Off-by-One Traps

Most binary search bugs come from three places: the loop condition, the `+ 1` or `- 1` when a bound moves, and the initial value of `high`. The reliable approach is to learn **two templates** and never combine lines from both.

![Template A for an exact match: high starts at len minus 1 and points at the last candidate, so the loop runs while low is less than or equal to high. Template B for a boundary: high starts at len, one past the end, so the loop runs while low is less than high and stops when they are equal.](images/two-templates.svg)

| | Template A: find an exact match | Template B: find a boundary |
|---|---|---|
| Start | `low, high = 0, len(items) - 1` | `low, high = 0, len(items)` |
| Loop | `while low <= high:` | `while low < high:` |
| Go right | `low = mid + 1` | `low = mid + 1` |
| Go left | `high = mid - 1` | `high = mid` |
| Ends with | `low == high + 1`; return -1 | `low == high`; that is the answer |
| Use it for | "is the target in the list, and where?" | "first position where a condition becomes true" |

In Template A, `high` points **at** the last candidate. The search space includes both ends, so the loop must still run when one candidate is left (`low == high`).

In Template B, `high` points **one past** the last candidate. The loop stops when `low == high`, and that position is the answer. Setting `high = mid` keeps `mid` in the search space as a possible answer.

### Two classic bugs

Combining lines from the two templates produces the two most common bugs.

![Bug 1: with the list [5], low and high are both 0. The condition low less than high is false, so the loop never runs, 5 is never compared and the result is minus 1. Bug 2: with [1, 2] and target 2, mid is 0, and low = mid sets low to 0 again, so the loop repeats forever.](images/binary-search-bugs.svg)

```python
def search_bug1(items, target):              # WRONG: Template A with "<" instead of "<="
    low, high = 0, len(items) - 1
    while low < high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(search_bug1([5], 5))                   # never checks the only item
print(search_bug1([10, 20, 30], 30))         # stops when low == high == 2
```

Output:

```
-1
-1
```

```python
def search_bug2(items, target, max_steps=10):    # WRONG: moves low to mid, not mid + 1
    low, high = 0, len(items) - 1
    steps = 0
    while low < high and steps < max_steps:      # the guard stops the infinite loop
        steps += 1
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid                            # bug: mid was already checked
        else:
            high = mid
    return low, high, steps

print(search_bug2([1, 2], 2))
```

Output:

```
(0, 1, 10)
```

With two candidates, `mid` always equals `low`, so `low = mid` changes nothing and the loop never terminates. Without the `max_steps` guard the program would hang. Following one template exactly prevents both bugs.

Rules to apply to every binary search you write:

- After comparing `mid`, either return it or move a bound **past** it. When moving `low`, that always means `mid + 1`.
- Test on an empty list, a one-item list, the target at index 0, the target at the last index, and a missing target smaller and larger than every element.
- In Python, `(low + high) // 2` is safe because integers have arbitrary precision. In Java or C++, `low + high` can overflow a fixed-size integer, so code in those languages uses `low + (high - low) / 2`.

---

## 6. First and Last Position of a Target

When a value occurs several times, the classic loop returns the index of **one** of its copies, not necessarily the first. Range queries need the boundaries: the **lower bound** is the first index with `items[i] >= target`, and the **upper bound** is the first index with `items[i] > target`.

![The sorted list 5, 7, 7, 8, 8, 8, 10 with three copies of 8 at indexes 3, 4 and 5. The lower bound, bisect_left, is 3: the first element that is at least 8. The upper bound, bisect_right, is 6: the first element greater than 8. The last 8 is at 6 minus 1, which is 5, and the count is 6 minus 3, which is 3.](images/lower-upper-bound.svg)

A typical use is a log of orders sorted by date. To list all orders from 8 March, find the lower bound and the upper bound of that date; every order between them belongs to the day.

Both bounds are "first position where a condition becomes true", so both use Template B:

- **Lower bound**: the first copy of the target, if the target exists.
- **Upper bound**: one past the last copy; the last copy is at `upper_bound - 1`.

```python
def lower_bound(items, target):              # first index with items[i] >= target
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid                       # mid might be the first: keep it
    return low

def upper_bound(items, target):              # first index with items[i] > target
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low

def first_and_last(items, target):
    first = lower_bound(items, target)
    if first == len(items) or items[first] != target:
        return [-1, -1]
    return [first, upper_bound(items, target) - 1]

days = [5, 7, 7, 8, 8, 8, 10]
print(lower_bound(days, 8), upper_bound(days, 8))
print(first_and_last(days, 8))
print(first_and_last(days, 6))
print("count of 8:", upper_bound(days, 8) - lower_bound(days, 8))
```

Output:

```
3 6
[3, 5]
[-1, -1]
count of 8: 3
```

The two functions differ only in `<` versus `<=`. Each runs in O(log n) time and O(1) space, so counting the copies of a value in a sorted list costs O(log n), independent of how many copies there are.

### Lower bound step by step

On a match, lower bound does not stop. It sets `high = mid`, which keeps `mid` as a candidate, and continues searching to the left for an earlier copy.

![Template B finding the first 8 in 5, 7, 7, 8, 8, 8, 10. high starts at 7, one past the end. Step 1: mid 3 holds 8, which is not less than 8, so high moves to 3 and mid stays a candidate. Step 2: mid 1 holds 7, less than 8, so low moves to 2. Step 3: mid 2 holds 7, so low moves to 3. Now low equals high equals 3, the answer.](images/lower-bound-steps.svg)

```python
def lower_bound_trace(items, target):
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        side = "go right" if items[mid] < target else "keep mid, go left"
        print(f"low={low} high={high} mid={mid} items[mid]={items[mid]}: {side}")
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    print(f"low == high == {low}")
    return low

lower_bound_trace(days, 8)
```

Output:

```
low=0 high=7 mid=3 items[mid]=8: keep mid, go left
low=0 high=3 mid=1 items[mid]=7: go right
low=2 high=3 mid=2 items[mid]=7: go right
low == high == 3
```

---

## 7. The bisect Module

The standard library module `bisect` implements lower bound and upper bound in C. In production code, use it rather than writing the loop yourself: it is faster and already tested.

![Exam scores from 0 to 100 split into grade bands by the cutoffs 60, 70, 80 and 90: F below 60, then D, C, B, and A from 90. bisect_right on the cutoffs returns the number of cutoffs less than or equal to the score. For 75 that is 2, so letters[2] gives C. 33 gives F, 60 gives D and 95 gives A.](images/grade-bands.svg)

| Function | Returns or does | Same as |
|---|---|---|
| `bisect.bisect_left(items, value)` | first index with `items[i] >= value` | lower bound |
| `bisect.bisect_right(items, value)` | first index with `items[i] > value` | upper bound |
| `bisect.bisect(items, value)` | same as `bisect_right` | upper bound |
| `bisect.insort(items, value)` | inserts `value` and keeps `items` sorted | `items.insert(bisect_right(items, value), value)` |

```python
import bisect

print(bisect.bisect_left(days, 8), bisect.bisect_right(days, 8))
print(bisect.bisect_left(days, 9), bisect.bisect_right(days, 9))   # 9 is missing: both give where it would go
```

Output:

```
3 6
6 6
```

A common use is mapping a number to a band, such as a score to a grade. The cutoffs are sorted, and `bisect_right` returns how many cutoffs are less than or equal to the score:

```python
def grade(score, cutoffs=(60, 70, 80, 90), letters="FDCBA"):
    return letters[bisect.bisect_right(cutoffs, score)]

print([grade(score) for score in (33, 60, 75, 89, 90, 100)])
```

Output:

```
['F', 'D', 'C', 'B', 'A', 'A']
```

The same pattern handles tax brackets, shipping price bands and age groups, and it replaces a chain of `if`/`elif` comparisons with one O(log k) lookup over `k` cutoffs.

`insort` keeps a list sorted as new values arrive, for example a leaderboard:

```python
leaderboard = [120, 340, 560]
for new_score in (400, 90, 560):
    bisect.insort(leaderboard, new_score)
print(leaderboard)
```

Output:

```
[90, 120, 340, 400, 560, 560]
```

`insort` finds the position in O(log n), but inserting into a list shifts the later elements, which costs O(n). Inserting `n` values one at a time is therefore O(n^2) in the worst case. To add many values, append them all and sort once, or use a heap if you only need the smallest element (Topic 11).

Since Python 3.10, every `bisect` function also accepts `key=`, like `sorted()`. The list must already be sorted by that key.

```python
events = [(900, "standup"), (1130, "review"), (1400, "lunch talk"), (1600, "retro")]
index = bisect.bisect_left(events, 1200, key=lambda event: event[0])
print("next event after 12:00:", events[index][1])
```

Output:

```
next event after 12:00: lunch talk
```

---

## 8. Search Insert Position

![Booking slots at 9, 11, 13 and 16 o'clock. A new 14 o'clock booking goes at index 3, between 13 and 16, which is the lower bound of 14. A booking at 8 would go at index 0 and one at 17 at index 4, the end.](images/insert-position.svg)

**Problem.** Given a sorted list of distinct numbers and a target, return the index of the target if it is present, or otherwise the index where it would be inserted to keep the list sorted.

A booking system that keeps appointments sorted by start time faces this problem whenever a new booking arrives, for example at 14:00.

The answer is the lower bound. If the target exists, the lower bound is its index. If it does not, the lower bound is the index of the first larger element, which is exactly where the target belongs.

```python
def search_insert(nums, target):
    low, high = 0, len(nums)
    while low < high:
        mid = (low + high) // 2
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low

slots = [9, 11, 13, 16]
for hour in (13, 14, 8, 17):
    print(hour, "->", search_insert(slots, hour))
```

Output:

```
13 -> 2
14 -> 3
8 -> 0
17 -> 4
```

Time O(log n), space O(1). A target smaller than every element gives 0, and a target larger than every element gives `len(nums)`. In Python, `bisect.bisect_left(nums, target)` returns the same result.

---

## 9. Search in a Rotated Sorted Array

A **rotated sorted list** is a sorted list split at one position, with the two parts swapped. `[10, 20, 30, 40, 50, 60, 70]` rotated at 40 becomes `[40, 50, 60, 70, 10, 20, 30]`. Each part is sorted, but the list as a whole is not, so the classic loop cannot be used directly.

![The night bus departure hours 18, 20, 22, 23, 1, 3, 5 drawn as bar heights: two ascending runs with a drop after 23. Searching for 3: mid is index 3, value 23. The left half 18 to 23 is sorted and 3 is not in its range, so the search continues to the right. In the range 1, 3, 5, mid is index 5, value 3: found.](images/rotated-search.svg)

Rotated lists appear when sorted data starts from an arbitrary point. A night bus timetable listed from the current hour is one: from 18:00 the departures are 18, 20, 22, 23, then after midnight 1, 3, 5. Circular buffers and log files that wrap around have the same shape.

The property that makes an O(log n) search possible: when you split the range at `mid`, **at least one of the two halves is fully sorted**.

1. Identify the sorted half by comparing `nums[low]` with `nums[mid]`.
2. Check whether the target lies within the value range of the sorted half. Because that half is sorted, a range check is reliable.
3. If it does, search that half. Otherwise, search the other half.

```python
def search_rotated(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[low] <= nums[mid]:               # the left half is sorted
            if nums[low] <= target < nums[mid]:
                high = mid - 1                   # target is inside the left half
            else:
                low = mid + 1
        else:                                    # the right half is sorted
            if nums[mid] < target <= nums[high]:
                low = mid + 1                    # target is inside the right half
            else:
                high = mid - 1
    return -1

buses = [18, 20, 22, 23, 1, 3, 5]
print(search_rotated(buses, 3))
print(search_rotated(buses, 22))
print(search_rotated(buses, 4))
```

Output:

```
5
2
-1
```

### Finding the rotation point

A related problem asks for the index of the smallest element, which is where the rotation happened. Compare `nums[mid]` with the **last** element of the range. If `nums[mid] > nums[high]`, the drop lies to the right of `mid`. Otherwise the smallest element is at `mid` or to its left.

![Finding the smallest departure hour in 18, 20, 22, 23, 1, 3, 5 by comparing mid with the last element of the range. mid 3 holds 23, greater than 5, so the drop is to the right: low becomes 4. mid 5 holds 3, not greater than 5, so high becomes 5. mid 4 holds 1, not greater than 3, so high becomes 4. low equals high equals 4: the smallest element is 1.](images/rotation-point.svg)

```python
def find_min_index(nums):
    low, high = 0, len(nums) - 1
    while low < high:
        mid = (low + high) // 2
        if nums[mid] > nums[high]:
            low = mid + 1                        # the drop is to the right
        else:
            high = mid                           # mid could be the smallest
    return low

print(find_min_index(buses), buses[find_min_index(buses)])
print(find_min_index([10, 20, 30]))              # not rotated at all
```

Output:

```
4 1
0
```

Both functions run in O(log n) time and O(1) space, assuming all values are distinct. With duplicates, such as `[2, 2, 2, 0, 2]`, `nums[low] == nums[mid] == nums[high]` gives no information about which half is sorted, and the worst case degrades to O(n).

---

## 10. Find a Peak Element

A **peak** is an element strictly greater than its neighbours. The first and last elements can be peaks too, because positions outside the list are treated as lower than every element. The task is to return the index of **any** peak in O(log n), even though the list is not sorted.

![The readings 1, 3, 7, 4, 2, 6, 5 drawn as a line with two peaks, 7 and 6. Step 1: mid 3 holds 4 and the next reading is 2, a decrease, so high becomes 3. Step 2: mid 1 holds 3 and the next is 7, an increase, so low becomes 2. Step 3: mid 2 holds 7 and the next is 4, a decrease, so high becomes 2 and equals low: the peak is at index 2.](images/find-peak.svg)

Finding a local maximum is common in signal processing, for example in a series of sensor readings or hourly server load. The search compares `readings[mid]` with `readings[mid + 1]`. If the next value is larger, the values rise to the right; since the list ends after a finite number of elements, a peak must exist in that direction. If the next value is smaller, `mid` itself or some element to its left is a peak.

```python
def find_peak(readings):
    low, high = 0, len(readings) - 1
    while low < high:
        mid = (low + high) // 2
        if readings[mid] < readings[mid + 1]:
            low = mid + 1                        # rising to the right: a peak is there
        else:
            high = mid                           # falling: a peak is at mid or left
    return low

readings = [1, 3, 7, 4, 2, 6, 5]
peak_index = find_peak(readings)
print(peak_index, readings[peak_index])
print(find_peak([1, 2, 3, 4]))                   # always rising: the last item
print(find_peak([9]))
```

Output:

```
2 7
3
0
```

This list has two peaks, 7 and 6; the function returns whichever its comparisons lead to, here 7. The general lesson: **binary search does not require sorted data. It requires a rule that tells you, from one comparison, which half is guaranteed to contain an answer.**

---

## 11. Square Root by Binary Search

![Candidate roots 0 to 10 with their squares. r times r is at most 50 for r from 0 to 7, shown green with the answer 7 in yellow, and greater than 50 from 8, shown red. Binary search on the range 0 to 50 compares mid values 25, 12, 5, 8, 6 and 7, and returns 7, the last candidate whose square is at most 50.](images/sqrt-tiles.svg)

**Problem.** Return the integer square root of a non-negative integer `n`: the largest integer `root` with `root * root <= n`. Do not use `math.sqrt` or `** 0.5`.

The answer lies between 0 and `n`. Because `root * root` grows as `root` grows, the condition `root * root <= n` is monotonic: it is true for every candidate up to the answer and false for every candidate after it. Binary search finds the last candidate for which it is true.

```python
def int_sqrt(n):
    low, high = 0, n
    answer = 0
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= n:
            answer = mid                         # mid works; try bigger
            low = mid + 1
        else:
            high = mid - 1                       # too big
    return answer

print(int_sqrt(50), int_sqrt(49), int_sqrt(0), int_sqrt(1))
print(int_sqrt(2_000_000_000))
```

Output:

```
7 7 0 1
44721
```

Time O(log n), about 31 iterations for two billion, and O(1) space. Working with integers avoids the rounding errors of floating-point `sqrt` on very large values. The standard library provides this function as `math.isqrt` (Python 3.8+); use it in real code:

```python
import math

print(math.isqrt(50), math.isqrt(2_000_000_000))
```

Output:

```
7 44721
```

For a real-valued answer, halve a floating-point interval for a fixed number of iterations instead of until `low > high`. Each iteration halves the interval, so 50 iterations shrink it by a factor of `2^50`, about `10^15`.

```python
def real_sqrt(number, rounds=50):
    low, high = 0.0, max(1.0, number)
    for _ in range(rounds):
        mid = (low + high) / 2
        if mid * mid <= number:
            low = mid
        else:
            high = mid
    return low

print(round(real_sqrt(2), 6), round(real_sqrt(50), 6))
```

Output:

```
1.414214 7.071068
```

---

## 12. Binary Search on the Answer

![The smallest truck capacity that delivers parcels weighing 1 to 10 within 5 days. Capacities 10 to 14 need more than 5 days and fail, shown red; 15 and above need 5 days or fewer, shown green. Binary search between 10 and 55 tries 32 yes, 21 yes, 15 yes, 12 no and 14 no, and returns 15, the first capacity that works.](images/truck-capacity.svg)

**Binary search on the answer** searches the range of possible answers, not a list, for the smallest (or largest) value that satisfies a condition. It applies whenever the condition is monotonic and checking one candidate is cheap.

**Problem.** A delivery company ships parcels in a fixed order. Each day one truck makes one trip and loads parcels in order until the next one would exceed its capacity. What is the smallest capacity that delivers all parcels within `days` days?

The answer lies between two bounds:

- At least the heaviest parcel, `max(weights)`; with less, that parcel never fits.
- At most the total weight, `sum(weights)`, which delivers everything in one day.

The condition "this capacity finishes in time" is **monotonic**: if capacity 15 works, every larger capacity works too. Over the candidate capacities the answers therefore read no, no, no, yes, yes, yes, and binary search finds the first yes.

### Checking one capacity

The first step is the **feasibility check**: a function that reports whether one candidate capacity meets the deadline. It loads parcels in order and starts a new day when the next parcel does not fit. It runs in O(n) for `n` parcels.

![Loading parcels 1 to 10 in order with capacity 15. Day 1 carries 1, 2, 3, 4 and 5, exactly 15. Day 2 carries 6 and 7, a load of 13, because adding 8 would exceed 15. Day 3 carries 8, day 4 carries 9 and day 5 carries 10. Five days in total, so capacity 15 meets a 5-day deadline.](images/truck-loading.svg)

```python
def days_needed(weights, capacity):
    days, load = 1, 0
    for weight in weights:
        if load + weight > capacity:             # this parcel does not fit today
            days += 1
            load = 0
        load += weight
    return days

parcels = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for capacity in (10, 12, 15, 20, 55):
    print(f"capacity {capacity}: days = {days_needed(parcels, capacity)}")
```

Output:

```
capacity 10: days = 7
capacity 12: days = 6
capacity 15: days = 5
capacity 20: days = 4
capacity 55: days = 1
```

A larger capacity never needs more days, which confirms the monotonic property. Template B then finds the first capacity that meets the deadline:

```python
def min_capacity(weights, days):
    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if days_needed(weights, mid) <= days:
            high = mid                           # mid works: try smaller
        else:
            low = mid + 1                        # mid fails: need more
    return low

print(min_capacity(parcels, 5))
print(min_capacity(parcels, 1))
print(min_capacity([3, 2, 2, 4, 1, 4], 3))
```

Output:

```
15
55
6
```

Time: O(n log S), where `S = sum(weights) - max(weights)` is the size of the answer range. Each of the O(log S) iterations runs the O(n) check. Space O(1). Trying every capacity in turn would cost O(n x S).

### The same pattern: pages per hour

**Problem.** A print shop has several piles of pages and `hours` hours. Each hour the printer works on one pile and prints up to `speed` pages from it; if the pile runs out early, the rest of that hour is unused. What is the lowest speed that finishes in time?

```python
import math

def hours_needed(piles, speed):
    return sum(math.ceil(pile / speed) for pile in piles)

def min_speed(piles, hours):
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if hours_needed(piles, mid) <= hours:
            high = mid
        else:
            low = mid + 1
    return low

print(min_speed([3, 6, 7, 11], 8))
print(min_speed([30, 11, 23, 4, 20], 5))
```

Output:

```
4
30
```

Recognising the pattern: the problem asks for the **smallest** (or largest) value that satisfies a condition, and checking a single value is straightforward. Then:

1. Write the feasibility check.
2. Confirm that it is monotonic.
3. Determine the lowest and highest possible answers.
4. Binary search between them.

The same structure appears in capacity planning, choosing the smallest batch size that fits in memory, and tuning a threshold against a metric that only moves in one direction.

---

## 13. Search a 2-D Sorted Matrix

A sorted matrix can be sorted in two different ways, and each needs its own search method.

![A fully sorted 3 by 4 matrix, rows 1 3 5 7, 10 11 16 20 and 23 30 34 60, read row by row as one sorted list of 12 items. Position 6 of the flat list is row 6 // 4 = 1 and column 6 % 4 = 2, which holds 16. Binary search on the flat list checks positions 5, 8 and 6.](images/matrix-as-list.svg)

**Shape 1: fully sorted.** Each row is sorted, and each row starts with a value greater than the last value of the previous row. Read row by row, the matrix is one sorted list, so it can be searched as one: index `i` of the flat list corresponds to row `i // cols` and column `i % cols`. This is the same row-major layout NumPy uses to store a 2-D array in memory.

```python
def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return None
    rows, cols = len(matrix), len(matrix[0])
    low, high = 0, rows * cols - 1
    while low <= high:
        mid = (low + high) // 2
        row, col = divmod(mid, cols)             # same as (mid // cols, mid % cols)
        value = matrix[row][col]
        if value == target:
            return (row, col)
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

grid = [[1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60]]
print(search_matrix(grid, 16))
print(search_matrix(grid, 13))
```

Output:

```
(1, 2)
None
```

Time O(log(rows x cols)), space O(1).

### Staircase search

![Staircase search for 5 in a 4 by 4 grid whose rows and columns are sorted. Start at the top-right, 11: too large, so the whole last column is discarded; move left to 7: too large, move left to 4: too small, so the rest of the top row is discarded; move down to 5: found. Red cells are discarded.](images/staircase-search.svg)

**Shape 2: rows and columns sorted.** Each row is sorted left to right and each column top to bottom, but a row may start with a value smaller than the end of the previous row. The flat-list method no longer applies. A delivery price table has this shape: prices increase to the right (heavier parcels) and downwards (longer distances).

Start at the **top-right** corner. Every value to its left in the same row is smaller, and every value below it in the same column is larger.

- If the current value is too large, every value below it is also too large: discard the column and move left.
- If it is too small, every value to its left is also too small: discard the row and move down.

Each step discards one full row or column.

```python
def staircase_search(matrix, target):
    if not matrix:
        return None
    row, col = 0, len(matrix[0]) - 1             # top-right corner
    while row < len(matrix) and col >= 0:
        value = matrix[row][col]
        if value == target:
            return (row, col)
        if value > target:
            col -= 1                             # too big: drop this column
        else:
            row += 1                             # too small: drop this row
    return None

prices_table = [[1, 4, 7, 11],
                [2, 5, 8, 12],
                [3, 6, 9, 16],
                [10, 13, 14, 17]]
print(staircase_search(prices_table, 5))
print(staircase_search(prices_table, 15))
```

Output:

```
(1, 1)
None
```

Time O(rows + cols), space O(1). Staircase search does not halve the search space, but it relies on the same principle: one comparison rules out many candidates at once.

---

## 14. Recursive vs Iterative

Binary search can also be written recursively: the function calls itself on the half that can contain the target, and an empty range is the base case.

![Left: the recursive search for 45 holds three frames on the call stack at once, search(0, 8), search(5, 8) and search(7, 8), so it uses O(log n) space. Right: the iterative version keeps three variables, low, high and mid, and updates them in place, so it uses O(1) space.](images/recursive-vs-loop.svg)

```python
def binary_search_rec(items, target, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low > high:                               # base case: empty range
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search_rec(items, target, mid + 1, high)
    return binary_search_rec(items, target, low, mid - 1)

print(binary_search_rec(prices, 45), binary_search_rec(prices, 20))
```

Output:

```
7 -1
```

| | Iterative | Recursive |
|---|---|---|
| Time | O(log n) | O(log n) |
| Extra space | O(1) | O(log n) call stack frames |
| Risk | none | `RecursionError` only for ranges of about `2^1000` items, which never occur in practice |
| Use | the default choice | acceptable, but uses more memory and is slower in Python |

Pass `low` and `high`, not slices. `binary_search_rec(items[mid + 1:], target)` reads well, but each slice copies part of the list, which makes the search O(n) in time and space, and the returned index is relative to the slice rather than the original list.

---

## 15. Big O of Binary Search Operations

| Operation | Time | Space |
|---|---|---|
| Classic binary search (iterative) | O(1) best, O(log n) average and worst | O(1) |
| Classic binary search (recursive) | O(1) best, O(log n) average and worst | O(log n) |
| Lower bound, upper bound, `bisect_left`, `bisect_right` | O(log n) | O(1) |
| Count copies of a value in a sorted list | O(log n) | O(1) |
| `bisect.insort` | O(n): O(log n) to find + O(n) to shift | O(1) |
| Sort once, then answer `q` searches | O(n log n + q log n) | O(n) |
| Search a rotated sorted list (distinct values) | O(log n) | O(1) |
| Find a peak | O(log n) | O(1) |
| Integer square root of `n` | O(log n) | O(1) |
| Binary search on the answer | O(cost of check x log(range)) | space of the check |
| Fully sorted matrix | O(log(rows x cols)) | O(1) |
| Staircase search | O(rows + cols) | O(1) |

---

## 16. Binary Search in Real Software

Binary search is used wherever data is kept in sorted order, or a yes/no condition changes exactly once over an ordered range.

![git bisect on 16 commits, numbered 0 to 15. Commit 0 is known good and commit 15 is known bad. Test 1 checks commit 7: good. Test 2 checks commit 11: bad. Test 3 checks commit 9: good. Test 4 checks commit 10: good. So commit 11 is the first bad commit, found in 4 tests instead of 15.](images/git-bisect.svg)

| Feature | What is searched | How |
|---|---|---|
| `git bisect` | the commit that introduced a bug | mark a good and a bad commit; git checks out the middle one; you test it and mark it good or bad |
| Database indexes | a row by key among billions | a B-tree: a shallow, wide sorted tree searched level by level |
| Release rollouts | the first build that crashes, or the safe share of users | test the middle build or percentage, then halve the range |
| Autocomplete | words starting with "pro" in a sorted word list | `bisect_left` for the first match, then scan forward |
| Shipping and tax tables | the price band for a weight or an income | `bisect_right` on the band limits |
| Video players | the frame nearest to a seek position | binary search over sorted frame timestamps |
| pandas | positions in a sorted index or column | `Series.searchsorted`, which wraps NumPy's binary search |

`git bisect` is the application you are most likely to use directly. If a bug was introduced somewhere in the last 1,000 commits, testing each one could take 1,000 builds; `git bisect` identifies the commit in about 10.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `binary_search(unsorted, target)` | wrong answer, `-1` for an item that exists | the list is not sorted | sort first, or use a linear scan for a single search |
| `while low < high:` with `high = len(items) - 1` | misses the last candidate, `[5]` gives `-1` | the loop stops while one candidate is still unchecked | Template A uses `low <= high` |
| `low = mid` in a `while low < high:` loop | infinite loop with two items | `mid` equals `low`, so nothing changes | `low = mid + 1` |
| `high = len(items)` with `while low <= high:` | `IndexError: list index out of range` | `mid` can reach `len(items)` | Template A starts with `high = len(items) - 1` |
| `return binary_search(items[mid:], target)` | O(n) time, and the index is wrong | slicing copies and restarts indexes at 0 | pass `low` and `high` instead |
| `bisect.insort` in a loop over a large input | O(n^2) time | each insert shifts the later elements | append everything, then sort once |
| `i = bisect_left(items, value)` then `items[i] == value` | `IndexError` when `value` is larger than every element | `i` can be `len(items)` | check `i < len(items) and items[i] == value` |
| binary search on the answer with a check that is not monotonic | wrong answer | the yes/no pattern changes more than once | first confirm that "if a value works, every larger value works" |

---

## Summary

```python
# Precondition: sorted data, or a yes/no condition that changes only once.
# Each step halves the search space: O(log n) time, O(1) space.

import bisect

# Template A: exact match
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Template B: first position where a condition becomes true
def first_true(low, high, condition):    # high: one past the last candidate
    while low < high:
        mid = (low + high) // 2
        if condition(mid):
            high = mid
        else:
            low = mid + 1
    return low

# bisect.bisect_left(items, value)   first index with items[i] >= value (lower bound)
# bisect.bisect_right(items, value)  first index with items[i] > value (upper bound)
# bisect.insort(items, value)        sorted insert: O(log n) to find + O(n) to shift
# count of value = bisect_right(items, value) - bisect_left(items, value)

# Rotated list: one half is always sorted; check whether the target is inside it.
# Peak: if items[mid] < items[mid + 1], go right; otherwise high = mid.
# On the answer: low = smallest possible, high = largest; the check must be monotonic.
# Fully sorted matrix: row, col = divmod(mid, cols).
# Rows and columns sorted: staircase search from the top-right corner.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** List the values of `mid` checked when searching for 31 in `[3, 8, 12, 17, 23, 31, 38, 45, 52]` with the classic loop.

**2.** This code has a bug. What is wrong, and on which input does it fail?

```python
def find(items, target):
    low, high = 0, len(items) - 1
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid
        else:
            high = mid
    return low
```

**3.** What do `bisect.bisect_left([1, 2, 2, 2, 5], 2)` and `bisect.bisect_right([1, 2, 2, 2, 5], 2)` return, and how do you get the number of 2s from them?

**4.** You need the smallest truck capacity that delivers all parcels within a given number of days. What are the lowest and highest capacities worth trying, and why is binary search valid here?

**5.** Why does the recursive binary search use O(log n) space while the iterative version uses O(1)?

<details>
<summary>Answers</summary>

1. `mid = 4` (value 23, go right), then `mid = 6` (value 38, go left), then `mid = 5` (value 31, found). The indexes checked are 4, 6 and 5.
2. `low = mid` can loop forever. With `items = [1, 2]` and `target = 2`, `mid` is 0 and `items[0] < 2`, so `low` stays 0 and the loop never ends. Use `low = mid + 1`.
3. `1` and `4`. The number of 2s is `4 - 1 = 3`.
4. From `max(weights)`, because the heaviest parcel must fit, to `sum(weights)`, which delivers everything in one day. Binary search is valid because the check is monotonic: if a capacity works, every larger capacity works too.
5. Each recursive call waits for the call it makes, so up to about `log n` frames are on the call stack at once. The iterative version only updates three variables.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
