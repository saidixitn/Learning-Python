# Topic 4: Two Pointers and Sliding Window

Many interview problems about lists and strings have an obvious answer with two nested loops, and a much faster answer with one smart pass. This topic teaches the two patterns that give you that pass. **Two pointers** keeps two positions in the list and moves them toward each other, or in the same direction, so every item is visited only a few times. **Sliding window** keeps a stretch of neighbouring items, like the view from a train window, and updates a running result as the stretch moves, instead of recounting it from scratch. You will learn eleven classic problems built on these ideas, the step-by-step picture of each one, and a simple table that tells you which pattern a new problem needs. Most of them turn an O(n^2) solution into O(n).

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why two pointers turn many O(n^2) searches into O(n)
- Use opposite-end pointers to check a palindrome, reverse a list and find a pair with a given sum
- Solve "container with most water" and explain why the shorter wall moves
- Use a read pointer and a write pointer to edit a list in place
- Use fast and slow pointers to find the middle of a sequence and detect a loop
- Merge two sorted lists in O(a + b) time
- Solve three-sum by sorting first and then using two pointers
- Slide a fixed-size window to find the best total of `k` neighbouring items
- Grow and shrink a variable-size window to find the longest or shortest valid stretch
- Keep a `Counter` inside a window to find anagrams
- Pick the right pattern from the wording of a problem

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Pointer** | A variable that holds a position in a list or string. In Python it is just an index | `left = 0` |
| **Two pointers** | A pattern that moves two indexes through the data so each item is visited a few times, not n times | palindrome check |
| **Opposite-end pointers** | One pointer starts at the front, one at the back, and they move toward each other | `left, right = 0, n - 1` |
| **Same-direction pointers** | Both pointers move from left to right, one ahead of the other | read and write pointers |
| **Read pointer** | The pointer that looks at every item | `for read in range(n)` |
| **Write pointer** | The pointer that marks where the next kept item goes | `nums[write] = x` |
| **Fast and slow pointers** | Two pointers that move at different speeds, such as one step and two steps | finding the middle |
| **Cycle** | A path that comes back to a place it has already visited and loops forever | 2 then 3 then 4 then 2 again |
| **Palindrome** | A word that reads the same forwards and backwards | `"level"` |
| **Merge** | Combining two sorted lists into one sorted list | two departure boards into one |
| **Window** | A stretch of neighbouring items, from index `left` to index `right` | `sales[2:5]` |
| **Fixed-size window** | A window that always holds `k` items and moves one step at a time | best 3-day total |
| **Variable-size window** | A window that grows on the right and shrinks on the left to stay valid | longest run with no repeats |
| **Valid window** | A window that meets the rule of the problem | no repeated letters |
| **Running total** | A sum kept up to date by adding what enters and subtracting what leaves | `total += x` |
| **Substring** | A run of neighbouring characters inside a string | `"bca"` in `"abcabc"` |
| **Subarray** | A run of neighbouring items inside a list | `[3, 8]` in `[2, 3, 8, 1]` |
| **Anagram** | A word made from exactly the same letters in another order | `"cab"` and `"abc"` |
| **Brute force** | The simple solution that tries every possibility | checking every pair |
| **Floyd's cycle detection** | Finding a loop by moving one pointer one step and another two steps; they meet only if there is a loop | the tortoise and the hare |
| **Stable** | Keeps equal items in the order they had before | a merge that takes from `a` first on a tie |
| **Moving average** | The average of each window of `k` items, recomputed as the window slides | a 7-day step average |

Terms used from earlier topics: Big O, in place, worst case (Topic 1); index, slice, prefix sum, and in-place reverse, rotate and move zeroes (Topic 2); dictionary, set and `Counter` (Topic 3).

## Recall

1. What is the time complexity of two nested loops over the same list of `n` items?
2. What does "in place" mean, and what is the extra space of an in-place algorithm?
3. What does `Counter("banana")` return?

<details>
<summary>Answers</summary>

1. O(n^2): the inner loop runs about `n` times for each of the `n` outer steps (Topic 1).
2. The algorithm changes its input directly and uses only O(1) extra memory, such as a few index variables (Topic 1).
3. `Counter({'a': 3, 'n': 2, 'b': 1})`, a dictionary from each letter to how many times it appears (Topic 3).

</details>

---

## 1. Two People on One Street

