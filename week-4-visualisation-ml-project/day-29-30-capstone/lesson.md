# Days 29-30: Capstone Project - Used Car Price Estimator

This capstone combines everything from the course into one complete project: you load a real-looking dataset, clean it with pandas, answer questions about it with charts, train and evaluate a scikit-learn model, serve the model through a FastAPI endpoint, protect it with tests, and publish it on GitHub with a clear README. The result is a portfolio project: a public repository that shows an employer you can take a problem from raw data to a working, tested service. This guide explains what to build, in what order, and why. It deliberately does not contain the solution code. The practice file breaks the work into milestones with hints. Plan for two sessions of about three hours each, and expect the second day to take longer than you think.

**Time:** two days, about 3 hours each

## Objectives

By the end of these two days you will be able to:

- Turn a business request into a problem statement with a measurable success metric
- Organise a data project into a clear folder structure that runs from the command line
- Clean a dataset with documented, justified decisions
- Use exploratory charts to answer specific questions before modelling
- Compare a baseline, a linear model and a random forest inside leak-free pipelines
- Apply the same feature engineering in training and in serving
- Serve a saved model through a validated FastAPI endpoint
- Test both the data cleaning and the API with `pytest`
- Write a README that lets a stranger understand, install and run your project
- Explain your project and its limitations in an interview

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Capstone project** | A final project that combines the skills of a whole course into one piece of work | this estimator |
| **Portfolio project** | A public project that demonstrates your skills to employers | a GitHub repository with a README |
| **Problem statement** | One or two sentences that state who needs what, from which inputs, and how success is measured | "Suggest a fair price from 8 car details, within Rs. 80,000 on average" |
| **Success metric** | The number you agree in advance to judge the result by | MAE in lakh |
| **Data dictionary** | A table that describes every column of a dataset: name, type and meaning | the table in Section 2 |
| **`DummyRegressor`** | A scikit-learn model that ignores the features and predicts a constant, such as the mean | `DummyRegressor()` |
| **Feature engineering** | Creating new input columns from existing ones so the model can learn a pattern more easily | `car_age` from `model_year` |
| **Training-serving skew** | A difference between how data is prepared in training and in the live service, which causes wrong predictions | the API forgets to compute `car_age` |
| **Ensemble** | A model that combines the predictions of several models | a random forest |
| **`SimpleImputer`** | A scikit-learn transformer that fills missing values with a statistic learned from the training data | `SimpleImputer(strategy="median")` |
| **Project root** | The top folder of a project, from which every command is run | `used-car-price-estimator/` |
| **Model artifact** | The saved file of a trained model and the information needed to use it | `car_price_model.joblib` |
| **Reproducibility** | The property that someone else can run your project and get the same results | fixed `random_state`, pinned versions |
| **`Literal` type** | A type hint that allows only specific listed values | `Literal["Manual", "Automatic"]` |
| **README** | The front page of a repository: what the project does, how to set it up, how to run it | `README.md` |

Terms used from earlier days: baseline, train/test split, `LinearRegression`, MAE and R2 (Day 25); `Pipeline`, `ColumnTransformer`, one-hot encoding, `StandardScaler`, RMSE, cross-validation, data leakage, decision tree and random forest (Day 26); `.gitignore`, `requirements.txt` and `python -m` (Day 12); response model and `TestClient` (Day 27).

## Recall

1. Why must the imputer and the scaler be inside the `Pipeline`, instead of being applied to the whole dataset before splitting?
2. What does `OneHotEncoder(handle_unknown="ignore")` do when it meets a category it did not see in training?
3. In FastAPI, what is the purpose of a response model?

<details>
<summary>Answers</summary>

1. Their statistics (the median, the mean and the standard deviation) must be learned from the training data only. Fitting them on all the data leaks test information into training, which is data leakage (Day 26), and makes the test score too optimistic.
2. It encodes the unknown category as all zeros instead of raising an error, so the model can still predict (Day 26).
3. It validates and filters what the endpoint returns, and documents the output on `/docs` (Day 27).

</details>

---

## 1. The Problem

Real projects start with a request, not with a dataset. Here is yours:

> A used car marketplace wants to show sellers a suggested price when they list a car. Sellers enter eight details about the car. The suggestion must be close enough to be useful, and the marketplace's mobile app must be able to request it over HTTP.

