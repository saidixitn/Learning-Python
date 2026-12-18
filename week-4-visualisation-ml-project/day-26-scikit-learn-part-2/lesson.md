# Day 26: Machine Learning with scikit-learn, Part 2

Day 25 covered training a first model. This lesson covers the work that makes a model reliable: measuring it with the right metrics, detecting overfitting, preparing numeric and categorical columns, combining all the steps in a pipeline, comparing models with cross-validation, and saving the trained result to a file. Applied to the Day 25 house price data, these techniques raise the test R2 from 0.245 to above 0.9.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Calculate and interpret MAE, MSE, RMSE and R2 for a regression model
- Read a confusion matrix and calculate precision, recall and F1 score
- Explain why accuracy is misleading when one class is rare
- Recognise overfitting and underfitting by comparing training and test scores
- Scale numeric features with `StandardScaler` without leaking test data
- Convert text categories into numbers with `OneHotEncoder`
- Combine preprocessing and a model in a `Pipeline` with a `ColumnTransformer`
- Compare models fairly with cross-validation
- Save a trained pipeline with `joblib` and load it again

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Metric** | A number that measures the quality of a model's predictions | MAE, accuracy |
| **Mean squared error** (MSE) | The average of the squared errors; large errors weigh much more than small ones | `437.5` |
| **Root mean squared error** (RMSE) | The square root of MSE, expressed in the unit of the target | `20.92` lakh |
| **Positive class** | The class the model is meant to detect, usually coded as 1 | fraud, disease, spam |
| **Negative class** | The other class, usually coded as 0 | normal payment, healthy |
| **Class imbalance** | A dataset in which one class is much rarer than the other | 5 fraud cases in 100 payments |
| **Confusion matrix** | A table that counts correct and incorrect predictions for each actual class | `[[5 1] [2 2]]` |
| **True positive** (TP) | A positive sample predicted as positive | a sick patient flagged as sick |
| **False positive** (FP) | A negative sample wrongly predicted as positive | a healthy patient flagged as sick |
| **False negative** (FN) | A positive sample wrongly predicted as negative | a sick patient missed |
| **True negative** (TN) | A negative sample predicted as negative | a healthy patient cleared |
| **Precision** | The fraction of positive predictions that are actually positive | TP / (TP + FP) |
| **Recall** | The fraction of actual positives that the model detects | TP / (TP + FN) |
| **F1 score** | The harmonic mean of precision and recall; high only when both are high | `0.571` |
| **Classification report** | A table of precision, recall and F1 for every class | `classification_report()` |
| **Decision threshold** | The predicted probability at or above which a sample is labelled positive; 0.5 by default | `proba >= 0.2` |
| **Overfitting** | Fitting the training data so closely, noise included, that performance on new data is poor | train R2 1.000, test R2 -0.856 |
| **Underfitting** | Being too simple to capture the real pattern, so performance is poor on all data | train R2 0.192 |
| **Decision tree** | A model that predicts through a sequence of yes or no questions about the features | `DecisionTreeRegressor()` |
| **Hyperparameter** | A setting chosen before training, as opposed to a value the model learns | `max_depth=3` |
| **Feature scaling** | Transforming numeric features to comparable ranges so that no feature dominates because of its unit | area and smoothness on one scale |
| **Standardisation** | Scaling a feature to mean 0 and standard deviation 1 | `StandardScaler()` |
| **Transformer** | A scikit-learn object that learns parameters with `fit()` and changes data with `transform()` | `StandardScaler`, `OneHotEncoder` |
| **Convergence** | The point at which an iterative training algorithm stops improving its solution | `ConvergenceWarning` |
| **Data leakage** | Information from the test set, or from the future, reaching the model during training | fitting a scaler on all the data |
| **Pipeline** | An object that chains transformers and a final model so that they are fitted and used as one estimator | `Pipeline([...])` |
| **Categorical feature** | A feature whose values are categories rather than quantities | `city` |
| **One-hot encoding** | Replacing one categorical column with one 0/1 column per category | `city_Pune` |
| **`ColumnTransformer`** | An object that applies different transformers to different groups of columns | scale numbers, encode text |
| **Cross-validation** | Evaluating a model several times on different parts of the training data and averaging the scores | 5-fold cross-validation |
| **Fold** | One of the equal parts into which the data is divided for cross-validation | 80 of 400 rows |
| **Random forest** | A model that averages the predictions of many decision trees, each trained on a random sample of rows | `RandomForestRegressor()` |
| **Serialisation** | Writing an object from memory to a file so that it can be loaded later | `joblib.dump()` |

Terms used from earlier lessons (not redefined here): feature, target, training set, test set, baseline, MAE, R2, accuracy, `random_state` and stratified split (Day 25); standard deviation and `describe()` (Days 19 and 20); `savefig()` (Day 22).

## Recall

1. Why is part of the data held out as a test set?
2. What do `fit()` and `predict()` do?
3. How do you save a Matplotlib figure to a PNG file?

<details>
<summary>Answers</summary>

1. To measure how the model performs on data it has not seen. A score on the training data is too optimistic, because the model has already seen those answers.
2. `fit(X_train, y_train)` trains the model: it learns its parameters from the features and the correct answers. `predict(X)` applies the trained model to new features and returns predictions.
3. `fig.savefig("chart.png", dpi=100, bbox_inches="tight")`.

</details>

---

## 1. Regression Metrics

A **metric** is a number that summarises how close a model's predictions are to the actual values. For regression, four metrics are standard: MAE, MSE, RMSE and R2. Each answers a slightly different question, so a model report usually includes more than one. The table below shows four flats with known prices and a model's estimates:

