# Day 1: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 1 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: Three lines of output

Print three lines: your name, your city, and one goal for this month.

Expected output (with your own details):

```
My name is Arjun
I live in Bengaluru
My goal: write Python without AI assistance
```

<details><summary>Hint</summary>

Use one `print()` call per line.
</details>

---

### Exercise 2: Date formatter

Use a **single** `print()` call and the `sep` keyword argument to display today's date in this format:

```
18/12/2026
```

<details><summary>Hint</summary>

Pass three arguments (day, month, year) and set the separator that goes between them.
</details>

---

### Exercise 3: Progress line

Use three `print()` calls and the `end` keyword argument so that all output appears on one line:

```
Loading...50%...100% complete
```

<details><summary>Hint</summary>

By default, `end` is a newline. Replace it so the next call continues on the same line.
</details>

---

## Level 2: Application

### Exercise 4: Batting scorecard

Create variables for a batter: `name`, `runs`, `balls`, `fours` and `sixes`. Print a scorecard using f-strings:

```
Batter : Rohit Sharma
Runs   : 87 (52 balls)
4s / 6s: 8 / 4
```

<details><summary>Hint</summary>

An f-string can contain more than one replacement field: `f"{runs} ({balls} balls)"`.
</details>

---

### Exercise 5: Strike rate

Using the same variables, calculate and print the strike rate (runs divided by balls, multiplied by 100).

```
Strike rate: 167.30769230769232
```

The long decimal is expected. You will learn to round it on Day 2.

<details><summary>Hint</summary>

`/` is the division operator and `*` is the multiplication operator. An expression can be placed directly inside `{ }` in an f-string.
</details>

---

### Exercise 6: Follower count updates

Start with `followers = 980`. Then apply these changes in order, printing the value after each one:

1. 25 new followers
2. 3 people unfollow
3. The account's followers double

```
After new follows: 1005
After unfollows: 1002
After doubling: 2004
```

<details><summary>Hint 1</summary>

Use reassignment: `followers = followers + something`.
</details>

<details><summary>Hint 2</summary>

"Double" means multiply by 2.
</details>

---

## Level 3: Challenge

### Exercise 7: Swap two variables

```python
a = "tea"
b = "coffee"
```

Swap the values so that `a` refers to `"coffee"` and `b` refers to `"tea"`.
Constraint: do not write the literals `"tea"` or `"coffee"` again.

```
a = coffee
b = tea
```

<details><summary>Hint 1</summary>

If you write `a = b` first, the original value of `a` is lost. You need to keep it somewhere before overwriting it.
</details>

<details><summary>Hint 2</summary>

Use a third, temporary variable.
</details>

---

### Exercise 8: Fix the errors

The code below contains **four** errors. Fix them one at a time, running the script after each fix and reading the error message. One of the four produces no error message at all, only wrong output.

```python
player name = "Zara"
Level = 7
print(f"Player: {player_name}")
print("Level: {level}")
print("Ready)
```

Expected output:

```
Player: Zara
Level: 7
Ready
```

<details><summary>Hint</summary>

Look for: an identifier containing a space, an identifier with the wrong case, a missing `f` prefix, and a missing closing quote.
</details>

---

## Project: Profile Card

Create `my-code/profile_card.py`, which prints a formatted profile card about you.

**Requirements**

- [ ] At least six variables (for example: name, city, age, hobby, favourite food, goal)
- [ ] A top and bottom border created with string repetition (`"=" * 34`)
- [ ] Every content line uses an f-string
- [ ] At least one line contains a calculation (for example, age in months)
- [ ] At least one comment that explains a decision

**Sample run**

```
==================================
           PROFILE CARD
==================================
Name      : Arjun Mehta
City      : Bengaluru
Age       : 24 (288 months)
Goal      : AI Engineer by 2027
Food      : Biryani
Progress  : Day 1 of 30
==================================
```

**Extension:** Change the value of a single variable, such as `name`, and run the script again. Every line that uses that variable updates automatically. This is the main benefit of storing values in variables instead of writing them directly into the output.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Profile card project completed
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Day 2: Numbers, Text and Input](../day-02-numbers-text-input/lesson.md)
