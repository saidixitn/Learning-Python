# Day 11: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page provides hints, not solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 11 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py` (`python3 ex1.py` on macOS and Linux).
- Start every script with the path pattern from the lesson, so that it finds its files whichever folder it is run from:

  ```python
  from pathlib import Path

  HERE = Path(__file__).parent
  SAMPLES = HERE.parent / "sample-files"
  ```

- Read the provided data from `SAMPLES`. Write every file your code creates to `HERE` (the `my-code/` folder), next to your scripts.
- Always pass `encoding="utf-8"`, and add `newline=""` for CSV files.

---

## Level 1: Fundamentals

### Exercise 1: Shopping list

Store five items in a list: `Rice`, `Dal`, `Milk`, `Tomatoes`, `Bread`. Write them to `shopping.txt`, one item per line. Then, in a second `with` block, read the file back. Print each item with a number, then the item count.

Expected output:

```
1. Rice
2. Dal
3. Milk
4. Tomatoes
5. Bread
5 items in shopping.txt
```

Afterwards, open `shopping.txt` in VS Code and confirm that it contains exactly five lines.

<details><summary>Hint 1</summary>

`write()` does not add a newline. Write each item followed by `"\n"`, or use `print(item, file=file)`.
</details>

<details><summary>Hint 2</summary>

When reading, `enumerate(file, start=1)` supplies the number. Call `strip()` on each line to remove the newline.
</details>

---

### Exercise 2: Text statistics

Read `sample-files/article.txt` and print these statistics, in this format:

```
Lines          : 6
Non-blank lines: 5
Words          : 55
Characters     : 357
Longest word   : general-purpose
```

"Lines" counts every line, including blank ones. "Characters" counts every character in the file, including newlines. For the longest word, first remove full stops and commas from both ends of each word, so that `Python.` counts as `Python`.

<details><summary>Hint 1</summary>

Read the whole file with `read()`. Then `text.splitlines()` gives the lines, `text.split()` gives the words, and `len(text)` gives the characters.
</details>

<details><summary>Hint 2</summary>

`word.strip(".,")` removes full stops and commas from both ends. `max()` with `key=len` returns the longest item in a list.
</details>

---

### Exercise 3: Daily journal

Ask the user for one journal entry with `input()` and add it to the end of `journal.txt` as a new line. Then read the whole journal and print every entry with its number.

Sample run (the second time the program runs):

```
Write today's entry: Finished the CSV section of Day 11
Journal:
1. Started learning about files
2. Finished the CSV section of Day 11
```

Run the program three times and confirm that earlier entries are preserved.

<details><summary>Hint</summary>

Which file mode writes at the end of a file without removing its existing content? Use it for writing, then open the file again in read mode.
</details>

---

## Level 2: Application

### Exercise 4: Server log analyser

`sample-files/server_log.txt` contains log lines in this form:

```
2026-12-18 09:20:33 ERROR Payment service did not respond
```

Count the lines for each log level (`INFO`, `WARNING`, `ERROR`). Write every `ERROR` line, unchanged, to `errors.txt`. This is a typical first step when investigating an incident from a server log.

Expected output:

```
INFO: 7
WARNING: 2
ERROR: 3
3 error lines written to errors.txt
```

`errors.txt` must contain exactly three lines.

<details><summary>Hint 1</summary>

The level is the third word of each line, so `line.split()[2]` returns it. Count with the counting pattern from Day 6.
</details>

<details><summary>Hint 2</summary>

One `with` statement can open two files: `with open(a, encoding="utf-8") as log_file, open(b, "w", encoding="utf-8") as error_file:`. Write each error line as soon as you find it.
</details>

---

### Exercise 5: Report cards

Read `sample-files/marks.csv` with `csv.DictReader`. For each student, calculate:

- `average`: the mean of the three marks, rounded to one decimal place
- `grade`: `A` if the average is at least 85, `B` if at least 70, `C` if at least 50, otherwise `F`
- `result`: `fail` if **any** single mark is below 40, otherwise `pass`

Write the results to `results.csv` with `csv.DictWriter`, using the columns `name`, `average`, `grade`, `result`. Print a confirmation, then the file contents.

Expected output:

