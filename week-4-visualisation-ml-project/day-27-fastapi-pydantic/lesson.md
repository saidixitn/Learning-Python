# Day 27: FastAPI and Pydantic

On Day 15 you were the **client**: your Python script sent requests to a weather service and read the JSON it returned. Today you build the other side, the server. A trained model saved in a `.joblib` file is useful only to you. Once it sits behind an API, any website, mobile app or other program can send it data and receive a prediction. This lesson covers FastAPI, the web framework used to build such APIs in Python, and Pydantic, the library that checks every piece of incoming data before your code touches it. At the end you train a small model and serve its predictions through your own API. This is the standard way machine learning models, and later AI features built on large language models, are delivered to users.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what an API server does and how a request travels through it
- Install FastAPI and Uvicorn inside your virtual environment
- Create a FastAPI application with GET and POST endpoints
- Run the server with `uvicorn main:app --reload` and use the interactive documentation at `/docs`
- Read path parameters and query parameters, with automatic type conversion
- Define Pydantic models with field constraints, and read a validation error
- Accept a JSON request body and return a response model
- Return a proper error with `HTTPException`
- Train and save a scikit-learn model, then serve its predictions through an endpoint
- Test every endpoint with `TestClient` and `pytest`

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **API server** | A program that waits for HTTP requests and sends back responses, usually JSON | your prediction service |
| **Web framework** | A library that handles the repetitive work of a web server so you write only the logic | FastAPI |
| **FastAPI** | A modern Python web framework for building APIs, built on type hints | `app = FastAPI()` |
| **Application object** | The `FastAPI` object on which every endpoint is registered | `app = FastAPI()` |
| **Endpoint** | One URL path combined with one HTTP method that the server responds to | `POST /predict` |
| **Path operation function** | The Python function FastAPI calls when a request arrives at an endpoint | `def predict(...)` |
| **ASGI server** | A program that receives network traffic and passes each request to a Python web application | Uvicorn |
| **Uvicorn** | The ASGI server used to run a FastAPI application | `uvicorn main:app` |
| **Localhost** | The name for your own computer on the network; its address is `127.0.0.1` | `http://127.0.0.1:8000` |
| **Port** | A numbered channel on a computer; each running server listens on one port | `8000` |
| **Auto-reload** | A development mode in which the server restarts automatically when you save a file | `--reload` |
| **Path parameter** | A variable part of the URL path, written in curly braces in the route | `/orders/{order_id}` |
| **Query parameter** | A `name=value` pair after `?` in the URL, used for optional settings and filters | `?city=Pune&limit=5` |
| **Request body** | Data sent inside the request itself, usually JSON, typically with POST | `{"distance_km": 3.5}` |
| **Pydantic** | A library that validates data against classes declared with type hints | `class Order(BaseModel)` |
| **Pydantic model** | A class that inherits from `BaseModel` and describes the shape and types of some data | `IrisFeatures` |
| **Validation** | Checking that data has the expected types and values before it is used | `age` must be an integer |
| **Type coercion** | Converting a value to the declared type when the conversion is safe | `"31"` becomes `31` |
| **Field constraint** | A rule on a single field, declared with `Field()` | `Field(gt=0, le=30)` |
| **`ValidationError`** | The exception Pydantic raises when data does not match a model | `age="twenty"` |
| **422 Unprocessable Entity** | The status code FastAPI returns when request data fails validation | a missing field |
| **`HTTPException`** | A FastAPI exception that stops the request and sends an error status code and message | `HTTPException(404, ...)` |
| **Response model** | A Pydantic model that defines and filters what an endpoint returns | `-> Prediction` |
| **OpenAPI** | A standard, machine-readable description of an API's endpoints and data | `/openapi.json` |
| **Swagger UI** | An interactive web page, generated from the OpenAPI description, for trying an API | `/docs` |
| **`TestClient`** | A FastAPI tool that sends requests to your app in memory, without starting a server | `client.get("/")` |
| **Health check endpoint** | A cheap endpoint that monitoring tools call to confirm a service is running | `GET /health` |
| **Inference** | Using a trained model to make a prediction on new data | `model.predict(row)` |
| **Model serving** | Making a trained model available to other programs, usually through an API | `POST /predict` |

Terms used from earlier days: HTTP method, status code, URL and JSON (Day 15); decorator (Day 17); type hint and `pytest` (Day 16); class and inheritance (Days 13 and 14); `Pipeline`, serialisation and `joblib` (Day 26).

## Recall

1. What does a decorator such as `@timer` placed above `def load_data():` do?
2. Which status code means "success", and which means "not found"?
3. What do `joblib.dump(model, path)` and `joblib.load(path)` do?

<details>
<summary>Answers</summary>

1. It passes the function to `timer` and binds the name `load_data` to whatever `timer` returns, usually a wrapper that adds behaviour around the original function (Day 17).
2. `200` means OK. `404` means Not Found (Day 15).
3. `joblib.dump` saves a Python object, such as a trained pipeline, to a file. `joblib.load` reads the file and rebuilds the object, ready to call `predict()` (Day 26).

</details>

---

## 1. What an API Server Does

An **API server** is a program that runs continuously, waits for HTTP requests, and answers each one with a response. On Day 15 you used servers written by other people. Today you write one.

![A prediction API. The client sends JSON to POST /predict. FastAPI checks it with a Pydantic model, sends bad input back as a 422 error, passes good input to the trained model, and returns the prediction as JSON.](images/api-server.svg)

The path of a single request:

```
Client (browser, mobile app, Python script)
   |
   |  1. HTTP request:  POST /predict   body: {"sepal_length": 5.1, ...}
   v
Uvicorn (ASGI server)            receives the network traffic
   |
   v
FastAPI application              2. finds the endpoint for POST /predict
   |                             3. validates the body with a Pydantic model
   |                             4. calls your path operation function
   |                             5. converts the return value to JSON
   v
Client receives:  200 OK   body: {"species": "setosa", "confidence": 0.981}
```

Real-world example: when a food delivery app shows "Arriving in 32 minutes", the app on your phone is the client. It sends your location and the restaurant to an API server. The server runs a trained model and returns the estimate as JSON. The phone app never contains the model; it only calls the endpoint.

Two pieces of software share the work:

- **FastAPI** is a **web framework**: a library that handles routing, validation and JSON conversion, so you write only the logic of each endpoint.
- **Uvicorn** is an **ASGI server** (Asynchronous Server Gateway Interface). It handles the network side: it listens for connections and passes each request to your FastAPI application.

Why FastAPI: it uses ordinary Python type hints (Day 16) to validate input, it generates interactive documentation automatically, and it is one of the most widely used frameworks for serving machine learning models and AI applications.

---

## 2. Installing FastAPI and Uvicorn

Open a terminal in your course folder and activate the virtual environment you created on Day 12:

```
.venv\Scripts\activate
```

On macOS or Linux the command is `source .venv/bin/activate`. The prompt now starts with `(.venv)`.

Install the three packages, pinned to the versions used in this course:

```
pip install fastapi==0.168.3 uvicorn==0.58.0 httpx==0.29.0
```

| Package | Purpose |
|---|---|
| `fastapi` | the web framework; it installs `pydantic` automatically |
| `uvicorn` | the server that runs your application |
| `httpx` | an HTTP client library that `TestClient` uses to send test requests |

You also need `scikit-learn==1.10.0` (installed on Day 25) and `pytest==9.2.0` (installed on Day 16). Check that everything is present:

```
python -c "import fastapi, pydantic, uvicorn; print(fastapi.__version__, pydantic.__version__)"
```

Output:

```
0.168.3 2.14.4
```

Add the new packages to your `requirements.txt` with the same pinned versions, as you learned on Day 12.

---

## 3. Your First FastAPI Application

Create the folder `my-code/demo_api/` and, inside it, the file `main.py`:

![How a request finds its endpoint. GET / matches the endpoint registered with @app.get("/"), so FastAPI calls read_root(), converts the returned dictionary to JSON and sends 200 with {"message": "API is running"}. GET /menu matches no endpoint, so FastAPI sends 404 with {"detail": "Not Found"}.](images/routing.svg)

```python
from fastapi import FastAPI

app = FastAPI(title="Day 27 Demo API")


@app.get("/")
def read_root():
    return {"message": "API is running"}
```

How it works:

- `app = FastAPI(...)` creates the **application object**. Every endpoint is registered on this object. The `title` appears in the documentation page.
- `@app.get("/")` is a decorator (Day 17). It registers the function below it as the handler for **GET** requests to the path `/`. The combination of a method and a path is called an **endpoint**.
- `read_root` is a **path operation function**: the function FastAPI calls when a matching request arrives.
- The function returns an ordinary dictionary. FastAPI serialises it (serialisation, Day 26): it converts the dictionary into JSON text and sends it with the status code `200`.

There is one decorator for each HTTP method: `@app.get`, `@app.post`, `@app.put` and `@app.delete`. Use GET to read data and POST to send data that the server must process.

---

## 4. Running the Server with Uvicorn

In the terminal, move into the folder that contains `main.py` and start the server:

```
cd my-code/demo_api
uvicorn main:app --reload
```

Output (folder paths and process numbers will differ on your computer):

```
INFO:     Will watch for changes in these directories: ['C:\\Users\\you\\Learning-Python\\week-4-visualisation-ml-project\\day-27-fastapi-pydantic\\my-code\\demo_api']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [28720] using StatReload
INFO:     Started server process [28392]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

Read the command in three parts:

| Part | Meaning |
|---|---|
| `main` | the module: the file `main.py` in the current folder |
| `app` | the variable inside that module that holds the FastAPI object |
| `--reload` | **auto-reload**: restart the server every time you save a file; use it only during development |

The address `http://127.0.0.1:8000` has two parts. `127.0.0.1` is **localhost**: your own computer. `8000` is the **port**, a numbered channel on which the server listens. Only one program can listen on a given port at a time.

Open `http://127.0.0.1:8000` in your browser. The page shows the JSON response:

```
{"message":"API is running"}
```

At the same time, the terminal logs every request it receives (the number after `127.0.0.1:` will differ):

```
INFO:     127.0.0.1:43098 - "GET / HTTP/1.1" 200 OK
```

Now open `http://127.0.0.1:8000/menu`, a path that does not exist. The browser shows `{"detail":"Not Found"}` and the log shows `404 Not Found`.

The server keeps running until you stop it. Press `Ctrl + C` in the terminal to stop it. While it runs, the terminal is busy; open a second terminal for other commands.

---

## 5. The Interactive Documentation at `/docs`

With the server running, open `http://127.0.0.1:8000/docs`.

FastAPI generates this page automatically. It is called **Swagger UI**: an interactive page that lists every endpoint, the data each one expects, and the responses it can return. For any endpoint:

1. Click the endpoint to expand it.
2. Click **Try it out**.
3. Fill in the parameters or the request body.
4. Click **Execute** and read the response code and body below.

The page is built from an **OpenAPI** description: a standard, machine-readable description of your API. You can see the raw description at `http://127.0.0.1:8000/openapi.json`. A second documentation style is available at `http://127.0.0.1:8000/redoc`.

