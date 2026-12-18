# Topic 8: Sorting Algorithms

Sorting means putting items in order: prices from cheap to expensive, names from A to Z, scores from high to low. In real code you almost always call Python's built-in `sorted()`, but interviews still ask how sorting works, because the ideas behind it come back everywhere: comparing neighbours, splitting a problem in half, and partitioning around a chosen value. This topic starts with three simple sorts you can do by hand with playing cards, then the two fast ones every interviewer knows, merge sort and quick sort. You will learn what a stable sort is, how to sort by several keys in Python, when you can beat O(n log n) with counting, and four interview problems that are solved by sorting or by a sorting idea.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why sorting first makes many problems easier: binary search, two pointers and grouping
- Trace bubble sort, selection sort and insertion sort pass by pass on paper
- Write merge sort, including the merge step with two pointers
- Write quick sort with a partition step, and explain its worst case on sorted input
- Explain what a stable sort is and why it matters when you sort by two keys
- Use `sorted()` and `list.sort()` with `key=` and `reverse=`, including tuple keys for several criteria
- Use counting sort when the values come from a small range
- Compare the sorting algorithms by best, average and worst time, space and stability
- Solve sort colours, merge intervals, kth largest and largest number

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Sorting** | Putting items in order by some rule | `[3, 1, 2]` becomes `[1, 2, 3]` |
| **Ascending order** | Smallest first | `1, 2, 3` or `A, B, C` |
| **Descending order** | Largest first | `sorted(x, reverse=True)` |
| **Comparison sort** | A sort that only learns about items by comparing two of them | merge sort, quick sort |
| **Pass** | One trip through the list in a simple sort | bubble sort pass 1 |
| **Swap** | Exchanging two items in a list | `a[i], a[j] = a[j], a[i]` |
| **In place** | Sorting inside the same list with O(1) or O(log n) extra memory | `my_list.sort()` |
| **Stable sort** | A sort that keeps items with equal keys in their original order | Python's `sorted()` |
| **Divide and conquer** | Split a problem into smaller copies, solve them, combine the answers | merge sort |
| **Merge** | Combine two sorted lists into one sorted list | `[1, 4]` and `[2, 3]` give `[1, 2, 3, 4]` |
| **Pivot** | The value quick sort compares every other item with | the last item |
| **Partition** | Rearrange a list so smaller items sit left of the pivot and larger items right | `[2, 1, 5, 9, 7]` around `5` |
| **Key function** | A function that turns each item into the value to sort by | `key=len` |
| **Comparator** | A function that compares two items and returns negative, zero or positive | `lambda a, b: a - b` |
| **Timsort** | The algorithm behind Python's `sorted()` and `sort()` | finds sorted runs and merges them |
| **Run** | A stretch of items that is already in order | `3, 5, 9` inside `[3, 5, 9, 2, 4]` |
| **Counting sort** | A sort that counts how many times each value appears instead of comparing | exam marks from 0 to 10 |
| **Bucket** | A list that collects all the items with one key value, in input order | `buckets[5]` holds every 5-star review |
| **Quickselect** | Quick sort's partition used to find the kth smallest item without sorting everything | median of a list |

Terms used from earlier days and topics: keyword arguments (Day 1); tuple comparison, `key=len` and `lambda` (Day 5); `nonlocal` (Day 9); O(n log n) and in place (Topic 1); two pointers (Topic 4); recursion and the call stack (Topic 7).

## Recall

1. Why is merge sort O(n log n)? (Topic 1, Section 8)
2. Two pointers start at both ends of a sorted list. One finds pairs that add up to a target. Which pointer moves when the sum is too small?
3. What two parts does every recursive function need?

<details>
<summary>Answers</summary>

1. The list is halved about `log n` times, and merging all the pieces on one level touches every item once, which is `n` steps per level (Topic 1).
2. The left pointer moves right, to a bigger number. The list is sorted, so that is the only way to make the sum larger (Topic 4).
3. A base case that stops the recursion, and a recursive case that calls the function on a smaller input (Topic 7).

</details>

---

## 1. Why Sorting Matters

Picture a pile of 500 exam papers in random order. A student asks for their mark. You must look through the whole pile. Now picture the same pile sorted by roll number. You open it in the middle, see whether you are too high or too low, and find the paper in a few looks. Sorting took some work once, but every later question became fast.

![A messy list of prices 42, 7, 19, 7, 88, 19, 3 becomes 3, 7, 7, 19, 19, 42, 88 after sorting. Sorted data unlocks three patterns: binary search keeps one half each step, two pointers walk in from both ends, and grouping finds equal items sitting next to each other.](images/why-sort.svg)

That is the main reason interviewers care about sorting. A sorted list unlocks three patterns:

| After sorting you can... | Because... | Example |
|---|---|---|
| Binary search, O(log n) | you know which half the answer is in | find a price in a sorted price list (Topic 9) |
| Use two pointers from both ends, O(n) | moving a pointer makes the value bigger or smaller | find two prices that add up to a gift card balance |
| Group equal items, O(n) | equal items sit next to each other | find duplicate bookings |

```python
prices = [42, 7, 19, 7, 88, 19, 3]
ordered = sorted(prices)
print(ordered)

# Grouping: equal values are now neighbours, so one pass finds duplicates
dupes = [ordered[i] for i in range(1, len(ordered)) if ordered[i] == ordered[i - 1]]
print(dupes)

# Two pointers: find two prices that add up to 49
left, right = 0, len(ordered) - 1
while left < right:
    total = ordered[left] + ordered[right]
    if total == 49:
        print(ordered[left], ordered[right])
        break
    if total < 49:
        left += 1
    else:
        right -= 1
```

