# Topic 1: Big O and Complexity

Complexity analysis describes how the running time and memory use of an algorithm grow as its input grows. It is the standard way to compare solutions before you run them, and every later topic states the time and space complexity of each algorithm it introduces. This topic covers step counting, Big O notation, the six common growth rates, best, average, worst and amortized cases, space complexity, the cost of Python's built-in operations, and how to use a problem's input limits to choose an approach.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why running time is expressed as a function of input size rather than in seconds
- Count the basic steps a piece of code performs
- Describe O(1), O(log n), O(n), O(n log n), O(n^2) and O(2^n) growth, with a typical piece of code for each
- Simplify an expression such as `3n^2 + 5n + 7` to its Big O form
- Distinguish the best, average and worst case of an algorithm
- Explain amortized time using `list.append()`
- Work out the space complexity of a function, including recursive functions
- State the cost of common list, dictionary and set operations
- Use the input limits of a problem to choose a fast enough algorithm

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Algorithm** | A finite, precise sequence of steps that solves a problem | binary search |
| **Input size, n** | The quantity that measures how large the input is, usually its number of items | the length of a list |
| **Basic step** | An operation whose cost does not depend on n, such as a comparison, an assignment or an arithmetic operation on small numbers | `a < b` |
| **Time complexity** | The number of basic steps an algorithm performs, expressed as a function of n | linear |
| **Space complexity** | The extra memory an algorithm uses, expressed as a function of n | a copy of the list is O(n) space |
| **Big O notation** | An upper bound on growth: f(n) is O(g(n)) if f(n) is at most a constant times g(n) for all large n | O(n^2) |
| **Constant time, O(1)** | The cost does not depend on n | `my_list[5]` |
| **Logarithmic time, O(log n)** | The cost grows by a fixed amount each time n doubles | binary search |
| **Linear time, O(n)** | The cost grows in direct proportion to n | one loop over a list |
| **Linearithmic time, O(n log n)** | The cost of about n steps on each of about log n levels | `sorted()` |
| **Quadratic time, O(n^2)** | The cost grows with the square of n | two nested loops over the same list |
| **Exponential time, O(2^n)** | The cost doubles each time n grows by one | generating every subset |
| **Worst case** | The input of a given size that makes the algorithm do the most work | the target is not in the list |
| **Amortized time** | The total cost of a long sequence of operations divided by the number of operations | `append()` is O(1) amortized |
| **In place** | Modifying the input directly, using only O(1) extra memory | `my_list.reverse()` |
| **Frame** | The record of one function call that has not yet returned: its local variables and the point to return to | one frame per `factorial()` call |
| **Call stack** | The stack of frames for all function calls that have not yet returned | a recursion 1,000 calls deep |
| **Constraint** | A limit on the input stated in a problem | `1 <= n <= 100_000` |

Terms used from earlier days: list, dictionary and set (Days 5 and 6); function and return value (Day 8); call stack (Day 10); recursion and `time.perf_counter()` (Day 17); Big O preview (Day 28).

## Recall

1. Why is `"pune" in cities` faster when `cities` is a set than when it is a list?
2. What does `range(1, 10, 2)` produce?
3. What happens when a recursive function has no base case?

<details>
<summary>Answers</summary>

1. A set stores each item at a position computed from its hash, a number Python derives from the value, so the lookup goes straight to that position. A list is checked item by item from the start (Day 6).
2. The numbers 1, 3, 5, 7 and 9 (Day 4).
3. It keeps calling itself until Python stops it with `RecursionError: maximum recursion depth exceeded` (Days 17 and 28).

</details>

---

## 1. Why Speed Depends on Input Size

The running time of an algorithm is described as a function of its **input size**, written `n`, because the same code takes longer on larger inputs and the rate at which it slows down is what decides whether it is usable. Two correct solutions can behave identically on 100 items and very differently on 10 million.

