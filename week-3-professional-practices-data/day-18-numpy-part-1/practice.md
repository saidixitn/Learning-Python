# Day 18: Practice

## Instructions

- Activate your virtual environment before you start (see Section 1 of the lesson). Every script begins with `import numpy as np`.
- Type the code yourself rather than copying it; writing it out is how the syntax becomes familiar.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 18 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one from the repository folder, for example `python my-code/ex1.py`.
- Do not use a `for` loop unless the exercise asks for one. The aim today is to express every calculation as an operation on whole arrays.

---

## Level 1: Fundamentals

### Exercise 1: Array inspector

A weather office stores quarterly rainfall (mm) for three cities, one row per city:

```python
rainfall = np.array([
    [12.5, 30.1, 210.4, 45.0],
    [8.0, 22.3, 180.9, 60.2],
    [15.2, 41.0, 250.7, 38.5],
])
```

Print the array's number of dimensions, shape, size, dtype and memory use in bytes, in the format below.

Expected output:

```
Dimensions: 2
Shape     : (3, 4)
Size      : 12
dtype     : float64
Memory    : 96 bytes
```

<details><summary>Hint</summary>

Each value is an attribute of the array: `ndim`, `shape`, `size`, `dtype` and `nbytes`. Attributes are accessed without parentheses, because they are values, not methods.
</details>

---

### Exercise 2: Creation functions

Using creation functions only (do not type any lists), create and print these four arrays:

1. The even numbers from 0 to 20, including 20
2. Six evenly spaced values from 10 to 35, including both ends
3. A 3 x 3 array in which every element is `-1`
4. A 2 x 5 array of integer zeros

Expected output:

```
[ 0  2  4  6  8 10 12 14 16 18 20]
[10. 15. 20. 25. 30. 35.]
[[-1 -1 -1]
 [-1 -1 -1]
 [-1 -1 -1]]
[[0 0 0 0 0]
 [0 0 0 0 0]]
```

<details><summary>Hint 1</summary>

`np.arange()` excludes its stop value, so the stop must be one step past 20. `np.linspace()` takes the number of values as its third argument.
</details>

<details><summary>Hint 2</summary>

`np.zeros()` creates floats by default. Pass `dtype=int` to get integers. A two-dimensional shape is passed as one tuple.
</details>

---

### Exercise 3: Bill with GST

An online order contains five products:

```python
prices = np.array([499, 1299, 89, 2499, 349])
quantities = np.array([2, 1, 10, 1, 3])
```

Calculate the line total of each product (price times quantity), the subtotal, 18 percent GST (tax) on the subtotal, and the grand total.

Expected output:

```
Line totals : [ 998 1299  890 2499 1047]
Subtotal    : Rs. 6733
GST (18%)   : Rs. 1211.94
Grand total : Rs. 7944.94
```

<details><summary>Hint</summary>

Multiplying two arrays of the same shape multiplies matching elements. An aggregation method turns the line totals into one number. Use the `:.2f` format for money.
</details>

---

## Level 2: Application

### Exercise 4: Marks table

Five students (rows) have marks in English, Maths, Science and Computer Science (columns, in that order):

```python
marks = np.array([
    [72, 88, 91, 95],
    [65, 54, 70, 82],
    [90, 95, 89, 99],
    [48, 61, 55, 70],
    [83, 77, 80, 88],
])
```

Print, one per line:

1. All marks of the third student
2. Every student's Maths marks
3. The English and Maths marks of the last two students
4. The Computer Science mark of the fourth student
5. The row index of the student with the highest Maths mark

Expected output:

```
[90 95 89 99]
[88 54 95 61 77]
[[48 61]
 [83 77]]
70
2
```

<details><summary>Hint 1</summary>

The third student is row index 2. "Every student's Maths marks" means all rows, column 1.
</details>

<details><summary>Hint 2</summary>

For the last two students, use a negative start in the row slice. For the highest mark, select the Maths column first, then call the method that returns a position instead of a value.
</details>

---

### Exercise 5: Transaction review

A payments app records ten transactions:

```python
amounts = np.array([120, 4500, 15000, 89, 2300, 52000, 760, 11000, 300, 9800])
```

Print:

- the number, amounts and total of transactions above Rs. 10,000
- the transactions from Rs. 1,000 to Rs. 10,000 (both included)
- a label for every transaction: `HIGH` above Rs. 10,000, otherwise `ok`
- the share of transactions under Rs. 500

Expected output:

```
Large transactions : 3
Large amounts      : [15000 52000 11000]
Large total        : Rs. 78000
Between 1000-10000 : [4500 2300 9800]
Labels             : ['ok' 'ok' 'HIGH' 'ok' 'ok' 'HIGH' 'ok' 'HIGH' 'ok' 'ok']
Share under 500    : 30%
```

<details><summary>Hint 1</summary>

Create one mask for "above 10000" and reuse it. Its `sum()` counts the `True` values.
</details>

<details><summary>Hint 2</summary>

The middle range needs two conditions joined with `&`, each in parentheses. The labels come from `np.where()`. The `:.0%` format shows a fraction as a percentage.
</details>

---

### Exercise 6: Cleaning humidity readings

A humidity sensor (percent) records `-1` when it fails, and sometimes reports impossible values above 100:

```python
humidity = np.array([45, 52, -1, 48, 130, 50, 47, -1, 55, 49])
```

