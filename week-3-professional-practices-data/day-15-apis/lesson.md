# Day 15: Working with APIs

So far, your programs used data you typed in or stored in a file. Most real programs also get data from other programs over the internet. A weather app asks a weather service for the forecast. An AI app sends a question to an AI model and gets the answer back.

Today you learn how this works (URLs, methods, status codes and headers) and how to do it from Python with the `requests` library. You also learn good habits: timeouts, error handling, keeping API keys secret and saving results. Every AI model API later in the course works the same way.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain clients, servers, requests and responses, and the role of HTTP
- Break a URL into its scheme, host, path and query parameters
- Choose the correct HTTP method and interpret a status code
- Install `requests` in a virtual environment and send GET and POST requests
- Pass query parameters with `params=` and read a nested JSON response
- Set a timeout on every request and handle network and HTTP errors
- Keep an API key in a `.env` file and send it in a request header
- Reduce load on an API with batching, sessions and caching, and save results to a JSON file

## Key Terms

`API`, `JSON` and `parse` were defined on Day 6. Exceptions and `try`/`except` were covered on Day 10, the `json` module and `pathlib` on Day 11, and `pip`, virtual environments and `.env` files on Day 12.

| Term | Meaning | Example |
|---|---|---|
| **Client** | The program that sends a request and waits for an answer | your Python script |
| **Server** | The program, usually on another computer, that receives requests and sends answers | the Open-Meteo weather service |
| **HTTP** | HyperText Transfer Protocol: the set of rules clients and servers use to exchange requests and responses | every web page and API call |
| **HTTPS** | HTTP over an encrypted connection, so no one in between can read or change the data | `https://...` |
| **Request** | The message a client sends: a method, a URL, headers and an optional body | "GET the forecast for Pune" |
| **Response** | The message a server sends back: a status code, headers and a body | the forecast as JSON |
| **URL** | Uniform Resource Locator: the full address of a resource on the web | `https://api.open-meteo.com/v1/forecast` |
| **Host** | The name of the server in a URL | `api.open-meteo.com` |
| **Path** | The part of a URL after the host that names the resource | `/v1/forecast` |
| **Endpoint** | One specific URL of an API that performs one job | the forecast endpoint |
| **Base URL** | The common start shared by all endpoints of an API | `https://api.open-meteo.com/v1` |
| **Query string** | The part of a URL after `?`, made of `name=value` pairs joined by `&` | `?latitude=18.52&longitude=73.86` |
| **Query parameter** | One `name=value` pair in the query string | `latitude=18.52` |
| **Percent-encoding** | Replacing characters that are not allowed in a URL with `%` and a code | a comma becomes `%2C` |
| **HTTP method** | The verb of a request, stating what the client wants to do | `GET`, `POST`, `DELETE` |
| **Request body** | Data sent along with a request, usually as JSON | a new order in a `POST` |
| **Status code** | A three-digit number in the response that reports the result | `200` success, `404` not found |
| **Header** | A `Name: value` line of extra information attached to a request or response | `Content-Type: application/json` |
| **Response object** | The object `requests` returns, holding the status code, headers and body | `response = requests.get(...)` |
| **Timeout** | The maximum number of seconds to wait for a server before giving up | `timeout=10` |
| **Rate limit** | The maximum number of requests an API accepts from one client in a period of time | 600 requests per minute |
| **API key** | A secret string that identifies your account to an API | stored in `.env` |
| **Authentication** | Proving to a server who you are, usually with an API key or token | the `Authorization` header |
| **Bearer token** | A secret sent in the header `Authorization: Bearer <token>`; whoever holds it is trusted | most AI model APIs |
| **Session** | A `requests` object that reuses one connection and shared settings for many requests | `requests.Session()` |
| **Batch request** | One request that asks for data about many items at once instead of one request per item | three cities in one call |
| **Cache** | A saved copy of a result, reused instead of repeating the same work | a saved forecast file |

## Recall

1. What is the difference between the `except` block and the `finally` block of a `try` statement? (Day 10)
2. Which function writes a Python dictionary to an open file as JSON, and which argument makes the file readable with indentation? (Day 11)
3. Why does an API key belong in a `.env` file, and what stops that file from being uploaded to GitHub? (Day 12)

<details>
<summary>Answers</summary>

1. The `except` block runs only when a matching exception is raised in the `try` block. The `finally` block runs every time, whether an exception happened or not, so it is used for clean-up.
2. `json.dump(data, file)`. Passing `indent=2` (or `indent=4`) writes each key on its own indented line.
3. Code is often shared or published, so a key written in a `.py` file would be exposed. The `.env` file keeps secrets outside the code, and listing `.env` in `.gitignore` tells Git never to track it.

</details>

---

## 1. Clients, Servers and HTTP

When a food delivery app shows you a list of restaurants, the list is not stored on your phone. The app asks the company's computer, and that computer sends the list back. There are two roles:

![Your Python program is the client. It sends an HTTP request, GET /weather?city=Pune, to a server. The server sends back a response with status 200 OK and JSON data.](images/http.svg)

- The **client** sends the question. Your phone app is a client. From today, your Python script is a client.
- The **server** receives the question, does the work and sends the answer.

The question is a **request** and the answer is a **response**. Both follow the rules of **HTTP**. Because both sides follow the same rules, a Python script can talk to any server, whatever language it is written in.

```
 Client (your script)                          Server (weather service)
 --------------------                          ------------------------
        |   REQUEST: GET /v1/forecast?latitude=18.52...   |
        | ----------------------------------------------> |
        |                                                 |  looks up the forecast
        |   RESPONSE: 200 OK + JSON body                  |
        | <---------------------------------------------- |
```

**HTTPS** is HTTP over an encrypted connection. Anyone in between, such as the owner of a public Wi-Fi network, sees only scrambled data. Always use `https://` when the service offers it.

A **web API** is a server made for programs instead of people. It returns data, usually JSON, instead of a web page. You may also hear the name REST API, which is a common style of web API.

This lesson uses **Open-Meteo**, a free weather API that needs no account and no key.

---

## 2. Anatomy of a URL

A **URL** is the full address of what you are asking for. This real Open-Meteo URL asks for the current temperature in Pune:

![The parts of a URL: the scheme https, the host api.example.com, the path /v1/weather, and the query string city=Pune&units=metric after the question mark.](images/url.svg)

```
https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86&current=temperature_2m
```

| Part | Value | Meaning |
|---|---|---|
| Scheme | `https` | the protocol: HTTP over an encrypted connection |
| **Host** | `api.open-meteo.com` | which server to contact |
| **Path** | `/v1/forecast` | which resource on that server (`v1` is the API version) |
| **Query string** | `?latitude=18.52&longitude=73.86&current=temperature_2m` | extra options for the request |

An **endpoint** is one URL of an API that does one job. Open-Meteo has a forecast endpoint (`/v1/forecast`). It also has a geocoding endpoint that turns a city name into coordinates (`https://geocoding-api.open-meteo.com/v1/search`). The **base URL** is the start that all endpoints of one API share, here `https://api.open-meteo.com/v1`.

### Query parameters

The **query string** starts with `?`. It holds **query parameters**: `name=value` pairs separated by `&`.

| Parameter | Value |
|---|---|
| `latitude` | `18.52` |
| `longitude` | `73.86` |
| `current` | `temperature_2m` |

Query parameters are like the arguments of a function. The endpoint is the function, and the parameters change what it returns.

### Percent-encoding

Some characters have a special meaning in a URL (`?`, `&`, `=`, `/`), and spaces are not allowed. They are replaced with `%` and a two-digit code. This is called **percent-encoding**:

| Character | Encoded |
|---|---|
| space | `%20` (or `+` in a query string) |
| `,` | `%2C` |
| `/` | `%2F` |

You rarely do this by hand. Section 8 shows how `requests` does it for you.

---

## 3. HTTP Methods

Every request has an **HTTP method**: a verb that says what the client wants to do.

![Five HTTP methods: GET reads data, POST creates something such as a new order, PUT replaces a resource, PATCH changes part of it, and DELETE removes it.](images/http-methods.svg)

| Method | Purpose | Real-world example |
|---|---|---|
| `GET` | read data; changes nothing on the server | view your past orders |
| `POST` | send new data or ask the server to perform an action | place a new order; send a question to an AI model |
| `PUT` | replace an existing resource completely | replace your saved address |
| `PATCH` | change part of an existing resource | change only the phone number on your profile |
| `DELETE` | remove a resource | cancel a saved card |

You will mostly use `GET` and `POST`. A `GET` request puts its options in the query string. A `POST` request sends its data in the **request body**, usually as JSON. The body can hold large or nested data that would not fit in a URL.

Calls to AI model APIs are `POST` requests, because you send your prompt in the body.

---

## 4. Status Codes

Every response has a **status code**: a three-digit number that reports the result. The first digit gives the category.

![Status codes by first digit: 2xx success such as 200 and 201, 3xx redirection that requests follows for you, 4xx client errors such as 400, 401, 403, 404 and 429, and 5xx server errors such as 500 and 503.](images/status-codes.svg)

| Range | Category | Meaning |
|---|---|---|
| `2xx` | Success | the request worked |
| `3xx` | Redirection | the resource is somewhere else; `requests` follows these automatically |
| `4xx` | Client error | the request was wrong; sending it again will fail again |
| `5xx` | Server error | the server failed; trying again later may work |

The codes you will see most often:

| Code | Name | Typical cause |
|---|---|---|
| `200` | OK | success |
| `201` | Created | a `POST` created a new resource |
| `400` | Bad Request | a parameter is missing or invalid |
| `401` | Unauthorized | the API key is missing or wrong |
| `403` | Forbidden | the key is valid but not allowed to do this |
| `404` | Not Found | the path is wrong or the resource does not exist |
| `429` | Too Many Requests | you exceeded the rate limit |
| `500` | Internal Server Error | a bug or failure on the server |
| `503` | Service Unavailable | the server is overloaded or under maintenance |

This tells your program what to do. A `4xx` code means you must fix the request. A `5xx` code (and `429`) means the same request may work if you wait and try again.

---

## 5. Headers

A **header** is a `Name: value` line of extra information on a request or a response. Headers describe the message. The main data is in the body.

![A request and a response each have three parts. The start line: GET /v1/forecast?latitude=18.52... for the request and HTTP/1.1 200 OK for the response. The headers, Name: value lines about the message, such as Host: api.open-meteo.com, User-Agent: python-requests/2.34.2, Content-Type: application/json; charset=utf-8 and X-RateLimit-Remaining: 599.0. Then the body, the data itself: empty for a GET request, and the JSON text in the response.](images/request-anatomy.svg)

A simplified request and response look like this:

```
GET /v1/forecast?latitude=18.52&longitude=73.86 HTTP/1.1
Host: api.open-meteo.com
User-Agent: python-requests/2.34.2
Accept: */*

HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
X-RateLimit-Remaining: 599.0

{"latitude":18.523726,"longitude":73.86876, ...}
```

Headers you will meet regularly:

| Header | Sent in | Purpose |
|---|---|---|
| `Content-Type` | both | the format of the body, for example `application/json` |
| `Authorization` | request | proves who you are, for example `Bearer <your key>` |
| `User-Agent` | request | names the client program |
| `Accept` | request | the formats the client can read |
| `Retry-After` | response | how many seconds to wait before trying again (often with `429`) |
| `X-RateLimit-Remaining` | response | how many requests you have left in the current period (names vary by API) |

Header names are not case-sensitive: `content-type` and `Content-Type` are the same header.

---

## 6. Installing the requests Library

`requests` is the most popular Python library for HTTP. It is not built in, so you install it with `pip` inside your virtual environment (Day 12).

From your project folder, with the virtual environment activated:

```
pip install requests==2.34.2
```

Pin the version (`==2.34.2`) and add it to `requirements.txt` (Day 12). Then check the installation:

```
python -c "import requests; print(requests.__version__)"
```

Output:

```
2.34.2
```

If you see `ModuleNotFoundError: No module named 'requests'`, the virtual environment is not active. Activate it and run `pip install` again.

---

## 7. Your First Request

`requests.get()` sends a `GET` request and returns a **response object**.

```python
import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86&current=temperature_2m"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.ok)
print(response.reason)
print(response.headers["Content-Type"])
print(response.text)
```

Sample output (values will differ):

```
200
True
OK
application/json; charset=utf-8
{"latitude":18.523726,"longitude":73.86876,"generationtime_ms":0.018835067749023438,"utc_offset_seconds":0,"timezone":"GMT","timezone_abbreviation":"GMT","elevation":562.0,"current_units":{"time":"iso8601","interval":"seconds","temperature_2m":"°C"},"current":{"time":"2026-12-18T09:15","interval":900,"temperature_2m":30.9}}
```

How it works:

- `timeout=10` means: give up if the server does not answer within 10 seconds. Section 10 explains why every request needs it.
- `response.status_code` is the status code as an `int`.
- `response.ok` is `True` when the status code is below 400.
- `response.reason` is the text that goes with the code, such as `OK` or `Not Found`.
- `response.headers` works like a dictionary. Its keys are not case-sensitive.
- `response.text` is the body as one string. It contains JSON, but it is still only text.

### Converting the body with `json()`

The `json()` method turns the body into Python data, just like `json.loads(response.text)`:

```python
data = response.json()
print(type(data))
print(data["current"]["temperature_2m"], data["current_units"]["temperature_2m"])
```

Sample output (values will differ):

```
<class 'dict'>
30.9 °C
```

Now it is an ordinary dictionary, so you can use the lookups from Day 6. The temperature is in `current` and its unit is in `current_units`.

### Inspecting the headers that were sent and received

`response.request` is the request that was sent. Its headers show what `requests` sent for you:

```python
import requests

response = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={"latitude": 18.52, "longitude": 73.86, "current": "temperature_2m"},
    timeout=10,
)

print("Sent:")
for name, value in response.request.headers.items():
    print(f"  {name}: {value}")

print("Received:")
for name in ["Content-Type", "X-RateLimit-Limit", "X-RateLimit-Remaining"]:
    print(f"  {name}: {response.headers.get(name)}")
```

Sample output (values will differ):

