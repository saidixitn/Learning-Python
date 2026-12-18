"""Extra lesson diagrams, Days 8-17.

Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output;
yellow = the one thing to look at; red = errors, removed; purple = classes, types, structure;
orange = a step or action; gray = neutral containers. At most three tones per diagram.
"""
from site_builder.diagrams import D, diagram


def cw(size):
    """Width of one monospace character drawn by D.text at this size."""
    return 0.6 * (size - 1.5)


# ------------------------------------------------------------------ Day 8
@diagram("day-08-*", "## 2. Defining and Calling a Function")
def function_box():
    d = D("function", 720, 320, 'What def and a call each do. Left: executing def greet(): creates a function object and binds the name greet to it in the global namespace; the body is stored but not run. Right: the call greet() looks up the name greet, runs the body, which prints Hello. Welcome to Week 2., and then execution continues on the line after the call.')
    d.title("`def` creates a function; a call runs it")
    d.line((360, 60), (360, 290), dashed=True)
    # left: the def statement
    d.text(180, 72, "1  `def` executes", size=15)
    d.box(30, 90, 300, 62, tone="blue")
    d.text(42, 109, "`def greet():`", size=13, anchor="start")
    d.text(42, 133, '`    print("Hello. Welcome to Week 2.")`', size=13, anchor="start")
    d.arrow((180, 154), (180, 180))
    d.box(30, 184, 300, 98)
    d.text(42, 202, "Global namespace", size=13, anchor="start")
    d.box(42, 228, 92, 40, "`greet`", r=20, tone="blue", size=14)
    d.arrow((136, 248), (170, 248))
    d.box(174, 220, 146, 56, "Function object\nbody not run", tone="purple", size=12)
    # right: the call
    d.text(540, 72, "2  The call `greet()`", size=15)
    d.box(400, 90, 280, 40, "`greet()`", tone="blue", size=15)
    d.arrow((540, 132), (540, 152))
    d.box(400, 156, 280, 56, "Look up `greet`,\nthen run the body", size=13)
    d.arrow((540, 214), (540, 234))
    d.box(400, 238, 280, 40, "`Hello. Welcome to Week 2.`", tone="green", size=13)
    d.text(360, 304, "After the body finishes, execution continues on the line after the call", size=13)
    return d


@diagram("day-08-*", "## 3. Parameters and Arguments")
def params_args():
    d = D("params-args", 720, 330, 'The parameter name appears in the def line of greet; the argument "Riya" appears in the call greet("Riya"). When the call starts, Python binds the parameter to the argument in the new local scope, as if name = "Riya" had run first.')
    d.title("Parameter and argument")
    s, c = 16, cw(16)
    x0 = 150
    d.box(120, 100, 260, 50, tone="blue")
    d.text(x0, 125, "`def greet(name):`", size=s, anchor="start")
    name_mid = x0 + 12 * c
    d.text(name_mid, 66, "Parameter", size=14)
    d.arrow((name_mid, 78), (name_mid, 106))
    d.text(420, 125, "A name in the\n`def` line", size=14, anchor="start")
    # call: '"Riya"' sits at characters 6-11; line it up under name
    x1 = name_mid - 9 * c
    d.box(120, 230, 260, 50, tone="yellow")
    d.text(x1, 255, '`greet("Riya")`', size=s, anchor="start")
    d.text(name_mid, 312, "Argument", size=14)
    d.arrow((name_mid, 300), (name_mid, 274))
    d.text(420, 255, "The value passed\nin the call", size=14, anchor="start")
    d.arrow((name_mid, 228), (name_mid, 156))
    d.text(name_mid + 16, 192, 'bound: `name = "Riya"`', size=14, anchor="start")
    return d


@diagram("day-08-*", "## 5. `print()` Versus `return`")
def print_vs_return():
    d = D("print-vs-return", 720, 350, "Left: add_and_print writes 5 to the screen, but the call evaluates to None, so x is None and x + 10 fails. Right: add_and_return returns 5 to the caller, so y holds 5 and y + 10 works.")
    d.title("`print()` displays; `return` gives a value back")
    d.line((360, 62), (360, 330), dashed=True)
    # left
    d.text(180, 78, "`add_and_print(2, 3)`", size=15)
    d.box(55, 100, 250, 48, "`print(a + b)`")
    d.arrow((140, 150), (110, 194))
    d.arrow((220, 150), (250, 194))
    d.box(30, 198, 140, 62, "Screen\nshows `5`", tone="gray")
    d.box(190, 198, 150, 62, "`x = None`", tone="red")
    d.text(180, 288, "The caller gets `None`", size=14)
    d.text(180, 316, "so `x + 10` fails", size=14)
    # right
    d.text(540, 78, "`add_and_return(2, 3)`", size=15)
    d.box(415, 100, 250, 48, "`return a + b`")
    d.arrow((540, 150), (540, 194))
    d.box(465, 198, 150, 62, "`y = 5`", tone="green")
    d.text(540, 288, "The caller gets `5`", size=14)
    d.text(540, 316, "so `y + 10` works", size=14)
    return d


@diagram("day-08-*", "## 6. Positional and Keyword Arguments")
def positional_keyword():
    d = D("positional-keyword", 720, 380, 'Positional arguments "Riya", "Pune" and "Delhi" fill passenger, source and destination in order. Keyword arguments name their parameter, so passenger="Riya", destination="Delhi" and source="Pune" reach the right place in any order.')
    d.title("By position, or by name")
    cols = (250, 420, 590)
    d.text(24, 90, "By position", size=14, anchor="start")
    d.text(24, 184, "Parameters", size=14, anchor="start")
    d.text(24, 290, "By keyword", size=14, anchor="start")
    for x, val, par in zip(cols, ('"Riya"', '"Pune"', '"Delhi"'), ("passenger", "source", "destination")):
        d.box(x - 75, 70, 150, 40, f"`{val}`", size=15)
        d.arrow((x, 112), (x, 158))
        d.box(x - 75, 162, 150, 44, f"`{par}`", r=22, tone="blue", size=15)
    kw = ('passenger="Riya"', 'destination="Delhi"', 'source="Pune"')
    for x, k in zip(cols, kw):
        d.box(x - 78, 270, 156, 40, f"`{k}`", size=13, tone="yellow")
    d.arrow((cols[0], 268), (cols[0], 210))
    d.arrow((cols[1] + 20, 268), (cols[2] - 20, 210))
    d.arrow((cols[2] - 20, 268), (cols[1] + 20, 210))
    d.text(360, 346, "A keyword names its parameter, so order does not matter", size=14)
    return d


@diagram("day-08-*", "## 7. Default Parameter Values")
def default_values():
    d = D("default-values", 720, 340, 'book_ticket("Riya", "Delhi") fills passenger and destination from the call. seat_class and meal are not passed, so their defaults "Sleeper" and False are used, giving Riya to Delhi, Sleeper, no meal.')
    d.title("Defaults fill the gaps")
    xs = (25, 195, 365, 535)
    params = ("passenger", "destination", "seat_class", "meal")
    vals = ('"Riya"', '"Delhi"', '"Sleeper"', "False")
    for i, (x, p, v) in enumerate(zip(xs, params, vals)):
        d.box(x, 70, 160, 44, f"`{p}`", r=22, tone="blue", size=15)
        d.box(x, 170, 160, 44, f"`{v}`", tone="yellow" if i >= 2 else None, size=15)
        d.arrow((x + 80, 168), (x + 80, 118))
    d.hbracket(25, 355, 222, 'From the call `book_ticket("Riya", "Delhi")`', size=13)
    d.hbracket(365, 695, 222, "Not passed: the default is used", size=13)
    d.box(200, 282, 320, 40, "`Riya to Delhi, Sleeper, no meal`", tone="green", size=14)
    return d


@diagram("day-08-*", "## 8. Scope: Local and Global Variables")
def scope():
    d = D("scope", 720, 320, "Global scope holds rate equal to 8. Inside it, the local scope of calc holds total. Code inside calc can read rate, but code outside cannot see total.")
    d.title("Local scope sits inside global scope")
    d.box(40, 60, 640, 245, None, tone="gray")
    d.text(60, 84, "Global scope", anchor="start")
    d.text(60, 122, "`rate = 8`", anchor="start", size=16)
    d.box(320, 100, 340, 185, None, tone="yellow")
    d.text(340, 124, "Local scope of `calc()`", anchor="start", size=14)
    d.text(340, 168, "`def calc(units):`", anchor="start", size=15)
    d.text(340, 200, "`    total = units * rate`", anchor="start", size=15)
    d.text(340, 232, "`    return total`", anchor="start", size=15)
    d.arrow((318, 190), (150, 134))
    d.text(60, 196, "Local code can\nread global names", anchor="start", size=13)
    d.box(52, 248, 220, 46, "`print(total)` outside:\n`NameError`", tone="red", size=13)
    return d


