# Topic 9: Binary Search

Binary search finds an item in sorted data by throwing away half of what is left at every step. It is the idea behind the "higher or lower" guessing game and behind opening a paper dictionary near the right page instead of reading from "A". In interviews it is one of the most common patterns, and also one of the easiest to get subtly wrong: a single `<` instead of `<=` can loop forever or miss the answer. This topic draws the classic loop frame by frame, explains why it is O(log n), and gives you two templates that avoid off-by-one errors. Then it goes further: finding the first and last copy of a value, Python's `bisect` module, searching a rotated list, finding a peak, computing a square root, searching a 2-D grid, and the most powerful idea of all, binary search on the answer.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why binary search needs sorted data, and what goes wrong without it
- Write the classic loop with `low`, `high` and `mid`, and trace it by hand
- Explain why binary search takes O(log n) steps
- Avoid the common off-by-one traps with two clear templates
- Find the first and last position of a value with lower bound and upper bound
- Use `bisect_left`, `bisect_right` and `insort` from the `bisect` module
- Search a rotated sorted list and find a peak element in O(log n)
- Use binary search on the answer, such as the smallest truck that delivers all parcels in time
- Search a 2-D sorted matrix in two different ways
- Compare recursive and iterative binary search

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Binary search** | A search that halves the part of the data still to check at every step | finding a word in a dictionary |
| **Search space** | The range of positions or values where the answer can still be | indexes `low` to `high` |
| **low, high** | The two ends of the search space | `low = 0`, `high = len(items) - 1` |
| **mid** | The middle position, the one checked next | `(low + high) // 2` |
| **Precondition** | Something that must be true before an algorithm works | the list is sorted |
| **Invariant** | A fact that stays true on every loop step | "if the target is here, it is between `low` and `high`" |
| **Off-by-one error** | A bug where an index or a bound is one too big or one too small | `mid` instead of `mid - 1` |
| **Lower bound** | The first position whose value is greater than or equal to the target | `bisect_left` |
| **Upper bound** | The first position whose value is strictly greater than the target | `bisect_right` |
| **Insertion point** | The position where a value would go to keep the list sorted | `bisect.insort` uses it |
| **Rotated sorted list** | A sorted list cut in two with the pieces swapped | `[40, 50, 10, 20, 30]` |
| **Peak** | An item bigger than its neighbours | `7` in `[1, 3, 7, 4]` |
| **Monotonic** | Only ever going one way: never down, or never up | "enough capacity?" is no, no, no, yes, yes |
| **Binary search on the answer** | Searching a range of possible answers instead of a list | the smallest truck capacity that works |
| **Feasibility check** | A function that says whether one candidate answer works | `days_needed(weights, cap) <= d` |
| **Staircase search** | Searching a grid from a corner, removing one row or column per step | top-right corner of a sorted matrix |

Terms used from earlier days and topics: integer division `//` (Day 2); `while` loops (Day 4); O(log n) and halving (Topic 1, Section 7); recursion and the call stack (Topic 7); sorting and its cost (Topic 8).

## Recall

1. Sorting a list of `n` items with `sorted()` costs how much time?
2. How many times can you halve 1,000,000 before you reach 1?
3. Why does a recursive function use memory even if it creates no lists?

<details>
<summary>Answers</summary>

1. O(n log n) (Topic 8).
2. About 20, because `2^20` is about one million (Topic 1).
3. Every call that has not finished keeps a frame on the call stack, so a recursion `d` calls deep uses O(d) memory (Topic 7).

</details>

---

## 1. The Guessing Game

A friend picks a number between 1 and 100. You guess, and they say "higher", "lower" or "correct". The worst strategy is to guess 1, 2, 3 and so on: up to 100 guesses. The best strategy is to guess the middle, 50. Whatever the answer, half the numbers are now ruled out. Guess the middle of what is left, again and again. You never need more than 7 guesses.

![Guessing a secret number between 1 and 100. Guess 50: higher, so the range becomes 51 to 100. Guess 75: lower, 51 to 74. Guess 62: higher, 63 to 74. Guess 68: higher, 69 to 74. Guess 71: higher, 72 to 74. Guess 73: correct. Each answer halves the range, so 6 guesses were enough.](images/guess-number.svg)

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

