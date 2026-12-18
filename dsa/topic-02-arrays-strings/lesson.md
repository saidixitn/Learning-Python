# Topic 2: Arrays and Strings

Arrays and strings are the most common input in coding interviews. Almost every problem hands you a list of numbers or a piece of text. This topic shows what a Python list really looks like in memory, which operations are cheap and which hide a loop, and how 2-D grids and strings are built on the same idea. Then it teaches the techniques that turn slow O(n^2) answers into fast O(n) ones: prefix sums, in-place edits with a read and a write pointer, Kadane's algorithm, and matrix walks. You will finish with three classic interview problems solved step by step, the way you would explain them at a whiteboard.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a Python list stores its items and why indexing is O(1)
- Use positive and negative indexes, and know what slicing costs
- Explain why inserting or deleting in the middle of a list is O(n)
- Build a 2-D grid correctly and avoid the `[[0] * 3] * 3` trap
- Explain why strings cannot change and build long strings with `join()`
- Answer many range-sum questions in O(1) each with a prefix sum array
- Reverse, rotate and compact a list in place with O(1) extra space
- Find the maximum subarray sum with Kadane's algorithm
- Transpose, rotate and walk a matrix in spiral order
- Solve palindrome, anagram and reverse-words problems in O(n)

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Array** | A row of slots of the same size, side by side in memory, each with a number | a Python list |
| **Index** | The position number of a slot, starting at 0 | `row[3]` |
| **Negative index** | A position counted from the end: `-1` is the last item | `row[-1]` |
| **Contiguous** | Stored in one unbroken block, with no gaps | the slots of a list |
| **Reference** | A small value that points to where an object lives in memory | each list slot holds one |
| **Slice** | A copy of part of a sequence | `row[1:4]` |
| **Shift** | Moving every item after a position one slot left or right | what `insert(0, x)` does |
| **2-D grid (matrix)** | A list of rows, where each row is a list | `hall[r][c]` |
| **Aliasing** | Two names, or two slots, that point to the same object | `[[0] * 3] * 3` |
| **Immutable** | Cannot be changed after it is created | a string |
| **Subarray** | A run of items next to each other in a list | `[4, -1, 2]` inside a list |
| **Substring** | A run of characters next to each other in a string | `"sky"` in `"the sky"` |
| **Prefix sum** | The total of all items before a position | `prefix[i] = sum(a[:i])` |
| **In place** | Changing the input directly, with O(1) extra memory | `a.reverse()` |
| **Two pointers** | Two index variables that move through the list in a planned way | `left` and `right` |
| **Kadane's algorithm** | An O(n) way to find the largest sum of any subarray | best run of profit days |
| **Transpose** | Turning rows into columns | `[[1, 2], [3, 4]]` becomes `[[1, 3], [2, 4]]` |
| **Palindrome** | Text that reads the same forwards and backwards | `"level"` |
| **Anagram** | A word made from exactly the same letters as another | `"listen"` and `"silent"` |
| **`ord()` and `chr()`** | Built-in functions that turn a character into its code number, and a code number back into a character | `ord("a")` is `97` |
| **Read and write pointers** | Two indexes into one list: one visits every item, the other marks where the next kept item goes | move zeroes |
| **Maximum subarray** | The subarray with the largest total | `[4, -1, 2, 1]` |

Terms used from earlier: string methods (Day 2); list, slicing, aliasing, nested lists and `split()` (Day 5); `zip()` (Day 9); `all()` (Day 17); `reversed()` and `str.isalnum()` (Day 28); Big O, in place and amortized time (Topic 1).

## Recall

1. What is the time complexity of `my_list.insert(0, x)`, and why?
2. What does `"a-b-c".split("-")` return?
3. After `b = a`, where `a` is a list, you run `b.append(1)`. Does `a` change?

<details>
<summary>Answers</summary>

1. O(n). Every item already in the list moves one slot to the right (Topic 1).
2. The list `['a', 'b', 'c']` (Day 5).
3. Yes. `b = a` does not copy the list; both names point to the same list object (Day 5).

</details>

---

## 1. Seats in a Cinema Row

Picture one row in a cinema. The seats are bolted to the floor side by side, all the same width, and each has a number painted on it: 0, 1, 2 and so on. When your ticket says seat 6, you do not count the seats from the start. You know where the row begins and how wide a seat is, so you walk straight to it.