Output:

```
[3, 7, 7, 19, 19, 42, 88]
[7, 19]
7 42
```

An idea to remember for interviews: **sort first, then solve in O(n), gives O(n log n) in total**. That often beats an O(n^2) solution without sorting.

---

## 2. Bubble Sort

Bubble sort walks along the list and compares each pair of neighbours. If they are in the wrong order, it swaps them. One trip along the list is called a **pass**. After the first pass the largest item has "bubbled" to the end, like a bubble rising in water. After the second pass the second largest is in place, and so on.

![Bubble sort on 5, 1, 4, 2, 8. In pass 1 the pair being compared moves right: 5 and 1 swap, 5 and 4 swap, 5 and 2 swap, 5 and 8 stay. After pass 1 the 8 is in its final place. After pass 2 the list is 1, 2, 4, 5, 8. Pass 3 makes no swaps, so the sort stops early.](images/bubble-passes.svg)

Real-world example: children lining up by height. Each child looks at the one next to them and they swap places if the taller one is in front. After enough rounds the line is in order.

```python
def bubble_sort(items):
    a = items[:]                         # work on a copy
    n = len(a)
    for p in range(n - 1):
        swapped = False
        for i in range(n - 1 - p):       # the last p items are already in place
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        print(f"pass {p + 1}: {a}")
        if not swapped:                  # no swaps: the list is sorted, stop early
            break
    return a

result = bubble_sort([5, 1, 4, 2, 8])
```

Output:

```
pass 1: [1, 4, 2, 5, 8]
pass 2: [1, 2, 4, 5, 8]
pass 3: [1, 2, 4, 5, 8]
```

Pass 3 made no swaps, so the function stopped early. That early exit gives bubble sort a best case of O(n) on a list that is already sorted: one pass, no swaps, done.

- Time: O(n^2) in the average and worst case. Each pass is up to `n` comparisons, and there are up to `n` passes.
- Space: O(1) extra. It swaps inside the list.
- Stable: yes. It only swaps when the left item is strictly bigger, so equal items never jump over each other.

Bubble sort is almost never used in real code. Interviewers ask about it to see whether you can explain why it is slow.

---

## 3. Selection Sort

Selection sort finds the smallest item and swaps it to the front. Then it finds the smallest item in the rest and swaps it to the second position. It repeats until the unsorted part is empty.

![Selection sort on 5, 1, 4, 2, 8. For place 0 the smallest item, 1, swaps with 5. For place 1 the smallest of the rest, 2, swaps with 5. For places 2 and 3 the smallest is already there. The sorted part, in green, grows from the left by one item each round.](images/selection-passes.svg)

Real-world example: picking players for a team in order of age. You scan the whole group, call out the youngest, and they step to the front of the line. Then you scan everyone left for the next youngest.

```python
def selection_sort(items):
    a = items[:]
    n = len(a)
    for start in range(n - 1):
        smallest = start
        for i in range(start + 1, n):    # scan the unsorted part
            if a[i] < a[smallest]:
                smallest = i
        a[start], a[smallest] = a[smallest], a[start]
        print(f"place {start}: {a}")
    return a

result = selection_sort([5, 1, 4, 2, 8])
```

Output:

```
place 0: [1, 5, 4, 2, 8]
place 1: [1, 2, 4, 5, 8]
place 2: [1, 2, 4, 5, 8]
place 3: [1, 2, 4, 5, 8]
```

- Time: O(n^2) always, even on a sorted list, because it must scan the rest every time to be sure it found the smallest.
- Space: O(1) extra.
- Swaps: at most `n - 1`. That is its one strength: useful when writing to memory is very expensive.
- Stable: **no**. The long-distance swap can jump an item over an equal one. Section 7 shows an example.

---

## 4. Insertion Sort

Insertion sort is how most people sort a hand of playing cards. You hold the sorted cards in your left hand. You pick up the next card, slide it left past every bigger card, and drop it into its place. The sorted part grows by one card each time.

![Sorting a hand of cards. The hand holds 1, 4 and 5 in order and the table still has 2 and 8. You pick up the 2, slide it left past 5 and 4, and drop it between 1 and 4. The hand becomes 1, 2, 4, 5 and grows by one card.](images/card-hand.svg)

The list is split into two parts: a sorted part on the left (the cards in your hand) and an unsorted part on the right (the cards still on the table). Each step takes the first unsorted item and inserts it into the sorted part.

### Pass by pass

Here is the same idea on the list `[5, 1, 4, 2, 8]`. The item being placed is called `card`. Every bigger item in the sorted part shifts one step right to open a gap, and the card drops into the gap.

![Insertion sort on 5, 1, 4, 2, 8, one row per step. The green sorted part grows from the left. 1 slides past 5. 4 slides past 5. 2 slides past 5 and 4. 8 stays where it is because nothing in the sorted part is bigger.](images/insertion-passes.svg)

```python
def insertion_sort(items):
    a = items[:]
    for i in range(1, len(a)):
        card = a[i]                      # the new card to place
        j = i - 1
        while j >= 0 and a[j] > card:    # shift bigger cards one step right
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = card                  # drop the card into the gap
        print(f"insert {card}: {a}")
    return a

result = insertion_sort([5, 1, 4, 2, 8])
```

Output:

```
insert 1: [1, 5, 4, 2, 8]
insert 4: [1, 4, 5, 2, 8]
insert 2: [1, 2, 4, 5, 8]
insert 8: [1, 2, 4, 5, 8]
```

- Time: O(n^2) in the worst case (a list in reverse order: every card slides all the way left). O(n) in the best case (already sorted: no card moves).
- Space: O(1) extra.
- Stable: yes. The `while` loop stops at an equal card, so equal cards keep their order.

