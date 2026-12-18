# Topic 1: Big O and Complexity

Every coding interview asks the same follow-up question after you write a solution: "What is the time and space complexity?" This topic teaches you to answer it with confidence. You will learn why the speed of code depends on the size of its input, how to count the steps a program takes, how Big O notation describes the growth of those steps, and how to recognise the six growth rates that appear in almost every interview. You will also learn the cost of common Python operations and how to read the input limits of a problem to know which solution the interviewer expects. Every later topic in this track uses these ideas.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why running time is measured as a function of input size, not in seconds
- Count the basic steps a piece of code performs
- Describe O(1), O(log n), O(n), O(n log n), O(n^2) and O(2^n) growth with a real-world example of each
- Simplify an expression such as `3n^2 + 5n + 7` to its Big O form
- Tell apart the best, average and worst case of an algorithm
- Explain amortized time using `list.append()`
- Work out the space complexity of a function, including recursive functions
- State the cost of common list, dictionary and set operations
- Use the input limits of a problem to choose a fast enough algorithm

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Algorithm** | A precise sequence of steps that solves a problem | binary search |
| **Input size, n** | The amount of data an algorithm works on | the number of items in a list |
| **Basic step** | One simple operation that takes a fixed time, such as a comparison or an addition | `a < b` |
| **Time complexity** | How the number of steps grows as the input grows | linear |
| **Space complexity** | How the extra memory used grows as the input grows | a copy of the list is O(n) space |
| **Big O notation** | A way to write the growth rate, keeping only the fastest-growing term and no constants | O(n^2) |
| **Constant time, O(1)** | The same number of steps for any input size | `my_list[5]` |
| **Logarithmic time, O(log n)** | One more step each time the input doubles | binary search |
| **Linear time, O(n)** | Steps grow in direct proportion to the input | one loop over a list |
| **Linearithmic time, O(n log n)** | n steps on each of log n levels | `sorted()` |
| **Quadratic time, O(n^2)** | Steps grow with the square of the input | two nested loops |
| **Exponential time, O(2^n)** | Steps double each time the input grows by one | trying every subset |
| **Worst case** | The input that makes the algorithm take the most steps | the target is not in the list |
| **Amortized time** | The average cost per operation over a long sequence of operations | `append()` is O(1) amortized |
| **In place** | Changing the input directly, using only O(1) extra memory | `my_list.reverse()` |
| **Frame** | The record of one function call that has not finished: its local variables and where to return to | one frame per `factorial()` call |
| **Call stack** | The memory Python uses to remember each function call that has not finished | a recursive call 1,000 deep |
| **Constraint** | A limit on the input given in a problem statement | `1 <= n <= 100_000` |

Terms used from earlier days: list, dictionary and set (Days 5 and 6); function and return value (Day 8); call stack (Day 10); recursion and `time.perf_counter()` (Day 17); Big O preview (Day 28).

## Recall

1. Why is `"pune" in cities` faster when `cities` is a set than when it is a list?
2. What does `range(1, 10, 2)` produce?
3. What happens when a recursive function has no base case?

<details>
<summary>Answers</summary>

1. A set stores each item at a position computed from its hash, a number Python calculates from the value, so Python jumps straight to it. A list is checked item by item from the start (Day 6).
2. The numbers 1, 3, 5, 7 and 9 (Day 4).
3. It calls itself forever until Python stops it with `RecursionError: maximum recursion depth exceeded` (Days 17 and 28).

</details>

---

## 1. Why Speed Depends on Input Size

Imagine you need to find the phone number of "Mehta" in a printed phone book of 1,000 pages. You could start at page 1 and read every page until you reach "Mehta". Or you could open the book in the middle, see that you are at "K", and throw away the first half, then repeat on the half that is left. The first method takes up to 1,000 page turns. The second takes about 10.

![Two ways to find Mehta in a phone book. Reading page by page from A checks 13 letters before reaching M. Opening in the middle and keeping one half each time narrows A to Z, then A to N, then G to N, then K to N, and finds M in 4 looks.](images/phone-book.svg)

Now the phone book grows to 1,000,000 pages. The first method takes up to 1,000,000 page turns. The second takes about 20. The second method is not just faster: it **grows** more slowly. That difference in growth is what Big O describes.

Measuring code in seconds does not work for this comparison. The same code runs faster on a new laptop than on an old phone, and faster when nothing else is running. Instead, we count the **basic steps** the code performs and ask how that count changes as the **input size**, written `n`, gets larger.

