# Day 2: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before you open a hint.
- There are hints, not full solutions. The code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.
- In the sample runs, the text after a prompt (for example `Sana` after `What is your name? `) is what the user types.

---

## Level 1: Fundamentals

### Exercise 1: Identify the type

Without running any code, write down the data type of each value below. Then check each answer with `print(type(...))`.

```
42      "42"     42.0     True     "True"     7 / 7     7 // 7
```

<details><summary>Hint</summary>

A value in quotes is always a `str`, whatever is inside. `/` always gives a `float`, even when the answer is whole, as in `7 / 7`.
</details>

---

### Exercise 2: Greeting program

Ask the user for their name and their favourite food. Show a reply like this:

```
What is your name? Sana
Favourite food? momos
Hello Sana. Momos is a good choice.
```

The food starts with a capital letter, even though the user typed it in lowercase.

<details><summary>Hint</summary>

One string method from the lesson gives a copy with the first letter of each word in capitals.
</details>

---

### Exercise 3: Minutes to hours

Ask the user for a whole number of minutes. Show it as hours and minutes.

```
Minutes: 200
200 minutes = 3h 20m
```

<details><summary>Hint</summary>

`// 60` gives the whole hours. `% 60` gives the minutes left over.
</details>

---

## Level 2: Application

### Exercise 4: Email normaliser

Ask the user for an email address. Remove the spaces at both ends, make it lowercase, and show the result. Then show `True` or `False`: does it contain `@`?

```
Email:    Arjun.M@GMAIL.com  
Clean email: arjun.m@gmail.com
Contains @? True
```

<details><summary>Hint</summary>

Chain the methods: `text.strip().lower()`. `"@" in text` gives `True` or `False`.
</details>

---

### Exercise 5: Age in days

Ask the user for their age in whole years. Show roughly how many days, hours and minutes they have lived (use 365 days in a year). Put commas between thousands.

```
Your age: 24
You have lived about:
  8,760 days
  210,240 hours
  12,614,400 minutes
```

<details><summary>Hint 1</summary>

`input()` gives a string. Turn it into an integer with `int()` before you calculate.
</details>

<details><summary>Hint 2</summary>

`{number:,}` in an f-string adds the commas.
</details>

---

### Exercise 6: Discount calculator

Ask the user for a price and a discount percentage. Show the amount saved and the final price, each with two decimal places and commas.

```
Price (Rs.): 2499
Discount (%): 35
You save: Rs. 874.65
You pay : Rs. 1,624.35
```

<details><summary>Hint</summary>

Amount saved = price times discount, divided by 100. Prices can have decimals, so use `float()` on the input.
</details>

---

## Level 3: Challenge

### Exercise 7: Password check

Ask the user for a password. Show:

- the number of characters in it
- `True` or `False`: does it have at least 8 characters?
- `True` or `False`: does it contain the word "password", in any mix of capital and small letters (for example `PassWord`)?

```
Password: MyPassWord99
Length: 12
At least 8 characters? True
Contains 'password'? True
```

<details><summary>Hint 1</summary>

`len(text) >= 8` gives `True` or `False`. `>=` means "greater than or equal to". You will learn more about it on Day 3.
</details>

<details><summary>Hint 2</summary>

`in` cares about capital letters. Make the password lowercase before you check for `"password"`.
</details>

---

### Exercise 8: Initials

Ask the user for a first name and a last name. Show the initials in capitals, each followed by a full stop.

```
First name: virat
Last name: kohli
Initials: V.K.
```

<details><summary>Hint 1</summary>

`name[0]` gives the first character of a string. Positions start at `0`, not `1`. You will learn more about this (indexing) on Day 5.
</details>

<details><summary>Hint 2</summary>

Take the first character, then make it a capital with a string method.
</details>

---

## Project: Bill Splitter

You and your friends ordered food and want to split the bill. Write `my-code/bill_splitter.py`.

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

**Optional extension:** Also show each person's share rounded **up** to the next whole rupee (Rs. 535). `round()` cannot do this. Look up `math.ceil` in the Python documentation. Finding the right function in the documentation is a useful skill.

---

## Completion Checklist

- [ ] All 8 exercises done, or tried for 20 minutes each with the hints
- [ ] Bill splitter project done and tested with the sample values
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

To get feedback, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 2 review" and paste your code.

Next: [Day 3: Making Decisions](../day-03-decisions/lesson.md)
