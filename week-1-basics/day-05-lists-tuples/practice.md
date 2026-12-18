# Day 5: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- No full solutions are provided. The hints point you in the right direction; the code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: Indexing and slicing

```python
foods = ["biryani", "dosa", "momos", "pav bhaji", "chole bhature", "pizza"]
```

Print each of the following on its own line: the first food, the last food, the third food, the first three foods, the last two foods, and the whole list in reverse order.

```
biryani
pizza
momos
['biryani', 'dosa', 'momos']
['chole bhature', 'pizza']
['pizza', 'chole bhature', 'pav bhaji', 'momos', 'dosa', 'biryani']
```

<details><summary>Hint</summary>

With zero-based indexing, the third food is at index `2`. The last element has index `-1`. The slices you need have the forms `[:3]`, `[-2:]` and `[::-1]`.

</details>

---

### Exercise 2: Class marks

```python
marks = [78, 92, 45, 88, 67, 95, 52]
```

Print the highest mark, the lowest mark, the total, the average rounded to 2 decimal places, and the marks sorted from highest to lowest.

```
Highest: 95
Lowest : 45
Total  : 517
Average: 73.86
Sorted : [95, 92, 88, 78, 67, 52, 45]
```

<details><summary>Hint</summary>

The built-in functions `max()`, `min()`, `sum()` and `len()` do most of the work. For the sorted list, use `sorted()` with the `reverse=True` keyword argument, so the original list is not modified. The `.2f` format specifier from Day 2 controls the decimal places.

</details>

---

### Exercise 3: Word analysis

Ask the user for a sentence. Print the number of words, the longest word, and the words in alphabetical order.

```
Sentence: python makes ai engineering fun
Words: 5
Longest: engineering
Sorted: ['ai', 'engineering', 'fun', 'makes', 'python']
```

<details><summary>Hint 1</summary>

The string method `split()` converts the sentence into a list of words.

</details>

<details><summary>Hint 2</summary>

For the longest word, iterate over the words and keep a variable that holds the longest word seen so far. Replace it whenever you find a longer one. This is a variation of the accumulator pattern. (Python also allows `max(words, key=len)`, using a key function, but write the loop version first.)

</details>

---

## Level 2: Application

### Exercise 4: Price filter

```python
prices = [1299, 499, 2999, 199, 849, 3499, 999]
```

Ask the user for a maximum budget. Print every price below the budget, the number of matching prices, and the cheapest one.

```
Budget: 1000
Under Rs. 1000: [499, 199, 849, 999]
Found: 4 items
Cheapest: Rs. 199
```

If no price is below the budget, print `No items within your budget.`

<details><summary>Hint</summary>

Use the filter pattern: start with an empty list, iterate over the prices, and `append()` only the prices that meet the condition. Then test whether the new list is empty. Like the empty string (Day 3), an empty list `[]` is falsy, so `if not matches:` is `True` when the list is empty. Note that `min()` on an empty list raises a `ValueError`, so check for an empty list before calling it.

</details>

---

### Exercise 5: Remove duplicates

```python
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
```

Create a new list that contains each email address only once, in the order of first appearance.

```
['a@x.com', 'b@x.com', 'c@x.com']
```

<details><summary>Hint</summary>

Iterate over the emails. Before appending an address to the new list, use the `not in` operator to check that it is not already there.

</details>

---

### Exercise 6: Top scorers

```python
players = [("Aman", 340), ("Zoya", 512), ("Kabir", 289), ("Ira", 498), ("Dev", 401)]
```

Print the three highest-scoring players, highest first, in this format:

```
1. Zoya  - 512
2. Ira   - 498
3. Dev   - 401
```

<details><summary>Hint 1</summary>

Review how the IPL leaderboard example in the lesson sorted a list of tuples by the second element, using a key function.

</details>

<details><summary>Hint 2</summary>

After sorting, take the first three elements with a slice. Use `enumerate(..., start=1)` for the rank, and unpack each tuple into a name and a score. A left-aligned width specifier such as `{name:<5}` lines up the dashes.

</details>

---

## Level 3: Challenge

### Exercise 7: Palindrome checker

Ask the user for a word or sentence. Report whether it reads the same forwards and backwards, ignoring spaces and letter case.

```
Text: Never odd or even
Palindrome
```

```
Text: Python
Not a palindrome
```

Test your program with these inputs: `racecar` (palindrome), `Python` (not a palindrome), `Taco cat` (palindrome).

<details><summary>Hint 1</summary>

First normalise the text: convert it to lowercase and remove the spaces with `replace(" ", "")`.

</details>

<details><summary>Hint 2</summary>

Then compare the normalised text with its reversed slice (`[::-1]`).

</details>

---

### Exercise 8: Working with a grid

```python
grid = [
    [3, 8, 1],
    [9, 2, 7],
    [4, 6, 5],
]
```

Print: (1) the sum of each row, as a list, (2) the largest number in the whole grid, (3) the number in the centre, and (4) the main diagonal, from top-left to bottom-right, as a list.

```
Row sums: [12, 18, 15]
Largest: 9
Centre: 2
Diagonal: [3, 2, 5]
```

<details><summary>Hint 1</summary>

Each row is itself a list, so `sum(row)` and `max(row)` work inside a loop over the grid. Use the filter pattern's structure (an empty list and `append()`) to collect the row sums.

</details>

<details><summary>Hint 2</summary>

The diagonal elements are `grid[0][0]`, `grid[1][1]` and `grid[2][2]`. The row index and the column index are equal. Which `range()` gives you that index?

</details>

Note: a rectangular grid of numbers is called a **matrix**. Machine learning models store their parameters in very large matrices of numbers. On Day 18, the NumPy library will make operations like these much shorter and faster.

---

## Project: Shopping List Manager

Create `my-code/shopping_list.py`: a menu-driven program that keeps running until the user chooses to quit.

**Menu:**

```
SHOPPING LIST
1. Add item
2. Remove item
3. Show list
4. Sort list A-Z
5. Clear list
6. Quit
```

**Requirements:**

- [ ] Uses a `while True` loop and a list
- [ ] **Add:** rejects empty input and duplicates (`milk is already in your list.`)
- [ ] **Remove:** if the item is not in the list, prints a clear message instead of raising a `ValueError`
- [ ] **Show:** prints a numbered list (`1. milk`), or `Your list is empty.`
- [ ] Item names are normalised before they are stored: `"  MILK "` becomes `"milk"`
- [ ] **Quit:** prints the number of items in the final list

**Sample run:**

```
Choose: 1
Item to add: Milk
Added milk.
Choose: 1
Item to add:   milk
milk is already in your list.
Choose: 3
1. milk
Choose: 2
Item to remove: eggs
eggs is not in your list.
Choose: 6
Goodbye. You have 1 item(s) to buy.
```

**Optional extension:** allow the user to add several items at once, separated by commas, such as `milk, eggs, bread`. Use `split(",")`, then normalise each piece before adding it.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes with hints
- [ ] Shopping list manager built and tested with invalid input (empty text, duplicates, missing items, wrong menu numbers)
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) the message `Day 5 review` followed by your code.

Next: [Day 6: Dictionaries and Sets](../day-06-dicts-sets/lesson.md)
