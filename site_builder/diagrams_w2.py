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
    d = D("function", 720, 250, "A function takes input, does work and gives output. Calling area(3, 4) sends 3 and 4 into the function, which returns 3 times 4, which is 12.")
    d.title("A function: input, work, output")
    d.box(30, 90, 150, 70, "`area(3, 4)`", r=35, tone="blue")
    d.box(240, 70, 240, 110, "`def area(w, h):`\n`return w * h`", tone="orange")
    d.box(540, 90, 150, 70, "`12`", tone="green", size=18)
    d.arrow((182, 125), (237, 125))
    d.arrow((482, 125), (537, 125))
    for x, s in ((105, "Arguments in"), (360, "The body runs"), (615, "Value out")):
        d.text(x, 210, s, size=14)
    return d


@diagram("day-08-*", "## 3. Parameters and Arguments")
def params_args():
    d = D("params-args", 720, 330, 'The parameter name sits in the def line of greet, the argument "Riya" sits in the call, and Python copies the argument into the parameter as if name = "Riya" ran first.')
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
    d = D("try-flow", 720, 440, "How try, except, else and finally run. Python runs the try block. If an error happens, except runs. If not, else runs. finally runs in both cases.")
    d.title("try, except, else, finally")
    d.box(260, 60, 200, 50, "`try:` block", r=25)
    d.arrow((360, 112), (360, 142))
    d.diamond(360, 182, 200, 76, "Error raised?")
    d.arrow((260, 182), (170, 182), (170, 236))
    d.text(215, 168, "yes", size=13)
    d.arrow((460, 182), (550, 182), (550, 236))
    d.text(505, 168, "no", size=13)
    d.box(90, 240, 160, 56, "`except:`\nhandle it", tone="red")
    d.box(470, 240, 160, 56, "`else:`\nall went well", tone="green")
    d.line((170, 298), (170, 330), (268, 330))
    d.line((550, 298), (550, 330), (452, 330))
    d.box(270, 310, 180, 56, "`finally:`\nalways runs", tone="yellow")
    d.arrow((360, 368), (360, 398))
    d.text(360, 418, "Program continues", size=14)
    return d


@diagram("day-10-*", "## 5. The Exception Hierarchy")
def exception_tree():
    d = D("exception-tree", 720, 380, "Part of the exception family tree. BaseException is at the top. Exception sits under it, with ValueError, TypeError, LookupError and OSError below. KeyError and IndexError are kinds of LookupError. FileNotFoundError is a kind of OSError.")
    d.title("Exceptions form a family tree")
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
    d.text(20, 322, "Catch a parent,\ncatch its children", anchor="start", size=13, lh=18)
    return d


@diagram("day-10-*", "## 6. How Exceptions Travel: The Call Stack")
def call_stack():
    d = D("call-stack", 720, 430, 'The call stack for checkout.py: module calls checkout, which calls order_total, which calls parse_quantity. int("three") fails there, and the ValueError travels back down through each caller. With no try anywhere, the program stops with a traceback.')
    d.title("An exception travels down the call stack")
    d.box(200, 74, 260, 60, '`parse_quantity("three")`\n`int(text)` fails here', tone="red", size=14)
    d.box(200, 146, 260, 50, '`order_total(80, "three")`', size=14)
    d.box(200, 208, 260, 50, "`checkout(cart)`", size=14)
    d.box(200, 270, 260, 50, "`<module>`", size=14)
    d.arrow((160, 316), (160, 84))
    d.text(146, 200, "Calls", size=14, anchor="end")
    d.arrow((500, 84), (500, 384), (464, 384), dashed=True)
    d.text(516, 200, "`ValueError`\ntravels back\ndown", size=14, anchor="start")
    d.arrow((330, 322), (330, 352))
    d.box(200, 356, 260, 56, "No `try`, so Python stops\nand prints a traceback", size=14, tone="yellow")
    return d


