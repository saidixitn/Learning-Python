# Day 25: Machine Learning with scikit-learn, Part 1

Machine learning is a way of building programs in which the rules are learned from data instead of written by hand. You provide examples whose correct answers are known, and a training algorithm finds the parameters that best map the inputs to those answers. This lesson covers the core ideas without heavy mathematics, then uses scikit-learn to train two models: a regression model that estimates flat prices and a classification model that identifies iris species. The workflow you practise here (choose features and a target, split the data, train, predict, evaluate) is the one used in most applied machine learning projects.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Explain the difference between writing rules by hand and learning them from data
- Identify the features and the target in a dataset
- Decide whether a problem is a regression problem or a classification problem
- Install scikit-learn and use its estimator pattern: create, `fit()`, `predict()`
- Explain why a test set is held out, and split data with `train_test_split()`
- Train a `LinearRegression` model and read its slope and intercept
- Train a `LogisticRegression` model and read predicted probabilities
- Evaluate a model against a baseline with mean absolute error, R2 and accuracy

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Traditional programming** | A person writes the rules and the computer applies them to input data | `area_sqft * 9000` |
| **Machine learning** (ML) | Building programs that learn patterns from examples instead of following hand-written rules | a price estimator trained on past sales |
| **Model** | The object that holds the learned pattern and produces predictions | `LinearRegression()` after training |
| **Training** (fitting) | The process in which a model learns its pattern from example data | `model.fit(X_train, y_train)` |
| **Prediction** | The output a trained model produces for new input | `model.predict(new_houses)` |
| **Supervised learning** | Machine learning from examples that include the correct answer | past sales with their prices |
| **Label** | The correct answer attached to one example | the sale price of one house |
| **Sample** | One example (one row) in a dataset | one house |
| **Feature** | An input column the model uses to make a prediction | `area_sqft` |
| **Target** | The column the model learns to predict | `price_lakh` |
| **Regression** | A supervised task in which the target is a number | predicting a price |
| **Classification** | A supervised task in which the target is a category | predicting spam or not spam |
| **Class** | One of the possible categories in a classification task | `setosa` |
| **Unsupervised learning** | Machine learning from examples without answers, to find structure such as groups | grouping customers by behaviour |
| **scikit-learn** | The standard Python library for classical machine learning; imported as `sklearn` | `import sklearn` |
| **Estimator** | Any scikit-learn object that learns from data with `fit()`; not the same as seaborn's `estimator=` argument (Day 23) | `LinearRegression()` |
| **Feature matrix** (`X`) | A two-dimensional table of features, one row per sample | `houses[["area_sqft"]]` |
| **Target vector** (`y`) | A one-dimensional column of target values, one per sample | `houses["price_lakh"]` |
| **Training set** | The part of the data the model learns from | 400 of 500 houses |
| **Test set** | The part of the data held back to check the model on unseen examples | 100 of 500 houses |
| **Generalisation** | A model's ability to perform well on data it has not seen | good results on the test set |
| **`random_state`** | An argument that fixes the random choices, so results are reproducible | `random_state=42` |
| **Stratified split** | A split that keeps the same class proportions in the training and test sets | `stratify=y` |
| **Linear regression** | A regression model that fits a straight-line relationship between features and target | `LinearRegression()` |
| **Coefficient** | The learned weight of one feature; for one feature it is the slope of the line | `model.coef_` |
| **Intercept** | The prediction when every feature is zero | `model.intercept_` |
| **Fitted attribute** | A value learned during training; its name ends in an underscore | `coef_`, `intercept_` |
| **Logistic regression** | A classification model that predicts the probability of each class | `LogisticRegression()` |
| **Predicted probability** | The model's estimated chance that a sample belongs to each class | `predict_proba()` |
| **Error** (residual) | The difference between the actual value and the predicted value | `actual - predicted` |
| **Baseline** | A trivial prediction rule that ignores the features, used as the minimum standard a model must beat | always predict the average price |
| **Mean absolute error** (MAE) | The average size of the errors, ignoring their sign | `36.0` lakh |
| **R2 score** | How much of the spread in the target the model explains; 1 is perfect, 0 is no better than the average | `model.score(X_test, y_test)` |
| **Accuracy** | The fraction of predictions that are correct | 36 correct of 38 is `0.947` |

Terms used from earlier lessons (not redefined here): DataFrame, Series and `groupby` (Days 20 and 21), NumPy array and seeded random generator (Days 18 and 19), virtual environment and `pip` (Day 12).

## Recall

