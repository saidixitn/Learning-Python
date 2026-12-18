# Topic 4: Two Pointers and Sliding Window

Many array and string problems have an obvious solution with two nested loops, which costs O(n^2), and a better solution that makes a single pass in O(n). This topic covers the two patterns that produce most of those single-pass solutions. The **two-pointer** technique keeps two indices into a sequence and moves each of them in one direction only, so every element is visited a bounded number of times. The **sliding window** technique maintains a contiguous range of elements and updates a running result as the range moves, instead of recomputing it from scratch.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why two pointers reduce many O(n^2) searches to O(n)
- Use opposite-end pointers to check a palindrome, reverse a list and find a pair with a given sum
- Solve "container with most water" and justify why the shorter side moves
- Use a read pointer and a write pointer to modify a list in place
- Use fast and slow pointers to find the middle of a sequence and detect a cycle
- Merge two sorted lists in O(a + b) time
- Solve three-sum by sorting and then applying two pointers
- Slide a fixed-size window to find the best total of `k` consecutive items
- Grow and shrink a variable-size window to find the longest or shortest valid range
- Maintain a `Counter` inside a window to find anagrams
- Choose the right pattern from the wording of a problem

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Pointer** | A variable that holds a position in a sequence. In Python it is an integer index | `left = 0` |
| **Two pointers** | A technique that moves two indices through the data in one direction each, so every element is visited a constant number of times | palindrome check |
| **Opposite-end pointers** | One index starts at the first element and one at the last; they move toward each other | `left, right = 0, n - 1` |
| **Same-direction pointers** | Both indices move from left to right, one ahead of the other | read and write pointers |
| **Read pointer** | The index that examines every element | `for read in range(n)` |
| **Write pointer** | The index of the slot where the next kept element is stored | `nums[write] = x` |
| **Fast and slow pointers** | Two indices that advance at different rates, usually one step and two steps per iteration | finding the middle |
| **Cycle** | A sequence of links that returns to an element already visited, so following the links never ends | 2 to 3 to 4 to 2 |
| **Palindrome** | A sequence that reads the same forwards and backwards | `"level"` |
| **Merge** | Combining two sorted sequences into one sorted sequence | two sorted lists of departure times |
| **Window** | A contiguous range of elements from index `left` to index `right`, inclusive | `sales[2:5]` |
| **Fixed-size window** | A window that always holds `k` elements and advances one position at a time | best 3-day total |
| **Variable-size window** | A window that grows on the right and shrinks on the left to satisfy a condition | longest run with no repeats |
| **Valid window** | A window that satisfies the condition stated in the problem | no repeated characters |
| **Invariant** | A condition that the algorithm keeps true at every step | `total == sum(nums[left:right + 1])` |
| **Running total** | A sum kept current by adding the element that enters and subtracting the one that leaves | `total += x` |
| **Substring** | A contiguous run of characters in a string | `"bca"` in `"abcabc"` |
| **Subarray** | A contiguous run of elements in a list | `[3, 8]` in `[2, 3, 8, 1]` |
| **Anagram** | A string with exactly the same characters as another, in a different order | `"cab"` and `"abc"` |
| **Brute force** | The direct solution that tries every possibility | checking every pair |
| **Floyd's cycle detection** | Detecting a cycle by advancing one pointer one step and another two steps; they meet only if a cycle exists | also called tortoise and hare |
| **Stable** | Keeps equal elements in their original relative order | a merge that takes from `a` first on a tie |
| **Moving average** | The average of each window of `k` values, updated as the window slides | a 7-day average of daily orders |

Terms used from earlier topics: Big O, in place, worst case (Topic 1); index, slice, prefix sum, and in-place reverse, rotate and move zeroes (Topic 2); dictionary, set and `Counter` (Topic 3).

## Recall

1. What is the time complexity of two nested loops over the same list of `n` items?
2. What does "in place" mean, and what is the extra space of an in-place algorithm?
3. What does `Counter("banana")` return?

<details>
<summary>Answers</summary>

1. O(n^2): the inner loop runs about `n` times for each of the `n` outer iterations (Topic 1).
2. The algorithm modifies its input directly and uses only O(1) extra memory, such as a few index variables (Topic 1).
3. `Counter({'a': 3, 'n': 2, 'b': 1})`, a dictionary that maps each character to the number of times it appears (Topic 3).

</details>

---

## 1. What the Two-Pointer Technique Is

The two-pointer technique keeps two indices into a sequence and moves each of them in only one direction. Because neither index ever moves back, the two together make at most about `n` moves, so the scan is O(n) instead of the O(n^2) needed to examine every pair. In the most common form, `left` starts at index 0, `right` starts at index `n - 1`, and each step moves one of them inward until they meet.