![Four flats on a price scale. Each has an actual price and a predicted price, and the gap between them is the error: 5, 10, 5 and 40 lakh. MAE is the average gap: (5 + 10 + 5 + 40) / 4 = 15.](images/mae-errors.svg)

| Flat | Actual (lakh) | Predicted (lakh) | Error | Absolute error | Squared error |
|---|---|---|---|---|---|
| A | 50 | 55 | -5 | 5 | 25 |
| B | 80 | 70 | 10 | 10 | 100 |
| C | 120 | 125 | -5 | 5 | 25 |
| D | 200 | 160 | 40 | 40 | 1600 |

- **MAE** (mean absolute error) is the average of the absolute errors: (5 + 10 + 5 + 40) / 4 = 15.
- **MSE** (mean squared error) is the average of the squared errors: (25 + 100 + 25 + 1600) / 4 = 437.5. Squaring gives large errors far more weight: flat D contributes 1,600 of the 1,750 total.
- **RMSE** (root mean squared error) is the square root of MSE, about 20.92. It is in lakh again, so it can be compared directly with MAE.

Create `my-code/metrics_demo.py`. The `sklearn.metrics` module provides a function for each metric:

```python
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    root_mean_squared_error,
)

actual = [50, 80, 120, 200]       # true prices in lakh
predicted = [55, 70, 125, 160]    # model estimates in lakh

print(f"MAE : {mean_absolute_error(actual, predicted):.2f}")
print(f"MSE : {mean_squared_error(actual, predicted):.2f}")
print(f"RMSE: {root_mean_squared_error(actual, predicted):.2f}")
print(f"R2  : {r2_score(actual, predicted):.3f}")
```

Output:

```
MAE : 15.00
MSE : 437.50
RMSE: 20.92
R2  : 0.862
```

How it works:

- Every metric function takes the actual values first and the predictions second. Keep this order; for some metrics, swapping the arguments changes the result.
- RMSE (20.92) is larger than MAE (15.00) because one error is much larger than the others. A wide gap between the two indicates a few large mistakes rather than many moderate ones.
- R2 compares the model with the Day 25 baseline, which always predicts the average. An R2 of 0.862 means the model explains about 86 percent of the variation in price.

Which metric to report:

| Metric | Unit | Use it when |
|---|---|---|
| MAE | same as the target | you want the typical error in plain terms ("usually within 15 lakh") |
| RMSE | same as the target | large errors are especially costly, such as underestimating a loan amount |
| MSE | target squared | mainly used inside training algorithms; hard to interpret |
| R2 | no unit | you want to compare models on the same data, independent of the unit |

In practice, report at least one error in the target's unit (MAE or RMSE) together with R2.

---

## 2. Classification Metrics

### Why accuracy can mislead

Accuracy, the fraction of correct predictions, treats every mistake as equal and ignores how the classes are distributed. Both properties cause problems in real classification tasks. The class the model is meant to detect is the **positive class**, coded as 1; the other is the **negative class**, coded as 0. When one class is much rarer than the other, the data has **class imbalance**, which is the normal situation in fraud detection, medical screening and defect detection.

![100 card payments drawn as 100 dots: 95 normal and 5 fraudulent. A model that always predicts normal is right for all 95 normal payments, so its accuracy is 0.95, but it misses all 5 frauds, so the share of fraud caught is 0.00.](images/accuracy-imbalance.svg)

Consider 100 card payments, of which 5 are fraudulent, and a model that labels every payment as normal:

Continue in `metrics_demo.py`:

```python
from sklearn.metrics import accuracy_score, recall_score

# 100 card payments: 95 normal (0) and 5 fraudulent (1)
actual = [0] * 95 + [1] * 5
always_normal = [0] * 100      # a "model" that always predicts normal

print(f"Accuracy: {accuracy_score(actual, always_normal):.2f}")
print(f"Fraud cases caught: {recall_score(actual, always_normal):.2f}")
```

Output:

```
Accuracy: 0.95
Fraud cases caught: 0.00
```

The model is 95 percent accurate only because 95 percent of payments are normal, and it detects no fraud at all. With class imbalance, accuracy on its own says very little about a model's usefulness. The metrics below measure each kind of mistake separately.

### The confusion matrix

A **confusion matrix** is a table that counts the predictions for each combination of actual class and predicted class. For a binary problem it has four cells. The example below is a screening test on 10 patients, where 1 means the patient has the disease:

![The confusion matrix for 10 patients. Rows are the actual class and columns the predicted class. True negatives 5 and true positives 2 are on the shaded diagonal of correct answers. There is 1 false positive and 2 false negatives, so recall is 2 out of 4, which is 0.5.](images/confusion-matrix.svg)

```python
from sklearn.metrics import confusion_matrix

# 10 patients: 1 = has the disease, 0 = healthy
actual    = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
predicted = [1, 1, 0, 0, 1, 0, 0, 0, 0, 0]

print(confusion_matrix(actual, predicted))
```

Output:

```
[[5 1]
 [2 2]]
```

Rows are the actual classes and columns are the predicted classes, both in the order 0, 1:

| | Predicted 0 (healthy) | Predicted 1 (disease) |
|---|---|---|
| **Actual 0 (healthy)** | **True negative** (TN) = 5 | **False positive** (FP) = 1 |
| **Actual 1 (disease)** | **False negative** (FN) = 2 | **True positive** (TP) = 2 |

