"""Extra lesson diagrams, Days 8-17."""
from site_builder.diagrams import D, diagram


def cw(size):
    """Width of one monospace character drawn by D.text at this size."""
    return 0.6 * (size - 1.5)


@diagram("day-08-*", "## 3. Parameters and Arguments")
def params_args():
    d = D("params-args", 720, 330, 'The parameter name sits in the def line of greet, the argument "Riya" sits in the call, and Python copies the argument into the parameter as if name = "Riya" ran first.')
    d.title("Parameter and argument")
    s, c = 16, cw(16)
    x0 = 150
    d.box(120, 100, 260, 50)
    d.text(x0, 125, "`def greet(name):`", size=s, anchor="start")
    name_mid = x0 + 12 * c
    d.text(name_mid, 66, "Parameter", size=14)
    d.arrow((name_mid, 78), (name_mid, 106))
    d.text(420, 125, "A name in the\n`def` line", size=14, anchor="start")
    # call: '"Riya"' sits at characters 6-11; line it up under name
    x1 = name_mid - 9 * c
    d.box(120, 230, 260, 50, fill=True)
    d.text(x1, 255, '`greet("Riya")`', size=s, anchor="start")
    d.text(name_mid, 312, "Argument", size=14)
    d.arrow((name_mid, 300), (name_mid, 274))
    d.text(420, 255, "The value you\npass in", size=14, anchor="start")
    d.arrow((name_mid, 228), (name_mid, 156))
    d.text(name_mid + 16, 192, 'as if `name = "Riya"`', size=14, anchor="start")
    return d


@diagram("day-08-*", "## 5. `print()` Versus `return`")
def print_vs_return():
    d = D("print-vs-return", 720, 350, "Left: add_and_print shows 5 on the screen but the caller gets None, so x + 10 fails. Right: add_and_return hands 5 back to the caller, so y holds 5 and y + 10 works.")
    d.title("`print()` shows it, `return` hands it back")
    d.line((360, 62), (360, 330), dashed=True)
    # left
    d.text(180, 78, "`add_and_print(2, 3)`", size=15)
    d.box(55, 100, 250, 48, "`print(a + b)`")
    d.arrow((140, 150), (110, 194))
    d.arrow((220, 150), (250, 194))
    d.box(30, 198, 140, 62, "Screen\nshows `5`")
    d.box(190, 198, 150, 62, "`x = None`", fill=True)
    d.text(180, 288, "The caller gets `None`", size=14)
    d.text(180, 316, "so `x + 10` fails", size=14)
    # right
    d.text(540, 78, "`add_and_return(2, 3)`", size=15)
    d.box(415, 100, 250, 48, "`return a + b`")
    d.arrow((540, 150), (540, 194))
    d.box(465, 198, 150, 62, "`y = 5`", fill=True)
    d.text(540, 288, "The caller gets `5`", size=14)
    d.text(540, 316, "so `y + 10` works", size=14)
    return d


@diagram("day-09-*", "## 10. `map()`, `filter()` and `zip()`")
def map_filter_zip():
    d = D("map-filter-zip", 720, 372, 'map turns the texts "120", "80" and "45" into the numbers 120, 80 and 45; filter keeps only the emails that contain @; zip pairs names with scores into tuples like ("Riya", 88).')
    d.title("`map()`, `filter()` and `zip()`")
    a0, a1, out = 400, 444, 452
    # map
    d.text(20, 70, "`map(int, price_texts)` runs `int` on every item", size=14, anchor="start")
    for i, (a, b) in enumerate((('"120"', "120"), ('"80"', "80"), ('"45"', "45"))):
        d.box(a0 - 10 - 192 + i * 64, 88, 64, 40, f"`{a}`", r=0, size=14)
        d.box(out + i * 64, 88, 64, 40, f"`{b}`", r=0, size=14, fill=True)
    d.arrow((a0, 108), (a1, 108))
    # filter
    d.text(20, 160, '`filter()` keeps the items that contain `"@"`', size=14, anchor="start")
    c = cw(12)
    x = 20
    kept = []
    for e in ('"riya@example.com"', '"invalid"', '"arjun@work.in"', '""'):
        w = max(40, len(e) * c + 24)
        good = "@" in e
        d.box(x, 178, w, 40, f"`{e}`", r=0, size=12, dashed=not good)
        if good:
            kept.append((e, w))
        x += w
    d.arrow((a0, 198), (a1, 198))
    x = out
    for e, w in kept:
        d.box(x, 178, w, 40, f"`{e}`", r=0, size=12, fill=True)
        x += w
    # zip
    d.text(20, 250, "`zip(names, scores)` pairs items by position", size=14, anchor="start")
    d.text(a0 - 212, 287, "`names`", size=14, anchor="end")
    d.text(a0 - 212, 333, "`scores`", size=14, anchor="end")
    for i, (n, s) in enumerate((('"Riya"', 88), ('"Arjun"', 95), ('"Meera"', 72))):
        d.box(a0 - 202 + i * 64, 268, 64, 38, f"`{n}`", r=0, size=12)
        d.box(a0 - 202 + i * 64, 314, 64, 38, f"`{s}`", r=0, size=14)
        d.box(out, 268 + i * 29, 150, 26, f"`({n}, {s})`", r=0, size=13, fill=True)
    d.arrow((a0, 310), (a1, 310))
    return d


