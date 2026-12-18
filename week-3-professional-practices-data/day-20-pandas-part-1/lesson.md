# Day 20: pandas, Part 1

NumPy arrays (Days 18 and 19) are efficient for numeric data of a single type. Most business data, however, is tabular: each row is one record, such as a food order, and each column is a named field with its own type, such as a date, a city, an amount or a rating. pandas is the standard Python library for working with this kind of data.

This lesson covers the two core pandas objects, the Series and the DataFrame, and the operations that start almost every analysis: loading a CSV file, inspecting it, selecting columns and rows, filtering, sorting and adding derived columns.

**Time:** about 4 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what pandas is, how it relates to NumPy, and when to use it
- Install and import pandas inside your virtual environment
- Create a Series and a DataFrame, and describe their index, columns and dtypes
- Load a CSV file with `read_csv()` using a file path that works from any folder
- Inspect a dataset with `head()`, `tail()`, `shape`, `info()` and `describe()`
- Select columns, and select rows by label with `loc` and by position with `iloc`
- Filter rows with conditions, combining them with `&`, `|` and `~`
- Sort rows with `sort_values()` and find the largest values with `nlargest()`
- Create, rename and drop columns, and explain the pandas Copy-on-Write rule

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **pandas** | A Python library for loading, cleaning and analysing tabular data | `import pandas as pd` |
| **Tabular data** | Data arranged in rows (records) and columns (fields), like a spreadsheet | an orders table |
| **Series** | A one-dimensional labelled array: a sequence of values plus an index | one column of a table |
| **DataFrame** | A two-dimensional labelled table; each column is a Series | the whole orders table |
| **Index** | The row labels of a Series or DataFrame | `0, 1, 2, ...` or order IDs |
| **Label** | The name of a row or column, used to select it | `"city"`, `100001` |
| **`RangeIndex`** | The default index: the integers 0, 1, 2 and so on | `RangeIndex(start=0, stop=500, step=1)` |
| **`str` dtype** | The pandas 3 data type for text columns | the `city` column |
| **`read_csv()`** | A pandas function that reads a CSV file into a DataFrame | `pd.read_csv(path)` |
| **`NaN`** | "Not a Number": the marker pandas uses for a missing value | an order with no rating |
| **Non-null count** | The number of values in a column that are not missing | `441 non-null` |
| **Summary statistics** | Numbers that describe a column: count, mean, spread, minimum, quartiles and maximum | `describe()` |
| **Quartile** | One of the three values that split sorted data into four equal parts (25%, 50%, 75%) | the 50% quartile is the median |
| **Skewed distribution** | Data with a long tail on one side, so the mean is pulled away from the median | a few very large orders |
| **`loc`** | Selection of rows and columns by label | `orders_by_id.loc[100004, "city"]` |
| **`iloc`** | Selection of rows and columns by integer position | `orders.iloc[0, 2]` |
| **Boolean indexing** | Selecting the rows of a DataFrame with a Series of `True`/`False` values | `orders[orders["rating"] == 5]` |
| **Derived column** | A new column calculated from existing columns | `value_per_item` |
| **Copy-on-Write** | The pandas 3 rule that any selection behaves as an independent copy, so changing it never changes the original | changing a filtered subset |
| **Chained assignment** | Assigning through two indexing steps in a row, such as `df[mask]["col"] = x`; it never updates the original | use `df.loc[mask, "col"] = x` |

Terms used here but taught earlier: *array*, *dtype*, *shape*, *vectorisation* and *boolean mask* (Day 18), *mean*, *median* and *standard deviation* (Day 19), *CSV* and *pathlib* (Day 11), *virtual environment*, *pip* and *requirements.txt* (Day 12), *method chaining* (Day 2), *lambda expression* (Day 5).

## Recall

1. `prices = np.array([120, 45, 300, 80])`. What does `print(prices[prices > 100])` display?
2. When you read a CSV file with the `csv` module (Day 11), what type is every value you get back, and what must you do before adding up a column of amounts?
3. On Day 6 you totalled spending per category by hand. Which pattern did the loop use?

<details>
<summary>Answers</summary>

1. `[120 300]`. The comparison `prices > 100` creates a boolean mask, and indexing with the mask keeps only the elements where the mask is `True`.
2. Every value is a string. You must convert each amount with `int()` or `float()` before doing arithmetic.
3. Group-by aggregation: one accumulator per category, updated with `totals[category] = totals.get(category, 0) + amount`.

</details>

---

## 1. Why pandas

The table compares the tools from earlier lessons for a dataset of 500 food delivery orders:

![The same two orders held three ways. A list of dicts from the csv module stores every value as a string, such as "2" and "340", and every calculation needs a loop. A NumPy array holds 100001, 2, 340 and 100002, 3, 547 with one dtype and no column names. A pandas DataFrame has named columns city, items and order_value, each with its own dtype: str, int64 and int64.](images/why-dataframe.svg)

| Tool | Strength | Limitation for tabular data |
|---|---|---|
| `csv` module + list of dicts (Days 6, 11) | flexible, part of the standard library | every value is a string; every calculation needs a loop |
| NumPy array (Days 18, 19) | very fast vectorised arithmetic | one dtype for the whole array; columns have no names |
| pandas DataFrame | named columns, each with its own dtype; vectorised like NumPy | needs to be installed; uses more memory than a plain array |

**pandas** is a Python library for loading, cleaning and analysing **tabular data**, meaning data organised in rows (records) and columns (fields). It is built on NumPy: each column stores its values in an array, so the vectorised operations from Day 18 apply to pandas columns as well.

Typical uses in real projects:

- **Loading data** from CSV files, Excel files, APIs and databases.
- **Exploring and cleaning** it: missing values, messy text, duplicates (Day 21).
- **Preparing data** for machine learning. scikit-learn (Days 25 and 26) accepts DataFrames directly.
- **Reporting**: summary tables and charts (Days 22 and 23).

Compared with a spreadsheet, the main advantage is reproducibility: every step of the analysis is code, so it can be reviewed, version-controlled and rerun on next month's data without manual work.

---

## 2. Setup