- **True negative**: a healthy patient correctly cleared.
- **False positive**: a healthy patient wrongly flagged. The cost is a follow-up test and some anxiety.
- **False negative**: a sick patient missed. The disease goes untreated, which is usually far more serious.
- **True positive**: a sick patient correctly flagged.

The two kinds of mistake rarely have the same cost. Choosing a metric is therefore a decision about which mistake matters more in the application.

### Precision, recall and F1

**Precision** is the fraction of positive predictions that are correct. **Recall** is the fraction of actual positives that the model finds. The **F1 score** is the harmonic mean of the two, a single number that is high only when both are high.

```python
from sklearn.metrics import f1_score, precision_score

print(f"Accuracy : {accuracy_score(actual, predicted):.3f}")
print(f"Precision: {precision_score(actual, predicted):.3f}")
print(f"Recall   : {recall_score(actual, predicted):.3f}")
print(f"F1 score : {f1_score(actual, predicted):.3f}")
```

Output:

```
Accuracy : 0.700
Precision: 0.667
Recall   : 0.500
F1 score : 0.571
```

- **Precision** = TP / (TP + FP) = 2 / 3. It answers: when the model predicts disease, how often is it right? High precision means few false alarms.
- **Recall** = TP / (TP + FN) = 2 / 4. It answers: of all the sick patients, how many did the model find? High recall means few missed cases.
- **F1 score** = 2 × precision × recall / (precision + recall) = 0.571. It is useful when you need one number to rank models and both kinds of mistake matter.

The right metric depends on the cost of each mistake:

| Application | The costly mistake | Prioritise |
|---|---|---|
| Spam filter | a real email hidden in the spam folder (false positive) | precision |
| Disease screening | a sick patient sent home (false negative) | recall |
| Card fraud alert | fraud not caught (false negative), but too many alerts annoy customers | recall, with acceptable precision |
| Balanced problem with similar costs | both | F1 score |

---

## 3. Overfitting and Underfitting

![Three models on the same points. Underfitting: a straight line misses the curve. A good fit follows the trend. Overfitting: a wiggly line passes through every point, including the noise.](images/fit-curves.svg)

**Overfitting** occurs when a model fits the training data so closely, including its noise, that it performs poorly on new data. **Noise** is random variation with no underlying pattern, such as one flat sold cheaply because the seller needed money quickly. **Underfitting** is the opposite: the model is too simple to capture the real pattern, so it performs poorly on training and test data alike. The goal is a model between the two, with similar and reasonably high scores on both sets.

A **decision tree** shows this clearly. It predicts by asking a sequence of yes or no questions about the features, such as "Is the area above 1,150 sq ft?" and then "Is the building older than 12 years?". The `max_depth` setting limits how many questions it may ask in a row. A setting chosen before training, rather than learned from the data, is called a **hyperparameter**.

Create `my-code/overfitting.py`. It uses the five numeric features from Day 25 and trains trees of increasing depth:

```python
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"
houses = pd.read_csv(DATA_PATH)

numeric_features = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking"]
X = houses[numeric_features]
y = houses["price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("depth   train R2   test R2")
for depth in [1, 3, 6, 10, None]:
    tree = DecisionTreeRegressor(max_depth=depth, random_state=42)
    tree.fit(X_train, y_train)
    train_r2 = tree.score(X_train, y_train)
    test_r2 = tree.score(X_test, y_test)
    print(f"{str(depth):>5} {train_r2:>10.3f} {test_r2:>9.3f}")
```

Output:

```
depth   train R2   test R2
    1      0.192     0.124
    3      0.335     0.185
    6      0.543    -0.670
   10      0.852    -0.909
 None      1.000    -0.856
```

How to read the table:

- **Depth 1** allows one question. Both scores are low: the model underfits.
- **Depth 3** gives the best test score in this table.
- **From depth 6 onwards**, the training score keeps rising while the test score drops below zero. A negative R2 means the model is worse than always predicting the average.
- **`None`** removes the limit. The tree keeps splitting until every training flat has its own leaf, so the training R2 is a perfect 1.000 while the test R2 is -0.856. The tree has memorised 400 prices, noise included.

The signature of overfitting is a **large gap between the training score and the test score**. A perfect training score is a warning, not an achievement.

Overfitting is most severe when the features carry little real information, as here, where the city is missing. The standard remedies are better features (Section 7), constraints through hyperparameters such as `max_depth`, more data, and hyperparameters chosen with cross-validation (Section 8).

---

## 4. Feature Scaling

![Before scaling, mean area runs from 143.5 to 2,501, a long bar, while mean smoothness runs from 0.053 to 0.163, too small to see. After StandardScaler, both columns are centred on 0 with a similar spread: mean 0 and standard deviation 1.](images/feature-scaling.svg)

**Feature scaling** transforms numeric features so that they lie in comparable ranges. Some models are sensitive to the scale of their inputs: a feature measured in thousands can dominate one measured in fractions purely because of its unit. This section uses the breast cancer dataset bundled with scikit-learn: 569 tumour samples, each with 30 measurements taken from a medical image and a label of malignant or benign.

Create `my-code/cancer_model.py`:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

cancer = load_breast_cancer(as_frame=True)
X_cancer = cancer.data
y_cancer = (cancer.target == 0).astype(int)   # 1 = malignant, 0 = benign

print(X_cancer.shape)
print(y_cancer.value_counts().to_dict())
print(X_cancer[["mean area", "mean smoothness"]].describe().loc[["mean", "min", "max"]].round(3))
```

Output:

```
(569, 30)
{0: 357, 1: 212}
      mean area  mean smoothness
