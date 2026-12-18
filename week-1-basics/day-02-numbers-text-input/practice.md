# Day 2 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

---

## 🟢 Level 1 — Warm Up

### Exercise 1: Type detective 🕵️
Without running it first, **write down** the type of each value. Then check with `type()`.

```python
42      "42"     42.0     True     "True"     7 / 7     7 // 7
```

<details><summary>💡 Hint</summary>

Quotes always mean `str`. And remember: `/` always gives back a float — even `7 / 7`.
</details>

---

### Exercise 2: Greeting bot 🤖
Ask the user for their name and their favourite food. Reply:

```
What's your name? Sana
Favourite food? momos
Hey Sana! Momos? Great choice 😋
```

Notice: the food is shown with a **capital** first letter even though the user typed small letters.

<details><summary>💡 Hint</summary>

There's a string method that capitalizes the first letter of each word. You saw it in the lesson.
</details>

---

### Exercise 3: Minutes to hours ⏰
Ask for a number of minutes. Show it as hours and minutes.

```
Minutes: 200
200 minutes = 3h 20m
```

<details><summary>💡 Hint</summary>

`//` gives the whole hours. `%` gives what's left over.
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Email cleaner 📧
Ask the user for their email. Clean it (no spaces at the ends, all lowercase) and print it.
Also print `True` or `False`: does it contain `@`?

```
Email: "   Arjun.M@GMAIL.com  "
Clean email: arjun.m@gmail.com
Has @? True
```

<details><summary>💡 Hint</summary>

You can chain methods: `x.strip().lower()`. And `in` checks if something is inside a string.
</details>

---

### Exercise 5: Age in days 🎂
Ask for the user's age in years. Print roughly how many **days**, **hours**, and **minutes** they've been alive. Use commas.

```
Your age: 24
You've lived about:
  8,760 days
  210,240 hours
  12,614,400 minutes 🤯
```

<details><summary>💡 Hint 1</summary>

Don't forget: `input()` gives a string. Convert it first.
</details>

<details><summary>💡 Hint 2</summary>

`f"{number:,}"` adds commas.
</details>

---

### Exercise 6: Discount calculator 🛍️
Ask for a product price and a discount %. Show the savings and final price with 2 decimals.

```
Price (₹): 2499
Discount (%): 35
You save: ₹874.65
You pay : ₹1,624.35
```

<details><summary>💡 Hint</summary>

Savings = price × discount ÷ 100. Prices can have decimals → use `float()`.
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Password strength peek 🔐
Ask for a password. Print:
- how many characters it has
- `True`/`False`: is it at least 8 characters?
- `True`/`False`: does it contain the word "password" (in any case — `PassWord` counts too)?

```
Password: MyPassWord99
Length: 12
Long enough? True
Contains 'password'? True  ⚠️ (bad idea!)
```

<details><summary>💡 Hint 1</summary>

`len(x) >= 8` gives `True` or `False`. (`>=` means "greater than or equal" — you'll see it properly tomorrow.)
</details>

<details><summary>💡 Hint 2</summary>

To check "any case", turn the password lowercase **before** using `in`.
</details>

---

### Exercise 8: Initials maker ✍️
Ask for a first name and last name. Print the initials in capitals with dots.

```
First name: virat
Last name: kohli
Initials: V.K.
```

<details><summary>💡 Hint 1</summary>

`name[0]` gives the first character of a string. (Position counting starts at **0**, not 1. You'll learn this properly on Day 5.)
</details>

<details><summary>💡 Hint 2</summary>

Get the first letter, then make it uppercase.
</details>

---

## 🛠️ Mini Build: Bill Splitter 🍕

You and your friends ordered on Zomato. Build `my-code/bill_splitter.py`.

**Must have:**
- [ ] Ask for: bill amount, tip % and number of friends
- [ ] Add 5% GST to the bill
- [ ] Add the tip on top of (bill + GST)
- [ ] Show each person's share with 2 decimals and ₹
- [ ] A neat receipt with borders

**Example run:**
```
🍕 BILL SPLITTER
Bill amount (₹): 1850
Tip (%): 10
How many people? 4
=============================
Bill        : ₹1,850.00
GST (5%)    : ₹92.50
Tip (10%)   : ₹194.25
-----------------------------
Total       : ₹2,136.75
Each pays   : ₹534.19
=============================
```

**⭐ Bonus:** Also show how much each person pays if it's rounded **up** to the next whole rupee (₹535).
*(Hint: search "python math ceil". Looking things up is a real developer skill!)*

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done (or tried for 20 min + hints)
- [ ] Bill splitter built
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub

**Want feedback?** Tell Claude `Day 2 review` and paste your code.

➡️ **Tomorrow:** [Day 3 — Making Decisions](../day-03-decisions/lesson.md)
