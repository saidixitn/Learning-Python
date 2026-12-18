# Topic 8: Practice

## Instructions

- Type every line yourself rather than copying and pasting; writing the code is how the patterns become familiar.
- Work on each exercise for at least 20 minutes before opening a hint.
- The hints point you in the right direction; no full solutions are provided. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 8 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment that states the problem in your own words, gives two examples (one of them an edge case such as an empty list) and describes the simplest correct approach, even if it is slow. After coding, add a comment with the time and space complexity.
- Trace each algorithm on paper before writing it: draw the list as indexed cells and record its state after every pass.
- Do not call `sorted()` or `.sort()` in Exercises 1, 2, 3, 7 and 8, which ask you to implement the sorting logic. In the others, the built-in sort is the right tool.

---

## Level 1: Fundamentals

### Exercise 1: Count the swaps

Write `bubble_sort_count(items)` that bubble sorts a copy of `items` and returns a tuple: the sorted list and the number of swaps it made. Stop early when a pass makes no swaps. Do not change `items` itself.

```python
print(bubble_sort_count([5, 1, 4, 2, 8]))
print(bubble_sort_count([1, 2, 3]))
print(bubble_sort_count([3, 2, 1]))
print(bubble_sort_count([]))
```

Expected output:

```
([1, 2, 4, 5, 8], 4)
([1, 2, 3], 0)
([1, 2, 3], 3)
([], 0)
```

<details><summary>Hint 1</summary>

Start from `bubble_sort` in lesson Section 2. Increment a counter inside the `if` block that performs the swap, and remove the `print` call for each pass.
</details>

<details><summary>Hint 2</summary>

An empty list needs no passes: `range(len(items) - 1)` is `range(-1)`, which is empty, so the outer loop never runs. Confirm that your function still returns `([], 0)`.
</details>

---

### Exercise 2: Insertion sort with a key

Write `insertion_sort(items, key=None)` that returns a new sorted list in ascending order. When `key` is given, compare `key(item)` instead of the items themselves, like `sorted()` does. Your sort must be stable: items with equal keys keep their original order, so `"pear"` stays before `"kiwi"`.

```python
print(insertion_sort([3, 1, 2]))
print(insertion_sort(["pear", "fig", "apple", "kiwi"], key=len))
print(insertion_sort([]))
```

Expected output:

```
[1, 2, 3]
['fig', 'pear', 'kiwi', 'apple']
[]
```

<details><summary>Hint 1</summary>

When `key` is `None`, replace it with the identity function, `lambda item: item`. The rest of the code can then call `key(...)` unconditionally.
</details>

<details><summary>Hint 2</summary>

Stability depends on one operator. Shift an item right only while its key is **strictly** greater than the key of the item being inserted. What happens to `"pear"` and `"kiwi"` if you use `>=`?
</details>

---

### Exercise 3: Merge two price lists

Two shops send you their prices, each list already sorted in ascending order. Write `merge_unique(prices_a, prices_b)` that returns one sorted list with every price exactly once. It must run in O(n + m) time, where n and m are the two lengths, using the two-pointer merge from lesson Section 5.

```python
print(merge_unique([1, 3, 5, 7], [2, 3, 6, 7, 9]))
print(merge_unique([], [4, 4]))
print(merge_unique([1, 1, 2], []))
```

Expected output:

```
[1, 2, 3, 5, 6, 7, 9]
[4]
[1, 2]
```

<details><summary>Hint 1</summary>

Write a helper `add(price)` that appends `price` only if the result is empty or its last item differs from `price`. Because the output is built in sorted order, a duplicate can only be equal to the last item appended.
</details>

<details><summary>Hint 2</summary>

Call `add` everywhere you would append: in the main loop and in the two loops that copy the remaining items. Duplicates can also occur within a single list, as in `[4, 4]`.
</details>

---

## Level 2: Application

### Exercise 4: Ranking with tie-breaks