@diagram("day-08-*", "## 9. Mutable Arguments and Side Effects")
def shared_list():
    d = D("shared-list", 720, 290, "my_cart in the caller and the parameter cart inside add_item point to the same list, so appending dal and ghee through cart changes my_cart to ['rice', 'dal', 'ghee'].")
    d.title("One list, two names")
    d.text(135, 66, "Caller", size=14)
    d.box(60, 80, 150, 44, "`my_cart`", r=22, tone="blue")
    d.box(30, 150, 250, 100, dashed=True, tone="gray")
    d.text(155, 170, "Inside `add_item()`", size=14)
    d.box(80, 190, 150, 44, "`cart`", r=22, tone="blue")
    d.box(400, 110, 280, 60, "`['rice', 'dal', 'ghee']`", tone="yellow")
    d.arrow((212, 102), (396, 130))
    d.arrow((232, 212), (396, 152))
    d.text(540, 196, "The same list object", size=14)
    d.text(360, 272, "`cart.append()` changes the list `my_cart` sees", size=14)
    return d


# ------------------------------------------------------------------ Day 9
@diagram("day-09-*", "## 1. Any Number of Positional Arguments: `*args`")
def star_args():
    d = D("star-args", 720, 300, "*prices packs the arguments into a tuple: total(120, 80) gives (120, 80), total(499) gives (499,) and total() gives an empty tuple. sum() then returns 200, 499 and 0.")
    d.title("`*prices` packs the values into a tuple")
    rows = (("total(120, 80)", "(120, 80)", "200"), ("total(499)", "(499,)", "499"), ("total()", "()", "0"))
    for i, (call, tup, res) in enumerate(rows):
        y = 76 + i * 62
        d.box(40, y, 200, 44, f"`{call}`", tone="blue", size=15)
        d.arrow((244, y + 22), (336, y + 22))
        d.box(340, y, 150, 44, f"`{tup}`", tone="purple", size=15)
        d.arrow((494, y + 22), (566, y + 22))
        d.box(570, y, 110, 44, f"`{res}`", tone="green", size=15)
    d.text(290, 84, "`*prices`", size=13)
    d.text(530, 84, "`sum()`", size=13)
    d.text(360, 276, "`*` collects every extra positional argument", size=14)
    return d


@diagram("day-09-*", "## 2. Any Number of Keyword Arguments: `**kwargs`")
def kwargs_dict():
    d = D("kwargs-dict", 720, 310, 'Calling create_profile("Riya", city="Pune", role="Data Analyst", years=2): "Riya" goes to name, and the three keyword arguments are packed into the dict details with keys city, role and years.')
    d.title("`**details` packs keywords into a dict")
    args = ('"Riya"', 'city="Pune"', 'role="Data Analyst"', "years=2")
    for i, a in enumerate(args):
        d.box(40, 70 + i * 48, 240, 38, f"`{a}`", tone="blue", size=14)
    d.box(420, 70, 270, 38, '`name = "Riya"`', size=14)
    d.arrow((284, 89), (416, 89))
    d.bracket(284, 124, 250)
    d.arrow((296, 187), (416, 187))
    d.text(356, 172, "`**details`", size=13)
    d.box(420, 118, 270, 138, tone="purple")
    lines = ("details = {", '  "city": "Pune",', '  "role": "Data Analyst",', '  "years": 2}')
    for i, line in enumerate(lines):
        d.text(436, 144 + i * 28, f"`{line}`", size=14, anchor="start")
    d.text(360, 286, "Each keyword becomes a key", size=14)
    return d


@diagram("day-09-*", "## 6. Scope in Depth: The LEGB Rule")
def legb():
    d = D("legb", 720, 360, "The LEGB rule. Python looks for a name in four nested scopes, from the inside out: Local, then Enclosing, then Global, then Built-in.")
    d.title("Python searches for a name inside out")
    d.box(60, 60, 470, 280, None, tone="gray")
    d.box(90, 100, 410, 220, None)
    d.box(120, 140, 350, 160, None)
    d.box(150, 180, 290, 100, "L  Local", tone="yellow", size=16)
    d.text(75, 80, "B  Built-in: `print`, `len`", anchor="start", size=14)
    d.text(105, 120, "G  Global: the module", anchor="start", size=14)
    d.text(135, 160, "E  Enclosing: outer function", anchor="start", size=14)
    d.arrow((445, 230), (560, 230), (560, 80), (535, 80))
    d.text(575, 150, "1 L\n2 E\n3 G\n4 B", anchor="start", size=15, lh=24)
    return d


@diagram("day-09-*", "## 8. Lambda Expressions")
def lambda_anatomy():
    d = D("lambda-anatomy", 720, 330, "The lambda expression lambda product: product[1] has the keyword lambda, the parameter product and the expression product[1], whose value is returned automatically. It works like def price_of(product): return product[1].")
    d.title("The parts of a lambda")
    s, c = 26, cw(26)
    code = "lambda product: product[1]"
    x0 = (720 - len(code) * c) / 2
    for a, b, tone in ((0, 6, "orange"), (7, 14, "blue"), (16, 26, "green")):
        d.box(x0 + a * c - 4, 72, (b - a) * c + 8, 40, tone=tone, r=4)
    d.text(x0, 92, f"`{code}`", size=s, anchor="start")
    for a, b, label in ((0, 6, "Keyword"), (7, 14, "Parameter"), (16, 26, "Returned")):
        d.hbracket(x0 + a * c, x0 + b * c, 118, label, size=14)
    d.text(190, 236, "Same as", size=14, anchor="end")
    d.box(210, 200, 300, 72)
    d.text(228, 224, "`def price_of(product):`", size=15, anchor="start")
    d.text(228, 250, "`    return product[1]`", size=15, anchor="start")
    d.text(360, 306, "One expression, no `return`, no name", size=14)
    return d


@diagram("day-09-*", "## 9. Sorting and Ranking with Key Functions")
def sort_key():
    d = D("sort-key", 720, 350, 'sorted(players, key=lambda player: player["score"], reverse=True) compares only the scores 88, 95, 88 and 72, giving Arjun 95, Riya 88, Meera 88, Kabir 72. Riya stays before Meera because equal keys keep their order.')
    d.title("`key=` picks what to compare")
    d.text(360, 68, '`sorted(players, key=lambda player: player["score"], reverse=True)`', size=14)
    d.text(130, 100, "`players`", size=13)
    d.text(318, 100, "Key", size=13)
    d.text(562, 100, "`by_score`", size=13)
    before = (("Riya", 88), ("Arjun", 95), ("Meera", 88), ("Kabir", 72))
    after = (("Arjun", 95), ("Riya", 88), ("Meera", 88), ("Kabir", 72))
    for i, ((n1, s1), (n2, s2)) in enumerate(zip(before, after)):
        y = 116 + i * 46
        d.box(20, y, 220, 38, f'`{{"name": "{n1}", "score": {s1}}}`', size=12)
        d.arrow((244, y + 19), (284, y + 19))
        d.box(288, y, 60, 38, f"`{s1}`", tone="yellow", size=14)
        d.box(424, y, 276, 38, f'`{{"name": "{n2}", "score": {s2}}}`', size=12, tone="green")
    d.arrow((356, 203), (418, 203))
    d.text(360, 322, "Riya stays before Meera: equal keys keep their order", size=14)
    return d


