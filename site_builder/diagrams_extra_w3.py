"""More lesson diagrams for Week 3 (Days 15-21), added to explain each topic step by step.

Colours (see TONES in diagrams.py): blue = code, names, inputs; green = results;
yellow = the one thing to look at; red = errors, removed; purple = types, structure;
orange = a step or action; gray = neutral containers. At most three per diagram.
"""
from site_builder.diagrams import D, diagram


def cw(size):
    """Width of one monospace character drawn by D.text at this size."""
    return 0.62 * (size - 1.5)


# ------------------------------------------------------------------ Day 15
@diagram("day-15-*", "## 5. Headers")
def request_anatomy():
    d = D("request-anatomy", 720, 360, "A request and a response each have three parts. The start line: GET /v1/forecast?latitude=18.52... for the request and HTTP/1.1 200 OK for the response. The headers, Name: value lines about the message, such as Host: api.open-meteo.com, User-Agent: python-requests/2.34.2, Content-Type: application/json; charset=utf-8 and X-RateLimit-Remaining: 599.0. Then the body, the data itself: empty for a GET request, and the JSON text in the response.")
    d.title("Every message: start line, headers, body")
    lx, rx, lw, rw = 116, 374, 248, 330
    d.text(lx + lw / 2, 70, "Request (you send)", size=15)
    d.text(rx + rw / 2, 70, "Response (you get back)", size=15)
    rows = (("Start\nline", 90, 40, "gray"), ("Headers", 140, 100, "blue"), ("Body", 250, 52, "green"))
    for label, y, h, tone in rows:
        d.text(20, y + h / 2, label, size=14, anchor="start")
        d.box(lx, y, lw, h, tone=tone)
        d.box(rx, y, rw, h, tone=tone)
    s = 12
    d.text(lx + 12, 110, "`GET /v1/forecast?latitude=18.52...`", size=s, anchor="start")
    d.text(rx + 12, 110, "`HTTP/1.1 200 OK`", size=s, anchor="start")
    for i, line in enumerate(("Host: api.open-meteo.com", "User-Agent: python-requests/2.34.2", "Accept: */*")):
        d.text(lx + 12, 162 + i * 28, f"`{line}`", size=s, anchor="start")
    for i, line in enumerate(("Content-Type: application/json; charset=utf-8", "X-RateLimit-Remaining: 599.0")):
        d.text(rx + 12, 172 + i * 36, f"`{line}`", size=s, anchor="start")
    d.text(lx + lw / 2, 276, "Empty for `GET`", size=14)
    d.text(rx + 12, 276, '`{"latitude":18.523726, ...}`', size=s, anchor="start")
    d.text(360, 334, "Headers describe the message. The body carries the data.", size=14)
    return d


@diagram("day-15-*", "## 8. Query Parameters with `params=`")
def params_to_url():
    d = D("params-to-url", 720, 350, 'requests.get(GEOCODING_URL, params=params) joins the base URL https://geocoding-api.open-meteo.com/v1/search and the dictionary {"name": "Pune", "count": 3, "language": "en"}. It adds a question mark, an equals sign inside each pair and an ampersand between pairs, giving response.url: https://geocoding-api.open-meteo.com/v1/search?name=Pune&count=3&language=en. The number 3 becomes the text 3.')
    d.title("`params=` builds the query string for you")
    d.box(20, 66, 330, 74, tone="blue")
    d.text(34, 86, "`GEOCODING_URL`", size=14, anchor="start")
    d.text(34, 116, '`"https://geocoding-api..."`', size=13, anchor="start")
    d.box(390, 66, 310, 74, tone="blue")
    d.text(404, 86, "`params`", size=14, anchor="start")
    d.text(404, 116, '`{"name": "Pune", "count": 3, ...}`', size=13, anchor="start")
    d.arrow((185, 144), (300, 178))
    d.arrow((545, 144), (420, 178))
    d.box(160, 182, 400, 54, "`requests` adds `?` `=` `&` and encodes", tone="orange", size=14)
    d.arrow((360, 240), (360, 268))
    url = "https://geocoding-api.open-meteo.com/v1/search?name=Pune&count=3&language=en"
    s = 12.5
    w = len(url) * cw(s) * 1.03
    x0 = (720 - w) / 2
    d.box(x0 - 12, 272, w + 24, 40, tone="green")
    d.text(x0, 292, f"`{url}`", size=s, anchor="start")
    d.text(360, 330, "`print(response.url)`  shows the URL it built", size=13)
    return d


@diagram("day-15-*", "## 10. Timeouts")
def timeout_wait():
    d = D("timeout-wait", 720, 344, "A timeline in seconds. With no timeout, the call blocks indefinitely if the server never answers. With timeout=10, requests gives up after 10 seconds and raises requests.exceptions.Timeout, which your except block can handle. With timeout=(3, 30), it allows 3 seconds to connect and 30 seconds to receive the data.")
    d.title("A timeout puts an upper limit on the wait")
    x0, k = 210, 12
    rows = (("No timeout", 96), ("`timeout=10`", 176), ("`timeout=(3, 30)`", 256))
    for label, y in rows:
        d.text(x0 - 16, y, label, size=14, anchor="end")
    # no timeout: waits forever
    d.box(x0, 82, 480, 28, tone="red", r=0, dashed=True)
    d.text(x0 + 240, 96, "No response: the call blocks indefinitely", size=13)
    # timeout=10
    d.box(x0, 162, 10 * k, 28, tone="blue", r=0)
    d.text(x0 + 5 * k, 176, "`10` s", size=13)
    d.arrow((x0 + 10 * k + 4, 176), (x0 + 10 * k + 40, 176))
    d.box(x0 + 10 * k + 46, 156, 236, 40, "`requests.exceptions.Timeout`", tone="yellow", size=13)
    # timeout=(3, 30)
    d.box(x0, 242, 3 * k, 28, tone="blue", r=0)
    d.box(x0 + 3 * k, 242, 30 * k, 28, tone="green", r=0)
    d.text(x0, 286, "Connect: `3` s", size=12, anchor="start")
    d.text(x0 + 18 * k, 256, "Receive the data: up to `30` s", size=13)
    d.line((x0, 310), (x0 + 480, 310))
    for t in (0, 10, 20, 30, 40):
        d.line((x0 + t * k, 306), (x0 + t * k, 314))
        d.text(x0 + t * k, 328, f"`{t}`", size=11)
    d.text(x0 - 16, 318, "Seconds", size=13, anchor="end")
    return d


@diagram("day-15-*", "## 11. Handling Errors")
def error_paths():
    d = D("error-paths", 720, 380, "The three steps in fetch_json and what can go wrong at each. requests.get() fails with Timeout or ConnectionError when no answer arrives. raise_for_status() raises HTTPError for a 4xx or 5xx status code. response.json() raises JSONDecodeError when the body is not JSON. If all three succeed, the function returns the data. Every error prints a message and the function returns None.")
    d.title("Where an API call can fail")
    steps = (("`requests.get()`", "No answer", "`Timeout`\n`ConnectionError`"),
             ("`raise_for_status()`", "`4xx` or `5xx`", "`HTTPError`"),
             ("`response.json()`", "Not JSON", "`JSONDecodeError`"))
    for i, (code, why, err) in enumerate(steps):
        x = 20 + i * 176
        d.box(x, 70, 156, 52, code, tone="orange", size=13)
        d.arrow((x + 158, 96), (x + 174, 96))
        d.arrow((x + 78, 126), (x + 78, 196))
        d.text(x + 86, 160, why, size=12, anchor="start")
        d.box(x, 200, 156, 56, err, tone="red", size=13)
        d.arrow((x + 78, 260), (x + 78, 300))
    d.text(616, 144, "All worked", size=13)
    d.box(548, 70, 152, 52, "`return data`", tone="green", size=14)
    d.box(20, 304, 508, 48, "`except` block prints a message, then `return None`", dashed=True, size=14)
    return d


@diagram("day-15-*", "## 13. API Keys and Authentication")
def api_key_flow():
    d = D("api-key-flow", 720, 330, 'The API key travels from the .env file, which holds WEATHER_API_KEY=wx-test-5f2a9c81d7, through load_dotenv() and os.getenv("WEATHER_API_KEY") into the variable api_key, then into the header Authorization: Bearer followed by the key, which is sent to the server with each request. Because .env is listed in .gitignore, the key is never committed to git.')
    d.title("The key goes from `.env` into a header")
    d.box(20, 74, 196, 76, tone="yellow")
    d.text(34, 92, "`.env` file", size=14, anchor="start")
    d.text(34, 124, "`WEATHER_API_KEY=...`", size=13, anchor="start")
    d.arrow((220, 112), (254, 112))
    d.box(258, 74, 196, 76, tone="blue")
    d.text(270, 98, "`load_dotenv()`", size=13, anchor="start")
    d.text(270, 126, "`os.getenv(...)`", size=13, anchor="start")
    d.arrow((458, 112), (492, 112))
    d.box(496, 74, 204, 76, tone="blue")
    d.text(508, 98, "`headers = {`", size=13, anchor="start")
    d.text(508, 126, '`"Authorization": ...}`', size=13, anchor="start")
    d.arrow((598, 154), (598, 196))
    d.box(484, 200, 216, 64, "Header sent:\n`Bearer <key>`", size=13)
    d.arrow((118, 154), (118, 196))
    d.text(130, 174, "Listed in `.gitignore`", size=12, anchor="start")
    d.box(20, 200, 196, 64, "Git: never\ncommitted", tone="red", size=14)
    d.text(360, 300, "Print only `len(api_key)`, never the key itself", size=14)
    return d


@diagram("day-15-*", "## 14. Being a Good API Client")
def batch_request():
    d = D("batch-request", 720, 330, "Left: one request per city means three separate round trips to the server, for Pune, Mumbai and Delhi. Right: one batch request sends latitude=18.52,19.08,28.61 and longitude=73.86,72.88,77.21 together and gets back a list of three results in the same order. With 100 cities, one request replaces 100.")
    d.title("One batch request instead of many")
    d.text(180, 70, "One request per city", size=15)
    d.box(250, 92, 100, 180, "Server", tone="gray", size=14)
    for i, city in enumerate(("Pune", "Mumbai", "Delhi")):
        y = 110 + i * 60
        d.box(20, y - 16, 120, 34, city, tone="blue", size=13)
        d.arrow((144, y - 4), (246, y - 4))
        d.arrow((246, y + 8), (144, y + 8))
    d.text(180, 296, "3 round trips", size=14)
    d.line((372, 60), (372, 310), dashed=True)
    d.text(546, 70, "One batch request", size=15)
    d.box(392, 92, 308, 56, tone="blue")
    d.text(404, 108, "`latitude=18.52,19.08,28.61`", size=12, anchor="start")
    d.text(404, 132, "`longitude=73.86,72.88,77.21`", size=12, anchor="start")
    d.arrow((546, 152), (546, 176))
    d.box(496, 180, 100, 34, "Server", tone="gray", size=14)
    d.arrow((546, 218), (546, 240))
    d.box(392, 244, 308, 34, "`results`: a list of 3, in order", tone="green", size=13)
    d.text(546, 296, "1 round trip", size=14)
    return d


