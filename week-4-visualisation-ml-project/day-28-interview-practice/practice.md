# Day 28: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 28 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Treat every exercise as an interview question. Before coding, write in a comment: your restatement of the problem, two examples including an edge case, and the brute-force idea. After coding, write the time and space complexity in a comment.
- Explain your reasoning aloud as you type. Live coding rounds assess this directly, and doing it while writing code takes practice.

---

## Level 1: Fundamentals

### Exercise 1: Reverse the words

Write `reverse_words(sentence)` that returns the words of a sentence in reverse order, separated by single spaces. Extra spaces in the input must not produce empty words.

```python
print(repr(reverse_words("Python is fun to learn")))
print(repr(reverse_words("  data   science  ")))
print(repr(reverse_words("")))
```

Expected output:

```
'learn to fun is Python'
'science data'
''
```

<details><summary>Hint 1</summary>

`split()` with no argument splits on any run of whitespace and ignores leading and trailing spaces. Compare it with `split(" ")` on the second example.
</details>

<details><summary>Hint 2</summary>

Reverse the list of words with slicing or `reversed()`, then join with `" ".join(...)`. State the complexity: how many times is each character touched?
</details>

---

### Exercise 2: Count the vowels

Write `count_vowels(text)` that returns a dictionary with a count for each of the five vowels, in the order a, e, i, o, u, ignoring case. Vowels that do not appear have a count of 0.

```python
print(count_vowels("Machine Learning Engineer"))
print(count_vowels("Rhythm"))
```

Expected output:

```
{'a': 2, 'e': 5, 'i': 3, 'o': 0, 'u': 0}
{'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
```

<details><summary>Hint 1</summary>

Create the dictionary with all five keys set to 0 before the loop. A dict comprehension over `"aeiou"` does this in one line (Day 9).
</details>

<details><summary>Hint 2</summary>

Convert the text to lower case once, before the loop, not inside it. Then use a membership test on the dictionary for each character.
</details>

---

### Exercise 3: Second largest value

Write `second_largest(numbers)` that returns the second largest **distinct** value, or `None` if there are fewer than two distinct values.

```python
print(second_largest([12, 45, 7, 45, 30]))
print(second_largest([5, 5, 5]))
print(second_largest([]))
print(second_largest([-2, -8]))
print(second_largest([3, 9]))
```

Expected output:

```
30
None
None
-8
3
```

Write it twice: first with sorting, then with a single pass and no sorting. State the complexity of each version.

<details><summary>Hint 1</summary>

For the sorting version, remove duplicates first. Which data structure removes duplicates? Check the length before indexing.
</details>

<details><summary>Hint 2</summary>

For the single-pass version, keep two variables, `first` and `second`, both starting as `None`. For each number, decide whether it is a new largest value (then the old largest becomes second), a new second value, or neither.
</details>

<details><summary>Hint 3</summary>

The repeated `45` in the first example is the trap. A value equal to `first` must not become `second`.
</details>

---

## Level 2: Application

### Exercise 4: Anagram check

Two phrases are anagrams if they contain exactly the same letters the same number of times. Write `is_anagram(first, second)` that ignores spaces and case. It must run in O(n) time, so do not sort.

```python
print(is_anagram("Listen", "Silent"))
print(is_anagram("Dormitory", "Dirty room"))
print(is_anagram("Python", "Typhon"))
print(is_anagram("Data", "Date"))
```

Expected output:

```
True
True
True
False
```

<details><summary>Hint 1</summary>

Clean both strings the same way first: remove spaces, convert to lower case. Write a small helper function so the cleaning is not duplicated.
</details>

<details><summary>Hint 2</summary>

Count the letters of each cleaned string with the counting pattern or `Counter`, then compare the two dictionaries with `==`.
</details>

<details><summary>Hint 3</summary>

You may be asked for the sorting version first: `sorted(first) == sorted(second)`. Be ready to explain why it is O(n log n) and why counting is O(n).
</details>

---

### Exercise 5: First unique character

Write `first_unique_char(text)` that returns the **index** of the first character that appears exactly once, or `-1` if there is none.

```python
print(first_unique_char("aabbcdd"))
print(first_unique_char("swiss"))
print(first_unique_char("aabb"))
print(first_unique_char("x"))
```