pandas is a third-party package, not part of the standard library, so it must be installed into your virtual environment.

**Step 1.** Open a terminal in the repository folder. Activate the virtual environment you created on Day 12:

```
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS or Linux
source .venv/bin/activate
```

The prompt now starts with `(.venv)`. If you gave your environment a different folder name on Day 12, use that name instead of `.venv`.

**Step 2.** pandas is listed in the `requirements.txt` file from Day 12. This command installs it with everything else:

```
pip install -r requirements.txt
```

If pandas is not in your `requirements.txt`, install it directly. Then add the line `pandas==3.1.2` to the file:

```
pip install pandas==3.1.2
```

**Step 3.** Confirm the installation:

```
python -c "import pandas as pd; print(pd.__version__)"
```

Output:

```
3.1.2
```

`import pandas as pd` imports the library under the alias `pd`. This alias is the convention in the pandas documentation and in almost all published code, so use it as well. Installing pandas also installs NumPy, which it depends on.

---

## 3. The Series

A **Series** is a one-dimensional labelled array: a sequence of values of one dtype, together with an **index** that holds a label for each value. A single column of a table is a Series.

![The parts of a Series. The shaded index column holds 0 to 4, made by pandas because no index was given. The values column holds 120, 135, 98, 160 and 210. The data type is int64.](images/series.svg)

```python
import pandas as pd

daily_orders = pd.Series([120, 135, 98, 160, 210])
print(daily_orders)
```

Output:

```
0    120
1    135
2     98
3    160
4    210
dtype: int64
```

How to read this output:

- The left column is the index. No index was given, so pandas made the default **`RangeIndex`**: 0, 1, 2 and so on.
- The right column holds the values.
- `dtype: int64` is the data type of the values, as in NumPy.

### A Series with meaningful labels

A **label** is the name of a row or column, used to select it. Meaningful labels, such as weekdays or order IDs, make both the output and the selection code easier to read:

```python
daily_orders = pd.Series(
    [120, 135, 98, 160, 210],
    index=["Mon", "Tue", "Wed", "Thu", "Fri"],
    name="orders",
)

print(daily_orders)
print(daily_orders["Fri"])
print(daily_orders.index.tolist())
```

Output:

```
Mon    120
Tue    135
Wed     98
Thu    160
Fri    210
Name: orders, dtype: int64
210
['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
```

`daily_orders["Fri"]` looks up a value by its label, in the same way as a dictionary lookup (Day 6). The `name` argument sets the name of the Series; when the Series becomes part of a table, this name is used as the column name.

### Vectorised operations and methods

Arithmetic on a Series is vectorised: it applies to every value without an explicit loop, as with NumPy arrays (Day 18). Methods such as `sum()` and `mean()` reduce the Series to a single value:

```python
print(daily_orders.sum())
print(daily_orders.mean())
print(daily_orders.idxmax())

forecast = (daily_orders * 1.10).round(1)   # next week, with 10% growth
print(forecast)
```

Output:

```
723
144.6
Fri
Mon    132.0
Tue    148.5
Wed    107.8
Thu    176.0
Fri    231.0
Name: orders, dtype: float64
```

- `sum()` and `mean()` turn the Series into one number.
- `idxmax()` returns the **label** of the largest value, not the value itself. Here it identifies the busiest day.
- `daily_orders * 1.10` returns a new Series with the same labels.

### Filtering a Series

A comparison on a Series returns a new Series of `True` and `False` values. Passing that boolean Series inside square brackets keeps only the entries where it is `True`:

```python
busy_days = daily_orders[daily_orders > 130]
print(busy_days)
```

Output:

```
Tue    135
Thu    160
Fri    210
Name: orders, dtype: int64
```

This is the boolean mask from Day 18, with labels attached.

A Series can also be created from a dictionary; the keys become the index:

```python
payment_share = pd.Series({"UPI": 55, "Card": 20, "Cash": 15, "Wallet": 10})
print(payment_share)
```

Output:

```
UPI       55
Card      20
Cash      15
Wallet    10
dtype: int64
```

---

## 4. The DataFrame

A **DataFrame** is a two-dimensional labelled table. Each column is a Series with its own dtype, and all columns share one index (the row labels). The most direct way to create one is from a dictionary of lists, where each key is a column name and each list holds that column's values:

![The parts of a DataFrame. Column names run along the top, the index runs down the left side, each row is one record, and each single column is a Series.](images/dataframe.svg)

```python
menu = pd.DataFrame({
    "dish": ["Masala Dosa", "Chicken Tikka", "Veg Biryani", "Gulab Jamun"],
    "category": ["Main", "Starter", "Main", "Dessert"],
    "price": [120, 260, 210, 80],
    "is_veg": [True, False, True, True],
})

print(menu)
```

Output:

```
            dish category  price  is_veg
0    Masala Dosa     Main    120    True
1  Chicken Tikka  Starter    260   False
2    Veg Biryani     Main    210    True
3    Gulab Jamun  Dessert     80    True
```

These attributes describe the structure of any DataFrame:

```python
print(menu.shape)
print(menu.columns.tolist())
print(menu.index)
print(menu.dtypes)
```

Output:

```
(4, 4)
['dish', 'category', 'price', 'is_veg']
RangeIndex(start=0, stop=4, step=1)
dish          str
category      str
price       int64
is_veg       bool
dtype: object
```

How it works:

- `shape` is `(rows, columns)`, as for a NumPy array.
- `columns` holds the column labels. `tolist()` turns them into a normal list for printing.
- `index` is a `RangeIndex` from 0 up to, but not including, 4.
- `dtypes` shows that **each column has its own dtype**: `str`, `int64` and `bool`. A NumPy array has a single dtype for all its elements. The **`str` dtype** is the pandas 3 type for text; earlier versions stored text as `object`, which you will still see in older code and tutorials.

### From a list of dictionaries

JSON responses from APIs and rows from `csv.DictReader` usually arrive as a list of dictionaries, one per record. `pd.DataFrame()` accepts this structure directly and uses the dictionary keys as column names:

```python
records = [
    {"id": 101, "food": "Biryani", "price": 320, "delivered": True},
    {"id": 102, "food": "Pizza", "price": 450, "delivered": False},
    {"id": 103, "food": "Dosa", "price": 120, "delivered": True},
]

recent = pd.DataFrame(records)
print(recent)
print(recent["price"].sum())
```

Output:

```
    id     food  price  delivered
0  101  Biryani    320       True
1  102    Pizza    450      False
2  103     Dosa    120       True
890
```

On Day 6 totalling these prices required a loop and an accumulator; in pandas it is a single method call on the column.

---

## 5. Loading a CSV File

The repository includes a dataset of 500 food delivery orders placed between January and March 2026 in five cities. It is stored in the `datasets` folder at the top of the repository:

![How Path(__file__).resolve().parents climbs from the script to the data. explore_orders.py is __file__. Parent 0 is my-code, parent 1 is day-20-pandas-part-1, parent 2 is week-3-professional-practices-data and parent 3 is Learning-Python, the repository root. From there, / "datasets" / "food_orders.csv" goes down to the data file.](images/path-parents.svg)

```
Learning-Python/
    datasets/
        food_orders.csv
        restaurants.csv
    week-3-professional-practices-data/
        day-20-pandas-part-1/
            lesson.md
            my-code/
                explore_orders.py      <- your script
```

The columns of `food_orders.csv`:

| Column | Meaning |
|---|---|
| `order_id` | unique number of the order |
| `order_date` | date the order was placed, as `YYYY-MM-DD` |
| `city` | city of delivery |
| `restaurant_id` | ID of the restaurant, such as `R014` |
| `cuisine` | type of food |
| `items` | number of items in the order |
| `order_value` | amount paid, in rupees |
| `delivery_minutes` | minutes from order to delivery |
| `rating` | customer rating from 1 to 5; empty if the customer did not rate |
| `payment_method` | UPI, Card, Cash or Wallet |

### A file path that does not depend on the working directory

**`read_csv()`** reads a CSV file and returns a DataFrame. It needs the path to the file, and there are two ways to write it.

**A relative path**, such as `"../../../datasets/food_orders.csv"`, is resolved from the **current working directory**: the folder the terminal is in when you run the script, not the folder where the script is saved. It therefore works only when the script is run from `my-code`; from any other folder it raises `FileNotFoundError`.

**A path built from the script's own location** works from any folder. When Python runs a script, it sets the variable `__file__` to the path of that script file. With `pathlib` (Day 11) you can move up from there to the repository root:

| Expression | Folder |
|---|---|
| `Path(__file__).resolve()` | `.../day-20-pandas-part-1/my-code/explore_orders.py` |
| `.parents[0]` | `.../day-20-pandas-part-1/my-code` |
| `.parents[1]` | `.../day-20-pandas-part-1` |
| `.parents[2]` | `.../week-3-professional-practices-data` |
| `.parents[3]` | `.../Learning-Python` (the repository root) |

Create `my-code/explore_orders.py` with the setup below. Add each later example in this lesson to the same file, below these lines:

```python
from pathlib import Path

import pandas as pd

pd.set_option("display.max_columns", None)   # show every column
pd.set_option("display.width", 150)          # allow wide lines before wrapping

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "food_orders.csv"
orders = pd.read_csv(DATA_PATH)

print(orders.shape)
```

Output:

```
(500, 10)
```

How it works:

- `resolve()` converts the path to an absolute path, so `parents` refers to real parent folders.
- The `/` operator joins path parts (Day 11).
- The two `set_option()` calls control how pandas prints tables. By default, pandas hides columns that do not fit the terminal width and shows `...` in their place. With these options, your output matches this lesson on any screen size.
- `read_csv()` uses the header row as column names, infers a dtype for each column and converts numeric text to numbers. With the `csv` module (Day 11), every value was a string.

---

## 6. First Look: `head`, `tail`, `info` and `describe`

Before computing anything on a new dataset, inspect it: the number of rows, the column names and dtypes, the missing values and a sample of the records. Problems found at this stage, such as wrong dtypes or inconsistent text, would otherwise distort every later result.

![Four methods for inspecting a new DataFrame. head() shows the first 5 rows and tail() the last rows. info() lists every column with its non-null count and dtype, for example rating 441 non-null float64. describe() gives summary statistics for numeric columns, for example order_value has mean 385.65 and median 320.50.](images/first-look.svg)

### `head()` and `tail()`

```python
print(orders.head())
```

Output:

```
   order_id  order_date        city restaurant_id       cuisine  items  order_value  delivery_minutes  rating payment_method
0    100001  2026-01-01   bengaluru          R006       Chinese      2          340              41.0     5.0           Cash
1    100002  2026-01-01       Delhi          R020  North Indian      3          547              44.0     5.0            UPI
2    100003  2026-01-01   Bengaluru          R005      Desserts      2          273              37.0     5.0            UPI
3    100004  2026-01-01      Mumbai          R014      Desserts      4          417              50.0     3.0           Card
4    100005  2026-01-02        Pune          R036     Fast Food      3          420              36.0     3.0            UPI
```

`head()` returns the first 5 rows; `head(10)` returns the first 10. `tail()` returns the last rows:

```python
print(orders.tail(3))
```

Output:

```
     order_id  order_date   city restaurant_id       cuisine  items  order_value  delivery_minutes  rating payment_method
497    100494  2026-03-31  Delhi          R019         Pizza      2          479              42.0     NaN            UPI
498    100495  2026-03-31   Pune          R035       Chinese      2          307              39.0     NaN            UPI
499    100496  2026-03-31  Delhi          R020  North Indian      4          761              39.0     3.0           Card
```

Two data-quality problems are already visible:

- The `rating` column has `NaN` in the last two rows. **`NaN`** ("Not a Number") is the marker pandas uses for a missing value. Here it means the customer did not leave a rating.
- The `city` column is inconsistent: `bengaluru` in row 0, but `Bengaluru` in row 2.

Both problems are common in real datasets. Day 21 shows how to fix them.

### `info()`: structure and missing values

```python
orders.info()
```

Output:

```
<class 'pandas.DataFrame'>
RangeIndex: 500 entries, 0 to 499
Data columns (total 10 columns):
 #   Column            Non-Null Count  Dtype
---  ------            --------------  -----
 0   order_id          500 non-null    int64
 1   order_date        500 non-null    str
 2   city              500 non-null    str
 3   restaurant_id     500 non-null    str
 4   cuisine           500 non-null    str
 5   items             500 non-null    int64
 6   order_value       500 non-null    int64
 7   delivery_minutes  491 non-null    float64
 8   rating            441 non-null    float64
 9   payment_method    493 non-null    str
dtypes: float64(2), int64(3), str(5)
memory usage: 39.2 KB
```

How to read `info()`:

| Part | Meaning |
|---|---|
| `RangeIndex: 500 entries, 0 to 499` | 500 rows, labelled 0 to 499 |
| `Non-Null Count` | the **non-null count**: how many values in the column are not missing |
| `Dtype` | the data type of the column |
| `memory usage` | approximate memory used by the DataFrame |

The counts show where data is missing: `delivery_minutes` has 491 values out of 500, so 9 are missing; `rating` is missing for 59 orders and `payment_method` for 7.

Two dtypes also need attention:

- `delivery_minutes` and `rating` are whole numbers in the file, but their dtype is `float64`. `NaN` is a float value and an `int64` column cannot hold it, so an integer column with any missing value is loaded as `float64`.
- `order_date` was loaded as `str`, not as a date, because `read_csv()` does not parse dates unless asked to. Day 21 covers date conversion.

`info()` prints its report directly and returns `None`. Call it as `orders.info()`; `print(orders.info())` prints the report followed by the word `None`.

### `describe()`: summary statistics

**Summary statistics** are numbers that describe the distribution of a column: how many values it has, their average, their spread and their range. `describe()` computes them for every numeric column. Selecting the relevant columns first keeps the output readable:

```python
numeric_cols = ["items", "order_value", "delivery_minutes", "rating"]
print(orders[numeric_cols].describe().round(2))
```

Output:

```
        items  order_value  delivery_minutes  rating
count  500.00       500.00            491.00  441.00
mean     2.63       385.65             33.82    4.30
std      1.38       245.57              8.13    0.73
min      1.00        79.00             12.00    2.00
25%      2.00       211.00             27.00    4.00
50%      2.00       320.50             34.00    4.00
75%      3.00       509.75             39.00    5.00
max      6.00      1656.00             60.00    5.00
```

| Row | Meaning |
|---|---|
| `count` | number of non-missing values |
| `mean` | the average |
| `std` | standard deviation: how far values typically are from the mean |
| `min`, `max` | smallest and largest value |
| `25%`, `50%`, `75%` | the **quartiles**: 25% of values are at or below the `25%` figure, and so on. `50%` is the median |

Interpreting the output:

- The mean order value is about Rs. 386, but the median is Rs. 320.50. A small number of very large orders (up to Rs. 1,656) raises the mean. Data with a long tail on one side is called a **skewed distribution**; for such data the median is a better description of a typical order than the mean.
- Half of all orders have 2 items or fewer (the `50%` value of `items` is 2).
- Delivery takes about 34 minutes on average, and the slowest delivery took 60 minutes.
- `order_id` was excluded deliberately. It is stored as a number, but it is an identifier, so statistics such as its mean have no meaning.

### Describing text columns

For text columns, `describe(include="str")` reports the count, the number of unique values, the most frequent value (`top`) and its frequency (`freq`):

```python
print(orders[["city", "cuisine", "payment_method"]].describe(include="str"))
```

Output:

```
             city  cuisine payment_method
count         500      500            493
unique         24        7             13
top     Hyderabad  Chinese            UPI
freq          120       99            268
```

The `city` column has **24** unique values, although the business operates in only five cities, and `payment_method` has 13 unique values for four payment methods. Listing the distinct values shows the cause:

```python
print(orders["city"].nunique())
print(sorted(orders["city"].unique()))
```

Output:

```
24
[' Bengaluru', ' Hyderabad', ' Pune', 'BENGALURU', 'Bangalore', 'Bengaluru', 'Delhi', 'Delhi ', 'HYDERABAD', 'Hyderabad', 'Hyderabad ', 'MUMBAI', 'Mumbai', 'Mumbai ', 'PUNE', 'Pune', 'Pune ', 'bengaluru', 'delhi', 'delhi  ', 'hyderabad', 'hyderabad  ', 'mumbai  ', 'pune']
```

`nunique()` returns the number of distinct values and `unique()` returns the values themselves. `"pune"`, `" Pune"` and `"PUNE"` are different strings, so pandas counts them as different cities; the quotes in the printed list make the extra spaces visible. Fields entered by people, such as city names, commonly contain this kind of inconsistency.

---

## 7. Selecting Columns

Indexing a DataFrame with one column name in square brackets returns that column as a Series:

![orders["order_value"], with one name, returns a Series: one column of 340, 547 and 273. orders[["order_id", "cuisine", "order_value"]], with a list of names, returns a DataFrame with those three columns.](images/select-columns.svg)

```python
values = orders["order_value"]
print(type(values))
print(values.head(3))
print(values.sum(), values.max())
```

Output:

```
<class 'pandas.Series'>
0    340
1    547
2    273
Name: order_value, dtype: int64
192826 1656
```

To select several columns, pass a **list** of names; the result is a DataFrame:

```python
print(orders[["order_id", "cuisine", "order_value"]].head(3))
```

Output:

```
   order_id       cuisine  order_value
0    100001       Chinese          340
1    100002  North Indian          547
2    100003      Desserts          273
```

The double brackets are not special syntax: the outer brackets perform the selection and the inner brackets are an ordinary Python list. The same selection can be written in two steps: `cols = ["order_id", "cuisine", "order_value"]`, then `orders[cols]`.

| Code | Returns |
|---|---|
| `orders["city"]` | a Series (one column) |
| `orders[["city"]]` | a DataFrame with one column |
| `orders[["city", "rating"]]` | a DataFrame with two columns |

### Why bracket notation is preferred

pandas also allows attribute access, `orders.rating`, but it is unreliable. This dataset contains one failure case: a column named `items`. A DataFrame already has a method called `items()`, so `orders.items` returns the method, not the column:

```python
print(orders["items"].sum())
print(type(orders.items))
```

Output:

```
1316
<class 'method'>
```

Attribute access also fails for column names that contain spaces, such as `"order value"`, and it cannot create new columns. Bracket notation, `orders["column"]`, works in every case, so use it consistently.

---

## 8. Selecting Rows: `loc` and `iloc`

pandas provides two indexers for selecting rows:

![orders_by_id has the order IDs 100001, 100002 and 100003 as its index labels, at positions 0, 1 and 2. iloc[1] picks position 1 and loc[100002] picks the label 100002. Here both give the same shaded row: North Indian, 547.](images/loc-iloc.svg)

- **`iloc`** selects by integer **position**, such as the first or the tenth row. The "i" stands for integer.
- **`loc`** selects by **label**, such as the row whose index label is `100004`.

### `iloc`: by position

```python
print(orders.iloc[0])
```

Output:

```
order_id                100001
order_date          2026-01-01
city                 bengaluru
restaurant_id             R006
cuisine                Chinese
items                        2
order_value                340
delivery_minutes          41.0
rating                     5.0
payment_method            Cash
Name: 0, dtype: object
```

A single row is returned as a Series whose index is the column names. `iloc` also accepts slices and lists of positions:

```python
print(orders.iloc[0:3, 0:4])      # rows 0-2, columns 0-3
print(orders.iloc[[0, 250, 499], [0, 4, 6]])
print(orders.iloc[-1, 6])         # last row, column 6 (order_value)
```

Output:

```
   order_id  order_date        city restaurant_id
0    100001  2026-01-01   bengaluru          R006
1    100002  2026-01-01       Delhi          R020
2    100003  2026-01-01   Bengaluru          R005
     order_id       cuisine  order_value
0      100001       Chinese          340
250    100248  North Indian          507
499    100496  North Indian          761
761
```

`iloc` follows the Python slicing rules from Day 5: positions start at 0, the stop position is excluded, and negative positions count from the end. The part before the comma selects rows and the part after it selects columns.

### `loc`: by label

The default labels, 0 to 499, carry no information. An order is identified by its `order_id`, so `set_index()` makes that column the index:

```python
orders_by_id = orders.set_index("order_id")

print(orders_by_id.loc[100004, "order_value"])
print(orders_by_id.loc[100001:100003, ["cuisine", "order_value", "rating"]])
```

Output:

```
417
               cuisine  order_value  rating
order_id
100001         Chinese          340     5.0
100002    North Indian          547     5.0
100003        Desserts          273     5.0
```

How it works:

- `set_index("order_id")` returns a **new** DataFrame whose index is the order IDs. The original `orders` does not change.
- `loc[row_label, column_label]` selects by row and column labels.
- **A `loc` slice includes its end label.** `100001:100003` returns three orders, including `100003`. This differs from `iloc` and from standard Python slicing.

| | `iloc` | `loc` |
|---|---|---|
| Selects by | integer position | label |
| `[0:3]` returns | rows at positions 0, 1, 2 | rows labelled from 0 to 3, inclusive |
| Columns given as | positions: `[0, 4]` | names: `["city", "rating"]` |
| Typical use | "first 10 rows", "last row" | "order 100004", "rows matching a condition" |

### When labels and positions differ

With the default `RangeIndex`, label 0 and position 0 refer to the same row, so the two indexers appear to behave identically. After sorting, they refer to different rows:

```python
by_value = orders.sort_values("order_value", ascending=False)

print(by_value.iloc[0]["order_value"])   # position 0: the largest order
print(by_value.loc[0]["order_value"])    # label 0: order 100001, now elsewhere
```

Output:

```
1656
340
```

After sorting, the row with label 0 is no longer at position 0. Before selecting a row, decide whether you need the row at a position (`iloc`) or the row with a particular label (`loc`).

---

## 9. Filtering Rows with Conditions

Filtering selects the rows that satisfy a condition. A comparison on a column returns a boolean Series with one `True` or `False` per row:

![Combining two row conditions, A: cuisine equals Biryani, and B: rating is 3 or less, drawn as two overlapping circles. (A) & (B) keeps only rows in both: the 13 low-rated Biryani orders. (A) | (B) keeps rows in either. ~(A) keeps every row that is not in A. Each condition needs its own parentheses.](images/and-or-not.svg)

![Boolean indexing. The condition order_value > 1000 gives one True or False per row: False for rows 0, 1 and 2 with values 340, 547 and 273, True for row 67 with 1166 and row 74 with 1656. Putting the condition inside orders and its brackets keeps only the True rows, 11 in total, and keeps their original index labels 67 and 74 so you can see where each row came from.](images/filter-rows.svg)

```python
is_large = orders["order_value"] > 1000
print(is_large.head())
print(is_large.sum())
```

Output:

```
0    False
1    False
2    False
3    False
4    False
Name: order_value, dtype: bool
11
```

In arithmetic, `True` counts as 1 and `False` as 0, so `sum()` returns the number of matching rows: 11 orders exceed Rs. 1,000.

Passing the boolean Series inside the brackets keeps only the `True` rows. This is called **boolean indexing**:

```python
large_orders = orders[orders["order_value"] > 1000]

print(large_orders.shape)
print(large_orders[["order_id", "cuisine", "items", "order_value"]].head())
```

Output:

```
(11, 10)
     order_id       cuisine  items  order_value
67     100068  North Indian      6         1166
74     100075       Biryani      6         1656
117    100117       Biryani      6         1623
161    100160       Chinese      5         1009
192    100191       Chinese      6         1060
```

The index labels (67, 74, 117 and so on) are preserved from the original DataFrame, so each row can be traced back to its source.

### Combining conditions: `&`, `|` and `~`

Conditions on a Series are combined with element-wise operators, not with Python's `and`, `or` and `not`:

| Meaning | Python (single values) | pandas (Series) |
|---|---|---|
| both conditions | `and` | `&` |
| either condition | `or` | `\|` |
| not | `not` | `~` |