# ------------------------------------------------------------------ Day 16
@diagram("day-16-*", "## 1. Why Test Code Automatically")
def test_checks_code():
    d = D("test-checks-code", 720, 330, "What an automated test does. The test line assert apply_discount(1000, 10) == 900.0 first calls the function with 1000 and 10. The function returns 900.0. The test compares it with the expected 900.0: if they match the test passes, otherwise it fails and reports the actual value. It runs in milliseconds, after every change.")
    d.title("A test calls the code and checks the result")
    code = "assert apply_discount(1000, 10) == 900.0"
    s = 17
    x0 = (720 - len(code) * cw(s)) / 2
    d.box(x0 - 18, 62, len(code) * cw(s) + 36, 48)
    d.text(x0, 86, f"`{code}`", size=s, anchor="start")
    steps = (("1. Call", "`apply_discount(1000, 10)`", "orange"), ("2. It returns", "`900.0`", None), ("3. Compare with", "expected `900.0`", None))
    for i, (head, body, tone) in enumerate(steps):
        x = 20 + i * 190
        d.box(x, 150, 170, 72, tone=tone)
        d.text(x + 85, 172, head, size=13)
        d.text(x + 85, 200, body, size=12 if i == 0 else 14)
        d.arrow((x + 172, 186), (x + 188, 186))
    d.box(590, 140, 110, 40, "Pass", tone="green", size=15)
    d.box(590, 194, 110, 40, "Fail", tone="red", size=15)
    d.text(645, 256, "Fail shows the\nactual value", size=12, lh=17)
    d.text(360, 306, "Runs in milliseconds, after every change", size=14)
    return d


@diagram("day-16-*", "## 2. Type Hints")
def type_hint_anatomy():
    d = D("type-hint-anatomy", 720, 390, "The signature def apply_discount(price: float, percent: float) -> float: with labels. price: float and percent: float are parameters with type hints, and -> float is the return annotation. Below: the hints are read by you, by your editor, by a static type checker such as mypy, and by Pydantic and FastAPI. Python itself does not check them when the code runs.")
    d.title("Type hints declare input and output types")
    sig = "def apply_discount(price: float, percent: float) -> float:"
    s = 17
    c = cw(s)
    x0 = (720 - len(sig) * c) / 2
    d.box(x0 - 16, 62, len(sig) * c + 32, 46, tone="blue")
    d.text(x0, 85, f"`{sig}`", size=s, anchor="start")
    for word, label in (("price: float", "Parameter +\ntype hint"), ("percent: float", "Parameter +\ntype hint"), ("-> float", "Return\nannotation")):
        a = sig.index(word)
        d.hbracket(x0 + a * c + 2, x0 + (a + len(word)) * c - 2, 112, label, size=13)
    d.text(360, 196, "Who reads the hints?", size=15)
    readers = (("You", "What to pass,\nwhat comes back"), ("Your editor", "Underlines\nmistakes"),
               ("`mypy`", "Finds mismatches\nwithout running"), ("Pydantic,\nFastAPI", "Reject bad\ninput"))
    for i, (who, what) in enumerate(readers):
        x = 20 + i * 172
        d.box(x, 218, 160, 46, who, tone="green", size=14)
        d.text(x + 80, 290, what, size=12, lh=17)
    d.box(130, 322, 460, 40, "Python itself does not check them at run time", tone="red", size=14)
    return d


@diagram("day-16-*", "## 4. The assert Statement")
def assert_flow():
    d = D("assert-flow", 720, 360, "assert condition, message. If the condition is True, nothing happens and the next line runs: assert balance >= 0 passes, so Check passed is printed. If it is False, Python raises AssertionError with the message: assert withdrawal <= balance fails because 800 is not at most 500, giving AssertionError: cannot withdraw 800, balance is 500.")
    d.title("`assert` raises only when the condition is False")
    code = 'assert condition, "message"'
    s = 18
    x0 = (720 - len(code) * cw(s)) / 2
    d.text(x0, 76, f"`{code}`", size=s, anchor="start")
    d.arrow((360, 96), (360, 118))
    d.diamond(360, 152, 170, 64, "True?", size=15, tone="yellow")
    d.arrow((275, 152), (190, 152), (190, 196))
    d.arrow((445, 152), (530, 152), (530, 196))
    d.text(232, 138, "Yes", size=13)
    d.text(488, 138, "No", size=13)
    d.box(20, 200, 340, 60, "Nothing happens,\nthe next line runs", tone="green", size=14)
    d.box(380, 200, 320, 60, "Python raises\n`AssertionError: message`", tone="red", size=14)
    d.text(190, 290, "`assert balance >= 0`", size=13)
    d.text(190, 318, "`500 >= 0`  so  Check passed", size=13)
    d.text(540, 290, "`assert withdrawal <= balance, ...`", size=12)
    d.text(540, 318, "`800 <= 500`  is  `False`", size=13)
    d.text(540, 342, "`cannot withdraw 800, balance is 500`", size=12)
    return d


@diagram("day-16-*", "## 5. Installing and Running pytest")
def test_discovery():
    d = D("test-discovery", 720, 350, "python -m pytest searches the my-code folder. It skips pricing.py and helpdemo.py because their names do not start with test_. It opens test_pricing.py and collects the three functions whose names start with test_: test_apply_discount_ten_percent, test_apply_discount_zero_percent and test_add_gst_default_rate. Each runs on its own and prints a dot when it passes: 3 passed.")
    d.title("pytest finds tests by their names")
    d.box(20, 62, 200, 40, "`python -m pytest`", tone="blue", size=14)
    d.box(20, 124, 200, 186, tone="gray")
    d.text(36, 144, "`my-code/`", size=14, anchor="start")
    files = (("pricing.py", False), ("helpdemo.py", False), ("test_pricing.py", True))
    for i, (f, yes) in enumerate(files):
        y = 166 + i * 46
        d.box(36, y, 168, 36, f"`{f}`", size=13, tone="green" if yes else None, dashed=not yes)
    d.text(120, 330, "Dashed: skipped", size=12)
    d.arrow((120, 106), (120, 120))
    d.arrow((208, 276), (262, 276), (262, 120), (280, 120))
    tests = ("test_apply_discount_ten_percent", "test_apply_discount_zero_percent", "test_add_gst_default_rate")
    for i, t in enumerate(tests):
        y = 80 + i * 66
        d.box(284, y, 300, 44, f"`{t}()`", size=12, tone="green")
        d.arrow((588, y + 22), (620, y + 22))
        d.text(636, y + 22, "`.`", size=18)
    d.text(450, 290, "`test_pricing.py ...`", size=14)
    d.text(450, 318, "`3 passed`  one dot per passing test", size=13)
    return d


@diagram("day-16-*", "## 6. Reading a Failing Test")
def failure_report():
    d = D("failure-report", 720, 360, "The important lines of a pytest failure report, numbered. 1: test_pricing.py ..F means the third test failed. 2: the heading names the test, test_add_gst_default_rate. 3: the line marked > is the assert that failed. 4: the E line assert 18.0 == 118.0 shows the actual value 18.0 against the expected 118.0, where 18.0 = add_gst(100). 5: test_pricing.py:13 gives the file and line number.")
    d.title("Read a failure report from the top")
    lines = (("test_pricing.py ..F", 1, "The third test failed"),
             ("___ test_add_gst_default_rate ___", 2, "Which test"),
             (">       assert add_gst(100) == 118.0", 3, "The line that failed"),
             ("E       assert 18.0 == 118.0", 4, "Got 18.0, expected 118.0"),
             ("E        +  where 18.0 = add_gst(100)", None, None),
             ("test_pricing.py:13: AssertionError", 5, "File and line number"))
    d.box(20, 62, 384, 270, tone="gray")
    for i, (line, n, note) in enumerate(lines):
        y = 92 + i * 42
        if n == 4:
            d.box(28, y - 15, 368, 30, tone="yellow", r=0)
        d.text(34, y, f"`{line}`", size=13, anchor="start")
        if n:
            d.arrow((444, y), (412, y))
            d.circle(462, y, 15, f"`{n}`", size=13, tone="yellow" if n == 4 else None)
            d.text(486, y, note, size=13, anchor="start")
    return d


@diagram("day-16-*", "## 7. Testing Exceptions with pytest.raises")
def pytest_raises():
    d = D("pytest-raises", 720, 340, "with pytest.raises(ValueError): wraps the call apply_discount(-50, 10). Left: the function raises ValueError, pytest.raises catches it, and the test passes. Right: if the function forgot its check and returned normally, no exception reaches pytest.raises and the test fails with Failed: DID NOT RAISE ValueError.")
    d.title("`pytest.raises` passes only if the error happens")
    d.box(150, 58, 420, 74, tone="blue")
    d.text(170, 80, "`with pytest.raises(ValueError):`", size=15, anchor="start")
    d.text(210, 110, "`apply_discount(-50, 10)`", size=15, anchor="start")
    d.arrow((250, 136), (200, 168))
    d.arrow((470, 136), (520, 168))
    d.text(190, 192, "Raises `ValueError`", size=14)
    d.text(530, 192, "Returns normally", size=14)
    d.text(190, 222, "(the check works)", size=12)
    d.text(530, 222, "(the check is missing)", size=12)
    d.arrow((190, 238), (190, 262))
    d.arrow((530, 238), (530, 262))
    d.box(40, 266, 300, 46, "Caught: test `PASSED`", tone="green", size=14)
    d.box(380, 266, 300, 46, "`Failed: DID NOT RAISE ValueError`", tone="red", size=12)
    return d


