# Day 6: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for 20 minutes before opening a hint.
- No full solutions are provided. The hints point you in the right direction only.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each file with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: A profile dictionary

Create a dictionary about yourself with five keys: `name`, `city`, `age`, `skills` and `goal`. The value of `skills` must be a **list**. Then:

1. Print your name and your **first** skill.
2. Add a new key `"day"` with the value `6`.
3. Append a new skill to the skills list.
4. Print the whole dictionary, one `key: value` pair per line.

<details>
<summary>Hint</summary>

`me["skills"]` evaluates to a list, so you can call `.append()` on it directly: the lookup returns the list, and the method is applied to that list. To print one pair per line, iterate over `.items()`.

</details>

---

### Exercise 2: Tea stall menu

```python
menu = {"chai": 20, "coffee": 40, "samosa": 15, "maggi": 50}
```

Ask the user what they want. If the item is on the menu, print its price. If it is not, print `Sorry, that item is not on the menu.`

Extension: ask for a quantity and print the total price.

<details>
<summary>Hint</summary>

Use a membership test with `in` first, or call `.get()` and check whether the result is `None`. Normalise the input with `.strip().lower()` so that `" Chai "` also matches.

</details>

---

### Exercise 3: Unique visitors

```python
visits = ["riya", "arjun", "riya", "sana", "arjun", "riya", "dev"]
```

Print the total number of visits, the number of **unique** visitors, and their names in alphabetical order.

Expected output:

```
Total visits: 7
Unique visitors: 4
Names: ['arjun', 'dev', 'riya', 'sana']
```

<details>
<summary>Hint</summary>

A set removes duplicates. `sorted()` accepts a set and returns a new list in sorted order.

</details>

---

## Level 2: Application

### Exercise 4: Letter frequency

Ask the user for a word or sentence. Count how many times each letter appears, ignoring spaces and ignoring case. Print the counts from most frequent to least frequent.

Expected output:

```
Text: Hello World
l: 3
o: 2
h: 1
e: 1
w: 1
r: 1
d: 1
```

<details>
<summary>Hint 1</summary>

Use the counting pattern: `counts[ch] = counts.get(ch, 0) + 1`. Skip spaces with `continue`. Convert the text to lowercase before counting.

</details>

<details>
<summary>Hint 2</summary>

To sort a dictionary by its values, use the same approach as the expense analyzer in the lesson: `sorted(d.items(), key=lambda pair: pair[1], reverse=True)`. Letters with equal counts keep the order in which they first appeared, because `sorted()` is **stable**: it never reorders items that compare as equal.

</details>

---

### Exercise 5: Student report

```python
students = [
    {"name": "Riya", "marks": [88, 92, 79]},
    {"name": "Arjun", "marks": [65, 70, 58]},
    {"name": "Sana", "marks": [95, 98, 91]},
]
```

For each student, print the name, the average mark rounded to one decimal place, and `PASS` if the average is 60 or more, otherwise `FAIL`. Then print the name of the student with the highest average.

Expected output:

```
Riya   86.3  PASS
Arjun  64.3  PASS
Sana   94.7  PASS
Topper: Sana
```

<details>
<summary>Hint 1</summary>

`student["marks"]` is a list, so the average is `sum(...) / len(...)`. Use the format specifier `:.1f` for one decimal place and `:<6` to align the names.

</details>

<details>
<summary>Hint 2</summary>

To find the topper, keep two variables, the best average so far and the matching name, and update both whenever you find a higher average. This is the same approach as finding the longest word on Day 5.

</details>

---

### Exercise 6: Skill-gap checker

```python
my_skills = {"python", "excel", "sql", "communication"}
jobs = {
    "Data Analyst": {"python", "sql", "excel", "power bi"},
    "AI Engineer": {"python", "llm", "rag", "fastapi", "docker"},
    "Backend Dev": {"python", "sql", "fastapi", "docker", "git"},
}
```

For each job, print how many of its required skills you have, the match percentage, and the skills that are missing.

Expected output:

```
Data Analyst: 3/4 match (75%), missing: {'power bi'}
AI Engineer: 1/5 match (20%), missing: {'llm', 'rag', 'fastapi', 'docker'}
Backend Dev: 2/5 match (40%), missing: {'fastapi', 'docker', 'git'}
```