mean    654.889            0.096
min     143.500            0.053
max    2501.000            0.163
```

How it works:

- In the original data, 0 means malignant and 1 means benign. By convention the positive class is the condition being detected, so `(cancer.target == 0).astype(int)` reverses the coding: 1 now means malignant.
- `mean area` ranges from 143.5 to 2,501, while `mean smoothness` ranges from 0.053 to 0.163. The ranges differ by a factor of more than 10,000 only because of their units.

### The problem: a model that does not converge

Logistic regression finds its coefficients iteratively, improving the solution a little at each step. **Convergence** is the point at which further steps no longer improve it. When features have very different scales, the algorithm needs many more steps to converge:

```python
from sklearn.linear_model import LogisticRegression

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    X_cancer, y_cancer, test_size=0.2, random_state=42, stratify=y_cancer
)

unscaled_model = LogisticRegression()
unscaled_model.fit(Xc_train, yc_train)
```

Output (shortened; the file path at the start of the first line differs on each computer):

```
ConvergenceWarning: lbfgs failed to converge after 100 iteration(s) (status=1):
STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT

Increase the number of iterations to improve the convergence (max_iter=100).
You might also want to scale the data as shown in:
    https://scikit-learn.org/stable/modules/preprocessing.html
```

A warning does not stop the program, but it means the model stopped before reaching its best solution. The message itself names the fix: scale the data.

### StandardScaler

**Standardisation** is the most common form of feature scaling. For each feature, it subtracts the mean and divides by the standard deviation, so every feature ends up with mean 0 and standard deviation 1. A standardised value states how many standard deviations a sample lies above or below the average.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
Xc_train_scaled = scaler.fit_transform(Xc_train)   # learn mean and std from training data
Xc_test_scaled = scaler.transform(Xc_test)         # reuse the same mean and std

print(Xc_train[["mean area", "mean smoothness"]].head(3))
print(Xc_train_scaled[:3, [3, 4]].round(2))
```

Output:

```
     mean area  mean smoothness
10       797.8          0.08206
170      464.1          0.10280
407      514.5          0.07551
[[ 0.38 -0.97]
 [-0.54  0.48]
 [-0.4  -1.43]]
```

How it works:

- `StandardScaler` is a **transformer**: a scikit-learn object that learns parameters with `fit()` and applies them with `transform()`. Here, `fit()` learns the mean and standard deviation of each of the 30 columns.
- `fit_transform()` performs both steps in one call. Use it on the training data only.
- On the test data, call `transform()` alone, so that the training mean and standard deviation are reused.
- Both columns are now on the same scale. An area of 797.8 becomes 0.38, slightly above average; a smoothness of 0.07551 becomes -1.43, well below average.
- The result is a NumPy array, not a DataFrame. Columns 3 and 4 of the array are `mean area` and `mean smoothness`.

### Data leakage

**Data leakage** is any path by which information from the test set, or from the future, reaches the model during training. Fitting the scaler on all 569 rows is a typical example: its mean and standard deviation would include the test rows, and the test score would no longer measure performance on unseen data. Leakage produces excellent scores during development and disappointing results in production, which is why it is one of the most damaging mistakes in applied machine learning. The rule is: **every `fit()` uses training data only.**

Models that rely on distances or on gradient-based optimisation need scaling: logistic regression, and later k-nearest neighbours and neural networks. Tree-based models such as decision trees and random forests do not. Linear regression produces the same predictions either way, but scaling makes its coefficients comparable with each other.

---

## 5. Pipelines

A **pipeline** is an object that chains one or more transformers and a final model into a single estimator. Calling `fit()` on the pipeline fits each transformer on the training data, passes the transformed data to the next step, and finally fits the model. Calling `predict()` applies the already fitted transformations and then the model. In production code, a pipeline guarantees that training and prediction apply exactly the same preprocessing, and it removes the manual `fit_transform()` and `transform()` calls where leakage usually creeps in. Continue in `cancer_model.py`:

![The pipeline cancer_model holds StandardScaler followed by LogisticRegression. During fit, the scaler runs fit_transform on X_train and the classifier is fitted on the scaled result with y_train. During predict, the scaler runs transform on X_test with the stored training mean and standard deviation, and the classifier predicts from the scaled data.](images/ml-pipeline.svg)

```python
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import Pipeline

cancer_model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression()),
])
cancer_model.fit(Xc_train, yc_train)
yc_pred = cancer_model.predict(Xc_test)

print(confusion_matrix(yc_test, yc_pred))
```

Output:

```
[[71  1]
 [ 3 39]]
```

How it works:

- `Pipeline` takes a list of `(name, step)` tuples. The names are yours to choose and give access to a step later, as in `cancer_model.named_steps["scaler"]`.
- Every step except the last must be a transformer. The last step is the model.
- The pipeline behaves as a single model, with `fit()`, `predict()`, `predict_proba()` and `score()`. No `ConvergenceWarning` appears, because the model now receives scaled data.
- Of the 114 test tumours, 71 benign tumours were correctly cleared, 1 benign tumour was flagged (false positive), 3 malignant tumours were missed (false negatives) and 39 malignant tumours were found.

### The classification report

A **classification report** lists precision, recall and F1 for every class in one table:

```python
from sklearn.metrics import classification_report

print(classification_report(yc_test, yc_pred, target_names=["benign", "malignant"]))
```

Output:

```
              precision    recall  f1-score   support

      benign       0.96      0.99      0.97        72
   malignant       0.97      0.93      0.95        42

    accuracy                           0.96       114
   macro avg       0.97      0.96      0.96       114
weighted avg       0.97      0.96      0.96       114
```

