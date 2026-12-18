# Day 2: Practice

## Instructions

- Type every program yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before you open a hint.
- No full solutions are provided. The hints point you in the right direction; the code is yours to write.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- In the sample runs, the text after a prompt (for example `Sana` after `What is your name? `) is what the user types.

---

## Level 1: Fundamentals

### Exercise 1: Identify the type

Without running any code, write down the data type of each value below. Then check each answer with `type()`.

```python
42      "42"     42.0     True     "True"     7 / 7     7 // 7
```

<details><summary>Hint</summary>

A value in quotes is always a `str`, whatever characters it contains. The `/` operator always returns a `float`, even when the division is exact, such as `7 / 7`.
</details>

---

### Exercise 2: Greeting program

Ask the user for their name and their favourite food. Display a reply in this format:

```
What is your name? Sana
Favourite food? momos
Hello Sana. Momos is a good choice.
```

The food is displayed with a capital first letter, even though the user typed it in lowercase.

<details><summary>Hint</summary>

One of the string methods in the lesson returns a copy of the string with the first letter of each word in uppercase.
</details>

---

### Exercise 3: Minutes to hours

Ask the user for a number of minutes. Display it as hours and minutes.

```
Minutes: 200
200 minutes = 3h 20m
```

<details><summary>Hint</summary>

Floor division (`//`) by 60 gives the whole hours. Modulo (`%`) by 60 gives the minutes that remain.
</details>

---

## Level 2: Application

### Exercise 4: Email normaliser

Ask the user for an email address. Remove the whitespace at both ends, convert it to lowercase, and display the result. Then display `True` or `False` to show whether it contains the `@` character.

```
Email:    Arjun.M@GMAIL.com  
Clean email: arjun.m@gmail.com
Contains @? True
```

<details><summary>Hint</summary>

Use method chaining: `text.strip().lower()`. The membership operator `in` returns a Boolean that tells you whether one string appears inside another.
</details>

---

### Exercise 5: Age in days

Ask the user for their age in years. Display approximately how many days, hours and minutes they have lived. Use a comma as the thousands separator.

```
Your age: 24
You have lived about:
  8,760 days
  210,240 hours
  12,614,400 minutes
```

<details><summary>Hint 1</summary>

`input()` returns a string. Convert it to an integer before you calculate.
</details>

<details><summary>Hint 2</summary>

The format specifier `{number:,}` inserts thousands separators.
</details>

---

### Exercise 6: Discount calculator

Ask the user for a product price and a discount percentage. Display the amount saved and the final price, each with two decimal places.

```
Price (Rs.): 2499
Discount (%): 35
You save: Rs. 874.65
You pay : Rs. 1,624.35
```

<details><summary>Hint</summary>

Amount saved = price multiplied by discount, divided by 100. Prices can contain decimals, so convert the input with `float()`.
</details>

---

## Level 3: Challenge

### Exercise 7: Password check

Ask the user for a password. Display:

- the number of characters in it
- `True` or `False`: does it contain at least 8 characters?
- `True` or `False`: does it contain the word "password" in any combination of upper and lower case (for example `PassWord`)?

```
Password: MyPassWord99
Length: 12
At least 8 characters? True
Contains 'password'? True
```

<details><summary>Hint 1</summary>

`len(text) >= 8` evaluates to `True` or `False`. The comparison operator `>=` means "greater than or equal to". You will study comparison operators on Day 3.
</details>

<details><summary>Hint 2</summary>

The membership operator `in` is case-sensitive. Convert the password to lowercase before you test for `"password"`.
</details>

---

### Exercise 8: Initials

Ask the user for a first name and a last name. Display the initials in uppercase, each followed by a full stop.

```
First name: virat
Last name: kohli
Initials: V.K.
```

<details><summary>Hint 1</summary>

`name[0]` returns the first character of a string. This is called indexing, and positions are counted from `0`, not `1`. You will study indexing on Day 5.
</details>

<details><summary>Hint 2</summary>

First take the first character, then convert it to uppercase with a string method.
</details>

---

## Project: Bill Splitter

You and your friends have ordered food online and want to split the bill. Write the program `my-code/bill_splitter.py`.

**Requirements:**

- [ ] Ask for the bill amount, the tip percentage and the number of people
- [ ] Add 5% GST to the bill
- [ ] Calculate the tip on the bill plus GST
- [ ] Display each person's share with two decimal places and the `Rs.` prefix
- [ ] Display the result as a receipt with a border at the top and bottom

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

**Optional extension:** Also display each person's share rounded **up** to the next whole rupee (Rs. 535). `round()` will not do this. Look up `math.ceil` in the Python documentation or search "python math ceil". Finding the right function in the documentation is a core skill for every developer.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with the hints
- [ ] Bill splitter project completed and tested with the sample values
- [ ] Self-Check in the lesson scored 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

To get feedback, ask [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) for a "Day 2 review" and paste your code.

Next: [Day 3: Making Decisions](../day-03-decisions/lesson.md)
