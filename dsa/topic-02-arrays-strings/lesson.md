# Topic 2: Arrays and Strings

Most algorithm problems take a list of numbers or a piece of text as input. This topic explains how a Python list is laid out in memory, which list and string operations run in constant time and which hide a loop, and how grids and strings follow from the same layout. It then covers the techniques that turn O(n^2) solutions into O(n) ones: prefix sums, in-place edits with two indexes, Kadane's algorithm and matrix traversal. It ends with two worked problems.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a Python list stores its items and why indexing is O(1)
- Use positive and negative indexes, and state the cost of slicing
- Explain why inserting or deleting in the middle of a list is O(n)
- Build a 2-D grid correctly and avoid the `[[0] * 3] * 3` aliasing bug
- Explain why strings are immutable and build long strings with `join()`
- Answer range-sum queries in O(1) each with a prefix sum array
- Reverse, rotate and compact a list in place with O(1) extra space
- Find the maximum subarray sum with Kadane's algorithm
- Transpose, rotate and traverse a matrix in spiral order
- Solve palindrome, anagram and reverse-words problems in O(n)

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Array** | A data structure that stores elements in one contiguous block of equal-sized slots, so any slot can be located from its index with one calculation | a Python list |
| **Index** | The integer position of a slot, starting at 0 | `row[3]` |
| **Negative index** | A position counted from the end: `-1` is the last item, `-k` means `len(seq) - k` | `row[-1]` |
| **Contiguous** | Stored in one unbroken block of memory, with no gaps between slots | the slots of a list |
| **Reference** | A value that identifies where an object is stored in memory; a list slot holds a reference, not the object | each list slot holds one |
| **Slice** | A new sequence containing a copy of a range of items | `row[1:4]` |
| **Shift** | Moving every item after a position one slot left or right to open or close a gap | what `insert(0, x)` does |
| **2-D grid (matrix)** | A list of rows, where each row is itself a list | `hall[row][seat]` |
| **Aliasing** | Two names or two slots referring to the same object, so a change through one is visible through the other | `[[0] * 3] * 3` |
| **Immutable** | Cannot be modified after creation; any "change" creates a new object | a string |
| **Subarray** | A contiguous run of items within a list | `[4, -1, 2]` inside a list |
| **Substring** | A contiguous run of characters within a string | `"sky"` in `"the sky"` |
| **Prefix sum** | An array where entry `i` holds the total of all items before index `i` | `prefix[i] = sum(nums[:i])` |
| **In place** | Modifying the input directly, using O(1) extra memory | `nums.reverse()` |
| **Two pointers** | Two index variables that move through a sequence according to a fixed rule | `left` and `right` |
| **Kadane's algorithm** | An O(n), single-pass algorithm for the largest sum of any non-empty subarray | the most profitable run of days |
| **Transpose** | Swapping rows and columns: cell `[r][c]` moves to `[c][r]` | `[[1, 2], [3, 4]]` becomes `[[1, 3], [2, 4]]` |
| **Palindrome** | A sequence that reads the same forwards and backwards | `"level"` |
| **Anagram** | A word that uses exactly the same letters, with the same counts, as another | `"listen"` and `"silent"` |
| **`ord()` and `chr()`** | Built-in functions that convert a character to its Unicode code point, and a code point back to a character | `ord("a")` is `97` |
| **Read and write pointers** | Two indexes into one list: the read index visits every item, the write index marks where the next kept item goes | move zeroes |
| **Maximum subarray** | The non-empty subarray with the largest total | `[4, -1, 2, 1]` |

Terms used from earlier: string methods (Day 2); list, slicing, aliasing, nested lists and `split()` (Day 5); `zip()` (Day 9); `all()` (Day 17); `reversed()` and `str.isalnum()` (Day 28); Big O, in place and amortized time (Topic 1).

## Recall

1. What is the time complexity of `my_list.insert(0, item)`, and why?
2. What does `"a-b-c".split("-")` return?
3. After `copy_name = names`, where `names` is a list, you run `copy_name.append("Eva")`. Does `names` change?

<details>
<summary>Answers</summary>

1. O(n). Every item already in the list moves one slot to the right (Topic 1).
2. The list `['a', 'b', 'c']` (Day 5).
3. Yes. `copy_name = names` does not copy the list. Both names refer to the same list object (Day 5).

</details>

---

## 1. What an Array Is

An **array** is a data structure that stores its elements in one contiguous block of memory, divided into slots of equal size and numbered from 0. Because every slot has the same size, the address of slot `i` is computed directly: the start address of the block plus `i` times the slot size. Reading or writing any element by index is therefore O(1), regardless of the length of the array.

![A list stored as one contiguous block of seven equal 8-byte slots starting at address 1000. Slot i is at address 1000 plus i times 8, so row[3] is found at 1024 with one multiplication and one addition, without visiting slots 0, 1 and 2. Each slot holds a reference to a value: Asha, Ben, None, Chen, Dev, None, Eva.](images/cinema-row.svg)

A Python list is a **dynamic array**: an array that also keeps spare capacity at the end so it can grow. Arrays matter in practice because almost every dataset you load is one: rows read from a CSV file, the readings of a sensor, the seats of a booking system. The example below stores one row of a cinema's seat map, with `None` for an unsold seat.