@diagram("day-09-*", "## 10. `map()`, `filter()` and `zip()`")
def map_filter_zip():
    d = D("map-filter-zip", 720, 372, 'map turns the texts "120", "80" and "45" into the numbers 120, 80 and 45; filter keeps only the emails that contain @; zip pairs names with scores into tuples like ("Riya", 88).')
    d.title("`map()`, `filter()` and `zip()`")
    a0, a1, out = 400, 444, 452
    # map
    d.text(20, 70, "`map(int, price_texts)` runs `int` on every item", size=14, anchor="start")
    for i, (a, b) in enumerate((('"120"', "120"), ('"80"', "80"), ('"45"', "45"))):
        d.box(a0 - 10 - 192 + i * 64, 88, 64, 40, f"`{a}`", r=0, size=14, tone="blue")
        d.box(out + i * 64, 88, 64, 40, f"`{b}`", r=0, size=14, tone="green")
    d.arrow((a0, 108), (a1, 108))
    # filter
    d.text(20, 160, '`filter()` keeps the items that contain `"@"`', size=14, anchor="start")
    c = cw(12)
    x = 20
    kept = []
    for e in ('"riya@example.com"', '"invalid"', '"arjun@work.in"', '""'):
        w = max(40, len(e) * c + 24)
        good = "@" in e
        d.box(x, 178, w, 40, f"`{e}`", r=0, size=12, tone="blue" if good else "red")
        if good:
            kept.append((e, w))
        x += w
    d.arrow((a0, 198), (a1, 198))
    x = out
    for e, w in kept:
        d.box(x, 178, w, 40, f"`{e}`", r=0, size=12, tone="green")
        x += w
    # zip
    d.text(20, 250, "`zip(names, scores)` pairs items by position", size=14, anchor="start")
    d.text(a0 - 212, 287, "`names`", size=14, anchor="end")
    d.text(a0 - 212, 333, "`scores`", size=14, anchor="end")
    for i, (n, s) in enumerate((('"Riya"', 88), ('"Arjun"', 95), ('"Meera"', 72))):
        d.box(a0 - 202 + i * 64, 268, 64, 38, f"`{n}`", r=0, size=12, tone="blue")
        d.box(a0 - 202 + i * 64, 314, 64, 38, f"`{s}`", r=0, size=14, tone="blue")
        d.box(out, 268 + i * 29, 150, 26, f"`({n}, {s})`", r=0, size=13, tone="green")
    d.arrow((a0, 310), (a1, 310))
    return d


@diagram("day-09-*", "## 11. List Comprehensions")
def list_comp():
    d = D("list-comp", 720, 330, "The list comprehension [round(price * 1.18) for price in prices] has three parts: the expression that goes into the new list, the name for each item, and the list the items come from. It turns [120, 80, 450, 999, 35] into [142, 94, 531, 1179, 41].")
    d.title("Reading a list comprehension")
    s, c = 22, cw(22)
    code = "[round(price * 1.18) for price in prices]"
    x0 = (720 - len(code) * c) / 2

    def at(i):
        return x0 + i * c

    d.box(at(1) - 2, 133, at(20) - at(1) + 4, 34, tone="yellow", r=4)
    d.text(x0, 150, f"`{code}`", size=s, anchor="start")
    d.hbracket(at(1), at(20), 172, "What goes in the new list", size=14)
    d.hbracket(at(21), at(30), 128, "Each item, one at a time", down=False, size=14)
    d.hbracket(at(31), at(40), 172, "Where items come from", size=14)
    d.box(60, 240, 220, 44, "`[120, 80, 450, 999, 35]`", size=14, tone="blue")
    d.arrow((284, 262), (436, 262))
    d.box(440, 240, 220, 44, "`[142, 94, 531, 1179, 41]`", size=14, tone="green")
    d.text(170, 306, "`prices`", size=14)
    d.text(550, 306, "`with_gst`", size=14)
    return d


# ------------------------------------------------------------------ Day 10
@diagram("day-10-*", "## 4. `else` and `finally`")
def try_flow():
    d = D("try-flow", 720, 460, "How try, except, else and finally run. Python runs the try block. If it raises an exception that an except clause matches, that handler runs. If it raises nothing, else runs. finally runs last in both cases, and also before an unhandled exception continues.")
    d.title("How a `try` statement runs")
    d.box(250, 60, 220, 50, "`try:` block runs", r=25, tone="blue")
    d.arrow((360, 112), (360, 142))
    d.diamond(360, 182, 220, 76, "Exception raised?")
    d.arrow((250, 182), (170, 182), (170, 236))
    d.text(212, 168, "yes", size=13)
    d.arrow((470, 182), (550, 182), (550, 236))
    d.text(508, 168, "no", size=13)
    d.box(70, 240, 200, 56, "the matching\n`except` clause runs", tone="red", size=14)
    d.box(450, 240, 200, 56, "the `else:`\nblock runs", tone="green", size=14)
    d.line((170, 298), (170, 330), (258, 330))
    d.line((550, 298), (550, 330), (462, 330))
    d.box(260, 310, 200, 56, "`finally:`\nruns in every case", tone="yellow", size=14)
    d.arrow((360, 368), (360, 394))
    d.text(360, 410, "Execution continues after the `try` statement", size=14)
    d.text(360, 440, "No matching `except`: `finally` runs, then the exception propagates", size=13)
    return d


@diagram("day-10-*", "## 5. The Exception Hierarchy")
def exception_tree():
    d = D("exception-tree", 720, 380, "Part of the built-in exception class hierarchy. BaseException is the root class. Exception and KeyboardInterrupt are subclasses of it. ValueError, TypeError, LookupError and OSError are subclasses of Exception. KeyError and IndexError are subclasses of LookupError, and FileNotFoundError is a subclass of OSError. An except clause that names a class also catches all of its subclasses.")
    d.title("The built-in exception class hierarchy")
    d.box(260, 58, 200, 42, "`BaseException`", tone="gray")
    d.box(110, 140, 170, 42, "`Exception`", tone="yellow")
    d.box(460, 140, 200, 42, "`KeyboardInterrupt`", tone="gray")
    d.line((360, 100), (360, 120), (195, 120), (195, 138))
    d.line((360, 120), (560, 120), (560, 138))
    kids = [("`ValueError`", 20), ("`TypeError`", 190), ("`LookupError`", 360), ("`OSError`", 540)]
    d.line((195, 182), (195, 202))
    d.line((95, 202), (615, 202))
    for label, x in kids:
        d.line((x + 75, 202), (x + 75, 220))
        d.box(x, 222, 150, 42, label, tone="purple")
    d.line((435, 264), (435, 284), (345, 284), (345, 300))
    d.line((435, 284), (520, 284), (520, 300))
    d.box(280, 302, 130, 40, "`KeyError`", tone="purple")
    d.box(455, 302, 130, 40, "`IndexError`", tone="purple")
    d.line((615, 264), (615, 360), (600, 360))
    d.text(595, 360, "`FileNotFoundError`", anchor="end", size=13)
    d.text(20, 314, "Lines join a base class\n(above) to its subclasses.\n`except` catches a class\nand all its subclasses", anchor="start", size=12, lh=17)
    return d


@diagram("day-10-*", "## 6. How Exceptions Travel: The Call Stack")
def call_stack():
    d = D("call-stack", 720, 430, 'The call stack for checkout.py: the module calls checkout, which calls order_total, which calls parse_quantity. int("three") raises ValueError there, and the exception propagates back through each caller in turn. No caller has a try statement, so the program stops with a traceback.')
    d.title("An unhandled exception propagates to each caller")
    d.box(200, 74, 260, 60, '`parse_quantity("three")`\n`int(text)` raises here', tone="red", size=14)
    d.box(200, 146, 260, 50, '`order_total(80, "three")`', size=14)
    d.box(200, 208, 260, 50, "`checkout(cart)`", size=14)
    d.box(200, 270, 260, 50, "`<module>`", size=14)
    d.arrow((160, 316), (160, 84))
    d.text(146, 200, "Calls", size=14, anchor="end")
    d.arrow((500, 84), (500, 384), (464, 384), dashed=True)
    d.text(516, 200, "`ValueError`\npasses back\nto each caller", size=14, anchor="start")
    d.arrow((330, 322), (330, 352))
    d.box(200, 356, 260, 56, "No `try` on the stack:\nPython prints a traceback", size=14, tone="yellow")
    return d