![A cinema row of seven numbered seats, 0 to 6, holding Asha, Ben, an empty seat, Chen, Dev, an empty seat and Eva. To reach seat 3 you do not walk past the others: start of the row plus 3 times the seat width gives its place in one step. A Python list works the same way.](images/cinema-row.svg)

An **array** works exactly like that row. It is a block of memory split into equal slots, one after another, each with an index. Because every slot has the same size, the computer finds slot `i` with one sum: start of the row plus `i` times the slot width. That is why reading any item by its index is O(1). A Python list is an array that can also grow at the end.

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

`len()` is O(1) because the list stores its length. `row[3]` is O(1) because of the sum above. `count()` is O(n) because it must look at every seat.

### How a Python List Is Stored

A Python list does not keep its items inside its own slots. Each slot holds a **reference**, a small fixed-size value that points to an object somewhere else in memory. That is how one list can hold a number, a string and another list at the same time: the slots are all the same size even though the objects are not.

![The list seats is one block of four equal slots side by side. Each slot holds an arrow, called a reference, to an object stored elsewhere. Slots 0 and 1 both point to the same string Asha, slot 2 points to the number 42 and slot 3 points to another list [1, 2].](images/list-memory.svg)

The slots themselves are **contiguous**: one unbroken block with no gaps. Many slots can point to the same object.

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

Remember this picture of slots holding arrows. It explains the 2-D grid trap in Section 5.

---

## 2. Indexing and Negative Indexing

Every slot has two indexes. Counting from the front, the first slot is `0` and the last is `len(row) - 1`. Counting from the back, the last slot is `-1`, the one before it is `-2`, and the first is `-len(row)`. Python turns a negative index `-k` into `len(row) - k`, so both are O(1).

![Five names, Asha to Eva, with two numbers on each slot. Counting from the front the indexes are 0 to 4. Counting from the back they are minus 5 to minus 1, so row[-1] is Eva, the same slot as row[4]. row[5] is past the end and raises IndexError.](images/neg-index.svg)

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

An index past either end raises an error. Interview code often fails here on an empty list or on the last item, so test both edges.

```python
try:
    print(row[5])
except IndexError as e:
    print("IndexError:", e)
```

Output:

```
IndexError: list index out of range
```

Real-world example: an app showing "your last 3 orders" reads `orders[-3:]`, so it does not need to know how many orders there are.

---

## 3. Slicing and Its Cost

A **slice** such as `row[1:4]` builds a brand-new list and copies the references from index 1 up to, but not including, index 4. Copying `k` references takes O(k) time and O(k) extra space. Changing the slice does not change the original.

![The list row holds six names. The slice row[1:4] takes the items at indexes 1, 2 and 3, Ben, Chen and Dev, and copies them into a brand-new list called middle. Copying k items costs O(k) time and O(k) space, and the original list is unchanged.](images/slice-copy.svg)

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

Slicing looks free because it is one short expression. It is not. A common interview mistake is slicing inside a loop or a recursive call, which copies the list again and again:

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

Rule for interviews: pass **index boundaries** (`lo`, `hi`) instead of slices when a function calls itself or runs in a loop.

---

## 4. Inserting and Deleting in the Middle

Back in the cinema, a latecomer wants seat 2 in a full row. Everyone from seat 2 onwards must stand up and move one seat to the right. If the row has 300 seats and the latecomer wants seat 0, all 300 people move. A list does the same: `insert(i, x)` shifts every item from `i` to the end one slot right, and `pop(i)` shifts every item after `i` one slot left.

![Inserting Zara at index 2 of Asha, Ben, Chen, Dev, Eva. Step 1: Chen, Dev and Eva each move one slot to the right, leaving slot 2 free. Step 2: Zara is written into slot 2. Inserting at index i moves n minus i items, so insert(0, x) moves all of them.](images/insert-shift.svg)