A puzzle game ranks players by score, highest first. Ties are broken by time in seconds, fastest first, and then by name, A to Z. Write `rank_players(players)` that takes a list of dicts and returns a new ranked list, using one call to `sorted()` with a tuple key.

```python
players = [
    {"name": "Riya", "score": 88, "time": 41},
    {"name": "Arjun", "score": 95, "time": 52},
    {"name": "Meera", "score": 88, "time": 39},
    {"name": "Kabir", "score": 95, "time": 52},
    {"name": "Aditi", "score": 72, "time": 30},
]
for place, player in enumerate(rank_players(players), 1):
    print(place, player["name"], player["score"], player["time"])
```

Expected output:

```
1 Arjun 95 52
2 Kabir 95 52
3 Meera 88 39
4 Riya 88 41
5 Aditi 72 30
```

<details><summary>Hint 1</summary>

The key function returns a tuple with three elements, one per rule, in order of priority.
</details>

<details><summary>Hint 2</summary>

Only the score is ordered from high to low. Negate the score and leave the other two elements unchanged.
</details>

---

### Exercise 5: Sort by frequency

Write `sort_by_frequency(items)` that returns a new list of the items sorted so the most frequent value comes first. When two values appear equally often, the smaller value comes first. Every copy of a value stays in the result.

```python
print(sort_by_frequency([1, 1, 2, 2, 2, 3]))
print(sort_by_frequency([5, 3, 5, 3, 9]))
print(sort_by_frequency(["b", "a", "b", "c", "a", "b"]))
```

Expected output:

```
[2, 2, 2, 1, 1, 3]
[3, 3, 5, 5, 9]
['b', 'b', 'b', 'a', 'a', 'c']
```

<details><summary>Hint 1</summary>

Count the occurrences first, in one O(n) pass. `collections.Counter` does this.
</details>

<details><summary>Hint 2</summary>

The key for an item is a tuple: its negated count, so that higher counts come first, followed by the item itself. Total time: O(n) to count plus O(n log n) to sort.
</details>

---

### Exercise 6: Sort app versions

Version numbers look like `"1.10"` and `"1.2.1"`. Sorting them as strings places `"1.10"` before `"1.2"`, because string comparison is character by character and `"1"` is less than `"2"`. Write `sort_versions(versions)` that returns a new list sorted the way people read versions: compare the first number, then the second, and so on. A shorter version comes first when it is a prefix of a longer one, so `"1.2"` comes before `"1.2.0"`.

```python
print(sort_versions(["1.10", "1.2", "1.2.1", "0.9", "1.2.0"]))
print(sorted(["1.10", "1.2", "1.2.1", "0.9", "1.2.0"]))
print(sort_versions(["3.0.1", "3.0", "2.99"]))
```

Expected output:

```
['0.9', '1.2', '1.2.0', '1.2.1', '1.10']
['0.9', '1.10', '1.2', '1.2.0', '1.2.1']
['2.99', '3.0', '3.0.1']
```

<details><summary>Hint 1</summary>

Convert `"1.2.1"` to the tuple `(1, 2, 1)`: split on the dot and convert each part with `int()`.
</details>

<details><summary>Hint 2</summary>

Tuples compare element by element, and a shorter tuple that is a prefix of a longer one is smaller: `(1, 2) < (1, 2, 0)` is `True`. The tuple is therefore the complete key.
</details>

---

## Level 3: Challenge

### Exercise 7: Count inversions

An **inversion** is a pair of positions `i < j` where `nums[i] > nums[j]`. The number of inversions measures how far a list is from sorted order; it is also the number of shifts insertion sort performs. Write `count_inversions(nums)` that returns the number of inversions in O(n log n) time. Write the O(n^2) version with two loops too, and use it to check your answers.

```python
print(count_inversions([2, 4, 1, 3, 5]))
print(count_inversions([5, 4, 3, 2, 1]))
print(count_inversions([1, 2, 3]))
print(count_inversions([]))
```

Expected output:

```
3
10
0
0
```

<details><summary>Hint 1</summary>

Modify merge sort to return two values: the sorted list and the number of inversions in it. The total is the inversions within the left half, plus those within the right half, plus those with one item in each half.
</details>

<details><summary>Hint 2</summary>

The cross-half inversions are counted in the merge step. When you take `right[j]` because it is smaller than `left[i]`, it is also smaller than every item remaining in the left half. Add the number of remaining left items to the count.
</details>

---

### Exercise 8: Merge k sorted lists

Write `merge_k(lists)` that takes a list of lists, each already sorted in ascending order, and returns one sorted list of all their items. Merge the lists in pairs, round after round, like the merge half of merge sort: with `k` lists of `N` items in total, this takes O(N log k) time.

```python
print(merge_k([[1, 4, 9], [2, 5], [3, 6, 7, 8]]))
print(merge_k([]))
print(merge_k([[], [1]]))
print(merge_k([[10, 20], [5, 15], [1, 30], [12]]))
```

Expected output:

```
[1, 2, 3, 4, 5, 6, 7, 8, 9]
[]
[1]
[1, 5, 10, 12, 15, 20, 30]
```

<details><summary>Hint 1</summary>

Write a `merge_two(first, second)` helper first. Then, while more than one list remains, build a new list of lists by merging lists 0 and 1, lists 2 and 3, and so on. If the count is odd, the last list passes to the next round unchanged.
</details>

<details><summary>Hint 2</summary>

Each round halves the number of lists, so there are `log k` rounds, and each round touches all `N` items once. Merging the lists one at a time into a growing result would instead be O(N x k). Topic 11 shows a third approach, using a heap.
</details>

---

## Project: Sorting Lab

Build a program that runs your own sort implementations on the same inputs, verifies their results and measures how the input order affects the number of comparisons each one makes. Create `my-code/sorting_lab.py`.

**Requirements**

- [ ] Your own `bubble_sort`, `insertion_sort`, `merge_sort` and `quick_sort` (last item as pivot), each returning a new sorted list
- [ ] Each sort also counts its comparisons in a shared counter, such as a dictionary `counter = {"comparisons": 0}` that you reset before every run
- [ ] `make_inputs(n)` returns four lists of size `n`: random (`random.sample(range(n), n)`), sorted, reversed and nearly sorted (sorted, then swap 5 random pairs)
- [ ] Every result is checked against `sorted()`; the program stops with a clear message if any sort is wrong
- [ ] A report prints a table of comparison counts for `n = 300`: one row per sort, one column per input type
- [ ] A short comment at the end of the file explains the two most surprising numbers in your table

Example report (your random and nearly sorted columns will differ, because the inputs are random):

```
n = 300          random     sorted   reversed     nearly
bubble            44499        299      44850      36072
insertion         23063        299      44850       1206
merge              2104       1180       1308       1485
quick              2578      44850      44850      20448
```

<details><summary>Hint 1</summary>

Keep the counting separate from the sort logic: write a helper `less(left, right)` that increments the counter and returns `left < right`, and use it for every comparison. All four sorts then count comparisons in the same way.
</details>

<details><summary>Hint 2</summary>

Quick sort on a sorted list of 300 items recurses 300 levels deep, below Python's default limit of 1,000. With `n = 2000` it raises `RecursionError`: the worst case from lesson Section 6 in practice. Add a `quick_sort_random` that chooses a random pivot and compare its row.
</details>

**Extensions**

- Add `counting_sort` for inputs from `range(100)` and show that it makes no comparisons at all.
- Time each sort with `time.perf_counter()` and compare the timings with the comparison counts. Do both measures rank the sorts in the same order? If not, explain what the comparison count leaves out.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Sorting Lab prints a comparison table for four sorts and four input types
- [ ] Traced merge sort and quick sort on paper for `[38, 27, 43, 3, 9, 82, 10, 15]`
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 9: Binary Search](../topic-09-binary-search/lesson.md)