1. What is the difference between `df["price"]` and `df[["price"]]`?
2. Why do you pass a seed, as in `np.random.default_rng(42)`?
3. What does `houses.groupby("city")["price_lakh"].mean()` return?

<details>
<summary>Answers</summary>

1. `df["price"]` returns a Series (one-dimensional). `df[["price"]]` returns a one-column DataFrame (two-dimensional). This matters today.
2. The seed fixes the random numbers, so the program gives the same results every time it runs.
3. A Series with one average price per city, indexed by city name.

</details>

---

## 1. What Machine Learning Is

In **traditional programming**, a developer writes the rules and the computer applies them to input data. The function below encodes one such rule for the price of a flat:

![Traditional programming: hand-written rules and input data go into a program, which produces answers. Machine learning: input data and the known answers go into training, which produces the rules in the form of a model.](images/ml-vs-rules.svg)

```python
def estimate_price_rule(area_sqft):
    """A rule written by a person: Rs. 9,000 per square foot."""
    price_rupees = area_sqft * 9000
    return price_rupees / 100_000      # convert rupees to lakh

print(estimate_price_rule(1000))
print(estimate_price_rule(1500))
```

Output:

```
90.0
135.0
```

The function runs, but the rate of Rs. 9,000 per square foot is an assumption. It ignores the city, the age of the building and everything else that affects the price. Choosing better numbers by hand would mean studying hundreds of past sales, and the rule would need revising whenever the market changed.

**Machine learning** (ML) reverses the process. You supply past examples together with their correct answers, and a training algorithm finds the numbers that fit them best:

| Approach | You provide | The computer produces |
|---|---|---|
| Traditional programming | rules and input data | answers |
| Machine learning | input data and the correct answers | the rules (a model) |

The result is a **model**: an object that stores the learned parameters and uses them to produce outputs. Finding those parameters from data is called **training** or **fitting**. Applying the trained model to new input is called **prediction**. Because the parameters come from data, the model can be retrained when new data arrives, without anyone rewriting the rules.

Typical applications:

- A food delivery app estimates the delivery time before you place an order.
- An email service moves suspicious messages to the spam folder.
- A bank flags a card payment that does not match your usual spending.
- A UPI app suggests the contact you are most likely to pay next.

---

## 2. Installing scikit-learn

**scikit-learn** is the standard Python library for classical machine learning: models such as linear regression, logistic regression, decision trees and clustering, as opposed to deep learning (neural networks), which uses libraries such as PyTorch. It provides ready-made models, tools to split and prepare data, and functions to measure results. All models share the same method names (`fit()`, `predict()`, `score()`), so code written for one model works with another after a one-line change.

Activate your virtual environment (Day 12), then install a fixed version:

```
python -m pip install scikit-learn==1.10.0
```

pip also installs its dependencies, such as NumPy and SciPy. This lesson also uses pandas and Matplotlib from earlier days. Add `scikit-learn==1.10.0` to your `requirements.txt`.

The package is installed as `scikit-learn` but imported as `sklearn`:

```python
import sklearn

print(sklearn.__version__)
```

Output:

```
1.10.0
```

Notes:

- `import scikit-learn` is a `SyntaxError`, because a name cannot contain a hyphen.
- Do not run `pip install sklearn`. That is an old placeholder package, not the library.
- `ModuleNotFoundError: No module named 'sklearn'` means your virtual environment is not active, or the library is in a different environment.

---

## 3. Features, Target and Samples

The main dataset today is `datasets/house_prices.csv`: 500 flats from five Indian cities, each with its sale price in lakh. Create `my-code/house_model.py`. Sections 3 to 7 add to this one file; run it after each section.

![The first three rows of the house table. The five feature columns, area_sqft, bedrooms, bathrooms, age_years and parking, form X. The shaded price_lakh column is the target y. Each row, one flat, is one sample.](images/features-target.svg)

The `datasets/` folder is at the root of the repository, three folders above your script. Build the path from the script's own location, as on Day 22:

```python
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"
houses = pd.read_csv(DATA_PATH)

print(houses.shape)
print(houses.head().to_string())
```

Output:

```
(500, 9)
        city locality_type  area_sqft  bedrooms  bathrooms  age_years  parking      furnishing  price_lakh
0       Pune       Central       1230         3          3          4        0       Furnished       117.0
1     Mumbai      Suburban       1720         3          3         13        1       Furnished       241.0
2  Bengaluru     Outskirts       1140         2          2          9        2     Unfurnished        67.0
3     Mumbai       Central       1460         3          3         16        1  Semi-furnished       317.8
4       Pune       Central        570         1          2         11        1       Furnished        54.4
```