Why this matters: when a frontend developer or another team needs to use your model, you send them the `/docs` link instead of writing a manual. The documentation is generated from your code, so it is always up to date.

---

## 6. Testing an API with `TestClient`

Clicking in a browser is useful for exploring, but it is slow and cannot be repeated automatically. **`TestClient`** sends requests directly to your application in memory. It does not need a running server or a free port.

Create `try_root.py` in the same folder as `main.py`:

```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

response = client.get("/")
print(response.status_code)
print(response.json())
print(response.headers["content-type"])

response = client.get("/menu")
print(response.status_code)
print(response.json())
```

Run it with `python try_root.py`. Output:

```
C:\...\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
200
{'message': 'API is running'}
application/json
404
{'detail': 'Not Found'}
```

The first two lines are a warning, not an error. The program continues and every result is correct. The warning says that a newer HTTP client package, `httpx2`, is now preferred by the testing tool. Your tests work with `httpx`. If you want to remove the warning, run `pip install httpx2`. To keep the outputs short, the warning lines are not repeated in the rest of this lesson.

How it works:

- `client.get("/")` sends a GET request and returns a response object, the same kind of object you used with `requests` on Day 15.
- `response.status_code` is the status code as an integer.
- `response.json()` parses the JSON body into a Python dictionary.
- `client.post(path, json=...)` sends a POST request with a JSON body. You will use it in Section 12.

---

## 7. Path Parameters

A **path parameter** is a variable part of the URL path. You write it in curly braces in the route and add a function parameter with the same name.

![Everything in a URL is text. For /orders/101 FastAPI extracts the text "101", the type hint order_id: int converts it to the integer 101, and get_order runs and returns status 200. For /orders/abc the text "abc" cannot be converted, so FastAPI returns 422 and get_order never runs.](images/path-convert.svg)

Real-world example: an order-tracking endpoint for a food delivery service. Replace the contents of `main.py` with:

```python
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Food Delivery Demo API")

ORDERS = {
    101: {"customer": "Riya", "status": "preparing", "total": 450.0},
    102: {"customer": "Arjun", "status": "out for delivery", "total": 780.5},
}


@app.get("/")
def read_root():
    return {"message": "API is running"}


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    if order_id not in ORDERS:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return {"order_id": order_id, **ORDERS[order_id]}
```

Test it with `TestClient`, in a new file `try_orders.py` in the same folder:

```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

response = client.get("/orders/101")
print(response.status_code)
print(response.json())

response = client.get("/orders/abc")
print(response.status_code)
print(response.json())

response = client.get("/orders/99")
print(response.status_code)
print(response.json())
```

Output:

```
200
{'order_id': 101, 'customer': 'Riya', 'status': 'preparing', 'total': 450.0}
422
{'detail': [{'type': 'int_parsing', 'loc': ['path', 'order_id'], 'msg': 'Input should be a valid integer, unable to parse string as an integer', 'input': 'abc'}]}
404
{'detail': 'Order 99 not found'}
```

How it works:

1. Everything in a URL is text. For `/orders/101`, FastAPI extracts the text `"101"`.
2. The type hint `order_id: int` tells FastAPI to convert that text to an integer. Your function receives the integer `101`, so the dictionary lookup `ORDERS[101]` works.
3. For `/orders/abc`, the conversion is impossible. FastAPI does not call your function at all. It returns status **422** with a description of the problem.
4. `{"order_id": order_id, **ORDERS[order_id]}` builds a new dictionary. `**` unpacks the stored order's key-value pairs into it; it is the same operator you used for `**kwargs` on Day 9.

### Reading a validation error

Every 422 response has the same structure: a `detail` list with one dictionary per problem.

![The parts of a 422 response body. detail is a list with one dictionary per problem. type is a short code, int_parsing. loc, the part to read first, gives where the bad value came from and its name: path, order_id. msg is a readable description, Input should be a valid integer. input is the value received, abc.](images/error-422.svg)

| Key | Meaning | Value above |
|---|---|---|
| `type` | a short code for the kind of error | `int_parsing` |
| `loc` | the location of the bad value: where it came from, then its name | `['path', 'order_id']` |
| `msg` | a readable description | `Input should be a valid integer, ...` |
| `input` | the value that was received | `'abc'` |

Learn to read `loc` first. It tells you exactly which value was wrong and whether it was in the path, the query string or the body.

---

## 8. Query Parameters

A **query parameter** is a `name=value` pair after the `?` in a URL. Several pairs are joined with `&`:

![Two URLs. In /orders/101 the last part, 101, is a path parameter that fills order_id. In /restaurants?city=Pune&min_rating=4.0&limit=5 the part after the question mark is the query string: name=value pairs joined by ampersands.](images/url-params.svg)

```
/restaurants?city=Pune&min_rating=4.0&limit=5
```

Query parameters are used for searching, filtering, sorting and paging. In FastAPI, any function parameter that is **not** in the path is treated as a query parameter. A parameter with a default value is optional; a parameter without one is required.

Add this to `main.py`:

```python
RESTAURANTS = [
    {"name": "Spice Route", "city": "Pune", "rating": 4.5, "veg_only": False},
    {"name": "Green Leaf", "city": "Pune", "rating": 4.2, "veg_only": True},
    {"name": "Coastal Kitchen", "city": "Chennai", "rating": 4.7, "veg_only": False},
    {"name": "Dosa Corner", "city": "Chennai", "rating": 4.1, "veg_only": True},
    {"name": "Tandoor House", "city": "Pune", "rating": 3.9, "veg_only": False},
]


@app.get("/restaurants")
def list_restaurants(city: str, min_rating: float = 0.0, veg_only: bool = False, limit: int = 10):
    results = []
    for restaurant in RESTAURANTS:
        if restaurant["city"].lower() != city.lower():
            continue
        if restaurant["rating"] < min_rating:
            continue
        if veg_only and not restaurant["veg_only"]:
            continue
        results.append(restaurant["name"])
    return {"city": city, "count": len(results[:limit]), "restaurants": results[:limit]}
```