Two friends stand at opposite ends of a street with houses numbered 0 to 9. They are looking for a pair of houses whose numbers add up to a target. Instead of each friend visiting every house, they walk toward each other. Every step, one of them moves one house closer. When they meet, they have looked at every house once. That is the whole idea of two pointers: **two positions that only move forward, so the total walking is n steps, not n x n.**

![A street of ten houses numbered 0 to 9. One walker starts at house 0 and one at house 9, and they walk toward each other until they meet in the middle, so every house is seen once. Checking every pair of houses would take 45 checks; walking inward takes at most 9 steps.](images/street-walkers.svg)

Compare that with the brute-force way. To find two prices in a list that add up to a gift card value, the simple solution tries every pair:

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

Fifteen checks for six prices. With 100,000 prices it would be about 5 billion checks. In Section 3 the same answer takes 5 checks, because the list is sorted and two pointers can throw away a whole row of pairs with every step.

Two pointers works when **a simple rule tells you which pointer to move**. The usual clues are: the input is sorted, you compare the two ends, or you need to edit the list in place. The three families are:

| Family | Start | Move | Typical problems |
|---|---|---|---|
| Opposite ends | `0` and `n - 1` | toward each other | palindrome, pair sum, reverse, container |
| Same direction | both at `0` | the reader every step, the writer sometimes | remove duplicates, move zeroes, merge |
| Fast and slow | both at the start | one step and two steps | middle item, loop detection |

---

## 2. Opposite Ends: Palindrome Check

A **palindrome** reads the same forwards and backwards: "level", "racecar", "madam". To check one, put a finger on the first letter and another on the last. If they match, move both fingers inward. If they ever differ, it is not a palindrome. When the fingers meet or cross, every pair has matched.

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

Time O(n), because each letter is looked at once. Space O(1), because only two numbers are stored. The short way, `text == text[::-1]`, is also O(n) time but builds a reversed copy, so it uses O(n) space. In an interview, mention both and say why the pointer version saves memory.

Real sentences have spaces, capitals and punctuation. The interview version asks you to ignore them. Each pointer simply skips anything that is not a letter or digit:

```python
def is_clean_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1                    # skip a space or a comma on the left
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

You met this in Topic 2, Section 9; here it is again as an opposite-end pointer pattern. The same two pointers can reverse part of a list: swap the two ends, step inward, repeat. A helper that reverses the slice from `left` to `right` is useful far beyond reversing. Three reversals rotate a list: to move the last `k` songs of a playlist to the front, reverse the whole list, then reverse the first `k`, then reverse the rest.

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

playlist = [1, 2, 3, 4, 5, 6, 7]
rotate_right(playlist, 3)
print(playlist)
```

Output:

```
['k', 'c', 'a', 't', 's']
[5, 6, 7, 1, 2, 3, 4]
```

Each reversal is O(n) and they run one after another, so the rotation is O(n) time and O(1) extra space. The slice version, `items[-k:] + items[:-k]`, is shorter but builds a new list.

---

## 3. Pair Sum in a Sorted List

You have a gift card worth 16 and a list of prices **sorted from cheapest to dearest**. Find two items that cost exactly 16. Put `left` on the cheapest item and `right` on the dearest, and add them:

![Finding two prices that add up to 16 in the sorted list 2, 4, 7, 9, 11, 15. 2 plus 15 is 17, too big, so right moves left. 2 plus 11 is 13, too small, so left moves right. 4 plus 11 is 15, too small. 7 plus 11 is 18, too big. 7 plus 9 is 16, found in 5 checks. Items the pointers have passed are crossed out in red.](images/pair-sum-frames.svg)

- The sum is **too big**: the dearest item cannot work with anything, because even the cheapest partner is too much. Move `right` one step left.
- The sum is **too small**: the cheapest item cannot work with anything, because even the dearest partner is not enough. Move `left` one step right.
- The sum is **exact**: done.