---

## 2. Counting Steps, Not Seconds

A basic step is any operation that takes a fixed amount of time no matter how big the input is: an assignment, a comparison, an addition, reading `my_list[i]`. Let us count the steps of a function that finds the largest number in a list:

![largest() touches each number once and does about two steps per number. A list of 10 takes 21 steps, 100 takes 201 steps and 1,000 takes 2,001 steps: ten times the input gives ten times the steps.](images/count-steps.svg)

```python
def largest(numbers):
    best = numbers[0]              # 1 step
    for x in numbers:              # the loop body runs n times
        if x > best:               # 1 step each time
            best = x               # at most 1 step each time
    return best                    # 1 step

print(largest([4, 17, 9, 23, 8]))
```

Output:

```
23
```

For a list of `n` numbers the function does at most `1 + 2n + 1 = 2n + 2` steps. You do not need to be exact. What matters is the shape: double `n`, and the work roughly doubles.

You can check this by counting with a variable instead of guessing:

```python
def largest_counted(numbers):
    steps = 1
    best = numbers[0]
    for x in numbers:
        steps += 1                 # the comparison
        if x > best:
            best = x
            steps += 1             # the assignment
    return best, steps + 1

for n in (10, 100, 1000):
    data = list(range(n))          # sorted, so every item is a new best: the worst case
    print(n, largest_counted(data)[1])
```

Output:

```
10 21
100 201
1000 2001
```

Ten times more input, ten times more steps. This is called linear growth, and it is written O(n).

---

## 3. Big O Notation

![Five growth curves drawn on the same axes. O(1) stays flat. O(log n) rises slowly. O(n) is a straight line. O(n log n) bends upward. O(n squared) shoots off the top almost at once.](images/growth-curves.svg)

**Big O notation** writes the growth rate of the step count. It keeps only the part that grows fastest and drops every constant. So `2n + 2` becomes O(n), and `3n^2 + 5n + 7` becomes O(n^2). The "O" stands for "order of".

Big O answers one question: **if the input gets much larger, roughly how much more work is there?** It ignores small details on purpose, because for large inputs only the growth rate matters.

The six growth rates you will meet in interviews, from fastest to slowest:

| Big O | Name | n = 1,000 means about | Real-world example |
|---|---|---|---|
| O(1) | constant | 1 step | opening a book at a bookmark |
| O(log n) | logarithmic | 10 steps | finding a name in a phone book by halving |
| O(n) | linear | 1,000 steps | reading every page of a book |
| O(n log n) | linearithmic | 10,000 steps | sorting a deck of cards well |
| O(n^2) | quadratic | 1,000,000 steps | everyone in a room shaking hands with everyone |
| O(2^n) | exponential | more than the atoms in the universe | trying every possible password combination |

Pure Python runs roughly **10 to 50 million simple steps per second** on a modern laptop. It is slower than C or Java, so use 10 million as a safe estimate. At n = 1,000,000 an O(n) solution takes a fraction of a second, while an O(n^2) solution would take hours.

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

Look down each column. `log n` barely moves. `n^2` explodes. This table is the whole reason interviewers care about complexity.

---

## 4. O(1): Constant Time

An operation is **constant time** when it takes the same number of steps for any input size. Reading `scores[3]` from a list of 10 items or 10 million items takes the same time.

![A list stores its slots side by side in memory, each 8 bytes wide, starting at address 1000. To read scores[3] the computer computes 1000 plus 3 times 8, which is 1024, and reads that one slot. One calculation, however long the list is.](images/o1-index.svg)

Why? A Python list stores references to its items in one continuous block of memory, one slot after another, all the same size. To find slot `i`, the computer does one calculation: start of the block plus `i` times the slot size. It does not walk through the slots before it. A dictionary lookup is also O(1) on average, because the key's hash tells Python which slot to read (Topic 3 shows how).

```python
scores = [72, 88, 95, 61, 79, 84]
print(scores[3])                   # O(1): jump straight to slot 3
print(scores[-1])                  # O(1): the end is a known position too

stock = {"apple": 40, "mango": 12, "kiwi": 7}
print(stock["mango"])              # O(1) on average: the hash finds the slot
```

Output:

```
61
84
12
```

Real-world examples of O(1): opening a locker when you know its number, turning to a page you have bookmarked, checking the top plate of a stack.