@diagram("day-10-*", "## 7. Raising Exceptions")
def raise_guard():
    d = D("raise-guard", 720, 380, "withdraw checks amount > balance first. If it is true, raise ValueError stops the function with the message Insufficient balance. If not, it returns balance minus amount: withdraw(1000, 300) gives 700, while withdraw(1000, 5000) raises.")
    d.title("`raise` stops bad data at the door")
    d.box(230, 60, 260, 44, "`withdraw(balance, amount)`", r=22, tone="blue", size=15)
    d.arrow((360, 106), (360, 128))
    d.diamond(360, 170, 250, 80, "`amount > balance`")
    d.arrow((235, 170), (175, 170), (175, 226))
    d.text(205, 156, "yes", size=13)
    d.arrow((485, 170), (545, 170), (545, 226))
    d.text(515, 156, "no", size=13)
    d.box(40, 230, 270, 70, "`raise ValueError(...)`\nInsufficient balance", tone="red", size=14)
    d.box(410, 230, 270, 70, "`return balance - amount`\n`1000 - 300 = 700`", tone="green", size=14)
    d.text(175, 322, "`withdraw(1000, 5000)`", size=14)
    d.text(545, 322, "`withdraw(1000, 300)`", size=14)
    d.text(360, 358, "The caller cannot miss a raised error", size=14)
    return d


# ------------------------------------------------------------------ Day 11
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
            d.box(x - 8, y - 14, len(name) * c + 16, 28, tone="yellow", r=0)
        d.text(x, y, f"`{name}`", size=14, anchor="start")
    d.box(340, 66, 360, 100, tone="gray")
    d.text(520, 88, "Absolute path", size=16)
    d.text(520, 116, "`C:\\Users\\...\\orders.csv`", size=14)
    d.text(520, 144, "Starts at the drive", size=13)
    d.box(340, 186, 360, 110, tone="gray")
    d.text(520, 208, "Relative path", size=16)
    d.text(520, 236, "`sample-files/orders.csv`", size=14)
    d.text(520, 270, "Starts from the folder\nthe terminal is in", size=13, lh=18)
    d.box(390, 316, 260, 38, "Safest: `Path(__file__).parent`", tone="green", size=14)
    return d


@diagram("day-11-*", "## 3. Opening a File: `open()`, Modes and the `with` Statement")
def with_open():
    d = D("with-open", 720, 250, "The with statement opens a file, lets you read or write it, then closes it automatically, even if an error happens in the middle.")
    d.title("`with open()` closes the file for you")
    d.box(30, 100, 170, 64, "Open the file\n`open(path)`", tone="blue")
    d.box(270, 100, 180, 64, "Read or write\n`f.read()`", tone="orange")
    d.box(520, 100, 170, 64, "Close the file\nautomatically", tone="green")
    d.arrow((202, 132), (267, 132))
    d.arrow((452, 132), (517, 132))
    d.hbracket(30, 690, 88, "`with open(path) as f:`", down=False, size=15)
    d.text(360, 205, "Closes even when an error happens inside", size=14)
    return d


@diagram("day-11-*", "## 5. Writing and Appending")
def file_modes():
    d = D("file-modes", 720, 350, 'todo.txt holds three lines. Opening it with mode "a" keeps them and adds Call the bank at the end. Opening it with mode "w" wipes the old lines, leaving only Call the bank.')
    d.title('Mode `"a"` adds, mode `"w"` wipes')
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
    d.text(565, 198, "Old lines kept", size=13)
    d.arrow((254, 160), (434, 130))
    d.text(330, 122, '`"a"` append', size=14)
    # write
    d.box(440, 248, 250, 50)
    d.box(448, 260, 234, 26, tone="green", r=0)
    d.text(456, 273, "`Call the bank`", size=13, anchor="start")
    d.box(440, 306, 250, 30, "Old lines are gone", tone="red", size=13)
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
    d = D("import-module", 720, 300, "The math module holds sqrt(), pi and ceil(). The line import math brings the module into your program, which then calls math.sqrt(144) and gets 12.0.")
    d.title("`import` loads a module")
    d.box(40, 66, 230, 186, dashed=True, tone="gray")
    d.text(155, 88, "`math` module", size=15)
    d.box(70, 108, 170, 34, "`sqrt()`", tone="yellow", size=14)
    d.box(70, 152, 170, 34, "`pi`", size=14)
    d.box(70, 196, 170, 34, "`ceil()`", size=14)
    d.arrow((282, 160), (428, 160))
    d.text(355, 142, "`import math`", size=14)
    d.box(440, 66, 250, 186)
    d.text(565, 88, "Your program", size=15)
    d.text(458, 126, "`import math`", size=14, anchor="start")
    d.text(458, 156, "`print(math.sqrt(144))`", size=14, anchor="start")
    d.box(456, 190, 218, 36, "Output: `12.0`", tone="green", size=14)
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
    d = D("class-objects", 720, 330, "A class is a blueprint. The BankAccount class describes owner, balance and deposit. Three objects made from it each hold their own data: Asha with 5000, Ravi with 1200 and Meera with 800.")
    d.title("One class, many objects")
    d.box(220, 58, 280, 104, "`class BankAccount`\nowner, balance\n`deposit()`", tone="purple")
    d.text(520, 110, "The blueprint", anchor="start", size=14)
    people = [("Asha", "5000"), ("Ravi", "1200"), ("Meera", "800")]
    for i, (nm, bal) in enumerate(people):
        x = 40 + i * 230
        d.arrow((360, 164), (x + 95, 218))
        d.box(x, 220, 190, 70, f'`owner = "{nm}"`\n`balance = {bal}`', tone="green")
    d.text(360, 312, "Objects: each holds its own data", size=14)
    return d