![An array with indices 0 to 9. The left pointer starts at index 0 and the right pointer at index 9, and each step moves one of them inward until they meet. Checking every pair with nested loops takes n(n - 1)/2 = 45 checks for n = 10; the two pointers make at most n - 1 = 9 moves.](images/street-walkers.svg)

For comparison, here is the brute-force approach to finding two prices in a list that add up to a given amount. It tests every pair:

```python
def has_pair_brute(prices, target):
    checks = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            checks += 1
            if prices[i] + prices[j] == target:
                return True, checks
    return False, checks

prices = [2, 4, 7, 9, 11, 15]
print(has_pair_brute(prices, 26))
```

Output:

```
(True, 15)
```

Six prices need 15 checks, and in general `n` items need n(n - 1)/2 checks. With 100,000 prices that is about 5 billion. Section 3 solves the same problem on a sorted list with two pointers in 5 checks, because each check rules out a whole group of pairs.

Two pointers apply when **a simple rule decides which pointer to move** at each step. Typical signals are a sorted input, a comparison between the two ends, or a requirement to modify the list in place. The technique has three forms:

| Form | Start | Movement | Typical problems |
|---|---|---|---|
| Opposite ends | `0` and `n - 1` | toward each other | palindrome, pair sum, reverse, container |
| Same direction | both at `0` | the reader every step, the writer only when an element is kept | remove duplicates, move zeroes, merge |
| Fast and slow | both at the start | one step and two steps per iteration | middle element, cycle detection |

---

## 2. Opposite Ends: Palindrome Check

A **palindrome** is a sequence that reads the same forwards and backwards, such as "level" or "racecar". To test for one, compare the first and last characters. If they are equal, move both pointers one position inward and compare again. The first mismatch proves the string is not a palindrome; if the pointers meet or cross without a mismatch, it is one.

![Checking racecar with two pointers. Step 1 compares r and r, step 2 a and a, step 3 c and c; each pair matches, so the pointers move inward until they meet on e, and the answer is True. For rocket the first pair, r and t, differs, so the answer is False at once.](images/palindrome-frames.svg)

```python
def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True

for word in ("racecar", "level", "rocket", "a", ""):
    print(repr(word), is_palindrome(word))
```

Output:

```
'racecar' True
'level' True
'rocket' False
'a' True
'' True
```

This is O(n) time, since each character is compared at most once, and O(1) extra space, since only two integers are stored. The one-line alternative, `text == text[::-1]`, is also O(n) time, but it builds a reversed copy and therefore uses O(n) space.

In practice, text often contains spaces, capital letters and punctuation that the check should ignore. Each pointer then skips any character that is not a letter or digit:

```python
def is_clean_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1                    # skip a space or punctuation on the left
        elif not text[right].isalnum():
            right -= 1                   # skip it on the right
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True

print(is_clean_palindrome("Was it a car or a cat I saw?"))
print(is_clean_palindrome("No lemon, no melon"))
print(is_clean_palindrome("Not a palindrome"))
```

Output:

```
True
True
False
```

### Reversing and rotating in place

Topic 2, Section 9 introduced this. Opposite-end pointers reverse any range of a list: swap the elements at `left` and `right`, move both inward, and repeat until they meet. Three reversals rotate a list to the right by `k`: reverse the whole list, then reverse the first `k` elements, then reverse the remaining `n - k`.

![Rotating the list 1 to 7 right by 3 with three reversals. Reverse the whole list to get 7 6 5 4 3 2 1. Reverse the first 3 to get 5 6 7 4 3 2 1. Reverse the rest to get 5 6 7 1 2 3 4, the rotated list.](images/rotate-reversals.svg)

```python
def reverse_range(items, left, right):
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1

letters = list("stack")
reverse_range(letters, 0, len(letters) - 1)
print(letters)

def rotate_right(items, k):
    n = len(items)
    if n == 0:
        return                           # nothing to rotate
    k %= n                               # rotating by n changes nothing
    reverse_range(items, 0, n - 1)
    reverse_range(items, 0, k - 1)
    reverse_range(items, k, n - 1)

track_ids = [1, 2, 3, 4, 5, 6, 7]
rotate_right(track_ids, 3)
print(track_ids)
```

Output:

```
['k', 'c', 'a', 't', 's']
[5, 6, 7, 1, 2, 3, 4]
```

Each reversal is O(n) and the three run one after another, so the rotation is O(n) time and O(1) extra space. The slice expression `items[-k:] + items[:-k]` is shorter, but it allocates a new list of size `n`.

---

## 3. Pair Sum in a Sorted List

The problem: given a list of prices **sorted in ascending order** and a target amount, find two prices that add up to the target exactly. Place `left` on the smallest price and `right` on the largest, and compare their sum with the target.