![Searching a sorted list of 16 customer IDs for 63. A linear scan checks indexes 0 to 12, 13 checks. Binary search checks the middle and discards half each time: index 7, then 11, then 13, then 12, 4 checks. At n equals 1,000 the scan needs up to 1,000 checks and binary search 10; at one million, 1,000,000 against 20.](images/phone-book.svg)

Consider searching a sorted list of customer IDs. A linear scan compares the target with each ID from the start, so a list of 1,000 IDs needs up to 1,000 comparisons. Binary search compares the target with the middle ID and discards the half that cannot contain it, so the same list needs at most 10 comparisons. At 1,000,000 IDs the scan needs up to 1,000,000 comparisons and binary search needs 20. Binary search is not just faster on this input; its cost **grows** more slowly, and that difference in growth is what Big O describes.

Seconds are not a useful unit for this comparison. The same code runs at different speeds on different machines, Python versions and system loads. Instead, we count the **basic steps** the code performs and ask how that count changes as `n` increases.

---

## 2. Counting Steps, Not Seconds

A **basic step** is an operation whose cost does not depend on the input size: an assignment, a comparison, an addition, or reading `my_list[i]`. The function below returns the largest number in a list; the comments count its steps.

![largest() reads each number once and does about two steps per number. A list of 10 takes 21 steps, 100 takes 201 steps and 1,000 takes 2,001 steps: ten times the input gives ten times the steps.](images/count-steps.svg)

```python
def largest(numbers):
    best = numbers[0]              # 1 step
    for number in numbers:         # the loop body runs n times
        if number > best:          # 1 step each time
            best = number          # at most 1 step each time
    return best                    # 1 step

print(largest([4, 17, 9, 23, 8]))
```

Output:

```
23
```

For a list of `n` numbers the function performs at most `1 + 2n + 1 = 2n + 2` steps. The exact constant is not important. What matters is the shape of the function: doubling `n` roughly doubles the work.

You can confirm the count by instrumenting the function with a counter:

```python
def largest_counted(numbers):
    steps = 1
    best = numbers[0]
    for number in numbers:
        steps += 1                 # the comparison
        if number > best:
            best = number
            steps += 1             # the assignment
    return best, steps + 1

for n in (10, 100, 1000):
    data = list(range(n))          # ascending, so every item is a new best: the worst case
    print(n, largest_counted(data)[1])
```

Output:

```
10 21
100 201
1000 2001
```

Ten times the input produces ten times the steps. This is linear growth, written O(n).

---

## 3. Big O Notation

The standard notation for growth rates is **Big O notation**, which gives an upper bound on how a cost grows with `n`. Formally, a step count f(n) is O(g(n)) if there are constants c and n0 such that f(n) <= c x g(n) for every n >= n0. In practice this means you keep the fastest-growing term and drop constant factors: `2n + 2` is O(n), and `3n^2 + 5n + 7` is O(n^2). The "O" stands for "order of". When you state a complexity, give the tightest bound you can justify: a linear function is technically also O(n^2), but saying so is unhelpful.

![Five growth curves on the same axes. O(1) is a horizontal line. O(log n) rises slowly and flattens. O(n) is a straight line. O(n log n) curves upward. O(n squared) rises steeply and leaves the chart first.](images/growth-curves.svg)

Big O answers one question: as the input becomes large, how does the work scale? Constant factors still matter in practice, but they depend on the machine and the implementation, while the growth rate is a property of the algorithm.

The six common growth rates, from slowest-growing to fastest-growing:

| Big O | Name | n = 1,000 means about | Typical code |
|---|---|---|---|
| O(1) | constant | 1 step | `items[i]`, `d[key]`, `len(items)` |
| O(log n) | logarithmic | 10 steps | binary search on a sorted list |
| O(n) | linear | 1,000 steps | one loop over a list, `sum()`, `max()` |
| O(n log n) | linearithmic | 10,000 steps | `sorted()`, merge sort |
| O(n^2) | quadratic | 1,000,000 steps | two nested loops comparing every pair |
| O(2^n) | exponential | a number with about 300 digits | generating every subset of n items |

