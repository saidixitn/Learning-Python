# Day 7: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Try each exercise for 20 minutes before opening a hint.
- There are hints, not full solutions.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each file with `python ex1.py`.

Today's exercises are **broken programs**. Type each one exactly as shown and run it. Read the traceback or the output, then fix it. Fix one bug at a time and run the program again after each fix.

For every bug, add a comment like this:

```python
# BUG: <what was wrong> | FIX: <what you changed and why>
```

Explaining a bug in one sentence is as important as fixing it.

---

## Level 1: Crash Bugs

Here almost every bug stops the program with a traceback, so Python shows you where to look. Read the last line of each traceback first.

### Exercise 1: Greeting (3 bugs)

```python
name = input("Name: ")
if name == ""
    print("You did not type a name")
else:
print(f"Hello {Name}.")
```

Expected output when you type `Riya`:

```
Name: Riya
Hello Riya.
```

<details>
<summary>Hint</summary>

Look for a missing symbol at the end of a line, a line that is not indented, and a name with the wrong capital letter. Python finds the first two before it runs anything, so nothing runs until both are fixed.

</details>

---

### Exercise 2: Age in months (2 bugs)

```python
age = input("Your age: ")
months = age * 12
print("You are " + months + " months old")
```

Expected output when you type `20`:

```
Your age: 20
You are 240 months old
```

<details>
<summary>Hint</summary>

`age` is text. What happens when you multiply text by 12? Then think about what `+` needs on both sides when one side is text. An f-string avoids the second problem.

</details>

---

### Exercise 3: Last in line (2 bugs)

The program should print the last person, then try to remove `"Dev"` only if `"Dev"` is in the list.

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

The list has three items. What is the largest index? `remove()` fails if the item is not in the list, so check with `in` first.

</details>

---

### Exercise 4: Profile lookup (2 bugs)

The program should print the name, then the email or `No email` if there is none.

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

One key has the wrong capital letter. For the other, use the dictionary method that gives a default value when the key is missing.

</details>

---

## Level 2: Logic Bugs

Here no traceback appears. The programs run but give wrong results, or never finish. Use print debugging to compare what the variables really hold with what you expect.

### Exercise 5: The wrong total

The program should print the cart total once.

```python
cart = [100, 200, 300]
for price in cart:
    total = 0
    total += price
print(f"Total: {total}")
```

Expected output:

```
Total: 600
```

<details>
<summary>Hint</summary>

Add `print(total)` inside the loop to see its value on each pass. Where should `total = 0` go?

</details>

---

### Exercise 6: Grade order

The program should print `A` for 90 or more, `B` for 75 to 89 and `C` for 60 to 74. Below 60 it prints nothing. Right now, 95 prints `C`.

```python
marks = int(input("Marks: "))
if marks >= 60:
    print("C")
elif marks >= 75:
    print("B")
elif marks >= 90:
    print("A")
```

Expected output when you type `95`:

```
Marks: 95
A
```

Test it with 95, 80 and 65. You should see `A`, `B` and `C`.

<details>
<summary>Hint</summary>

Conditions are checked in order, and only the first true one runs. Is `95 >= 60` true?

</details>

---

### Exercise 7: The loop that never ends

The program should read numbers and add them up until the user types `0`, then print the sum.

```python
total = 0
num = int(input("Number (0 to stop): "))
while num != 0:
    total += num
print(f"Sum: {total}")
```

Expected output when you type `4`, `6`, then `0`:

```
Number (0 to stop): 4
Number (0 to stop): 6
Number (0 to stop): 0
Sum: 10
```

<details>
<summary>Hint</summary>

Does `num` ever change inside the loop? If not, the condition stays true forever. Press `Ctrl + C` to stop the program.

</details>

---

### Exercise 8: Counting fruit

The program should count how many times each fruit appears.

```python
fruits = ["apple", "mango", "apple", "kiwi", "apple", "mango"]
counts = {}
for fruit in fruits:
    counts[fruit] = 1
print(counts)
```

Expected output:

```
{'apple': 3, 'mango': 2, 'kiwi': 1}
```

<details>
<summary>Hint</summary>

Each pass sets the count back to `1`. Use the counting pattern from Day 6.

</details>

---

## Project: Python Quiz Game

Build `my-code/quiz_game.py`, a quiz game that uses every Week 1 topic.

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

- [ ] At least **9 questions** about Python, written by you (writing them is good revision)
- [ ] Show each question with numbered options (`1. int`, `2. str`, and so on)
- [ ] The player answers with a **number** from 1 to 4. Any other input prints `Type a number from 1 to 4` and asks **again**. The program must not crash.
- [ ] After each answer, print `Correct.` or `Wrong.`. If wrong, also show the correct answer.
- [ ] Keep track of the score
- [ ] At the end, print the score, the percentage and a message: 90% or more `Excellent`, 60% or more `Good`, otherwise `Revise and try again`
- [ ] At the end, list the **topics** of the wrong answers. Use a **set** so each topic appears once.
- [ ] Ask `Play again? (y/n)` and start again if the answer is `y`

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

<details>
<summary>Hint</summary>

To check the answer without crashing, keep it as text and test `answer in ["1", "2", "3", "4"]` inside a `while` loop. Convert it with `int()` only after it passes.

</details>

### Extensions

1. Shuffle the questions at the start of each game. Add `import random` at the top of the file and look up `random.shuffle()` in the Python documentation.
2. Print a message such as `3 correct in a row` when the player gets three right in a row.
3. Keep a high score across rounds and print `New high score` when it is beaten.

---

## Completion Checklist

- [ ] All 8 exercises fixed, each bug with a `# BUG: ... | FIX: ...` comment
- [ ] Quiz game built and tested with bad input (letters, `0`, `5`, an empty answer)
- [ ] Week 1 test score of 8 out of 10 or better
- [ ] Code committed and pushed to GitHub

### Week 1 completion

You are ready for Week 2 when you can do all of these without help:

- [ ] Read a traceback and fix the error it describes
- [ ] Write a program that takes input and does not crash on unexpected input
- [ ] Use a loop to show a menu again and again until the user quits
- [ ] Store data in lists and dictionaries and loop over them
- [ ] Put `if` / `elif` / `else` conditions in the right order
- [ ] Score 8 or more out of 10 on the Week 1 test
- [ ] Have all Week 1 code on GitHub

At the start of the week you could not write a line of Python. Now you can write, read and fix complete programs.

For a code review, send `Day 7 review` together with your quiz game.

Next: [Week 2: Structured Programs](../../week-2-structured-programs/README.md), starting with [Day 8: Functions](../../week-2-structured-programs/day-08-functions/lesson.md).
