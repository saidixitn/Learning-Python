# Day 19: Practice

## Instructions

- Activate your virtual environment before you start. Every script begins with `import numpy as np`.
- Type the code yourself instead of copying and pasting it.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 19 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- No `for` loops over array elements. Use the `axis` argument, broadcasting and `@` instead.

---

## Level 1: Fundamentals

### Exercise 1: Delivery agents

Four delivery agents (rows) recorded their deliveries over six days (columns):

```python
deliveries = np.array([
    [12, 15, 11, 18, 20, 9],
    [8, 10, 14, 12, 9, 16],
    [20, 18, 22, 19, 25, 21],
    [5, 7, 6, 9, 8, 10],
])
```

Print, with the labels shown:

1. the total per agent
2. the average per day, rounded to one decimal place
3. the index of each agent's best day
4. the index of the agent with the highest total
5. a running total for agent 0

Expected output:

```
Total per agent  : [ 85  69 125  45]
Average per day  : [11.2 12.5 13.2 14.5 15.5 14. ]
Best day (index) : [4 5 4 5]
Top agent        : 2
Agent 0 running  : [12 27 38 56 76 85]
```

<details><summary>Hint 1</summary>

"Per agent" means one result per row, so the days axis must disappear. "Per day" means one result per column.
</details>

<details><summary>Hint 2</summary>

`argmax(axis=...)` gives one index per row or column. The top agent comes from the totals you already computed. A running total is a cumulative sum.
</details>

---

### Exercise 2: Reshaping

Start with `readings = np.arange(1, 25)`. Print, in this order:

1. `readings` reshaped into a `(4, 6)` table
2. the sum of each row of that table
3. the shape of `readings` reshaped to 8 columns, with the number of rows worked out by NumPy
4. the shape of the transposed table
5. the shape of `readings` reshaped to 3-D: `(2, 3, 4)`
6. the first eight elements of the transposed table after flattening it

Expected output:

```
[[ 1  2  3  4  5  6]
 [ 7  8  9 10 11 12]
 [13 14 15 16 17 18]
 [19 20 21 22 23 24]]
[ 21  57  93 129]
(3, 8)
(6, 4)
(2, 3, 4)
[ 1  7 13 19  2  8 14 20]
```

<details><summary>Hint 1</summary>

`-1` in a shape means "calculate this dimension". The product of all dimensions in a reshape must be 24.
</details>

<details><summary>Hint 2</summary>

The last line comes from `.T`, then `ravel()`, then a slice. Flattening the transposed table reads it column by column of the original table.
</details>

---

### Exercise 3: Seeded dice

Create a generator with the seed `10`. Using that one generator, in this order:

1. Roll two dice five times as a `(5, 2)` array, and print it.
2. Print the sum of each roll.
3. Print how many rolls were doubles (both dice equal).
4. Flip a coin 10,000 times (0 for tails, 1 for heads) and print the share of heads to three decimal places.

Expected output:

```
[[5 6]
 [2 2]
 [5 5]
 [4 1]
 [5 4]]
[11  4 10  5  9]
Doubles: 2
Share of heads: 0.498
```

Your numbers match only if you use seed `10` and call the generator in this order: dice first, then coins.

<details><summary>Hint 1</summary>

`rng.integers(low, high, size=...)` excludes `high`. A die needs values 1 to 6; a coin needs 0 and 1. `size` can be a tuple.
</details>

<details><summary>Hint 2</summary>

A double means column 0 equals column 1. Compare the two columns to get a mask, then count it. The mean of an array of 0s and 1s is the share of 1s.
</details>

---

## Level 2: Application

### Exercise 4: Percentages with bonus marks

Five students took three tests marked out of 80, 40 and 20:

```python
marks = np.array([
    [64, 30, 15],
    [72, 38, 19],
    [50, 22, 11],
    [78, 35, 17],
    [40, 18, 9],
])
```

1. Convert all marks to percentages with one expression.
2. Add bonus percentage points of 2, 5 and 0 to the three tests, and make sure no result is above 100.
3. Print each student's average final percentage, rounded to one decimal place.

Expected output:

```
[[80.  75.  75. ]
 [90.  95.  95. ]
 [62.5 55.  55. ]
 [97.5 87.5 85. ]
 [50.  45.  45. ]]
[[ 82.   80.   75. ]
 [ 92.  100.   95. ]
 [ 64.5  60.   55. ]
 [ 99.5  92.5  85. ]
 [ 52.   50.   45. ]]
[79.  95.7 59.8 92.3 49. ]
```

<details><summary>Hint 1</summary>

Put the maximum marks and the bonuses in two arrays of shape `(3,)`. Both broadcast across the five rows.
</details>

<details><summary>Hint 2</summary>