CPython executes roughly **10 to 50 million simple steps per second** on a modern laptop; 10 million is a safe planning figure. At n = 1,000,000 an O(n) solution finishes in a fraction of a second, while an O(n^2) solution would run for many hours.

### Watch the growth

![Steps for each growth rate at four input sizes. At n equals one million, O(1) is 1 step, O(log n) is 20, O(n) is one million, O(n log n) is 20 million and O(n squared) is one trillion. Green is under a tenth of a second in Python, yellow is seconds, red is hours or more.](images/growth-table.svg)

```python
import math

print(f"{'n':>9} {'log n':>6} {'n log n':>11} {'n^2':>16}")
for n in (10, 100, 1_000, 10_000, 100_000):
    print(f"{n:>9,} {math.log2(n):>6.0f} {n * math.log2(n):>11,.0f} {n * n:>16,}")
```

Output:

```
        n  log n     n log n              n^2
       10      3          33              100
      100      7         664           10,000
    1,000     10       9,966        1,000,000
   10,000     13     132,877      100,000,000
  100,000     17   1,660,964   10,000,000,000
```

Across four orders of magnitude, `log n` grows from 3 to 17, while `n^2` grows by a factor of 100 million. This gap is why the choice of algorithm matters more than micro-optimisation once inputs are large.

---

## 4. O(1): Constant Time

An operation runs in **constant time** when its cost does not depend on the input size. Reading `scores[3]` takes the same time whether the list holds 10 items or 10 million.

![A list stores its slots side by side in memory, each 8 bytes wide, starting at address 1000. To read scores[3] the computer computes 1000 plus 3 times 8, which is 1024, and reads that one slot. One calculation, however long the list is.](images/o1-index.svg)

A Python list stores references to its items in one contiguous block of memory, and every slot has the same size. The address of slot `i` is therefore the start of the block plus `i` times the slot size: a single calculation, with no need to visit the slots before it. A dictionary lookup is O(1) on average for a related reason: the key's hash determines which slot to read (Topic 3 explains how).

```python
scores = [72, 88, 95, 61, 79, 84]
print(scores[3])                   # O(1): address computed directly
print(scores[-1])                  # O(1): the last position is known from the length

stock = {"apple": 40, "mango": 12, "kiwi": 7}
print(stock["mango"])              # O(1) on average: the hash selects the slot
```

Output:

```
61
84
12
```

Other O(1) operations include `len()` on any built-in collection (the length is stored, not counted), arithmetic on numbers of bounded size, and reading or writing an attribute of an object.

O(1) does not mean "one step". A function that always performs 500 steps, whatever its input, is still O(1). The term means the cost does not grow with `n`.

---

## 5. O(n): Linear Time

An algorithm runs in **linear time** when its cost grows in direct proportion to the input size. The usual source is a single loop that processes each item a constant number of times.

![Linear search through a playlist of five songs. Finding City Lights checks four songs and stops at index 3. Finding Encore checks all five songs and returns minus 1, the worst case.](images/linear-scan.svg)

Searching an unsorted list is linear. Python's `in` operator on a list does exactly this: it compares the target with item 0, then item 1, and so on, until it finds a match or reaches the end.

```python
def find_index(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1

playlist = ["Intro", "Sunrise", "Monsoon", "City Lights", "Outro"]
print(find_index(playlist, "City Lights"))
print(find_index(playlist, "Encore"))
```

Output:

```
3
-1
```

In real code, linear passes are everywhere: validating every row of a CSV file, totalling the line items of an invoice, or finding a record in a list that has no index. A linear algorithm is usually the best you can do when every item must be examined at least once.

Built-in functions that loop internally are also O(n): `sum()`, `max()`, `min()`, `list.count()`, `list.index()`, `item in my_list` and `list(my_set)`. `len()` is the exception: it is O(1) because the length is stored.

---

## 6. O(n^2): Quadratic Time

An algorithm runs in **quadratic time** when its cost grows with the square of the input size. The usual source is a loop nested inside another loop over the same input, for example to compare every item with every other item.