Each answer cuts the range of possible numbers roughly in half: 100, 50, 24, 12, 6, 3. That halving is the whole idea of binary search.

### Finding a word in a dictionary

A paper dictionary works the same way. To find "pear", you open it near the middle and land on "M". "Pear" comes later, so you never look at the pages before "M" again. You open the back half in its middle, land on "T", and now know the word is between "M" and "T". The next open, in the middle of "N" to "S", lands on "P". Three opens instead of turning sixteen letters of pages.

![Finding the word pear in a dictionary, drawn as 26 letter tabs. The first open lands on M; pear is later, so A to M is ruled out. The next open, in the middle of N to Z, lands on T; pear is earlier, so T to Z is ruled out. The third open, in the middle of N to S, lands on P: found in 3 opens.](images/dictionary-search.svg)

The guessing game and the dictionary share two things, and binary search needs both:

- The data is **in order**: numbers from small to big, words from A to Z.
- One look tells you **which side** the answer is on: "higher", "lower", "later in the alphabet".

---

## 2. The Classic Loop

Binary search on a sorted list keeps two positions, `low` and `high`. The target, if it is in the list at all, is always somewhere between them. That fact is the loop's **invariant**: something that stays true on every step. Each step looks at the middle position `mid`:

![The three cases of the classic loop. Look at items[mid]. If it equals the target, return mid. If it is smaller than the target, the whole left half including mid is ruled out and low moves to mid plus 1. If it is bigger, the right half including mid is ruled out and high moves to mid minus 1.](images/three-cases.svg)

- If `items[mid]` is the target, you are done.
- If `items[mid]` is smaller than the target, the target must be to the right, so move `low` to `mid + 1`.
- If `items[mid]` is bigger, the target must be to the left, so move `high` to `mid - 1`.

When `low` passes `high`, the search space is empty and the target is not there.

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

### Tracing low, high and mid

Printing the three variables on each step is the best way to understand the loop, and the best way to debug it. Here is the search for 45 in the price list.

![Searching for 45 in 3, 8, 12, 17, 23, 31, 38, 45, 52. Step 1: low 0, high 8, mid 4 holds 23, smaller than 45, so go right. Step 2: low 5, high 8, mid 6 holds 38, still smaller, go right. Step 3: low 7, high 8, mid 7 holds 45: found. Grey cells are already ruled out.](images/trace-found.svg)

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

When the target is not in the list, the range keeps shrinking until `low` is one more than `high`. Look at where `low` ends up: it is exactly the position where the target **would** go. Section 8 uses this.

![Searching for 20, which is not in the list. mid 4 holds 23, too big, go left. mid 1 holds 8, too small, go right. mid 2 holds 12, go right. mid 3 holds 17, go right. Now low is 4 and high is 3: low has passed high, so the search stops and returns minus 1. low, 4, is where 20 would be inserted.](images/trace-missing.svg)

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

`low` ended at 4, and 20 would indeed go at index 4, between 17 and 23.

---

## 3. The Precondition: Sorted Data

Binary search only works on **sorted** data. Sorted data is its **precondition**: something that must be true before the algorithm can work. The rule "if the middle is too small, the target is to the right" is only true when everything to the right is bigger. On unsorted data, binary search throws away the half that holds the answer and reports "not found".

![Top: binary search on the unsorted list 31, 8, 52, 17, 3, 45, 23, 12, 38 looks at 3, then 23, then 45, and reports not found, although 12 is at index 7: the step at 23 cut it away. Bottom: on the sorted list it looks at 23, then 8, then 12 and finds it at index 2.](images/needs-sorted.svg)

Real-world example: a phone book printed in random order. Opening it in the middle tells you nothing about where "Mehta" is.

```python
shuffled = [31, 8, 52, 17, 3, 45, 23, 12, 38]
print(binary_search(shuffled, 12))           # 12 is at index 7, but...
print(binary_search(sorted(shuffled), 12))
```

Output:

```
-1
2
```

The first search looked at 3 in the middle and went right, which was lucky. Then it saw 23, decided that 12 must be to the left, and cut away index 7, where 12 really is. No error was raised: the answer was simply wrong. That makes this bug hard to notice.

Should you sort first just to search once? No. Sorting costs O(n log n), and a plain linear scan finds one item in O(n). Sorting pays off when you will search **many times**: sort once for O(n log n), then each search is O(log n).