```python
def pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1                    # need a bigger sum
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

Each step moves one pointer, and they start `n - 1` apart, so there are at most `n - 1` steps. Time O(n), space O(1). If the list is not sorted, sorting first costs O(n log n), or you can use the hash map solution from Topic 3, which is O(n) time but O(n) space.

### Why moving a pointer is safe

The pointers skip most pairs without checking them. That is only correct if every skipped pair could never be the answer. Draw every pair as a cell in a grid: rows are the left item, columns are the right item. Each "too big" answer rules out a whole column, and each "too small" answer rules out a whole row. Five checks rule out all fifteen pairs.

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

This argument, "the pair I skip can never be the answer", is exactly what an interviewer wants to hear when they ask "why is this correct?"

---

## 4. Container With Most Water

A row of fence posts stands in a field, each with a different height. Pick two posts and imagine a sheet of plastic between them: it holds water up to the **shorter** post. The amount of water is the distance between the posts times the height of the shorter one. Which two posts hold the most?

![Nine fence posts with heights 1, 8, 6, 2, 5, 4, 8, 3 and 7. The best container uses the post at index 1, height 8, and the post at index 8, height 7. The water between them is 7 wide and 7 high, the height of the shorter post, so it holds 49.](images/container-water.svg)

Brute force tries every pair: O(n^2). The two-pointer idea starts with the widest container, the two end posts, and then moves the **shorter** post inward. Why the shorter one? Any container that keeps the shorter post is narrower and still limited by that same short height, so it can only hold less. The shorter post has nothing better to offer, so drop it.

```python
def max_water(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        area = width * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1                    # the left post is the short one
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

The best container uses the posts at index 1 (height 8) and index 8 (height 7): width 7 times height 7 is 49. Time O(n), space O(1).

---

## 5. Same Direction: Read and Write Pointers

Some problems ask you to remove items from a list **in place**, without building a new list. Imagine tidying a bookshelf. A **reader** walks along the shelf and looks at every book. A **writer** stands at the next free spot on the left. When the reader finds a book worth keeping, the writer puts it in place and steps right. Books that are not kept are simply passed over and later written over.

![Removing repeats from the sorted list 1, 1, 2, 3, 3, 3, 5. The read pointer visits every item. When it finds a new value, the value is copied to the write slot and write moves on: 2 goes to slot 1, 3 to slot 2 and 5 to slot 3. The first 4 slots, 1, 2, 3, 5, are the answer; the rest is junk.](images/dedupe-frames.svg)

The classic example removes repeats from a **sorted** list and returns how many unique items are left:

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
k = remove_duplicates(scores)
print(k, scores[:k])
print(scores)
```

Output:

```
4 [1, 2, 3, 5]
[1, 2, 3, 5, 3, 3, 5]
```

The first `k` slots hold the answer. The rest is left-over junk that the problem tells you to ignore. Time O(n), because the reader visits each item once. Space O(1). Using `list(dict.fromkeys(scores))` is simpler but uses O(n) extra memory, which the in-place version of the question forbids.

### Move zeroes to the end

Topic 2, Section 9 solved this with the same pointers; here is the short version. A shopping app shows a row of product counts, and products with a count of 0 must move to the end while the others keep their order. The writer marks where the next non-zero count goes. Each time the reader finds a non-zero count, it swaps it into the writer's slot.

![Moving zeroes to the end of 0, 3, 0, 0, 7, 2. Each non-zero item found by the reader is swapped into the write slot: 3 into slot 0, then 7 into slot 1, then 2 into slot 2. The result is 3, 7, 2, 0, 0, 0, with the non-zero items in their old order.](images/zero-frames.svg)

```python
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1

cart = [0, 3, 0, 0, 7, 2]
move_zeroes(cart)
print(cart)
```

Output:

```
[3, 7, 2, 0, 0, 0]
```

The non-zero items keep their order: 3, 7, 2. Time O(n), space O(1). The same read and write idea removes every copy of a value, keeps only even numbers, or squeezes spaces out of a sentence.

---

## 6. Fast and Slow Pointers

Two runners start together on a track. The **slow** runner moves one step at a time, the **fast** runner two. When the fast runner reaches the finish line, the slow one is exactly halfway. That finds the middle of a sequence in one pass without knowing its length first.

![Finding the middle of a, b, c, d, e. Slow moves one step and fast moves two. They start together at a. After one turn slow is on b and fast on c. After two turns slow is on c and fast is on e, the last item, so slow points at the middle, c.](images/fast-slow-middle.svg)

```python
def middle(items):
    slow = fast = 0
    while fast < len(items) and fast + 1 < len(items):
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

On a Python list you could just use `items[len(items) // 2]`. The trick matters for linked lists (Topic 6), chains of items in which each item only knows where the next one is, so you cannot jump to an index or ask for the length without walking the whole chain. For an even count this version returns the second of the two middle items, which is the usual interview rule.

### Detecting a loop

Picture a treasure hunt. Each card says which card to read next, and `-1` means "the end". If the cards accidentally send you round in a circle, you would walk forever. How can you tell, using no extra memory? Send two walkers along the cards: one reads one card per turn, the other reads two. If there is an end, the fast walker reaches it. If there is a loop, the fast walker laps the slow one inside the loop and they meet on the same card. This is **Floyd's cycle detection**, also called the tortoise and the hare.

![Cards 0 to 4, where each card points to the next: 0 to 1, 1 to 2, 2 to 3, 3 to 4 and 4 back to 2, a loop. A table follows both walkers: at turn 0 both are on card 0; turn 1 slow 1, fast 2; turn 2 slow 2, fast 4; turn 3 both are on card 3, so they meet and there is a loop.](images/tortoise-hare.svg)

```python
def has_loop(next_card, start=0):
    slow = fast = start
    while fast != -1 and next_card[fast] != -1:
        slow = next_card[slow]                   # one step
        fast = next_card[next_card[fast]]        # two steps
        if slow == fast:
            return True
    return False

hunt = [2, -1, 4, 0, 1]          # card 0 says "go to 2", card 2 says "go to 4", ...
print(has_loop(hunt))
circle = [1, 2, 3, 4, 2]         # 0, 1, 2, 3, 4, then back to 2 for ever
print(has_loop(circle))
```

Output:

```
False
True
```

Time O(n): once both walkers are inside the loop, the fast one gains one card per turn, so it catches up within one lap. Space O(1). A `seen` set would also work in O(n) time, but uses O(n) memory. Topic 6 uses this exact idea on linked lists.

---

## 7. Merging Two Sorted Lists

A station has two platforms, each with a departure board sorted by time. The main board in the hall must show all departures in one sorted list. Put a finger at the top of each board. Copy whichever time is earlier, move that finger down, and repeat. When one board runs out, copy the rest of the other.

![Merging two sorted departure boards. At the start the fronts 06:05 and 06:15 are compared and the earlier, 06:05, is copied first. After five copies list b is used up, so the rest of list a, 07:55 and 09:10, is copied to the end of the merged list.](images/merge-frames.svg)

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

Times written as `"HH:MM"` sort correctly as strings, because every part has the same width. Each step copies one item, so the merge is O(a + b) time. The new list takes O(a + b) space. `sorted(a + b)` gives the same result in O((a + b) log(a + b)) time, so the merge is faster when both inputs are already sorted. Using `<=` keeps equal items from `a` before those from `b`, which makes the merge **stable**. This merge is the heart of merge sort (Topic 8).

---

## 8. Three Sum: Sort, Then Two Pointers

An accountant has a list of transactions: positive numbers are money in, negative numbers are money out. She wants every set of **three** transactions that cancel out to exactly zero, without listing the same set twice. Brute force tries every triple: O(n^3).

![Three-sum on the sorted list -4, -1, -1, 0, 1, 2. With i on -4 no pair adds to 4. With i on the first -1, the pointers find -1 and 2, then 0 and 1: two triples. i on the second -1 is skipped because it repeats. With i on 0 the smallest pair, 1 and 2, is already too big.](images/three-sum-frames.svg)

The faster plan has two steps. First, **sort** the list. Then fix the first number with a loop, and the problem left is "find two numbers that add up to minus the first one" in the sorted part to its right. That is Section 3's pair sum, solved with two pointers in O(n).

```python
def three_sum(nums):
    nums = sorted(nums)
    triples = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                     # same first number as before: skip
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
                    left += 1            # skip repeats of the middle number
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

The loop runs `n` times and each pass of two pointers is O(n), so the total is O(n^2). The sort adds O(n log n), which is smaller. Extra space is O(1) besides the sorted copy and the answer. The two `skip` lines matter: without them the list `[-1, -1, 0, 1, 2]` would report `[-1, 0, 1]` twice.

The same recipe, "sort, fix one, two pointers on the rest", solves three-sum closest, four-sum (fix two, O(n^3)) and counting triangles.

---

## 9. Fixed-Size Sliding Window

Look out of a train window. The window frame does not move relative to you, but the view slides past it. Every second, one tree appears at the front edge and one disappears at the back edge. You never need to look again at the trees in the middle: they are still there.

![A train window frames three trees, each labelled with one day's sales: 12, 3 and 8. As the train moves, the tree with 2 has just left the view and the tree with 8 has just entered. The new total is the old total 17, minus 2, plus 8, which is 23.](images/train-window.svg)

A **fixed-size window** works the same way. A shop wants the best total of sales over any 3 days in a row. The brute-force way adds up every block of 3 from scratch: O(n x k). The window way adds the first 3 days once, then for every new day adds the day that enters and subtracts the day that leaves: O(n).

```python
def max_sum_k_days(sales, k):
    window = sum(sales[:k])              # the first window, added once
    best = window
    for right in range(k, len(sales)):
        window += sales[right] - sales[right - k]   # one in, one out
        best = max(best, window)
    return best

daily_sales = [4, 2, 12, 3, 8, 5, 1, 9]
print(max_sum_k_days(daily_sales, 3))
```

Output:

```
23
```

The best 3 days are 12, 3 and 8. Time O(n), space O(1). If `k` is greater than the number of days, there is no full window: ask the interviewer what to return.

### Slide, do not recompute

Watch the window move. Each line shows the days inside the window and the running total, which changes by one addition and one subtraction per step:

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

The slices are only printed to show the window; the algorithm never builds them. The same idea gives a **moving average**, as used for a fitness tracker's 7-day step count or a share price chart: divide each window total by `k`.

---

## 10. Variable-Size Window: Longest Run Without Repeats

Now the window has no fixed size. A music app wants the longest stretch of a listening history in which no song repeats. In string form: find the length of the longest substring without repeating characters. In `"pwwkew"` the answer is 3, for `"wke"`.

![The variable window on pwwkew. Add p: size 1. Add w: size 2. The second w is a repeat, so p and the first w are dropped and the window is just w. Add k: size 2. Add e: wke, size 3, the best. The last w repeats, so the old w is dropped and the window is kew, still size 3.](images/longest-unique-frames.svg)

The variable window follows one template:

1. **Grow**: move `right` one step and add the new item to the window.
2. **Shrink**: while the window breaks the rule, remove the item at `left` and move `left` one step.
3. **Record**: the window is valid now, so compare its size with the best.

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

for s in ("abcabcbb", "bbbbb", "pwwkew", ""):
    print(repr(s), longest_unique(s))
```

Output:

```
'abcabcbb' 3
'bbbbb' 1
'pwwkew' 3
'' 0
```

There is a `while` inside a `for`, but this is **not** O(n^2). Each character is added to the window once and removed at most once, so `left` and `right` each move at most `n` steps in total: O(n) time. The set holds at most one copy of each character, so space is O(m), where `m` is the number of different characters.

A small upgrade stores the last index of each character in a dictionary. When a repeat appears, `left` jumps straight past the earlier copy instead of stepping:

```python
def longest_unique_jump(text):
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(text):
        if last_seen.get(ch, -1) >= left:
            left = last_seen[ch] + 1     # jump past the earlier copy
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

The opposite question asks for the **shortest** window. A small online shop has daily order counts and a target of 7 orders. What is the fewest number of days in a row that together reach at least 7? This time the window grows until it is valid, and then shrinks for as long as it **stays** valid, recording the size each time.

![Finding the fewest days in a row with at least 7 orders in 2, 3, 1, 2, 4, 3. Grow to 2, 3, 1, 2 with total 8, size 4. Shrink by dropping 2: total 6 is too small. Grow and shrink to 1, 2, 4 with total 7, size 3. Drop 1 and add 3 to get 2, 4, 3 with total 9. Shrink to 4, 3 with total 7, size 2, the best.](images/min-window-frames.svg)

```python
def shortest_window(nums, target):
    left = total = 0
    best = len(nums) + 1                 # bigger than any real answer
    for right, x in enumerate(nums):
        total += x                       # grow
        while total >= target:           # valid: record, then try smaller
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

The answer is 2 days: 4 and 3. Time O(n) by the same "each item enters once and leaves once" argument, and space O(1).

This only works because every number is **zero or more**. Adding an item can never make the total smaller, so shrinking from the left is always the right move. If the list can hold negative numbers, the window idea breaks, and you need prefix sums with a hash map (Topics 2 and 3). Always ask "can the numbers be negative?" before choosing a window.

---

## 12. A Window With a Counter: Finding Anagrams

An **anagram** uses exactly the same letters in a different order, like "abc" and "cab". A word puzzle asks: at which positions of the text `"cbaebabacd"` does an anagram of `"abc"` start?

![Looking for anagrams of abc in cbaebabacd with a window of 3 letters and a Counter. At start 0 the window cba counts a 1, b 1, c 1, which matches. At start 1 the window bae counts a 1, b 1, e 1, no match. At start 6 the window bac matches again. The answer is 0 and 6.](images/anagram-window.svg)

Every anagram of a 3-letter word has length 3, so this is a fixed-size window of 3. What the window keeps is not a sum but a **count of each letter**, a `Counter` from Topic 3. When the window's counts equal the word's counts, the window is an anagram. Sliding adds one letter's count and removes another's.

```python
from collections import Counter

def find_anagrams(text, word):
    k = len(word)
    need = Counter(word)
    window = Counter(text[:k])
    starts = [0] if window == need else []
    for right in range(k, len(text)):
        window[text[right]] += 1         # letter entering on the right
        out = text[right - k]            # letter leaving on the left
        window[out] -= 1
        if window[out] == 0:
            del window[out]              # keep the Counter clean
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

"cba" starts at 0 and "bac" starts at 6. Comparing two Counters costs O(number of different letters), which is at most 26 for lowercase English, a constant. So the total is O(n) time and O(1) space for a fixed alphabet. Sorting every window and comparing, the brute-force way, costs O(n x k log k).

---

## 13. Which Pattern Does a Problem Need?

In an interview you have to spot the pattern from the words of the problem. These clues point the right way:

![Three questions pick the pattern. Is the input sorted, or may I sort it? If yes, use opposite-end pointers. If not, is the answer a run of neighbouring items? If yes, use a sliding window. If not, must I edit in place or move at two speeds? If yes, use same-direction pointers. Otherwise try a hash map.](images/pattern-chooser.svg)

| Clue in the problem | Pattern | Example |
|---|---|---|
| sorted input, find a pair or triple with a sum | opposite-end pointers | pair sum, three-sum |
| compare the two ends, or check symmetry | opposite-end pointers | palindrome, reverse |
| "in place", "O(1) extra space", remove or move items | read and write pointers | remove duplicates, move zeroes |
| two sorted lists or sequences | one pointer in each | merge, intersection |
| middle, loop or cycle, "the k-th from the end" | fast and slow pointers | loop detection |
| "every `k` in a row", "each block of size `k`" | fixed-size window | best `k`-day total, anagrams |
| "longest" or "shortest" substring or subarray with a rule | variable-size window | no repeats, sum at least target |
| subarray with an exact sum, and negatives are allowed | prefix sums and a hash map (Topics 2, 3), **not** a window | subarray sum equals `k` |
| any pair, unsorted, and order does not matter | a hash set (Topic 3), or sort first | two-sum |

Ask yourself three questions in order: **Is the input sorted, or may I sort it?** Then think of opposite ends. **Is the answer a run of neighbouring items?** Then think of a window. **Must I edit in place, or move at two speeds?** Then think of same-direction pointers.

---

## 14. Big O of Two Pointer and Window Patterns

| Problem | Brute force | With the pattern | Extra space |
|---|---|---|---|
| Palindrome check | O(n) with a reversed copy | O(n) | O(1) instead of O(n) |
| Pair sum, sorted | O(n^2) | O(n) | O(1) |
| Container with most water | O(n^2) | O(n) | O(1) |
| Remove duplicates, sorted | O(n^2) with `pop` inside a loop | O(n) | O(1) |
| Loop detection | O(n) with a `seen` set | O(n) | O(1) instead of O(n) |
| Merge two sorted lists | O((a + b) log(a + b)) with `sorted` | O(a + b) | O(a + b) for the result |
| Three-sum | O(n^3) | O(n^2) | O(1) besides the sort |
| Best total of `k` in a row | O(n x k) | O(n) | O(1) |
| Longest substring without repeats | O(n^2) or worse | O(n) | O(m) for `m` different characters |
| Shortest subarray with sum at least target | O(n^2) | O(n) | O(1) |
| Anagram positions | O(n x k log k) | O(n) | O(1) for a fixed alphabet |

Two facts explain every O(n) in this table. Each pointer only moves in one direction, never back, and it can move at most `n` times. So even a `while` inside a `for` adds up to at most `2n` steps.

---

## 15. Two Pointers and Windows in Real Software

| Feature | What it does | Pattern |
|---|---|---|
| Rate limiting an API | counts the requests a user made in the last 60 seconds and blocks extras | sliding window over time |
| Moving averages | 7-day average of steps, a share price's 50-day average | fixed-size window |
| Video streaming | measures download speed over the last few seconds to pick the video quality | sliding window |
| TCP networking | the sender may have only a "window" of unconfirmed packets in flight | sliding window |
| Merging search results or log files | combines several sorted lists into one | merge with pointers |
| `git diff` and file comparison | walks two files line by line to find changes | two pointers (plus dynamic programming, Topic 13) |
| Spam and plagiarism checks | compares overlapping chunks of `k` words | fixed-size window with hashing |
| Database joins on sorted columns | "merge join" walks two sorted tables together | two pointers |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `while left <= right:` in a pair sum | wrong answer: an item is paired with itself | the pointers met on the same index | use `while left < right` |
| pair sum with pointers on an unsorted list | wrong answer: a real pair is missed | the "too big, move right" rule needs sorted data | sort first, or use a hash set |
| `right = len(nums)` | `IndexError: list index out of range` | the last index is `len(nums) - 1` | `right = len(nums) - 1` |
| forgetting `left += 1` in the shrink loop | wrong answer, `KeyError`, or a loop that never ends | `left` never moves, so the same item is removed again and again | every pass of the shrink loop must move `left` |
| `for x in nums: nums.remove(0)` | wrong answer: some zeroes stay | removing while looping skips the next item, and each `remove` is O(n) | read and write pointers |
| shortest window used with negative numbers | wrong answer | shrinking may make the total larger again | prefix sums and a hash map |
| `best = max(best, right - left)` | answer one too small | a window from `left` to `right` holds `right - left + 1` items | add 1 |
| `window = sum(sales[right - k + 1:right + 1])` in the loop | slow: O(n x k) | recomputes the window each step | add the new item, subtract the old one |
| three-sum returns `[-1, 0, 1]` twice | duplicate answers | equal values were not skipped | skip `nums[i] == nums[i - 1]` and repeated `left` values |

---

## Summary

```python
# Opposite ends: start at both ends, move inward. O(n) time, O(1) space.
left, right = 0, len(nums) - 1
while left < right:
    if rule_says_left: left += 1
    else: right -= 1

# Read and write: one reader, one writer, edit in place.
write = 0
for read in range(len(nums)):
    if keep(nums[read]):
        nums[write] = nums[read]; write += 1

# Fast and slow: slow = next(slow); fast = next(next(fast)). Meet means a loop.

# Merge: copy the smaller front item, move that pointer, then copy the rest.

# Three-sum: sort, fix i, two pointers on i+1..n-1. O(n^2).

# Fixed window of k: window += a[right] - a[right - k]. O(n).

# Variable window: grow right, shrink left while invalid, record. O(n).
for right, x in enumerate(a):
    add(x)
    while not valid():
        remove(a[left]); left += 1
    best = max(best, right - left + 1)

# Windows need non-negative numbers for sum rules. Negatives: prefix sums + dict.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** In the sorted pair-sum problem, `nums[left] + nums[right]` is bigger than the target. Which pointer moves, and why is it safe?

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

**4.** A problem asks for the shortest subarray whose sum is at least `k`, and the numbers can be negative. Will the variable-size window work? Why or why not?

**5.** Which pattern fits "find the maximum average of any 5 consecutive temperature readings"? What is its time complexity?

<details>
<summary>Answers</summary>

1. `right` moves one step left. The item at `right` is the largest left, and even with the smallest item at `left` the sum is too big, so no pair that uses `nums[right]` can be the answer.
2. It prints `[8, 6, 2]`: the read pointer checks every number and the write pointer keeps the even ones in order. Time O(n), and O(1) extra space for the in-place part (the returned slice is a copy).
3. Each character is added to the window once and removed at most once. `left` only ever moves forward, so across the whole run the `while` loop does at most `n` steps in total, not `n` per character.
4. No. With negative numbers, removing an item from the left can make the total bigger, and adding one can make it smaller, so "shrink while valid" can skip the right answer. This harder version needs prefix sums with a monotonic deque, a structure that Topic 5 introduces.
5. A fixed-size sliding window of 5: keep a running total, add the reading that enters and subtract the one that leaves, and track the largest total (divide by 5 at the end). O(n) time and O(1) space.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