Add these lines to the end of `try_orders.py` and run it again:

```python
print(client.get("/restaurants", params={"city": "Pune"}).json())
print(client.get("/restaurants", params={"city": "pune", "min_rating": 4.0}).json())
print(client.get("/restaurants?city=Chennai&veg_only=true").json())
print(client.get("/restaurants?city=Pune&limit=1").json())

response = client.get("/restaurants")
print(response.status_code)
print(response.json())
```

Output:

```
{'city': 'Pune', 'count': 3, 'restaurants': ['Spice Route', 'Green Leaf', 'Tandoor House']}
{'city': 'pune', 'count': 2, 'restaurants': ['Spice Route', 'Green Leaf']}
{'city': 'Chennai', 'count': 1, 'restaurants': ['Dosa Corner']}
{'city': 'Pune', 'count': 1, 'restaurants': ['Spice Route']}
422
{'detail': [{'type': 'missing', 'loc': ['query', 'city'], 'msg': 'Field required', 'input': None}]}
```

How it works:

- `city: str` has no default, so it is required. Leaving it out produces a 422 error with type `missing` and location `['query', 'city']`.
- `min_rating`, `veg_only` and `limit` have defaults, so they are optional.
- The text `"4.0"` is converted to the float `4.0`, and the text `"true"` is converted to the Boolean `True`. FastAPI accepts `true`, `false`, `1`, `0`, `yes` and `no` for a `bool`. Any other text, such as `veg_only=maybe`, produces a 422 error.
- `params={"city": "Pune"}` builds the query string for you, exactly as in the `requests` library (Day 15).

A parameter that may be absent and has no sensible default is written with `None`: `cuisine: str | None = None`. Inside the function, check `if cuisine is not None:` before using it.

| Use a path parameter when | Use a query parameter when |
|---|---|
| the value identifies one specific resource | the value filters, sorts or configures a result |
| `/orders/101` | `/restaurants?city=Pune` |
| it is always required | it is often optional |

---

## 9. Returning Errors with `HTTPException`

When your code detects a problem, such as an order that does not exist, it should return the correct status code instead of crashing or returning `None`. `HTTPException` does this:

![A request for GET /orders/99. get_order checks whether order 99 exists. If it did, the order would come back as JSON with status 200. It does not, so raise HTTPException sends status 404 with the detail Order 99 not found.](images/http-404.svg)

```python
raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
```

`raise` (Day 10) stops the function immediately. FastAPI catches the exception and sends a response with the given status code and a JSON body `{"detail": "..."}`. You saw the result in Section 7:

```
404
{'detail': 'Order 99 not found'}
```

Choose the status code that describes the problem:

| Code | Meaning | Typical use |
|---|---|---|
| `400` | Bad Request | the input is valid in type but not acceptable, such as a start date after the end date |
| `404` | Not Found | the requested item does not exist |
| `422` | Unprocessable Entity | the input failed validation; FastAPI returns this automatically |
| `500` | Internal Server Error | an unhandled exception in your code; this always indicates a bug |

A client program reads the status code first. A correct code allows the client to react correctly, for example by showing "Order not found" instead of a generic failure message.

---

## 10. Pydantic Models

Path and query parameters handle a few simple values. Real requests often carry a structured object, such as an order with several fields. **Pydantic** describes such objects with classes.

![Data goes into the Customer model, where age is declared as int. The text "31" is converted safely to the integer 31. The text "twenty" cannot be converted, so Pydantic raises a ValidationError.](images/pydantic-validate.svg)

A **Pydantic model** is a class that inherits from `BaseModel` (inheritance, Day 14). Each class attribute with a type hint becomes a field. Pydantic works on its own, without FastAPI, so start there. Create `models_demo.py`:

```python
from pydantic import BaseModel


class Customer(BaseModel):
    name: str
    age: int
    city: str = "Pune"
    is_premium: bool = False


customer = Customer(name="Riya", age=24)
print(customer)
print(customer.name, customer.age, customer.city)

customer = Customer(name="Arjun", age="31", is_premium="yes")
print(customer.age, type(customer.age))
print(customer.is_premium)
print(customer.model_dump())
print(customer.model_dump_json())
```

Output:

```
name='Riya' age=24 city='Pune' is_premium=False
Riya 24 Pune
31 <class 'int'>
True
{'name': 'Arjun', 'age': 31, 'city': 'Pune', 'is_premium': True}
{"name":"Arjun","age":31,"city":"Pune","is_premium":true}
```

How it works:

- You create an object with keyword arguments. Fields with a default value (`city`, `is_premium`) are optional.
- `age="31"` is a string, but the field is declared as `int`. Pydantic converts it to the integer `31`. This is **type coercion**: converting a value to the declared type when the conversion is safe and unambiguous.
- `model_dump()` returns the data as a dictionary. `model_dump_json()` returns it as JSON text. Note `true` in lowercase: that is JSON, not Python.

You write no `__init__` method. Pydantic creates it from the field declarations, in the same way as the dataclasses you met on Day 14. The difference is that a Pydantic model **checks** the values.

### When validation fails

**Validation** means checking that data has the expected types and values before it is used. When a value cannot be converted, Pydantic raises a **`ValidationError`**:

```python
from pydantic import BaseModel, ValidationError


class Customer(BaseModel):
    name: str
    age: int
    city: str = "Pune"
    is_premium: bool = False


try:
    Customer(name="Meera", age="twenty")
except ValidationError as error:
    print(error)
```

