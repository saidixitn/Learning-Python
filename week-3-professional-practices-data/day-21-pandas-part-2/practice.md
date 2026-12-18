# Day 21: Practice

## Instructions

- Type every line yourself instead of copying and pasting: writing the code is what builds the skill.
- Work on each exercise for at least 20 minutes before opening a hint.
- The page gives hints, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 21 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- **Setup:** activate the virtual environment from Day 12 before you start. pandas is already installed from Day 20.
- Start each exercise from the raw files, loaded with this code, so that every exercise begins from the same uncleaned data:

```python
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
orders = pd.read_csv(DATA_DIR / "food_orders.csv")
restaurants = pd.read_csv(DATA_DIR / "restaurants.csv")
```

- Save any files you create in `my-code/output/`. Create the folder in your code with `mkdir(exist_ok=True)`, as in lesson Section 12.

---

## Level 1: Fundamentals

### Exercise 1: Missing value audit

Print every column that has missing values, with the count and the percentage. Sort from most to least missing.

Expected output:

```
rating            59  (11.8%)
delivery_minutes   9  (1.8%)
payment_method     7  (1.4%)
```

<details><summary>Hint 1</summary>

`orders.isna().sum()` gives a Series of counts indexed by column name. Keep only the counts above 0 with boolean indexing, then sort the Series.
</details>

<details><summary>Hint 2</summary>

Loop over the Series with `.items()`, which yields `(label, value)` pairs in the same way as `dict.items()`. The format specifier `:.1%` multiplies by 100 and adds the percent sign.
</details>

---

### Exercise 2: Clean a sign-up list

A course website exported the sign-up list below, with inconsistent case and stray spaces. Create it in your script (this exercise does not use the CSV files):

```python
signups = pd.DataFrame({
    "name": ["Asha", "Ravi", "Meera", "John", "Sana", "Vikram"],
    "email": [" Asha@Mail.com", "ravi@mail.com ", "MEERA@MAIL.COM", "john@mail.com", None, "vikram@mail.com"],
    "course": ["python", "Python ", "data science", "PYTHON", "Data Science", "machine learning"],
})
```

1. Print the number of distinct course values before cleaning.
2. Clean the `email` column: lowercase, no spaces at either end.
3. Clean the `course` column: title case, no spaces at either end.
4. Print the cleaned table, the number of sign-ups per course, and the number of missing emails.

Expected output:

```
6
     name            email            course
0    Asha    asha@mail.com            Python
1    Ravi    ravi@mail.com            Python
2   Meera   meera@mail.com      Data Science
3    John    john@mail.com            Python
4    Sana              NaN      Data Science
5  Vikram  vikram@mail.com  Machine Learning
course
Python              3
Data Science        2
Machine Learning    1
Name: count, dtype: int64
Missing emails: 1
```

<details><summary>Hint 1</summary>

Chain `.str` methods: `.str.strip()` first, then the case conversion. Assign each cleaned column back to the DataFrame.
</details>

<details><summary>Hint 2</summary>

`.str` methods skip missing values, so the `None` email stays missing. Count it with `isna().sum()`.
</details>

---

### Exercise 3: Orders over time

Remove the duplicate rows and convert `order_date` to `datetime64`. Then print:

1. the first and last order dates
2. the number of orders per month, in calendar order
3. the number of orders per weekday, most common first

Each result keeps the name of the column it was computed from, so `order_date` appears above each list.

Expected output:

```
First order: 2026-01-01
Last order : 2026-03-31
order_date
1    147
2    156
3    193
Name: count, dtype: int64
order_date
Tuesday      86
Thursday     79
Monday       76
Wednesday    75
Saturday     66
Friday       62
Sunday       52
Name: count, dtype: int64
```

<details><summary>Hint 1</summary>

`min()` on a date column returns a timestamp that includes the time. Its `.date()` method returns only the date part.
</details>

<details><summary>Hint 2</summary>

Use the `.dt` accessor to get the month number and the weekday name, then call `value_counts()`. For calendar order, sort the counts by their index with `sort_index()`.
</details>

---

## Level 2: Application

### Exercise 4: Cuisine performance table