@diagram("day-09-*", "## 11. List Comprehensions")
def list_comp():
    d = D("list-comp", 720, 330, "The list comprehension [round(price * 1.18) for price in prices] has three parts: the expression that goes into the new list, the name for each item, and the list the items come from. It turns [120, 80, 450, 999, 35] into [142, 94, 531, 1179, 41].")
    d.title("Reading a list comprehension")
    s, c = 22, cw(22)
    code = "[round(price * 1.18) for price in prices]"
    x0 = (720 - len(code) * c) / 2
    d.text(x0, 150, f"`{code}`", size=s, anchor="start")

    def at(i):
        return x0 + i * c

    d.hbracket(at(1), at(20), 172, "What goes in the new list", size=14)
    d.hbracket(at(21), at(30), 128, "Each item, one at a time", down=False, size=14)
    d.hbracket(at(31), at(40), 172, "Where items come from", size=14)
    d.box(60, 240, 220, 44, "`[120, 80, 450, 999, 35]`", size=14)
    d.arrow((284, 262), (436, 262))
    d.box(440, 240, 220, 44, "`[142, 94, 531, 1179, 41]`", size=14, fill=True)
    d.text(170, 306, "`prices`", size=14)
    d.text(550, 306, "`with_gst`", size=14)
    return d


@diagram("day-10-*", "## 6. How Exceptions Travel: The Call Stack")
def call_stack():
    d = D("call-stack", 720, 430, 'The call stack for checkout.py: module calls checkout, which calls order_total, which calls parse_quantity. int("three") fails there, and the ValueError travels back down through each caller. With no try anywhere, the program stops with a traceback.')
    d.title("An exception travels down the call stack")
    d.box(200, 74, 260, 60, '`parse_quantity("three")`\n`int(text)` fails here', fill=True, size=14)
    d.box(200, 146, 260, 50, '`order_total(80, "three")`', size=14)
    d.box(200, 208, 260, 50, "`checkout(cart)`", size=14)
    d.box(200, 270, 260, 50, "`<module>`", size=14)
    d.arrow((160, 316), (160, 84))
    d.text(146, 200, "Calls", size=14, anchor="end")
    d.arrow((500, 84), (500, 384), (464, 384), dashed=True)
    d.text(516, 200, "`ValueError`\ntravels back\ndown", size=14, anchor="start")
    d.arrow((330, 322), (330, 352))
    d.box(200, 356, 260, 56, "No `try`, so Python stops\nand prints a traceback", size=14)
    return d


@diagram("day-11-*", "## 2. Paths: Telling Python Where a File Is")
def paths_tree():
    d = D("paths-tree", 720, 370, "A folder tree from C:\\Users\\Arjun\\Documents down through Learning-Python and day-11-files to sample-files\\orders.csv and the my-code folder. An absolute path starts at the drive; a relative path starts from the current working directory.")
    d.title("Where is the file?")
    rows = [
        (0, "C:\\Users\\Arjun\\Documents"),
        (1, "Learning-Python"),
        (2, "week-2-structured-programs"),
        (3, "day-11-files"),
        (4, "my-code"),
        (5, "paths_demo.py"),
        (4, "sample-files"),
        (5, "orders.csv"),
    ]
    c = cw(14)
    x0, y0, step, ind = 36, 80, 30, 22
    parents = {}
    for i, (lvl, name) in enumerate(rows):
        x, y = x0 + lvl * ind, y0 + i * step
        if lvl:
            px, py = parents[lvl - 1]
            d.line((px + 8, py + 11), (px + 8, y), (x - 8, y))
        parents[lvl] = (x, y)
        if name == "orders.csv":
            d.box(x - 8, y - 14, len(name) * c + 16, 28, fill=True, r=0)
        d.text(x, y, f"`{name}`", size=14, anchor="start")
    d.box(340, 66, 360, 100)
    d.text(520, 88, "Absolute path", size=16)
    d.text(520, 116, "`C:\\Users\\...\\orders.csv`", size=14)
    d.text(520, 144, "Starts at the drive", size=13)
    d.box(340, 186, 360, 124)
    d.text(520, 208, "Relative path", size=16)
    d.text(520, 236, "`sample-files/orders.csv`", size=14)
    d.text(520, 278, "Starts from the folder\nthe terminal is in", size=13, lh=18)
    d.text(520, 340, "Safest: `Path(__file__).parent`", size=14)
    return d


