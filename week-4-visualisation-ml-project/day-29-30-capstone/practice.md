# Days 29-30: Practice - Capstone Milestones

## Instructions

- This practice file is the work plan for the capstone. Each exercise corresponds to one milestone in the lesson. Complete them in order, because each one builds on the code from the previous one.
- Build the project in a **new folder outside the course repository**, named `used-car-price-estimator`, with its own virtual environment and its own Git repository (lesson Section 3). Keep short notes of your decisions in `my-code/capstone-notes.md` in the course repository.
- The file gives hints and checkpoints, not solution code. A checkpoint is a value your code should reproduce. If one does not match, find the cause before moving on: a small difference in an early milestone grows into a large one in the model scores.
- Work on each milestone for at least 20 minutes before opening a hint. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Capstone review` and the milestone number.
- Commit after every milestone.
- Day 29: Exercises 1 to 5. Day 30: Exercises 6 to 8 and the Project.

---

## Level 1: Fundamentals

### Exercise 1: Set up the project (Milestone 1)

Create the folder structure from lesson Section 3, a virtual environment, `requirements.txt` with pinned versions, `.gitignore`, and an empty `src/__init__.py`. Copy `datasets/used_cars.csv` from the course repository into `data/`. Initialise Git and make the first commit.

Checkpoint: with the virtual environment active, this command

```
python -c "import pandas, sklearn, fastapi; print(pandas.__version__, sklearn.__version__, fastapi.__version__)"
```

prints:

```
3.1.2 1.10.0 0.168.3
```

and `git status` reports `nothing to commit, working tree clean` after the first commit.

<details><summary>Hint 1</summary>

Create `.gitignore` **before** `git add`. If you already committed `.venv` and this is your only commit, the quickest fix is to delete the `.git` folder and run `git init` again.
</details>

<details><summary>Hint 2</summary>

Git does not track empty folders. Your scripts write into `models/` and `reports/figures/`, so create these folders from code with `path.mkdir(parents=True, exist_ok=True)` before saving into them.
</details>

---

### Exercise 2: Load and inspect (Milestone 2)

In `src/cleaning.py`, write `load_data()`, which returns the raw DataFrame read from a path built with `Path(__file__)`. Then inspect the data in a temporary script or at the Python prompt, and record what you find in your notes.

Checkpoints:

| Check | Value |
|---|---|
| shape | `(600, 9)` |
| duplicate rows | 6 |
| missing values | `km_driven` 16, `fuel_type` 11, `transmission` 6, `engine_cc` 22, all other columns 0 |
| distinct non-missing `fuel_type` spellings | 8 |
| distinct `city` spellings | 16 |
| largest `km_driven` | 18,900,000 |
| rows with `km_driven` above 5,00,000 | 2 |

<details><summary>Hint 1</summary>

`df["fuel_type"].unique()` shows every spelling, including those with spaces around them. `nunique()` counts distinct values and ignores missing ones by default.
</details>

<details><summary>Hint 2</summary>

`km_driven` and `engine_cc` are read as `float64`, not integers, although every value present is a whole number. Work out why before continuing (Day 21: which type can represent a missing number?).
</details>

<details><summary>Hint 3</summary>

To count rows above a threshold, sum a Boolean mask: `(df["km_driven"] > 500_000).sum()`.
</details>

---

### Exercise 3: Clean the data (Milestone 3)

Write `clean_data(df)` in `src/cleaning.py`, following the decisions table in lesson Section 6. It must return a new DataFrame and must not change the one passed in. Above each step, write a one-line comment that states the reason for the decision.

Checkpoints after `clean_data(load_data())`:

| Check | Value |
|---|---|
| shape | `(594, 9)` |
| duplicate rows | 0 |
| `fuel_type` counts | Petrol 327, Diesel 225, CNG 31, missing 11 |
| `transmission` counts | Manual 385, Automatic 203, missing 6 |
| distinct `city` values | 9 |
| missing `km_driven` | 18 (the original 16 plus the 2 impossible values) |
| largest `km_driven` | 409,200 |

<details><summary>Hint 1</summary>

Chain the string methods: first remove the surrounding spaces, then make the case consistent. Check the result with `value_counts(dropna=False)`, which also counts missing values.
</details>

<details><summary>Hint 2</summary>

`str.title()` turns `CNG` into `Cng`. One reliable approach: convert every spelling to upper case, then use `.map()` with a small dictionary from the upper-case spelling to the canonical spelling you want.
</details>

<details><summary>Hint 3</summary>

To replace values that meet a condition, use `df.loc[mask, "km_driven"] = np.nan`. Keep the threshold in a named constant, such as `MAX_KM = 500_000`, instead of writing the number inside the function.
</details>

<details><summary>Hint 4</summary>

Start the function with `df = df.drop_duplicates().copy()`. Every later change then applies to the copy, not to the caller's DataFrame. End it with `reset_index(drop=True)` so the row labels are consecutive again from 0.
</details>

---

## Level 2: Application

### Exercise 4: Feature engineering and EDA (Milestone 4)

Write `add_features(df)` in `src/cleaning.py`, which returns a copy with the new column `car_age = 2025 - model_year`. Keep `2025` in a constant named `CURRENT_YEAR`.

Then write `src/eda.py`, which loads, cleans and adds features, and saves the five charts from lesson Section 7 into `reports/figures/`. Run it with `python -m src.eda`. Write one finding per chart, with numbers, in your notes.

Checkpoints to compare your findings with:

| Check | Value |
|---|---|
| `car_age` range | 1 to 17 |
| mean and median price | 4.62 and 3.505 lakh (mean above median: right-skewed) |
| median price by transmission | Automatic 4.69, Manual 2.90 |
| median price by fuel | Diesel 4.40, Petrol 2.97, CNG 2.64 |
| correlation with `price_lakh` | `car_age` -0.68, `km_driven` -0.55, `engine_cc` 0.56, `owners` -0.15 |
| highest and lowest median price by brand | Toyota 6.24, Renault 1.69 |

<details><summary>Hint 1</summary>

Select the matplotlib "Agg" backend at the top of `eda.py` (`matplotlib.use("Agg")`, before importing `pyplot`), so the script writes files without opening windows. Close each figure with `plt.close(fig)` after saving it to free its memory.
</details>

<details><summary>Hint 2</summary>

For the correlation heatmap, select only numeric columns first: `df[["price_lakh", "car_age", "km_driven", "engine_cc", "owners"]].corr()`. Pass `annot=True` to seaborn's `heatmap()` to print the values in the cells (Day 23).
</details>

<details><summary>Hint 3</summary>

Write one small function per chart, each taking the DataFrame and the output folder. A `main()` function calls them in order, and `if __name__ == "__main__": main()` runs it only when the module is executed directly (Day 12).
</details>

---

### Exercise 5: Train and compare models (Milestone 5)

Write `src/train.py` with:

- the lists `NUMERIC = ["car_age", "km_driven", "engine_cc", "owners"]` and `CATEGORICAL = ["brand", "fuel_type", "transmission", "city"]`
- `build_pipeline(model)`, which returns a `Pipeline` of the `ColumnTransformer` from lesson Section 8 followed by the given model
- a `main()` function that loads, cleans and adds features, splits the data with `test_size=0.2, random_state=42`, fits the three models, and prints MAE, RMSE and R2 for each on the test set

Run it with `python -m src.train`.

Checkpoints: training set `(475, 8)`, test set `(119, 8)`, and output close to:

```
baseline           MAE 2.85  RMSE 4.40  R2 -0.025
linear_regression  MAE 1.27  RMSE 2.13  R2 0.759
random_forest      MAE 0.69  RMSE 1.32  R2 0.907
```

<details><summary>Hint 1</summary>

Each column group needs two steps in order, so each group is a small `Pipeline([("impute", ...), ("scale", ...)])`. The `ColumnTransformer` receives a list of `(name, transformer, columns)` tuples, one per group.
</details>

<details><summary>Hint 2</summary>

Loop over a list of `(name, model)` pairs. For each pair, build a fresh pipeline with `build_pipeline(model)`, fit it on the training data, and predict on the test data. Store the metrics in a dictionary keyed by the model name.
</details>

<details><summary>Hint 3</summary>

`root_mean_squared_error` is in `sklearn.metrics`, next to `mean_absolute_error` and `r2_score`. Use a format specifier such as `{name:<18}` to align the names in columns.
</details>

<details><summary>Hint 4</summary>

If your linear regression R2 is far below 0.76, check whether `car_age` is in `NUMERIC` and `model_year` is not, and whether the fuel spellings were standardised.
</details>

---

### Exercise 6: Evaluate and choose (Milestone 6)

Extend `train.py`:

1. Run 5-fold cross-validation (`scoring="r2"`) of each of the three pipelines on the **training** set. Print the five scores and the mean for the random forest.
2. Select the model with the highest mean cross-validation R2 in code, not by typing its name. Do not choose by test score (lesson Section 9).
3. Error analysis: for the chosen model, print the MAE separately for test cars priced below 3 lakh, from 3 to 10 lakh, and above 10 lakh, with the number of cars in each group.

Checkpoints for the random forest (its values can differ by about 0.01 between computers):

```
CV R2 scores: [0.906 0.888 0.934 0.929 0.912]   mean 0.914
Below 3 lakh : 42 cars, MAE 0.21
3 to 10 lakh : 64 cars, MAE 0.59
Above 10 lakh: 13 cars, MAE 2.69
```

Record in your notes what the error analysis shows and the reason for it.

<details><summary>Hint 1</summary>

`cross_val_score(build_pipeline(...), X_train, y_train, cv=5, scoring="r2")` returns a NumPy array. `.round(3)` and `.mean()` work on it directly. Store each model's mean in a dictionary, then use `max()` with a `key` to find the best.
</details>

<details><summary>Hint 2</summary>

Compute the absolute errors once as a Series: `(y_test - predictions).abs()`. Then index it with a Boolean mask built from `y_test`, such as `errors[y_test < 3].mean()`.
</details>

<details><summary>Hint 3</summary>

Only 54 of the 594 cars cost more than 10 lakh, and about 80% of those are in the training set. Consider how few examples the model had for expensive cars; this is a limitation to state in your README.
</details>

---

## Level 3: Challenge

### Exercise 7: Save and serve the model (Milestones 7 and 8)

At the end of `train.py`, save the bundle described in lesson Section 11 to `models/car_price_model.joblib` with `compress=3`, and write all metrics to `models/metrics.json`.

Then write `src/api.py` with `GET /health` and `POST /predict`, using the validation rules and response format from lesson Section 12. Start it with `uvicorn src.api:app --reload` and try it at `/docs`.

Checkpoints, using the sample car from lesson Section 12 (the range limits can differ by 0.01 between computers, for example 5.19 instead of 5.18):

```
{'estimated_price_lakh': 4.5, 'low_lakh': 3.81, 'high_lakh': 5.18, 'model_name': 'random_forest'}
422 Input should be 'Petrol', 'Diesel' or 'CNG'
```

The second line is the status code and the `msg` of the response when `fuel_type` is `"Steam"`.

<details><summary>Hint 1</summary>

Import `add_features` from `src.cleaning` and the model path constant from `src.train`, so that no path or feature logic is defined twice.
</details>

<details><summary>Hint 2</summary>

Build the input with `pd.DataFrame([car.model_dump()])`, pass it through `add_features()`, then select `bundle["features"]` so the columns are in the training order.
</details>

<details><summary>Hint 3</summary>

`model.predict(frame)` returns an array with one value. Take element `[0]` and convert it with `float()` before rounding. The low end of the range must not go below 0: `max(price - mae, 0)`.
</details>

<details><summary>Hint 4</summary>

Load the bundle once, at module level, not inside the endpoint (Day 27). If `uvicorn` reports `FileNotFoundError`, run `python -m src.train` first.
</details>

---

### Exercise 8: Test the project (Milestone 9)

Write `tests/test_cleaning.py` and `tests/test_api.py` with the tests listed in lesson Section 13: at least four tests in each file, including the behavioural test that a newer car receives a higher price.

Checkpoint: `python -m pytest` from the project root ends with

```
8 passed, 1 warning
```

(followed by the time). The warning is the `httpx2` notice from Day 27.

<details><summary>Hint 1</summary>

For the behavioural test, define one valid car as a dictionary constant at the top of the test file. Create the two variants with `{**CAR, "model_year": 2012}` and `{**CAR, "model_year": 2023}`.
</details>

<details><summary>Hint 2</summary>

To test `add_features()` without the dataset, build a small DataFrame by hand: `pd.DataFrame({"model_year": [2025, 2015]})`. Hand-made inputs keep tests fast and make the expected values obvious.
</details>

<details><summary>Hint 3</summary>

Break one cleaning step on purpose, for example by commenting out the duplicate removal, and run the tests. A useful test now fails. Restore the code and confirm the tests pass again.
</details>

---

## Project: Publish the Used Car Price Estimator (Milestone 10)

Turn the working code into a public portfolio project that a stranger can understand, install and run.

**Requirements**

- [ ] `README.md` follows the outline in lesson Section 14, with every section filled in
- [ ] The results table in the README shows all three models with MAE, RMSE and R2, and one sentence that interprets the best MAE in rupees
- [ ] At least one chart and one screenshot of `/docs` with a prediction are embedded in the README and display correctly on GitHub
- [ ] The data dictionary is in the README, with a note that the data is synthetic
- [ ] The "Limitations" section names at least three honest weaknesses
- [ ] Every command in "How to run" is in a code block and has been tested in a fresh clone
- [ ] `requirements.txt` lists every package with a pinned version
- [ ] No `.venv/`, `.env`, `__pycache__/` or API key is in the repository
- [ ] The repository is public on GitHub, with a one-line description and topics such as `python`, `machine-learning`, `fastapi`, `scikit-learn`
- [ ] The commit history shows one clear commit per milestone

**Sample run** (a stranger following your README, from a fresh clone):

```
> python -m venv .venv
> .venv\Scripts\activate
(.venv) > pip install -r requirements.txt
(.venv) > python -m src.train
baseline           MAE 2.85  RMSE 4.40  R2 -0.025
linear_regression  MAE 1.27  RMSE 2.13  R2 0.759
random_forest      MAE 0.69  RMSE 1.32  R2 0.907
...
(.venv) > python -m pytest
...
8 passed, 1 warning
(.venv) > uvicorn src.api:app --reload
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

