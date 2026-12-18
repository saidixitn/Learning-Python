# Day 2 — Numbers, Text & Input 🔢

> Today your programs start **talking back**. You'll do math, play with text, and ask the user questions.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** data types, math operators, string tricks, `input()`, converting types, rounding  **🛠️ You'll build:** a bill splitter

---

## 🔁 Warm-up (from Day 1)

1. What does `=` mean in Python?
2. Fix it: `print("Hi {name}")`
3. What does `print("-" * 5)` show?

<details><summary>👀 Answers</summary>

1. "Store this value in this box" (not "equals")
2. Add `f` → `print(f"Hi {name}")`
3. `-----`
</details>

---

## 🧠 The Big Idea: Every Value Has a Type

In real life you know a phone number is different from a name, and a price is different from a yes/no answer.
Python knows too. Every value has a **type**:

| Type | Name | Examples | Real world |
|---|---|---|---|
| `int` | integer (whole number) | `42`, `-7`, `0` | Instagram likes, cricket runs |
| `float` | decimal number | `3.14`, `99.99` | price ₹149.50, temperature 36.6 |
| `str` | string (text) | `"Riya"`, `"42"` | names, messages, passwords |
| `bool` | true/false | `True`, `False` | Is the user logged in? Is it paid? |

Check any type with `type()`:

```python
print(type(42))        # <class 'int'>
print(type(99.5))      # <class 'float'>
print(type("hello"))   # <class 'str'>
print(type(True))      # <class 'bool'>
print(type("42"))      # <class 'str'>   ← quotes = text, even if it looks like a number!
```

> 🧠 `42` and `"42"` are **totally different**. One is a number you can do math with. The other is just the characters "4" and "2".

---

## 1. Math in Python ➕

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 3` | `10` |
| `-` | subtract | `7 - 3` | `4` |
| `*` | multiply | `7 * 3` | `21` |
| `/` | divide (always gives a float) | `7 / 2` | `3.5` |
| `//` | floor divide (drop the decimal) | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `2 ** 3` | `8` |

### 🌍 Where `//` and `%` are actually useful

```python
# 🎬 A movie is 135 minutes. How many hours and minutes?
minutes = 135
hours = minutes // 60       # 2
left = minutes % 60         # 15
print(f"{hours}h {left}m")  # 2h 15m
```

```python
# 🍕 17 pizza slices, 5 friends. Each gets how many? How many left over?
slices = 17
friends = 5
print(f"Each gets {slices // friends}, {slices % friends} left for you 😋")
```
Output: `Each gets 3, 2 left for you 😋`

> 💡 `number % 2 == 0` is the classic way to check if a number is **even**. You'll use this tomorrow.

### Order of operations (like school math: BODMAS)

```python
print(2 + 3 * 4)      # 14  (multiply first)
print((2 + 3) * 4)    # 20  (brackets first)
```

When in doubt, **add brackets**. They make code clearer for humans too.

### Shortcut operators

```python
score = 10
score += 5     # same as score = score + 5  → 15
score -= 2     # → 13
score *= 2     # → 26
print(score)
```

---

## 2. Rounding Numbers 🎯

```python
price = 1299 / 3
print(price)              # 433.0
print(10 / 3)             # 3.3333333333333335  (ugly!)
print(round(10 / 3, 2))   # 3.33
print(f"{10 / 3:.2f}")    # 3.33  ← the f-string way (most common)
```

`:.2f` inside an f-string means **"show 2 decimal places"**.

```python
amount = 1234567.891
print(f"₹{amount:,.2f}")   # ₹1,234,567.89  ← commas too!
```

> 🤔 You saw `0.1 + 0.2` in some meme? Try `print(0.1 + 0.2)`. You get `0.30000000000000004`.
> Computers store decimals in binary, so tiny errors happen. That's why we **round** when showing money.

---

## 3. Strings: Playing With Text 🔤

### Joining and repeating

```python
first = "Virat"
last = "Kohli"
full = first + " " + last      # join with +
print(full)                    # Virat Kohli
print("Go! " * 3)              # Go! Go! Go!
```

### Length

```python
password = "chai123"
print(len(password))     # 7
```
🌍 Every "password must be 8+ characters" check on the internet uses `len()`.

### String methods (built-in tools)

A **method** is a function that belongs to a value. You call it with a dot: `value.method()`

```python
msg = "  Hello Python World  "

print(msg.upper())          # "  HELLO PYTHON WORLD  "
print(msg.lower())          # "  hello python world  "
print(msg.strip())          # "Hello Python World"   ← removes spaces at both ends
print(msg.replace("Python", "AI"))   # "  Hello AI World  "
print(msg.strip().title())  # "Hello Python World" ← each word capitalized
print(msg.count("o"))       # 3
```