- `support` is the number of test samples in each class.
- For malignant tumours, recall is 0.93: the model found 39 of 42. In a screening context, the 3 missed tumours are the most important figure in the report.
- `macro avg` is the unweighted average over the classes. `weighted avg` weights each class by its support.

### Saving a confusion matrix chart

For reports and presentations, a chart of the confusion matrix is clearer than a printed array. `ConfusionMatrixDisplay` draws one directly from the predictions:

```python
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

fig, ax = plt.subplots(figsize=(5, 4.5))
ConfusionMatrixDisplay.from_predictions(
    yc_test,
    yc_pred,
    display_labels=["benign", "malignant"],
    cmap="Blues",
    colorbar=False,
    ax=ax,
)
ax.set_title("Breast cancer test set: confusion matrix")
fig.savefig("confusion_matrix.png", dpi=100, bbox_inches="tight")
```

![Confusion matrix chart: 71 benign tumours predicted benign, 1 benign predicted malignant, 3 malignant predicted benign, 39 malignant predicted malignant](images/confusion_matrix.png)

The diagonal from top left to bottom right holds the correct predictions; every cell off the diagonal is an error.

### Changing the decision threshold

The **decision threshold** is the predicted probability at or above which a sample is labelled positive. `predict()` uses 0.5. In cancer screening, a missed malignant tumour costs far more than an unnecessary follow-up, so a lower threshold can be justified:

```python
from sklearn.metrics import precision_score, recall_score

malignant_probability = cancer_model.predict_proba(Xc_test)[:, 1]
cautious_pred = (malignant_probability >= 0.2).astype(int)

for label, preds in [("Threshold 0.5", yc_pred), ("Threshold 0.2", cautious_pred)]:
    print(
        f"{label}: recall {recall_score(yc_test, preds):.3f}, "
        f"precision {precision_score(yc_test, preds):.3f}"
    )
```

Output:

```
Threshold 0.5: recall 0.929, precision 0.975
Threshold 0.2: recall 0.976, precision 0.911
```

- `predict_proba()` returns one column per class. `[:, 1]` selects the probability of class 1, malignant.
- With a threshold of 0.2, the model finds 41 of the 42 malignant tumours instead of 39. The cost is more false alarms, so precision falls.
- Raising recall usually lowers precision. The threshold is therefore a business or clinical decision as much as a technical one.

---

## 6. One-Hot Encoding

A **categorical feature** is a feature whose values are categories rather than quantities, such as `city`. Models accept only numbers, which is why the Day 25 house model could not use `city`. The obvious fix, numbering the cities (Mumbai = 1, Pune = 2, Chennai = 3), is wrong: the model would treat the codes as quantities and infer a false order and false distances, such as Pune lying "between" Mumbai and Chennai.

![One-hot encoding. The city column Pune, Mumbai, Chennai, Pune becomes three 0 or 1 columns: city_Chennai, city_Mumbai and city_Pune. Each row has a single 1, shaded, in the column of its own city.](images/one-hot.svg)

**One-hot encoding** replaces one categorical column with one 0/1 column per category. Each row has a 1 in the column of its own category and 0 everywhere else, so no order is implied.

Create `my-code/one_hot_demo.py`:

```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

listings = pd.DataFrame({"city": ["Pune", "Mumbai", "Chennai", "Pune"]})

encoder = OneHotEncoder(sparse_output=False)
encoded = encoder.fit_transform(listings)

print(encoder.get_feature_names_out())
print(encoded)
```

Output:

```
['city_Chennai' 'city_Mumbai' 'city_Pune']
[[0. 0. 1.]
 [0. 1. 0.]
 [1. 0. 0.]
 [0. 0. 1.]]
```

How it works:

- `OneHotEncoder` is a transformer. `fit()` learns the list of categories, sorted alphabetically; `transform()` creates the 0/1 columns.
- `get_feature_names_out()` returns the names of the new columns.
- The first row, Pune, has a 1 in the `city_Pune` column only.
- `sparse_output=False` returns an ordinary NumPy array, which is convenient for printing. By default the encoder returns a sparse matrix, a memory-efficient format that stores only the non-zero values. Inside a pipeline, the default is the better choice.

### Categories not seen during training

A production model eventually receives a category it never saw during training, such as a listing from Jaipur. By default, `transform()` then raises `ValueError: Found unknown categories ['Jaipur'] in column 0 during transform`, and in a live service a single unusual request would fail. Setting `handle_unknown="ignore"` encodes an unknown category as all zeros instead:

```python
safe_encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
safe_encoder.fit(listings)
print(safe_encoder.transform(pd.DataFrame({"city": ["Jaipur"]})))
```

Output:

```
[[0. 0. 0.]]
```

pandas also provides `pd.get_dummies()`, which creates similar columns. For machine learning, prefer `OneHotEncoder`: it stores the categories learned in `fit()`, so new data always receives the same columns in the same order.

---

## 7. ColumnTransformer: Different Steps for Different Columns

A **`ColumnTransformer`** applies a different transformer to each group of columns and concatenates the results side by side. Real datasets almost always mix numeric columns, which need scaling, with categorical columns, which need encoding. Placed inside a pipeline, a `ColumnTransformer` produces a single object that takes the raw DataFrame and returns a prediction.

![ColumnTransformer sends the 5 number columns through StandardScaler and the 3 text columns through OneHotEncoder. The results, 5 scaled columns and 11 one-hot columns, are joined side by side into 16 model inputs.](images/column-transformer.svg)

