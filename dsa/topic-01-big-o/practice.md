# Topic 1: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page gives hints, not solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 1 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment that states the problem in your own words, gives two examples (one of them an edge case such as an empty list) and describes the simplest correct approach, however slow. After coding, add a comment with the time and space complexity and a one-line justification.
- For any exercise with nested loops, trace a small input on paper first and count the iterations.

---

## Level 1: Fundamentals

### Exercise 1: Name that Big O

Copy the five functions below into `ex1.py`. Above each one, write a comment that states its time complexity and justifies it in one sentence. Then run the test calls to confirm the code works.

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

Test calls (the comments are the answer to this exercise; the calls only confirm the code runs):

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

Start with the loops. One loop over the input is O(n), and a loop nested inside another loop over the same input multiplies the costs. A loop that divides `n` by 3 on each iteration is not linear.
</details>

<details><summary>Hint 2</summary>

Built-in functions have their own cost: `sum()` and `max()` each traverse the list once, building a set is O(n), and sorting is O(n log n). When steps run in sequence, the total is dominated by the most expensive one.
</details>

---

### Exercise 2: Count the steps

Write `count_pairs_steps(n)`. It runs two nested loops, the outer one over `range(n)` and the inner one over `range(i + 1, n)`, and returns the number of times the inner loop body executed. Run the code below to compare the result with the formula `n * (n - 1) // 2`.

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

Initialise a counter to 0 before the loops, increment it inside the inner loop and return it at the end.
</details>

<details><summary>Hint 2</summary>

Compare the counts as `n` grows by a factor of ten. If the count grows by a factor of about one hundred, the algorithm is quadratic.
</details>

---

### Exercise 3: Is there a duplicate?

Write two functions that take a list `items`. Each returns `True` if any value appears more than once, and `False` otherwise.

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

In the slow version, start the inner loop at `i + 1` so that no item is compared with itself and no pair is compared twice.
</details>

<details><summary>Hint 2</summary>

In the fast version, keep a set of the items already seen and check membership before adding each item. What is the space complexity of that set?
</details>

---

## Level 2: Application

### Exercise 4: Common items in O(a + b)

Write `common_items(first, second)`. It returns a list of the items of `first` that also appear in `second`, in their order in `first`, with no repeats. It must run in O(a + b) time, where `a` and `b` are the lengths of the two lists.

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

`item in second` on a list is a hidden O(b) loop. Convert `second` to a set once, before the loop.
</details>

<details><summary>Hint 2</summary>

To avoid repeats in the result, keep a second set of the items already added. With two sets and one loop, what is the total time and space cost?
</details>

---

### Exercise 5: Measure the growth

Write `measure(func, sizes)`. It returns `None` and prints:

- first, the function's name, `func.__name__`, on its own line
- then one row for each size `n` in `sizes`: build `data = list(range(n))`, time `func(data)` with `time.perf_counter()`, and print `n`, the time in milliseconds and, from the second row on, how many times longer it took than the previous row

Call it on `sum` and on `has_duplicate_slow` from Exercise 3, with sizes that double: `[500, 1000, 2000, 4000]`. Note that `list(range(n))` has no duplicates, so it is the worst case for `has_duplicate_slow`.

Expected output (your times will differ; compare the ratios):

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

Store the previous time in a variable initialised to `None`, and print a ratio only when it is not `None`. Pass the function object itself, without calling it: `measure(sum, sizes)`.
</details>

<details><summary>Hint 2</summary>

When the input doubles, an O(n) function takes about twice as long and an O(n^2) function about four times as long. What ratio would an O(n log n) function show?
</details>

---

### Exercise 6: Fix the slow builder

This function returns the names in reverse order, in capitals, each followed by `;`. It is correct but slow on large inputs. Identify the two parts that make it O(n^2), explain each in a comment, and rewrite the function to run in O(n) time, where n is the total length of the output.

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