```python
row = ["Asha", "Ben", None, "Chen", "Dev", None, "Eva"]
print(len(row))
print(row[3])
print(row.count(None), "empty seats")
```

Output:

```
7
Chen
2 empty seats
```

`len()` is O(1) because the list object stores its length. `row[3]` is O(1) because of the address calculation above. `count()` is O(n) because it must compare every element.

### How a Python List Is Stored

A Python list does not store its elements inside its slots. Each slot holds a **reference**: a fixed-size value that identifies where an object is stored elsewhere in memory. This is how one list can hold an integer, a string and another list at the same time: the objects differ in size, but the references do not.

![The list seats is one block of four equal slots side by side. Each slot holds a reference to an object stored elsewhere. Slots 0 and 1 both refer to the same string Asha, slot 2 refers to the integer 42 and slot 3 refers to another list [1, 2].](images/list-memory.svg)

The slots are **contiguous**, but the objects they refer to can be anywhere. Several slots can refer to the same object.

```python
name = "Asha"
seats = [name, name, 42, [1, 2]]
print(seats[0] is seats[1])    # two slots, one string object
print(type(seats[2]).__name__, type(seats[3]).__name__)
```

Output:

```
True
int list
```

This model of slots holding references explains the 2-D grid bug in Section 5.

---

## 2. Indexing and Negative Indexing

Every slot can be addressed by two indexes. From the front, the first slot is `0` and the last is `len(row) - 1`. From the back, the last slot is `-1`, the one before it is `-2`, and the first is `-len(row)`. Python converts a negative index `-k` to `len(row) - k` before the lookup, so both forms are O(1).

![Five names, Asha to Eva, with two indexes on each slot. Counting from the front the indexes are 0 to 4. Counting from the back they are -5 to -1, so row[-1] is Eva, the same slot as row[4]. row[5] is past the end and raises IndexError.](images/neg-index.svg)

```python
row = ["Asha", "Ben", "Chen", "Dev", "Eva"]
print(row[0], row[4])
print(row[-1], row[-5])
print(row[len(row) - 2] == row[-2])
```

Output:

```
Asha Eva
Eva Asha
True
```

An index outside the range `-len(row)` to `len(row) - 1` raises `IndexError`. Off-by-one errors usually appear on an empty list or at the last element, so test both edges.

```python
try:
    print(row[5])
except IndexError as error:
    print("IndexError:", error)
```

Output:

```
IndexError: list index out of range
```

Negative indexes are useful when the length is not known in advance: `orders[-3:]` returns the three most recent orders.

---

## 3. Slicing and Its Cost

A **slice** such as `row[1:4]` creates a new list and copies into it the references from index 1 up to, but not including, index 4. Copying `k` references takes O(k) time and O(k) extra space. Modifying the slice does not affect the original list.

![The list row holds six names. The slice row[1:4] takes the items at indexes 1, 2 and 3, Ben, Chen and Dev, and copies them into a new list called middle. Copying k items costs O(k) time and O(k) space, and the original list is unchanged.](images/slice-copy.svg)

```python
row = ["Asha", "Ben", "Chen", "Dev", "Eva", "Farah"]
middle = row[1:4]
print(middle)
middle[0] = "Zara"
print(row[1])                  # the original is unchanged: the slice is a copy
print(row[::2], row[::-1][:2])
```

Output:

```
['Ben', 'Chen', 'Dev']
Ben
['Asha', 'Chen', 'Eva'] ['Farah', 'Eva']
```

A slice is a single expression, but it is not a constant-time operation. Slicing inside a loop or a recursive call copies the data repeatedly, which can raise the complexity by a factor of n:

```python
def total_slow(nums):            # O(n^2): each call copies the rest of the list
    if not nums:
        return 0
    return nums[0] + total_slow(nums[1:])

def total_fast(nums, i=0):       # O(n): pass an index instead of a copy
    if i == len(nums):
        return 0
    return nums[i] + total_fast(nums, i + 1)

print(total_slow([3, 1, 4, 1, 5]), total_fast([3, 1, 4, 1, 5]))
```

Output:

```
14 14
```

Rule: when a function recurses or loops over part of a list, pass **index boundaries** (`lo`, `hi`) instead of slices.

---

## 4. Inserting and Deleting in the Middle

Because an array has no gaps, inserting an element at index `i` requires moving every element from `i` to the end one slot to the right, and deleting at `i` requires moving every later element one slot to the left. `insert(i, x)` and `pop(i)` therefore cost O(n - i): O(n) in the worst case, at index 0.

![Inserting Zara at index 2 of Asha, Ben, Chen, Dev, Eva. Step 1: Chen, Dev and Eva each move one slot to the right, leaving slot 2 free. Step 2: Zara is written into slot 2. Inserting at index i moves n - i items, so insert(0, x) moves all of them.](images/insert-shift.svg)

