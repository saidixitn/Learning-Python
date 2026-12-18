# Day 3: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before you open a hint.
- No full solutions are provided. The hints point you in the right direction; the code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- In the sample runs, the text after a prompt is what the user types.

**Test every branch.** A program with `if`, `elif` and `else` is not tested until you have run it with inputs that reach every branch. For each exercise, choose test inputs for each branch, including the boundary values (for example, exactly `18` in an age check).

---

## Level 1: Fundamentals

### Exercise 1: Even or odd

Ask the user for a whole number. Display whether it is even or odd.

```
Number: 7
7 is odd
```

<details><summary>Hint</summary>

An even number leaves a remainder of `0` when it is divided by 2. Which arithmetic operator returns the remainder?
</details>

---

### Exercise 2: Voting eligibility

Ask the user for their age. If the age is 18 or more, display `You are eligible to vote.` Otherwise, display how many more years they must wait, with the actual number.

```
Age: 15
You can vote in 3 years.
```

<details><summary>Hint</summary>

The number of years remaining is `18 - age`. Make sure an age of exactly 18 counts as eligible.
</details>

---

### Exercise 3: The larger number

Ask the user for two numbers. Display the larger one. If the two numbers are equal, say so.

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

There are three possible outcomes, so you need three branches: `if`, `elif` and `else`.
</details>

---

## Level 2: Application

### Exercise 4: Grade calculator

Ask the user for marks between 0 and 100. Display the grade:

| Marks | Grade |
|---|---|
| 90 and above | A+ |
| 75 to 89 | A |
| 60 to 74 | B |
| 40 to 59 | C |
| below 40 | Fail |

If the marks are below 0 or above 100, display `Invalid marks` instead of a grade.

```
Marks: 82
Grade: A
```

<details><summary>Hint 1</summary>

Check for invalid marks in the first branch.
</details>

<details><summary>Hint 2</summary>

Test the grades from the highest to the lowest. Because only the first true branch runs, each `elif` needs only a `>=` comparison, not both ends of the range.
</details>

---

### Exercise 5: Login check

Store the correct username and password in variables. Ask the user for both, then display:

- `Welcome back.` when both are correct
- `Incorrect password` when the username is correct but the password is not
- `User not found` when the username is incorrect

The username check must ignore letter case and extra spaces, so `"  RIYA "` matches `"riya"`. The password must match exactly.

```
Username:   RIYA 
Password: chai@123
Welcome back.
```

<details><summary>Hint</summary>

Normalise the typed username with `.strip().lower()` before comparing it. Do not normalise the password: passwords are case-sensitive in real systems.
</details>

---

### Exercise 6: Leap year

Ask the user for a year. Display whether it is a leap year.

The full rule:

- A year divisible by 4 is a leap year,
- except when it is divisible by 100, then it is not a leap year,
- except when it is also divisible by 400, then it is a leap year.

Test with: `2024` (leap year), `2023` (not a leap year), `1900` (not a leap year), `2000` (leap year).

```
Year: 1900
1900 is not a leap year
```

<details><summary>Hint 1</summary>

"Divisible by 4" means the remainder is zero: `year % 4 == 0`.
</details>

<details><summary>Hint 2</summary>

There are two approaches. One uses an `if`/`elif` chain that tests 400 first, then 100, then 4. The other uses a single condition that combines `and` and `or`. Write both versions and check that they agree on all four test years.
</details>

---

## Level 3: Challenge

### Exercise 7: Electricity bill

Ask the user for the number of units consumed. Calculate the bill using slab rates, as Indian electricity boards do:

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

Test with 80, 100, 150 and 250 units. The expected bills are Rs. 240.00, Rs. 300.00, Rs. 550.00 and Rs. 1,200.00.

<details><summary>Hint 1</summary>

Each slab charges only for the units that fall inside it. For 150 units: the first 100 units at Rs. 3, then the remaining 50 units at Rs. 5.
</details>

<details><summary>Hint 2</summary>

Handle three cases: `units <= 100`, `units <= 200`, and everything above. In the higher cases, the lower slabs are always full, so their cost is fixed: 100 x 3 = 300 and 100 x 5 = 500.
</details>

---

### Exercise 8: Rock, Paper, Scissors

Ask player 1 and player 2 for their choice: `rock`, `paper` or `scissors`. Display which player wins, or that the game is a tie. If either player types anything else, display `Invalid choice`.

```
Player 1: rock
Player 2: scissors
Player 1 wins
```

<details><summary>Hint 1</summary>

Check for invalid input first, then for a tie. After that, write the three combinations in which player 1 wins. In every remaining case, player 2 wins.
</details>

<details><summary>Hint 2</summary>

To test whether a choice is valid, use the membership operator: `choice in ("rock", "paper", "scissors")` returns `True` or `False`. The values in round brackets form a tuple, which you will study on Day 5.
</details>

---

## Project: Movie Ticket Counter

Write the program `my-code/movie_tickets.py` for a cinema called CineCity.

**Base prices:**

| Category | Age | Price |
|---|---|---|
| Child | under 12 | Rs. 150 |
| Adult | 12 to 59 | Rs. 250 |
| Senior | 60 and above | Rs. 180 |

**Requirements:**

- [ ] Ask for the age, the show time (`morning` or `evening`) and the seat type (`normal` or `recliner`)
- [ ] Morning shows have a discount of Rs. 50
- [ ] Recliner seats cost an extra Rs. 200
- [ ] If the age is below 0 or above 120, display `Invalid age` and nothing else
- [ ] Children under 3 are not admitted: for anyone under 3, display `Sorry, children under 3 are not admitted.` and nothing else
- [ ] Display a ticket receipt as in the sample run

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

Test at least these inputs: ages `-5`, `2`, `3`, `11`, `12`, `59`, `60` and `65`, with both show times and both seat types.

**Optional extension:** Accept the show time and seat type in any letter case and with extra spaces, so that `Morning` and `  EVENING ` are both accepted.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with the hints
- [ ] Every branch of every exercise tested, including boundary values
- [ ] Movie ticket counter project completed and tested
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

To get feedback, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 3 review" and paste your code.

Next: [Day 4: Loops](../day-04-loops/lesson.md)
