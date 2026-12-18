# Day 15: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 15 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one from the project folder with `python my-code/ex1.py`.
- Activate your virtual environment first, and install `requests` if it is not installed yet: `pip install requests==2.34.2`.
- Exercises marked "values will differ" call a live API. The numbers will differ from the sample, but the layout of the output should match.
- Pass `timeout=` on every request, including those where the exercise does not mention it.

---

## Level 1: Fundamentals

### Exercise 1: Status code classifier

Write a function `describe_status(code)` that takes a status code (an `int`) and returns `"Success"`, `"Redirection"`, `"Client error"`, `"Server error"` or `"Unknown"`, based on its range (Section 4). Call it for each code in `[200, 201, 301, 404, 429, 500, 503, 99]` and print the result.

Expected output:

```
200 -> Success
201 -> Success
301 -> Redirection
404 -> Client error
429 -> Client error
500 -> Server error
503 -> Server error
99 -> Unknown
```

<details><summary>Hint</summary>

A chained comparison such as `200 <= code < 300` checks one range. Return as soon as a range matches; the final `return` handles everything else.
</details>

---

### Exercise 2: Take a URL apart

Without importing any module, split this URL into its parts using string methods only:

```python
url = "https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86&current=temperature_2m"
```

Expected output:

```
Scheme: https
Host: api.open-meteo.com
Path: /v1/forecast
Parameters:
  latitude = 18.52
  longitude = 73.86
  current = temperature_2m
```

<details><summary>Hint 1</summary>

`split("://")` separates the scheme from the rest. `split("?")` separates the address from the query string.
</details>

<details><summary>Hint 2</summary>

`split("/", 1)` splits only at the first `/`, which separates the host from the path. The split removes that `/`, so add it back to the start of the path. Each parameter is a `name=value` pair separated by `&`.
</details>

---

### Exercise 3: Current weather in your city

Send one GET request to the Open-Meteo forecast endpoint for your city. Use its latitude and longitude (Pune is `18.52`, `73.86`). Ask for `temperature_2m` and `wind_speed_10m` in the `current` parameter, and set `timezone` to `Asia/Kolkata` (or your own time zone). Use `params=`, not a hand-written query string. Print the status, temperature, wind speed and time as shown.

Sample output (values will differ):

```
Status: 200
Temperature: 30.9 °C
Wind speed: 3.1 km/h
Observed at: 2026-12-18T15:00
```

<details><summary>Hint</summary>

The `current` parameter takes several variable names in one string, separated by commas. The units are in `data["current_units"]`, the values in `data["current"]`.
</details>

---

## Level 2: Application

### Exercise 4: Analyse a saved response

This JSON text is a short hourly forecast saved from the API. Process it offline; no request is needed:

```python
raw = '{"hourly": {"time": ["2026-12-18T06:00", "2026-12-18T09:00", "2026-12-18T12:00", "2026-12-18T15:00", "2026-12-18T18:00", "2026-12-18T21:00"], "temperature_2m": [16.4, 22.8, 29.5, 31.2, 26.0, 20.3], "precipitation_probability": [5, 10, 35, 60, 75, 20]}}'
```

Print the hottest hour, the average temperature to one decimal place, and every hour where the chance of rain is 50% or more.

Expected output:

```
Hottest hour: 2026-12-18T15:00 (31.2 C)
Average temperature: 24.4 C
Rain likely (50% or more):
  2026-12-18T15:00 - 60%
  2026-12-18T18:00 - 75%
```

<details><summary>Hint 1</summary>

Parse the text with `json.loads()`. The three lists are parallel: position `i` in each list describes the same hour.
</details>

<details><summary>Hint 2</summary>

`max()` gives the highest temperature, and the list method `index()` gives its position. Use that position in the `time` list. For the rain check, loop with `zip()`.
</details>

---

### Exercise 5: City search