Be careful: O(1) does not mean "one step". A function that always does 500 steps, whatever the input, is still O(1). It means "does not grow".

---

## 5. O(n): Linear Time

An algorithm is **linear** when its work grows in direct proportion to the input. The usual cause is one loop that touches each item once.

![Linear search through a playlist of five songs. Finding City Lights checks four songs and stops at index 3. Finding Encore checks all five songs and returns minus 1, the worst case.](images/linear-scan.svg)

Searching an unsorted list is linear. Python's `in` operator on a list does exactly this: it checks item 0, then item 1, and so on, until it finds a match or reaches the end.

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

Real-world examples of O(n): checking every ticket at a cinema door, counting the money in a jar coin by coin, finding a song in a playlist that is not sorted.

Built-in functions that loop for you are also O(n): `sum()`, `max()`, `min()`, `list.count()`, `list.index()`, `x in my_list`, and `list(my_set)`. `len()` is the exception: it is O(1), because the list stores its length.

---

## 6. O(n^2): Quadratic Time

An algorithm is **quadratic** when it compares every item with every other item. The usual cause is a loop inside a loop, both over the same input.

![Four people, A, B, C and D, each shake hands with everyone else: six handshakes, one line per pair. A table shows the count growing: 10 people make 45 handshakes, 100 make 4,950 and 1,000 make 499,500, about n times n over 2.](images/handshakes.svg)

Picture a room with `n` people where everyone shakes hands with everyone else. With 4 people there are 6 handshakes. With 100 people there are 4,950. The exact count is `n(n - 1) / 2`, which is about `n^2 / 2`, and after dropping the constant, O(n^2).

```python
def has_duplicate_slow(items):
    n = len(items)
    for i in range(n):
        for j in range(i + 1, n):          # every pair (i, j) once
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

Quadratic code is fine for 1,000 items (about half a million comparisons) and too slow for 100,000 items (about 5 billion). The fix is usually a better data structure. A set remembers what you have seen, so each check is O(1):

```python
def has_duplicate_fast(items):
    seen = set()
    for x in items:                        # n steps
        if x in seen:                      # O(1) each
            return True
        seen.add(x)
    return False

print(has_duplicate_fast([3, 8, 1, 9, 8]))
```

Output:

```
True
```

### Hidden nested loops

Watch out for **hidden** nested loops. This function has only one visible loop, but `x in other` scans a list each time, so it is O(n x m):

![The code for x in a, if x in b looks like one loop. When b is a list, each in check scans every item of b, so the work is a times b. When b is a set, the hash of x points to one slot, so each check is one step and the total is a plus b.](images/hidden-loop.svg)

```python
def common(a, b):
    return [x for x in a if x in b]        # O(len(a) x len(b)) when b is a list
```

---

## 7. O(log n): Logarithmic Time

An algorithm is **logarithmic** when each step throws away half of what is left. Start with 16 items: after one step 8 remain, then 4, then 2, then 1. That is 4 steps, and `log2(16) = 4`. Double the input to 32 and it takes only one more step.

![Binary search on 16 items. Each step keeps one half: 16 items, then 8, then 4, then 2, then the single item searched for. Four halvings for 16 items; a million items need only 20.](images/halving.svg)

`log n` answers the question "how many times can I halve n before I reach 1?" For one million items the answer is only 20. For one billion it is 30.

Binary search on a sorted list works this way. You will study it in depth in Topic 9; here is the idea:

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
            low = mid + 1                  # throw away the left half
        else:
            high = mid - 1                 # throw away the right half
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

One million items, at most 20 steps. Real-world examples of O(log n): the phone book search from Section 1, a guessing game where the answer is "higher" or "lower", finding a word in a dictionary.

---

## 8. O(n log n): Linearithmic Time

![Merge sort on 8 numbers splits the list in half three times: one group of 8, two of 4, four of 2 and eight of 1. That is log n levels, and every level touches all n items, so the total is n log n.](images/nlogn-levels.svg)

**O(n log n)** is the cost of a good sorting algorithm such as Python's `sorted()`. One way to see where it comes from is merge sort (Topic 8): the list is split in half again and again until every piece has one item, which takes `log n` levels. Then the pieces are merged back together, and merging all the pieces on one level touches every item once, which is `n` steps. So `n` steps on each of `log n` levels gives `n log n`.

O(n log n) is only a little slower than O(n). For one million items it is about 20 million steps, which Python's built-in sort handles in well under a second.

```python
leaderboard = [("Asha", 820), ("Ben", 905), ("Chen", 640), ("Dev", 905), ("Eva", 770)]
ranked = sorted(leaderboard, key=lambda p: (-p[1], p[0]))   # O(n log n)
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