@diagram("day-11-*", "## 8. JSON Files")
def json_roundtrip():
    d = D("json-roundtrip", 720, 320, "json.dump() turns the Python dict for Riya Sharma into JSON text, where False becomes false and None becomes null. json.load() reads the text back into the same dict.")
    d.title("Python objects to JSON text and back")
    s = 13
    left = [' {"name": "Riya Sharma",', '  "age": 24,', '  "skills": ["python", "sql"],', '  "is_premium": False,', '  "manager": None}']
    right = [' {"name": "Riya Sharma",', '  "age": 24,', '  "skills": ["python", "sql"],', '  "is_premium": false,', '  "manager": null}']
    for bx, head, lines in ((30, "Python `dict`", left), (440, "JSON text", right)):
        d.box(bx, 70, 250, 190)
        d.text(bx + 125, 92, head, size=15)
        tx = bx + 10
        for i, line in enumerate(lines):
            y = 124 + i * 26
            if i == 3:
                d.box(bx + 6, y - 14, 238, 54, fill=True, r=0)
            d.text(tx, y, f"`{line}`", size=s, anchor="start")
    d.arrow((292, 140), (428, 140))
    d.text(360, 122, "`json.dump()`", size=14)
    d.arrow((428, 200), (292, 200))
    d.text(360, 218, "`json.load()`", size=14)
    d.text(360, 292, "`False` becomes `false`, `None` becomes `null`", size=14)
    return d


@diagram("day-12-*", "## 1. Modules and the `import` Statement")
def import_module():
    d = D("import-module", 720, 300, "The math module holds sqrt(), pi and ceil(). The line import math brings the module into your program, which then calls math.sqrt(144) and gets 12.0.")
    d.title("`import` loads a module")
    d.box(40, 66, 230, 186, dashed=True)
    d.text(155, 88, "`math` module", size=15)
    d.box(70, 108, 170, 34, "`sqrt()`", fill=True, size=14)
    d.box(70, 152, 170, 34, "`pi`", size=14)
    d.box(70, 196, 170, 34, "`ceil()`", size=14)
    d.arrow((282, 160), (428, 160))
    d.text(355, 142, "`import math`", size=14)
    d.box(440, 66, 250, 186)
    d.text(565, 88, "Your program", size=15)
    d.text(458, 126, "`import math`", size=14, anchor="start")
    d.text(458, 156, "`print(math.sqrt(144))`", size=14, anchor="start")
    d.text(458, 206, "Output: `12.0`", size=14, anchor="start")
    d.text(360, 278, "`math.sqrt` means the `sqrt` inside `math`", size=14)
    return d


@diagram("day-12-*", "## 4. `__name__` and the Main Guard")
def main_guard():
    d = D("main-guard", 720, 372, 'Running python pricing.py sets __name__ to "__main__", so the code under the main guard runs. When shop.py runs import pricing, __name__ is "pricing", so the guarded code is skipped.')
    d.title("Run the file, or import it?")
    d.line((360, 62), (360, 356), dashed=True)
    cols = (
        (180, "`python pricing.py`", "You run the file", '`__name__ == "__main__"`', "True", "Checks run", True),
        (540, "`import pricing`", "`shop.py` imports it", '`__name__ == "pricing"`', "False", "Checks skipped", False),
    )
    for cx, cmd, how, value, ok, result, runs in cols:
        d.box(cx - 120, 64, 240, 40, cmd, r=20, size=15)
        d.text(cx, 124, how, size=13)
        d.arrow((cx, 138), (cx, 158))
        d.box(cx - 130, 162, 260, 44, value, size=15)
        d.arrow((cx, 208), (cx, 230))
        d.box(cx - 130, 234, 260, 46, '`if __name__ == "__main__":`', size=14)
        d.arrow((cx, 282), (cx, 304))
        d.text(cx + 14, 293, ok, size=13, anchor="start")
        if runs:
            d.box(cx - 90, 308, 180, 44, result, fill=True)
        else:
            d.box(cx - 90, 308, 180, 44, result, dashed=True)
    return d