```python
row = ["Asha", "Ben", "Chen", "Dev", "Eva"]
row.insert(2, "Zara")          # Chen, Dev and Eva each move one slot right
print(row)
row.pop(1)                     # Zara, Chen, Dev and Eva each move one slot left
print(row)
row.append("Farah")            # nothing moves: O(1) amortized
print(row)
```

Output:

```
['Asha', 'Ben', 'Zara', 'Chen', 'Dev', 'Eva']
['Asha', 'Zara', 'Chen', 'Dev', 'Eva']
['Asha', 'Zara', 'Chen', 'Dev', 'Eva', 'Farah']
```

| Operation | Items that move | Cost |
|---|---|---|
| `append(x)` | none | O(1) amortized; O(n) on the occasional resize |
| `pop()` | none | O(1) |
| `insert(i, x)`, `pop(i)` | `n - i` | O(n - i), so O(n) in the worst case |
| `insert(0, x)`, `pop(0)` | all `n` | O(n) |
| `remove(x)` | finds `x` first, then shifts | O(n) |

If a program needs to add or remove at the front repeatedly, as a queue does, use `collections.deque`, which does both in O(1) (Topic 5).

### Removing Many Items

Removing items one at a time inside a loop shifts the list for every removal, which is O(n^2) in the worst case. Building a new list of the items to keep takes a single pass: O(n) time and O(n) extra space.

```python
scores = [70, 0, 85, 0, 0, 90, 60]
kept = [score for score in scores if score != 0]   # O(n): one pass, no shifting
print(kept)
```

Output:

```
[70, 85, 90, 60]
```

Section 9 shows how to do the same in place, with O(1) extra space.

---

## 5. 2-D Grids: Lists of Lists

A **2-D grid** (matrix) is represented in Python as a list of rows, where each row is a list. `hall[row][seat]` performs two lookups: the first index selects the row list, the second selects the element inside it. Seat maps, game boards, images, spreadsheets and the feature matrices used in machine learning are all grids.

![A seat map stored as a grid. The outer list hall has three slots, one per row, and each slot refers to a row list of six seats holding 1 for booked or 0 for free. hall[1] selects row 1, then [3] selects seat 3 in that row. Visiting every cell costs O(rows x cols).](images/grid-hall.svg)

```python
hall = [
    [1, 1, 0, 0, 1, 1],        # 1 = booked, 0 = free
    [0, 1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0],
]
rows, cols = len(hall), len(hall[0])
print(rows, cols)
print(hall[1][3])              # row 1, seat 3
booked = sum(sum(row) for row in hall)
print(booked, "of", rows * cols, "seats booked")
```

Output:

```
3 6
1
9 of 18 seats booked
```

Visiting every cell is O(rows x cols). Many grid problems examine the cells adjacent to a given cell: up, down, left and right. Store the four direction offsets in a tuple and check the bounds before using a neighbour:

```python
def neighbours(grid, row, col):
    result = []
    for row_step, col_step in ((-1, 0), (1, 0), (0, -1), (0, 1)):   # up, down, left, right
        new_row, new_col = row + row_step, col + col_step
        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
            result.append((new_row, new_col))
    return result

print(neighbours(hall, 0, 0))
print(neighbours(hall, 1, 2))
```

Output:

```
[(1, 0), (0, 1)]
[(0, 2), (2, 2), (1, 1), (1, 3)]
```

A corner cell has only two neighbours inside the grid. Topic 12 uses the same helper for graph search on grids, for example to count islands on a map.

### The Aliasing Trap

`[0] * 3` creates a list of three zeros, which suggests creating a 3 by 3 grid with `[[0] * 3] * 3`. However, `* 3` copies the **reference** to the inner list, not the list itself. The outer list ends up with three slots referring to one row object, so a change made through any row appears in all three.

![Left: [[0] * 3] * 3 makes an outer list whose three slots all refer to one single row, so setting bad[0][0] to 9 shows a 9 in every row. Right: the list comprehension builds a new row for each slot, so only the first row changes.](images/alias-trap.svg)

```python
bad = [[0] * 3] * 3              # three references to ONE row
bad[0][0] = 9
print(bad)

good = [[0] * 3 for _ in range(3)]   # a new row on each iteration
good[0][0] = 9
print(good)
print(bad[0] is bad[2], good[0] is good[2])
```

Output:

```
[[9, 0, 0], [9, 0, 0], [9, 0, 0]]
[[9, 0, 0], [0, 0, 0], [0, 0, 0]]
True False
```

`[0] * 3` on its own is safe because integers are immutable: assigning to a slot replaces the reference, it never modifies the shared `0`. Always build a grid with a list comprehension.

---

## 6. Strings Are Immutable Sequences

A **string** is an immutable sequence of Unicode characters. It supports the same read operations as a list: indexing (`text[i]` is O(1)), slicing and iteration. Unlike a list, it cannot be modified after creation. Every operation that appears to change a string builds a new one.

![The string ticket holds SEAT-A7. Trying ticket[5] = B raises TypeError because strings are immutable. Instead a new string fixed is built: the first five characters and the last one are copied and a new B goes in the middle. ticket itself is unchanged.](images/string-immutable.svg)