### Nearly sorted data

Insertion sort is fast when the list is **nearly sorted**, because each item only moves a short distance. That is why real sorting libraries, including Python's own, use insertion sort for small pieces of about 32 to 64 items.

```python
def count_shifts(items):
    a, shifts = items[:], 0
    for i in range(1, len(a)):
        card, j = a[i], i - 1
        while j >= 0 and a[j] > card:
            a[j + 1] = a[j]
            j -= 1
            shifts += 1
        a[j + 1] = card
    return shifts

print(count_shifts([1, 2, 3, 5, 4, 6, 7, 8]))   # nearly sorted
print(count_shifts([8, 7, 6, 5, 4, 3, 2, 1]))   # reversed: the worst case
```

Output:

```
1
28
```

One shift for the nearly sorted hand, 28 shifts (which is `8 * 7 / 2`) for the reversed one.

---

## 5. Merge Sort

Imagine a teacher with 8 exam papers to sort by mark. She splits the pile in two and hands each half to a friend. Each friend splits their half again and passes it on, until every person holds a single paper, and a single paper is already sorted. Then the pairs of people merge their papers into a sorted pile, those piles merge again, and the teacher finally merges two sorted halves. This is **divide and conquer**: split, solve the small pieces, combine.

![A teacher splits 8 exam papers between two friends, 4 each. Each friend splits again, 2 papers each, and again until every person holds one paper with one mark: 38, 27, 43, 3, 9, 82, 10, 15. One paper is already sorted. Then the sorted piles are merged back up the same tree.](images/exam-papers.svg)

Merge sort has two parts:

1. **Split** the list in half, sort each half with merge sort (recursion), stop when a piece has 0 or 1 item.
2. **Merge** the two sorted halves into one sorted list.

### The split tree

Splitting 8 items gives 3 levels of halving, because `log2(8) = 3`. Every level of merging touches all 8 items once. So the work is `n` per level times `log n` levels: **O(n log n)**, in the best, average and worst case alike.

![Merge sort on 38, 27, 43, 3, 9, 82, 10, 15. Three rows of splitting halve the list until every piece has one item. Three rows of merging then build sorted pairs 27 38, 3 43, 9 82, 10 15, then sorted fours 3 27 38 43 and 9 10 15 82, then the sorted list 3, 9, 10, 15, 27, 38, 43, 82.](images/merge-sort-tree.svg)

```python
def merge_sort(items):
    if len(items) <= 1:                  # base case: 0 or 1 item is sorted
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid])       # sort each half
    right = merge_sort(items[mid:])
    return merge(left, right)            # combine them
```

### The merge step

Merging two sorted lists uses **two pointers**, one at the front of each list. Compare the two front items, take the smaller one, and move that pointer forward. When one list runs out, copy the rest of the other. Each item is taken once, so merging is O(n).

![Merging the sorted lists 3, 27, 38, 43 and 9, 10, 15, 82 with two pointers i and j. Step 1 compares 3 and 9 and takes 3. Step 2 compares 27 and 9 and takes 9. Step 3 compares 27 and 10 and takes 10. Later the right list has only 82 left after the left list empties, so 82 is copied to the end, giving 3, 9, 10, 15, 27, 38, 43, 82.](images/merge-step.svg)

```python
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # <= keeps equal items in order: stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])              # one of these two is empty
    result.extend(right[j:])
    return result

print(merge([3, 27, 38, 43], [9, 10, 15, 82]))
print(merge_sort([38, 27, 43, 3, 9, 82, 10, 15]))
```

Output:

```
[3, 9, 10, 15, 27, 38, 43, 82]
[3, 9, 10, 15, 27, 38, 43, 82]
```

- Time: O(n log n) always. No input is a bad case for merge sort.
- Space: O(n) extra for the merged lists, plus O(log n) for the recursion. This extra memory is its main cost.
- Stable: yes, thanks to `<=` in the merge.

Merge sort is the right choice when you need a guaranteed O(n log n), when the data is a linked list (merging needs no index jumps), or when the data is too big for memory and lives in files: sort chunks, then merge the sorted files.

---

## 6. Quick Sort

Quick sort also divides and conquers, but it does the hard work **before** recursing instead of after. It picks one item, the **pivot**, and **partitions** the list: everything smaller goes left of the pivot, everything bigger goes right. Now the pivot is in its final place. Quick sort then sorts the left part and the right part the same way.

![Quick sort on 7, 2, 9, 4, 3, 8, 5. The pivot 5 splits the list into smaller items 2, 4, 3 on the left and bigger items 7, 9, 8 on the right, and 5 is now in its final place. The left part uses pivot 3 and the right part uses pivot 8. Every pivot lands in its final place, giving 2, 3, 4, 5, 7, 8, 9.](images/quick-sort-idea.svg)

Real-world example: a librarian sorting returned books by shelf number. She picks the book for shelf 50 and makes two heaps: below 50 on the left, above 50 on the right. Then she does the same to each heap with a new pivot book.

The idea is easiest to see with list comprehensions. This version is short and correct but uses O(n) extra memory:

```python
def quick_sort_simple(items):
    if len(items) <= 1:
        return items
    pivot = items[-1]
    smaller = [x for x in items[:-1] if x <= pivot]
    larger = [x for x in items[:-1] if x > pivot]
    return quick_sort_simple(smaller) + [pivot] + quick_sort_simple(larger)

print(quick_sort_simple([7, 2, 9, 4, 3, 8, 5]))
```

Output:

```
[2, 3, 4, 5, 7, 8, 9]
```

### Partition in place

