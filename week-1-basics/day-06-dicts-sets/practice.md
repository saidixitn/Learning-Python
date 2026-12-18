# Day 6: Practice

## Instructions

- Type the code yourself rather than copying it; writing it out is how the syntax becomes familiar.
- Work on each exercise for about 20 minutes before opening a hint.
- The page gives hints, not full solutions.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on, and run each file with `python ex1.py`.

---

## Level 1: Fundamentals

### Exercise 1: A profile dictionary

Create a dictionary named `me` with five keys: `name`, `city`, `age`, `skills` and `goal`. The value of `skills` must be a **list**. Then:

1. Print your name and your **first** skill.
2. Add a new key `"day"` with the value `6`.
3. Append a new skill to the skills list.
4. Print the whole dictionary, one `key: value` pair per line.

Expected output (with your own details):

```
Arjun knows python
name: Arjun
city: Bengaluru
age: 24
skills: ['python', 'sql', 'git']
goal: AI Engineer
day: 6
```

<details>
<summary>Hint</summary>

`me["skills"]` gives a list, so you can call `.append()` on it directly. To print one pair per line, loop over `.items()`.

</details>

---

### Exercise 2: Tea stall menu

A price lookup with input validation, the same logic a point-of-sale system uses.

```python
menu = {"chai": 20, "coffee": 40, "samosa": 15, "maggi": 50}
```

Ask the user for an item with the prompt `Order: `. If the item is on the menu, print its price. If not, print `Sorry, that item is not on the menu.`

Sample runs:

```
Order: Chai
chai costs Rs. 20
```

```
Order: pizza
Sorry, that item is not on the menu.
```

Extension: ask for a quantity and print the total price.

<details>
<summary>Hint</summary>

Check with `in` first, or use `.get()` and test whether the result `is None`. Clean the input with `.strip().lower()` so that `" Chai "` also matches.

</details>

---

### Exercise 3: Unique visitors

Distinguishing total events from unique users is a standard web-analytics metric.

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

A set removes duplicates. `sorted()` takes a set and returns a sorted list.

</details>

---

## Level 2: Application

### Exercise 4: Letter frequency

Character and word frequencies are the first statistics computed in most text analysis.

Ask the user for text with the prompt `Text: `. Count how many times each letter appears, ignoring spaces and letter case. Print the counts from most to least frequent.

Sample run:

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

Convert the text to lowercase first, then apply the counting pattern: `counts[letter] = counts.get(letter, 0) + 1`. Skip spaces with `continue`.

</details>

<details>
<summary>Hint 2</summary>

To sort by count, use the same call as the expense analyzer in the lesson: `sorted(counts.items(), key=lambda pair: pair[1], reverse=True)`. Letters with equal counts stay in the order they first appeared, because `sorted()` is stable: it never reorders items that compare equal.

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

For each student, print the name, the average mark (one decimal place), and `PASS` if the average is 60 or more, otherwise `FAIL`. Then print the name of the student with the highest average.

Expected output:

```
Riya   86.3  PASS
Arjun  64.3  PASS
Sana   94.7  PASS
Topper: Sana
```

<details>
<summary>Hint 1</summary>

`student["marks"]` is a list, so the average is `sum(...) / len(...)`. Use `:.1f` for one decimal place and `:<6` to align the names.

</details>

<details>
<summary>Hint 2</summary>

For the topper, keep two variables: the highest average so far and the corresponding name. Update both whenever a higher average appears, as with the longest word on Day 5.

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

For each job, print how many of its skills you have, the match percentage, and the missing skills in alphabetical order.

Expected output:

```
Data Analyst: 3/4 match (75%), missing: power bi
AI Engineer: 1/5 match (20%), missing: docker, fastapi, llm, rag
Backend Dev: 2/5 match (40%), missing: docker, fastapi, git
```

<details>
<summary>Hint</summary>

Loop over `jobs.items()`. For each job, `&` gives the required skills you have and `-` gives those you lack. `len()` works on sets, `", ".join(sorted(missing))` converts a set into sorted, comma-separated text, and `:.0%` formats `0.75` as `75%`.

</details>

---

## Level 3: Challenge

### Exercise 7: Reading an API response

The data below is a simplified response from a weather API. Treat it as read-only: the task is to extract values from it, not to modify it.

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

Print `Rain likely, carry an umbrella` when `rain_chance` is **50 or more**. Otherwise print `Dry`.

<details>
<summary>Hint 1</summary>

`weather["current"]["temp_c"]` is a lookup two levels deep. `weather["forecast"]` is a list of dictionaries, so it can be iterated over directly.

</details>

<details>
<summary>Hint 2</summary>

For the hottest day, track the highest `max` value so far and its day in two variables, and update both inside the loop.

</details>

---

### Exercise 8: Two-way translator

```python
eng_to_hindi = {"hello": "namaste", "thanks": "dhanyavaad", "water": "paani", "friend": "dost"}
```

1. Use a loop to build `hindi_to_eng`, the same dictionary reversed.
2. Ask the user for a sentence with the prompt `Sentence: `. Translate each known word, English or Hindi, into the other language. Keep unknown words unchanged.

Sample run:

```
Sentence: hello my dost
Translated: namaste my friend
```

<details>
<summary>Hint 1</summary>

To invert the dictionary, loop over `.items()` and assign `hindi_to_eng[hindi] = english`. This works only because every value is unique; if two keys shared a value, one pair would be overwritten.

</details>

<details>
<summary>Hint 2</summary>

For each word, look it up in the first dictionary, then in the second, and otherwise keep it unchanged. Collect the results in a list and join them with `" ".join()`.

</details>

---

## Project: Contact Book

Build `my-code/contact_book.py`, a menu-driven program that stores, searches and updates contacts. Store the contacts in a dictionary that maps each **name** to a **dictionary of details**, a nested structure that mirrors how a user record is returned by an API:

```python
contacts = {
    "riya": {"phone": "98765-43210", "email": "riya@mail.com", "city": "Pune"},
}
```

The program shows this menu and asks `Choose: ` until the user quits:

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

- [ ] Names are stored in lowercase and shown with a capital first letter (`riya` is shown as `Riya`)
- [ ] **Add:** asks for name, phone, email and city. If the name already exists, print `Riya already exists.` and do not overwrite it
- [ ] **Search:** print all details of the contact, or `Not found.`
- [ ] **Update phone** and **Delete:** print `Not found.` for unknown names instead of crashing
- [ ] **Show all:** list contacts in alphabetical order, with the columns lined up
- [ ] **Stats:** print the number of contacts and the number per city (use the counting pattern)
- [ ] Email is optional: if it is missing, show `-` (use `.get()` with a default)
- [ ] Any other menu choice prints `Please choose 1 to 7.`

### Sample run

An excerpt from a sample run, after two more contacts were added (the menu output is omitted):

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

Support search by **part** of a name: typing `ri` finds both `Riya` and `Rishi`. Loop over the keys and use `in` on strings, which tests for a substring: `"ri" in "rishi"` is `True`.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with the hints
- [ ] Contact book built and tested with bad input (empty names, unknown names, repeated names)
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) the message `Day 6 review` followed by your code.

Next: [Day 7: Review, Exceptions and Debugging](../day-07-review/lesson.md)
