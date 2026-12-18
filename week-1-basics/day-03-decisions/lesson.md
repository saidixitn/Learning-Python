# Day 3 — Making Decisions 🔀

> Until now your code ran every line, top to bottom. Today your code learns to **choose**.
> This is the moment programs start to feel smart.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** comparisons, `True`/`False`, `if` / `elif` / `else`, `and` / `or` / `not`, nested decisions  **🛠️ You'll build:** a movie ticket counter

---

## 🔁 Warm-up (Days 1–2)

1. What does `input()` always return?
2. What's `20 // 6` and `20 % 6`?
3. Show `price = 49.5` as `₹49.50` using an f-string.

<details><summary>👀 Answers</summary>

1. A string (`str`)
2. `3` and `2`
3. `f"₹{price:.2f}"`
</details>

---

## 🧠 The Big Idea: Every App Is Full of "If"

- **If** your UPI balance is less than the amount → "Payment failed"
- **If** your Swiggy order is ₹199 or more → free delivery
- **If** the password is wrong 3 times → lock the account
- **If** it's raining → Ola shows "high demand" prices

All of this is just `if` in code.

---

## 1. Comparisons: Questions With Yes/No Answers

A comparison asks a question. The answer is always `True` or `False` (a `bool`).

| Operator | Question | Example | Result |
|---|---|---|---|
| `==` | equal? | `5 == 5` | `True` |
| `!=` | not equal? | `5 != 3` | `True` |
| `>` | greater? | `10 > 3` | `True` |
| `<` | less? | `10 < 3` | `False` |
| `>=` | greater or equal? | `18 >= 18` | `True` |
| `<=` | less or equal? | `17 <= 18` | `True` |

```python
age = 20
print(age >= 18)          # True
print("chai" == "Chai")   # False  ← case matters!
```

> ⚠️ **`=` vs `==`** — the most common bug in the world:
> `=` **stores** a value. `==` **asks** "are these equal?"

---

## 2. `if`: Do Something Only When True

```python
order_total = 250

if order_total >= 199:
    print("🎉 Free delivery!")

print("Thanks for ordering")
```

Output:
```
🎉 Free delivery!
Thanks for ordering
```

### The 3 rules of `if`

```python
if order_total >= 199:      # 1. ends with a colon :
    print("Free delivery")  # 2. the inside is indented (4 spaces)
    print("Yay")            #    every indented line belongs to the if
print("Done")               # 3. back to the left edge = outside the if
```

> 🧠 **Indentation is not decoration in Python — it's the rules.**
> The 4 spaces tell Python "this line is inside the `if`". VS Code adds them for you when you press Enter after `:`.

---

## 3. `else`: Otherwise…

```python
balance = 500
amount = 800

if balance >= amount:
    print("✅ Payment successful")
else:
    print("❌ Insufficient balance")
```

Exactly **one** of the two blocks runs. Never both, never neither.

---

## 4. `elif`: More Than Two Choices

`elif` = "else if". Python checks from **top to bottom** and runs the **first** one that's `True`, then skips the rest.

```python
# 🌡️ Weather app message
temp = 38

if temp >= 40:
    print("🔥 Extreme heat. Stay inside!")
elif temp >= 30:
    print("☀️ Hot day. Drink water.")
elif temp >= 20:
    print("🌤️ Nice weather!")
else:
    print("🧥 Grab a jacket.")
```

Output: `☀️ Hot day. Drink water.`

> 🤔 **Predict:** 38 is also `>= 20`. Why doesn't "Nice weather" print too?
> Because once one branch matches, Python **skips all the rest**. Order matters!

### ⚠️ Order bug

```python
marks = 95
if marks >= 40:
    print("Pass")       # ← this runs, and the rest is skipped!
elif marks >= 90:
    print("Distinction")
```

Always put the **most specific / biggest** check first.

---

## 5. `and`, `or`, `not`: Combining Questions

| Word | True when… | Real world |
|---|---|---|
| `and` | **both** sides are true | Login: username correct **and** password correct |
| `or` | **at least one** is true | Discount if student **or** senior citizen |
| `not` | flips True ↔ False | `not is_banned` |

```python
username = "riya"
password = "chai@123"

if username == "riya" and password == "chai@123":
    print("Welcome back, Riya!")
else:
    print("Wrong username or password")
```

```python
age = 67
is_student = False

if is_student or age >= 60:
    print("🎟️ 50% discount applied")
```

