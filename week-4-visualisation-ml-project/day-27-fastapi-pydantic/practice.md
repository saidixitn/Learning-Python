# Day 27: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 27 review`.
- Activate your virtual environment first. FastAPI, Uvicorn, httpx, scikit-learn and pytest must be installed (lesson Section 2).
- Give each exercise its own folder inside `my-code/` (`ex1/`, `ex2/`, and so on), with the app in `main.py` and the checks in `try_api.py`. Run the checks with `python try_api.py`. Start the server with `uvicorn main:app --reload` whenever you want to explore an exercise at `/docs`.
- The expected outputs below come from `TestClient` scripts. The `httpx2` warning lines are not shown (lesson Section 6).

---

## Level 1: Fundamentals

### Exercise 1: Status API

Create an app with two GET endpoints:

- `/` returns `{"status": "ok", "day": 27}`
- `/about` returns `{"course": "Learning Python", "author": "<your name>"}`

Write `try_api.py` that calls both endpoints and prints the status code and the JSON body of each. Then start the server and open both URLs and `/docs` in your browser.

Expected output (with your own name):

```
200
{'status': 'ok', 'day': 27}
200
{'course': 'Learning Python', 'author': 'Arjun'}
```

<details><summary>Hint</summary>

One decorator and one function per endpoint. Each function returns a dictionary; FastAPI converts it to JSON. In the test script, create `TestClient(app)` once and reuse it.
</details>

---

### Exercise 2: Square of a number

Add an endpoint `GET /square/{number}` that returns the number and its square. It must accept negative numbers and reject text.

Your `try_api.py` must request `/square/7`, `/square/-3` and `/square/seven`. For the last one, print only the `msg` of the first problem in `detail`.

Expected output:

```
200 {'number': 7, 'square': 49}
200 {'number': -3, 'square': 9}
422 Input should be a valid integer, unable to parse string as an integer
```

<details><summary>Hint 1</summary>

The name in curly braces in the route and the function parameter name must be identical. The type hint decides the conversion.
</details>

<details><summary>Hint 2</summary>

`response.json()["detail"]` is a list of dictionaries. Index the first one, then look up `"msg"`.
</details>

---

### Exercise 3: BMI calculator with query parameters

Create `GET /bmi` with two required query parameters, `weight_kg` and `height_m`. Return the BMI (weight divided by height squared), rounded to 2 decimal places, and a category:

| BMI | Category |
|---|---|
| below 18.5 | Underweight |
| 18.5 to below 25 | Normal |
| 25 to below 30 | Overweight |
| 30 or above | Obese |

If `height_m` is `0` or negative, return status `400` with the detail `height_m must be greater than 0`.

Test with (70, 1.75), (95, 1.7), (47, 1.65), a height of `0`, and a request without `height_m` (print `loc` and `msg` for that one).

Expected output:

```
{'bmi': 22.86, 'category': 'Normal'}
{'bmi': 32.87, 'category': 'Obese'}
{'bmi': 17.26, 'category': 'Underweight'}
400 {'detail': 'height_m must be greater than 0'}
422 ['query', 'height_m'] Field required
```

<details><summary>Hint 1</summary>

Parameters that are not in the route are read from the query string. Pass them in the test with `params={"weight_kg": 70, "height_m": 1.75}`.
</details>

<details><summary>Hint 2</summary>

Check the height before dividing, and `raise HTTPException(status_code=400, detail=...)`. Remember to import `HTTPException`. Use an `if`/`elif`/`else` chain for the category, checking the smallest range first.
</details>

---

## Level 2: Application

### Exercise 4: Pydantic on its own

Without FastAPI, define a `Student` model:

- `name`: a string of at least 2 characters
- `marks`: an integer from 0 to 100 inclusive
- `city`: a string, default `"Pune"`

Create `Student(name="Kavya", marks="88")`, print it and its `model_dump()`. Then try `Student(name="A", marks=120)`, catch the `ValidationError`, print the number of errors, and print each field name and message.

Expected output:

```
name='Kavya' marks=88 city='Pune'
{'name': 'Kavya', 'marks': 88, 'city': 'Pune'}
2
name - String should have at least 2 characters
marks - Input should be less than or equal to 100
```

<details><summary>Hint 1</summary>

"From 0 to 100 inclusive" means `ge=0` and `le=100`. `"88"` is a string; type coercion converts it.
</details>

<details><summary>Hint 2</summary>

`error.error_count()` gives the number. `error.errors()` is a list of dictionaries; `problem["loc"]` is a tuple, so print its first item to show only the field name.
</details>

---

### Exercise 5: Loan EMI calculator

Banks calculate a fixed monthly instalment, the EMI, with this formula:

```
r   = annual_rate_percent / 12 / 100        (monthly interest rate)
EMI = principal * r * (1 + r) ** months / ((1 + r) ** months - 1)
```

Create `POST /emi` with a request model `EmiRequest`:

- `principal`: float, greater than 0
- `annual_rate_percent`: float, greater than 0 and at most 30
- `months`: integer, greater than 0 and at most 360