Create `my-code/house_pipeline.py`. Sections 7 to 9 continue in this file:

```python
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"
houses = pd.read_csv(DATA_PATH)

numeric_features = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking"]
categorical_features = ["city", "locality_type", "furnishing"]

X = houses[numeric_features + categorical_features]
y = houses["price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


def build_preprocessor():
    """Return a new, unfitted preprocessing step for the house data."""
    return ColumnTransformer([
        ("numeric", StandardScaler(), numeric_features),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ])


price_model = Pipeline([
    ("preprocess", build_preprocessor()),
    ("regressor", LinearRegression()),
])
price_model.fit(X_train, y_train)
y_pred = price_model.predict(X_test)

print(f"MAE : {mean_absolute_error(y_test, y_pred):.1f} lakh")
print(f"RMSE: {root_mean_squared_error(y_test, y_pred):.1f} lakh")
print(f"R2  : {r2_score(y_test, y_pred):.3f}")
```

Output:

```
MAE : 17.0 lakh
RMSE: 21.5 lakh
R2  : 0.847
```

How it works:

- `ColumnTransformer` takes a list of `(name, transformer, columns)` tuples. Here, `StandardScaler` handles the five numeric columns and `OneHotEncoder` handles the three text columns.
- `build_preprocessor()` returns a new, unfitted `ColumnTransformer` on each call. Each pipeline gets its own instance, so fitting one never changes another.
- The pipeline receives the raw DataFrame, text columns included. Because you never call `fit_transform()` yourself, test data cannot leak into preprocessing by accident.
- The comparison with Day 25 uses the same model and the same split; only the input features differ:

| Model | MAE (lakh) | R2 |
|---|---|---|
| Day 25: numeric features only | 36.0 | 0.245 |
| Day 26: numeric and categorical features | 17.0 | 0.847 |

The algorithm did not change; the improvement comes entirely from the additional features. In applied work, better features usually improve a model more than a more sophisticated algorithm does.

### Inspecting the steps

A fitted pipeline exposes each step through `named_steps`, which is useful for checking what the model actually receives:

```python
fitted_preprocessor = price_model.named_steps["preprocess"]
print(len(fitted_preprocessor.get_feature_names_out()))
print(fitted_preprocessor.get_feature_names_out()[:7])
```

Output:

```
16
['numeric__area_sqft' 'numeric__bedrooms' 'numeric__bathrooms'
 'numeric__age_years' 'numeric__parking' 'categorical__city_Bengaluru'
 'categorical__city_Chennai']
```

The eight original columns became 16 model inputs: 5 scaled numeric columns, 5 city columns, 3 locality columns and 3 furnishing columns. Each name is prefixed with the name of the transformer that produced it.

---

## 8. Cross-Validation

![Five-fold cross-validation. The training data is split into five folds. In each round, a different fold is used for scoring and the other four train the model. The five scores are averaged.](images/cross-val.svg)

**Cross-validation** evaluates a model several times on different partitions of the training data and averages the scores. It addresses two weaknesses of a single train/test split. First, one split gives a noisy estimate: in Day 25's practice (Exercise 7), the same linear regression scored anywhere from 0.129 to 0.295 depending on which rows landed in the test set. Second, if you try many models and keep the one with the best test score, the test set has influenced the choice, and its score is no longer an unbiased estimate.

With 5-fold cross-validation:

1. The training data is divided into 5 equal parts, called **folds**.
2. The model is trained on 4 folds and scored on the fifth.
3. This repeats 5 times, so each fold is used for scoring exactly once.
4. The result is 5 scores. Their mean is a more reliable estimate than a single split, and their standard deviation shows how stable the model is.

```python
from sklearn.model_selection import KFold, cross_val_score

folds = KFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(price_model, X_train, y_train, cv=folds, scoring="r2")

print(scores.round(3))
print(f"Mean R2: {scores.mean():.3f} (std {scores.std():.3f})")
```

Output:

```
[0.892 0.887 0.883 0.879 0.866]
Mean R2: 0.881 (std 0.009)
```

How it works:

- `KFold` defines how the data is divided. `shuffle=True` with a fixed `random_state` shuffles the rows the same way on every run.
- `cross_val_score()` trains a fresh copy of the pipeline for each fold. Because scaling and encoding are inside the pipeline, they are refitted on the 4 training folds every time. Without a pipeline, preprocessing fitted on all the training data would leak into each scoring fold.
- `scoring="r2"` selects the metric. Other options include `"neg_mean_absolute_error"` and, for classifiers, `"accuracy"`, `"precision"`, `"recall"` and `"f1"`. Error metrics are negated (`neg_`) because scikit-learn always treats a higher score as better.

### Comparing models

Cross-validation is the standard way to choose between candidate models without touching the test set. One of the candidates below is a **random forest**: an ensemble of many decision trees, each trained on a random sample of the rows, whose predictions are averaged. Individual trees make different errors, so the average is much more stable than any single tree.

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor

candidates = {
    "Linear regression": LinearRegression(),
    "Decision tree (depth 6)": DecisionTreeRegressor(max_depth=6, random_state=42),
    "Random forest": RandomForestRegressor(n_estimators=200, random_state=42),
}

for name, regressor in candidates.items():
    pipeline = Pipeline([
        ("preprocess", build_preprocessor()),
        ("regressor", regressor),
    ])
    scores = cross_val_score(pipeline, X_train, y_train, cv=folds, scoring="r2")
    print(f"{name:<24} mean R2 {scores.mean():.3f}  std {scores.std():.3f}")
