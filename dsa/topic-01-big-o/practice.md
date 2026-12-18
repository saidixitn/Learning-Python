# Topic 1: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 1 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Draw the input on paper first: boxes for list items, arrows for the steps.

---

## Level 1: Fundamentals

### Exercise 1: Name that Big O

Copy the five functions below into `ex1.py`. Above each one, write a comment with its time complexity and one sentence explaining why. Then run the test calls to check the code works.

```python
def middle_item(items):
    return items[len(items) // 2]

def count_pairs_making_ten(items):
    count = 0
    for first in items:
        for second in items:
            if first + second == 10:
                count += 1
    return count

def count_divisions_by_three(n):
    steps = 0
    while n > 1:
        n //= 3
        steps += 1
    return steps

def total_without_largest(items):
    total = sum(items)
    biggest = max(items)
    return total - biggest

def unique_sorted(words):
    return sorted(set(words))
```

Test calls (your comments are the real answer; the calls only prove the code runs):

```python
print(middle_item([4, 8, 15, 16, 23]))
print(count_pairs_making_ten([3, 7, 5, 5]))
print(count_divisions_by_three(81))
print(total_without_largest([2, 9, 4]))
print(unique_sorted(["b", "a", "b"]))
```

Expected output:

```
15
6
4
6
['a', 'b']
```

<details><summary>Hint 1</summary>

Look for loops first. One loop over the input is O(n). A loop inside a loop over the same input multiplies. A loop that divides `n` by 3 each time is not linear.
</details>

<details><summary>Hint 2</summary>

Built-in functions have their own cost: `sum()` and `max()` each loop over the list once. Building a set is O(n) and sorting is O(n log n). When steps happen one after another, keep only the biggest.
</details>

---

### Exercise 2: Count the steps

Write `count_pairs_steps(n)`. It runs two nested loops: the outer one over `range(n)` and the inner one over `range(i + 1, n)`. It returns how many times the inner loop body ran. Run the code below to compare the result with the formula `n * (n - 1) // 2`.

```python
for n in (10, 100, 1000):
    print(n, count_pairs_steps(n), n * (n - 1) // 2)
```

Expected output:

```
10 45 45
100 4950 4950
1000 499500 499500
```

<details><summary>Hint 1</summary>

Start a counter at 0 before the loops and add 1 inside the inner loop. Return the counter at the end.
</details>

<details><summary>Hint 2</summary>

Look at how the count changes when `n` grows ten times. If the step count grows about one hundred times, the algorithm is quadratic.
</details>

---

### Exercise 3: Is there a duplicate?

Write two functions that take a list `items`. Both return `True` if any value appears more than once, and `False` otherwise.

- `has_duplicate_slow(items)` uses two nested loops.
- `has_duplicate_fast(items)` runs in O(n) time.

```python
tests = [[4, 1, 7, 1], [9, 2, 5], [], ["a", "b", "a"]]
for test in tests:
    print(has_duplicate_slow(test), has_duplicate_fast(test))
```

Expected output:

```
True True
False False
False False
True True
```

<details><summary>Hint 1</summary>

In the slow version, start the inner loop at `i + 1` so you never compare an item with itself.
</details>

<details><summary>Hint 2</summary>

In the fast version, keep a set of the items you have already seen. Before adding an item, check whether it is already in the set. What is the space complexity of that set?
</details>

---

## Level 2: Application

### Exercise 4: Common items in O(a + b)

Write `common_items(first, second)`. It returns a list of the items of `first` that also appear in `second`, in the order they appear in `first`, with no repeats. It must run in O(a + b) time, where `a` and `b` are the lengths of the two lists.

```python
print(common_items([5, 3, 8, 3, 1], [1, 3, 9]))
print(common_items(["tea", "milk"], ["coffee"]))
print(common_items([], [1, 2]))
```

Expected output:

```
[3, 1]
[]
[]
```

<details><summary>Hint 1</summary>

`item in second` on a list is a hidden loop. Convert `second` to a set once, before the loop.
</details>

<details><summary>Hint 2</summary>

To avoid repeats in the result, keep a second set of items already added. Two sets, one loop: what is the total cost?
</details>

---

### Exercise 5: Measure the growth

Write `measure(func, sizes)`. It returns nothing; it prints:

- first, the function's name, `func.__name__`, on its own line
- then one row for each size `n` in `sizes`: build `data = list(range(n))`, time `func(data)` with `time.perf_counter()`, and print `n`, the time in milliseconds and, from the second row on, how many times longer it took than the previous row

Call it on `sum` and on `has_duplicate_slow` from Exercise 3, with sizes that double: `[500, 1000, 2000, 4000]`.

Expected output (your times will differ; look at the ratios):

```
sum
     500    0.004 ms
    1000    0.007 ms   x1.8
    2000    0.013 ms   x1.9
    4000    0.025 ms   x1.9
has_duplicate_slow
     500    6.112 ms
    1000   24.870 ms   x4.1
    2000  101.402 ms   x4.1
    4000  409.950 ms   x4.0
```

<details><summary>Hint 1</summary>

Save the previous time in a variable that starts as `None`. Only print a ratio when it is not `None`. Pass the function itself, without brackets, as `func`: `measure(sum, sizes)`.
</details>

<details><summary>Hint 2</summary>

When the input doubles, an O(n) function takes about twice as long and an O(n^2) function about four times as long. What ratio would an O(n log n) function show?
</details>