![Finding two prices that add up to 16 in the sorted list 2, 4, 7, 9, 11, 15. 2 plus 15 is 17, too big, so right moves left. 2 plus 11 is 13, too small, so left moves right. 4 plus 11 is 15, too small. 7 plus 11 is 18, too big. 7 plus 9 is 16, found in 5 checks. Items the pointers have passed are crossed out in red.](images/pair-sum-frames.svg)

- **Sum too large:** `nums[right]` cannot be part of any answer, because even the smallest remaining partner, `nums[left]`, makes the sum too large. Move `right` one position left.
- **Sum too small:** `nums[left]` cannot be part of any answer, because even the largest remaining partner, `nums[right]`, is not enough. Move `left` one position right.
- **Sum equal to the target:** return the pair.

```python
def pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1                    # need a larger sum
        else:
            right -= 1                   # need a smaller sum
    return None

print(pair_with_sum(prices, 16))
print(pair_with_sum(prices, 26))
print(pair_with_sum(prices, 5))
```

Output:

```
(2, 3)
(4, 5)
None
```

Each iteration moves one pointer, and the pointers start `n - 1` positions apart, so there are at most `n - 1` iterations: O(n) time and O(1) extra space. If the list is not sorted, sorting it first costs O(n log n). The alternative is the hash-set solution from Topic 3, which is O(n) time but O(n) space.

### Why moving a pointer is safe

The algorithm skips most pairs without testing them, which is only correct if no skipped pair could be the answer. Arrange all pairs in a grid, with rows for the left element and columns for the right element. A "too large" result eliminates a whole column, and a "too small" result eliminates a whole row. Five checks eliminate all fifteen pairs.

![Every pair of the six prices drawn as a grid cell, rows for the left item and columns for the right item. The five checks are yellow, the answer 7 plus 9 is green, and every other pair is red: it was ruled out without a check, a whole column for each too-big answer and a whole row for each too-small answer.](images/pair-grid.svg)

```python
def pair_steps(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        verdict = "found" if total == target else "too small" if total < target else "too big"
        print(f"left={left} right={right} {nums[left]} + {nums[right]} = {total} {verdict}")
        if total == target:
            return
        if total < target:
            left += 1
        else:
            right -= 1

pair_steps(prices, 16)
```

Output:

```
left=0 right=5 2 + 15 = 17 too big
left=0 right=4 2 + 11 = 13 too small
left=1 right=4 4 + 11 = 15 too small
left=2 right=4 7 + 11 = 18 too big
left=2 right=3 7 + 9 = 16 found
```

This argument, that every skipped pair provably cannot be the answer, is the standard way to prove a two-pointer algorithm correct. Be ready to state it when you explain a solution.

---

## 4. Container With Most Water

The problem: given a list of non-negative heights, where `heights[i]` is a vertical line at position `i`, choose two lines that together with the x-axis hold the most water. The area between lines `i` and `j` is `(j - i) * min(heights[i], heights[j])`: the distance between them times the height of the **shorter** line.

![Nine vertical lines with heights 1, 8, 6, 2, 5, 4, 8, 3 and 7 at indices 0 to 8. The best pair is index 1, height 8, and index 8, height 7. The area between them is width 7 times height min(8, 7) = 7, which is 49.](images/container-water.svg)

Brute force evaluates every pair in O(n^2). The two-pointer solution starts with the widest pair, the first and last lines, and then moves the pointer at the **shorter** line inward. The justification: every other pair that keeps the shorter line is narrower and still limited by that same height, so none of them can hold more. The shorter line can therefore be discarded.

```python
def max_water(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        area = width * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1                    # the left line is the shorter one
        else:
            right -= 1
    return best

print(max_water([1, 8, 6, 2, 5, 4, 8, 3, 7]))
print(max_water([4, 3, 2, 1, 4]))
```

Output:

```
49
16
```

The best pair is index 1 (height 8) and index 8 (height 7): width 7 times height 7 gives 49. The algorithm runs in O(n) time and O(1) extra space.

---

## 5. Same Direction: Read and Write Pointers

The read-write pattern modifies a list **in place** by keeping two indices that both move left to right. The **read pointer** visits every element. The **write pointer** marks the slot where the next kept element goes, and it advances only when an element is kept. Elements that are not kept are skipped and later overwritten.

![Removing repeats from the sorted list 1, 1, 2, 3, 3, 3, 5. The read pointer visits every item. When it finds a new value, the value is copied to the write slot and write moves on: 2 goes to slot 1, 3 to slot 2 and 5 to slot 3. The first 4 slots, 1, 2, 3, 5, are the answer; the rest is left-over data.](images/dedupe-frames.svg)

The standard example removes repeated values from a **sorted** list in place and returns the number of unique values:

```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1                            # nums[0] is always kept
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write

scores = [1, 1, 2, 3, 3, 3, 5]
unique_count = remove_duplicates(scores)
print(unique_count, scores[:unique_count])
print(scores)
```

