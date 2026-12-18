# Day 9: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 9 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- Every function has a one-line docstring, as on Day 8.

---

## Level 1: Fundamentals

### Exercise 1: Average of any number of values

Define `average(*numbers)`, which returns the average of all the arguments it receives, or `0` when it receives none. Make these calls and print each result. For the last one, the marks are stored in a list: pass them using argument unpacking, without indexing the list.

```python
average(4, 8, 6)
average(10)
average()
marks = [72, 95, 64, 88]
```

Expected output:

```
6.0
10.0
0
79.75
```

<details><summary>Hint 1</summary>

Inside the function, `numbers` is a tuple. An empty tuple is falsy, which gives you a simple check for the "no arguments" case.

</details>

<details><summary>Hint 2</summary>

`average(marks)` would pass one argument, the list. A `*` in the call spreads the list into four separate arguments.

</details>

---

### Exercise 2: HTML tag builder

Web pages are written in HTML, where an element looks like `<a href="/docs">Read the docs</a>`. Define `build_tag(tag, text, **attributes)`, which returns the HTML for one element. Each keyword argument becomes an attribute written as `name="value"`.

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

`attributes` is a dictionary. Loop over `attributes.items()` and build up a string such as ` href="/docs" target="_blank"`, with a space before each attribute.

</details>

<details><summary>Hint 2</summary>

To put a double quote inside an f-string that uses double quotes, write the f-string with single quotes: `f' {name}="{value}"'`.

</details>

---

### Exercise 3: Three list comprehensions

Start with `nums = [3, -1, 8, 0, -5, 12, 7]`. Write **one list comprehension per line** to produce:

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

The second list drops items, so its `if` goes at the end. The third list keeps every item and chooses a value for each, so it needs a conditional expression before the `for`.

</details>

---

## Level 2: Application

### Exercise 4: Shop inventory

A grocery shop stores its stock as a dictionary:

```python
stock = {"rice": 40, "dal": 0, "oil": 12, "sugar": 0, "tea": 5}
```

Using comprehensions only (no `for` loops with `append()` or assignment to keys), produce:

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

All three iterate over `stock.items()`, which yields `(item, quantity)` pairs. The second needs a conditional expression in the value position: `{item: (... if ... else ...) for ...}`.

</details>

---

### Exercise 5: Cricket leaderboard

Each tuple holds a batter's name, runs and balls faced:

```python
batters = [("Riya", 54, 38), ("Arjun", 72, 60), ("Meera", 54, 30),
           ("Kabir", 18, 20), ("Zoya", 72, 48)]
```

1. Print the top three batters by runs, highest first, in the format shown below (position, name left-aligned in a width of 6, runs). When runs are equal, order the names alphabetically.
2. Find the batter with the best strike rate (runs divided by balls, multiplied by 100) with `max()` and a key function, and print the name and strike rate to one decimal place.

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

`enumerate(ranked[:3], start=1)` gives the position numbers 1, 2 and 3. Each item it yields can be unpacked as `position, (name, runs, balls)`.

</details>

---

### Exercise 6: Exam results with `map()`, `filter()` and `zip()`

```python
names = ["Riya", "Arjun", "Meera", "Kabir"]
marks_text = ["88", "AB", "35", "72"]
```

`"AB"` means the student was absent. Produce the three results below **twice**: first using `zip()`, `filter()` and `map()`, then using comprehensions. Both versions must print the same output.

1. a list of `(name, mark_text)` pairs for the students who were present
2. a dictionary mapping each present student to their mark as an integer
3. a list of the students who passed (40 or more), sorted alphabetically

Expected output (printed once per version):

```
[('Riya', '88'), ('Meera', '35'), ('Kabir', '72')]
{'Riya': 88, 'Meera': 35, 'Kabir': 72}
['Kabir', 'Riya']
```

<details><summary>Hint 1</summary>

`zip(names, marks_text)` produces pairs. `filter()` with a lambda that checks `pair[1]` removes the absent students.

</details>

<details><summary>Hint 2</summary>

`dict()` accepts an iterable of `(key, value)` pairs. `map()` with a lambda that returns `(pair[0], int(pair[1]))` produces exactly that.

</details>

<details><summary>Hint 3</summary>