How it works:

- `__file__` holds the path of the running script. `.resolve()` makes it a full path.
- `.parents[3]` is the repository root (`my-code`, then the day folder, then the week folder, then the root). The script finds the dataset from any folder.
- `.to_string()` prints every column. Without it, pandas may hide columns behind `...` in a narrow terminal.

### Samples, features and target

A **sample** is one example in the dataset, stored as one row: here, one flat. Each column used for modelling has one of two roles.

- A **feature** is an input the model uses to make a prediction. It must be known before the answer is known, such as `area_sqft` or `age_years`.
- The **target** is the value the model learns to predict: `price_lakh`.

The known price of each past sale is its **label**: the correct answer for that example. **Supervised learning** is machine learning from labelled examples. During training, the model's outputs are compared with the labels and its parameters are adjusted to reduce the difference.

scikit-learn takes the features and the target as two separate objects:

```python
feature_columns = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking"]
X = houses[feature_columns]
y = houses["price_lakh"]

print(type(X).__name__, X.shape)
print(type(y).__name__, y.shape)
```

Output:

```
DataFrame (500, 5)
Series (500,)
```

- `X` is the **feature matrix**: a two-dimensional table with one row per sample and one column per feature.
- `y` is the **target vector**: a one-dimensional column with one value per sample.
- The names follow mathematical notation: a capital letter for a matrix, a lowercase letter for a vector. The scikit-learn documentation and most ML code use `X` and `y`.
- `city`, `locality_type` and `furnishing` are left out for now because they contain text, and these models accept only numbers. Day 26 shows how to encode text as numbers.

### Regression or classification

The type of the target determines the type of problem.

| Problem | Features | Target | Task |
|---|---|---|---|
| Estimate a flat's price | area, bedrooms, age, city | price in lakh | **Regression** |
| Estimate a food delivery time | distance, hour, restaurant load | minutes | Regression |
| Filter email | words, sender, links | spam or not spam | **Classification** |
| Approve a loan | income, existing loans, credit history | repay or default | Classification |
| Identify a flower | petal and sepal measurements | species name | Classification |

- **Regression** is a supervised task in which the target is a continuous number, such as 54.4, 241.0 or any value in between.
- **Classification** is a supervised task in which the target is one of a fixed set of categories, called **classes**. The answer is "spam" or "not spam", never something in between.

A third family, **unsupervised learning**, works with data that has no labels and looks for structure, for example groups of customers with similar purchasing behaviour. This course covers supervised learning, which is the most common kind in practice.

---

## 4. Training Set and Test Set

A model can fit its training examples closely, even memorise them, and still perform poorly on new data. What matters in practice is **generalisation**: how well the model performs on data it has not seen. To measure it, you split the data before training:

![train_test_split divides the rows: 80 percent for training, which the model learns from with fit, and 20 percent for testing, which it never sees until you score it.](images/train-test.svg)

- The **training set** is the part of the data the model learns from.
- The **test set** is the part held back until training is finished and used only to evaluate the model.

The test set stands in for future data, so its score estimates how the model will perform once it is in use.

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training rows:", len(X_train))
print("Test rows    :", len(X_test))
print("First 5 training row labels:", X_train.index[:5].tolist())
```

Output:

```
Training rows: 400
Test rows    : 100
First 5 training row labels: [249, 433, 19, 322, 332]
```

How it works:

- `train_test_split()` shuffles the rows, then cuts them in two. `test_size=0.2` puts 20 percent of the rows (100) in the test set.
- It returns four objects in a fixed order: training features, test features, training target, test target. Unpacking them in a different order pairs the wrong objects, so keep this order exactly.
- **`random_state`** fixes the shuffle, in the same way as the NumPy seed on Day 19. With `random_state=42` you get the same split on every run, so others can reproduce your results. The value 42 has no special meaning.
- The row labels `[249, 433, 19, ...]` show the shuffle. Without shuffling, the test set would be the last 100 rows of the file, which are not representative if the file is sorted, for example by city or date.

The rule: **the model must never learn from the test set.** Train on the training set and use the test set only for measurement.

---

## 5. Your First Model: Linear Regression with One Feature

![The trained model is a straight line: price = -7.02 + 0.0983 times area. The intercept, -7.02 lakh, is where the line meets an area of 0. The slope, 0.0983 lakh per square foot, is how much the price rises for each extra square foot. Reading the line at 1,200 square feet gives 110.9 lakh; at 800 it gives 71.6 and at 1,600 it gives 150.2.](images/line-model.svg)

**Linear regression** is a model that predicts the target as a weighted sum of the features plus a constant. With one feature, this is the equation of a straight line:

```
predicted price = intercept + slope * area
```

- The **slope**, called the **coefficient**, is how much the price rises for each extra square foot.
- The **intercept** is the prediction when the area is zero.

Training chooses the slope and intercept that minimise the sum of the squared errors on the training data, a method called least squares. scikit-learn performs this calculation inside `fit()`.

Every scikit-learn model is an **estimator**: an object that learns from data through its `fit()` method. (This is unrelated to the seaborn `estimator=` argument of Day 23.) The pattern is the same for every model: create the object, call `fit()` to train it, then call `predict()` to use it.

```python
from sklearn.linear_model import LinearRegression

