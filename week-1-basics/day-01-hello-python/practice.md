# Day 1 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …  Run with `python ex1.py`

---

## 🟢 Level 1 — Warm Up

### Exercise 1: Say hello
Print 3 lines: your name, your city, and one goal for this month.

```
Hi, I'm Arjun
I live in Bengaluru
My goal: write Python without AI help
```

<details><summary>💡 Hint</summary>

One `print()` per line.
</details>

---

### Exercise 2: Date maker
Use **one** `print()` and the `sep` option to show today's date like this:

```
18/12/2026
```

<details><summary>💡 Hint</summary>

Give `print` three things: day, month, year. Then tell it what goes *between* them.
</details>

---

### Exercise 3: Loading bar
Use `end=` so these 3 prints show on **one line**:

```
Loading...50%...100% ✅
```

<details><summary>💡 Hint</summary>

Normally `print` adds a new line at the end. `end=""` stops that.
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Cricket scorecard 🏏
Make variables for a batter: `name`, `runs`, `balls`, `fours`, `sixes`.
Print a scorecard using **f-strings**:

```
Batter : Rohit Sharma
Runs   : 87 (52 balls)
4s / 6s: 8 / 4
```

<details><summary>💡 Hint</summary>

You can put more than one `{ }` in the same f-string: `f"{runs} ({balls} balls)"`
</details>

---

### Exercise 5: Strike rate
Using the same variables, calculate and print the **strike rate** (runs ÷ balls × 100).

```
Strike rate: 167.30769230769232
```

(Don't worry about the long decimals — you'll learn to round them tomorrow.)

<details><summary>💡 Hint</summary>

In Python, `/` divides and `*` multiplies. You can do math inside `{ }` in an f-string.
</details>

---

### Exercise 6: Followers update
Start with `followers = 980`. Then, line by line:
1. 25 new people follow you
2. 3 people unfollow you
3. Your reel goes viral: followers **double**

Print the count after **each** step.

```
After new follows: 1005
After unfollows: 1002
After viral reel: 2004
```

<details><summary>💡 Hint 1</summary>

Use the pattern `followers = followers + something`.
</details>

<details><summary>💡 Hint 2</summary>

"Double" means multiply by 2.
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Swap the boxes 🔄
```python
a = "chai"
b = "coffee"
```
Swap them so `a` holds `"coffee"` and `b` holds `"chai"`.
**Rule:** don't type `"chai"` or `"coffee"` again.

```
a = coffee
b = chai
```

<details><summary>💡 Hint 1</summary>

If you do `a = b` first, the "chai" is lost forever. You need somewhere to keep it safe…
</details>

<details><summary>💡 Hint 2</summary>

Think of swapping drinks between two full glasses. You need a third, empty glass.
</details>

---

### Exercise 8: Bug hunt 🐛
This code has **4 bugs**. Fix them all. Run it after each fix and read the error message.

```python
player name = "Zara"
Level = 7
print(f"Player: {player_name}")
print("Level: {level}")
print("Ready!)
```

Expected:
```
Player: Zara
Level: 7
Ready!
```

<details><summary>💡 Hint</summary>

Look at: a name with a space, a capital letter, a missing letter before a quote, and a missing quote.
</details>

---

## 🛠️ Mini Build: Your Profile Card 🪪

Make `my-code/profile_card.py` that prints a cool profile card **about you**.

**Must have:**
- [ ] At least 6 variables (name, city, age, hobby, favourite food, goal…)
- [ ] A top and bottom border using `"=" * number`
- [ ] Every line uses an f-string
- [ ] One line with math (like "Age in months: 288")
- [ ] At least one comment explaining a choice

**Example run:**
```
==================================
        🪪  PROFILE CARD
==================================
👤 Name      : Arjun Mehta
📍 City      : Bengaluru
🎂 Age       : 24  (288 months!)
🎯 Goal      : AI Engineer by 2027
🍕 Fav food  : Biryani
🐍 Day       : 1 of 30
==================================
```

**⭐ Bonus:** Change just ONE variable (like `name`) and run again. The whole card updates. *That's* why variables are powerful.

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done (or tried for 20 min + hints)
- [ ] Profile card built
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub (`git add .` → `git commit -m "Day 1 done"` → `git push`)

**Want feedback?** Tell Claude `Day 1 review` and paste your code.

➡️ **Tomorrow:** [Day 2 — Numbers, Text & Input](../day-02-numbers-text-input/lesson.md)