```python
ticket = "SEAT-A7"
print(ticket[0], ticket[-2:], len(ticket))
try:
    ticket[5] = "B"
except TypeError as error:
    print("TypeError:", error)
fixed = ticket[:5] + "B" + ticket[6:]       # builds a new string
print(fixed, ticket)
```

Output:

```
S A7 7
TypeError: 'str' object does not support item assignment
SEAT-B7 SEAT-A7
```

Immutability has practical benefits: strings can be used as dictionary keys and shared safely between parts of a program. The cost is that building a modified string is O(n), because every character is copied. When an algorithm needs many character-level edits, convert the string to a list of characters, edit the list in place, and join it back once at the end:

```python
chars = list("draw")
chars[0], chars[-1] = chars[-1], chars[0]
print("".join(chars))
print(ord("a"), ord("c") - ord("a"), chr(ord("a") + 25))
```

Output:

```
wrad
97 2 z
```

Every character has a numeric code point. **`ord()`** returns the code point of a character, and **`chr()`** converts a code point back to a character. The lowercase letters `a` to `z` have the consecutive codes 97 to 122, so `ord(char) - ord("a")` maps a lowercase letter to an index from 0 to 25. Section 12 uses this to count letters in a list of 26 slots.

---

## 7. Building Strings with join

Because strings are immutable, `s = s + piece` copies the whole of `s` on every iteration. Appending `n` single characters this way copies 1 + 2 + 3 + ... + n characters, about `n^2 / 2` in total: O(n^2).

![Left: building ABCD with s = s + piece copies the whole string every time: 1, then 2, then 3, then 4 characters, which adds up to about n^2 / 2 copies. Right: join takes the list of pieces A, B, C and D and copies each one once into a single result, which is O(n).](images/join-vs-plus.svg)

`"sep".join(pieces)` first adds up the lengths of all the pieces, allocates one string of that size, and copies each piece into it once. That is O(total length).

```python
seats = ["A1", "A2", "A3", "B1"]
print(", ".join(seats))

parts = []
for row in "AB":
    for seat in range(1, 4):
        parts.append(f"{row}{seat}")   # append is O(1) amortized
print("-".join(parts))              # one O(n) join at the end
```

Output:

```
A1, A2, A3, B1
A1-A2-A3-B1-B2-B3
```

The difference in copying for a 1,000-character string built one character at a time:

```python
n = 1000
print(sum(range(1, n + 1)), "characters copied by +=")
print(n, "characters copied by join")
```

Output:

```
500500 characters copied by +=
1000 characters copied by join
```

CPython can sometimes extend a string in place when no other reference to it exists, which hides this cost, but the optimisation is not guaranteed and does not apply in other Python implementations. The rule is: **collect pieces in a list, join once.**

---

## 8. Prefix Sums

A **prefix sum** array stores running totals: `prefix[i]` is the total of the first `i` elements, and `prefix[0]` is 0. It is built once in O(n) time. After that, the total of any contiguous range is one subtraction: everything up to the end of the range minus everything before its start.

