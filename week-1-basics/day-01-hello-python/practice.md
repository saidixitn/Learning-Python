# Day 1: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before you open a hint.
- There are hints, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 1 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: Three lines of output

Print three lines: your name, your city, and one goal for this month. Use one `print()` for each line.

Expected output (with your own details):

```
My name is Arjun
I live in Bengaluru
My goal: write Python without AI assistance
```

<details><summary>Hint</summary>

Each line of output needs its own `print("...")`.
</details>

---

### Exercise 2: Date formatter

Use **one** `print()` call and the `sep` keyword argument to show a date in this format. Pass the day, month and year as three separate values.

```
18/12/2026
```

<details><summary>Hint</summary>

`print("18", "12", "2026", ...)` - now set `sep` to the text that goes between the values.
</details>

---

### Exercise 3: Progress line

Use three `print()` calls and the `end` keyword argument so that all the output is on one line:

```
Loading...50%...100% complete
```

<details><summary>Hint</summary>

By default, `end` is a new line. Change it in the first two calls so the next call continues on the same line.
</details>

---

## Level 2: Application

### Exercise 4: Batting scorecard

Create five variables for a cricket batter: `name`, `runs`, `balls`, `fours` and `sixes`. Use the values below. Print this scorecard with f-strings:

```
Batter : Rohit Sharma
Runs   : 87 (52 balls)
4s / 6s: 8 / 4
```

<details><summary>Hint</summary>

One f-string can hold more than one `{ }`: `f"{runs} ({balls} balls)"`.
</details>

---

### Exercise 5: Strike rate

Using the same variables, work out and print the strike rate: runs divided by balls, times 100.

```
Strike rate: 167.30769230769232
```

The long decimal is expected. You will learn to round numbers on Day 2.

<details><summary>Hint</summary>

`/` divides and `*` multiplies. You can put the calculation straight inside `{ }` in an f-string.
</details>

---

### Exercise 6: Follower count updates

Start with `followers = 980`. Make these changes in order, and print the value after each one:

1. 25 new followers
2. 3 people unfollow
3. The number of followers doubles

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

Swap the values so that `a` holds `"coffee"` and `b` holds `"tea"`. Then print both with f-strings.
Rule: do not type `"tea"` or `"coffee"` again.

```
a = coffee
b = tea
```

<details><summary>Hint 1</summary>

If you write `a = b` first, the old value of `a` is lost. Save it somewhere before you replace it.
</details>

<details><summary>Hint 2</summary>

Use a third variable, for example `old_a`, to hold one value for a moment.
</details>

---

### Exercise 8: Fix the errors

The code below has **four** mistakes. Fix them one at a time. Run the script after each fix and read the error message. One mistake gives no error message, only wrong output.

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

Look for: a name with a space in it, a name with the wrong capital letter, a missing `f`, and a missing closing quote.
</details>

---

## Project: Profile Card

Create `my-code/profile_card.py`. It prints a neat profile card about you.

**Requirements**

- [ ] At least six variables (for example: name, city, age, hobby, favourite food, goal)
- [ ] A top and bottom border made with string repetition (`"=" * 34`)
- [ ] Every content line uses an f-string
- [ ] At least one line contains a calculation (for example, age in months)
- [ ] At least one comment that explains why you did something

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

**Extension:** Change one variable, such as `name`, and run the script again. Every line that uses it changes too. This is why we store values in variables instead of typing them into the output.

---

## Completion Checklist

- [ ] All 8 exercises done (or tried for 20 minutes with hints)
- [ ] Profile card project done
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Day 2: Numbers, Text and Input](../day-02-numbers-text-input/lesson.md)