```python
row = ["Asha", "Ben", "Chen", "Dev", "Eva"]
row.insert(2, "Zara")          # Chen, Dev and Eva each move one seat right
print(row)
row.pop(1)                     # Zara, Chen, Dev and Eva each move one seat left
print(row)
row.append("Farah")            # nobody moves: O(1) amortized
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
| `append(x)`, `pop()` | none | O(1) |
| `insert(i, x)`, `pop(i)` | `n - i` | O(n - i), so O(n) in the worst case |
| `insert(0, x)`, `pop(0)` | all `n` | O(n) |
| `remove(x)` | finds `x` first, then shifts | O(n) |

### Removing Many Items

Removing items one at a time inside a loop shifts the list again for every removal, which is O(n^2). Build a new list of the items you keep instead. That is one pass, O(n).

```python
scores = [70, 0, 85, 0, 0, 90, 60]
kept = [s for s in scores if s != 0]       # O(n): one pass, no shifting
print(kept)
```

Output:

```
[70, 85, 90, 60]
```

Section 9 shows how to do the same job in place, without a second list.

---

## 5. 2-D Grids: Lists of Lists

A whole cinema hall is a grid: rows of seats. In Python a grid is a list of rows, and each row is a list. `hall[r][c]` means "row `r`, seat `c`". The first index picks the row, the second picks the seat inside it. Grids appear in many interview problems: game boards, maps, images and spreadsheets.

![The cinema hall as a grid. The outer list hall has three slots, one per row, and each slot points to a row list of six seats holding 1 for booked or 0 for free. hall[1] picks row 1, then [3] picks seat 3 in that row. Visiting every cell costs O(rows times cols).](images/grid-hall.svg)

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

Visiting every cell is O(rows x cols). Many grid problems ask you to look at the cells next to a cell: up, down, left and right. Keep the four moves in a tuple and check the edges before you step:

```python
def neighbours(grid, r, c):
    result = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):     # up, down, left, right
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            result.append((nr, nc))
    return result

print(neighbours(hall, 0, 0))
print(neighbours(hall, 1, 2))
```

Output:

```
[(1, 0), (0, 1)]
[(0, 2), (2, 2), (1, 1), (1, 3)]
```

The corner cell has only two neighbours. Topic 12 uses this same helper to explore maps and count islands.

### The Aliasing Trap

`[0] * 3` makes a list of three zeros. So it is tempting to make a 3 by 3 grid with `[[0] * 3] * 3`. But `* 3` copies the **reference** to the row, not the row. The outer list ends up with three slots pointing to one single row object, so a change to one row shows up in all three.

![Left: [[0] * 3] * 3 makes an outer list whose three slots all point to one single row, so setting bad[0][0] to 9 shows a 9 in every row. Right: the list comprehension builds a new row for each slot, so only the first row changes.](images/alias-trap.svg)

```python
bad = [[0] * 3] * 3              # three references to ONE row
bad[0][0] = 9
print(bad)

good = [[0] * 3 for _ in range(3)]   # a new row each time round the loop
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

`[0] * 3` on its own is safe, because numbers are immutable: you never change a 0, you only replace it. Always build grids with a list comprehension.

---

## 6. Strings Are Immutable Sequences

A string is a sequence of characters. You can index it, slice it and loop over it just like a list, and `s[i]` is O(1). The big difference is that a string is **immutable**: once it exists, it can never change. Every "change" builds a new string.

![The string ticket holds SEAT-A7. Trying ticket[5] = B raises TypeError because strings cannot change. Instead a new string fixed is built: the first five characters and the last one are copied and a new B goes in the middle. ticket itself is unchanged.](images/string-immutable.svg)

```python
ticket = "SEAT-A7"
print(ticket[0], ticket[-2:], len(ticket))
try:
    ticket[5] = "B"
except TypeError as e:
    print("TypeError:", e)
fixed = ticket[:5] + "B" + ticket[6:]       # builds a new string
print(fixed, ticket)
```

Output:

```
S A7 7
TypeError: 'str' object does not support item assignment
SEAT-B7 SEAT-A7
```

Building a new string costs O(n), because every character is copied. When you need many edits, turn the string into a list of characters, edit the list in place, and join it back once at the end:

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

Every character has a code number. The built-in function **`ord()`** returns the code number of a character, and **`chr()`** does the reverse: it turns a code number back into a character. The lowercase letters `a` to `z` have the codes 97 to 122, one after another, so `ord(ch) - ord("a")` turns a lowercase letter into a number from 0 to 25. Section 12 uses it to count letters in a list of 26 slots.

Real-world example: a text editor does not store a document as one Python-style string. It uses structures that can change in the middle cheaply, because users type in the middle all day.

---

## 7. Building Strings with join

Because strings cannot change, `s = s + piece` copies the whole of `s` every time. Adding `n` single characters this way copies 1 + 2 + 3 + ... + n characters, which is about `n^2 / 2`. That is O(n^2).