<details><summary>Hint 1</summary>

Plan the README first and finish it last: copy the outline headings into `README.md` on Day 29, and fill in each section as the matching milestone is completed.
</details>

<details><summary>Hint 2</summary>

Images in a README use relative paths: `![Price by car age](reports/figures/price_by_age.png)`. Save the `/docs` screenshot into `reports/figures/` as well, and commit the images.
</details>

<details><summary>Hint 3</summary>

Ask someone else, or Claude with `Capstone review README`, to read only the README and say what the project does and how to run it. If they cannot, the README is not finished.
</details>

**Extensions**

- Train a linear regression on the logarithm of the price with `TransformedTargetRegressor(regressor=..., func=np.log, inverse_func=np.exp)`. Car values fall by a roughly constant percentage per year, and the logarithm turns that curve into a straight line. A reference attempt reached a test R2 of about 0.98 and an MAE of about 0.40 lakh. Explain in the README why this works.
- Add `POST /predict-batch` that accepts up to 50 cars and returns a list of estimates.
- Add a `GET /model-info` endpoint that returns the model name, the feature list and the test metrics from the bundle.
- Show the five most important features of the random forest (`feature_importances_` of the final step, matched with `get_feature_names_out()` of the preprocessing step) as a bar chart.
- Add a `Dockerfile` so the API can run in a container. Containers are the starting point of the deployment topic in the next phase.

---

## Completion Checklist

- [ ] Exercises 1 to 8 completed, with every checkpoint matched or the difference explained in your notes
- [ ] Publish project completed: the repository is public and its README works for a stranger
- [ ] Self-check in the lesson scored 4/5 or higher
- [ ] You can present the project in two minutes, following lesson Section 15, and answer its five interview questions
- [ ] Course Completion checklist in the lesson reviewed, with any gaps noted

Next: read [What Comes Next](lesson.md#what-comes-next) in the lesson, then return to the [course overview](../../README.md).