![Daily ticket sales 12, 7, 3, 9, 15, 4, 8 and their prefix sum array 0, 12, 19, 22, 31, 46, 50, 58, where each prefix value is the previous one plus that day's sales. The total of days 2 to 5, highlighted, is prefix[6] - prefix[2], which is 50 - 19 = 31: one subtraction.](images/prefix-sums.svg)

`sum(start..end) = prefix[end + 1] - prefix[start]`

Prefix sums are used wherever the same data is queried for many ranges: daily sales between two dates, rainfall over a week, the number of events in a time window. Without them, each query costs O(n); with 100,000 days and 100,000 queries, that is 10 billion additions.

```python
sales = [12, 7, 3, 9, 15, 4, 8]
prefix = [0]
for amount in sales:
    prefix.append(prefix[-1] + amount)
print(prefix)

def range_sum(start, end):       # total of sales[start..end], both ends included
    return prefix[end + 1] - prefix[start]

print(range_sum(2, 5), sum(sales[2:6]))
print(range_sum(0, 6), range_sum(3, 3))
```

Output:

```
[0, 12, 19, 22, 31, 46, 50, 58]
31 31
58 9
```

Cost: O(n) time and O(n) space to build, then O(1) per query. The prefix array has one more entry than the input. The leading `0` means a range starting at index 0 needs no special case.

`itertools.accumulate()` builds the same running totals:

```python
from itertools import accumulate
print(list(accumulate(sales, initial=0)))
```

Output:

```
[0, 12, 19, 22, 31, 46, 50, 58]
```

When a problem mentions "the sum of a subarray" or many range queries on fixed data, consider prefix sums. Topic 3 combines a prefix sum with a hash map to count subarrays with a given total.

---

## 9. In-Place Reverse and Rotate

An **in-place** algorithm modifies its input directly and uses only O(1) extra memory, a fixed number of variables regardless of input size. Problems specify "in place" to rule out building a second list, and in production code it matters when the data is large relative to available memory.

![Rotating 1 to 7 right by 3 with three reversals. Reverse the whole list to get 7 6 5 4 3 2 1. Reverse the first 3 to get 5 6 7 4 3 2 1. Reverse the rest to get 5 6 7 1 2 3 4. O(n) time and O(1) extra space.](images/rotate-reversal.svg)

Rotating a list right by `k` steps moves the last `k` items to the front. The slicing solution `nums[-k:] + nums[:-k]` is correct but uses O(n) extra space. The in-place method uses three reversals:

1. Reverse the whole list. The last `k` items are now at the front, in reverse order.
2. Reverse the first `k` items to restore their order.
3. Reverse the remaining `n - k` items to restore their order.

```python
def reverse_range(nums, lo, hi):
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]
        lo += 1
        hi -= 1

def rotate_right(nums, k):
    n = len(nums)
    if n == 0:
        return
    k %= n                             # rotating by n changes nothing
    reverse_range(nums, 0, n - 1)      # 7 6 5 4 3 2 1
    reverse_range(nums, 0, k - 1)      # 5 6 7 | 4 3 2 1
    reverse_range(nums, k, n - 1)      # 5 6 7 | 1 2 3 4

nums = [1, 2, 3, 4, 5, 6, 7]
rotate_right(nums, 3)
print(nums)
```

Output:

```
[5, 6, 7, 1, 2, 3, 4]
```

Each element is swapped at most twice, so the algorithm runs in O(n) time with O(1) extra space. `k %= n` handles a `k` larger than the list: rotating 7 items by 10 is the same as rotating by 3.

### Move Zeroes

Problem: move every `0` in a list to the end, keep the non-zero values in their original order, and use O(1) extra space. A typical case is a list of sensor readings where `0` marks a missing value. The solution uses **read and write pointers**: `read` visits every slot, and `write` marks the slot where the next non-zero value belongs. When `read` finds a non-zero value, swap it into position `write` and advance `write`.

![Moving zeroes to the end of 0 4 0 0 7 2 0 5. The read pointer r visits every slot; the write pointer w marks where the next non-zero goes. When r finds 4, 7, 2 and then 5, each is swapped into slot w, which then advances. The result is 4 7 2 5 0 0 0 0.](images/move-zeroes.svg)

```python
def move_zeroes(nums):
    write = 0                       # the next slot for a non-zero value
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1

readings = [0, 4, 0, 0, 7, 2, 0, 5]
move_zeroes(readings)
print(readings)
```

Output:

```
[4, 7, 2, 5, 0, 0, 0, 0]
```

O(n) time, O(1) extra space. The same read and write pattern removes duplicates from a sorted list and filters items in place. Topic 4 covers further two-pointer patterns.

---

## 10. Kadane's Maximum Subarray

The **maximum subarray** problem asks for the largest total of any non-empty contiguous subarray. Given a shop's daily profit or loss, for example, it finds the most profitable run of consecutive days. The same calculation appears in signal processing and in finding the strongest period in any time series.

![Kadane's algorithm on the daily profits -2, 1, -3, 4, -1, 2, 1, -5, 4. Under each day, cur is the best sum of a subarray ending that day and best is the best seen so far. On days 1 and 3 the previous run was worse than the day alone, so a new run starts. best reaches 6 with the run 4, -1, 2, 1.](images/kadane.svg)

Checking every start and end index costs O(n^2) pairs. **Kadane's algorithm** solves it in one pass by answering one question at each index: is the best subarray ending here the current element alone, or the current element added to the best subarray ending at the previous index? If the previous best is negative, it can only reduce the total, so the run restarts.

- `cur` = the best sum of a subarray that ends at the current index = `max(today, cur + today)`
- `best` = the largest `cur` seen at any index

```python
def max_subarray(nums):
    cur = best = nums[0]
    for i in range(1, len(nums)):
        today = nums[i]
        cur = max(today, cur + today)   # extend the run, or restart here
        best = max(best, cur)
    return best

profit = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(max_subarray(profit))
print(max_subarray([-3, -1, -2]))
```

Output:

```
6
-1
```

The best subarray is `[4, -1, 2, 1]`, with total 6. When every value is negative, the answer is the largest single value, `-1`, because the subarray must contain at least one element. The trace below shows `cur` and `best` at each index:

```python
cur = best = profit[0]
print(f"{'today':>5} {'cur':>4} {'best':>5}")
print(f"{profit[0]:>5} {cur:>4} {best:>5}")
for today in profit[1:]:
    cur = max(today, cur + today)
    best = max(best, cur)
    print(f"{today:>5} {cur:>4} {best:>5}")
```

Output:

```
today  cur  best
   -2   -2    -2
    1    1     1
   -3   -2     1
    4    4     4
   -1    3     4
    2    5     5
    1    6     6
   -5    1     6
    4    5     6
```

O(n) time, O(1) extra space. Kadane's algorithm is an example of dynamic programming (Topic 13): the answer at each index is built from the answer at the previous index.

---

## 11. Matrix Traversal: Transpose and Spiral

The **transpose** of a matrix swaps its rows and columns: cell `[row][col]` moves to `[col][row]`. A sales table with one row per shop and one column per day becomes one row per day and one column per shop. In data work this is the same operation as `DataFrame.T` in pandas or `array.T` in NumPy.

![Rotating a 3 by 3 image 90 degrees clockwise in two steps. The original has rows 1 2 3, 4 5 6, 7 8 9. Transposing swaps rows and columns, so the top row 1 2 3 becomes the left column. Reversing each row then moves it to the right column, giving 7 4 1, 8 5 2, 9 6 3.](images/rotate-matrix.svg)

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
transposed = [[grid[row][col] for row in range(len(grid))] for col in range(len(grid[0]))]
print(transposed)
print([list(col) for col in zip(*grid)])
```

Output:

```
[[1, 4], [2, 5], [3, 6]]
[[1, 4], [2, 5], [3, 6]]
```

The `*` in `zip(*grid)` unpacks the outer list, so the call is equivalent to `zip(grid[0], grid[1])`: each row becomes a separate argument. `zip()` then groups the first elements of all rows, then the second elements, and so on. Both versions are O(rows x cols).

A related problem is rotating a square image 90 degrees clockwise in place. It takes two steps: transpose (swap across the main diagonal), then reverse each row.

```python
def rotate_90(matrix):               # square matrix, in place
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):    # only above the diagonal, or each pair is swapped twice
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()

image = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_90(image)
for row in image:
    print(row)
```

Output:

```
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```

O(n^2) time for an n by n image, which is linear in the number of cells, and O(1) extra space.

### Spiral Order

Spiral order visits the outer ring of a matrix clockwise, then the next ring inwards, until every cell is visited. Track four boundaries: `top`, `bottom`, `left` and `right`. Traverse the top row, then the right column, then the bottom row in reverse, then the left column upwards, and after each side move that boundary one step inwards.

![Spiral order on a 3 by 4 grid numbered 1 to 12. The path goes right along the top row 1 to 4, down the right column to 8 and 12, left along the bottom row to 9, up to 5, then around the inner ring 6 and 7. After each side, that boundary moves one step inwards.](images/spiral.svg)

```python
def spiral(matrix):
    result = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for col in range(left, right + 1):          # along the top row
            result.append(matrix[top][col])
        top += 1
        for row in range(top, bottom + 1):          # down the right column
            result.append(matrix[row][right])
        right -= 1
        if top <= bottom:
            for col in range(right, left - 1, -1):  # back along the bottom row
                result.append(matrix[bottom][col])
            bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):  # up the left column
                result.append(matrix[row][left])
            left += 1
    return result