Output:

```
4 [1, 2, 3, 5]
[1, 2, 3, 5, 3, 3, 5]
```

The first `unique_count` slots hold the result; the slots after them contain left-over values that the caller ignores. The read pointer visits each element once, so the function is O(n) time and O(1) extra space. `list(dict.fromkeys(scores))` gives the same unique values with less code, but it uses O(n) extra memory, which the in-place version of the problem does not allow.

### Move zeroes to the end

Topic 2, Section 9 solved this with the same pointers. The task is to move every 0 in a list of stock counts to the end while keeping the non-zero counts in their original order. The write pointer marks where the next non-zero value belongs, and each non-zero value found by the read pointer is swapped into that slot.

![Moving zeroes to the end of 0, 3, 0, 0, 7, 2. Each non-zero item found by the reader is swapped into the write slot: 3 into slot 0, then 7 into slot 1, then 2 into slot 2. The result is 3, 7, 2, 0, 0, 0, with the non-zero items in their old order.](images/zero-frames.svg)

```python
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1

stock_counts = [0, 3, 0, 0, 7, 2]
move_zeroes(stock_counts)
print(stock_counts)
```

Output:

```
[3, 7, 2, 0, 0, 0]
```

The non-zero values keep their order: 3, 7, 2. The function is O(n) time and O(1) extra space. The same read-write structure removes every copy of a value, keeps only the elements that pass a filter, or removes spaces from a string held as a list of characters.

---

## 6. Fast and Slow Pointers

Fast and slow pointers are two indices that start at the same position and advance at different rates: `slow` moves one step per iteration and `fast` moves two. When `fast` reaches the end, `slow` has covered half the distance and is at the middle. This finds the middle of a sequence in a single pass without knowing its length in advance.

![Finding the middle of a, b, c, d, e. Slow moves one step and fast moves two. They start together at a. After one turn slow is on b and fast on c. After two turns slow is on c and fast is on e, the last item, so slow points at the middle, c.](images/fast-slow-middle.svg)

```python
def middle(items):
    slow = fast = 0
    while fast + 1 < len(items):         # fast can take two more steps
        slow += 1
        fast += 2
    return items[slow]

print(middle(["a", "b", "c", "d", "e"]))
print(middle([10, 20, 30, 40, 50, 60]))
```

Output:

```
c
40
```

On a Python list, `items[len(items) // 2]` is simpler and O(1). The technique matters for linked lists (Topic 6), where each node only stores a reference to the next node: there is no index access, and finding the length requires walking the whole list. For an even number of elements this version returns the second of the two middle elements, which is the usual convention.

### Detecting a loop

The same idea detects a **cycle**. Suppose each element of a list stores the index of the next element to visit, with `-1` marking the end. If the links form a loop, following them never reaches `-1`. **Floyd's cycle detection** advances `slow` by one link and `fast` by two links per iteration. Without a cycle, `fast` reaches `-1`. With a cycle, both pointers eventually enter it, and `fast` gains one position on `slow` per iteration until they land on the same index.

![A list next_index = [1, 2, 3, 4, 2] drawn as indices 0 to 4 with an arrow from each index to the index it stores: 0 to 1, 1 to 2, 2 to 3, 3 to 4 and 4 back to 2, which forms a cycle. A table traces the pointers: iteration 0 slow 0, fast 0; iteration 1 slow 1, fast 2; iteration 2 slow 2, fast 4; iteration 3 slow 3, fast 3, so they meet and a cycle exists.](images/tortoise-hare.svg)

```python
def has_loop(next_index, start=0):
    slow = fast = start
    while fast != -1 and next_index[fast] != -1:
        slow = next_index[slow]                  # one step
        fast = next_index[next_index[fast]]      # two steps
        if slow == fast:
            return True
    return False

chain = [2, -1, 4, 0, 1]         # 0 -> 2 -> 4 -> 1 -> end
print(has_loop(chain))
cycle = [1, 2, 3, 4, 2]          # 0 -> 1 -> 2 -> 3 -> 4 -> 2 -> ...
print(has_loop(cycle))
```

Output:

```
False
True
```

This runs in O(n) time: once both pointers are inside the cycle, the gap between them shrinks by one per iteration, so they meet within one traversal of the cycle. It uses O(1) extra space. Storing visited indices in a `seen` set also works in O(n) time, but costs O(n) memory. Topic 6 applies the same algorithm to linked lists.

---

## 7. Merging Two Sorted Lists

Merging combines two sorted lists into one sorted list in a single pass. Keep index `i` into the first list and `j` into the second. At each step, copy the smaller of `a[i]` and `b[j]` to the output and advance that index. When one list is exhausted, append the remainder of the other.