`np.clip()` limits values to a range. Student 1's second test would be 95 + 5 = 100, and student 3's first test would be 97.5 + 2 = 99.5, so check those two values.
</details>

---

### Exercise 5: Standardising car data

Each row is a car: engine size (cc), mileage (km per litre) and price (Rs. lakh).

```python
cars = np.array([
    [1200, 18.5, 7.2],
    [1500, 16.0, 10.5],
    [998, 21.0, 5.8],
    [1997, 13.5, 18.9],
    [1197, 19.2, 6.9],
    [2500, 11.0, 32.0],
])
```

1. Print the mean of each column, rounded to two decimal places.
2. Standardise every column (z-scores) and print the result rounded to two decimal places.
3. Print the rounded mean and standard deviation of each standardised column to confirm the scaling.
4. Print the index of the car whose price is furthest from the average price.

Expected output:

```
[1565.33   16.53   13.55]
[[-0.7   0.57 -0.68]
 [-0.12 -0.16 -0.33]
 [-1.08  1.3  -0.83]
 [ 0.82 -0.88  0.57]
 [-0.7   0.78 -0.71]
 [ 1.78 -1.61  1.98]]
[ 0. -0.  0.]
[1. 1. 1.]
5
```

The `-0.` comes from a tiny rounding error. Read it as zero.

<details><summary>Hint 1</summary>

The column means and standard deviations both have shape `(3,)`, and both broadcast against `(6, 3)`.
</details>

<details><summary>Hint 2</summary>

"Furthest from the average" means the largest absolute z-score in the price column. `np.abs()` removes the sign.
</details>

---

### Exercise 6: Cheapest shop

Three customers (rows) want four items (columns: rice, oil, dal, milk). Three shops have different prices (rows: items, columns: shops A, B, C):

```python
baskets = np.array([
    [2, 1, 0, 3],
    [0, 4, 2, 1],
    [5, 0, 1, 0],
])
shop_prices = np.array([
    [55.0, 52.0, 58.0],
    [120.0, 125.0, 117.0],
    [40.0, 38.0, 45.0],
    [30.0, 32.0, 28.0],
])
```

Print:

1. the bill of every customer at every shop
2. the index of the cheapest shop for each customer
3. each customer's lowest bill
4. the total each shop would earn if all three customers bought there

Expected output:

```
[[320. 325. 317.]
 [590. 608. 586.]
 [315. 298. 335.]]
[2 2 1]
[317. 586. 298.]
[1225. 1231. 1238.]
```

<details><summary>Hint 1</summary>

The bill matrix needs one matrix multiplication. Check the shape rule first: `(3, 4) @ (4, 3)`.
</details>

<details><summary>Hint 2</summary>

Customers are rows and shops are columns in the bill matrix. "For each customer" aggregates along axis 1; "each shop" aggregates along axis 0.
</details>

---

## Level 3: Challenge

### Exercise 7: Your first prediction model

A simple model predicts flat prices (Rs. lakh) as `0.05 * area + 4 * bedrooms + 10`. The data is stored in separate arrays:

```python
area = np.array([650, 800, 1100, 1400, 1800])
bedrooms = np.array([1, 2, 2, 3, 4])
actual = np.array([46.0, 58.0, 71.0, 92.0, 115.0])
```

1. Build a feature matrix `X` of shape `(5, 3)`: the area column, the bedrooms column, and a column of integer ones.
2. Put the three numbers of the formula in a weights array `w` and compute all predictions with one matrix multiplication.
3. Print the errors (prediction minus actual) and the mean absolute error.

Expected output:

```
(5, 3)
[[ 650    1    1]
 [ 800    2    1]
 [1100    2    1]
 [1400    3    1]
 [1800    4    1]]
Predicted : [ 46.5  58.   73.   92.  116. ]
Actual    : [ 46.  58.  71.  92. 115.]
Errors    : [0.5 0.  2.  0.  1. ]
Mean absolute error: 0.70 lakh
```

The column of ones lets the constant `10`, the model's bias, take part in the matrix multiplication. On Day 25, scikit-learn learns the weights from data; this exercise shows how a model uses them to make predictions.

<details><summary>Hint 1</summary>

`np.column_stack()` takes a list of 1-D arrays and makes each one a column. `np.ones(5, dtype=int)` creates the ones.
</details>

<details><summary>Hint 2</summary>

`(5, 3) @ (3,)` gives `(5,)`. The order of the weights must match the order of the columns. The mean absolute error is the mean of the absolute errors.
</details>

---

### Exercise 8: Checkerboard image

Without loops, create an 8 x 8 grayscale image of dtype `uint8`. The pixels alternate between 0 (black) and 255 (white), with black in the top-left corner. Print:

1. the image
2. its shape, dtype and number of white pixels, on one line
3. the first row of its inverted version

