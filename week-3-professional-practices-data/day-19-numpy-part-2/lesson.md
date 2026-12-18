# Day 19: NumPy, Part 2

Day 18 covered how to create arrays, index them and filter them with masks. This lesson covers the operations that make NumPy the base of machine learning code: summarising a table along its rows or columns, changing an array's shape, combining arrays of different shapes through broadcasting, joining arrays, generating reproducible random data, and multiplying matrices with the `@` operator, which is the main calculation inside every neural network. The lesson ends with basic statistics and with a colour image represented as an array of numbers, which is exactly how computer vision models receive photos.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Aggregate a 2-D array along an axis to get totals per row or per column
- Change an array's shape with `reshape()`, transpose it, and flatten it
- Predict when two shapes can be broadcast together, and use broadcasting to standardise data
- Join arrays with `np.concatenate()`, `np.vstack()`, `np.hstack()` and `np.column_stack()`
- Generate reproducible random data with `np.random.default_rng(seed)`
- Multiply vectors and matrices with `@` and explain the shape rule
- Compute summary statistics: median, standard deviation, percentiles and correlation
- Represent, inspect and transform an image as a NumPy array

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **`axis` argument** | Tells an aggregation which axis to collapse; that axis disappears from the result's shape | `sales.sum(axis=0)` |
| **Cumulative sum** | A running total: each element is the sum of all elements up to and including it | `[1, 2, 3]` gives `[1, 3, 6]` |
| **Reshape** | Giving an array a new shape with the same elements in the same order | `np.arange(6).reshape(2, 3)` |
| **Transpose** | Swapping rows and columns of a 2-D array | `grid.T` |
| **Flatten** | Turning a multi-dimensional array into a 1-D array | `grid.ravel()` |
| **Broadcasting** | NumPy's rule for combining arrays of different but compatible shapes without copying data | `(4, 3)` with `(3,)` |
| **Standardisation (z-score)** | Rescaling each column to mean 0 and standard deviation 1 | `(X - X.mean(axis=0)) / X.std(axis=0)` |
| **Concatenation** | Joining arrays end to end along an existing axis | `np.concatenate([a, b])` |
| **Stacking** | Joining arrays as rows or columns of a larger array | `np.vstack([a, b])` |
| **Random number generator** | An object that produces a sequence of pseudo-random numbers | `rng = np.random.default_rng(42)` |
| **Pseudo-random** | Produced by a fixed algorithm, so the numbers look random but can be repeated exactly | every `rng` method |
| **Seed** | The starting value of a random number generator; the same seed gives the same numbers | `42` |
| **Reproducibility** | Getting identical results each time the same code runs | fixed seed in a training script |
| **Permutation** | A rearrangement of items into a new order | `rng.permutation(5)` |
| **Dot product** | The sum of the products of matching elements of two vectors | `[1, 2] @ [3, 4]` is `11` |
| **Matrix multiplication** | Combining two matrices so that each result element is the dot product of a row and a column | `A @ B` |
| **Weights and bias** | The learned numbers of a model layer: the layer computes `X @ W + b` | `W` shape `(3, 2)` |
| **Activation function (ReLU)** | A function applied to a layer's outputs; ReLU replaces negative values with 0 | `np.maximum(outputs, 0)` |
| **Embedding** | A vector of numbers that represents the meaning of a word, sentence or image | 768 floats per sentence |
| **Cosine similarity** | A measure from -1 to 1 of how closely two vectors point in the same direction | similar sentences score near 1 |
| **Median** | The middle value when the data is sorted; not affected by extreme values | median salary |
| **Variance** | The average squared distance of values from the mean | `x.var()` |
| **Standard deviation** | The square root of the variance; the typical distance of values from the mean | `x.std()` |
| **Percentile** | The value below which a given percentage of the data falls | 90th percentile delivery time |
| **Outlier** | A value far away from most of the data | one salary of Rs. 85 lakh |
| **Correlation coefficient** | A number from -1 to 1 that measures how strongly two variables move together | `np.corrcoef(x, y)[0, 1]` |
| **Min-max normalisation** | Rescaling values to the range 0 to 1 | `(x - x.min()) / (x.max() - x.min())` |
| **argsort** | Returns the indices that would sort an array | `scores.argsort()` |
| **Pixel** | One point of an image, stored as one number (grayscale) or three numbers (colour) | `image[10, 20]` |
| **Channel** | One colour component of an image; RGB images have red, green and blue channels | `image[:, :, 0]` |
| **`uint8`** | Unsigned 8-bit integer dtype; stores whole numbers from 0 to 255 | pixel values |
| **Integer overflow** | A result too large for the dtype, which wraps around to a wrong value | `uint8` 250 + 10 gives `4` |

Terms from Day 18 used here: ndarray, shape, axis, dtype, element-wise operation, vectorisation, boolean mask, view.

## Recall

1. What are the shape and size of `np.zeros((3, 5))`?
2. Why can changing a slice of an array change the original array?
3. What is the difference between `[x * 2 for x in data]` and `(x * 2 for x in data)`?

<details>
<summary>Answers</summary>

1. Shape `(3, 5)` and size `15`.
2. A slice is a view: it shares the same data as the original array. Use `copy()` to get an independent array.
3. The first is a list comprehension, which builds the whole list in memory at once. The second is a generator expression (Day 17), which produces the values one at a time when they are requested.

</details>

---

## 1. Setup

Activate your virtual environment as on Day 18 and start each script with `import numpy as np`.

Section 9 of this lesson optionally saves a picture with Matplotlib, the plotting library taught on Day 22. Check whether it is installed:

```text
python -c "import matplotlib; print(matplotlib.__version__)"
```

If it prints `ModuleNotFoundError: No module named 'matplotlib'`, install the pinned version and add the same line to your `requirements.txt` if it is missing:

```text
pip install matplotlib==3.11.2
```

```python
import numpy as np
```

---

## 2. Aggregating Along an Axis

On Day 18, `sum()` and `mean()` reduced a whole array to one number. Real questions are usually more specific: "What is each store's total?" or "What is each day's total?". The **`axis` argument** answers them.

![sum with axis=0 adds down each column and gives one total per column: 23, 22, 22, 15. sum with axis=1 adds across each row and gives one total per row: 31, 29, 22.](images/axis-sum.svg)

