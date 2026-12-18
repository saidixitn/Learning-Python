# Topic 7: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 7 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with the problem in your own words, two examples (one of them an edge case such as an empty list) and the simplest brute-force approach. After coding, add a comment with the time and space complexity.
- For every recursive function, write the base case in a comment before any other code.
- Before coding, draw the recursion tree or decision tree on paper for an input of two or three items, and mark the leaves that are solutions.

---

## Level 1: Fundamentals

### Exercise 1: Digits and letters

Write two recursive functions with no loops. `sum_digits(n)` returns the sum of the digits of a non-negative integer `n`. `count_char(text, char)` returns how many times the single character `char` appears in the string `text`.

```python
print(sum_digits(4096), sum_digits(7), sum_digits(0))
print(count_char("banana", "a"), count_char("", "a"))
```

Expected output:

```
19 7 0
3 0
```

<details><summary>Hint 1</summary>

For digits, `n % 10` is the last digit and `n // 10` is the number without it. What is the base case: which numbers are a single digit?
</details>

<details><summary>Hint 2</summary>

For `count_char`, pass an index `i` instead of slicing the string, as in lesson Section 3. The base case is `i == len(text)`. `True` counts as 1 when added to a number.
</details>

---

### Exercise 2: Flatten folders inside folders

Nested lists are a common representation of tree-shaped data such as folder listings and parsed JSON. Write `flatten(nested)` that takes a list which may contain lists inside lists, to any depth, and returns one flat list of all the non-list items, in order. Strings are items, not lists.

```python
print(flatten([1, [2, [3, 4], 5], [[6]], 7]))
print(flatten([]))
print(flatten([[[]], "abc", ["d"]]))
```

Expected output:

```
[1, 2, 3, 4, 5, 6, 7]
[]
['abc', 'd']
```

<details><summary>Hint 1</summary>

Loop over the items and use `isinstance(item, list)` to decide what to do: a list is a smaller instance of the same problem, and anything else is an item to keep.
</details>

<details><summary>Hint 2</summary>

When an item is a list, call `flatten` on it and add its result to your output with `extend`. The base case is implicit: for an empty list the loop runs zero times.
</details>

---

### Exercise 3: Binary strings

Write `binary_strings(n)` that returns every string of `n` characters made of `"0"` and `"1"`, in increasing order. Then write `no_double_ones(n)` that returns only the strings with no two `"1"`s next to each other, also in increasing order. Prune: never build a string that already contains `"11"`.

```python
print(binary_strings(3))
print(len(binary_strings(10)))
print(no_double_ones(3))
print(len(no_double_ones(10)))
```

Expected output:

```
['000', '001', '010', '011', '100', '101', '110', '111']
1024
['000', '001', '010', '100', '101']
144
```

<details><summary>Hint 1</summary>

Each position has two choices, as in the include-or-exclude tree of lesson Section 9. Pass the string built so far; when its length is `n`, record it. Try `"0"` before `"1"` to get increasing order.
</details>

<details><summary>Hint 2</summary>

For `no_double_ones`, always allow adding `"0"`, but only add `"1"` when the string so far does not end with `"1"`. That check is the prune. Compare the two lengths for `n = 10` to see how much of the tree it removes.
</details>

---

## Level 2: Application

### Exercise 4: Phone keypad words

On a phone keypad each digit maps to a group of letters: 2 is `abc`, 3 is `def`, 4 is `ghi`, 5 is `jkl`, 6 is `mno`, 7 is `pqrs`, 8 is `tuv` and 9 is `wxyz`. Write `letter_combinations(digits)` that returns every letter string the digits could spell, in keypad order. An empty input returns an empty list.

```python
print(letter_combinations("23"))
print(letter_combinations(""))
print(len(letter_combinations("79")))
```

Expected output:

```
['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
[]
16
```

<details><summary>Hint 1</summary>

Store the keypad in a dict. The state is the position `i` in the digits and the letters chosen so far. At position `i`, the choices are the letters of `digits[i]`.
</details>

