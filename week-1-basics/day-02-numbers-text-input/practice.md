# Day 2: Practice

## Instructions

- Type every program yourself rather than copying it. Typing the code is how the syntax becomes familiar.
- Work on each exercise for at least 20 minutes before opening a hint.
- The hints point to the relevant tool or idea; they are not solutions.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on, and run it with `python ex1.py`.
- In the sample runs, the text after a prompt (for example `Sana` after `What is your name? `) is what the user types.

---

## Level 1: Fundamentals

### Exercise 1: Identify the type

Without running any code, write down the data type of each value below. Then verify each answer with `print(type(...))`.

```
42      "42"     42.0     True     "True"     7 / 7     7 // 7
```

<details><summary>Hint</summary>

A value in quotes is always a `str`, whatever characters it contains. `/` always returns a `float`, even when the result is whole, as in `7 / 7`.
</details>

---

### Exercise 2: Greeting program

Ask the user for their name and their favourite food, and print a reply in this format:

```
What is your name? Sana
Favourite food? momos
Hello Sana. Momos is a good choice.
```

The food name must start with a capital letter, even when the user types it in lowercase.

<details><summary>Hint</summary>

One string method from the lesson returns a copy with the first letter of each word in uppercase.
</details>

---

### Exercise 3: Minutes to hours

Ask the user for a whole number of minutes and display it as hours and minutes.

```
Minutes: 200
200 minutes = 3h 20m
```

<details><summary>Hint</summary>

`// 60` gives the complete hours, and `% 60` gives the remaining minutes.
</details>

---

## Level 2: Application

### Exercise 4: Email normaliser

Ask the user for an email address. Remove the whitespace at both ends, convert it to lowercase and print the result. Then print `True` or `False` depending on whether it contains `@`. This is the kind of normalisation a sign-up form performs before checking whether an account already exists.

```
Email:    Arjun.M@GMAIL.com  
Clean email: arjun.m@gmail.com
Contains @? True
```

<details><summary>Hint</summary>

Chain the methods: `text.strip().lower()`. The expression `"@" in text` evaluates to `True` or `False`.
</details>

---

### Exercise 5: Age in days

Ask the user for their age in whole years. Print the approximate number of days, hours and minutes they have lived, using 365 days per year, with commas as thousands separators.

```
Your age: 24
You have lived about:
  8,760 days
  210,240 hours
  12,614,400 minutes
```

<details><summary>Hint 1</summary>

`input()` returns a string. Convert it with `int()` before calculating.
</details>

<details><summary>Hint 2</summary>

The format specifier `{number:,}` in an f-string adds the thousands separators.
</details>

---

### Exercise 6: Discount calculator

Ask the user for a price and a discount percentage. Print the amount saved and the final price, each with two decimal places and thousands separators.

```
Price (Rs.): 2499
Discount (%): 35
You save: Rs. 874.65
You pay : Rs. 1,624.35
```

<details><summary>Hint</summary>

Amount saved = price × discount ÷ 100. Prices can have a fractional part, so convert the input with `float()`.
</details>

---

## Level 3: Challenge

### Exercise 7: Password check

Ask the user for a password and print:

- the number of characters in it
- `True` or `False`: does it have at least 8 characters?
- `True` or `False`: does it contain the word "password" in any combination of upper and lower case (for example `PassWord`)?

```
Password: MyPassWord99
Length: 12
At least 8 characters? True
Contains 'password'? True
```

<details><summary>Hint 1</summary>

`len(text) >= 8` evaluates to `True` or `False`. `>=` is the "greater than or equal to" comparison operator, covered in detail on Day 3.
</details>

<details><summary>Hint 2</summary>

`in` is case-sensitive. Convert the password to lowercase before testing for `"password"`.
</details>

---

### Exercise 8: Initials

Ask the user for a first name and a last name. Print the initials in uppercase, each followed by a full stop.

```
First name: virat
Last name: kohli
Initials: V.K.
```

<details><summary>Hint 1</summary>

`name[0]` returns the first character of a string, because positions are counted from `0`. This is called indexing, and Day 5 covers it in detail.
</details>

<details><summary>Hint 2</summary>

Take the first character, then convert it to uppercase with a string method.
</details>

---

## Project: Bill Splitter

Write `my-code/bill_splitter.py`, a script that splits a restaurant bill between several people after adding GST and a tip.

**Requirements:**

- [ ] Ask for the bill amount, the tip percentage and the number of people
- [ ] Add 5% GST to the bill
- [ ] Work out the tip on the bill plus GST
- [ ] Show every amount with `Rs.`, two decimal places and commas
- [ ] Show the result as a receipt with a border at the top and bottom

**Sample run:**

```
BILL SPLITTER
Bill amount (Rs.): 1850
Tip (%): 10
How many people? 4
=============================
Bill        : Rs. 1,850.00
GST (5%)    : Rs. 92.50
Tip (10%)   : Rs. 194.25
-----------------------------
Total       : Rs. 2,136.75
Each pays   : Rs. 534.19
=============================
```

**Optional extension:** Also show each person's share rounded **up** to the next whole rupee (Rs. 535). `round()` cannot do this. Look up `math.ceil` in the official Python documentation; finding the right function in the documentation is a routine part of professional work.

---

## Completion Checklist

- [ ] All 8 exercises done, or tried for 20 minutes each with the hints
- [ ] Bill splitter project done and tested with the sample values
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For feedback, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 2 review" and paste your code.

Next: [Day 3: Making Decisions](../day-03-decisions/lesson.md)