Real-world example: a chain of three stores records its daily sales (in Rs. thousand) for one week.

```python
sales = np.array([
    [120, 135, 150, 110, 160, 210, 190],  # Store A
    [80, 95, 90, 85, 100, 140, 130],      # Store B
    [200, 180, 210, 190, 230, 260, 250],  # Store C
])
days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])

print(sales.shape)
print(sales.sum())
print(sales.sum(axis=1))
print(sales.sum(axis=0))
```

Output:

```
(3, 7)
3315
[1075  720 1520]
[400 410 450 385 490 610 570]
```

The rule: **the axis you pass is the axis that disappears.**

```text
              axis 1 (days) -->                  sum(axis=1)
Store A  [120 135 150 110 160 210 190]   --->    1075
Store B  [ 80  95  90  85 100 140 130]   --->     720
Store C  [200 180 210 190 230 260 250]   --->    1520

             |   |   |   |   |   |   |
sum(axis=0)  v   v   v   v   v   v   v
           [400 410 450 385 490 610 570]
```

- `sum(axis=1)` collapses axis 1 (the days). The shape goes from `(3, 7)` to `(3,)`: one total per store.
- `sum(axis=0)` collapses axis 0 (the stores). The shape goes from `(3, 7)` to `(7,)`: one total per day.

A common way to remember it: `axis=0` gives one result per column, `axis=1` gives one result per row.

Every aggregation method accepts `axis`:

```python
print(sales.mean(axis=1))
print(sales.max(axis=0))
print(sales.argmax(axis=1))
print(days[sales.argmax(axis=1)])
```

Output:

```
[153.57142857 102.85714286 217.14285714]
[200 180 210 190 230 260 250]
[5 5 5]
['Sat' 'Sat' 'Sat']
```

`argmax(axis=1)` returns, for each store, the index of its best day. Using that array of indices for fancy indexing on `days` (Day 18) converts the indices into day names. All three stores sell the most on Saturday.

### Cumulative sums

A **cumulative sum** is a running total. It answers questions such as "how much had Store A sold by each day of the week?".

```python
print(sales[0].cumsum())
print(sales.cumsum(axis=1)[:, -1])
```

Output:

```
[ 120  255  405  515  675  885 1075]
[1075  720 1520]
```

The last column of the cumulative sum along axis 1 equals each store's weekly total.

---

## 3. Reshaping, Transposing and Flattening

To **reshape** an array is to give it a new shape that holds the same elements in the same order. The total number of elements must stay the same.

![np.arange(12) is one row of 12 numbers, 0 to 11. reshape(3, 4) puts the same numbers into 3 rows and 4 columns, filling row by row, so row 1 holds 4, 5, 6 and 7.](images/reshape.svg)

```python
numbers = np.arange(12)

print(numbers.reshape(3, 4))
print(numbers.reshape(4, 3))
print(numbers.reshape(2, -1))
```

Output:

```
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
[[ 0  1  2]
 [ 3  4  5]
 [ 6  7  8]
 [ 9 10 11]]
[[ 0  1  2  3  4  5]
 [ 6  7  8  9 10 11]]
```

- Elements fill the new shape row by row.
- `-1` means "work out this dimension for me". With 12 elements and 2 rows, NumPy calculates 6 columns. Only one dimension can be `-1`.
- `reshape()` returns a view when possible, so it costs no memory.

Real-world example: a business has twelve monthly revenue figures (Rs. lakh) and needs quarterly totals.

```python
monthly = np.array([42, 38, 45, 50, 47, 52, 61, 58, 55, 49, 66, 72])
quarters = monthly.reshape(4, 3)

print(quarters)
print(quarters.sum(axis=1))
```

Output:

```
[[42 38 45]
 [50 47 52]
 [61 58 55]
 [49 66 72]]
[125 149 174 187]
```

Reshaping to `(4, 3)` puts each quarter in one row, and summing along axis 1 gives the quarterly totals. Reshape plus an aggregation along an axis replaces a loop with a counter.

### Column vectors