### 🌍 Real world: cleaning messy user input

Users type all kinds of things. Apps clean it before saving:

```python
email = "   Riya.Sharma@Gmail.COM  "
clean_email = email.strip().lower()
print(clean_email)    # riya.sharma@gmail.com
```

You just wrote what every sign-up form does. 🔥

> ⚠️ Strings **never change**. `msg.upper()` gives you a *new* string. To keep it: `msg = msg.upper()`

### Checking what's inside

```python
tweet = "I love Python and chai"
print("Python" in tweet)          # True
print("Java" in tweet)            # False
print(tweet.startswith("I"))      # True
print(tweet.endswith("coffee"))   # False
```

---

## 4. `input()`: Asking the User 🎤

```python
name = input("What's your name? ")
print(f"Nice to meet you, {name}!")
```

Run it → Python **waits** for you to type → press Enter.

```
What's your name? Arjun
Nice to meet you, Arjun!
```

### ⚠️ The #1 beginner trap: `input()` ALWAYS gives a string

```python
age = input("Your age? ")      # user types 24
print(age + 1)                 # 💥 TypeError: can only concatenate str (not "int") to str
```

Why? `age` is `"24"` (text), not `24` (number). You can't add text and a number.

**Fix: convert it.**

```python
age = int(input("Your age? "))     # "24" → 24
print(f"Next year you'll be {age + 1}")
```

---

## 5. Converting Types 🔄

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int()` | whole number | `int("42")` | `42` |
| `float()` | decimal | `float("99.5")` | `99.5` |
| `str()` | text | `str(42)` | `"42"` |
| `bool()` | True/False | `bool(0)` | `False` |

```python
print(int(9.99))       # 9   ← chops off, does NOT round!
print(round(9.99))     # 10
print(int("hello"))    # 💥 ValueError — "hello" isn't a number
```

> 🧠 `int(input(...))` is a pattern you'll type a thousand times. Read it **inside → out**:
> first `input()` gets text, then `int()` turns it into a number.

---

## 6. Putting It All Together: Fuel Cost Calculator ⛽

```python
# Road trip fuel calculator
distance = float(input("Trip distance (km): "))
mileage = float(input("Bike mileage (km per litre): "))
petrol_price = 106.5   # ₹ per litre

litres = distance / mileage
cost = litres * petrol_price

print("-" * 30)
print(f"Petrol needed : {litres:.2f} L")
print(f"Total cost    : ₹{cost:,.2f}")
print("-" * 30)
```

```
Trip distance (km): 350
Bike mileage (km per litre): 45
------------------------------
Petrol needed : 7.78 L
Total cost    : ₹828.33
------------------------------
```

---

## ⚠️ Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Doing math on `input()` directly | `TypeError` | wrap with `int()` or `float()` |
| `int("12.5")` | `ValueError` | use `float()` for decimals |
| `"Age: " + 24` | `TypeError` | use an f-string: `f"Age: {24}"` |
| `name.upper()` but `name` didn't change | no error, just confusion | `name = name.upper()` |
| Expecting `7 / 2` to be `3` | it's `3.5` | use `//` for whole-number division |
| `int(9.99)` expecting 10 | gives `9` | use `round()` |

---

## 📌 Cheat Sheet

```python
type(x)                   # check the type
+ - * /  //  %  **        # math (/ always gives float)
x += 1                    # shortcut update
round(x, 2)               # round to 2 decimals
f"{x:.2f}"                # show 2 decimals
f"{x:,.2f}"               # 1,234.50
len(s)                    # length of string
s.upper() .lower() .strip() .title() .replace(a, b) .count(a)
"word" in s               # True / False
input("Question? ")       # always returns str!
int()  float()  str()     # convert types
```

---

## ✅ Quiz

**1.** What's the result of `17 % 5`?

**2.** What type is `input()`'s answer, always?

**3.** What does this print?
```python
x = "5"
y = 5
print(x * 3, y * 3)
```

**4.** How do you show `3.14159` as `3.14` inside an f-string?

**5.** What's wrong?
```python
city = "  mumbai "
city.strip().title()
print(city)          # expected "Mumbai"
```

<details>
<summary>👀 Answers</summary>

1. `2` (17 = 5×3 + **2**)
2. `str` — always text
3. `555 15` — text repeats, numbers multiply
4. `f"{3.14159:.2f}"`
5. The result wasn't saved. Fix: `city = city.strip().title()`

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
