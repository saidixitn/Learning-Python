# Topic 4: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 4 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Draw the input on paper first: boxes for list items, arrows for the steps.

---

## Level 1: Fundamentals

### Exercise 1: Sorted squares

Write `squares_sorted(nums)`. The input `nums` is sorted from lowest to highest, and some numbers may be negative. Return a new list with the square of every number, sorted from smallest to largest. Do it in O(n) time, without calling `sorted()`.

```python
print(squares_sorted([-4, -1, 0, 3, 10]))
print(squares_sorted([-7, -3, 2, 3, 11]))
print(squares_sorted([]))
```

Expected output:

```
[0, 1, 9, 16, 100]
[4, 9, 9, 49, 121]
[]
```

<details><summary>Hint 1</summary>

The largest square is always at one of the two ends: either the most negative number or the most positive one. Put one pointer at each end.
</details>

<details><summary>Hint 2</summary>

Create a result list of the right length filled with zeros. Fill it from the **back**: each step, compare the absolute values at the two pointers, write the bigger square into the last free slot, and move that pointer inward.
</details>

---

### Exercise 2: Remove a value in place

Write `remove_value(nums, value)`. It removes every copy of `value` from `nums` **in place** and returns the number of items kept. The first slots of `nums`, up to that number, must hold the kept items in their original order. What is left after them does not matter. Do not create a new list and do not call `remove()`.

```python
for nums, value in (([3, 2, 2, 3], 3), ([0, 1, 2, 2, 3, 0, 4, 2], 2), ([], 1)):
    kept = remove_value(nums, value)
    print(kept, nums[:kept])
```

Expected output:

```
2 [2, 2]
5 [0, 1, 3, 0, 4]
0 []
```

<details><summary>Hint 1</summary>

This is the read and write pattern from lesson Section 5. The reader visits every item. The writer starts at 0.
</details>

<details><summary>Hint 2</summary>

When the item at the reader is not `value`, copy it to the writer's slot and move the writer one step. At the end, the writer's position is the number of items kept.
</details>

---

### Exercise 3: Best average of k readings

A weather station records one temperature per hour. Write `max_average(temps, k)`. It returns the highest average of any `k` readings in a row, rounded to 2 decimal places with `round()`. You can assume `1 <= k <= len(temps)`. Use a sliding window, O(n) time.

```python
print(max_average([1, 12, -5, -6, 50, 3], 4))
print(max_average([5], 1))
print(max_average([3, 3, 3, 3], 2))
```

Expected output:

```
12.75
5.0
3.0
```

<details><summary>Hint 1</summary>

The best average belongs to the window with the best total, because every window has the same size `k`. Track the best total and divide only once at the end.
</details>

<details><summary>Hint 2</summary>

Start with the total of the first `k` readings. For each new reading, add it and subtract the one that is now `k` places behind. Watch out: the best total can be negative, so start `best` from the first window, not from 0.
</details>

---

## Level 2: Application

### Exercise 4: Letters in order

A search box accepts shortcuts: typing `"pto"` matches `"python"`, because p, t and o appear in that order, with gaps allowed. Write `is_subsequence(small, big)`. It returns `True` if every character of `small` appears in `big` in the same order, and `False` otherwise.

```python
print(is_subsequence("abc", "ahbgdc"))
print(is_subsequence("axc", "ahbgdc"))
print(is_subsequence("", "python"))
print(is_subsequence("pto", "python"))
```

Expected output:

```
True
False
True
True
```

<details><summary>Hint 1</summary>

Use one pointer in each string, both moving left to right. The pointer in `big` moves every step; the pointer in `small` moves only when the two characters match.
</details>

<details><summary>Hint 2</summary>

The answer is `True` when the pointer in `small` reaches the end of `small`. What is the time complexity in terms of the lengths of both strings?
</details>

---

### Exercise 5: Two kinds of fruit

Write `longest_k_distinct(items, k)`. It returns the length of the longest run of neighbouring items that holds at most `k` different values. It must work for strings and for lists. Example: picking fruit along a row of trees with two baskets, where each basket holds one kind of fruit, is this problem with `k = 2`.

```python
print(longest_k_distinct("eceba", 2))
print(longest_k_distinct("aa", 1))
print(longest_k_distinct("abaccc", 2))
print(longest_k_distinct(["apple", "pear", "apple", "kiwi", "kiwi", "apple", "kiwi"], 2))
```

Expected output:

```
3
2
4
5
```

<details><summary>Hint 1</summary>

This is a variable-size window. Grow on the right. The window is invalid when it holds more than `k` different kinds. Keep a `Counter` of the kinds inside the window, so `len(counter)` tells you how many kinds there are.
</details>

<details><summary>Hint 2</summary>

While the window is invalid, lower the count of the item at `left` and move `left` one step. When a count reaches 0, delete that key, otherwise `len()` still counts it.
</details>

---

### Exercise 6: Merge from the back

Write `merge_into(main, main_count, extra, extra_count)`. The list `main` has room for `main_count + extra_count` numbers. Its first `main_count` slots hold sorted numbers, and the rest are zeros. The list `extra` holds `extra_count` sorted numbers. Merge `extra` into `main` **in place**, so `main` ends up fully sorted. The function returns nothing. Use O(1) extra space.

```python
main = [1, 2, 3, 0, 0, 0]
merge_into(main, 3, [2, 5, 6], 3)
print(main)
main = [4, 5, 0, 0]
merge_into(main, 2, [1, 2], 2)
print(main)
main = [0]
merge_into(main, 0, [7], 1)
print(main)
```

Expected output:

