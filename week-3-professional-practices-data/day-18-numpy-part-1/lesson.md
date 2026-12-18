# Day 18: NumPy, Part 1

**NumPy** (Numerical Python) is the standard Python library for numerical computing. Its core object is the array: a fixed-size, typed block of numbers that NumPy processes in compiled code, without a Python loop per element.

Lists and loops are adequate for a few hundred values. Data and AI work routinely handles millions: an image is a grid of pixel values, a dataset is a table of thousands of rows, and a trained model is a set of large numeric matrices. pandas, scikit-learn and Matplotlib are all built on NumPy arrays, so the concepts in this lesson carry through the rest of the course.

This lesson covers the array and its attributes, data types, creation functions, element-wise arithmetic, indexing and slicing, boolean masks, and a measured comparison of loop and array performance.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Install NumPy inside your virtual environment and import it with the standard alias `np`
- Explain why data and AI work use NumPy arrays instead of lists
- Create arrays from lists and with creation functions such as `np.zeros()`, `np.arange()` and `np.linspace()`
- Read an array's `ndim`, `shape`, `size` and `dtype`, and change the dtype with `astype()`
- Perform element-wise arithmetic and apply universal functions such as `np.sqrt()` and `np.exp()`
- Index and slice 1-D and 2-D arrays, and explain the difference between a view and a copy
- Filter data with boolean masks and choose values with `np.where()`
- Measure the speed difference between a Python loop and a vectorised operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **NumPy** | The core Python library for fast numerical computing with arrays | `import numpy as np` |
| **Third-party package** | A package written by people outside the Python core team and installed with `pip` | `numpy`, `requests` |
| **ndarray** | NumPy's array type: an N-dimensional grid of elements that all share one data type | `np.array([1, 2, 3])` |
| **Dimension** | One direction along which an array extends; `ndim` gives the number of dimensions | a table has 2 |
| **Axis** | A numbered dimension of an array; axis 0 runs down the rows, axis 1 runs across the columns | `marks[:, 0]` reads along axis 0 |
| **Shape** | A tuple giving the length of the array along each axis | `(4, 3)` means 4 rows, 3 columns |
| **Size** | The total number of elements in an array | shape `(4, 3)` has size `12` |
| **dtype** | The data type shared by every element of an array | `int64`, `float64`, `bool` |
| **Homogeneous** | Made of elements that all have the same type | every element is a `float64` |
| **Upcasting** | Converting all elements to the more general type when types are mixed | `[1, 2.5]` becomes `float64` |
| **Truncation** | Removing the decimal part of a number without rounding | `99.9` becomes `99` |
| **Creation function** | A NumPy function that builds a new array from a description instead of from a list | `np.zeros(5)` |
| **Element-wise operation** | An operation applied separately to each element, or to each matching pair of elements | `a + b` |
| **Scalar** | A single number, as opposed to an array | `2` in `prices * 2` |
| **Vectorisation** | Writing an operation on whole arrays instead of looping over elements in Python | `prices * 1.18` |
| **Universal function (ufunc)** | A NumPy function that operates element-wise on arrays | `np.sqrt`, `np.exp` |
| **Sigmoid function** | The function `1 / (1 + e^(-z))`, which maps any number to a value between 0 and 1 | `0` maps to `0.5` |
| **Aggregation** | Reducing many values to one summary value | `arr.sum()`, `arr.mean()` |
| **View** | A new array object that shares the same data as the original array | `arr[1:3]` |
| **Fancy indexing** | Selecting elements with a list or array of index positions | `arr[[0, 2, 4]]` |
| **Boolean mask** | An array of `True`/`False` values used to select the elements where it is `True` | `arr[arr > 100]` |
| **Imputation** | Replacing missing or invalid values with estimated ones, such as the mean | fill `-999.0` with the average |
| **Contiguous memory** | Storage in which elements sit side by side in one continuous block | how NumPy stores data |
| **Parallel arrays** | Separate arrays of equal length in which the same position refers to the same record | `order_ids`, `minutes` |

Terms covered earlier and used here: list (Day 5), slicing (Day 5), copy (Day 5), comprehension (Day 9), virtual environment and `pip` (Day 12).

## Recall

1. Write a list comprehension that produces the squares of the numbers 1 to 5.
2. Why do you install packages inside a virtual environment instead of system-wide?
3. Which function from the `time` module is the right choice for measuring how long a piece of code takes?

<details>
<summary>Answers</summary>

1. `[n ** 2 for n in range(1, 6)]`, which evaluates to `[1, 4, 9, 16, 25]`.
2. Each project gets its own isolated set of packages and versions, so installing or upgrading a package for one project cannot break another project.
3. `time.perf_counter()`. It returns a high-resolution clock value; subtracting a start value from an end value gives the elapsed time in seconds.

</details>

---

## 1. Setup

NumPy is a **third-party package**: it is not part of the standard library, so it must be installed into your virtual environment. If you installed from Day 12's `requirements.txt`, NumPy is already present. Use these steps at the start of every session in Weeks 3 and 4.

**Step 1: open a terminal in your repository folder** (the folder that contains the `.venv` folder you created on Day 12).

**Step 2: activate the virtual environment.**

```text
Windows (PowerShell):       .venv\Scripts\Activate.ps1
Windows (Command Prompt):   .venv\Scripts\activate.bat
macOS / Linux:              source .venv/bin/activate
```

The prompt now starts with `(.venv)`, which confirms that `python` and `pip` refer to the environment's copies.