area_model = LinearRegression()
area_model.fit(X_train[["area_sqft"]], y_train)

print(f"Slope    : {area_model.coef_[0]:.4f} lakh per sq ft")
print(f"Intercept: {area_model.intercept_:.2f} lakh")
```

Output:

```
Slope    : 0.0983 lakh per sq ft
Intercept: -7.02 lakh
```

How it works:

- `LinearRegression()` creates an untrained model with no learned parameters.
- `fit(X, y)` trains it. Note the double brackets in `X_train[["area_sqft"]]`: the features must be a two-dimensional table, even when there is only one feature. Single brackets give a Series and raise a `ValueError`.
- After training, the model has **fitted attributes**: `coef_` holds one coefficient per feature and `intercept_` holds the intercept. By scikit-learn convention, a trailing underscore marks a value learned during `fit()`.
- A slope of 0.0983 lakh per square foot is Rs. 9,830 per square foot. The model derived it from 400 sales instead of relying on an assumed rate of 9,000.
- The intercept is negative. A flat of zero square feet does not exist, so the intercept has no practical meaning here; it only positions the line.

### Making predictions

![The estimator pattern. LinearRegression() creates an untrained model with no fitted attributes. fit() learns from the 400 training flats and stores the fitted attributes coef_ 0.0983 and intercept_ -7.02. predict() applies them to new areas of 800, 1,200 and 1,600 square feet and returns 71.6, 110.9 and 150.2 lakh.](images/fit-predict.svg)

```python
new_houses = pd.DataFrame({"area_sqft": [800, 1200, 1600]})
print(area_model.predict(new_houses).round(1))
```

Output:

```
[ 71.6 110.9 150.2]
```

`predict()` returns a NumPy array with one prediction per row. The new data must have the same column names as the training data.

A prediction is the line equation evaluated at the given area. You can confirm this by hand:

```python
slope = area_model.coef_[0]
intercept = area_model.intercept_
print(round(intercept + slope * 1200, 1))
```

Output:

```
110.9
```

### Seeing the line

Plotting the training data together with the fitted line shows how well a straight line describes it. Add this code to the script (charts are covered on Day 22):

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(X_train["area_sqft"], y_train, alpha=0.5, label="Training houses")

line_x = pd.DataFrame({"area_sqft": [400, 2000]})
ax.plot(line_x["area_sqft"], area_model.predict(line_x), color="red", linewidth=2,
        label="Fitted line")

ax.set_xlabel("Area (sq ft)")
ax.set_ylabel("Price (lakh)")
ax.set_title("House price against area, with the fitted line")
ax.legend()
fig.savefig("area_vs_price.png", dpi=100, bbox_inches="tight")
```

![Scatter plot of house price against area for 400 training houses, with a red fitted line rising from about 32 lakh at 400 sq ft to about 190 lakh at 2,000 sq ft](images/area_vs_price.png)

The line captures the overall trend: larger flats cost more. Many points, however, lie far above it. A 1,500 sq ft flat can cost 100 lakh or 340 lakh, and area alone cannot account for that difference. Section 7 identifies the cause.

---

## 6. Using Several Features

Price depends on more than area. Train a second model on all five numeric features:

```python
model = LinearRegression()
model.fit(X_train, y_train)

for name, coef in zip(feature_columns, model.coef_):
    print(f"{name:<10} {coef:>8.3f}")
print(f"intercept  {model.intercept_:>8.3f}")
```

Output:

```
area_sqft     0.119
bedrooms    -11.771
bathrooms     3.311
age_years    -0.961
parking      11.798
intercept    -9.378
```

With several features, the prediction is the intercept plus one term per feature:

```
price = -9.378 + 0.119 * area - 11.771 * bedrooms + 3.311 * bathrooms - 0.961 * age + 11.798 * parking
```

