# Topic 9: Practice

## Instructions

- Type every line yourself rather than copying and pasting; writing the bounds by hand is how the templates become reliable.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page provides hints only, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 9 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with the problem in your own words, two examples including an edge case, and the brute-force approach. After coding, add a comment with the time and space complexity.
- Trace the input on paper first: write the list with its indexes, and mark `low`, `mid` and `high` for every iteration.
- Write the loops yourself in Exercises 1, 2, 4, 6, 7 and 8. `bisect` is allowed in Exercises 3 and 5.

---

## Level 1: Fundamentals

### Exercise 1: Find a book on the shelf

A library catalogue stores call numbers in sorted order. Write `binary_search(items, target)` using Template A from lesson Section 5.

- Input: a sorted list of numbers `items` and a number `target`.
- Output: the index of `target`, or `-1` if it is not there.

The tests cover the standard edge cases: the first, last and middle element, a missing value smaller or larger than every element, an empty list and a one-item list.

```python
shelf = [102, 205, 311, 420, 518, 634, 777]
for call_number in (102, 777, 420, 100, 800):
    print(call_number, binary_search(shelf, call_number))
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

Three lines determine correctness: `high` starts at `len(items) - 1`, the loop runs `while low <= high`, and the bounds move to `mid + 1` and `mid - 1`.
</details>

<details><summary>Hint 2</summary>

For the empty list, `high` starts at `-1`, so `low <= high` is false at once and the function returns `-1` without ever reading `items[mid]`. Trace `[5]` by hand: what are `low`, `high` and `mid` on the first iteration?
</details>

---

### Exercise 2: Count the ratings

A review service stores star ratings in a sorted list. Write `count_occurrences(sorted_items, value)` that returns how many times `value` appears, in O(log n) time. Write your own `lower_bound` and `upper_bound` helpers, without `bisect`.

```python
ratings = [1, 2, 2, 2, 3, 5, 5]
for rating in (2, 5, 4, 1):
    print(rating, count_occurrences(ratings, rating))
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

The answer is `upper_bound - lower_bound`. When `value` is absent, both bounds return the same position, so the difference is 0 without a special case.
</details>

---

### Exercise 3: Next train

A station stores its departure times as minutes after midnight, in ascending order. Write `next_train(times, now)` that returns the first departure time at or after `now`, or `None` if the last train has gone. Use `bisect`.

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

`bisect` returns an index from 0 to `len(times)`. The value `len(times)` means "after the last departure", so check for it before reading `times[i]`.
</details>

---

## Level 2: Application

### Exercise 4: The first bad build

A team ships app builds numbered 1 to `n`. A bug was introduced in one build, and every later build contains it. Each check is expensive, so the goal is to call the check as few times as possible.

Write `first_bad_version(n, is_bad)`. `is_bad(build)` returns `True` if that build has the bug. Return a tuple: the first bad build, and how many times you called `is_bad`. Use Template B with `low = 1` and `high = n`. Build `n` is known to be bad, so it is a valid answer and you do not need `n + 1`.

```python
print(first_bad_version(100, lambda build: build >= 37))
print(first_bad_version(1, lambda build: True))
print(first_bad_version(2**31 - 1, lambda build: build >= 1_234_567_890))
```

Expected output:

```
(37, 7)
(1, 0)
(1234567890, 31)
```

<details><summary>Hint 1</summary>

The results form the pattern good, good, good, bad, bad, bad. You want the first position where the condition `is_bad(mid)` becomes true. When `mid` is bad, it might be the first bad one, so keep it with `high = mid`.
</details>

<details><summary>Hint 2</summary>

With one build there is nothing to decide: the condition `low < high` is false at once, so there are zero calls. Over two billion builds need only 31 checks. `git bisect` uses the same idea (lesson Section 16).
</details>

---

### Exercise 5: Closest price

A shop has a sorted list of price points, and a customer enters a budget. Write `closest(prices, target)` that returns the price nearest to `target`. If two prices are equally near, return the smaller one. `prices` is never empty.