Before writing code, turn the request into a **problem statement**: who needs what, from which inputs, and how success is measured.

> Predict the listing price of a used car, in lakh rupees, from its brand, model year, kilometres driven, fuel type, transmission, number of owners, city and engine size. Serve the prediction through an HTTP API. Success: a mean absolute error of at most Rs. 0.8 lakh (Rs. 80,000) on unseen test data, and clearly better than a baseline.

This is a **supervised regression** problem (Day 25): the target, `price_lakh`, is a number, and you have examples with known prices to learn from.

The **success metric** is MAE, because it is easy to explain to a non-technical person: "on average, the suggestion is within Rs. 80,000 of the actual price". You will also report RMSE and R2.

| Level | Test MAE | Test R2 | Meaning |
|---|---|---|---|
| Minimum | at most 1.3 lakh | at least 0.75 | the model has learned the main patterns |
| Strong | at most 0.8 lakh | at least 0.90 | good enough to show sellers |

These targets are realistic. A reference solution built with the settings in this guide reached them (see Section 10).

---

## 2. The Dataset

The data is in `datasets/used_cars.csv` in the course repository. It contains 600 listings from nine Indian cities, priced as of 2025. The listings are synthetic, generated for this course, but they follow realistic price patterns. Like real data, the file has problems that you must find and fix.

Data dictionary:

| Column | Type | Meaning |
|---|---|---|
| `brand` | text | car maker, one of 10 |
| `model_year` | integer | year of manufacture, 2008 to 2024 |
| `km_driven` | number | total kilometres driven |
| `fuel_type` | text | Petrol, Diesel or CNG |
| `transmission` | text | Manual or Automatic |
| `owners` | integer | number of previous owners, 1 to 4 |
| `city` | text | city of the listing |
| `engine_cc` | number | engine capacity in cubic centimetres |
| `price_lakh` | number | listed price in lakh rupees; the **target** |

A **data dictionary** like this one belongs in your README. Anyone reading your project should understand every column without opening the file.

One lakh is Rs. 1,00,000, so a `price_lakh` of `4.5` means Rs. 4,50,000.

---

## 3. Project Structure

Build the capstone as a **separate project in its own folder and its own GitHub repository**, outside the course repository. An employer should be able to open it without scrolling past 28 days of exercises.

![How the capstone fits together. used_cars.csv feeds train.py, which cleans the data, builds features and trains a pipeline. It saves model.joblib. app.py loads that file and serves predictions at POST /predict. Tests check both the model and the API.](images/capstone.svg)

![The capstone folders by role. data/ holds used_cars.csv. src/ holds the code you write: cleaning.py, train.py, eda.py and api.py. tests/ holds test_cleaning.py and test_api.py. Generated files live apart: train.py writes car_price_model.joblib and metrics.json into models/, and eda.py writes PNG charts into reports/figures/. The root holds .gitignore, requirements.txt and README.md.](images/folder-roles.svg)

```
used-car-price-estimator/
    data/
        used_cars.csv            copy of the dataset
    src/
        __init__.py              empty file: makes src a package
        cleaning.py              load_data(), clean_data(), add_features()
        eda.py                   creates the charts
        train.py                 trains, evaluates and saves the model
        api.py                   the FastAPI application
    models/
        car_price_model.joblib   created by train.py
        metrics.json             created by train.py
    reports/
        figures/                 PNG charts created by eda.py
    tests/
        test_cleaning.py
        test_api.py
    .gitignore
    requirements.txt
    README.md
```

Why this layout:

- **One job per file.** Cleaning, charts, training and serving can each be read, run and tested on their own.
- **`src/` holds importable code.** `train.py` and `api.py` both import from `cleaning.py`, so there is exactly one definition of how data is cleaned.
- **Generated files live in their own folders** (`models/`, `reports/`), separate from code you write.

Run every command from the **project root**, the `used-car-price-estimator` folder:

| Task | Command |
|---|---|
| create the charts | `python -m src.eda` |
| train and save the model | `python -m src.train` |
| start the API | `uvicorn src.api:app --reload` |
| run all tests | `python -m pytest` |

`python -m src.train` runs `train.py` **as a module of the package `src`** (Day 12). This is what allows the line `from src.cleaning import clean_data` inside `train.py` to work. Running `python src/train.py` instead fails with `ModuleNotFoundError: No module named 'src'`, because Python then looks for `src` inside the `src` folder.