<details><summary>Hint 2</summary>

Use choose, explore, un-choose with a list of characters, and record `"".join(current)` when `i == len(digits)`. Handle the empty input before starting, or the function returns `[""]`. State the time complexity for n digits when each digit has up to 4 letters.
</details>

---

### Exercise 5: Balanced brackets

Write `generate_parentheses(n)` that returns a list of every string of `n` pairs of correctly matched brackets, in the order shown below.

```python
print(generate_parentheses(3))
print(generate_parentheses(1))
print(len(generate_parentheses(5)))
```

Expected output:

```
['((()))', '(()())', '(())()', '()(())', '()()()']
['()']
42
```

<details><summary>Hint 1</summary>

Do not generate all `2^(2n)` strings and filter them. Build the string one bracket at a time and keep two counts: the number of `(` and the number of `)` used so far.
</details>

<details><summary>Hint 2</summary>

Two prunes keep every partial string valid: you may add `(` while its count is below `n`, and you may add `)` only while its count is below the count of `(`. Try `(` first to get the order shown.
</details>

---

### Exercise 6: Subsets with repeated items

A list of numbers may contain repeats. Write `subsets_with_dup(nums)` that returns a list of every different subset, with no subset listed twice. Each subset is a list in increasing order; the order of the subsets does not matter (the test sorts them). `[1, 2]` made with the first 2 and `[1, 2]` made with the second 2 are the same subset.

```python
print(sorted(subsets_with_dup([2, 1, 2])))
print(len(subsets_with_dup([5, 5, 5, 5])))
print(len(subsets_with_dup([1, 2, 3])))
```

Expected output:

```
[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
5
8
```

<details><summary>Hint 1</summary>

Sort the numbers first so that equal values sit next to each other. Use the `start` index style of lesson Section 11, and record `current[:]` at the top of every call, not only at the leaves: every node of this tree is a subset.
</details>

<details><summary>Hint 2</summary>

Inside the loop, skip `nums[i]` when `i > start` and `nums[i] == nums[i - 1]`. At a given level, a value equal to the one tried before it would build the same subsets again. Draw the tree for `[2, 2]` to see which branch is cut.
</details>

---

## Level 3: Challenge

### Exercise 7: Mini Sudoku

A 4 x 4 Sudoku holds the digits 1 to 4. Every row, every column and every 2 x 2 box must contain each digit once. Write `solve_sudoku(grid)` that fills the zeros in place and returns `True`, or returns `False` if there is no solution. Try the digits 1 to 4 in order.

```python
puzzle = [[1, 0, 0, 0],
          [0, 0, 3, 0],
          [0, 4, 0, 0],
          [0, 0, 0, 2]]
print(solve_sudoku(puzzle))
for row in puzzle:
    print(row)
print(solve_sudoku([[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]))
```

Expected output:

```
True
[1, 3, 2, 4]
[4, 2, 3, 1]
[2, 4, 1, 3]
[3, 1, 4, 2]
False
```

<details><summary>Hint 1</summary>

First make a list of the empty cells. The recursive function takes the index of the next empty cell in that list; when the index reaches the end of the list, the grid is full. Write a separate `is_ok(row, col, digit)` that checks the row, the column and the box. The top-left corner of the box is `(row // 2 * 2, col // 2 * 2)`.
</details>

<details><summary>Hint 2</summary>

The search stops at the first solution, so the recursive function returns `True` or `False`. If the deeper call returns `True`, return `True` at once. If no digit works, reset the cell to 0 (un-choose) and return `False`. The second puzzle has two 1s in its first row, so no assignment of digits can complete it. A 9 x 9 solver is the same code with 9 and `// 3`.
</details>

---

### Exercise 8: Split a hashtag into words

A hashtag such as `#ilovepython` has no spaces between its words, and splitting it back into words is a text segmentation problem. Write `word_break(text, words)` that returns a list of every way to split the string `text` into words from the list `words`, each as one string with the words joined by single spaces. Try shorter first words before longer ones, so the results come out in the order shown.

