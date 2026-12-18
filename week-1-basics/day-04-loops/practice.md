# Day 4: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before opening a hint.
- There are hints, not full solutions. The code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.
- If a program is stuck in a loop that never ends, press `Ctrl + C` in the terminal to stop it.

---

## Level 1: Fundamentals

### Exercise 1: Countdown

Ask the user for a starting number (a whole number). Count down from it to 1, then print `Happy New Year`.

```
Start from: 5
5
4
3
2
1
Happy New Year
```

<details><summary>Hint</summary>

`range(start, stop, step)` can count down with a negative step. The stop value is not included, so pick a stop value that makes the loop end at 1.

</details>

---

### Exercise 2: Multiplication table

Ask the user for a whole number. Print its multiplication table from 1 to 10.

```
Table of: 7
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

<details><summary>Hint</summary>

One `for` loop over `range(1, 11)` is enough. You can write the multiplication inside the f-string braces.

</details>

---

### Exercise 3: Sum of even numbers

Print the sum of all even numbers from 1 to 100. This exercise takes no input.

```
Sum of even numbers from 1 to 100: 2550
```

<details><summary>Hint</summary>

There are two ways. (1) Loop over every number, check `number % 2 == 0`, and add it to a total. (2) Use `range()` with a step of 2, so the loop only sees even numbers. Write both and check they give the same result.

</details>

---

## Level 2: Application

### Exercise 4: Step tracker

Ask the user for their step count for each of 7 days (one `input()` per day). After the loop, print the total, the daily average, and the number of days with 10,000 steps or more.

```
Day 1 steps: 8500
Day 2 steps: 12000
Day 3 steps: 7000
Day 4 steps: 11000
Day 5 steps: 9900
Day 6 steps: 9750
Day 7 steps: 10200
---------------------
Total    : 68,350
Average  : 9,764 per day
10k+ days: 3
```

<details><summary>Hint</summary>

You need two variables, both set before the loop: a total and a counter for the 10k+ days. Use the loop variable in the `input()` prompt to show the day number. The `,` and `,.0f` formats add the thousands separators.

</details>

---

### Exercise 5: FizzBuzz

FizzBuzz is a classic beginner exercise. Print the numbers from 1 to 30, but:

- for multiples of both 3 and 5, print `FizzBuzz`
- for other multiples of 3, print `Fizz`
- for other multiples of 5, print `Buzz`

```
1
2
Fizz
4
Buzz
Fizz
...
14
FizzBuzz
...
29
FizzBuzz
```

<details><summary>Hint</summary>

The order of your `if` / `elif` branches matters. Python runs only the first branch that is `True`. Which case must you check first? (Think back to branch order on Day 3.)

</details>

---

### Exercise 6: Menu loop

Show this menu again and again until the user chooses option 4:

- `1` prints `Hello.`
- `2` prints `An octopus has three hearts.`
- `3` prints `Practice a little every day.`
- `4` prints `Goodbye` and ends the program

```
1. Say hello
2. Show a fact
3. Show a quote
4. Quit
Choose: 2
An octopus has three hearts.
1. Say hello
...
Choose: 4
Goodbye
```

If the user enters anything else, print `Invalid choice. Try again.` and show the menu again.

<details><summary>Hint</summary>

Use `while True:` with an `if` / `elif` / `else` chain, and `break` when the choice is `"4"`. Compare the input as text (`"4"`, not `4`). Then a typed letter does not crash the program with a `ValueError` from `int()`.

</details>

---

## Level 3: Challenge

### Exercise 7: Pyramid pattern

Ask the user for a height (a whole number). Print a centred pyramid of that height.

```
Height: 4
   *
  ***
 *****
*******
```

<details><summary>Hint 1</summary>

For rows 1 to 4, write down how many spaces and how many stars each row has. Look for how each count relates to the row number.

</details>

<details><summary>Hint 2</summary>

Row `row` (counting from 1) has `height - row` spaces, then `2 * row - 1` stars. Build each part with string repetition: `" " * count` and `"*" * count`.

</details>

---

### Exercise 8: Prime number checker

A prime number is a whole number greater than 1 that divides evenly only by 1 and itself. Ask the user for a number and say whether it is prime. Then print every prime number from 1 to 50 on one line.

```
Number: 29
29 is prime

Primes up to 50: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
```

<details><summary>Hint 1</summary>

Try dividing the number by every whole number from 2 up to `number - 1`. If one divides evenly (`number % divisor == 0`), the number is not prime, and you can `break` at once.

</details>

<details><summary>Hint 2</summary>

`for-else` fits this well. The `else` block runs only when the loop finishes without `break`, which here means no divisor was found.

</details>

<details><summary>Hint 3 (for the list of primes)</summary>

Put your prime check inside an outer loop that goes from 2 to 50. This is a nested loop. Remember that 1 is not a prime number.

</details>

---

## Project: Number Guessing Game

Create `my-code/guess_game.py`. The program picks a secret number from 1 to 100, and the player tries to guess it.

To get a random number, use the `random` module. You will learn about `import` and modules on Day 12.

```python
import random
secret = random.randint(1, 100)   # a random whole number from 1 to 100, both included
```

**Requirements:**

- [ ] After each guess, print `Too low`, `Too high` or `Correct`
- [ ] Count the guesses and show the total when the game ends
- [ ] Allow at most 7 attempts. If the player runs out, print `Game over. The number was 42.` (with the real secret number)
- [ ] When the player wins, show a rating: 1 to 3 guesses `Excellent`, 4 to 5 guesses `Good`, 6 to 7 guesses `Fair`

**Sample run:**

```
I have chosen a number from 1 to 100. You have 7 attempts.
Guess 1: 50
Too high
Guess 2: 25
Too low
Guess 3: 37
Correct. You found it in 3 guesses.
Rating: Excellent
```

**Optional extensions:**

1. After a game ends, ask `Play again? (y/n)` and start a new game if the answer is `y`. This needs a loop around your game loop.
2. Print `Very close` when a wrong guess is within 5 of the secret number.

Tip: if you always guess the middle of the numbers left (50, then 25 or 75, and so on), you will always find the number within 7 guesses. Each guess halves the possibilities, and 2 to the power of 7 is 128, which is more than 100. This method is called **binary search**.

---

## Completion Checklist

- [ ] All 8 exercises done, or tried for 20 minutes with hints
- [ ] Number guessing game built and played at least 3 times
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) the message `Day 4 review` followed by your code.

Next: [Day 5: Lists and Tuples](../day-05-lists-tuples/lesson.md)
