# Topic 8: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 8 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Draw the input on paper first: boxes for list items, arrows for the steps.
- Do not call `sorted()` or `.sort()` in Exercises 1, 2, 3, 7 and 8. In the others, the built-in sort is the right tool.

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

Start from the `bubble_sort` in lesson Section 2. Add a counter that goes up by one inside the `if` that swaps. Remove the `print` of each pass.
</details>

<details><summary>Hint 2</summary>

An empty list has no passes at all: `range(len(items) - 1)` is `range(-1)`, which is empty, so the loop never runs. Check that your function still returns `([], 0)`.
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

When `key` is `None`, replace it with a function that returns the item unchanged: `lambda item: item`. Then the rest of the code can always call `key(...)`.
</details>

<details><summary>Hint 2</summary>

Stability depends on one symbol. Shift a card right only while its key is **strictly** greater than the key of the card you are placing. What happens to `"pear"` and `"kiwi"` if you use `>=`?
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

Write a small helper `add(price)` that appends `price` only if the result is empty or its last item is different from `price`. Because the output is sorted, a duplicate can only ever be equal to the last item.
</details>

<details><summary>Hint 2</summary>

Use `add` everywhere you would append: inside the main loop and in the two loops that copy the leftovers. Duplicates can also appear inside one list, as in `[4, 4]`.
</details>

---

## Level 2: Application

### Exercise 4: Game leaderboard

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

The key returns a tuple with three parts, one per rule, in order of importance.
</details>

<details><summary>Hint 2</summary>

Only the score must go from high to low. Put a minus sign in front of the score and leave the other two parts as they are.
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

Count first, in one O(n) pass. `collections.Counter` does this for you.
</details>

<details><summary>Hint 2</summary>

The key for an item is a tuple: its count, made negative so that bigger counts come first, then the item itself. Total time: O(n) to count plus O(n log n) to sort.
</details>

---

### Exercise 6: Sort app versions

Version numbers look like `"1.10"` and `"1.2.1"`. Sorting them as text puts `"1.10"` before `"1.2"`, which is wrong. Write `sort_versions(versions)` that returns a new list sorted the way people read versions: compare the first number, then the second, and so on. A shorter version comes first when it is a prefix of a longer one, so `"1.2"` comes before `"1.2.0"`.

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

Turn `"1.2.1"` into the tuple `(1, 2, 1)`: split on the dot and convert each part with `int()`.
</details>

<details><summary>Hint 2</summary>

Tuples already compare item by item, and a shorter tuple that matches the start of a longer one counts as smaller: `(1, 2) < (1, 2, 0)` is `True`. So the tuple is the whole key.
</details>

---

## Level 3: Challenge

### Exercise 7: Count inversions

An **inversion** is a pair of positions `i < j` where `nums[i] > nums[j]`. The count measures how far a list is from sorted. Write `count_inversions(nums)` that returns the number of inversions in O(n log n) time. Write the O(n^2) version with two loops too, and use it to check your answers.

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

Change merge sort so it returns two things: the sorted list and the number of inversions inside it. The total is the inversions in the left half, plus those in the right half, plus those that cross from left to right.
</details>

<details><summary>Hint 2</summary>

The crossing inversions are found in the merge step. When you take `right[j]` because it is smaller than `left[i]`, it is also smaller than every item still waiting in the left half. How many items is that? Add that number to the count.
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

Write a `merge_two(first, second)` helper first. Then, while there is more than one list, build a new list of lists by merging lists 0 and 1, lists 2 and 3, and so on. An odd list out passes to the next round unchanged.
</details>

<details><summary>Hint 2</summary>

Each round halves the number of lists, so there are `log k` rounds, and each round touches all `N` items once. Merging the lists one by one into a growing result instead would be O(N x k). Topic 11 shows a third way, with a heap.
</details>

---

## Project: Sorting Lab

Build a tool that runs your own sorts side by side, checks they are correct and shows which inputs make each one slow. Create `my-code/sorting_lab.py`.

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

Keep the counting out of the sort logic: write a helper `less(left, right)` that adds one to the counter and returns `left < right`, and use it for every comparison. Then the four sorts count in exactly the same way.
</details>

<details><summary>Hint 2</summary>

Quick sort on a sorted list of 300 items recurses 300 levels deep, under Python's limit of 1,000. If you try `n = 2000`, it will raise `RecursionError`. That is the worst case from lesson Section 6 showing up for real. Add a `quick_sort_random` that picks a random pivot and compare its row.
</details>

**Extensions**

- Add `counting_sort` for inputs from `range(100)` and show that it makes no comparisons at all.
- Time each sort with `time.perf_counter()` as well, and compare the timings with the comparison counts. Do they rank the sorts in the same order?

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Sorting Lab prints a comparison table for four sorts and four input types
- [ ] Traced merge sort and quick sort on paper for `[38, 27, 43, 3, 9, 82, 10, 15]`
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 9: Binary Search](../topic-09-binary-search/lesson.md)
