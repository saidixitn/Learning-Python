# Topic 9: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 9 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Treat every exercise as an interview question. Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the brute-force idea. After coding, write the time and space complexity in a comment.
- Draw the input on paper first. Boxes for list items, and `low`, `mid` and `high` written under them for every step.
- Write the loops yourself in Exercises 1, 2, 4, 6, 7 and 8. `bisect` is allowed in Exercises 3 and 5.

---

## Level 1: Fundamentals

### Exercise 1: Find a book on the shelf

A library shelf holds books sorted by their call number. Write `binary_search(items, target)` that returns the index of `target` or `-1`, using Template A from lesson Section 5. The tests cover the edge cases every binary search must survive: first item, last item, middle item, missing and smaller than everything, missing and bigger than everything, an empty list and a one-item list.

```python
shelf = [102, 205, 311, 420, 518, 634, 777]
for t in (102, 777, 420, 100, 800):
    print(t, binary_search(shelf, t))
print(binary_search([], 5), binary_search([5], 5))
```

Expected output:

```
102 0
777 6
420 3
100 -1
800 -1
-1 0
```

<details><summary>Hint 1</summary>

Three lines decide whether it works: `high` starts at `len(items) - 1`, the loop runs `while low <= high`, and the bounds move to `mid + 1` and `mid - 1`.
</details>

<details><summary>Hint 2</summary>

For the empty list, `high` starts at `-1`, so `low <= high` is false at once and the function returns `-1` without ever reading `items[mid]`. Trace `[5]` by hand: what are `low`, `high` and `mid`?
</details>

---

### Exercise 2: Count the ratings

An app stores star ratings in a sorted list. Write `count_occurrences(sorted_items, x)` that returns how many times `x` appears, in O(log n) time. Write your own `lower_bound` and `upper_bound` helpers, without `bisect`.

```python
ratings = [1, 2, 2, 2, 3, 5, 5]
for x in (2, 5, 4, 1):
    print(x, count_occurrences(ratings, x))
print(count_occurrences([], 3))
```

Expected output:

```
2 3
5 2
4 0
1 1
0
```

<details><summary>Hint 1</summary>

Use Template B for both helpers: `high` starts at `len(items)` and the loop runs `while low < high`. The two helpers differ by a single comparison sign.
</details>

<details><summary>Hint 2</summary>

The answer is `upper_bound - lower_bound`. When `x` is missing, both bounds land on the same insertion point, so the difference is 0 without any special case.
</details>

---

### Exercise 3: Next train

A station keeps its departure times as minutes after midnight, sorted. Write `next_train(times, now)` that returns the first departure at or after `now`, or `None` if the last train has gone. Use `bisect`.

```python
times = [360, 395, 430, 480, 545]
for now in (400, 430, 300, 600):
    print(now, next_train(times, now))
```

Expected output:

```
400 430
430 430
300 360
600 None
```

<details><summary>Hint 1</summary>

"At or after" means the first time that is greater than or equal to `now`. Which of `bisect_left` and `bisect_right` gives that?
</details>

<details><summary>Hint 2</summary>

The function returns an index from 0 to `len(times)`. The value `len(times)` means "after every train", so check it before you read `times[i]`.
</details>

---

## Level 2: Application

### Exercise 4: The first bad build

A team ships app builds numbered 1 to `n`. At some build a bug crept in, and every later build has it too. Checking one build takes several minutes, so you must check as few builds as possible. Write `first_bad_version(n, is_bad)` that returns a tuple: the first bad build and how many times it called `is_bad`. Use Template B with `low = 1` and `high = n` (build `n` is known to be bad, so it is a valid answer and you do not need `n + 1`).

```python
print(first_bad_version(100, lambda v: v >= 37))
print(first_bad_version(1, lambda v: True))
print(first_bad_version(2**31 - 1, lambda v: v >= 1_234_567_890))
```

Expected output:

```
(37, 7)
(1, 0)
(1234567890, 31)
```

<details><summary>Hint 1</summary>

The builds look like good, good, good, bad, bad, bad. You want the first position where the condition `is_bad(mid)` becomes true. When `mid` is bad, it might be the first bad one, so keep it with `high = mid`.
</details>

<details><summary>Hint 2</summary>

With one build there is nothing to decide: the loop `while low < high` does not run, so there are zero calls. More than two billion builds need only 31 checks. That is the same idea `git bisect` uses (lesson Section 16).
</details>

---

### Exercise 5: Closest price

A shop sells items at fixed price points, sorted. A customer has a budget and wants the price point nearest to it. Write `closest(prices, target)` that returns the price nearest to `target`. If two prices are equally near, return the smaller one. `prices` is never empty.

```python
prices = [1, 4, 6, 9, 15]
for t in (7, 8, 5, 0, 20, 9):
    print(t, closest(prices, t))
```

Expected output:

```
7 6
8 9
5 4
0 1
20 15
9 9
```

<details><summary>Hint 1</summary>

`bisect_left(prices, target)` gives the index `i` of the first price at or above the target. The nearest price is either `prices[i]` or the one just before it, `prices[i - 1]`.
</details>

<details><summary>Hint 2</summary>

Handle the two ends first: if `i` is 0 there is no price before it, and if `i` is `len(prices)` there is no price at it. In the middle, compare the two distances, and use `<=` so a tie picks the smaller price.
</details>

---

### Exercise 6: The kth missing ticket

A concert hands out ticket numbers from 1 upwards. The sorted list `arr` holds the numbers that were scanned at the door. Write `kth_missing(arr, k)` that returns the kth ticket number that is **not** in the list, in O(log n) time.

