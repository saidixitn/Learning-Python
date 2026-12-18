# Day 9: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are given, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 9 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py`.
- Give every function a one-line docstring that states what it returns, as on Day 8.

---

## Level 1: Fundamentals

### Exercise 1: Average of any number of values

Define `average(*numbers)`. It returns the average of its arguments, or `0` if there are none. Print the result of each call below. For the last one, pass the list `marks` with `*` (argument unpacking), not by indexing.

```python
average(4, 8, 6)
average(10)
average()
marks = [72, 95, 64, 88]   # call average() with these four marks
```

Expected output:

```
6.0
10.0
0
79.75
```

<details><summary>Hint 1</summary>

Inside the function, `numbers` is a tuple. An empty tuple is falsy, so `if not numbers:` catches the "no arguments" case.

</details>

<details><summary>Hint 2</summary>

`average(marks)` passes one argument, the list. `average(*marks)` passes four separate numbers.

</details>

---

### Exercise 2: HTML tag builder

An HTML element consists of a tag name, optional attributes and content, for example `<a href="/docs">Read the docs</a>`. Web frameworks and template engines generate such strings from function calls. Define `build_tag(tag, text, **attributes)`. It returns the HTML for one element as a string. Each keyword argument becomes an attribute written as `name="value"`. Run these lines:

```python
print(build_tag("p", "Hello"))
print(build_tag("a", "Read the docs", href="/docs", target="_blank"))
print(build_tag("button", "Pay now", type="submit", id="pay"))
```

Expected output:

```
<p>Hello</p>
<a href="/docs" target="_blank">Read the docs</a>
<button type="submit" id="pay">Pay now</button>
```

<details><summary>Hint 1</summary>

`attributes` is a dictionary. Loop over `attributes.items()` and build a string such as ` href="/docs" target="_blank"`, with a space before each attribute.

</details>

<details><summary>Hint 2</summary>

To put a double quote inside an f-string that uses double quotes, write the f-string with single quotes: `f' {name}="{value}"'`.

</details>

---

### Exercise 3: Three list comprehensions

Start with `nums = [3, -1, 8, 0, -5, 12, 7]`. Write one list comprehension for each list below, and print it:

1. the square of every number
2. only the positive numbers
3. every number, with each negative number replaced by `0`

Expected output:

```
[9, 1, 64, 0, 25, 144, 49]
[3, 8, 12, 7]
[3, 0, 8, 0, 0, 12, 7]
```

<details><summary>Hint</summary>

The second list drops items, so its `if` goes at the end. The third keeps every item and chooses a value for each, so it needs `... if ... else ...` before the `for`.

</details>

---

## Level 2: Application

### Exercise 4: Shop inventory

A grocery shop stores its stock levels in a dictionary that maps each item to the quantity on hand:

```python
stock = {"rice": 40, "dal": 0, "oil": 12, "sugar": 0, "tea": 5}
```

Use comprehensions only (no plain `for` loops) to build and print:

1. a dictionary of the items that are in stock
2. a dictionary that maps every item to `"available"` or `"out of stock"`
3. a sorted list of the items that are out of stock

Expected output:

```
{'rice': 40, 'oil': 12, 'tea': 5}
{'rice': 'available', 'dal': 'out of stock', 'oil': 'available', 'sugar': 'out of stock', 'tea': 'available'}
['dal', 'sugar']
```

<details><summary>Hint</summary>

All three loop over `stock.items()`, which gives `(item, quantity)` pairs. The second needs a conditional expression as the value: `{item: (... if ... else ...) for ...}`.

</details>

---

### Exercise 5: Cricket leaderboard

Each tuple holds one batter's name, runs scored and balls faced:

```python
batters = [("Riya", 54, 38), ("Arjun", 72, 60), ("Meera", 54, 30),
           ("Kabir", 18, 20), ("Zoya", 72, 48)]
```

1. Print the top three batters by runs, highest first, as shown below: position, name padded to 6 characters, runs. When runs are equal, sort by name A to Z.
2. Use `max()` with a key function to find the best strike rate (runs / balls * 100). Print the name and the strike rate to one decimal place.

Expected output:

```
1. Arjun  72
2. Zoya   72
3. Meera  54
Best strike rate: Meera (180.0)
```

