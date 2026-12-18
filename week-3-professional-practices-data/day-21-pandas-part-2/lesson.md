# Day 21: pandas, Part 2

The inspection on Day 20 found several problems in the food orders data: 24 spellings for five cities, 13 spellings for four payment methods, missing values, and dates stored as text. This lesson also finds duplicate rows.

The first half of the lesson fixes these problems. The second half uses the clean data for analysis: totals per group, joining two tables, custom rules, pivot tables, and saving the result to a new CSV file. In most data projects, cleaning takes more time than modelling or reporting, because every later result inherits the errors in the input: a revenue report or a machine learning model built on unclean data is wrong in ways that are hard to detect afterwards.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Find missing values and decide, column by column, whether to keep, fill or drop them
- Find and remove duplicate rows
- Clean inconsistent text with `.str` methods, `replace()` and `map()`
- Convert columns to the correct type, including real dates with `pd.to_datetime()`
- Count categories with `value_counts()`
- Summarise data per group with `groupby()` and named aggregation
- Combine two tables with `merge()` and explain inner and left joins
- Apply a custom function with `apply()`, and explain why vectorised code is preferred
- Build a pivot table and save results with `to_csv()`

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Data cleaning** | Finding and fixing problems in raw data: missing values, duplicates, inconsistent text and wrong types | 24 city spellings reduced to 5 |
| **`isna()`** | A method that returns `True` wherever a value is missing | `orders["rating"].isna()` |
| **Imputation** | Replacing missing values with an estimate, such as the median of the column | missing delivery time set to 34 |
| **Duplicate row** | A row that is identical to another row in every column | the same order exported twice |
| **Accessor** | An attribute that groups specialised methods for one kind of data | `.str`, `.dt` |
| **`.str` accessor** | Gives a text column vectorised string methods | `orders["city"].str.strip()` |
| **`datetime64`** | The pandas dtype for dates and times | `pd.to_datetime(orders["order_date"])` |
| **`.dt` accessor** | Gives a date column methods for its parts, such as month and weekday | `orders["order_date"].dt.month` |
| **Nullable integer (`Int64`)** | An integer dtype that can hold missing values, shown as `<NA>` | `orders["rating"].astype("Int64")` |
| **`value_counts()`** | Counts how often each distinct value appears, most frequent first | `orders["city"].value_counts()` |
| **`groupby()`** | Splits rows into groups that share a value, so each group can be summarised | `orders.groupby("city")` |
| **Split-apply-combine** | The three steps of a group-by: split into groups, apply a calculation to each, combine the results | revenue per city |
| **Aggregation function** | A function that reduces many values to one | `sum`, `mean`, `count` |
| **Named aggregation** | Naming each output column of `agg()` as `name=("column", "function")` | `revenue=("order_value", "sum")` |
| **Merge (join)** | Combining two DataFrames by matching values in a shared column | orders + restaurant names |
| **Join key** | The column whose values are matched in a merge | `restaurant_id` |
| **Inner join** | A merge that keeps only rows whose key appears in both tables | `how="inner"` |
| **Left join** | A merge that keeps every row of the left table, filling `NaN` where there is no match | `how="left"` |
| **`apply()`** | Calls a function on every value (or every row) and collects the results | `orders["rating"].apply(rating_label)` |
| **Pivot table** | A summary table with one variable's values as rows, another's as columns, and an aggregate in each cell | cities by payment method |
| **`to_csv()`** | A method that writes a DataFrame to a CSV file | `orders.to_csv(path, index=False)` |
| **Data pipeline** | A fixed sequence of processing steps that turns raw data into clean, usable data | load, clean, check, save |

Terms used here but taught earlier: *Series*, *DataFrame*, *index*, *`NaN`*, *`loc`*, *boolean indexing* and *Copy-on-Write* (Day 20), *vectorisation* (Day 18), *decorator* and timing code (Day 17), *type hints* and *docstrings* (Day 16), *lambda expression* (Day 5), *group-by aggregation* and the *counting pattern* (Day 6).

## Recall

1. `df.loc[10:20]` and `df.iloc[10:20]` on a DataFrame with the default index: how many rows does each return?
2. Why must each condition be wrapped in parentheses in `orders[(orders["items"] > 3) & (orders["rating"] == 5)]`?
3. On Day 6 you wrote `totals[category] = totals.get(category, 0) + amount` inside a loop. What did the finished dictionary contain?

<details>
<summary>Answers</summary>

1. `loc[10:20]` returns 11 rows, because a label slice includes its end. `iloc[10:20]` returns 10 rows, because a position slice excludes its stop.
2. `&` has a higher precedence than `>` and `==`. Without parentheses, Python evaluates `3 & orders["rating"]` first, and the expression fails.
3. One key per category, with the total amount for that category as its value. This is a group-by aggregation, which `groupby()` performs in one line.

</details>

---

## 1. The Data Cleaning Workflow

![The six data cleaning steps in order: inspect with info, missing values with isna, duplicates with duplicated, text with the str methods, types with astype, and validate and save with to_csv. Never edit the raw file.](images/cleaning-flow.svg)

**Data cleaning** is the process of finding and correcting problems in raw data so that it can be analysed reliably: missing values, duplicate records, inconsistent text and incorrect data types. It follows the same order on almost every dataset. Each step involves a decision about what the data **means**, not only a technical operation, so the order below is also a checklist of questions:

| Step | Question to ask | pandas tools |
|---|---|---|
| 1. Inspect | What is in the data, and what looks wrong? | `info()`, `describe()`, `unique()` |
| 2. Missing values | Which values are missing, and what does "missing" mean here? | `isna()`, `fillna()`, `dropna()` |
| 3. Duplicates | Is any record stored twice? | `duplicated()`, `drop_duplicates()` |
| 4. Text | Is the same value written in different ways? | `.str` methods, `replace()`, `map()` |
| 5. Types | Does every column have the right dtype? | `astype()`, `pd.to_datetime()` |
| 6. Validate and save | Do the numbers now make sense? | `value_counts()`, `to_csv()` |

Two rules apply throughout:

- **Never edit the raw file.** Load it, clean it in code, and save the result as a new file. The raw file stays the single source of truth, so any mistake is fixed by correcting the script and running it again.
- **Document every decision.** Write a comment stating why a value was filled or dropped. Reviewers, and you in six months, need the reason as well as the code.

