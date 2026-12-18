# Topic 8: Sorting Algorithms

A sorting algorithm rearranges a collection so that its items are in order according to a comparison rule or a key: prices in ascending order, names alphabetically, scores from highest to lowest. In production code you call the built-in `sorted()` or `list.sort()`. The algorithms behind them are still worth studying for two reasons. Their techniques (comparing adjacent items, divide and conquer, partitioning around a pivot) reappear in many other problems, and you need their costs to state the complexity of any solution that sorts. This topic covers three O(n^2) sorts, then merge sort and quick sort, followed by stability, multi-key sorting, counting sort and four problems that are solved by sorting first.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how sorted order enables binary search, two pointers and grouping
- Trace bubble sort, selection sort and insertion sort pass by pass
- Implement merge sort, including the two-pointer merge step
- Implement quick sort with an in-place partition, and explain its O(n^2) worst case on sorted input
- Define a stable sort and use stability to sort by two keys
- Use `sorted()` and `list.sort()` with `key=` and `reverse=`, including tuple keys for several criteria
- Use counting sort when the values are integers from a small range, and explain why it is not bound by the O(n log n) limit of comparison sorts
- Compare the algorithms by best, average and worst time, extra space and stability
- Solve sort colours, merge intervals, kth largest and largest number

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Sorting** | Rearranging items so that each item is less than or equal to the next under a given ordering | `[3, 1, 2]` becomes `[1, 2, 3]` |
| **Ascending order** | Smallest item first; each item is less than or equal to the next | `1, 2, 3` or `A, B, C` |
| **Descending order** | Largest item first; each item is greater than or equal to the next | `sorted(nums, reverse=True)` |
| **Comparison sort** | A sort that determines order only by comparing pairs of items; it needs Ω(n log n) comparisons in the worst case | merge sort, quick sort |
| **Pass** | One traversal over the unsorted part of the list | bubble sort pass 1 |
| **Swap** | Exchanging the values at two positions of a list | `items[i], items[j] = items[j], items[i]` |
| **In place** | Rearranging items inside the input list, using O(1) or O(log n) extra memory | `my_list.sort()` |
| **Stable sort** | A sort that keeps items with equal keys in their original relative order | Python's `sorted()` |
| **Inversion** | A pair of positions `i < j` with `items[i] > items[j]`; the count measures how far a list is from sorted | `(3, 1)` in `[3, 1, 2]` |
| **Divide and conquer** | Solving a problem by splitting it into smaller instances, solving them recursively and combining the results | merge sort |
| **Merge** | Combining two sorted lists into one sorted list in linear time | `[1, 4]` and `[2, 3]` give `[1, 2, 3, 4]` |
| **Pivot** | The item quick sort partitions around | the last item of the range |
| **Partition** | Rearranging a range so that items smaller than the pivot come before it and the rest after it | `[2, 1, 5, 9, 7]` around `5` |
| **Key function** | A function applied to each item to produce the value that is compared | `key=len` |
| **Comparator** | A function of two items that returns a negative number, zero or a positive number to say which comes first | `lambda first, second: first - second` |
| **Timsort** | The hybrid of merge sort and insertion sort used by Python's `sorted()` and `list.sort()` | finds sorted runs and merges them |
| **Run** | A contiguous stretch of items that is already in order | `3, 5, 9` inside `[3, 5, 9, 2, 4]` |
| **Counting sort** | A non-comparison sort that counts the occurrences of each integer value in a range of size `k` | quiz marks from 0 to 10 |
| **Bucket** | A list that collects all items with the same key value, in input order | `buckets[5]` holds every 5-star review |
| **Quickselect** | A selection algorithm that uses quick sort's partition to find the kth smallest item in O(n) average time | the median of a list |

Terms used from earlier days and topics: keyword arguments (Day 1); tuple comparison, `key=len` and `lambda` (Day 5); `nonlocal` (Day 9); O(n log n) and in place (Topic 1); two pointers (Topic 4); recursion and the call stack (Topic 7).

## Recall

1. Why is merge sort O(n log n)? (Topic 1, Section 8)
2. Two pointers start at both ends of a sorted list. One finds pairs that add up to a target. Which pointer moves when the sum is too small?
3. What two parts does every recursive function need?

<details>
<summary>Answers</summary>

1. The list is halved about `log n` times, and merging all the pieces on one level touches every item once, which is `n` steps per level (Topic 1).
2. The left pointer moves right, to a larger number. The list is sorted, so that is the only move that can increase the sum (Topic 4).
3. A base case that stops the recursion, and a recursive case that calls the function on a smaller input (Topic 7).

</details>

---

## 1. Why Sorting Matters

Sorted order is a precondition for several efficient techniques. Finding a value in an unsorted list of `n` items takes up to `n` comparisons; in a sorted list, binary search takes about `log2 n`, because each comparison rules out half of the remaining items. Sorting costs O(n log n) once, and that cost is recovered when the data is searched many times or when sorting reduces an O(n^2) algorithm to a single O(n) pass.

![The unsorted prices 42, 7, 19, 7, 88, 19, 3 become 3, 7, 7, 19, 19, 42, 88 after sorting. Sorted data enables three techniques: binary search discards half of the remaining range per comparison, two pointers move inward from both ends, and grouping finds equal items in adjacent positions.](images/why-sort.svg)

Three techniques depend on sorted input:

| After sorting you can... | Because... | Example |
|---|---|---|
| Binary search, O(log n) | each comparison tells you which half holds the answer | find a price in a sorted price list (Topic 9) |
| Use two pointers from both ends, O(n) | moving a pointer inward makes the value larger or smaller in a known direction | find two prices that add up to a gift card balance |
| Group equal items, O(n) | equal items are in adjacent positions | find duplicate bookings |

```python
prices = [42, 7, 19, 7, 88, 19, 3]
ordered = sorted(prices)
print(ordered)

# Grouping: equal values are now adjacent, so one pass finds duplicates
duplicates = [ordered[i] for i in range(1, len(ordered)) if ordered[i] == ordered[i - 1]]
print(duplicates)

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

The general pattern is **sort in O(n log n), then solve in one O(n) pass, for O(n log n) in total**. For large inputs this is much faster than an O(n^2) solution that compares every pair.

---

## 2. Bubble Sort

Bubble sort repeatedly traverses the list, compares each pair of adjacent items and swaps them when they are out of order. One traversal is a **pass**. After pass `k`, the `k` largest items are in their final positions at the end of the list, so each pass can stop one position earlier than the previous one.

![Bubble sort on 5, 1, 4, 2, 8. In pass 1 the pair being compared moves right: 5 and 1 swap, 5 and 4 swap, 5 and 2 swap, 5 and 8 stay. After pass 1 the 8 is in its final place. After pass 2 the list is 1, 2, 4, 5, 8. Pass 3 makes no swaps, so the sort stops early.](images/bubble-passes.svg)

```python
def bubble_sort(items):
    values = items[:]                    # work on a copy
    n = len(values)
    for done in range(n - 1):            # done = number of items already final at the end
        swapped = False
        for i in range(n - 1 - done):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        print(f"pass {done + 1}: {values}")
        if not swapped:                  # no swaps: the list is sorted, stop early
            break
    return values

result = bubble_sort([5, 1, 4, 2, 8])
```

Output:

```
pass 1: [1, 4, 2, 5, 8]
pass 2: [1, 2, 4, 5, 8]
pass 3: [1, 2, 4, 5, 8]
```

Pass 3 made no swaps, so the function returned. Without this early exit, bubble sort always performs `n - 1` passes; with it, a list that is already sorted takes a single pass of `n - 1` comparisons.

- Time: O(n) best case (already sorted, with the early exit), O(n^2) average and worst case. The worst case, a reversed list, performs `n(n - 1)/2` comparisons and as many swaps.
- Space: O(1) extra. All swaps happen inside the list.
- Stable: yes. It swaps only when the left item is strictly greater, so equal items never pass each other.

Bubble sort is not used in practice. It is included because it is the simplest algorithm to trace and it makes the cost of O(n^2) concrete.

---

## 3. Selection Sort

Selection sort divides the list into a sorted prefix and an unsorted suffix. On each round it scans the suffix for its minimum and swaps that item into the first position of the suffix, which extends the sorted prefix by one item.

![Selection sort on 5, 1, 4, 2, 8. For place 0 the smallest item, 1, swaps with 5. For place 1 the smallest of the rest, 2, swaps with 5. For places 2 and 3 the smallest is already there. The sorted part, in green, grows from the left by one item each round.](images/selection-passes.svg)

```python
def selection_sort(items):
    values = items[:]
    n = len(values)
    for start in range(n - 1):
        smallest = start
        for i in range(start + 1, n):    # scan the unsorted suffix
            if values[i] < values[smallest]:
                smallest = i
        values[start], values[smallest] = values[smallest], values[start]
        print(f"place {start}: {values}")
    return values

result = selection_sort([5, 1, 4, 2, 8])
```

Output:

```
place 0: [1, 5, 4, 2, 8]
place 1: [1, 2, 4, 5, 8]
place 2: [1, 2, 4, 5, 8]
place 3: [1, 2, 4, 5, 8]
```

- Time: O(n^2) in the best, average and worst case. Every round scans the entire suffix, because the minimum cannot be confirmed without looking at every remaining item: `n(n - 1)/2` comparisons on any input.
- Space: O(1) extra.
- Swaps: at most `n - 1`. This is its only advantage, and it matters only when writes are far more expensive than reads.
- Stable: **no**. The long-distance swap can move an item past an equal one. Section 7 shows an example.

---

## 4. Insertion Sort

Insertion sort maintains a sorted prefix `values[0:i]`. On each step it takes the next item, `values[i]`, shifts every larger item in the prefix one position to the right, and writes the item into the gap. Afterwards `values[0:i + 1]` is sorted. A statement that holds before and after every iteration, such as "`values[0:i]` is sorted", is called a **loop invariant**; when the loop ends with `i == n`, the invariant says the whole list is sorted.

![One insertion sort step on 1, 4, 5, 2, 8 with i = 3. The sorted prefix values[0:3] is 1, 4, 5 and the unsorted suffix is 2, 8. current = 2 is saved. 5 shifts from index 2 to index 3 and 4 shifts from index 1 to index 2, because both are greater than 2. 1 is not greater, so 2 is written at index 1. The sorted prefix values[0:4] is now 1, 2, 4, 5.](images/card-hand.svg)

Shifting is cheaper than swapping: each larger item is copied once, one position to the right, and the inserted item is written once at the end.

### Pass by pass

The trace below runs insertion sort on `[5, 1, 4, 2, 8]`. The variable `current` holds the item being inserted.

![Insertion sort on 5, 1, 4, 2, 8, one row per step. The green sorted part grows from the left. 1 slides past 5. 4 slides past 5. 2 slides past 5 and 4. 8 stays where it is because nothing in the sorted part is bigger.](images/insertion-passes.svg)

```python
def insertion_sort(items):
    values = items[:]
    for i in range(1, len(values)):
        current = values[i]              # the item to insert into values[0:i]
        j = i - 1
        while j >= 0 and values[j] > current:   # shift larger items one position right
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = current          # write the item into the gap
        print(f"insert {current}: {values}")
    return values