@diagram("day-13-*", "## 3. `__init__` and `self`: Giving Each Object Its Data")
def metro_card():
    d = D("metro-card", 720, 340, 'The MetroCard class builds two objects: MetroCard("Riya", 200) gives riya_card with owner Riya and balance 200, and MetroCard("Arjun", 50) gives arjun_card with owner Arjun and balance 50. Inside __init__, self is the object being built.')
    d.title("One class, many objects")
    d.box(230, 62, 260, 70, "`class MetroCard`\n`__init__(self, owner, balance)`", size=14, tone="purple")
    d.arrow((300, 134), (190, 196))
    d.arrow((420, 134), (530, 196))
    d.text(214, 152, '`MetroCard("Riya", 200)`', size=14, anchor="end")
    d.text(506, 152, '`MetroCard("Arjun", 50)`', size=14, anchor="start")
    for x, var, owner, bal in ((70, "riya_card", '"Riya"', 200), (410, "arjun_card", '"Arjun"', 50)):
        d.box(x, 200, 240, 92, tone="green")
        d.text(x + 120, 222, f"`{var}`", size=15)
        d.text(x + 120, 250, f"`.owner = {owner}`", size=14)
        d.text(x + 120, 272, f"`.balance = {bal}`", size=14)
    d.text(360, 318, "Inside `__init__`, `self` is the object being built", size=14)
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
    d = D("inheritance", 720, 300, "Inheritance. SavingsAccount and CurrentAccount are both kinds of Account. They inherit deposit and withdraw from Account and add their own features: interest for savings, an overdraft limit for current.")
    d.title("A child class is a kind of its parent")
    d.box(250, 60, 220, 74, "`Account`\n`deposit()` `withdraw()`", tone="purple")
    d.box(60, 200, 240, 74, "`SavingsAccount`\n+ `add_interest()`")
    d.box(420, 200, 240, 74, "`CurrentAccount`\n+ overdraft limit")
    d.arrow((180, 198), (180, 166), (330, 166), (330, 137))
    d.arrow((540, 198), (540, 166), (390, 166), (390, 137))
    d.text(360, 186, "is a", size=13)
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
    d = D("http", 720, 280, "Your Python program is the client. It sends an HTTP request, GET /weather?city=Pune, to a server. The server sends back a response with status 200 OK and JSON data.")
    d.title("Request out, response back")
    d.circle(120, 150, 72, "Client\n`your code`", tone="blue")
    d.box(540, 85, 140, 130, "Server\n`api`", tone="orange")
    d.arrow((198, 118), (535, 118))
    d.arrow((535, 186), (198, 186))
    d.text(366, 100, "Request: `GET /weather?city=Pune`", size=14)
    d.text(366, 206, "Response: `200 OK` + JSON", size=14)
    d.text(360, 258, "Every API call is this round trip", size=14)
    return d