Output:

```
1 validation error for Customer
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='twenty', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```

Read it from the top: how many errors, which model, which field (`age`), what went wrong, and the value received. This is the same information FastAPI placed in the 422 response in Section 7, because FastAPI uses Pydantic for all of its validation.

Why this matters: without validation, the text `"twenty"` would travel into your calculations and fail somewhere deep inside, with a confusing traceback. Validation rejects bad data at the entrance, with a clear message. This is the rule "validate all input" applied automatically.

---

## 11. Field Constraints

Types alone are often not enough. An order cannot contain `0` items, and a delivery distance of `450` km is not realistic. A **field constraint** is a rule on one field, declared with `Field()`:

![The three field constraints in OrderRequest. customer_name with min_length=2: "R" has 1 character and is rejected, "Riya" is accepted. items with gt=0 and le=20: 0 is rejected because it is not greater than 0, while 3 is accepted. distance_km with gt=0 and le=30: 45 is rejected for being above 30, while 4.5 is accepted. Pydantic reports all three problems at once.](images/field-constraints.svg)

```python
from pydantic import BaseModel, Field, ValidationError


class OrderRequest(BaseModel):
    customer_name: str = Field(min_length=2, max_length=50)
    items: int = Field(gt=0, le=20)
    distance_km: float = Field(gt=0, le=30)
    coupon: str | None = None


order = OrderRequest(customer_name="Riya", items=3, distance_km=4.5)
print(order)

try:
    OrderRequest(customer_name="R", items=0, distance_km=45)
except ValidationError as error:
    print(error.error_count())
    for problem in error.errors():
        print(problem["loc"], "-", problem["msg"])
```

Output:

```
customer_name='Riya' items=3 distance_km=4.5 coupon=None
3
('customer_name',) - String should have at least 2 characters
('items',) - Input should be greater than 0
('distance_km',) - Input should be less than or equal to 30
```

| Constraint | Meaning | Applies to |
|---|---|---|
| `gt=0` | greater than | numbers |
| `ge=0` | greater than or equal to | numbers |
| `lt=100` | less than | numbers |
| `le=30` | less than or equal to | numbers |
| `min_length=2` | at least this many characters (or items) | strings, lists |
| `max_length=50` | at most this many characters (or items) | strings, lists |

Points to note:

- Pydantic reports **all** problems at once, not only the first. `error.errors()` returns a list of dictionaries, one per problem.
- `coupon: str | None = None` declares an optional field: it may be a string or `None`, and it defaults to `None`.
- Pydantic will not silently lose information. `items=2.5` raises an error (`Input should be a valid integer, got a number with a fractional part`), because converting `2.5` to `2` would change the value.
- Fields that are not declared in the model are ignored by default. Sending `tip=20` to `OrderRequest` raises no error, and `tip` does not appear in the object.

---

## 12. Request Bodies with POST

When a client needs to send an object, it places JSON in the **request body**, usually with a POST request. In FastAPI you declare a function parameter whose type is a Pydantic model. FastAPI then reads the body, validates it against the model, and passes your function a ready-made object.

![Where FastAPI reads each parameter. A name that appears in the route, such as order_id in /orders/{order_id}, comes from the path. A simple type that is not in the route, such as city: str, comes from the query string, as in ?city=Pune. A Pydantic model type, such as request: DeliveryRequest, comes from the JSON body. The same word, path, query or body, starts the loc of a 422 error.](images/param-sources.svg)

Real-world example: a delivery-fee calculator. Orders of Rs. 499 or more are delivered free. Otherwise the fee is Rs. 20 plus Rs. 8 per km. Rain adds a Rs. 25 surcharge in all cases. Create `fee_api.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Delivery Fee API")


class DeliveryRequest(BaseModel):
    distance_km: float = Field(gt=0, le=30)
    order_value: float = Field(ge=0)
    is_raining: bool = False


class DeliveryQuote(BaseModel):
    distance_km: float
    fee: float
    free_delivery: bool


@app.post("/delivery-fee")
def delivery_fee(request: DeliveryRequest) -> DeliveryQuote:
    if request.order_value >= 499:
        fee = 0.0
    else:
        fee = 20 + 8 * request.distance_km
    if request.is_raining:
        fee = fee + 25
    return DeliveryQuote(
        distance_km=request.distance_km,
        fee=round(fee, 2),
        free_delivery=fee == 0,
    )
```

Test it in `try_fee.py`:

```python
from fastapi.testclient import TestClient

from fee_api import app

client = TestClient(app)

response = client.post("/delivery-fee", json={"distance_km": 3.5, "order_value": 250})
print(response.status_code)
print(response.json())

response = client.post("/delivery-fee", json={"distance_km": 6, "order_value": 650, "is_raining": True})
print(response.json())

response = client.post("/delivery-fee", json={"distance_km": 0, "order_value": "abc"})
print(response.status_code)
for problem in response.json()["detail"]:
    print(problem["loc"], "-", problem["msg"])

response = client.get("/delivery-fee")
print(response.status_code, response.json())
```

Output:

```
200
{'distance_km': 3.5, 'fee': 48.0, 'free_delivery': False}
{'distance_km': 6.0, 'fee': 25.0, 'free_delivery': False}
422
['body', 'distance_km'] - Input should be greater than 0
['body', 'order_value'] - Input should be a valid number, unable to parse string as a number
405 {'detail': 'Method Not Allowed'}
```

How it works:

1. `client.post(..., json={...})` sends the dictionary as a JSON body.
2. FastAPI sees that `request` has the type `DeliveryRequest`, a Pydantic model, so it reads the parameter from the **body** rather than from the query string.
3. Inside the function, `request.distance_km` is already a validated `float`. You write no checks of your own for type or range.
4. The second request: the order is above Rs. 499, so the fee starts at `0.0`, and rain adds Rs. 25. `distance_km` was sent as `6` and returned as `6.0`, because the field is a `float`.
5. Invalid data never reaches your function. The `loc` now begins with `'body'`.
6. The endpoint accepts only POST. A GET request to the same path returns **405 Method Not Allowed**.

Where FastAPI looks for each parameter:

| Declaration | Read from |
|---|---|
| the name appears in the route, as `{order_id}` | the path |
| a simple type (`int`, `str`, `float`, `bool`) not in the route | the query string |
| a Pydantic model type | the JSON body |

---

## 13. Response Models

A **response model** is a Pydantic model that defines what an endpoint returns. In the example above, the return type hint `-> DeliveryQuote` declares it. FastAPI uses the response model to:

![The function returns username, email and password_hash. The response model declares only username and email, so only those two fields reach the client. The password hash is never sent.](images/response-model.svg)

1. validate your own output, so a bug in your function cannot send malformed data to clients;
2. **filter** the output, so only the declared fields are sent;
3. document the response format on the `/docs` page.

Filtering is important for security. Suppose your function builds a user record that includes a password hash. If the response model declares only `username` and `email`, the hash is never sent, even if your function returns it by mistake. You will use this in Practice Exercise 8.

An alternative syntax, which you will see in older code and documentation, places the model in the decorator: `@app.post("/delivery-fee", response_model=DeliveryQuote)`. Both forms do the same thing.

---

## 14. Serving a Trained Model

Everything is now in place to serve a machine learning model. The work is split into two scripts with separate jobs:

![train_model.py runs once, or whenever you retrain, and saves iris_model.joblib. main.py loads that file once, when the server starts, which took 1269.7 milliseconds in the sample run. Every request then reuses the model in memory, and one prediction took 7.4 milliseconds.](images/load-once.svg)

| Script | Job | When it runs |
|---|---|---|
| `train_model.py` | train the model, evaluate it, save it to a file | once, or whenever you retrain |
| `main.py` | load the saved model and answer prediction requests | every time the server starts |

Separating them means the server never trains anything. Training can take minutes or hours; serving a prediction must take milliseconds.

The example uses the iris dataset that ships with scikit-learn, so no download is needed. Each flower has four measurements in centimetres, and the model predicts one of three species.

### Step 1: Train and save the model

Create the folder `my-code/prediction_api/` and the file `train_model.py`:

```python
from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

MODEL_PATH = Path(__file__).parent / "iris_model.joblib"

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000)),
])
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))
print(f"Features: {iris.feature_names}")
print(f"Classes : {iris.target_names.tolist()}")
print(f"Test accuracy: {accuracy:.3f}")

bundle = {"model": model, "class_names": iris.target_names.tolist()}
joblib.dump(bundle, MODEL_PATH)
print(f"Saved model to {MODEL_PATH.name}")
```

Run it with `python train_model.py`. Output:

```
Features: ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
Classes : ['setosa', 'versicolor', 'virginica']
Test accuracy: 0.933
Saved model to iris_model.joblib
```

How it works:

- `__file__` is a variable Python sets to the path of the current script, so `Path(__file__).parent` is the folder that contains the script (pathlib, Day 11). Building the model path from it means the file is always saved next to the script, no matter which folder you run the command from.
- `stratify=iris.target` keeps the same proportion of each species in the training set and the test set.
- The model predicts numbers (`0`, `1`, `2`). To return readable names, the script saves a bundle: a dictionary that holds the pipeline and the list of class names together, so they can never get out of step.
- `.tolist()` converts the NumPy array of names into an ordinary Python list of strings.

### Step 2: Serve predictions

Create `main.py` in the same folder:

```python
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).parent / "iris_model.joblib"

bundle = joblib.load(MODEL_PATH)          # runs once, when the server starts
model = bundle["model"]
class_names = bundle["class_names"]

app = FastAPI(title="Iris Species Prediction API", version="1.0.0")


class IrisFeatures(BaseModel):
    sepal_length: float = Field(gt=0, le=10, description="Sepal length in cm")
    sepal_width: float = Field(gt=0, le=10, description="Sepal width in cm")
    petal_length: float = Field(gt=0, le=10, description="Petal length in cm")
    petal_width: float = Field(gt=0, le=10, description="Petal width in cm")


class Prediction(BaseModel):
    species: str
    confidence: float


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict")
def predict(features: IrisFeatures) -> Prediction:
    row = [[
        features.sepal_length,
        features.sepal_width,
        features.petal_length,
        features.petal_width,
    ]]
    probabilities = model.predict_proba(row)[0]
    best_index = int(probabilities.argmax())
    return Prediction(
        species=class_names[best_index],
        confidence=round(float(probabilities[best_index]), 3),
    )
```

How it works:

1. **The model is loaded once, at module level.** The line `bundle = joblib.load(MODEL_PATH)` runs when Uvicorn imports `main.py`, not on every request. Every request then reuses the same model object in memory.
2. `IrisFeatures` validates the input. A negative or impossibly large measurement is rejected with a 422 before the model sees it. The `description` text appears on the `/docs` page.
3. `row` is a list containing one list, because scikit-learn expects a two-dimensional input: a list of rows, even for a single row (Day 25). The order of values must match the order of the training columns.
4. `predict_proba(row)[0]` returns the three class probabilities for the one row. `argmax()` returns the position of the largest one.
5. `int(...)` and `float(...)` convert NumPy numbers into plain Python numbers. FastAPI cannot serialise NumPy number types (see Common Errors).
6. `/health` is a **health check endpoint**: a cheap endpoint that monitoring tools call to confirm the service is alive. Every production API has one.