Interviewers usually want the in-place version. The **Lomuto partition**, the most common in-place partition method, keeps a boundary `b`. Everything left of `b` is smaller than the pivot. A second pointer `j` scans the list. When `a[j]` is smaller than the pivot, swap it to the boundary and move the boundary right. At the end, swap the pivot into the boundary position.

![Lomuto partition of 7, 2, 9, 4, 3, 8 with pivot 5 at the end. Each row shows the list before one step. Pointer j scans left to right and b marks the end of the smaller zone. 7 is skipped. 2 is smaller, so it swaps with a[b] and b moves right. 9 is skipped. 4 and then 3 are swapped into the smaller zone. 8 is skipped. Finally the pivot swaps into position b, index 3, giving 2, 4, 3, 5, 9, 8, 7.](images/lomuto-partition.svg)

```python
def partition(a, low, high, show=False):
    pivot = a[high]                      # use the last item as the pivot
    b = low                              # a[low:b] holds items smaller than the pivot
    for j in range(low, high):
        if a[j] < pivot:
            a[b], a[j] = a[j], a[b]
            b += 1
            if show:
                print(f"j={j}: {a[b - 1]} < {pivot}, move it left -> {a}")
    a[b], a[high] = a[high], a[b]        # put the pivot between the two parts
    if show:
        print(f"pivot {pivot} placed at index {b} -> {a}")
    return b

nums = [7, 2, 9, 4, 3, 8, 5]
p = partition(nums, 0, len(nums) - 1, show=True)
```

Output:

```
j=1: 2 < 5, move it left -> [2, 7, 9, 4, 3, 8, 5]
j=3: 4 < 5, move it left -> [2, 4, 9, 7, 3, 8, 5]
j=4: 3 < 5, move it left -> [2, 4, 3, 7, 9, 8, 5]
pivot 5 placed at index 3 -> [2, 4, 3, 5, 9, 8, 7]
```

After one partition, `5` is at index 3, its final place. Everything left of it is smaller and everything right of it is bigger. Now recurse on both sides:

```python
def quick_sort(a, low=0, high=None):
    if high is None:
        high = len(a) - 1
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p - 1)        # left part
        quick_sort(a, p + 1, high)       # right part
    return a

print(quick_sort([7, 2, 9, 4, 3, 8, 5]))
```

Output:

```
[2, 3, 4, 5, 7, 8, 9]
```

### The worst case: already sorted input

When the pivot splits the list into two halves of similar size, quick sort does O(n log n) work, like merge sort. But if the pivot is always the largest item, one side is empty and the other has `n - 1` items. The levels shrink by one item at a time, so there are `n` levels and the work is **O(n^2)**. With "last item as pivot", that happens on a list that is **already sorted**, which is very common in real data.

![Left: on mixed input the pivot splits the list into halves, 8 then 4 and 4, then 2s, then 1s: about log n levels, O(n log n). Right: on sorted input 1 to 8 the last item is always the largest, so each level only removes the pivot: 8 items, then 7, then 6, down to 1. That is n levels and O(n squared) work.](images/quick-sort-worst.svg)

```python
def count_comparisons(a, choose_middle=False):
    count = 0
    def sort(low, high):
        nonlocal count
        if low >= high:
            return
        if choose_middle:                # move the middle item to the end first
            mid = (low + high) // 2
            a[mid], a[high] = a[high], a[mid]
        pivot, b = a[high], low
        for j in range(low, high):
            count += 1
            if a[j] < pivot:
                a[b], a[j] = a[j], a[b]
                b += 1
        a[b], a[high] = a[high], a[b]
        sort(low, b - 1)
        sort(b + 1, high)
    sort(0, len(a) - 1)
    return count

mixed = [(i * 73) % 200 for i in range(200)]     # 0..199 in a scrambled order
print(count_comparisons(mixed))
print(count_comparisons(list(range(200))))       # sorted: the worst case
print(count_comparisons(list(range(200)), choose_middle=True))
```

Output:

```
1409
19900
1153
```

The sorted list needs `200 * 199 / 2 = 19,900` comparisons. Choosing the middle item as the pivot fixes the sorted case. Real libraries choose a **random** pivot or the **median of three**: the middle value of the first, middle and last items. Both make the worst case extremely unlikely.

- Time: O(n log n) on average, O(n^2) in the worst case.
- Space: O(log n) on average for the recursion, O(n) in the worst case. No extra list.
- Stable: no. Partition swaps items over long distances.

In practice quick sort is often the fastest comparison sort, because it works inside one list and touches memory in order.

---

## 7. Stability: Sorting by Two Keys

A sort is **stable** when items with equal keys keep the order they had before sorting. This only matters when you sort by part of an item, such as sorting students by grade while each student also has a name.

![Students sorted by name: Asha B, Ben A, Chen B, Dev A, Eva C. After a stable sort by grade: Ben A, Dev A, Asha B, Chen B, Eva C. Ben is still before Dev and Asha is still before Chen, because equal grades keep their earlier order.](images/stable-sort.svg)

Real-world example: an online shop lists products by name. The user clicks "sort by price". Products with the same price should still appear in name order, as they were. A stable sort guarantees that.

```python
students = [("Asha", "B"), ("Ben", "A"), ("Chen", "B"), ("Dev", "A"), ("Eva", "C")]
# Already in name order. Now sort by grade only.
by_grade = sorted(students, key=lambda s: s[1])
print(by_grade)
```

Output:

```
[('Ben', 'A'), ('Dev', 'A'), ('Asha', 'B'), ('Chen', 'B'), ('Eva', 'C')]
```

Inside grade A, Ben is still before Dev. Inside grade B, Asha is still before Chen. Python's `sorted()` and `list.sort()` are **always stable**.