@diagram("day-16-*", "## 11. Writing Code That Is Easy to Test")
def pure_vs_io():
    d = D("pure-vs-io", 720, 340, "Split code into two kinds. A pure function such as format_report(place, forecast) -> str takes data and returns data, with no network, files or printing, so a test passes a small dictionary and checks the returned text. An input/output function such as get_forecast(latitude, longitude) -> dict communicates with an external system, here a weather API over the internet, so its result changes every hour: keep it small.")
    d.title("Separate pure logic from input/output")
    d.text(180, 66, "Pure: data in, data out", size=15)
    d.box(20, 92, 90, 50, "`dict`", tone="blue", size=14)
    d.arrow((114, 117), (136, 117))
    d.box(140, 86, 110, 62, "`format_`\n`report()`", tone="green", size=13)
    d.arrow((254, 117), (276, 117))
    d.box(280, 92, 70, 50, "`str`", tone="blue", size=14)
    d.text(180, 186, "Same input, same output", size=13)
    d.text(180, 214, "No network, files or printing", size=13)
    d.box(40, 250, 280, 50, "Test with a small\nhand-written dict", tone="green", size=13)
    d.line((372, 60), (372, 316), dashed=True)
    d.text(546, 66, "I/O: uses an external system", size=15)
    d.box(394, 86, 136, 62, "`get_`\n`forecast()`", tone="orange", size=13)
    d.arrow((534, 117), (592, 124), both=True)
    d.circle(642, 132, 46, "Weather\nAPI", size=13)
    d.text(546, 186, "Needs the internet", size=13)
    d.text(546, 214, "Result changes every hour", size=13)
    d.box(406, 250, 280, 50, "Keep it small", tone="orange", size=13)
    return d


# ------------------------------------------------------------------ Day 17
@diagram("day-17-*", "## 2. What a for Loop Does")
def for_loop_steps():
    d = D("for-loop-steps", 720, 330, "What for amount in payments does internally. Step 1: it calls iter(payments) once to get an iterator. Step 2: it calls next(iterator). If an item comes back, step 3 runs the loop body, which prints Rs. 250, and the loop goes back to step 2. When next() raises StopIteration, the loop catches it and ends without an error. The output is Rs. 250, Rs. 1200 and Rs. 75.")
    d.title("Inside a `for` loop: `iter()` once, `next()` again and again")
    d.box(20, 66, 290, 70, tone="blue")
    d.text(36, 88, "`for amount in payments:`", size=14, anchor="start")
    d.text(36, 116, '`    print(f"Rs. {amount}")`', size=14, anchor="start")
    d.text(165, 168, "Output", size=14)
    d.box(70, 184, 190, 96)
    for i, line in enumerate(("Rs. 250", "Rs. 1200", "Rs. 75")):
        d.text(90, 206 + i * 26, f"`{line}`", size=14, anchor="start")
    d.box(350, 66, 180, 50, "1. `iter(payments)`\nonce", tone="orange", size=13)
    d.arrow((440, 120), (440, 146))
    d.box(350, 150, 180, 50, "2. `next(iterator)`", tone="orange", size=13)
    d.arrow((534, 175), (566, 175))
    d.text(550, 158, "Item", size=12)
    d.box(570, 150, 130, 50, "3. Run the body", tone="blue", size=13)
    d.line((635, 204), (635, 226), (480, 226))
    d.arrow((480, 226), (480, 204))
    d.text(560, 240, "Repeat", size=12)
    d.arrow((390, 204), (390, 262))
    d.text(380, 236, "`StopIteration`", size=12, anchor="end")
    d.box(330, 266, 220, 44, "Loop ends, no error", tone="green", size=14)
    return d


@diagram("day-17-*", "## 3. Iterators Are Used Up")
def iterator_used_up():
    d = D("iterator-used-up", 720, 350, "numbers = map(int, prices) is an iterator over 450, 120 and 980. The first sum(numbers) consumes all three and returns 1550, leaving the iterator at the end. The second sum(numbers) finds nothing left and returns 0, and list(numbers) returns an empty list. No error is raised, so the bug goes unnoticed.")
    d.title("An iterator can be consumed only once")
    rows = (("First `sum(numbers)`", True, "`1550`", "green"),
            ("Second `sum(numbers)`", False, "`0`", "red"),
            ("`list(numbers)`", False, "`[]`", "red"))
    x0, cw_ = 250, 76
    for r, (label, fresh, out, tone) in enumerate(rows):
        y = 70 + r * 84
        d.text(x0 - 22, y + 23, label, size=14, anchor="end")
        for i, v in enumerate((450, 120, 980)):
            if fresh:
                d.box(x0 + i * cw_, y, cw_, 46, f"`{v}`", r=0, tone="blue", size=14)
            else:
                d.box(x0 + i * cw_, y, cw_, 46, None, r=0, dashed=True)
        end = x0 + 3 * cw_
        if fresh:
            d.arrow((x0 + 8, y + 58), (end - 4, y + 58))
            d.text(x0 + 1.5 * cw_, y + 72, "consumes all three", size=11)
        else:
            d.triangle(end + 12, y + 23, 16)
            d.text(end + 12, y + 50, "at end", size=11)
        d.arrow((end + 30, y + 23), (end + 80, y + 23))
        d.box(end + 86, y + 1, 110, 44, out, tone=tone, size=15)
    d.text(360, 330, "No error: the empty answer looks valid. Use `list(...)` to keep the items.", size=13)
    return d


@diagram("day-17-*", "## 6. Generator Expressions")
def genexp_vs_list():
    d = D("genexp-vs-list", 720, 350, "For the cart chai 20 times 3, samosa 15 times 4 and vada pav 25 times 2, a list comprehension in square brackets builds the whole list of subtotals 60, 60 and 50 first, then sum adds them: 170. A generator expression in round brackets creates a generator object. sum() calls next() on it and receives one subtotal at a time, 60, then 60, then 50, keeping a running total of 60, 120, 170. No list of subtotals is built.")
    d.title("`[ ]` builds a list, `( )` yields one value at a time")
    d.text(20, 74, "List comprehension:  `sum([price * quantity for ...])`", size=14, anchor="start")
    d.box(20, 92, 260, 64, tone="gray")
    d.text(32, 106, "Whole list stored first", size=11, anchor="start")
    for i, v in enumerate((60, 60, 50)):
        d.box(36 + i * 76, 122, 70, 26, f"`{v}`", r=0, size=13, tone="blue")
    d.arrow((286, 123), (340, 123))
    d.box(346, 100, 110, 46, "`sum()`", size=14)
    d.arrow((460, 123), (520, 123))
    d.box(526, 100, 100, 46, "`170`", tone="green", size=16)
    d.line((20, 180), (700, 180), dashed=True)
    d.text(20, 206, "Generator expression:  `sum(price * quantity for ...)`", size=14, anchor="start")
    d.box(20, 236, 110, 56, "Generator\nobject", tone="purple", size=13)
    totals = (60, 120, 170)
    for i, v in enumerate((60, 60, 50)):
        x = 160 + i * 180
        d.arrow((x - 26 if i == 0 else x - 34, 264), (x + 2, 264))
        d.box(x + 6, 248, 50, 32, f"`{v}`", size=13, tone="blue")
        d.arrow((x + 60, 264), (x + 84, 264))
        d.box(x + 88, 244, 56, 40, f"`{totals[i]}`", size=14, tone="green" if i == 2 else None)
        if i == 0:
            d.text(x + 31, 234, "`next()`", size=11)
            d.text(x + 116, 230, "Total", size=11)
    d.text(470, 316, "Running total inside `sum()`. No list of subtotals is built.", size=12)
    return d


@diagram("day-17-*", "## 9. Functions Are Objects")
def closure_memory():
    d = D("closure-memory", 720, 340, "Each call to make_discounter(percent) creates a new discount function object. make_discounter(20) returns festival_sale, whose closure cell holds percent = 20, and make_discounter(5) returns member_price, whose closure cell holds percent = 5. festival_sale(1000) returns 800.0 and member_price(1000) returns 950.0. A nested function that keeps variables from its enclosing scope is a closure.")
    d.title("Each closure keeps its own enclosing variables")
    d.box(240, 60, 240, 50, "`make_discounter(percent)`", tone="orange", size=14)
    for i, (name, pct, out) in enumerate((("festival_sale", 20, "800.0"), ("member_price", 5, "950.0"))):
        x = 30 + i * 360
        d.arrow((330 + i * 60, 114), (x + 150, 148))
        d.text(x + 150 if i else x + 120, 132, f"`make_discounter({pct})`", size=12, anchor="end" if not i else "start")
        d.box(x, 152, 300, 82, tone="green")
        d.text(x + 14, 172, f"`{name}`", size=14, anchor="start")
        d.text(x + 14, 206, "a `discount` function", size=12, anchor="start")
        d.text(x + 232, 178, "closure cell", size=11)
        d.box(x + 176, 190, 112, 32, f"`percent = {pct}`", tone="yellow", size=12)
        d.text(x + 150, 262, f"`{name}(1000)`", size=14)
        d.arrow((x + 150, 278), (x + 150, 298))
        d.text(x + 150, 316, f"`{out}`", size=16)
    return d


@diagram("day-17-*", "## 10. Decorators")
def rebind_name():
    d = D("rebind-name", 720, 340, "Before: the name send_otp refers to the original function, which prints OTP sent to registered mobile number. After send_otp = announce(send_otp), the name send_otp refers to the wrapper instead. The wrapper prints Calling send_otp, calls the original function, which it holds in its closure as function, then prints Finished send_otp. The original function is not modified.")
    d.title("`send_otp = announce(send_otp)` rebinds the name")
    d.text(130, 70, "Before", size=15)
    d.box(40, 96, 180, 36, "`send_otp`", r=18, tone="blue", size=14)
    d.arrow((130, 136), (130, 180))
    d.box(30, 184, 200, 74, "Original:\nprints OTP sent", size=13)
    d.line((262, 60), (262, 320), dashed=True)
    d.text(480, 70, "After", size=15)
    d.box(300, 96, 180, 36, "`send_otp`", r=18, tone="blue", size=14)
    d.arrow((390, 136), (390, 158))
    d.box(290, 162, 410, 150, tone="orange")
    d.text(306, 182, "`wrapper`", size=14, anchor="start")
    d.text(306, 212, '1. prints `"Calling send_otp"`', size=12, anchor="start")
    d.text(306, 246, "2. calls `function()`", size=12, anchor="start")
    d.text(306, 280, '3. prints `"Finished send_otp"`', size=12, anchor="start")
    d.arrow((500, 246), (540, 246))
    d.box(546, 210, 140, 74, "Original:\nprints OTP sent", size=13)
    return d