![Left: building ABCD with s = s + piece copies the whole string every time: 1, then 2, then 3, then 4 characters, which adds up to about n squared over 2 copies. Right: join takes the list of pieces A, B, C and D and copies each one once into a single result, which is O(n).](images/join-vs-plus.svg)

`"sep".join(pieces)` first adds up the lengths of all the pieces, makes one string of exactly that size, and copies each piece in once. That is O(total length).

```python
seats = ["A1", "A2", "A3", "B1"]
print(", ".join(seats))

parts = []
for r in "AB":
    for c in range(1, 4):
        parts.append(f"{r}{c}")     # append is O(1)
print("-".join(parts))              # one O(n) join at the end
```

Output:

```
A1, A2, A3, B1
A1-A2-A3-B1-B2-B3
```

How much copying does `+=` do for a 1,000-character string built one character at a time?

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

CPython, the standard Python from python.org, can sometimes grow a string in place and hide this cost, but other Python implementations cannot, and interviewers expect you to know the rule: **collect pieces in a list, join once.**

---

## 8. Prefix Sums

A cinema records how many tickets it sold each day. The manager keeps asking: "How many did we sell from day 2 to day 5?" Adding up the days each time is O(n) per question. With 100,000 days and 100,000 questions, that is 10 billion steps.