result = insertion_sort([5, 1, 4, 2, 8])
```

Output:

```
insert 1: [1, 5, 4, 2, 8]
insert 4: [1, 4, 5, 2, 8]
insert 2: [1, 2, 4, 5, 8]
insert 8: [1, 2, 4, 5, 8]
```

- Time: O(n) best case (already sorted: no shifts), O(n^2) average and worst case (reversed: every item shifts to the front).
- Space: O(1) extra.
- Stable: yes. The `while` loop stops at an item equal to `current`, so equal items keep their order.

### Nearly sorted data

Each shift removes exactly one **inversion**, a pair of positions `i < j` with `values[i] > values[j]`. Insertion sort therefore runs in O(n + d) time, where `d` is the number of inversions in the input. On nearly sorted data `d` is small and the sort is close to linear. For this reason Timsort, Python's own sort, uses insertion sort for short stretches of up to about 32 to 64 items.

```python
def count_shifts(items):
    values = items[:]
    shifts = 0
    for i in range(1, len(values)):
        current = values[i]
        j = i - 1
        while j >= 0 and values[j] > current:
            values[j + 1] = values[j]
            j -= 1
            shifts += 1
        values[j + 1] = current
    return shifts

print(count_shifts([1, 2, 3, 5, 4, 6, 7, 8]))   # nearly sorted: one inversion
print(count_shifts([8, 7, 6, 5, 4, 3, 2, 1]))   # reversed: the worst case
```

Output:

```
1
28
```

The nearly sorted list has one inversion, `(5, 4)`, and needs one shift. The reversed list has every pair inverted, `8 * 7 / 2 = 28` inversions, and needs 28 shifts.

---

## 5. Merge Sort

Merge sort is a **divide-and-conquer** algorithm: it solves a problem by splitting it into smaller instances of the same problem, solving those recursively and combining their results. Merge sort splits the list into two halves, sorts each half recursively and merges the two sorted halves into one sorted list. A list of 0 or 1 items is already sorted, which is the base case.

![One call of merge_sort on 38, 27, 43, 3, 9, 82, 10, 15. Divide: compute mid = 4 and split into 38, 27, 43, 3 and 9, 82, 10, 15, which costs O(1) plus the slice copies. Conquer: two recursive calls sort the halves into 3, 27, 38, 43 and 9, 10, 15, 82. Combine: merge(left, right) builds 3, 9, 10, 15, 27, 38, 43, 82 in O(n). The running time follows T(n) = 2T(n/2) + O(n), which solves to O(n log n).](images/exam-papers.svg)

The three steps of one call:

1. **Divide:** compute the midpoint and split the list into `items[:mid]` and `items[mid:]`.
2. **Conquer:** sort each half with a recursive call.
3. **Combine:** merge the two sorted halves in O(n).

The running time therefore satisfies the recurrence `T(n) = 2T(n/2) + O(n)`: two recursive calls on half the input, plus linear work to split and merge.

### The split tree

The recursion forms a tree. Splitting 8 items reaches single items after 3 levels, because `log2(8) = 3`, and in general after `log2 n` levels. On every level the merges together touch all `n` items once. The total work is `n` per level times `log n` levels: **O(n log n)** in the best, average and worst case.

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

Merging two sorted lists uses **two pointers**, one at the front of each list. Compare the two front items, append the smaller one to the result and advance that pointer. When one list is exhausted, append the remainder of the other. Each item is appended exactly once, so merging lists with a total of `n` items is O(n).

![Merging the sorted lists 3, 27, 38, 43 and 9, 10, 15, 82 with two pointers i and j. Step 1 compares 3 and 9 and takes 3. Step 2 compares 27 and 9 and takes 9. Step 3 compares 27 and 10 and takes 10. Later the right list has only 82 left after the left list empties, so 82 is copied to the end, giving 3, 9, 10, 15, 27, 38, 43, 82.](images/merge-step.svg)

```python
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # <= takes the left item on ties: stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])              # at most one of these is non-empty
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

- Time: O(n log n) in the best, average and worst case. No input degrades it.
- Space: O(n) extra for the merged lists, plus O(log n) for the call stack. The extra memory is its main cost.
- Stable: yes, because of `<=` in the merge.

Merge sort is the right choice when you need a guaranteed O(n log n) bound, when the data is a linked list (merging follows pointers and needs no random access), and when the data does not fit in memory. In that last case, called **external sorting**, you sort chunks that fit in memory, write them to files and merge the sorted files.

---

## 6. Quick Sort

Quick sort is a divide-and-conquer algorithm that does its main work before the recursive calls rather than after them. It chooses one item as the **pivot** and **partitions** the list: items smaller than the pivot move to its left and the remaining items to its right. After partitioning, the pivot is at its final sorted index. Quick sort then sorts the two sides recursively; no combine step is needed.