```

Output:

```
Linear regression        mean R2 0.881  std 0.009
Decision tree (depth 6)  mean R2 0.888  std 0.034
Random forest            mean R2 0.924  std 0.027
```

- The random forest has the highest mean R2. Its last digit can differ between computers (for example 0.923 instead of 0.924) because of small differences in floating-point arithmetic.
- The single decision tree has a mean similar to linear regression, but its standard deviation is almost four times larger: its quality depends much more on which rows it is trained on.
- `n_estimators=200` sets the number of trees. It is a hyperparameter.
- The comparison used only the training data. The test set remains unseen and can provide an unbiased final score in Section 10.

The standard workflow is:

1. Split once into training and test sets.
2. Compare models and hyperparameters with cross-validation on the training set.
3. Train the chosen model on the whole training set.
4. Evaluate it once on the test set and report that score.

---

## 9. Saving and Loading a Model with joblib

![Train once and save the whole pipeline with joblib.dump to house_price_model.joblib. Later, joblib.load reads the file and the loaded model predicts at once: Rs. 84.0 lakh for a new listing. Only load files you trust.](images/joblib-save.svg)

**Serialisation** is writing an object from memory to a file so that another process can load it later. Training on real data can take minutes or hours, and an application that serves predictions should not retrain on every request. The usual pattern is to train and save the pipeline once, then have the application load the file. scikit-learn recommends the `joblib` library for this; pip installs it together with scikit-learn.

```python
import joblib

MODEL_PATH = Path(__file__).resolve().parent / "house_price_model.joblib"

joblib.dump(price_model, MODEL_PATH, compress=3)
print(MODEL_PATH.name, MODEL_PATH.exists())
```

Output:

```
house_price_model.joblib True
```

The loaded object is a fitted pipeline and is used in exactly the same way as the original:

```python
loaded_model = joblib.load(MODEL_PATH)