![A 5 by 5 grid of index pairs for the list 3, 8, 1, 9, 8. The nested loops compare only the cells above the diagonal, where j is greater than i: 10 pairs. The loop stops early at the seventh pair, (1, 4), where both values are 8, so pairs 8 to 10 are never compared. A table shows the pair count: 10 items give 45 pairs, 100 give 4,950 and 1,000 give 499,500, which is n times n minus 1 over 2.](images/handshakes.svg)

The function below checks every pair of positions `(i, j)` with `i < j`. For `n` items there are `n(n - 1) / 2` such pairs, which is about `n^2 / 2`; after dropping the constant factor, the cost is O(n^2) time and O(1) extra space.

```python
def has_duplicate_slow(items):
    n = len(items)
    for i in range(n):
        for j in range(i + 1, n):          # every pair (i, j) with i < j, once
            if items[i] == items[j]:
                return True
    return False

print(has_duplicate_slow([3, 8, 1, 9, 8]))
print(has_duplicate_slow([3, 8, 1, 9]))
```

Output:

```
True
False
```

Quadratic code is acceptable for 1,000 items (about half a million comparisons) and far too slow for 100,000 items (about 5 billion). The fix is usually a better data structure. A set records the items already seen, and each membership test is O(1) on average, so the whole function becomes O(n) time at the cost of O(n) extra space:

```python
def has_duplicate_fast(items):
    seen = set()
    for item in items:                     # n iterations
        if item in seen:                   # O(1) on average
            return True
        seen.add(item)
    return False

print(has_duplicate_fast([3, 8, 1, 9, 8]))
```

Output:

```
True
```

Trading memory for time in this way is one of the most common optimisations in practice.

### Hidden nested loops

A loop can be nested without appearing nested in the source code. The function below has one visible loop, but when `b` is a list, `x in b` scans `b` on every iteration, so the cost is O(len(a) x len(b)):

![The code for x in a, if x in b looks like one loop. When b is a list, each in check scans every item of b, so the work is a times b. When b is a set, the hash of x points to one slot, so each check is one step and the total is a plus b.](images/hidden-loop.svg)

```python
def common(a, b):
    return [x for x in a if x in b]        # O(len(a) x len(b)) when b is a list
```

Converting `b` to a set once, before the comprehension, reduces the cost to O(len(a) + len(b)).

---

## 7. O(log n): Logarithmic Time

An algorithm runs in **logarithmic time** when each step reduces the remaining problem by a constant factor, most often by half. Starting from 16 items, one step leaves 8, then 4, then 2, then 1: four steps, and `log2(16) = 4`. Doubling the input to 32 adds only one step.

![Binary search on 16 items. Each step keeps one half: 16 items, then 8, then 4, then 2, then the single item searched for. Four halvings for 16 items; a million items need only 20.](images/halving.svg)

`log2(n)` is the number of times `n` can be halved before reaching 1. For one million items it is about 20, and for one billion about 30. The base of the logarithm does not matter in Big O, because logarithms in different bases differ only by a constant factor.

Binary search on a sorted list is the standard example; Topic 9 covers it in depth. This version also counts the comparisons it makes:

```python
def binary_search(sorted_items, target):
    low, high = 0, len(sorted_items) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid, steps
        if sorted_items[mid] < target:
            low = mid + 1                  # discard the left half
        else:
            high = mid - 1                 # discard the right half
    return -1, steps

numbers = list(range(0, 2_000_000, 2))     # one million even numbers
print(binary_search(numbers, 1_234_566))
print(binary_search(numbers, 7))           # odd: not present
```

Output:

```
(617283, 20)
(-1, 20)
```

One million items, at most 20 comparisons: O(log n) time and O(1) extra space. Other logarithmic operations you will meet are `bisect.bisect_left()` from the standard library, lookups in a balanced search tree (Topic 10), the B-tree indexes that databases use, and pushing or popping on a heap (Topic 11).

---

## 8. O(n log n): Linearithmic Time

