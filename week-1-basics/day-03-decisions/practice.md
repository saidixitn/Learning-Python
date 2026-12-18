# Day 3: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before you open a hint.
- There are hints, not full solutions. The code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- In the sample runs, the text after a prompt is what the user types.

**Test every branch.** Run each program with inputs that reach every `if`, `elif` and `else` branch. Include boundary values, such as exactly `18` in an age check.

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

An even number leaves a remainder of `0` when divided by 2. Which operator gives the remainder?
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

The years left are `18 - age`. Make sure an age of exactly 18 counts as eligible.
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

There are three possible results, so you need three branches: `if`, `elif` and `else`.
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

Check for invalid marks in the first branch.
</details>

<details><summary>Hint 2</summary>

Check the grades from highest to lowest. Only the first true branch runs, so each `elif` needs just one `>=` comparison.
</details>

---

### Exercise 5: Login check

Store the correct username (`riya`) and password (`chai@123`) in variables. Ask the user for both, then print:

- `Welcome back.` when both are correct
- `Incorrect password` when the username is correct but the password is not
- `User not found` when the username is wrong

The username check must ignore letter case and extra spaces, so `"  RIYA "` matches `"riya"`. The password must match exactly.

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

Clean the typed username with `.strip().lower()` before comparing it. Do not change the password: passwords are case-sensitive.
</details>

---

### Exercise 6: Leap year

Ask the user for a year. Print whether it is a leap year.

The rule:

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

You can use an `if`/`elif` chain that checks 400 first, then 100, then 4. Or you can write one condition with `and` and `or`. Try both and check that they agree on all four test years.
</details>

---

## Level 3: Challenge

### Exercise 7: Electricity bill

Ask the user for the number of units used (a whole number). Work out the bill with these slab rates:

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

Each slab charges only for the units inside it. For 150 units: the first 100 units at Rs. 3, then the other 50 units at Rs. 5.
</details>

<details><summary>Hint 2</summary>

Handle three cases: `units <= 100`, `units <= 200`, and everything above. In the higher cases the lower slabs are full, so their cost is fixed: 100 x 3 = 300 and 100 x 5 = 500. Use the format `:,.2f` to print `1,200.00`.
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

Check for invalid input first, then for a tie. Then write the three cases where player 1 wins. In every other case, player 2 wins.
</details>

<details><summary>Hint 2</summary>

To check a choice, use `in`: `choice in ("rock", "paper", "scissors")` gives `True` or `False`. The values in round brackets form a tuple, which you will learn on Day 5.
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

**Optional extension:** Accept the show time and seat type in any letter case and with extra spaces, so `Morning` and `  EVENING ` both work.

---

## Completion Checklist

- [ ] All 8 exercises done, or tried for 20 minutes each with the hints
- [ ] Every branch of every exercise tested, including boundary values
- [ ] Movie ticket counter project done and tested
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For feedback, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 3 review" and paste your code.

Next: [Day 4: Loops](../day-04-loops/lesson.md)