Machine learning libraries expect the input features (the measured properties of each example, such as a house's area) to be 2-D: one row per example, one column per feature. A single feature stored as a 1-D array must be reshaped into a column:

```python
areas = np.array([650, 900, 1200, 1500])
print(areas.shape)

column = areas.reshape(-1, 1)
print(column)
print(column.shape)
```

Output:

```
(4,)
[[ 650]
 [ 900]
 [1200]
 [1500]]
(4, 1)
```

On Day 25, scikit-learn will reject a 1-D array of features with an error that suggests exactly this fix: `reshape(-1, 1)`.

### Transposing and flattening

```python
grid = np.arange(6).reshape(2, 3)
print(grid)
print(grid.T)
print(grid.T.shape)
print(grid.ravel())
```

Output:

```
[[0 1 2]
 [3 4 5]]
[[0 3]
 [1 4]
 [2 5]]
(3, 2)
[0 1 2 3 4 5]
```

- **Transpose** (`.T`) swaps rows and columns: shape `(2, 3)` becomes `(3, 2)`.
- `ravel()` **flattens** the array into one dimension. The method `flatten()` does the same but always returns a copy, while `ravel()` returns a view when possible.

---

## 4. Broadcasting

On Day 18, arithmetic worked on an array and a scalar, or on two arrays of the same shape. **Broadcasting** is the set of rules that lets NumPy combine arrays of different shapes. NumPy stretches the smaller array across the larger one, without actually copying the data.

![Broadcasting. Adding a row of three numbers, 10, 20 and 30, to a 3 by 3 array. NumPy stretches the row down to match the array, without copying it, then adds element by element.](images/broadcasting.svg)

![NumPy compares two shapes from the right, one dimension at a time; each pair must be equal or one of them must be 1. marks / max_marks: (4, 3) and (3,) work, because 3 equals 3 and the missing dimension counts as 1, giving (4, 3). marks / row_totals with shape (4,) fails, because 3 and 4 differ: ValueError. With keepdims=True, row_totals has shape (4, 1): 3 and 1 work, 4 and 4 are equal, giving (4, 3).](images/broadcast-rules.svg)

### A row applied to every row

Real-world example: four students took three tests marked out of 100, 50 and 25. To compare them, the marks are converted to percentages.

```python
marks = np.array([
    [78, 41, 22],
    [64, 35, 15],
    [88, 47, 24],
    [55, 29, 18],
])
max_marks = np.array([100, 50, 25])

percent = marks / max_marks * 100
print(marks.shape, max_marks.shape, percent.shape)
print(percent)
```

Output:

```
(4, 3) (3,) (4, 3)
[[78. 82. 88.]
 [64. 70. 60.]
 [88. 94. 96.]
 [55. 58. 72.]]
```

`max_marks` has shape `(3,)`. NumPy applies it to each of the four rows, so the first column is divided by 100, the second by 50 and the third by 25.

### The broadcasting rules

NumPy compares the two shapes **starting from the right**. Two dimensions are compatible when:

1. they are equal, or
2. one of them is 1.

If one shape has fewer dimensions, it is treated as if it had extra dimensions of length 1 on the left.

| Shape A | Shape B | Compared from the right | Result |
|---|---|---|---|
| `(4, 3)` | `(3,)` | 3 and 3 equal; B missing a dimension, treated as 1 | `(4, 3)` |
| `(4, 3)` | `(4, 1)` | 3 and 1 (one is 1); 4 and 4 equal | `(4, 3)` |
| `(4, 1)` | `(1, 5)` | 1 and 5; 4 and 1 | `(4, 5)` |
| `(4, 3)` | `(4,)` | 3 and 4: not equal, neither is 1 | `ValueError` |

The last row is the most common broadcasting mistake:

```python
row_totals = marks.sum(axis=1)
print(row_totals.shape)
print(marks / row_totals)
```

Output (the error is shown by its last line):

```
(4,)
ValueError: operands could not be broadcast together with shapes (4,3) (4,) 
```

### A column applied to every column

To divide each row by its own total, the totals must be a column of shape `(4, 1)`. The `keepdims=True` argument keeps the collapsed axis with length 1:

```python
row_totals = marks.sum(axis=1, keepdims=True)
print(row_totals.shape)
print(np.round(marks / row_totals, 2))
```

Output:

```
(4, 1)
[[0.55 0.29 0.16]
 [0.56 0.31 0.13]
 [0.55 0.3  0.15]
 [0.54 0.28 0.18]]
```

Now the shapes `(4, 3)` and `(4, 1)` are compatible: each row is divided by its own total. The same technique gives the share of each day in each store's weekly sales: `sales / sales.sum(axis=1, keepdims=True)`.

### Two 1-D arrays become a table

A column of shape `(3, 1)` combined with a row of shape `(5,)` broadcasts to a `(3, 5)` table:

```python
rows = np.arange(1, 4).reshape(-1, 1)
cols = np.arange(1, 6)
print(rows * cols)
```

Output:

```
[[ 1  2  3  4  5]
 [ 2  4  6  8 10]
 [ 3  6  9 12 15]]
```

This is a multiplication table produced without a loop. Section 9 uses the same idea to draw a circle in an image.

### Standardisation: the most common broadcasting task in machine learning

Features measured on different scales confuse many models. A house's area is in the hundreds or thousands, while its number of bedrooms is between 1 and 5. **Standardisation** rescales every column to mean 0 and standard deviation 1. The standardised value is called a **z-score**: how many standard deviations a value is above or below its column's mean.

```python
houses = np.array([
    [650, 1, 12],
    [900, 2, 5],
    [1200, 2, 8],
    [1500, 3, 2],
    [2100, 4, 15],
])  # columns: area (sq ft), bedrooms, age (years)

column_mean = houses.mean(axis=0)
column_std = houses.std(axis=0)
scaled = (houses - column_mean) / column_std

print(column_mean)
print(np.round(scaled, 2))
print(np.round(scaled.mean(axis=0), 2))
print(np.round(scaled.std(axis=0), 2))
```

Output:

```
[1270.     2.4    8.4]
[[-1.23 -1.37  0.77]
 [-0.73 -0.39 -0.73]
 [-0.14 -0.39 -0.09]
 [ 0.46  0.59 -1.37]
 [ 1.65  1.57  1.41]]
[ 0.  0. -0.]
[1. 1. 1.]
```

How it works:

1. `houses.mean(axis=0)` gives one mean per column, shape `(3,)`.
2. `houses - column_mean` broadcasts: shape `(5, 3)` minus shape `(3,)`.
3. Dividing by `column_std` broadcasts in the same way.
4. After scaling, each column has mean 0 and standard deviation 1, so all three features are on the same scale. (`-0.` is zero with a negative sign, caused by floating-point precision; treat it as `0`.)

On Day 26, scikit-learn's `StandardScaler` will do exactly this calculation for you.

---

## 5. Joining Arrays

![week1 holds 120, 135 and 150, and week2 holds 160, 140 and 155. np.concatenate joins them into one row of six. np.vstack makes each one a row, shape (2, 3). np.column_stack makes each one a column, shape (3, 2).](images/join-arrays.svg)

**Concatenation** joins arrays end to end along an existing axis. **Stacking** places arrays as the rows or columns of a larger array.

```python
week1 = np.array([120, 135, 150])
week2 = np.array([160, 140, 155])

print(np.concatenate([week1, week2]))
print(np.vstack([week1, week2]))
print(np.column_stack([week1, week2]))
```

Output:

```
[120 135 150 160 140 155]
[[120 135 150]
 [160 140 155]]
[[120 160]
 [135 140]
 [150 155]]
```

| Function | Result for two 1-D arrays of length 3 |
|---|---|
| `np.concatenate([a, b])` | one 1-D array of length 6 |
| `np.hstack([a, b])` | the same as `concatenate` for 1-D arrays |
| `np.vstack([a, b])` | a `(2, 3)` array: each input becomes a row |
| `np.column_stack([a, b])` | a `(3, 2)` array: each input becomes a column |

All functions take a **list** of arrays as their first argument.

### Adding rows and columns to a table

Real-world example: a new student joins the class, and later a column of attendance percentages is added.

```python
marks = np.array([
    [78, 41, 22],
    [64, 35, 15],
])
new_student = np.array([[90, 44, 23]])   # shape (1, 3): one row

marks = np.vstack([marks, new_student])
print(marks)

attendance = np.array([92, 85, 97])
table = np.column_stack([marks, attendance])
print(table)
print(table.shape)
```

Output:

```
[[78 41 22]
 [64 35 15]
 [90 44 23]]
[[78 41 22 92]
 [64 35 15 85]
 [90 44 23 97]]
(3, 4)
```

When you add rows, the number of columns must match. When you add columns, the number of rows must match. Otherwise NumPy raises a `ValueError` (see Common Errors).

Arrays have a fixed size, so every join creates a new array and copies the data. To collect many rows, append them to a Python list first and convert the list with `np.array()` once at the end. Calling `np.vstack()` inside a loop is slow.

---

## 6. Random Numbers with a Generator

Machine learning uses random numbers constantly: to shuffle data, to split it into training and test sets, to set a model's starting weights, and to create simulated data for testing. NumPy produces them with a **random number generator** object.

![Splitting 10 rows into training and test sets. The row numbers 0 to 9 are shuffled by rng.permutation(10) into the order 4, 6, 2, 7, 3, 5, 9, 0, 8, 1. The first eight become train_idx: 4, 6, 2, 7, 3, 5, 9, 0. The last two become test_idx: 8 and 1, rows the model never sees while training.](images/train-test-split.svg)

```python
rng = np.random.default_rng(42)

print(rng.integers(1, 7, size=10))
print(rng.random(3))
print(np.round(rng.normal(loc=170, scale=8, size=5), 1))
print(rng.choice(["heads", "tails"], size=6))
```

Output (with NumPy 2.5.5 and the seed `42` you will see exactly these values):

```
[1 5 4 3 3 6 1 5 2 1]
[0.97562235 0.7611397  0.78606431]
[169.9 163.2 177.  176.2 170.5]
['heads' 'tails' 'tails' 'heads' 'heads' 'heads']
```

| Method | Produces |
|---|---|
| `rng.integers(low, high, size=n)` | whole numbers from `low` up to but **not including** `high` |
| `rng.random(size)` | floats from 0.0 up to (not including) 1.0 |
| `rng.normal(loc, scale, size)` | floats from a normal (bell-curve) distribution with mean `loc` and standard deviation `scale` |
| `rng.choice(items, size=n)` | items picked at random from a sequence |
| `rng.permutation(n)` | the numbers 0 to n - 1 in a random order |

`rng.integers(1, 7)` simulates a six-sided die. The upper limit is excluded, as in `range()`, so `rng.integers(1, 6)` would never produce a 6.

### Seeds and reproducibility

The numbers are **pseudo-random**: they look random, but a fixed algorithm produces them from a starting value called the **seed**. The same seed always produces the same sequence:

![Two generators made with the same seed, 7. rng_a and rng_b both produce the same five numbers: 94, 62, 68, 89 and 57.](images/rng-seed.svg)

```python
rng_a = np.random.default_rng(7)
rng_b = np.random.default_rng(7)
print(rng_a.integers(0, 100, size=5))
print(rng_b.integers(0, 100, size=5))
```

Output:

```
[94 62 68 89 57]
[94 62 68 89 57]
```

**Reproducibility** means that running the same code gives the same result. It matters in machine learning: if a model's accuracy changes every time you run the script, you cannot tell whether a code change helped or whether the random split was luckier. Professional training scripts set a seed. Without a seed, `np.random.default_rng()` gives different numbers on every run.

You will see older code that calls `np.random.seed(42)` and `np.random.randint()`. That is the legacy interface. New code should create a generator with `np.random.default_rng()`, as shown here.

### Shuffling data for a train/test split

A model is trained on one part of the data and tested on another part it has never seen. A **permutation** of the row indices does the split:

```python
rng = np.random.default_rng(0)
order = rng.permutation(10)
train_idx = order[:8]
test_idx = order[8:]

print(order)
print(train_idx)
print(test_idx)
```

Output:

```
[4 6 2 7 3 5 9 0 8 1]
[4 6 2 7 3 5 9 0]
[8 1]
```

With an array of 10 rows called `data`, `data[train_idx]` and `data[test_idx]` would give the two sets. scikit-learn's `train_test_split()` (Day 25) does exactly this.

### Simulation

Real-world example: does a die really land on each face about one sixth of the time? Simulating 60,000 rolls answers the question in milliseconds:

```python
rng = np.random.default_rng(1)
rolls = rng.integers(1, 7, size=60_000)
faces, counts = np.unique(rolls, return_counts=True)

print(faces)
print(counts)
print(np.round(counts / rolls.size, 3))
```

Output:

```
[1 2 3 4 5 6]
[10130  9963 10062  9984 10014  9847]
[0.169 0.166 0.168 0.166 0.167 0.164]
```

`np.unique(..., return_counts=True)` returns the distinct values and how many times each appears: the counting pattern from Day 6 in a single call. Every face appears close to 10,000 times, a share of about 0.167.

---

## 7. Matrix Multiplication with `@`

![The dot product of quantities 2, 1 and 3 with prices 60.0, 150.0 and 56.0. Each pair is multiplied, giving 120, 150 and 168, and the products are added to give 438.0, which is quantities @ prices.](images/dot-product.svg)

![The shape rule for matrix multiplication, shown with a neural network layer. X has shape (2, 3) and W has shape (3, 2). The inner sizes, 3 and 3, must be equal and disappear, so X @ W has shape (2, 2). Each result cell is the dot product of one row of X with one column of W: row 0 of X with column 0 of W gives the top-left cell.](images/matmul-shape.svg)

### The dot product

The **dot product** of two vectors multiplies matching elements and adds the results. Real-world example: the bill for a shopping basket is the dot product of quantities and prices.

```python
quantities = np.array([2, 1, 3])          # rice (kg), oil (litre), milk (litre)
prices = np.array([60.0, 150.0, 56.0])

print((quantities * prices).sum())
print(quantities @ prices)
```

Output:

```
438.0
438.0
```

`2 * 60 + 1 * 150 + 3 * 56 = 438`. The `@` operator computes the dot product directly.

### Matrix times vector and matrix times matrix

**Matrix multiplication** extends the dot product: each element of the result is the dot product of one row of the first matrix and one column of the second.

Real-world example: three customers buy different quantities of the same three items. Then the prices of two different shops are compared.

```python
baskets = np.array([
    [2, 1, 3],   # customer 0
    [5, 2, 0],   # customer 1
    [1, 0, 6],   # customer 2
])

print(baskets @ prices)

shop_prices = np.array([
    [60.0, 57.0],     # rice: shop A, shop B
    [150.0, 160.0],   # oil
    [56.0, 54.0],     # milk
])

bills = baskets @ shop_prices
print(bills)
print(bills.argmin(axis=1))
```

Output:

```
[438. 600. 396.]
[[438. 436.]
 [600. 605.]
 [396. 381.]]
[1 0 1]
```

How it works:

- `baskets @ prices`: shape `(3, 3) @ (3,)` gives `(3,)`, one bill per customer.
- `baskets @ shop_prices`: shape `(3, 3) @ (3, 2)` gives `(3, 2)`. Row `i`, column `j` is customer `i`'s bill at shop `j`.
- `bills.argmin(axis=1)` gives the cheaper shop for each customer: shop B (1) for customers 0 and 2, shop A (0) for customer 1.

### The shape rule

```text
(m, n) @ (n, p)  ->  (m, p)
     ^    ^
     these must be equal
```

The inner dimensions must match, and they disappear from the result. `(3, 3) @ (3, 2)` is valid and gives `(3, 2)`. `(3, 2) @ (3, 3)` is not valid, because 2 and 3 differ.

Do not confuse `*` and `@`:

| Operator | Operation | Shapes |
|---|---|---|
| `a * b` | element-wise multiplication | must be equal or broadcastable |
| `a @ b` | matrix multiplication (dot products) | inner dimensions must match |

### Why this matters for AI: a neural network layer

One layer of a neural network is a matrix multiplication followed by an addition. The layer's learned numbers are its **weights** (a matrix `W`) and its **bias** (a vector `b`). For a batch of inputs `X`, the layer computes `X @ W + b`.

```python
X = np.array([
    [0.5, 1.0, -1.5],    # example 0: three input features
    [2.0, 0.0, 1.0],     # example 1
])
W = np.array([
    [0.2, -0.5],
    [0.8, 0.1],
    [-0.3, 0.4],
])                       # 3 inputs -> 2 outputs
b = np.array([0.1, -0.2])

outputs = X @ W + b
print(outputs.shape)
print(np.round(outputs, 2))
print(np.round(np.maximum(outputs, 0), 2))
```

Output:

```
(2, 2)
[[ 1.45 -0.95]
 [ 0.2  -0.8 ]]
[[1.45 0.  ]
 [0.2  0.  ]]
```

How it works:

- `X @ W`: `(2, 3) @ (3, 2)` gives `(2, 2)`, two outputs for each of the two examples.
- `+ b` broadcasts the bias, shape `(2,)`, across both rows.
- `np.maximum(outputs, 0)` replaces negative values with 0. This is the **ReLU activation function**. An activation function is applied to a layer's outputs so that the network can learn patterns that are not straight lines; ReLU is the one used in most neural networks.

A large language model repeats this pattern with matrices that have thousands of rows and columns, billions of times. Graphics cards (GPUs) are used for AI because they perform matrix multiplication very fast.

### Comparing meaning: cosine similarity of embeddings

An **embedding** is a vector of numbers that represents the meaning of a word, sentence or image. Texts with similar meanings get vectors that point in similar directions. **Cosine similarity** measures this: it is the dot product of the two vectors divided by the product of their lengths, and it ranges from -1 to 1. Real embeddings have hundreds of dimensions; these have four, with invented values:

```python
cricket = np.array([0.9, 0.8, 0.1, 0.0])
football = np.array([0.8, 0.9, 0.2, 0.1])
biryani = np.array([0.1, 0.0, 0.9, 0.8])

def cosine_similarity(a, b):
    return (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(round(float(cosine_similarity(cricket, football)), 3))
print(round(float(cosine_similarity(cricket, biryani)), 3))
```

Output:

```
0.987
0.123
```

`np.linalg.norm(a)` computes the length of a vector. "cricket" and "football" score close to 1 because both are sports; "cricket" and "biryani" score low. Semantic search and retrieval-augmented generation (RAG) systems find relevant documents with exactly this calculation. `float()` converts the NumPy result to a plain Python float before rounding.

---

## 8. Simple Statistics

NumPy provides the basic statistics used to describe any dataset.

![Salaries in lakh on a number line: 4.5, 5.0, 5.2, 6.0, 6.5, 7.0 and one outlier, the founder's 85.0. The median, 6.0, sits in the middle of the cluster and describes a typical salary. The mean, 17.03, is pulled far to the right by the outlier and describes nobody.](images/mean-vs-median.svg)

### Mean versus median

Real-world example: annual salaries (Rs. lakh) at a small company, including the founder.

```python
salaries = np.array([4.5, 5.0, 5.2, 6.0, 6.5, 7.0, 85.0])

print(round(float(salaries.mean()), 2))
print(np.median(salaries))
```

Output:

```
17.03
6.0
```

The **median** is the middle value of the sorted data. The single **outlier**, 85.0, pulls the mean up to about 17 lakh, a value that describes nobody in the company. The median, 6.0, is a better summary of a typical salary. Reports on house prices and incomes use the median for this reason. Note that `median` is a function, `np.median()`, not an array method.

### Spread: variance and standard deviation

```python
team_a = np.array([48, 50, 52, 49, 51])
team_b = np.array([20, 80, 35, 65, 50])

print(team_a.mean(), team_b.mean())
print(team_a.var(), team_b.var())
print(round(float(team_a.std()), 2), round(float(team_b.std()), 2))
```

Output:

```
50.0 50.0
2.0 450.0
1.41 21.21
```

Both teams average 50, but they are very different. **Variance** is the average squared distance from the mean. **Standard deviation** is its square root, which is in the same unit as the data: team A's scores are typically about 1.4 away from the mean, team B's about 21.

### Percentiles

A **percentile** is the value below which a given percentage of the data falls. Real-world example: a delivery company promises a delivery time and wants to know what time 90 percent of orders meet.

```python
rng = np.random.default_rng(5)
delivery_minutes = rng.normal(loc=32, scale=6, size=1000)

print(np.round(np.percentile(delivery_minutes, [25, 50, 75, 90]), 1))
print(np.round(np.median(delivery_minutes), 1))
```

Output:

```
[28.  32.1 36.3 39.6]
32.1
```

90 percent of orders arrive within about 40 minutes, so the company can promise "40 minutes" and keep the promise for 9 orders out of 10. The 50th percentile is the median. The 25th and 75th percentiles are called the quartiles; Day 23 draws them as box plots.

### Correlation

The **correlation coefficient** measures how strongly two variables move together: close to 1 means they rise together, close to -1 means one rises as the other falls, and close to 0 means no linear relationship.

```python
rng = np.random.default_rng(3)
hours_studied = rng.uniform(1, 10, size=100)
exam_score = 40 + 5 * hours_studied + rng.normal(0, 6, size=100)
phone_hours = rng.uniform(0, 5, size=100)

print(round(float(np.corrcoef(hours_studied, exam_score)[0, 1]), 2))
print(round(float(np.corrcoef(phone_hours, exam_score)[0, 1]), 2))
```

Output:

```
0.91
-0.13
```

`rng.uniform(low, high, size)` draws floats spread evenly between two values. The simulated exam score depends on study hours plus random noise, so the correlation is strong. Phone hours were generated independently, so the correlation is weak and close to 0. `np.corrcoef()` returns a 2 x 2 matrix; the value at `[0, 1]` is the correlation between the two inputs. Correlation does not prove that one variable causes the other; it only shows that they move together.

### Min-max normalisation

**Min-max normalisation** rescales values to the range 0 to 1:

```python
ratings = np.array([2.0, 3.5, 5.0, 4.0, 1.0])
normalised = (ratings - ratings.min()) / (ratings.max() - ratings.min())
print(normalised)
```

Output:

```
[0.25  0.625 1.    0.75  0.   ]
```

The smallest value becomes 0, the largest becomes 1, and the others fall in between. Image pixel values are often normalised in this way before they are given to a neural network, as the next section shows.

---

## 9. An Image as an Array

A digital image is a grid of **pixels**. In a grayscale image, each pixel is one number for brightness. In a colour image, each pixel is three numbers: the intensities of red, green and blue (RGB). Each of these colour components is called a **channel**. The values are usually stored with the dtype **`uint8`**: unsigned 8-bit integers from 0 (none) to 255 (full intensity).

![uint8 holds only 0 to 255 and wraps around like a clock. A sun pixel of 204 plus 100 should be 304, but it goes past 255 and starts again from 0, landing on 48, because 304 minus 256 is 48. The fix: convert to int16, add 100, then np.clip to the range 0 to 255, which gives 255.](images/uint8-overflow.svg)

![Left: the 5 by 5 grayscale array plus, shape (5, 5), with one number per pixel: 255 is white and 0 is black, forming a white plus sign. Right: a colour image of shape (120, 160, 3) has three channels, red, green and blue, so each pixel is three numbers; the sun pixel at row 35, column 120 is 255, 210 and 40.](images/image-pixels.svg)

| Image | Array shape | Pixel |
|---|---|---|
| Grayscale, 28 pixels high, 28 wide | `(28, 28)` | one number, 0 to 255 |
| Colour, 120 high, 160 wide | `(120, 160, 3)` | three numbers: R, G, B |

### A small grayscale image

This 5 x 5 array is a white plus sign on a black background:

```python
plus = np.zeros((5, 5), dtype=np.uint8)
plus[2, :] = 255
plus[:, 2] = 255

print(plus)
print(plus.shape, plus.dtype)
```

Output:

```
[[  0   0 255   0   0]
 [  0   0 255   0   0]
 [255 255 255 255 255]
 [  0   0 255   0   0]
 [  0   0 255   0   0]]
(5, 5) uint8
```

A computer vision model never sees a picture. It sees an array of numbers exactly like this one, only larger.

### Building a colour image with code

The code below draws a scene of 120 x 160 pixels: a blue sky that becomes lighter towards the horizon, a green ground, and a yellow sun. It uses only the techniques from these two days.

```python
height, width = 120, 160
image = np.zeros((height, width, 3), dtype=np.uint8)

# Sky (rows 0 to 89): light increases from the top to the horizon
sky = np.linspace(0, 1, 90).reshape(-1, 1)        # shape (90, 1)
image[:90, :, 0] = (60 + 120 * sky).astype(np.uint8)   # red channel
image[:90, :, 1] = (120 + 100 * sky).astype(np.uint8)  # green channel
image[:90, :, 2] = 230                                 # blue channel

# Ground (rows 90 to 119): one colour for every pixel
image[90:, :] = [60, 140, 60]

# Sun: every pixel within 15 pixels of row 35, column 120
rows = np.arange(height).reshape(-1, 1)            # shape (120, 1)
cols = np.arange(width)                            # shape (160,)
sun = (rows - 35) ** 2 + (cols - 120) ** 2 <= 15 ** 2   # shape (120, 160)
image[sun] = [255, 210, 40]

print(image.shape, image.dtype, image.size)
print(image[0, 0])
print(image[35, 120])
print(image[100, 10])
print(sun.sum())
```

Output:

```
(120, 160, 3) uint8 57600
[ 60 120 230]
[255 210  40]
[ 60 140  60]
709
```

How it works:

1. `np.zeros((120, 160, 3), dtype=np.uint8)` creates a black image: 120 rows, 160 columns, 3 channels.
2. `sky` has shape `(90, 1)`. Assigning it to `image[:90, :, 0]`, which has shape `(90, 160)`, broadcasts each row's value across all 160 columns. Each row of the sky gets one shade.
3. `image[90:, :] = [60, 140, 60]` broadcasts one RGB colour across every ground pixel.
4. `rows` has shape `(120, 1)` and `cols` has shape `(160,)`, so the distance formula broadcasts to a `(120, 160)` boolean mask: `True` inside the circle. This is the multiplication-table technique from section 4.
5. `image[sun] = [255, 210, 40]` colours every pixel where the mask is `True`. The sun covers 709 pixels.

### Transforming the image

Each common photo filter is one line of array code:

```python
# Grayscale: a weighted sum of the three channels (the weights match human vision)
gray = np.round(image @ np.array([0.299, 0.587, 0.114])).astype(np.uint8)

inverted = 255 - image            # negative image
flipped = image[:, ::-1]          # mirror left to right
cropped = image[10:60, 90:150]    # the region around the sun
small = image[::2, ::2]           # half the size: every second row and column

print(gray.shape, gray.dtype)
print(inverted[0, 0])
print(cropped.shape, small.shape)
```

Output:

```
(120, 160) uint8
[195 135  25]
(50, 60, 3) (60, 80, 3)
```

- `image @ weights` is a matrix multiplication: `(120, 160, 3) @ (3,)` gives `(120, 160)`. The dot product with the weights combines R, G and B into one brightness value per pixel.
- `255 - image` broadcasts the scalar over all 57,600 values.
- Slicing does the flipping, cropping and resizing. Because slices are views, these operations use almost no memory.

The figure below shows the original image, its grayscale version and its inverted version:

![Three versions of the generated scene: original colour, grayscale and inverted](images/image-as-array.png)

### Brightness and integer overflow

Making the image brighter seems to require only adding a number. With `uint8`, this gives a wrong result. The slice below takes five pixels from row 35: one sky pixel followed by four sun pixels.

```python
print(gray[35, 100:140:8])
print(gray[35, 100:140:8] + 100)
```

Output:

```
[152 204 204 204 204]
[252  48  48  48  48]
```

The sky pixel correctly went from 152 to 252, but the sun pixels went from 204 to 48 instead of 304. `uint8` can hold only 0 to 255, so a larger result starts again from 0: `304 - 256 = 48`. The brightest parts of the image become dark. This is called **integer overflow**, and NumPy does not raise an error for it. The fix is to convert to a larger dtype, limit the values with `np.clip()`, and convert back:

```python
brighter = np.clip(gray.astype(np.int16) + 100, 0, 255).astype(np.uint8)
print(brighter[35, 100:140:8])
print(brighter.max())
```

Output:

```
[252 255 255 255 255]
255
```

`int16` holds values up to 32,767, so the sum `304` is stored correctly. `np.clip(array, low, high)` then replaces values below `low` with `low` and values above `high` with `high`, so `304` becomes `255`, the brightest possible value.

### Preparing an image for a model

Neural networks work best with small floats, so pixel values are normalised to the range 0 to 1, and simple models expect each image as one flat row of features:

```python
pixels = gray / 255.0
features = pixels.reshape(1, -1)

print(pixels.dtype, round(float(pixels.min()), 3), round(float(pixels.max()), 3))
print(features.shape)
```

Output:

```
float64 0.42 0.82
(1, 19200)
```

Dividing by 255 is min-max normalisation with a known minimum (0) and maximum (255). The flattened image has 19,200 features, one per pixel. A dataset of 1,000 such images would be a `(1000, 19200)` array: the standard rows-by-features layout from Day 18.

### Saving the result as a picture (optional)

To view your arrays as pictures, save them with Matplotlib (installed in section 1, taught on Day 22). This code produced the figure above:

```python
import matplotlib
matplotlib.use("Agg")             # draw to a file, without opening a window
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(9, 3), dpi=100)
axes[0].imshow(image)
axes[0].set_title("Original (120, 160, 3)")
axes[1].imshow(gray, cmap="gray", vmin=0, vmax=255)
axes[1].set_title("Grayscale (120, 160)")
axes[2].imshow(inverted)
axes[2].set_title("Inverted")
for ax in axes:
    ax.axis("off")
fig.tight_layout()
fig.savefig("image-as-array.png")
print("Saved image-as-array.png")
```

Output:

```
Saved image-as-array.png
```

The file is saved in the folder from which you run the script. To load a real photo into an array later, the Pillow library is used (`pip install pillow`, then `from PIL import Image`): `np.asarray(Image.open("photo.jpg"))` returns an array of shape `(height, width, 3)`.

---

## 10. Combined Example: Exam Analytics

A school wants a report on 200 students' marks in four subjects. The data is simulated with a fixed seed, so you will get the same numbers.

```python
rng = np.random.default_rng(2026)
subjects = np.array(["English", "Maths", "Science", "Computer"])

# 1. Simulate marks: one column per subject, each with its own mean and spread
scores = rng.normal(loc=[68, 60, 64, 72], scale=[10, 15, 12, 9], size=(200, 4))
scores = np.clip(np.round(scores), 0, 100).astype(int)

# 2. Per-subject statistics (aggregate along axis 0)
means = scores.mean(axis=0)
stds = scores.std(axis=0)
failures = (scores < 40).sum(axis=0)

print(f"Data shape: {scores.shape}")
print(f"{'Subject':<10}{'Mean':>7}{'Std':>7}{'Below 40':>10}")
for i in range(subjects.size):
    print(f"{subjects[i]:<10}{means[i]:>7.1f}{stds[i]:>7.1f}{failures[i]:>10}")
print(f"Hardest subject: {subjects[means.argmin()]}")

# 3. Students who passed every subject (all along axis 1)
passed_all = (scores >= 40).all(axis=1)
print(f"Passed all subjects: {passed_all.sum()} of {len(scores)} ({passed_all.mean():.0%})")

# 4. Weighted total with matrix multiplication
weights = np.array([0.2, 0.3, 0.3, 0.2])
weighted = scores @ weights
top3 = weighted.argsort()[::-1][:3]
print(f"Top 3 students: {top3}")
print(f"Their weighted scores: {np.round(weighted[top3], 1)}")

# 5. Z-scores for the best student (broadcasting)
z = (scores - means) / stds
print(f"Student {top3[0]} z-scores: {np.round(z[top3[0]], 2)}")
```

Output:

```
Data shape: (200, 4)
Subject      Mean    Std  Below 40
English      68.8   11.0         1
Maths        61.6   14.0         9
Science      64.7   10.6         2
Computer     71.2   10.2         0
Hardest subject: Maths
Passed all subjects: 188 of 200 (94%)
Top 3 students: [ 12 107 177]
Their weighted scores: [89.5 85.4 81.8]
Student 12 z-scores: [2.29 2.74 1.73 0.77]
```

How it works:

1. `rng.normal()` accepts one mean and one standard deviation per column. Their shape `(4,)` broadcasts against `size=(200, 4)`. `np.clip()` keeps the marks between 0 and 100.
2. `axis=0` gives one value per subject. The loop only formats the four result lines; all the calculation is vectorised.
3. `(scores >= 40).all(axis=1)` is `True` for a student only if every one of their four marks is at least 40.
4. `scores @ weights` computes a weighted total for all 200 students at once. **argsort** returns the indices that would sort the array from smallest to largest; `[::-1]` reverses them and `[:3]` keeps the top three.
5. `scores - means` broadcasts `(200, 4)` with `(4,)`. A z-score above 2 means the student is more than two standard deviations above the class average in that subject.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `marks / marks.sum(axis=1)` with `marks` of shape `(4, 3)` | `ValueError: operands could not be broadcast together with shapes (4,3) (4,)` | shapes are compared from the right: 3 and 4 differ | `marks.sum(axis=1, keepdims=True)` gives shape `(4, 1)` |
| `np.arange(12).reshape(5, 2)` | `ValueError: cannot reshape array of size 12 into shape (5,2)` | the new shape must hold exactly the same number of elements | choose a shape whose product is 12, or use `-1` for one dimension |
| `np.ones((2, 3)) @ np.ones((2, 3))` | `ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 2 is different from 3)` | inner dimensions 3 and 2 differ | transpose one operand: `a @ b.T`; or use `*` if you wanted element-wise |
| `np.vstack([np.ones((2, 3)), np.ones((2, 2))])` | `ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 1, the array at index 0 has size 3 and the array at index 1 has size 2` | rows of different lengths cannot be stacked | make the column counts equal |
| `np.ones((2, 3)).sum(axis=2)` | `numpy.exceptions.AxisError: axis 2 is out of bounds for array of dimension 2` | a 2-D array has only axes 0 and 1 | check `ndim` before choosing the axis |
| `np.array([10, 250], dtype=np.uint8) + 300` | `OverflowError: Python integer 300 out of bounds for uint8` | 300 cannot be stored as `uint8` | convert first: `arr.astype(np.int16) + 300` |
| `gray + 100` on a `uint8` image | no error, but bright pixels wrap around to dark values | integer overflow | `np.clip(gray.astype(np.int16) + 100, 0, 255).astype(np.uint8)` |
| `rng.integers(1, 6)` to roll a die | no error, but 6 never appears | the upper limit is excluded | `rng.integers(1, 7)` |
| `np.random.default_rng()` in an experiment | no error, but results change on every run | no seed was given | `np.random.default_rng(42)` |
| `a * b` intended as matrix multiplication | wrong result or a broadcasting `ValueError` | `*` is element-wise | use `a @ b` |

---

## Summary

```python
a.sum(axis=0)        # one result per column (axis 0 disappears)
a.sum(axis=1)        # one result per row (axis 1 disappears)
a.mean(axis=1, keepdims=True)   # keep shape (rows, 1) for broadcasting
a.argmax(axis=1)  a.cumsum()

a.reshape(3, 4)  a.reshape(2, -1)  a.reshape(-1, 1)   # new shape, same elements
a.T                  # transpose
a.ravel()            # flatten to 1-D (view when possible); a.flatten() copies

# Broadcasting: compare shapes from the right; equal or 1 is compatible
X / X.sum(axis=1, keepdims=True)                 # divide each row by its total
(X - X.mean(axis=0)) / X.std(axis=0)             # standardisation (z-scores)
col.reshape(-1, 1) * row                         # (n, 1) with (m,) -> (n, m)

np.concatenate([a, b])  np.vstack([a, b])  np.hstack([a, b])  np.column_stack([a, b])

rng = np.random.default_rng(42)                  # seeded generator
rng.integers(1, 7, size=10)  rng.random(3)  rng.normal(170, 8, size=5)
rng.uniform(0, 1, size=5)  rng.choice(items, size=3)  rng.permutation(10)
np.unique(values, return_counts=True)

v @ w                # dot product
A @ B                # matrix multiplication: (m, n) @ (n, p) -> (m, p)
X @ W + b            # one neural network layer
np.linalg.norm(v)    # vector length

np.median(x)  x.var()  x.std()  np.percentile(x, [25, 50, 75])
np.corrcoef(x, y)[0, 1]
(x - x.min()) / (x.max() - x.min())              # min-max normalisation
x.argsort()[::-1][:3]                            # indices of the 3 largest values

image.shape          # (height, width, 3), dtype uint8, values 0 to 255
image[:, :, 0]       # red channel
image @ np.array([0.299, 0.587, 0.114])          # grayscale
255 - image   image[:, ::-1]   image[::2, ::2]   # invert, mirror, downsample
np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)   # safe brightness
img / 255.0                                      # normalise for a model
```

---

## Self-Check

Answer each question before opening the answers.

**1.** `data` has shape `(100, 5)`. What are the shapes of `data.mean(axis=0)` and `data.mean(axis=1)`?

**2.** Which of these pairs of shapes can be broadcast together, and what is the result shape? (a) `(6, 4)` and `(4,)`; (b) `(6, 4)` and `(6,)`; (c) `(6, 1)` and `(1, 4)`.

**3.** `A` has shape `(8, 3)` and `B` has shape `(3, 5)`. What is the shape of `A @ B`? Is `B @ A` valid?

**4.** Why do machine learning scripts create the random number generator with a seed?

**5.** A colour image has shape `(480, 640, 3)` and dtype `uint8`. How many pixels does it have, and why is `image + 100` a bad way to brighten it?

<details>
<summary>Answers</summary>

1. `(5,)`, one mean per column, and `(100,)`, one mean per row.
2. (a) Yes, `(6, 4)`. (b) No: comparing from the right, 4 and 6 differ and neither is 1; reshape to `(6, 1)` first. (c) Yes, `(6, 4)`.
3. `(8, 5)`. `B @ A` is `(3, 5) @ (8, 3)`; the inner dimensions 5 and 8 differ, so it raises a `ValueError`.
4. A seed makes the random numbers, and therefore the results, reproducible. Without one, every run shuffles and splits the data differently, so you cannot tell whether a change to the code improved the model.
5. 307,200 pixels (480 times 640), each with three channel values. `uint8` holds only 0 to 255, so values above 155 overflow and wrap around to dark values. Convert to a larger dtype, clip to 0 to 255, then convert back.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
