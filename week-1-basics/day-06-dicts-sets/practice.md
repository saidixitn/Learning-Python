# Day 6 — Practice 💪

**Rules:** Type everything yourself · Try 20 min before opening a hint · No full answers here, only hints
**Save each exercise** in `my-code/` as `ex1.py`, `ex2.py`, …

---

## 🟢 Level 1 — Warm Up

### Exercise 1: My profile dict 🙋
Make a dictionary about yourself with 5 keys (name, city, age, skills, goal). `skills` should be a **list**.
Then:
1. Print your name and your **first** skill
2. Add a new key `"day"` with the value `6`
3. Add a new skill to the skills list
4. Print the whole dict, one `key: value` per line

<details><summary>💡 Hint</summary>

`me["skills"]` is a list, so you can call `.append()` on it. To print one per line, loop with `.items()`.
</details>

---

### Exercise 2: Chai shop menu ☕
```python
menu = {"chai": 20, "coffee": 40, "samosa": 15, "maggi": 50}
```
Ask the user what they want. If it's on the menu, print the price. If not → "Sorry, we don't have that 😔".
Bonus: ask for quantity and show the total.

<details><summary>💡 Hint</summary>

Check with `in` first, or use `.get()` and check if the result is `None`. Clean the input with `.strip().lower()`.
</details>

---

### Exercise 3: Unique visitors 👥
```python
visits = ["riya", "arjun", "riya", "sana", "arjun", "riya", "dev"]
```
Print the total visits, the number of **unique** visitors, and their names sorted A–Z.

```
Total visits: 7
Unique visitors: 4
Names: ['arjun', 'dev', 'riya', 'sana']
```

<details><summary>💡 Hint</summary>

A set removes duplicates. `sorted()` works on sets too and gives you back a list.
</details>

---

## 🟡 Level 2 — Think

### Exercise 4: Letter frequency 🔤
Ask for a word or sentence. Count how many times each letter appears (ignore spaces, ignore case). Print them sorted from most to least common.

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

<details><summary>💡 Hint 1</summary>

The counting pattern: `counts[ch] = counts.get(ch, 0) + 1`. Skip spaces with `continue`.
</details>

<details><summary>💡 Hint 2</summary>

To sort a dict by value, look at how the expense analyzer did it: `sorted(d.items(), key=lambda pair: pair[1], reverse=True)`.
</details>

---

### Exercise 5: Student report 🎓
```python
students = [
    {"name": "Riya", "marks": [88, 92, 79]},
    {"name": "Arjun", "marks": [65, 70, 58]},
    {"name": "Sana", "marks": [95, 98, 91]},
]
```
For each student, print the name, the average (1 decimal), and "PASS" if the average is 60 or more, else "FAIL". Then print who the topper is.

```
Riya   86.3  PASS
Arjun  64.3  PASS
Sana   94.7  PASS
🏆 Topper: Sana
```

<details><summary>💡 Hint 1</summary>

`student["marks"]` is a list → `sum(...) / len(...)`.
</details>

<details><summary>💡 Hint 2</summary>

To find the topper, keep track of the best average and the best name as you loop (like finding the longest word on Day 5).
</details>

---

### Exercise 6: Skill gap checker 🧩
```python
my_skills = {"python", "excel", "sql", "communication"}
jobs = {
    "Data Analyst": {"python", "sql", "excel", "power bi"},
    "AI Engineer": {"python", "llm", "rag", "fastapi", "docker"},
    "Backend Dev": {"python", "sql", "fastapi", "docker", "git"},
}
```
For each job, print how many skills you have, the match %, and what's missing.

```
Data Analyst: 3/4 match (75%) — missing: {'power bi'}
AI Engineer: 1/5 match (20%) — missing: {'llm', 'rag', 'fastapi', 'docker'}
Backend Dev: 2/5 match (40%) — missing: {'fastapi', 'docker', 'git'}
```
(Set order may differ — that's fine.)

<details><summary>💡 Hint</summary>

Loop with `.items()`. For each job: `&` gives skills you have, `-` gives what's missing. `len()` works on sets.
</details>

---

## 🔴 Level 3 — Challenge

### Exercise 7: Reading an API response 🌦️
This is what a real weather API sends back (simplified). **Don't change the data**, just read it.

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

Print:
```
📍 Hyderabad: 31.5°C, Sunny (humidity 40%)
Mon: 22–33°C  ☀️
Tue: 21–30°C  🌧️ carry an umbrella
Wed: 20–28°C  🌧️ carry an umbrella
Hottest day: Mon (33°C)
```
Show 🌧️ + umbrella when rain chance is **50% or more**, otherwise ☀️.

<details><summary>💡 Hint 1</summary>

`weather["current"]["temp_c"]` digs two levels deep. `weather["forecast"]` is a list you can loop over.
</details>

<details><summary>💡 Hint 2</summary>

For the hottest day, keep track of the highest `max` you've seen and which day it was.
</details>

---

### Exercise 8: Two-way translator 🔁
```python
eng_to_hindi = {"hello": "namaste", "thanks": "dhanyavaad", "water": "paani", "friend": "dost"}
```
1. Build a **reversed** dict (Hindi → English) using a loop.
2. Ask the user for a sentence. Translate each word if you know it; keep it as-is if you don't. It should work in **both** directions.

```
Sentence: hello my dost
Translated: namaste my friend
```

<details><summary>💡 Hint 1</summary>

To reverse: loop over `.items()` and do `new_dict[value] = key`.
</details>

<details><summary>💡 Hint 2</summary>

For each word: check the first dict, then the second, else keep the word. Collect the results in a list and `" ".join()` them.
</details>

---

## 🛠️ Mini Build: Contact Book App 📇

Build `my-code/contact_book.py`. Contacts are stored in a dict: **name → info dict**.

```python
contacts = {
    "riya": {"phone": "98765-43210", "email": "riya@mail.com", "city": "Pune"},
}
```

**Menu:**
```
📇 CONTACT BOOK
1. Add contact
2. Search contact
3. Update phone
4. Delete contact
5. Show all
6. Stats
7. Quit
```

**Must have:**
- [ ] Names saved in lowercase, shown in Title Case (`riya` → `Riya`)
- [ ] **Add:** if the name already exists → "Riya already exists"
- [ ] **Search:** shows all details, or "Not found 🔍"
- [ ] **Update / Delete:** handle names that don't exist (no crash!)
- [ ] **Show all:** sorted A–Z, neatly lined up
- [ ] **Stats:** total contacts, and how many contacts per city (counting pattern!)
- [ ] Email is optional — if blank, show "—" (use `.get()`)

**Example run:**
```
Choose: 6
📊 3 contacts
   Pune: 2
   Delhi: 1
Choose: 2
Name: RIYA
👤 Riya
   📞 98765-43210
   📧 riya@mail.com
   📍 Pune
```

**⭐ Bonus:** Search by **part** of a name: typing `ri` finds both `Riya` and `Rishi`.
*(Hint: loop over the keys and use `in` on strings.)*

---

## 📝 Before You Finish Today

- [ ] All 8 exercises done (or tried for 20 min + hints)
- [ ] Contact book built — and you tried to break it
- [ ] Quiz score 4/5 or better
- [ ] Code pushed to GitHub

**Want feedback?** Tell Claude `Day 6 review` and paste your code.

➡️ **Tomorrow:** [Day 7 — Review Day + Quiz Game](../day-07-review/lesson.md)