A common interview idea: **if sorting the input first makes the rest of the problem O(n), the whole solution is O(n log n).** That is often much better than an O(n^2) solution without sorting.

---

## 9. Rules for Simplifying Big O

Four rules turn any step count into Big O form.

![The three terms of n squared plus 100n plus 5000 at n equals one million. n squared is one trillion and fills the whole bar. 100n is one hundred million and 5000 is five thousand; both bars are almost invisible. So the expression is O(n squared).](images/drop-terms.svg)

**Rule 1: Drop constants.** `2n`, `n / 2` and `100n` are all O(n). Constants depend on the machine and the language; growth does not.

**Rule 2: Keep only the fastest-growing term.** In `n^2 + 100n + 5000`, when `n` is one million, `n^2` is a trillion while `100n` is only a hundred million. The smaller terms stop mattering, so the answer is O(n^2).

### Adding and multiplying

![Two loops one after the other add: n plus n steps, which is O(n). A loop inside a loop multiplies: the inner n steps run n times, which is O(n squared).](images/add-multiply.svg)

**Rule 3: Steps in sequence add.** Two loops, one after the other, are O(n + n) = O(n).

```python
def stats(values):
    total = 0
    for v in values:            # O(n)
        total += v
    biggest = values[0]
    for v in values:            # O(n) again, after the first loop
        biggest = max(biggest, v)
    return total, biggest       # O(n + n) = O(n)
```

**Rule 4: Nested steps multiply.** A loop of `n` inside a loop of `n` is O(n x n) = O(n^2). A loop of `n` that calls an O(log n) operation each time is O(n log n).

**Different inputs get different letters.** If a function loops over list `a` and then list `b`, it is O(a + b), not O(n). If it loops over `b` inside a loop over `a`, it is O(a x b). Interviewers notice when you get this right.

---

## 10. Best, Average and Worst Case

The same algorithm can take a different number of steps on different inputs of the same size. Linear search shows this clearly:

![Linear search in the list 5, 12, 7, 30, 18, 9. Finding 5 takes one check, the best case. Finding 30 takes four checks, a typical case. Finding 99 checks all six items and fails, the worst case, which is what Big O describes.](images/best-worst.svg)

| Case | When | Steps for n items |
|---|---|---|
| Best case | the target is the first item | 1 |
| Average case | the target is somewhere in the middle | about n / 2, still O(n) |
| Worst case | the target is the last item, or not present | n |

Big O almost always describes the **worst case**, because it is a promise: "this code will never be slower than this." When an interviewer asks for "the complexity" without saying more, give the worst case. Mention the average case when it is different and important. For example, a dictionary lookup is O(1) on average but O(n) in the worst case, when many keys collide in the same slot. In practice Python's hashing makes that worst case extremely rare.

---

## 11. Amortized Time

`list.append()` is usually instant, but now and then it is slow. A Python list reserves a few spare slots at the end. When they run out, Python allocates a bigger block and copies every item across. (Python grows the block by about an eighth each time; the picture below doubles it to keep the numbers simple.) That one `append()` costs O(n).

![A list with 4 slots fills up. The next append moves the 4 items into a bigger block of 8 and adds the new item. Later, a full block of 8 moves into 16. Only 2 copies happen in 9 appends, so on average each append costs O(1). The picture doubles the size; Python grows by a smaller step.](images/amortized.svg)

The copies are rare, and they get rarer as the list grows. Spread across all the appends, the average cost per `append()` stays constant. This is called **amortized O(1)**: any single operation may be slow, but a long sequence of `n` operations costs O(n) in total.

You can watch the spare slots with `sys.getsizeof()`, which reports the memory a list uses in bytes:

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

The list grew only four times in twenty appends. Between those moments every `append()` just filled a spare slot.

`list.insert(0, x)` is different: it shifts **every** item one slot to the right, every time. It is O(n) per call, not amortized O(1). Use `collections.deque` when you need to add at the front (Topic 5).

---

## 12. Space Complexity

![Reversing in place swaps the outer pair, then moves left and right inward, using only two index variables: O(1) extra space. Slicing items[::-1] builds a whole new list of n items: O(n) extra space.](images/in-place.svg)