Inside the modules, build every file path from the location of the code, not from the current folder:

```python
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "used_cars.csv"
```

`Path(__file__).resolve()` is the full path of the current file, such as `.../src/cleaning.py`. Its `parent` is `src/`, and the parent of that is the project root.

---

## 4. The Two-Day Plan

![The ten capstone milestones as a timeline. Day 29: set up, load and inspect, clean, features and EDA, train models. Day 30: evaluate, save the model, serve the API, test, and publish.](images/two-day-plan.svg)

| Day | Milestone | Output | Time |
|---|---|---|---|
| 29 | 1. Set up the project | folders, virtual environment, `requirements.txt`, `.gitignore`, first commit | 25 min |
| 29 | 2. Load and inspect | notes on size, types, missing values, duplicates, odd values | 25 min |
| 29 | 3. Clean | `clean_data()` with every decision justified | 40 min |
| 29 | 4. Feature engineering and EDA | `add_features()`, five charts, written findings | 50 min |
| 29 | 5. Train and compare models | three pipelines evaluated on the test set | 40 min |
| 30 | 6. Evaluate and choose | metrics table, cross-validation, error analysis | 30 min |
| 30 | 7. Save the model | `car_price_model.joblib` and `metrics.json` | 15 min |
| 30 | 8. Serve the model | FastAPI `/health` and `/predict` | 45 min |
| 30 | 9. Test | cleaning tests and API tests, all passing | 40 min |
| 30 | 10. Document and publish | README, final commits, public GitHub repository | 50 min |

Commit after each milestone, with a message that says what changed (Day 12). A history of small, clear commits is itself evidence of professional habits.

---

## 5. Milestones 1 and 2: Set Up, Load and Inspect

### Set up

Create the folder structure from Section 3, a new virtual environment inside it, and install the packages the project needs, pinned to the course versions:

```
pip install pandas==3.1.2 numpy==2.5.5 matplotlib==3.11.2 seaborn==0.13.2 scikit-learn==1.10.0 fastapi==0.168.3 uvicorn==0.58.0 httpx==0.29.0 pytest==9.2.0
```

Record them in `requirements.txt` with the same pinned versions. Create `.gitignore` before the first commit, so the virtual environment is never committed:

```
.venv/
__pycache__/
.pytest_cache/
.env
```

### Inspect

Before changing anything, look at the data and write down what you find. Inspection answers four questions:

1. How big is it, and what type is each column?
2. Where are values missing, and how many?
3. Are there duplicate rows?
4. Are there values that are impossible or inconsistent?

Use the tools from Days 20 and 21: `shape`, `info()`, `describe()`, `isna().sum()`, `duplicated().sum()`, `value_counts()` and `unique()`. Look especially at the text columns: a column that should have three values but has eight different spellings is a cleaning task. Look at the maximum of every numeric column: a car that has driven further than any car could is a data entry error.

The practice file gives checkpoint numbers so you can confirm your inspection found everything.

---

## 6. Milestone 3: Cleaning Decisions

Cleaning is a sequence of **decisions**, and each one should have a reason that you can state in one sentence. Write the reasons as comments in `clean_data()` and in your README. Interviewers ask about these decisions more than about the model.

![Two ways to fill missing values. Wrong: take the median of the whole file before splitting, so the test rows help choose the fill value and the test score is too optimistic. Right: split first, then a SimpleImputer inside the pipeline learns the median from the training rows during fit() and applies it to the test rows during predict(), so the test rows stay unseen.](images/imputer-leakage.svg)

| Problem found | Decision | Reason |
|---|---|---|
| exact duplicate rows | remove them | a duplicate counts one listing twice and can appear in both the training and the test set, which inflates the test score |
| inconsistent text, such as `PETROL`, ` Diesel ` | strip spaces and map every variant to one canonical spelling | otherwise one-hot encoding creates separate columns for the same category |
| impossible `km_driven` values | replace them with missing values | the rest of the row is valid; the imputer will fill the value later |
| missing values in features | **leave them** for the pipeline's imputer | the fill value must be learned from training data only, to avoid data leakage |
| missing target values | drop those rows (this file has none) | a row without a known price cannot be used for training or testing |