![Quick sort on 7, 2, 9, 4, 3, 8, 5. The pivot 5 splits the list into smaller items 2, 4, 3 on the left and bigger items 7, 9, 8 on the right, and 5 is now in its final place. The left part uses pivot 3 and the right part uses pivot 8. Every pivot lands in its final place, giving 2, 3, 4, 5, 7, 8, 9.](images/quick-sort-idea.svg)

The structure is clearest with list comprehensions. This version is correct but builds new lists at every level, so it uses O(n) extra memory:

```python
def quick_sort_simple(items):
    if len(items) <= 1:
        return items
    pivot = items[-1]
    smaller = [item for item in items[:-1] if item <= pivot]
    larger = [item for item in items[:-1] if item > pivot]
    return quick_sort_simple(smaller) + [pivot] + quick_sort_simple(larger)

print(quick_sort_simple([7, 2, 9, 4, 3, 8, 5]))
```

Output:

```
[2, 3, 4, 5, 7, 8, 9]
```

### Partition in place

The standard quick sort partitions inside the original list. The **Lomuto partition** uses the last item as the pivot and maintains a boundary index `b` with this invariant: every item in `a[low:b]` is smaller than the pivot, and every item in `a[b:j]` is not. A second index `j` scans from `low` to `high - 1`. When `a[j]` is smaller than the pivot, it is swapped to position `b` and the boundary advances. At the end, the pivot is swapped into position `b`.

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
pivot_index = partition(nums, 0, len(nums) - 1, show=True)
```

Output:

```
j=1: 2 < 5, move it left -> [2, 7, 9, 4, 3, 8, 5]
j=3: 4 < 5, move it left -> [2, 4, 9, 7, 3, 8, 5]
j=4: 3 < 5, move it left -> [2, 4, 3, 7, 9, 8, 5]
pivot 5 placed at index 3 -> [2, 4, 3, 5, 9, 8, 7]
```

After one partition, `5` is at index 3, its final position. Everything to its left is smaller and everything to its right is larger. Partition is O(n) for a range of `n` items: one comparison per item. Quick sort recurses on both sides:

```python
def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low < high:
        pivot_index = partition(items, low, high)
        quick_sort(items, low, pivot_index - 1)    # left part
        quick_sort(items, pivot_index + 1, high)   # right part
    return items

print(quick_sort([7, 2, 9, 4, 3, 8, 5]))
```

Output:

```
[2, 3, 4, 5, 7, 8, 9]
```

### The worst case: already sorted input

When each pivot splits its range into two parts of similar size, the recursion has about `log2 n` levels with O(n) partition work per level, for O(n log n) in total. When the pivot is always the largest (or smallest) item, one side is empty and the other has `n - 1` items. The recursion then has `n` levels, and the comparisons add up to `(n - 1) + (n - 2) + ... + 1 = n(n - 1)/2`, which is **O(n^2)**. With the last item as the pivot, this happens on input that is **already sorted**, a common case in real data.

![Left: on mixed input the pivot splits the list into halves, 8 then 4 and 4, then 2s, then 1s: about log n levels, O(n log n). Right: on sorted input 1 to 8 the last item is always the largest, so each level only removes the pivot: 8 items, then 7, then 6, down to 1. That is n levels and O(n squared) work.](images/quick-sort-worst.svg)

```python
def count_comparisons(items, choose_middle=False):
    count = 0

    def sort_range(low, high):
        nonlocal count
        if low >= high:
            return
        if choose_middle:                # move the middle item to the end first
            mid = (low + high) // 2
            items[mid], items[high] = items[high], items[mid]
        pivot = items[high]
        boundary = low
        for j in range(low, high):
            count += 1
            if items[j] < pivot:
                items[boundary], items[j] = items[j], items[boundary]
                boundary += 1
        items[boundary], items[high] = items[high], items[boundary]
        sort_range(low, boundary - 1)
        sort_range(boundary + 1, high)

    sort_range(0, len(items) - 1)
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

The sorted list needs `200 * 199 / 2 = 19,900` comparisons, against 1,409 for the scrambled one. Choosing the middle item as the pivot fixes the sorted case. Library implementations choose a **random** pivot or the **median of three** (the median of the first, middle and last items); both make the worst case extremely unlikely on real inputs, although it remains possible.

- Time: O(n log n) best and average case, O(n^2) worst case.
- Space: O(log n) average for the call stack, O(n) in the worst case. No extra list is allocated.
- Stable: no. Partition swaps items over long distances.

In practice quick sort is often the fastest comparison sort, because it works inside one list and accesses memory sequentially, which makes good use of the CPU cache.

---

## 7. Stability: Sorting by Two Keys

A sort is **stable** when items with equal keys keep their original relative order. Stability matters only when you sort by part of an item, for example sorting student records by grade when each record also holds a name.

![Students sorted by name: Asha B, Ben A, Chen B, Dev A, Eva C. After a stable sort by grade: Ben A, Dev A, Asha B, Chen B, Eva C. Ben is still before Dev and Asha is still before Chen, because equal grades keep their earlier order.](images/stable-sort.svg)

A typical case: an online shop lists products by name, and the user selects "sort by price". Products with the same price should remain in name order, and a stable sort guarantees that without any extra code.