Each coefficient is the change in the prediction for a one-unit increase in that feature, **with all other features held constant**:

- `area_sqft 0.119`: one extra square foot adds about 0.119 lakh.
- `age_years -0.961`: each extra year of age lowers the estimate by about one lakh.
- `bedrooms -11.771`: the negative sign looks wrong, but it has a reason. With the area held constant, an extra bedroom means the same floor space divided into smaller rooms.

Features that rise together, such as area and bedrooms, are called correlated features, and the model can split their effect between them in ways that are hard to interpret. A model that lacks important information can also learn misleading coefficients. Treat coefficients as a description of what this model learned, not as facts about the property market.

### Comparing predictions with actual prices

```python
predictions = model.predict(X_test)

test_rows = X_test.index[:5]
comparison = pd.DataFrame({
    "city": houses.loc[test_rows, "city"],
    "actual": y_test.iloc[:5],
    "predicted": predictions[:5].round(1),
})
print(comparison)
```

Output:

```
          city  actual  predicted
361  Hyderabad    36.6       56.2
73      Mumbai   172.1      101.1
374  Hyderabad    74.9       92.0
155    Chennai    61.0       64.0
104     Mumbai   173.3      101.2
```

Some predictions are close (Chennai: 61.0 actual, 64.0 predicted). Both Mumbai flats are about 70 lakh too low. Inspect individual predictions as well as summary numbers: a pattern in the errors usually points to information the model is missing.

---

## 7. Evaluating a Regression Model

### Errors, the baseline and MAE

The **error** (or residual) of one prediction is `actual - predicted`. The **mean absolute error** (MAE) is the average of the absolute values of all errors. Taking absolute values stops positive and negative errors from cancelling out. MAE is expressed in the same unit as the target, here lakh, which makes it straightforward to report.

![The first five test flats: Hyderabad actual 36.6, predicted 56.2, error -19.6; Mumbai 172.1 and 101.1, error 71.0; Hyderabad 74.9 and 92.0, error -17.1; Chennai 61.0 and 64.0, error -3.0; Mumbai 173.3 and 101.2, error 72.1. Taking the absolute value of each error and averaging over all 100 test flats gives the model MAE of 36.0 lakh, against 44.2 lakh for the baseline that always predicts the training mean.](images/errors-mae.svg)

An MAE has little meaning on its own. Compare it with a **baseline**: a trivial prediction rule that ignores the features, here always predicting the average training price. A model is useful only if it beats the baseline.

```python
import numpy as np

errors = y_test - predictions
mae = np.abs(errors).mean()
print(f"Model MAE   : {mae:.1f} lakh")

baseline = np.full(len(y_test), y_train.mean())
baseline_mae = np.abs(y_test - baseline).mean()
print(f"Baseline MAE: {baseline_mae:.1f} lakh")
```

Output:

```
Model MAE   : 36.0 lakh
Baseline MAE: 44.2 lakh
```

How it works:

- `y_test - predictions` subtracts element by element (Day 18) and gives 100 errors.
- `np.full(len(y_test), y_train.mean())` makes an array of 100 copies of the average training price. The baseline uses the **training** average, because the test prices are meant to be unknown.
- On average the model is off by 36.0 lakh and the baseline by 44.2 lakh. The model is better, but only moderately.

### The R2 score

The **R2 score** (coefficient of determination, read "R squared") is the proportion of the variation in the target that the model explains. It compares the model's squared errors with those of always predicting the mean, so it has no unit and can be compared across datasets.

![The R2 scale. Below 0 is worse than the baseline. 0 is the baseline that always predicts the average. 1.0 is perfect, and 0.8 or more is usually strong. The one-feature model scores 0.232 and the five-feature model 0.245, both far from strong. On Day 26, adding the city lifts R2 above 0.8.](images/r2-scale.svg)

| R2 | Meaning |
|---|---|
| 1.0 | perfect predictions |
| 0.8 | explains 80 percent of the spread; usually a strong model |
| 0.0 | no better than always predicting the average (the baseline) |
| below 0 | worse than the baseline |

Every scikit-learn regression model has a `score()` method that returns R2:

```python
print(f"R2 (one feature)  : {area_model.score(X_test[['area_sqft']], y_test):.3f}")
print(f"R2 (five features): {model.score(X_test, y_test):.3f}")
```

Output:

```
R2 (one feature)  : 0.232
R2 (five features): 0.245
```

Both models explain only about a quarter of the variation, and the four extra features added almost nothing. Some important information is missing from the features.

### Finding what is missing