![Merging two sorted lists of departure times. At the start the front items 06:05 and 06:15 are compared and the earlier, 06:05, is copied first. After five copies list b is used up, so the rest of list a, 07:55 and 09:10, is copied to the end of the merged list.](images/merge-frames.svg)

```python
def merge_sorted(a, b):
    i = j = 0
    merged = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])                 # one of these two is empty
    merged.extend(b[j:])
    return merged

platform_a = ["06:05", "06:40", "07:55", "09:10"]
platform_b = ["06:15", "07:00", "07:20"]
print(merge_sorted(platform_a, platform_b))
```

Output:

```
['06:05', '06:15', '06:40', '07:00', '07:20', '07:55', '09:10']
```

Times in `"HH:MM"` format sort correctly as strings because every field has a fixed width. Each step copies one element, so the merge is O(a + b) time, where `a` and `b` are the two lengths, and the output takes O(a + b) space. `sorted(a + b)` produces the same result in O((a + b) log(a + b)) time, so the merge is faster whenever both inputs are already sorted. Using `<=` takes equal elements from `a` before those from `b`, which makes the merge **stable**. This procedure is the core of merge sort (Topic 8), and the same logic merges sorted log files or paginated query results.

---

## 8. Three Sum: Sort, Then Two Pointers

The three-sum problem asks for every distinct triple of values in a list that adds up to zero. In a list of transactions, where positive numbers are credits and negative numbers are debits, these are the groups of three that cancel out. Each triple must appear only once in the result. Brute force tests every triple in O(n^3).

![Three-sum on the sorted list -4, -1, -1, 0, 1, 2. With i on -4 no pair adds to 4. With i on the first -1, the pointers find -1 and 2, then 0 and 1: two triples. i on the second -1 is skipped because it repeats. With i on 0 the smallest pair, 1 and 2, is already too big.](images/three-sum-frames.svg)

The efficient solution sorts the list first. A loop then fixes the first element `nums[i]`, which reduces the problem to finding two elements to its right whose sum is `-nums[i]`. That is the sorted pair-sum problem from Section 3, solved with two pointers in O(n).

```python
def three_sum(nums):
    nums = sorted(nums)
    triples = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                     # same first value as before: skip
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triples.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1            # skip repeats of the middle value
    return triples

transactions = [-1, 0, 1, 2, -1, -4]
print(sorted(transactions))
print(three_sum(transactions))
```

Output:

```
[-4, -1, -1, 0, 1, 2]
[[-1, -1, 2], [-1, 0, 1]]
```

The outer loop runs `n` times and each two-pointer pass is O(n), so the total is O(n^2) time. Sorting adds O(n log n), which is dominated by O(n^2). Extra space is O(n) for the sorted copy, plus the output. The two skip conditions are required for correctness: without them, the input `[-1, -1, 0, 1, 2]` would report `[-1, 0, 1]` twice.

The same structure, sort, fix one element, then run two pointers on the rest, solves three-sum closest, four-sum (fix two elements, O(n^3)) and counting valid triangles.

---

## 9. Fixed-Size Sliding Window

A **sliding window** is a contiguous range `nums[left:right + 1]` together with a summary of its contents, such as a sum or a count, that is updated as the range moves. In a **fixed-size window** the range always holds `k` elements. Each step moves the window one position right: one element enters on the right and one leaves on the left, so the summary is updated with one addition and one subtraction instead of being recomputed over all `k` elements.

![The array 4, 2, 12, 3, 8, 5, 1, 9 with indices 0 to 7. The window [left, right] of size 3 moves from indices 1 to 3, total 17, to indices 2 to 4. Index 1, value 2, leaves the window and index 4, value 8, enters it, so the new total is 17 - 2 + 8 = 23. The invariant total == sum(sales[left:right + 1]) holds after every step.](images/train-window.svg)

A common task is finding the highest total over any `k` consecutive days of sales. Recomputing each window's sum from scratch costs O(k) per window and O(n x k) overall. The sliding version sums the first `k` days once, then for each new day adds the value that enters and subtracts the value that leaves, which is O(n) overall.

```python
def max_sum_k_days(sales, k):
    window = sum(sales[:k])              # the first window, summed once
    best = window
    for right in range(k, len(sales)):
        window += sales[right] - sales[right - k]   # one enters, one leaves
        best = max(best, window)
    return best

daily_sales = [4, 2, 12, 3, 8, 5, 1, 9]
print(max_sum_k_days(daily_sales, 3))
```

Output:

```
23
```

The best 3 consecutive days are 12, 3 and 8. The function is O(n) time and O(1) extra space. If `k` is larger than the number of days, there is no complete window; decide explicitly what the function should return in that case, for example by raising `ValueError`.

### Slide, do not recompute

The trace below prints each window and its running total. The slices are printed only to show which elements are inside; the algorithm itself never builds them.