Create `my-code/clean_orders.py` with the setup below. Add each later example in this lesson to the same file, in order:

```python
from pathlib import Path

import numpy as np
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
orders = pd.read_csv(DATA_DIR / "food_orders.csv")

print(orders.shape)
```

Output:

```
(500, 10)
```

---

## 2. Finding Missing Values

When `read_csv()` finds an empty cell, pandas stores it as a missing value, displayed as `NaN`. **`isna()`** returns a boolean DataFrame of the same shape, with `True` wherever a value is missing. Because `True` counts as 1 and `False` as 0, calling `sum()` on the result gives the number of missing values in each column. This is usually the first check run on any new dataset:

![Four rows of orders, labels 0, 497, 498 and 499, with the columns delivery_minutes, rating and payment_method. rating is NaN in rows 497 and 498. isna() gives a grid of the same shape that is True exactly where a value is missing. .sum() counts the True values in each column: 0, 2 and 0 for these rows. On all 500 rows the counts are 9, 59 and 7.](images/isna-sum.svg)

```python
print(orders.isna().sum())
```

Output:

```
order_id             0
order_date           0
city                 0
restaurant_id        0
cuisine              0
items                0
order_value          0
delivery_minutes     9
rating              59
payment_method       7
dtype: int64
```

The percentage of missing values is often more informative than the count, because it shows how much of the column is affected. The mean of a boolean column is the share of `True` values (Day 20):

```python
missing_pct = (orders.isna().mean() * 100).round(1)
print(missing_pct[missing_pct > 0])
```

Output:

```
delivery_minutes     1.8
rating              11.8
payment_method       1.4
dtype: float64
```

`missing_pct[missing_pct > 0]` keeps only the columns that have missing values.

To count the rows with **at least one** missing value, use `any(axis=1)`, which checks across each row instead of down each column:

```python
print(orders.isna().any(axis=1).sum())
```

Output:

```
75
```

### Why `== np.nan` never works

A common mistake is to test for missing values with `==`. The first line below is the wrong way and the second is the right way:

```python
print((orders["rating"] == np.nan).sum())
print(orders["rating"].isna().sum())
```

Output:

```
0
59
```

By the floating-point standard, `NaN` is not equal to any value, including another `NaN`. Every `==` comparison with `NaN` returns `False`, so the first line finds nothing and raises no error. Use `isna()`, or its opposite `notna()`, for every missing-value test.

---

## 3. Handling Missing Values

There are three ways to handle a missing value: keep it, fill it with an estimate, or drop the row. No option is correct in general. The choice depends on what the missing value **means** in that column, and it changes the results of every later calculation:

![Three rows of delivery_minutes: 36.0, a missing value and 56.0. Keeping leaves the NaN in place. fillna(34.0) puts the median, 34.0, in the gap. dropna() removes the row with the gap.](images/fill-or-drop.svg)

| Option | Method | When to use |
|---|---|---|
| Keep them as `NaN` | none | the absence itself is information, and calculations can skip it |
| Fill them (**imputation**) | `fillna(value)` | a reasonable estimate exists and the column is needed for every row |
| Drop the rows | `dropna(subset=[...])` | the row is useless without the value, and few rows are affected |

### `rating`: keep the missing values

A missing rating means the customer chose not to rate the order. Filling it with 0 would record an opinion that nobody gave, and it distorts the result considerably:

```python
print(f"{orders['rating'].mean():.2f}")
print(f"{orders['rating'].fillna(0).mean():.2f}")
```

Output:

```
4.30
3.80
```

The average among customers who rated is 4.30. Filling with 0 lowers it to 3.80, which would make the service look considerably worse than it is. pandas statistics such as `mean()` skip `NaN` by default, so the correct choice is to leave `rating` unchanged.

### `delivery_minutes`: fill with the median

Every delivered order has a delivery time, so a missing value here is a recording error, probably a tracking failure, not a meaningful absence. Only 9 values (1.8%) are affected, so an estimate is acceptable. The median is a better estimate than the mean because a few very slow deliveries do not shift it:

```python
median_delivery = orders["delivery_minutes"].median()
orders["delivery_minutes"] = orders["delivery_minutes"].fillna(median_delivery)

print(median_delivery)
print(orders["delivery_minutes"].isna().sum())
```

Output:

```
34.0
0
```

The pattern is: compute the fill value, call `fillna()`, and **assign the result back** to the column. `fillna()` returns a new Series and leaves the original unchanged.

`payment_method` is also missing in 7 rows. Section 5 labels those rows `"Unknown"` after cleaning the text.

### Dropping rows

`dropna()` removes rows that contain missing values. With no arguments, it removes every row that has a missing value in **any** column:

```python
print(len(orders.dropna()))
print(len(orders.dropna(subset=["payment_method"])))
```

Output:

```
434
493
```

The first call would discard 66 orders, including the 59 without a rating, although their other values are valid. Use `subset=` to drop only the rows that lack a value the analysis requires. Both lines only print lengths: `orders` is unchanged because the results are not assigned.

---

## 4. Removing Duplicate Rows

A **duplicate row** is a row that is identical to another row in every column. Duplicates usually come from the same records being exported or loaded twice. They inflate every count and total, so a revenue report built on duplicated orders overstates revenue.

![Rows 108 and 109 are identical: order 100109, 2026-01-23, Biryani, 258. Rows 149 and 150 are identical too: order 100149, 2026-02-01, Desserts, 373. duplicated() is False for the first copy and True for each later copy. drop_duplicates() keeps the first copy, rows 108 and 149, so 500 rows become 496.](images/drop-duplicates.svg)

```python
print(orders.duplicated().sum())

duplicate_rows = orders[orders.duplicated(keep=False)]
print(duplicate_rows[["order_id", "order_date", "cuisine", "order_value"]])
```

Output:

```
4
     order_id  order_date       cuisine  order_value
108    100109  2026-01-23       Biryani          258
109    100109  2026-01-23       Biryani          258
149    100149  2026-02-01      Desserts          373
150    100149  2026-02-01      Desserts          373
210    100209  2026-02-11       Biryani          879
211    100209  2026-02-11       Biryani          879
418    100416  2026-03-18  North Indian          521
419    100416  2026-03-18  North Indian          521
```

How it works:

- `duplicated()` returns `True` for every repeated row **after** its first appearance, so its sum is the number of extra copies: 4.
- `keep=False` marks **all** copies, which lets you inspect each pair side by side before removing anything.

`drop_duplicates()` keeps the first copy of each row and removes the rest:

```python
orders = orders.drop_duplicates()

print(len(orders))
print(orders["order_id"].is_unique)
```

Output:

```
496
True
```

`is_unique` confirms that every `order_id` now appears exactly once. An ID column should identify each record uniquely, so this check belongs in every cleaning script.

---

## 5. Cleaning Text with the `.str` Accessor

An **accessor** is an attribute of a Series that groups methods for one kind of data. The **`.str` accessor** provides vectorised versions of Python's string methods: `orders["city"].str.strip()` applies `strip()` to every value in the column and skips missing values. A Series has no `strip()` or `lower()` method of its own, so text cleaning always goes through `.str`.

![Four messy city values pass through three steps. str.strip() removes the space in " Pune". str.title() turns PUNE and pune into Pune. replace() changes Bangalore to Bengaluru. The result is two clean names.](images/str-chain.svg)

### Counting the variants with `value_counts()`

**`value_counts()`** counts how often each distinct value appears, from most to least common. On a text column, it shows the spelling variants at a glance:

```python
print(orders["city"].value_counts().head(8))
```

Output:

```
city
Hyderabad    118
Delhi        102
Pune          98
Mumbai        79
Bengaluru     65
 Pune          3
HYDERABAD      3
pune           3
Name: count, dtype: int64
```

`orders["city"].nunique()` still reports 24 distinct values, as on Day 20. Three operations, chained, reduce them to five:

```python
orders["city"] = (
    orders["city"]
    .str.strip()                          # remove leading and trailing spaces
    .str.title()                          # "PUNE" and "pune" become "Pune"
    .replace({"Bangalore": "Bengaluru"})  # one official name per city
)

print(orders["city"].value_counts())
```

Output:

```
city
Hyderabad    128
Pune         109
Delhi        106
Mumbai        83
Bengaluru     70
Name: count, dtype: int64
```

How it works:

1. `.str.strip()` removes spaces at both ends, so `" Pune"` and `"Pune "` become `"Pune"`.
2. `.str.title()` capitalises the first letter of each word and lowercases the rest, so `"PUNE"` and `"pune"` become `"Pune"`.
3. `replace()` with a dictionary replaces whole values: the former name `Bangalore` becomes the official name `Bengaluru`.
4. The outer parentheses allow one method per line, each with a comment. This is method chaining (Day 2).

The 24 variants are now five cities, and the counts add up to 496.

### Mapping values to a fixed list

`title()` is not suitable for `payment_method`, because it would turn `UPI` into `Upi`. Instead, convert every value to lowercase, then translate it to its official name with `map()` and a dictionary:

```python
payment_names = {"upi": "UPI", "card": "Card", "cash": "Cash", "wallet": "Wallet"}

orders["payment_method"] = (
    orders["payment_method"]
    .str.strip()
    .str.lower()
    .map(payment_names)
    .fillna("Unknown")
)

print(orders["payment_method"].value_counts())
```

Output:

```
payment_method
UPI        276
Card        98
Cash        63
Wallet      52
Unknown      7
Name: count, dtype: int64
```

`map()` looks up each value in the dictionary. A value that is not a key, including a missing value, becomes `NaN`, and `fillna("Unknown")` then labels those rows. The two methods differ only in how they treat values that are not in the dictionary:

| Method | Value found in the dictionary | Value not found |
|---|---|---|
| `replace(dict)` | replaced | **kept unchanged** |
| `map(dict)` | replaced | becomes `NaN` |

Use `map()` when the complete list of valid values is known in advance. Any unexpected value then appears as `NaN`, where a missing-value check will catch it, instead of passing through unnoticed. Use `replace()` to correct a few known variants and keep everything else.

### Other useful `.str` methods

```python
print(orders["cuisine"].str.contains("Indian").sum())
print(orders["restaurant_id"].str.startswith("R").all())
print(orders["cuisine"].str.upper().head(3).tolist())
print(orders["restaurant_id"].str[1:].head(3).tolist())
```

Output:

```
129
True
['CHINESE', 'NORTH INDIAN', 'DESSERTS']
['006', '020', '005']
```

| Method | Returns |
|---|---|
| `.str.lower()`, `.str.upper()`, `.str.title()` | the text in a different case |
| `.str.strip()` | the text without leading and trailing spaces |
| `.str.replace("a", "b")` | the text with every `"a"` replaced by `"b"` inside each value |
| `.str.contains("x")` | `True` where the text contains `"x"` |
| `.str.startswith("x")`, `.str.endswith("x")` | `True` where the text starts or ends with `"x"` |
| `.str.len()` | the number of characters |
| `.str[1:]` | a slice of each value, as with Python strings |
| `.str.split(",")` | a list of parts for each value |

`.all()` returns `True` only if every value is `True`. Here it confirms that every restaurant ID follows the expected format and starts with `R`.

---

## 6. Converting Data Types

A column's **dtype** determines which operations pandas allows on it and how values compare and sort. A column with the wrong dtype produces errors that are hard to notice: dates stored as text do not support date arithmetic, and numbers stored as text are joined as strings instead of added. Correct the types before any analysis.

![The text "2026-01-03" has dtype str. pd.to_datetime() turns it into a real date, dtype datetime64, shown as 2026-01-03 00:00:00. The .dt accessor then reads its parts: .dt.month gives 1, .dt.day_name() gives Saturday, and .dt.day_of_week gives 5, so day_of_week >= 5 marks it as a weekend: True.](images/datetime-parts.svg)

### Dates with `pd.to_datetime()`

**`datetime64`** is the pandas dtype for points in time. `pd.to_datetime()` parses text such as `"2026-01-03"` into it, after which the column supports date comparisons, date ranges and extraction of parts such as the month:

```python
print(orders["order_date"].dtype)
orders["order_date"] = pd.to_datetime(orders["order_date"])
print(orders["order_date"].dtype)
print(orders["order_date"].min(), "to", orders["order_date"].max())
```

Output:

```
str
datetime64[us]
2026-01-01 00:00:00 to 2026-03-31 00:00:00
```

`datetime64[us]` means date-and-time values stored with microsecond precision. The time is midnight because the file contains dates only.