Iterating over a dictionary yields its keys. `filter()` over the dictionary of marks, with a lambda that looks up each name's mark, gives the names of those who passed.

</details>

---

## Level 3: Challenge

### Exercise 7: The shared course list

A learning platform registers students for courses. Every new student is automatically enrolled in "Python Basics".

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
2. Fix the bug, and make `courses` a **keyword-only** parameter. Update the calls as needed.

Expected output after the fix:

```
{'name': 'Riya', 'courses': ['Python Basics']}
{'name': 'Arjun', 'courses': ['SQL', 'Python Basics']}
{'name': 'Meera', 'courses': ['Python Basics']}
```

<details><summary>Hint 1</summary>

When is the default list created: once, or on every call? Print `register.__defaults__` after the three calls in the original code.

</details>

<details><summary>Hint 2</summary>

Use `None` as the default and create the list inside the body. A bare `*` in the parameter list makes the parameters after it keyword-only.

</details>

---

### Exercise 8: Text transformation pipeline

Build a dispatch table, a dictionary named `TRANSFORMS`, that maps these names to functions: `"strip"`, `"lower"`, `"upper"`, `"title"` and `"reverse"`. Use the string methods through the `str` type (for example `str.strip`) and a lambda for `"reverse"`.

Then define `apply_all(text, *names)`, which applies the named transformations in order and returns the result. An unknown name prints `Unknown transform: <name>` and is skipped.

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

Inside `apply_all()`, loop over `names`, look up each function and reassign `text = function(text)`. A membership test on the dictionary detects unknown names. The slice `[::-1]` reverses a string.

</details>

---

## Project: Order Data Cleaner

Real data arrives messy: extra spaces, inconsistent capital letters, thousands separators inside numbers, empty fields and invalid values. Cleaning it is the first step of every data project, and on Days 20 and 21 you will do it with pandas. Today you build a cleaner with plain functions and comprehensions, so that you understand what pandas does for you.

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

- [ ] `clean_text(value)` returns the text with surrounding spaces removed, in title case
- [ ] `parse_amount(text)` returns the amount as an `int`, or `None` if the text is not a valid positive whole number. `"1,200"` becomes `1200`; `"abc"` and `"-50"` become `None`
- [ ] `clean_order(order)` returns a **new** dictionary with a cleaned `id` (an `int`), `customer`, `city` and `amount`. It must not modify the original dictionary
- [ ] `clean_orders(orders, *, min_amount=0, cities=None)` returns the list of cleaned orders, dropping any order with an empty customer name or an invalid amount. `min_amount` and `cities` are keyword-only filters; `cities=None` means "all cities"
- [ ] `city_totals(orders)` returns a dictionary of total sales per city
- [ ] `top_customers(orders, n=3)` returns the `n` customers with the highest total spending, as `(name, total)` tuples, highest first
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

The columns are aligned with format specifiers such as `{customer:<13}` and `{amount:>5}`. The last line comes from `clean_orders(raw_orders, min_amount=1000, cities={"Delhi"})`.

<details><summary>Hint 1</summary>

For `parse_amount()`, remove the commas with `replace()`, then check the result with the string method `isdigit()`. `"-50".isdigit()` is `False`, because `-` is not a digit. Day 10 shows a more robust approach based on exceptions.

</details>

<details><summary>Hint 2</summary>

`clean_orders()` can work in two steps: a list comprehension that cleans every order, then a second comprehension that keeps only the valid ones that pass the filters.

</details>

<details><summary>Hint 3</summary>

To confirm that `clean_order()` does not modify its input, print `raw_orders[0]` at the end of the program. It must still show the original messy values.

</details>

### Extensions

1. Add `report_line(*parts, sep=" | ")`, which joins any number of strings into one line, and use it to print a summary line such as `Orders: 4 | Customers: 3 | Cities: 2`. Notice that `sep`, placed after `*parts`, is automatically keyword-only.
2. Print the IDs of the dropped orders and the reason for each, for example `103: missing customer`. Reporting what was removed, and why, is standard practice in data cleaning.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with hints
- [ ] Exercise 7: the cause of the shared-list bug explained in your own words
- [ ] Order Data Cleaner built, and its output matches the sample run
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send `Day 9 review` together with your code.

Next: [Day 10: Exception Handling](../day-10-exceptions/lesson.md)