**Put each condition in parentheses.** Python evaluates `&` and `|` before comparisons such as `>` and `==`, so without parentheses the expression is grouped incorrectly and fails.

For example, a quality team needs the Biryani orders with a rating of 3 or below:

```python
low_biryani = orders[(orders["cuisine"] == "Biryani") & (orders["rating"] <= 3)]
print(low_biryani[["order_id", "restaurant_id", "delivery_minutes", "rating"]])
```

Output:

```
     order_id restaurant_id  delivery_minutes  rating
8      100009          R030              39.0     3.0
15     100016          R021              40.0     3.0
39     100040          R030              36.0     3.0
74     100075          R021              44.0     3.0
148    100148          R021              51.0     3.0
217    100215          R030              33.0     2.0
262    100260          R030              27.0     3.0
272    100270          R003              42.0     3.0
328    100326          R030              38.0     3.0
382    100380          R030              46.0     3.0
409    100407          R021              36.0     3.0
414    100412          R012              38.0     3.0
425    100422          R030              49.0     3.0
```

The support team contacts customers whose delivery took more than 50 minutes **or** who gave a rating of 2:

```python
needs_call = orders[(orders["delivery_minutes"] > 50) | (orders["rating"] == 2)]
print(len(needs_call))
```

Output:

```
15
```

`~` negates a condition. This counts the orders that were **not** paid by UPI:

```python
print((~(orders["payment_method"] == "UPI")).sum())
```

Output:

```
232
```

This count overstates non-UPI payments. It includes the 7 orders with no payment method, and also UPI orders recorded as `upi` or `UPI ` (with a trailing space), because they are not exactly equal to `"UPI"`. Section 6 showed the same problem in the `city` column.

### `isin()`, `between()` and date ranges

`isin()` tests whether each value is in a given list, like Python's `in` operator. `between()` tests whether each value lies in a range, **including** both ends:

```python
quick_meals = orders[orders["cuisine"].isin(["Pizza", "Fast Food"])]
print(len(quick_meals))

on_time = orders[orders["delivery_minutes"].between(20, 30)]
print(len(on_time))
```

Output:

```
125
149
```

Dates stored as `YYYY-MM-DD` strings can be compared as strings, because that format sorts in calendar order. This selects the orders from March 2026:

```python
march = orders[orders["order_date"] >= "2026-03-01"]
print(len(march))
print(march["order_date"].min(), march["order_date"].max())
```

Output:

```
194
2026-03-01 2026-03-31
```

This relies on the `YYYY-MM-DD` format; a format such as `DD-MM-YYYY` would not sort in date order. Day 21 converts the column to a proper datetime dtype.

### Filtering rows and selecting columns together

`loc` accepts a boolean condition for the rows and a list of names for the columns in a single step:

```python
print(orders.loc[orders["items"] >= 6, ["order_id", "cuisine", "items", "order_value"]].head(4))
```

Output:

```
    order_id       cuisine  items  order_value
6     100007     Fast Food      6          799
19    100020  South Indian      6          524
51    100052     Fast Food      6          628
67    100068  North Indian      6         1166
```

### The inconsistent city names, again

Filtering on `city` shows the practical effect of the inconsistent city names found in Section 6:

```python
exact = orders[orders["city"] == "Pune"]
normalised = orders[orders["city"].str.strip().str.lower() == "pune"]

print(len(exact), len(normalised))
```

Output:

```
98 109
```

The exact comparison misses every Pune order written with extra spaces or different capitalisation. The second line removes surrounding spaces and converts to lowercase before comparing. Day 21 covers the `.str` accessor in full; until the text is cleaned, any result broken down by city is unreliable.

---

## 10. Sorting

`sort_values()` sorts the rows by one or more columns and returns a new DataFrame. The original is unchanged unless you assign the result back to it.

![sort_values("order_value", ascending=False) on the first five orders. Before: labels 0 to 4 with Chinese 340, North Indian 547, Desserts 273, Desserts 417 and Fast Food 420. After: the whole rows move into the order 547, 420, 417, 340, 273, and each keeps its index label, so the labels now read 1, 4, 3, 0, 2. sort_index() puts them back.](images/sort-rows.svg)

```python
top_orders = orders.sort_values("order_value", ascending=False)
print(top_orders[["order_id", "cuisine", "items", "order_value"]].head())
```

Output:

```
     order_id  cuisine  items  order_value
74     100075  Biryani      6         1656
441    100438  Biryani      6         1653
117    100117  Biryani      6         1623
315    100313  Biryani      6         1404
433    100430  Biryani      5         1375
```

To sort by several columns, pass lists of columns and directions. This sorts by cuisine (A to Z) and, within each cuisine, by order value from highest to lowest:

```python
ranked = orders.sort_values(["cuisine", "order_value"], ascending=[True, False])
print(ranked[["cuisine", "order_value"]].head(4))
```

Output:

```
     cuisine  order_value
74   Biryani         1656
441  Biryani         1653
117  Biryani         1623
315  Biryani         1404
```

Rows with `NaN` in the sort column go to the end, whichever direction you sort.

`nlargest()` and `nsmallest()` return the n rows with the largest or smallest values in a column, without a separate sort and `head()`:

```python
print(orders.nsmallest(3, "delivery_minutes")[["order_id", "city", "delivery_minutes"]])
```

Output:

```
     order_id       city  delivery_minutes
200    100199  Hyderabad              12.0
399    100397       Pune              13.0
124    100124  Hyderabad              14.0
```

`sort_index()` sorts by the index labels, which restores the original order after a sort: `top_orders.sort_index()`.

---

## 11. Creating, Renaming and Dropping Columns

A **derived column** is a column calculated from existing columns. Assigning a Series to a new column name creates it; the calculation is vectorised over all 500 rows.

![Top, the wrong way: selecting the Pizza rows of orders and then setting their amount to 0 in a second indexing step first makes a filtered copy, then changes that copy, which is thrown away; the original orders is unchanged and pandas warns with ChainedAssignmentError. Bottom, the right way: orders.loc with the rows and the column in one step, assigned a value, changes the original orders.](images/chained-vs-loc.svg)