The rule in the fourth row is the most important and the most often broken. If you fill missing `engine_cc` values with the median of the whole file before splitting, the median includes test rows. Use a **`SimpleImputer`** inside the `Pipeline` instead: a transformer that learns the fill value from the training data during `fit()` and applies it during `predict()`.

Design `clean_data()` as a function that receives a DataFrame and returns a new, cleaned DataFrame:

```python
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw used car data."""
    # 1. remove duplicate rows
    # 2. standardise fuel_type, transmission and city
    # 3. replace impossible km_driven values with missing values
    ...
```

Returning a new DataFrame, instead of changing the one passed in, makes the function predictable and easy to test.

---

## 7. Milestone 4: Feature Engineering and EDA

### Feature engineering

![Training and serving share one function. train.py and api.py both call add_features() from cleaning.py, which computes car_age = 2025 - model_year. A car from 2019 gets car_age 6 in both places, so the model always receives the feature it was trained on. Two separate copies of this code could drift apart, which is called training-serving skew.](images/shared-features.svg)

**Feature engineering** means creating new input columns that make a pattern easier for the model to learn. The clearest example in this dataset: price depends on how **old** a car is, not on the calendar year itself. Create:

```
car_age = 2025 - model_year
```

and use `car_age` as a feature instead of `model_year`. A car's age is meaningful on its own; a year number is meaningful only relative to today.

Put this calculation in its own function, `add_features(df)`, in `cleaning.py`. Both `train.py` and `api.py` must call this **same** function. If the API received `model_year` and forgot to compute `car_age`, the model would fail, or worse, receive a different feature than it was trained on. A difference between how data is prepared in training and in serving is called **training-serving skew**. It is one of the most common causes of models that work in a notebook and fail in production. One shared function prevents it.

### Exploratory data analysis

EDA should answer questions, not produce charts for their own sake (Day 24). Answer these five, save each chart as a PNG in `reports/figures/`, and write a one-sentence finding under each in your README:

| Question | Suitable chart |
|---|---|
| How are prices distributed? Are they skewed? | histogram of `price_lakh` |
| How does price change with the age of the car? | scatter plot of `car_age` against `price_lakh` |
| Which numeric features are most related to price? | correlation heatmap |
| Do automatic cars cost more than manual cars? | box plot of price by `transmission` |
| How do brands compare? | bar chart of median price by brand, sorted |

Write findings as plain, specific sentences with numbers, for example: "The median automatic car is listed at Rs. X lakh, against Rs. Y lakh for a manual car." A chart without a written finding is incomplete.

Use the median rather than the mean when comparing prices. Prices are right-skewed: a few expensive cars pull the mean up, while the median shows the typical car.

---

## 8. Milestone 5: Models and Pipelines

### Start with a baseline

A baseline model (Day 25) is the simplest possible model. Its score is the minimum that any real model must beat. For regression, the standard baseline predicts the mean price of the training set for every car, whatever its features. scikit-learn provides it as **`DummyRegressor`**:

```python
from sklearn.dummy import DummyRegressor

baseline = DummyRegressor()      # predicts the training mean
```

Its R2 on the test set will be close to 0, by definition. If your real model does not clearly beat it, something is wrong: a bug in the features, or features that carry no information.

### Preprocessing

The same preprocessing goes in front of every model, as a `ColumnTransformer` inside a `Pipeline` (Day 26):

![The capstone pipeline. A ColumnTransformer sends the numeric columns car_age, km_driven, engine_cc and owners through SimpleImputer with the median and then StandardScaler, and the categorical columns brand, fuel_type, transmission and city through SimpleImputer with the most frequent value and then OneHotEncoder with handle_unknown set to ignore. The joined result goes into one model: DummyRegressor, LinearRegression or RandomForestRegressor.](images/capstone-pipeline.svg)

| Columns | Steps | Why |
|---|---|---|
| numeric: `car_age`, `km_driven`, `engine_cc`, `owners` | `SimpleImputer(strategy="median")`, then `StandardScaler()` | the median is robust to extreme values; scaling helps linear models |
| categorical: `brand`, `fuel_type`, `transmission`, `city` | `SimpleImputer(strategy="most_frequent")`, then `OneHotEncoder(handle_unknown="ignore")` | fills missing categories; `ignore` keeps the API working for a city the model has never seen |