The order of items inside each printed set may differ on your computer. That is expected, because sets are unordered.

<details>
<summary>Hint</summary>

Iterate over `jobs.items()`. For each job, the intersection (`&`) gives the skills you have and the difference (`-`) gives the skills you lack. `len()` works on sets. The format specifier `:.0%` turns `0.75` into `75%`.

</details>

---

## Level 3: Challenge

### Exercise 7: Reading an API response

This is a simplified version of the data a weather API returns. Do not change the data; only read it.

```python
weather = {
    "city": "Hyderabad",
    "current": {"temp_c": 31.5, "condition": "Sunny", "humidity": 40},
    "forecast": [
        {"day": "Mon", "max": 33, "min": 22, "rain_chance": 10},
        {"day": "Tue", "max": 30, "min": 21, "rain_chance": 70},
        {"day": "Wed", "max": 28, "min": 20, "rain_chance": 90},
    ],
}
```

Expected output:

```
Hyderabad: 31.5°C, Sunny (humidity 40%)
Mon: 22-33°C  Dry
Tue: 21-30°C  Rain likely, carry an umbrella
Wed: 20-28°C  Rain likely, carry an umbrella
Hottest day: Mon (33°C)
```

Print `Rain likely, carry an umbrella` when the rain chance is **50% or more**. Otherwise print `Dry`.

<details>
<summary>Hint 1</summary>

`weather["current"]["temp_c"]` is a chained lookup two levels deep. `weather["forecast"]` is a list of dictionaries that you can iterate over.

</details>

<details>
<summary>Hint 2</summary>

For the hottest day, keep track of the highest `max` value seen so far and the day it belongs to, and update both inside the loop.

</details>

---

### Exercise 8: Two-way translator

```python
eng_to_hindi = {"hello": "namaste", "thanks": "dhanyavaad", "water": "paani", "friend": "dost"}
```

1. Build a **reversed** dictionary (Hindi to English) using a loop.
2. Ask the user for a sentence. Translate each word you know and keep each unknown word unchanged. The translation must work in **both** directions.

Expected output:

```
Sentence: hello my dost
Translated: namaste my friend
```

<details>
<summary>Hint 1</summary>

To reverse the dictionary, iterate over `.items()` and assign `new_dict[value] = key`. This works here because every value is unique; if two keys shared a value, one pair would be lost.

</details>

<details>
<summary>Hint 2</summary>

For each word, look it up in the first dictionary, then in the second, and otherwise keep the word as it is. Collect the results in a list and combine them with `" ".join()`.

</details>

---

## Project: Contact Book

Build `my-code/contact_book.py`. Store the contacts in a dictionary that maps each **name** to a **dictionary of details**:

```python
contacts = {
    "riya": {"phone": "98765-43210", "email": "riya@mail.com", "city": "Pune"},
}
```

The program shows this menu repeatedly until the user quits:

```
CONTACT BOOK
1. Add contact
2. Search contact
3. Update phone
4. Delete contact
5. Show all
6. Stats
7. Quit
```

### Requirements

- [ ] Names are stored in lowercase and displayed in title case (`riya` is shown as `Riya`)
- [ ] **Add:** if the name already exists, print `Riya already exists.` and do not overwrite it
- [ ] **Search:** print all details of the contact, or `Not found.`
- [ ] **Update phone** and **Delete:** handle names that do not exist without raising an exception
- [ ] **Show all:** list contacts in alphabetical order, with the columns aligned
- [ ] **Stats:** print the total number of contacts and the number of contacts per city (use the counting pattern)
- [ ] Email is optional: if it is missing, display `-` (use `.get()` with a default value)

### Sample run

Part of a sample run, after two more contacts have been added:

```
Choose: 6
3 contacts
   Pune: 2
   Delhi: 1
Choose: 2
Name: RIYA
Name : Riya
Phone: 98765-43210
Email: riya@mail.com
City : Pune
```

### Extension

Search by **part** of a name: typing `ri` finds both `Riya` and `Rishi`. Iterate over the keys and use the `in` operator on strings, which tests whether one string is a substring of another.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with hints
- [ ] Contact book built and tested with unexpected input (empty names, unknown names, repeated names)
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send `Day 6 review` together with your code.

Next: [Day 7: Review, Exceptions and Debugging](../day-07-review/lesson.md)