---

## 4. Why It Is O(log n)

Each step halves the search space. Starting with `n` items, after one step about `n / 2` remain, then `n / 4`, then `n / 8`. The search stops when one item is left. The number of steps is how many times you can halve `n` before reaching 1, which is `log2(n)`.

![Left: halving one million items: 500,000, 250,000, 125,000, 62,500 and so on, reaching 1 item after 20 halvings. Right: the most steps binary search needs: 7 for 100 items, 10 for 1,000, 20 for a million and 30 for a billion.](images/log-steps.svg)

| Items | Most steps |
|---|---|
| 100 | 7 |
| 1,000 | 10 |
| 1,000,000 | 20 |
| 1,000,000,000 | 30 |

Doubling the data adds just **one** step. That is why databases and search tools can look up one row among billions in a few milliseconds.

A `range` object supports indexing in O(1) without building a list, so you can test huge sizes instantly:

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

Space: O(1). The loop keeps only three numbers, whatever the size of the list.

---

## 5. Off-by-One Traps

Binary search is short, but it is famous for bugs. Almost every bug is one of three small mistakes: the loop condition, the `+ 1` or `- 1` when moving a bound, or the starting value of `high`. The safest habit is to learn **two templates** and never mix them.

![Template A for an exact match: high starts at len minus 1 and points at the last candidate, so the loop runs while low is less than or equal to high. Template B for a boundary: high starts at len, one past the end, so the loop runs while low is less than high and stops when they meet.](images/two-templates.svg)

| | Template A: find an exact match | Template B: find a boundary |
|---|---|---|
| Start | `low, high = 0, len(a) - 1` | `low, high = 0, len(a)` |
| Loop | `while low <= high:` | `while low < high:` |
| Go right | `low = mid + 1` | `low = mid + 1` |
| Go left | `high = mid - 1` | `high = mid` |
| Ends with | `low == high + 1`; return -1 | `low == high`; that is the answer |
| Use it for | "is `x` in the list, and where?" | "first position where a condition becomes true" |

In Template A, `high` points **at** the last candidate, so the range `low..high` includes both ends and the loop must run while it has one item (`low == high`). In Template B, `high` points **one past** the last candidate, so the loop stops when the range is empty of choices (`low == high`), and `high = mid` keeps `mid` as a possible answer.

### Two classic bugs

Mixing the templates creates bugs. Here are the two most common, both drawn in the picture.

![Bug 1: with the list [5], low and high are both 0. The loop while low is less than high never runs, so 5 is never checked and the answer is minus 1. Bug 2: with [1, 2] and target 2, mid is 0, and low = mid sets low to 0 again, so the loop repeats forever.](images/binary-search-bugs.svg)

```python
def search_bug1(items, target):              # Template A with "<" instead of "<="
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
def search_bug2(items, target, max_steps=10):    # moves low to mid, not mid + 1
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

With two items, `mid` is always `low`. Setting `low = mid` changes nothing, so the loop never ends. Without the guard, the program would hang.

Rules of thumb:

- After you check `mid`, either return it or move **past** it. With `low`, that always means `mid + 1`.
- Test every binary search on: an empty list, a one-item list, the target at index 0, the target at the last index, and a missing target smaller and bigger than everything.
- In Python, `(low + high) // 2` is safe. In Java or C++, `low + high` can overflow, so people write `low + (high - low) // 2`. Mention this in interviews.

---

## 6. First and Last Position of a Target

When a value appears several times, the classic loop returns **some** copy, not a particular one. Often you need the **first** or the **last**.

![The sorted list 5, 7, 7, 8, 8, 8, 10 with three copies of 8 at indexes 3, 4 and 5. Lower bound, bisect_left, is 3: the first item that is at least 8. Upper bound, bisect_right, is 6: the first item bigger than 8. The last 8 is at 6 minus 1, which is 5, and there are 6 minus 3, which is 3, copies.](images/lower-upper-bound.svg)

Real-world example: a sorted log of orders by date. To list all orders from 8 March, you need the first and the last order with that date.

Template B answers "where is the first position where something becomes true?":

- **Lower bound**: the first index with `items[i] >= target`. This is the first copy, if the target exists.
- **Upper bound**: the first index with `items[i] > target`. The last copy is just before it.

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