An algorithm runs in **linearithmic time**, O(n log n), when it does O(n) work on each of O(log n) levels. This is the cost of efficient comparison sorting, including Python's `sorted()` and `list.sort()`. Merge sort (Topic 8) shows where the bound comes from. The list is split in half repeatedly until every piece holds one item, which takes `log n` levels. The pieces are then merged back together, and merging all the pieces on one level touches every item once, which costs `n` steps. `n` steps on each of `log n` levels gives `n log n`. No comparison-based sort can do better in the worst case.

![Merge sort on 8 numbers splits the list in half three times: one group of 8, two of 4, four of 2 and eight of 1. That is log n levels, and every level touches all n items, so the total is n log n.](images/nlogn-levels.svg)

O(n log n) is only slightly worse than O(n). For one million items it is about 20 million steps, which Python's built-in sort completes in well under a second.

```python
leaderboard = [("Asha", 820), ("Ben", 905), ("Chen", 640), ("Dev", 905), ("Eva", 770)]
ranked = sorted(leaderboard, key=lambda player: (-player[1], player[0]))   # O(n log n)
for place, (name, points) in enumerate(ranked, 1):
    print(place, name, points)
```

Output:

```
1 Ben 905
2 Dev 905
3 Asha 820
4 Eva 770
5 Chen 640
```

A useful consequence: **if sorting the input makes the rest of the problem O(n), the whole solution is O(n log n).** That is often far better than an O(n^2) approach on unsorted data.

---

## 9. Rules for Simplifying Big O

Four rules convert any step count into Big O form.

![The three terms of n squared plus 100n plus 5000 at n equals one million. n squared is one trillion and fills the whole bar. 100n is one hundred million and 5000 is five thousand; both bars are almost invisible. So the expression is O(n squared).](images/drop-terms.svg)

**Rule 1: Drop constant factors.** `2n`, `n / 2` and `100n` are all O(n). Constant factors depend on the machine and the language; the growth rate does not.

**Rule 2: Keep only the fastest-growing term.** In `n^2 + 100n + 5000` at `n = 1,000,000`, the `n^2` term is a trillion while `100n` is a hundred million. The lower-order terms become negligible, so the expression is O(n^2).

### Adding and multiplying

![Two loops one after the other add: n plus n steps, which is O(n). A loop inside a loop multiplies: the inner n steps run n times, which is O(n squared).](images/add-multiply.svg)

**Rule 3: Sequential steps add.** Two loops that run one after the other cost O(n + n) = O(n).

```python
def stats(values):
    total = 0
    for value in values:        # O(n)
        total += value
    biggest = values[0]
    for value in values:        # O(n), after the first loop finishes
        biggest = max(biggest, value)
    return total, biggest       # O(n + n) = O(n)
```

**Rule 4: Nested steps multiply.** A loop of `n` iterations inside another loop of `n` iterations costs O(n x n) = O(n^2). A loop of `n` iterations that performs an O(log n) operation each time costs O(n log n).

**Different inputs get different variables.** If a function loops over list `a` and then over list `b`, its cost is O(a + b), not O(n). If it loops over `b` inside a loop over `a`, the cost is O(a x b). Collapsing both into a single `n` hides which input actually drives the cost.

---

## 10. Best, Average and Worst Case

An algorithm can perform a different number of steps on different inputs of the same size, so a complexity statement must say which input it refers to. Linear search illustrates the three cases:

![Linear search in the list 5, 12, 7, 30, 18, 9. Finding 5 takes one check, the best case. Finding 30 takes four checks, a typical case. Finding 99 checks all six items and fails, the worst case, which is what Big O describes.](images/best-worst.svg)

| Case | When | Comparisons for n items |
|---|---|---|
| Best case | the target is the first item | 1, so O(1) |
| Average case | the target is equally likely to be at any position | (n + 1) / 2 on average, so O(n) |
| Worst case | the target is the last item, or not present | n, so O(n) |