**Step 3: check whether NumPy is installed.**

```text
python -c "import numpy; print(numpy.__version__)"
```

If it prints `2.5.5`, go to Step 5. If it prints `ModuleNotFoundError: No module named 'numpy'`, continue with Step 4.

**Step 4: install the pinned version.**

```text
pip install numpy==2.5.5
```

If NumPy is not yet listed in `requirements.txt`, add the line `numpy==2.5.5`. Pinning the version means every machine that installs the project gets the same NumPy, so results are reproducible.

**Step 5: create today's script.** Save your code in `my-code/`, for example `my-code/arrays.py`, and run it with `python my-code/arrays.py` while the environment is active.

Every NumPy script starts with the same import:

```python
import numpy as np

print(np.__version__)
```

Output:

```
2.5.5
```

`import numpy as np` imports the library and binds it to the short name `np`. This alias is a universal convention: the official documentation and almost all published code write `np.array`, `np.zeros` and so on. Every example in this lesson assumes this line is at the top of the script.

---

## 2. Why NumPy: Lists Are Not Built for Numbers

A Python list is a general-purpose container: it can hold any mix of objects, and its operators work on the list as a whole, not on the numbers inside it. The difference is visible as soon as you try to scale a list of prices:

![prices * 2 on a list repeats the list: 100, 250, 400, 100, 250, 400. The same on a NumPy array multiplies every number: 200, 500, 800.](images/list-vs-array.svg)

```python
prices = [100, 250, 400]
print(prices * 2)
```

Output:

```
[100, 250, 400, 100, 250, 400]
```

For a list, `*` with an integer means repetition. Multiplying each number requires a loop or a comprehension:

```python
prices = [100, 250, 400]
doubled = [price * 2 for price in prices]
print(doubled)
```

Output:

```
[200, 500, 800]
```

A NumPy array defines arithmetic operators element by element:

```python
prices = np.array([100, 250, 400])
print(prices * 2)
print(prices * 1.18)
```

Output:

```
[200 500 800]
[118. 295. 472.]
```

How it works:

- `np.array()` creates a NumPy array from a list.
- `prices * 2` multiplies each element by `2`. Your code contains no loop; NumPy performs the iteration in compiled C code.
- `prices * 1.18` adds 18 percent tax to every price. The results are floats, so they print with a decimal point.
- NumPy prints arrays with spaces and no commas, which distinguishes an array from a list in output.

### Why this matters for AI

In machine learning, almost all data is represented as numeric arrays:

| Data | Array form | Example shape |
|---|---|---|
| A table of customers (rows) and their features (columns) | 2-D array | `(10000, 12)` |
| A grayscale photo | 2-D array of pixel brightness values | `(28, 28)` |
| A colour photo | 3-D array: height, width, 3 colour channels | `(1080, 1920, 3)` |
| A sentence turned into numbers (an embedding) | 1-D array of floats | `(768,)` |
| The weights of one layer of a neural network | 2-D array | `(768, 3072)` |
| A batch of 32 colour photos | 4-D array | `(32, 224, 224, 3)` |

A trained model is a set of such arrays, and making a prediction is arithmetic on them. Libraries such as PyTorch use their own array types, but these follow NumPy's design closely.

The main differences between a list and a NumPy array:

| Property | List | NumPy array |
|---|---|---|
| Element types | any mix of types | one type for all elements |
| Arithmetic | needs a loop | applies to all elements at once |
| Speed on numbers | slow (Python loop) | typically 10 to 100 times faster |
| Memory per number | about 32 bytes or more | 8 bytes for a `float64` |
| Can grow with `append()` | yes | no; arrays have a fixed size |

---

## 3. The ndarray and Its Attributes

An **ndarray** (N-dimensional array) is NumPy's array type: a grid of elements, all of one data type, stored in a single block of memory. The grid can have one dimension (a sequence), two (a table) or more. Every array carries attributes that describe its structure, and checking them is the first step when you load unfamiliar data.

![A 2-D NumPy array with 3 rows and 4 columns. Its shape is (3, 4), ndim is 2 and size is 12. Every value has the same dtype.](images/ndarray.svg)

```python
temps = np.array([31.5, 33.0, 29.8, 35.2])

print(temps)
print(type(temps))
print(temps.ndim)
print(temps.shape)
print(temps.size)
print(temps.dtype)
```

Output:

```
[31.5 33.  29.8 35.2]
<class 'numpy.ndarray'>
1
(4,)
4
float64
```

| Attribute | Meaning | Value here |
|---|---|---|
| `ndim` | number of **dimensions** (directions the array extends in) | `1` |
| `shape` | length along each dimension, as a tuple | `(4,)` |
| `size` | total number of elements | `4` |
| `dtype` | the **dtype** (data type) of every element | `float64` |

The **shape** `(4,)` is a tuple with one item; the trailing comma is Python's syntax for a one-item tuple (Day 5).

### Two-dimensional arrays

A list of equal-length lists becomes a two-dimensional (2-D) array, which represents a table. This array holds the marks of four students (rows) in three subjects (columns: Maths, Physics, Chemistry):

```python
marks = np.array([
    [78, 85, 92],
    [64, 70, 58],
    [88, 91, 95],
    [55, 62, 49],
])

print(marks)
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)
```

Output:

```
[[78 85 92]
 [64 70 58]
 [88 91 95]
 [55 62 49]]
2
(4, 3)
12
int64
```

