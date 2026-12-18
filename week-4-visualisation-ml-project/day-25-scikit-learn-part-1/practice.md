# Day 25: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before opening a hint.
- Only hints are given, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 25 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run it with `python ex1.py` while your virtual environment is active.
- Load the dataset with the lesson's path: `Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"`.
- Use exactly the `test_size` and `random_state` values given, so your numbers match the expected output.

---

## Level 1: Fundamentals

### Exercise 1: Inspect the dataset

Load `house_prices.csv`. Print the number of rows and columns, the list of column names, the average price and the highest price, in the format below.

Expected output:

```
Rows: 500, columns: 9
Columns: ['city', 'locality_type', 'area_sqft', 'bedrooms', 'bathrooms', 'age_years', 'parking', 'furnishing', 'price_lakh']
Average price: 105.8 lakh
Highest price: 443.7 lakh
```

<details><summary>Hint 1</summary>

`houses.shape` is a tuple of two numbers. Unpack it, or use `[0]` and `[1]`.
</details>

<details><summary>Hint 2</summary>

`houses.columns` is an Index object. Its `tolist()` method returns a plain list. Use the `.1f` format specifier for the prices.
</details>

---

### Exercise 2: Feature matrix and target vector

Create `X` with the features `area_sqft` and `age_years`, and `y` with the target `price_lakh`. Print the shape and the number of dimensions of each.

Expected output:

```
X shape: (500, 2) dimensions: 2
y shape: (500,) dimensions: 1
```

<details><summary>Hint</summary>

Both DataFrames and Series have the attributes `shape` and `ndim`. Remember which kind of brackets gives a two-dimensional result.
</details>

---

### Exercise 3: A different split

Use the five numeric features from the lesson. Split with `test_size=0.25` and `random_state=7`. Print the number of training rows, the number of test rows and the first three row labels of the test features.

Run the script twice. The labels must be the same both times.

Expected output:

```
Training rows: 375
Test rows: 125
First 3 test labels: [308, 13, 414]
```

<details><summary>Hint</summary>

`train_test_split()` returns four objects in a fixed order: training features, test features, training target, test target. The row labels are in the `index` attribute of the test features.
</details>

---

## Level 2: Application

### Exercise 4: One city only

In the lesson, area alone gave a test R2 of 0.232, partly because prices differ so much between cities. To test this explanation, keep only the rows where `city` is `"Pune"`, split them with `test_size=0.2` and `random_state=42`, and train a `LinearRegression` on `area_sqft` alone. Print the number of Pune rows, the slope, the intercept and the test R2.

Expected output:

```
Pune rows: 97
Slope    : 0.0690 lakh per sq ft
Intercept: 0.17 lakh
Test R2  : 0.309
```

R2 is higher within one city, but still low. Add a comment to your script naming two other columns that could explain the remaining variation.

<details><summary>Hint 1</summary>

Filter rows with a Boolean mask (Day 20): `houses[houses["city"] == "Pune"]`.
</details>

<details><summary>Hint 2</summary>

The slope is `model.coef_[0]` and the intercept is `model.intercept_`. R2 is `model.score(X_test, y_test)`.
</details>

---

### Exercise 5: Beat the baseline

Train a `LinearRegression` on the five numeric features, with `test_size=0.25` and `random_state=7`. Print the model's test MAE, the baseline MAE (always predicting the average training price) and the improvement as a percentage of the baseline MAE.

Expected output:

```
Model MAE   : 40.0 lakh
Baseline MAE: 47.7 lakh
Improvement : 16.0%
```

<details><summary>Hint 1</summary>

MAE is the mean of the absolute errors: `np.abs(y_test - predictions).mean()`.
</details>

<details><summary>Hint 2</summary>

Improvement = (baseline MAE - model MAE) / baseline MAE * 100.
</details>

---

### Exercise 6: Two petal measurements

Train a `LogisticRegression` on the iris dataset using only the two columns `petal length (cm)` and `petal width (cm)`. Split with `test_size=0.25`, `random_state=42`, and `stratify` set to the target. Print the accuracy, the number of correct predictions, and the predicted species name for a flower with petal length 4.5 cm and petal width 1.5 cm.

Expected output:

```
Accuracy: 0.947
Correct: 36 of 38
Prediction for petal 4.5 x 1.5 cm: versicolor
```

Two measurements give the same accuracy as all four. A small set of informative features often performs as well as a large one.

<details><summary>Hint 1</summary>

Select the two columns from `iris.data` with double brackets. The new flower must be a DataFrame with the same two column names.
</details>

<details><summary>Hint 2</summary>

`predict()` returns an array of class numbers. Use the first number as an index into `iris.target_names`.
</details>

---

## Level 3: Challenge

### Exercise 7: How much does the split matter?

Train the five-feature linear regression five times, with `random_state` 0, 1, 2, 3 and 4 in `train_test_split()` (`test_size=0.2`). Print the test R2 of each run, then the highest minus the lowest.