By convention, an unqualified complexity refers to the **worst case**, because it is a guarantee: the code never does more work than this on any input of size `n`. State the average case as well when it differs and matters. A dictionary lookup, for example, is O(1) on average but O(n) in the worst case, when many keys collide in the same slot. Python's hash functions make that worst case rare in practice, so the average-case figure is the one people quote, with the qualifier "on average".

---

## 11. Amortized Time

The **amortized time** of an operation is the total cost of a sequence of operations divided by the number of operations. It is used when most operations are cheap and a few are expensive, as with `list.append()`.

![A list with 4 slots fills up. The next append moves the 4 items into a bigger block of 8 and adds the new item. Later, a full block of 8 moves into 16. Only 2 copies happen in 9 appends, so on average each append costs O(1). The picture doubles the size; Python grows by a smaller step.](images/amortized.svg)

A Python list allocates more slots than it currently uses. While spare slots remain, `append()` writes into the next one in O(1). When they run out, Python allocates a larger block and copies every existing reference into it, so that one `append()` costs O(n). (CPython grows the block by about one eighth plus a small constant. The diagram doubles it to keep the numbers simple; any growth by a constant factor gives the same result.)

Because the capacity grows by a constant factor, each resize is larger but proportionally rarer. With doubling, the copies over `n` appends total at most `1 + 2 + 4 + ... + n < 2n` element moves, so `n` appends cost O(n) in total and each append is **O(1) amortized**. A single append can still take O(n); amortized analysis bounds the sequence, not each call.

`sys.getsizeof()` reports the memory a list object uses in bytes, which shows when the block is reallocated:

```python
import sys

items = []
last = sys.getsizeof(items)
for i in range(20):
    items.append(i)
    size = sys.getsizeof(items)
    if size != last:
        print(f"after append #{i + 1:>2}: grew to {size} bytes")
        last = size
```

Output (the exact numbers depend on your Python version):

```
after append # 1: grew to 88 bytes
after append # 5: grew to 120 bytes
after append # 9: grew to 184 bytes
after append #17: grew to 248 bytes
```

The list was reallocated four times in twenty appends. Every other `append()` filled a spare slot.

`list.insert(0, item)` behaves differently: it shifts every existing item one slot to the right on every call, so it is O(n) per call with no amortization. Use `collections.deque` when you need to add or remove at the front (Topic 5).

---

## 12. Space Complexity

The **space complexity** of an algorithm is the amount of extra memory it uses, as a function of the input size. It usually counts only **auxiliary space**, the memory allocated beyond the input itself. The two functions below produce the same result with different space costs:

![Reversing in place swaps the outer pair, then moves left and right inward, using only two index variables: O(1) extra space. Slicing items[::-1] builds a whole new list of n items: O(n) extra space.](images/in-place.svg)

```python
def reverse_in_place(items):          # O(n) time, O(1) extra space: two index variables
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1

def reversed_copy(items):             # O(n) time, O(n) extra space: a new list
    return items[::-1]

numbers = [1, 2, 3, 4, 5]
reverse_in_place(numbers)
print(numbers)
print(reversed_copy([1, 2, 3]))
```

Output:

```
[5, 4, 3, 2, 1]
[3, 2, 1]
```

An algorithm that modifies its input using only O(1) extra memory is called **in place**. In-place algorithms save memory but change the caller's data, so use them only when the caller expects that.

### Recursion uses space too

Every function call that has not yet returned keeps a **frame** on the **call stack**. A frame holds the call's local variables and the point to return to. A recursive function whose calls nest `n` deep therefore uses O(n) space, even if it never creates a list.

![The call stack for factorial(5). factorial(5) waits for factorial(4), which waits for factorial(3), down to factorial(1) at the top. Five frames are on the stack at once. Then each returns: 1, 2, 6, 24 and finally 120. Depth n means O(n) stack space.](images/call-stack.svg)

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)       # this frame stays on the stack until the call returns

