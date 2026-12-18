# Day 1 — Hello, Python 👋

> Today you write your first real programs, and you learn the most-used idea in all of coding: **variables**.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** what code is, `print()`, comments, variables, f-strings  **🛠️ You'll build:** a profile card

---

## 🧠 The Big Idea: Code Is a Recipe

A recipe says:
1. Boil water
2. Add Maggi
3. Wait 2 minutes

A computer is like a cook who is **super fast** but **zero smart**. It does *exactly* what you write, top to bottom, line by line. No guessing.

**Python** is the language you write the recipe in. It's popular because it reads almost like English. That's also why it's the #1 language for AI.

---

## 1. Your First Program: `print()`

`print()` shows something on the screen.

Make a file `my-code/hello.py`, type this, and save:

```python
print("Hello, world!")
print("I am learning Python.")
print("In 30 days I'll be dangerous. 😎")
```

Run it in the terminal (from inside `my-code`):

```powershell
python hello.py
```

Output:
```
Hello, world!
I am learning Python.
In 30 days I'll be dangerous. 😎
```

**What just happened?**

| Part | Meaning |
|---|---|
| `print` | a **function** — a built-in command that does a job (here: show text) |
| `( )` | the brackets hold what you give to the function |
| `"Hello, world!"` | a **string** — text inside quotes |

> 💡 Quotes can be `"double"` or `'single'`. Both work. Just use the same one at the start and end.

### print() can do more

```python
print("Virat", "Kohli")              # two things → printed with a space between
print("2026", "12", "18", sep="-")   # sep = what goes BETWEEN things
print("Loading", end="...")          # end = what goes at the END (normally a new line)
print("done!")
```

Output:
```
Virat Kohli
2026-12-18
Loading...done!
```

> 🤔 **Predict first:** What does `print("A", "B", "C", sep="")` print? Type it and check.

---

## 2. Comments: Notes for Humans

Anything after `#` is ignored by Python. It's a note for *you* (or your future teammate).

```python
# This program greets the user
print("Welcome!")   # this line shows a welcome message
```

**Good comments explain WHY, not WHAT.**

```python
# ❌ bad:  print the price
# ✅ good: price includes 18% GST because the client asked for it
```

> 🔧 **Pro tip:** Comment out a line to "switch it off" while testing: `# print("debug")`

---

## 3. Variables: Labelled Boxes 📦

A **variable** is a box with a name tag. You put a value inside, and use the name to get it back.

```python
name = "Riya"
age = 24
city = "Hyderabad"

print(name)
print(age)
print(city)
```

Read `name = "Riya"` as: **"put "Riya" into a box called `name`"**.
The `=` sign does **not** mean "equal" like in math. It means **"store"**.

### 🌍 Real world: Your Instagram profile is just variables

```python
username = "riya.codes"
followers = 1520
following = 310
is_verified = False
bio = "Learning Python 🐍 | Chai lover ☕"
```

Every app you use is full of variables like these. Instagram has *billions* of them.

### Boxes can be changed

```python
followers = 1520
print(followers)

followers = 1521          # someone new followed you!
print(followers)

followers = followers + 1 # take the old value, add 1, store it back
print(followers)
```

Output:
```
1520
1521
1522
```

> 🧠 `followers = followers + 1` looks weird in math, but in Python it means:
> **"take what's in the box, add 1, put the result back in the box."**

### Copying a value

```python
a = 10
b = a      # b gets a copy of the value 10
a = 99
print(b)   # still 10!
```

`b` took the value **at that moment**. Changing `a` later doesn't change `b`.

---

## 4. Naming Rules (Python will yell if you break these)

| ✅ Allowed | ❌ Not allowed | Why |
|---|---|---|
| `user_name` | `user name` | no spaces |
| `price2` | `2price` | can't start with a number |
| `_total` | `total-cost` | `-` means minus |
| `city` | `class`, `if`, `for` | these are Python's own words |

**Python style (called "snake_case"):** small letters, words joined by `_`

```python
total_price = 499      # ✅ Pythonic
TotalPrice = 499       # works, but not Python style
tp = 499               # works, but what is "tp"?? Use clear names.
```

> ⚠️ Names are **case-sensitive**: `Name`, `name` and `NAME` are 3 different boxes.

---

## 5. f-strings: Mixing Text and Variables ✨

You'll use this **every single day** as a programmer.

Put an `f` before the quotes, and put variables inside `{ }`:

```python
name = "Riya"
followers = 1520

print(f"{name} has {followers} followers")
```

Output:
```
Riya has 1520 followers
```

You can even do math inside `{ }`:

```python
price = 250
qty = 3
print(f"Total: ₹{price * qty}")
```

Output:
```
Total: ₹750
```

### Without f-strings (the old, messy way)

```python
print("Total: ₹" + str(price * qty))   # works, but ugly and easy to break
```

f-strings are cleaner. Use them.

---

## 6. Putting It All Together

```python
# 🎮 Gamer profile card
player = "ShadowNinja"
level = 42
coins = 1500
rank = "Diamond"

print("=" * 30)                 # repeat "=" 30 times — a cool trick!
print(f"🎮 Player : {player}")
print(f"⭐ Level  : {level}")
print(f"💰 Coins  : {coins}")
print(f"🏆 Rank   : {rank}")
print("=" * 30)
```

Output:
```
==============================
🎮 Player : ShadowNinja
⭐ Level  : 42
💰 Coins  : 1500
🏆 Rank   : Diamond
==============================
```

> 🤯 `"=" * 30` repeats the text 30 times. Try `"ha" * 5`.

---

## ⚠️ Common Mistakes (everyone makes these on Day 1)

| Mistake | Error you'll see | Fix |
|---|---|---|
| `Print("hi")` | `NameError: name 'Print' is not defined` | Python is case-sensitive → `print` |
| `print("hi)` | `SyntaxError: unterminated string literal` | close the quote → `"hi"` |
| `print(name)` before `name = ...` | `NameError: name 'name' is not defined` | create the box **before** using it |
| `print "hi"` | `SyntaxError` | brackets needed → `print("hi")` |
| `print("Hi {name}")` | prints `{name}` literally | forgot the `f` → `f"Hi {name}"` |
| `print(" hello")` with a space before `print` | `IndentationError` | lines must start at the left edge (for now) |

> 🔨 **Break it on purpose:** Make each mistake above in a test file. Read the error. Now you'll recognize it forever.

---

## 📌 Cheat Sheet

```python
print("text")                    # show text
print("a", "b", sep="-")         # a-b
print("no newline", end="")      # stay on same line
# comment                        # ignored by Python
name = "Riya"                    # create variable
count = count + 1                # update variable
print(f"Hi {name}!")             # f-string
print("-" * 20)                  # repeat text
```

Run a file: `python filename.py`

---

## ✅ Quiz (no peeking — answer first, then open)

**1.** What does this print?
```python
x = 5
x = x + 2
print(x)
```

**2.** Which variable name is **valid**? `my score` · `2nd_place` · `top_score` · `for`

**3.** What does this print?
```python
a = "Hi"
b = a
a = "Bye"
print(b)
```

**4.** What's wrong here? `print(f"I live in {City}")` when you wrote `city = "Pune"`

**5.** What does `print("ab" * 3, end="!")` show?

<details>
<summary>👀 Answers</summary>

1. `7`
2. `top_score` (no spaces, can't start with a number, `for` is a Python word)
3. `Hi` — `b` got the value before `a` changed
4. `City` ≠ `city`. Names are case-sensitive → `NameError`
5. `ababab!`

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
