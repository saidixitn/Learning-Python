# Day 14: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 14 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- Levels 1 and 2 practise today's lesson. Level 3 and the project combine everything from Week 2.

---

## Level 1: Fundamentals

### Exercise 1: Toll plaza

A highway toll plaza charges different vehicles different amounts. Write a base class `Vehicle` that stores a registration number and has two methods:

- `toll()` returns `100`
- `describe()` returns a line such as `Car MH12AB1234: toll Rs. 100`, using the actual class name

Then write three subclasses: `Car` (pays the default toll), `Truck` (pays 350) and `Bike` (pays 0). Each subclass may contain **only** what is different from the base class. Process one vehicle of each kind in a loop, printing each description and then the total toll collected.

Expected output:

```
Car MH12AB1234: toll Rs. 100
Truck KA05CD5678: toll Rs. 350
Bike TN09EF4321: toll Rs. 0
Total collected: Rs. 450
```

<details><summary>Hint 1</summary>

`Car` adds nothing, so its body is just `pass`. `Truck` and `Bike` override one method each.
</details>

<details><summary>Hint 2</summary>

`type(self).__name__` returns the name of the object's actual class as a string.
</details>

---

### Exercise 2: Employees and managers

Write a class `Employee` with `name` and `monthly_salary`, a method `annual_cost()` that returns twelve months of salary, and a `__str__` that returns `Name: annual cost Rs. X`, with thousands separators in `X`.

Write a subclass `Manager` that also takes a `bonus` and a list of team members. Its `annual_cost()` adds the bonus to the employee cost, and its `__str__` adds the team size. Use `super()` in all three methods of `Manager`: `__init__`, `annual_cost()` and `__str__`.

Expected output (Asha earns 60,000 a month; Vikram earns 125,000 a month, receives a bonus of 150,000 and leads Asha and Ravi):

```
Asha: annual cost Rs. 720,000
Vikram: annual cost Rs. 1,650,000, team of 2
```

<details><summary>Hint 1</summary>

If `team` has a default value, do not write `team=[]` in the parameter list: a default list is created once and shared by every call (Day 9). Use `team=None` and create a new list inside `__init__` when it is `None`.
</details>

<details><summary>Hint 2</summary>

`Employee.__str__` calls `self.annual_cost()`. For a manager, which version of `annual_cost()` does that call run? You do not need to repeat the cost calculation in `Manager.__str__`.
</details>

---

### Exercise 3: Temperature with a property

Write a class `Temperature`:

- an `__init__(self, celsius)` that sets the starting temperature
- a property `celsius` whose setter stores the value as a `float` and raises `ValueError(f"Temperature cannot be below -273.15 C, got {value}")` if the value is below absolute zero, -273.15
- a read-only computed property `fahrenheit` (`celsius * 9 / 5 + 32`)

Expected output:

```
25.0 C = 77.0 F
-40.0 C = -40.0 F
Rejected: Temperature cannot be below -273.15 C, got -300
Rejected: property 'fahrenheit' of 'Temperature' object has no setter
```

The first two lines print `celsius` and `fahrenheit` for temperatures of 25 and -40. The last two lines come from trying to set `celsius` to `-300` and trying to set `fahrenheit` to `100`, each inside `try`/`except`, printing `Rejected:` followed by the error.

<details><summary>Hint 1</summary>

Store the value in `self._celsius`. In `__init__`, assign to `self.celsius` (without the underscore) so that the setter validates the starting value too.
</details>

<details><summary>Hint 2</summary>

Setting a property that has no setter raises `AttributeError`, not `ValueError`.
</details>

---

## Level 2: Application

### Exercise 4: Shapes

Write a base class `Shape` whose `area()` raises `NotImplementedError("Subclasses must implement area()")` and whose `describe()` returns the class name and the area, aligned as in the expected output (the area to two decimal places). Then write `Circle(radius)`, `Rectangle(width, height)` and `Triangle(base, height)`.

Create a circle with radius 5, a 4 x 6 rectangle and a triangle with base 5 and height 6. Print each description, the total area and the name of the largest shape. Finally, call `area()` on a plain `Shape()` inside `try`/`except`.

Expected output:

```
Circle      area  78.54
Rectangle   area  24.00
Triangle    area  15.00
Total area: 117.54
Largest: Circle
Error: Subclasses must implement area()
```

<details><summary>Hint 1</summary>

Use `math.pi` from the standard library for the circle (`import math`). The area of a triangle is base times height divided by 2.
</details>

<details><summary>Hint 2</summary>

`max(shapes, key=lambda shape: shape.area())` returns the shape with the largest area.
</details>

---

### Exercise 5: Vectors

Machine learning represents data as vectors: lists of numbers that you add, subtract and scale. Write a class `Vector2D(x, y)` that supports these operations:

| Code | Result |
|---|---|
| `a + b` | a new vector with the coordinates added |
| `a - b` | a new vector with the coordinates subtracted |
| `a * 3` | a new vector with both coordinates multiplied by 3 |
| `abs(a)` | the length of the vector, `(x**2 + y**2) ** 0.5` |
| `a == b` | `True` if both coordinates are equal |

With `a = Vector2D(1, 2)` and `b = Vector2D(3, 4)`, print `a + b`, `a - b`, `a * 3`, `abs(b)`, `a == Vector2D(1, 2)` and `a == b`.

Expected output:

```
Vector2D(4, 6)
Vector2D(-2, -2)
Vector2D(3, 6)
5.0
True
False
```

<details><summary>Hint 1</summary>

You need `__init__`, `__repr__`, `__add__`, `__sub__`, `__mul__`, `__abs__` and `__eq__`. `abs(a)` calls `a.__abs__()`.
</details>

<details><summary>Hint 2</summary>

Each arithmetic method returns a **new** `Vector2D`. In `__mul__`, the other operand is a number, not a vector.
</details>

On Day 18 you will see that NumPy arrays work exactly like this, for vectors with thousands of elements.

---

### Exercise 6: Movie collection

Write a dataclass `Movie` with the fields `title`, `year`, `rating` and `genres` (a list of strings, empty by default). Validate in `__post_init__` that the rating is between 0 and 10; otherwise raise `ValueError(f"Rating must be between 0 and 10, got {self.rating}")`.

Create three movies: Monsoon Signals (2023, 8.4, drama), The Last Ferry (2021, 7.9, thriller and drama) and Byte Club (2024, 6.8, comedy). Then:

1. Print the first movie
2. Print the top-rated movie
3. Print the titles sorted by rating, highest first
4. Save all movies to `movies.json` and load them back into new objects; check that the loaded list equals the original list
5. Try to create a movie with rating 11

Expected output:

```
Movie(title='Monsoon Signals', year=2023, rating=8.4, genres=['drama'])
Top rated: Monsoon Signals (8.4)
Sorted: ['Monsoon Signals', 'The Last Ferry', 'Byte Club']
Saved 3 movies to movies.json
Loaded 3 movies, equal to the originals: True
Rejected: Rating must be between 0 and 10, got 11
```

<details><summary>Hint 1</summary>

`genres: list[str] = field(default_factory=list)`. A bare `[]` default raises a `ValueError` when the class is defined.
</details>

<details><summary>Hint 2</summary>

Save with `json.dump([asdict(movie) for movie in movies], file, indent=2)`. Load with a list comprehension that calls `Movie(**record)` for each dictionary. Two lists are equal when their elements are equal in order, and the dataclass generates `__eq__` for you.
</details>

---

## Level 3: Challenge

### Exercise 7: Robust CSV loader

Real data is messy. Create the file `my-code/scores.csv` with exactly this content:

```
name,score
Riya,88
Arjun,seventy
Meera,95
,72
Dev,105
Kabir,64
```

Write:

- a dataclass `Score` with `name` and `score`
- a custom exception `DataFileError`
- a function `load_scores(path)` that returns two lists: the valid `Score` objects and a list of messages about the skipped rows. A row is valid when the name is not empty and the score is a whole number from 0 to 100. If the file does not exist, the function raises `DataFileError(f"File not found: {path}")`

Then print the results, the average and the top scorer, and finally call `load_scores("missing.csv")` inside `try`/`except`.

Expected output:

```
Loaded 3 valid rows, skipped 3
Skipped line 3: score 'seventy' is not a whole number
Skipped line 5: name is empty
Skipped line 6: score 105 is outside 0-100
Average: 82.3
Top: Meera (95)
Error: File not found: missing.csv
```

<details><summary>Hint 1</summary>

Use `csv.DictReader` (Day 11) and `enumerate(reader, start=2)` to get line numbers; line 1 is the header.
</details>

<details><summary>Hint 2</summary>

Convert the score with `int()` inside `try`/`except ValueError`. When the conversion fails, record a message and use `continue` to move to the next row.
</details>

<details><summary>Hint 3</summary>

Catch `FileNotFoundError` inside `load_scores()` and raise your own `DataFileError` instead. The caller then deals with one exception that describes the problem in your program's terms.
</details>

---

### Exercise 8: Report exporters

A sales dashboard can export the same report in several formats. Use this data:

```python
rows = [
    {"city": "Pune", "orders": 120, "revenue": 54000},
    {"city": "Jaipur", "orders": 85, "revenue": 38250},
    {"city": "Kochi", "orders": 64, "revenue": 29440},
]
```

Write a base class `Exporter` with:

- a class attribute `EXTENSION`
- a method `export(rows, path)` that raises `NotImplementedError`
- a method `run(rows, folder)` that creates the folder if needed, builds the path `folder / ("report" + self.EXTENSION)`, calls `self.export(rows, path)` and returns the path

Write three subclasses that override only `EXTENSION` and `export()`: `CSVExporter` (uses the `csv` module), `JSONExporter` (uses the `json` module) and `TextExporter` (writes an aligned text table). Loop over one instance of each, run it with the folder `Path("exports")`, and print the file name. Then print the contents of `report.txt`.

Expected output:

```
Wrote report.csv
Wrote report.json
Wrote report.txt
City        Orders   Revenue
Pune           120    54,000
Jaipur          85    38,250
Kochi           64    29,440
```

<details><summary>Hint 1</summary>

`folder.mkdir(exist_ok=True)` creates the folder only if it does not exist yet. `path.name` gives the file name without the folder.
</details>

<details><summary>Hint 2</summary>

`run()` is written once in the base class and calls `self.export(...)`. Python runs the subclass's version of `export()`, exactly as `Payment.total()` used each subclass's `fee()` in the lesson.
</details>

<details><summary>Hint 3</summary>

Open every file with `encoding="utf-8"`; for the CSV file also pass `newline=""` (Day 11). Read the text report back with `Path.read_text(encoding="utf-8")`.
</details>

---

## Project: Expense Tracker

On Day 11 you built `expense_tracker.py` with functions and a JSON file. Today you rebuild it with classes. The data is the same kind (date, description, category, amount), but each expense becomes an object that validates itself, and all the logic moves into one class. This project combines every topic of Week 2: functions, comprehensions, exceptions, files, modules and classes. It is also the first project in this course that is split across several files, as real projects are.

Compare the two versions when you finish. The Day 11 version passed dictionaries between functions, so any function could store a negative amount or a misspelt key. In the new version, an invalid `Expense` cannot exist.

### Project layout

```
my-code/expense_tracker/
    models.py       # the Expense dataclass, CATEGORIES and the custom exceptions
    tracker.py      # the ExpenseTracker class: all logic and JSON storage
    main.py         # the menu: input, output and the main() function
    expenses.json   # created by the program on the first save
```

Run the program from inside the `expense_tracker` folder with `python main.py`. Each file has one job: `models.py` knows what an expense is, `tracker.py` knows how to manage and store expenses, and `main.py` knows how to talk to the user. Neither `models.py` nor `tracker.py` contains any `input()` or `print()` call.

### Requirements

**`models.py`**

- [ ] A constant `CATEGORIES = ("food", "travel", "rent", "bills", "shopping", "health", "other")`
- [ ] A custom exception `ExpenseError(Exception)` and a subclass `ExpenseNotFoundError(ExpenseError)`
- [ ] A dataclass `Expense` with the fields `expense_id: int`, `date: str`, `category: str`, `amount: float` and `description: str = ""`
- [ ] `__post_init__` converts the category to lowercase and raises `ExpenseError` if the category is unknown, the amount is not positive, or the date is not in `YYYY-MM-DD` format
- [ ] `__str__` returns one aligned line, as in the sample run

