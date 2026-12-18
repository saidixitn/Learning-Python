# Day 4 — Loops 🔁

> Computers never get bored. Today you make them repeat things 10 times, 1,000 times, or until a condition is met.
> This is where coding starts to feel like a **superpower**.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** `for`, `range()`, `while`, `break`, `continue`, counters and totals, nested loops  **🛠️ You'll build:** a number guessing game

---

## 🔁 Warm-up (Days 1–3)

1. What's the difference between `=` and `==`?
2. What does this print? `print(10 > 5 and 3 > 7)`
3. Fix the bug: `if ans == "yes" or "y":`

<details><summary>👀 Answers</summary>

1. `=` stores, `==` compares
2. `False` (the second part is False, and `and` needs both)
3. `if ans == "yes" or ans == "y":`
</details>

---

## 🧠 The Big Idea: Write Once, Run Many Times

Imagine sending "Happy New Year 🎉" to 500 contacts one by one. 😩
Now imagine writing **3 lines** that send it to all 500. That's a loop.

Loops are everywhere:
- Instagram showing post after post in your feed
- Spotify playing song after song in a playlist
- Your phone asking for the PIN **until** you get it right
- An AI model training on millions of examples, one batch at a time

Python has 2 kinds of loops:

| Loop | Use it when… | Real world |
|---|---|---|
| `for` | you know **how many times** (or have a collection) | "Send to these 500 contacts" |
| `while` | you repeat **until something happens** | "Ask for PIN until it's correct" |

---

## 1. `for` Loop with `range()`

```python
for i in range(5):
    print("Hello!", i)
```

Output:
```
Hello! 0
Hello! 1
Hello! 2
Hello! 3
Hello! 4
```

**How it works:** `range(5)` gives `0, 1, 2, 3, 4`. Each time round, `i` takes the next number, and the indented block runs.

> 🧠 `range(5)` starts at **0** and stops **before** 5. Five numbers, but 5 itself is not included. This "stop before" rule is everywhere in Python.

### range() has 3 forms

| Code | Gives | Read it as |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | 5 numbers from 0 |
| `range(1, 6)` | 1 2 3 4 5 | from 1, stop before 6 |
| `range(0, 20, 5)` | 0 5 10 15 | from 0, jump by 5 |
| `range(10, 0, -1)` | 10 9 8 … 1 | count **down** |

```python
# 🚀 Rocket launch
for sec in range(5, 0, -1):
    print(f"{sec}...")
print("🚀 Liftoff!")
```

---

## 2. `for` Loop Over a String

A `for` loop can go through **anything with parts**. A string is made of characters:

```python
for letter in "PYTHON":
    print(letter)
```

Output: one letter per line: `P Y T H O N`

```python
# Count vowels in a word
word = "programming"
vowels = 0
for ch in word:
    if ch in "aeiou":
        vowels += 1
print(f"'{word}' has {vowels} vowels")   # 'programming' has 3 vowels
```

> 💡 Tomorrow you'll loop over **lists** (playlists, cart items, scores…). Same idea, more power.

---

## 3. The Two Most Useful Loop Patterns 🏆

### Pattern A — Total (add things up)

```python
# 💰 Total of 1 + 2 + ... + 100
total = 0                    # 1. start at 0 BEFORE the loop
for n in range(1, 101):
    total += n               # 2. add inside the loop
print(total)                 # 3. use it AFTER the loop → 5050
```

### Pattern B — Counter (count matching things)

```python
# How many numbers from 1–50 are divisible by 7?
count = 0
for n in range(1, 51):
    if n % 7 == 0:
        count += 1
print(count)   # 7
```

> ⚠️ Classic bug: putting `total = 0` **inside** the loop. Then it resets every round and you always get the last number only.

---

## 4. `while` Loop: Repeat Until…

```python
count = 1
while count <= 3:
    print(f"Round {count}")
    count += 1
print("Done!")
```

```
Round 1
Round 2
Round 3
Done!
```

**How it works:** Check the condition → if `True`, run the block → go back and check again → stop when it's `False`.

### 🌍 Real world: PIN check

```python
correct_pin = "4321"
pin = input("Enter PIN: ")

while pin != correct_pin:
    print("❌ Wrong PIN, try again")
    pin = input("Enter PIN: ")

print("🔓 Unlocked!")
```

### ⚠️ The infinite loop

```python
count = 1
while count <= 3:
    print(count)
    # forgot count += 1 → count is ALWAYS 1 → runs forever!
```

If your program gets stuck printing forever, press **`Ctrl + C`** in the terminal to stop it.
Every `while` loop needs something inside that eventually makes the condition `False`.

---

## 5. `break` and `continue`

