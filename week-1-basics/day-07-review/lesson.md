# Day 7 — Review Day + Thinking Like a Debugger 🕵️

> No new syntax today. Instead, two things that separate pros from beginners:
> **1)** connecting everything you learned, and **2)** fixing broken code calmly.
> Professional developers spend about **half their time debugging**. Today you get good at it.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** how all of Week 1 fits together, how to read error messages, a step-by-step way to debug  **🛠️ You'll build:** a quiz game

---

## 🗺️ Part 1: Week 1 on One Page

| Day | Concept | One-line memory |
|---|---|---|
| 1 | `print`, variables, f-strings | A variable is a labelled box. `f"{x}"` puts it in text. |
| 2 | types, math, strings, `input` | `input()` is always text → convert with `int()` / `float()` |
| 3 | `if` / `elif` / `else` | First True branch wins, the rest are skipped |
| 4 | `for` / `while` | `for` = known count, `while` = until something happens |
| 5 | lists & tuples | Ordered rows. Index from 0. Tuples can't change. |
| 6 | dicts & sets | Look up by key. Sets = unique only. |

### Everything in one program 🍔

Read this slowly. You know **every single line** of it now. Point at each line and say which day it's from.

```python
# 🍔 Mini food ordering app — all of Week 1 in one place
menu = {"burger": 120, "fries": 80, "coke": 40, "wrap": 150}   # Day 6: dict
cart = []                                                       # Day 5: list

print("🍔 Welcome to Byte Burger!")                             # Day 1
while True:                                                     # Day 4
    print("\nMenu:")
    for item, price in menu.items():                            # Day 4 + 6
        print(f"  {item:<7} ₹{price}")
    choice = input("Add item (or 'done'): ").strip().lower()    # Day 2

    if choice == "done":                                        # Day 3
        break
    elif choice in menu:
        cart.append(choice)
        print(f"✅ {choice} added. Cart has {len(cart)} item(s).")
    else:
        print("❌ Not on the menu")

if cart:                                                        # Day 3: truthy
    total = 0
    for item in cart:
        total += menu[item]                                     # Day 4: sum pattern
    if total >= 300:
        total *= 0.9                                            # Day 2: math
        print("🎉 10% off for orders ₹300+")
    print(f"🧾 {len(cart)} items → Total: ₹{total:.2f}")
else:
    print("Empty cart. See you next time 👋")
```

> 🧠 **This is the big secret:** real programs aren't made of fancy new tricks. They're the same 6 building blocks, combined. Week 1 = you now own all 6.

---

## 🐞 Part 2: How to Read an Error Message

Errors look scary. They're actually a **free, detailed bug report**. Here's one:

```
Traceback (most recent call last):
  File "C:\...\my-code\shop.py", line 7, in <module>
    total = price * qty
            ~~~~~~^~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

**Read it from the bottom up:**

| Part | Meaning |
|---|---|
| `TypeError` | **what kind** of problem (the error type) |
| `can't multiply sequence by non-int of type 'str'` | **what exactly** went wrong |
| `line 7` | **where** to look |
| `total = price * qty` | the actual line that broke |
| `~~~~~~^~~~~` | Python even points at the spot! |

> 💡 **The last line is the most important line.** Read it first, always.

### The 8 errors you'll see 90% of the time

| Error | Plain English | Typical cause | Example |
|---|---|---|---|
| `SyntaxError` | "I can't even read this" | missing `:`, `)`, or `"` | `if x > 5` |
| `IndentationError` | "the spaces are wrong" | forgot to indent after `:` | `if x:` ↵ `print(x)` |
| `NameError` | "I don't know that name" | typo, or used before creating | `pritn("hi")` |
| `TypeError` | "wrong type for this action" | text + number | `"Age: " + 5` |
| `ValueError` | "right type, bad value" | `int("hello")` | `int("12.5")` |
| `IndexError` | "no item at that position" | index too big | `[1, 2][5]` |
| `KeyError` | "no such key in the dict" | missing/misspelled key | `d["emial"]` |
| `AttributeError` | "that type has no such method" | wrong method for the type | `[1, 2].upper()` |