@diagram("day-13-*", "## 3. `__init__` and `self`: Giving Each Object Its Data")
def metro_card():
    d = D("metro-card", 720, 340, 'The MetroCard class builds two objects: MetroCard("Riya", 200) gives riya_card with owner Riya and balance 200, and MetroCard("Arjun", 50) gives arjun_card with owner Arjun and balance 50. Inside __init__, self is the object being built.')
    d.title("One class, many objects")
    d.box(230, 62, 260, 70, "`class MetroCard`\n`__init__(self, owner, balance)`", size=14)
    d.arrow((300, 134), (190, 196))
    d.arrow((420, 134), (530, 196))
    d.text(214, 152, '`MetroCard("Riya", 200)`', size=14, anchor="end")
    d.text(506, 152, '`MetroCard("Arjun", 50)`', size=14, anchor="start")
    for x, var, owner, bal in ((70, "riya_card", '"Riya"', 200), (410, "arjun_card", '"Arjun"', 50)):
        d.box(x, 200, 240, 92, fill=True)
        d.text(x + 120, 222, f"`{var}`", size=15)
        d.text(x + 120, 250, f"`.owner = {owner}`", size=14)
        d.text(x + 120, 272, f"`.balance = {bal}`", size=14)
    d.text(360, 318, "Inside `__init__`, `self` is the object being built", size=14)
    return d


@diagram("day-13-*", "## 8. Objects Working Together: Composition")
def composition():
    d = D("composition", 720, 395, "A Cart for Kavya holds three CartLine objects. Each CartLine has a quantity and a Product: Basmati rice at 450 times 2, Sunflower oil at 180 times 1, and Tea powder at 120 times 3.")
    d.title("A cart has lines, a line has a product")
    d.box(30, 62, 660, 284, dashed=True)
    d.text(48, 84, '`cart = Cart("Kavya")`', size=14, anchor="start")
    d.text(672, 84, "`.lines` holds 3 `CartLine` objects", size=13, anchor="end")
    items = (('"Basmati rice"', 450, 2, 900), ('"Sunflower oil"', 180, 1, 180), ('"Tea powder"', 120, 3, 360))
    for i, (name, price, qty, sub) in enumerate(items):
        x = 45 + i * 210
        d.box(x, 108, 200, 224)
        d.text(x + 100, 128, "`CartLine`", size=14)
        d.text(x + 100, 154, f"`quantity = {qty}`", size=13)
        d.box(x + 10, 174, 180, 112, fill=True)
        d.text(x + 100, 196, "`Product`", size=14)
        d.text(x + 100, 228, f"`name = {name}`", size=13)
        d.text(x + 100, 256, f"`price = {price}`", size=13)
        d.text(x + 100, 310, f"`subtotal() = {sub}`", size=13)
    d.text(360, 372, "Composition: objects that hold other objects", size=14)
    return d


@diagram("day-14-*", "## 4. Polymorphism: One Interface, Many Forms")
def polymorphism():
    d = D("polymorphism", 720, 320, "The same call, payment.receipt(), runs a different version for each class: UPIPayment adds a fee of Rs. 0, CardPayment adds 2 percent, and CashOnDelivery adds Rs. 40.")
    d.title("Same call, different fee")
    d.box(230, 62, 260, 46, "`payment.receipt()`", r=23, fill=True)
    d.arrow((300, 110), (130, 154))
    d.arrow((360, 110), (360, 154))
    d.arrow((420, 110), (590, 154))
    classes = (("UPIPayment", "Fee Rs. 0", "850 + 0 = 850"), ("CardPayment", "Fee 2%", "2400 + 48 = 2448"), ("CashOnDelivery", "Fee Rs. 40", "560 + 40 = 600"))
    for i, (cls, fee, ex) in enumerate(classes):
        x = 30 + i * 230
        d.box(x, 158, 200, 110)
        d.text(x + 100, 182, f"`{cls}`", size=15)
        d.text(x + 100, 214, fee, size=14)
        d.text(x + 100, 246, f"`{ex}`", size=13)
    d.text(360, 298, "Same call, each object runs its own version", size=14)
    return d