@diagram("day-17-*", "## 12. Decorators with Arguments")
def decorator_factory():
    d = D("decorator-factory", 720, 380, "A decorator factory has three levels, one inside the other. retry(attempts) receives the setting and returns decorator. decorator(function) receives the function being decorated and returns wrapper. wrapper(*args, **kwargs) receives the arguments of each call. With @retry(attempts=3), fetch_rate fails on attempt 1 and attempt 2 with server not reachable, then attempt 3 returns 83.25.")
    d.title("A decorator factory nests three functions")
    d.box(20, 62, 400, 230)
    d.text(36, 84, "`retry(attempts)`", size=14, anchor="start")
    d.text(404, 84, "gets the setting", size=12, anchor="end")
    d.box(40, 104, 360, 172)
    d.text(56, 126, "`decorator(function)`", size=14, anchor="start")
    d.text(384, 126, "gets the function", size=12, anchor="end")
    d.box(60, 146, 320, 112, tone="orange")
    d.text(76, 168, "`wrapper(*args, **kwargs)`", size=14, anchor="start")
    d.text(76, 200, "gets each call's arguments", size=12, anchor="start")
    d.text(76, 232, "tries up to `attempts` times", size=12, anchor="start")
    d.text(560, 84, "Calling `fetch_rate()`", size=14)
    for i, (label, ok) in enumerate((("Attempt 1", False), ("Attempt 2", False), ("Attempt 3", True))):
        y = 112 + i * 62
        d.box(460, y, 220, 46, f"{label}: `83.25`" if ok else f"{label} failed", tone="green" if ok else "red", size=13)
        if i < 2:
            d.arrow((570, y + 48), (570, y + 60))
    d.text(570, 312, "Failed calls print", size=12)
    d.text(570, 334, "`server not reachable`", size=12)
    d.text(220, 322, "`retry(3)`  returns  `decorator`", size=13)
    d.text(220, 350, "`decorator(fetch_rate)`  returns  `wrapper`", size=13)
    return d


@diagram("day-17-*", "## 13. Decorators You Will Use")
def cache_lookup():
    d = D("cache-lookup", 720, 360, "How @cache works on fib_cached(n). Each call first looks up n in the cache, a dictionary keyed by the arguments. On a hit it returns the stored result without running the function. On a miss it runs the function, stores the result and returns it. For fib_cached(32), each value from 0 to 32 is computed once: 33 misses and 30 hits, compared with more than 7 million calls for the plain fib(32).")
    d.title("`@cache` stores each result on the first call")
    d.box(20, 66, 180, 46, "`fib_cached(n)`", tone="blue", size=14)
    d.arrow((204, 89), (248, 89))
    d.diamond(340, 89, 180, 70, "`n` in the\ncache?", size=13, tone="yellow")
    d.arrow((430, 89), (480, 89))
    d.text(455, 74, "Yes", size=12)
    d.box(484, 66, 216, 46, "Hit: return result", size=13, tone="green")
    d.arrow((340, 126), (340, 164))
    d.text(354, 146, "No", size=12, anchor="start")
    d.box(240, 168, 200, 46, "Miss: run function", size=13)
    d.arrow((444, 191), (484, 191))
    d.box(484, 168, 216, 46, "Store result, return it", size=13, tone="green")
    d.text(20, 246, "Cache contents", size=13, anchor="start")
    vals = (("0", "0"), ("1", "1"), ("2", "1"), ("3", "2"), ("...", "..."), ("32", "2178309"))
    x = 20
    for n, v in vals:
        w = 120 if n == "32" else 78
        d.box(x, 264, w, 26, f"`{n}`", r=0, size=12, tone="blue")
        d.box(x, 290, w, 26, f"`{v}`", r=0, size=12)
        x += w
    d.text(x + 16, 277, "`n`", size=12, anchor="start")
    d.text(x + 16, 303, "result", size=12, anchor="start")
    d.text(360, 340, "`fib_cached(32)`: 33 misses, 30 hits.  Plain `fib(32)`: over 7 million calls.", size=12)
    return d


# ------------------------------------------------------------------ Day 18
@diagram("day-18-*", "## 4. Data Types (dtype)")
def dtype_upcast():
    d = D("dtype-upcast", 720, 390, "Every element of an array gets one dtype. An array made from 1, 2 and 3.5 mixes integers and a float, so all become float64: 1., 2. and 3.5. An array made from 4, the string \"5\" and 3 contains one string, so all become strings '4', '5' and '3' with dtype <U21. amounts.astype(int) on 99.9, 149.5 and 10.2 cuts off the decimals, giving 99, 149 and 10; calling np.round first gives 100, 150 and 10.")
    d.title("One array, one dtype for every element")
    rows = (("`np.array([1, 2, 3.5])`", ("1", "2", "3.5"), ("1.", "2.", "3.5"), "`float64`", "green", "Upcast to float"),
            ('`np.array([4, "5", 3])`', ("4", '"5"', "3"), ("'4'", "'5'", "'3'"), "`<U21`", "yellow", "All text now"),
            ("`amounts.astype(int)`", ("99.9", "149.5", "10.2"), ("99", "149", "10"), "`int64`", "yellow", "Decimals cut off"))
    cw_ = 76
    for r, (code, ins, outs, dt, tone, note) in enumerate(rows):
        y = 64 + r * 104
        d.text(20, y + 10, code, size=14, anchor="start")
        for i, v in enumerate(ins):
            d.box(20 + i * cw_, y + 26, cw_, 42, f"`{v}`", r=0, size=14, tone="blue")
        d.arrow((20 + 3 * cw_ + 10, y + 47), (20 + 3 * cw_ + 56, y + 47))
        x1 = 20 + 3 * cw_ + 64
        for i, v in enumerate(outs):
            d.box(x1 + i * cw_, y + 26, cw_, 42, f"`{v}`", r=0, size=14, tone=tone)
        d.text(x1 + 3 * cw_ + 14, y + 36, dt, size=14, anchor="start")
        d.text(x1 + 3 * cw_ + 14, y + 60, note, size=12, anchor="start")
    d.text(360, 372, "To round instead: `np.round(amounts).astype(int)` gives `[100 150 10]`", size=13)
    return d


@diagram("day-18-*", "## 5. Creating Arrays with Functions")
def creation_functions():
    d = D("creation-functions", 720, 360, "Four creation functions drawn as grids. np.zeros(5) is one row of five 0. values. np.ones((2, 3)) is 2 rows and 3 columns of 1. values. np.full((2, 4), 7) is 2 rows and 4 columns of 7. np.eye(3) is a 3 by 3 identity matrix: 1. on the diagonal and 0. everywhere else.")
    d.title("Describe the shape, get a filled array")
    cw_, ch = 46, 34
    items = (("`np.zeros(5)`", 40, 70, [["0."] * 5], {}),
             ("`np.ones((2, 3))`", 420, 70, [["1."] * 3] * 2, {}),
             ("`np.full((2, 4), 7)`", 40, 214, [["7"] * 4] * 2, {}),
             ("`np.eye(3)`", 420, 194, [["1." if r == c else "0." for c in range(3)] for r in range(3)], {(i, i): "yellow" for i in range(3)}))
    for code, x, y, rows, tones in items:
        d.text(x, y + 6, code, size=15, anchor="start")
        tones = tones or {(r, c): "blue" for r in range(len(rows)) for c in range(len(rows[0]))}
        d.grid(x, y + 24, [[f"`{v}`" for v in row] for row in rows], cw_, ch, size=13, tones=tones)
        n = len(rows)
        shape = f"({len(rows[0])},)" if n == 1 else f"({n}, {len(rows[0])})"
        d.text(x + len(rows[0]) * cw_ + 14, y + 24 + n * ch / 2, f"shape `{shape}`", size=12, anchor="start")
    d.text(360, 338, "A shape with two numbers goes in one tuple: `np.ones((2, 3))`", size=13)
    return d


@diagram("day-18-*", "## 7. Indexing and Slicing 1-D Arrays")
def view_vs_copy():
    d = D("view-vs-copy", 720, 400, "Top: weekend, a slice of week from position 5 onwards, is a view. It refers to the same memory as the last two elements of week, so setting the first element of weekend to 0 also changes week at position 5 from 12000 to 0. Bottom: the same slice followed by .copy() has its own memory for its two elements, so setting its first element to 0 changes only the copy, and week still holds 12000.")
    d.title("A slice is a view: it shares the data")
    week = [4200, 8100, 6500, 10300, 7600, 12000, 3900]
    x0, cw_ = 80, 64
    d.text(20, 70, "`weekend = week[5:]`   then   `weekend[0] = 0`", size=14, anchor="start")
    d.text(x0 - 10, 116, "`week`", size=14, anchor="end")
    for i, v in enumerate(week):
        d.box(x0 + i * cw_, 94, cw_, 44, f"`{0 if i == 5 else v}`", r=0, size=13, tone="yellow" if i == 5 else None)
    d.hbracket(x0 + 5 * cw_ + 2, x0 + 7 * cw_ - 2, 142, "`weekend` shares this memory", size=12)
    d.text(540, 104, "Same memory:", size=13, anchor="start")
    d.text(540, 130, "`week[5]` is now `0`", size=13, anchor="start")
    d.line((20, 196), (700, 196), dashed=True)
    d.text(20, 226, "`weekend = week[5:].copy()`   then   `weekend[0] = 0`", size=14, anchor="start")
    d.text(x0 - 10, 272, "`week`", size=14, anchor="end")
    for i, v in enumerate(week):
        d.box(x0 + i * cw_, 250, cw_, 44, f"`{v}`", r=0, size=13, tone="blue" if i >= 5 else None)
    d.arrow((x0 + 6 * cw_, 298), (x0 + 6 * cw_, 326))
    d.text(x0 + 5 * cw_ - 10, 352, "`weekend`", size=14, anchor="end")
    for i, v in enumerate((0, 3900)):
        d.box(x0 + (5 + i) * cw_, 330, cw_, 44, f"`{v}`", r=0, size=13, tone="yellow" if i == 0 else "blue")
    d.text(540, 262, "Own memory:", size=13, anchor="start")
    d.text(540, 288, "`week` keeps `12000`", size=13, anchor="start")
    return d


@diagram("day-18-*", "## 8. Indexing 2-D Arrays")
def slice_2d():
    d = D("slice-2d", 720, 340, "Two selections from the 4 by 3 marks array. With a colon for the rows and 0 for the column, marks gives all rows of column 0: the Maths column 78, 64, 88 and 55. With the slices 1:3 for the rows and 0:2 for the columns, it gives rows 1 and 2 and columns 0 and 1: the 2 by 2 block 64, 70, 88 and 91. A colon on its own means everything along that axis.")
    d.title("A colon means \"everything along this axis\"")
    marks = [[78, 85, 92], [64, 70, 58], [88, 91, 95], [55, 62, 49]]
    cw_, ch = 60, 40
    panels = (("`marks[:, 0]`", 90, {(r, 0) for r in range(4)}, "All rows, column `0`", "`[78 64 88 55]`"),
              ("`marks[1:3, 0:2]`", 430, {(r, c) for r in (1, 2) for c in (0, 1)}, "Rows `1`-`2`, columns `0`-`1`", "`[[64 70]`\n` [88 91]]`"))
    for code, x, cells, meaning, out in panels:
        d.text(x + 1.5 * cw_, 66, code, size=16)
        for c in range(3):
            d.text(x + c * cw_ + cw_ / 2, 92, f"`{c}`", size=12)
        for r in range(4):
            d.text(x - 16, 106 + r * ch + ch / 2, f"`{r}`", size=12)
        d.grid(x, 106, [[f"`{v}`" for v in row] for row in marks], cw_, ch, size=13, tones={rc: "yellow" for rc in cells})
        d.text(x + 1.5 * cw_, 288, meaning, size=13)
        d.text(x + 3 * cw_ + 16, 186, out, size=13, anchor="start", lh=20)
    d.text(360, 322, "Row numbers on the left, column numbers on top", size=12)
    return d