The only difference between the two functions is `<` versus `<=`. Both are O(log n), so counting the copies of a value in a sorted list is O(log n), not O(n).

### Lower bound step by step

Watch Template B find the first 8. When `items[mid]` is 8, it does not stop: it moves `high` to `mid` and keeps looking left for an earlier 8.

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

Python ships lower bound and upper bound ready-made in the `bisect` module. Use them in interviews unless you are asked to write the loop yourself.

![Exam scores from 0 to 100 split into grade bands by the cutoffs 60, 70, 80 and 90: F below 60, then D, C, B, and A from 90. bisect_right of the cutoffs counts how many cutoffs a score has reached. A score of 75 has reached 2 cutoffs, so letters[2] gives C. 33 gives F, 60 gives D and 95 gives A.](images/grade-bands.svg)

| Function | Returns or does | Same as |
|---|---|---|
| `bisect.bisect_left(a, x)` | first index with `a[i] >= x` | lower bound |
| `bisect.bisect_right(a, x)` | first index with `a[i] > x` | upper bound |
| `bisect.bisect(a, x)` | same as `bisect_right` | upper bound |
| `bisect.insort(a, x)` | inserts `x` and keeps `a` sorted | `a.insert(bisect_right(a, x), x)` |

```python
import bisect

print(bisect.bisect_left(days, 8), bisect.bisect_right(days, 8))
print(bisect.bisect_left(days, 9), bisect.bisect_right(days, 9))   # 9 is missing: both give the insertion point
```

Output:

```
3 6
6 6
```

A classic use is turning a number into a band, such as an exam score into a grade. The cutoffs are sorted, and `bisect_right` counts how many cutoffs the score has reached:

```python
def grade(score, cutoffs=(60, 70, 80, 90), letters="FDCBA"):
    return letters[bisect.bisect_right(cutoffs, score)]

print([grade(s) for s in (33, 60, 75, 89, 90, 100)])
```

Output:

```
['F', 'D', 'C', 'B', 'A', 'A']
```

The same trick works for tax brackets, shipping price bands and age groups.

`insort` keeps a list sorted as items arrive, for example a leaderboard that gets new scores during a game:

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

Careful: `insort` finds the place in O(log n) but then **inserts** into a list, which shifts items and costs O(n). So `n` inserts cost O(n^2) in the worst case. If you insert many items, collect them and sort once, or use a heap (Topic 11).

Since Python 3.10, every `bisect` function also takes `key=`, like `sorted()`. The list must be sorted by that same key.

```python
events = [(900, "standup"), (1130, "review"), (1400, "lunch talk"), (1600, "retro")]
i = bisect.bisect_left(events, 1200, key=lambda e: e[0])
print("next event after 12:00:", events[i][1])
```

Output:

```
next event after 12:00: lunch talk
```

---

## 8. Search Insert Position

![Booking slots at 9, 11, 13 and 16 o'clock. A new 14 o'clock booking goes at index 3, between 13 and 16, which is the lower bound of 14. A booking at 8 would go at index 0 and one at 17 at index 4, the end.](images/insert-position.svg)

**Problem.** Given a sorted list of distinct numbers and a target, return the index of the target if it is there, or the index where it would be inserted to keep the list sorted.

Real-world example: a booking app shows your appointments sorted by time. Where does a new 14:00 booking go?

This is exactly lower bound. If the target exists, lower bound finds it. If not, lower bound finds the first bigger item, which is where the target belongs.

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
for t in (13, 14, 8, 17):
    print(t, "->", search_insert(slots, t))