This gives a useful trick: to sort by two keys, sort by the **less important** key first, then by the **more important** key. The second sort keeps the order of the first inside each group.

Selection sort is not stable. Watch the two 4s swap their order:

```python
def selection_sort_by(items, key):
    a = items[:]
    for start in range(len(a) - 1):
        smallest = min(range(start, len(a)), key=lambda i: key(a[i]))
        a[start], a[smallest] = a[smallest], a[start]
    return a

cards = [(4, "hearts"), (4, "spades"), (3, "clubs")]
print(selection_sort_by(cards, key=lambda c: c[0]))
print(sorted(cards, key=lambda c: c[0]))
```

Output:

```
[(3, 'clubs'), (4, 'spades'), (4, 'hearts')]
[(3, 'clubs'), (4, 'hearts'), (4, 'spades')]
```

Selection sort moved `(3, "clubs")` to the front by swapping it with `(4, "hearts")`, which jumped hearts past spades. `sorted()` kept hearts before spades.

---

## 8. Python's sorted() and sort()

You will use the built-in sort far more often than any sort you write yourself. There are two forms:

![sorted(words, key=len). Each word, banana, apple, Fig and cherry, is turned into its key: 6, 5, 3 and 6. The list is sorted by the keys, giving Fig, apple, banana, cherry. banana stays before cherry because their keys tie and the sort is stable.](images/sort-key.svg)

| | `sorted(items)` | `items.sort()` |
|---|---|---|
| Works on | any iterable: list, tuple, string, set, dict keys | lists only |
| Returns | a **new** list | `None`; it changes the list in place |
| Original | unchanged | changed |

Both accept `key=` (a function that gives the value to sort by) and `reverse=True` (largest first). Both are O(n log n) time and stable.

```python
words = ["banana", "apple", "Fig", "cherry"]
print(sorted(words))                     # capitals come before lowercase letters
print(sorted(words, key=str.lower))      # ignore case
print(sorted(words, key=len))            # shortest first; equal lengths keep their order
print(sorted(words, key=len, reverse=True))

words.sort()
print(words)
print(words.sort())                      # sort() returns None
```

Output:

```
['Fig', 'apple', 'banana', 'cherry']
['apple', 'banana', 'cherry', 'Fig']
['Fig', 'apple', 'banana', 'cherry']
['banana', 'cherry', 'apple', 'Fig']
['Fig', 'apple', 'banana', 'cherry']
None
```

The key function is called **once per item**, not once per comparison. Python computes all the keys first, then sorts by them. So an expensive key costs O(n), not O(n log n).

Sorting a dictionary by its values is a very common interview step, for example to rank words by how often they appear:

```python
stock = {"apple": 40, "mango": 12, "kiwi": 7, "pear": 40}
by_count = sorted(stock.items(), key=lambda kv: kv[1], reverse=True)
print(by_count)
print([name for name, count in by_count[:2]])
```

Output:

```
[('apple', 40), ('pear', 40), ('mango', 12), ('kiwi', 7)]
['apple', 'pear']
```

### How Python sorts: Timsort

Python uses **Timsort**, designed by Tim Peters in 2002. Real data is often partly sorted: log files are mostly in time order, a playlist has only a few new songs at the end. Timsort scans the list for **runs**, stretches that are already ascending (or strictly descending, which it reverses). It makes short runs longer with insertion sort, because insertion sort is fast on small and nearly sorted pieces. Then it merges the runs, like merge sort, with smart rules for which runs to merge first. The result: O(n) on sorted data, O(n log n) in the worst case, stable, and O(n) extra memory.

![Timsort on 1, 4, 7, 9, 8, 5, 2, 3, 6, 10, 11. It finds three runs: 1 4 7 9 going up, 8 5 2 going down which it reverses to 2 5 8, and 3 6 10 11 going up. It merges the first two runs into 1 2 4 5 7 8 9, then merges with the last run to get the sorted list.](images/timsort-runs.svg)

---

## 9. Sorting by Multiple Keys

Tuples compare item by item: first items first, and only when they are equal, the second items, and so on (Day 5). So a key function that returns a tuple sorts by several keys at once.

![Each player becomes a key tuple: Riya 88 becomes minus 88 and Riya, Arjun 95 becomes minus 95 and Arjun, and so on. Tuples compare their first items first. Arjun and Aditi tie on minus 95, so their names decide and Aditi comes first. The result is Aditi 95, Arjun 95, Meera 88, Riya 88, Kabir 72.](images/tuple-keys.svg)

Real-world example: a leaderboard sorts players by points, highest first, and breaks ties by name, A to Z.

```python
players = [("Riya", 88), ("Arjun", 95), ("Meera", 88), ("Kabir", 72), ("Aditi", 95)]

ranked = sorted(players, key=lambda p: (-p[1], p[0]))   # points down, then name up
for name, points in ranked:
    print(points, name)
```

Output:

```
95 Aditi
95 Arjun
88 Meera
88 Riya
72 Kabir
```

The minus sign turns "highest points first" into "smallest negative first", so both parts of the tuple can sort ascending. That trick only works for numbers. You cannot write `-name`. When you need a string in descending order, use stability instead: two sorts, the less important key first.

```python
# Name Z to A, then points high to low (the main key)
step1 = sorted(players, key=lambda p: p[0], reverse=True)
step2 = sorted(step1, key=lambda p: p[1], reverse=True)
print(step2)
```

Output:

```
[('Arjun', 95), ('Aditi', 95), ('Riya', 88), ('Meera', 88), ('Kabir', 72)]
```

`operator.itemgetter` builds a key function for you and is a little faster than a `lambda`:

```python
from operator import itemgetter

orders = [("2026-03-02", "Ben", 40), ("2026-03-01", "Asha", 25), ("2026-03-01", "Chen", 90)]
print(sorted(orders, key=itemgetter(0, 2)))    # by date, then by amount
```

Output:

```
[('2026-03-01', 'Asha', 25), ('2026-03-01', 'Chen', 90), ('2026-03-02', 'Ben', 40)]
```

---

## 10. Counting Sort for Small Ranges

A **comparison sort** learns the order only by comparing two items at a time. Every comparison sort needs about `n log n` comparisons in the worst case. That is a proven limit. But if the values are whole numbers from a **small range**, you do not need to compare at all. Count how many times each value appears, then write the values out in order.

![Counting sort on the marks 7, 3, 10, 3, 7, 0, 9, 7, which range from 0 to 10. One counter per mark: mark 0 appears once, 3 twice, 7 three times, 9 once, 10 once, the rest zero. Writing each mark as many times as its count gives 0, 3, 3, 7, 7, 7, 9, 10. No comparisons are needed.](images/counting-sort.svg)

Real-world example: a teacher sorts 300 quiz papers marked from 0 to 10. She does not compare papers. She makes 11 piles, one per mark, drops each paper on its pile, then stacks the piles from 0 to 10.

```python
def counting_sort(marks, max_mark):
    counts = [0] * (max_mark + 1)        # one counter per possible value
    for m in marks:
        counts[m] += 1
    result = []
    for value, how_many in enumerate(counts):
        result.extend([value] * how_many)
    return result

marks = [7, 3, 10, 3, 7, 0, 9, 7]
print(counting_sort(marks, 10))
```

Output:

```
[0, 3, 3, 7, 7, 7, 9, 10]
```

- Time: O(n + k), where `k` is the size of the range. For 300 papers and 11 marks that is about 311 steps.
- Space: O(k) for the counters.
- When to use it: ages (0 to 120), marks, ratings (1 to 5), letters (26). Not for prices or names, where the range is huge.

### The bucket idea

When items carry more data than one number, keep a list per value instead of a count. These lists are called **buckets**. Putting items into buckets in input order keeps the sort stable.

```python
reviews = [("Asha", 5), ("Ben", 3), ("Chen", 5), ("Dev", 1), ("Eva", 3)]
buckets = [[] for _ in range(6)]         # ratings 0 to 5
for name, stars in reviews:
    buckets[stars].append(name)
for stars in range(5, 0, -1):
    if buckets[stars]:
        print(stars, buckets[stars])
```

Output:

```
5 ['Asha', 'Chen']
3 ['Ben', 'Eva']
1 ['Dev']
```

The same idea solves "top k most frequent" in O(n): use each item's count as its bucket number, then read the buckets from the highest count down. Topic 11 solves top k problems with a heap instead.

---

## 11. Big O of the Sorting Algorithms

Here is every sort from this topic side by side. Learn this table: interviewers often ask "which sort would you use here, and why?"

![A colour-coded table of the sorting algorithms. Bubble, selection and insertion sort are O(n squared) on average; bubble and insertion are O(n) at best. Merge sort is O(n log n) always with O(n) space and is stable. Quick sort is O(n log n) on average, O(n squared) worst, O(log n) space, not stable. Timsort is O(n) best, O(n log n) worst, stable. Counting sort is O(n plus k).](images/sort-compare.svg)

| Algorithm | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Bubble sort | O(n) | O(n^2) | O(n^2) | O(1) | yes |
| Selection sort | O(n^2) | O(n^2) | O(n^2) | O(1) | no |
| Insertion sort | O(n) | O(n^2) | O(n^2) | O(1) | yes |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | yes |
| Quick sort | O(n log n) | O(n log n) | O(n^2) | O(log n) | no |
| Timsort (`sorted`) | O(n) | O(n log n) | O(n log n) | O(n) | yes |
| Counting sort | O(n + k) | O(n + k) | O(n + k) | O(k) | yes (bucket form) |

How to use this table in an interview:

- **"Sort it" inside a bigger solution:** call `sorted()` and count it as O(n log n) time and O(n) space.
- **"Implement a sort":** write merge sort (guaranteed, stable) or quick sort (in place, fast on average) and say the trade-off.
- **Nearly sorted data:** insertion sort or Timsort, both close to O(n).
- **Small integer range:** counting sort, O(n + k).

---

## 12. Interview Problem: Sort Colours

![Sort colours on 2, 0, 2, 1, 1, 0 with three pointers L for low, M for mid and H for high. Each row shows the list before one decision. A 2 at M swaps with H and H moves left. A 0 at M swaps with L and both move right. A 1 at M just moves M right. The green zones at both ends are finished. It stops when M passes H, with 0, 0, 1, 1, 2, 2.](images/sort-colours.svg)

**Problem.** A list holds only the values 0, 1 and 2 (red, white and blue). Sort it in place in one pass, without calling `sort()`.

Real-world example: a warehouse robot sorts parcels on a belt into three zones: urgent at the front, normal in the middle, slow at the back, walking the belt only once.

This is the **Dutch national flag** problem, named after the three colour bands of that flag. Use **three pointers**:

- `low`: the next place for a 0. Everything before it is 0.
- `mid`: the item being looked at now.
- `high`: the next place for a 2. Everything after it is 2.

Look at `a[mid]`. If it is 0, swap it to `low` and move both `low` and `mid` right. If it is 1, it is already in the middle zone: move `mid` right. If it is 2, swap it to `high` and move `high` left, but do not move `mid`, because the item that came back from `high` has not been checked yet.