<details><summary>Hint 1</summary>

Sort with a key function that returns a tuple: the negated runs first, then the name.

</details>

<details><summary>Hint 2</summary>

`enumerate(ranked[:3], start=1)` gives the positions 1, 2 and 3. Unpack each item as `position, (name, runs, balls)`.

</details>

---

### Exercise 6: Exam results with `map()`, `filter()` and `zip()`

```python
names = ["Riya", "Arjun", "Meera", "Kabir"]
marks_text = ["88", "AB", "35", "72"]
```

Marks arrive as text, and `"AB"` means the student was absent. Build and print the three results below **twice**: first with `zip()`, `filter()` and `map()`, then with comprehensions. Both versions must print the same output.

1. a list of `(name, mark_text)` pairs for the students who were present
2. a dictionary that maps each present student to their mark as an `int`
3. a list of the students who passed (40 or more), sorted A to Z

Expected output (printed once per version):

```
[('Riya', '88'), ('Meera', '35'), ('Kabir', '72')]
{'Riya': 88, 'Meera': 35, 'Kabir': 72}
['Kabir', 'Riya']
```

<details><summary>Hint 1</summary>

`zip(names, marks_text)` makes pairs. `filter()` with a lambda that checks `pair[1]` removes the absent students.

</details>

<details><summary>Hint 2</summary>

`dict()` accepts `(key, value)` pairs. `map()` with a lambda that returns `(pair[0], int(pair[1]))` makes exactly that.

</details>

<details><summary>Hint 3</summary>

Looping over a dictionary gives its keys. Use `filter()` on the dictionary of marks, with a lambda that looks up each name's mark.

</details>

---

## Level 3: Challenge

### Exercise 7: The shared course list

A learning platform registers students, and every new student is enrolled in the "Python Basics" course. The following code contains a bug:

```python
def register(name, courses=[]):
    courses.append("Python Basics")
    return {"name": name, "courses": courses}


riya = register("Riya")
arjun = register("Arjun", ["SQL"])
meera = register("Meera")
print(riya)
print(arjun)
print(meera)
```

1. Run the code. In a comment, explain in your own words why Riya's record changed when Meera registered.
2. Fix the bug, and make `courses` a **keyword-only** parameter. Update Arjun's call to match.

Expected output after the fix:

```
{'name': 'Riya', 'courses': ['Python Basics']}
{'name': 'Arjun', 'courses': ['SQL', 'Python Basics']}
{'name': 'Meera', 'courses': ['Python Basics']}
```

<details><summary>Hint 1</summary>

Is the default list created once, or on every call? Print `register.__defaults__` after the three calls in the original code.

</details>

<details><summary>Hint 2</summary>

Use `None` as the default and create the list inside the body. A bare `*` in the parameter list makes the parameters after it keyword-only.

</details>

---

### Exercise 8: Text transformation pipeline

Build a dispatch table, a dictionary named `TRANSFORMS` that maps the names `"strip"`, `"lower"`, `"upper"`, `"title"` and `"reverse"` to functions. Use `str.strip`, `str.lower` and so on, and a lambda for `"reverse"`.

Then define `apply_all(text, *names)`. It applies the named changes to `text` in order and returns the result. For an unknown name, it prints `Unknown transform: <name>` and skips it. Run these lines:

```python
print(repr(apply_all("  Hello World  ", "strip", "lower")))
print(repr(apply_all("python", "reverse", "upper")))
print(repr(apply_all("data science", "title", "reverse")))
print(repr(apply_all("abc", "shout", "upper")))
print(repr(apply_all("unchanged")))
```

Expected output:

```
'hello world'
'NOHTYP'
'ecneicS ataD'
Unknown transform: shout
'ABC'
'unchanged'
```

<details><summary>Hint 1</summary>

`str.upper("abc")` is the same as `"abc".upper()`. Store `str.upper` in the dictionary without parentheses.

</details>

<details><summary>Hint 2</summary>

Inside `apply_all()`, loop over `names`, look up each function and set `text = function(text)`. Use `in` to spot unknown names. The slice `[::-1]` reverses a string.

</details>

---

## Project: Order Data Cleaner