### Date parts with the `.dt` accessor

The **`.dt` accessor** does for date columns what `.str` does for text: it provides vectorised methods that extract parts of each date. Month, weekday and weekend flags are common derived columns in sales and demand analysis:

```python
orders["month"] = orders["order_date"].dt.month
orders["weekday"] = orders["order_date"].dt.day_name()
orders["is_weekend"] = orders["order_date"].dt.day_of_week >= 5

first_days = orders.drop_duplicates(subset="order_date")
print(first_days[["order_date", "month", "weekday", "is_weekend"]].head(4))
```

Output:

```
   order_date  month   weekday  is_weekend
0  2026-01-01      1  Thursday       False
4  2026-01-02      1    Friday       False
12 2026-01-03      1  Saturday        True
16 2026-01-04      1    Sunday        True
```

- `drop_duplicates(subset="order_date")` keeps the first order of each date, so the four rows show four different days.
- `day_of_week` numbers the days from Monday = 0 to Sunday = 6, so `>= 5` means Saturday or Sunday.
- The month is stored as a number, not a name such as `"January"`, because numbers sort in calendar order while names sort alphabetically (February, January, March).

### Numbers with `astype()`

`astype()` converts a column to another dtype. After filling, `delivery_minutes` has no missing values, so it can be stored as integers again:

```python
orders["delivery_minutes"] = orders["delivery_minutes"].astype(int)
print(orders["delivery_minutes"].dtype)
```

Output:

```
int64
```

`rating` still has missing values, so `astype(int)` would fail: the NumPy `int64` dtype has no representation for a missing value. pandas provides a **nullable integer** dtype, `Int64` with a capital `I`, which holds whole numbers and missing values in the same column:

```python
print(orders["rating"].astype("Int64").head(8).tolist())
```

Output:

```
[5, 5, 5, 3, 3, 3, 4, <NA>]
```

The missing value is shown as `<NA>`. In this lesson `rating` stays `float64`, because the mean and other statistics give the same results either way.

### Text that should be numbers: `pd.to_numeric()`

Amounts exported from spreadsheets and billing systems often arrive as text, such as `"1,200"` or `"Rs. 300"`. `pd.to_numeric()` converts text to numbers. With `errors="coerce"`, any value it cannot convert becomes `NaN` instead of raising an error:

```python
raw_amounts = pd.Series(["450", "1,200", "Rs. 300", "pending"])

print(pd.to_numeric(raw_amounts, errors="coerce").tolist())

cleaned = raw_amounts.str.replace("Rs. ", "").str.replace(",", "")
print(pd.to_numeric(cleaned, errors="coerce").tolist())
```

Output:

```
[450.0, nan, nan, nan]
[450.0, 1200.0, 300.0, nan]
```

Without cleaning, only `"450"` converts. After removing `"Rs. "` and the comma, three of the four values convert, and `"pending"`, which is not a number, becomes `NaN`. `coerce` converts bad values silently, so after every use, count the new `NaN` values to know how much data was lost.

---

## 7. Counting Categories with `value_counts()`

Once the text is clean, `value_counts()` gives reliable category counts. `normalize=True` returns proportions instead of counts:

```python
payment_share = orders["payment_method"].value_counts(normalize=True)
print((payment_share * 100).round(1))
```

Output:

```
payment_method
UPI        55.6
Card       19.8
Cash       12.7
Wallet     10.5
Unknown     1.4
Name: proportion, dtype: float64
```

UPI accounts for more than half of all orders. A figure like this feeds business decisions, for example whether cash on delivery is still worth its handling cost.

Called on several columns, `value_counts()` counts each combination of values:

```python
print(orders[["is_weekend", "cuisine"]].value_counts().head(4))
```

Output:

```
is_weekend  cuisine
False       Desserts        78
            Chinese         75
            Fast Food       71
            North Indian    56
Name: count, dtype: int64
```

---

## 8. Group-By Aggregation with `groupby()`

A **group-by aggregation** computes one summary value, such as a total or an average, for each group of rows that share a key value. It answers questions of the form "revenue per city" or "average rating per cuisine", which make up most business reporting. On Day 6 you did this with a loop and a dictionary. **`groupby()`** does it in one line, in three steps called **split-apply-combine**:

![groupby works in three steps. Split the rows into groups by city. Apply a function, here the mean, to each group. Combine the results into one small table: Delhi 4.0, Goa 4.6, Pune 4.4.](images/groupby.svg)

1. **Split** the rows into groups that share a value in the key column.
2. **Apply** an **aggregation function**, a function that reduces many values to one, such as `sum` or `mean`, to each group.
3. **Combine** the results into a new Series or DataFrame, with the group keys as the index.

### One column, one function

```python
revenue_by_city = orders.groupby("city")["order_value"].sum().sort_values(ascending=False)
print(revenue_by_city)
```

Output:

```
city
Hyderabad    48596
Delhi        44604
Pune         39079
Mumbai       30647
Bengaluru    27869
Name: order_value, dtype: int64
```

The expression reads from left to right: group the orders by city, select the `order_value` column of each group, sum it, then sort the result.

### Several functions at once

`agg()` accepts a list of function names:

```python
print(orders.groupby("cuisine")["order_value"].agg(["count", "mean", "median"]).round(1))
```

Output:

```
              count   mean  median
cuisine
Biryani          46  660.4   585.5
Chinese          99  404.5   354.0
Desserts         97  317.0   291.0
Fast Food        97  329.6   278.0
North Indian     70  407.4   372.5
Pizza            28  501.1   492.0
South Indian     59  255.8   232.0
```

For every cuisine the mean is higher than the median, as it was for the whole dataset on Day 20: each cuisine has a few very large orders that raise the mean.

### Named aggregation: a complete summary table

**Named aggregation** is a form of `agg()` in which each keyword argument defines one output column as `new_name=("column", "function")`. It summarises different columns with different functions in one call and gives the result readable column names, which makes it the usual way to build a report table:

```python
city_summary = orders.groupby("city").agg(
    orders=("order_id", "count"),
    revenue=("order_value", "sum"),
    avg_value=("order_value", "mean"),
    avg_delivery=("delivery_minutes", "mean"),
    avg_rating=("rating", "mean"),
    ratings=("rating", "count"),
).round(1)

print(city_summary.sort_values("avg_delivery"))
```

Output:

```
           orders  revenue  avg_value  avg_delivery  avg_rating  ratings
city
Pune          109    39079      358.5          29.6         4.5       96
Hyderabad     128    48596      379.7          31.5         4.4      112
Delhi         106    44604      420.8          34.9         4.3       93
Mumbai         83    30647      369.2          36.6         4.1       72
Bengaluru      70    27869      398.1          40.2         4.2       65
```

What the table shows:

- Pune and Hyderabad have the fastest deliveries and the highest ratings.
- Bengaluru has the slowest deliveries, and Bengaluru and Mumbai have the lowest ratings.
- Slower delivery and lower ratings appear together. Week 4 examines this relationship with charts.

`("rating", "count")` counts only ratings that are not missing, so `ratings` is lower than `orders`. The function `"size"` counts all rows, missing values included.

### Grouping by two columns

Passing a list of columns groups by each combination of their values. `reset_index()` then turns the group keys back into ordinary columns, the layout that plotting libraries and CSV files expect:

```python
monthly = (
    orders.groupby(["month", "is_weekend"])["order_value"]
    .agg(["count", "mean"])
    .round(1)
    .reset_index()
)
print(monthly)
```

Output:

```
   month  is_weekend  count   mean
0      1       False    116  378.8
1      1        True     31  433.6
2      2       False    120  382.4
3      2        True     36  326.2
4      3       False    142  404.7
5      3        True     51  359.0
```

---

## 9. Combining Tables with `merge()`

A **merge** (also called a **join**) combines two DataFrames into one by matching values in a shared column, the **join key**. Real data is usually split across several tables in this way. The orders table stores only a `restaurant_id` for each order, while the restaurant names and opening years are in `restaurants.csv`, with one row per restaurant. Storing each restaurant's details once and referring to them by ID avoids repeating them in thousands of order rows, and a merge brings them back together for analysis.

![merge joins two tables on a shared key column. Orders has order_id and cust_id. Customers has cust_id and name. Matching rows on cust_id gives one table with order_id, cust_id and name.](images/merge.svg)

![Inner join versus left join. orders has restaurant_id values R020, R030, R041 and R042. details lists R020 Coastal Kitchen and R030 Urban Handi but not R041 or R042. how="inner" keeps only matching keys, so the orders for R041 and R042 disappear without a warning: 472 of 496 rows. how="left" keeps every order and fills NaN where no restaurant matches: all 496 rows, 24 without a name.](images/join-types.svg)

```python
restaurants = pd.read_csv(DATA_DIR / "restaurants.csv")

print(restaurants.shape)
print(restaurants.head(3))
```

Output:

```
(40, 5)
  restaurant_id      restaurant_name       city       cuisine  opened_year
0          R001  Blue Plate Pizzeria  Bengaluru         Pizza         2012
1          R002      Saffron Kitchen  Bengaluru  North Indian         2018
2          R003          Green Handi  Bengaluru       Biryani         2021
```

Both tables have a `restaurant_id` column, so it is the join key.

### Inner join and left join

```python
details = restaurants[["restaurant_id", "restaurant_name", "opened_year"]]

inner = pd.merge(orders, details, on="restaurant_id", how="inner")
left = pd.merge(orders, details, on="restaurant_id", how="left")

print(len(orders), len(inner), len(left))
print(left["restaurant_name"].isna().sum())
```

Output:

```
496 472 496
24
```

- An **inner join** (`how="inner"`) keeps only the rows whose key appears in both tables. It returned 472 rows: 24 orders were dropped without any warning.
- A **left join** (`how="left"`) keeps every row of the left table, `orders`, and fills `NaN` where no restaurant matches. All 496 orders are kept, and 24 have no name.

Silently dropped rows are one of the most common sources of wrong totals in data pipelines. When the left table is the main data, use a left join and then inspect the rows that did not match. `indicator=True` adds a column named `_merge` that records where each row was found:

```python
check = pd.merge(orders, details, on="restaurant_id", how="left", indicator=True)

print(check["_merge"].value_counts())
print(check.loc[check["_merge"] == "left_only", "restaurant_id"].unique().tolist())
```

Output:

```
_merge
both          472
left_only      24
right_only      0
Name: count, dtype: int64
['R041', 'R042']
```

Restaurants `R041` and `R042` receive orders but are missing from the restaurant list. In a company, this is a data-quality issue to report to the team that maintains that list. To find the opposite case, restaurants with no orders at all, use `isin()`:

```python
no_orders = restaurants[~restaurants["restaurant_id"].isin(orders["restaurant_id"])]
print(no_orders)
```

Output:

```
   restaurant_id     restaurant_name   city       cuisine  opened_year
17          R018     Tandoor Burgers  Delhi     Fast Food         2014
39          R040  Street Idli Corner   Pune  South Indian         2026
```

The four join types:

| `how=` | Keeps |
|---|---|
| `"inner"` | only keys present in both tables |
| `"left"` | every row of the left table |
| `"right"` | every row of the right table |
| `"outer"` | every row of both tables |

### Overlapping column names

`city` and `cuisine` appear in both files. When the full tables are merged, pandas keeps both versions and adds the suffixes `_x` (left table) and `_y` (right table):

```python
both = pd.merge(orders, restaurants, on="restaurant_id", how="left")
print([col for col in both.columns if col.endswith(("_x", "_y"))])
```

Output:

```
['city_x', 'cuisine_x', 'city_y', 'cuisine_y']
```

After this merge, `both["city"]` raises a `KeyError`, because the column is now called `city_x`. This is why the earlier examples first selected only the needed columns from `restaurants` into `details`. Select the columns before merging.

### Using the merged data

With restaurant names attached, the orders can be ranked by restaurant revenue:

```python
orders = left

top_restaurants = (
    orders.groupby(["restaurant_id", "restaurant_name", "city"])
    .agg(orders=("order_id", "count"), revenue=("order_value", "sum"), avg_rating=("rating", "mean"))
    .round(2)
    .sort_values("revenue", ascending=False)
    .head(5)
)
print(top_restaurants)
```

Output:

```
                                               orders  revenue  avg_rating
restaurant_id restaurant_name       city
R020          Coastal Kitchen       Delhi          44    19163        4.44
R030          Urban Handi           Hyderabad      25    14522        3.92
R035          Red Chilli Noodle Bar Pune           28    11663        4.44
R036          Street Burgers        Pune           35    11120        4.45
R027          Coastal Bites         Hyderabad      28     9803        4.54
```