Write a function `search_city(name, count=3)` that calls the geocoding endpoint and prints up to `count` matches, numbered from 1. If nothing is found, print a clear message instead of raising an exception. Call it for `"Hyderabad"` and for `"Qwertyville"`.

Sample output (values will differ):

```
Matches for 'Hyderabad':
1. Hyderabad, Telangana, India (17.38405, 78.45636)
2. Hyderābād, Sindh, Pakistan (25.39689, 68.37718)
3. Hyderabad, Punjab, Pakistan (31.34602, 71.69621)
No places found for 'Qwertyville'
```

<details><summary>Hint 1</summary>

When there are no matches, the `results` key is missing from the response (Section 8). An empty list is falsy (Day 3).
</details>

<details><summary>Hint 2</summary>

`enumerate(results, start=1)` gives the numbers. Use `get()` for `admin1`, which some places do not have.
</details>

---

### Exercise 6: Fetch with a reason

Improve the `fetch_json()` function from Section 11. Instead of printing inside the function, it must **return a tuple** `(data, error)`:

- on success: `(parsed_json, None)`
- on failure: `(None, "a short description of the problem")`

For `4xx` and `5xx` responses, include the API's own explanation from the `reason` key of the body, if there is one. Test it with the four calls below and print one line per test.

| Test | URL | Parameters | Timeout |
|---|---|---|---|
| 1 | `https://api.open-meteo.cm/v1/forecast` (misspelled) | valid | 10 |
| 2 | the forecast URL | latitude `200` | 10 |
| 3 | the forecast URL | valid | `0.001` |
| 4 | the forecast URL | valid | 10 |

Sample output (the temperature will differ):

```
Test 1: error = Could not connect to the server
Test 2: error = HTTP 400: Latitude must be in range of -90 to 90°. Given: 200.0.
Test 3: error = Request timed out
Test 4: ok, temperature = 30.9
```

<details><summary>Hint 1</summary>

Returning a tuple lets the caller unpack both values: `data, error = fetch_json(...)`. Then `if error:` decides what to print.
</details>

<details><summary>Hint 2</summary>

Instead of `raise_for_status()`, you can check `response.ok` yourself. The body of an error response may itself not be JSON, so protect `response.json()` with its own `try`/`except`, and fall back to `response.reason`.
</details>

---

## Level 3: Challenge

### Exercise 7: Five cities, one request

Use one batch request (Section 14) to get the current temperature for these five cities. Print how many requests you sent, then the cities from hottest to coolest, then a one-line summary.

```python
cities = {
    "Chennai": (13.08, 80.27),
    "Jaipur": (26.91, 75.79),
    "Kolkata": (22.57, 88.36),
    "Bengaluru": (12.97, 77.59),
    "Srinagar": (34.08, 74.80),
}
```

Sample output (values will differ):

```
Requests sent: 1
Chennai     29.3 C
Bengaluru   28.9 C
Kolkata     22.4 C
Jaipur      21.6 C
Srinagar     2.3 C
Hottest: Chennai, coolest: Srinagar, difference: 27.0 C
```

<details><summary>Hint 1</summary>

Build the `latitude` and `longitude` parameters with `",".join(...)`. The response is a list in the same order as your coordinates.
</details>

<details><summary>Hint 2</summary>

First build a dictionary `{city: temperature}`. Then `sorted(temps.items(), key=..., reverse=True)` orders it, and `max(temps, key=temps.get)` finds the hottest city (Day 6).
</details>

---

### Exercise 8: Retry with exponential backoff

Write `get_with_retry(url, params=None, attempts=3, base_delay=1)`:

- On a `Timeout`, a `ConnectionError`, or status `429`, `500`, `502`, `503` or `504`: wait, then try again. The wait doubles each time: 1 s, then 2 s.
- On any other `4xx` status: do not retry, because the same request will fail again.
- After the last failed attempt, give up and return `None`.
- On success, return the parsed JSON.