Raw data from forms and exports usually contains extra spaces, inconsistent capitalisation, thousands separators inside numbers, empty fields and invalid values. Cleaning it is the first step of most data projects. In this project you write a cleaner with plain functions and comprehensions; on Days 20 and 21 you will do the same work with pandas.

Create `my-code/order_cleaner.py` and start with this data:

```python
raw_orders = [
    {"id": "101", "customer": "  riya sharma ", "city": "pune", "amount": "450"},
    {"id": "102", "customer": "ARJUN MEHTA", "city": " Delhi", "amount": "1,200"},
    {"id": "103", "customer": "", "city": "Pune", "amount": "300"},
    {"id": "104", "customer": "meera iyer", "city": "chennai ", "amount": "abc"},
    {"id": "105", "customer": "Kabir Khan", "city": "DELHI", "amount": "875"},
    {"id": "106", "customer": "zoya ali", "city": "Pune", "amount": "-50"},
    {"id": "107", "customer": "Riya Sharma", "city": "Pune", "amount": "2,300"},
]
```

### Requirements

- [ ] `clean_text(value)` returns the text with outer spaces removed, in title case
- [ ] `parse_amount(text)` returns the amount as an `int`, or `None` if it is not a valid positive whole number. `"1,200"` becomes `1200`; `"abc"` and `"-50"` become `None`
- [ ] `clean_order(order)` returns a **new** dictionary with a cleaned `id` (an `int`), `customer`, `city` and `amount`. It does not change the original dictionary
- [ ] `clean_orders(orders, *, min_amount=0, cities=None)` returns the cleaned orders, dropping any order with an empty customer name or an invalid amount. `min_amount` and `cities` are keyword-only filters; `cities=None` means "all cities"
- [ ] `city_totals(orders)` returns a dictionary of total sales per city
- [ ] `top_customers(orders, n=3)` returns the `n` customers who spent the most, as `(name, total)` tuples, highest first
- [ ] The program uses at least one list comprehension, one dict comprehension, one set comprehension and one `sorted()` call with a key function
- [ ] No mutable default arguments, and no global variables other than `raw_orders`
- [ ] A `main()` function prints the report below

### Sample run

```
Clean orders: 4 of 7 kept
  101  Riya Sharma   Pune    Rs.   450
  102  Arjun Mehta   Delhi   Rs.  1200
  105  Kabir Khan    Delhi   Rs.   875
  107  Riya Sharma   Pune    Rs.  2300
Cities: Delhi, Pune
Totals by city:
  Pune    Rs.  2750
  Delhi   Rs.  2075
Top customers:
  1. Riya Sharma  Rs. 2750
  2. Arjun Mehta  Rs. 1200
  3. Kabir Khan   Rs. 875
Delhi orders of Rs. 1000 or more: [102]
```

Align the columns with format specifiers such as `{customer:<13}` and `{amount:>5}`. The last line comes from `clean_orders(raw_orders, min_amount=1000, cities={"Delhi"})`.

<details><summary>Hint 1</summary>

In `parse_amount()`, remove the commas with `replace()`, then check the result with `isdigit()`. `"-50".isdigit()` is `False`, because `-` is not a digit. Day 10 shows a more robust approach that uses exceptions.

</details>

<details><summary>Hint 2</summary>

`clean_orders()` can work in two steps: one list comprehension cleans every order, and a second keeps only the valid ones that pass the filters.

</details>

<details><summary>Hint 3</summary>

To check that `clean_order()` does not change its input, print `raw_orders[0]` at the end. It should still show the original messy values.

</details>

### Extensions

1. Add `report_line(*parts, sep=" | ")`, which joins any number of strings into one line. Use it to print `Orders: 4 | Customers: 3 | Cities: 2`. Note that `sep`, placed after `*parts`, is keyword-only.
2. Print the ID of each dropped order and the reason, for example `103: missing customer`. A cleaning step should report what it removed and why, so that dropped records can be checked later.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with hints
- [ ] Exercise 7: the cause of the shared-list bug explained in your own words
- [ ] Order Data Cleaner built, and its output matches the sample run
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send `Day 9 review` together with your code.

Next: [Day 10: Exception Handling](../day-10-exceptions/lesson.md)
