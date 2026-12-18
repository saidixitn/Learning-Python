# Topic 4: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page gives hints, not solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 4 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment that states the problem in your own words, gives two examples (one of them an edge case such as an empty list) and describes the brute-force approach. After coding, add a comment with the time and space complexity.
- Sketch the input on paper first: one cell per element, with the pointer positions marked at each step.

---

## Level 1: Fundamentals

### Exercise 1: Sorted squares

Write `squares_sorted(nums)`. The input `nums` is sorted in ascending order and may contain negative numbers. Return a new list containing the square of every number, sorted in ascending order. The solution must run in O(n) time without calling `sorted()`.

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

The largest square always comes from one of the two ends: the most negative number or the most positive one. Place one pointer at each end.
</details>

<details><summary>Hint 2</summary>

Create a result list of the same length filled with zeros and fill it from the **back**. At each step, compare the absolute values at the two pointers, write the larger square into the last free slot, and move that pointer inward.
</details>

---

### Exercise 2: Remove a value in place

Write `remove_value(nums, value)`. It removes every occurrence of `value` from `nums` **in place** and returns the number of elements kept. The first slots of `nums`, up to that number, must hold the kept elements in their original order; the contents after them do not matter. Do not create a new list and do not call `remove()`.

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

This is the read-write pattern from lesson Section 5. The read pointer visits every element; the write pointer starts at 0.
</details>

<details><summary>Hint 2</summary>

When the element at the read pointer is not `value`, copy it to the write slot and advance the write pointer. At the end, the write pointer equals the number of elements kept.
</details>

---

### Exercise 3: Best average of k readings

A weather station records one temperature per hour. Write `max_average(temps, k)`, which returns the highest average of any `k` consecutive readings, rounded to 2 decimal places with `round()`. Assume `1 <= k <= len(temps)`. Use a sliding window and O(n) time.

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

Every window has the same size `k`, so the window with the highest total also has the highest average. Track the best total and divide once at the end.
</details>

<details><summary>Hint 2</summary>

Start with the total of the first `k` readings. For each new reading, add it and subtract the reading `k` positions behind it. The best total can be negative, so initialise `best` from the first window, not from 0.
</details>

---

## Level 2: Application

### Exercise 4: Letters in order

A command palette matches abbreviations: typing `"pto"` matches `"python"`, because p, t and o appear in that order, with gaps allowed. A string with this property is a **subsequence** of the other. Write `is_subsequence(small, big)`, which returns `True` if every character of `small` appears in `big` in the same order, and `False` otherwise.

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

Use one pointer in each string, both moving left to right. The pointer in `big` advances every step; the pointer in `small` advances only when the two characters match.
</details>

<details><summary>Hint 2</summary>

The answer is `True` when the pointer in `small` reaches the end of `small`. What is the time complexity in terms of the lengths of both strings?
</details>

---

### Exercise 5: Two kinds of fruit

Write `longest_k_distinct(items, k)`. It returns the length of the longest contiguous run of elements that contains at most `k` distinct values, and it must work for both strings and lists. For example, given a shop's sales log of fruit in the order they were sold, `k = 2` gives the longest stretch of consecutive sales involving only two kinds of fruit.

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

This is a variable-size window that grows on the right. The window is invalid when it contains more than `k` distinct values. Keep a `Counter` of the values inside the window, so `len(counter)` gives the number of distinct values.
</details>

<details><summary>Hint 2</summary>

While the window is invalid, decrement the count of the element at `left` and advance `left`. When a count reaches 0, delete the key; otherwise `len()` still counts it.
</details>

---

### Exercise 6: Merge from the back

Write `merge_into(main, main_count, extra, extra_count)`. The list `main` has room for `main_count + extra_count` numbers: its first `main_count` slots hold sorted numbers and the remaining slots hold zeros. The list `extra` holds `extra_count` sorted numbers. Merge `extra` into `main` **in place** so that `main` ends up fully sorted. The function returns `None` and uses O(1) extra space.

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

Merging from the front would overwrite numbers in `main` that have not been placed yet. The free slots are at the **back**, so fill from the back: compare the largest remaining numbers of `main` and `extra`, and write the larger one into the last free slot.
</details>