```
[1, 2, 2, 3, 5, 6]
[1, 2, 4, 5]
[7]
```

<details><summary>Hint 1</summary>

Merging from the front would overwrite numbers of `main` you have not used yet. The empty slots are at the **back**, so fill from the back. Compare the largest remaining numbers of `main` and `extra`, and write the larger one into the last free slot.
</details>

<details><summary>Hint 2</summary>

Use three pointers: `i = main_count - 1`, `j = extra_count - 1` and `write = main_count + extra_count - 1`. Loop while `j >= 0`. If `main` runs out first, keep copying from `extra`. If `extra` runs out first, the rest of `main` is already in place.
</details>

---

## Level 3: Challenge

### Exercise 7: Minimum window containing all letters

Write `min_window(text, chars)`. It returns the shortest substring of `text` that contains every character of `chars`, including repeats. If several are equally short, return the leftmost. If there is none, return `""`. Aim for O(len(text) + len(chars)) time.

```python
print(repr(min_window("ADOBECODEBANC", "ABC")))
print(repr(min_window("a", "a")))
print(repr(min_window("a", "aa")))
print(repr(min_window("this is a test string", "tist")))
```

Expected output:

```
'BANC'
'a'
''
't stri'
```

<details><summary>Hint 1</summary>

Keep `need = Counter(chars)` and a number `missing = len(chars)`. When the character entering on the right is still needed (its count is above 0), `missing` goes down by 1. Lower its count in `need` either way.
</details>

<details><summary>Hint 2</summary>

When `missing` is 0, the window is valid: record it if it is the shortest so far, then shrink from the left. Give the leaving character back to `need`; if its count rises above 0, the window is missing it again, so add 1 to `missing`. Store the best window as start and end indexes, and slice only once at the end.
</details>

---

### Exercise 8: Trapping rain water

After a storm, rain collects between walls of different heights. Each wall is 1 unit wide. Write `trap_rain(heights)`, which returns the total units of water trapped. Aim for O(n) time and O(1) extra space.

```python
print(trap_rain([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
print(trap_rain([4, 2, 0, 3, 2, 5]))
print(trap_rain([]))
print(trap_rain([3, 2, 1]))
```

Expected output:

```
6
9
0
0
```

<details><summary>Hint 1</summary>

The water above one wall is `min(tallest wall to its left, tallest wall to its right) - its own height`, if that is positive. An O(n) solution with O(n) space stores the tallest-to-the-left and tallest-to-the-right values in two lists. Start there.
</details>

<details><summary>Hint 2</summary>

For O(1) space, use opposite-end pointers and keep `left_max` and `right_max`. Move the side whose wall is lower: on that side, the smaller of the two maximums is already known, so the water above that wall can be added right away. This is the same "the shorter side decides" idea as container with most water.
</details>

---

## Project: Website Traffic Monitor

Build a tool that studies the request times of a small website and protects it from bursts, using only two pointers and sliding windows. Create `my-code/traffic_monitor.py`.

**Requirements**

- [ ] `busiest_window(times, seconds)` takes a sorted list of request times in whole seconds and returns `(start, count)`. `count` is the most requests that fall within any window of `seconds` seconds, and `start` is the time of the first request in that window. If two windows tie, keep the earlier one. A window of 5 seconds ending at time 34 covers the times 30 to 34.
- [ ] `rate_limit(times, limit, seconds)` returns a list of `"allow"` or `"block"`, one per request. A request is allowed when fewer than `limit` **allowed** requests happened in the `seconds`-second window that ends at it. Blocked requests do not count.
- [ ] `per_bucket(times, size, end)` returns how many requests fall in each block of `size` seconds from 0 up to, but not including, `end`. The report uses `size=10` and `end=60`, so the blocks are 0 to 9, 10 to 19, and so on up to 50 to 59.
- [ ] `moving_average(values, k)` returns the average of each `k` neighbouring values, rounded to 1 decimal place, using a running total. The report applies it to the per-bucket counts with `k=3`.
- [ ] Every function is O(n) or better. Write the complexity above each one.
- [ ] A report prints the results for the times below.

```python
times = [1, 2, 2, 3, 7, 8, 8, 9, 10, 15, 30, 31, 31, 32, 33, 34, 50, 58]
```

Example report:

```
Requests: 18
Busiest 5 seconds: 6 requests, starting at t=30
Limit 3 per 5 seconds: 12 allowed, 6 blocked
Blocked at: [3, 9, 10, 32, 33, 34]
Requests per 10 s: [8, 2, 0, 6, 0, 2]
Moving average (3 buckets): [3.3, 2.7, 2.0, 2.7]
```

<details><summary>Hint 1</summary>

For `busiest_window`, move `right` over every request. While `times[left]` is too old for a window ending at `times[right]`, move `left` forward. The window size is `right - left + 1`.
</details>

<details><summary>Hint 2</summary>

For `rate_limit`, keep a separate list of the allowed times and a `left` index into that list. Skip old allowed times by moving `left`, never by deleting from the front of the list (that would be O(n) each time). The number of recent allowed requests is `len(allowed) - left`.
</details>

**Extensions**

- Add `longest_quiet(times, max_gap)`: the longest stretch of requests in which no two neighbouring requests are more than `max_gap` seconds apart.
- Read the times from a log file, one per line, and plot the per-bucket counts with Matplotlib (Day 22), marking the blocked requests in red.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Traffic Monitor prints the report for the given times
- [ ] Explained the pattern decision table from lesson Section 13 aloud without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 5: Stacks and Queues](../topic-05-stacks-queues/lesson.md)