In Section 6 the largest errors were for Mumbai flats. Check the average price per city (Day 21):

![Mean price by city: Hyderabad 74.2 lakh, Chennai 75.8, Pune 79.4, Bengaluru 90.3 and Mumbai 189.2, more than twice any other city. The model receives only the five numeric columns, so it cannot see the city and gives a Mumbai flat and a Hyderabad flat of the same size the same estimate.](images/city-gap.svg)

```python
print(houses.groupby("city")["price_lakh"].mean().round(1).sort_values())
```

Output:

```
city
Hyderabad     74.2
Chennai       75.8
Pune          79.4
Bengaluru     90.3
Mumbai       189.2
Name: price_lakh, dtype: float64
```

The average Mumbai flat costs more than twice as much as the average in any other city. The model does not receive the city, so it gives a 1,200 sq ft flat in Mumbai and one in Hyderabad the same estimate. That explains the low R2. On Day 26 you will encode `city` as numbers (one-hot encoding), and R2 rises from 0.245 to above 0.8.

The general point: **a model can learn only from the information in its features.** In practice, better features usually improve results more than a more complex model does.

---

## 8. Classification with Logistic Regression

For classification, this section uses the iris dataset, which ships with scikit-learn. It contains 150 iris flowers from three species, with four measurements each. The task is to predict the species from the measurements.

![A new flower with measurements 5.0, 3.4, 1.5 and 0.2 goes into predict_proba. It gives one probability per class: setosa 0.972, versicolor 0.028 and virginica 0.000. The model predicts the class with the highest probability, setosa.](images/predict-proba.svg)

Create a new file, `my-code/iris_classifier.py`:

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

iris = load_iris(as_frame=True)
X_iris = iris.data
y_iris = iris.target

print(X_iris.shape)
print(X_iris.head(3).to_string())
print(iris.target_names.tolist())
print(y_iris.value_counts().sort_index().to_dict())
```

Output:

```
(150, 4)
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
['setosa', 'versicolor', 'virginica']
{0: 50, 1: 50, 2: 50}
```

How it works:

- `load_iris(as_frame=True)` returns pandas objects: `iris.data` is a DataFrame of features and `iris.target` is a Series of class numbers.
- The three **classes** are stored as 0, 1 and 2. `iris.target_names` gives their names: 0 is `setosa`, 1 is `versicolor`, 2 is `virginica`.
- Each class has 50 samples.

### Training and predicting

**Logistic regression** is a classification model, despite its name. It computes a weighted sum of the features for each class, converts the results into probabilities between 0 and 1, and predicts the class with the highest probability. It follows the same create, `fit()`, `predict()` pattern as `LinearRegression`.

```python
from sklearn.linear_model import LogisticRegression

Xi_train, Xi_test, yi_train, yi_test = train_test_split(
    X_iris, y_iris, test_size=0.25, random_state=42, stratify=y_iris
)

classifier = LogisticRegression()
classifier.fit(Xi_train, yi_train)

iris_predictions = classifier.predict(Xi_test)
print(iris_predictions[:10])
print(yi_test.to_numpy()[:10])
```

Output:

```
[0 1 1 1 0 1 2 2 2 2]
[0 1 1 1 0 1 2 2 2 2]
```

How it works:

- `stratify=y_iris` makes a **stratified split**: both sets keep the same proportion of each class as the full data. Without it, a random split could leave very few flowers of one species in the test set. Use `stratify` for classification splits.
- The first line shows the predicted classes and the second the true classes. The first ten match.

### Measuring accuracy

![Accuracy compares predictions with the true classes position by position. The first ten predictions, 0 1 1 1 0 1 2 2 2 2, equal the first ten true classes, so the comparison gives True ten times. Over all 38 test flowers, 36 comparisons are True and 2 are False, and the mean of the Booleans is 36 / 38 = 0.947.](images/accuracy-compare.svg)

**Accuracy** is the fraction of predictions that are correct. It is the basic evaluation measure for classification.

```python
accuracy = (iris_predictions == yi_test).mean()
print(f"Accuracy (by hand): {accuracy:.3f}")
print(f"Accuracy (score)  : {classifier.score(Xi_test, yi_test):.3f}")
print("Correct:", (iris_predictions == yi_test).sum(), "of", len(yi_test))
```

Output:

```
Accuracy (by hand): 0.947
Accuracy (score)  : 0.947
Correct: 36 of 38
```

- `iris_predictions == yi_test` compares element by element and gives `True` or `False` for each flower (Day 18). `True` counts as 1 and `False` as 0, so the mean is the fraction correct.
- For classifiers, `score()` returns accuracy. For regression models, it returns R2.
- 36 of 38 test flowers are classified correctly. Accuracy is straightforward to interpret, but it can mislead when one class is much more common than the others; Day 26 covers such cases.

### Predicted probabilities

```python
new_flower = pd.DataFrame([[5.0, 3.4, 1.5, 0.2]], columns=X_iris.columns)