`insert(0, ...)` shifts every existing item on each call. Appending and reversing once, or iterating with `reversed()`, produces the same order in O(n).
</details>

<details><summary>Hint 2</summary>

`+=` on a string can copy the whole string on each call. Build a list of pieces and call `"".join(pieces)` once at the end.
</details>

---

## Level 3: Challenge

### Exercise 7: Pairs with a given difference

Write `count_diff_pairs(nums, k)`. It returns the number of position pairs `i < j` with `abs(nums[i] - nums[j]) == k`. All numbers in `nums` are distinct and `k > 0`. Write an O(n^2) version first, then an O(n) version, and confirm that both return the same answers.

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

For each number, a matching partner is either `number + k` or `number - k`. With all numbers in a set, each partner check is O(1) on average.
</details>

<details><summary>Hint 2</summary>

Checking both `number + k` and `number - k` for every number counts each pair twice. Check only `number + k`, so each pair is counted once, from its smaller member.
</details>

---

### Exercise 8: From O(n^3) to O(n^2)

The function below returns the number of position triples `i < j < k` whose values sum to zero. It is O(n^3). Write `count_zero_triples_fast(nums)`, which returns the same answer in O(n^2) time.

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

Fix the first two positions `i < j` with two loops. The third value must be `-(nums[i] + nums[j])`. How can you find, in O(1), how many times that value appears after position `j`?
</details>

<details><summary>Hint 2</summary>

Fix the first position `i` and move `k` from `i + 1` to the end. Keep a `Counter` (Day 12) of the values strictly between `i` and `k`; these are the candidates for the middle value. For each `k`, the required middle value is `-(nums[i] + nums[k])`, and the counter gives how many such values precede `k`. Look it up before adding `nums[k]` to the counter. Two loops with O(1) average work inside give O(n^2) time and O(n) space.
</details>

---

## Project: Complexity Lab

Build a small tool that times a function on inputs of increasing size and estimates its Big O class from the timings. Create `my-code/complexity_lab.py`.

**Requirements**

- [ ] `time_it(func, make_input, n, repeats=3)` builds the input with `make_input(n)` and returns the best (smallest) time in milliseconds of `repeats` runs
- [ ] `profile(func, make_input, sizes)` returns a list of `(n, ms)` pairs for sizes that double, such as `[1000, 2000, 4000, 8000]`
- [ ] `guess_class(results)` computes the average ratio between consecutive times. It returns `"O(1)"` for a ratio under 1.3, `"O(n)"` under 3.0 and `"O(n^2)"` otherwise. (Timing cannot reliably separate O(n) from O(n log n): when n doubles, their ratios are 2.0 and about 2.2.)
- [ ] A report prints a table for at least five functions: `len`, `sum`, `sorted`, a membership test on a list and your `has_duplicate_slow`
- [ ] Each row shows the function name, the times and the guessed class
- [ ] A comment at the end of the file explains one case where the estimate was wrong and why timing measurements are noisy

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

`make_input` is also a function, for example `lambda n: list(range(n))`. For the membership test, wrap the expression in a function: `lambda data: (len(data) - 1) in data`.
</details>

<details><summary>Hint 2</summary>

Very fast functions finish in less time than the clock can resolve, and a time of 0 would cause a division by zero in the ratio. Run the function many times inside one measurement, for example 100 times, and divide. `sorted` is O(n log n) in general but is reported as `O(n)`: the ratio cannot separate the two. On input that is already sorted it is in fact O(n), because Python's sort (Timsort) detects existing sorted runs.
</details>

**Extensions**

- Add `space_of(func, make_input, n)`, which uses `tracemalloc` to measure peak memory, and estimate the space class as well.
- Plot the times with Matplotlib (Day 22), one line per function, using a log scale on both axes.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes with hints
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Complexity Lab prints a report for at least five functions
- [ ] Explained the growth table in lesson Section 3 without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 2: Arrays and Strings](../topic-02-arrays-strings/lesson.md)