@diagram("day-15-*", "## 2. Anatomy of a URL")
def url():
    d = D("url", 720, 190, "The parts of a URL: the scheme https, the host api.example.com, the path /v1/weather, and the query string city=Pune&units=metric after the question mark.")
    d.title("The parts of a URL")
    s = "https://api.example.com/v1/weather?city=Pune&units=metric"
    size = 20
    c = cw(size)
    x0 = (720 - len(s) * c) / 2
    d.text(x0, 95, f"`{s}`", anchor="start", size=size)
    parts = [("scheme", 0, 5, None), ("host", 8, 23, "blue"), ("path", 23, 34, "purple"), ("query", 35, len(s), "yellow")]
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
    d = D("tdd", 720, 340, "The test-driven development cycle. Red: write a test that fails. Green: write just enough code to pass it. Refactor: clean the code while the test stays green. Then repeat.")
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
    d = D("iterator-next", 720, 330, "For payments = [250, 1200, 75], each call to next(iterator) takes one item: 250, then 1200, then 75. A fourth call finds nothing left and raises StopIteration.")
    d.title("`next()` takes one item at a time")
    vals = ["250", "1200", "75", None]
    d.text(108, 93, "`payments`", size=15, anchor="end")
    d.text(108, 180, "Call", size=14, anchor="end")
    d.text(108, 262, "Gives", size=14, anchor="end")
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
    d.text(360, 310, "`StopIteration` means the items have run out", size=14)
    return d


@diagram("day-17-*", "## 4. Generator Functions")
def yield_pause():
    d = D("yield-pause", 720, 340, "order_stages() has three yield lines. Each next(tracker) runs the body down to the next yield, hands out its value (Placed, then Preparing, then Out for delivery) and pauses there until the next call.")
    d.title("`yield` hands out a value and pauses")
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
    d = D("lazy-memory", 720, 320, "The list squares_list makes and stores all one million values at once and takes 8,448,728 bytes. The generator squares_gen is a small recipe that makes one value only when asked and takes 200 bytes.")
    d.title("A list stores all, a generator waits")
    d.text(180, 74, "`squares_list`", size=15)
    for r in range(8):
        for c in range(12):
            d.box(60 + c * 20, 94 + r * 18, 20, 18, fill=True, r=0)
    d.text(180, 262, "Makes and stores every value now", size=13)
    d.box(100, 276, 160, 32, "`8,448,728` bytes", tone="red", size=15)
    d.line((360, 62), (360, 300), dashed=True)
    d.text(540, 74, "`squares_gen`", size=15)
    d.box(460, 96, 160, 70, "Recipe\n`n * n`", tone="orange")
    d.arrow((540, 170), (540, 206))
    d.text(554, 188, "When asked", size=13, anchor="start")
    d.box(510, 210, 60, 30, "`0`", tone="green", size=14)
    d.text(540, 262, "One value at a time", size=13)
    d.box(470, 276, 140, 32, "`200` bytes", tone="green", size=15)
    return d


@diagram("day-17-*", "## 7. Generator Pipelines")
def gen_pipeline():
    d = D("gen-pipeline", 720, 250, "A generator pipeline. Lines flow one at a time from read_lines, through only_errors, through parse, into the final count. The whole file is never held in memory.")
    d.title("A pipeline passes one item at a time")
    stages = ["`read_lines()`", "`only_errors()`", "`parse()`", "`Counter`"]
    tones = ["blue", "orange", "orange", "green"]
    for i, (s, t) in enumerate(zip(stages, tones)):
        x = 20 + i * 178
        d.box(x, 95, 150, 60, s, tone=t)
        if i < 3:
            d.arrow((x + 152, 125), (x + 175, 125))
    d.text(360, 200, "Memory holds one line, not the whole file", size=14)
    return d


@diagram("day-17-*", "## 10. Decorators")
def decorator():
    d = D("decorator", 720, 300, "A decorator wraps a function. @timer adds code before the call, starting a clock, and after it, printing the time taken. The original function inside is unchanged.")
    d.title("A decorator wraps a function")
    d.box(150, 60, 420, 210, None, tone="orange")
    d.text(170, 82, "`@timer` wrapper", anchor="start", size=15)
    d.box(210, 125, 300, 70, "`load_data()`\nyour function, unchanged", tone="blue")
    d.text(360, 108, "Before: start the clock", size=13)
    d.text(360, 222, "After: print the time taken", size=13)
    return d