---

### Exercise 6: Fix the slow builder

This function returns the names in reverse order, in capitals, each followed by `;`. It is correct but slow for large inputs. Find the two parts that make it O(n^2), explain them in a comment, and rewrite the function to run in O(n).

```python
def build_report(names):
    report = ""
    order = []
    for name in names:
        order.insert(0, name)              # newest first
    for name in order:
        report += name.upper() + ";"
    return report

print(build_report(["asha", "ben", "chen"]))
```

Expected output, for both the old and the new version:

```
CHEN;BEN;ASHA;
```

<details><summary>Hint 1</summary>

`insert(0, ...)` shifts every item each time. Appending and then reversing once, or reading the list backwards with `reversed()`, does the same job in O(n).
</details>

<details><summary>Hint 2</summary>

`+=` on a string copies the whole string every time. Build a list of pieces, then call `"".join(pieces)` once at the end.
</details>

---

## Level 3: Challenge

### Exercise 7: Pairs with a given difference

Write `count_diff_pairs(nums, k)`. It returns how many pairs of positions `i < j` have `abs(nums[i] - nums[j]) == k`. All numbers in `nums` are different and `k > 0`. First write an O(n^2) version, then an O(n) version, and check that both give the same answers.

```python
print(count_diff_pairs([1, 5, 3, 4, 2], 2))
print(count_diff_pairs([8, 12, 16, 4, 0, 20], 4))
print(count_diff_pairs([10], 3))
```

Expected output:

```
3
5
0
```

<details><summary>Hint 1</summary>

For each number, its partner is either `number + k` or `number - k`. If all numbers are in a set, each partner check is O(1).
</details>

<details><summary>Hint 2</summary>

Checking both `number + k` and `number - k` for every number counts each pair twice. Check only `number + k`, so each pair is counted once, from its smaller number.
</details>

---

### Exercise 8: From O(n^3) to O(n^2)

The function below returns how many triples of positions `i < j < k` have values that add up to zero. It is O(n^3). Write `count_zero_triples_fast(nums)` that returns the same answer in O(n^2) time.

```python
def count_zero_triples_slow(nums):
    n = len(nums)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    count += 1
    return count

data = [-4, -1, 0, 1, 2, -1, 3]
print(count_zero_triples_slow(data))
```

Expected output, for both versions:

```
4
```

<details><summary>Hint 1</summary>

Fix the first two positions `i < j` with two loops. The third value must be `-(nums[i] + nums[j])`. How can you know, in O(1), how many times that value appears after position `j`?
</details>

<details><summary>Hint 2</summary>

Fix the first position `i`. Walk `k` from `i + 1` to the end. Keep a `Counter` (Day 12) of the values between `i` and `k`: these are the possible middle values. For each `k`, the middle value you need is `-(nums[i] + nums[k])`. The counter tells you how many you have passed. Look it up before you add `nums[k]` to the counter. Two loops with O(1) work inside: O(n^2).
</details>

---

## Project: Complexity Lab

Build a small tool that times any function and guesses its Big O class from the timings. Create `my-code/complexity_lab.py`.

**Requirements**

- [ ] `time_it(func, make_input, n, repeats=3)` builds the input with `make_input(n)` and returns the best (smallest) time in milliseconds of `repeats` runs
- [ ] `profile(func, make_input, sizes)` returns a list of `(n, ms)` pairs for sizes that double, such as `[1000, 2000, 4000, 8000]`
- [ ] `guess_class(results)` computes the average ratio between neighbouring times. It returns `"O(1)"` for a ratio under 1.3, `"O(n)"` under 3.0 and `"O(n^2)"` otherwise. (Timing cannot tell O(n) from O(n log n): when n doubles, their ratios are 2.0 and about 2.2.)
- [ ] A report prints a table for at least five functions: `len`, `sum`, `sorted`, a membership test on a list and your `has_duplicate_slow`
- [ ] Each row shows the function name, the times and the guessed class
- [ ] A comment at the end of the file explains one case where the guess was wrong and why timing is noisy

Example report (your times will differ):

```
function             1000     2000     4000     8000   guess
len                 0.000    0.000    0.000    0.000   O(1)
sum                 0.005    0.010    0.020    0.041   O(n)
sorted              0.015    0.031    0.066    0.139   O(n)
in list (last)      0.006    0.012    0.024    0.049   O(n)
has_duplicate_slow 21.400   86.120  344.800 1391.700   O(n^2)
```

<details><summary>Hint 1</summary>

`make_input` is a function too, such as `lambda n: list(range(n))`. For the membership test, wrap it: `lambda data: (len(data) - 1) in data`.
</details>

<details><summary>Hint 2</summary>

Very fast functions finish in less time than the clock can measure well, and a time of 0 would make the ratio divide by zero. Run the function many times inside one timing, for example 100 times, and divide. `sorted` is O(n log n), but it shows up as `O(n)`: the ratio cannot tell them apart. On already sorted input it really is O(n), because Python's sort spots sorted runs.
</details>

**Extensions**

- Add `space_of(func, make_input, n)` using `tracemalloc` to measure the peak memory, and guess the space class too.
- Plot the times with Matplotlib (Day 22), one line per function, using a log scale on both axes.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Complexity Lab prints a report for at least five functions
- [ ] Explained the growth table from lesson Section 3 aloud without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 2: Arrays and Strings](../topic-02-arrays-strings/lesson.md)