```python
prices = [1, 4, 6, 9, 15]
for budget in (7, 8, 5, 0, 20, 9):
    print(budget, closest(prices, budget))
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

`bisect_left(prices, target)` gives the index `i` of the first price at or above the target. The nearest price is either `prices[i]` or the one immediately before it, `prices[i - 1]`.
</details>

<details><summary>Hint 2</summary>

Handle the two ends first: if `i` is 0 there is no price before it, and if `i` is `len(prices)` there is no price at it. In the middle, compare the two distances, and use `<=` so a tie picks the smaller price.
</details>

---

### Exercise 6: The kth missing ticket

A concert issues ticket numbers 1, 2, 3 and so on. The sorted list `scanned` holds the numbers scanned at the door, with no repeats. Write `kth_missing(scanned, k)` that returns the kth number (counting from 1) that is **not** in the list, in O(log n) time. For example, if `[2, 3, 4, 7, 11]` were scanned, the missing numbers are 1, 5, 6, 8, 9, 10, 12 and so on, so the 5th missing is 9.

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

If nothing were missing, position `i` would hold `i + 1`. So the number of missing tickets before position `i` is `scanned[i] - (i + 1)`. That count never decreases as `i` increases, so it is monotonic.
</details>

<details><summary>Hint 2</summary>

Use Template B to find the first position where the missing count reaches `k`. Call that position `low`. Then `low` scanned tickets come before the answer, plus `k` missing ones, so the answer is `low + k`. Check it on `[2, 3, 4, 7, 11]` with `k = 5`.
</details>

---

## Level 3: Challenge

### Exercise 7: Space out the charging stations

A city will build `count` charging stations at some of the given positions along a road. To spread them out, it wants the **smallest gap** between two neighbouring stations to be as **large** as possible. Write `max_min_gap(positions, count)` that returns that gap.

- `positions`: whole numbers, not sorted, all different.
- `count`: `2 <= count <= len(positions)`.

For example, with positions `[1, 2, 8, 4, 9]` and 3 stations, choosing 1, 4 and 8 (or 1, 4 and 9) gives gaps of at least 3. No other choice gives a larger minimum gap, so the answer is 3.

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

This is binary search on the answer, but for a **maximum**. Write `fits(gap)` first: sort the positions, place a station at the first one, then walk right and place a station whenever it is at least `gap` past the last one placed. The gap fits if it places at least `count` stations. If a gap fits, every smaller gap fits too, so the check is monotonic.
</details>

<details><summary>Hint 2</summary>

Now the answers look like yes, yes, yes, no, no, and you want the **last** yes. Search between 0 and `positions[-1] - positions[0]`. When `fits(mid)` is true, keep it with `low = mid`. To avoid the infinite loop from lesson Section 5, round `mid` up: `mid = (low + high + 1) // 2`.
</details>

---

### Exercise 8: Search a mountain

An elevation profile stores heights that strictly increase, then strictly decrease. This shape is called a mountain list (or bitonic list). Write `search_mountain(heights, target)` that returns the index of `target`, or `-1` if it is not there. If the target is on both slopes, return the smaller index. Use O(log n) time, without a linear scan.

```python
hill = [1, 3, 6, 9, 7, 4, 2]
for target in (4, 3, 9, 5, 2):
    print(target, search_mountain(hill, target))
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

Use three binary searches: find the peak (lesson Section 10), then search the climbing part from 0 to the peak, then the descending part after the peak.
</details>

<details><summary>Hint 2</summary>

The descending part is sorted from big to small, so the directions flip: if `heights[mid]` is **bigger** than the target, the target is further right. Search the climbing part first, so a target on both slopes returns the smaller index.
</details>

---

## Project: Delivery Planner

Build a planner for a small delivery company. It finds the smallest truck capacity that delivers a list of parcels, in order, within a deadline, prints the plan day by day, and selects a rental truck. Create `my-code/delivery_planner.py`.

**Requirements**

- [ ] `days_needed(weights, capacity)` counts the days with greedy loading, as in lesson Section 12
- [ ] `min_capacity(weights, days)` uses binary search on the answer between `max(weights)` and `sum(weights)`
- [ ] `plan(weights, capacity)` returns the list of daily loads, such as `[[12, 7, 3], [9, 14], [6, 8, 5]]`
- [ ] `brute_min_capacity(weights, days)` tries every capacity from smallest to largest. A test loop checks that both functions agree on 200 random small inputs
- [ ] Rental trucks come in sizes `[10, 20, 40, 80]` with daily fees `[50, 80, 120, 200]`. Use `bisect` to pick the smallest size that is at least the capacity. If no truck is big enough, print `no truck is big enough`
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

Call `random.seed(0)` before the random tests so every run uses the same inputs. When the two functions disagree, print the weights and the deadline: that small failing input is the fastest way to locate the bug.
</details>

<details><summary>Hint 2</summary>

`plan` uses the same loading rule as `days_needed`, but keeps the parcels instead of only counting days. For the truck, `bisect_left(sizes, capacity)` gives the index of the first size at or above the capacity. If that index is `len(sizes)`, no truck is big enough.
</details>

**Extensions**

- For deadlines from 1 to 8 days, print the capacity, the truck and the total rental cost (`fee x days`), and mark the cheapest deadline.
- Time `min_capacity` against `brute_min_capacity` on 1,000 parcels with weights up to 1,000, and report the speed-up of the binary search.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Delivery Planner passes 200 random checks against `brute_min_capacity`
- [ ] Traced `low`, `mid` and `high` on paper for Exercises 1, 2 and 7
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 10: Trees and Binary Search Trees](../topic-10-trees-bst/lesson.md)