@diagram("day-10-*", "## 7. Raising Exceptions")
def raise_guard():
    d = D("raise-guard", 720, 440, "withdraw(balance, amount) has two guard clauses. If amount <= 0, it raises ValueError with the message Amount must be greater than zero. If amount > balance, it raises ValueError with the message Insufficient balance. Only when both checks pass does it return balance minus amount: withdraw(1000, 300) returns 700, while withdraw(1000, 5000) raises.")
    d.title("Guard clauses raise before any work is done")
    d.box(250, 56, 220, 40, "`withdraw(balance, amount)`", r=20, tone="blue", size=14)
    d.arrow((360, 98), (360, 114))
    d.diamond(360, 150, 220, 68, "`amount <= 0`?", size=14)
    d.arrow((250, 150), (214, 150))
    d.text(232, 136, "yes", size=13)
    d.box(10, 124, 202, 52, "`raise ValueError`\namount must be > 0", tone="red", size=13)
    d.arrow((360, 184), (360, 212))
    d.text(372, 198, "no", size=13, anchor="start")
    d.diamond(360, 250, 230, 72, "`amount > balance`?", size=13)
    d.arrow((245, 250), (214, 250))
    d.text(230, 236, "yes", size=13)
    d.box(10, 224, 202, 52, "`raise ValueError`\ninsufficient balance", tone="red", size=13)
    d.text(111, 296, "`withdraw(1000, 5000)`", size=13)
    d.arrow((360, 286), (360, 318))
    d.text(372, 302, "no", size=13, anchor="start")
    d.box(230, 322, 260, 52, "`return balance - amount`\n`1000 - 300 = 700`", tone="green", size=14)
    d.text(500, 348, "`withdraw(1000, 300)`", size=13, anchor="start")
    d.text(360, 410, "Only input that passes every check reaches `return`", size=14)
    return d


# ------------------------------------------------------------------ Day 11
@diagram("day-11-*", "## 2. Paths: Telling Python Where a File Is")
def paths_tree():
    d = D("paths-tree", 720, 370, "A folder tree from C:\\Users\\Arjun\\Documents down through Learning-Python and day-11-files to sample-files\\orders.csv and the my-code folder. An absolute path, such as C:\\Users\\...\\orders.csv, starts at the drive. A relative path, such as sample-files/orders.csv, is resolved from the current working directory. Building paths from Path(__file__).parent is the recommended approach.")
    d.title("Absolute and relative paths")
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
            d.box(x - 8, y - 14, len(name) * c + 16, 28, tone="yellow", r=0)
        d.text(x, y, f"`{name}`", size=14, anchor="start")
    d.box(340, 66, 360, 100, tone="gray")
    d.text(520, 88, "Absolute path", size=16)
    d.text(520, 116, "`C:\\Users\\...\\orders.csv`", size=14)
    d.text(520, 144, "Starts at the drive", size=13)
    d.box(340, 186, 360, 110, tone="gray")
    d.text(520, 208, "Relative path", size=16)
    d.text(520, 236, "`sample-files/orders.csv`", size=14)
    d.text(520, 270, "Resolved from the current\nworking directory", size=13, lh=18)
    d.box(350, 316, 340, 38, "Recommended: `Path(__file__).parent`", tone="green", size=14)
    return d


@diagram("day-11-*", "## 3. Opening a File: `open()`, Modes and the `with` Statement")
def with_open():
    d = D("with-open", 720, 330, "How with open(path, mode) as file: runs. open() returns a file object, and as file binds it to the name file. The indented block then runs, for example file.write(...). If the block finishes normally, file.close() is called and execution continues after the block. If the block raises an exception, file.close() is called first and the exception then propagates to the caller. The file is closed on every path out of the block.")
    d.title("What `with open(path, mode) as file:` does")
    d.box(20, 64, 230, 70, "`open(path, mode)`\nreturns a file object", tone="blue", size=14)
    d.arrow((252, 99), (280, 99))
    d.box(284, 64, 190, 70, "`as file` binds\nthe object to `file`", tone="blue", size=14)
    d.arrow((476, 99), (504, 99))
    d.box(508, 64, 192, 70, "The block runs\n`file.write(...)`", tone="orange", size=14)
    d.arrow((560, 136), (560, 176), (210, 176), (210, 212))
    d.text(385, 160, "block finishes", size=13)
    d.arrow((610, 136), (610, 212))
    d.text(620, 176, "exception", size=13, anchor="start")
    d.box(40, 216, 340, 64, "`file.close()`, then execution\ncontinues after the block", tone="green", size=14)
    d.box(400, 216, 300, 64, "`file.close()`, then the\nexception propagates", tone="red", size=14)
    d.text(360, 308, "The file is closed on every path out of the block", size=14)
    return d


@diagram("day-11-*", "## 5. Writing and Appending")
def file_modes():
    d = D("file-modes", 720, 350, 'todo.txt holds three lines. Writing Call the bank in mode "a" (append) keeps them and adds the new line at the end. Writing it in mode "w" (write) first truncates the file, so the old lines are removed and only Call the bank remains.')
    d.title('Mode `"a"` appends, mode `"w"` truncates first')
    old = ("Buy vegetables", "Pay electricity bill", "Revise Day 10")
    d.text(140, 102, "`todo.txt` before", size=14)
    d.box(30, 120, 220, 110, tone="gray")
    for i, line in enumerate(old):
        d.text(46, 146 + i * 28, f"`{line}`", size=13, anchor="start")
    # append
    d.box(440, 64, 250, 150)
    for i, line in enumerate(old):
        d.text(456, 88 + i * 26, f"`{line}`", size=13, anchor="start")
    d.box(448, 154, 234, 26, tone="green", r=0)
    d.text(456, 167, "`Call the bank`", size=13, anchor="start")
    d.text(565, 198, "Existing lines kept", size=13)
    d.arrow((254, 160), (434, 130))
    d.text(330, 122, '`"a"` append', size=14)
    # write
    d.box(440, 248, 250, 50)
    d.box(448, 260, 234, 26, tone="green", r=0)
    d.text(456, 273, "`Call the bank`", size=13, anchor="start")
    d.box(440, 306, 250, 30, "Existing lines removed", tone="red", size=13)
    d.arrow((254, 215), (434, 270))
    d.text(320, 272, '`"w"` write', size=14)
    return d


@diagram("day-11-*", "## 7. CSV Files")
def csv_dictreader():
    d = D("csv-dictreader", 720, 350, "csv.DictReader uses the header row order_id, customer, item, category, quantity, price as keys. The row for order 1002 becomes a dict such as 'customer': 'Arjun' and 'item': 'Notebook, A4'. Every value is a string.")
    d.title("`csv.DictReader` turns each row into a dict")
    head = ("order_id", "customer", "item", "category", "quantity", "price")
    row = ("1002", "Arjun", "Notebook, A4", "stationery", "5", "45")
    d.grid(20, 66, [[f"`{h}`" for h in head], [f"`{v}`" for v in row]], 113, 36, size=13,
           tones={(0, c): "gray" for c in range(6)})
    d.arrow((360, 146), (360, 186))
    d.text(376, 166, "`csv.DictReader`", size=14, anchor="start")
    d.box(60, 192, 600, 104, tone="green")
    lines = ("{'order_id': '1002', 'customer': 'Arjun',", " 'item': 'Notebook, A4', 'category': 'stationery',", " 'quantity': '5', 'price': '45'}")
    for i, line in enumerate(lines):
        d.text(84, 216 + i * 28, f"`{line}`", size=14, anchor="start")
    d.text(360, 324, "Header row gives the keys. Every value is a string.", size=14)
    return d


@diagram("day-11-*", "## 8. JSON Files")
def json_roundtrip():
    d = D("json-roundtrip", 720, 320, "json.dump() turns the Python dict for Riya Sharma into JSON text, where False becomes false and None becomes null. json.load() reads the text back into the same dict.")
    d.title("Python objects to JSON text and back")
    s = 13
    left = [' {"name": "Riya Sharma",', '  "age": 24,', '  "skills": ["python", "sql"],', '  "is_premium": False,', '  "manager": None}']
    right = [' {"name": "Riya Sharma",', '  "age": 24,', '  "skills": ["python", "sql"],', '  "is_premium": false,', '  "manager": null}']
    for bx, head, lines, tone in ((30, "Python `dict`", left, "blue"), (440, "JSON text", right, "green")):
        d.box(bx, 70, 250, 190, tone=tone)
        d.text(bx + 125, 92, head, size=15)
        tx = bx + 10
        for i, line in enumerate(lines):
            y = 124 + i * 26
            if i == 3:
                d.box(bx + 6, y - 14, 238, 54, tone="yellow", r=0)
            d.text(tx, y, f"`{line}`", size=s, anchor="start")
    d.arrow((292, 140), (428, 140))
    d.text(360, 122, "`json.dump()`", size=14)
    d.arrow((428, 200), (292, 200))
    d.text(360, 218, "`json.load()`", size=14)
    d.text(360, 292, "`False` becomes `false`, `None` becomes `null`", size=14)
    return d