The shape `(4, 3)` lists rows first, then columns. Each dimension is called an **axis**, and axes are numbered from 0:

```text
              axis 1 (columns) -->
              Maths  Physics  Chemistry
axis 0  |  [[  78,    85,      92 ],     student 0
(rows)  |   [  64,    70,      58 ],     student 1
        v   [  88,    91,      95 ],     student 2
            [  55,    62,      49 ]]     student 3
```

- Axis 0 runs down the rows. Its length is 4.
- Axis 1 runs across the columns. Its length is 3.

In machine learning, the standard input is a 2-D array with one row per example (a sample) and one column per feature. The same layout appears in pandas (Day 20) and scikit-learn (Day 25).

### Higher dimensions

Arrays can have any number of dimensions. This 3-D array stores daily sales for two weeks, two shops and three days:

```python
sales = np.array([
    [[120, 135, 150], [80, 95, 90]],
    [[160, 140, 155], [85, 100, 110]],
])
print(sales.ndim)
print(sales.shape)
```

Output:

```
3
(2, 2, 3)
```

Read the shape `(2, 2, 3)` from left to right: 2 weeks, each containing 2 shops, each containing 3 days.

---

## 4. Data Types (dtype)

A **dtype** (data type) is the type shared by every element of an array, together with its size in memory. An array is **homogeneous**: it has exactly one dtype. This is what makes NumPy fast. Because every element has the same type and size, NumPy can process the block without checking each element's type, as Python must do for a list.

![Every element of an array gets one dtype. An array made from 1, 2 and 3.5 mixes integers and a float, so all become float64: 1., 2. and 3.5. An array made from 4, the string "5" and 3 contains one string, so all become strings '4', '5' and '3' with dtype <U21. amounts.astype(int) on 99.9, 149.5 and 10.2 cuts off the decimals, giving 99, 149 and 10; calling np.round first gives 100, 150 and 10.](images/dtype-upcast.svg)

```python
whole = np.array([1, 2, 3])
mixed = np.array([1, 2, 3.5])
flags = np.array([True, False, True])
words = np.array(["Pune", "Mumbai"])

print(whole.dtype, mixed.dtype, flags.dtype, words.dtype)
print(mixed)
```

Output:

```
int64 float64 bool <U6
[1.  2.  3.5]
```

How it works:

- `int64` is a 64-bit integer and `float64` is a 64-bit float. The number is the size of each element in bits (64 bits = 8 bytes).
- `mixed` contains integers and a float, so NumPy converted every element to `float64`. This is **upcasting**: when types are mixed, all elements are converted to the more general type, so no value is lost. The printed `1.` means `1.0`.
- `<U6` means Unicode text of at most 6 characters. NumPy can store text, but it is designed for numbers.

If a single string appears among numbers, every element becomes a string:

```python
ratings = np.array([4, "5", 3])
print(ratings)
print(ratings.dtype)
```

Output:

```
['4' '5' '3']
<U21
```

The quotes show that the elements are strings, so arithmetic on them fails. Data read from CSV files and web forms often arrives as text, which is why checking the `dtype` is a routine first step with new data.

### Converting types with `astype()`

The `astype()` method returns a new array with a different dtype:

```python
ratings = np.array(["4", "5", "3", "4"])
ratings_num = ratings.astype(int)
print(ratings_num, ratings_num.dtype)
print(ratings_num.mean())

amounts = np.array([99.9, 149.5, 10.2])
print(amounts.astype(int))
print(np.round(amounts).astype(int))
```

Output:

```
[4 5 3 4] int64
4.0
[ 99 149  10]
[100 150  10]
```

`astype(int)` on floats performs **truncation**: it discards the decimal part, so `99.9` becomes `99`, not `100`. To round to the nearest whole number, call `np.round()` first. In financial data this distinction matters, because truncation always rounds positive amounts down.

### Choosing a dtype and measuring memory

You can set the dtype when you create an array. The `nbytes` attribute gives the memory used by the elements, in bytes:

```python
default_floats = np.zeros(1_000_000)
small_floats = np.zeros(1_000_000, dtype=np.float32)

print(default_floats.dtype, default_floats.nbytes)
print(small_floats.dtype, small_floats.nbytes)
```

Output:

```
float64 8000000
float32 4000000
```

`1_000_000` is one million; Python ignores underscores in numeric literals, so they serve only as digit separators. A million `float64` values take 8 MB and a million `float32` values take 4 MB. For large models and datasets, choosing a smaller dtype halves memory use at the cost of precision.

Common dtypes:

| dtype | Stores | Typical use |
|---|---|---|
| `int64` | whole numbers | counts, IDs, quantities |
| `float64` | decimals (default for floats) | measurements, prices, statistics |
| `float32` | decimals with less precision, half the memory | neural network weights |
| `bool` | `True` / `False` | masks and flags |
| `uint8` | whole numbers from 0 to 255 | pixel values in images (Day 19) |

---

## 5. Creating Arrays with Functions

A **creation function** builds a new array from a description, such as a shape and a fill value, instead of from a list. They are used to allocate result arrays, generate coordinate ranges for charts, and initialise matrices, where typing the values out would be impractical.

![Four creation functions drawn as grids. np.zeros(5) is one row of five 0. values. np.ones((2, 3)) is 2 rows and 3 columns of 1. values. np.full((2, 4), 7) is 2 rows and 4 columns of 7. np.eye(3) is a 3 by 3 identity matrix: 1. on the diagonal and 0. everywhere else.](images/creation-functions.svg)