board = [[1, 2, 3, 4],
         [5, 6, 7, 8],
         [9, 10, 11, 12]]
print(spiral(board))
```

Output:

```
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

The two `if` checks prevent a row or column from being visited twice when the matrix is not square. Every cell is visited exactly once: O(rows x cols) time and O(1) extra space, not counting the output list.

---

## 12. Common String Problems

The following three string problems are common in practice and in technical interviews. Each has a straightforward slower solution and an O(n) solution.

![Two pointers check Never odd or even. i starts at the left and j at the right. Spaces are skipped, and each pair of letters compared, N and n, e and e, v and v, e and e, r and r, o and o, d and d, matches, so it is a palindrome. In race a car the fourth pair, e and a, differs, so the answer is False.](images/palindrome.svg)

A **palindrome** reads the same in both directions; text-processing versions of the problem ignore spaces, punctuation and case. Place one index at each end. Skip any character that is not a letter or digit, compare the two characters case-insensitively, and move both indexes inwards.

```python
def is_palindrome(text):
    i, j = 0, len(text) - 1
    while i < j:
        if not text[i].isalnum():
            i += 1
        elif not text[j].isalnum():
            j -= 1
        elif text[i].lower() != text[j].lower():
            return False
        else:
            i += 1
            j -= 1
    return True

print(is_palindrome("Never odd or even"))
print(is_palindrome("race a car"))
```

Output:

```
True
False
```

O(n) time, O(1) extra space. The shorter solution, cleaning the text and comparing `clean == clean[::-1]`, is also O(n) time but builds copies of the text, so it uses O(n) extra space. State this trade-off when explaining a solution.

### Anagrams by Counting

Two words are **anagrams** when they contain the same letters with the same counts. Sorting both words and comparing them works in O(n log n). Counting works in O(n): add 1 to a letter's count for each occurrence in the first word and subtract 1 for each occurrence in the second. The words are anagrams if every count ends at 0.

![Counting letters to test anagrams. Each letter of listen adds 1 to its slot, so e, i, l, n, s and t each hold 1. Each letter of silent subtracts 1, and every slot ends at 0, so they are anagrams. For rat and car the slots for c and t end at -1 and 1, so they are not.](images/anagram-counts.svg)

```python
def is_anagram(first, second):      # lowercase letters a to z only
    if len(first) != len(second):
        return False
    counts = [0] * 26                 # one slot per letter a to z
    for char in first:
        counts[ord(char) - ord("a")] += 1
    for char in second:
        counts[ord(char) - ord("a")] -= 1
    return all(count == 0 for count in counts)

print(is_anagram("listen", "silent"), is_anagram("rat", "car"))
print(sorted("listen") == sorted("silent"))
```

Output:

```
True False
True
```

The count list always has 26 slots, independent of the word length, so the extra space is O(1). Topic 3 solves the same problem with `collections.Counter`, which works for any characters.