# ------------------------------------------------------------------ Day 12
@diagram("day-12-*", "## 1. Modules and the `import` Statement")
def import_module():
    d = D("import-module", 720, 350, "The steps of import math. 1: Python checks sys.modules; if math is already imported, it reuses that module object. 2: Otherwise it searches the folders in sys.path, in order. 3: It creates a module object, adds it to sys.modules and runs the module's code once. 4: It binds the name math in your namespace to that object. The module object holds sqrt, pi and ceil, so math.sqrt(144) looks up sqrt in it and returns 12.0.")
    d.title("What `import math` does")
    steps = (("1  Is `math` in `sys.modules`?\nYes: reuse it, skip to 4", "yellow"),
             ("2  No: search the folders\nin `sys.path`, in order", "blue"),
             ("3  Create the module object, add it\nto `sys.modules`, run its code once", None),
             ("4  Bind the name `math`\nin your namespace", "green"))
    for i, (label, tone) in enumerate(steps):
        y = 62 + i * 66
        d.box(20, y, 340, 50, label, size=13, tone=tone)
        if i < 3:
            d.arrow((190, y + 52), (190, y + 64))
    d.box(430, 62, 260, 70, tone="green")
    d.text(560, 82, "Your namespace", size=14)
    d.box(520, 96, 80, 28, "`math`", size=14, r=14, tone="yellow")
    d.arrow((560, 126), (560, 160))
    d.text(570, 143, "refers to", size=12, anchor="start")
    d.box(430, 164, 260, 128, dashed=True, tone="gray")
    d.text(560, 184, "Module object `math`", size=14)
    for j, name in enumerate(("`sqrt`", "`pi`", "`ceil`")):
        d.box(450 + j * 80, 204, 70, 30, name, size=13, tone="yellow" if j == 0 else None)
    d.text(560, 262, "its namespace: every name\ndefined in the module", size=12)
    d.text(360, 330, "`math.sqrt(144)` looks up `sqrt` in the module object and returns `12.0`", size=13)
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
        d.box(cx - 120, 64, 240, 40, cmd, r=20, size=15, tone="blue")
        d.text(cx, 124, how, size=13)
        d.arrow((cx, 138), (cx, 158))
        d.box(cx - 130, 162, 260, 44, value, size=15)
        d.arrow((cx, 208), (cx, 230))
        d.box(cx - 130, 234, 260, 46, '`if __name__ == "__main__":`', size=14)
        d.arrow((cx, 282), (cx, 304))
        d.text(cx + 14, 293, ok, size=13, anchor="start")
        d.box(cx - 90, 308, 180, 44, result, tone="green" if runs else "red", dashed=not runs)
    return d


@diagram("day-12-*", "## 8. Virtual Environments")
def venv():
    d = D("venv", 720, 330, "One Python on your computer, two projects. Each project has its own .venv folder with its own packages, so project A can use pandas 2 while project B uses pandas 3.")
    d.title("Each project gets its own environment")
    d.box(220, 58, 280, 46, "Python on your computer", tone="gray")
    d.line((360, 104), (360, 125), (185, 125), (185, 146))
    d.line((360, 125), (535, 125), (535, 146))
    for x, proj, pk in ((60, "Project A", "`pandas 2.2`"), (410, "Project B", "`pandas 3.0`")):
        d.box(x, 148, 250, 150, None)
        d.text(x + 20, 170, proj, anchor="start")
        d.box(x + 20, 190, 210, 90, None, tone="blue")
        d.box(x + 40, 222, 170, 44, pk, tone="yellow")
        d.text(x + 125, 206, "`.venv`", size=13)
    d.text(360, 316, "Installing in one never breaks the other", size=14)
    return d


@diagram("day-12-*", "## 11. Keeping Secrets Out of Code: `.env` and `python-dotenv`")
def env_secrets():
    d = D("env-secrets", 720, 330, ".env holds WEATHER_API_KEY=demo-key-123. load_dotenv() and os.getenv() read it into your code. .env is listed in .gitignore and never pushed; .env.example, with fake values, is pushed instead.")
    d.title("Secrets live in `.env`, not in code")
    d.text(170, 66, "The `.env` file", size=14)
    d.box(30, 80, 280, 90, tone="yellow")
    d.text(46, 112, "`WEATHER_API_KEY=demo-key-123`", size=13, anchor="start")
    d.text(46, 140, "`APP_MODE=development`", size=13, anchor="start")
    d.text(550, 66, "Your code", size=14)
    d.box(410, 80, 280, 90)
    d.text(424, 112, "`load_dotenv()`", size=12, anchor="start")
    d.text(424, 140, '`api_key = os.getenv("WEATHER_API_KEY")`', size=12, anchor="start")
    d.arrow((314, 125), (404, 125))
    d.text(359, 110, "Reads", size=13)
    d.line((170, 172), (170, 218), dashed=True)
    d.box(30, 220, 280, 70, "`.env`: never pushed,\nlisted in `.gitignore`", tone="red", size=14)
    d.box(410, 220, 280, 70, "`.env.example`: pushed,\nwith fake values", tone="green", size=14)
    d.text(360, 312, "Never print or log a secret", size=14)
    return d


@diagram("day-12-*", "## 12. Git: Version Control Basics")
def git_flow():
    d = D("git-flow", 720, 250, "The Git workflow. git add moves changes from your working folder to the staging area. git commit saves them in your local repository. git push sends them to GitHub.")
    d.title("From your folder to GitHub")
    d.box(20, 95, 130, 70, "Working\nfolder", tone="blue")
    d.box(205, 95, 130, 70, "Staging\narea")
    d.box(390, 95, 140, 70, "Local\nrepository", tone="gray")
    d.circle(640, 130, 58, "GitHub", tone="green")
    for a, b, cmd in ((152, 202, "`add`"), (337, 387, "`commit`"), (532, 579, "`push`")):
        d.arrow((a, 130), (b, 130))
        d.text((a + b) / 2, 112, cmd, size=13)
    d.hbracket(20, 530, 180, "On your computer", size=14)
    return d


# ------------------------------------------------------------------ Day 13
@diagram("day-13-*", "## 1. Why Classes Exist")
def class_objects():
    d = D("class-objects", 720, 330, 'Every value is an instance of a class, and type() returns that class. "Pune" is an instance of str, which provides upper() and split(). [1, 2] is an instance of list, which provides append() and sort(). {"owner": "Riya"} is an instance of dict, which provides get() and items(). card is an instance of MetroCard, a class you define, which provides recharge() and tap(). Each instance holds its own data; the methods are defined once, on the class.')
    d.title("Every value is an instance of a class")
    d.text(160, 74, "Instance: holds the data", size=14)
    d.text(535, 74, "Class: defines the methods", size=14)
    d.text(334, 74, "`type()`", size=13)
    rows = (('"Pune"', "str", "upper()  split()", "purple"),
            ("[1, 2]", "list", "append()  sort()", "purple"),
            ('{"owner": "Riya"}', "dict", "get()  items()", "purple"),
            ("card", "MetroCard", "recharge()  tap()", "yellow"))
    for i, (value, cls, methods, tone) in enumerate(rows):
        y = 90 + i * 52
        d.box(40, y, 240, 40, f"`{value}`", size=14, tone="blue")
        d.arrow((282, y + 20), (386, y + 20))
        d.box(390, y, 290, 40, tone=tone)
        d.text(406, y + 25, f"`{cls}`", size=14, anchor="start")
        d.text(664, y + 25, f"`{methods.split('  ')[0]}`  `{methods.split('  ')[1]}`", size=13, anchor="end")
    d.text(535, 312, "`MetroCard` is a class you define", size=13)
    d.text(160, 312, "Each instance has its own data", size=13)
    return d