Expected output:

```
random_state=0: test R2 0.275
random_state=1: test R2 0.224
random_state=2: test R2 0.129
random_state=3: test R2 0.258
random_state=4: test R2 0.295
Spread (max - min): 0.166
```

The same model scores anywhere from 0.129 to 0.295, depending only on which 100 houses are in the test set. A single test score is therefore an estimate, not an exact value. Day 26 introduces cross-validation, which addresses this by averaging the score over several splits.

<details><summary>Hint 1</summary>

Use a `for` loop over `range(5)` and collect the scores in a list.
</details>

<details><summary>Hint 2</summary>

The built-in functions `max()` and `min()` work on a list of floats.
</details>

---

### Exercise 8: Where does the model fail most?

Use the five-feature model and the split from the lesson (`test_size=0.2`, `random_state=42`). Build a DataFrame of the test set with the columns `city`, `actual`, `predicted` (rounded to 1 decimal place) and `error` (`actual - predicted`, rounded to 1 decimal place). Print the five rows with the largest error, ignoring its sign. Then print how many of those five come from each city, as a dictionary.

Expected output:

```
       city  actual  predicted  error
75   Mumbai   335.1      139.1  196.0
477  Mumbai   261.4      111.7  149.7
494  Mumbai   260.9      144.1  116.8
86   Mumbai   181.2       85.6   95.6
394  Mumbai   163.6       75.1   88.5
{'Mumbai': 5}
```

All five of the largest errors are Mumbai flats, which confirms the finding in the lesson: the model needs the city as a feature.

<details><summary>Hint 1</summary>

The city of each test row is `houses.loc[X_test.index, "city"]`. The row labels match the test rows to the original data.
</details>

<details><summary>Hint 2</summary>

`sort_values()` accepts a `key` argument, a function applied to the column before sorting. `key=abs` sorts by absolute value. Combine it with `ascending=False` and `head(5)`.
</details>

<details><summary>Hint 3</summary>

`value_counts().to_dict()` turns the counts into a dictionary.
</details>

---

## Project: House Price Predictor

Create `my-code/house_price_predictor.py`, a command-line program that trains a model and then estimates the price of houses the user describes.

**Requirements**

- [ ] Load `house_prices.csv` and use the five numeric features from the lesson
- [ ] Split with `test_size=0.2` and `random_state=42`, train a `LinearRegression` on the training set only, and calculate the test MAE
- [ ] Print a title, the number of training houses and the test MAE, as in the sample run
- [ ] Write a function `ask_int(prompt, low, high)` that keeps asking until the user enters a whole number in the range, and returns it. Catch `ValueError` with `try`/`except` (Day 10) and print `Please enter a whole number.`; for a number out of range, print `Please enter a number from LOW to HIGH.` with the real limits
- [ ] Ask for the area (300 to 5000), bedrooms (1 to 6), bathrooms (1 to 6), age (0 to 100) and parking spaces (0 to 3)
- [ ] Build a one-row DataFrame with the same column names as the training data and call `predict()`
- [ ] Print the estimate and a typical range: the estimate minus and plus the test MAE
- [ ] Ask whether to estimate another house. Repeat if the answer is `y`; otherwise print `Goodbye.` and stop
- [ ] A docstring for every function, and constants in capital letters at the top

**Sample run**

```
House Price Predictor
Model trained on 400 houses. Typical error: 36.0 lakh.

Area in sq ft (300-5000): 1200
Bedrooms (1-6): 2
Bathrooms (1-6): 2
Age in years (0-100): eight
Please enter a whole number.
Age in years (0-100): 8
Parking spaces (0-3): 1

Estimated price : Rs. 120.8 lakh
Typical range   : Rs. 84.8 to 156.9 lakh

Estimate another house? (y/n): y

Area in sq ft (300-5000): 800
Bedrooms (1-6): 1
Bathrooms (1-6): 1
Age in years (0-100): 20
Parking spaces (0-3): 0

Estimated price : Rs. 58.3 lakh
Typical range   : Rs. 22.2 to 94.3 lakh

Estimate another house? (y/n): n
Goodbye.
```

**Extensions**

- Print a warning when the area is outside the range in the training data (`X_train["area_sqft"].min()` to `.max()`). Predictions far outside the training data are unreliable.
- Print a note that the model ignores the city, with the average price of each city from `groupby`, so the user can judge the estimate.
- Append each estimate and its inputs to `estimates.csv` with the `csv` module (Day 11). Open the file with `open(path, "a", newline="", encoding="utf-8")`.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] House Price Predictor project completed
- [ ] Self-check score of 4/5 or higher
- [ ] You can explain features, target, training set, test set and baseline in your own words
- [ ] Code committed and pushed to GitHub

Next: [Day 26: Machine Learning with scikit-learn, Part 2](../day-26-scikit-learn-part-2/lesson.md)