print(factorial(5))
```

Output:

```
120
```

At the deepest point five frames are on the stack at once, so the space is O(n). CPython's default recursion limit is 1,000 frames, which is why very deep recursion raises `RecursionError`. An iterative version of `factorial` uses O(1) space.

---

## 13. The Cost of Python Operations

Most performance problems in Python code come from a built-in operation that is more expensive than it looks. Knowing these costs lets you spot hidden loops when reading code.

![Cost of common operations. Membership with in is O(n) for a list but O(1) for a dict or set. Reading by index or key is O(1). Adding is O(1). Removing the first list item is O(n), while deleting a dict key or discarding from a set is O(1). Sorting is O(n log n) for all three.](images/op-costs.svg)

| Operation | List | Dictionary | Set |
|---|---|---|---|
| Read by index or key: `a[i]`, `d[k]` | O(1) | O(1) average | not supported |
| Add at the end or insert: `append`, `d[k] = v`, `add` | O(1) amortized | O(1) average | O(1) average |
| Membership: `x in ...` | **O(n)** | O(1) average | O(1) average |
| Remove from the end: `pop()` | O(1) | not supported | O(1) (removes an arbitrary item) |
| Add or remove at the front or middle: `insert(0, x)`, `pop(0)`, `remove(x)` | **O(n)** | `del d[k]` O(1) average | `discard(x)` O(1) average |
| Length: `len()` | O(1) | O(1) | O(1) |
| Copy: `copy()`, `a[:]` | O(n) | O(n) | O(n) |
| Slice: `a[i:j]` | O(j - i) | not supported | not supported |
| Sort: `sort()`, `sorted()` | O(n log n) | sorts the keys: O(n log n) | O(n log n) |
| Min, max, sum | O(n) | O(n) | O(n) |

Strings behave like lists for reading: `text[i]` is O(1) and `"a" in text` is O(n). Strings are immutable, however, so `text = text + "a"` builds a new string each time, and building a string with `+=` in a loop can cost O(n^2) in total. Collect the pieces in a list and call `"".join(pieces)` once, which is O(n) in the total length.

```python
words = ["data", "structures", "and", "algorithms"]
title = " ".join(word.capitalize() for word in words)   # O(total length)
print(title)
```

Output:

```
Data Structures And Algorithms
```

---

## 14. Reading Constraints in an Interview

Coding problems state limits on the input, called **constraints**, such as `1 <= n <= 100_000`. Combined with the time limit, usually one or two seconds, they tell you which complexity is acceptable. At about 10 million simple steps per second in Python, the table below gives the usual mapping. `n!`, read "n factorial", is `1 x 2 x 3 x ... x n`, the number of orderings of `n` items; it grows faster than `2^n`.

![How the largest input size points to the complexity you need. n up to 10 allows O(n factorial). Up to 20 allows O(2 to the n). Up to 500 allows O(n cubed). Up to 5,000 allows O(n squared). Up to a million needs O(n log n) or O(n). Larger needs O(log n) or O(1).](images/constraints.svg)

| Largest n | Fastest acceptable | Typical approach |
|---|---|---|
| up to about 10 | O(n!) | try every ordering (Topic 7) |
| up to about 20 | O(2^n) | try every subset (Topic 7) |
| up to about 500 | O(n^3) | three nested loops |
| up to about 5,000 | O(n^2) | two nested loops, a 2-D table (Topic 13) |
| up to about 1,000,000 | O(n log n) or O(n) | sort first, hash map, two pointers, heap |
| more than 1,000,000 | O(log n) or O(1) | binary search, a formula |

If `n` can be 100,000 and your first idea is two nested loops, that is about 10 billion steps. Look for an O(n log n) or O(n) approach before writing any code.

---

## 15. Big O in Real Software

The same analysis applies to production systems. The table lists common features and the complexity of the usual implementation.

| Feature | What it does | Typical complexity |
|---|---|---|
| Looking up a user by ID | dictionary or database index lookup | O(1) or O(log n) |
| Search-box autocomplete | finds stored words that start with the typed prefix | O(length of the prefix) with a trie (Topic 15) |
| Top 10 products this week | keeps a heap of size 10 while scanning all sales | O(n log 10), which is O(n) (Topic 11) |
| Sorting products by price | built-in sort | O(n log n) |
| Shortest route on a map | Dijkstra's algorithm on a graph of roads | O((V + E) log V) for V junctions and E roads (Topic 12) |
| "People you may know" | examines friends of friends | about O(d^2) where d is the number of friends |
| Finding duplicate uploaded files | comparing every pair is O(n^2), so systems hash each file and group equal hashes | O(n) after hashing |

When production code is too slow, the fix is usually the same as in an interview problem: replace repeated searching with a hash map, a sorted order or a more suitable data structure.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `for x in a:` then `if x in b:` with `b` a list | slow: O(n x m), times out on large inputs | `in` on a list is a hidden loop | `b = set(b)` once before the loop |
| `result = ""` then `result += word` in a loop | slow: O(n^2) on long text | each `+=` may copy the whole string | collect pieces in a list, then `"".join(pieces)` |
| `queue.pop(0)` in a loop | slow: O(n^2) overall | every `pop(0)` shifts all remaining items left | `collections.deque` and `popleft()` |
| a recursive function called 5,000 levels deep | `RecursionError: maximum recursion depth exceeded` | each call uses a stack frame; the default limit is 1,000 | rewrite it with a loop |
| `sorted(items)[0]` to get the smallest | slow: O(n log n) | a full sort to obtain one value | `min(items)`, which is O(n) |
| `if len(list(filter(check, items))) > 0:` | slow and uses O(n) memory | builds a whole list to answer a yes-or-no question | `any(check(item) for item in items)`, which stops at the first match |
| `math.log(n)` to count halving steps | wrong answer: `math.log(8)` is `2.079...` | `math.log` uses base e | `math.log2(8)` gives `3.0` |

---

## Summary

```python
# Big O = an upper bound on how the step count grows with n. Keep the largest term, drop constants.
# O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n) < O(n!)

