# Day 5: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before opening a hint.
- There are hints, not full solutions.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: Indexing and slicing

```python
foods = ["biryani", "dosa", "momos", "pav bhaji", "chole bhature", "pizza"]
```

Print, each on its own line: the first food, the last food, the third food, the first three foods, the last two foods, and the whole list reversed.

Expected output:

```
biryani
pizza
momos
['biryani', 'dosa', 'momos']
['chole bhature', 'pizza']
['pizza', 'chole bhature', 'pav bhaji', 'momos', 'dosa', 'biryani']
```

<details><summary>Hint</summary>

Counting starts at 0, so the third food is at index `2`. The last element is at index `-1`. The slices you need look like `[:3]`, `[-2:]` and `[::-1]`.

</details>

---

### Exercise 2: Class marks

```python
marks = [78, 92, 45, 88, 67, 95, 52]
```

Print the highest mark, the lowest mark, the total, the average (2 decimal places), and the marks sorted from highest to lowest.

Expected output:

```
Highest: 95
Lowest : 45
Total  : 517
Average: 73.86
Sorted : [95, 92, 88, 78, 67, 52, 45]
```

<details><summary>Hint</summary>

`max()`, `min()`, `sum()` and `len()` do most of the work. For the sorted list, use `sorted()` with `reverse=True`, so the original list stays the same. Use the `.2f` format from Day 2 for the decimal places.

</details>

---

### Exercise 3: Word analysis

Ask the user for a sentence with the prompt `Sentence: `. Print the number of words, the longest word, and the words in alphabetical order.

Sample run:

```
Sentence: python makes ai engineering fun
Words: 5
Longest: engineering
Sorted: ['ai', 'engineering', 'fun', 'makes', 'python']
```

<details><summary>Hint 1</summary>

`split()` turns the sentence into a list of words.

</details>

<details><summary>Hint 2</summary>

For the longest word, loop over the words and keep a variable with the longest word so far. Replace it whenever you find a longer one. Write this loop yourself before trying the shortcut `max(words, key=len)`.

</details>

---

## Level 2: Application

### Exercise 4: Price filter

```python
prices = [1299, 499, 2999, 199, 849, 3499, 999]
```

Ask the user for a budget with the prompt `Budget: `. Print the list of prices below the budget, how many there are, and the cheapest one.

Sample run:

```
Budget: 1000
Under Rs. 1000: [499, 199, 849, 999]
Found: 4 items
Cheapest: Rs. 199
```

If no price is below the budget, print `No items within your budget.`

<details><summary>Hint</summary>

Use the filter pattern: start with an empty list, loop over the prices, and `append()` only the ones below the budget. An empty list counts as false (like the empty string on Day 3), so `if not matches:` is `True` when nothing matched. Check this before calling `min()`, because `min()` on an empty list raises a `ValueError`.

</details>

---

### Exercise 5: Remove duplicates

```python
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
```

Build a new list that has each email address once, in the order they first appear. Print it.

Expected output:

```
['a@x.com', 'b@x.com', 'c@x.com']
```

<details><summary>Hint</summary>

Loop over the emails. Before appending an address to the new list, check with `not in` that it is not already there.

</details>

---

### Exercise 6: Top scorers

```python
players = [("Aman", 340), ("Zoya", 512), ("Kabir", 289), ("Ira", 498), ("Dev", 401)]
```

Print the three highest scorers, highest first, in this format:

```
1. Zoya  - 512
2. Ira   - 498
3. Dev   - 401
```

<details><summary>Hint 1</summary>

Look at how the IPL leaderboard example in the lesson sorts a list of tuples by the second element with `key=`.

</details>

<details><summary>Hint 2</summary>

After sorting, take the first three with a slice. Use `enumerate(..., start=1)` for the rank, and unpack each tuple into a name and a score. `{name:<5}` pads the name to 5 spaces so the dashes line up.

</details>

---

## Level 3: Challenge

### Exercise 7: Palindrome checker

Ask the user for text with the prompt `Text: `. Print `Palindrome` if it reads the same forwards and backwards (ignoring spaces and capital letters), otherwise `Not a palindrome`.

Sample runs:

```
Text: Never odd or even
Palindrome
```

```
Text: Python
Not a palindrome
```

Also test with `racecar` (palindrome) and `Taco cat` (palindrome).

<details><summary>Hint 1</summary>

First clean the text: make it lowercase and remove the spaces with `replace(" ", "")`.

</details>

<details><summary>Hint 2</summary>

Then compare the cleaned text with its reverse (`[::-1]`).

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

Print:

1. the sum of each row, as a list
2. the largest number in the grid
3. the number in the centre
4. the diagonal from top-left to bottom-right, as a list

Expected output:

```
Row sums: [12, 18, 15]
Largest: 9
Centre: 2
Diagonal: [3, 2, 5]
```

<details><summary>Hint 1</summary>

Each row is a list, so `sum(row)` and `max(row)` work inside a loop over the grid. Collect the row sums with an empty list and `append()`.

</details>

<details><summary>Hint 2</summary>

The diagonal elements are `grid[0][0]`, `grid[1][1]` and `grid[2][2]`: the row and column numbers are the same. Which `range()` gives you those numbers?

</details>

A grid of numbers like this is called a **matrix**. Machine learning models store their numbers in very large matrices. On Day 18, the NumPy library makes this kind of work shorter and faster.

---

## Project: Shopping List Manager

Create `my-code/shopping_list.py`. It shows a menu, asks for a choice, and keeps running until the user picks Quit.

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
- [ ] Item names are cleaned before use: `"  MILK "` becomes `"milk"`
- [ ] **Add:** refuses empty input and items already in the list (`milk is already in your list.`)
- [ ] **Remove:** if the item is missing, prints `eggs is not in your list.` instead of crashing
- [ ] **Show:** prints a numbered list (`1. milk`), or `Your list is empty.`
- [ ] **Sort** and **Clear** change the list and print a short confirmation
- [ ] Any other choice prints `Please choose 1 to 6.`
- [ ] **Quit:** prints how many items are in the list, then stops

**Sample run** (the menu is printed before each `Choose:`; it is left out here to save space):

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

**Optional extension:** let the user add several items at once, separated by commas, such as `milk, eggs, bread`. Use `split(",")`, then clean each piece before adding it.

---

## Completion Checklist

- [ ] All 8 exercises completed, or tried for 20 minutes with hints
- [ ] Shopping list manager built and tested with bad input (empty text, duplicates, missing items, wrong menu numbers)
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) the message `Day 5 review` followed by your code.

Next: [Day 6: Dictionaries and Sets](../day-06-dicts-sets/lesson.md)
