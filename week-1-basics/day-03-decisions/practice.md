# Day 3 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

**🧪 Test every branch!** A program with `if/elif/else` isn't tested until you've run it with inputs that hit *every* path.

---

## 🟢 Level 1 — Warm Up

### Exercise 1: Even or odd 🎲
Ask for a number. Print whether it's even or odd.

```
Number: 7
7 is odd
```

<details><summary>💡 Hint</summary>

An even number has remainder `0` when divided by 2. Which operator gives the remainder?
</details>

---

### Exercise 2: Can I vote? 🗳️
Ask for age. If 18 or more → "You can vote ✅", else → "Wait X more years ⏳" (show the actual number).

```
Age: 15
Wait 3 more years ⏳
```

<details><summary>💡 Hint</summary>

The years left = 18 − age.
</details>

---

### Exercise 3: Bigger number
Ask for two numbers. Print the bigger one. If they're equal, say so.

```
First: 42
Second: 42
Both are equal 🤝
```

<details><summary>💡 Hint</summary>

You need 3 branches: `if`, `elif`, `else`.
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Grade calculator 📝
Ask for marks (0–100). Print the grade:

| Marks | Grade |
|---|---|
| 90+ | A+ 🏆 |
| 75–89 | A |
| 60–74 | B |
| 40–59 | C |
| below 40 | Fail ❌ |

Also: if marks are below 0 or above 100, print "Invalid marks 🤨" **instead**.

<details><summary>💡 Hint 1</summary>

Check the invalid case **first**.
</details>

<details><summary>💡 Hint 2</summary>

Go from the top grade down. Because `elif` stops at the first match, you only need `>=` in each check — not both ends of the range.
</details>

---

### Exercise 5: Login system 🔐
Store a correct username and password in variables. Ask the user for both.
- Both right → "Welcome back! 🎉"
- Username right, password wrong → "Wrong password"
- Username wrong → "User not found"

The username should work **no matter the case or extra spaces** (`"  RIYA "` = `"riya"`). The password must match **exactly**.

<details><summary>💡 Hint</summary>

Clean the typed username with `.strip().lower()` before comparing. Don't clean the password — passwords are case-sensitive in real life.
</details>

---

### Exercise 6: Leap year 📆
Ask for a year. Print if it's a leap year.

**The real rule:**
- divisible by 4 → leap year…
- …**except** if divisible by 100 → not leap…
- …**except** if divisible by 400 → leap after all!

Test with: `2024` (leap), `2023` (not), `1900` (not), `2000` (leap)

<details><summary>💡 Hint 1</summary>

"Divisible by 4" means `year % 4 == 0`.
</details>

<details><summary>💡 Hint 2</summary>

One way: check 400 first, then 100, then 4. Another way: one line using `and` / `or`. Try both!
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Electricity bill ⚡
Ask for units used. Calculate the bill using slabs (like real Indian electricity boards):

| Units | Rate |
|---|---|
| first 100 units | ₹3 per unit |
| next 100 (101–200) | ₹5 per unit |
| above 200 | ₹8 per unit |

Example: 250 units = 100×3 + 100×5 + 50×8 = **₹1,200**

```
Units used: 250
Bill: ₹1,200.00
```

Test with: 80, 100, 150, 250.

<details><summary>💡 Hint 1</summary>

Each slab only charges for the units *inside that slab*. For 150 units: 100 at ₹3, then 50 at ₹5.
</details>

<details><summary>💡 Hint 2</summary>

Handle 3 cases: `units <= 100`, `units <= 200`, and more. For the bigger cases, the lower slabs are always full (100×3 = 300, 100×5 = 500).
</details>

---

### Exercise 8: Rock, Paper, Scissors ✊✋✌️
Ask player 1 and player 2 for their choice (`rock`, `paper`, `scissors`). Print who wins or if it's a tie.
If anyone types something else → "Invalid choice".

<details><summary>💡 Hint 1</summary>

Handle the tie first. Then list the 3 ways player 1 can win. Everything else = player 2 wins.
</details>

<details><summary>💡 Hint 2</summary>

To check if a choice is valid: `choice in ("rock", "paper", "scissors")` gives True/False. (You'll learn the round brackets — tuples — on Day 5.)
</details>

---

## 🛠️ Mini Build: Movie Ticket Counter 🎬

Build `my-code/movie_tickets.py` for a cinema.

**Prices:**
| Who | Price |
|---|---|
| Kids (under 12) | ₹150 |
| Adults (12–59) | ₹250 |
| Seniors (60+) | ₹180 |

**Rules:**
- [ ] Ask for age, show time (`morning` / `evening`), and seat (`normal` / `recliner`)
- [ ] Morning shows: ₹50 off
- [ ] Recliner seat: + ₹200
- [ ] If the age is below 0 or above 120 → "Invalid age" and nothing else
- [ ] Movie is rated **A** (adults only): anyone under 18 → "Sorry, this movie is 18+ 🔞"
- [ ] Print a ticket receipt

**Example run:**
```
🎬 CineCity — "Dragon Code" (A)
Age: 65
Show (morning/evening): morning
Seat (normal/recliner): recliner
------------------------------
Base price (Senior) : ₹180
Morning discount    : -₹50
Recliner            : +₹200
------------------------------
TOTAL               : ₹330
🍿 Enjoy the movie!
```

**⭐ Bonus:** If the user types `Morning` or `  EVENING ` it should still work.

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done — and **every branch tested**
- [ ] Movie ticket counter built
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub

**Want feedback?** Tell Claude `Day 3 review` and paste your code.

➡️ **Tomorrow:** [Day 4 — Loops](../day-04-loops/lesson.md)
