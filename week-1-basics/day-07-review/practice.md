# Day 7: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for 20 minutes before opening a hint.
- No full solutions are provided. The hints point you in the right direction only.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each file with `python ex1.py`.

Today's exercises are **broken programs**. Type each one exactly as shown, run it, read the traceback or the output, and fix it. Fix one bug at a time and run the program again after each fix.

For every bug, add a comment in this format:

```python
# BUG: <what was wrong> | FIX: <what you changed and why>
```

Being able to explain a bug in one sentence is as important as fixing it.

---

## Level 1: Crash Bugs

In this level, almost every bug raises an exception, so Python tells you where to look. Read the last line of each traceback first.

### Exercise 1: Greeting (3 bugs)

```python
name = input("Name: ")
if name == ""
    print("You didn't type a name")
else:
print(f"Hello {Name}.")
```

Expected output for the input `Riya`:

```
Hello Riya.
```

<details>
<summary>Hint</summary>

Fix one error at a time and run the program after each fix. Look for a missing symbol at the end of a line, a missing indentation, and a name with the wrong capitalisation. The first two are found while Python parses the file, so nothing runs until both are fixed.

</details>

---

### Exercise 2: Age in months (2 bugs)

```python
age = input("Your age: ")
months = age * 12
print("You are " + months + " months old")
```

Expected output for the input `20`:

```
You are 240 months old
```

<details>
<summary>Hint</summary>

Run it with `20`. The output is wrong, but the program does not crash. What does multiplying a string by an integer do? After you fix that, a second error appears: think about what `+` requires on both sides when one side is a string.

</details>

---

### Exercise 3: Last in line (2 bugs)

```python
queue = ["Asha", "Ben", "Chirag"]
print("Last person:", queue[3])
queue.remove("Dev")
print(queue)
```

Expected output:

```
Last person: Chirag
['Asha', 'Ben', 'Chirag']
```

<details>
<summary>Hint</summary>

How many items does the list contain, and what is the largest valid index? Can `remove()` delete an item that is not in the list? Use a membership test with `in` before removing.

</details>

---

### Exercise 4: Profile lookup (2 bugs)

```python
user = {"name": "Riya", "city": "Pune"}
print(user["Name"])
print(user["email"])
```

Expected output:

```
Riya
No email
```

<details>
<summary>Hint</summary>

One bug is a capitalisation mistake in a key. For the other, use the dictionary method that returns a default value when the key is missing.

</details>

---

## Level 2: Logic Bugs

In this level, no exception is raised. The programs run but produce wrong results, or never finish. Use print debugging to compare what the variables actually contain with what you expect.

### Exercise 5: The wrong total

The program should print the cart total once: `Total: 600`

```python
cart = [100, 200, 300]
for price in cart:
    total = 0
    total += price
print(f"Total: {total}")
```

<details>
<summary>Hint</summary>

Add `print(total)` inside the loop to see its value on every iteration. Where should the accumulator be initialised?

</details>

---

### Exercise 6: Grade order

The program should print `A` for 95, `B` for 80 and `C` for 65. Instead, 95 prints `C`.

```python
marks = int(input("Marks: "))
if marks >= 60:
    print("C")
elif marks >= 75:
    print("B")
elif marks >= 90:
    print("A")
```

<details>
<summary>Hint</summary>

Conditions are checked in order, and the first true branch wins. Is `95 >= 60` true?

</details>

---

### Exercise 7: The loop that never ends

The program should read numbers and add them until the user types `0`, then print the sum.

```python
total = 0
num = int(input("Number (0 to stop): "))
while num != 0:
    total += num
print(f"Sum: {total}")
```

<details>
<summary>Hint</summary>

Inside the loop, does `num` ever change? If the loop condition depends on a variable that the loop body never updates, the result is an infinite loop. Press `Ctrl + C` to stop the program.

</details>

---

### Exercise 8: Counting fruit

The program should count each fruit: `{'apple': 3, 'mango': 2, 'kiwi': 1}`

```python
fruits = ["apple", "mango", "apple", "kiwi", "apple", "mango"]
counts = {}
for f in fruits:
    counts[f] = 1
print(counts)
```

<details>
<summary>Hint</summary>

On every iteration, the count is overwritten with `1`. Use the counting pattern from Day 6.

</details>

---

## Project: Python Quiz Game

Build `my-code/quiz_game.py`, a complete quiz game that uses every topic from Week 1.

Store the questions as a list of dictionaries:

```python
questions = [
    {
        "question": "What does input() always return?",
        "options": ["int", "str", "float", "bool"],
        "answer": "str",
        "topic": "Day 2",
    },
    # add at least 8 more questions of your own
]
```

### Requirements

- [ ] At least **9 questions** about Python, written by you (writing them is also revision)
- [ ] Each question is shown with numbered options (`1. int`, `2. str`, and so on)
- [ ] The player answers with a **number** from 1 to 4. Any other input prints `Type a number from 1 to 4` and asks **again**, without crashing
- [ ] After each answer, print `Correct.` or `Wrong.`; if wrong, also show the correct answer
- [ ] Keep track of the score
- [ ] At the end, print the score, the percentage and a message: 90% or more `Excellent`, 60% or more `Good`, otherwise `Revise and try again`
- [ ] At the end, list the **topics** of the questions answered wrongly; use a **set** so each topic appears only once
- [ ] Ask `Play again? (y/n)` and restart if the answer is `y`

### Sample run

```
PYTHON QUIZ: 9 questions

Q1. What does input() always return?
  1. int
  2. str
  3. float
  4. bool
Your answer: 2
Correct.

Q2. What is 7 // 2?
  1. 3.5
  2. 4
  3. 3
  4. 1
Your answer: seven
Type a number from 1 to 4
Your answer: 1
Wrong. The correct answer is: 3
...
===========================
Score: 7/9 (78%)
Good
Revise: Day 2, Day 5
===========================
Play again? (y/n): n
Week 1 complete. Week 2 starts next.
```

### Extensions

1. Shuffle the questions at the start of every game. Add `import random` at the top of the file and read the documentation for `random.shuffle()`.
2. Print a streak message, such as `3 correct in a row`, when the player answers three questions correctly in a row.
3. Keep a high score across rounds and print `New high score` when it is beaten.

---

## Completion Checklist

- [ ] All 8 bugs fixed, each with a `# BUG: ... | FIX: ...` comment
- [ ] Quiz game built and tested with invalid input (letters, `0`, `5`, an empty answer)
- [ ] Week 1 test score of 8 out of 10 or better
- [ ] Code committed and pushed to GitHub

### Week 1 completion

You are ready for Week 2 when you can do all of the following without help:

- [ ] Read a traceback and fix the error it describes
- [ ] Write a program that takes input and does not crash on unexpected input
- [ ] Use a loop to show a menu repeatedly until the user quits
- [ ] Store data in lists and dictionaries and iterate over them
- [ ] Order `if` / `elif` / `else` conditions correctly
- [ ] Score 8 or more out of 10 on the Week 1 test
- [ ] Have all Week 1 code on GitHub

When every item is checked, Week 1 is complete. At the start of the week you could not write a line of Python; you can now write, read and debug complete programs.

For a code review, send `Day 7 review` together with your quiz game.

Next: [Week 2: Structured Programs](../../week-2-structured-programs/README.md), starting with [Day 8: Functions](../../week-2-structured-programs/day-08-functions/lesson.md).