```
Wrote 6 rows to results.csv
name,average,grade,result
Aisha,86.3,A,pass
Rohan,66.3,C,pass
Priya,91.7,A,pass
Vikram,52.3,C,pass
Sneha,83.7,B,pass
Dev,54.0,C,fail
```

Dev's average is above 50, but the result is `fail` because the maths mark is 38, below the per-subject minimum of 40.

<details><summary>Hint 1</summary>

Every value from `DictReader` is a string. Convert the three marks to `int` and collect them in a list, so that you can apply `sum()`, `len()` and `min()` to it.
</details>

<details><summary>Hint 2</summary>

Write a function `grade(average)` that returns the letter. Build a list of result dictionaries in the loop, then write them all with `writer.writerows()` after `writer.writeheader()`.
</details>

---

### Exercise 6: Contact book with JSON

First copy `sample-files/contacts.json` into `my-code/` (in the VS Code Explorer: right-click the file, **Copy**, then right-click `my-code`, **Paste**), so that the original stays unchanged. Then write a program that:

1. Loads `my-code/contacts.json` (a list of dictionaries). If the file does not exist, it starts with an empty list.
2. Asks for a new contact's name, phone and city.
3. Appends the new contact and saves the list back with `indent=2`.

Sample run:

```
Loaded 2 contacts
Name: Meera Iyer
Phone: 99887-66554
City: Chennai
Saved 3 contacts to contacts.json
```

After the run, open `contacts.json` and check that the new contact has the same structure as the others. Then delete the file and run the program again. It must print `Loaded 0 contacts` and continue without an exception.

<details><summary>Hint</summary>

Use the load-or-default pattern from section 9 of the lesson: a function with `try`, `json.load()`, and `except FileNotFoundError: return []`.
</details>

---

## Level 3: Challenge

### Exercise 7: CSV to JSON converter

Write a function `csv_to_json(csv_path, json_path)` that:

1. Reads any CSV file with `DictReader`.
2. Converts every value made only of digits to an `int`.
3. Writes the records to a JSON file with `indent=2`.
4. Returns the list of records.

Use it to convert `sample-files/marks.csv` to `my-code/marks.json`. Then print the number of records, the first record, and the average Python mark, calculated from the returned records.

Expected output:

```
Converted 6 records
First record: {'name': 'Aisha', 'python': 88, 'maths': 92, 'english': 79}
Average python mark: 72.0
```

The function must not refer to the column names `python`, `maths` or `english`. It must work for any CSV file with a header row.

<details><summary>Hint 1</summary>

The string method `isdigit()` returns `True` if every character is a digit: `"88".isdigit()` is `True` and `"Aisha".isdigit()` is `False`.
</details>

<details><summary>Hint 2</summary>

Loop over `row.items()` to convert every value in a row without knowing the column names. A dict comprehension (Day 9) does this in one line.
</details>

---

### Exercise 8: Fix the bugs

This program stores a list of high scores in a JSON file. It contains **four** bugs: three raise exceptions, and one is a logic error that produces the wrong order. Fix them one at a time, run the program after each fix, and read each traceback from the last line up.

```python
import json
from pathlib import Path

HERE = Path(__file__).parent
SCORES_PATH = HERE / "scores.json"


def load_scores():
    with open(SCORES_PATH, encoding="utf-8") as file:
        return json.load(file)


def save_scores(scores):
    with open(SCORES_PATH, encoding="utf-8") as file:
        json.dump(scores, SCORES_PATH)


scores = load_scores()

new_scores = [("Zara", "450"), ("Kabir", "90"), ("Meera", "1200")]
for player, score in new_scores:
    scores.append({"player": player, "score": score})

scores.sort(key=lambda entry: entry["score"], reverse=True)
save_scores(scores)

for entry in scores:
    print(f"{entry['player']}: {entry['score']}")
print(f"Saved {len(scores)} scores")
```

Expected output after all fixes, when `scores.json` does not exist before the run:

```
Meera: 1200
Zara: 450
Kabir: 90
Saved 3 scores
```

If a failed run leaves an empty `scores.json` behind, delete it before the next test run.

<details><summary>Hint 1</summary>

The first run has no `scores.json`. What should `load_scores()` return in that case?
</details>

<details><summary>Hint 2</summary>

Look at the two arguments of `json.dump()`. Which one must be a file object? Then look at the mode used to open the file in `save_scores()`.
</details>