**Space complexity** measures the **extra** memory an algorithm needs as the input grows. The input itself is usually not counted.

```python
def reverse_in_place(items):          # O(1) extra space: two index variables
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1

def reversed_copy(items):             # O(n) extra space: a whole new list
    return items[::-1]

a = [1, 2, 3, 4, 5]
reverse_in_place(a)
print(a)
print(reversed_copy([1, 2, 3]))
```

Output:

```
[5, 4, 3, 2, 1]
[3, 2, 1]
```

An algorithm that changes its input using only O(1) extra memory is called **in place**.

### Recursion uses space too

Every function call that has not finished yet keeps a **frame** on the **call stack**. A frame is the record of one call: its local variables and the place to return to when it finishes. A recursive function that goes `n` calls deep uses O(n) space, even if it never creates a list.

![The call stack for factorial(5). factorial(5) waits for factorial(4), which waits for factorial(3), down to factorial(1) at the top. Five frames are on the stack at once. Then each returns: 1, 2, 6, 24 and finally 120. Depth n means O(n) stack space.](images/call-stack.svg)

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)       # waits for the call below it to finish

print(factorial(5))
```

Output:

```
120
```

`factorial(5)` calls `factorial(4)`, which calls `factorial(3)`, down to `factorial(1)`. At the deepest point five frames are on the stack at once, so the space is O(n). Python's default limit is about 1,000 frames, which is why very deep recursion raises `RecursionError`. A loop version of `factorial` uses O(1) space.

---

## 13. The Cost of Python Operations

Knowing the cost of built-in operations is what lets you spot hidden loops.

![Cost of common operations. Membership with in is O(n) for a list but O(1) for a dict or set. Reading by index or key is O(1). Adding is O(1). Removing the first list item is O(n), while deleting a dict key or discarding from a set is O(1). Sorting is O(n log n) for all three.](images/op-costs.svg)

| Operation | List | Dictionary | Set |
|---|---|---|---|
| Read by index or key: `a[i]`, `d[k]` | O(1) | O(1) average | not supported |
| Add at the end or insert: `append`, `d[k] = v`, `add` | O(1) amortized | O(1) average | O(1) average |
| Membership: `x in ...` | **O(n)** | O(1) average | O(1) average |
| Remove from the end: `pop()` | O(1) | not supported | O(1) (removes any one item) |
| Remove from the front or middle: `pop(0)`, `insert(0, x)`, `remove(x)` | **O(n)** | `del d[k]` O(1) average | `discard(x)` O(1) average |
| Length: `len()` | O(1) | O(1) | O(1) |
| Copy: `copy()`, `a[:]` | O(n) | O(n) | O(n) |
| Slice: `a[i:j]` | O(j - i) | not supported | not supported |
| Sort: `sort()`, `sorted()` | O(n log n) | sorts the keys: O(n log n) | O(n log n) |
| Min, max, sum | O(n) | O(n) | O(n) |

Strings behave like lists for reading: `s[i]` is O(1), `x in s` is O(n). But strings cannot change, so `s = s + "x"` builds a brand-new string every time. Building a string with `+=` in a loop can cost O(n^2). Collect the pieces in a list and call `"".join(pieces)` once, which is O(n).

```python
words = ["data", "structures", "and", "algorithms"]
title = " ".join(w.capitalize() for w in words)   # O(total length)
print(title)
```

Output:

```
Data Structures And Algorithms
```

---

## 14. Reading Constraints in an Interview

Most coding problems state limits on the input, called **constraints**, such as `1 <= n <= 100_000`. These are a hint from the interviewer about which complexity they expect. With about 10 million simple Python steps per second, and a usual limit of one or two seconds, this table tells you what is fast enough. `n!`, read "n factorial", is `1 x 2 x 3 x ... x n`, the number of ways to put `n` items in order; it grows even faster than `2^n`.

![How the largest input size points to the complexity you need. n up to 10 allows O(n factorial). Up to 20 allows O(2 to the n). Up to 500 allows O(n cubed). Up to 5,000 allows O(n squared). Up to a million needs O(n log n) or O(n). Larger needs O(log n) or O(1).](images/constraints.svg)

| Largest n | Fastest acceptable | Typical approach |
|---|---|---|
| up to about 10 | O(n!) | try every ordering (Topic 7) |
| up to about 20 | O(2^n) | try every subset (Topic 7) |
| up to about 500 | O(n^3) | three nested loops |
| up to about 5,000 | O(n^2) | two nested loops, a 2-D table (Topic 13) |
| up to about 1,000,000 | O(n log n) or O(n) | sort first, hash map, two pointers, heap |
| more than 1,000,000 | O(log n) or O(1) | binary search, a formula |

So if `n` can be 100,000 and your idea is two nested loops, stop: that is about 10 billion steps. Look for an O(n log n) or O(n) idea before you write any code.

---

## 15. Big O in Real Software

| Feature | What it does | Typical complexity |
|---|---|---|
| Looking up a user by ID | dictionary or database index lookup | O(1) or O(log n) |
| "Did you mean?" in a search box | checks words that start with the same letters | O(length of the word) with a trie (Topic 15) |
| Showing the top 10 songs this week | keeps a small heap while scanning all plays | O(n log 10), which is O(n) (Topic 11) |
| Sorting a shop's products by price | built-in sort | O(n log n) |
| Finding the fastest route on a map | Dijkstra's algorithm on a graph of roads | O((V + E) log V) for V places and E roads (Topic 12) |
| "People you may know" | looks at friends of friends | about O(d^2) where d is the number of friends |
| Checking every pair of photos for duplicates | compares all pairs | O(n^2), so real apps hash the photos first |

The last row is the pattern to remember: when a product team says "this is too slow", the fix is usually the same as in an interview. Replace repeated searching with a hash map, a sorted order, or a better structure.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `for x in a:` then `if x in b:` with `b` a list | slow: O(n x m), times out on large inputs | `in` on a list is a hidden loop | `b = set(b)` once before the loop |
| `result = ""` then `result += word` in a loop | slow: O(n^2) on long text | each `+=` copies the whole string | collect pieces in a list, then `"".join(pieces)` |
| `queue.pop(0)` in a loop | slow: O(n^2) overall | every `pop(0)` shifts all items left | `collections.deque` and `popleft()` |
| `def depth(n): return depth(n - 1) + 1` with `n = 5000` | `RecursionError: maximum recursion depth exceeded` | each call uses a stack frame; the limit is about 1,000 | add a base case, or rewrite with a loop |
| `sorted(items)[0]` to get the smallest | slow: O(n log n) | a full sort to get one value | `min(items)`, which is O(n) |
| `if len(list(filter(f, items))) > 0:` | slow and uses O(n) memory | builds a whole list to ask a yes-or-no question | `any(f(x) for x in items)`, which stops early |
| `math.log(n)` to count halving steps | wrong answer: `math.log(8)` is `2.079...` | `math.log` uses base e | `math.log2(8)` gives `3.0` |

---

## Summary

```python
# Big O = how the step count grows with n. Keep the biggest term, drop constants.
# O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n) < O(n!)