@diagram("day-13-*", "## 3. `__init__` and `self`: Giving Each Object Its Data")
def metro_card():
    d = D("metro-card", 720, 350, 'Two calls to the MetroCard class create two separate instances. MetroCard("Riya", 200) creates riya_card with the attributes owner = "Riya" and balance = 200. MetroCard("Arjun", 50) creates arjun_card with owner = "Arjun" and balance = 50. The __init__ method is stored once, on the class; each instance stores its own attributes, and type() of either instance is MetroCard.')
    d.title("Two calls, two separate instances")
    d.box(210, 60, 300, 72, tone="purple")
    d.text(360, 84, "class `MetroCard`", size=15)
    d.text(360, 112, "`__init__(self, owner, balance)`", size=14)
    d.arrow((300, 134), (190, 196))
    d.arrow((420, 134), (530, 196))
    d.text(212, 150, '`MetroCard("Riya", 200)`', size=14, anchor="end")
    d.text(508, 150, '`MetroCard("Arjun", 50)`', size=14, anchor="start")
    for x, var, owner, bal in ((50, "riya_card", '"Riya"', 200), (390, "arjun_card", '"Arjun"', 50)):
        d.box(x, 200, 280, 108, tone="green")
        d.text(x + 140, 222, f"`{var}`", size=15)
        d.text(x + 140, 248, f"`owner = {owner}`", size=14)
        d.text(x + 140, 270, f"`balance = {bal}`", size=14)
        d.text(x + 140, 294, f"`type({var})` is `MetroCard`", size=12)
    d.text(360, 334, "`__init__` is stored once, on the class; each instance stores its own attributes", size=13)
    return d


@diagram("day-13-*", "## 5. Class Attributes: Data Shared by All Instances")
def class_vs_instance():
    d = D("class-vs-instance", 720, 340, 'The MetroCard class holds NETWORK = "City Metro" and cards_issued, shared by every card. card_a and card_b each hold their own owner and card_number. card_a.NETWORK is not on the card, so Python finds it in the class.')
    d.title("Shared by the class, owned by each object")
    d.box(210, 60, 300, 96, tone="purple")
    d.text(360, 82, "`class MetroCard`", size=15)
    d.text(360, 110, '`NETWORK = "City Metro"`', size=14)
    d.text(360, 134, "`cards_issued = 2`", size=14)
    d.text(530, 108, "Shared by\nevery card", size=14, anchor="start")
    for x, var, owner, num in ((60, "card_a", '"Riya"', 1), (400, "card_b", '"Arjun"', 2)):
        d.box(x, 220, 260, 84, tone="green")
        d.text(x + 130, 240, f"`{var}`", size=15)
        d.text(x + 130, 264, f"`owner = {owner}`", size=14)
        d.text(x + 130, 287, f"`card_number = {num}`", size=14)
    d.arrow((190, 218), (300, 158), dashed=True)
    d.arrow((530, 218), (420, 158), dashed=True)
    d.text(360, 187, "`card_a.NETWORK`\nfound in the class", size=13)
    d.text(360, 324, "Each card has its own `owner`; all share `NETWORK`", size=14)
    return d


@diagram("day-13-*", "## 8. Objects Working Together: Composition")
def composition():
    d = D("composition", 720, 395, "A Cart for Kavya holds three CartLine objects. Each CartLine has a quantity and a Product: Basmati rice at 450 times 2, Sunflower oil at 180 times 1, and Tea powder at 120 times 3.")
    d.title("A cart has lines, a line has a product")
    d.box(30, 62, 660, 284, dashed=True, tone="gray")
    d.text(48, 84, '`cart = Cart("Kavya")`', size=14, anchor="start")
    d.text(672, 84, "`.lines` holds 3 `CartLine` objects", size=13, anchor="end")
    items = (('"Basmati rice"', 450, 2, 900), ('"Sunflower oil"', 180, 1, 180), ('"Tea powder"', 120, 3, 360))
    for i, (name, price, qty, sub) in enumerate(items):
        x = 45 + i * 210
        d.box(x, 108, 200, 224)
        d.text(x + 100, 128, "`CartLine`", size=14)
        d.text(x + 100, 154, f"`quantity = {qty}`", size=13)
        d.box(x + 10, 174, 180, 112, tone="purple")
        d.text(x + 100, 196, "`Product`", size=14)
        d.text(x + 100, 228, f"`name = {name}`", size=13)
        d.text(x + 100, 256, f"`price = {price}`", size=13)
        d.text(x + 100, 310, f"`subtotal() = {sub}`", size=13)
    d.text(360, 372, "Composition: objects that hold other objects", size=14)
    return d


# ------------------------------------------------------------------ Day 14
@diagram("day-14-*", "## 2. Inheritance: Reusing and Specialising a Class")
def inheritance():
    d = D("inheritance", 720, 390, "The Payment class hierarchy. Payment, the base class, defines __init__(amount), fee() returning 0, total() and receipt(). Three subclasses inherit from it. CashOnDelivery overrides only fee(), returning 40. UPIPayment extends __init__ with super() to add upi_id. CardPayment extends __init__ to add last_four, overrides fee() to charge 2 percent, and extends receipt(). Everything a subclass does not define comes from Payment.")
    d.title("A subclass defines only what differs")
    d.box(190, 58, 340, 104, tone="purple")
    d.text(360, 80, "`Payment` (base class)", size=15)
    d.text(360, 110, "`__init__(amount)`   `fee()` returns `0`", size=13)
    d.text(360, 138, "`total()`   `receipt()`", size=13)
    subs = (("`CashOnDelivery`", "overrides `fee()`: `40`\ninherits everything else", "purple"),
            ("`UPIPayment`", "extends `__init__`\nwith `super()`: + `upi_id`", "purple"),
            ("`CardPayment`", "extends `__init__`: + `last_four`\noverrides `fee()`: 2%\nextends `receipt()`", "purple"))
    for i, (name, body, tone) in enumerate(subs):
        x = 10 + i * 240
        d.box(x, 236, 220, 112, tone=tone)
        d.text(x + 110, 258, name, size=15)
        d.text(x + 110, 304, body, size=12, lh=20)
    d.arrow((120, 234), (290, 164))
    d.arrow((360, 234), (360, 164))
    d.arrow((600, 234), (430, 164))
    d.text(372, 200, "inherits from", size=13, anchor="start")
    d.text(360, 370, "Anything a subclass does not define is found in `Payment`", size=13)
    return d


@diagram("day-14-*", "## 3. Extending the Parent with `super()`")
def super_init():
    d = D("super-init", 720, 360, 'Inside UPIPayment.__init__, super().__init__(amount) calls Payment.__init__, which checks and stores self.amount. The child then adds self.upi_id, so UPIPayment(850, "riya@okbank") has amount 850 from the parent and upi_id from the child.')
    d.title("`super()` runs the parent's code first")
    d.box(30, 66, 380, 130)
    d.text(46, 88, "`class UPIPayment(Payment):`", size=13, anchor="start")
    d.text(46, 112, "`    def __init__(self, amount, upi_id):`", size=13, anchor="start")
    d.box(40, 125, 360, 26, tone="yellow", r=0)
    d.text(46, 138, "`        super().__init__(amount)`", size=13, anchor="start")
    d.text(46, 164, "`        self.upi_id = upi_id`", size=13, anchor="start")
    d.arrow((412, 138), (476, 138))
    d.text(444, 122, "Calls", size=13)
    d.box(480, 96, 210, 84, "`Payment.__init__`\nchecks and stores\n`self.amount`", tone="purple", size=13)
    d.text(300, 226, '`upi = UPIPayment(850, "riya@okbank")`', size=14)
    d.box(150, 244, 300, 66, tone="green")
    d.text(166, 264, "`amount = 850`", size=14, anchor="start")
    d.text(166, 290, '`upi_id = "riya@okbank"`', size=14, anchor="start")
    d.text(466, 264, "From the parent", size=13, anchor="start")
    d.text(466, 290, "Added by the child", size=13, anchor="start")
    d.text(360, 338, "Do what the parent does, plus this", size=14)
    return d


@diagram("day-14-*", "## 4. Polymorphism: One Interface, Many Forms")
def polymorphism():
    d = D("polymorphism", 720, 320, "The same call, payment.receipt(), runs a different version for each class: UPIPayment adds a fee of Rs. 0, CardPayment adds 2 percent, and CashOnDelivery adds Rs. 40.")
    d.title("Same call, different fee")
    d.box(230, 62, 260, 46, "`payment.receipt()`", r=23, tone="blue")
    d.arrow((300, 110), (130, 154))
    d.arrow((360, 110), (360, 154))
    d.arrow((420, 110), (590, 154))
    classes = (("UPIPayment", "Fee Rs. 0", "850 + 0 = 850"), ("CardPayment", "Fee 2%", "2400 + 48 = 2448"), ("CashOnDelivery", "Fee Rs. 40", "560 + 40 = 600"))
    for i, (cls, fee, ex) in enumerate(classes):
        x = 30 + i * 230
        d.box(x, 158, 200, 110, tone="purple")
        d.text(x + 100, 182, f"`{cls}`", size=15)
        d.text(x + 100, 214, fee, size=14)
        d.text(x + 100, 246, f"`{ex}`", size=13)
    d.text(360, 298, "Each object runs its own version", size=14)
    return d


