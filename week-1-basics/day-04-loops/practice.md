# Day 4: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- No full solutions are provided. The hints point you in the right direction; the code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.
- If a program is stuck in an infinite loop, press `Ctrl + C` in the terminal to stop it.

---

## Level 1: Fundamentals

### Exercise 1: Countdown

Ask the user for a starting number. Count down from that number to 1, then print `Happy New Year`.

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

`range(start, stop, step)` can count down. Which step value moves downwards? Remember that the stop value is exclusive, so think carefully about what stop value makes the loop end at 1.

</details>

---

### Exercise 2: Multiplication table

Ask the user for a number. Print its multiplication table from 1 to 10.

```
Table of: 7
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

<details><summary>Hint</summary>

One `for` loop over `range(1, 11)` is enough. The multiplication can be written directly inside the f-string braces.

</details>

---

### Exercise 3: Sum of even numbers

Print the sum of all even numbers from 1 to 100.

```
Sum of even numbers from 1 to 100: 2550
```

<details><summary>Hint</summary>

There are two approaches. (1) Iterate over every number and use the condition `n % 2 == 0` with the accumulator pattern. (2) Use a `range()` with a step of 2 so the loop only sees even numbers. Write both versions and confirm they give the same result.

</details>

---

## Level 2: Application

### Exercise 4: Step tracker

Ask the user for their step count for each of 7 days (one `input()` per day). After the loop, display the total, the daily average, and the number of days with 10,000 steps or more.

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

You need two variables, both initialised before the loop: an accumulator for the total and a counter for the 10k+ days. Use the loop variable in the `input()` prompt to show the day number. The `,` and `,.0f` format specifiers add the thousands separators.

</details>

---

### Exercise 5: FizzBuzz

FizzBuzz is a well-known programming exercise, often used in interviews. Print the numbers from 1 to 30, with these replacements:

- multiples of 3: print `Fizz`
- multiples of 5: print `Buzz`
- multiples of both 3 and 5: print `FizzBuzz`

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
```

<details><summary>Hint</summary>

The order of your `if` / `elif` branches matters. Python runs only the first branch whose condition is `True`. Which case must therefore be checked first? (Recall the branch-order mistake from Day 3.)

</details>

---

### Exercise 6: Menu loop

Write a program that displays a menu repeatedly until the user chooses option 4.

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

If the user enters anything other than 1 to 4, print `Invalid choice. Try again.` and show the menu again.

<details><summary>Hint</summary>

Use `while True:` with an `if` / `elif` / `else` chain, and `break` when the choice is `"4"`. Compare the input as a string (`"4"`, not `4`). This way, if the user types a letter, the program does not crash with a `ValueError` from `int()`.

</details>

---

## Level 3: Challenge

### Exercise 7: Pyramid pattern

Ask the user for a height. Print a centred pyramid of that height.

```
Height: 4
   *
  ***
 *****
*******
```

<details><summary>Hint 1</summary>

For each row, count the number of spaces and the number of stars. Write them in a small table for rows 1, 2, 3 and 4. Look for the relationship between the row number and each count.

</details>

<details><summary>Hint 2</summary>

Row `i` (counting from 1) has `height - i` spaces followed by `2 * i - 1` stars. String repetition (`" " * count` and `"*" * count`) builds each part.

</details>

---

### Exercise 8: Prime number checker

A prime number is a whole number greater than 1 that is divisible only by 1 and itself. Ask the user for a number and report whether it is prime. Then extend the program to print every prime number from 1 to 50.

```
Number: 29
29 is prime

Primes up to 50: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
```

<details><summary>Hint 1</summary>

Try dividing the number by every integer from 2 up to `n - 1`. If any division leaves no remainder (`n % divisor == 0`), the number is not prime, and you can `break` immediately.

</details>

<details><summary>Hint 2</summary>

The `for-else` construct fits this problem well. The `else` block runs only when the loop finishes without `break`, which here means no divisor was found.

</details>

<details><summary>Hint 3 (for the list of primes)</summary>

Place your prime check inside an outer loop that iterates from 2 to 50. This is a nested loop. Remember that 1 is not a prime number.

</details>

---

## Project: Number Guessing Game

Create `my-code/guess_game.py`. The program chooses a secret number from 1 to 100, and the player tries to guess it.

To generate a random number, use the `random` module. You will learn about `import` and modules properly on Day 12.

```python
import random
secret = random.randint(1, 100)   # a random integer from 1 to 100, inclusive
```

**Requirements:**

- [ ] After each guess, print `Too low`, `Too high` or `Correct`
- [ ] Count the guesses and display the total when the game ends
- [ ] Allow a maximum of 7 attempts. If the player runs out, print `Game over. The number was 42.` (with the actual secret number)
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

1. After a game ends, ask `Play again? (y/n)` and start a new game if the answer is `y`. This requires a loop around your game loop.
2. Print `Very close` when a wrong guess is within 5 of the secret number.

Note: if you always guess the middle of the remaining range (50, then 25 or 75, and so on), you can always find the number within 7 guesses. Each guess halves the number of possibilities, and 2 to the power of 7 is 128, which is more than 100. This strategy is called **binary search**, and it is a standard algorithm in computer science.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes with hints
- [ ] Number guessing game built and played at least 3 times
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) the message `Day 4 review` followed by your code.

Next: [Day 5: Lists and Tuples](../day-05-lists-tuples/lesson.md)