my_list[i]; d[key]; x in my_set          # O(1)
binary_search(sorted_list, x)            # O(log n): halve each step
for x in items: ...                      # O(n): one pass
sorted(items)                            # O(n log n)
for a in items:                          # O(n^2): nested over the same input
    for b in items: ...

# Sequence adds: O(a) then O(b) = O(a + b). Nesting multiplies: O(a x b).
# Worst case by default. append() is O(1) amortized; insert(0, x) and pop(0) are O(n).
# Space: count extra memory. Recursion depth d uses O(d) stack space.
# x in list is O(n): convert to a set when you test membership in a loop.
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

**3.** What are the time and space complexity of this function, where `a` and `b` are lists?

```python
def shared(a, b):
    lookup = set(b)
    return [x for x in a if x in lookup]
```

**4.** A problem says `1 <= n <= 200_000`. Your first idea uses two nested loops over the input. Is it fast enough? Why?

**5.** Why is `list.append()` described as O(1) amortized and not simply O(1)?

<details>
<summary>Answers</summary>

1. O(log n). `i` doubles every time, so the loop runs about `log2(n)` times.
2. O(n^3). It is the fastest-growing term; the constants and smaller terms are dropped.
3. Time O(a + b): building the set is O(b), and the loop is O(a) with O(1) lookups. Space O(a + b): the set holds up to `b` items and the result up to `a` items.
4. No. `200_000^2` is 40 billion steps, which would take over an hour in Python. You need about O(n log n) or O(n).
5. Most appends fill a spare slot in O(1), but sometimes the list must grow and copy every item, which is O(n). Averaged over many appends the cost per append is constant, so it is O(1) amortized.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