```
Sent:
  User-Agent: python-requests/2.34.2
  Accept-Encoding: gzip, deflate
  Accept: */*
  Connection: keep-alive
Received:
  Content-Type: application/json; charset=utf-8
  X-RateLimit-Limit: 600.0
  X-RateLimit-Remaining: 599.0
```

The `X-RateLimit` headers say this API allows 600 requests per minute, and how many you have left. The next section explains `params=`.

---

## 8. Query Parameters with `params=`

Writing a query string by hand is easy to get wrong. One missing `&` breaks the URL. Instead, pass a dictionary to `params=`, and `requests` builds the query string for you.

![requests.get(GEOCODING_URL, params=params) joins the base URL https://geocoding-api.open-meteo.com/v1/search and the dictionary {"name": "Pune", "count": 3, "language": "en"}. It adds a question mark, an equals sign inside each pair and an ampersand between pairs, giving response.url: https://geocoding-api.open-meteo.com/v1/search?name=Pune&count=3&language=en. The number 3 becomes the text 3.](images/params-to-url.svg)

When you type a city into a weather app, the app first turns the name into coordinates. This is called geocoding. Open-Meteo has a geocoding endpoint:

```python
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
params = {"name": "Pune", "count": 3, "language": "en"}

response = requests.get(GEOCODING_URL, params=params, timeout=10)
print(response.url)

data = response.json()
for place in data.get("results", []):
    print(f"{place['name']}, {place.get('admin1', '-')}, {place['country']}: "
          f"{place['latitude']}, {place['longitude']}")
```

Sample output (values will differ):

```
https://geocoding-api.open-meteo.com/v1/search?name=Pune&count=3&language=en
Pune, Maharashtra, India: 18.51957, 73.85535
Pune, Oecusse, Timor-Leste: -9.36944, 124.31722
Pune, Pará, Brazil: 1.96667, -54.91667
```

How it works:

- `response.url` shows the URL that `requests` built. The number `3` became the text `3`.
- `GEOCODING_URL` is in capital letters because it is a constant: a value that never changes. PEP 8 uses capitals for constants.
- Three places are called Pune, so the API returns a list of matches, best match first. `admin1` is the state or province.
- `place.get('admin1', '-')` uses a default, because some places have no `admin1`.

### Responses can omit keys

When the search finds nothing, Open-Meteo leaves out the `results` key completely:

```python
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
response = requests.get(GEOCODING_URL, params={"name": "Qwertyville"}, timeout=10)
data = response.json()
print(response.status_code)
print(list(data.keys()))
print(data.get("results", []))
```

Sample output (values will differ):

```
200
['generationtime_ms']
[]
```

The status code is still `200`, because the request was valid. "No matches" is a normal answer, not an error. Writing `data["results"]` here would raise `KeyError: 'results'`. With `data.get("results", [])`, the loop runs zero times. Use `get()` for any key that can be missing.

### Narrowing the search

Many APIs accept filters as extra parameters. The geocoding endpoint accepts `countryCode`, a two-letter country code such as `IN`. Section 14 uses it.

---

## 9. Reading a JSON Response

Data APIs often return several lists of the same length. Position `i` in each list belongs to the same record. These are called parallel lists. `zip()` (Day 9) walks through them together, one tuple per position.

![response.json() turns the response text into a nested dict called data. data["daily"] is a dict, data["daily"]["temperature_2m_max"] is the list [31.0, 31.4, 31.9], and [0] picks the first item, 31.0.](images/json-response.svg)

This request asks for a three-day forecast of the daily high, low and chance of rain:

```python
import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 18.52,
    "longitude": 73.86,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
    "timezone": "Asia/Kolkata",
    "forecast_days": 3,
}

response = requests.get(FORECAST_URL, params=params, timeout=10)
data = response.json()

daily = data["daily"]
units = data["daily_units"]
print(f"Forecast for Pune ({data['timezone']})")
for day, high, low, rain in zip(
    daily["time"],
    daily["temperature_2m_max"],
    daily["temperature_2m_min"],
    daily["precipitation_probability_max"],
):
    print(f"{day}  high {high}{units['temperature_2m_max']}  "
          f"low {low}{units['temperature_2m_min']}  rain {rain}%")
```

Sample output (values will differ):

```
Forecast for Pune (Asia/Kolkata)
2026-12-18  high 31.0°C  low 16.1°C  rain 0%
2026-12-19  high 31.4°C  low 17.3°C  rain 0%
2026-12-20  high 31.9°C  low 18.0°C  rain 0%
```

How it works:

- The `daily` parameter is one string with names separated by commas. This is how Open-Meteo expects a list. Other APIs may differ, so check their documentation.
- The `daily` part of the response looks like this:

  ```
  {"time": ["2026-12-18", "2026-12-19", "2026-12-20"],
   "temperature_2m_max": [31.0, 31.4, 31.9],
   "temperature_2m_min": [16.1, 17.3, 18.0],
   "precipitation_probability_max": [0, 0, 0]}
  ```

- `zip()` takes the first item of each list, then the second, and so on. Each tuple is unpacked into `day`, `high`, `low` and `rain`.
- `"timezone": "Asia/Kolkata"` gives dates in Indian time. Without it, Open-Meteo uses GMT, and the date can be wrong near midnight.

With a new API, print the response once (or `data.keys()`) and read its structure before you write lookups. Guessed key names are the most common cause of `KeyError`.

---

## 10. Timeouts

A **timeout** is the longest time, in seconds, your program waits for a server. By default, `requests` has **no timeout**. If the server never answers, your program waits forever, with no error and no output.

![A timeline in seconds. With no timeout, the script waits forever if the server never answers. With timeout=10, requests gives up after 10 seconds and raises requests.exceptions.Timeout, which your except block can handle. With timeout=(3, 30), it allows 3 seconds to connect and 30 seconds to receive the data.](images/timeout-wait.svg)

Pass `timeout=` on every request:

```python
requests.get(url, timeout=10)          # wait at most 10 seconds
requests.get(url, timeout=(3, 30))     # 3 s to connect, 30 s to receive the data
```

The two-value form helps with slow endpoints. Connecting is quick, but a long answer (such as a long reply from an AI model) can take longer.

When the time runs out, `requests` raises `requests.exceptions.Timeout`. A very small timeout shows this:

```python
import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 18.52, "longitude": 73.86, "current": "temperature_2m"}

try:
    response = requests.get(FORECAST_URL, params=params, timeout=0.001)
except requests.exceptions.Timeout:
    print("The server did not respond in time. Try again later.")
```

Output:

```
The server did not respond in time. Try again later.
```

One millisecond is too short to connect to any server, so this always times out.

---

## 11. Handling Errors

An API call can fail in two ways:

![The three steps in fetch_json and what can go wrong at each. requests.get() fails with Timeout or ConnectionError when no answer arrives. raise_for_status() raises HTTPError for a 4xx or 5xx status code. response.json() raises JSONDecodeError when the body is not JSON. If all three succeed, the function returns the data. Every error prints a message and the function returns None.](images/error-paths.svg)

1. **No answer arrives.** The internet is down, the host name is misspelled, or the server is too slow. `requests` raises an exception.
2. **An answer arrives, but it reports a problem.** The status code is `4xx` or `5xx`. `requests` does **not** raise an exception for this. You must check.

### `raise_for_status()`

`raise_for_status()` raises `requests.exceptions.HTTPError` if the status code is `4xx` or `5xx`. Otherwise it does nothing. Open-Meteo rejects a latitude of 200, because latitudes go from -90 to 90:

```python
import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 200, "longitude": 73.86, "current": "temperature_2m"}

response = requests.get(FORECAST_URL, params=params, timeout=10)
print(response.status_code)
print(response.json()["reason"])
response.raise_for_status()
```

Output (the error is shown by its last line):

```
400
Latitude must be in range of -90 to 90°. Given: 200.0.
requests.exceptions.HTTPError: 400 Client Error: Bad Request for url: https://api.open-meteo.com/v1/forecast?latitude=200&longitude=73.86&current=temperature_2m
```

Many APIs explain the problem in the body of the error response. Here, the `reason` key tells you what to fix. Other APIs may use a different key.

### The exception classes

All `requests` exceptions are children of `requests.exceptions.RequestException`. These are the ones to handle:

| Exception | Raised when |
|---|---|
| `requests.exceptions.ConnectionError` | the server cannot be reached (no internet, wrong host name) |
| `requests.exceptions.Timeout` | the server did not answer within `timeout` seconds |
| `requests.exceptions.HTTPError` | `raise_for_status()` found a `4xx` or `5xx` status code |
| `requests.exceptions.JSONDecodeError` | `response.json()` was called on a body that is not JSON |
| `requests.exceptions.RequestException` | the parent of all of the above; catches any `requests` failure |

You can also write the shorter names, such as `requests.Timeout`. They are the same classes.

### A reusable fetch function

Instead of repeating `try`/`except` around every call, write one function that sends the request and handles every failure:

```python
import requests


def fetch_json(url, params=None, timeout=10):
    """Send a GET request and return the parsed JSON, or None on failure."""
    try:
        response = requests.get(url, params=params, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Error: the request timed out.")
    except requests.exceptions.ConnectionError:
        print("Error: could not connect. Check the URL and your internet connection.")
    except requests.exceptions.HTTPError as error:
        print(f"Error: the server returned {error.response.status_code}.")
    except requests.exceptions.JSONDecodeError:
        print("Error: the response was not valid JSON.")
    return None


FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
good = {"latitude": 18.52, "longitude": 73.86, "current": "temperature_2m"}
bad = {"latitude": 200, "longitude": 73.86, "current": "temperature_2m"}

print(fetch_json("https://api.open-meteo.cm/v1/forecast", good))
print(fetch_json(FORECAST_URL, bad))
print(fetch_json(FORECAST_URL, good, timeout=0.001))
print(fetch_json("https://open-meteo.com/"))
data = fetch_json(FORECAST_URL, good)
print(data["current"]["temperature_2m"])
```

Sample output (values will differ):

```
Error: could not connect. Check the URL and your internet connection.
None
Error: the server returned 400.
None
Error: the request timed out.
None
Error: the response was not valid JSON.
None
30.9
```

How it works:

- `api.open-meteo.cm` is a misspelled host name, so no server is found: `ConnectionError`.
- Latitude 200 gives a `400` response, and `raise_for_status()` turns it into an `HTTPError`. The error keeps the response, so `error.response.status_code` works.
- `https://open-meteo.com/` is a web page. It returns HTML, not JSON, so `response.json()` raises `JSONDecodeError`.
- **The order of the `except` blocks matters.** A connection timeout is both a `Timeout` and a `ConnectionError`. Python uses the first block that matches, so `Timeout` goes first.
- The function returns `None` on failure, so the caller must check `if data is None:`. In the practice you build a version that also returns the error message.

Never catch an exception and ignore it (`except: pass`). The program then carries on with missing data and fails later, where it is much harder to debug.

---

## 12. Sending Data with POST

A `POST` request sends data in the request body. With `requests`, pass a dictionary to `json=`. It is turned into JSON text, and the `Content-Type: application/json` header is set for you.

The free test service `httpbin.org` sends back whatever you send it, so you can see exactly what your request contained:

```python
import requests

order = {"customer": "Riya", "items": ["masala dosa", "filter coffee"], "total": 180}

response = requests.post("https://httpbin.org/post", json=order, timeout=10)
echo = response.json()

print(response.status_code)
print(echo["headers"]["Content-Type"])
print(echo["data"])
print(echo["json"]["items"])
```

Output:

```
200
application/json
{"customer": "Riya", "items": ["masala dosa", "filter coffee"], "total": 180}
['masala dosa', 'filter coffee']
```

How it works:

- `echo["data"]` is the body the server received: your dictionary as JSON text.
- `echo["json"]` is that same text parsed back into a dictionary.
- Use `json=`, not `data=`, for JSON APIs. `data=` sends web-form data, which most JSON APIs do not accept.

---

## 13. API Keys and Authentication

Open-Meteo is open to everyone. Most other APIs, including AI model APIs, need **authentication**: proof of who is calling, so the provider can apply limits and bill the right account.

![The API key travels from the .env file, which holds WEATHER_API_KEY=wx-test-5f2a9c81d7, through load_dotenv() and os.getenv("WEATHER_API_KEY") into the variable api_key, then into the header Authorization: Bearer followed by the key, which is sent to the server with each request. Because .env is listed in .gitignore, the key is never committed to git.](images/api-key-flow.svg)

Usually this is an **API key**: a long secret string you create in your account on the provider's website. Anyone with your key can use your account and spend your money. Treat it like a password.

### Loading a key from `.env`

You learned this on Day 12. The key lives in a `.env` file in the project folder:

```
WEATHER_API_KEY=wx-test-5f2a9c81d7
```

`.env` is listed in `.gitignore`, so it is never committed. The code reads it with `python-dotenv` and the `os` module:

```python
import os

from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the current folder
api_key = os.getenv("WEATHER_API_KEY")

if api_key is None:
    raise RuntimeError("WEATHER_API_KEY is not set. Add it to your .env file.")

headers = {"Authorization": f"Bearer {api_key}"}
print(f"Key loaded ({len(api_key)} characters)")
```

Output with the `.env` file above:

```
Key loaded (18 characters)
```

Output when the `.env` file is missing (last line of the error):

```
RuntimeError: WEATHER_API_KEY is not set. Add it to your .env file.
```

How it works:

- `os.getenv()` returns `None` when the variable does not exist. Checking for `None` right away gives a clear message, instead of a confusing `401 Unauthorized` later.
- The program prints the **length** of the key, never the key itself. Output often ends up in chats, logs and screenshots.
- The key is sent in the `Authorization` header as a **bearer token**: `Authorization: Bearer <key>`. "Bearer" means whoever holds the token is trusted. Some APIs use another header, such as `x-api-key`. Their documentation tells you which.
- Keys go in headers, not in the URL. URLs are saved in server logs and browser history.

### AI model APIs follow the same pattern

When you call an AI model later in the course, you use the same steps:

1. Load the API key from `.env`.
2. Send a `POST` request with a JSON body containing the model name and your messages.
3. Put the key in a header.
4. Set a timeout, call `raise_for_status()`, and parse the JSON response.

Here is the shape of such a call. The URL, headers and fields differ between providers. This example is not meant to be run.

```python
payload = {
    "model": "example-model",
    "max_tokens": 200,
    "messages": [{"role": "user", "content": "Explain HTTP in one sentence."}],
}
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

response = requests.post("https://api.example.com/v1/messages",
                         json=payload, headers=headers, timeout=(5, 60))
response.raise_for_status()
answer = response.json()["content"][0]["text"]
```

The response is nested JSON, just like the data you read on Day 6.

---

## 14. Being a Good API Client

Every request costs the provider computing time, and paid APIs cost you money. A **rate limit** caps how many requests you may send in a period. Going over it gives `429 Too Many Requests`. Four habits keep your programs fast and within limits.

![Left: one request per city means three separate round trips to the server, for Pune, Mumbai and Delhi. Right: one batch request sends latitude=18.52,19.08,28.61 and longitude=73.86,72.88,77.21 together and gets back a list of three results in the same order. With 100 cities, one request replaces 100.](images/batch-request.svg)

### Batch requests

Calling an API once per item in a loop is slow, because each call waits for the network. If the API allows it, send one **batch request** for all items. Open-Meteo accepts several coordinates separated by commas, and returns one result per location:

```python
import requests

cities = {"Pune": (18.52, 73.86), "Mumbai": (19.08, 72.88), "Delhi": (28.61, 77.21)}

params = {
    "latitude": ",".join(str(lat) for lat, lon in cities.values()),
    "longitude": ",".join(str(lon) for lat, lon in cities.values()),
    "current": "temperature_2m",
}
print(params["latitude"])
print(params["longitude"])

response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
results = response.json()
print(type(results), len(results))

for name, result in zip(cities, results):
    print(f"{name:<7} {result['current']['temperature_2m']} C")
print(response.headers["X-RateLimit-Remaining"])
```

Sample output (values will differ):

```
18.52,19.08,28.61
73.86,72.88,77.21
<class 'list'> 3
Pune    30.9 C
Mumbai  31.1 C
Delhi   18.2 C
594.0
```

How it works:

- `",".join(str(lat) for lat, lon in cities.values())` builds the text `18.52,19.08,28.61`. Read it as "each latitude as text, joined with commas". You will study this kind of expression on Day 17.
- With several locations, the response is a **list** of dictionaries, in the same order as the coordinates. `zip(cities, results)` pairs each city name with its result.
- One request replaced three. With 100 cities, one request replaces 100.

### Sessions

Each `requests.get()` call opens a new connection, which takes time. A **session** keeps one connection open and reuses it. It also lets you set headers once for all requests:

```python
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

with requests.Session() as session:
    session.headers.update({"User-Agent": "learning-python-weather/1.0"})
    for city in ["Nagpur", "Kochi", "Shillong"]:
        params = {"name": city, "count": 1, "countryCode": "IN"}
        response = session.get(GEOCODING_URL, params=params, timeout=10)
        place = response.json()["results"][0]
        print(f"{place['name']:<9} {place['admin1']:<12} {place['timezone']}")
```

Sample output (values will differ):

```
Nagpur    Maharashtra  Asia/Kolkata
Kochi     Kerala       Asia/Kolkata
Shillong  Meghalaya    Asia/Kolkata
```

The `with` statement closes the session at the end, just as it closes a file (Day 11). Without `"countryCode": "IN"`, the first match for "Kochi" is a city in Japan. Always check that the first match is the place you meant.

### Caching

If your program asks for the same data again and again, save the first answer and reuse it. A saved copy like this is a **cache**. A forecast fetched five minutes ago is still good. The practice project saves each report to a JSON file, and an extension reuses it.

### Respecting the rate limit

When you get `429`, stop and wait. If the response has a `Retry-After` header, wait that many seconds. Otherwise, double the wait after each failure: 1 second, then 2, then 4. This is called exponential backoff. You build it in the practice.

---

## 15. Saving Results to a JSON File

Saving a response keeps a record, lets you work offline and acts as a cache. You learned `json.dump()` on Day 11. Two details matter here:

```python
import json
from pathlib import Path

report = {"city": "Pune", "temperature": 30.9, "unit": "°C"}

print(json.dumps(report))
print(json.dumps(report, ensure_ascii=False))

path = Path("reports") / "pune.json"
path.parent.mkdir(exist_ok=True)
with path.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=2, ensure_ascii=False)

print(path.read_text(encoding="utf-8"))
```

Output:

```
{"city": "Pune", "temperature": 30.9, "unit": "\u00b0C"}
{"city": "Pune", "temperature": 30.9, "unit": "°C"}
{
  "city": "Pune",
  "temperature": 30.9,
  "unit": "°C"
}
```

How it works:

- By default, `json` writes special characters as codes: the degree sign becomes `\u00b0`. That is correct but hard to read. `ensure_ascii=False` writes the character itself.
- Always open the file with `encoding="utf-8"`. On Windows the default is different, and writing `°` can raise `UnicodeEncodeError`.
- `path.parent.mkdir(exist_ok=True)` creates the `reports` folder if it does not exist yet.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `import requests` | `ModuleNotFoundError: No module named 'requests'` | the package is not installed in the active environment | activate the virtual environment, then `pip install requests==2.34.2` |
| `requests.get(url)` without the import | `NameError: name 'requests' is not defined` | the module was never imported | add `import requests` at the top of the file |
| `requests.get("api.open-meteo.com/v1/forecast")` | `requests.exceptions.MissingSchema: Invalid URL 'api.open-meteo.com/v1/forecast': No scheme supplied. Perhaps you meant https://api.open-meteo.com/v1/forecast?` | the URL has no `https://` | write the full URL including the scheme |
| `response["current"]` | `TypeError: 'Response' object is not subscriptable` | the response object is not the data | parse first: `data = response.json()`, then `data["current"]` |
| `data["results"]` when nothing matched | `KeyError: 'results'` | the API leaves out the key when there are no results | `data.get("results", [])` |
| `requests.get(url)` with no timeout | no error; the program can hang forever | `requests` waits indefinitely by default | always pass `timeout=10` (or a tuple) |
| `requests.get(url, params, 10)` | `TypeError: get() takes from 1 to 2 positional arguments but 3 were given` | `timeout` must be a keyword argument | `requests.get(url, params=params, timeout=10)` |
| `response.raise_for_status()` on a bad request | `requests.exceptions.HTTPError: 400 Client Error: Bad Request for url: ...` | the server rejected a parameter | read `response.json()` for the reason, then fix the parameter |
| wrong host name | `requests.exceptions.ConnectionError: HTTPSConnectionPool(host='api.open-meteo.cm', port=443): Max retries exceeded ...` | the host does not exist, or there is no internet | check the spelling of the URL and your connection |
| `response.json()` on an HTML page | `requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` | the body is not JSON (wrong URL, or an error page) | print `response.status_code` and `response.text[:200]` to see what came back |
| `except requests.ConnectionError` placed before `except requests.Timeout` | no error, but timeouts are reported as connection errors | a connect timeout is both kinds | put the `Timeout` block first |

---

## Summary

```python
import requests

# GET with query parameters, a timeout and error handling
try:
    response = requests.get(url, params={"name": "Pune", "count": 3}, timeout=10)
    response.raise_for_status()               # HTTPError for 4xx and 5xx
    data = response.json()                    # body -> dict or list
except requests.exceptions.Timeout:           # place before ConnectionError
    ...
except requests.exceptions.ConnectionError:
    ...
except requests.exceptions.HTTPError as error:
    error.response.status_code
except requests.exceptions.JSONDecodeError:
    ...

response.status_code  response.ok  response.reason
response.headers["Content-Type"]  response.text  response.url

# POST a JSON body with an Authorization header
requests.post(url, json=payload, headers={"Authorization": f"Bearer {api_key}"}, timeout=(5, 60))

# API key from .env (never print it, never commit .env)
load_dotenv()
api_key = os.getenv("API_KEY")

# Reuse a connection
with requests.Session() as session:
    session.get(url, params=params, timeout=10)

# Save a result
with path.open("w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)
```

| Status range | Meaning | Action |
|---|---|---|
| `2xx` | success | use the data |
| `4xx` | your request is wrong (`429`: too many requests) | fix the request (`429`: wait, then retry) |
| `5xx` | the server failed | wait, then retry |

---

## Self-Check

Answer each question before you open the answers.

**1.** In the URL `https://geocoding-api.open-meteo.com/v1/search?name=Pune&count=3`, what are the host, the path and the query parameters?

**2.** A request returns status code `404`. Will sending the same request again help? What about `503`?

**3.** What happens if you call `requests.get(url)` without `timeout=`, and the server never answers?

**4.** `response = requests.get(url, timeout=10)` returned status `500`. Does this line raise an exception? How do you make it raise one?

**5.** Why should an API key be sent in a header and loaded from `.env`, instead of being written in the URL inside your code?

<details>
<summary>Answers</summary>

1. Host: `geocoding-api.open-meteo.com`. Path: `/v1/search`. Query parameters: `name=Pune` and `count=3`.
2. No for `404`: it is a client error, so the request itself must change (for example, the path is wrong). Possibly yes for `503`: it is a server error, so the same request may succeed after waiting.
3. The program waits forever, with no error and no output, because `requests` has no default timeout.
4. No. `requests` returns the response normally for any status code. Call `response.raise_for_status()`, which raises `requests.exceptions.HTTPError` for `4xx` and `5xx` codes.
5. Code is shared and committed, and URLs are recorded in logs and history, so a key in either place can leak. `.env` stays on your computer (it is listed in `.gitignore`), and headers are not stored in logs the way URLs are.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