Each column group needs two steps in order, so each group is itself a small `Pipeline`, placed inside the `ColumnTransformer`. Write one function, such as `build_pipeline(model)`, that returns the full pipeline for any model, so the three models are compared on identical preprocessing.

### Three models to compare

| Model | What it does |
|---|---|
| `DummyRegressor()` | the baseline |
| `LinearRegression()` | fits a weighted sum of the features (Day 25) |
| `RandomForestRegressor(n_estimators=300, random_state=42)` | an ensemble of decision trees |

As a reminder from Day 26, a decision tree predicts by asking a sequence of yes-or-no questions about the features, such as "Is `car_age` above 8?" then "Is `engine_cc` above 1500?", and returns the average price of the training cars that end in the same place. A single tree tends to overfit. A random forest is an **ensemble**, a model that combines the predictions of several models: it trains many trees, each on a random sample of the rows and features, and averages their predictions. The averaging cancels much of each tree's individual error.

```python
from sklearn.ensemble import RandomForestRegressor

forest = RandomForestRegressor(n_estimators=300, random_state=42)
```

`n_estimators` is the number of trees. `random_state` fixes the random sampling, so you get the same result on every run; this is part of **reproducibility**.

Why a forest may beat linear regression here: car prices do not fall by a fixed number of rupees per year. They fall by a **percentage** per year, so the relationship is curved, and the effect of age depends on the brand and engine. A linear model can only fit straight-line effects. Trees can follow curves and interactions without being told about them.

Split the data with `train_test_split(X, y, test_size=0.2, random_state=42)`. Fit each pipeline on the training set only and evaluate it on the test set.

---

## 9. Milestone 6: Evaluate and Choose

Report MAE, RMSE and R2 for all three models in one table, both in the terminal output of `train.py` and in your README. Then:

1. **Cross-validate the best model** with `cross_val_score(..., cv=5, scoring="r2")` on the training set (Day 26). If the five scores are close to each other and to the test R2, the result is stable and not the luck of one split.
2. **Choose a model with a reason.** The lowest error is the usual reason. A simpler model is preferable when two models score almost the same, because it is faster and easier to explain.
3. **Look at the errors.** Compare the absolute errors on cheap cars (below 3 lakh) and expensive cars (above 10 lakh). Expensive cars are rarer in the data, so the model usually makes its largest errors on them. Write this down; it is a limitation to state in the README.

---

## 10. Reference Results

A reference solution built exactly as described in Sections 6 to 9 (duplicates removed, text standardised, impossible mileage set to missing, `car_age` added, imputers inside the pipeline, 80/20 split with `random_state=42`) achieved these test scores:

![Test MAE of the three models against the targets. The baseline DummyRegressor has an MAE of 2.85 lakh and R2 -0.03. LinearRegression has 1.27 lakh and R2 0.76, just inside the minimum target of 1.3 lakh. RandomForestRegressor has 0.69 lakh and R2 0.91, inside the strong target of 0.8 lakh.](images/results-mae.svg)

| Model | MAE (lakh) | RMSE (lakh) | R2 |
|---|---|---|---|
| Baseline (`DummyRegressor`) | 2.85 | 4.40 | -0.03 |
| `LinearRegression` | 1.27 | 2.13 | 0.76 |
| `RandomForestRegressor` (300 trees) | 0.69 | 1.32 | 0.91 |

Five-fold cross-validation of the random forest on the training set gave a mean R2 of 0.91.

Your numbers may differ slightly if your cleaning decisions differ. Random forest results can also differ by about 0.01 between computers (for example an RMSE of 1.33 instead of 1.32), because of tiny differences in floating-point arithmetic. If your random forest's R2 is below 0.85, or your linear regression is below 0.70, check your cleaning against the checkpoints in the practice file before changing the models.

---

## 11. Milestone 7: Save the Model

Save a **model artifact**: the trained pipeline together with everything needed to use it correctly. As on Day 27, save a dictionary bundle with `joblib`:

| Key | Content | Used by |
|---|---|---|
| `model` | the fitted `Pipeline` | `/predict` |
| `model_name` | for example `"random_forest"` | the response and the README |
| `metrics` | the test MAE, RMSE and R2 | the price range in the response |
| `features` | the list of feature columns, in order | building the input DataFrame in the API |

Also write all three models' metrics to `models/metrics.json` with the `json` module (Day 11), so the results can be read without loading the model.