Return a response model `EmiQuote` with `monthly_emi`, `total_payment` (EMI times months) and `total_interest` (total payment minus principal), each rounded to 2 decimal places.

Test with Rs. 5,00,000 at 9% for 60 months, Rs. 12,00,000 at 8.5% for 240 months, and an invalid request with `months` set to `0`.

Expected output:

```
{'monthly_emi': 10379.18, 'total_payment': 622750.66, 'total_interest': 122750.66}
{'monthly_emi': 10413.88, 'total_payment': 2499330.91, 'total_interest': 1299330.91}
422 ['body', 'months'] Input should be greater than 0
```

<details><summary>Hint 1</summary>

Write the EMI formula as a plain function first and check it with `print()`. Add FastAPI only when the numbers match.
</details>

<details><summary>Hint 2</summary>

Round only at the end. If you round the EMI first and then multiply by the number of months, the totals differ slightly from the expected output.
</details>

<details><summary>Hint 3</summary>

Declare the response model with a return type hint: `def emi(request: EmiRequest) -> EmiQuote:`.
</details>

---

### Exercise 6: Task tracker

Build a small in-memory task API. Store tasks in a module-level dictionary keyed by task ID.

- `POST /tasks` accepts `{"title": ..., "priority": ...}`. `title` needs at least 3 characters. `priority` is an integer from 1 to 5, default 3. Assign IDs 1, 2, 3 in order. Return the stored task, which also has `"done": false`.
- `GET /tasks/{task_id}` returns one task, or status 404 with the detail `Task <id> not found`.
- `GET /tasks` returns the count and the list of all tasks.

Expected output for: create "Revise pandas" with priority 2, create "Build the prediction API" without a priority, get task 2, get task 7, list all tasks, and create a task with title "Go" and priority 9 (print `loc` and `msg` of each problem):

```
{'id': 1, 'title': 'Revise pandas', 'priority': 2, 'done': False}
{'id': 2, 'title': 'Build the prediction API', 'priority': 3, 'done': False}
{'id': 2, 'title': 'Build the prediction API', 'priority': 3, 'done': False}
404 {'detail': 'Task 7 not found'}
{'count': 2, 'tasks': [{'id': 1, 'title': 'Revise pandas', 'priority': 2, 'done': False}, {'id': 2, 'title': 'Build the prediction API', 'priority': 3, 'done': False}]}
422 [(['body', 'title'], 'String should have at least 3 characters'), (['body', 'priority'], 'Input should be less than or equal to 5')]
```

<details><summary>Hint 1</summary>

A field can have both a default and constraints: `Field(default=3, ge=1, le=5)`.
</details>

<details><summary>Hint 2</summary>

The next ID can be calculated from the number of tasks already stored. `list(TASKS.values())` gives the list of all tasks.
</details>

<details><summary>Hint 3</summary>

The data is held in memory, so it is lost when the server restarts, and with `--reload` every save restarts the server. This is expected for an in-memory store. Real services keep such data in a database, which later projects use.
</details>

---

## Level 3: Challenge

### Exercise 7: Fix the broken API

The code below contains **four** deliberate errors. Save it as `ex7/main.py`, write a test script, and fix the errors one at a time, reading each error message before you change anything.

```python
from fastapi import FastAPI
from pydantic import BaseModel

api = FastAPI(title="Shop API")


class Product(BaseModel):
    name: str
    price: float


PRODUCTS = {1: {"name": "Notebook", "price": 60.0}}


@app.get("/products/{product_id}")
def get_product(id: int):
    return PRODUCTS[product_id]


@app.post("/products/price-with-gst")
def price_with_gst(product: Product):
    return {"name": product.name, "price_with_gst": product.price * 1.18}
```

Your test script requests product 1, product 5, and the GST price for `{"name": "Pen", "price": 99.99}`. When everything is fixed, the expected output is:

```
200 {'name': 'Notebook', 'price': 60.0}
404 {'detail': 'Product 5 not found'}
200 {'name': 'Pen', 'price_with_gst': 117.99}
```

<details><summary>Hint 1</summary>

The first error appears before any request is sent, when Python imports the module. Read the `NameError` and compare the name in the decorator with the name of the application object.
</details>

<details><summary>Hint 2</summary>

Look at the route `/products/{product_id}` and the function's parameter list. What does FastAPI do with a parameter whose name is not in the route?
</details>

<details><summary>Hint 3</summary>

Requesting a product that does not exist raises a `KeyError` inside the function. `TestClient` shows it as a traceback; a real server would return `500 Internal Server Error`. A missing item should return 404.
</details>

<details><summary>Hint 4</summary>

`99.99 * 1.18` is `117.98819999999999` because of floating-point precision (Day 2). Money values should be rounded to 2 decimal places.
</details>

---

### Exercise 8: Never return a password

Create `POST /users`. The request model `UserIn` has `username` (at least 3 characters), `email` (string) and `password` (at least 8 characters). The response model `UserOut` has `username`, `email` and `is_active` (default `True`).