```python
print(np.zeros(5))
print(np.ones((2, 3)))
print(np.full((2, 4), 7))
print(np.eye(3))
```

Output:

```
[0. 0. 0. 0. 0.]
[[1. 1. 1.]
 [1. 1. 1.]]
[[7 7 7 7]
 [7 7 7 7]]
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

- `np.zeros(5)` creates five zeros, which are `float64` by default.
- For two or more dimensions, pass the shape as **one tuple**: `np.ones((2, 3))`, not `np.ones(2, 3)`.
- `np.full(shape, value)` fills an array with a given value.
- `np.eye(3)` creates an identity matrix: ones on the diagonal and zeros elsewhere. A matrix is a 2-D array of numbers; the identity matrix is the matrix equivalent of the number 1 in multiplication.

### Number ranges: `np.arange()` and `np.linspace()`

![Two ways to make numbers from 0 to 1. np.arange(0, 1, 0.25) steps by 0.25 and stops before 1, giving 0, 0.25, 0.5 and 0.75. np.linspace(0, 1, 5) makes 5 evenly spaced values and includes 1.](images/arange-linspace.svg)

```python
print(np.arange(5))
print(np.arange(0, 50, 10))
print(np.arange(0, 1, 0.25))
print(np.linspace(0, 1, 5))
print(np.linspace(0, 100, 3))
```

Output:

```
[0 1 2 3 4]
[ 0 10 20 30 40]
[0.   0.25 0.5  0.75]
[0.   0.25 0.5  0.75 1.  ]
[  0.  50. 100.]
```

| Function | Arguments | Stop value | Use when you know |
|---|---|---|---|
| `np.arange(start, stop, step)` | like `range()`, but the step may be a float | excluded | the gap between values |
| `np.linspace(start, stop, num)` | start, stop and how many values | included | how many values you need |

`np.linspace()` is the standard way to create evenly spaced points, for example the x-values of a chart. When the step would be a float, prefer `np.linspace()`: floats are not exact (Day 2), so with a float step `np.arange()` can unexpectedly include or omit the final value.

### Arrays shaped like another array

```python
marks = np.array([[78, 85, 92], [64, 70, 58]])
print(np.zeros_like(marks))
print(np.full_like(marks, 100))
```

Output:

```
[[0 0 0]
 [0 0 0]]
[[100 100 100]
 [100 100 100]]
```

`np.zeros_like(marks)` creates an array with the same shape and dtype as `marks`, filled with zeros. It is the usual way to allocate a result array that must match an existing one.

Day 19 covers random arrays.

---

## 6. Vectorised Arithmetic

An **element-wise operation** is applied to each element separately, or to each pair of elements in matching positions. **Vectorisation** is the practice of expressing a computation as operations on whole arrays instead of a Python loop over elements. Vectorised code is shorter, closer to the mathematical formula, and typically one to two orders of magnitude faster.

![The celsius array 28.0, 31.5, 33.0, 29.5, 35.0, 36.5 and 30.0 goes through times 9 divided by 5 plus 32 on every element at once, giving the fahrenheit array 82.4, 88.7, 91.4, 85.1, 95.0, 97.7 and 86.0.](images/vectorised.svg)

### An array and a scalar

A **scalar** is a single number. When an array is combined with a scalar, the operation is applied between the scalar and every element.

Example: converting a week of temperature readings from Celsius to Fahrenheit.

```python
celsius = np.array([28.0, 31.5, 33.0, 29.5, 35.0, 36.5, 30.0])
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
```

Output:

```
[82.4 88.7 91.4 85.1 95.  97.7 86. ]
```

`celsius * 9 / 5 + 32` is the formula you would write for a single number; NumPy applies it to all seven values.

### Two arrays of the same shape

When both arrays have the same shape, the operation pairs elements in matching positions.

Example: revenue per product from units sold and unit price.

```python
units = np.array([12, 30, 7, 18])
unit_price = np.array([45.0, 20.0, 120.0, 35.0])

revenue = units * unit_price
print(revenue)
print(revenue.sum())
```

Output:

```
[540. 600. 840. 630.]
2610.0
```

Element by element: `12 * 45.0`, `30 * 20.0`, `7 * 120.0` and `18 * 35.0`. If the shapes do not match, NumPy raises a `ValueError` (see Common Errors). Day 19 explains the rules for different shapes (broadcasting).

### Comparisons produce Boolean arrays

```python
print(celsius > 32)
```

Output:

```
[False False  True False  True  True False]
```

Comparison operators are also element-wise, and the result is an array of `bool` values. Section 9 uses such arrays to filter data.

### Universal functions

A **universal function** (ufunc) is a NumPy function that operates element-wise on arrays. Use ufuncs instead of the `math` module, whose functions accept only one number at a time.

```python
values = np.array([1.0, 4.0, 9.0, 16.0])
print(np.sqrt(values))
print(np.log(values))
print(np.round(np.log(values), 2))