![A window of 3 days slides along the sales 4, 2, 12, 3, 8, 5, 1, 9. Each row shows the window in blue, the day that just entered in green and the day that just left in red. The totals are 18, 17, 23, 16, 14 and 15, each found by one addition and one subtraction. 23 is the best.](images/window-slide-frames.svg)

```python
k = 3
window = sum(daily_sales[:k])
print(daily_sales[:k], window)
for right in range(k, len(daily_sales)):
    window += daily_sales[right] - daily_sales[right - k]
    print(daily_sales[right - k + 1:right + 1], window)
```

Output:

```
[4, 2, 12] 18
[2, 12, 3] 17
[12, 3, 8] 23
[3, 8, 5] 16
[8, 5, 1] 14
[5, 1, 9] 15
```

Dividing each window total by `k` gives a **moving average**, which is how dashboards smooth daily figures such as orders or sensor readings into a 7-day trend.

---

## 10. Variable-Size Window: Longest Run Without Repeats

A **variable-size window** grows and shrinks to keep a condition true. The problem here is to find the length of the longest substring without repeated characters. In `"pwwkew"` the answer is 3, for `"wke"`.

![The variable window on pwwkew. Add p: size 1. Add w: size 2. The second w is a repeat, so p and the first w are dropped and the window is just w. Add k: size 2. Add e: wke, size 3, the best. The last w repeats, so the old w is dropped and the window is kew, still size 3.](images/longest-unique-frames.svg)

Every variable-size window follows the same three steps for each new element:

1. **Grow:** advance `right` and add the new element to the window.
2. **Shrink:** while the window violates the condition, remove the element at `left` and advance `left`.
3. **Record:** the window is now valid, so compare its size, `right - left + 1`, with the best so far.

```python
def longest_unique(text):
    window = set()
    left = best = 0
    for right, ch in enumerate(text):
        while ch in window:              # a repeat: shrink from the left
            window.remove(text[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best

for sample in ("abcabcbb", "bbbbb", "pwwkew", ""):
    print(repr(sample), longest_unique(sample))
```

Output:

```
'abcabcbb' 3
'bbbbb' 1
'pwwkew' 3
'' 0
```

The `while` loop inside the `for` loop does **not** make this O(n^2). Each character is added to the window once and removed at most once, so `left` and `right` each advance at most `n` times over the whole run, which is O(n) time in total. The set holds at most one copy of each distinct character, so the extra space is O(m), where `m` is the number of distinct characters.

A refinement stores the most recent index of each character in a dictionary. When a repeat appears inside the window, `left` jumps directly past the earlier occurrence instead of advancing one step at a time:

```python
def longest_unique_jump(text):
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(text):
        if last_seen.get(ch, -1) >= left:
            left = last_seen[ch] + 1     # jump past the earlier occurrence
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best

print(longest_unique_jump("abcabcbb"), longest_unique_jump("pwwkew"))
```

Output:

```
3 3
```

---

## 11. Variable-Size Window: Shortest Stretch With Enough

The opposite question asks for the **shortest** valid window. Given daily order counts and a target of 7, find the smallest number of consecutive days whose total is at least 7. Here the window grows until it becomes valid, then shrinks for as long as it **remains** valid, recording its size at each step.

![Finding the fewest days in a row with at least 7 orders in 2, 3, 1, 2, 4, 3. Grow to 2, 3, 1, 2 with total 8, size 4. Shrink by dropping 2: total 6 is too small. Grow and shrink to 1, 2, 4 with total 7, size 3. Drop 1 and add 3 to get 2, 4, 3 with total 9. Shrink to 4, 3 with total 7, size 2, the best.](images/min-window-frames.svg)

```python
def shortest_window(nums, target):
    left = total = 0
    best = len(nums) + 1                 # larger than any real answer
    for right, value in enumerate(nums):
        total += value                   # grow
        while total >= target:           # valid: record, then try a smaller window
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best

orders = [2, 3, 1, 2, 4, 3]
print(shortest_window(orders, 7))
print(shortest_window([1, 1, 1], 10))
```

Output:

```
2
0
```

The answer is 2 days, with 4 and 3 orders. The same argument as before applies, each element enters and leaves the window at most once, so this is O(n) time and O(1) extra space.

The approach depends on every value being **non-negative**. Under that condition, adding an element never decreases the total and removing one never increases it, so shrinking from the left is always safe. If the list can contain negative numbers, the window approach gives wrong answers, and the problem needs prefix sums with a hash map (Topics 2 and 3). Check whether values can be negative before choosing a window.

---

## 12. A Window With a Counter: Finding Anagrams

An **anagram** of a string contains exactly the same characters with the same counts, in any order; `"cab"` is an anagram of `"abc"`. The problem: find every index in `"cbaebabacd"` at which an anagram of `"abc"` begins.