This is **model serving**: making a trained model available to other programs through an API. Each prediction the server makes is called **inference**: using a trained model on new data.

### Why the model is loaded only once

Measure it. Create `timing.py` in the same folder:

```python
import time
from pathlib import Path

import joblib

MODEL_PATH = Path(__file__).parent / "iris_model.joblib"

start = time.perf_counter()
bundle = joblib.load(MODEL_PATH)
load_ms = (time.perf_counter() - start) * 1000

model = bundle["model"]
start = time.perf_counter()
model.predict_proba([[5.1, 3.5, 1.4, 0.2]])
predict_ms = (time.perf_counter() - start) * 1000

print(f"Load model : {load_ms:.1f} ms")
print(f"One predict: {predict_ms:.1f} ms")
```

Sample output (times will differ on your computer):

```
Load model : 1269.7 ms
One predict: 7.4 ms
```

Loading takes over a second, because it also imports scikit-learn. A prediction takes a few milliseconds. If the endpoint loaded the model on every request, each response would be more than one hundred times slower. Load expensive resources once; reuse them for every request.

### Step 3: Try it

Start the server with `uvicorn main:app --reload`, open `http://127.0.0.1:8000/docs`, expand `POST /predict`, click **Try it out**, and send:

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

The response body is `{"species": "setosa", "confidence": 0.981}`.

The same checks with `TestClient`, in `try_api.py`:

```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

print(client.get("/health").json())

flower = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
response = client.post("/predict", json=flower)
print(response.status_code)
print(response.json())

flower = {"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}
print(client.post("/predict", json=flower).json())

flower = {"sepal_length": 6.0, "sepal_width": 2.7, "petal_length": 4.5, "petal_width": 1.5}
print(client.post("/predict", json=flower).json())

bad = {"sepal_length": -1, "sepal_width": 3.0, "petal_length": 5.2}
response = client.post("/predict", json=bad)
print(response.status_code)
for problem in response.json()["detail"]:
    print(problem["loc"], "-", problem["msg"])
```

Output:

```
{'status': 'ok'}
200
{'species': 'setosa', 'confidence': 0.981}
{'species': 'virginica', 'confidence': 0.956}
{'species': 'versicolor', 'confidence': 0.74}
422
['body', 'sepal_length'] - Input should be greater than 0
['body', 'petal_width'] - Field required
```

The third flower has measurements between two species, so the model is less certain (`0.74`). Returning the confidence lets the client decide what to do with uncertain predictions, for example by asking a human to review them.

---

## 15. Automated Tests with `pytest`

Manual checks are forgotten. Automated tests run in seconds every time you change the code. Create `test_main.py` in the same folder:

```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

SETOSA = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_setosa():
    response = client.post("/predict", json=SETOSA)
    assert response.status_code == 200
    body = response.json()
    assert body["species"] == "setosa"
    assert 0 <= body["confidence"] <= 1


def test_negative_measurement_is_rejected():
    bad = {**SETOSA, "petal_length": -2}
    response = client.post("/predict", json=bad)
    assert response.status_code == 422


def test_missing_field_is_rejected():
    incomplete = {"sepal_length": 5.1, "sepal_width": 3.5}
    response = client.post("/predict", json=incomplete)
    assert response.status_code == 422
```

Run `python -m pytest -v` in that folder. Output (paths and timing will differ):

```
============================= test session starts =============================
platform win32 -- Python 3.13.2, pytest-9.2.0, pluggy-1.7.0 -- C:\...\.venv\Scripts\python.exe
rootdir: C:\...\my-code\prediction_api
plugins: anyio-4.16.0
collecting ... collected 4 items

test_main.py::test_health_returns_ok PASSED                              [ 25%]
test_main.py::test_predict_setosa PASSED                                 [ 50%]
test_main.py::test_negative_measurement_is_rejected PASSED               [ 75%]
test_main.py::test_missing_field_is_rejected PASSED                      [100%]

============================== warnings summary ===============================
...
======================== 4 passed, 1 warning in 2.50s =========================
```

The one warning is the `httpx2` notice from Section 6.

What to test for any API:

| Test | Why |
|---|---|
| the health endpoint returns 200 | the service starts and responds |
| a known input returns the expected result | the main feature works |
| invalid values are rejected with 422 | validation rules are in place |
| missing fields are rejected with 422 | required fields are really required |
| an unknown item returns 404 | error handling works (when the API has lookups) |

Note what the tests do **not** check: the exact confidence value. A retrained model can produce slightly different probabilities, and a test that depends on `0.981` would fail for no real reason. Test behaviour that must stay true, such as "the confidence is between 0 and 1".

---

## 16. Project Layout and Good Practices

The finished prediction API:

```
prediction_api/
    train_model.py       trains and saves the model
    iris_model.joblib    the saved model, created by train_model.py
    main.py              the FastAPI application
    test_main.py         automated tests
    try_api.py           manual checks (optional)
```

Practices to follow from the start:

- **Load models and other expensive resources once**, at module level, never inside an endpoint.
- **Build file paths from `Path(__file__).parent`**, so the server finds its files from any working folder.
- **Validate at the edge.** Every input passes through a Pydantic model with realistic constraints.
- **Return correct status codes**: 404 for missing items, 422 for invalid input. A 500 always means a bug to fix.
- **Never put secrets in code.** API keys for services your API calls belong in `.env`, loaded with `python-dotenv` (Day 12).
- **Use `--reload` only in development.** A production server runs without it.
- **Use `def` for endpoints that run a model.** FastAPI also supports `async def`, which helps when an endpoint waits on network calls such as an LLM API. You will meet `async` in the AI engineering phase; for CPU work such as `predict()`, plain `def` is the correct choice.