<details><summary>Hint 3</summary>

The scores are stored as strings, and Python compares strings character by character from the first. Which is larger, `"90"` or `"450"`?
</details>

---

## Project: Expense Tracker

Build `my-code/expense_tracker.py`, a menu-driven program that records daily expenses, persists them in a JSON file between runs and exports them to CSV. On Day 14 you will rebuild it with classes, so keep the functions small and clearly separated.

**Requirements**

- [ ] Expenses are stored in `my-code/expenses.json` as a list of dictionaries with the keys `date`, `description`, `category` and `amount`
- [ ] All paths are built from `Path(__file__).parent`
- [ ] On start, the program loads the saved expenses with the load-or-default pattern: a missing file gives an empty list, and a damaged file prints a warning instead of crashing
- [ ] A menu repeats until the user chooses Quit: 1. Add expense, 2. List, 3. Summary, 4. Export CSV, 5. Quit
- [ ] Add: asks for the date (typed as text, for example `2026-12-18`), description, category and amount; the category is stored in lowercase
- [ ] The amount is validated with `try` and `except ValueError`; the program asks again until it receives a number greater than 0
- [ ] The data is saved to the JSON file right after every new expense, so nothing is lost if the program stops
- [ ] List: shows every expense in aligned columns with the amount to two decimal places
- [ ] Summary: shows the total per category, sorted from largest to smallest, and the overall total
- [ ] Export: writes `my-code/expenses.csv` with `csv.DictWriter` and `newline=""`
- [ ] Each task is its own function: `load_expenses()`, `save_expenses()`, `add_expense()`, `list_expenses()`, `show_summary()`, `export_csv()`, and `main()`

**Sample run** (two expenses were saved in an earlier run)

```
Loaded 2 expenses from expenses.json

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 1
Date (YYYY-MM-DD): 2026-12-18
Description: Lunch
Category: Food
Amount (Rs.): abc
Please enter a number.
Amount (Rs.): 180
Expense saved.

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 2
1. 2026-12-16  Groceries        food       Rs.   640.00
2. 2026-12-17  Metro card       travel     Rs.   200.00
3. 2026-12-18  Lunch            food       Rs.   180.00

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 3
food       Rs.   820.00
travel     Rs.   200.00
total      Rs.  1020.00

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 4
Exported 3 expenses to expenses.csv

1. Add expense  2. List  3. Summary  4. Export CSV  5. Quit
Choose: 5
Goodbye.
```

Contents of `expenses.json` after this run (start):

```
[
  {
    "date": "2026-12-16",
    "description": "Groceries",
    "category": "food",
    "amount": 640.0
  },
```

Contents of `expenses.csv`:

```
date,description,category,amount
2026-12-16,Groceries,food,640.0
2026-12-17,Metro card,travel,200.0
2026-12-18,Lunch,food,180.0
```

<details><summary>Hint 1</summary>

Write the functions in this order: `load_expenses()` and `save_expenses()`, then `add_expense()`, then `list_expenses()`, then the rest. Test each one before writing the next.
</details>

<details><summary>Hint 2</summary>

`add_expense(expenses)` can append to the list it receives and then call `save_expenses(expenses)`. Because a list is mutable and the caller holds a reference to the same object, `main()` sees the new item without the function returning anything.
</details>

<details><summary>Hint 3</summary>

For aligned columns, use width specifiers: `{description:<16}` left-aligns text in 16 characters, and `{amount:>8.2f}` right-aligns a number with two decimal places in 8 characters.
</details>

**Extensions**

1. Add a menu option to delete an expense by its number from the list.
2. Add a monthly budget stored in a separate `settings.json` file. After every new expense, print a warning when the total spent passes the budget.
3. Add an import option that reads expenses from a CSV file and adds them to the JSON data, skipping rows with an invalid amount.
4. Add a filter option that lists only the expenses of one category.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Expense tracker project completed, and data survives closing and restarting the program
- [ ] I can explain the difference between modes `"r"`, `"w"`, `"a"` and `"x"`
- [ ] I can explain why every value from `csv.DictReader` is a string
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub (leave out large generated files you do not need)

Next: [Day 12: Modules, Packages, Virtual Environments and Git](../day-12-modules-venv-git/lesson.md)