changes = np.array([-3, 5, -1, 2])
print(np.abs(changes))
```

Output:

```
[1. 2. 3. 4.]
[0.         1.38629436 2.19722458 2.77258872]
[0.   1.39 2.2  2.77]
[3 5 1 2]
```

`np.log()` is the natural logarithm. `np.round(array, 2)` rounds every element to two decimal places.

An example from machine learning: binary classification models, which assign each input to one of two classes, usually end with the **sigmoid function**, `1 / (1 + e^(-z))`. Here `e` is Euler's number (2.718...) and `z` is the model's raw score. The function maps any real number to a value between 0 and 1, which is interpreted as a probability. With NumPy, it applies to a whole batch of scores in one expression:

```python
scores = np.array([-2.0, 0.0, 2.0, 5.0])
probabilities = 1 / (1 + np.exp(-scores))
print(np.round(probabilities, 3))
```

Output:

```
[0.119 0.5   0.881 0.993]
```

`np.exp()` raises e to the power of each element. A score of `0.0` gives exactly `0.5`; larger scores approach `1` and more negative scores approach `0`. On Day 25 you train a logistic regression model, which uses this function.

### Aggregation methods

An **aggregation** reduces many values to one summary value. Arrays provide aggregation methods:

```python
print(revenue.sum())
print(revenue.mean())
print(revenue.min(), revenue.max())
print(revenue.argmax())
print(revenue.std())
```

Output:

```
2610.0
652.5
540.0 840.0
2
112.99889379989523
```

| Method | Returns |
|---|---|
| `sum()`, `mean()` | total and average |
| `min()`, `max()` | smallest and largest value |
| `argmin()`, `argmax()` | the **index** of the smallest or largest value |
| `std()` | standard deviation: how spread out the values are (Day 19) |

`argmax()` returned `2`, the position of `840.0`. Combined with indexing, it answers questions such as "which product earned the most?". Day 19 extends aggregation to totals per row or per column.

---

## 7. Indexing and Slicing 1-D Arrays

Indexing selects one element by its position; slicing selects a range of positions with `start:stop:step`. Both use the same syntax as lists (Day 5). The important difference, covered at the end of this section, is what a slice returns.

![Top: weekend, a slice of week from position 5 onwards, is a view. It refers to the same memory as the last two elements of week, so setting the first element of weekend to 0 also changes week at position 5 from 12000 to 0. Bottom: the same slice followed by .copy() has its own memory for its two elements, so setting its first element to 0 changes only the copy, and week still holds 12000.](images/view-vs-copy.svg)

Example: daily step counts from a fitness tracker for one week, Monday to Sunday.

```python
steps = np.array([4200, 8100, 6500, 10300, 7600, 12000, 3900])

print(steps[0])
print(steps[-1])
print(steps[1:4])
print(steps[::2])
print(steps[::-1])
```

Output:

```
4200
3900
[ 8100  6500 10300]
[4200 6500 7600 3900]
[ 3900 12000  7600 10300  6500  8100  4200]
```

You can also assign to an index or to a slice:

```python
steps[0] = 4500
steps[5:] = 0
print(steps)
```

Output:

```
[ 4500  8100  6500 10300  7600     0     0]
```

`steps[5:] = 0` assigns `0` to every element of the slice. A list does not support this: assigning a number to a list slice raises a `TypeError`.

### Fancy indexing

**Fancy indexing** selects elements by passing a list (or array) of positions:

```python
steps = np.array([4200, 8100, 6500, 10300, 7600, 12000, 3900])
print(steps[[0, 2, 4]])
```

Output:

```
[4200 6500 7600]
```

The outer brackets are the indexing operator; the inner brackets form the list of positions.

### Views and copies

A **view** is a new array object that refers to the same data in memory as the original array. Slicing a list creates a new list with its own copies of the references. Slicing an array creates a view, so modifying the view modifies the original.

```python
week = np.array([4200, 8100, 6500, 10300, 7600, 12000, 3900])
weekend = week[5:]
weekend[0] = 0

print(weekend)
print(week)
```

Output:

```
[   0 3900]
[ 4200  8100  6500 10300  7600     0  3900]
```

Changing `weekend[0]` also changed `week[5]`, because both arrays refer to the same memory. This is a deliberate design choice: slicing a large dataset takes constant time and no extra memory, because no data is copied. The cost is that an unintended write through a view silently alters the source data.

When you need an independent array, call `copy()`:

```python
week = np.array([4200, 8100, 6500, 10300, 7600, 12000, 3900])
weekend = week[5:].copy()
weekend[0] = 0

print(weekend)
print(week)
```

Output:

```
[   0 3900]
[ 4200  8100  6500 10300  7600 12000  3900]
```

Rule: basic slicing returns a view; fancy indexing and boolean masks (Section 9) return copies. If you intend to modify a slice and must keep the original intact, call `copy()`.

---

## 8. Indexing 2-D Arrays

A 2-D array takes one index per axis, separated by a comma: `array[row, column]`. Each position can be a single index, a slice, or `:` for the whole axis.

![The marks array as a grid of 4 rows and 3 columns. marks[0, 2] is row 0, column 2, the value 92, shown shaded. marks[1] is the whole of row 1: 64, 70 and 58, shown with a dashed outline.](images/index-2d.svg)

![Two selections from the 4 by 3 marks array. With a colon for the rows and 0 for the column, marks gives all rows of column 0: the Maths column 78, 64, 88 and 55. With the slices 1:3 for the rows and 0:2 for the columns, it gives rows 1 and 2 and columns 0 and 1: the 2 by 2 block 64, 70, 88 and 91. A colon on its own means everything along that axis.](images/slice-2d.svg)

```python
marks = np.array([
    [78, 85, 92],
    [64, 70, 58],
    [88, 91, 95],
    [55, 62, 49],
])