`orders = left` makes the merged table the working table from here on. Grouping by `restaurant_id`, `restaurant_name` and `city` keeps the name and city in the result. Grouping by name alone would be wrong, because two different restaurants can share a name, and the ID is the only column guaranteed to tell them apart.

---

## 10. Custom Logic with `apply()`

![Calling apply(rating_label) on the rating column runs the function once for every value. 5.0 becomes Positive, a missing value becomes Not rated, 3.0 becomes Neutral and 2.0 becomes Negative. The results form the new column sentiment.](images/apply-each.svg)

**`apply()`** calls a Python function on every value of a Series and collects the return values in a new Series. It is used for rules that are clearer as a function with several branches than as a single column expression, such as turning a rating into a sentiment label:

```python
def rating_label(rating: float) -> str:
    """Convert a 1-5 rating into a sentiment label."""
    if pd.isna(rating):
        return "Not rated"
    if rating >= 4:
        return "Positive"
    if rating == 3:
        return "Neutral"
    return "Negative"


orders["sentiment"] = orders["rating"].apply(rating_label)
print(orders["sentiment"].value_counts())
```

Output:

```
sentiment
Positive     377
Not rated     58
Neutral       57
Negative       4
Name: count, dtype: int64
```

How it works:

- `apply(rating_label)` passes the function object itself, without parentheses, as with `key=` functions on Day 5. pandas calls it once per value.
- `pd.isna()` tests a single value. The missing-value check comes first because `NaN >= 4` and `NaN == 3` are both `False`, so without it a missing rating would fall through to `"Negative"`.

For a one-line rule, a lambda expression (Day 5) is sufficient:

```python
orders["value_band"] = orders["order_value"].apply(lambda value: "High" if value >= 500 else "Standard")
print(orders["value_band"].value_counts())
```

Output:

```
value_band
Standard    368
High        128
Name: count, dtype: int64
```

### `apply()` on rows, and why vectorised code is preferred

With `axis=1`, `apply()` passes each **row** to the function as a Series, so the rule can use several columns. In this example, the delivery platform issues a Rs. 100 coupon when an order of Rs. 500 or more takes longer than 45 minutes:

```python
def coupon_due(row: pd.Series) -> bool:
    """Return True if the order qualifies for a late-delivery coupon."""
    return row["order_value"] >= 500 and row["delivery_minutes"] > 45


orders["coupon"] = orders.apply(coupon_due, axis=1)
print(orders["coupon"].sum())

coupon_fast = (orders["order_value"] >= 500) & (orders["delivery_minutes"] > 45)
print(coupon_fast.sum())
```

Output:

```
15
15
```

Both give the same answer at very different speeds. `apply(axis=1)` builds a Series for each row and calls a Python function on it, while the vectorised version compares whole columns at once in NumPy's compiled code. Timing both with `time.perf_counter()` shows the difference:

```python
import time

start = time.perf_counter()
orders.apply(coupon_due, axis=1)
apply_ms = (time.perf_counter() - start) * 1000

start = time.perf_counter()
(orders["order_value"] >= 500) & (orders["delivery_minutes"] > 45)
vector_ms = (time.perf_counter() - start) * 1000

print(f"apply(axis=1): {apply_ms:.2f} ms")
print(f"vectorised   : {vector_ms:.2f} ms")
```

Sample output (timings differ on every run and every computer):

```
apply(axis=1): 2.41 ms
vectorised   : 0.15 ms
```

On 496 rows the difference is not noticeable. On millions of rows, `apply(axis=1)` can take minutes, while the vectorised version still finishes in a fraction of a second. The working rule:

- Use vectorised column operations by default.
- Use `apply()` only when the rule cannot be expressed with column operations.
- Do not use `iterrows()` for calculations. It is acceptable for printing a small summary table, as in Section 13.

---

## 11. Pivot Tables

A **pivot table** is a summary table in which the values of one column become the row labels, the values of another column become the column labels, and each cell holds an aggregate, such as a count, total or average, for that combination. It is the same tool as a spreadsheet pivot table, but defined in code, so it can be rebuilt exactly whenever the data changes.

![A small example of pivot_table. A long table of orders with city and payment_method becomes a grid with one row per city and one column per payment method. Each cell counts the orders, so Pune paid by UPI twice.](images/pivot-table.svg)

```python
payment_by_city = orders.pivot_table(
    index="city",
    columns="payment_method",
    values="order_id",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total",
)
print(payment_by_city)
```

Output:

```
payment_method  Card  Cash  UPI  Unknown  Wallet  Total
city
Bengaluru         17     9   38        0       6     70
Delhi             22     9   58        4      13    106
Hyderabad         16    20   77        0      15    128
Mumbai            19    15   43        1       5     83
Pune              24    10   60        2      13    109
Total             98    63  276        7      52    496
```

How it works:

| Argument | Meaning |
|---|---|
| `index="city"` | one row per city |
| `columns="payment_method"` | one column per payment method |
| `values="order_id"`, `aggfunc="count"` | each cell counts the orders in that combination |
| `fill_value=0` | combinations with no orders show `0` instead of `NaN` |
| `margins=True` | adds row and column totals, named `Total` |

A second pivot table shows the average order value per city for each month:

```python
value_by_month = orders.pivot_table(
    index="city", columns="month", values="order_value", aggfunc="mean"
).round(0)
print(value_by_month)
```

Output:

```
month          1      2      3
city
Bengaluru  403.0  401.0  389.0
Delhi      523.0  344.0  397.0
Hyderabad  345.0  358.0  419.0
Mumbai     309.0  369.0  417.0
Pune       351.0  386.0  345.0
```

A pivot table is a group-by on two columns, laid out as a grid. `orders.groupby(["city", "month"])["order_value"].mean()` contains the same numbers as one long column. Use the grid for tables that people will read, and the long form when the result is passed to further code, such as a plotting function.

---

## 12. Saving Results with `to_csv()`

![Top: orders.to_csv(path) also writes the index, so the file starts with an empty header cell and the numbers 0, 1 and so on, and reading it back adds an extra column called Unnamed: 0. Bottom: orders.to_csv(path, index=False) writes only the real columns, and reading it back gives the same columns as before.](images/csv-index.svg)