```python
is_logged_in = False
if not is_logged_in:
    print("Please log in first")
```

### Range checks, the Python way

```python
age = 25
if 18 <= age <= 60:      # Python lets you chain like math!
    print("Working age")
```

---

## 6. Nested `if`: Decisions Inside Decisions

```python
# 🏧 ATM
pin_correct = True
balance = 3000
withdraw = 5000

if pin_correct:
    if withdraw <= balance:
        print("💸 Take your cash")
    else:
        print("❌ Not enough balance")
else:
    print("🔒 Wrong PIN")
```

> 💡 Don't nest too deep (3+ levels gets confusing). Often `and` makes it flatter and cleaner.

---

## 7. Truthy & Falsy (a cool shortcut)

Python treats some values as `False` in an `if`:

| Falsy (acts like False) | Truthy (acts like True) |
|---|---|
| `0`, `0.0` | any other number |
| `""` (empty string) | any non-empty string |
| `None` | almost everything else |

```python
name = input("Your name: ")
if name:                     # True if they typed something
    print(f"Hi {name}!")
else:
    print("You didn't type anything 😅")
```

🌍 This is how apps check "did the user leave this field empty?"

---

## 8. Bonus: `match` (cleaner for many exact choices)

```python
day = "sat"

match day:
    case "sat" | "sun":
        print("🎉 Weekend!")
    case "mon":
        print("😩 Monday again")
    case _:
        print("💼 Work day")
```

`case _` means "anything else" (like `else`). Use `match` when you compare **one value** to many exact options.

---

## 9. Putting It All Together: Zomato Delivery Fee 🛵

```python
total = float(input("Order total (₹): "))
is_gold = input("Gold member? (yes/no): ").strip().lower() == "yes"
distance = float(input("Distance (km): "))

if is_gold:
    fee = 0
elif total >= 199 and distance <= 5:
    fee = 0
elif distance <= 5:
    fee = 30
else:
    fee = 30 + (distance - 5) * 8

print(f"Delivery fee: ₹{fee:.2f}")
print(f"You pay: ₹{total + fee:.2f}")
```

```
Order total (₹): 150
Gold member? (yes/no): no
Distance (km): 7
Delivery fee: ₹46.00
You pay: ₹196.00
```

> 🤯 Look at line 2: `input(...).strip().lower() == "yes"` gives `True` or `False` directly. Clean, right?

---

## ⚠️ Common Mistakes

| Mistake | Error / problem | Fix |
|---|---|---|
| `if x = 5:` | `SyntaxError` | use `==` to compare |
| Forgot `:` after `if` | `SyntaxError: expected ':'` | add `:` |
| Forgot to indent | `IndentationError: expected an indented block` | 4 spaces inside |
| `if age > 18` when 18 should count | wrong answer for 18 | use `>=` |
| `if choice == "yes" or "y":` | **always** True! | `if choice == "yes" or choice == "y":` |
| Comparing input to a number: `input() == 5` | always False | `int(input()) == 5` |
| Small checks first in `elif` | big cases never reached | biggest/most specific first |

> 🔍 That `or "y"` bug is sneaky. `"y"` by itself is a non-empty string → truthy → always True. Each side of `or` must be a full question.

---

## 📌 Cheat Sheet

```python
==  !=  >  <  >=  <=          # comparisons → True/False
and  or  not                  # combine
18 <= age <= 60               # chained range check

if condition:
    ...
elif other_condition:
    ...
else:
    ...

if text:            # True if not empty
match value:
    case "a" | "b": ...
    case _: ...
```

---

## ✅ Quiz

**1.** What does this print?
```python
x = 15
if x > 10:
    print("A")
elif x > 5:
    print("B")
else:
    print("C")
```

**2.** What's the difference between `=` and `==`?

**3.** This always prints "Yes!" even when the user types "no". Why?
```python
ans = input("Continue? ")
if ans == "yes" or "y":
    print("Yes!")
```

**4.** `True and False` → ?   `True or False` → ?   `not True` → ?

**5.** Is `""` truthy or falsy? What about `"0"`?

<details>
<summary>👀 Answers</summary>

1. `A` — only the first matching branch runs
2. `=` stores a value, `==` compares two values
3. `"y"` alone is always truthy. Fix: `ans == "yes" or ans == "y"`
4. `False`, `True`, `False`
5. `""` is falsy. `"0"` is **truthy** — it's a non-empty string (the character zero)!

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