<details><summary>Hint 2</summary>

Use three pointers: `i = main_count - 1`, `j = extra_count - 1` and `write = main_count + extra_count - 1`, and loop while `j >= 0`. If `main` is exhausted first, keep copying from `extra`. If `extra` is exhausted first, the remaining numbers of `main` are already in place.
</details>

---

## Level 3: Challenge

### Exercise 7: Minimum window containing all letters

Write `min_window(text, chars)`. It returns the shortest substring of `text` that contains every character of `chars`, including repeated characters. If several substrings are equally short, return the leftmost; if none exists, return `""`. Target O(len(text) + len(chars)) time.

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

Keep `need = Counter(chars)` and an integer `missing = len(chars)`. When the character entering on the right is still needed (its count is above 0), decrement `missing`. Decrement its count in `need` in either case.
</details>

<details><summary>Hint 2</summary>

When `missing` is 0 the window is valid: record it if it is the shortest so far, then shrink from the left. Increment the count of the leaving character in `need`; if the count rises above 0, the window no longer contains enough of that character, so increment `missing`. Store the best window as start and end indices and slice once at the end.
</details>

---

### Exercise 8: Trapping rain water

A list of non-negative integers describes an elevation profile: `heights[i]` is the height of a bar of width 1 at position `i`. Write `trap_rain(heights)`, which returns the total units of rain water trapped between the bars. Target O(n) time and O(1) extra space.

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

The water above bar `i` is `min(tallest bar to its left, tallest bar to its right) - heights[i]`, if that value is positive. An O(n) time, O(n) space solution stores the running maximum from the left and from the right in two lists. Start there.
</details>

<details><summary>Hint 2</summary>

For O(1) space, use opposite-end pointers and keep `left_max` and `right_max`. Advance the side with the lower bar: on that side the limiting maximum is already known, so the water above that bar can be added immediately. This is the same "the shorter side decides" argument as in container with most water.
</details>

---

## Project: Website Traffic Monitor

Build a tool that analyses the request timestamps of a small web service and limits bursts of traffic, using only two pointers and sliding windows. This is the same logic that API gateways use for rate limiting. Create `my-code/traffic_monitor.py`.

**Requirements**

- [ ] `busiest_window(times, seconds)` takes a sorted list of request times in whole seconds and returns `(start, count)`. `count` is the most requests that fall within any window of `seconds` seconds, and `start` is the time of the first request in that window. If two windows tie, keep the earlier one. A window of 5 seconds ending at time 34 covers the times 30 to 34.
- [ ] `rate_limit(times, limit, seconds)` returns a list of `"allow"` or `"block"`, one per request. A request is allowed when fewer than `limit` **allowed** requests occurred in the `seconds`-second window that ends at it. Blocked requests do not count toward the limit.
- [ ] `per_bucket(times, size, end)` returns how many requests fall in each block of `size` seconds from 0 up to, but not including, `end`. The report uses `size=10` and `end=60`, so the blocks are 0 to 9, 10 to 19, and so on up to 50 to 59.
- [ ] `moving_average(values, k)` returns the average of each `k` consecutive values, rounded to 1 decimal place, using a running total. The report applies it to the per-bucket counts with `k=3`.
- [ ] Every function runs in O(n) time or better. State the complexity in a comment above each one.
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

For `busiest_window`, advance `right` over every request. While `times[left]` falls outside a window ending at `times[right]`, advance `left`. The number of requests in the window is `right - left + 1`.
</details>

<details><summary>Hint 2</summary>

For `rate_limit`, keep a separate list of allowed times and a `left` index into that list. Skip expired allowed times by advancing `left`, never by deleting from the front of the list, which is O(n) per deletion. The number of recent allowed requests is `len(allowed) - left`.
</details>

**Extensions**

- Add `longest_quiet(times, max_gap)`: the length of the longest run of requests in which no two consecutive requests are more than `max_gap` seconds apart.
- Read the times from a log file, one per line, and plot the per-bucket counts with Matplotlib (Day 22), marking the blocked requests in red.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes with hints
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Traffic Monitor prints the report for the given times
- [ ] Explained the pattern decision table from lesson Section 13 without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 5: Stacks and Queues](../topic-05-stacks-queues/lesson.md)