![Looking for anagrams of abc in cbaebabacd with a window of 3 letters and a Counter. At start 0 the window cba counts a 1, b 1, c 1, which matches. At start 1 the window bae counts a 1, b 1, e 1, no match. At start 6 the window bac matches again. The answer is 0 and 6.](images/anagram-window.svg)

Every anagram of a 3-character string has length 3, so this is a fixed-size window of size 3. Instead of a sum, the window maintains a `Counter` (Topic 3) of the characters it contains. The window is an anagram exactly when its counts equal the counts of the pattern. Each slide increments the count of the entering character and decrements the count of the leaving one.

```python
from collections import Counter

def find_anagrams(text, word):
    k = len(word)
    need = Counter(word)
    window = Counter(text[:k])
    starts = [0] if window == need else []
    for right in range(k, len(text)):
        window[text[right]] += 1         # character entering on the right
        leaving = text[right - k]        # character leaving on the left
        window[leaving] -= 1
        if window[leaving] == 0:
            del window[leaving]          # remove zero counts so == compares correctly
        if window == need:
            starts.append(right - k + 1)
    return starts

print(find_anagrams("cbaebabacd", "abc"))
print(find_anagrams("abab", "ab"))
```

Output:

```
[0, 6]
[0, 1, 2]
```

`"cba"` starts at index 0 and `"bac"` at index 6. Comparing two Counters costs O(d), where `d` is the number of distinct characters; for lowercase English letters `d` is at most 26, a constant. The total is therefore O(n) time and O(1) extra space for a fixed alphabet. The brute-force approach, sorting each window and comparing, costs O(n x k log k).

---

## 13. Which Pattern Does a Problem Need?

The wording of a problem usually indicates which pattern applies. The decision below and the table after it list the most reliable signals.

![Three questions pick the pattern. Is the input sorted, or may I sort it? If yes, use opposite-end pointers. If not, is the answer a run of neighbouring items? If yes, use a sliding window. If not, must I edit in place or move at two speeds? If yes, use same-direction pointers. Otherwise try a hash map.](images/pattern-chooser.svg)

| Signal in the problem | Pattern | Example |
|---|---|---|
| sorted input, find a pair or triple with a given sum | opposite-end pointers | pair sum, three-sum |
| compare the two ends, or test symmetry | opposite-end pointers | palindrome, reverse |
| "in place", "O(1) extra space", remove or move elements | read and write pointers | remove duplicates, move zeroes |
| two sorted lists or sequences | one pointer in each | merge, intersection |
| middle element, loop or cycle, "the k-th from the end" | fast and slow pointers | cycle detection |
| "every `k` consecutive", "each block of size `k`" | fixed-size window | best `k`-day total, anagrams |
| "longest" or "shortest" substring or subarray satisfying a condition | variable-size window | no repeats, sum at least target |
| subarray with an exact sum, negative values allowed | prefix sums and a hash map (Topics 2, 3), **not** a window | subarray sum equals `k` |
| any pair in unsorted data, order irrelevant | a hash set (Topic 3), or sort first | two-sum |

Work through three questions in order. **Is the input sorted, or can it be sorted?** Consider opposite-end pointers. **Is the answer a contiguous range?** Consider a sliding window. **Must the data be modified in place, or traversed at two speeds?** Consider same-direction pointers.

---

## 14. Big O of Two Pointer and Window Patterns

| Problem | Brute force | With the pattern | Extra space |
|---|---|---|---|
| Palindrome check | O(n) with a reversed copy | O(n) | O(1) instead of O(n) |
| Pair sum, sorted | O(n^2) | O(n) | O(1) |
| Container with most water | O(n^2) | O(n) | O(1) |
| Remove duplicates, sorted | O(n^2) with `pop` inside a loop | O(n) | O(1) |
| Cycle detection | O(n) with a `seen` set | O(n) | O(1) instead of O(n) |
| Merge two sorted lists | O((a + b) log(a + b)) with `sorted` | O(a + b) | O(a + b) for the result |
| Three-sum | O(n^3) | O(n^2) | O(n) for the sorted copy |
| Best total of `k` consecutive | O(n x k) | O(n) | O(1) |
| Longest substring without repeats | O(n^2) or worse | O(n) | O(m) for `m` distinct characters |
| Shortest subarray with sum at least target | O(n^2) | O(n) | O(1) |
| Anagram positions | O(n x k log k) | O(n) | O(1) for a fixed alphabet |

A single fact explains every O(n) entry in this table: each pointer only moves forward, so it moves at most `n` times. Even a `while` loop nested inside a `for` loop therefore performs at most `2n` pointer moves in total. This is an amortized argument (Topic 1): an individual iteration may do several steps, but the total across the run is bounded by `2n`.

---

## 15. Two Pointers and Windows in Real Software