```

Output:

```
13 -> 2
14 -> 3
8 -> 0
17 -> 4
```

Time O(log n), space O(1). Edge cases to say out loud: smaller than everything gives 0, bigger than everything gives `len(nums)`. In Python, `bisect.bisect_left(nums, target)` is the one-line answer.

---

## 9. Search in a Rotated Sorted Array

A **rotated** sorted list is a sorted list that was cut at some point and the two pieces swapped. `[10, 20, 30, 40, 50, 60, 70]` rotated at 40 becomes `[40, 50, 60, 70, 10, 20, 30]`.

![The night bus times 18, 20, 22, 23, 1, 3, 5 drawn as bar heights: two rising ramps with a cliff after 23. Searching for 3: mid is index 3, value 23. The left half 18 to 23 is sorted and 3 is not inside it, so the search goes right. In the range 1, 3, 5, mid is index 5, value 3: found.](images/rotated-search.svg)

Real-world example: a night bus timetable that starts at the current hour. From 18:00 the departures are 18, 20, 22, 23, then after midnight 1, 3, 5. Each piece is sorted, but the whole list is not.

The trick: cut the list at `mid`, and **one of the two halves is always fully sorted**. Check which one by comparing `nums[low]` with `nums[mid]`. Then check whether the target lies inside the sorted half, where a simple range check works. If yes, search there; if not, search the other half.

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

A related question asks for the smallest item, which is where the rotation happened. Compare `mid` with the **last** item of the range. If `nums[mid] > nums[high]`, the drop is to the right of `mid`. Otherwise `mid` is in the low piece, and the smallest item is at `mid` or to its left.

![Finding the smallest bus time in 18, 20, 22, 23, 1, 3, 5 by comparing mid with the last item of the range. mid 3 holds 23, bigger than 5, so the drop is to the right: low becomes 4. mid 5 holds 3, not bigger than 5, so high becomes 5. mid 4 holds 1, not bigger than 3, so high becomes 4. low equals high equals 4: the smallest item is 1.](images/rotation-point.svg)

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

Both are O(log n) time and O(1) space. These versions assume the values are distinct. With duplicates, such as `[2, 2, 2, 0, 2]`, you sometimes cannot tell which half is sorted, and the worst case becomes O(n).

---

## 10. Find a Peak Element

A **peak** is an item bigger than its neighbours. Treat the positions outside the list as minus infinity, so the first or last item can be a peak too. The problem: return the index of **any** peak in O(log n), even though the list is not sorted.

![Trail heights 1, 3, 7, 4, 2, 6, 5 drawn as a line with two summits, 7 and 6. Step 1: mid 3 has height 4 and the next point is 2, downhill, so keep the left side. Step 2: mid 1 has height 3 and the next is 7, uphill, so go right. Step 3: mid 2 has height 7 and the next is 4, downhill, and low equals high: the peak is at index 2.](images/find-peak.svg)

Real-world example: walking a hiking trail and recording the height every kilometre. You want any summit. If the path goes uphill to your right, a summit must exist somewhere to the right: the path cannot climb forever, because it ends. So walk uphill.

```python
def find_peak(heights):
    low, high = 0, len(heights) - 1
    while low < high:
        mid = (low + high) // 2
        if heights[mid] < heights[mid + 1]:
            low = mid + 1                        # uphill to the right: a peak is there
        else:
            high = mid                           # downhill: a peak is at mid or left
    return low

trail = [1, 3, 7, 4, 2, 6, 5]
p = find_peak(trail)
print(p, trail[p])
print(find_peak([1, 2, 3, 4]))                   # always climbing: the last item
print(find_peak([9]))
```

Output:

```
2 7
3
0
```

This list has two peaks, 7 and 6, and the function may return either. It found 7. The lesson here is big: **binary search does not need sorted data. It needs a rule that tells you which half is safe to keep.**

---

## 11. Square Root by Binary Search

![Left: 50 tiles make a 7 by 7 square patio using 49 tiles, with 1 tile left over; 8 by 8 would need 64. Right: candidate sides 0 to 10. r times r is at most 50 for 0 to 7, shown green, and more than 50 from 8, shown red. Binary search finds the last green, 7.](images/sqrt-tiles.svg)

**Problem.** Return the integer square root of `x`: the largest whole number `r` with `r * r <= x`. Do not use `math.sqrt` or `** 0.5`.

Real-world example: you have 50 square tiles and want the biggest square patio. A 7 by 7 patio uses 49 tiles; 8 by 8 needs 64, too many. The answer is 7.

The answer lies between 0 and `x`. As `r` grows, `r * r` only grows, so "is `r * r <= x`?" is yes, yes, yes, then no, no. Binary search finds the last yes.

```python
def int_sqrt(x):
    low, high = 0, x
    answer = 0
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= x:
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

Time O(log x), so about 31 steps for two billion. Space O(1).

For a decimal answer, binary search on real numbers: keep halving a range for a fixed number of rounds. 50 rounds shrink the range by a factor of about `10^15`.