```python
students = [("Asha", "B"), ("Ben", "A"), ("Chen", "B"), ("Dev", "A"), ("Eva", "C")]
# Already in name order. Now sort by grade only.
by_grade = sorted(students, key=lambda student: student[1])
print(by_grade)
```

Output:

```
[('Ben', 'A'), ('Dev', 'A'), ('Asha', 'B'), ('Chen', 'B'), ('Eva', 'C')]
```

Within grade A, Ben is still before Dev; within grade B, Asha is still before Chen. Python's `sorted()` and `list.sort()` are guaranteed to be stable.

This gives a general method for sorting by two keys: sort by the **secondary** key first, then by the **primary** key. The second sort preserves the order of the first within each group of equal primary keys.

Selection sort is not stable. In this example the two items with key 4 change their relative order:

```python
def selection_sort_by(items, key):
    values = items[:]
    for start in range(len(values) - 1):
        smallest = min(range(start, len(values)), key=lambda i: key(values[i]))
        values[start], values[smallest] = values[smallest], values[start]
    return values

cards = [(4, "hearts"), (4, "spades"), (3, "clubs")]
print(selection_sort_by(cards, key=lambda card: card[0]))
print(sorted(cards, key=lambda card: card[0]))
```

Output:

```
[(3, 'clubs'), (4, 'spades'), (4, 'hearts')]
[(3, 'clubs'), (4, 'hearts'), (4, 'spades')]
```

Selection sort moved `(3, "clubs")` to the front by swapping it with `(4, "hearts")`, which placed hearts after spades. `sorted()` kept hearts before spades.

---

## 8. Python's sorted() and sort()

In practice you will use the built-in sort far more often than any sort you implement. It comes in two forms:

![sorted(words, key=len). Each word, banana, apple, Fig and cherry, is turned into its key: 6, 5, 3 and 6. The list is sorted by the keys, giving Fig, apple, banana, cherry. banana stays before cherry because their keys tie and the sort is stable.](images/sort-key.svg)

| | `sorted(items)` | `items.sort()` |
|---|---|---|
| Works on | any iterable: list, tuple, string, set, dict keys | lists only |
| Returns | a **new** list | `None`; it modifies the list in place |
| Original | unchanged | changed |

Both accept `key=` (a function that returns the value to compare) and `reverse=True` (descending order). Both run in O(n log n) time and are stable.

```python
words = ["banana", "apple", "Fig", "cherry"]
print(sorted(words))                     # uppercase letters sort before lowercase
print(sorted(words, key=str.lower))      # case-insensitive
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

The key function is called **once per item**, not once per comparison: Python computes all keys first and then sorts by them. An expensive key function therefore adds O(n) calls, not O(n log n).

Sorting a dictionary's items by value is a common step, for example to rank products by stock level:

```python
stock = {"apple": 40, "mango": 12, "kiwi": 7, "pear": 40}
by_count = sorted(stock.items(), key=lambda pair: pair[1], reverse=True)
print(by_count)
print([name for name, count in by_count[:2]])
```

Output:

```
[('apple', 40), ('pear', 40), ('mango', 12), ('kiwi', 7)]
['apple', 'pear']
```

### How Python sorts: Timsort

Python's sort is **Timsort**, designed by Tim Peters in 2002 for CPython. It is a hybrid of merge sort and insertion sort that exploits existing order, since real data is often partly sorted (log files, for example, are mostly in time order). Timsort scans the list for **runs**: stretches that are already ascending, or strictly descending, which it reverses in place. It extends short runs to a minimum length with insertion sort, then merges runs pairwise as merge sort does.

![Timsort on 1, 4, 7, 9, 8, 5, 2, 3, 6, 10, 11. It finds three runs: 1 4 7 9 going up, 8 5 2 going down which it reverses to 2 5 8, and 3 6 10 11 going up. It merges the first two runs into 1 2 4 5 7 8 9, then merges with the last run to get the sorted list.](images/timsort-runs.svg)

- Time: O(n) best case (the input is a single run: already sorted, or strictly descending), O(n log n) average and worst case.
- Space: O(n) extra in the worst case, for merging.
- Stable: yes.

---

## 9. Sorting by Multiple Keys

Tuples compare element by element: the first elements are compared first, and the second elements only when the first are equal, and so on (Day 5). A key function that returns a tuple therefore sorts by several criteria in a single sort.

![Each player becomes a key tuple: Riya 88 becomes minus 88 and Riya, Arjun 95 becomes minus 95 and Arjun, and so on. Tuples compare their first items first. Arjun and Aditi tie on minus 95, so their names decide and Aditi comes first. The result is Aditi 95, Arjun 95, Meera 88, Riya 88, Kabir 72.](images/tuple-keys.svg)

Example: a leaderboard ranks players by points, highest first, and breaks ties by name in alphabetical order.

```python
players = [("Riya", 88), ("Arjun", 95), ("Meera", 88), ("Kabir", 72), ("Aditi", 95)]

ranked = sorted(players, key=lambda player: (-player[1], player[0]))   # points descending, then name ascending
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

Negating the points turns "highest first" into "smallest negative first", so both elements of the tuple can sort in ascending order. This works only for numbers; `-name` is a `TypeError`. When a string key must be in descending order, use stability instead: two sorts, secondary key first.

```python
# Secondary key: name Z to A. Primary key: points high to low.
step1 = sorted(players, key=lambda player: player[0], reverse=True)
step2 = sorted(step1, key=lambda player: player[1], reverse=True)
print(step2)
```