### Quick: what's the error? (cover the answers)

```python
age = input("Age: ")
print(age + 1)
```
→ `TypeError` — `input` gives a string; you can't add 1 to a string.

```python
scores = [90, 85, 77]
print(scores[3])
```
→ `IndexError` — only indexes 0, 1, 2 exist.

```python
user = {"name": "Riya"}
print(user["Name"])
```
→ `KeyError: 'Name'` — keys are case-sensitive.

```python
for i in range(3)
    print(i)
```
→ `SyntaxError: expected ':'`

---

## 🔍 Part 3: The 5-Step Debugging Method

When your code doesn't work, **don't randomly change things.** Be a detective:

### 1. 📖 Read the error (bottom line first)
What type? Which line? Often that's enough.

### 2. 🎯 Reproduce it
What exact input makes it break? Can you make it break every time?

### 3. 🖨️ Print the truth
Add `print()` lines to see what your variables **really** contain — not what you *think* they contain.

```python
total = 0
for p in prices:
    print(f"DEBUG: p={p!r}, type={type(p)}, total={total}")   # 👈 temporary
    total += p
```

> 💡 `{p!r}` shows the "raw" value: `'500'` with quotes if it's a string, `500` without if it's a number. It's a magic tool for spotting type bugs.

### 4. ✂️ Shrink it
Comment out parts until you find the **smallest** piece of code that still breaks.

### 5. 🦆 Explain it to a rubber duck
Explain your code line by line, out loud, to anything — a duck, a mug, your cat.
Halfway through you'll say *"…and then it adds… oh. OH."* 😅 This really works, and real engineers do it.

### Bugs with no error message (logic bugs) 😈

The scariest bugs don't crash — they just give the **wrong answer**:

```python
# Goal: average of the marks
marks = [80, 90, 70]
total = 0
for m in marks:
    total += m
    average = total / len(marks)
    print(average)        # 🐛 prints 3 times, and the first two are wrong!
```

The fix is indentation: calculate and print **after** the loop. To catch logic bugs, test with small inputs where **you already know the answer**.

---

## 🧠 Part 4: Week 1 Test (10 questions)

Write your answers on paper first. Pass = **8/10**.

**1.** What does this print?
```python
x = "3"
y = 3
print(x * y)
```

**2.** What does this print?
```python
n = 17
if n % 2 == 0:
    print("even")
elif n > 10:
    print("big odd")
else:
    print("small odd")
```

**3.** How many times does `"hi"` print?
```python
for i in range(2, 10, 3):
    print("hi")
```

**4.** What is `nums` at the end?
```python
nums = [3, 1, 2]
nums.append(5)
nums.sort(reverse=True)
nums.pop()
```

**5.** What does this print?
```python
a = [1, 2]
b = a
a.append(3)
print(len(b))
```

**6.** What's `d` at the end?
```python
d = {}
for ch in "banana":
    d[ch] = d.get(ch, 0) + 1
```

**7.** What error, and why?
```python
price = float(input("Price: "))   # user types: abc
```

**8.** What does this print?
```python
words = "the quick brown fox".split()
print(words[-1][::-1].upper())
```

**9.** Spot the bug: the program should stop when the user types "q", but it never stops.
```python
cmd = ""
while cmd != "q":
    command = input("> ")
```

**10.** What's printed?
```python
s = {1, 2, 3}
t = {2, 3, 4}
print(s & t, len(s | t))
```

<details>
<summary>👀 Answers</summary>

1. `333`
2. `big odd`
3. 3 times (i = 2, 5, 8)
4. `[5, 3, 2]` (sorted `[5, 3, 2, 1]`, then `pop()` removes the last item, `1`)
5. `3` — same list
6. `{'b': 1, 'a': 3, 'n': 2}`
7. `ValueError` — "abc" can't become a number
8. `XOF`
9. The input is saved in `command`, but the loop checks `cmd`. `cmd` never changes → infinite loop. Use the same name.
10. `{2, 3} 4`

</details>

**8+?** 🎉 Week 1 = DONE. Now go build the quiz game → [practice.md](practice.md)
**Under 8?** Go back to the day of each wrong answer and redo just that part.