@diagram("day-18-*", "## 10. Vectorisation versus Loops: Measuring the Speed")
def contiguous_memory():
    d = D("contiguous-memory", 720, 400, "Why NumPy is faster. A list stores references to separate Python objects scattered across memory, and Python checks the type of each one. A NumPy array stores the numbers side by side in one block with one dtype, int64, and loops over them in compiled C. Sample times for the sum of squares of one million numbers: for loop 89.41 ms, list comprehension 70.58 ms, NumPy 2.56 ms.")
    d.title("Why the array is faster: one block, one dtype")
    d.text(180, 66, "List", size=15)
    for i in range(5):
        d.box(40 + i * 56, 84, 56, 34, "`•`", r=0, size=14)
    spots = ((52, 196), (124, 240), (190, 178), (254, 236), (322, 190))
    for i, (cx, cy) in enumerate(spots):
        d.arrow((68 + i * 56, 122), (cx, cy - 22))
        d.circle(cx, cy, 20, f"`{i}`", size=12, tone="blue")
    d.text(180, 292, "Objects scattered in memory,\ntype checked one by one", size=12, lh=18)
    d.line((372, 60), (372, 310), dashed=True)
    d.text(546, 66, "NumPy array", size=15)
    for i in range(5):
        d.box(400 + i * 56, 84, 56, 34, f"`{i}`", r=0, size=14, tone="blue")
    d.text(546, 136, "dtype `int64`, side by side", size=12)
    d.box(426, 176, 240, 54, "Loop runs in compiled C", tone="orange", size=13)
    d.text(546, 292, "One block, type checked once", size=12)
    bars = (("`for` loop", 89.41), ("list comprehension", 70.58), ("NumPy", 2.56))
    d.text(20, 334, "Sample times:", size=12, anchor="start")
    for i, (label, ms) in enumerate(bars):
        y = 326 + i * 22
        d.text(290, y + 8, label, size=12, anchor="end")
        d.box(300, y, max(4, ms * 3.6), 16, r=0, tone="green" if label == "NumPy" else "blue")
        d.text(306 + max(4, ms * 3.6), y + 8, f"`{ms}` ms", size=12, anchor="start")
    return d


@diagram("day-18-*", "## 11. Combined Example: Delivery Time Report")
def parallel_mask():
    d = D("parallel-mask", 720, 330, "Three parallel arrays, order_ids, minutes and distance_km, where each position is one order. The mask valid = minutes > 0 is False only for order 106, whose time is -1. Applying the same mask to all three arrays removes position 5 from each, so the arrays stay aligned and 11 of 12 orders are kept.")
    d.title("One mask keeps parallel arrays aligned")
    ids = list(range(101, 108))
    minutes = [24, 41, 18, 33, 27, -1, 52]
    dist = [3.2, 6.8, 2.1, 4.0, 3.9, 2.5, 7.4]
    valid = [m > 0 for m in minutes]
    x0, cw_, ch = 150, 62, 38
    rows = (("`order_ids`", ids), ("`minutes`", minutes), ("`distance_km`", dist))
    for r, (label, vals) in enumerate(rows):
        y = 70 + r * ch
        d.text(x0 - 12, y + ch / 2, label, size=13, anchor="end")
        for i, v in enumerate(vals):
            d.box(x0 + i * cw_, y, cw_, ch, f"`{v}`", r=0, size=13, tone="red" if i == 5 else None)
        d.text(x0 + 7 * cw_ + 12, y + ch / 2, "`...`", size=13, anchor="start")
    y = 70 + 3 * ch + 26
    d.text(x0 - 12, y + ch / 2, "`valid`", size=13, anchor="end")
    for i, v in enumerate(valid):
        d.box(x0 + i * cw_, y, cw_, ch, f"`{v}`", r=0, size=12, tone="yellow" if not v else None)
    d.text(x0 - 12, y + ch + 18, "`minutes > 0`", size=12, anchor="end")
    d.box(x0 + 5 * cw_ - 4, 64, cw_ + 8, 3 * ch + 12, None, dashed=True)
    d.text(x0 + 5.5 * cw_, 276, "Removed from all three", size=13)
    d.text(360, 310, "Same mask on every array: 11 of 12 orders kept, still lined up", size=13)
    return d


# ------------------------------------------------------------------ Day 19
@diagram("day-19-*", "## 4. Broadcasting")
def broadcast_rules():
    d = D("broadcast-rules", 720, 360, "NumPy compares two shapes from the right, one dimension at a time; each pair must be equal or one of them must be 1. marks / max_marks: (4, 3) and (3,) work, because 3 equals 3 and the missing dimension counts as 1, giving (4, 3). marks / row_totals with shape (4,) fails, because 3 and 4 differ: ValueError. With keepdims=True, row_totals has shape (4, 1): 3 and 1 work, 4 and 4 are equal, giving (4, 3).")
    d.title("Broadcasting compares shapes from the right")
    panels = (("`marks / max_marks`", (None, 3), ("Missing\nmeans 1", "Equal"), "`(4, 3)`", "green"),
              ("`marks / row_totals`", (None, 4), ("", "3 vs 4"), "`ValueError`", "red"),
              ("with `keepdims=True`", (4, 1), ("Equal", "One is 1"), "`(4, 3)`", "green"))
    for p, (head, b, notes, res, tone) in enumerate(panels):
        px = 20 + p * 236
        d.text(px + 108, 66, head, size=13)
        d.text(px + 30, 108, "A", size=13)
        d.text(px + 30, 156, "B", size=13)
        for c, (av, bv) in enumerate(zip((4, 3), b)):
            x = px + 56 + c * 70
            d.box(x, 86, 62, 44, f"`{av}`", r=0, size=15, tone="blue")
            if bv is None:
                d.box(x, 134, 62, 44, "`1`", r=0, size=13, dashed=True)
            else:
                bad = tone == "red" and c == 1
                d.box(x, 134, 62, 44, f"`{bv}`", r=0, size=15, tone="yellow" if bad else "blue")
            if notes[c]:
                d.text(x + 31, 202, notes[c], size=11, lh=15)
        d.arrow((px + 122, 222), (px + 122, 246))
        d.box(px + 46, 250, 152, 44, res, tone=tone, size=14)
    d.text(360, 330, "Each pair must be equal, or one of them must be `1`", size=14)
    return d


@diagram("day-19-*", "## 6. Random Numbers with a Generator")
def train_test_split():
    d = D("train-test-split", 720, 330, "Splitting 10 rows into training and test sets. The row numbers 0 to 9 are shuffled by rng.permutation(10) into the order 4, 6, 2, 7, 3, 5, 9, 0, 8, 1. The first eight become train_idx: 4, 6, 2, 7, 3, 5, 9, 0. The last two become test_idx: 8 and 1, rows the model never sees while training.")
    d.title("Shuffle the row numbers, then cut")
    x0, cw_ = 110, 56
    d.text(x0 - 14, 92, "Rows", size=14, anchor="end")
    for i in range(10):
        d.box(x0 + i * cw_, 70, cw_, 44, f"`{i}`", r=0, size=14, tone="gray")
    d.arrow((x0 + 5 * cw_, 120), (x0 + 5 * cw_, 156))
    d.text(x0 + 5 * cw_ + 14, 138, "`rng.permutation(10)`", size=13, anchor="start")
    order = [4, 6, 2, 7, 3, 5, 9, 0, 8, 1]
    d.text(x0 - 14, 182, "`order`", size=14, anchor="end")
    for i, v in enumerate(order):
        d.box(x0 + i * cw_, 160, cw_, 44, f"`{v}`", r=0, size=14, tone="green" if i < 8 else "orange")
    d.hbracket(x0 + 2, x0 + 8 * cw_ - 2, 210, "`train_idx = order[:8]`", size=13)
    d.hbracket(x0 + 8 * cw_ + 2, x0 + 10 * cw_ - 2, 210, "`order[8:]`", size=13)
    d.text(x0 + 4 * cw_, 270, "8 rows to learn from", size=13)
    d.text(x0 + 9 * cw_, 260, "`test_idx`", size=13)
    d.text(x0 + 9 * cw_, 282, "never seen", size=12)
    d.text(360, 312, "`data[train_idx]` and `data[test_idx]` give the two sets", size=13)
    return d


@diagram("day-19-*", "## 7. Matrix Multiplication with `@`")
def matmul_shape():
    d = D("matmul-shape", 720, 344, "The shape rule for matrix multiplication, shown with a neural network layer. X has shape (2, 3) and W has shape (3, 2). The inner sizes, 3 and 3, must be equal and disappear, so X @ W has shape (2, 2). Each result cell is the dot product of one row of X with one column of W: row 0 of X with column 0 of W gives the top-left cell.")
    d.title("`(m, n) @ (n, p)` gives `(m, p)`")
    c = 46
    d.text(40 + 1.5 * c, 70, "`X`", size=16)
    d.grid(40, 88, [[""] * 3] * 2, c, c, tones={(0, j): "yellow" for j in range(3)} | {(1, j): "blue" for j in range(3)})
    d.text(40 + 1.5 * c, 250, "`(2, 3)`", size=15)
    d.text(220, 134, "`@`", size=24)
    d.text(260 + c, 70, "`W`", size=16)
    d.grid(260, 88, [[""] * 2] * 3, c, c, tones={(i, 0): "yellow" for i in range(3)} | {(i, 1): "blue" for i in range(3)})
    d.text(260 + c, 250, "`(3, 2)`", size=15)
    d.text(400, 134, "=", size=24)
    d.text(440 + c, 70, "`X @ W`", size=16)
    d.grid(440, 88, [[""] * 2] * 2, c, c, tones={(0, 0): "yellow", (0, 1): "green", (1, 0): "green", (1, 1): "green"})
    d.text(440 + c, 250, "`(2, 2)`", size=15)
    d.text(560, 110, "Row `0` of `X`", size=12, anchor="start")
    d.text(560, 130, "times column `0`", size=12, anchor="start")
    d.text(560, 150, "of `W`: one cell", size=12, anchor="start")
    k = cw(15) * 1.03
    ax = 40 + 1.5 * c - 3 * k + 4.5 * k
    bx = 260 + c - 3 * k + 1.5 * k
    d.line((ax, 264), (ax, 276), (bx, 276), (bx, 264))
    d.text((ax + bx) / 2, 292, "Inner sizes must match", size=12)
    d.text(360, 322, "`(2, 3) @ (3, 2)` works.   `(3, 2) @ (3, 3)` fails: `2` and `3` differ.", size=13)
    return d