Output:

```
[('Arjun', 95), ('Aditi', 95), ('Riya', 88), ('Meera', 88), ('Kabir', 72)]
```

`reverse=True` also preserves stability: items with equal keys stay in their original order rather than being reversed.

`operator.itemgetter` builds a key function that reads one or more positions, and is slightly faster than an equivalent `lambda`:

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

A **comparison sort** obtains information about the order only by comparing two items at a time. Any comparison sort needs Ω(n log n) comparisons in the worst case: there are `n!` possible orderings of `n` distinct items, each comparison has two outcomes, so at least `log2(n!)` comparisons are needed to distinguish them, and `log2(n!)` grows as `n log2 n`. **Counting sort** avoids this limit by not comparing items at all. When the values are integers in a small range `0..k-1`, it counts the occurrences of each value and then writes the values out in order.

![Counting sort on the marks 7, 3, 10, 3, 7, 0, 9, 7, which range from 0 to 10. One counter per mark: mark 0 appears once, 3 twice, 7 three times, 9 once, 10 once, the rest zero. Writing each mark as many times as its count gives 0, 3, 3, 7, 7, 7, 9, 10. No comparisons are needed.](images/counting-sort.svg)

Example: 300 quiz marks, each an integer from 0 to 10. One array of 11 counters replaces all comparisons.

```python
def counting_sort(marks, max_mark):
    counts = [0] * (max_mark + 1)        # one counter per possible value
    for mark in marks:
        counts[mark] += 1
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

- Time: O(n + k), where `k` is the number of possible values. For 300 marks and 11 values that is about 311 steps.
- Space: O(k) for the counters, plus O(n) for the output list.
- Use it for small integer ranges: ages (0 to 120), marks, ratings (1 to 5), letters (26). It is unsuitable for prices or names, where the range of possible values is very large.

### The bucket idea

When each item carries more data than a single integer, keep a list of items per value instead of a count. These lists are **buckets**. Appending items to buckets in input order keeps the sort stable.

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

The same technique solves "top k most frequent elements" in O(n): use each element's count as its bucket index, then read the buckets from the highest count downwards. Topic 11 solves top k problems with a heap.

---

## 11. Big O of the Sorting Algorithms

The table summarises every algorithm in this topic. Use it to justify which sort you choose for a given input.

![A colour-coded table of the sorting algorithms. Bubble, selection and insertion sort are O(n squared) on average; bubble and insertion are O(n) at best. Merge sort is O(n log n) always with O(n) space and is stable. Quick sort is O(n log n) on average, O(n squared) worst, O(log n) space, not stable. Timsort is O(n) best, O(n log n) worst, stable. Counting sort is O(n plus k).](images/sort-compare.svg)

| Algorithm | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Bubble sort | O(n) | O(n^2) | O(n^2) | O(1) | yes |
| Selection sort | O(n^2) | O(n^2) | O(n^2) | O(1) | no |
| Insertion sort | O(n) | O(n^2) | O(n^2) | O(1) | yes |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | yes |
| Quick sort | O(n log n) | O(n log n) | O(n^2) | O(log n) average | no |
| Timsort (`sorted`) | O(n) | O(n log n) | O(n log n) | O(n) | yes |
| Counting sort | O(n + k) | O(n + k) | O(n + k) | O(k) | yes (bucket form) |

How to apply it:

- **Sorting as one step of a larger solution:** call `sorted()` and count it as O(n log n) time and O(n) space.
- **Implementing a sort yourself:** write merge sort (guaranteed O(n log n), stable) or quick sort (in place, fast on average) and state the trade-off.
- **Nearly sorted data:** insertion sort or Timsort, both close to O(n).
- **Small integer range:** counting sort, O(n + k).

---

## 12. Interview Problem: Sort Colours

![Sort colours on 2, 0, 2, 1, 1, 0 with three pointers L for low, M for mid and H for high. Each row shows the list before one decision. A 2 at M swaps with H and H moves left. A 0 at M swaps with L and both move right. A 1 at M only advances M. The green zones at both ends are finished. It stops when M passes H, with 0, 0, 1, 1, 2, 2.](images/sort-colours.svg)

**Problem.** A list contains only the values 0, 1 and 2 (representing red, white and blue). Sort it in place in one pass, without calling `sort()`.

This is the **Dutch national flag** problem, posed by Edsger Dijkstra and named after the three colour bands of that flag. The solution uses **three pointers** that divide the list into four regions:

- `colours[0:low]` holds 0s.
- `colours[low:mid]` holds 1s.
- `colours[mid:high + 1]` is not yet examined.
- `colours[high + 1:]` holds 2s.

Examine `colours[mid]`. If it is 0, swap it to `low` and advance both `low` and `mid`. If it is 1, it already belongs to the middle region, so advance `mid`. If it is 2, swap it to `high` and decrement `high`, but do not advance `mid`: the item swapped in from `high` has not been examined yet.

```python
def sort_colours(colours):
    low, mid, high = 0, 0, len(colours) - 1
    while mid <= high:
        if colours[mid] == 0:
            colours[low], colours[mid] = colours[mid], colours[low]
            low += 1
            mid += 1
        elif colours[mid] == 1:
            mid += 1
        else:
            colours[mid], colours[high] = colours[high], colours[mid]
            high -= 1                    # mid stays: check the swapped-in item
    return colours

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