# ------------------------------------------------------------------ Day 15
@diagram("day-15-*", "## 1. Clients, Servers and HTTP")
def http():
    d = D("http", 720, 280, "Your Python script is the client. It sends the HTTP request GET /v1/forecast?latitude=18.52... to the server api.open-meteo.com, which sends back a response with status 200 OK and a JSON body.")
    d.title("One request, one response")
    d.circle(120, 150, 72, "Client\n`your script`", tone="blue", size=14)
    d.box(500, 85, 200, 130, "Server\n`api.open-meteo.com`", tone="orange", size=13)
    d.arrow((198, 118), (495, 118))
    d.arrow((495, 186), (198, 186))
    d.text(346, 100, "Request: `GET /v1/forecast?...`", size=14)
    d.text(346, 206, "Response: `200 OK` + JSON body", size=14)
    d.text(360, 258, "Every API call is one HTTP round trip", size=14)
    return d


@diagram("day-15-*", "## 2. Anatomy of a URL")
def url():
    d = D("url", 720, 190, "The parts of the URL https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86: the scheme https, the host api.open-meteo.com, the path /v1/forecast, and the query string latitude=18.52&longitude=73.86 after the question mark.")
    d.title("The parts of a URL")
    s = "https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86"
    size = 17
    c = cw(size)
    x0 = (720 - len(s) * c) / 2
    d.text(x0, 95, f"`{s}`", anchor="start", size=size)
    # Fix the rendered width so the brackets below line up with the characters in any mono font.
    d.texts[-1] = d.texts[-1].replace("<text ", f'<text textLength="{len(s) * c:.1f}" lengthAdjust="spacingAndGlyphs" ', 1)
    parts = [("scheme", 0, 5, None), ("host", 8, 26, "blue"), ("path", 26, 38, "purple"), ("query", 39, len(s), "yellow")]
    for label, a, b, tone in parts:
        x1, x2 = x0 + a * c + 2, x0 + b * c - 2
        d.hbracket(x1, x2, 114)
        d.box((x1 + x2) / 2 - 45, 138, 90, 30, label, r=15, size=13, tone=tone)
    return d


@diagram("day-15-*", "## 3. HTTP Methods")
def http_methods():
    d = D("http-methods", 720, 270, "Five HTTP methods: GET reads data, POST creates something such as a new order, PUT replaces a resource, PATCH changes part of it, and DELETE removes it.")
    d.title("The method says what you want to do")
    methods = (
        ("GET", "Read", "View your\norders", "green"),
        ("POST", "Create", "Place a\nnew order", "orange"),
        ("PUT", "Replace", "Replace your\naddress", "orange"),
        ("PATCH", "Change part", "Change only\nthe phone", "orange"),
        ("DELETE", "Remove", "Cancel a\nsaved card", "red"),
    )
    for i, (verb, what, ex, tone) in enumerate(methods):
        x = 16 + i * 139
        d.box(x, 64, 130, 46, f"`{verb}`", tone=tone, size=18)
        d.text(x + 65, 134, what, size=15)
        d.text(x + 65, 182, ex, size=13, lh=18)
    d.text(360, 244, "`GET` only reads. The others change data on the server.", size=14)
    return d


@diagram("day-15-*", "## 4. Status Codes")
def status_codes():
    d = D("status-codes", 720, 290, "Status codes by first digit: 2xx success such as 200 and 201, 3xx redirection that requests follows for you, 4xx client errors such as 400, 401, 403, 404 and 429, and 5xx server errors such as 500 and 503.")
    d.title("The first digit tells you the result")
    cols = (
        ("2xx", "Success", "The request\nworked", "`200 OK`\n`201 Created`", "green"),
        ("3xx", "Redirect", "It moved\nsomewhere else", "`requests`\nfollows it", "gray"),
        ("4xx", "Client error", "Fix the\nrequest", "`400  401  403`\n`404  429`", "red"),
        ("5xx", "Server error", "Try again\nlater", "`500  503`", "red"),
    )
    for i, (code, cat, meaning, ex, tone) in enumerate(cols):
        x = 20 + i * 173
        d.box(x, 62, 160, 46, f"`{code}`", size=20, tone=tone)
        d.text(x + 80, 130, cat, size=16)
        d.text(x + 80, 170, meaning, size=13, lh=18)
        d.box(x, 202, 160, 66, ex, size=14, dashed=True)
    return d


@diagram("day-15-*", "## 9. Reading a JSON Response")
def json_response():
    d = D("json-response", 720, 390, 'response.json() turns the response text into a nested dict called data. data["daily"] is a dict, data["daily"]["temperature_2m_max"] is the list [31.0, 31.4, 31.9], and [0] picks the first item, 31.0.')
    d.title("From response text to one number")
    d.box(20, 96, 150, 120, tone="gray")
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
    d.box(292, 191, 382, 26, tone="yellow", r=0)
    d.text(tx, 176, '`"time": ["2026-12-18", ...],`', size=s, anchor="start")
    d.text(tx, 204, f"`{line}`", size=s, anchor="start")
    d.text(tx, 232, '`"temperature_2m_min": [16.1, 17.3, 18.0],`', size=s, anchor="start")
    s2, c2 = 18, cw(18)
    code = 'data["daily"]["temperature_2m_max"][0]'
    x0 = 70
    d.text(x0, 316, f"`{code}`", size=s2, anchor="start")
    end = x0 + len(code) * c2
    d.arrow((end + 14, 316), (end + 80, 316))
    d.box(end + 86, 294, 100, 44, "`31.0`", tone="green", size=18)
    for a, b, label in ((4, 13, "A dict"), (13, 35, "A list"), (35, 38, "One number")):
        d.hbracket(x0 + a * c2 + 2, x0 + b * c2 - 2, 334, label, size=13)
    return d


# ------------------------------------------------------------------ Day 16
@diagram("day-16-*", "## 9. Many Cases with parametrize")
def parametrize_cases():
    d = D("parametrize-cases", 720, 380, "One test function, test_apply_discount_cases, gets a table of five cases of price, percent and expected, such as 1000, 10, 900.0 and 299, 15, 254.15. Each row runs as its own test and is reported as PASSED.")
    d.title("One test function, many cases")
    d.box(20, 60, 680, 44, "`def test_apply_discount_cases(price, percent, expected):`", size=14, tone="blue")
    rows = [("price", "percent", "expected"), (1000, 10, 900.0), (1000, 0, 1000.0), (1000, 100, 0.0), (299, 15, 254.15), (0, 50, 0.0)]
    d.arrow((190, 106), (190, 126))
    x0, y0, cw_, ch = 40, 130, 100, 34
    for r, row in enumerate(rows):
        y = y0 + r * ch
        for c, val in enumerate(row):
            d.box(x0 + c * cw_, y, cw_, ch, f"`{val}`", r=0, size=14, tone="gray" if r == 0 else None)
        if r:
            d.arrow((352, y + ch / 2), (418, y + ch / 2))
            ident = "-".join(str(v) for v in row)
            d.box(424, y + 4, 222, ch - 8, tone="green", r=4)
            d.text(436, y + ch / 2, f"`[{ident}]` passed", size=14, anchor="start")
    d.text(360, 360, "Each row runs as its own test", size=14)
    return d