```python
print(word_break("catsanddog", ["cat", "cats", "and", "sand", "dog"]))
print(word_break("ilovepython", ["i", "love", "py", "python", "thon"]))
print(word_break("abcd", ["a", "bc"]))
```

Expected output:

```
['cat sand dog', 'cats and dog']
['i love py thon', 'i love python']
[]
```

<details><summary>Hint 1</summary>

Put the words in a set for O(1) lookups. The state is the `start` position in `text`. The choices are every `end` from `start + 1` to `len(text)`: if `text[start:end]` is a word, choose it and explore from `end`.
</details>

<details><summary>Hint 2</summary>

Record `" ".join(current)` when `start == len(text)`. A string such as `"aaaaaaaaaaaaaaaaaaab"` with the words `a`, `aa` and `aaa` explores the same `start` positions again and again. Topic 13 adds memoisation to remove that repetition; for now, note it in your complexity comment.
</details>

---

## Project: Exam Timetable

A school must assign each exam to a time slot so that no student has two exams at the same time. This is a constraint satisfaction problem solved with the same search as N-Queens: place one exam, check for clashes, and step back when no slot is valid. Create `my-code/timetable.py`.

**Requirements**

- [ ] `build_conflicts(students)` takes a dict of student name to a list of exams and returns a dict that maps each exam to the set of exams it clashes with. Build it once, before the search.
- [ ] `schedule(exams, students, slots)` places the exams in the order given, trying the slots in the order given, and returns `(plan, calls)`: `plan` is a dict of exam to slot, or `None` if no timetable exists, and `calls` counts how many times the recursive function ran
- [ ] The clash check is a prune: an exam is never placed in a slot used by an exam it clashes with
- [ ] The search stops at the first complete timetable
- [ ] `show(plan, slots)` prints one line per slot, in the order of `slots`, listing its exams in the order of `exams`; if `plan` is `None` it prints `No timetable possible`
- [ ] A comment states the worst-case time complexity for `e` exams and `s` slots, and explains why the real number of calls is much smaller

Example script and output:

```python
exams = ["Maths", "Physics", "Chemistry", "Biology", "History", "Art"]
students = {
    "Asha": ["Maths", "Physics"],
    "Ben": ["Physics", "Chemistry"],
    "Chen": ["Maths", "Chemistry", "History"],
    "Dev": ["Biology", "History"],
    "Eva": ["Art", "Biology", "Chemistry"],
}
for slots in (["Mon AM", "Mon PM", "Tue AM"], ["Mon AM", "Mon PM"]):
    plan, calls = schedule(exams, students, slots)
    show(plan, slots)
    print("calls:", calls)
```

```
Mon AM: Maths, Biology
Mon PM: Physics, History, Art
Tue AM: Chemistry
calls: 7
No timetable possible
calls: 5
```

<details><summary>Hint 1</summary>

Two exams clash if any student takes both. For each student, loop over every pair of their exams and add each exam to the other's set. Use `dict.setdefault(exam, set())` to create the sets as you go.
</details>

<details><summary>Hint 2</summary>

The recursive function takes the index `i` of the next exam. For each slot, skip it if any clashing exam already has that slot in `plan`. Otherwise set `plan[exam] = slot`, recurse, and if that fails, `del plan[exam]` (un-choose). With only two slots no timetable exists, because Maths, Physics and Chemistry all clash with one another.
</details>

**Extensions**

- Place the exams with the most clashes first. Count the calls before and after on a bigger made-up school of 15 exams. This ordering, most constrained first, is a standard heuristic for scheduling searches.
- Add room sizes: each slot has a number of seats, and an exam cannot go in a slot that is already full.
- Return every possible timetable instead of the first one, and print how many there are.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Recursion tree drawn on paper for Exercises 3, 5 and 6
- [ ] Exam Timetable prints the example output exactly
- [ ] Wrote the backtracking template from memory and named its three steps
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 8: Sorting Algorithms](../topic-08-sorting/lesson.md)