```python
print(kth_missing([2, 3, 4, 7, 11], 5))
print(kth_missing([1, 2, 3, 4], 2))
print(kth_missing([5, 6, 7], 1))
print(kth_missing([5, 6, 7], 5))
```

Expected output:

```
9
6
1
8
```

<details><summary>Hint 1</summary>

If nothing were missing, position `i` would hold `i + 1`. So the number of missing tickets before position `i` is `arr[i] - (i + 1)`. That count only grows as `i` grows: it is monotonic.
</details>

<details><summary>Hint 2</summary>

Use Template B to find the first position where the missing count reaches `k`. Call that position `low`. Then `low` scanned tickets come before the answer, plus `k` missing ones, so the answer is `low + k`. Check it on `[2, 3, 4, 7, 11]` with `k = 5`.
</details>

---

## Level 3: Challenge

### Exercise 7: Space out the charging stations

A city can build `k` electric car charging stations at some of the given positions along a road. To spread them out, it wants the **smallest gap** between any two chosen stations to be as **large** as possible. Write `max_min_gap(positions, k)` that returns that largest possible smallest gap. The positions are not sorted, and `2 <= k <= len(positions)`.

```python
print(max_min_gap([1, 2, 8, 4, 9], 3))
print(max_min_gap([1, 2, 3, 4, 7], 3))
print(max_min_gap([10, 1, 100, 50], 2))
print(max_min_gap([5, 17, 100, 11], 4))
```

Expected output:

```
3
3
99
6
```

<details><summary>Hint 1</summary>

This is binary search on the answer, but for a **maximum**. Write `fits(gap)` first: sort the positions, place a station at the first one, then walk right and place a station whenever it is at least `gap` past the last station placed. Does it place `k` stations? If a gap fits, every smaller gap fits too.
</details>

<details><summary>Hint 2</summary>

Now the answers look like yes, yes, yes, no, no, and you want the **last** yes. Search between 0 and `positions[-1] - positions[0]`. When `fits(mid)` is true, keep it with `low = mid`. To avoid the infinite loop from lesson Section 5, round `mid` up: `mid = (low + high + 1) // 2`.
</details>

---

### Exercise 8: Search a mountain

A hiking app stores the heights along a trail that only climbs and then only descends, with no flat parts: a mountain list. Write `search_mountain(heights, target)` that returns the index of `target`, or `-1`. If the target appears on both slopes, return the smaller index. Use only O(log n) time: no scanning.

```python
hill = [1, 3, 6, 9, 7, 4, 2]
for t in (4, 3, 9, 5, 2):
    print(t, search_mountain(hill, t))
print(search_mountain([1, 5, 2], 2))
```

Expected output:

```
4 5
3 1
9 3
5 -1
2 6
2
```

<details><summary>Hint 1</summary>

Split the problem into three binary searches: find the peak (lesson Section 10), then search the climbing part from 0 to the peak, then the descending part after the peak.
</details>

<details><summary>Hint 2</summary>

The descending part is sorted from big to small, so the directions flip: if `heights[mid]` is **bigger** than the target, the target is further right. Search the climbing part first, so a target on both slopes returns the smaller index.
</details>

---

## Project: Delivery Planner

Build a planner for a small delivery company. It finds the smallest truck that delivers a list of parcels, in order, within a deadline, shows the plan day by day, and picks a rental truck. Create `my-code/delivery_planner.py`.

**Requirements**

- [ ] `days_needed(weights, capacity)` counts the days with greedy loading, as in lesson Section 12
- [ ] `min_capacity(weights, days)` uses binary search on the answer between `max(weights)` and `sum(weights)`
- [ ] `plan(weights, capacity)` returns the list of daily loads, such as `[[12, 7, 3], [9, 14], [6, 8, 5]]`
- [ ] `brute_min_capacity(weights, days)` tries every capacity from smallest to largest; a test loop checks that both functions agree on 200 random small inputs
- [ ] Rental trucks come in sizes `[10, 20, 40, 80]` with daily fees `[50, 80, 120, 200]`; use `bisect` to pick the smallest size that is at least the capacity
- [ ] A report prints the parcels, the deadline, the capacity, the plan and the truck

Example report for `parcels = [12, 7, 3, 9, 14, 6, 8, 5]` and a 3-day deadline:

```
200 random checks passed
parcels: [12, 7, 3, 9, 14, 6, 8, 5]
deadline: 3 days
smallest capacity: 23
  day 1: [12, 7, 3] -> load 22
  day 2: [9, 14] -> load 23
  day 3: [6, 8, 5] -> load 19
rent truck size 40 for 120 per day
```

<details><summary>Hint 1</summary>

Use `random.seed(0)` before the random tests so a failure happens the same way every run. When the two functions disagree, print the weights and the deadline: that small input is the bug report.
</details>

<details><summary>Hint 2</summary>

`plan` uses the same greedy rule as `days_needed`, but keeps the parcels instead of only counting days. For the truck, `bisect_left(sizes, capacity)` gives the index of the first size at or above the capacity. What should happen if the capacity is bigger than 80?
</details>

**Extensions**

- Add a cost search: for deadlines from 1 to 8 days, print the capacity, the truck and the total rental cost (`fee x days`), and mark the cheapest deadline.
- Time `min_capacity` against `brute_min_capacity` on 1,000 parcels with weights up to 1,000. How many times faster is the binary search?

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Delivery Planner passes 200 random checks against the brute force
- [ ] Traced `low`, `mid` and `high` on paper for Exercises 1, 2 and 7
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 10: Trees and Binary Search Trees](../topic-10-trees-bst/lesson.md)