@diagram("day-19-*", "## 8. Simple Statistics")
def mean_vs_median():
    d = D("mean-vs-median", 720, 300, "Salaries in lakh on a number line: 4.5, 5.0, 5.2, 6.0, 6.5, 7.0 and one outlier, the founder's 85.0. The median, 6.0, sits in the middle of the cluster and represents a typical salary. The mean, 17.03, is pulled far to the right by the outlier and is higher than every salary except the founder's.")
    d.title("One outlier drags the mean, not the median")
    x0, k, y = 60, 20, 170

    def X(v):
        return x0 + v * k if v <= 20 else 500 + (v - 80) * 14
    d.line((x0, y), (460, y))
    d.line((500, y), (650, y))
    d.text(480, y, "//", size=14)
    for t in (0, 5, 10, 15, 20, 80, 85, 90):
        d.line((X(t), y - 5), (X(t), y + 5))
        d.text(X(t), y + 20, f"`{t}`", size=11)
    d.text(660, y + 20, "lakh", size=11, anchor="start")
    for v, dy in ((4.5, 0), (5.0, 0), (5.2, -14), (6.0, 0), (6.5, -14), (7.0, 0)):
        d.circle(X(v), y - 14 + dy, 6, tone="blue")
    d.circle(X(85.0), y - 14, 6, tone="yellow")
    d.text(X(85.0), y - 44, "Founder `85.0`", size=13)
    d.arrow((X(6.0), 250), (X(6.0), y + 34))
    d.box(X(6.0) - 70, 254, 140, 34, "Median `6.0`", tone="green", size=13)
    d.arrow((X(17.03), 92), (X(17.03), y - 12))
    d.box(X(17.03) - 80, 56, 160, 34, "Mean `17.03`", tone="yellow", size=13)
    d.text(X(17.03) + 92, 74, "above 6 of the 7 salaries", size=12, anchor="start")
    d.text(X(6.0) + 82, 271, "a typical salary", size=12, anchor="start")
    return d


@diagram("day-19-*", "## 9. An Image as an Array")
def uint8_overflow():
    d = D("uint8-overflow", 720, 360, "Integer overflow in binary. A uint8 value has 8 bits, worth 128 down to 1. 204 (11001100) plus 100 (01100100) is 304, which needs a ninth bit worth 256: 1 00110000. uint8 keeps only the lowest 8 bits, so the 256 bit is dropped and 00110000, which is 48, is stored. NumPy raises no error. The fix, on the right: convert to int16, where 304 fits, add 100, then np.clip to the range 0 to 255, which gives 255.")
    d.title("`uint8` keeps only the lowest 8 bits")
    weights = (256, 128, 64, 32, 16, 8, 4, 2, 1)
    x0, cw_, ch_ = 140, 34, 34
    for j, w in enumerate(weights):
        d.text(x0 + j * cw_ + cw_ / 2, 74, f"`{w}`", size=10)
    rows = (("`204`", 86, "0110011 00", "blue"), ("`+ 100`", 126, "0011001 00", "blue"),
            ("`= 304`", 182, "1001100 00", None), ("stored `48`", 238, "0001100 00", "green"))
    for label, y, bits, tone in rows:
        bits = bits.replace(" ", "")
        d.text(x0 - 12, y + ch_ / 2, label, size=13, anchor="end")
        for j, b in enumerate(bits):
            x = x0 + j * cw_
            if j == 0 and label != "`= 304`":
                d.box(x, y, cw_, ch_, None, r=0, dashed=True)
            elif j == 0:
                d.box(x, y, cw_, ch_, f"`{b}`", r=0, size=13, tone="red")
            else:
                d.box(x, y, cw_, ch_, f"`{b}`", r=0, size=13, tone=tone)
    d.line((x0 - 70, 170), (x0 + 9 * cw_, 170))
    d.arrow((x0 + cw_ / 2, 282), (x0 + cw_ / 2, 300))
    d.text(x0 + cw_ / 2 - 6, 314, "The `256` bit does not fit and is dropped", size=12, anchor="start")
    d.text(x0 + cw_ / 2 - 6, 334, "`304 - 256 = 48`, and NumPy raises no error", size=12, anchor="start")
    d.text(590, 74, "The fix: widen, then clip", size=13)
    d.box(470, 92, 240, 56, "`gray.astype(np.int16) + 100`\n`304` fits in `int16`", tone="blue", size=12)
    d.arrow((590, 152), (590, 176))
    d.box(470, 180, 240, 44, "`np.clip(..., 0, 255)`", tone="orange", size=12)
    d.arrow((590, 228), (590, 252))
    d.box(530, 256, 120, 40, "`255`", tone="green", size=14)
    d.text(590, 316, "then `.astype(np.uint8)`", size=12)
    return d


@diagram("day-19-*", "## 9. An Image as an Array")
def image_pixels():
    d = D("image-pixels", 720, 360, "Left: the 5 by 5 grayscale array plus, shape (5, 5), with one number per pixel: 255 is white and 0 is black, forming a white plus sign. Right: a colour image of shape (120, 160, 3) has three channels, red, green and blue, so each pixel is three numbers; the sun pixel at row 35, column 120 is 255, 210 and 40.")
    d.title("An image is an array of pixel values")
    plus = [[255 if r == 2 or c == 2 else 0 for c in range(5)] for r in range(5)]
    x0, y0, s = 40, 76, 48
    for r in range(5):
        for c in range(5):
            v = plus[r][c]
            d.box(x0 + c * s, y0 + r * s, s, s, f"`{v}`", r=0, size=12, tone=None if v else "gray")
    d.text(x0 + 2.5 * s, 340, "Grayscale `(5, 5)`: one number per pixel", size=12)
    d.text(x0 + 5 * s + 10, y0 + 2.5 * s, "white", size=11, anchor="start")
    d.text(x0 + 5 * s + 10, y0 + 0.5 * s, "black", size=11, anchor="start")
    for i, (ch, tone) in enumerate((("B", "blue"), ("G", "green"), ("R", "red"))):
        off = (2 - i) * 18
        d.box(380 + off, 126 - off, 170, 130, tone=tone)
        d.text(380 + off + 12, 126 - off + 10, ch, size=12, anchor="start")
    d.text(483, 290, "Colour `(120, 160, 3)`", size=13)
    d.text(483, 312, "rows, columns, channels", size=12)
    d.box(500, 160, 14, 14, r=0, tone="yellow")
    d.arrow((518, 167), (600, 167))
    d.text(606, 146, "`image[35, 120]`", size=12, anchor="start")
    d.text(606, 170, "R `255`", size=12, anchor="start")
    d.text(606, 190, "G `210`", size=12, anchor="start")
    d.text(606, 210, "B `40`", size=12, anchor="start")
    return d


# ------------------------------------------------------------------ Day 20
@diagram("day-20-*", "## 1. Why pandas")
def why_dataframe():
    d = D("why-dataframe", 720, 340, "The same two orders held three ways. A list of dicts from the csv module stores every value as a string, such as \"2\" and \"340\", and every calculation needs a loop. A NumPy array holds 100001, 2, 340 and 100002, 3, 547 with one dtype and no column names. A pandas DataFrame has named columns city, items and order_value, each with its own dtype: str, int64 and int64.")
    d.title("Why a DataFrame: names and a dtype per column")
    heads = ("List of dicts (`csv`)", "NumPy array", "pandas DataFrame")
    for i, h in enumerate(heads):
        d.text(20 + i * 236 + 108, 68, h, size=14)
    d.box(20, 86, 216, 140, tone="gray")
    for j, line in enumerate(('{"city": "bengaluru",', ' "items": "2",', ' "order_value": "340"}', "{...}")):
        d.text(32, 108 + j * 26, f"`{line}`", size=11, anchor="start")
    d.text(128, 254, "Every value is text,\nevery sum needs a loop", size=12, lh=17)
    d.grid(266, 120, [["`100001`", "`2`", "`340`"], ["`100002`", "`3`", "`547`"]], 60, 40, size=12, tones={(r, c): "gray" for r in range(2) for c in range(3)})
    d.text(356, 254, "No column names,\none dtype for all", size=12, lh=17)
    d.grid(470, 96, [["`city`", "`items`", "`order_value`"]], 78, 32, size=11, tones={(0, c): "purple" for c in range(3)})
    d.grid(470, 128, [["`bengaluru`", "`2`", "`340`"], ["`Delhi`", "`3`", "`547`"]], 78, 34, size=11, tones={(r, c): "green" for r in range(2) for c in range(3)})
    for c, dt in enumerate(("str", "int64", "int64")):
        d.text(470 + c * 78 + 39, 212, f"`{dt}`", size=11)
    d.text(587, 254, "Named columns,\neach with its own dtype", size=12, lh=17)
    d.text(360, 314, "pandas keeps NumPy's speed and adds the labels", size=13)
    return d


@diagram("day-20-*", "## 5. Loading a CSV File")
def path_parents():
    d = D("path-parents", 720, 360, "How Path(__file__).resolve().parents climbs from the script to the data. explore_orders.py is __file__. Parent 0 is my-code, parent 1 is day-20-pandas-part-1, parent 2 is week-3-professional-practices-data and parent 3 is Learning-Python, the repository root. From there, / \"datasets\" / \"food_orders.csv\" goes down to the data file.")
    d.title("Climb up with `parents`, then go down to the data")
    rows = (("Learning-Python/", 0, "`parents[3]`", "yellow"),
            ("datasets/", 1, None, "green"),
            ("food_orders.csv", 2, None, "green"),
            ("week-3-professional-practices-data/", 1, "`parents[2]`", None),
            ("day-20-pandas-part-1/", 2, "`parents[1]`", None),
            ("my-code/", 3, "`parents[0]`", None),
            ("explore_orders.py", 4, "`__file__`", "blue"))
    for i, (name, lvl, tag, tone) in enumerate(rows):
        y = 62 + i * 38
        x = 30 + lvl * 28
        w = len(name) * cw(13) * 1.03 + 20
        d.box(x, y, w, 30, f"`{name}`", size=13, tone=tone)
        if tag:
            d.line((x + w + 6, y + 15), (520, y + 15), dashed=True)
            d.text(530, y + 15, tag, size=13, anchor="start")
    ys = [62 + i * 38 + 15 for i in (6, 5, 4, 3, 0)]
    for a, b in zip(ys, ys[1:]):
        d.arrow((640, a - 4), (640, b + 6))
    d.text(660, 200, "Up", size=12, anchor="start")
    d.text(360, 340, '`Path(__file__).resolve().parents[3] / "datasets" / "food_orders.csv"`', size=12)
    return d