```python
def real_sqrt(x, rounds=50):
    low, high = 0.0, max(1.0, x)
    for _ in range(rounds):
        mid = (low + high) / 2
        if mid * mid <= x:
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

This is the most powerful binary search idea, and it comes up often in interviews. Sometimes you are not searching a list at all. You are searching the **range of possible answers** for the smallest one that works.

![A delivery truck with an unknown capacity. Capacities 10 to 14 need more than 5 days and fail, shown red; 15 and above finish in 5 days or fewer, shown green. Binary search between 10 and 55 tries 32 yes, 21 yes, 15 yes, 12 no and 14 no, and answers 15, the first capacity that works.](images/truck-capacity.svg)

**Problem.** A delivery company must carry parcels in a fixed order. Each day one truck makes one trip and carries parcels until the next one would go over the truck's capacity. What is the smallest capacity that delivers all parcels within `d` days?

The answer must lie between two values:

- At least the heaviest parcel, `max(weights)`, or that parcel never fits.
- At most the total weight, `sum(weights)`, which delivers everything in one day.

And the question "can a truck of capacity `c` finish in `d` days?" is **monotonic**: if capacity 15 works, every bigger capacity works too. So the answers look like no, no, no, yes, yes, yes, and binary search finds the first yes.

### Checking one capacity

First write the **feasibility check**: given a capacity, count the days a truck needs by loading parcels greedily, in order: put each parcel on today's truck if it fits, otherwise start a new day. This takes O(n).

![Loading parcels 1 to 10 in order onto a truck of capacity 15. Day 1 carries 1, 2, 3, 4 and 5, exactly 15. Day 2 carries 6 and 7, 13, because 8 would go over. Day 3 carries 8, day 4 carries 9 and day 5 carries 10. Five days in total, so capacity 15 meets a 5-day deadline.](images/truck-loading.svg)

```python
def days_needed(weights, capacity):
    days, load = 1, 0
    for w in weights:
        if load + w > capacity:                  # this parcel does not fit today
            days += 1
            load = 0
        load += w
    return days

parcels = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for cap in (10, 12, 15, 20, 55):
    print(f"capacity {cap}: days = {days_needed(parcels, cap)}")
```

Output:

```
capacity 10: days = 7
capacity 12: days = 6
capacity 15: days = 5
capacity 20: days = 4
capacity 55: days = 1
```

More capacity never needs more days. Now binary search the capacities with Template B, looking for the first one that finishes in time:

```python
def min_capacity(weights, d):
    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if days_needed(weights, mid) <= d:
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

Time: O(n log S), where `S` is `sum(weights) - max(weights)`, the size of the answer range. Each of the `log S` guesses runs the O(n) check. Space O(1). Trying every capacity one by one would be O(n x S).

### The same pattern: pages per hour

**Problem.** A print shop has piles of pages to print and `h` hours. Each hour the printer works on one pile and prints up to `k` pages of it; leftover time in that hour is wasted. What is the slowest speed `k` that finishes in time? (This is the "Koko eating bananas" problem in a different costume.)

```python
import math

def hours_needed(piles, k):
    return sum(math.ceil(p / k) for p in piles)

def min_speed(piles, h):
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if hours_needed(piles, mid) <= h:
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

How to spot this pattern: the problem asks for the **minimum** (or maximum) value that satisfies a condition, and checking one candidate value is easy. Write the check first, prove it is monotonic, find the lowest and highest possible answers, then binary search between them.

---

## 13. Search a 2-D Sorted Matrix

Grids of numbers come in two sorted shapes, and each has its own search.

![A fully sorted 3 by 4 matrix, rows 1 3 5 7, 10 11 16 20 and 23 30 34 60, read row by row as one sorted list of 12 items. Position 6 of the long list is row 6 // 4 = 1 and column 6 % 4 = 2, which holds 16. Binary search on the long list checks positions 5, 8 and 6.](images/matrix-as-list.svg)

**Shape 1: fully sorted.** Each row is sorted, and each row starts after the previous row ends. Read row by row, it is one long sorted list. So treat it as one: position `i` of the long list is row `i // cols`, column `i % cols`.

Real-world example: seat numbers in a cinema. Row 1 holds seats 1 to 10, row 2 holds 11 to 20, and so on.