Remove duplicates. Then build one table with a row per cuisine and these columns: `orders`, `revenue`, `avg_value`, `avg_rating`, and `revenue_share` (the cuisine's percentage of all revenue). Sort it by revenue, highest first, and round to 2 decimals.

Expected output:

```
              orders  revenue  avg_value  avg_rating  revenue_share
cuisine
Chinese           99    40048     404.53        4.49          20.99
Fast Food         97    31974     329.63        4.32          16.76
Desserts          97    30752     317.03        4.28          16.12
Biryani           46    30380     660.43        3.98          15.92
North Indian      70    28520     407.43        4.34          14.95
South Indian      59    15091     255.78        4.31           7.91
Pizza             28    14030     501.07        4.17           7.35
```

In a comment, answer this question: Biryani has the highest average order value, so why is it not the top cuisine by revenue?

<details><summary>Hint 1</summary>

Use named aggregation for the first four columns: `name=("column", "function")`.
</details>

<details><summary>Hint 2</summary>

`revenue_share` is calculated **after** the aggregation, as a new column of the summary table: each cuisine's revenue divided by the sum of the `revenue` column, times 100.
</details>

---

### Exercise 5: Matching orders to restaurants

Remove duplicates. Merge the orders with the `restaurant_id`, `restaurant_name` and `opened_year` columns of `restaurants`, keeping every order. Then print:

1. the number of orders with no matching restaurant
2. the three restaurants with the most orders
3. the names of the restaurants that received no orders, as a list

Expected output:

```
Unmatched orders: 24
restaurant_name
Coastal Kitchen    44
Street Burgers     35
Coastal Bites      28
Name: count, dtype: int64
['Tandoor Burgers', 'Street Idli Corner']
```

<details><summary>Hint 1</summary>

A left join keeps every order. `indicator=True` adds the `_merge` column; count the rows where it equals `"left_only"`.
</details>

<details><summary>Hint 2</summary>

For the last line, keep the rows of `restaurants` whose ID is **not** in the orders' `restaurant_id` column: `~` combined with `isin()`. Then select the name column and convert it with `tolist()`.
</details>

---

### Exercise 6: Payment methods by cuisine

Remove duplicates and clean `payment_method` as in the lesson (the four official names, with missing values labelled `Unknown`). Then:

1. Build and print a pivot table of order counts, with cuisines as rows, payment methods as columns, and totals.
2. Print the percentage of cash orders for each cuisine, highest first, rounded to 1 decimal.

Expected output:

```
payment_method  Card  Cash  UPI  Unknown  Wallet  Total
cuisine
Biryani           10     5   27        0       4     46
Chinese           15    16   56        1      11     99
Desserts          16    11   55        5      10     97
Fast Food         19    13   52        0      13     97
North Indian      19     8   37        1       5     70
Pizza              6     4   16        0       2     28
South Indian      13     6   33        0       7     59
Total             98    63  276        7      52    496
cuisine
Chinese         16.2
Pizza           14.3
Fast Food       13.4
North Indian    11.4
Desserts        11.3
Biryani         10.9
South Indian    10.2
dtype: float64
```

<details><summary>Hint 1</summary>

Use `pivot_table()` with `aggfunc="count"`, `fill_value=0`, `margins=True` and `margins_name="Total"`.
</details>

<details><summary>Hint 2</summary>

The columns of the pivot table are Series. Divide the `Cash` column by the `Total` column, then remove the `Total` **row** with `drop("Total")` before sorting.
</details>

---

## Level 3: Challenge

### Exercise 7: Delivery grades

Remove duplicates and fill the missing delivery times with the median. Write a function `delivery_grade(minutes)` that returns:

| Minutes | Grade |
|---|---|
| 25 or less | `A` |
| 26 to 35 | `B` |
| 36 to 45 | `C` |
| more than 45 | `D` |

Use `apply()` to create a `grade` column. Then print one row per grade with the number of orders, the average rating and the average order value.

Expected output:

```
       orders  avg_rating  avg_value
grade
A          80        4.64     285.91
B         207        4.45     348.84
C         172        4.06     451.98
D          37        3.88     485.73
```

In a comment of two sentences, state what the table suggests about delivery time and ratings, and give one reason why larger orders might take longer to deliver.

<details><summary>Hint 1</summary>

Use `apply()` with the function name, without parentheses. Because the missing times were filled first, the function never receives `NaN`.
</details>

<details><summary>Hint 2</summary>

Group by `grade` and use named aggregation. Round the result to 2 decimals.
</details>

---

### Exercise 8: Best restaurant in each city

Remove duplicates, clean the `city` column, and merge in the restaurant names. Keep only orders that match a restaurant (an inner join). Then:

1. Find the restaurant with the highest revenue in each city.
2. Print the result sorted by city.
3. Save it to `my-code/output/top_restaurant_per_city.csv` without the index.

Expected output:

```
        city        restaurant_name  orders  revenue
0  Bengaluru   Royal Dragon Kitchen      15     7178
1      Delhi        Coastal Kitchen      44    19163
2  Hyderabad            Urban Handi      25    14522
3     Mumbai           Golden Rolls      18     4957
4       Pune  Red Chilli Noodle Bar      28    11663
```

<details><summary>Hint 1</summary>

Group by `["city", "restaurant_name"]`, aggregate the order count and revenue, then call `reset_index()` so that `city` becomes an ordinary column again.
</details>

<details><summary>Hint 2</summary>

Sort all rows by revenue, highest first. The first row of each city is then that city's best restaurant. `drop_duplicates(subset="city")` keeps exactly the first row for each city.
</details>

<details><summary>Hint 3</summary>

Sort by city at the end and use `reset_index(drop=True)` to number the rows 0 to 4.
</details>

---

## Project: Restaurant Scorecard

Create `my-code/scorecard.py`. The operations manager needs a scorecard for every restaurant and a list of the restaurants that need attention, to decide which partners to contact this quarter.

**Requirements**

- [ ] Functions with type hints and docstrings: `load_data()`, `clean_orders(raw)`, `build_scorecard(orders, restaurants)` and `main()`, plus the `if __name__ == "__main__":` guard
- [ ] `clean_orders()` removes duplicates, cleans `city` and `payment_method`, fills missing delivery times with the median and converts `order_date` (the pipeline from Section 13 of the lesson)
- [ ] Left-join the restaurant names; label orders from unlisted restaurants as `"Unlisted"`
- [ ] One row per restaurant with `orders`, `revenue`, `avg_rating`, `avg_delivery` and `late_share` (the share of orders delivered in more than 45 minutes)
- [ ] A `status` column created with `apply()`: `"Too few orders"` if fewer than 5 orders; otherwise `"Needs attention"` if the average rating is below 4.0 **or** the late share is above 15%; otherwise `"Good"`
- [ ] Print the number of restaurants per status, then the restaurants that need attention, lowest rating first
- [ ] Save the full scorecard to `my-code/output/restaurant_scorecard.csv` without the index

**Sample run**

```
RESTAURANT SCORECARD: Q1 2026
Restaurants scored: 40

status
Good               22
Needs attention    10
Too few orders      8
Name: count, dtype: int64

Needs attention (lowest rating first):
R001  Blue Plate Pizzeria    Bengaluru    5 orders  rating 3.50  late 40%
R021  Maple Biryani House    Delhi       11 orders  rating 3.89  late 27%
R016  Saffron Bites          Mumbai      13 orders  rating 3.91  late 23%
R030  Urban Handi            Hyderabad   25 orders  rating 3.92  late 8%
R009  Golden Rolls           Mumbai      18 orders  rating 3.93  late 6%
R004  Tandoor Idli Corner    Bengaluru   22 orders  rating 4.06  late 18%
R005  Lotus Bakehouse        Bengaluru   13 orders  rating 4.23  late 31%
R014  Urban Bakehouse        Mumbai       9 orders  rating 4.33  late 33%
R041  Unlisted               Mumbai      10 orders  rating 4.50  late 30%
R006  Royal Dragon Kitchen   Bengaluru   15 orders  rating 4.53  late 40%

Saved: output/restaurant_scorecard.csv
```

<details><summary>Hint 1</summary>

Create a boolean column `is_late` before grouping. The mean of a boolean column is the proportion of `True` values, so `("is_late", "mean")` gives the late share directly.
</details>

<details><summary>Hint 2</summary>

Group by `["restaurant_id", "restaurant_name", "city"]` so that the ID, name and city all appear in the result, then call `reset_index()`.
</details>

<details><summary>Hint 3</summary>

With `apply(..., axis=1)`, the status function receives one row at a time. Check the "too few orders" rule first, so that a restaurant with only two orders is not judged on too small a sample.
</details>

**Extensions**

- Add a `revenue_rank` column that numbers the restaurants from 1 (highest revenue) downward. Look up the Series method `rank()` in the pandas documentation.
- Print a short data-quality note at the end: how many orders came from unlisted restaurants, and their IDs.
- Write two `pytest` tests (Day 16) for `clean_orders()`: one checking that the result has exactly five cities, one checking that `order_id` is unique.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Restaurant Scorecard project completed
- [ ] Self-check score of 4/5 or higher
- [ ] I can explain when to keep, fill or drop missing values
- [ ] I can explain the difference between an inner join and a left join
- [ ] Code committed and pushed to GitHub (the `output/` folder can be recreated by running the scripts)

---

## Week 3 Completion

Before Week 4, check that you can do each of these **without** looking at the lessons. If you cannot, go back to the listed day.

- [ ] Call a web API with `requests`, check the status code, read the JSON response, and keep any key in `.env` (Day 15)
- [ ] Write a function with type hints and a docstring, and test it with `pytest`, including a parametrized test (Day 16)
- [ ] Write a generator function with `yield` and a decorator that times a function (Day 17)
- [ ] Create NumPy arrays, filter them with boolean masks, and replace a Python loop with a vectorised operation (Day 18)
- [ ] Use broadcasting, aggregate along an `axis`, and generate reproducible random numbers with a seed (Day 19)
- [ ] Load a CSV into a DataFrame, inspect it with `info()` and `describe()`, and select rows with `loc` and `iloc` (Day 20)
- [ ] Filter with combined conditions, sort, and create derived columns (Day 20)
- [ ] Clean missing values, duplicates, text and dtypes, and explain each decision (Day 21)
- [ ] Summarise with `groupby()` and named aggregation, combine tables with `merge()`, and build a pivot table (Day 21)
- [ ] All Week 3 projects committed and pushed to GitHub

Next: [Day 22: Matplotlib](../../week-4-visualisation-ml-project/day-22-matplotlib/lesson.md)