A random forest of 300 trees is large: saved normally, this bundle is about 18 MB. Save it with compression instead, `joblib.dump(bundle, MODEL_PATH, compress=3)`, which reduces it to about 3 MB. A file of that size is acceptable to commit, and it lets a visitor start the API without training first. For models of hundreds of megabytes, commit only the training script and document how to regenerate the file.

---

## 12. Milestone 8: Serve the Model

Write `src/api.py` with two endpoints, following the structure of Day 27.

![The steps inside POST /predict. The JSON body is validated by Pydantic, which returns 422 for bad input. Then the API builds a one-row DataFrame, calls the same add_features() used in training, selects the feature columns in the saved order, predicts and converts the result to a plain float. The reference response is an estimate of 4.5 lakh with a range from 3.81 to 5.18 lakh: the estimate minus and plus the test MAE.](images/predict-steps.svg)

**`GET /health`** returns `{"status": "ok"}`.

**`POST /predict`** receives one car and returns an estimated price with a range. Request body:

```json
{
  "brand": "Hyundai",
  "model_year": 2019,
  "km_driven": 45000,
  "fuel_type": "Petrol",
  "transmission": "Manual",
  "owners": 1,
  "city": "Pune",
  "engine_cc": 1197
}
```

Response from the reference solution:

```json
{
  "estimated_price_lakh": 4.5,
  "low_lakh": 3.81,
  "high_lakh": 5.18,
  "model_name": "random_forest"
}
```

`low_lakh` and `high_lakh` are the estimate minus and plus the model's test MAE. A range communicates uncertainty honestly: the seller sees "between Rs. 3.81 and 5.18 lakh, most likely about Rs. 4.5 lakh" instead of a single number that looks more precise than it is.

### Validation rules

| Field | Rule |
|---|---|
| `brand`, `city` | text, 2 to 30 characters |
| `model_year` | integer, 2005 to 2025 |
| `km_driven` | integer, 0 to 5,00,000 |
| `fuel_type` | exactly one of `Petrol`, `Diesel`, `CNG` |
| `transmission` | exactly one of `Manual`, `Automatic` |
| `owners` | integer, 1 to 4 |
| `engine_cc` | integer, 600 to 5000 |

For fields that allow only a fixed set of values, use the **`Literal` type** from the `typing` module. Pydantic then rejects any other value with a 422 response:

```python
from typing import Literal

from pydantic import BaseModel


class Example(BaseModel):
    transmission: Literal["Manual", "Automatic"]
```

Sending `"transmission": "Semi"` produces the message `Input should be 'Manual' or 'Automatic'`.

Inside `/predict`, the steps are: build a one-row DataFrame from the validated input, call `add_features()` on it (the same function used in training), select the feature columns in the saved order, predict, and convert the NumPy result to a plain `float` before returning it (Day 27, Common Errors).

Start the server from the project root with `uvicorn src.api:app --reload` and test the endpoint at `http://127.0.0.1:8000/docs`.

---

## 13. Milestone 9: Tests

Write two test files. Tests document what must stay true, and they let you change the code later without fear.

`tests/test_cleaning.py` checks the cleaning rules:

- no duplicate rows remain
- `fuel_type` contains only the three canonical spellings (ignoring missing values)
- no `km_driven` value is above 5,00,000
- `add_features()` computes `car_age` correctly for two known years

`tests/test_api.py` checks the service:

- `/health` returns 200 and `{"status": "ok"}`
- a valid car returns 200, a positive price, and `low_lakh <= estimated_price_lakh <= high_lakh`
- an invalid `fuel_type` returns 422
- **a behavioural test**: the same car with a newer `model_year` receives a higher price

The last test does not check an exact number, which would break whenever the model is retrained. It checks a relationship that any sensible price model must respect. Tests of this kind catch serious bugs, such as features passed in the wrong order, that exact-value tests miss.

Run `python -m pytest` from the project root. Running it as a module puts the project root on the import path, so `from src.api import app` works inside the tests.

---

## 14. Milestone 10: README and Publishing

The README is the first, and often the only, file an employer reads. Write it for a reader who has two minutes. Use this outline:

| Section | Content |
|---|---|
| Title and one-sentence summary | what the project does, for whom |
| Results | the metrics table and one sentence interpreting it in rupees |
| Demo | a screenshot of the `/docs` page with a prediction, and one or two charts |
| Data | the data dictionary and a note that the data is synthetic |
| Approach | cleaning decisions, features, models compared, why the final model was chosen |
| Project structure | the folder tree |
| How to run | clone, create the virtual environment, install, train, start the API, run tests; every command in a code block |
| Limitations and next steps | honest weaknesses and what you would do with more time |

Honest limitations make a project more credible, not less. Examples for this project: the data is synthetic and priced for one year; expensive cars are rare in the data, so their errors are larger; the car model name (for example the specific variant) is not available, although it strongly affects real prices.

Publish:

1. Create a new **public** repository on GitHub, named `used-car-price-estimator`.
2. Connect your local repository to it and push, as on Day 12.
3. Open the repository page in a browser and read the README as a stranger would. Check that the images display and every command is correct.
4. Clone the repository into a new folder, follow your own "How to run" section exactly, and confirm the project works. This is the real test of reproducibility.

Never commit `.venv/`, `.env` or any API key.

---

## 15. Presenting the Project

In an interview, describe the project in this order, in about two minutes:

1. **Problem**: "A marketplace needs a suggested price for used car listings."
2. **Data**: "600 listings with eight features. I found and fixed duplicates, inconsistent text and impossible mileage values."
3. **Approach**: "I compared a baseline, linear regression and a random forest in scikit-learn pipelines, with imputation inside the pipeline to avoid leakage."
4. **Result**: "The random forest's average error is about Rs. 69,000, against Rs. 2.85 lakh for the baseline."
5. **Delivery**: "I served it through a FastAPI endpoint with input validation and tests."
6. **Next step**: what you would improve.

Prepare answers to the questions you are likely to be asked:

- Why did you choose MAE as the main metric?
- Why did the random forest beat linear regression on this data?
- How did you prevent data leakage?
- What happens if a seller enters a city the model has never seen?
- How would you know if the model became worse after deployment?

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `python src/train.py` | `ModuleNotFoundError: No module named 'src'` | the script was run as a file, so the project root is not on the import path | run `python -m src.train` from the project root |
| `model.predict(raw_frame)` without `add_features()` | `ValueError: columns are missing: {'car_age'}` | training-serving skew: the API skipped a feature step | call the same `add_features()` before predicting |
| `LinearRegression().fit(X, y)` with missing values | `ValueError: Input X contains NaN.` | the model cannot handle missing values | put a `SimpleImputer` in the pipeline |
| `LinearRegression().fit(df[["car_age", "brand"]], y)` | `ValueError: could not convert string to float: 'Honda'` | text categories were not encoded | one-hot encode categorical columns in a `ColumnTransformer` |
| `OneHotEncoder()` then a new category at prediction time | `ValueError: Found unknown categories ['Steam'] in column 0 during transform` | the default is `handle_unknown="error"` | `OneHotEncoder(handle_unknown="ignore")`, and validate inputs in the API |
| `df["fuel_type"].str.title()` | no error, but `CNG` becomes `Cng` | `title()` capitalises only the first letter of each word | map each variant to a canonical spelling with a dictionary |
| `uvicorn src.api:app` before training | `FileNotFoundError: [Errno 2] No such file or directory: 'C:\\...\\models\\car_price_model.joblib'` | the model file does not exist yet | run `python -m src.train` first |
| a test checks `price == 4.5` | test fails after retraining | an exact value depends on the trained model | test ranges and relationships instead |

---

## Summary