```python
orders["value_per_item"] = (orders["order_value"] / orders["items"]).round(1)
orders["gst"] = (orders["order_value"] * 0.05).round(2)   # 5% GST on food delivery
orders["is_late"] = orders["delivery_minutes"] > 45

print(orders[["order_value", "items", "value_per_item", "gst", "is_late"]].head())
```

Output:

```
   order_value  items  value_per_item    gst  is_late
0          340      2           170.0  17.00    False
1          547      3           182.3  27.35    False
2          273      2           136.5  13.65    False
3          417      4           104.2  20.85     True
4          420      3           140.0  21.00    False
```

Because `True` counts as 1, the mean of a boolean column is the proportion of `True` values:

```python
late_share = orders["is_late"].mean()
print(f"Late deliveries: {late_share:.1%}")
```

Output:

```
Late deliveries: 7.4%
```

For a column whose value depends on a condition, use NumPy's `np.where(condition, value_if_true, value_if_false)`. Place the import with the other imports at the top of the file:

```python
import numpy as np

orders["order_size"] = np.where(orders["items"] >= 4, "Large", "Regular")
print(orders[["items", "order_size"]].head(4))
```

Output:

```
   items order_size
0      2    Regular
1      3    Regular
2      2    Regular
3      4      Large
```

### Renaming and dropping columns

`rename()` takes a dictionary that maps old names to new names, and `drop()` removes columns. Both return a new DataFrame, so assign the result:

```python
orders = orders.rename(columns={"order_value": "amount", "delivery_minutes": "delivery_min"})
orders = orders.drop(columns=["gst", "order_size"])

print(orders.columns.tolist())
```

Output:

```
['order_id', 'order_date', 'city', 'restaurant_id', 'cuisine', 'items', 'amount', 'delivery_min', 'rating', 'payment_method', 'value_per_item', 'is_late']
```

Older code often uses `inplace=True`, for example `orders.drop(columns=["gst"], inplace=True)`. Assigning the result is clearer, works with method chaining and is the style the pandas documentation recommends.

### Copy-on-Write: changing a subset never changes the original

**Copy-on-Write** is the pandas 3 rule that any DataFrame or Series obtained from a selection behaves as an independent copy. Modifying the subset never modifies the DataFrame it came from:

```python
pizza = orders[orders["cuisine"] == "Pizza"]
pizza["amount"] = 0

print(pizza["amount"].sum())
print(orders.loc[orders["cuisine"] == "Pizza", "amount"].sum())
```

Output:

```
0
14030
```

The subset is now zero, but the Pizza total in `orders` is unchanged.

A common mistake follows from this rule. To change values in the original, code often uses two indexing steps in a row. This is called **chained assignment**, and it is the wrong way:

```python
orders[orders["cuisine"] == "Pizza"]["amount"] = 0     # wrong: does nothing
```

The first indexing step produces a filtered copy, and the second step modifies that copy, which is then discarded. The original is unchanged, and pandas issues a warning (shortened here):

```
ChainedAssignmentError: A value is being set on a copy of a DataFrame or Series through chained assignment.
Such chained assignment never works to update the original DataFrame or Series, because the intermediate object on which we are setting values always behaves as a copy (due to Copy-on-Write).
```

The right way uses `loc` with the row condition and the column name in **one** indexing step:

```python
needs_flag = orders["delivery_min"] > 55
orders["note"] = ""
orders.loc[needs_flag, "note"] = "Check delivery partner"

print(orders.loc[needs_flag, ["order_id", "delivery_min", "note"]])
```

Output:

```
     order_id  delivery_min                    note
101    100102          56.0  Check delivery partner
117    100117          60.0  Check delivery partner
```

The rule: **to change part of a DataFrame, use `df.loc[rows, column] = value`.**

---

## 12. Combined Example: Monthly Operations Report

An operations manager needs a short summary for March 2026. This script loads the CSV file again and uses only the operations covered in this lesson. Save it as `my-code/march_report.py`:

```python
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "food_orders.csv"
orders = pd.read_csv(DATA_PATH)

march = orders[(orders["order_date"] >= "2026-03-01") & (orders["order_date"] <= "2026-03-31")]

total_orders = len(march)
revenue = march["order_value"].sum()
average_value = march["order_value"].mean()
median_delivery = march["delivery_minutes"].median()
fast_share = (march["delivery_minutes"] <= 30).sum() / march["delivery_minutes"].count()
top_rated_share = (march["rating"] == 5).sum() / march["rating"].count()

print("=" * 44)
print("OPERATIONS REPORT: MARCH 2026")
print("=" * 44)
print(f"Orders               : {total_orders}")
print(f"Revenue              : Rs. {revenue:,}")
print(f"Average order value  : Rs. {average_value:,.2f}")
print(f"Median delivery time : {median_delivery:.0f} minutes")
print(f"Delivered in 30 min  : {fast_share:.1%}")
print(f"5-star share (rated) : {top_rated_share:.1%}")
print("-" * 44)
print("Three largest orders:")
top3 = march.nlargest(3, "order_value")
for _, row in top3.iterrows():
    print(f"  #{row['order_id']}  {row['cuisine']:<12} Rs. {row['order_value']:>5,}")
print("=" * 44)
```

Output:

```
============================================
OPERATIONS REPORT: MARCH 2026
============================================
Orders               : 194
Revenue              : Rs. 76,292
Average order value  : Rs. 393.26
Median delivery time : 34 minutes
Delivered in 30 min  : 36.7%
5-star share (rated) : 49.1%
--------------------------------------------
Three largest orders:
  #100438  Biryani      Rs. 1,653
  #100313  Biryani      Rs. 1,404
  #100430  Biryani      Rs. 1,375
============================================
```

How it works:

1. Two date conditions joined with `&` select the March orders.
2. `sum()`, `mean()` and `median()` aggregate a column. pandas aggregations skip `NaN` by default, so `median()` ignores the missing delivery times.
3. `count()` counts only non-missing values. Both shares divide by it, so each share is calculated over the orders where the value is known. Dividing by `len(march)` would treat every unrated order as "not 5 stars", which understates the share.
4. `(march["rating"] == 5).sum()` counts the 5-star ratings, because `True` counts as 1.
5. `iterrows()` yields one `(index, row)` pair per row, where `row` is a Series; `_` is the conventional name for a value that is not used. `iterrows()` is slow, so do not use it for calculations. Here it only formats three lines of output.
6. The format specifier `:,` adds thousands separators.