@diagram("day-16-*", "## 10. Fixtures")
def fixtures():
    d = D("fixtures", 720, 336, "The sample_cart fixture returns a list of three cart items. test_cart_total and test_cart_total_after_discount ask for it by naming sample_cart as a parameter, and each gets a fresh copy. test_cart_total_empty does not ask for it.")
    d.title("A fixture feeds the tests that ask for it")
    d.box(14, 74, 282, 166, tone="blue")
    lines = ["@pytest.fixture", "def sample_cart():", "  return [", '    {"price": 250.0, "quantity": 2},', '    {"price": 99.5, "quantity": 1},', '    {"price": 40.0, "quantity": 3},', "  ]"]
    for i, line in enumerate(lines):
        d.text(28, 94 + i * 21, f"`{line}`", size=13, anchor="start")
    tests = (("test_cart_total(sample_cart)", True), ("test_cart_total_after_discount(sample_cart)", True), ("test_cart_total_empty()", False))
    for i, (name, uses) in enumerate(tests):
        y = 64 + i * 66
        d.box(380, y, 320, 46, f"`{name}`", size=12, tone="green" if uses else None, dashed=not uses)
    d.arrow((300, 132), (374, 90))
    d.arrow((300, 168), (374, 155))
    d.text(540, 262, "Asks for nothing", size=13)
    d.text(360, 292, "pytest matches the parameter name to the fixture", size=14)
    d.text(360, 318, "Each test gets its own fresh copy of the list", size=14)
    return d


@diagram("day-16-*", "## 12. Test-Driven Development")
def tdd():
    d = D("tdd", 720, 340, "The test-driven development cycle. Red: write a test that fails. Green: write the minimum code that makes it pass. Refactor: improve the code while the test stays green. Then repeat.")
    d.title("Red, green, refactor")
    d.circle(360, 120, 62, "Red\nwrite a\nfailing test", tone="red", size=13)
    d.circle(530, 255, 62, "Green\nmake it\npass", tone="green", size=13)
    d.circle(190, 255, 62, "Refactor\nclean it\nup", tone="blue", size=13)
    d.arrow((418, 140), (500, 200))
    d.arrow((466, 262), (256, 262))
    d.arrow((215, 198), (300, 140))
    return d


# ------------------------------------------------------------------ Day 17
@diagram("day-17-*", "## 1. Iterables and Iterators")
def iterator_next():
    d = D("iterator-next", 720, 330, "For payments = [250, 1200, 75], each call to next(iterator) returns the next item: 250, then 1200, then 75. A fourth call finds no items left and raises StopIteration.")
    d.title("`next()` returns one item per call")
    vals = ["250", "1200", "75", None]
    d.text(108, 93, "`payments`", size=15, anchor="end")
    d.text(108, 180, "Call", size=14, anchor="end")
    d.text(108, 262, "Returns", size=14, anchor="end")
    for i, v in enumerate(vals):
        x = 120 + i * 130
        if v:
            d.box(x, 70, 124, 46, f"`{v}`", r=0, tone="blue")
        else:
            d.box(x, 70, 124, 46, "Nothing left", dashed=True, size=13)
        d.arrow((x + 62, 120), (x + 62, 154))
        d.box(x, 158, 124, 44, "`next(iterator)`", size=13)
        d.arrow((x + 62, 206), (x + 62, 236))
        d.box(x, 240, 124, 44, f"`{v}`" if v else "`StopIteration`", size=14, tone="green" if v else "red")
    d.text(360, 310, "`StopIteration` signals that no items remain", size=14)
    return d


@diagram("day-17-*", "## 4. Generator Functions")
def yield_pause():
    d = D("yield-pause", 720, 340, "order_stages() has three yield statements. Each next(tracker) call resumes the body, runs it to the next yield, returns that value to the caller (Placed, then Preparing, then Out for delivery) and suspends the function there until the next call.")
    d.title("`yield` returns a value and suspends the function")
    lines = ("def order_stages():", '    print("  [order placed]")', '    yield "Placed"', '    print("  [restaurant accepted]")',
             '    yield "Preparing"', '    print("  [rider picked up]")', '    yield "Out for delivery"')
    outs = {2: '"Placed"', 4: '"Preparing"', 6: '"Out for delivery"'}
    d.box(20, 64, 400, 216)
    for i, line in enumerate(lines):
        y = 88 + i * 28
        if i in outs:
            d.box(26, y - 12, 388, 24, tone="yellow", r=0)
            n = i // 2
            d.arrow((424, y), (474, y))
            d.box(480, y - 15, 220, 30, f"`{outs[i]}`", tone="green", size=14)
            d.text(449, y - 13, f"`{n}`", size=12)
        d.text(36, y, f"`{line}`", size=13, anchor="start")
    d.text(360, 312, "Each `next(tracker)` runs to the next `yield`, then pauses", size=14)
    return d


@diagram("day-17-*", "## 5. Lazy Evaluation and Memory")
def lazy_memory():
    d = D("lazy-memory", 720, 320, "The list squares_list computes all one million values up front and stores a reference to each, taking 8,448,728 bytes. The generator object squares_gen stores only its paused frame: the expression n * n, the range iterator and the current n. Each next() call computes one value. It takes 208 bytes.")
    d.title("A list stores values, a generator stores state")
    d.text(180, 74, "`squares_list`", size=15)
    for r in range(8):
        for c in range(12):
            d.box(60 + c * 20, 94 + r * 18, 20, 18, fill=True, r=0)
    d.text(180, 262, "All values computed and stored", size=13)
    d.box(100, 276, 160, 32, "`8,448,728` bytes", tone="red", size=15)
    d.line((360, 62), (360, 300), dashed=True)
    d.text(540, 74, "`squares_gen`", size=15)
    d.box(420, 90, 240, 104, tone="purple")
    d.text(434, 108, "Generator object (paused)", size=12, anchor="start")
    d.text(434, 134, "`expression: n * n`", size=13, anchor="start")
    d.text(434, 156, "`source: range iterator`", size=13, anchor="start")
    d.text(434, 178, "`current n: 0`", size=13, anchor="start")
    d.arrow((540, 196), (540, 216))
    d.text(554, 206, "`next()`", size=13, anchor="start")
    d.box(510, 218, 60, 30, "`0`", tone="green", size=14)
    d.text(540, 262, "One value per `next()` call", size=13)
    d.box(470, 276, 140, 32, "`208` bytes", tone="green", size=15)
    return d


@diagram("day-17-*", "## 7. Generator Pipelines")
def gen_pipeline():
    d = D("gen-pipeline", 720, 250, "A generator pipeline. The for loop requests one item from only_errors(), which requests records from parse(), which takes one line at a time from log_lines and yields a dict. only_errors() passes on only records with status 400 or higher. One record moves through the chain at a time, and no list of parsed records is built.")
    d.title("A pipeline passes one item at a time")
    stages = ["`log_lines`", "`parse()`", "`only_errors()`", "`for` loop"]
    tones = ["blue", "orange", "orange", "green"]
    labels = ["`str`", "`dict`", "status >= 400"]
    for i, (s, t) in enumerate(zip(stages, tones)):
        x = 20 + i * 178
        d.box(x, 95, 150, 60, s, tone=t)
        if i < 3:
            d.arrow((x + 152, 125), (x + 175, 125))
            d.text(x + 163, 80, labels[i], size=12)
    d.arrow((620, 172), (100, 172), dashed=True)
    d.text(360, 188, "Each request travels back up the chain", size=12)
    d.text(360, 222, "One record at a time; no list of parsed records is built", size=14)
    return d


@diagram("day-17-*", "## 10. Decorators")
def decorator():
    d = D("decorator", 720, 300, "Calling a decorated function. The caller calls the name, which now refers to wrapper. wrapper runs its code before the call, calls the original function with the same arguments, runs its code after the call and returns the original result to the caller. The original function is not modified.")
    d.title("Calling a decorated function")
    d.box(20, 106, 110, 60, "Caller", tone="gray")
    d.arrow((132, 124), (196, 124))
    d.text(164, 110, "call", size=12)
    d.arrow((196, 150), (132, 150))
    d.text(164, 166, "result", size=12)
    d.box(200, 60, 320, 210, tone="orange")
    d.text(216, 82, "`wrapper(*args, **kwargs)`", size=14, anchor="start")
    d.text(216, 118, "1. code before the call", size=13, anchor="start")
    d.box(210, 140, 300, 30, "`result = function(*args, **kwargs)`", tone="yellow", size=12)
    d.text(216, 200, "3. code after the call", size=13, anchor="start")
    d.text(216, 236, "4. `return result`", size=13, anchor="start")
    d.arrow((512, 148), (556, 148))
    d.text(534, 132, "2", size=13)
    d.box(560, 120, 140, 60, "Original\nfunction", tone="blue")
    d.arrow((556, 166), (512, 166))
    d.text(630, 214, "not modified", size=12)
    return d