print(iris.target_names[classifier.predict(new_flower)[0]])
probabilities = classifier.predict_proba(new_flower)[0]
for name, probability in zip(iris.target_names, probabilities):
    print(f"{name:<11} {probability:.3f}")
```

Output:

```
setosa
setosa      0.972
versicolor  0.028
virginica   0.000
```

- `predict_proba()` returns the **predicted probability** of each class, one row per sample. Each row adds up to 1.
- `[0]` selects the first (and only) row.
- The model gives setosa a probability of 0.972. In production systems the probability is often more useful than the predicted class, because it lets you set thresholds. For example, a bank may approve a loan automatically above 0.95 and send cases between 0.6 and 0.95 to a person for review.

---

## 9. The Complete Workflow

Supervised learning projects follow the same six steps:

| Step | Action | Code |
|---|---|---|
| 1 | Load the data | `pd.read_csv(...)` |
| 2 | Choose the features and the target | `X = df[features]`, `y = df[target]` |
| 3 | Split into training and test sets | `train_test_split(X, y, test_size=0.2, random_state=42)` |
| 4 | Train the model on the training set | `model.fit(X_train, y_train)` |
| 5 | Evaluate on the test set and compare with a baseline | `model.score(X_test, y_test)` |
| 6 | Predict for new data | `model.predict(new_data)` |

The script below, `my-code/price_estimator.py`, implements the whole workflow. A property website could use a script of this kind to show an estimate next to each new listing.

```python
"""Estimate prices for new property listings with linear regression."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

DATA_PATH = Path(__file__).resolve().parents[3] / "datasets" / "house_prices.csv"
FEATURES = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking"]
TARGET = "price_lakh"

# 1. Load the data and choose features and target
houses = pd.read_csv(DATA_PATH)
X = houses[FEATURES]
y = houses[TARGET]

# 2. Hold out a test set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Train the model on the training set only
model = LinearRegression()
model.fit(X_train, y_train)

# 4. Evaluate on the test set and compare with a baseline
predictions = model.predict(X_test)
model_mae = np.abs(y_test - predictions).mean()
baseline_mae = np.abs(y_test - y_train.mean()).mean()
print(f"Test MAE: {model_mae:.1f} lakh (baseline {baseline_mae:.1f} lakh)")
print(f"Test R2 : {model.score(X_test, y_test):.3f}")

# 5. Predict for new listings
new_listings = pd.DataFrame({
    "area_sqft": [650, 1100, 1650],
    "bedrooms": [1, 2, 3],
    "bathrooms": [1, 2, 3],
    "age_years": [15, 5, 0],
    "parking": [0, 1, 2],
})
new_listings["estimate_lakh"] = model.predict(new_listings).round(1)
print(new_listings.to_string(index=False))
```

Output:

```
Test MAE: 36.0 lakh (baseline 44.2 lakh)
Test R2 : 0.245
 area_sqft  bedrooms  bathrooms  age_years  parking  estimate_lakh
       650         1          1         15        0           45.2
      1100         2          2          5        1          111.8
      1650         3          3          0        2          185.5
```

Notes:

- The constants `DATA_PATH`, `FEATURES` and `TARGET` are defined in capitals at the top. To try a different set of features, you change one line.
- `np.abs(y_test - y_train.mean())` does not need `np.full()`: the single number is subtracted from every element (broadcasting, Day 19).
- `predict()` runs before the `estimate_lakh` column is added, so the model gets exactly the five columns it was trained on.
- A finished script has all imports at the top. Earlier sections added imports where first needed, to keep each step clear.

---

## 10. Mistakes to Avoid

These mistakes produce no error message. The code runs and the numbers look plausible, but the conclusions are wrong. They are a common reason why a model that performed well in development fails in production.

| Mistake | Why it is a problem | What to do instead |
|---|---|---|
| Evaluating on the training data | The model has seen those answers, so the score is too high | Always report the score on the test set |
| No baseline | A score of "MAE 36" means nothing on its own | Compare with the average (regression) or the most common class (classification) |
| No `random_state` | Every run gives a different split and different numbers | Set `random_state` in every function that has one |
| Using the test set to make decisions, then reporting its score | The test set is no longer unseen, so its score is too high | Keep the test set for the final check; Day 26 shows cross-validation for decisions |
| Trusting one summary number | An average can hide a group the model handles badly, such as Mumbai | Look at individual predictions and the largest errors |
| Treating a prediction as a fact | Every prediction has an error; MAE tells you its typical size | Report estimates with their typical error, for example "111.8 lakh, typically within 36 lakh" |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `model.fit(houses["area_sqft"], y)` | `ValueError: Expected a 2-dimensional container but got <class 'pandas.Series'> instead. ...` | single brackets give a one-dimensional Series | use double brackets: `houses[["area_sqft"]]` |
| `model.fit(houses[["city"]], y)` | `ValueError: could not convert string to float: 'Pune'` | the features contain text | use numeric columns only; encode text on Day 26 |
| `LinearRegression().predict(X_test)` | `sklearn.exceptions.NotFittedError: This LinearRegression instance is not fitted yet. Call 'fit' with appropriate arguments before using this estimator.` | `predict()` was called before `fit()` | call `model.fit(X_train, y_train)` first |
| `model.fit(X_train, y_test)` | `ValueError: Found input variables with inconsistent numbers of samples: [400, 100]` | features and target from different parts of the split | pair `X_train` with `y_train` and `X_test` with `y_test` |
| `model.predict([[1000]])` after fitting on a DataFrame | `UserWarning: X does not have valid feature names, but LinearRegression was fitted with feature names` | a plain list has no column names | pass a DataFrame with the same column names as in training |
| `model.predict(pd.DataFrame({"area": [1000]}))` | `ValueError: The feature names should match those that were passed during fit.` | the column name differs from the training data | use exactly the training column names, here `area_sqft` |
| fitting with a missing value in `X` | `ValueError: Input X contains NaN.` | `LinearRegression` cannot handle missing values | clean the data first with pandas (Day 21) |
| `from sklearn import LinearRegression` | `ImportError: cannot import name 'LinearRegression' from 'sklearn'` | models live in submodules | `from sklearn.linear_model import LinearRegression` |
| `import scikit-learn` | `SyntaxError: invalid syntax` | the import name is different from the package name | `import sklearn` |

---

## Summary

```python
# Install (inside the active virtual environment)
# python -m pip install scikit-learn==1.10.0

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.datasets import load_iris

X = df[["feature_1", "feature_2"]]          # feature matrix: 2-D, double brackets
y = df["target"]                            # target vector: 1-D

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42    # add stratify=y for classification
)

model = LinearRegression()                  # 1. create
model.fit(X_train, y_train)                 # 2. train on the training set only
predictions = model.predict(X_test)         # 3. predict
model.coef_, model.intercept_               # fitted attributes (end in _)

mae = np.abs(y_test - predictions).mean()   # mean absolute error
baseline_mae = np.abs(y_test - y_train.mean()).mean()
model.score(X_test, y_test)                 # R2 for regression models

clf = LogisticRegression()                  # classification
clf.fit(X_train, y_train)
clf.predict(X_test)                         # predicted classes
clf.predict_proba(X_test)                   # one probability per class
clf.score(X_test, y_test)                   # accuracy for classifiers
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A food delivery company wants to predict whether an order will arrive late (yes or no). Is this regression or classification? What could the features be?

**2.** Why is `X` written as `houses[["area_sqft"]]` and not `houses["area_sqft"]`?

**3.** A model scores R2 = 0.99 on the training set and R2 = 0.40 on the test set. Which number describes how the model will perform on new data, and why?

**4.** What does `random_state=42` do in `train_test_split()`, and why does it matter?

**5.** A regression model has a test MAE of 12 lakh. Predicting the average training price for every flat gives an MAE of 11 lakh. What can you conclude?

<details>
<summary>Answers</summary>

1. Classification, because the target is one of two categories (late or on time). Possible features: distance, time of day, day of the week, number of orders the restaurant is preparing, weather and the number of available delivery partners.
2. scikit-learn expects the features as a two-dimensional table. Double brackets return a DataFrame with one column (2-D); single brackets return a Series (1-D), which raises a `ValueError`.
3. The test score, 0.40. The model saw the training data, so the training score is too high. The test set stands in for new data. The large gap also indicates that the model has memorised the training data instead of learning a pattern that generalises.
4. It fixes the shuffle, so the split is the same every run. Without it, results change each run and cannot be reproduced or compared fairly.
5. The model is worse than the baseline. It has learned nothing useful, so do not use it. Check the features, the data and the code.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