@diagram("day-20-*", "## 6. First Look: `head`, `tail`, `info` and `describe`")
def first_look():
    d = D("first-look", 720, 374, "Four methods for inspecting a new DataFrame. head() shows the first 5 rows and tail() the last rows. info() lists every column with its non-null count and dtype, for example rating 441 non-null float64. describe() gives summary statistics for numeric columns, for example order_value has mean 385.65 and median 320.50.")
    d.title("Inspect a new DataFrame before analysing it")
    x0, cw_, ch = 120, 36, 22
    for r in range(11):
        y = 70 + r * ch + (22 if r > 5 else 0)
        for c in range(6):
            tone = "blue" if r < 5 else ("green" if r > 7 else None)
            d.box(x0 + c * cw_, y, cw_, ch, r=0, tone=tone)
    d.text(x0 + 3 * cw_, 70 + 6 * ch + 11, "`...`", size=13)
    d.bracket(x0, 70, 70 + 5 * ch, side="left")
    d.text(x0 - 22, 70 + 2.5 * ch, "`head()`", size=13, anchor="end")
    y_t = 70 + 8 * ch + 22
    d.bracket(x0, y_t, y_t + 3 * ch, side="left")
    d.text(x0 - 22, y_t + 1.5 * ch, "`tail(3)`", size=13, anchor="end")
    d.text(x0 + 3 * cw_, 354, "`orders`: 500 rows", size=12)
    d.arrow((x0 + 6 * cw_ + 12, 110), (400, 110))
    d.box(406, 66, 294, 110, tone="purple")
    d.text(420, 86, "`info()`: one line per column", size=13, anchor="start")
    d.text(420, 118, "`rating   441 non-null  float64`", size=12, anchor="start")
    d.text(420, 146, "Missing values, dtypes", size=12, anchor="start")
    d.arrow((x0 + 6 * cw_ + 12, 250), (400, 250))
    d.box(406, 196, 294, 110, tone="purple")
    d.text(420, 216, "`describe()`: summary numbers", size=13, anchor="start")
    d.text(420, 248, "`order_value  mean 385.65`", size=12, anchor="start")
    d.text(420, 274, "`             50%  320.50`", size=12, anchor="start")
    return d


@diagram("day-20-*", "## 9. Filtering Rows with Conditions")
def and_or_not():
    d = D("and-or-not", 720, 340, "Combining two row conditions, A: cuisine equals Biryani, and B: rating is 3 or less, drawn as two overlapping circles. (A) & (B) keeps only rows in both: the 13 low-rated Biryani orders. (A) | (B) keeps rows in either. ~(A) keeps every row that is not in A. Each condition needs its own parentheses.")
    d.title("`&` both, `|` either, `~` not")
    r, gap, cy = 56, 60, 150
    for p, (op, caption) in enumerate((("`(A) & (B)`", "Both: 13 rows"), ("`(A) | (B)`", "Either"), ("`~(A)`", "Not A"))):
        cx = 20 + p * 236 + 108
        ax, bx = cx - gap / 2, cx + gap / 2
        if p == 2:
            d.box(cx - 104, cy - 74, 208, 148, r=4, tone="yellow")
            d.circle(ax, cy, r)
        elif p == 1:
            d.circle(ax, cy, r, tone="yellow")
            d.circle(bx, cy, r, tone="yellow")
        else:
            d.circle(ax, cy, r)
            d.circle(bx, cy, r)
        if p != 2:
            h = (r * r - (gap / 2) ** 2) ** 0.5
            lens = f"M{cx},{cy - h:.1f} A{r},{r} 0 0 1 {cx},{cy + h:.1f} A{r},{r} 0 0 1 {cx},{cy - h:.1f} Z"
            d.path(lens, tone="yellow", paper=False)
            d.shapes.append(f'<circle cx="{ax}" cy="{cy}" r="{r}" class="dg-s"/><circle cx="{bx}" cy="{cy}" r="{r}" class="dg-s"/>')
        if p != 2:
            d.text(ax - 22, cy, "A", size=15)
            d.text(bx + 22, cy, "B", size=15)
        else:
            d.text(ax, cy, "A", size=15)
        d.text(cx, 252, op, size=15)
        d.text(cx, 278, caption, size=13)
    d.text(360, 312, 'A: `orders["cuisine"] == "Biryani"`    B: `orders["rating"] <= 3`', size=12)
    return d


@diagram("day-20-*", "## 9. Filtering Rows with Conditions")
def filter_rows():
    d = D("filter-rows", 720, 360, "Boolean indexing. The condition order_value > 1000 gives one True or False per row: False for rows 0, 1 and 2 with values 340, 547 and 273, True for row 67 with 1166 and row 74 with 1656. Putting the condition inside orders and its brackets keeps only the True rows, 11 in total, and keeps their original index labels 67 and 74 so you can see where each row came from.")
    d.title("A True/False column picks the rows")
    rows = (("0", "340", False), ("1", "547", False), ("2", "273", False), ("...", "...", None), ("67", "1166", True), ("...", "...", None), ("74", "1656", True), ("...", "...", None))
    x0, y0, ch = 40, 96, 30
    d.text(x0 + 30, 80, "index", size=12)
    d.text(x0 + 120, 80, "`order_value`", size=12)
    d.text(x0 + 250, 80, "`> 1000`", size=12)
    for i, (idx, val, m) in enumerate(rows):
        y = y0 + i * ch
        d.box(x0, y, 60, ch, f"`{idx}`", r=0, size=12, tone="gray")
        d.box(x0 + 60, y, 120, ch, f"`{val}`", r=0, size=12, tone="blue" if m else None)
        d.box(x0 + 200, y, 100, ch, "`...`" if m is None else f"`{m}`", r=0, size=12, tone="yellow" if m else None)
    d.arrow((x0 + 310, 236), (450, 236))
    d.text(395, 216, "keep True", size=12)
    d.text(560, 176, "`orders[orders[\"order_value\"] > 1000]`", size=11)
    for i, (idx, val) in enumerate((("67", "1166"), ("74", "1656"), ("...", "..."))):
        y = 206 + i * ch
        d.box(470, y, 60, ch, f"`{idx}`", r=0, size=12, tone="gray")
        d.box(530, y, 120, ch, f"`{val}`", r=0, size=12, tone="blue" if idx != "..." else None)
    d.text(560, 314, "11 rows, original labels kept", size=12)
    return d


@diagram("day-20-*", "## 10. Sorting")
def sort_rows():
    d = D("sort-rows", 720, 330, "sort_values(\"order_value\", ascending=False) on the first five orders. Before: labels 0 to 4 with Chinese 340, North Indian 547, Desserts 273, Desserts 417 and Fast Food 420. After: the whole rows move into the order 547, 420, 417, 340, 273, and each keeps its index label, so the labels now read 1, 4, 3, 0, 2. sort_index() puts them back.")
    d.title("Sorting moves whole rows, labels and all")
    before = (("0", "Chinese", "340"), ("1", "North Indian", "547"), ("2", "Desserts", "273"), ("3", "Desserts", "417"), ("4", "Fast Food", "420"))
    after = sorted(before, key=lambda t: -int(t[2]))
    widths = (44, 130, 66)
    for p, (rows, x, head) in enumerate(((before, 20, "First 5 orders"), (after, 440, "Sorted"))):
        d.text(x + 120, 70, head, size=14)
        for i, row in enumerate(rows):
            y = 90 + i * 36
            xx = x
            for c, v in enumerate(row):
                tone = "yellow" if c == 0 else ("green" if p == 1 and c == 2 else None)
                d.box(xx, y, widths[c], 36, f"`{v}`", r=0, size=12, tone=tone)
                xx += widths[c]
    d.arrow((272, 180), (432, 180))
    d.text(352, 122, '`sort_values(`', size=12)
    d.text(352, 144, '`"order_value",`', size=11)
    d.text(352, 164, "`ascending=False)`", size=11)
    d.text(360, 300, "Each row keeps its label. `sort_index()` puts them back.", size=13)
    return d


@diagram("day-20-*", "## 11. Creating, Renaming and Dropping Columns")
def chained_vs_loc():
    d = D("chained-vs-loc", 720, 360, "Top, the wrong way: selecting the Pizza rows of orders and then setting their amount to 0 in a second indexing step first makes a filtered copy, then changes that copy, which is thrown away; the original orders is unchanged and pandas warns with ChainedAssignmentError. Bottom, the right way: orders.loc with the rows and the column in one step, assigned a value, changes the original orders.")
    d.title("Change the original with one `loc` step")
    d.text(20, 70, 'Wrong:  `orders[orders["cuisine"] == "Pizza"]["amount"] = 0`', size=13, anchor="start")
    d.box(20, 92, 150, 70, "`orders`", tone="blue", size=14)
    d.arrow((174, 127), (216, 127))
    d.text(195, 110, "1", size=12)
    d.box(220, 92, 170, 70, "Filtered\ncopy", size=13, dashed=True)
    d.arrow((394, 127), (436, 127))
    d.text(415, 110, "2", size=12)
    d.box(440, 92, 260, 70, "`amount = 0` in the copy,\nthen thrown away", tone="red", size=12)
    d.text(95, 184, "Unchanged", size=12)
    d.text(570, 184, "`ChainedAssignmentError`", size=12)
    d.line((20, 210), (700, 210), dashed=True)
    d.text(20, 238, "Right:  `orders.loc[rows, column] = value`", size=13, anchor="start")
    d.box(20, 262, 150, 70, "`orders`", tone="blue", size=14)
    d.arrow((174, 297), (216, 297))
    d.box(220, 262, 480, 70, "One step: the matching cells\nin `orders` itself change", tone="green", size=13)
    return d