**`to_csv()`** writes a DataFrame to a CSV file. Saving the cleaned data lets later scripts, such as the charts in Week 4, start from clean data without repeating the cleaning. Write generated files to an `output` folder next to the script, kept separate from the raw data, and create the folder if it does not exist:

```python
OUTPUT_DIR = Path(__file__).resolve().parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

clean_path = OUTPUT_DIR / "food_orders_clean.csv"
orders.to_csv(clean_path, index=False)
city_summary.to_csv(OUTPUT_DIR / "city_summary.csv")

print(clean_path.name, clean_path.exists())
```

Output:

```
food_orders_clean.csv True
```

How it works:

- `mkdir(exist_ok=True)` creates the folder, and does nothing if it already exists.
- `index=False` omits the index. The index of `orders` holds only row numbers, and writing it would add an extra column named `Unnamed: 0` when the file is read back.
- `city_summary` is saved **with** its index, because its index holds the city names.

A CSV file stores only text, so dtypes are not saved. When the file is read back, pandas infers numeric columns again, but dates come back as `str` unless they are requested with `parse_dates`:

```python
reloaded = pd.read_csv(clean_path, parse_dates=["order_date"])

print(reloaded.shape)
print(reloaded["order_date"].dtype, reloaded["city"].nunique())
```

Output:

```
(496, 18)
datetime64[us] 5
```

The cleaned file contains the 496 unique orders, 5 cities and `datetime64` dates.

---

## 13. Combined Example: A Reusable Cleaning Pipeline

A **data pipeline** is a fixed sequence of processing steps that turns raw data into clean, usable data. Writing the cleaning steps as functions, instead of a series of notebook cells, means that next quarter's file is cleaned with one call in exactly the same way, and that each step can be tested. This script uses type hints and docstrings (Day 16) and the `__name__ == "__main__"` guard (Day 12). Save it as `my-code/pipeline.py`:

```python
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
PAYMENT_NAMES = {"upi": "UPI", "card": "Card", "cash": "Cash", "wallet": "Wallet"}


def clean_orders(raw: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw orders table."""
    df = raw.drop_duplicates()
    df["city"] = df["city"].str.strip().str.title().replace({"Bangalore": "Bengaluru"})
    df["payment_method"] = (
        df["payment_method"].str.strip().str.lower().map(PAYMENT_NAMES).fillna("Unknown")
    )
    median_delivery = df["delivery_minutes"].median()
    df["delivery_minutes"] = df["delivery_minutes"].fillna(median_delivery).astype(int)
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df


def check_orders(df: pd.DataFrame) -> None:
    """Raise ValueError if the cleaned data breaks a basic rule."""
    if not df["order_id"].is_unique:
        raise ValueError("duplicate order IDs")
    if df["city"].nunique() != 5:
        raise ValueError("unexpected city names")
    if df["delivery_minutes"].isna().any():
        raise ValueError("missing delivery times")


def main() -> None:
    raw = pd.read_csv(DATA_DIR / "food_orders.csv")
    clean = clean_orders(raw)
    check_orders(clean)

    print(f"Rows: {len(raw)} raw, {len(clean)} clean ({len(raw) - len(clean)} duplicates removed)")
    print(f"Cities: {raw['city'].nunique()} spellings reduced to {clean['city'].nunique()}")
    print()

    report = clean.groupby("city").agg(
        orders=("order_id", "count"),
        revenue=("order_value", "sum"),
        avg_delivery=("delivery_minutes", "mean"),
        avg_rating=("rating", "mean"),
    ).sort_values("revenue", ascending=False)

    print(f"{'City':<10} {'Orders':>6} {'Revenue':>12} {'Delivery':>9} {'Rating':>7}")
    for city, row in report.iterrows():
        revenue_text = f"Rs. {row['revenue']:,.0f}"
        print(
            f"{city:<10} {row['orders']:>6.0f} {revenue_text:>12} "
            f"{row['avg_delivery']:>6.1f} min {row['avg_rating']:>7.2f}"
        )


if __name__ == "__main__":
    main()
```

Output:

```
Rows: 500 raw, 496 clean (4 duplicates removed)
Cities: 24 spellings reduced to 5

City       Orders      Revenue  Delivery  Rating
Hyderabad     128   Rs. 48,596   31.5 min    4.39
Delhi         106   Rs. 44,604   34.9 min    4.29
Pune          109   Rs. 39,079   29.6 min    4.46
Mumbai         83   Rs. 30,647   36.6 min    4.11
Bengaluru      70   Rs. 27,869   40.2 min    4.17
```

How it works:

1. `clean_orders()` takes the raw DataFrame and returns a new, cleaned one. Under Copy-on-Write (Day 20), assigning to columns of `df` never modifies `raw`.
2. `check_orders()` validates the cleaned data. If a future file contains a sixth city spelling, the script stops with a clear `ValueError` instead of producing a wrong report.
3. `main()` connects the steps: load, clean, check, report. Because of the `__name__` guard, another script can run `from pipeline import clean_orders` without running the report.
4. `revenue_text` builds the string `Rs. 48,596` first, so the whole string can be right-aligned in 12 characters.

The capstone project on Days 29 and 30 uses the same structure, with separate functions for loading, cleaning, checking and reporting.

---

## 14. Week 3 Wrap-Up

This lesson completes Week 3. The table lists what each day covered and where it is used again:

| Day | Topic | Key skills | Used again in |
|---|---|---|---|
| 15 | Working with APIs | HTTP requests with `requests`, status codes, JSON responses, API keys in `.env` | Day 27 (building an API), capstone |
| 16 | Testing and type hints | `pytest`, `assert`, fixtures, parametrize, type hints, docstrings | Day 27 (`TestClient`), capstone tests |
| 17 | Generators and decorators | iterators, `yield`, generator expressions, decorators, timing code | reading large files, measuring speed |
| 18 | NumPy, part 1 | `ndarray`, dtype, shape, indexing, boolean masks, vectorisation | every data day |
| 19 | NumPy, part 2 | broadcasting, `axis`, reshaping, random numbers with a seed, `@` | Days 25 and 26 (machine learning) |
| 20 | pandas, part 1 | Series, DataFrame, `read_csv()`, `info()`, `describe()`, `loc`, `iloc`, filtering, sorting | Days 22 to 30 |
| 21 | pandas, part 2 | missing values, duplicates, `.str`, `.dt`, `groupby()`, `merge()`, `apply()`, pivot tables, `to_csv()` | Day 24 (EDA), capstone |