![Daily ticket sales 12, 7, 3, 9, 15, 4, 8 and their prefix sum array 0, 12, 19, 22, 31, 46, 50, 58, where each prefix value is the one before plus that day's sales. The total of days 2 to 5, highlighted, is prefix[6] minus prefix[2], which is 50 minus 19, 31: one subtraction.](images/prefix-sums.svg)

A **prefix sum** array fixes this. `prefix[i]` holds the total of the first `i` days, so `prefix[0]` is 0. Build it once in O(n). Then the total from day `l` to day `r`, both included, is one subtraction: everything up to `r` minus everything before `l`.

`sum(l..r) = prefix[r + 1] - prefix[l]`

```python
sales = [12, 7, 3, 9, 15, 4, 8]
prefix = [0]
for s in sales:
    prefix.append(prefix[-1] + s)
print(prefix)

def range_sum(l, r):             # total of sales[l..r], both ends included
    return prefix[r + 1] - prefix[l]

print(range_sum(2, 5), sum(sales[2:6]))
print(range_sum(0, 6), range_sum(3, 3))
```

Output:

```
[0, 12, 19, 22, 31, 46, 50, 58]
31 31
58 9
```

Cost: O(n) time and O(n) space to build, then O(1) per question. The prefix array has one more item than the input, and the extra `0` at the front means `l = 0` needs no special case.

`itertools.accumulate()` builds the same running totals for you:

```python
from itertools import accumulate
print(list(accumulate(sales, initial=0)))
```

Output:

```
[0, 12, 19, 22, 31, 46, 50, 58]
```

Interview signal: "sum of a subarray" or "many range questions" means prefix sums. Topic 3 combines a prefix sum with a hash map to count subarrays with a given total.

---

## 9. In-Place Reverse and Rotate

![Rotating 1 to 7 right by 3 with three reversals. Reverse the whole list to get 7 6 5 4 3 2 1. Reverse the first 3 to get 5 6 7 4 3 2 1. Reverse the rest to get 5 6 7 1 2 3 4. O(n) time and O(1) extra space.](images/rotate-reversal.svg)

**In place** means changing the list you were given, using only a few extra variables: O(1) extra space. Interviewers often add "do it in place" to stop you from simply building a new list.

To rotate a list right by `k` steps, the last `k` items move to the front. Think of a carousel on a music app that scrolls by 3 cards. The slicing answer `a[-k:] + a[:-k]` is correct but uses O(n) extra space. The in-place trick uses three reversals:

1. Reverse the whole list. The last `k` items are now at the front, but backwards.
2. Reverse the first `k` items to put them back in order.
3. Reverse the rest to put them back in order.

```python
def reverse_range(a, lo, hi):
    while lo < hi:
        a[lo], a[hi] = a[hi], a[lo]
        lo += 1
        hi -= 1

def rotate_right(a, k):
    n = len(a)
    if n == 0:
        return
    k %= n                          # rotating by n changes nothing
    reverse_range(a, 0, n - 1)      # 7 6 5 4 3 2 1
    reverse_range(a, 0, k - 1)      # 5 6 7 | 4 3 2 1
    reverse_range(a, k, n - 1)      # 5 6 7 | 1 2 3 4

nums = [1, 2, 3, 4, 5, 6, 7]
rotate_right(nums, 3)
print(nums)
```

Output:

```
[5, 6, 7, 1, 2, 3, 4]
```

Each item is swapped at most twice, so this is O(n) time and O(1) extra space. `k %= n` handles a `k` larger than the list: rotating 7 items by 10 is the same as rotating by 3.

### Move Zeroes

A warehouse shelf has boxes and empty spaces, written as 0. Push all the empty spaces to the end and keep the boxes in their original order, without a second shelf. Use two pointers: `read` visits every slot, and `write` marks where the next box should go. When `read` finds a box, swap it into `write` and move `write` forward.

![Moving zeroes to the end of 0 4 0 0 7 2 0 5. The read pointer r visits every slot; the write pointer w marks where the next non-zero goes. When r finds 4, 7, 2 and then 5, each is swapped into slot w, which then moves on. The result is 4 7 2 5 0 0 0 0.](images/move-zeroes.svg)

```python
def move_zeroes(a):
    write = 0                       # the next place for a non-zero
    for read in range(len(a)):
        if a[read] != 0:
            a[write], a[read] = a[read], a[write]
            write += 1

shelf = [0, 4, 0, 0, 7, 2, 0, 5]
move_zeroes(shelf)
print(shelf)
```

Output:

```
[4, 7, 2, 5, 0, 0, 0, 0]
```

O(n) time, O(1) space. The **read and write pointer** pattern also removes duplicates from a sorted list and filters items in place. Topic 4 covers more two-pointer patterns.

---

## 10. Kadane's Maximum Subarray

A food stall records its profit or loss each day. The owner asks: "Which run of days in a row made the most money?" That is the **maximum subarray** problem, and it is one of the most asked array questions.

![Kadane's algorithm on the daily profits -2, 1, -3, 4, -1, 2, 1, -5, 4. Under each day, cur is the best run ending that day and best is the best seen so far. On days 1 and 3 the old run was worse than the day alone, so a new run starts. best reaches 6 with the run 4, -1, 2, 1.](images/kadane.svg)

The brute force tries every start and every end: O(n^2) pairs. Kadane's algorithm does it in one pass with one question per day: **is it better to add today to the current run, or to start a new run today?** If the run so far is negative, it can only drag today down, so start again.

- `cur` = the best total of a run that ends today = `max(x, cur + x)`
- `best` = the best `cur` seen on any day

```python
def max_subarray(nums):
    cur = best = nums[0]
    for i in range(1, len(nums)):
        x = nums[i]
        cur = max(x, cur + x)        # extend the run, or start again here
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

The best run is `[4, -1, 2, 1]`, which adds up to 6. When every day is a loss, the answer is the smallest loss, `-1`, because the run must contain at least one day. Watch `cur` and `best` change day by day:

```python
cur = best = profit[0]
print(f"{'x':>3} {'cur':>4} {'best':>5}")
print(f"{profit[0]:>3} {cur:>4} {best:>5}")
for x in profit[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)
    print(f"{x:>3} {cur:>4} {best:>5}")
```

Output:

```
  x  cur  best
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

O(n) time, O(1) space. Kadane's algorithm is a tiny example of dynamic programming (Topic 13): each day's answer is built from the day before.

---

## 11. Matrix Traversal: Transpose and Spiral

To **transpose** a grid is to turn its rows into columns. A shop's sales table with one row per shop and one column per day becomes one row per day and one column per shop. Cell `[r][c]` moves to `[c][r]`.

![Rotating a 3 by 3 image 90 degrees clockwise in two steps. The original has rows 1 2 3, 4 5 6, 7 8 9. Transposing swaps rows and columns, so the top row 1 2 3 becomes the left column. Reversing each row then moves it to the right column, giving 7 4 1, 8 5 2, 9 6 3.](images/rotate-matrix.svg)

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
t = [[grid[r][c] for r in range(len(grid))] for c in range(len(grid[0]))]
print(t)
print([list(col) for col in zip(*grid)])
```

Output:

```
[[1, 4], [2, 5], [3, 6]]
[[1, 4], [2, 5], [3, 6]]
```

The `*` in `zip(*grid)` unpacks the list, so the call is the same as `zip(grid[0], grid[1])`: each row becomes a separate argument. `zip()` then pairs up the first items of the rows, then the second items, and so on. Both versions are O(rows x cols).

A classic interview question: rotate a square image 90 degrees clockwise, in place. The trick is two simple steps: transpose (swap across the diagonal), then reverse each row.

```python
def rotate_90(m):                    # square matrix, in place
    n = len(m)
    for r in range(n):
        for c in range(r + 1, n):    # only above the diagonal, or you swap twice
            m[r][c], m[c][r] = m[c][r], m[r][c]
    for row in m:
        row.reverse()

img = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_90(img)
for row in img:
    print(row)
```

Output:

```
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```

O(n^2) time for an n by n image, which is the size of the input, and O(1) extra space.

### Spiral Order

Spiral order walks around the outside of the grid clockwise, then around the next ring inwards, like peeling an onion. Keep four boundaries: `top`, `bottom`, `left` and `right`. Walk along the top row, then down the right column, then back along the bottom row, then up the left column. After each walk, move that boundary inwards by one.

![Spiral order on a 3 by 4 grid numbered 1 to 12. The path goes right along the top row 1 to 4, down the right column to 8 and 12, left along the bottom row to 9, up to 5, then around the inner ring 6 and 7. After each side, that boundary moves one step inwards.](images/spiral.svg)

```python
def spiral(m):
    out = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):          # along the top row
            out.append(m[top][c])
        top += 1
        for r in range(top, bottom + 1):          # down the right column
            out.append(m[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):  # back along the bottom row
                out.append(m[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):  # up the left column
                out.append(m[r][left])
            left += 1
    return out

board = [[1, 2, 3, 4],
         [5, 6, 7, 8],
         [9, 10, 11, 12]]
print(spiral(board))
```

Output:

```
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

The two `if` checks stop the walk from visiting a row or column twice when the grid is not square. Every cell is visited once: O(rows x cols) time, and O(1) extra space apart from the output.

---

## 12. Common String Problems

Three string questions come up again and again. Each has a slow answer and an O(n) answer.

![Two pointers check Never odd or even. i starts at the left and j at the right. Spaces are skipped, and each pair of letters compared, N and n, e and e, v and v, e and e, r and r, o and o, d and d, matches, so it is a palindrome. In race a car the fourth pair, e and a, differs, so the answer is False.](images/palindrome.svg)

A **palindrome** reads the same both ways, ignoring spaces, punctuation and case. Put one pointer at each end. Skip anything that is not a letter or digit, compare the two characters, and move both pointers inwards.

```python
def is_palindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        elif s[i].lower() != s[j].lower():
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

O(n) time, O(1) space. The short answer, `clean == clean[::-1]`, is also O(n) time but builds two copies, so it uses O(n) space. Say this trade-off out loud in an interview.

### Anagrams by Counting

Two words are anagrams when they use the same letters the same number of times. Sorting both words and comparing works, but costs O(n log n). Counting is O(n): add 1 for each letter of the first word and take away 1 for each letter of the second. If every count ends at 0, the words match.

![Counting letters to test anagrams. Each letter of listen adds 1 to its slot, so e, i, l, n, s and t each hold 1. Each letter of silent takes 1 away, and every slot ends at 0, so they are anagrams. For rat and car the slots for c and t end at minus 1 and 1, so they are not.](images/anagram-counts.svg)

```python
def is_anagram(a, b):
    if len(a) != len(b):
        return False
    counts = [0] * 26                 # one slot per letter a to z
    for ch in a:
        counts[ord(ch) - ord("a")] += 1
    for ch in b:
        counts[ord(ch) - ord("a")] -= 1
    return all(c == 0 for c in counts)

print(is_anagram("listen", "silent"), is_anagram("rat", "car"))
print(sorted("listen") == sorted("silent"))
```

Output:

```
True False
True
```

The count list always has 26 slots, whatever the length of the words, so the extra space is O(1). Topic 3 does the same job with a `Counter`, which works for any characters.

### Reversing Words

To reverse the order of words, split the text into words, reverse the list and join it. `split()` with no argument also removes extra spaces.

```python
def reverse_words(s):
    return " ".join(reversed(s.split()))

print(reverse_words("  the sky   is blue "))
```

Output:

```
blue is sky the
```

O(n) time and O(n) space for the list of words.

---

## 13. Worked Problem: Best Time to Buy and Sell

![Prices 7, 1, 5, 3, 6, 4 over six days. Under each day are the lowest price so far, the profit if you sell that day, and the best profit so far. The lowest price drops to 1 on day 1; selling on day 4 at 6 gives the best profit, 5.](images/buy-sell.svg)

**Problem.** `prices[i]` is the price of a share on day `i`. Buy on one day and sell on a later day. Return the largest profit, or 0 if no profit is possible.

**Examples.** `[7, 1, 5, 3, 6, 4]` gives 5: buy at 1, sell at 6. `[7, 6, 4, 3, 1]` gives 0: the price only falls.

**Brute force.** Try every buy day with every later sell day. That is O(n^2) pairs, too slow for 100,000 days.

**Better idea.** Walk through the days once. If you sell today, the best buy day is the cheapest day so far. So keep two numbers: `lowest`, the cheapest price seen so far, and `best`, the best profit seen so far.

```python
def max_profit(prices):
    lowest = prices[0]
    best = 0
    for p in prices:
        lowest = min(lowest, p)           # the cheapest day to buy so far
        best = max(best, p - lowest)      # what if we sell today?
    return best

print(max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit([7, 6, 4, 3, 1]))
```

Output:

```
5
0
```

**Complexity.** O(n) time, O(1) space. **Test the edges:** one day only gives 0, and prices that never change give 0. The pattern to remember: **"the best pair with i before j" can often be solved by keeping the best value seen so far.**

---

## 14. Worked Problem: Product of Array Except Self

![For nums 2, 3, 4, 5, pass 1 fills the product of everything to the left of each slot, 1, 2, 6, 24. Pass 2 multiplies by the product of everything to the right, 60, 20, 5, 1. The answer is 60, 40, 30, 24. For index 1 that is 2 times 20, everything except the 3.](images/product-except-self.svg)

**Problem.** Return a list where item `i` is the product of every number except `nums[i]`. You may not use division, and it must be O(n).

**Example.** `[2, 3, 4, 5]` gives `[60, 40, 30, 24]`. For example, 40 is 2 x 4 x 5.

**Brute force.** For each `i`, multiply all the other numbers: O(n^2). Multiplying everything and dividing by `nums[i]` is O(n), but it is not allowed, and it breaks when a number is 0.

**Better idea.** The product of everything except `nums[i]` is (the product of everything **left** of `i`) times (the product of everything **right** of `i`). These are prefix products, just like the prefix sums of Section 8. Make one pass from the left and one from the right.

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

**Complexity.** Two passes: O(n) time. Apart from the answer list, only two variables: O(1) extra space. A zero needs no special case, because no division happens.

---

## 15. Big O of Array and String Operations

| Operation | List | String |
|---|---|---|
| Read by index: `a[i]`, `a[-1]` | O(1) | O(1) |
| Change by index: `a[i] = x` | O(1) | not allowed: build a new string, O(n) |
| `append(x)`, `pop()` at the end | O(1) amortized | not allowed |
| `insert(i, x)`, `pop(i)`, `remove(x)` | O(n) | not allowed |
| Slice `a[i:j]` | O(j - i) | O(j - i) |
| `x in a`, `a.index(x)`, `a.count(x)` | O(n) | O(n) for one character; longer patterns can cost more |
| `len(a)` | O(1) | O(1) |
| Join or concatenate | `a + b` is O(a + b) | `"".join(parts)` is O(total length) |
| `reverse()`, `[::-1]` | O(n) | `[::-1]` is O(n) |
| `sort()`, `sorted()` | O(n log n) | `sorted(s)` is O(n log n) |

### Which pattern fits?

| The problem says | Try |
|---|---|
| "sum of a range", "many range queries" | prefix sums (Section 8) |
| "in place", "O(1) extra space" | swap with two pointers, read and write pointers (Section 9) |
| "largest sum of a contiguous subarray" | Kadane's algorithm (Section 10) |
| "best pair where i comes before j" | keep the best value seen so far (Section 13) |
| "without division", "everything except i" | products from the left and from the right (Section 14) |
| "rotate", "spiral", "transpose" a grid | boundaries or swap across the diagonal (Section 11) |
| "anagram", "same letters" | count letters (Section 12, Topic 3) |
| "palindrome" | two pointers from both ends (Section 12) |

---

## 16. Arrays and Strings in Real Software

| Feature | Array or string idea | Cost |
|---|---|---|
| A cinema seat map | a 2-D grid of booked and free seats | O(1) to check a seat |
| "Last 7 days" chart on a fitness app | prefix sums of daily steps | O(1) per range |
| Rotating a photo on a phone | transpose and reverse rows | O(pixels) |
| Image filters and game boards | visiting each cell's neighbours | O(rows x cols) |
| Building a long report or web page | collect pieces, then `join()` | O(total length) |
| Trimming empty entries from a log | read and write pointers in place | O(n), no extra memory |
| Spell-check "did you mean" with swapped letters | compare letter counts | O(word length) |
| Stock app "best time to buy" | track the lowest price so far | O(n) |

Most array speed-ups come from one of two moves: **remember something as you go** (a prefix total, a lowest price, a running best) so you never look back, or **edit in place with two pointers** so you never copy.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `grid = [[0] * 3] * 3` then `grid[0][0] = 1` | every row changes | all three rows are the same list object | `[[0] * 3 for _ in range(3)]` |
| `a[len(a)]` | `IndexError: list index out of range` | the last index is `len(a) - 1` | use `a[-1]` or `a[len(a) - 1]` |
| `s[0] = "J"` on a string | `TypeError: 'str' object does not support item assignment` | strings are immutable | `s = "J" + s[1:]`, or edit `list(s)` and join |
| `for x in a:` then `a.remove(x)` | items are skipped | the list shifts under the loop | build a new list, or use read and write pointers |
| `result += word` in a long loop | slow: O(n^2) | each `+=` copies the whole string | collect pieces in a list, then `"".join(pieces)` |
| `helper(nums[1:])` in recursion | slow: O(n^2) and O(n^2) memory | every call copies the rest of the list | pass an index: `helper(nums, i + 1)` |
| `prefix[r] - prefix[l]` for `a[l..r]` | off by one: misses `a[r]` | `prefix[i]` is the total before index `i` | `prefix[r + 1] - prefix[l]` |
| `rotate_right(a, k)` with `k > len(a)` | `IndexError` or a wrong answer | `k` was not reduced | `k %= len(a)` first, and handle an empty list |
| `cur = best = 0` in Kadane's algorithm | returns 0 for all-negative input | 0 is not the sum of any subarray | start both at `nums[0]` |

---

## Summary

```python
a[i]; a[-1]; len(a)                      # O(1): index = start + i x slot size
a.append(x); a.pop()                     # O(1) amortized: nothing shifts
a.insert(i, x); a.pop(i); a.remove(x)    # O(n): items after i shift
a[i:j]                                   # O(j - i): a copy. Pass indexes, not slices
grid = [[0] * cols for _ in range(rows)] # never [[0] * cols] * rows
grid[r][c]                               # row first, then column
"".join(parts)                           # O(n). Never += in a long loop
list(s) ... "".join(chars)               # edit a string as a list

prefix = [0]; prefix.append(prefix[-1] + x)   # then sum(l..r) = prefix[r + 1] - prefix[l]
# rotate right by k: reverse all, reverse first k, reverse the rest. O(n), O(1) space
# move zeroes: read pointer scans, write pointer marks the next free slot
# Kadane: cur = max(x, cur + x); best = max(best, cur)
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

**2.** A list has `n` items. What is the time complexity of `a.insert(0, x)`, and of `a.append(x)`? Why are they different?

**3.** `prefix = [0, 4, 6, 13, 14]` is the prefix sum array of a list `a`. What is the sum of `a[1]` to `a[3]`, both included?

**4.** Why is building a long string with `s += ch` in a loop slow, and what should you do instead?

**5.** What does Kadane's algorithm return for `[-1, 3, -2, 5, -7]`, and which subarray gives it?

<details>
<summary>Answers</summary>

1. `[[5, 0], [5, 0]]`. Both slots of the outer list point to the same row, so changing it through `grid[1]` also changes `grid[0]`.
2. `insert(0, x)` is O(n), because every item shifts one slot right. `append(x)` is O(1) amortized, because it fills a spare slot at the end and nothing moves.
3. `prefix[4] - prefix[1] = 14 - 4 = 10`.
4. Strings are immutable, so each `+=` copies the whole string so far, which adds up to O(n^2). Append the pieces to a list and call `"".join(pieces)` once: O(n).
5. 6, from the subarray `[3, -2, 5]`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