| Keyword | What it does | Real world |
|---|---|---|
| `break` | **stop** the loop completely, right now | Found the item you were searching for → stop searching |
| `continue` | **skip** the rest of this round, go to the next | Skip ads in a playlist |

```python
# 🔍 Find the first number divisible by 13 after 100
for n in range(101, 200):
    if n % 13 == 0:
        print(f"Found it: {n}")
        break          # no need to keep looking
```
Output: `Found it: 104`

```python
# ⏭️ Print 1–10 but skip multiples of 3
for n in range(1, 11):
    if n % 3 == 0:
        continue       # skip this one
    print(n, end=" ")
```
Output: `1 2 4 5 7 8 10`

### The `while True` + `break` pattern (very common for menus!)

```python
while True:
    cmd = input("Type a command (or 'quit'): ").strip().lower()
    if cmd == "quit":
        print("Bye 👋")
        break
    print(f"You typed: {cmd}")
```

`while True` runs **forever**… until a `break` happens. Perfect for apps that keep asking until the user quits. You'll use this in almost every mini build from now on.

### 3 attempts, then lock 🔒

```python
correct_pin = "4321"
for attempt in range(1, 4):
    pin = input(f"Attempt {attempt}/3 — PIN: ")
    if pin == correct_pin:
        print("🔓 Unlocked!")
        break
    print("❌ Wrong")
else:
    print("🔒 Card blocked. Visit your bank.")
```

> 🤯 A `for` loop can have an `else`! It runs only if the loop finished **without** a `break`. Here: all 3 tries failed → blocked.

---

## 6. Nested Loops: A Loop Inside a Loop

```python
# 📐 Multiplication table grid
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row * col:3}", end="")
    print()   # new line after each row
```

```
  1  2  3
  2  4  6
  3  6  9
```

The inner loop runs **completely** for every single round of the outer loop. 3 × 3 = 9 prints.

> 💡 `{value:3}` in an f-string means "take up 3 spaces" — it lines up columns neatly.

```python
# ⭐ A star triangle
for i in range(1, 5):
    print("⭐" * i)
```
```
⭐
⭐⭐
⭐⭐⭐
⭐⭐⭐⭐
```

---

## 7. Putting It All Together: SIP Investment Growth 📈

```python
# Invest ₹5,000 every month at 12% yearly return. How much after N years?
monthly = 5000
yearly_rate = 12
years = int(input("Years: "))

monthly_rate = yearly_rate / 12 / 100
balance = 0

for month in range(1, years * 12 + 1):
    balance = (balance + monthly) * (1 + monthly_rate)
    if month % 12 == 0:                       # print once per year
        invested = monthly * month
        print(f"Year {month // 12:2}: invested ₹{invested:>9,} → worth ₹{balance:>12,.0f}")
```

```
Years: 3
Year  1: invested ₹   60,000 → worth ₹      64,047
Year  2: invested ₹  120,000 → worth ₹     136,216
Year  3: invested ₹  180,000 → worth ₹     217,538
```

This is the "power of compounding" every finance reel talks about — in 10 lines of code.

---

## ⚠️ Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| `range(1, 10)` expecting 1–10 | stops at 9 | `range(1, 11)` |
| `total = 0` inside the loop | total resets each round | put it **before** the loop |
| `while` without updating the variable | infinite loop 😱 | update it inside; `Ctrl+C` to escape |
| `print(total)` indented inside the loop | prints every round | un-indent it to print once at the end |
| Forgot `:` after `for` / `while` | `SyntaxError` | add `:` |
| Changing the loop variable inside `for` | no effect on the next round | use `while` if you need control |

---

## 📌 Cheat Sheet

```python
for i in range(5):          # 0..4
for i in range(1, 6):       # 1..5
for i in range(10, 0, -1):  # 10..1
for ch in "text":           # each character

while condition:            # repeat while True
while True:                 # forever... until break

break                       # exit loop now
continue                    # skip to next round
for ... else:               # else runs if no break

total = 0  → total += x     # sum pattern
count = 0  → count += 1     # counter pattern
Ctrl + C                    # stop a stuck program
```

---

## ✅ Quiz

**1.** What numbers does `range(2, 10, 3)` give?

**2.** What does this print?
```python
total = 0
for n in range(1, 5):
    total += n
print(total)
```

**3.** What's wrong with this code?
```python
x = 10
while x > 0:
    print(x)
```

**4.** What does this print?
```python
for n in range(1, 6):
    if n == 3:
        break
    print(n)
```

**5.** When does the `else` of a `for` loop run?

<details>
<summary>👀 Answers</summary>

1. `2, 5, 8`
2. `10` (1+2+3+4)
3. `x` never changes → infinite loop. Add `x -= 1` inside.
4. `1` and `2` — the loop stops at 3 before printing it
5. Only when the loop ends normally, **without** hitting `break`

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