Time O(n): each iteration either advances `mid` or decrements `high`, so the unexamined region shrinks by one every time and the loop runs at most `n` times. Space O(1). Counting sort also works (count the 0s, 1s and 2s, then overwrite the list), but it needs two passes.

---

## 13. Interview Problem: Merge Intervals (Preview)

![Meetings 9 to 11, 10 to 12, 11 to 12, 13 to 14 and 15 to 16 drawn on a time line after sorting by start time. The first three overlap and merge into one busy block from 9 to 12. 13 to 14 and 15 to 16 stay separate. Result: 9 to 12, 13 to 14, 15 to 16.](images/merge-intervals.svg)

**Problem.** Given meeting times as `[start, end]` pairs, merge every group of overlapping meetings into a single interval.

A calendar application does this to display busy blocks: meetings from 9 to 11 and from 10 to 12 are shown as one busy block from 9 to 12.

Without sorting, any meeting could overlap any other, which requires O(n^2) pairwise checks. **Sort by start time first.** After sorting, a meeting can overlap only the most recent merged block, so one pass is enough.

```python
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):             # sort by start time
        if merged and start <= merged[-1][1]:        # overlaps the last block
            merged[-1][1] = max(merged[-1][1], end)  # extend the block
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

Time O(n log n) for the sort plus O(n) for the pass, so O(n log n). Space O(n) for the result. The `max()` is necessary: `[1, 4]` and `[2, 3]` merge to `[1, 4]`, not `[1, 3]`, because the second interval lies inside the first. Topic 14 covers interval problems in depth.

---

## 14. Interview Problem: Kth Largest Element

![Quickselect for the 2nd largest of 3, 2, 1, 5, 6, 4, which is index 4 in sorted order. Partitioning around 4 puts 4 at index 3, so the answer must be on the right: the left part 3, 2, 1 is thrown away. Partitioning 6, 5 around 5 puts 5 at index 4, the target, so the answer is 5.](images/quickselect.svg)

**Problem.** Find the kth largest number in an unsorted list. For example, the 2nd largest of `[3, 2, 1, 5, 6, 4]` is `5`.

**Approach 1: sort.** Sort in descending order and return index `k - 1`. O(n log n) time, O(n) space. This is simple and often sufficient.

```python
def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]

print(kth_largest_sort([3, 2, 1, 5, 6, 4], 2))
```

Output:

```
5
```

**Approach 2: quickselect.** Partition around a pivot as in quick sort; the pivot lands at its final sorted index. If that index is the target, return the pivot. Otherwise continue with **only the side that contains the target** and discard the other. Quick sort recurses into both sides; quickselect recurses into one. With balanced splits the work is about `n + n/2 + n/4 + ... < 2n`, so the average time is O(n). The worst case is still O(n^2), but a random pivot makes it extremely unlikely. This iterative version uses O(1) extra space beyond the copy of the input.

```python
import random

def kth_largest(nums, k):
    target = len(nums) - k               # kth largest = this index in ascending order
    values = nums[:]
    low, high = 0, len(values) - 1
    while True:
        pick = random.randint(low, high) # random pivot, moved to the end
        values[pick], values[high] = values[high], values[pick]
        pivot_index = partition(values, low, high)   # the function from Section 6
        if pivot_index == target:
            return values[pivot_index]
        if pivot_index < target:
            low = pivot_index + 1        # the answer is on the right
        else:
            high = pivot_index - 1       # the answer is on the left