my_list[i]; d[key]; x in my_set          # O(1) (dict and set: on average)
binary_search(sorted_list, x)            # O(log n): halve each step
for item in items: ...                   # O(n): one pass
sorted(items)                            # O(n log n)
for first in items:                      # O(n^2): nested over the same input
    for second in items: ...

# Sequence adds: O(a) then O(b) = O(a + b). Nesting multiplies: O(a x b).
# Worst case by default. append() is O(1) amortized; insert(0, x) and pop(0) are O(n).
# Space: count extra memory. Recursion depth d uses O(d) stack space.
# item in a_list is O(n): convert to a set when you test membership in a loop.
# "".join(parts) instead of += on strings in a loop.
# Constraints: n <= 5,000 allows O(n^2); n <= 1,000,000 needs O(n log n) or O(n).
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the time complexity of this function?

```python
def mystery(n):
    total = 0
    i = 1
    while i < n:
        total += i
        i *= 2
    return total
```

**2.** Simplify `5n^3 + 2n^2 log n + 1000n + 7` to Big O.

**3.** What are the time and space complexity of this function? Call the lengths of the two lists `a` and `b`.

```python
def shared(list_a, list_b):
    lookup = set(list_b)
    return [item for item in list_a if item in lookup]
```

**4.** A problem says `1 <= n <= 200_000`. Your first idea uses two nested loops over the input. Is it fast enough? Why?

**5.** Why is `list.append()` described as O(1) amortized and not simply O(1)?

<details>
<summary>Answers</summary>

1. O(log n). `i` doubles on every iteration, so the loop runs about `log2(n)` times.
2. O(n^3). It is the fastest-growing term; the constants and lower-order terms are dropped.
3. Time O(a + b): building the set is O(b), and the comprehension is O(a) with O(1) average lookups. Space O(a + b): the set holds up to `b` items and the result up to `a` items.
4. No. `200_000^2` is 40 billion steps, which would take over an hour in Python. You need about O(n log n) or O(n).
5. Most appends write into a spare slot in O(1), but occasionally the list must allocate a larger block and copy every item, which is O(n). Because the capacity grows by a constant factor, the total cost of n appends is O(n), so the cost per append averaged over the sequence is O(1).

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