```
# project commands (run from the project root)
python -m src.eda                 # charts -> reports/figures/
python -m src.train               # train, evaluate, save -> models/
uvicorn src.api:app --reload      # serve -> http://127.0.0.1:8000/docs
python -m pytest                  # all tests

# workflow
problem statement + success metric (MAE, target <= 0.8 lakh)
inspect: shape, info(), describe(), isna().sum(), duplicated().sum(), value_counts()
clean_data(): drop duplicates, standardise text, impossible values -> NaN
add_features(): car_age = 2025 - model_year      (shared by train.py and api.py)
EDA: five questions, five charts, five written findings
train_test_split(test_size=0.2, random_state=42)
Pipeline(ColumnTransformer(numeric: SimpleImputer(median) + StandardScaler,
                           categorical: SimpleImputer(most_frequent) + OneHotEncoder(handle_unknown="ignore")),
         model)
models: DummyRegressor (baseline), LinearRegression, RandomForestRegressor(n_estimators=300, random_state=42)
evaluate: MAE, RMSE, R2 on test; cross_val_score(cv=5) on train
save bundle: model, model_name, metrics, features -> joblib.dump(..., compress=3); metrics.json
API: GET /health, POST /predict (Literal + Field validation, price range = estimate +/- MAE)
tests: cleaning rules, API status codes, behavioural test (newer car costs more)
README: summary, results, demo, data, approach, structure, how to run, limitations
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why does the guide tell you to leave missing feature values in `clean_data()` instead of filling them there?

**2.** What is the purpose of the `DummyRegressor` baseline, and what R2 should you expect from it?

**3.** Why must `api.py` call the same `add_features()` function as `train.py`?

**4.** Why is "a newer car receives a higher price" a better test than "this car's price is exactly 4.5"?

**5.** Why does `python -m src.train` work when `python src/train.py` raises `ModuleNotFoundError`?

<details>
<summary>Answers</summary>

1. The fill value, such as the median, must be learned from the training data only. A `SimpleImputer` inside the pipeline learns it during `fit()` on the training set, which prevents data leakage. Filling in `clean_data()` would use all rows, including the test rows.
2. It gives the minimum score a real model must beat. It predicts the training mean for every car, so its R2 on the test set is close to 0.
3. To avoid training-serving skew. The model was trained on `car_age`; if the API computed features differently, or not at all, the model would fail or receive wrong inputs.
4. An exact value changes whenever the model is retrained, so the test would fail for no real reason. The relationship must always hold for a sensible model, so it tests correct behaviour, and it also catches bugs such as features in the wrong order.
5. With `-m`, Python runs the file as part of the package and puts the current folder, the project root, on the import path, so `import src...` finds the `src` package. Run as a file, the import path starts in the `src` folder, which does not contain another `src`.

</details>

---

## Course Completion

You have completed the course when every item below is true, without assistance:

- [ ] I can write Python programs with functions, classes, exceptions, files and modules, and read any traceback
- [ ] I can create a virtual environment, pin dependencies and use Git and GitHub
- [ ] I can call an API with `requests`, handle errors and keep keys in `.env`
- [ ] I can write tests with `pytest` and use type hints and docstrings
- [ ] I can load, clean and analyse a dataset with pandas and NumPy, and explain the findings
- [ ] I can create charts that answer specific questions about data
- [ ] I can train, evaluate, compare and save scikit-learn models without data leakage
- [ ] I can serve a model through a FastAPI endpoint with input validation and tests
- [ ] I can solve beginner and intermediate coding problems and state their complexity
- [ ] My capstone project is public on GitHub with a README that a stranger can follow

If an item is not yet true, return to the day that teaches it and redo its practice file. Repetition of specific weak areas is more effective than starting over.

---

## What Comes Next

This course built the foundation an AI engineer uses every day: Python, data handling, model evaluation, APIs and testing. The next phase, AI engineering, builds on it directly:

| Topic | What it is | What you already know that it uses |
|---|---|---|
| LLM APIs | sending prompts to large language models through their APIs and handling the responses | HTTP, JSON, `requests`, API keys in `.env` (Days 6, 12, 15) |
| Prompt design and structured output | writing reliable instructions and making the model return validated JSON | Pydantic models (Day 27) |
| Embeddings and vector search | turning text into arrays of numbers and finding the most similar ones | NumPy arrays and vector operations (Days 18 and 19) |
| RAG (retrieval-augmented generation) | retrieving relevant documents and giving them to the model to answer questions from your own data | files, pandas, embeddings, FastAPI |
| Agents and tool use | letting a model call your Python functions to complete multi-step tasks | functions, type hints, docstrings, error handling (Days 8 to 16) |
| Evaluation of AI systems | measuring the quality of model outputs with test sets and metrics | `pytest`, metrics, the train/test mindset (Days 16 and 26) |
| Deployment | running your API in a container on a server | FastAPI, `requirements.txt`, Git (Days 12 and 27) |

The pattern you built in this capstone, validated input, a model, a tested API endpoint, stays the same. In the next phase, the model inside the endpoint becomes a large language model, and the data it uses becomes documents instead of a table.

Next: [practice.md](practice.md)