Test it with the misspelled host, then with latitude `200`, then with a valid request.

Expected output (the final temperature will differ):

```
Attempt 1 failed (ConnectionError). Waiting 1 s.
Attempt 2 failed (ConnectionError). Waiting 2 s.
Attempt 3 failed (ConnectionError). Giving up.
Result: None
Attempt 1: HTTP 400 is not retryable. Giving up.
Result: None
Attempt 1: success
Result: 30.9
```

<details><summary>Hint 1</summary>

Use a `for attempt in range(1, attempts + 1):` loop. `time.sleep(seconds)` from the `time` module pauses the program. The delay is `base_delay * 2 ** (attempt - 1)`.
</details>

<details><summary>Hint 2</summary>

A set such as `RETRYABLE = {429, 500, 502, 503, 504}` makes the status check a single membership test. `type(error).__name__` gives the class name of an exception as a string. Do not sleep after the final attempt.
</details>

---

## Project: Weather Report CLI

Create `my-code/weather_report.py`: a command-line program that asks for a city, prints a weather report and saves it as a JSON file.

**Requirements**

- [ ] Constants at the top for the two URLs and the timeout (`GEOCODING_URL`, `FORECAST_URL`, `TIMEOUT = 10`)
- [ ] Ask for the city with `input()` and strip spaces. If the input is empty, print a message and stop
- [ ] `geocode(city)` calls the geocoding endpoint with `count=1` and returns the first match, or `None` if nothing was found
- [ ] `get_forecast(latitude, longitude)` requests the current temperature, humidity and wind speed, plus the daily high, low and maximum chance of rain for 3 days, with `"timezone": "auto"`
- [ ] Every request has a timeout and calls `raise_for_status()`
- [ ] Timeouts, connection errors and HTTP errors each produce a clear one-line message, never a traceback
- [ ] The report is saved to `reports/<city>_<YYYY-MM-DD>.json` (city name in lowercase), written with `indent=2`, `ensure_ascii=False` and `encoding="utf-8"`
- [ ] The program runs from `if __name__ == "__main__":` (Day 12), so its functions can be imported and tested tomorrow
- [ ] Add `reports/` to your `.gitignore`, because generated output does not belong in version control

**Sample run** (values will differ)

```
City: Pune
============================================
Weather report: Pune, Maharashtra, India
============================================
Observed at : 2026-12-18T15:00 (Asia/Kolkata)
Temperature : 31.0 °C
Humidity    : 23 %
Wind speed  : 3.1 km/h

Next 3 days
  2026-12-18   16.1 to  31.0 C  rain   0%
  2026-12-19   17.3 to  31.4 C  rain   0%
  2026-12-20   18.0 to  31.9 C  rain   0%

Saved: reports/pune_2026-12-18.json
```

```
City: Qwertyville
No place found for 'Qwertyville'.
```

Disconnect from the network and run the program again. It must print a one-line error message, not a traceback.

**Extensions**

- Caching: before calling the API, check whether today's report file for that city already exists and is less than 30 minutes old (`path.stat().st_mtime` and `time.time()`). If so, load it instead of calling the API, and print `Loaded from cache`.
- Weather descriptions: add `weather_code` to the `current` parameter and translate it into words with a dictionary (`0` clear sky, `1` to `3` partly cloudy, `45` fog, `61` light rain, `95` thunderstorm). The Open-Meteo documentation lists all codes.
- Several cities: accept a comma-separated list (`Pune, Goa, Leh`), geocode each, then fetch all forecasts in one batch request.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Weather Report CLI project completed and tested without internet
- [ ] Every request in your code has a `timeout=`
- [ ] Self-check score of 4/5 or higher
- [ ] `requests` added to `requirements.txt` with a pinned version
- [ ] Code committed and pushed to GitHub (with `.env` and `reports/` ignored)

Next: [Day 16: Testing, Type Hints and Docstrings](../day-16-testing-type-hints/lesson.md)
