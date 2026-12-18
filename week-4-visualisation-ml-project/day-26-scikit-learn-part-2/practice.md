# Day 26: Practice

## Instructions

- Type the code yourself rather than copying it; writing it out is what builds fluency.
- Work on each exercise for at least 20 minutes before opening a hint.
- The hints point you in the right direction; full solutions are not provided. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 26 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`, with your virtual environment active.
- Load the house dataset with `Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"`.
- Use exactly the `test_size` and `random_state` values given in each task, so that your numbers match the expected output.

---

## Level 1: Fundamentals

### Exercise 1: Delivery time errors

A food delivery app predicted the delivery times of five orders. Calculate the MAE once in plain Python, without libraries, then calculate MAE, RMSE and R2 with scikit-learn.

```python
actual = [30, 45, 25, 60, 40]       # minutes
predicted = [35, 40, 30, 50, 42]    # minutes
```

Expected output:

```
MAE (by hand): 5.40 minutes
MAE (sklearn): 5.40 minutes
RMSE         : 5.98 minutes
R2           : 0.761
```

<details><summary>Hint 1</summary>

For the manual MAE, `zip()` the two lists, use the built-in `abs()` on each difference, and divide the sum by the number of orders. A generator expression inside `sum()` keeps it to one line (Day 17).
</details>

<details><summary>Hint 2</summary>

The three scikit-learn functions are `mean_absolute_error`, `root_mean_squared_error` and `r2_score`, all in `sklearn.metrics`.
</details>

---

### Exercise 2: Spam filter evaluation

A spam filter checked 12 emails (1 = spam, 0 = normal). Print the confusion matrix, then precision, recall and F1 score.

```python
actual    = [1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0]
predicted = [1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0]
```

Expected output:

```
[[6 1]
 [2 3]]
Precision: 0.750
Recall   : 0.600
F1 score : 0.667
```

Then add a comment to your script that answers two questions: which kind of mistake costs a user most, and which cell of the matrix counts it?

<details><summary>Hint</summary>

Rows are actual classes, columns are predicted classes, in the order 0, 1. A normal email moved to spam is a false positive.
</details>

---

### Exercise 3: Encode furnishing

One-hot encode the `furnishing` column of the house dataset. Print the new column names, the shape of the result and its first three rows. Then transform a new value, `"Fully furnished"`, which does not exist in the data, without an error.

Expected output:

```
['furnishing_Furnished' 'furnishing_Semi-furnished'
 'furnishing_Unfurnished']
(500, 3)
[[1. 0. 0.]
 [1. 0. 0.]
 [0. 0. 1.]]
[[0. 0. 0.]]
```

<details><summary>Hint 1</summary>

The encoder needs a two-dimensional input: `houses[["furnishing"]]`.
</details>

<details><summary>Hint 2</summary>

Two arguments to `OneHotEncoder` are needed: one to return a normal array, one to handle categories that were not seen during `fit()`.
</details>

---

## Level 2: Application

### Exercise 4: What the scaler learns

Split the columns `area_sqft` and `age_years` of the house data (target `price_lakh`) with `test_size=0.2` and `random_state=42`. Fit a `StandardScaler` on the training features. Print the mean and standard deviation it learned for each column, then the mean of each scaled column of the **test** set.

Expected output:

```
area_sqft  mean  1171.78  std  364.47
age_years  mean    12.60  std    7.41
Scaled test means: -0.177, -0.056
```

The scaled test means are close to 0 but not exactly 0, because the scaler uses the mean learned from the training set. This is the expected result: test means of exactly 0 would indicate that the scaler had been fitted on the test data.

<details><summary>Hint 1</summary>

After fitting, the scaler has the fitted attributes `mean_`, `scale_` (the standard deviations) and `feature_names_in_`. `zip()` all three to print one line per column.
</details>

<details><summary>Hint 2</summary>

`transform()` returns a NumPy array. Column 0 is `[:, 0]`; its mean is `.mean()`.
</details>

---

### Exercise 5: A second cancer split

Build the breast cancer pipeline from the lesson (`StandardScaler` followed by `LogisticRegression`, with 1 = malignant). This time split with `test_size=0.25`, `random_state=1` and `stratify`. Print the confusion matrix, accuracy, precision, recall and F1 score.

Expected output:

```
[[89  1]
 [ 4 49]]
Accuracy : 0.965
Precision: 0.980
Recall   : 0.925
F1 score : 0.951
```

How many malignant tumours were missed? Write the answer as a comment.

<details><summary>Hint</summary>

Reverse the target coding with `(cancer.target == 0).astype(int)`. The bottom-left cell of the confusion matrix holds the false negatives.
</details>

---

### Exercise 6: City plus area

On Day 25, `area_sqft` alone gave a test R2 of 0.232. Build a pipeline with a `ColumnTransformer` that scales `area_sqft` and one-hot encodes `city`, followed by a `LinearRegression`. Use only these two columns, and split with `test_size=0.2` and `random_state=42`.

Expected output:

```
R2 with area_sqft and city: 0.705
```

Adding one categorical column roughly triples R2 compared with area alone.

<details><summary>Hint</summary>

The `ColumnTransformer` gets two tuples: one for `["area_sqft"]` and one for `["city"]`. Pass the column names as lists.
</details>

---

## Level 3: Challenge