Inside the function, build and return a dictionary that deliberately **includes** the password, as a faulty function might. The response model must ensure that the password is never sent.

Test with a valid user, check whether the key `password` is in the response, and send a short password.

Expected output:

```
200 {'username': 'riya_s', 'email': 'riya@example.com', 'is_active': True}
False
422 ['body', 'password'] - String should have at least 8 characters
```

<details><summary>Hint 1</summary>

Use two separate models: one for what the client sends in, one for what the API sends out. Separate input and output models are a standard pattern in production APIs.
</details>

<details><summary>Hint 2</summary>

`{**user.model_dump(), "is_active": True}` builds a dictionary with every input field plus one more. Declare `-> UserOut` on the function and check which fields FastAPI removes.
</details>

<details><summary>Hint 3</summary>

In a real system a password is never stored as plain text either; it is stored as a hash. This exercise is about the response only.
</details>

---

## Project: Wine Class Prediction API

Build a complete prediction service for scikit-learn's bundled wine dataset, which needs no download. Create the folder `my-code/wine_api/`.

**Requirements**

- [ ] `train_model.py` loads the data with `load_wine(as_frame=True)` and keeps only four columns: `alcohol`, `malic_acid`, `color_intensity` and `proline`
- [ ] It splits the data with `test_size=0.2`, `random_state=42` and `stratify`, trains a `Pipeline` of `StandardScaler` and `LogisticRegression(max_iter=1000)`, and prints the test accuracy
- [ ] It saves one bundle with `joblib`: the model, the feature names, the class names and the test accuracy
- [ ] `main.py` loads the bundle once at module level, with a path built from `Path(__file__).parent`
- [ ] A `WineFeatures` request model with realistic constraints: alcohol 10 to 16, malic acid above 0 and at most 7, colour intensity above 0 and at most 15, proline 200 to 2000
- [ ] `GET /health` returns `{"status": "ok"}`
- [ ] `GET /model-info` returns the model name, features, classes and test accuracy
- [ ] `POST /predict` returns the predicted class name and the confidence, rounded to 3 decimal places, through a response model
- [ ] `POST /predict-batch` accepts `{"items": [...]}` with 1 to 50 wine samples and returns a list of predictions
- [ ] `test_main.py` has at least five tests: health, model info, one valid prediction, one out-of-range value (422), and an empty batch (422)
- [ ] `python -m pytest` passes
- [ ] a short `README.md` explains how to train the model, start the server and run the tests

**Sample run**

```
> python train_model.py
Test accuracy: 0.944
Saved model to wine_model.joblib
```

Checks from `try_api.py`:

```
{'status': 'ok'}
{'model': 'LogisticRegression', 'features': ['alcohol', 'malic_acid', 'color_intensity', 'proline'], 'classes': ['class_0', 'class_1', 'class_2'], 'test_accuracy': 0.944}
{'wine_class': 'class_0', 'confidence': 0.946}
[{'wine_class': 'class_0', 'confidence': 0.946}, {'wine_class': 'class_1', 'confidence': 0.99}, {'wine_class': 'class_2', 'confidence': 0.986}]
422 ['body', 'proline'] Input should be less than or equal to 2000
422 List should have at least 1 item after validation, not 0
```

The three samples used above:

| alcohol | malic_acid | color_intensity | proline |
|---|---|---|---|
| 13.2 | 1.8 | 5.6 | 1100 |
| 12.3 | 1.7 | 2.9 | 520 |
| 13.1 | 3.3 | 8.5 | 620 |

The out-of-range check sends the first sample with `proline` set to `5000`.

<details><summary>Hint 1</summary>

This model is trained on a DataFrame with column names, so predict on a one-row DataFrame with the same column names in the same order: `pd.DataFrame([features.model_dump()])[feature_names]`. Predicting on a plain list works but prints a warning about missing feature names.
</details>

<details><summary>Hint 2</summary>

A list field can have length constraints: `items: list[WineFeatures] = Field(min_length=1, max_length=50)`. A return type of `list[WinePrediction]` works as a response model.
</details>

<details><summary>Hint 3</summary>

Write one helper function that takes a list of `WineFeatures` and returns a list of predictions. Both endpoints call it, so the prediction logic exists in one place only.
</details>

<details><summary>Hint 4</summary>

`model[-1]` is the last step of a `Pipeline`. `type(obj).__name__` gives the class name of any object as a string.
</details>

**Extensions**

- Add a `probabilities` field that returns all three class probabilities as a dictionary.
- Log every prediction (input and output) to a CSV file with the `csv` module from Day 11.
- Compare the API's batch speed with single predictions: time 50 single calls against one batch call of 50 items.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Wine class prediction API project completed, with all tests passing
- [ ] Explored at least one of your APIs in the browser at `/docs`, using **Try it out**
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub (do not commit `.joblib` files larger than a few MB; for this project the file is small)

Next: [Day 28: Interview Practice and Debugging](../day-28-interview-practice/lesson.md)
