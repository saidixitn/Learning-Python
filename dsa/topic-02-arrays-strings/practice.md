# Topic 2: Practice

## Instructions

- Type every line yourself rather than copying and pasting; writing the code is how the patterns become familiar.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 2 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Sketch the input on paper first: the list with its indexes, and how each index moves at every step.

---

## Level 1: Fundamentals

### Exercise 1: Step counter ranges

A fitness tracker stores the number of steps recorded each day, and a dashboard needs the total for any range of days. Write two functions:

- `build_prefix(nums)` returns the prefix sum list, starting with 0.
- `range_sum(prefix, start, end)` returns the total from day `start` to day `end`, both included, in O(1).

```python
steps = [4200, 8100, 6000, 3500, 9900, 7300, 5000]
prefix = build_prefix(steps)
print(prefix)
print(range_sum(prefix, 0, 6))
print(range_sum(prefix, 2, 4))
print(range_sum(prefix, 5, 5))
```

Expected output:

```
[0, 4200, 12300, 18300, 21800, 31700, 39000, 44000]
44000
19400
7300
```

<details><summary>Hint 1</summary>

Start the prefix list with `[0]`. For each number, append the last prefix value plus that number. The prefix list ends up one longer than the input.
</details>

<details><summary>Hint 2</summary>

`prefix[i]` is the total of everything before index `i`. So the total of `start..end` is everything before `end + 1` minus everything before `start`.
</details>

---

### Exercise 2: Rotate a playlist left, in place

A music player rotates its queue so that playback starts from the song at index `k`. Write `rotate_left(nums, k)`. It moves the first `k` items to the end, in place, with O(1) extra space, and returns nothing. Slicing such as `nums[k:] + nums[:k]` is not allowed. It must work when `k` is larger than the list, and on an empty list.

```python
songs = ["intro", "rain", "drive", "home", "outro"]
rotate_left(songs, 2)
print(songs)
nums = [1, 2, 3, 4, 5, 6]
rotate_left(nums, 8)
print(nums)
empty = []
rotate_left(empty, 3)
print(empty)
```

Expected output:

```
['drive', 'home', 'outro', 'intro', 'rain']
[3, 4, 5, 6, 1, 2]
[]
```

<details><summary>Hint 1</summary>

Write a helper `reverse_range(nums, lo, hi)` that swaps from both ends inwards. Rotating left uses the same three reversals as rotating right, in a different order.
</details>

<details><summary>Hint 2</summary>

Try it on paper with `[1, 2, 3, 4, 5]` and `k = 2`; the goal is `[3, 4, 5, 1, 2]`. The three reversals are of the first `k` items, of the rest, and of the whole list. Test which order gives the goal. Reduce `k` with `k %= n` first, but only when `n` is not 0.
</details>

---

### Exercise 3: Seat map

A booking system stores the seats of a hall as a 2-D grid. Write three functions:

- `make_hall(rows, cols)` returns a grid of `"."` strings: `rows` lists of `cols` seats each.
- `book(hall, row, col)` marks that seat `"X"` and returns `True`. It returns `False`, and changes nothing, if the seat is already taken or outside the hall.
- `show(hall)` prints each row on its own line, with a space between seats. It returns nothing.

```python
hall = make_hall(3, 5)
print(book(hall, 0, 0), book(hall, 1, 2), book(hall, 1, 2), book(hall, 3, 0))
show(hall)
```

Expected output:

```
True True False False
X . . . .
. . X . .
. . . . .
```

<details><summary>Hint 1</summary>

If booking seat `(0, 0)` puts an `X` in every row, you built the grid with `*` on a list of lists. Use a list comprehension that builds a new row each time.
</details>

<details><summary>Hint 2</summary>

Check the bounds before you read the seat: `0 <= row < len(hall)` and `0 <= col < len(hall[0])`. To print a row, use `" ".join(...)` on it.
</details>

---

## Level 2: Application

### Exercise 4: Remove bad readings in place