print(kth_largest([3, 2, 1, 5, 6, 4], 2))
print(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
```

Output:

```
5
4
```

A third approach keeps a min-heap of size `k`, for O(n log k) time and O(k) space (Topic 11).

---

## 15. Custom Comparators: Largest Number

Some orderings cannot be expressed as a key of one item, because the rule compares **two items together**. A **comparator** is a function of two items that returns a negative number if the first should come first, a positive number if the second should, and 0 if they are equivalent. Python 3's `sorted()` accepts only a key function, so you convert the comparator with `functools.cmp_to_key`.

![Comparing 3 and 30 by joining them both ways: 3 then 30 gives 330, and 30 then 3 gives 303. 330 is bigger, so 3 goes first. Sorting as plain numbers, biggest first, gives 34, 30, 9, 5, 3 and the number 3430953, which is wrong. Sorting with the pair rule gives 9, 5, 34, 3, 30 and the number 9534330, the largest.](images/largest-number.svg)

**Problem.** Arrange a list of non-negative integers so that their concatenation forms the largest possible number. `[3, 30, 34, 5, 9]` gives `"9534330"`.

Sorting the numbers in descending order fails: `30` would come before `3`, producing `"303"`, while `"330"` is larger. The correct rule compares the two possible concatenations of a pair: `first` goes before `second` if `first + second` is greater than `second + first` as strings.

```python
from functools import cmp_to_key

def compare(first, second):
    if first + second > second + first:
        return -1                        # first goes first
    if first + second < second + first:
        return 1                         # second goes first
    return 0

def largest_number(nums):
    pieces = sorted(map(str, nums), key=cmp_to_key(compare))
    result = "".join(pieces)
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

Time: O(n log n) comparisons, each concatenating and comparing strings of up to `2d` characters, where `d` is the maximum number of digits: O(d n log n) in total. Space: O(n d) for the strings. String comparison works here because both concatenations have the same length, so lexicographic order equals numeric order.

---

## 16. Sorting in Real Software

| Feature | What gets sorted | Method |
|---|---|---|
| Online shop "sort by price" | product list, ties kept in relevance order | stable built-in sort, often in the database |
| Spreadsheet "sort by column A, then B" | rows | stable sort on a tuple key, or two stable sorts |
| Leaderboards | players by score, then by time | tuple key with a negated score |
| Database `ORDER BY` on large tables | rows that do not fit in memory | external merge sort: sort chunks, merge files |
| Git and diff tools | changed lines and file names | merge-style passes over sorted lists |
| Calendar busy blocks | meetings by start time | sort, then merge intervals |
| Search results | pages by relevance score | partial sort: only the top 10 are needed (Topic 11) |

Production systems rarely implement a new sorting algorithm. The design decisions are which key to sort by, whether ties must keep their order (stability), and whether the full order is needed or only the top few items.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `items = items.sort()` | `items` becomes `None` | `sort()` modifies the list in place and returns `None` | `items.sort()` on its own line, or `items = sorted(items)` |
| `sorted(words, len)` | `TypeError: sorted expected 1 argument, got 2` | `key` is keyword-only | `sorted(words, key=len)` |
| `sorted([3, "a", 1])` | `TypeError: '<' not supported between instances of 'str' and 'int'` | Python does not define an order between `str` and `int` | convert the items first, or use `key=str` |
| `sorted(names, key=lambda name: -name)` | `TypeError: bad operand type for unary -: 'str'` | negation is defined only for numbers | two stable sorts, or `reverse=True` on that sort |
| `sorted(nums, cmp=compare)` | `TypeError: 'cmp' is an invalid keyword argument for sort()` | Python 3 removed `cmp=` | `key=cmp_to_key(compare)` |
| quick sort on sorted data with the last item as pivot | slow, or `RecursionError` on a large list | every partition is maximally unbalanced: `n` levels | random pivot or median of three |
| `merge` with `<` instead of `<=` | equal items change order | the right item wins ties | use `left[i] <= right[j]` |
| `sort_colours` advances `mid` after swapping with `high` | wrong order: `[1, 2, 0]` becomes `[1, 0, 2]` | the item swapped in from `high` was never examined | after a swap with `high`, leave `mid` unchanged |

---

## Summary

```python
# Why sort: binary search, two pointers and grouping all need sorted data.
# Sort first + O(n) pass = O(n log n) total.

sorted(items)                           # new list, any iterable, stable, O(n log n)
items.sort()                            # in place, returns None
sorted(words, key=str.lower)            # key is called once per item
sorted(nums, reverse=True)              # largest first
sorted(players, key=lambda player: (-player[1], player[0]))   # points descending, name ascending
sorted(rows, key=itemgetter(0, 2))      # from operator import itemgetter
sorted(pieces, key=cmp_to_key(compare)) # from functools: two-item rule

# Comparison sorts need Omega(n log n) comparisons in the worst case.
# Bubble / selection / insertion: O(n^2). Insertion is O(n + inversions): fast on nearly sorted data.
# Merge sort: split, sort halves, merge with two pointers. O(n log n) always, O(n) space, stable.
# Quick sort: partition around a pivot, recurse on both sides. O(n log n) average, O(n^2) worst
#   (sorted input with a fixed last pivot). Use a random pivot. In place, not stable.
# Timsort: runs + insertion sort + merging. O(n) on sorted input, O(n log n) worst, stable.
# Quickselect: partition, recurse on one side only. O(n) average for the kth largest.
# Counting sort: small integer range, O(n + k), no comparisons.
# Stable sort keeps ties in their original order: sort by the secondary key, then the primary key.
# Dutch flag: low, mid, high pointers. After swapping with high, do not advance mid.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Write out the list after each pass of bubble sort on `[4, 3, 2, 1]`. How many passes make at least one swap?

**2.** Why is insertion sort a good choice for a list where only one or two items are out of place?

**3.** What is the time complexity of quick sort on `[1, 2, 3, ..., n]` when the pivot is always the last item, and why?

**4.** A table of employees is already sorted by name. You sort it by department with `sorted(rows, key=lambda row: row["dept"])`. In what order do the employees of one department appear, and why?

**5.** What does this print, and why is `cmp_to_key` needed?

```python
from functools import cmp_to_key
print(sorted([2, 10, 1], key=cmp_to_key(lambda first, second: second - first)))
```

<details>
<summary>Answers</summary>

1. Pass 1: `[3, 2, 1, 4]`. Pass 2: `[2, 1, 3, 4]`. Pass 3: `[1, 2, 3, 4]`. Three passes make swaps. A reversed list is the worst case: every pair is an inversion.
2. Its running time is O(n + d), where `d` is the number of inversions. With one or two misplaced items, `d` is small and the time is close to O(n).
3. O(n^2). The pivot is always the largest item, so each partition leaves `n - 1` items on one side and none on the other. There are `n` levels with `(n - 1) + (n - 2) + ... + 1 = n(n - 1)/2` comparisons in total.
4. In name order. Python's sort is stable, so employees in the same department keep their previous relative order, which was by name.
5. `[10, 2, 1]`. The comparator returns a positive number when `second` is larger, which places `second` first, so the order is descending. `sorted()` in Python 3 accepts only a key function, and `cmp_to_key` wraps the two-argument comparator as one.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