new_listing = pd.DataFrame([{
    "area_sqft": 1100,
    "bedrooms": 2,
    "bathrooms": 2,
    "age_years": 5,
    "parking": 1,
    "city": "Pune",
    "locality_type": "Suburban",
    "furnishing": "Semi-furnished",
}])
estimate = loaded_model.predict(new_listing)[0]
print(f"Estimated price: Rs. {estimate:.1f} lakh")
```

Output:

```
Estimated price: Rs. 84.0 lakh
```

How it works:

- `joblib.dump(obj, path)` writes the object to a file. `compress=3` reduces the file size (0 means no compression, 9 the maximum).
- The file contains the **whole pipeline**: the scaler's means and standard deviations, the encoder's categories and the model's coefficients. The loaded model therefore accepts raw input with text columns, as the original did.
- `MODEL_PATH` is built from `__file__`, so the file is saved next to the script regardless of the folder you run it from.
- `pd.DataFrame([{...}])`, a list containing one dictionary, creates a one-row DataFrame.

Three rules for saved models:

- **Only load files you trust.** Loading a joblib file can execute code stored inside it, so a model file from an unknown source is a security risk.
- **Use the same library versions.** A model saved with scikit-learn 1.10.0 should be loaded with 1.10.0. A different version raises an `InconsistentVersionWarning` and may behave differently. Pinning versions in `requirements.txt` (Day 12) prevents this.
- **Keep large model files out of Git.** A small linear model takes a few kilobytes, but a random forest can take several megabytes. Add `*.joblib` to `.gitignore` and commit the training script instead, so that anyone can recreate the file.

On Day 27 you load a saved pipeline like this inside a web API, so that other programs can request price estimates.

---

## 10. Complete Example: Train, Evaluate and Save

The script `my-code/train_price_model.py` combines the steps of this lesson into the standard structure of a training script. It uses the random forest, which scored best in the Section 8 comparison.

```python
"""Train, evaluate and save a house price model."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"
MODEL_PATH = Path(__file__).resolve().parent / "house_price_model.joblib"

NUMERIC_FEATURES = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking"]
CATEGORICAL_FEATURES = ["city", "locality_type", "furnishing"]
TARGET = "price_lakh"


def build_model():
    """Return a new, unfitted pipeline: preprocessing followed by a random forest."""
    preprocessor = ColumnTransformer([
        ("numeric", StandardScaler(), NUMERIC_FEATURES),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ])
    return Pipeline([
        ("preprocess", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=200, random_state=42)),
    ])


def main():
    houses = pd.read_csv(DATA_PATH)
    X = houses[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = houses[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Cross-validation on the training set only
    folds = KFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(build_model(), X_train, y_train, cv=folds, scoring="r2")
    print(f"Cross-validation R2: {cv_scores.mean():.3f} (std {cv_scores.std():.3f})")

    # Final training and a single evaluation on the test set
    model = build_model()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"Test MAE : {mean_absolute_error(y_test, y_pred):.1f} lakh")
    print(f"Test RMSE: {root_mean_squared_error(y_test, y_pred):.1f} lakh")
    print(f"Test R2  : {r2_score(y_test, y_pred):.3f}")

    joblib.dump(model, MODEL_PATH, compress=3)
    print(f"Saved model to {MODEL_PATH.name}")


if __name__ == "__main__":
    main()
```

Output:

```
Cross-validation R2: 0.924 (std 0.027)
Test MAE : 9.1 lakh
Test RMSE: 13.5 lakh
Test R2  : 0.939
Saved model to house_price_model.joblib
```

Notes:

- The test R2 (0.939) is close to the cross-validation estimate (0.924). Agreement between the two indicates that the model generalises to new data and that nothing has leaked.
- Over two lessons, the typical error fell from 44.2 lakh (baseline) to 36.0 lakh (Day 25) and now 9.1 lakh. The gains came from better features, correct preprocessing and a model chosen with cross-validation.
- The layout, with constants at the top, a `build_model()` function, a `main()` function and the `if __name__ == "__main__":` guard from Day 12, is the conventional structure of a training script.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `encoder.transform(pd.DataFrame({"city": ["Jaipur"]}))` | `ValueError: Found unknown categories ['Jaipur'] in column 0 during transform` | a category not seen during `fit()` | `OneHotEncoder(handle_unknown="ignore")` |
| `model.predict(df_without_furnishing)` on a pipeline | `ValueError: columns are missing: {'furnishing'}` | the new data lacks a column used in training | pass a DataFrame with every training column |
| `Pipeline([StandardScaler(), LinearRegression()])`, then `fit()` | `TypeError: cannot unpack non-iterable StandardScaler object` | each step must be a `(name, object)` tuple | `Pipeline([("scaler", StandardScaler()), ("model", LinearRegression())])` |
| `pipeline.named_steps["model"]` when the step is called `"regressor"` | `KeyError: 'model'` | the step name does not exist | use the exact name given when the pipeline was created |
| `StandardScaler().transform(X_test)` | `sklearn.exceptions.NotFittedError: This StandardScaler instance is not fitted yet. Call 'fit' with appropriate arguments before using this estimator.` | `transform()` before `fit()` | `fit()` on the training data first, or use a pipeline |
| `precision_score(y_true, y_pred)` with three classes | `ValueError: Target is multiclass but average='binary'. Please choose another average setting, one of [None, 'micro', 'macro', 'weighted'].` | precision for a single positive class requires two classes | add `average="macro"` (or `"weighted"`) |
| `LogisticRegression().fit(X_unscaled, y)` | `ConvergenceWarning: lbfgs failed to converge after 100 iteration(s)` | features on very different scales | put `StandardScaler()` before the model in a pipeline |
| `joblib.load("missing_model.joblib")` | `FileNotFoundError: [Errno 2] No such file or directory: 'missing_model.joblib'` | wrong file name or folder | build the path with `Path(__file__).resolve().parent` |
| `scaler.fit_transform(X)` on all rows before splitting | no error, but the test score is too optimistic | data leakage: the test rows influenced the scaler | split first, then fit on the training set only, ideally inside a pipeline |
| `confusion_matrix(y_pred, y_test)` | no error, but rows and columns are swapped | the actual values must come first | `confusion_matrix(y_test, y_pred)` |

---

## Summary

```python
# Regression metrics: actual values first, predictions second
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.metrics import root_mean_squared_error, r2_score

# Classification metrics
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay
confusion_matrix(y_test, y_pred)              # [[TN FP] [FN TP]]
classification_report(y_test, y_pred, target_names=["neg", "pos"])
proba = model.predict_proba(X_test)[:, 1]     # probability of class 1
custom_pred = (proba >= 0.2).astype(int)      # lower threshold: higher recall

# Preprocessing (fit on training data only)
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

preprocessor = ColumnTransformer([
    ("numeric", StandardScaler(), numeric_columns),
    ("categorical", OneHotEncoder(handle_unknown="ignore"), text_columns),
])
model = Pipeline([("preprocess", preprocessor), ("regressor", LinearRegression())])
model.fit(X_train, y_train)                   # fits every step on training data
model.predict(raw_new_data)                   # transforms, then predicts
model.named_steps["preprocess"]               # access a step by name

# Overfitting check: compare training and test scores
model.score(X_train, y_train), model.score(X_test, y_test)

# Cross-validation on the training set
from sklearn.model_selection import KFold, cross_val_score
folds = KFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(model, X_train, y_train, cv=folds, scoring="r2")
scores.mean(), scores.std()

# Save and load (only load files you trust; same library versions)
import joblib
joblib.dump(model, "model.joblib", compress=3)
model = joblib.load("model.joblib")
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A model has MAE = 10 lakh and RMSE = 30 lakh. Another has MAE = 12 lakh and RMSE = 14 lakh. What does the large gap between MAE and RMSE tell you about the first model?

**2.** An email spam filter has precision 0.99 and recall 0.60. Describe what users of this filter experience.

**3.** A decision tree scores R2 = 0.98 on the training set and 0.35 on the test set. What is happening, and what are two ways to reduce it?

**4.** Why must `StandardScaler` be fitted on the training data only, and how does a pipeline help?

**5.** Why is `OneHotEncoder` used for `city` instead of replacing the cities with the numbers 1 to 5?

<details>
<summary>Answers</summary>

1. The first model's errors are usually small but occasionally very large. Squaring gives large errors much more weight in RMSE. The second model's errors are more consistent.
2. When the filter moves an email to spam, it is almost always spam (high precision), so users rarely lose legitimate email. But it catches only 60 percent of spam (recall 0.60), so 4 in 10 spam emails still reach the inbox.
3. The tree is overfitting: it has memorised the training data, including its noise. Ways to reduce it: limit its depth with `max_depth`, choose hyperparameters with cross-validation, add better features, collect more data, or use a random forest.
4. If the scaler learns its mean and standard deviation from all the data, information from the test rows leaks into training and the test score becomes too optimistic. A pipeline fits every step on the training data only, both in `fit()` and inside each cross-validation fold, so this kind of leakage cannot happen by accident.
5. Integer codes imply an order and distances that do not exist, for example that city 4 is "twice" city 2. One-hot encoding gives each city its own 0/1 column, so the model learns a separate effect for each city without a false order.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