**`tracker.py`**

- [ ] `ExpenseTracker(path="expenses.json")` loads the existing expenses when it is created; a missing file means an empty tracker; a damaged file raises `ExpenseError` with a clear message
- [ ] `add(date, category, amount, description="")` gives the new expense the next free ID, saves, and returns the new `Expense`
- [ ] `delete(expense_id)` removes and returns the expense, or raises `ExpenseNotFoundError`
- [ ] `total(category=None)` returns the total of all expenses, or of one category
- [ ] `by_category()` returns a dictionary of category totals, largest first
- [ ] `for_month("2026-12")` returns the expenses of one month, using a list comprehension
- [ ] `save()` writes the expenses as JSON with `asdict()`, `indent=2` and `encoding="utf-8"`
- [ ] `__len__` returns the number of expenses

**`main.py`**

- [ ] A menu loop with the options add, list, delete, summary, month report and exit
- [ ] A helper function `read_amount(prompt)` that asks again until the user types a number
- [ ] Every menu action is wrapped in `try`/`except ExpenseError`; the program never crashes on bad input, and there is no bare `except:`
- [ ] The summary shows each category's total and its share of the overall total as a percentage
- [ ] `main()` is called under `if __name__ == "__main__":`

**Quality**

- [ ] Every function and method has a one-line docstring
- [ ] No function is longer than about 20 lines
- [ ] `expenses.json` is listed in your `.gitignore`, because it contains personal data

### Sample run

The menu is printed before every `Choose:` prompt; after the first time it is omitted below to save space.

```
Expense Tracker (0 expenses loaded)

1. Add  2. List  3. Delete  4. Summary  5. Month report  6. Exit
Choose: 1
Date (YYYY-MM-DD): 2026-12-16
Category (food, travel, rent, bills, shopping, health, other): Food
Amount: 450
Description: Team lunch
Added #1   2026-12-16  food       Rs.    450.00  Team lunch

Choose: 1
Date (YYYY-MM-DD): 2026-12-01
Category (food, travel, rent, bills, shopping, health, other): rent
Amount: 18000
Description: December rent
Added #2   2026-12-01  rent       Rs. 18,000.00  December rent

Choose: 1
Date (YYYY-MM-DD): 2026-12-10
Category (food, travel, rent, bills, shopping, health, other): travel
Amount: abc
Enter a number, for example 250 or 99.50
Amount: 320
Description: Metro card recharge
Added #3   2026-12-10  travel     Rs.    320.00  Metro card recharge

Choose: 1
Date (YYYY-MM-DD): 16-12-2026
Category (food, travel, rent, bills, shopping, health, other): food
Amount: 120
Description:
Error: Date must be YYYY-MM-DD, got '16-12-2026'

Choose: 1
Date (YYYY-MM-DD): 2026-12-17
Category (food, travel, rent, bills, shopping, health, other): games
Amount: 500
Description:
Error: Unknown category 'games'

Choose: 1
Date (YYYY-MM-DD): 2026-11-28
Category (food, travel, rent, bills, shopping, health, other): bills
Amount: 1450.50
Description: Electricity
Added #4   2026-11-28  bills      Rs.  1,450.50  Electricity

Choose: 4
rent       Rs. 18,000.00  89.0%
bills      Rs.  1,450.50   7.2%
food       Rs.    450.00   2.2%
travel     Rs.    320.00   1.6%
Total      Rs. 20,220.50

Choose: 5
Month (YYYY-MM): 2026-12
#1   2026-12-16  food       Rs.    450.00  Team lunch
#2   2026-12-01  rent       Rs. 18,000.00  December rent
#3   2026-12-10  travel     Rs.    320.00  Metro card recharge
3 expenses in 2026-12, total Rs. 18,770.00

Choose: 3
Expense ID: 7
Error: No expense with ID 7

Choose: 3
Expense ID: 4
Deleted #4   2026-11-28  bills      Rs.  1,450.50  Electricity

Choose: 6
Saved 3 expenses to expenses.json. Goodbye.
```