print(marks[0, 2])
print(marks[-1, -1])
print(marks[1])
print(marks[:, 0])
print(marks[1:3, 0:2])
```

Output:

```
92
49
[64 70 58]
[78 64 88 55]
[[64 70]
 [88 91]]
```

| Expression | Meaning | Result |
|---|---|---|
| `marks[0, 2]` | row 0, column 2 | student 0's Chemistry mark |
| `marks[-1, -1]` | last row, last column | student 3's Chemistry mark |
| `marks[1]` | row 1, all columns | all of student 1's marks |
| `marks[:, 0]` | all rows, column 0 | every student's Maths mark |
| `marks[1:3, 0:2]` | rows 1 and 2, columns 0 and 1 | a 2 x 2 block |

A colon on its own means "everything along this axis", so `marks[:, 0]` reads as "all rows, column 0".

You may see `marks[0][2]` in other code. It returns the same value, but it indexes twice and creates an intermediate row array; `marks[0, 2]` is the standard NumPy form.

### Updating a column

Example: a moderation adjustment adds 5 marks to every student's Chemistry mark.

```python
updated = marks.copy()
updated[:, 2] = updated[:, 2] + 5
print(updated)
```

Output:

```
[[ 78  85  97]
 [ 64  70  63]
 [ 88  91 100]
 [ 55  62  54]]
```

Working on `copy()` leaves the original `marks` unchanged for the later examples.

---

## 9. Boolean Masks

A **boolean mask** is an array of `True` and `False` values with the same shape as the data it selects from. Indexing an array with a mask returns the elements at the positions where the mask is `True`. Masks are NumPy's filtering mechanism, and pandas uses the same approach to filter rows (Day 20).

![The amounts array 250, 12000, 899, 45000, 150, 7800 and 23000. The mask amounts > 10000 is True at positions 1, 3 and 6, shown shaded. amounts[is_large] keeps only those values: 12000, 45000 and 23000.](images/boolean-mask.svg)

Example: a payments system flags transactions above Rs. 10,000 for review.

```python
amounts = np.array([250, 12000, 899, 45000, 150, 7800, 23000])

is_large = amounts > 10000
print(is_large)
print(amounts[is_large])
print(is_large.sum())
print(is_large.mean())
```

Output:

```
[False  True False  True False False  True]
[12000 45000 23000]
3
0.42857142857142855
```

How it works:

1. `amounts > 10000` builds the mask: one Boolean per transaction.
2. `amounts[is_large]` returns only the elements where the mask is `True`.
3. `is_large.sum()` counts the `True` values, because in arithmetic `True` is `1` and `False` is `0`.
4. `is_large.mean()` gives the fraction of `True` values: 3 of 7 transactions are large.

The mask can also be written inside the brackets: `amounts[amounts > 10000]`, read as "amounts where amounts is greater than 10000".

### Combining conditions

Combine masks with the element-wise operators `&` (and), `|` (or) and `~` (not). Each condition must be in parentheses.

```python
medium = (amounts >= 500) & (amounts <= 10000)
print(amounts[medium])

extreme = (amounts < 200) | (amounts > 40000)
print(amounts[extreme])

print(amounts[~medium])
```

Output:

```
[ 899 7800]
[45000   150]
[  250 12000 45000   150 23000]
```

Two rules apply:

- Do not use `and`, `or` and `not` with arrays. These keywords need a single truth value, and an array of several elements does not have one, so Python raises a `ValueError` (see Common Errors).
- The parentheses are required. `&` has higher precedence than `>=`, so `amounts >= 500 & amounts <= 10000` is evaluated in the wrong order.

### Replacing values through a mask

Example: a temperature sensor records `-999.0` when a reading fails. Such placeholder values are common in sensor and survey data. Before analysis, the failed readings are replaced with the average of the valid ones.

```python
readings = np.array([22.5, 23.1, -999.0, 24.0, -999.0, 23.6])

valid = readings != -999.0
print(readings.mean())
print(readings[valid].mean())

readings[~valid] = readings[valid].mean()
print(readings)
```

Output:

```
-317.4666666666667
23.299999999999997
[22.5 23.1 23.3 24.  23.3 23.6]
```

The mean of all readings is meaningless, because the `-999.0` placeholders pull it far below any real temperature. The mean of the valid readings prints as `23.299999999999997` because floats are not exact (Day 2); the array display rounds it to `23.3`. Replacing missing values with estimates in this way is called **imputation**. Day 21 does the same with pandas.

### Choosing values with `np.where()`

`np.where(condition, value_if_true, value_if_false)` builds a new array by choosing, for each element, between two values. It is the vectorised equivalent of an `if`/`else` expression.

```python
labels = np.where(amounts > 10000, "review", "ok")
print(labels)

cashback = np.where(amounts >= 1000, amounts * 0.02, 0)
print(cashback)
```

Output:

```
['ok' 'review' 'ok' 'review' 'ok' 'ok' 'review']
[  0. 240.   0. 900.   0. 156. 460.]
```

### Checking any and all

```python
print((amounts > 0).all())
print((amounts > 40000).any())
```

Output:

```
True
True
```

`all()` returns `True` if every element is `True`; `any()` returns `True` if at least one is. These are the methods the `ValueError` message in Common Errors refers to. They are useful for validation checks, such as confirming that no amount is negative before processing a batch.

### Selecting rows by a condition on one column

In a 2-D array, a mask with one value per row selects whole rows. This selects the students with at least 75 in Maths (column 0):

```python
good_at_maths = marks[:, 0] >= 75
print(good_at_maths)
print(marks[good_at_maths])
```

Output:

```
[ True False  True False]
[[78 85 92]
 [88 91 95]]