### Reversing Words

To reverse the order of words in a sentence, split it into words, reverse the list and join it with single spaces. `split()` with no argument splits on any run of whitespace and discards leading and trailing whitespace.

```python
def reverse_words(text):
    return " ".join(reversed(text.split()))

print(reverse_words("  the sky   is blue "))
```

Output:

```
blue is sky the
```

O(n) time and O(n) space for the list of words.

---

## 13. Worked Problem: Best Time to Buy and Sell

![Prices 7, 1, 5, 3, 6, 4 over six days. Under each day are the lowest price so far, the profit from selling that day, and the best profit so far. The lowest price drops to 1 on day 1; selling on day 4 at 6 gives the best profit, 5.](images/buy-sell.svg)

**Problem.** `prices[i]` is the price of a share on day `i`. Buy on one day and sell on a later day. Return the largest possible profit, or 0 if no profit is possible.

**Examples.** `[7, 1, 5, 3, 6, 4]` gives 5: buy at 1, sell at 6. `[7, 6, 4, 3, 1]` gives 0: the price only falls.

**Brute force.** Try every buy day with every later sell day: O(n^2) pairs, too slow for 100,000 days.

**Better approach.** Scan the days once. If the share is sold today, the best buy day is the cheapest day so far. Two variables are enough: `lowest`, the minimum price seen so far, and `best`, the largest profit seen so far.

```python
def max_profit(prices):
    lowest = prices[0]
    best = 0
    for price in prices:
        lowest = min(lowest, price)       # the cheapest buy price so far
        best = max(best, price - lowest)  # profit if we sell today
    return best

print(max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit([7, 6, 4, 3, 1]))
```

Output:

```
5
0
```

**Complexity.** O(n) time, O(1) extra space. **Edge cases:** a single day gives 0, and constant prices give 0. The general pattern: **"the best pair with i before j" can often be solved by tracking the best value seen so far.**

---

## 14. Worked Problem: Product of Array Except Self

![For nums 2, 3, 4, 5, pass 1 fills the product of everything to the left of each slot, 1, 2, 6, 24. Pass 2 multiplies by the product of everything to the right, 60, 20, 5, 1. The answer is 60, 40, 30, 24. For index 1 that is 2 x 20, everything except the 3.](images/product-except-self.svg)

**Problem.** Return a list where element `i` is the product of every number except `nums[i]`. Division is not allowed, and the solution must be O(n).

**Example.** `[2, 3, 4, 5]` gives `[60, 40, 30, 24]`. For example, 40 is 2 x 4 x 5.

**Brute force.** For each `i`, multiply all the other numbers: O(n^2). Multiplying everything and dividing by `nums[i]` is O(n), but division is not allowed, and it fails when an element is 0.

**Better approach.** The product of everything except `nums[i]` equals the product of everything **left** of `i` times the product of everything **right** of `i`. These are prefix products, the multiplicative version of the prefix sums in Section 8. One pass from the left and one from the right compute them.

```python
def product_except_self(nums):
    n = len(nums)
    answer = [1] * n
    left = 1
    for i in range(n):                 # pass 1: the product of everything to the left
        answer[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):     # pass 2: times the product of everything to the right
        answer[i] *= right
        right *= nums[i]
    return answer

print(product_except_self([2, 3, 4, 5]))
print(product_except_self([1, 2, 0, 4]))
```

Output:

```
[60, 40, 30, 24]
[0, 0, 8, 0]
```

**Complexity.** Two passes: O(n) time. Apart from the output list, only two variables: O(1) extra space. A zero needs no special case, because no division takes place.

---

## 15. Big O of Array and String Operations

| Operation | List | String |
|---|---|---|
| Read by index: `a[i]`, `a[-1]` | O(1) | O(1) |
| Change by index: `a[i] = x` | O(1) | not allowed: build a new string, O(n) |
| `append(x)` at the end | O(1) amortized, O(n) worst case on a resize | not allowed |
| `pop()` from the end | O(1) | not allowed |
| `insert(i, x)`, `pop(i)`, `remove(x)` | O(n) | not allowed |
| Slice `a[i:j]` | O(j - i) | O(j - i) |
| `x in a`, `a.index(x)`, `a.count(x)` | O(n) | O(n) for one character; a substring search of length m is usually close to O(n) but can be slower |
| `len(a)` | O(1) | O(1) |
| Join or concatenate | `a + b` is O(len(a) + len(b)) | `"".join(parts)` is O(total length) |
| `reverse()`, `[::-1]` | O(n) | `[::-1]` is O(n) |
| `sort()`, `sorted()` | O(n log n) | `sorted(s)` is O(n log n) |

### Which pattern fits?

| The problem says | Try |
|---|---|
| "sum of a range", "many range queries" | prefix sums (Section 8) |
| "in place", "O(1) extra space" | swaps with two pointers, read and write pointers (Section 9) |
| "largest sum of a contiguous subarray" | Kadane's algorithm (Section 10) |
| "best pair where i comes before j" | track the best value seen so far (Section 13) |
| "without division", "everything except i" | products from the left and from the right (Section 14) |
| "rotate", "spiral", "transpose" a grid | boundaries, or swaps across the diagonal (Section 11) |
| "anagram", "same letters" | count letters (Section 12, Topic 3) |
| "palindrome" | two pointers from both ends (Section 12) |