### Exercise 7: Choose the depth with cross-validation

Use all eight feature columns of the house data and the split from the lesson (`test_size=0.2`, `random_state=42`). For each `max_depth` in `[2, 4, 6, 8, 10, 12, None]`, build a pipeline (the lesson's preprocessing followed by `DecisionTreeRegressor(max_depth=depth, random_state=42)`) and calculate the mean 5-fold cross-validation R2 on the training set, using `KFold(n_splits=5, shuffle=True, random_state=42)`. Print each result and the best depth.

Expected output:

```
depth    2: mean R2 0.688
depth    4: mean R2 0.860
depth    6: mean R2 0.888
depth    8: mean R2 0.879
depth   10: mean R2 0.863
depth   12: mean R2 0.873
depth None: mean R2 0.868
Best depth: 6 (mean R2 0.888)
```

The score rises as underfitting decreases, peaks at depth 6, then mostly falls as overfitting increases. The hyperparameter has been chosen without using the test set.

<details><summary>Hint 1</summary>

Write a function that returns a new, unfitted pipeline for a given depth, so every depth gets a fresh pipeline.
</details>

<details><summary>Hint 2</summary>

Keep track of the best result in a variable that starts as `None`, or collect `(depth, score)` tuples in a list and use `max()` with a `key` function (Day 9).
</details>

<details><summary>Hint 3</summary>

`f"{str(depth):>4}"` right-aligns the depth, including `None`, in a field of width 4.
</details>

---

### Exercise 8: Threshold table

Use the breast cancer pipeline and the split from the lesson (`test_size=0.2`, `random_state=42`, `stratify`). For the thresholds 0.1, 0.3, 0.5, 0.7 and 0.9, print the recall, the precision and the number of malignant tumours missed.

Expected output:

```
threshold  recall  precision  missed
      0.1   0.976      0.891       1
      0.3   0.976      0.976       1
      0.5   0.929      0.975       3
      0.7   0.905      1.000       4
      0.9   0.786      1.000       9
```

Add a comment that recommends one threshold for a screening programme and justifies it in one sentence.

<details><summary>Hint 1</summary>

Take the probability of class 1 once with `predict_proba(X_test)[:, 1]`, then compare it with each threshold inside the loop.
</details>

<details><summary>Hint 2</summary>

A missed tumour is a sample where the prediction is 0 and the actual value is 1. Combine two Boolean masks with `&` and count with `.sum()`.
</details>

---

## Project: Premium Listing Classifier

A property website needs to label listings priced at Rs. 1 crore (100 lakh) or more as "premium", using only the listing details, so that it can route them to a dedicated sales team. Create `my-code/premium_classifier.py`, which trains, evaluates and saves a classification pipeline.

**Requirements**

- [ ] Load `house_prices.csv`. Create the target `is_premium`: 1 when `price_lakh` is 100 or more, otherwise 0. Print how many listings are premium
- [ ] Use the eight feature columns (not `price_lakh`, because the target is built from it; using it would be data leakage)
- [ ] Split with `test_size=0.2`, `random_state=42` and `stratify`
- [ ] Write `build_model()`, which returns a `Pipeline` of the lesson's `ColumnTransformer` and a `LogisticRegression`
- [ ] Print the mean 5-fold cross-validation F1 score on the training set, using `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`
- [ ] Train on the full training set, then print the confusion matrix and the classification report for the test set, with the class names `standard` and `premium`
- [ ] Save the confusion matrix as `premium_confusion_matrix.png` with `ConfusionMatrixDisplay`
- [ ] Save the pipeline with `joblib`, load it again, and classify the two new listings below, printing the premium probability
- [ ] Use constants, a `main()` function and the `if __name__ == "__main__":` guard

New listings to classify:

| area_sqft | bedrooms | bathrooms | age_years | parking | city | locality_type | furnishing |
|---|---|---|---|---|---|---|---|
| 1450 | 3 | 3 | 2 | 2 | Bengaluru | Central | Furnished |
| 750 | 1 | 1 | 18 | 0 | Chennai | Outskirts | Unfurnished |

**Sample run**

```
Premium listings: 194 of 500 (38.8%)
Cross-validation F1: 0.905 (std 0.031)
[[59  2]
 [ 3 36]]
              precision    recall  f1-score   support

    standard       0.95      0.97      0.96        61
     premium       0.95      0.92      0.94        39

    accuracy                           0.95       100
   macro avg       0.95      0.95      0.95       100
weighted avg       0.95      0.95      0.95       100

1450 sq ft in Bengaluru: premium (probability 0.99)
750 sq ft in Chennai: standard (probability 0.00)
```

**Extensions**

- Compare `LogisticRegression` with `RandomForestClassifier(random_state=42)` using cross-validation, and keep the better one.
- Print the five test listings with the highest premium probability that the model labelled `standard`. Examine their features and explain in a comment why the model found them difficult.
- Add `*.joblib` and `*.png` from `my-code/` to `.gitignore` if you do not want to commit generated files.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Premium Listing Classifier project completed
- [ ] Self-check score of 4/5 or higher
- [ ] You can define precision, recall, overfitting and data leakage, and give an example of each
- [ ] Code committed and pushed to GitHub

Next: [Day 27: FastAPI and Pydantic](../day-27-fastapi-pydantic/lesson.md)