Then create a 16 x 16 checkerboard whose squares are 4 x 4 pixels. Print:

4. its shape and the share of white pixels, on one line
5. every fourth row and column (one pixel from each square)

Expected output:

```
[[  0 255   0 255   0 255   0 255]
 [255   0 255   0 255   0 255   0]
 [  0 255   0 255   0 255   0 255]
 [255   0 255   0 255   0 255   0]
 [  0 255   0 255   0 255   0 255]
 [255   0 255   0 255   0 255   0]
 [  0 255   0 255   0 255   0 255]
 [255   0 255   0 255   0 255   0]]
(8, 8) uint8 32
[255   0 255   0 255   0 255   0]
(16, 16) 0.5
[[  0 255   0 255]
 [255   0 255   0]
 [  0 255   0 255]
 [255   0 255   0]]
```

<details><summary>Hint 1</summary>

A pixel is white when `row + column` is odd. Create a column of row numbers with shape `(8, 1)` and a row of column numbers with shape `(8,)`; adding them broadcasts to `(8, 8)`.
</details>

<details><summary>Hint 2</summary>

`% 2` gives 0 or 1; multiplying by 255 gives 0 or 255. Convert to `uint8` at the end. For 4 x 4 squares, floor-divide the row and column numbers by 4 before adding them.
</details>

---

## Project: Image Filter Lab

Create `my-code/image_filters.py`, a module of image filters. Each filter is a function that takes an array and returns a new array without modifying its input, the convention that image libraries follow.

**Requirements**

- [ ] `make_scene()` returns the 120 x 160 colour scene from lesson section 9 (sky, ground and sun), dtype `uint8`
- [ ] `to_grayscale(image)` returns a 2-D `uint8` array using the weights 0.299, 0.587 and 0.114, rounded before conversion
- [ ] `invert(image)` returns the negative image
- [ ] `adjust_brightness(image, amount)` adds `amount` (positive or negative) without overflow; results stay from 0 to 255
- [ ] `crop(image, top, left, height, width)` returns the given rectangle
- [ ] `flip_horizontal(image)` mirrors the image left to right
- [ ] `threshold(gray, level)` returns a `uint8` image that is 255 where `gray >= level` and 0 elsewhere
- [ ] `describe(name, array)` prints the name, shape, dtype, minimum, maximum and mean
- [ ] No loops over pixels; each filter body is one or two lines
- [ ] Each function has a docstring and type hints (Day 16)

**Sample run**

The main part of the script calls `describe()` on eight images: the original scene, the grayscale version, the inverted version, `adjust_brightness(scene, 60)`, `adjust_brightness(scene, -60)`, `crop(scene, 10, 90, 50, 60)`, the flipped version and `threshold(gray, 180)`. Your spacing may differ, but the numbers must match.

```
IMAGE FILTER LAB
========================================================================
original     shape=(120, 160, 3)  dtype=uint8  min= 40 max=255 mean= 151.5
grayscale    shape=(120, 160)     dtype=uint8  min=107 max=209 mean= 149.8
inverted     shape=(120, 160, 3)  dtype=uint8  min=  0 max=215 mean= 103.5
brighter     shape=(120, 160, 3)  dtype=uint8  min=100 max=255 mean= 201.5
darker       shape=(120, 160, 3)  dtype=uint8  min=  0 max=195 mean=  91.8
cropped      shape=(50, 60, 3)    dtype=uint8  min= 40 max=255 mean= 165.5
flipped      shape=(120, 160, 3)  dtype=uint8  min= 40 max=255 mean= 151.5
threshold    shape=(120, 160)     dtype=uint8  min=  0 max=255 mean=  68.9
========================================================================
Flip check: True
White pixels after threshold: 5189
```

"Flip check" confirms that flipping twice returns the original image. Use `np.array_equal(a, b)`, which returns `True` when two arrays have the same shape and the same elements. "White pixels after threshold" counts the 255 values in the threshold image.

**Extensions**

1. Save a figure of your filters with Matplotlib, as in the optional part of lesson section 9.
2. Add `add_border(image, size, colour)`, which returns a larger image with a coloured frame. Create a new array of the larger size filled with the colour, then assign the original image into its centre with slicing.
3. Add `blur(gray)`, which replaces each pixel with the mean of itself and its four neighbours. Use shifted slices of the image instead of loops, and ignore the outermost pixels.
4. Write `pytest` tests (Day 16) that check the shape and dtype returned by every filter, and that `invert(invert(image))` equals the original.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Image filter lab project completed
- [ ] Self-check score of 4/5 or higher
- [ ] You can state the broadcasting rule and the `@` shape rule without looking at the notes
- [ ] Code committed and pushed to GitHub

Next: [Day 20: pandas, Part 1](../day-20-pandas-part-1/lesson.md)
