# Day 5 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

---

## 🟢 Level 1 — Warm Up

### Exercise 1: Index explorer 🔎
```python
foods = ["biryani", "dosa", "momos", "pav bhaji", "chole bhature", "pizza"]
```
Print (one per line): the first food, the last food, the 3rd food, the first 3 foods, the last 2 foods, and the whole list **reversed**.

<details><summary>💡 Hint</summary>

The 3rd food is at index **2**. Slices: `[:3]`, `[-2:]`, `[::-1]`.
</details>

---

### Exercise 2: Class marks 📊
```python
marks = [78, 92, 45, 88, 67, 95, 52]
```
Print the highest, lowest, total, average (2 decimals), and the marks sorted from high to low.

```
Highest: 95
Lowest : 45
Total  : 517
Average: 73.86
Sorted : [95, 92, 88, 78, 67, 52, 45]
```

<details><summary>💡 Hint</summary>

`max`, `min`, `sum`, `len` — and `sorted(..., reverse=True)`.
</details>

---

### Exercise 3: Word counter ✍️
Ask the user for a sentence. Print the number of words, the longest word, and the words in alphabetical order.

```
Sentence: python makes ai engineering fun
Words: 5
Longest: engineering
Sorted: ['ai', 'engineering', 'fun', 'makes', 'python']
```

<details><summary>💡 Hint 1</summary>

`.split()` turns the sentence into a list of words.
</details>

<details><summary>💡 Hint 2</summary>

For the longest word: loop through the words and keep track of the longest one you've seen so far. (Or look up `max(..., key=len)` — but try the loop way first!)
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Price filter 🛒
```python
prices = [1299, 499, 2999, 199, 849, 3499, 999]
```
Ask the user for a max budget. Print every price under the budget, how many there are, and the cheapest.

```
Budget: 1000
Under ₹1000: [499, 199, 849, 999]
Found: 4 items
Cheapest: ₹199
```

If nothing is under budget → "😢 Nothing in your budget".

<details><summary>💡 Hint</summary>

The "filter pattern": make an empty list, loop, `append` only the ones that pass. Then check if the new list is empty — remember, an empty list is **falsy**!
</details>

---

### Exercise 5: Remove duplicates 🧹
```python
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
```
Make a new list with each email only **once**, keeping the original order.

```
['a@x.com', 'b@x.com', 'c@x.com']
```

<details><summary>💡 Hint</summary>

Loop through the emails. Before adding one to the new list, check if it's `not in` the new list already.
</details>

---

### Exercise 6: Top scorers 🏅
```python
players = [("Aman", 340), ("Zoya", 512), ("Kabir", 289), ("Ira", 498), ("Dev", 401)]
```
Print the top 3 players like this (highest first):

```
1. Zoya  - 512
2. Ira   - 498
3. Dev   - 401
```

<details><summary>💡 Hint 1</summary>

Look at how the IPL leaderboard example sorted tuples by the 2nd item.
</details>

<details><summary>💡 Hint 2</summary>

After sorting, take only the first 3 with a slice. Use `enumerate(..., start=1)` for the numbers and unpacking for name and score.
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Palindrome checker 🔄
Ask for a word or sentence. Check if it reads the same backwards — **ignoring spaces and capital letters**.

```
Text: Never odd or even
✅ Palindrome!
```

Test: `racecar` ✅, `Python` ❌, `Taco cat` ✅

<details><summary>💡 Hint 1</summary>

First clean it: make it lowercase and remove the spaces (`.replace(" ", "")`).
</details>

<details><summary>💡 Hint 2</summary>

Then compare the cleaned text with the cleaned text reversed (`[::-1]`).
</details>

---

### Exercise 8: Matrix madness 🧮
```python
grid = [
    [3, 8, 1],
    [9, 2, 7],
    [4, 6, 5],
]
```
Print: (1) the sum of each row, (2) the biggest number in the whole grid, (3) the middle number, (4) the diagonal from top-left to bottom-right.

```
Row sums: [12, 18, 15]
Biggest: 9
Middle: 2
Diagonal: [3, 2, 5]
```

<details><summary>💡 Hint 1</summary>

Each row is a list itself — so `sum(row)` works inside a loop.
</details>

<details><summary>💡 Hint 2</summary>

The diagonal items are `grid[0][0]`, `grid[1][1]`, `grid[2][2]`. Can a loop with `range(3)` give you that `i`?
</details>

> 🤖 Fun fact: grids of numbers like this are called **matrices**. AI models are basically giant matrices — millions of numbers. On Day 18, NumPy will make this super easy.

---

## 🛠️ Mini Build: Shopping List App 🛒

Build `my-code/shopping_list.py`. A menu app that keeps running until the user quits.

**Menu:**
```
🛒 SHOPPING LIST
1. Add item
2. Remove item
3. Show list
4. Sort list A–Z
5. Clear list
6. Quit
```

**Must have:**
- [ ] Uses a `while True` loop and a list
- [ ] **Add:** no empty items, and no duplicates ("milk is already in your list")
- [ ] **Remove:** if the item isn't there → friendly message (no crash!)
- [ ] **Show:** numbered list (`1. milk`), or "Your list is empty 🫙"
- [ ] Items are saved neatly: `"  MILK "` becomes `"milk"`
- [ ] **Quit:** prints how many items are in the final list

**Example run:**
```
Choose: 1
Item to add: Milk
✅ Added milk
Choose: 1
Item to add:   milk
⚠️ milk is already in your list
Choose: 3
1. milk
Choose: 2
Item to remove: eggs
❌ eggs isn't in your list
Choose: 6
👋 Bye! You have 1 item(s) to buy.
```

**⭐ Bonus:** Let the user add **many items at once** with commas: `milk, eggs, bread`.
*(Hint: `.split(",")` and then clean each piece.)*

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done (or tried for 20 min + hints)
- [ ] Shopping list app built — and you tried to break it with silly input
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub

**Want feedback?** Tell Claude `Day 5 review` and paste your code.

➡️ **Tomorrow:** [Day 6 — Dictionaries & Sets](../day-06-dicts-sets/lesson.md)