A valid reading is between 0 and 100 inclusive. Count the invalid readings, work out the mean of the valid readings, and replace every invalid reading with that mean, rounded to the nearest whole number.

Expected output:

```
Invalid readings: 3
Mean of valid   : 49.43
Cleaned         : [45 52 49 48 49 50 47 49 55 49]
```

<details><summary>Hint 1</summary>

Build one mask called `valid` with two conditions. The invalid readings are `~valid`.
</details>

<details><summary>Hint 2</summary>

Select the valid readings with the mask before calling `mean()`. To replace values, assign to `humidity[~valid]`. Python's built-in `round()` gives the nearest whole number.
</details>

---

## Level 3: Challenge

### Exercise 7: The sale that changed the price list

This program is meant to show sale prices (10 percent off the items at positions 1 to 3) without changing the original price list. It has **two** bugs.

```python
import numpy as np

original = np.array([250, 405, 155, 600, 350])
sale_items = original[1:4]
sale_items[:] = sale_items * 0.9

print("Sale prices    :", sale_items)
print("Original prices:", original)
```

Current (wrong) output:

```
Sale prices    : [364 139 540]
Original prices: [250 364 139 540 350]
```

Expected output after your fix:

```
Sale prices    : [364.5 139.5 540. ]
Original prices: [250 405 155 600 350]
```

Change only the line that creates `sale_items`.

<details><summary>Hint 1</summary>

First bug: the original array changed. What does slicing an array return, and how does that differ from slicing a list?
</details>

<details><summary>Hint 2</summary>

Second bug: `364.5` became `364`. Check the dtype of `original`. Assigning floats into an integer array truncates them. One method both creates an independent array and changes the dtype.
</details>

---

### Exercise 8: Loop versus vectorised BMI

Body mass index (BMI) is weight in kg divided by the square of height in metres. Create data for one million people:

```python
people = 1_000_000
heights = np.linspace(1.50, 1.90, people)
weights = np.linspace(40, 100, people)
```

1. Compute every BMI with a `for` loop over plain lists (convert the arrays with `heights.tolist()` and `weights.tolist()`), appending to a result list.
2. Compute every BMI with one vectorised expression.
3. Time both with `time.perf_counter()`.
4. Print the first and last BMI, the number of people with a BMI of 25 or above, whether both methods agree, and the timings.

Expected output (the three timing lines will differ on your computer):

```
First BMI       : 17.78
Last BMI        : 27.70
BMI 25 or above : 412278
Results match   : True
Loop time       : 267.7 ms
Vectorised time : 5.1 ms
Speed-up        : 52x
```

<details><summary>Hint 1</summary>

The vectorised version is a single expression using `/` and `**`. Count with a mask and `sum()`.
</details>

<details><summary>Hint 2</summary>

Floats computed by two different methods can differ in the last digit, so do not compare them with `==`. `np.allclose(first, second)` returns `True` when two sequences are equal within a tiny tolerance. It accepts a list and an array.
</details>

---

## Project: Air Quality Statistics

Create `my-code/air_quality.py`. It analyses one day of hourly air quality index (AQI) readings for a city, the kind of summary a monitoring dashboard produces. A reading of `-1` means the monitor was offline. Use these readings (hour 0 to hour 23):

```python
readings = np.array([62, 58, 55, 51, 49, 53, 71, 98, 135, 160, 148, 122,
                     110, -1, 95, 102, 128, 171, 185, 176, 150, -1, 92, 75])
```

**Requirements**

- [ ] Create an array of hours 0 to 23 with `np.arange()`, one per reading
- [ ] Find the missing readings with a mask and report how many there are and at which hours
- [ ] Create a cleaned copy of the data. Replace each missing reading with the mean of the valid readings, rounded to the nearest whole number. The original `readings` array must stay unchanged
- [ ] Using the cleaned copy, report the average, lowest and highest AQI, and the hour at which the lowest and highest occurred
- [ ] Using the cleaned copy, count the hours in each category with masks: Good (0 to 50), Satisfactory (51 to 100), Moderate (101 to 200)
- [ ] List the alert hours (AQI above 150) and the share of the day spent on alert
- [ ] No `for` loops over the readings

**Sample run**

```
AIR QUALITY REPORT (24 hours)
==================================
Missing readings : 2 at hours [13 21]
Filled with mean : 107
Average AQI      : 106.7
Lowest AQI       : 49 at hour 4
Highest AQI      : 185 at hour 18
----------------------------------
Hours per category
Good (0-50)           :  1
Satisfactory (51-100) : 10
Moderate (101-200)    : 13
----------------------------------
Alert hours (AQI > 150): [ 9 17 18 19]
Share of day on alert  : 17%
```

**Extensions**

1. Create an array of category labels for all 24 hours with nested `np.where()` calls, and print the labels for the alert hours.
2. Find the largest rise in AQI from one hour to the next. Hint: subtract a slice of the cleaned array from another slice of the same array that is shifted by one position.
3. Print a text bar chart with one line per hour, one `#` per 10 AQI points. A loop is acceptable here, because it produces output rather than performing calculation.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Air quality project completed
- [ ] Self-check score of 4/5 or higher
- [ ] You can explain the difference between a view and a copy without referring to the notes
- [ ] Code committed and pushed to GitHub

Next: [Day 19: NumPy, Part 2](../day-19-numpy-part-2/lesson.md)
