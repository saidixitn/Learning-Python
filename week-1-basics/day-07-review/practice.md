# Day 7 — Practice 💪 (Bug Hunt + Final Build)

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

Today's exercises are **broken programs**. Type each one exactly as shown, run it, read the error, and fix it.
For each bug, write a comment: `# BUG: ... | FIX: ...`. Explaining the bug is half the skill.

---

## 🟢 Level 1 — Crash Bugs (Python tells you)

### Exercise 1: Greeting gone wrong (3 bugs)
```python
name = input("Name: ")
if name == ""
    print("You didn't type a name")
else:
print(f"Hello {Name}!")
```

<details><summary>💡 Hint</summary>

Fix one error at a time. Run again after each fix. Look for: a missing symbol, missing spaces, and a capital letter.
</details>

---

### Exercise 2: Birthday maths (2 bugs)
```python
age = input("Your age: ")
months = age * 12
print("You are " + months + " months old")
```
Expected (for 20): `You are 240 months old`

<details><summary>💡 Hint</summary>

Run it with `20`. The output is weird but doesn't crash — why? Then think about joining text with a number.
</details>

---

### Exercise 3: Last in line (2 bugs)
```python
queue = ["Asha", "Ben", "Chirag"]
print("Last person:", queue[3])
queue.remove("Dev")
print(queue)
```

<details><summary>💡 Hint</summary>

How many items are there, and what's the biggest index? And can you remove someone who isn't in the queue? Use `in` to check first.
</details>

---

### Exercise 4: Profile lookup (2 bugs)
```python
user = {"name": "Riya", "city": "Pune"}
print(user["Name"])
print(user["email"])
```
Expected:
```
Riya
No email
```

<details><summary>💡 Hint</summary>

One bug is a typo. For the other, there's a dict method that gives a **default value** when the key is missing.
</details>

---

## 🟡 Level 2 — Logic Bugs (no error, wrong answer 😈)

### Exercise 5: The wrong total
Should print the total of the cart once: `Total: 600`
```python
cart = [100, 200, 300]
for price in cart:
    total = 0
    total += price
print(f"Total: {total}")
```

<details><summary>💡 Hint</summary>

Add `print(total)` inside the loop to see what happens each round. Where should `total = 0` live?
</details>

---

### Exercise 6: Grade mix-up
Should print `A` for 95, `B` for 80, `C` for 65. But 95 prints `C`!
```python
marks = int(input("Marks: "))
if marks >= 60:
    print("C")
elif marks >= 75:
    print("B")
elif marks >= 90:
    print("A")
```

<details><summary>💡 Hint</summary>

Remember: the first True branch wins. Is 95 `>= 60`?
</details>

---

### Exercise 7: The loop that never ends
Should ask for numbers and add them until the user types `0`, then print the sum.
```python
total = 0
num = int(input("Number (0 to stop): "))
while num != 0:
    total += num
print(f"Sum: {total}")
```

<details><summary>💡 Hint</summary>

Inside the loop, does `num` ever change? (Press `Ctrl + C` to escape.)
</details>

---

### Exercise 8: Counting gone wrong
Should count each fruit: `{'apple': 3, 'mango': 2, 'kiwi': 1}`
```python
fruits = ["apple", "mango", "apple", "kiwi", "apple", "mango"]
counts = {}
for f in fruits:
    counts[f] = 1
print(counts)
```

<details><summary>💡 Hint</summary>

Every time it sets the count to 1. What's the counting pattern from Day 6?
</details>

---

## 🛠️ Final Build: Python Quiz Game 🧠🎮

Build `my-code/quiz_game.py` — a real game that uses **everything from Week 1**.

**The questions are stored as a list of dicts:**
```python
questions = [
    {
        "question": "What does input() always return?",
        "options": ["int", "str", "float", "bool"],
        "answer": "str",
        "topic": "Day 2",
    },
    # ... add at least 8 more of your own!
]
```

**Must have:**
- [ ] At least **9 questions** — write them yourself, about Python (that's revision too! 😉)
- [ ] Show each question with numbered options (`1. int  2. str ...`)
- [ ] The player answers with a **number** (1–4). Anything else → "Type 1–4" and ask **again** (no crash!)
- [ ] Say ✅ or ❌ after each answer; if wrong, show the right answer
- [ ] Track the score
- [ ] At the end: score, percentage, and a message (90%+ 🏆 Python Pro, 60%+ 👍 Good, else 📚 Revise)
- [ ] At the end, list the **topics** of the questions they got wrong (use a **set** so each topic shows once)
- [ ] Ask "Play again? (y/n)"

**Example run:**
```
🧠 PYTHON QUIZ — 9 questions

Q1. What does input() always return?
  1. int
  2. str
  3. float
  4. bool
Your answer: 2
✅ Correct!

Q2. What is 7 // 2?
  1. 3.5
  2. 4
  3. 3
  4. 1
Your answer: seven
⚠️ Type a number from 1 to 4
Your answer: 1
❌ Wrong! The answer was: 3
...
===========================
Score: 7/9 (78%)
👍 Good job!
📚 Revise: Day 2, Day 5
===========================
Play again? (y/n): n
👋 See you in Week 2!
```

**⭐ Bonus 1:** Shuffle the questions every game.
*(Hint: `import random` then look up `random.shuffle`.)*

**⭐ Bonus 2:** Give a "🔥 streak" message when the player gets 3 in a row correct.

**⭐ Bonus 3:** Keep a **high score** across rounds and show "🎉 New high score!".

---

## 🏁 Week 1 Finish Line

You're ready for Week 2 when you can do all of this **without help**:

- [ ] Read an error message and fix it calmly
- [ ] Write a program that takes input and doesn't crash on silly input
- [ ] Use a loop to show a menu again and again
- [ ] Store data in lists and dictionaries and loop through them
- [ ] Use `if` / `elif` / `else` in the right order
- [ ] Scored 8+/10 on the Week 1 test
- [ ] All Week 1 code is on GitHub

All ✅? **You finished Week 1.** 🎉 Take a moment — a week ago, you couldn't write a single line alone.

**Want feedback?** Tell Claude `Day 7 review` and paste your quiz game.

➡️ **Next:** Week 2 — Real Programs (functions, files, errors, classes)