---

## 16. Arrays and Strings in Real Software

| Feature | Array or string technique | Cost |
|---|---|---|
| A cinema or flight seat map | a 2-D grid of booked and free seats | O(1) to check a seat |
| "Last 7 days" totals in an analytics dashboard | prefix sums of daily counts | O(1) per range |
| Rotating a photo | transpose and reverse rows | O(pixels) |
| Image filters and game boards | visiting each cell's neighbours | O(rows x cols) |
| Generating a long report, CSV file or HTML page | collect pieces, then `join()` | O(total length) |
| Dropping invalid readings from a large sensor log | read and write pointers in place | O(n), O(1) extra memory |
| Grouping words that are rearrangements of each other | compare letter counts | O(word length) per word |
| Back-testing a buy-then-sell rule on price history | track the lowest price so far | O(n) |

Most array optimisations come from one of two ideas: **carry state forward** (a running total, a minimum price, a best-so-far value) so earlier elements never need to be revisited, or **edit in place with two indexes** so nothing needs to be copied.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `grid = [[0] * 3] * 3` then `grid[0][0] = 1` | every row changes | all three rows are the same list object | `[[0] * 3 for _ in range(3)]` |
| `items[len(items)]` | `IndexError: list index out of range` | the last index is `len(items) - 1` | use `items[-1]` or `items[len(items) - 1]` |
| `name[0] = "J"` on a string | `TypeError: 'str' object does not support item assignment` | strings are immutable | `name = "J" + name[1:]`, or edit `list(name)` and join |
| `for item in items:` then `items.remove(item)` | items are skipped | the list shifts during iteration | build a new list, or use read and write pointers |
| `result += word` in a long loop | slow: O(n^2) | each `+=` may copy the whole string | collect pieces in a list, then `"".join(pieces)` |
| `helper(nums[1:])` in recursion | slow: O(n^2) time and memory | every call copies the rest of the list | pass an index: `helper(nums, i + 1)` |
| `prefix[end] - prefix[start]` for `nums[start..end]` | off by one: misses `nums[end]` | `prefix[i]` is the total before index `i` | `prefix[end + 1] - prefix[start]` |
| `rotate_right(nums, k)` with `k > len(nums)` | `IndexError` or a wrong answer | `k` was not reduced | `k %= len(nums)` first, and handle an empty list |
| `cur = best = 0` in Kadane's algorithm | returns 0 for all-negative input | 0 is not the sum of any non-empty subarray | start both at `nums[0]` |

---

## Summary

```python
items[i]; items[-1]; len(items)                 # O(1): address = start + i x slot size
items.append(item); items.pop()                 # O(1) amortized: nothing shifts
items.insert(i, item); items.pop(i)             # O(n): items after i shift
items[i:j]                                      # O(j - i): a copy. Pass indexes, not slices
grid = [[0] * cols for _ in range(rows)]        # never [[0] * cols] * rows
grid[row][col]                                  # row first, then column
"".join(parts)                                  # O(n). Never += in a long loop
chars = list(text)                              # edit a string as a list, then "".join(chars)

# prefix sums: prefix = [0], then append prefix[-1] + value for each value
# sum(start..end) = prefix[end + 1] - prefix[start]
# rotate right by k: reverse all, reverse first k, reverse the rest. O(n), O(1) space
# move zeroes: read pointer scans, write pointer marks the next free slot
# Kadane: cur = max(today, cur + today); best = max(best, cur)
# rotate 90 clockwise: transpose, then reverse each row
# spiral: top, bottom, left, right boundaries, shrink after each side
# palindrome: i from the left, j from the right. Anagram: count 26 letters
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this print?

```python
grid = [[0] * 2] * 2
grid[1][0] = 5
print(grid)
```

**2.** A list has `n` items. What is the time complexity of `items.insert(0, item)`, and of `items.append(item)`? Why are they different?

**3.** `prefix = [0, 4, 6, 13, 14]` is the prefix sum array of a list `nums`. What is the sum of `nums[1]` to `nums[3]`, both included?

**4.** Why is building a long string with `text += char` in a loop slow, and what should you do instead?

**5.** What does Kadane's algorithm return for `[-1, 3, -2, 5, -7]`, and which subarray gives it?

<details>
<summary>Answers</summary>

1. `[[5, 0], [5, 0]]`. Both slots of the outer list refer to the same row, so changing it through `grid[1]` also changes `grid[0]`.
2. `insert(0, item)` is O(n), because every existing item shifts one slot right. `append(item)` is O(1) amortized, because it fills a spare slot at the end and nothing moves; only the occasional resize copies the list.
3. `prefix[4] - prefix[1] = 14 - 4 = 10`.
4. Strings are immutable, so each `+=` can copy the whole string built so far, which adds up to O(n^2). Append the pieces to a list and call `"".join(pieces)` once: O(n).
5. 6, from the subarray `[3, -2, 5]`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