| Feature | What it does | Pattern |
|---|---|---|
| API rate limiting | counts a client's requests in the last 60 seconds and rejects requests over the limit | sliding window over time |
| Moving averages | 7-day average of daily orders, 50-day average of a share price | fixed-size window |
| Video streaming | measures throughput over the last few seconds to choose the video quality | sliding window |
| TCP networking | limits the number of unacknowledged packets a sender may have in flight | sliding window |
| Merging search results or log files | combines several sorted streams into one | merge with pointers |
| `git diff` and file comparison | walks two files line by line to find changes | two pointers (plus dynamic programming, Topic 13) |
| Plagiarism and near-duplicate detection | compares overlapping chunks of `k` words | fixed-size window with hashing |
| Database merge joins | walks two tables sorted on the join key together | two pointers |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `while left <= right:` in a pair sum | wrong answer: an element is paired with itself | the pointers met on the same index | use `while left < right` |
| pair sum with pointers on an unsorted list | wrong answer: a valid pair is missed | the "too large, move right" rule assumes sorted data | sort first, or use a hash set |
| `right = len(nums)` | `IndexError: list index out of range` | the last index is `len(nums) - 1` | `right = len(nums) - 1` |
| missing `left += 1` in the shrink loop | wrong answer, `KeyError`, or an infinite loop | `left` never advances, so the same element is removed repeatedly | every iteration of the shrink loop must advance `left` |
| `for number in nums: nums.remove(0)` | wrong answer: some zeroes remain | removing while iterating skips the next element, and each `remove` is O(n) | read and write pointers |
| shortest-window code applied to negative numbers | wrong answer | shrinking can increase the total | prefix sums and a hash map |
| `best = max(best, right - left)` | answer is one too small | the window from `left` to `right` holds `right - left + 1` elements | add 1 |
| `window = sum(sales[right - k + 1:right + 1])` inside the loop | slow: O(n x k) | recomputes the window at every step | add the entering element, subtract the leaving one |
| three-sum returns `[-1, 0, 1]` twice | duplicate triples | equal values were not skipped | skip when `nums[i] == nums[i - 1]` and skip repeated `left` values |

---

## Summary

```python
# Opposite ends: start at both ends, move inward. O(n) time, O(1) space.
left, right = 0, len(nums) - 1
while left < right:
    if rule_says_left: left += 1
    else: right -= 1

# Read and write: one reader, one writer, modify in place. O(n) time, O(1) space.
write = 0
for read in range(len(nums)):
    if keep(nums[read]):
        nums[write] = nums[read]; write += 1

# Fast and slow: slow = next(slow); fast = next(next(fast)). Meeting means a cycle.

# Merge: copy the smaller front element, advance that pointer, then copy the rest. O(a + b).

# Three-sum: sort, fix i, two pointers on i+1..n-1. O(n^2).

# Fixed window of k: window += nums[right] - nums[right - k]. O(n).

# Variable window: grow right, shrink left while invalid, record. O(n).
for right, item in enumerate(nums):
    add(item)
    while not valid():
        remove(nums[left]); left += 1
    best = max(best, right - left + 1)

# Sum-based windows require non-negative values. With negatives: prefix sums + dict.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** In the sorted pair-sum problem, `nums[left] + nums[right]` is larger than the target. Which pointer moves, and why is that safe?

**2.** What does this function print, and what is its time complexity?

```python
def mystery(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] % 2 == 0:
            nums[write] = nums[read]
            write += 1
    return nums[:write]

print(mystery([3, 8, 5, 6, 2, 7]))
```

**3.** The longest-unique-substring solution has a `while` loop inside a `for` loop. Why is it O(n) and not O(n^2)?

**4.** A problem asks for the shortest subarray whose sum is at least `k`, and the values can be negative. Will the variable-size window work? Explain why or why not.

**5.** Which pattern fits "find the maximum average of any 5 consecutive temperature readings"? What is its time complexity?

<details>
<summary>Answers</summary>

1. `right` moves one position left. `nums[right]` is the largest value still in range, and even paired with the smallest value, `nums[left]`, the sum is too large, so no pair that uses `nums[right]` can be the answer.
2. It prints `[8, 6, 2]`: the read pointer checks every value and the write pointer keeps the even ones in order. Time O(n); the in-place part uses O(1) extra space, and the returned slice is a copy.
3. Each character is added to the window once and removed at most once. `left` only moves forward, so across the whole run the `while` loop performs at most `n` iterations in total, not `n` per character.
4. No. With negative values, removing an element from the left can increase the total and adding one can decrease it, so "shrink while valid" can skip the correct answer. This version needs prefix sums combined with a monotonic deque, a structure introduced in Topic 5.
5. A fixed-size sliding window of 5: keep a running total, add the reading that enters, subtract the one that leaves, and track the largest total, dividing by 5 at the end. O(n) time and O(1) extra space.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