@diagram("day-15-*", "## 4. Status Codes")
def status_codes():
    d = D("status-codes", 720, 290, "Status codes by first digit: 2xx success such as 200 and 201, 3xx redirection that requests follows for you, 4xx client errors such as 400, 401, 403, 404 and 429, and 5xx server errors such as 500 and 503.")
    d.title("The first digit tells you the result")
    cols = (
        ("2xx", "Success", "The request\nworked", "`200 OK`\n`201 Created`", False),
        ("3xx", "Redirect", "It moved\nsomewhere else", "`requests`\nfollows it", False),
        ("4xx", "Client error", "Fix the\nrequest", "`400  401  403`\n`404  429`", True),
        ("5xx", "Server error", "Try again\nlater", "`500  503`", True),
    )
    for i, (code, cat, meaning, ex, hot) in enumerate(cols):
        x = 20 + i * 173
        d.box(x, 62, 160, 46, f"`{code}`", size=20, fill=hot)
        d.text(x + 80, 130, cat, size=16)
        d.text(x + 80, 170, meaning, size=13, lh=18)
        d.box(x, 202, 160, 66, ex, size=14, dashed=True)
    return d


@diagram("day-15-*", "## 9. Reading a JSON Response")
def json_response():
    d = D("json-response", 720, 390, 'response.json() turns the response text into a nested dict called data. data["daily"] is a dict, data["daily"]["temperature_2m_max"] is the list [31.0, 31.4, 31.9], and [0] picks the first item, 31.0.')
    d.title("From response text to one number")
    d.box(20, 96, 150, 120)
    d.text(95, 132, "Response\ntext", size=15)
    d.text(95, 182, "`'{\"daily\": ...}'`", size=12)
    d.arrow((176, 156), (244, 156))
    d.text(210, 138, "`.json()`", size=14)
    d.box(250, 62, 450, 214)
    d.text(266, 84, "`data`", size=15, anchor="start")
    s = 13
    d.text(266, 112, '`"timezone": "Asia/Kolkata",`', size=s, anchor="start")
    d.text(266, 140, '`"daily":`', size=s, anchor="start")
    d.box(280, 156, 404, 106, dashed=True)
    tx = 306
    line = '"temperature_2m_max": [31.0, 31.4, 31.9],'
    d.box(292, 191, 382, 26, fill=True, r=0)
    d.text(tx, 176, '`"time": ["2026-12-18", ...],`', size=s, anchor="start")
    d.text(tx, 204, f"`{line}`", size=s, anchor="start")
    d.text(tx, 232, '`"temperature_2m_min": [16.1, 17.3, 18.0],`', size=s, anchor="start")
    s2, c2 = 18, cw(18)
    code = 'data["daily"]["temperature_2m_max"][0]'
    x0 = 70
    d.text(x0, 316, f"`{code}`", size=s2, anchor="start")
    end = x0 + len(code) * c2
    d.arrow((end + 14, 316), (end + 80, 316))
    d.box(end + 86, 294, 100, 44, "`31.0`", fill=True, size=18)
    for a, b, label in ((4, 13, "A dict"), (13, 35, "A list"), (35, 38, "One number")):
        d.hbracket(x0 + a * c2 + 2, x0 + b * c2 - 2, 334, label, size=13)
    return d


@diagram("day-16-*", "## 9. Many Cases with parametrize")
def parametrize_cases():
    d = D("parametrize-cases", 720, 380, "One test function, test_apply_discount_cases, gets a table of five cases of price, percent and expected, such as 1000, 10, 900.0 and 299, 15, 254.15. Each row runs as its own test and is reported as PASSED.")
    d.title("One test function, many cases")
    d.box(20, 60, 680, 44, "`def test_apply_discount_cases(price, percent, expected):`", size=14)
    rows = [("price", "percent", "expected"), (1000, 10, 900.0), (1000, 0, 1000.0), (1000, 100, 0.0), (299, 15, 254.15), (0, 50, 0.0)]
    d.arrow((190, 106), (190, 126))
    x0, y0, cw_, ch = 40, 130, 100, 34
    for r, row in enumerate(rows):
        y = y0 + r * ch
        for c, val in enumerate(row):
            d.box(x0 + c * cw_, y, cw_, ch, f"`{val}`", r=0, size=14, fill=r == 0)
        if r:
            d.arrow((352, y + ch / 2), (420, y + ch / 2))
            ident = "-".join(str(v) for v in row)
            d.text(432, y + ch / 2, f"`[{ident}]` passed", size=14, anchor="start")
    d.text(360, 360, "Each row runs as its own test", size=14)
    return d


