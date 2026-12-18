# Day 4 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

**🆘 Stuck in an infinite loop?** Press `Ctrl + C` in the terminal.

---

## 🟢 Level 1 — Warm Up

### Exercise 1: Countdown ⏳
Ask for a number. Count down from it to 1, then print "Happy New Year! 🎆".

```
Start from: 5
5
4
3
2
1
Happy New Year! 🎆
```

<details><summary>💡 Hint</summary>

`range(start, stop, step)` — what step counts **down**? And remember the stop is *not* included.
</details>

---

### Exercise 2: Times table ✖️
Ask for a number. Print its table from 1 to 10.

```
Table of: 7
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

<details><summary>💡 Hint</summary>

One `for` loop over `range(1, 11)`, and an f-string with math inside.
</details>

---

### Exercise 3: Sum of evens
Print the sum of all **even** numbers from 1 to 100.

```
Sum of evens 1–100: 2550
```

<details><summary>💡 Hint</summary>

Two ways: (1) loop over everything and use `if n % 2 == 0`, or (2) use a `range` with step 2. Try both!
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Steps tracker 👟
Ask the user for their steps for **7 days** (one input per day). At the end, show the total, the daily average, and how many days they hit 10,000+.

```
Day 1 steps: 8500
Day 2 steps: 12000
...
Day 7 steps: 10200
---------------------
Total   : 68,350
Average : 9,764 per day
10k+ days: 3 🔥
```

<details><summary>💡 Hint</summary>

You need **two** helpers before the loop: a total (sum pattern) and a counter (count pattern).
</details>

---

### Exercise 5: FizzBuzz 🥤 (the most famous interview warm-up!)
Print numbers 1 to 30, but:
- multiples of 3 → print `Fizz`
- multiples of 5 → print `Buzz`
- multiples of **both** 3 and 5 → print `FizzBuzz`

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

<details><summary>💡 Hint</summary>

The order of your `if/elif` checks matters. Which case must be checked **first**? (Remember the order bug from Day 3.)
</details>

---

### Exercise 6: Menu that keeps going 📋
Build a loop that shows a menu until the user picks `4`:

```
1. Say hi
2. Show a fun fact
3. Show today's motivation
4. Quit
Choose: 2
🐙 An octopus has 3 hearts.
1. Say hi
...
Choose: 4
Bye! 👋
```

If the user types anything else → "Invalid choice, try again".

<details><summary>💡 Hint</summary>

`while True:` + `if/elif/else` + `break` on 4. Compare the input as a **string** (`"4"`) so letters don't crash it.
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Pattern printer 🔺
Ask for a height. Print a centred pyramid:

```
Height: 4
   *
  ***
 *****
*******
```

<details><summary>💡 Hint 1</summary>

For each row, count how many **spaces** and how many **stars** it has. Write it down as a table for row 1, 2, 3, 4. Do you see a pattern?
</details>

<details><summary>💡 Hint 2</summary>

Row `i` (starting at 1) has `height - i` spaces and `2 * i - 1` stars. Use `" " * number` and `"*" * number`.
</details>

---

### Exercise 8: Prime checker 🔢
Ask for a number. Tell the user if it's prime (only divisible by 1 and itself).
Then upgrade: print **all** primes between 1 and 50.

```
Number: 29
29 is prime ✅

Primes up to 50: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
```

<details><summary>💡 Hint 1</summary>

Try dividing by every number from 2 up to `n - 1`. If any divides evenly (`% == 0`) → not prime → `break`.
</details>

<details><summary>💡 Hint 2</summary>

The `for ... else` trick is perfect here: `else` runs only if you never found a divisor.
</details>

<details><summary>💡 Hint 3 (for the "all primes" part)</summary>

Put your prime check *inside* another loop that goes from 2 to 50. That's a nested loop. And 1 is not prime!
</details>

---

## 🛠️ Mini Build: Number Guessing Game 🎲

Build `my-code/guess_game.py`. The computer picks a secret number from 1–100. The player guesses.

Getting a random number (you'll learn `import` properly on Day 12):
```python
import random
secret = random.randint(1, 100)   # random whole number from 1 to 100
```

**Must have:**
- [ ] After each guess say "📈 Too low", "📉 Too high" or "🎯 Correct!"
- [ ] Count the guesses and show the total at the end
- [ ] Max **7** attempts. Out of tries → "💀 Game over! It was 42"
- [ ] When they win, show a rating: 1–3 guesses "🧠 Genius", 4–5 "👍 Nice", 6–7 "😅 Phew, close one"

**Example run:**
```
🎲 I'm thinking of a number from 1 to 100. You have 7 tries.
Guess #1: 50
📉 Too high
Guess #2: 25
📈 Too low
Guess #3: 37
🎯 Correct! You got it in 3 guesses.
🧠 Genius
```

**⭐ Bonus 1:** After a game, ask "Play again? (y/n)" and restart if yes (a loop around your loop!).
**⭐ Bonus 2:** Show a "🔥 Hot!" hint when the guess is within 5 of the secret.

> 🤓 Fun fact: if you always guess the middle (50, then 25 or 75…), you can **always** win in 7 tries. That trick is called *binary search*, and it's a real computer science algorithm.

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done (or tried for 20 min + hints)
- [ ] Guessing game built and played at least 3 times
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub

**Want feedback?** Tell Claude `Day 4 review` and paste your code.

➡️ **Tomorrow:** [Day 5 — Lists & Tuples](../day-05-lists-tuples/lesson.md)