Run the program a second time. The first line must now read `Expense Tracker (3 expenses loaded)`, and option 2 must list the three saved expenses with the total `Rs. 18,770.00`.

<details><summary>Hint 1: build in layers</summary>

Build and test `models.py` first: create a few valid and invalid `Expense` objects at the bottom of a test script and check each error message. Then build `tracker.py` and test it the same way, without a menu. Write `main.py` last. Testing each layer on its own is much easier than debugging all three at once.
</details>

<details><summary>Hint 2: validating the date</summary>

The standard library can check dates for you: `from datetime import date`, then `date.fromisoformat(text)` raises `ValueError` for text that is not a valid `YYYY-MM-DD` date, including impossible dates such as `2026-02-30`. Catch it in `__post_init__` and raise your own `ExpenseError` instead.
</details>

<details><summary>Hint 3: the next ID</summary>

The next ID is one more than the largest existing ID. `max(ids, default=0)` returns `0` when the list is empty. Do not use `len(...) + 1`: after a deletion, that would produce an ID that already exists.
</details>

<details><summary>Hint 4: loading</summary>

Loading is the reverse of saving: `json.load()` gives a list of dictionaries, and `Expense(**record)` turns each one back into an object, running the validation in `__post_init__` again. Catch `json.JSONDecodeError` to detect a damaged file.
</details>

<details><summary>Hint 5: imports between your files</summary>

In `tracker.py`, write `from models import Expense, ExpenseError, ExpenseNotFoundError`. In `main.py`, import from both `models` and `tracker`. Because all three files are in the same folder and you run `python main.py` from that folder, Python finds them (Day 12).
</details>

<details><summary>Hint 6: the summary percentage</summary>

The format specifier `:.1%` multiplies a number by 100 and adds a percent sign: `f"{0.8902:.1%}"` gives `89.0%`.
</details>

### Extensions

1. Let the user press Enter at the date prompt to use today's date: `date.today().isoformat()`.
2. Add a monthly budget per category in a `budgets.json` file, and print a warning when an expense takes a category over its budget.
3. Add an option that exports a month's expenses to a CSV file that opens in a spreadsheet program.
4. Sort the month report by date and add a case-insensitive search by description.
5. Import the expenses saved by your Day 11 program. Its records have no `expense_id`, so give each one the next free ID before creating the `Expense` object.
6. After Day 16, write `pytest` tests for `Expense` and `ExpenseTracker`, using a temporary file for storage.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Expense tracker built, split across three files, and tested with invalid input (letters as amounts, wrong date formats, unknown categories, unknown IDs)
- [ ] Data survives a restart of the program
- [ ] Week 2 test score of 8 out of 10 or better
- [ ] Code committed and pushed to GitHub, with `expenses.json` ignored

### Week 2 Completion

You are ready for Week 3 when you can do all of the following without help:

- [ ] Split a task into small functions, each with one job, clear parameters and a return value
- [ ] Use default, keyword-only, `*args` and `**kwargs` parameters, and explain the LEGB scope rule
- [ ] Write list, dictionary and set comprehensions, and sort data with `key=` and `lambda`
- [ ] Handle expected errors with `try`/`except`/`else`/`finally`, raise exceptions for invalid input, and define a custom exception
- [ ] Read and write text, CSV and JSON files with `pathlib` and `with open(..., encoding="utf-8")`
- [ ] Split a program into modules and use `if __name__ == "__main__":`
- [ ] Create a virtual environment, install a package with `pip`, and pin versions in `requirements.txt`
- [ ] Keep secrets in `.env` and out of Git
- [ ] Design a class with `__init__`, validated methods, `__str__` and `__repr__`
- [ ] Use inheritance with `super()`, a property and a dataclass, and explain when to prefer composition
- [ ] Score 8 or more out of 10 on the Week 2 test
- [ ] Have all Week 2 code on GitHub

When every item is checked, Week 2 is complete. You can now structure a program the way professional Python code is structured. Week 3 builds on this: you will call web APIs, test your code automatically, and start working with data using NumPy and pandas.

For a code review, send `Day 14 review` together with your expense tracker.

Next: [Day 15: Working with APIs](../../week-3-professional-practices-data/day-15-apis/lesson.md)