@diagram("day-16-*", "## 10. Fixtures")
def fixtures():
    d = D("fixtures", 720, 336, "The sample_cart fixture returns a list of three cart items. test_cart_total and test_cart_total_after_discount ask for it by naming sample_cart as a parameter, and each gets a fresh copy. test_cart_total_empty does not ask for it.")
    d.title("A fixture feeds the tests that ask for it")
    d.box(14, 74, 282, 166, fill=False)
    lines = ["@pytest.fixture", "def sample_cart():", "  return [", '    {"price": 250.0, "quantity": 2},', '    {"price": 99.5, "quantity": 1},', '    {"price": 40.0, "quantity": 3},', "  ]"]
    for i, line in enumerate(lines):
        d.text(28, 94 + i * 21, f"`{line}`", size=13, anchor="start")
    tests = (("test_cart_total(sample_cart)", True), ("test_cart_total_after_discount(sample_cart)", True), ("test_cart_total_empty()", False))
    for i, (name, uses) in enumerate(tests):
        y = 64 + i * 66
        d.box(380, y, 320, 46, f"`{name}`", size=12, fill=uses, dashed=not uses)
    d.arrow((300, 132), (374, 90))
    d.arrow((300, 168), (374, 155))
    d.text(540, 262, "Asks for nothing", size=13)
    d.text(360, 292, "pytest matches the parameter name to the fixture", size=14)
    d.text(360, 318, "Each test gets its own fresh copy of the list", size=14)
    return d


@diagram("day-17-*", "## 1. Iterables and Iterators")
def iterator_next():
    d = D("iterator-next", 720, 330, "For payments = [250, 1200, 75], each call to next(iterator) takes one item: 250, then 1200, then 75. A fourth call finds nothing left and raises StopIteration.")
    d.title("`next()` takes one item at a time")
    vals = ["250", "1200", "75", None]
    d.text(108, 93, "`payments`", size=15, anchor="end")
    d.text(108, 180, "Call", size=14, anchor="end")
    d.text(108, 262, "Gives", size=14, anchor="end")
    for i, v in enumerate(vals):
        x = 120 + i * 130
        if v:
            d.box(x, 70, 124, 46, f"`{v}`", r=0)
        else:
            d.box(x, 70, 124, 46, "Nothing left", dashed=True, size=13)
        d.arrow((x + 62, 120), (x + 62, 154))
        d.box(x, 158, 124, 44, "`next(iterator)`", size=13)
        d.arrow((x + 62, 206), (x + 62, 236))
        d.box(x, 240, 124, 44, f"`{v}`" if v else "`StopIteration`", size=14, fill=v is None)
    d.text(360, 310, "`StopIteration` is the signal that the items have run out", size=14)
    return d


@diagram("day-17-*", "## 5. Lazy Evaluation and Memory")
def lazy_memory():
    d = D("lazy-memory", 720, 320, "The list squares_list makes and stores all one million values at once and takes 8,448,728 bytes. The generator squares_gen is a small recipe that makes one value only when asked and takes 200 bytes.")
    d.title("A list stores all, a generator waits")
    d.text(180, 74, "`squares_list`", size=15)
    for r in range(8):
        for c in range(12):
            d.box(60 + c * 20, 94 + r * 18, 20, 18, fill=True, r=0)
    d.text(180, 262, "Makes and stores every value now", size=13)
    d.text(180, 292, "`8,448,728` bytes", size=16)
    d.line((360, 62), (360, 300), dashed=True)
    d.text(540, 74, "`squares_gen`", size=15)
    d.box(460, 96, 160, 70, "Recipe\n`n * n`")
    d.arrow((540, 170), (540, 206))
    d.text(554, 188, "When asked", size=13, anchor="start")
    d.box(510, 210, 60, 30, "`0`", fill=True, size=14)
    d.text(540, 262, "One value at a time", size=13)
    d.text(540, 292, "`200` bytes", size=16)
    return d