On Day 21 you will clean this dataset and produce this kind of summary for every month and city with a single `groupby()`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `orders["Rating"]` | `KeyError: 'Rating'` | column names are case-sensitive; the column is `rating` | print `orders.columns.tolist()` and copy the exact name |
| `orders["city", "rating"]` | `KeyError: ('city', 'rating')` | two names in one pair of brackets form a tuple, which pandas treats as one key | use a list: `orders[["city", "rating"]]` |
| `orders[["city", "Cuisine"]]` | `KeyError: "['Cuisine'] not in index"` | one name in the list does not exist | check the spelling of each name |
| `orders[orders["rating"] > 4 and orders["items"] > 2]` | `ValueError: The truth value of a Series is ambiguous. Use a.empty, a.item(), a.any() or a.all().` | `and` needs one `True`/`False`, but a Series holds many | use `&`: `(cond1) & (cond2)` |
| `orders[orders["rating"] == 5 & orders["items"] > 2]` | the same `ValueError` | without parentheses, `&` is evaluated before `==` and `>` | put each condition in parentheses |
| `pd.read_csv("food_orders.csv")` | `FileNotFoundError: [Errno 2] No such file or directory: 'food_orders.csv'` | the relative path is resolved from the current working directory | build the path from `Path(__file__).resolve()` |
| `orders.iloc[0, "city"]` | `ValueError: Location based indexing can only have [integer, integer slice (START point is INCLUDED, END point is EXCLUDED), listlike of integers, boolean array] types` | `iloc` accepts positions only | `orders.loc[0, "city"]` or `orders.iloc[0, 2]` |
| `orders_by_id.loc[0]` | `KeyError: 0` | `loc` uses labels; there is no order with ID 0 | `orders_by_id.iloc[0]` for the first row |
| `orders.iloc[500]` | `IndexError: single positional indexer is out-of-bounds` | positions run from 0 to 499 | check `len(orders)` |
| `orders.items.sum()` | `AttributeError: 'function' object has no attribute 'sum'` | `orders.items` is the DataFrame method `items()`, not the column | `orders["items"].sum()` |
| `orders.drop(columns=["gst"])` before `gst` exists | `KeyError: "['gst'] not found in axis"` | the column was never created, or was already dropped | check `orders.columns` |
| `orders[mask]["amount"] = 0` | `ChainedAssignmentError` warning; nothing changes | chained assignment changes a temporary copy | `orders.loc[mask, "amount"] = 0` |
| `print(orders.info())` | no error, but `None` is printed after the report | `info()` prints directly and returns `None` | call `orders.info()` without `print()` |

---

## Summary

```python
import pandas as pd

pd.Series([1, 2, 3], index=["a", "b", "c"])     # Series with labels
pd.DataFrame({"col": [1, 2], "other": ["x", "y"]})  # DataFrame from a dict of lists
pd.DataFrame(list_of_dicts)                     # DataFrame from records

df = pd.read_csv(path)                          # load a CSV file
Path(__file__).resolve().parents[3] / "datasets" / "file.csv"   # reliable path

df.head(n)   df.tail(n)                         # first / last rows
df.shape   df.columns   df.index   df.dtypes    # structure
df.info()                                       # dtypes and non-null counts
df.describe()                                   # summary statistics (numeric)
df.describe(include="str")                      # summary of text columns
s.nunique()   s.unique()                        # distinct values

df["col"]                                       # one column -> Series
df[["a", "b"]]                                  # several columns -> DataFrame
df.iloc[0]   df.iloc[0:3, 0:4]                  # by position (stop excluded)
df.set_index("id").loc[101, "col"]              # by label
df.loc[10:20, ["a", "b"]]                       # label slice (end included)

df[df["x"] > 5]                                 # boolean indexing
df[(cond1) & (cond2)]   df[(c1) | (c2)]   df[~cond]
df["col"].isin(["a", "b"])   df["col"].between(lo, hi)
df.loc[condition, ["a", "b"]]                   # filter rows and pick columns

df.sort_values("col", ascending=False)          # sort
df.sort_values(["a", "b"], ascending=[True, False])
df.nlargest(3, "col")   df.nsmallest(3, "col")

df["new"] = df["a"] / df["b"]                   # derived column
df["flag"] = np.where(cond, "Yes", "No")        # conditional column
df = df.rename(columns={"old": "new"})          # rename
df = df.drop(columns=["col"])                   # drop
df.loc[condition, "col"] = value                # change part of a DataFrame
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the difference between `orders["city"]` and `orders[["city"]]`?

**2.** A DataFrame has the default index. After `df = df.sort_values("price")`, do `df.loc[0]` and `df.iloc[0]` return the same row? Explain.

**3.** Why does this line raise an error, and how do you fix it?

```python
cheap_fast = orders[orders["order_value"] < 200 and orders["delivery_minutes"] < 25]
```

**4.** The `rating` column contains whole numbers from 1 to 5, but `info()` shows its dtype as `float64`. Why?

**5.** What does `orders["is_late"].mean()` return when `is_late` is a boolean column, and why?

<details>
<summary>Answers</summary>

1. `orders["city"]` returns a Series. `orders[["city"]]` passes a list, so it returns a DataFrame with one column.
2. Usually not. `iloc[0]` returns the row at position 0, which is now the cheapest item. `loc[0]` returns the row with label 0. That was the first row before sorting, and it may now be anywhere.
3. `and` needs one `True` or `False`, but each comparison gives a whole Series. Use `&` and put each condition in parentheses: `orders[(orders["order_value"] < 200) & (orders["delivery_minutes"] < 25)]`.
4. Some ratings are missing. Missing values are stored as `NaN`, which is a float, so the whole column becomes `float64`.
5. The share of rows that are `True`, a number between 0 and 1. `True` counts as 1 and `False` as 0, so the mean is the number of `True` values divided by the number of rows.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