Expected output:

```
4
1
-1
0
```

<details><summary>Hint 1</summary>

The brute-force idea calls `text.count(ch)` for every character. What is its complexity?
</details>

<details><summary>Hint 2</summary>

Make two passes. The first pass counts every character. The second pass walks the string in order with `enumerate()` and returns the first index whose count is 1.
</details>

---

### Exercise 6: Merge two sorted lists

Write `merge_sorted(first, second)` that merges two lists that are already sorted into one sorted list. Do not use `sorted()`, `sort()` or `+` followed by sorting. The function must be O(n + m).

```python
print(merge_sorted([1, 4, 9], [2, 3, 10, 12]))
print(merge_sorted([], [5]))
print(merge_sorted([2, 2], [2]))
```

Expected output:

```
[1, 2, 3, 4, 9, 10, 12]
[5]
[2, 2, 2]
```

<details><summary>Hint 1</summary>

Use two pointers, `i` for the first list and `j` for the second, both starting at 0. At each step, compare `first[i]` with `second[j]`, append the smaller one, and move only that pointer.
</details>

<details><summary>Hint 2</summary>

The loop stops when one list is used up. The remaining items of the other list are already sorted, so they can be added at the end in one step with slicing.
</details>

---

## Level 3: Challenge

### Exercise 7: Best sales window

A shop records daily sales in thousands of rupees. Write `best_window(sales, k)` that returns a tuple `(start_index, total)` for the `k` consecutive days with the highest total. If two windows have the same total, return the earlier one. Return `None` if `k` is less than 1 or greater than the number of days. The function must be O(n).

```python
sales = [120, 340, 560, 210, 90, 780, 650, 300]
print(best_window(sales, 3))
print(best_window(sales, 1))
print(best_window(sales, 8))
print(best_window(sales, 9))
```

Expected output:

```
(5, 1730)
(5, 780)
(0, 3050)
None
```

<details><summary>Hint 1</summary>

Start from the sliding window example in the lesson, Section 9. You now need to remember **where** the best window starts, not only its total.
</details>

<details><summary>Hint 2</summary>

When the loop is at index `i` and has just added `sales[i]`, the current window covers days `i - k + 1` to `i`.
</details>

<details><summary>Hint 3</summary>

To keep the earlier window on a tie, update the best only when the new total is strictly greater.
</details>

---

### Exercise 8: Debug the score summary

This function should return the average score (rounded to 2 places), the highest score, and the list of passing scores (40 or more) in their original order. For an empty list it should return `(0, None, [])`. It has **four** bugs, put there on purpose. Find each one with the method from lesson Section 12, and use `breakpoint()` at least once.

```python
def summarize_scores(scores, passed=[]):
    """Return the average, the highest score and the passing scores (40 or more)."""
    total = 0
    for i in range(1, len(scores)):
        total += scores[i]
    average = total / len(scores)
    highest = scores.sort()[-1]
    for score in scores:
        if score >= 40:
            passed.append(score)
    return round(average, 2), highest, passed


print(summarize_scores([55, 38, 91, 40]))
print(summarize_scores([72, 20]))
print(summarize_scores([]))
```

Expected output after all fixes:

```
(56.0, 91, [55, 91, 40])
(46.0, 72, [72])
(0, None, [])
```

For each bug, write a comment above the fix: the symptom, the cause, and the name of the bug type from lesson Section 14.

<details><summary>Hint 1</summary>

Run the code first and read the traceback from the bottom. The first error you see is not the first bug in the file; it is only the first one that crashes.
</details>

<details><summary>Hint 2</summary>

`list.sort()` changes the list in place and returns `None`. Even after you fix the crash, sorting would change the order of the caller's list, so the passing scores would no longer be in their original order. Which built-in function finds the largest value without sorting?
</details>

<details><summary>Hint 3</summary>

Pause inside the first loop with `breakpoint()` and print `i` and `scores[i]` on the first iteration. Which score is never added?
</details>

<details><summary>Hint 4</summary>

Run the first two calls in the same script and look at the passing list of the second call. Then look at the function's parameter list.
</details>

<details><summary>Hint 5</summary>

The empty-list case needs its own check at the top of the function, before any division.
</details>

---

## Project: Timed Problem Set

