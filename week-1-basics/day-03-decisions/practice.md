# Day 3: Practice

## Instructions

- Type each program yourself rather than copying it. Writing the code is what builds the skill.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page gives hints, not solutions.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on, and run it with `python ex1.py`.
- In the sample runs, the text after a prompt is what the user types.

**Test every branch.** A conditional program is only verified when each `if`, `elif` and `else` branch has run at least once. Choose inputs that reach every branch, and include boundary values, such as exactly `18` in an age check, because off-by-one mistakes (`>` instead of `>=`) appear only there.

---

## Level 1: Fundamentals

### Exercise 1: Even or odd

Ask the user for a whole number. Print whether it is even or odd.

```
Number: 7
7 is odd
```

```
Number: 10
10 is even
```

<details><summary>Hint</summary>

A number is even when dividing it by 2 leaves a remainder of `0`. Which operator returns the remainder?
</details>

---

### Exercise 2: Voting eligibility

Ask the user for their age as a whole number. If it is 18 or more, print `You are eligible to vote.` Otherwise, print how many years they still have to wait.

```
Age: 15
You can vote in 3 years.
```

```
Age: 18
You are eligible to vote.
```

<details><summary>Hint</summary>

The years remaining are `18 - age`. Check that an age of exactly 18 counts as eligible.
</details>

---

### Exercise 3: The larger number

Ask the user for two whole numbers. Print the larger one. If they are equal, say so.

```
First: 7
Second: 12
The larger number is 12.
```

```
First: 42
Second: 42
Both numbers are equal.
```

<details><summary>Hint</summary>

There are three possible outcomes, so the program needs three branches: `if`, `elif` and `else`.
</details>

---

## Level 2: Application

### Exercise 4: Grade calculator

Ask the user for marks as a whole number from 0 to 100. Print the grade:

| Marks | Grade |
|---|---|
| 90 and above | A+ |
| 75 to 89 | A |
| 60 to 74 | B |
| 40 to 59 | C |
| below 40 | Fail |

If the marks are below 0 or above 100, print `Invalid marks` instead.

```
Marks: 82
Grade: A
```

```
Marks: 105
Invalid marks
```

<details><summary>Hint 1</summary>

Validate the input first: the first branch should handle marks outside 0 to 100.
</details>

<details><summary>Hint 2</summary>

Test the grades from highest to lowest. Because only the first true branch runs, each `elif` needs a single `>=` comparison.
</details>

---

### Exercise 5: Login check

Store the correct username (`riya`) and password (`chai@123`) in variables. Ask the user for both, then print:

- `Welcome back.` when both are correct
- `Incorrect password` when the username is correct but the password is not
- `User not found` when the username is wrong

The username check must ignore letter case and surrounding spaces, so `"  RIYA "` matches `"riya"`. The password must match exactly.

This exercise practises comparison and string normalisation only. Real applications never store or compare plain-text passwords; they store a salted hash of the password and compare hashes.

```
Username:   RIYA 
Password: chai@123
Welcome back.
```

```
Username: riya
Password: Chai@123
Incorrect password
```

<details><summary>Hint</summary>

Normalise the typed username with `.strip().lower()` before comparing it. Leave the password unchanged, because passwords are case-sensitive.
</details>

---

### Exercise 6: Leap year

Ask the user for a year. Print whether it is a leap year.

The Gregorian calendar rule:

- A year divisible by 4 is a leap year,
- except when it is divisible by 100: then it is not,
- except when it is also divisible by 400: then it is.

Test with `2024` (leap year), `2023` (not), `1900` (not) and `2000` (leap year).

```
Year: 1900
1900 is not a leap year
```

```
Year: 2000
2000 is a leap year
```

<details><summary>Hint 1</summary>

"Divisible by 4" means the remainder is zero: `year % 4 == 0`.
</details>

<details><summary>Hint 2</summary>

One approach is an `if`/`elif` chain that tests 400 first, then 100, then 4. Another is a single condition built with `and` and `or`. Write both and confirm that they agree on all four test years.
</details>

---

## Level 3: Challenge

### Exercise 7: Electricity bill

Ask the user for the number of units used (a whole number). Calculate the bill with these slab rates, a tiered pricing scheme used by most Indian electricity boards:

| Units | Rate |
|---|---|
| first 100 units | Rs. 3 per unit |
| next 100 units (101 to 200) | Rs. 5 per unit |
| above 200 units | Rs. 8 per unit |

Example: 250 units = 100 x 3 + 100 x 5 + 50 x 8 = Rs. 1,200.

```
Units used: 250
Bill: Rs. 1,200.00
```

Test with 80, 100, 150 and 250 units. The bills should be Rs. 240.00, Rs. 300.00, Rs. 550.00 and Rs. 1,200.00.

<details><summary>Hint 1</summary>

Each slab charges only for the units that fall inside it. For 150 units, the first 100 units cost Rs. 3 each and the remaining 50 cost Rs. 5 each.
</details>

<details><summary>Hint 2</summary>

Handle three cases: `units <= 100`, `units <= 200`, and everything above. In the higher cases the lower slabs are full, so their cost is fixed: 100 x 3 = 300 and 100 x 5 = 500. The format specifier `:,.2f` prints `1,200.00`.
</details>

---

### Exercise 8: Rock, Paper, Scissors

Ask player 1 and player 2 for their choice: `rock`, `paper` or `scissors`. Print which player wins, or `It's a tie`. If either player types anything else, print `Invalid choice`.

```
Player 1: rock
Player 2: scissors
Player 1 wins
```

<details><summary>Hint 1</summary>

Validate the input first, then check for a tie. Then write the three cases in which player 1 wins; every remaining case is a win for player 2.
</details>

<details><summary>Hint 2</summary>

To validate a choice, use the membership operator `in`: `choice in ("rock", "paper", "scissors")` returns `True` or `False`. The values in parentheses form a tuple, which Day 5 covers.
</details>

---

## Project: Movie Ticket Counter

Write `my-code/movie_tickets.py` for a cinema called CineCity.

**Base prices:**

| Category | Age | Price |
|---|---|---|
| Child | under 12 | Rs. 150 |
| Adult | 12 to 59 | Rs. 250 |
| Senior | 60 and above | Rs. 180 |

**Requirements:**

- [ ] Ask for the age, the show time (`morning` or `evening`) and the seat type (`normal` or `recliner`)
- [ ] Morning shows have a discount of Rs. 50
- [ ] Recliner seats cost Rs. 200 extra
- [ ] If the age is below 0 or above 120, print `Invalid age` and nothing else
- [ ] For anyone under 3, print `Sorry, children under 3 are not admitted.` and nothing else
- [ ] Print a receipt as in the sample run. Show the discount line only for morning shows and the recliner line only for recliner seats

**Sample run:**

```
CineCity - "Dragon Code"
Age: 65
Show (morning/evening): morning
Seat (normal/recliner): recliner
------------------------------
Base price (Senior) : Rs. 180
Morning discount    : -Rs. 50
Recliner            : +Rs. 200
------------------------------
TOTAL               : Rs. 330
Enjoy the film.
```

Test at least these ages: `-5`, `2`, `3`, `11`, `12`, `59`, `60` and `65`, with both show times and both seat types.

**Optional extension:** Accept the show time and seat type in any letter case and with surrounding spaces, so `Morning` and `  EVENING ` both work. Real input is rarely clean, so normalising it before comparison is standard practice.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with the hints
- [ ] Every branch of every exercise tested, including boundary values
- [ ] Movie ticket counter project done and tested
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 3 review" and paste your code.

Next: [Day 4: Loops](../day-04-loops/lesson.md)