A sensor writes `-1` when a reading fails. Write `remove_value(nums, value)`. It removes every `value` from `nums` in place, keeps the order of the other items, and returns the number of items kept. If it keeps `kept` items, they must be the first `kept` items of `nums`; what comes after them does not matter. Use O(n) time and O(1) extra space, and do not call `remove()` or `pop()`.

```python
readings = [3, -1, 7, -1, -1, 8, 2, -1]
kept = remove_value(readings, -1)
print(kept, readings[:kept])
same = [5, 5, 5]
kept = remove_value(same, 5)
print(kept, same[:kept])
print(remove_value([1, 2, 3], 9))
```

Expected output:

```
4 [3, 7, 8, 2]
0 []
3
```

<details><summary>Hint 1</summary>

This is the read and write pointer pattern from Move Zeroes. The read pointer visits every item; the write pointer marks where the next kept item goes.
</details>

<details><summary>Hint 2</summary>

You do not need to swap here, because the items after the kept ones do not matter. Copy the kept item to `nums[write]` and move `write` forward. At the end, `write` is the number kept.
</details>

---

### Exercise 5: Where is the best run?

Extend Kadane's algorithm. Write `max_subarray_range(nums)`. It returns a tuple `(best, start, end)`: the largest subarray sum, and the first and last index of that subarray. If two runs have the same sum, return the one found first. `nums` has at least one number.

```python
print(max_subarray_range([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(max_subarray_range([5, -9, 6, -2, 3]))
print(max_subarray_range([-4, -2, -7]))
```

Expected output:

```
(6, 3, 6)
(7, 2, 4)
(-2, 1, 1)
```

<details><summary>Hint 1</summary>

Keep a variable `start` for where the current run began. When starting fresh at `i` is better than extending (`nums[i] > cur + nums[i]`), set `start = i`.
</details>

<details><summary>Hint 2</summary>

Only update `best`, and copy `start` and `i` into the saved answer, when `cur` is strictly greater than `best`. Using `>` instead of `>=` keeps the first run when two tie.
</details>

---

### Exercise 6: Compress a string

**Run-length encoding** replaces each run of a repeated character with the character and the length of the run, so `"aaab"` becomes `"a3b1"`. It is a simple compression method used for data with long runs, such as fax transmissions and simple bitmap images. Write `compress(text)`, which returns the run-length encoding of `text`. If the result is not shorter than `text`, return `text` unchanged. It must run in O(n) time.

```python
print(compress("aaabccdddd"))
print(compress("abc"))
print(compress("zzzzzzzzzzzz"))
print(compress(""))
```

Expected output:

```
a3b1c2d4
abc
z12

```

The last line of the output is empty, because the empty string is printed.

<details><summary>Hint 1</summary>

Walk through the string with an index `i`. From `i`, move a second index `j` forward while `text[j] == text[i]`. The run length is `j - i`. Then jump `i` to `j`.
</details>

<details><summary>Hint 2</summary>

Do not build the result with `+=`. Append each `char + str(count)` piece to a list and `"".join()` it at the end. Compare the lengths last.
</details>

---

## Level 3: Challenge

### Exercise 7: Fill a spiral

Write `spiral_fill(n)`. It returns an `n` by `n` grid (a list of `n` row lists) filled with the numbers 1 to `n * n` in spiral order: along the top, down the right side, back along the bottom, up the left side, and inwards. `spiral_fill(0)` returns `[]`.

```python
for row in spiral_fill(4):
    print(row)
print(spiral_fill(1))
print(spiral_fill(0))
```

Expected output:

```
[1, 2, 3, 4]
[12, 13, 14, 5]
[11, 16, 15, 6]
[10, 9, 8, 7]
[[1]]
[]
```

<details><summary>Hint 1</summary>

Start from a grid of zeros built with a list comprehension. Use the four boundaries `top`, `bottom`, `left` and `right` from the lesson, but write a counter into the grid instead of reading from it.
</details>

<details><summary>Hint 2</summary>

Keep the two `if` checks from the lesson's `spiral()` before the bottom row and the left column. Without them, the middle of an odd-sized grid is written twice. What are the time and space complexity in terms of `n`?
</details>