```

Selecting the rows where one column meets a condition is the basic filtering operation in data analysis, and pandas expresses it the same way.

---

## 10. Vectorisation versus Loops: Measuring the Speed

The performance claim in Section 2 can be measured directly. The program below computes the sum of the squares of the numbers 0 to 999,999 in three ways and times each with `time.perf_counter()`.

![Why NumPy is faster. A list stores references to separate Python objects scattered across memory, and Python checks the type of each one. A NumPy array stores the numbers side by side in one block with one dtype, int64, and loops over them in compiled C. Sample times for the sum of squares of one million numbers: for loop 89.41 ms, list comprehension 70.58 ms, NumPy 2.56 ms.](images/contiguous-memory.svg)

```python
import time

size = 1_000_000
numbers_list = list(range(size))
numbers_array = np.arange(size)

start = time.perf_counter()
total_loop = 0
for number in numbers_list:
    total_loop += number * number
loop_time = time.perf_counter() - start

start = time.perf_counter()
total_comp = sum([number * number for number in numbers_list])
comp_time = time.perf_counter() - start

start = time.perf_counter()
total_numpy = int((numbers_array * numbers_array).sum())
numpy_time = time.perf_counter() - start

print(f"Same result: {total_loop == total_comp == total_numpy}")
print(f"for loop           : {loop_time * 1000:7.2f} ms")
print(f"list comprehension : {comp_time * 1000:7.2f} ms")
print(f"NumPy vectorised   : {numpy_time * 1000:7.2f} ms")
print(f"NumPy is about {loop_time / numpy_time:.0f} times faster than the loop")
```

Sample output (values will differ on your computer):

```
Same result: True
for loop           :   89.41 ms
list comprehension :   70.58 ms
NumPy vectorised   :    2.56 ms
NumPy is about 35 times faster than the loop
```

All three produce the same total, and the vectorised version is an order of magnitude faster. Timings vary between runs and machines, but the ratio stays similar. `int()` converts NumPy's result to a plain Python integer so the three totals can be compared.

### Why NumPy is faster

1. **One dtype.** In a list, every element is a separate Python object, and the interpreter checks its type at every operation. In an array, all elements share one dtype, so the type is resolved once for the whole operation.
2. **Contiguous memory.** NumPy stores the numbers in **contiguous memory**: side by side in one block. A list stores references to objects scattered across memory. The processor reads a contiguous block far more efficiently, because it loads neighbouring values into its cache together.
3. **Compiled loops.** The iteration still happens, but in NumPy's compiled C code rather than in the Python interpreter.

Guideline for the rest of the course: before writing a `for` loop over an array, look for a vectorised expression.

---

## 11. Combined Example: Delivery Time Report

A food delivery company records the delivery time (minutes) and distance (km) for twelve orders. A time of `-1` means tracking failed for that order. The program cleans the data and produces a summary report using only array operations, with no loops.

![Three parallel arrays, order_ids, minutes and distance_km, where each position is one order. The mask valid = minutes > 0 is False only for order 106, whose time is -1. Applying the same mask to all three arrays removes position 5 from each, so the arrays stay aligned and 11 of 12 orders are kept.](images/parallel-mask.svg)

```python
order_ids = np.arange(101, 113)
minutes = np.array([24, 41, 18, 33, 27, -1, 52, 22, 29, 36, 19, 31])
distance_km = np.array([3.2, 6.8, 2.1, 4.0, 3.9, 2.5, 7.4, 2.8, 4.4, 5.1, 1.9, 3.6])

# 1. Keep only valid records (the same mask is applied to all three arrays)
valid = minutes > 0
order_ids = order_ids[valid]
minutes = minutes[valid]
distance_km = distance_km[valid]

# 2. Vectorised calculations
speed_kmh = np.round(distance_km / (minutes / 60), 1)
late = minutes > 30
fastest = speed_kmh.argmax()