This project simulates a timed coding round. Create `my-code/problem_set/` with two files: `solutions.py` and `test_solutions.py`. Set a timer for **90 minutes** and solve the five problems below without notes, the internet or AI tools. When the timer ends, stop and record your results. Only then finish any unsolved problems with the hints.

**Requirements**

- [ ] Each function has type hints and a one-line docstring (Day 16)
- [ ] Above each function, a comment states the time and space complexity
- [ ] `test_solutions.py` has at least three `pytest` tests per problem, including at least one edge case each
- [ ] `python -m pytest` passes
- [ ] A `results.md` table records, for each problem: solved within the time (yes or no), minutes taken, hints used, and one sentence on what you would do differently

**Problem 1: Valid brackets.** `valid_brackets(text)` returns `True` if every `(`, `[` and `{` is closed by the matching bracket in the correct order. Other characters are ignored.

```
'([]{})' True
'([)]' False
'((' False
'' True
'print(items[0])' True
'}' False
```

**Problem 2: Top words.** `top_k_words(text, k)` returns the `k` most frequent words, ignoring case, as `(word, count)` pairs. Ties are broken alphabetically.

```
top_k_words("the cat and the dog and the bird", 2)   -> [('the', 3), ('and', 2)]
top_k_words("Data beats opinions data wins", 3)      -> [('data', 2), ('beats', 1), ('opinions', 1)]
```

**Problem 3: Rotate a list.** `rotate(items, k)` returns a new list rotated `k` positions to the right. `k` may be larger than the length of the list.

```
rotate([1, 2, 3, 4, 5], 2)   -> [4, 5, 1, 2, 3]
rotate([1, 2, 3, 4, 5], 7)   -> [4, 5, 1, 2, 3]
rotate([1, 2, 3], 0)         -> [1, 2, 3]
rotate([], 3)                -> []
```

**Problem 4: Compress a string.** `compress(text)` replaces each run of the same character with the character followed by the run length.

```
compress("aaabccdddd")  -> 'a3b1c2d4'
compress("abc")         -> 'a1b1c1'
compress("")            -> ''
compress("zzzzzz")      -> 'z6'
```

**Problem 5: Missing number.** `missing_number(nums)` receives the numbers from 0 to n with exactly one missing, in any order, and returns the missing one. Use O(1) extra space: no sets or dictionaries.

```
missing_number([3, 0, 1])          -> 2
missing_number([0, 1, 2, 4, 5])    -> 3
missing_number([1])                -> 0
```

<details><summary>Hint for Problem 1</summary>

Use a **stack**: a list where you `append()` each opening bracket and `pop()` when a closing bracket arrives. A dictionary that maps each closing bracket to its opening bracket keeps the comparison short. What must be true about the stack at the end?
</details>

<details><summary>Hint for Problem 2</summary>

Count with `Counter`, then sort the pairs with a key function that returns a tuple: the negative count first (so higher counts come first), then the word. Slice the first `k`.
</details>

<details><summary>Hint for Problem 3</summary>

`k % len(items)` reduces a large `k` to a rotation within the list length. Two slices joined with `+` give the result. Handle the empty list before using `%`, because `% 0` raises `ZeroDivisionError`.
</details>

<details><summary>Hint for Problem 4</summary>

Track the current character and its count while looping. When the character changes, write out the finished run and start a new count. Do not forget the last run after the loop ends. Build a list of pieces and join them once at the end; repeated string concatenation in a loop is slower.
</details>

<details><summary>Hint for Problem 5</summary>

The sum of the numbers from 0 to n is `n * (n + 1) // 2`. What is `n` in terms of the length of the input list?
</details>

**Extensions**

- Repeat the problem set in one week without looking at your solutions. Compare the times.
- For Problem 1, return the index of the first unmatched bracket instead of `False`.
- Solve Problem 5 a second way using the XOR operator `^`, and explain why it also works.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Complexity written in a comment for every exercise
- [ ] Timed problem set attempted under the 90-minute limit, with `results.md` filled in
- [ ] Used `breakpoint()` and at least three `pdb` commands in Exercise 8
- [ ] Answered the concept questions in lesson Sections 10 and 11 aloud
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Days 29-30: Capstone Project](../day-29-30-capstone/lesson.md)