```python
def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return None
    rows, cols = len(matrix), len(matrix[0])
    low, high = 0, rows * cols - 1
    while low <= high:
        mid = (low + high) // 2
        r, c = divmod(mid, cols)                 # same as (mid // cols, mid % cols)
        value = matrix[r][c]
        if value == target:
            return (r, c)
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

![Staircase search for 5 in a 4 by 4 grid whose rows and columns are sorted. Start at the top-right, 11: too big, so the whole last column is out; move left to 7: too big, move left to 4: too small, so the rest of the top row is out; move down to 5: found. Red cells are ruled out.](images/staircase-search.svg)

**Shape 2: rows and columns sorted.** Each row is sorted left to right and each column top to bottom, but a row can start below the end of the previous one. Now the long-list trick fails.

Real-world example: a delivery price table. Prices grow as you go right (heavier parcels) and as you go down (longer distance).

Start at the **top-right** corner. Everything to its left is smaller and everything below it is bigger. If the value is too big, the whole column below is too big as well: move left. If it is too small, the whole row to the left is too small too: move down. Each step removes one row or one column.

```python
def staircase_search(matrix, target):
    if not matrix:
        return None
    r, c = 0, len(matrix[0]) - 1                 # top-right corner
    while r < len(matrix) and c >= 0:
        value = matrix[r][c]
        if value == target:
            return (r, c)
        if value > target:
            c -= 1                               # too big: drop this column
        else:
            r += 1                               # too small: drop this row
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

Time O(rows + cols), space O(1). It is not a halving search, but it uses the same idea: one comparison rules out a whole block of candidates.

---

## 14. Recursive vs Iterative

Binary search can also be written with recursion: search the correct half by calling the function again with new bounds.

![Left: the recursive search for 45 keeps three frames on the call stack at once, search(0, 8), search(5, 8) and search(7, 8): O(log n) space. Right: the loop version keeps only three variables, low, high and mid, and updates them in place: O(1) space.](images/recursive-vs-loop.svg)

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
| Risk | none | a deep recursion error only for huge ranges, about `2^1000` items |
| Style | the interview default | fine if you explain the space |

Pass `low` and `high`, never slices. `binary_search_rec(items[mid + 1:], target)` looks neat, but every slice copies half the list, which makes the whole search O(n) time and O(n) space. It also loses the original index.

---

## 15. Big O of Binary Search Operations

| Operation | Time | Space |
|---|---|---|
| Classic binary search (iterative) | O(log n) | O(1) |
| Classic binary search (recursive) | O(log n) | O(log n) |
| Lower bound, upper bound, `bisect_left`, `bisect_right` | O(log n) | O(1) |
| Count copies of a value in a sorted list | O(log n) | O(1) |
| `bisect.insort` | O(n): O(log n) to find + O(n) to shift | O(1) |
| Sort once, then answer `q` searches | O(n log n + q log n) | O(n) |
| Search a rotated sorted list (distinct values) | O(log n) | O(1) |
| Find a peak | O(log n) | O(1) |
| Integer square root of `x` | O(log x) | O(1) |
| Binary search on the answer | O(check x log(range)) | depends on the check |
| Fully sorted matrix | O(log(rows x cols)) | O(1) |
| Staircase search | O(rows + cols) | O(1) |

---

## 16. Binary Search in Real Software

Binary search is everywhere that data is kept in order or a yes/no question flips once.

![git bisect on 16 commits, numbered 0 to 15. Commit 0 is known good and commit 15 is known bad. Test 1 checks commit 7: good. Test 2 checks commit 11: bad. Test 3 checks commit 9: good. Test 4 checks commit 10: good. So commit 11 is the first bad commit, found in 4 tests instead of 15.](images/git-bisect.svg)

| Feature | What is searched | How |
|---|---|---|
| `git bisect` | the commit that introduced a bug | mark a good and a bad commit; git checks out the middle one; you test it and say good or bad |
| Database indexes | a row by key among billions | a B-tree: a short, wide sorted tree searched level by level |
| Version rollouts | the first app build that crashes, or the safe share of users | test the middle build or percentage, then halve |
| Autocomplete | words starting with "pro" in a sorted word list | `bisect_left` for the first match, scan forward |
| Shipping and tax tables | the price band for a weight or income | `bisect_right` on the band limits |
| Video players | the frame closest to the time you dragged to | binary search over sorted frame times |
| Python's own `bisect` | sorted inserts in schedulers and timers | `insort` |

