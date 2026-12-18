# Day 20: Practice

## Instructions

- Type the code yourself rather than copying it. Typing it builds familiarity with the syntax and with the error messages.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 20 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- **Setup:** activate the virtual environment from Day 12 before you start (`.venv\Scripts\Activate.ps1` on Windows, `source .venv/bin/activate` on macOS or Linux). If `import pandas` fails, run `pip install -r requirements.txt`.
- Exercises 2 to 8 use `datasets/food_orders.csv`. Start each of those scripts with this code from Section 5 of the lesson:

```python
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "food_orders.csv"
orders = pd.read_csv(DATA_PATH)
```

---

## Level 1: Fundamentals

### Exercise 1: Study log

Create a DataFrame from a dictionary of lists, with this data:

| day | topic | hours |
|---|---|---|
| Mon | NumPy | 2.5 |
| Tue | NumPy | 3.0 |
| Wed | pandas | 3.5 |
| Thu | pandas | 2.0 |
| Fri | Review | 1.5 |

Print the DataFrame, its shape, the total hours, the average hours, and the day with the longest session.

Expected output:

```
   day   topic  hours
0  Mon   NumPy    2.5
1  Tue   NumPy    3.0
2  Wed  pandas    3.5
3  Thu  pandas    2.0
4  Fri  Review    1.5
(5, 3)
Total hours: 12.5
Average hours: 2.5
Longest session: Wed
```

<details><summary>Hint 1</summary>

Each dictionary key becomes a column name, and each list holds that column's values. All lists must have the same length.
</details>

<details><summary>Hint 2</summary>

`idxmax()` on the `hours` column returns the **label** of the row with the largest value. Use that label with `loc` to read the `day` column of that row.
</details>

---

### Exercise 2: Missing value report

Load the orders dataset. Print the number of rows and columns. Then print the number of missing values in `delivery_minutes`, `rating` and `payment_method`, using a `for` loop over the three column names.

Expected output:

```
Rows: 500, Columns: 10
Missing delivery_minutes: 9
Missing rating: 59
Missing payment_method: 7
```

<details><summary>Hint 1</summary>

`shape` is a tuple `(rows, columns)`. Index it with `[0]` and `[1]`.
</details>

<details><summary>Hint 2</summary>

`count()` returns the number of values in a column that are **not** missing. The number of missing values is the number of rows minus that count.
</details>

---

### Exercise 3: Revenue summary

Print these figures for the whole dataset, formatted exactly as shown. "Distinct cuisines" is the number of different values in `cuisine`, and "Average items" is the mean of `items`:

```
Total revenue      : Rs. 192,826
Mean order value   : Rs. 385.65
Median order value : Rs. 320.50
Largest order      : Rs. 1,656
Distinct cuisines  : 7
Average items      : 2.63
```

Then explain in a comment why the mean is so much higher than the median.

<details><summary>Hint 1</summary>

Each figure is one method call on one column: `sum()`, `mean()`, `median()`, `max()`, `nunique()`.
</details>

<details><summary>Hint 2</summary>

The format specifier `:,` adds thousands separators and `:.2f` shows two decimal places. They can be combined: `:,.2f`.
</details>

---

## Level 2: Application

### Exercise 4: Large orders that arrived late

Find the large orders (5 or more items) that took more than 40 minutes to deliver. Print how many there are. Then print the five slowest, with only the columns `order_id`, `cuisine`, `items` and `delivery_minutes`.

Expected output:

```
17
     order_id       cuisine  items  delivery_minutes
117    100117       Biryani      6              60.0
101    100102  South Indian      5              56.0
152    100151       Chinese      5              53.0
484    100481     Fast Food      5              51.0
425    100422       Biryani      6              49.0
```

<details><summary>Hint 1</summary>

Combine the two conditions with `&`, and wrap each condition in its own parentheses.
</details>

<details><summary>Hint 2</summary>

Filter first, sort the result by `delivery_minutes` in descending order, select the columns, and then take `head()`.
</details>

---

### Exercise 5: Cuisine comparison

For the cuisines `Biryani`, `South Indian` and `Pizza`, print the number of orders, the average order value and the average rating. Use one `for` loop over a list of the three names. Filter the DataFrame inside the loop.

Expected output:

```
Biryani       orders:  48  avg value: Rs.  656.60  avg rating: 3.98
South Indian  orders:  59  avg value: Rs.  255.78  avg rating: 4.31
Pizza         orders:  28  avg value: Rs.  501.07  avg rating: 4.17
```

<details><summary>Hint 1</summary>

Inside the loop, create a subset with `orders[orders["cuisine"] == name]`, then compute the three figures on the subset.
</details>

<details><summary>Hint 2</summary>

Use format widths to align the columns: `{name:<13}`, `{count:>3}` and `{value:>7.2f}`. `mean()` skips missing ratings by default.
</details>

---

### Exercise 6: `loc` and `iloc` drill

Create `orders_by_id = orders.set_index("order_id")`. Then print:

1. the `cuisine` and `order_value` of order `100250`
2. the `city`, `cuisine` and `rating` of orders `100100` to `100103`, inclusive
3. the last three rows of `orders`, first three columns only, using `iloc`
4. the `restaurant_id` of the row at position 9 of `orders`

Expected output:

```
cuisine        South Indian
order_value             221
Name: 100250, dtype: object
               city       cuisine  rating
order_id
100100    Bengaluru       Biryani     4.0
100101        Delhi       Chinese     4.0
100102    Bengaluru  South Indian     5.0
100103    Bengaluru       Chinese     4.0
     order_id  order_date   city
497    100494  2026-03-31  Delhi
498    100495  2026-03-31   Pune
499    100496  2026-03-31  Delhi
R006
```

<details><summary>Hint 1</summary>

Parts 1 and 2 use labels, so they use `loc` on `orders_by_id`. A `loc` slice includes its end label.
</details>

<details><summary>Hint 2</summary>

Parts 3 and 4 use positions, so they use `iloc` on `orders`. Negative positions count from the end. `restaurant_id` is the column at position 3.
</details>

---

## Level 3: Challenge

### Exercise 7: Delivery speed bands

Create a column `delivery_band` with these values:

| `delivery_minutes` | Band |
|---|---|
| 30 or less | `Fast` |
| 31 to 45 | `Normal` |
| more than 45 | `Slow` |
| missing | `Unknown` |

Then print, for each band, the number of orders and the average rating, as shown.

Expected output:

```
Fast      168 orders   average rating: 4.62
Normal    286 orders   average rating: 4.18
Slow       37 orders   average rating: 3.88
Unknown     9 orders   average rating: 4.22
```

In a comment, write one sentence describing what the result suggests about delivery speed and customer satisfaction.

<details><summary>Hint 1</summary>

`np.where()` can be nested: the "value if false" argument can itself be another `np.where()` call.
</details>

<details><summary>Hint 2</summary>

Any comparison with `NaN` is `False`. If you check only `<= 30` and `<= 45`, the 9 orders with no time end up as `Slow` (you would see 46 slow orders). Check for missing values **first** with `isna()`, which returns `True` where a value is missing. Day 21 covers it in detail.
</details>

<details><summary>Hint 3</summary>

To count and average per band, loop over the four band names and filter on each one, as in Exercise 5.
</details>

---

### Exercise 8: Fix the errors

The script below should print the number of premium orders (more than Rs. 800 **and** rated 5) and the three **largest** of them. It has four errors that stop it from running and one logic error that selects the wrong rows. Fix them one at a time, running the script after each fix and reading the error message.

```python
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "food_orders.csv"
orders = pd.read_csv(DATA_PATH)

premium = orders[orders["order_value"] > 800 and orders["Rating"] == 5]
print(len(premium))

top = premium.sort_values("order_value")
print(top["order_id", "cuisine", "order_value"].head(3))
```

Expected output:

```
16
     order_id       cuisine  order_value
433    100430       Biryani         1375
67     100068  North Indian         1166
379    100377         Pizza         1077
```

<details><summary>Hint 1</summary>

Look for: the wrong number of folders to climb from `my-code` to the repository root, the wrong operator for combining two conditions, a column name with the wrong case, and a missing pair of brackets.
</details>

<details><summary>Hint 2</summary>

The logic error is in the sort direction. "The three largest" needs the largest values first.
</details>

---

## Project: Cuisine Snapshot Tool

Create `my-code/cuisine_snapshot.py`. The program asks the user for a cuisine and prints a summary of that cuisine's orders.

**Requirements**

- [ ] Load the dataset with a path built from `Path(__file__)`
- [ ] Ask for a cuisine name with `input()`. Accept any capitalisation: `biryani`, `Biryani` and `BIRYANI` all work
- [ ] If the name is not a valid cuisine, print the list of valid cuisines and ask again (a `while` loop)
- [ ] Print the number of orders and the revenue, with the cuisine's share of all revenue
- [ ] Print the average order value, the median delivery time and the share of deliveries within 30 minutes (over orders with a known delivery time)
- [ ] Print the average rating and how many ratings it is based on
- [ ] Print the three largest orders of that cuisine
- [ ] Use only bracket notation for columns (`orders["items"]`, never `orders.items`)

**Sample run**

```
Enter a cuisine: thai
Unknown cuisine. Choose one of: Biryani, Chinese, Desserts, Fast Food, North Indian, Pizza, South Indian
Enter a cuisine: biryani
========================================
SNAPSHOT: BIRYANI
========================================
Orders               : 48
Revenue              : Rs. 31,517 (16.3% of all revenue)
Average order value  : Rs. 656.60
Median delivery time : 36 minutes
Delivered in 30 min  : 27.7%
Average rating       : 3.98 (45 ratings)
----------------------------------------
Largest orders:
  #100075  2026-01-16  6 items  Rs. 1,656
  #100438  2026-03-23  6 items  Rs. 1,653
  #100117  2026-01-25  6 items  Rs. 1,623
========================================
```

<details><summary>Hint</summary>

Build a dictionary that maps each lowercase cuisine name to its canonical spelling, for example `{"biryani": "Biryani", ...}`, from `orders["cuisine"].unique()`. Look up the user's input after converting it with `.strip().lower()`.
</details>

**Extensions**

- Add an option to type `all` for a snapshot of every order.
- After the snapshot, print how this cuisine's average rating compares with the overall average rating (higher or lower, and by how much).

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Cuisine Snapshot Tool project completed
- [ ] Self-check score of 4/5 or higher
- [ ] I can explain the difference between `loc` and `iloc` without looking at the lesson
- [ ] Code committed and pushed to GitHub

Next: [Day 21: pandas, Part 2](../day-21-pandas-part-2/lesson.md)