```python
def sort_colours(a):
    low, mid, high = 0, 0, len(a) - 1
    while mid <= high:
        if a[mid] == 0:
            a[low], a[mid] = a[mid], a[low]
            low += 1
            mid += 1
        elif a[mid] == 1:
            mid += 1
        else:
            a[mid], a[high] = a[high], a[mid]
            high -= 1                    # mid stays: check the swapped-in item
    return a

print(sort_colours([2, 0, 2, 1, 1, 0]))
print(sort_colours([1, 2, 0]))
print(sort_colours([]))
```

Output:

```
[0, 0, 1, 1, 2, 2]
[0, 1, 2]
[]
```

Time O(n): each step moves `mid` right or `high` left, so the loop runs at most `n` times. Space O(1). Counting sort also works (count the 0s, 1s and 2s, then rewrite), but it takes two passes.

---

## 13. Interview Problem: Merge Intervals (Preview)

![Meetings 9 to 11, 10 to 12, 11 to 12, 13 to 14 and 15 to 16 drawn on a time line after sorting by start time. The first three overlap and merge into one busy block from 9 to 12. 13 to 14 and 15 to 16 stay separate. Result: 9 to 12, 13 to 14, 15 to 16.](images/merge-intervals.svg)

**Problem.** Given meeting times as `[start, end]` pairs, merge every set of overlapping meetings into one block.

Real-world example: a calendar app shows your "busy" blocks. Meetings from 9 to 11 and from 10 to 12 become one busy block from 9 to 12.

Without sorting, any meeting could overlap any other: O(n^2) checks. **Sort by start time first.** Then a meeting can only overlap the block just before it, so one pass is enough.

```python
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):             # sort by start time
        if merged and start <= merged[-1][1]:        # overlaps the last block
            merged[-1][1] = max(merged[-1][1], end)  # stretch the block
        else:
            merged.append([start, end])              # start a new block
    return merged

print(merge_intervals([[9, 11], [15, 16], [10, 12], [13, 14], [11, 12]]))
print(merge_intervals([[1, 4], [2, 3]]))
```

Output:

```
[[9, 12], [13, 14], [15, 16]]
[[1, 4]]
```

Time O(n log n) for the sort plus O(n) for the pass. Space O(n) for the result. Notice `max()`: `[1, 4]` and `[2, 3]` merge to `[1, 4]`, not `[1, 3]`. Topic 14 covers intervals in depth.

---

## 14. Interview Problem: Kth Largest Element

![Quickselect for the 2nd largest of 3, 2, 1, 5, 6, 4, which is index 4 in sorted order. Partitioning around 4 puts 4 at index 3, so the answer must be on the right: the left part 3, 2, 1 is thrown away. Partitioning 6, 5 around 5 puts 5 at index 4, the target, so the answer is 5.](images/quickselect.svg)

**Problem.** Find the kth largest number in an unsorted list. For example, the 2nd largest of `[3, 2, 1, 5, 6, 4]` is `5`.

Real-world example: a game shows "you are 3rd on the leaderboard" and needs the 3rd best score without ranking every player.

**Idea 1: sort.** Sort descending and take index `k - 1`. O(n log n) time. Simple and often good enough. Say it first in an interview.

```python
def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]

print(kth_largest_sort([3, 2, 1, 5, 6, 4], 2))
```

Output:

```
5
```

**Idea 2: quickselect.** Partition around a pivot, as in quick sort. The pivot lands in its final sorted place. If that place is the one you want, stop. Otherwise, recurse into **only one side**, the side that holds the answer. Quick sort recurses into both sides; quickselect throws one away. The work is about `n + n/2 + n/4 + ...`, which adds up to `2n`, so O(n) on average. With a random pivot the O(n^2) worst case is very unlikely.

```python
import random

def kth_largest(nums, k):
    target = len(nums) - k               # kth largest = this index in ascending order
    a = nums[:]
    low, high = 0, len(a) - 1
    while True:
        r = random.randint(low, high)    # random pivot, moved to the end
        a[r], a[high] = a[high], a[r]
        p = partition(a, low, high)      # the function from Section 6
        if p == target:
            return a[p]
        if p < target:
            low = p + 1                  # the answer is on the right
        else:
            high = p - 1                 # the answer is on the left

print(kth_largest([3, 2, 1, 5, 6, 4], 2))
print(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
```

Output:

```
5
4
```

A third idea uses a heap of size `k`, O(n log k) time (Topic 11).

---

## 15. Custom Comparators: Largest Number

Sometimes the order is not "smaller value first" but a rule that compares **two items together**. Python 3's `sorted()` takes only a key function, so you wrap a two-item compare function, called a **comparator**, with `functools.cmp_to_key`. The compare function returns a negative number if `a` should come first, a positive number if `b` should come first, and 0 if they are equal.

![Comparing 3 and 30 by joining them both ways: 3 then 30 gives 330, and 30 then 3 gives 303. 330 is bigger, so 3 goes first. Sorting as plain numbers, biggest first, gives 34, 30, 9, 5, 3 and the number 3430953, which is wrong. Sorting with the pair rule gives 9, 5, 34, 3, 30 and the number 9534330, the largest.](images/largest-number.svg)

**Problem.** Arrange non-negative numbers to form the largest possible number. `[3, 30, 34, 5, 9]` gives `"9534330"`.

Real-world example: building the biggest price tag from a box of number stickers.

Sorting the numbers in descending order fails: `30` would come before `3`, giving `"303"`, but `"330"` is bigger. The right rule compares the two ways of joining a pair: put `a` first if `a + b` is bigger than `b + a` as a string.