Week 4 builds on this clean data. Days 22 and 23 turn these summaries into charts, Day 24 runs a complete exploratory data analysis, and Days 25 and 26 train machine learning models on DataFrames prepared in the same way.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `(df["rating"] == np.nan).sum()` | no error, but the result is always 0 | `NaN` is not equal to anything, not even itself | `df["rating"].isna().sum()` |
| `df["city"].strip()` | `AttributeError: 'Series' object has no attribute 'strip'` | string methods belong to the `.str` accessor | `df["city"].str.strip()` |
| `df["items"].str.strip()` | `AttributeError: Can only use .str accessor with string values, not integer. Did you mean: 'std'?` | `.str` works only on text columns | check `df.dtypes`; convert with `astype(str)` if needed |
| `df["order_date"].dt.month` on a text column | `AttributeError: Can only use .dt accessor with datetimelike values` | the column is still `str` | convert first with `pd.to_datetime()` |
| `df["delivery_minutes"].astype(int)` with missing values | `pandas.errors.IntCastingNaNError: Cannot convert non-finite values (NA or inf) to integer. Replace or remove non-finite values or cast to an integer type that supports these values (e.g. 'Int64')` | `int64` cannot hold `NaN` | fill the missing values first, or use `astype("Int64")` |
| `pd.Series(["450", "abc"]).astype(int)` | `ValueError: invalid literal for int() with base 10: 'abc'` | a value is not a valid number | `pd.to_numeric(s, errors="coerce")` |
| `df["rating"].fillna(0, inplace=True)` | `ChainedAssignmentError` warning; nothing changes | `df["rating"]` is a temporary copy under Copy-on-Write | `df["rating"] = df["rating"].fillna(0)` |
| `df.groupby("City")` | `KeyError: 'City'` | column names are case-sensitive | `df.groupby("city")` |
| `pd.merge(orders, restaurants, on="restaurant")` | `KeyError: 'restaurant'` | the key column does not exist in a table | use the exact shared column name, `"restaurant_id"` |
| `merged["city"]` after merging two tables that both have `city` | `KeyError: 'city'` | the columns were renamed `city_x` and `city_y` | select the needed columns before merging |
| `pd.merge(..., how="inner")` with unmatched keys | no error, but rows disappear | an inner join drops rows without a match | use `how="left"` and check with `indicator=True` |
| `df.to_csv("output/clean.csv")` | `OSError: Cannot save file into a non-existent directory: 'output'` | the folder does not exist | `OUTPUT_DIR.mkdir(exist_ok=True)` first |
| `df.to_csv(path)` and reading it back | no error, but an extra `Unnamed: 0` column appears | the index was written as a column | `df.to_csv(path, index=False)` |

---

## Summary

```python
df.isna().sum()                         # missing values per column
df.isna().mean() * 100                  # percentage missing
pd.isna(value)                          # check one value
df["col"] = df["col"].fillna(value)     # imputation (assign the result back)
df.dropna(subset=["col"])               # drop rows missing a needed value

df.duplicated().sum()                   # count extra copies
df = df.drop_duplicates()               # keep the first copy of each row
df["id"].is_unique                      # check an ID column

df["col"].str.strip().str.title()       # clean text (method chaining)
df["col"].replace({"old": "new"})       # replace whole values; others kept
df["col"].map({"a": "A"})               # translate values; others become NaN
df["col"].str.contains("x")             # True where the text contains "x"

df["date"] = pd.to_datetime(df["date"]) # text to datetime64
df["date"].dt.month   .dt.day_name()   .dt.day_of_week
df["col"].astype(int)   .astype("Int64")
pd.to_numeric(s, errors="coerce")       # invalid text becomes NaN

df["col"].value_counts(normalize=True)  # counts or proportions per value

df.groupby("key")["col"].sum()          # one column, one function
df.groupby("key")["col"].agg(["count", "mean"])
df.groupby("key").agg(total=("col", "sum"), avg=("col", "mean"))
df.groupby(["a", "b"])["col"].mean().reset_index()

pd.merge(left, right, on="key", how="left", indicator=True)
df[~df["key"].isin(other["key"])]       # rows with no match in another table

df["col"].apply(function)               # custom function per value
df.apply(function, axis=1)              # custom function per row (slow)

df.pivot_table(index="a", columns="b", values="c", aggfunc="mean", fill_value=0)

df.to_csv(path, index=False)            # save without the index
pd.read_csv(path, parse_dates=["date"]) # read back with real dates
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A survey dataset has an `age` column with 3% missing values and a `feedback` column where 40% of customers left no comment. Which would you fill, which would you keep as missing, and why?

**2.** What is the difference between `replace({"upi": "UPI"})` and `map({"upi": "UPI"})` when the column also contains the value `"Card"`?

**3.** What does this code produce?

```python
orders.groupby("cuisine").agg(revenue=("order_value", "sum"), avg_rating=("rating", "mean"))
```

**4.** You merge 1,000 orders with a customer table using `how="inner"` and get 940 rows. What happened to the other 60 orders, and how would you find them?

**5.** Why does `orders.to_csv(path)` followed by `pd.read_csv(path)` produce an extra column, and how do you prevent it?

<details>
<summary>Answers</summary>

1. Fill `age`, for example with the median. Every person has an age, and only a few values are missing. Keep `feedback` missing. A missing comment means the customer chose not to write one, and inventing one would add false information.
2. `replace()` changes `"upi"` to `"UPI"` and keeps `"Card"` unchanged. `map()` changes `"upi"` to `"UPI"` but turns `"Card"` into `NaN`, because `"Card"` is not a key in the dictionary.
3. A DataFrame with one row per cuisine and two columns: `revenue`, the sum of `order_value` for that cuisine, and `avg_rating`, the mean of `rating`, skipping missing ratings.
4. Their customer IDs had no match in the customer table, so the inner join dropped them with no warning. Merge with `how="left"` and `indicator=True`, then select the rows where `_merge` equals `"left_only"`.
5. By default, `to_csv()` writes the index as the first column. `read_csv()` reads it back as a normal column named `Unnamed: 0`. Save with `index=False` when the index holds only row numbers.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