`git bisect` is the most practical one to remember. A bug appeared somewhere in the last 1,000 commits. Testing every commit would take 1,000 tries. `git bisect` finds the bad commit in about 10.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `binary_search(unsorted, x)` | wrong answer, `-1` for an item that exists | the precondition is broken | sort first, or use a linear scan for one search |
| `while low < high:` with `high = len(a) - 1` | misses the last candidate, `[5]` gives `-1` | the loop stops while one item is still unchecked | Template A uses `low <= high` |
| `low = mid` in a `while low < high:` loop | infinite loop with two items | `mid` equals `low`, so nothing changes | `low = mid + 1` |
| `high = len(a)` with `while low <= high:` | `IndexError: list index out of range` | `mid` can reach `len(a)` | Template A starts with `high = len(a) - 1` |
| `return binary_search(items[mid:], target)` | slow O(n), and the index is wrong | slicing copies and restarts indexes at 0 | pass `low` and `high` instead |
| `bisect.insort` in a loop over a big input | slow: O(n^2) | each insert shifts items | append everything, then sort once |
| `bisect_left(a, x)` then `a[i] == x` without a bounds check | `IndexError` when `x` is bigger than everything | `i` can be `len(a)` | check `i < len(a) and a[i] == x` |
| binary search on the answer with a non-monotonic check | wrong answer | the yes/no pattern flips more than once | prove "if `c` works, `c + 1` works" first |

---

## Summary

```python
# Precondition: sorted data, or any yes/no rule that flips only once.
# Each step halves the search space: O(log n) time, O(1) space.

# Template A: exact match
low, high = 0, len(a) - 1
while low <= high:
    mid = (low + high) // 2
    if a[mid] == x: return mid
    if a[mid] < x: low = mid + 1
    else: high = mid - 1
return -1

# Template B: first position where a condition becomes true
low, high = 0, len(a)            # or the range of possible answers
while low < high:
    mid = (low + high) // 2
    if condition(mid): high = mid
    else: low = mid + 1
return low

import bisect
bisect.bisect_left(a, x)         # first index with a[i] >= x (lower bound)
bisect.bisect_right(a, x)        # first index with a[i] > x  (upper bound)
bisect.insort(a, x)              # sorted insert: O(log n) find + O(n) shift
# count of x = bisect_right(a, x) - bisect_left(a, x)

# Rotated list: one half is always sorted; check if the target is inside it.
# Peak: if a[mid] < a[mid + 1], go right; otherwise high = mid.
# On the answer: low = smallest possible, high = largest; check(mid) must be monotonic.
# Fully sorted matrix: r, c = divmod(mid, cols). Row-and-column sorted: staircase from top-right.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** List the values of `mid` checked when searching for 31 in `[3, 8, 12, 17, 23, 31, 38, 45, 52]` with the classic loop.

**2.** What is wrong with this code, and on which input does it fail?

```python
def find(a, x):
    low, high = 0, len(a) - 1
    while low < high:
        mid = (low + high) // 2
        if a[mid] < x:
            low = mid
        else:
            high = mid
    return low
```

**3.** What do `bisect.bisect_left([1, 2, 2, 2, 5], 2)` and `bisect.bisect_right([1, 2, 2, 2, 5], 2)` return, and how do you get the number of 2s from them?

**4.** You need the smallest truck capacity that delivers all parcels in `d` days. What are the lowest and highest capacities worth trying, and why is binary search allowed?

**5.** Why is the recursive binary search O(log n) space while the loop version is O(1)?

<details>
<summary>Answers</summary>

1. `mid = 4` (value 23, go right), then `mid = 6` (value 38, go left), then `mid = 5` (value 31, found). The indexes checked are 4, 6 and 5.
2. `low = mid` can loop forever. With `a = [1, 2]` and `x = 2`, `mid` is 0, `a[0] < 2`, so `low` stays 0 and the loop never ends. Use `low = mid + 1`.
3. `1` and `4`. The number of 2s is `4 - 1 = 3`.
4. From `max(weights)`, because the heaviest parcel must fit, to `sum(weights)`, which delivers everything in one day. Binary search works because the check is monotonic: if a capacity works, every bigger capacity works too.
5. Each recursive call waits for the next one, so up to about `log n` frames sit on the call stack at once. The loop only updates three variables.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