# 3. Report
print(f"Valid orders     : {minutes.size} of 12")
print(f"Average time     : {minutes.mean():.1f} min")
print(f"Late orders      : {late.sum()} ({late.mean():.0%})")
print(f"Late order IDs   : {order_ids[late]}")
print(f"Fastest delivery : order {order_ids[fastest]} at {speed_kmh[fastest]} km/h")
print(f"Speeds (km/h)    : {speed_kmh}")
```

Output:

```
Valid orders     : 11 of 12
Average time     : 30.2 min
Late orders      : 5 (45%)
Late order IDs   : [102 104 107 110 112]
Fastest delivery : order 102 at 10.0 km/h
Speeds (km/h)    : [ 8.  10.   7.   7.3  8.7  8.5  7.6  9.1  8.5  6.   7. ]
```

How it works:

1. `np.arange(101, 113)` creates the order IDs 101 to 112.
2. The three arrays are **parallel**: position 5 in each refers to the same order. Applying the one mask `valid` to all three keeps them aligned after filtering.
3. `distance_km / (minutes / 60)` converts minutes to hours and divides, giving the speed of every order.
4. `late` is a mask. Its `sum()` counts late orders, its `mean()` gives the late fraction, and `order_ids[late]` lists them.
5. `argmax()` gives the position of the fastest order, which then indexes both `order_ids` and `speed_kmh`.

Filtering parallel arrays with a shared mask works, but forgetting to filter one array leaves it misaligned with the others. pandas (Day 20) avoids this by keeping the columns together in one table.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `import numpy as np` | `ModuleNotFoundError: No module named 'numpy'` | the virtual environment is not active, or NumPy is not installed in it | activate `.venv`, then `pip install numpy==2.5.5` |
| `np.array([1, 2, 3]) + np.array([1, 2])` | `ValueError: operands could not be broadcast together with shapes (3,) (2,)` | the arrays have incompatible shapes | make the shapes match; Day 19 explains the rules |
| `steps[7]` on a 7-element array | `IndexError: index 7 is out of bounds for axis 0 with size 7` | the last valid index is `size - 1` | use `steps[6]` or `steps[-1]` |
| `marks[1, 2, 0]` on a 2-D array | `IndexError: too many indices for array: array is 2-dimensional, but 3 were indexed` | more indices than dimensions | check `marks.ndim`; give one index per axis |
| `np.zeros(3, 4)` | `TypeError: Cannot interpret '4' as a data type` | the second positional argument is the dtype | pass the shape as one tuple: `np.zeros((3, 4))` |
| `np.array([[1, 2, 3], [4, 5]])` | `ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 1 dimensions. The detected shape was (2,) + inhomogeneous part.` | the inner lists have different lengths | make every row the same length |
| `a[(a > 1) and (a < 5)]` | `ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()` | `and` needs one Boolean, not an array | `a[(a > 1) & (a < 5)]` |
| `a[a > 1 & a < 5]` | the same `ValueError` | `&` is evaluated before `>` and `<` | add parentheses around each condition |
| `np.array(["4", "5"]).mean()` | `TypeError: the resolved dtypes are not compatible with add.reduce. Resolved (dtype('<U1'), dtype('<U1'), dtype('<U2'))` | the elements are strings | convert first: `.astype(float).mean()` |
| `np.array([200], dtype=np.int8)` | `OverflowError: Python integer 200 out of bounds for int8` | `int8` holds only -128 to 127 | use a larger dtype such as `int64` |
| `part = arr[1:3]` then `part[0] = 0` | no error, but `arr` also changes | a slice is a view of the original | `part = arr[1:3].copy()` |
| `amounts.astype(int)` on `[99.9]` | no error, but the result is `99` | `astype(int)` truncates | `np.round(amounts).astype(int)` |

---

## Summary

```python
import numpy as np                    # standard import with alias

values = np.array([1, 2, 3])          # 1-D array from a list
table = np.array([[1, 2], [3, 4]])    # 2-D array from a list of lists
table.ndim  table.shape  table.size  table.dtype   # attributes
values.astype(float)                  # new array with another dtype
np.zeros(5)  np.ones((2, 3))          # creation functions (shape as a tuple)
np.full((2, 2), 7)  np.eye(3)
np.arange(0, 10, 2)                   # like range(); stop excluded
np.linspace(0, 1, 5)                  # 5 evenly spaced values; stop included
np.zeros_like(table)                  # same shape and dtype as table

values * 2   values + other   values * other   # element-wise arithmetic
values > 2                            # element-wise comparison -> bool array
np.sqrt(values)  np.exp(values)  np.log(values)  # universal functions
np.round(values, 2)  np.abs(values)
values.sum()  values.mean()  values.min()  values.max()   # aggregation
values.argmin()  values.argmax()  values.std()

values[0]  values[-1]  values[1:3]  values[::-1]   # 1-D indexing (slices are views)
values[[0, 2]]                        # fancy indexing (copy)
table[row, column]  table[1]  table[:, 0]  table[0:2, 1:]   # 2-D indexing
part = values[1:3].copy()             # independent copy

values[values > 2]                    # boolean mask
values[(values > 1) & (values < 5)]   # combine with & | ~ and parentheses
values[values < 0] = 0                # replace values through a mask
np.where(values > 2, "high", "low")   # array version of if/else
(values > 0).all()  (values > 0).any()
table[table[:, 0] >= 75]              # rows where column 0 meets a condition
```

---

## Self-Check

Answer each question before you open the answers.

**1.** What is printed?

```python
grid = np.array([[1, 2, 3], [4, 5, 6]])
print(grid.shape, grid.size, grid.ndim)
```

**2.** What does `np.array([2, 4, 6]) * 3` produce, and what does `[2, 4, 6] * 3` produce?

**3.** After this code runs, what is `prices`?

```python
prices = np.array([10, 20, 30, 40])
middle = prices[1:3]
middle[0] = 99
```

**4.** Write one expression that selects the elements of `scores` that are at least 40 and below 90.

**5.** Why is a vectorised NumPy operation faster than a Python `for` loop over a list?

<details>
<summary>Answers</summary>

1. `(2, 3) 6 2`. Two rows and three columns, six elements, two dimensions.
2. The array expression gives `[ 6 12 18]`, each element multiplied by 3. The list expression gives `[2, 4, 6, 2, 4, 6, 2, 4, 6]`, the list repeated three times.
3. `[10 99 30 40]`. `middle` is a view of `prices`, so changing `middle[0]` changes `prices[1]`.
4. `scores[(scores >= 40) & (scores < 90)]`. Each condition needs its own parentheses, and `&` replaces `and`.
5. The array stores numbers of one dtype side by side in memory, and the iteration runs in compiled C code. A loop over a list runs in the Python interpreter, which checks the type of every element at every step.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