# ------------------------------------------------------------------ Day 21
@diagram("day-21-*", "## 2. Finding Missing Values")
def isna_sum():
    d = D("isna-sum", 720, 340, "Four rows of orders, labels 0, 497, 498 and 499, with the columns delivery_minutes, rating and payment_method. rating is NaN in rows 497 and 498. isna() gives a grid of the same shape that is True exactly where a value is missing. .sum() counts the True values in each column: 0, 2 and 0 for these rows. On all 500 rows the counts are 9, 59 and 7.")
    d.title("`isna()` marks the gaps, `.sum()` counts them")
    cols = ("delivery_minutes", "rating", "payment_method")
    rows = (("0", "41.0", "5.0", "Cash"), ("497", "42.0", "NaN", "UPI"), ("498", "39.0", "NaN", "UPI"), ("499", "39.0", "3.0", "Card"))
    x0, iw, cw_, ch, y0 = 20, 44, 100, 30, 92
    for c, name in enumerate(cols):
        d.box(x0 + iw + c * cw_, y0 - ch, cw_, ch, f"`{name}`", r=0, size=11, tone="purple")
        d.box(420 + c * 94, y0 - ch, 94, ch, f"`{name}`", r=0, size=10, tone="purple")
    for r, (idx, *vals) in enumerate(rows):
        y = y0 + r * ch
        d.box(x0, y, iw, ch, f"`{idx}`", r=0, size=11)
        for c, v in enumerate(vals):
            miss = v == "NaN"
            d.box(x0 + iw + c * cw_, y, cw_, ch, f"`{v}`", r=0, size=12, tone="yellow" if miss else None)
            d.box(420 + c * 94, y, 94, ch, f"`{miss}`", r=0, size=12, tone="yellow" if miss else None)
    d.arrow((x0 + iw + 3 * cw_ + 8, 152), (412, 152))
    d.text(388, 136, "`isna()`", size=13)
    yb = y0 + 4 * ch
    for c, n in enumerate((0, 2, 0)):
        d.arrow((420 + c * 94 + 47, yb + 6), (420 + c * 94 + 47, yb + 34))
        d.box(420 + c * 94, yb + 38, 94, 36, f"`{n}`", r=0, size=14, tone="green")
    d.text(400, yb + 56, "`.sum()`", size=13, anchor="end")
    d.text(360, 316, "On all 500 rows:  `9`,  `59`  and  `7`  missing", size=13)
    return d


@diagram("day-21-*", "## 4. Removing Duplicate Rows")
def drop_duplicates():
    d = D("drop-duplicates", 720, 330, "Rows 108 and 109 are identical: order 100109, 2026-01-23, Biryani, 258. Rows 149 and 150 are identical too: order 100149, 2026-02-01, Desserts, 373. duplicated() is False for the first copy and True for each later copy. drop_duplicates() keeps the first copy, rows 108 and 149, so 500 rows become 496.")
    d.title("`duplicated()` flags the extra copies")
    heads = ("", "order_id", "order_date", "cuisine", "value")
    widths = (44, 80, 106, 84, 60)
    rows = (("108", "100109", "2026-01-23", "Biryani", "258"), ("109", "100109", "2026-01-23", "Biryani", "258"),
            ("149", "100149", "2026-02-01", "Desserts", "373"), ("150", "100149", "2026-02-01", "Desserts", "373"))
    x0, y0, ch = 20, 96, 36
    x = x0
    for c, h in enumerate(heads):
        if h:
            d.text(x + widths[c] / 2, y0 - 14, f"`{h}`", size=11)
        x += widths[c]
    d.text(x + 40, y0 - 14, "`duplicated()`", size=11)
    for r, row in enumerate(rows):
        y = y0 + r * ch + (10 if r >= 2 else 0)
        x = x0
        dup = r % 2 == 1
        for c, v in enumerate(row):
            d.box(x, y, widths[c], ch, f"`{v}`", r=0, size=12, tone="red" if dup else None)
            x += widths[c]
        d.box(x + 4, y, 76, ch, f"`{dup}`", r=0, size=12, tone="yellow" if dup else None)
    d.arrow((510, 170), (546, 170))
    d.text(632, 88, "`drop_duplicates()`", size=12)
    for r, (idx, oid) in enumerate((("108", "100109"), ("149", "100149"))):
        y = 116 + r * 46
        d.box(556, y, 44, ch, f"`{idx}`", r=0, size=12, tone="green")
        d.box(600, y, 80, ch, f"`{oid}`", r=0, size=12, tone="green")
        d.text(690, y + ch / 2, "`...`", size=12, anchor="start")
    d.text(632, 240, "First copy kept", size=12)
    d.text(360, 296, "500 rows become 496.  Check:  `orders[\"order_id\"].is_unique` is `True`", size=13)
    return d


@diagram("day-21-*", "## 6. Converting Data Types")
def datetime_parts():
    d = D("datetime-parts", 720, 336, "The text \"2026-01-03\" has dtype str. pd.to_datetime() turns it into a real date, dtype datetime64, shown as 2026-01-03 00:00:00. The .dt accessor then reads its parts: .dt.month gives 1, .dt.day_name() gives Saturday, and .dt.day_of_week gives 5, so day_of_week >= 5 marks it as a weekend: True.")
    d.title("Text becomes a date, `.dt` reads its parts")
    d.box(20, 120, 124, 60, '`"2026-01-03"`', tone="gray", size=13)
    d.text(82, 200, "dtype `str`", size=12)
    d.arrow((148, 150), (264, 150))
    d.text(206, 134, "`pd.to_datetime()`", size=11)
    d.box(268, 120, 136, 60, "`2026-01-03`\n`00:00:00`", tone="purple", size=13)
    d.text(336, 200, "dtype `datetime64`", size=12)
    parts = (("`.dt.month`", "`1`"), ("`.dt.day_name()`", "`Saturday`"), ("`.dt.day_of_week`", "`5`  so  `>= 5`  is  `True`"))
    for i, (code, out) in enumerate(parts):
        y = 76 + i * 74
        d.arrow((404, 150), (440, y + 18))
        d.text(446, y + 18, code, size=13, anchor="start")
        d.box(446, y + 32, 254, 30, out, tone="green", size=12)
    d.text(360, 318, "Monday is `0` and Sunday is `6`, so `5` is Saturday", size=13)
    return d


@diagram("day-21-*", "## 9. Combining Tables with `merge()`")
def join_types():
    d = D("join-types", 720, 400, "Inner join versus left join. orders has restaurant_id values R020, R030, R041 and R042. details lists R020 Coastal Kitchen and R030 Urban Handi but not R041 or R042. how=\"inner\" keeps only matching keys, so the orders for R041 and R042 disappear without a warning: 472 of 496 rows. how=\"left\" keeps every order and fills NaN where no restaurant matches: all 496 rows, 24 without a name.")
    d.title("`how=\"inner\"` drops rows, `how=\"left\"` keeps them")
    d.text(90, 66, "`orders`", size=14)
    d.text(90, 88, "`restaurant_id`", size=11)
    for i, rid in enumerate(("R020", "R030", "R041", "R042")):
        d.box(30, 100 + i * 30, 120, 30, f"`{rid}`", r=0, size=12, tone="yellow" if i >= 2 else "blue")
    d.text(370, 66, "`details`", size=14)
    for i, (rid, name) in enumerate((("R020", "Coastal Kitchen"), ("R030", "Urban Handi"))):
        d.box(250, 100 + i * 30, 70, 30, f"`{rid}`", r=0, size=12, tone="blue")
        d.box(320, 100 + i * 30, 170, 30, f"`{name}`", r=0, size=12)
    d.text(370, 186, "No `R041`, no `R042`", size=12)
    d.text(600, 110, "`pd.merge(orders,`", size=12)
    d.text(600, 132, "`details,`", size=12)
    d.text(600, 154, '`on="restaurant_id")`', size=12)
    d.line((20, 228), (700, 228), dashed=True)
    for p, (head, rows, note) in enumerate((('`how="inner"`', (("R020", "Coastal Kitchen"), ("R030", "Urban Handi")), "472 rows: 24 lost, no warning"),
                                            ('`how="left"`', (("R020", "Coastal Kitchen"), ("R030", "Urban Handi"), ("R041", "NaN"), ("R042", "NaN")), "All 496 rows, 24 with `NaN`"))):
        x = 30 + p * 350
        d.text(x + 150, 250, head, size=14)
        for i, (rid, name) in enumerate(rows):
            y = 266 + i * 26
            miss = name == "NaN"
            d.box(x, y, 80, 26, f"`{rid}`", r=0, size=12, tone="yellow" if miss else "green")
            d.box(x + 80, y, 180, 26, f"`{name}`", r=0, size=12, tone="yellow" if miss else "green")
        d.text(x + 150, 384 if p else 334, note, size=12)
    return d


@diagram("day-21-*", "## 10. Custom Logic with `apply()`")
def apply_each():
    d = D("apply-each", 720, 330, "Calling apply(rating_label) on the rating column runs the function once for every value. 5.0 becomes Positive, a missing value becomes Not rated, 3.0 becomes Neutral and 2.0 becomes Negative. The results form the new column sentiment.")
    d.title("`apply()` calls your function once per value")
    ins = ("5.0", "NaN", "3.0", "2.0")
    outs = ("Positive", "Not rated", "Neutral", "Negative")
    d.text(100, 72, '`orders["rating"]`', size=13)
    d.text(620, 72, '`orders["sentiment"]`', size=13)
    for i, (a, b) in enumerate(zip(ins, outs)):
        y = 90 + i * 50
        d.box(40, y, 120, 40, f"`{a}`", r=0, size=14, tone="blue")
        d.arrow((164, y + 20), (276, 186))
        d.arrow((444, 186), (556, y + 20))
        d.box(560, y, 120, 40, f'`"{b}"`', r=0, size=12, tone="green")
    d.box(280, 150, 160, 72, "`rating_label()`", tone="orange", size=14)
    d.text(360, 252, "Missing first, then `>= 4`, then `== 3`", size=11)
    d.text(360, 306, "Prefer vectorised column operations when they can do the job", size=13)
    return d


@diagram("day-21-*", "## 12. Saving Results with `to_csv()`")
def csv_index():
    d = D("csv-index", 720, 360, "Top: orders.to_csv(path) also writes the index, so the file starts with an empty header cell and the numbers 0, 1 and so on, and reading it back adds an extra column called Unnamed: 0. Bottom: orders.to_csv(path, index=False) writes only the real columns, and reading it back gives the same columns as before.")
    d.title("Leave out a meaningless index with `index=False`")
    for p, (code, lines, back, tone) in enumerate((("`orders.to_csv(path)`", (",order_id,order_date,...", "0,100001,2026-01-01,...", "1,100002,2026-01-01,..."), "Extra column `Unnamed: 0`", "red"),
                                                  ("`orders.to_csv(path, index=False)`", ("order_id,order_date,...", "100001,2026-01-01,...", "100002,2026-01-01,..."), "Same columns as before", "green"))):
        y = 66 + p * 140
        d.text(20, y, code, size=13, anchor="start")
        d.box(20, y + 16, 280, 92, tone="gray")
        for j, line in enumerate(lines):
            d.text(32, y + 38 + j * 26, f"`{line}`", size=12, anchor="start")
        if p == 0:
            d.box(29, y + 24, 12, 76, r=0, tone="yellow")
        d.arrow((304, y + 62), (392, y + 62))
        d.text(348, y + 46, "`read_csv`", size=11)
        d.box(398, y + 34, 300, 56, back, tone=tone, size=13)
    d.text(360, 340, "Keep the index when it holds names, such as the cities in `city_summary`", size=12)
    return d