This structure is the base of almost every AI service you will build. In the AI engineering phase, the body of `predict()` will call a large language model or a retrieval system instead of a scikit-learn pipeline, but the FastAPI app, the Pydantic models, the status codes and the tests stay the same.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `import fastapi` | `ModuleNotFoundError: No module named 'fastapi'` | the virtual environment is not active, or the package is not installed | activate `.venv`, then `pip install fastapi==0.168.3` |
| `uvicorn main:app` | `ERROR:    Error loading ASGI app. Could not import module "main".` | the terminal is not in the folder that contains `main.py`, or the file has another name | `cd` into the folder; the name before `:` must match the file name |
| `uvicorn main:api` | `ERROR:    Error loading ASGI app. Attribute "api" not found in module "main".` | the name after `:` does not match the variable that holds `FastAPI()` | use the variable name: `uvicorn main:app` |
| `uvicorn main:app` while another server runs | `ERROR:    [WinError 10013] An attempt was made to access a socket in a way forbidden by its access permissions` | port 8000 is in use or blocked (on macOS and Linux the message is `[Errno 48] Address already in use` or `[Errno 98] Address already in use`) | stop the other server with `Ctrl + C`, or use another port: `--port 8001` |
| `joblib.load("iris_model.joblib")` | `FileNotFoundError: [Errno 2] No such file or directory: 'iris_model.joblib'` | a relative path is resolved from the current folder, not from the script's folder | `Path(__file__).parent / "iris_model.joblib"`; run `train_model.py` first |
| `return {"label": np.int64(2)}` | `ValueError: [TypeError("'numpy.int64' object is not iterable"), TypeError('vars() argument must have __dict__ attribute')]` | FastAPI cannot serialise NumPy number types | convert with `int(...)` or `float(...)`, or declare a response model |
| route `/items/{item_id}` with `def get_item(id: int)` | `422`, `'loc': ['query', 'id'], 'msg': 'Field required'` | the parameter name does not match the name in braces, so FastAPI expects a query parameter | use the same name in both places |
| `client.get("/predict")` for a POST endpoint | `405`, `{'detail': 'Method Not Allowed'}` | the path exists but not for this HTTP method | use `client.post(...)` |
| `client.get("/predcit")` | `404`, `{'detail': 'Not Found'}` | the path is misspelled or the endpoint is not defined | check the path in `/docs` |
| `client.post("/predict", data=flower)` | `422`, `'msg': 'Input should be a valid dictionary or object to extract fields from'` | `data=` sends form data, not JSON | use `json=flower` |

---

## Summary

```python
# install (inside the activated virtual environment)
# pip install fastapi==0.168.3 uvicorn==0.58.0 httpx==0.29.0
# run:   uvicorn main:app --reload      docs: http://127.0.0.1:8000/docs

from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="My API")

ITEMS = {1: {"name": "Pen", "price": 25.0}}
MODEL = joblib.load(Path(__file__).parent / "model.joblib")   # load once


class Item(BaseModel):                                  # request body model
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    note: str | None = None                             # optional field


class ItemOut(BaseModel):                               # response model
    name: str
    price_with_gst: float


@app.get("/")                                           # GET endpoint
def root():
    return {"message": "API is running"}                # dict -> JSON


@app.get("/items/{item_id}")                            # path parameter
def get_item(item_id: int, verbose: bool = False):      # query parameter
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail="Item not found")
    return ITEMS[item_id]


@app.post("/items")                                     # body parameter
def create_item(item: Item) -> ItemOut:
    return ItemOut(name=item.name, price_with_gst=round(item.price * 1.18, 2))


# Pydantic on its own
item = Item(name="Pen", price="25")                     # coercion: "25" -> 25.0
item.model_dump()                                       # -> dict
# ValidationError is raised for bad data; error.errors() lists every problem

# testing
from fastapi.testclient import TestClient
client = TestClient(app)
response = client.post("/items", json={"name": "Pen", "price": 25})
response.status_code                                    # 200, 404, 405, 422 ...
response.json()                                         # -> dict
```

---

## Self-Check

Answer each question before opening the answers.

**1.** In the command `uvicorn shop:api --reload`, what are `shop` and `api`?

**2.** For the endpoint below, which values come from the path, which from the query string, and which from the body?

```python
@app.post("/stores/{store_id}/orders")
def create_order(store_id: int, order: OrderRequest, notify: bool = False):
    ...
```

**3.** A client sends `{"items": "three"}` to an endpoint whose body model declares `items: int`. What status code does the client receive, and does your function run?

**4.** Why should `joblib.load()` be called at module level and not inside the `predict` function?

**5.** What does a response model do besides documenting the output?

<details>
<summary>Answers</summary>

1. `shop` is the module, the file `shop.py`. `api` is the variable inside it that holds the `FastAPI()` object.
2. `store_id` comes from the path, because it appears in braces in the route. `order` comes from the JSON body, because its type is a Pydantic model. `notify` comes from the query string, because it is a simple type not in the route.
3. `422`. FastAPI validates the body before calling the function, so the function does not run. The `detail` list contains an `int_parsing` error with location `['body', 'items']`.
4. Loading is slow (over a second in the timing example) and its result never changes. Loading once at startup and reusing the object makes each request fast. Loading inside `predict` would repeat the slow work on every request.
5. It validates the function's own output and filters it, so only the declared fields are sent. This prevents internal or sensitive fields from leaking to clients.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