```python
from functools import cmp_to_key

def compare(a, b):
    if a + b > b + a:
        return -1                        # a goes first
    if a + b < b + a:
        return 1                         # b goes first
    return 0

def largest_number(nums):
    strs = sorted(map(str, nums), key=cmp_to_key(compare))
    result = "".join(strs)
    return "0" if result[0] == "0" else result   # [0, 0] must give "0", not "00"

print(largest_number([3, 30, 34, 5, 9]))
print(largest_number([10, 2]))
print(largest_number([0, 0]))
```

Output:

```
9534330
210
0
```

Time O(n log n) comparisons, each comparing strings of length up to `d` digits: O(n log n x d). Space O(n). Comparing `"3" + "30" = "330"` with `"30" + "3" = "303"` is the whole trick: say it out loud in the interview.

---

## 16. Sorting in Real Software

| Feature | What gets sorted | Method |
|---|---|---|
| Online shop "sort by price" | product list, ties kept in relevance order | stable built-in sort, often in the database |
| Spreadsheet "sort by column A, then B" | rows | stable sort on a tuple key, or two stable sorts |
| Leaderboards | players by score, then by time | tuple key with a minus sign |
| Database `ORDER BY` on huge tables | rows that do not fit in memory | external merge sort: sort chunks, merge files |
| Git and diff tools | changed lines and file names | merge-style passes over sorted lists |
| Calendar busy blocks | meetings by start time | sort, then merge intervals |
| Search results | pages by relevance score | partial sort: only the top 10 matter (Topic 11) |

The pattern to remember: real systems rarely write a new sort. They choose **what to sort by** (the key), whether ties must keep their order (stability), and whether they need everything sorted or only the top few.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `items = items.sort()` | `items` becomes `None` | `sort()` changes the list in place and returns `None` | `items.sort()` on its own line, or `items = sorted(items)` |
| `sorted(words, len)` | `TypeError: sorted expected 1 argument, got 2` | `key` is keyword-only | `sorted(words, key=len)` |
| `sorted([3, "a", 1])` | `TypeError: '<' not supported between instances of 'str' and 'int'` | Python cannot compare text with numbers | convert first, or use `key=str` |
| `sorted(names, key=lambda n: -n)` | `TypeError: bad operand type for unary -: 'str'` | the minus trick only works for numbers | two stable sorts, or `reverse=True` on that sort |
| `sorted(nums, cmp=compare)` | `TypeError: 'cmp' is an invalid keyword argument for sort()` | Python 3 removed `cmp=` | `key=cmp_to_key(compare)` |
| quick sort on sorted data with the last item as pivot | slow, or `RecursionError` on a large list | every partition is lopsided: `n` levels | random pivot or middle pivot |
| `merge` with `<` instead of `<=` | equal items swap order | the right item wins ties | use `left[i] <= right[j]` |
| `sort_colours` moves `mid` after swapping with `high` | wrong order: `[1, 2, 0]` becomes `[1, 0, 2]` | the item from `high` was never checked | after a swap with `high`, leave `mid` where it is |

---

## Summary

```python
# Why sort: binary search, two pointers and grouping all need sorted data.
# Sort first + O(n) pass = O(n log n) total.

sorted(items)                           # new list, any iterable, stable, O(n log n)
items.sort()                            # in place, returns None
sorted(words, key=str.lower)            # key is called once per item
sorted(nums, reverse=True)              # largest first
sorted(players, key=lambda p: (-p[1], p[0]))   # points down, name up
sorted(rows, key=itemgetter(0, 2))      # from operator import itemgetter
sorted(strs, key=cmp_to_key(compare))   # from functools: two-item rule

# Bubble / selection / insertion: O(n^2). Insertion is O(n) on nearly sorted data.
# Merge sort: split, sort halves, merge with two pointers. O(n log n) always, O(n) space, stable.
# Quick sort: partition around a pivot, recurse both sides. O(n log n) avg, O(n^2) worst
#   (sorted input with a fixed last pivot). Use a random pivot. In place, not stable.
# Quickselect: partition, recurse one side only. O(n) average for kth largest.
# Counting sort: small integer range, O(n + k), no comparisons.
# Stable sort keeps ties in their old order: sort by the minor key, then the major key.
# Dutch flag: low, mid, high pointers. After swapping with high, do not move mid.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Write out the list after each pass of bubble sort on `[4, 3, 2, 1]`. How many passes make at least one swap?

**2.** Why is insertion sort a good choice for a list where only one or two items are out of place?

**3.** What is the time complexity of quick sort on `[1, 2, 3, ..., n]` when the pivot is always the last item, and why?

**4.** A table of employees is already sorted by name. You sort it by department with `sorted(rows, key=lambda r: r["dept"])`. In what order do the employees of one department appear, and why?

**5.** What does this print, and why is `cmp_to_key` needed?

```python
from functools import cmp_to_key
print(sorted([2, 10, 1], key=cmp_to_key(lambda a, b: b - a)))
```

<details>
<summary>Answers</summary>

1. Pass 1: `[3, 2, 1, 4]`. Pass 2: `[2, 1, 3, 4]`. Pass 3: `[1, 2, 3, 4]`. Three passes make swaps. A reversed list is the worst case.
2. Each item only moves past the few items it is out of order with, so the total number of shifts is small and the time is close to O(n).
3. O(n^2). The pivot is always the largest item, so each partition leaves `n - 1` items on one side and none on the other. There are `n` levels, each scanning up to `n` items.
4. In name order. Python's sort is stable, so employees with the same department keep the order they had before, which was by name.
5. `[10, 2, 1]`. The compare function returns a positive number when `b` is bigger, which puts `b` first, so the order is descending. `sorted()` in Python 3 only accepts a key function, and `cmp_to_key` turns the two-item compare function into one.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