---

### Exercise 8: Trapping rain water

The list `heights` gives the heights of adjacent walls, each of width 1. When it rains, water is held in any dip between taller walls. Write `trap(heights)`. It returns how many units of water are trapped. It must run in O(n) time.

```python
print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
print(trap([4, 2, 0, 3, 2, 5]))
print(trap([3, 2, 1]))
print(trap([]))
```

Expected output:

```
6
9
0
0
```

<details><summary>Hint 1</summary>

Look at one position `i`. The water above it is limited by the tallest wall to its left and the tallest wall to its right. It holds `min(tallest_left, tallest_right) - heights[i]`, and that is never negative if both maxima include `heights[i]` itself.
</details>

<details><summary>Hint 2</summary>

Computing the tallest wall to the left of every position is a running maximum, just like a prefix sum but with `max` instead of `+`. Build one list from the left and one from the right, then add up the water in a third pass. Can you then remove the two lists with two pointers, for O(1) space?
</details>

---

## Project: Cinema Booking Engine

Build the back end of a cinema seat-booking system, combining grids, prefix sums and Kadane's algorithm from this topic. Create `my-code/cinema.py`. Seats are named by a row letter and a seat number starting at 1, such as `"B4"`.

**Requirements**

- [ ] `Hall(rows, cols)` builds the seat grid safely, with `"."` for a free seat and `"X"` for a booked one
- [ ] `book(label)` books one seat such as `"A3"` and returns `True`, or returns `False` if the label is not valid, is outside the hall, or the seat is taken
- [ ] `find_block(k)` returns the label of the first seat of the first run of `k` free seats next to each other in one row, checking row A first and left to right, or `None`. It must be O(rows x cols): one pass per row, keeping a count of free seats in a row
- [ ] `book_block(k)` books that block and returns the list of labels, or `[]`
- [ ] `show()` prints the seat map with seat numbers on top, building each line with `join()`
- [ ] `SalesLog(daily)` builds a prefix sum array once; `between(first_day, last_day)` returns the tickets sold from `first_day` to `last_day`, both included, in O(1)
- [ ] `best_run(target)` subtracts `target` from each day's sales, runs Kadane's algorithm on those differences, and returns `(gain, start_day, end_day)`: the run of days that beat the target by the most in total
- [ ] A comment above each method gives its time and space complexity

Example run:

```python
hall = Hall(4, 8)
for label in ["A3", "A4", "B1", "B2", "B5", "C4"]:
    hall.book(label)
print(hall.book("A3"), hall.book("Z9"))
print(hall.find_block(4))
print(hall.book_block(3))
hall.show()
log = SalesLog([120, 80, 95, 210, 180, 60, 150])
print(log.between(0, 6), log.between(3, 4))
print(log.best_run(100))
```

Expected output:

```
False False
A5
['A5', 'A6', 'A7']
  1 2 3 4 5 6 7 8
A . . X X X X X .
B X X . . X . . .
C . . . X . . . .
D . . . . . . . .
895 390
(200, 3, 6)
```

<details><summary>Hint 1</summary>

Turn a label into grid positions with `ord(label[0]) - ord("A")` for the row and `int(label[1:]) - 1` for the column. Check `label[1:].isdigit()` first, so `"A"` or `"Ax"` returns `False` instead of crashing.
</details>

<details><summary>Hint 2</summary>

In `find_block`, keep `run`, the number of free seats in a row ending at the current seat. A free seat adds 1, a booked seat resets it to 0. When `run == k`, the block starts at column `col - k + 1`.
</details>

**Extensions**

- Make `find_block(k)` prefer the middle row and the seats closest to the centre.
- Add `cancel(label)` and a `seats_left()` method that runs in O(1) by keeping a counter up to date.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Cinema Booking Engine prints the example output
- [ ] Drew the three reversals of a rotation and the Kadane table on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 3: Hash Maps and Sets](../topic-03-hash-maps-sets/lesson.md)
