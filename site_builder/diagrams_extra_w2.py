"""More lesson diagrams for Week 2 (Days 8-14), added to explain each topic step by step.

Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output;
yellow = the one thing to look at; red = errors, removed; purple = classes, types, structure;
orange = a step or action; gray = neutral containers. At most three tones per diagram.

When two diagrams share a heading, the one registered LAST appears FIRST in the lesson.
"""
from site_builder.diagrams import D, diagram


def cw(size):
    """Width of one monospace character drawn by D.text at this size."""
    return 0.6 * (size - 1.5)


class CodeLine:
    """One line of code drawn in pieces split at the character indexes in cuts, with a small gap
    at each cut, so highlight boxes and brackets around a piece never touch its neighbours,
    whichever monospace font the browser uses. start(i)/end(i) give the x of a piece's edges."""

    def __init__(self, code, size, cuts, gap=8, width=720, x0=None):
        self.code, self.size, self.cuts, self.gap = code, size, sorted(cuts), gap
        self.c = cw(size) * 1.04
        total = len(code) * self.c + gap * len(self.cuts)
        self.x0 = (width - total) / 2 if x0 is None else x0

    def start(self, i):
        return self.x0 + i * self.c + self.gap * sum(1 for k in self.cuts if k <= i)

    def end(self, i):
        return self.x0 + i * self.c + self.gap * sum(1 for k in self.cuts if k < i)

    def span(self, word):
        a = self.code.index(word)
        return self.start(a), self.end(a + len(word))

    def draw(self, d, y):
        edges = [0] + self.cuts + [len(self.code)]
        for a, b in zip(edges, edges[1:]):
            if self.code[a:b].strip():
                d.text((self.start(a) + self.end(b)) / 2, y, f"`{self.code[a:b]}`", size=self.size)


# ------------------------------------------------------------------ Day 8
@diagram("day-08-*", "## 1. Why Functions Exist")
def dry_gst():
    d = D("dry-gst", 720, 350, "Left, without a function: the GST rule is copied three times, as laptop + laptop * 0.18, phone + phone * 0.18 and earbuds + earbuds * 0.18, so a new rate means editing three lines. Right, with a function: the rule is written once in def price_with_gst(price): return price + price * 0.18, and the calls price_with_gst(50000), price_with_gst(18000) and price_with_gst(2500) give Rs. 59000.00, Rs. 21240.00 and Rs. 2950.00, so a new rate means editing one line.")
    d.title("Write the rule once, call it many times")
    d.line((360, 62), (360, 330), dashed=True)
    d.text(180, 72, "Without a function", size=15)
    for i, name in enumerate(("laptop", "phone", "earbuds")):
        d.box(40, 96 + i * 62, 280, 44, f"`{name} + {name} * 0.18`", size=14, tone="gray")
    d.text(180, 316, "New rate? Edit 3 lines", size=14)
    d.text(540, 72, "With a function", size=15)
    d.box(385, 92, 315, 62, tone="blue")
    d.text(400, 111, "`def price_with_gst(price):`", size=14, anchor="start")
    d.text(400, 137, "`    return price + price * 0.18`", size=14, anchor="start")
    for i, (arg, out) in enumerate((("50000", "59000.00"), ("18000", "21240.00"), ("2500", "2950.00"))):
        y = 172 + i * 46
        d.box(385, y, 190, 36, f"`price_with_gst({arg})`", size=13)
        d.arrow((577, y + 18), (593, y + 18))
        d.box(596, y, 104, 36, f"`Rs. {out}`", size=13, tone="green")
    d.text(540, 316, "New rate? Edit 1 line", size=14)
    return d


@diagram("day-08-*", "## 4. Returning Values")
def early_return():
    d = D("early-return", 720, 440, "The path through delivery_fee(order_total, distance_km). First check: order_total >= 499. If yes, return 0, as for delivery_fee(650, 10). If no, second check: distance_km <= 3. If yes, return 30, as for delivery_fee(200, 2). If no, return 30 + (distance_km - 3) * 8, which gives 62 for delivery_fee(200, 7). Each return ends the function at once.")
    d.title("Each `return` ends the function at once")
    d.box(70, 60, 300, 38, "`delivery_fee(order_total, distance_km)`", size=13, tone="blue")
    d.arrow((220, 100), (220, 118))
    d.text(556, 112, "Example calls", size=13, anchor="start")
    d.diamond(220, 158, 250, 76, "`order_total >= 499`?", size=14)
    d.arrow((345, 158), (396, 158))
    d.text(370, 144, "yes", size=13)
    d.box(400, 136, 140, 44, "`return 0`", size=14, tone="green")
    d.text(556, 158, "`(650, 10)` gives `0`", size=14, anchor="start")
    d.arrow((220, 196), (220, 226))
    d.text(232, 211, "no", size=13, anchor="start")
    d.diamond(220, 266, 250, 76, "`distance_km <= 3`?", size=14)
    d.arrow((345, 266), (396, 266))
    d.text(370, 252, "yes", size=13)
    d.box(400, 244, 140, 44, "`return 30`", size=14, tone="green")
    d.text(556, 266, "`(200, 2)` gives `30`", size=14, anchor="start")
    d.arrow((220, 304), (220, 334))
    d.text(232, 319, "no", size=13, anchor="start")
    d.box(60, 338, 320, 44, "`return 30 + (distance_km - 3) * 8`", size=14, tone="green")
    d.line((382, 360), (548, 360), dashed=True)
    d.text(556, 360, "`(200, 7)` gives `62`", size=14, anchor="start")
    d.text(360, 414, "Lines after a `return` that ran are never reached", size=14)
    return d


@diagram("day-08-*", "## 4. Returning Values")
def call_return():
    d = D("call-return", 720, 316, "What happens in room = rectangle_area(4, 5). 1: execution moves into the function body, with width bound to 4 and height bound to 5. 2: return width * height sends 20 back to the line that made the call, and the call is replaced by its value, so the line becomes room = 20. Then print(room) prints 20.")
    d.title("A call runs the body; `return` sends a value back")
    d.text(60, 80, "`def rectangle_area(width, height):`", size=15, anchor="start")
    d.text(60, 112, "`    return width * height`", size=15, anchor="start")
    room = CodeLine("room = rectangle_area(4, 5)", 15, (7, 27), gap=10, x0=60)
    a, b = room.span("rectangle_area(4, 5)")
    d.box(a - 4, 176, b - a + 8, 28, tone="yellow", r=4)
    room.draw(d, 190)
    d.text(60, 220, "`print(room)`", size=15, anchor="start")
    d.arrow((b + 8, 190), (430, 190), (430, 96), (352, 96))
    d.text(442, 146, "1", size=16, anchor="start")
    d.arrow((282, 112), (390, 112), (390, 150), ((a + b) / 2, 150), ((a + b) / 2, 172))
    d.text(376, 132, "2", size=16, anchor="end")
    d.text(480, 100, "1  The body runs with\n`width = 4`, `height = 5`", size=13, anchor="start")
    d.text(480, 170, "2  `return` sends `20` back\nto the line that called", size=13, anchor="start")
    d.box(60, 252, 600, 44, "The call is replaced by its value: `room = 20`, and `print(room)` shows `20`", size=13, tone="green")
    return d


@diagram("day-08-*", "## 8. Scope: Local and Global Variables")
def shadow_local():
    d = D("shadow-local", 720, 310, 'Two variables with the same name. The global scope holds balance = 500. Inside show_balance(), the line balance = 0 creates a separate local variable, so the function prints Inside: 0 while the global balance is untouched and the last line prints Outside: 500.')
    d.title("Same name, two different variables")
    d.box(20, 58, 680, 210)
    d.text(40, 82, "Global scope", size=14, anchor="start")
    d.box(50, 112, 200, 44, "`balance = 500`", size=15, tone="blue")
    d.arrow((150, 158), (150, 198))
    d.box(50, 202, 200, 44, "`Outside: 500`", size=15, tone="green")
    d.box(320, 92, 360, 160, tone="yellow")
    d.text(336, 114, "Local scope of `show_balance()`", size=14, anchor="start")
    d.box(400, 132, 200, 44, "`balance = 0`", size=15, tone="blue")
    d.arrow((500, 178), (500, 198))
    d.box(400, 202, 200, 40, "`Inside: 0`", size=15, tone="green")
    d.text(360, 290, "`balance = 0` inside made a new local name; the global stayed `500`", size=14)
    return d


@diagram("day-08-*", "## 8. Scope: Local and Global Variables")
def local_lifetime():
    d = D("local-lifetime", 720, 320, "Three moments of cart_total([120, 80, 40]). Before the call, the names prices and total do not exist. During the call, a fresh local scope holds prices = [120, 80, 40] and total = 240. After the call returns, the local names are gone: the result 240 came out through return, and print(total) outside raises NameError.")
    d.title("Local variables live only during the call")
    for x, head in ((20, "Before the call"), (266, "During the call"), (512, "After it returns")):
        d.box(x, 62, 196, 220)
        d.text(x + 98, 84, head, size=14)
    d.text(118, 172, "No `prices`,\nno `total`\nyet", size=14, lh=24)
    d.box(276, 106, 176, 100, tone="yellow")
    d.text(286, 136, "`prices = [120, 80, 40]`", size=13, anchor="start")
    d.text(286, 174, "`total = 240`", size=13, anchor="start")
    d.text(364, 240, "Made fresh for\nthis one call", size=13)
    d.box(522, 106, 176, 40, "`total`: gone", size=14, dashed=True)
    d.box(522, 158, 176, 48, "`240` came out\nthrough `return`", size=13, tone="green")
    d.box(522, 218, 176, 50, "`print(total)`\n`NameError`", size=13, tone="red")
    d.arrow((218, 172), (264, 172))
    d.text(241, 156, "call", size=12)
    d.arrow((464, 172), (510, 172))
    d.text(487, 156, "`return`", size=12)
    d.text(360, 302, "The only way out is the return value", size=14)
    return d


# ------------------------------------------------------------------ Day 9
@diagram("day-09-*", "## 3. Unpacking Arguments in a Call")
def unpack_call():
    d = D("unpack-call", 720, 330, 'Argument unpacking in a call. With size = (4, 5), rectangle_area(*size) spreads the tuple so width = 4 and height = 5, and the result is 20: the same call as rectangle_area(4, 5). With settings = {"width": 3, "height": 7}, rectangle_area(**settings) matches each key to the parameter of the same name, so width = 3 and height = 7, and the result is 21.')
    d.title("`*` and `**` spread values into a call")
    # row 1: a tuple
    d.text(90, 80, "`size = (4, 5)`", size=14)
    for i, v in enumerate("45"):
        d.box(40 + i * 50, 98, 50, 44, f"`{v}`", r=0, size=16, tone="blue")
    d.arrow((144, 120), (224, 120))
    d.text(184, 104, "`*size`", size=13)
    d.box(228, 98, 130, 44, "`width = 4`", size=14, tone="yellow")
    d.box(366, 98, 130, 44, "`height = 5`", size=14, tone="yellow")
    d.arrow((500, 120), (556, 120))
    d.box(560, 98, 80, 44, "`20`", size=16, tone="green")
    d.text(362, 168, "Same as `rectangle_area(4, 5)`", size=14)
    # row 2: a dict
    d.line((20, 196), (700, 196), dashed=True)
    d.text(90, 220, "`settings`", size=14)
    d.box(30, 236, 120, 56, tone="blue")
    d.text(38, 252, '`{"width": 3,`', size=13, anchor="start")
    d.text(38, 276, '` "height": 7}`', size=13, anchor="start")
    d.arrow((154, 264), (224, 264))
    d.text(189, 248, "`**settings`", size=12)
    d.box(228, 242, 130, 44, "`width = 3`", size=14, tone="yellow")
    d.box(366, 242, 130, 44, "`height = 7`", size=14, tone="yellow")
    d.arrow((500, 264), (556, 264))
    d.box(560, 242, 80, 44, "`21`", size=16, tone="green")
    d.text(362, 312, "Same as `rectangle_area(width=3, height=7)`", size=14)
    return d


@diagram("day-09-*", "## 4. Keyword-Only and Positional-Only Parameters")
def param_zones():
    d = D("param-zones", 720, 360, 'The parameter list def function(positional_only, /, normal, *, keyword_only): has three zones. Parameters before / can only be passed by position, parameters between / and * can be passed either way, and parameters after * must be passed by name. So square(4) gives 16 but square(n=4) raises TypeError, and transfer(500, to="Riya") works but transfer(500, "Riya") raises TypeError.')
    d.title("`/` and `*` split the parameters into zones")
    code = "def function(positional_only, /, normal, *, keyword_only):"
    words = ("positional_only", "normal", "keyword_only")
    line = CodeLine(code, 18, [k for w in words for k in (code.index(w), code.index(w) + len(w))])
    span = line.span
    for word, tone in zip(words, ("blue", None, "yellow")):
        a, b = span(word)
        d.box(a - 3, 70, b - a + 6, 34, tone=tone, r=4)
    line.draw(d, 87)
    for word, label in (("positional_only", "By position only\n(before `/`)"), ("normal", "Either way"), ("keyword_only", "By name only\n(after `*`)")):
        a, b = span(word)
        d.hbracket(a, b, 110, None)
        d.text((a + b) / 2, 150, label, size=13)
    d.line((20, 188), (700, 188), dashed=True)
    d.text(185, 212, "`def square(n, /):`", size=14)
    d.box(30, 232, 310, 40, "`square(4)` gives `16`", size=14, tone="green")
    d.box(30, 284, 310, 40, "`square(n=4)`: `TypeError`", size=14, tone="red")
    d.text(535, 212, '`def transfer(amount, *, to, note=""):`', size=13)
    d.box(380, 232, 310, 40, '`transfer(500, to="Riya")` works', size=13, tone="green")
    d.box(380, 284, 310, 40, '`transfer(500, "Riya")`: `TypeError`', size=13, tone="red")
    return d


@diagram("day-09-*", "## 5. The Mutable Default Argument Bug")
def mutable_default():
    d = D("mutable-default", 720, 390, 'With def add_to_cart(item, cart=[]), Python makes one default list when the def line runs. add_to_cart("rice"), add_to_cart("dal") and add_to_cart("ghee") all append to that same list, which grows to [\'rice\', \'dal\', \'ghee\']. The fix uses cart=None and creates cart = [] inside the body, so add_to_cart("rice") gives [\'rice\'] and add_to_cart("dal") gives [\'dal\'].')
    d.title("One default list, shared by every call")
    d.text(30, 70, "With `cart=[]`", size=15, anchor="start")
    for i, item in enumerate(("rice", "dal", "ghee")):
        y = 88 + i * 46
        d.box(30, y, 220, 38, f'`add_to_cart("{item}")`', size=14, tone="blue")
        d.arrow((252, y + 19), (396, 126 + i * 12))
    d.text(545, 98, "One list, made once at `def`", size=13)
    d.box(400, 114, 290, 50, "`['rice', 'dal', 'ghee']`", size=15, tone="red")
    d.text(545, 184, "Every call appends to it", size=13)
    d.line((20, 238), (700, 238), dashed=True)
    d.text(30, 262, "Fixed: `cart=None`, then `cart = []` inside", size=15, anchor="start")
    for i, (item, out) in enumerate((("rice", "['rice']"), ("dal", "['dal']"))):
        y = 282 + i * 48
        d.box(30, y, 220, 38, f'`add_to_cart("{item}")`', size=14, tone="blue")
        d.arrow((252, y + 19), (296, y + 19))
        d.box(300, y, 130, 38, f"`{out}`", size=14, tone="green")
    d.text(470, 330, "A new list\non every call", size=14, anchor="start")
    return d


@diagram("day-09-*", "## 7. Functions Are Objects")
def func_objects():
    d = D("func-objects", 720, 370, 'Functions are objects. The names add and operation both refer to the same function object, which returns a + b. The name subtract refers to a second function object, which returns a - b. The dictionary operations maps the key "+" to the add function and "-" to the subtract function. So operation(10, 4) gives 14 and operations["-"](10, 4) gives 6.')
    d.title("Names point to function objects")
    d.box(40, 66, 140, 38, "`add`", r=19, size=15, tone="blue")
    d.box(40, 116, 140, 38, "`operation`", r=19, size=15, tone="blue")
    d.box(40, 214, 140, 38, "`subtract`", r=19, size=15, tone="blue")
    d.box(270, 80, 200, 64, "function\n`return a + b`", size=14, tone="purple")
    d.box(270, 200, 200, 64, "function\n`return a - b`", size=14, tone="purple")
    d.arrow((182, 85), (266, 104))
    d.arrow((182, 135), (266, 120))
    d.arrow((182, 233), (266, 232))
    d.box(540, 96, 160, 150)
    d.text(620, 118, "`operations`", size=14)
    d.text(570, 162, '`"+"`', size=15, anchor="start")
    d.text(570, 212, '`"-"`', size=15, anchor="start")
    d.arrow((564, 162), (474, 122))
    d.arrow((564, 212), (474, 226))
    d.text(360, 300, "`operation(10, 4)` gives `14`", size=14)
    d.text(360, 326, '`operations["-"](10, 4)` gives `6`', size=14)
    d.text(360, 352, "No `()`: just the name. With `()`: a call", size=13)
    return d


@diagram("day-09-*", "## 12. Dictionary and Set Comprehensions")
def dict_comp():
    d = D("dict-comp", 720, 378, "Reading the dict comprehension {item: price * 0.9 for item, price in menu.items()}. item is the key, price * 0.9 is the value, and for item, price in menu.items() takes each pair from menu. It turns chai 20, samosa 15, thali 180 and lassi 60 into chai 18.0, samosa 13.5, thali 162.0 and lassi 54.0.")
    d.title("Reading a dict comprehension")
    code = "{item: price * 0.9 for item, price in menu.items()}"
    line = CodeLine(code, 18, (1, 5, 7, 18, 19))
    for a, b, tone in ((1, 5, "blue"), (7, 18, "yellow")):
        d.box(line.start(a) - 3, 72, line.end(b) - line.start(a) + 6, 32, tone=tone, r=4)
    line.draw(d, 88)
    d.hbracket(line.start(1), line.end(5), 110, "Key", size=14)
    d.hbracket(line.start(7), line.end(18), 110, "Value", size=14)
    d.hbracket(line.start(19), line.end(50), 110, "Each pair from `menu`", size=14)
    d.text(190, 172, "`menu`", size=14)
    d.text(530, 172, "`discounted`", size=14)
    before = (('"chai": 20', "'chai': 18.0"), ('"samosa": 15', "'samosa': 13.5"),
              ('"thali": 180', "'thali': 162.0"), ('"lassi": 60', "'lassi': 54.0"))
    for i, (a, b) in enumerate(before):
        y = 190 + i * 44
        d.box(100, y, 180, 36, f"`{a}`", size=14)
        d.arrow((284, y + 18), (436, y + 18))
        d.box(440, y, 180, 36, f"`{b}`", size=14, tone="green")
    d.text(360, 172, "`price * 0.9`", size=13)
    return d


# ------------------------------------------------------------------ Day 10
@diagram("day-10-*", "## 2. `try` and `except`")
def try_skip():
    d = D("try-skip", 720, 420, 'The same try statement run with two inputs. With text = "twenty": age = int(text) fails, so print(f"Age: {age}") is skipped, the except ValueError block runs, and the output is Enter the age as a number, for example 24. then Program continues. With text = "24": the whole try block runs, the except block is skipped, and the output is Age: 24 then Program continues.')
    d.title("When a line in `try` fails, the rest is skipped")
    code = ("try:", "    age = int(text)", '    print(f"Age: {age}")', "except ValueError:",
            '    print("Enter the age as a number, for example 24.")', 'print("Program continues.")')
    twenty = (("runs", "green"), ("fails", "red"), ("skipped", "gray"), ("matches", "green"), ("runs", "green"), ("runs", "green"))
    good = (("runs", "green"), ("runs", "green"), ("runs", "green"), ("skipped", "gray"), ("skipped", "gray"), ("runs", "green"))
    d.text(100, 72, '`text = "twenty"`', size=13)
    d.text(650, 72, '`text = "24"`', size=13)
    for i, line in enumerate(code):
        y = 100 + i * 32
        d.text(196, y, f"`{line}`", size=13, anchor="start")
        for x, (label, tone) in ((50, twenty[i]), (604, good[i])):
            d.box(x, y - 12, 96, 24, label, size=12, tone=tone, r=12)
    d.arrow((148, 132), (172, 132), (172, 196), (150, 196), dashed=True)
    d.text(36, 324, "Output", size=13, anchor="start")
    d.box(30, 336, 330, 60, tone="green")
    d.text(42, 354, "`Enter the age as a number, for example 24.`", size=12, anchor="start")
    d.text(42, 378, "`Program continues.`", size=12, anchor="start")
    d.text(386, 324, "Output", size=13, anchor="start")
    d.box(380, 336, 310, 60, tone="green")
    d.text(392, 354, "`Age: 24`", size=12, anchor="start")
    d.text(392, 378, "`Program continues.`", size=12, anchor="start")
    return d


@diagram("day-10-*", "## 3. Handling Several Exception Types")
def except_order():
    d = D("except-order", 720, 330, 'The loop runs three entries through the same try statement. ("1200", "4") raises nothing and prints Average: 300.0. ("1200", "zero") raises ValueError, which the first except clause matches, printing Not a number: \'zero\'. ("1200", "0") raises ZeroDivisionError, which skips the first clause and matches the second, printing The item count cannot be zero.')
    d.title("Python runs the first `except` that matches")
    for x, head in ((95, "Entry"), (323, "What happens"), (593, "Output")):
        d.text(x, 70, head, size=14)
    rows = (
        ('("1200", "4")', "No error:\nboth `except` clauses skipped", None, "Average: 300.0"),
        ('("1200", "zero")', "`ValueError`:\nthe first `except` matches", "red", "Not a number: 'zero'"),
        ('("1200", "0")', "`ZeroDivisionError`: skips\nthe first, the second matches", "red", "The item count cannot be zero."),
    )
    for i, (entry, what, tone, out) in enumerate(rows):
        y = 88 + i * 72
        d.box(20, y, 150, 54, f"`{entry}`", size=13, tone="blue")
        d.arrow((172, y + 27), (186, y + 27))
        d.box(190, y, 266, 54, what, size=13, tone=tone)
        d.arrow((458, y + 27), (472, y + 27))
        d.box(476, y, 234, 54, f"`{out}`", size=12, tone="green")
    d.text(360, 314, "Clauses are checked from top to bottom; the rest are skipped", size=13)
    return d


@diagram("day-10-*", "## 11. Exception Handling Guidelines")
def catch_family():
    d = D("catch-family", 720, 340, "except LookupError: catches LookupError and its subclasses KeyError and IndexError. ValueError and ZeroDivisionError are not subclasses of LookupError, so they are not caught. In the lesson, stock[orders[1]] raises KeyError 'sugar', which is caught and printed as Lookup failed: KeyError 'sugar'.")
    d.title("An `except` catches a class and all its subclasses")
    d.box(30, 58, 380, 216, dashed=True, tone="yellow")
    d.text(220, 82, "`except LookupError:` catches", size=15)
    d.box(145, 110, 150, 40, "`LookupError`", size=14)
    d.line((220, 152), (220, 172), (130, 172), (130, 196))
    d.line((220, 172), (310, 172), (310, 196))
    d.box(60, 198, 140, 40, "`KeyError`", size=14)
    d.box(240, 198, 140, 40, "`IndexError`", size=14)
    d.text(220, 258, "the class and its subclasses", size=13)
    d.text(565, 82, "Other exceptions", size=15)
    d.box(470, 110, 190, 40, "`ValueError`", size=14, tone="red")
    d.box(470, 166, 190, 40, "`ZeroDivisionError`", size=14, tone="red")
    d.text(565, 236, "Not subclasses of\n`LookupError`: not caught", size=13)
    d.box(70, 292, 580, 36, "`KeyError 'sugar'` is caught: `Lookup failed: KeyError 'sugar'`", size=13, tone="green")
    return d


@diagram("day-10-*", "## 6. How Exceptions Travel: The Call Stack")
def caught_in_loop():
    d = D("caught-in-loop", 720, 410, 'The fixed version of checkout. The loop calls order_total(80, "three"), which calls parse_quantity("three"), where int(text) raises ValueError. The exception propagates back to the loop, where try and except ValueError catch it. The output is 240, then Skipped item: quantity \'three\' is not a number, then 45: the loop continues with the next item.')
    d.title("A `try` in a caller handles the exception")
    d.box(170, 62, 280, 56, '`parse_quantity("three")`\n`int(text)` raises `ValueError`', size=14, tone="red")
    d.box(170, 130, 280, 44, '`order_total(80, "three")`', size=14)
    d.box(170, 186, 280, 56, "The `for` loop, with\n`try` / `except ValueError`", size=14, tone="yellow")
    d.arrow((140, 236), (140, 72))
    d.text(126, 154, "Calls", size=14, anchor="end")
    d.arrow((480, 90), (480, 214), (454, 214), dashed=True)
    d.text(496, 152, "`ValueError` passes\nback to the first\ncaller with a `try`", size=13, anchor="start")
    d.arrow((310, 244), (310, 270))
    d.box(110, 274, 400, 86, tone="green")
    d.text(126, 294, "`240`", size=13, anchor="start")
    d.text(126, 318, "`Skipped item: quantity 'three' is not a number`", size=13, anchor="start")
    d.text(126, 342, "`45`", size=13, anchor="start")
    d.text(360, 388, "The loop reports the bad item and continues", size=14)
    return d


@diagram("day-10-*", "## 8. Custom Exceptions")
def custom_hierarchy():
    d = D("custom-hierarchy", 720, 400, "A custom exception hierarchy for payments. PaymentError is a subclass of Exception, and InsufficientFundsError and DailyLimitError are subclasses of PaymentError. ValueError is a built-in subclass of Exception. With a balance of 5000: pay(5000, 500) raises nothing and prints Paid; pay(5000, 8000) raises InsufficientFundsError and prints Declined; pay(5000, 250000) raises DailyLimitError, caught by except PaymentError, and prints Blocked; pay(5000, -20) raises ValueError and prints Invalid.")
    d.title("A custom exception hierarchy")
    d.box(285, 56, 150, 38, "`Exception`", size=14, tone="gray")
    d.line((360, 96), (360, 112), (230, 112), (230, 128))
    d.line((360, 112), (545, 112), (545, 128))
    d.box(145, 130, 170, 38, "`PaymentError`", size=14, tone="purple")
    d.box(470, 130, 150, 38, "`ValueError`", size=14, tone="gray")
    d.text(545, 182, "built in", size=12)
    d.line((230, 170), (230, 186), (130, 186), (130, 202))
    d.line((230, 186), (345, 186), (345, 202))
    d.box(30, 204, 200, 38, "`InsufficientFundsError`", size=13, tone="purple")
    d.box(260, 204, 170, 38, "`DailyLimitError`", size=13, tone="purple")
    outs = ((130, "pay(5000, 8000)", "Declined"), (345, "pay(5000, 250000)", "Blocked"), (545, "pay(5000, -20)", "Invalid"))
    for x, call, word in outs:
        d.arrow((x, 244 if x != 545 else 194), (x, 276))
        d.box(x - 95, 280, 190, 50, f"`{call}`\nprints `{word}:`", size=13)
    d.box(20, 56, 180, 50, "`pay(5000, 500)`\nno error: `Paid`", size=13, tone="green")
    d.text(360, 366, "`except PaymentError` catches both of its subclasses", size=14)
    return d


@diagram("day-10-*", "## 9. Validating User Input")
def retry_loop():
    d = D("retry-loop", 720, 450, "How read_int keeps asking. Each pass reads text = input(prompt).strip(). If int(text) fails, the except ValueError block prints a message and continue goes back to ask again: this happens for twenty. If the number is outside minimum <= value <= maximum, a range message is printed and the loop asks again: this happens for 150. When both checks pass, return value ends the loop: this happens for 24.")
    d.title("Ask again until the input is valid")
    d.box(220, 58, 280, 42, "`text = input(prompt).strip()`", size=14, tone="blue")
    d.arrow((360, 102), (360, 124))
    d.diamond(360, 164, 240, 76, "`int(text)` works?", size=14)
    d.arrow((240, 164), (130, 164), (130, 196))
    d.text(186, 150, "no", size=13)
    d.box(30, 200, 200, 58, "`except ValueError:`\nmessage, `continue`", size=13, tone="red")
    d.text(120, 280, "typed `twenty`", size=13)
    d.arrow((360, 202), (360, 230))
    d.text(372, 216, "yes", size=13, anchor="start")
    d.diamond(360, 276, 320, 84, "`minimum <= value <= maximum`?", size=13)
    d.arrow((520, 276), (600, 276), (600, 244))
    d.text(560, 262, "no", size=13)
    d.box(500, 186, 200, 56, "range message,\nask again", size=13, tone="red")
    d.text(600, 300, "typed `150`", size=13)
    d.arrow((28, 229), (14, 229), (14, 79), (216, 79), dashed=True)
    d.arrow((600, 184), (600, 79), (504, 79), dashed=True)
    d.arrow((360, 320), (360, 350))
    d.text(372, 335, "yes", size=13, anchor="start")
    d.box(270, 354, 180, 44, "`return value`", size=14, tone="green")
    d.text(470, 376, "typed `24`", size=13, anchor="start")
    d.text(360, 428, "Only valid input can reach the `return`", size=14)
    return d


# ------------------------------------------------------------------ Day 11
@diagram("day-11-*", "## 1. Why Programs Need Files")
def memory_vs_disk():
    d = D("memory-vs-disk", 720, 300, "Memory and disk. While the program runs, its objects are held in memory (RAM), which is fast but volatile: it is released when the process ends. Files such as todo.txt, orders.csv and tasks.json are stored on disk, which is slower but persistent: they remain after the process ends and after a restart. The program writes data to a file to store it and reads the file to load it again.")
    d.title("Memory is volatile, disk is persistent")
    d.box(30, 62, 260, 150, tone="blue")
    d.text(160, 86, "Memory (RAM)", size=16)
    d.text(160, 140, "Objects of the running\nprogram, such as the\nlist being processed", size=13)
    d.box(430, 62, 260, 150, tone="gray")
    d.text(560, 86, "Disk", size=16)
    for i, name in enumerate(("todo.txt", "orders.csv", "tasks.json")):
        d.box(470, 104 + i * 34, 180, 28, f"`{name}`", size=13, r=2)
    d.arrow((294, 112), (426, 112))
    d.text(360, 98, "write (store)", size=13)
    d.arrow((426, 168), (294, 168))
    d.text(360, 154, "read (load)", size=13)
    d.text(160, 246, "Fast, but released\nwhen the process ends", size=13)
    d.text(560, 246, "Slower, but kept after the\nprocess ends and after a restart", size=13)
    return d


@diagram("day-11-*", "## 3. Opening a File: `open()`, Modes and the `with` Statement")
def cwd_relative():
    d = D("cwd-relative", 720, 320, 'The same line, open("orders.csv"), looks in different places depending on the folder the terminal is in. With the terminal in ...\\day-11-files\\my-code it looks for ...\\day-11-files\\my-code\\orders.csv. With the terminal in ...\\Learning-Python it looks for ...\\Learning-Python\\orders.csv. Path(__file__).parent is always the folder of the script itself, wherever the terminal is.')
    d.title("A relative path starts where the terminal is")
    d.text(140, 72, "Terminal is in", size=14)
    d.text(500, 72, '`open("orders.csv")` looks for', size=14)
    rows = (("...\\day-11-files\\my-code", "...\\day-11-files\\my-code\\orders.csv", "green"),
            ("...\\Learning-Python", "...\\Learning-Python\\orders.csv", "red"))
    for i, (term, target, tone) in enumerate(rows):
        y = 90 + i * 66
        d.box(30, y, 220, 46, f"`{term}`", size=13)
        d.arrow((252, y + 23), (296, y + 23))
        d.box(300, y, 400, 46, f"`{target}`", size=13, tone=tone)
    d.text(360, 228, "Same code, two different places: from the wrong folder, the file is not found", size=13)
    d.box(60, 252, 600, 52, "`Path(__file__).parent` is the script's own folder,\nwhichever folder the terminal is in", size=14, tone="yellow")
    return d


@diagram("day-11-*", "## 4. Reading Text Files")
def read_ways():
    d = D("read-ways", 720, 340, "todo.txt holds three lines, each ending in the newline character \\n. file.read() returns one string: 'Buy vegetables\\nPay electricity bill\\nRevise Day 10\\n'. A for loop over the file gives one line at a time instead, each still ending in \\n, and line.strip() removes it, giving 'Buy vegetables', 'Pay electricity bill' and 'Revise Day 10'.")
    d.title("Read it all at once, or line by line")
    d.box(20, 62, 210, 132, tone="gray")
    d.text(125, 82, "`todo.txt`", size=14)
    for i, t in enumerate(("Buy vegetables\\n", "Pay electricity bill\\n", "Revise Day 10\\n")):
        d.text(34, 112 + i * 28, f"`{t}`", size=12, anchor="start")
    d.text(480, 72, "`file.read()`: the whole file as one string", size=13)
    d.box(260, 88, 440, 36, "`'Buy vegetables\\nPay electricity bill\\nRevise Day 10\\n'`", size=12, tone="blue")
    d.arrow((232, 100), (256, 104))
    d.text(370, 160, "`for line in file:`", size=13)
    d.text(600, 160, "`line.strip()`", size=13)
    for i, t in enumerate(("Buy vegetables", "Pay electricity bill", "Revise Day 10")):
        y = 176 + i * 40
        d.box(260, y, 220, 32, f"`'{t}\\n'`", size=12, tone="blue")
        d.arrow((482, y + 16), (514, y + 16))
        d.box(518, y, 182, 32, f"`'{t}'`", size=12, tone="green")
    d.arrow((232, 170), (256, 192))
    d.text(360, 318, "`\\n` marks the end of each line; `strip()` removes it", size=13)
    return d


@diagram("day-11-*", "## 6. Character Encoding")
def encoding_bytes():
    d = D("encoding-bytes", 720, 342, "Encoding turns characters into bytes. The string Price: ₹250 has 11 characters. price_tag.encode(\"utf-8\") gives 13 bytes, because the rupee sign becomes three bytes, \\xe2\\x82\\xb9. Reading UTF-8 bytes back with encoding=\"utf-8\" gives Chai ₹20, but reading them with encoding=\"cp1252\" gives the garbled text Chai â‚¹20.")
    d.title("Text is stored as bytes")
    chars = list("Price: ") + ["₹"] + list("250")
    c0 = 360 - len(chars) * 40 / 2
    for i, ch in enumerate(chars):
        d.box(c0 + i * 40, 66, 40, 40, f"`{ch}`" if ch != " " else None, r=0, size=16, tone="yellow" if ch == "₹" else "blue")
    d.text(c0 - 12, 86, "11 characters", size=13, anchor="end")
    nbytes = list("Price: ") + ["\\xe2", "\\x82", "\\xb9"] + list("250")
    b0 = 360 - len(nbytes) * 40 / 2
    for i, ch in enumerate(nbytes):
        d.box(b0 + i * 40, 166, 40, 40, f"`{ch}`" if ch != " " else None, r=0, size=12 if len(ch) > 1 else 16,
              tone="yellow" if len(ch) > 1 else "blue")
    d.text(b0 - 12, 186, "13 bytes", size=13, anchor="end")
    rx = c0 + 7 * 40 + 20
    for k in range(3):
        d.line((rx, 108), (b0 + (7 + k) * 40 + 20, 164))
    d.text(492, 136, '`.encode("utf-8")`', size=13, anchor="start")
    d.line((20, 232), (700, 232), dashed=True)
    d.text(360, 256, "The same UTF-8 file, read back two ways", size=14)
    d.box(30, 276, 320, 48, '`encoding="utf-8"`: `Chai ₹20`', size=14, tone="green")
    d.box(370, 276, 320, 48, '`encoding="cp1252"`: `Chai â‚¹20`', size=14, tone="red")
    return d


@diagram("day-11-*", "## 10. Combined Example: A Sales Report")
def sales_pipeline():
    d = D("sales-pipeline", 720, 290, "The sales report pipeline. orders.csv is read by read_orders(), which converts quantity and price to int and adds amount. summarise() adds up revenue per category and per customer. The results are written to summary.json and category_report.csv, and the program prints 8 orders, total revenue Rs. 2384 and top customer Meera.")
    d.title("Read, convert, process, write")
    d.box(20, 92, 120, 60, "`orders.csv`", size=14, tone="blue")
    d.arrow((142, 122), (162, 122))
    d.box(166, 80, 170, 84, "`read_orders()`\nread rows, turn\n`quantity`, `price` into `int`", size=12)
    d.arrow((338, 122), (362, 122))
    d.box(366, 80, 174, 84, "`summarise()`\ntotals per category\nand per customer", size=12)
    d.arrow((542, 110), (558, 98))
    d.arrow((542, 134), (558, 146))
    d.box(560, 74, 145, 40, "`summary.json`", size=13, tone="green")
    d.box(560, 128, 145, 40, "`category_report.csv`", size=12, tone="green")
    for x, s in ((80, "Input"), (251, "Read, convert"), (453, "Process"), (632, "Write")):
        d.text(x, 192, s, size=14)
    d.text(360, 236, "Prints: 8 orders, revenue `Rs. 2384`, top customer `Meera`", size=13)
    d.text(360, 262, "Each function has one job, so each can be tested alone", size=13)
    return d


# ------------------------------------------------------------------ Day 12
@diagram("day-12-*", "## 1. Modules and the `import` Statement")
def import_forms():
    d = D("import-forms", 720, 320, "Three forms of import and the names each one gives you. import math gives the name math, so you write math.sqrt(81). from math import sqrt, ceil gives the names sqrt and ceil but not math, so you write sqrt(81). import statistics as stats gives the alias stats, so you write stats.mean(marks).")
    d.title("Which names does each `import` give you?")
    for x, head in ((150, "You write"), (395, "Names you get"), (600, "Then you call")):
        d.text(x, 70, head, size=14)
    rows = (("import math", ("math",), "math.sqrt(81)"),
            ("from math import sqrt, ceil", ("sqrt", "ceil"), "sqrt(81)"),
            ("import statistics as stats", ("stats",), "stats.mean(marks)"))
    for i, (code, names, use) in enumerate(rows):
        y = 88 + i * 66
        d.box(20, y, 260, 48, f"`{code}`", size=14, tone="blue")
        d.arrow((282, y + 24), (306, y + 24))
        w = 160 / len(names)
        for j, n in enumerate(names):
            d.box(312 + j * (w + 6), y + 4, w - 6 if len(names) > 1 else w, 40, f"`{n}`", r=20, size=15, tone="yellow")
        d.arrow((480, y + 24), (506, y + 24))
        d.box(510, y, 190, 48, f"`{use}`", size=14, tone="green")
    d.text(395, 302, "No `math` name with the second form", size=13)
    return d


@diagram("day-12-*", "## 5. Shadowing: Do Not Name Files After Modules")
def shadowing():
    d = D("shadowing", 720, 340, "Shadowing. A file named random.py in my-code runs import random. Python searches the script's own folder first, finds that same random.py, and stops, so random.randint raises AttributeError. The real random module in the standard library, which has randint, is never reached. Renaming the file, for example to dice_game.py, fixes it.")
    d.title("Your file hides the real module")
    d.box(20, 66, 200, 70, "`my-code/random.py`\n`import random`", size=14, tone="blue")
    d.arrow((222, 100), (262, 100))
    d.text(481, 64, "Python searches in order: the first match wins", size=13)
    d.box(266, 80, 430, 52, "1  The script's folder: `my-code/random.py`\nyour own file, which has no `randint`", size=13, tone="red")
    d.box(266, 146, 430, 52, "2  The standard library: the real `random`\nwith `randint`, never reached", size=13, dashed=True)
    d.box(266, 212, 430, 40, "3  `site-packages`: never reached", size=13, dashed=True)
    d.arrow((120, 138), (120, 160))
    d.box(20, 164, 200, 64, "`random.randint(1, 6)`\n`AttributeError`", size=13, tone="red")
    d.box(110, 278, 500, 44, "Fix: rename your file, for example to `dice_game.py`", size=14, tone="green")
    return d


@diagram("day-12-*", "## 6. Packages")
def package_tree():
    d = D("package-tree", 720, 360, "Reading from toolkit.money import format_rupees. toolkit is the package folder, which contains __init__.py, money.py and text.py. money is the file money.py inside it. format_rupees is the function defined in money.py. The folder toolkit sits next to main.py inside my-code.")
    d.title("A dot means \"inside\"")
    code = "from toolkit.money import format_rupees"
    line = CodeLine(code, 18, (5, 12, 13, 18, 26, 39), gap=6)
    for word, tone in (("toolkit", "purple"), ("money", "yellow"), ("format_rupees", "green")):
        a, b = line.span(word)
        d.box(a - 3, 66, b - a + 6, 34, tone=tone, r=4)
    line.draw(d, 83)
    for word, label in (("toolkit", "Package\n(a folder)"), ("money", "Module\n(a file)"), ("format_rupees", "A name\nin the file")):
        a, b = line.span(word)
        d.hbracket(a, b, 106, None)
        d.text((a + b) / 2, 142, label, size=13)
    d.box(30, 180, 660, 160, dashed=True)
    d.text(50, 200, "`my-code/`", size=14, anchor="start")
    d.box(60, 236, 130, 40, "`main.py`", size=14)
    d.box(230, 214, 440, 112, tone="purple")
    d.text(250, 234, "`toolkit/`", size=14, anchor="start")
    d.box(250, 254, 120, 40, "`__init__.py`", size=13)
    d.box(390, 248, 140, 64, tone="yellow")
    d.text(460, 266, "`money.py`", size=14)
    d.box(400, 280, 120, 26, "`format_rupees`", size=12, tone="green", r=2)
    d.box(550, 254, 100, 40, "`text.py`", size=13)
    d.text(310, 312, "makes it a package", size=11)
    return d


@diagram("day-12-*", "## 7. Third-Party Packages, PyPI and pip")
def pip_pypi():
    d = D("pip-pypi", 720, 320, "python -m pip install requests asks PyPI, the Python Package Index at pypi.org, for requests. pip downloads requests and the four packages it depends on, urllib3, idna, certifi and charset-normalizer, and installs all five into the site-packages folder of the python you ran.")
    d.title("pip fetches packages from PyPI")
    d.box(20, 86, 300, 48, "`python -m pip install requests`", size=14, tone="blue")
    d.arrow((322, 110), (478, 110))
    d.text(400, 96, "asks for", size=13)
    d.circle(540, 112, 56, "PyPI\n`pypi.org`", size=16, tone="gray")
    d.arrow((540, 170), (540, 200))
    d.text(556, 186, "downloads", size=13, anchor="start")
    d.box(350, 204, 360, 92, dashed=True)
    d.box(362, 214, 120, 32, "`requests`", size=13, tone="yellow")
    d.box(492, 214, 100, 32, "`urllib3`", size=13)
    d.box(602, 214, 96, 32, "`idna`", size=13)
    d.box(362, 254, 120, 32, "`certifi`", size=13)
    d.box(492, 254, 206, 32, "`charset-normalizer`", size=13)
    d.arrow((348, 250), (300, 250))
    d.box(20, 216, 276, 68, "the `site-packages` folder\nof the `python` you ran", size=14, tone="green")
    d.text(360, 312, "`requests` needs 4 other packages, so pip installs all 5", size=13)
    return d


@diagram("day-12-*", "## 8. Virtual Environments")
def venv_activate():
    d = D("venv-activate", 720, 340, "What activating .venv changes. Before activation, the prompt has no prefix, python is the global Python on your computer, and packages install into its shared site-packages. After .venv\\Scripts\\Activate.ps1, the prompt starts with (.venv), python means .venv\\Scripts\\python.exe, and packages install into .venv\\Lib\\site-packages, for this project only. sys.prefix ends in .venv when it is active.")
    d.title("Activating `.venv` switches which Python runs")
    d.line((360, 60), (360, 300), dashed=True)
    for x, head, prompt, py, pkgs, tone in (
            (190, "Not active", "PS C:\\...\\Learning-Python>", "the global Python\non your computer", "its `site-packages`,\nshared by every project", "gray"),
            (540, "After `Activate.ps1`", "(.venv) PS C:\\...\\Learning-Python>", "`.venv\\Scripts\\python.exe`", "`.venv\\Lib\\site-packages`\nthis project only", "green")):
        d.text(x, 72, head, size=15)
        d.box(x - 165, 88, 330, 36, f"`{prompt}`", size=12, tone="blue")
        d.text(x - 160, 148, "`python` means", size=13, anchor="start")
        d.box(x - 150, 160, 300, 50, py, size=13, tone=tone)
        d.text(x - 160, 232, "`pip install` puts packages in", size=13, anchor="start")
        d.box(x - 150, 244, 300, 50, pkgs, size=13, tone=tone)
    d.text(360, 322, "Check: `sys.prefix` must end in `.venv`", size=14)
    return d


@diagram("day-12-*", "## 10. `requirements.txt` and Version Pinning")
def requirements_flow():
    d = D("requirements-flow", 720, 300, "requirements.txt carries an environment to another computer. On your computer, .venv has pandas 3.1.2 and requests 2.34.2. requirements.txt lists pandas==3.1.2 and requests==2.34.2 and is committed to Git. On another computer, python -m pip install -r requirements.txt installs exactly the same versions.")
    d.title("Pinned versions: the same packages everywhere")
    d.box(20, 70, 190, 120, tone="gray")
    d.text(115, 92, "Your computer", size=14)
    d.text(115, 136, "`.venv`\n`pandas 3.1.2`\n`requests 2.34.2`", size=13, lh=21)
    d.arrow((212, 130), (262, 130))
    d.box(266, 76, 190, 108, tone="yellow")
    d.text(361, 96, "`requirements.txt`", size=14)
    d.text(361, 140, "`pandas==3.1.2`\n`requests==2.34.2`", size=14, lh=24)
    d.arrow((458, 130), (508, 130))
    d.box(512, 70, 190, 120, tone="green")
    d.text(607, 92, "Another computer", size=14)
    d.text(607, 136, "`.venv`\n`pandas 3.1.2`\n`requests 2.34.2`", size=13, lh=21)
    d.text(361, 214, "Committed to Git with your code", size=13)
    d.text(360, 252, "On the other computer:", size=13)
    d.text(360, 276, "`python -m pip install -r requirements.txt`", size=14)
    return d


@diagram("day-12-*", "## 12. Git: Version Control Basics")
def gitignore_filter():
    d = D("gitignore-filter", 720, 376, "How .gitignore filters git add .: the working folder holds shop.py, .env, pricing.py, .venv/, requirements.txt and __pycache__/. .gitignore lists .env, .venv/ and __pycache__/, so those are never staged or committed. Only shop.py, pricing.py and requirements.txt are staged.")
    d.title("`.gitignore` keeps files out of Git")
    d.text(120, 70, "Working folder", size=14)
    d.text(330, 70, "`.gitignore`", size=14)
    d.text(580, 70, "`git add .` stages", size=14)
    d.box(316, 84, 28, 264, tone="yellow", r=4)
    files = ("shop.py", ".env", "pricing.py", ".venv/", "requirements.txt", "__pycache__/")
    for i, f in enumerate(files):
        y = 88 + i * 44
        ignored = f in (".env", ".venv/", "__pycache__/")
        d.box(30, y, 180, 34, f"`{f}`", size=14, tone="red" if ignored else None)
        if ignored:
            d.arrow((212, y + 17), (312, y + 17))
        else:
            d.arrow((212, y + 17), (486, y + 17))
            d.box(490, y, 180, 34, f"`{f}`", size=14, tone="green")
    d.text(360, 362, "Ignored files stay on your computer and never reach GitHub", size=13)
    return d


# ------------------------------------------------------------------ Day 13
@diagram("day-13-*", "## 1. Why Classes Exist")
def dict_vs_object():
    d = D("dict-vs-object", 720, 340, 'Left: a dictionary card = {"owner": "Riya", "balance": 200} with separate functions recharge(card, amount) and tap(card, fare). Nothing stops card["balance"] = -5000, and the typo card["balnce"] = 300 silently adds a new key. Right: a MetroCard object keeps owner and balance together with its methods recharge() and tap(), and the methods can refuse invalid changes.')
    d.title("Loose data and functions, or one object")
    d.line((360, 62), (360, 324), dashed=True)
    d.text(180, 72, "A dict and separate functions", size=14)
    d.box(30, 90, 300, 40, '`{"owner": "Riya", "balance": 200}`', size=13, tone="blue")
    d.box(20, 150, 160, 40, "`recharge(card, amount)`", size=12)
    d.box(196, 150, 144, 40, "`tap(card, fare)`", size=12)
    d.box(30, 214, 300, 60, tone="red")
    d.text(44, 232, '`card["balance"] = -5000` allowed', size=13, anchor="start")
    d.text(44, 256, '`card["balnce"] = 300` new key', size=13, anchor="start")
    d.text(180, 304, "Nothing ties them together", size=13)
    d.text(540, 72, "A `MetroCard` object", size=14)
    d.box(390, 90, 300, 184, tone="purple")
    d.text(410, 116, "Data", size=13, anchor="start")
    d.text(470, 116, '`owner = "Riya"`', size=14, anchor="start")
    d.text(470, 146, "`balance = 200`", size=14, anchor="start")
    d.line((400, 170), (680, 170))
    d.text(410, 196, "Methods", size=13, anchor="start")
    d.text(500, 196, "`recharge(amount)`", size=14, anchor="start")
    d.text(500, 226, "`tap(fare)`", size=14, anchor="start")
    d.text(540, 256, "can refuse bad changes", size=12)
    d.text(540, 304, "Data and methods travel together", size=13)
    return d


@diagram("day-13-*", "## 3. `__init__` and `self`: Giving Each Object Its Data")
def init_steps():
    d = D("init-steps", 720, 400, 'What MetroCard("Riya", 200) does, in four steps. 1: Python creates a new, empty MetroCard object. 2: it runs __init__ with self set to that object, owner set to "Riya" and balance set to 200. 3: self.owner = owner and self.balance = balance store the values on the object. 4: Python returns the object and the name riya_card refers to it. The parameters owner and balance disappear when __init__ ends; the attributes self.owner and self.balance stay on the object.')
    d.title('What `MetroCard("Riya", 200)` does')
    steps = (
        "1. Python creates a new,\nempty `MetroCard` object",
        "2. It runs `__init__` with `self` = that\nobject, `owner` = `\"Riya\"`, `balance` = `200`",
        "3. `self.owner = owner` and\n`self.balance = balance` store the data",
        "4. The object is returned, and\nthe name `riya_card` refers to it",
    )
    for i, text in enumerate(steps):
        y = 62 + i * 76
        d.text(30, y + 28, text, size=13, anchor="start")
        if i < 2:
            d.box(520, y + 4, 170, 48, "empty", size=13, dashed=True, tone="purple")
        else:
            d.box(520, y, 170, 56, tone="purple")
            d.text(536, y + 18, '`owner = "Riya"`', size=13, anchor="start")
            d.text(536, y + 40, "`balance = 200`", size=13, anchor="start")
        if i == 1:
            d.box(420, y + 12, 64, 32, "`self`", r=16, size=13, tone="blue")
            d.arrow((486, y + 28), (516, y + 28))
        if i == 3:
            d.box(390, y + 12, 100, 32, "`riya_card`", r=16, size=13, tone="blue")
            d.arrow((492, y + 28), (516, y + 28))
    for y1, y2 in ((116, 140), (192, 212), (272, 288)):
        d.arrow((605, y1), (605, y2))
    d.text(360, 380, "`owner` is gone when `__init__` ends; `self.owner` stays on the object", size=13)
    return d


@diagram("day-13-*", "## 4. Methods: Giving Objects Behaviour")
def method_state():
    d = D("method-state", 720, 372, 'The state of card after each call. card = MetroCard("Riya", 100) starts with balance 100 and trips 0. card.recharge(200) makes the balance 300. card.tap(45) makes it 255 with 1 trip. card.tap(30) makes it 225 with 2 trips. card.tap(500) raises ValueError before changing anything, so the card still has 225 and 2 trips, and summary() returns Riya: Rs. 225 after 2 trip(s).')
    d.title("The card's state, call by call")
    d.text(180, 70, "Call", size=14)
    d.text(520, 70, "State of `card` after it", size=14)
    rows = (('card = MetroCard("Riya", 100)', "balance = 100", "trips = 0", "green"),
            ("card.recharge(200)", "balance = 300", "trips = 0", "green"),
            ("card.tap(45)", "balance = 255", "trips = 1", "green"),
            ("card.tap(30)", "balance = 225", "trips = 2", "green"),
            ("card.tap(500)", "balance = 225", "trips = 2", "red"))
    for i, (call, bal, trips, tone) in enumerate(rows):
        y = 86 + i * 46
        d.box(40, y, 280, 36, f"`{call}`", size=14, tone="blue")
        d.arrow((322, y + 18), (366, y + 18))
        d.box(370, y, 300, 36, f"`{bal}`    `{trips}`", size=14, tone=tone)
    d.text(360, 326, "`card.tap(500)` raised `ValueError` before anything changed", size=13)
    d.text(360, 352, "`card.summary()` returns `Riya: Rs. 225 after 2 trip(s)`", size=13)
    return d


@diagram("day-13-*", "## 4. Methods: Giving Objects Behaviour")
def self_binding():
    d = D("self-binding", 720, 300, "In card.recharge(50), the object before the dot, card, becomes the parameter self, and 50 becomes amount in def recharge(self, amount):. Python fills in self for you, so the call is the same as MetroCard.recharge(card, 50).")
    d.title("The object before the dot becomes `self`")
    call = "card.recharge(50)"
    top = CodeLine(call, 20, (0, 4, 14, 16), gap=10)
    for word, tone in (("card", "yellow"), ("50", "blue")):
        a, b = top.span(word)
        d.box(a - 4, 66, b - a + 8, 36, tone=tone, r=4)
    top.draw(d, 84)
    sig = "def recharge(self, amount):"
    bot = CodeLine(sig, 20, (13, 17, 19, 25), gap=10)
    for word, tone in (("self", "yellow"), ("amount", "blue")):
        a, b = bot.span(word)
        d.box(a - 4, 180, b - a + 8, 36, tone=tone, r=4)
    bot.draw(d, 198)
    for w1, w2 in (("card", "self"), ("50", "amount")):
        a1, b1 = top.span(w1)
        a2, b2 = bot.span(w2)
        d.arrow(((a1 + b1) / 2, 104), ((a2 + b2) / 2, 176))
    d.text(290, 140, "Python passes `card`\nas `self` for you", size=13, anchor="end")
    d.text(480, 140, "`50` goes to `amount`", size=13, anchor="start")
    d.box(150, 244, 420, 40, "Same as `MetroCard.recharge(card, 50)`", size=14, tone="green")
    return d


@diagram("day-13-*", "## 5. Class Attributes: Data Shared by All Instances")
def playlist_bug():
    d = D("playlist-bug", 720, 330, "Left, the bug: songs = [] is written in the Playlist class, so there is one list on the class. gym.add(\"Power Run\") and study.add(\"Calm Piano\") both append to it through self.songs, and both playlists show ['Power Run', 'Calm Piano']. Right, the fix: self.songs = [] in __init__ gives each object its own list, so gym.songs is ['Power Run'] and study.songs is ['Calm Piano'].")
    d.title("A list on the class is shared by every object")
    d.line((360, 62), (360, 312), dashed=True)
    d.text(180, 72, "`songs = []` in the class", size=14)
    d.box(90, 88, 180, 40, "class `Playlist`", size=14)
    d.arrow((180, 130), (180, 154))
    d.box(40, 158, 280, 44, "`['Power Run', 'Calm Piano']`", size=14, tone="red")
    d.box(40, 250, 120, 38, "`gym`", r=19, size=14, tone="blue")
    d.box(200, 250, 120, 38, "`study`", r=19, size=14, tone="blue")
    d.arrow((100, 248), (140, 206))
    d.arrow((260, 248), (220, 206))
    d.text(180, 304, "One list, shared by both", size=13)
    d.text(540, 72, "`self.songs = []` in `__init__`", size=14)
    d.box(400, 110, 120, 38, "`gym`", r=19, size=14, tone="blue")
    d.box(560, 110, 120, 38, "`study`", r=19, size=14, tone="blue")
    d.arrow((460, 150), (460, 186))
    d.arrow((620, 150), (620, 186))
    d.box(385, 190, 150, 44, "`['Power Run']`", size=14, tone="green")
    d.box(545, 190, 150, 44, "`['Calm Piano']`", size=14, tone="green")
    d.text(540, 304, "Each playlist owns its own list", size=13)
    return d


@diagram("day-13-*", "## 7. Encapsulation: Protecting an Object's Data")
def encapsulation():
    d = D("encapsulation", 720, 330, "Encapsulation. card keeps its balance in _balance, and outside code changes it only through methods. card.tap(40) passes the checks and takes the balance from 100 to 60. card.recharge(-50) is rejected by the check in recharge(), so nothing changes. card.current_balance() reads the balance and returns 60.")
    d.title("Outside code goes through the methods")
    d.box(290, 60, 410, 230, tone="purple")
    d.text(680, 80, "`card`", size=14, anchor="end")
    calls = (("card.tap(40)", "tap(fare)", 96), ("card.recharge(-50)", "recharge(amount)", 166),
             ("card.current_balance()", "current_balance()", 236))
    for call, method, y in calls:
        d.box(20, y - 20, 180, 40, f"`{call}`", size=13)
        d.arrow((202, y), (244, y))
        d.box(248, y - 20, 160, 40, f"`{method}`", size=13)
    d.box(520, 140, 160, 64, "`_balance`\n`60`", size=15, tone="yellow")
    d.arrow((410, 96), (600, 96), (600, 136))
    d.text(505, 84, "checks pass: `100` to `60`", size=12)
    d.arrow((410, 166), (421, 166))
    d.box(424, 152, 80, 30, "Rejected", size=12, tone="red", r=4)
    d.arrow((410, 236), (600, 236), (600, 208))
    d.text(505, 250, "reads it", size=12)
    d.text(360, 312, "Every change passes a check, so the balance can never go negative", size=13)
    return d


# ------------------------------------------------------------------ Day 14
@diagram("day-14-*", "## 2. Inheritance: Reusing and Specialising a Class")
def method_lookup():
    d = D("method-lookup", 720, 420, "How cash.total() is found. cash is a CashOnDelivery object. Python looks for total in CashOnDelivery, does not find it, and goes up to Payment, where it finds total(), which runs self.amount + self.fee(). self is still cash, so the search for fee starts again at CashOnDelivery and finds its fee(), which returns 40. The total is 1200 + 40 = 1240. The search order is CashOnDelivery, then Payment, then object.")
    d.title("Python looks up the chain for a method")
    d.box(250, 56, 200, 34, "`object`", size=14, tone="gray")
    d.arrow((350, 108), (350, 92))
    d.box(200, 110, 300, 84, tone="purple")
    d.text(350, 130, "`Payment`", size=15)
    d.text(350, 158, "`__init__()`  `total()`  `receipt()`", size=13)
    d.text(350, 180, "`fee()` returns `0`", size=13)
    d.arrow((350, 228), (350, 196))
    d.box(200, 230, 300, 62, tone="purple")
    d.text(350, 250, "`CashOnDelivery(Payment)`", size=14)
    d.text(350, 274, "`fee()` returns `40`", size=13)
    d.arrow((350, 330), (350, 294))
    d.box(290, 332, 120, 36, "`cash`", r=18, size=15, tone="blue")
    d.text(426, 350, "`cash = CashOnDelivery(1200)`", size=12, anchor="start")
    d.arrow((180, 300), (180, 66))
    d.text(166, 178, "Search\ngoes up", size=14, anchor="end")
    d.text(516, 254, "1. `total`? Not here,\ngo up", size=13, anchor="start")
    d.text(516, 146, "2. `total` found: runs\n`self.amount + self.fee()`", size=13, anchor="start")
    d.text(516, 300, "3. `self` is `cash`, so `fee`\nis found here: `40`", size=13, anchor="start")
    d.text(360, 400, "`cash.total()` gives `1200 + 40` = `1240`", size=14)
    return d


@diagram("day-14-*", "## 5. Properties: Attributes with Rules")
def property_gate():
    d = D("property-gate", 720, 360, "What the price property does for a Product called case. case.price = 349 runs the setter, which checks the value and stores self._price = 349. case.price = -10 runs the setter, which raises ValueError and stores nothing. Reading case.price runs the getter, which returns self._price, 349. Reading case.price_with_gst runs a getter that computes 411.82 each time.")
    d.title("A property runs a method behind plain `.price`")
    for x, head in ((120, "You write"), (320, "Python runs"), (570, "Result")):
        d.text(x, 70, head, size=14)
    rows = (("case.price = 349", "the setter\nchecks `value < 0`", "stores `self._price = 349`", "green"),
            ("case.price = -10", "the setter\nchecks `value < 0`", "`ValueError`, nothing stored", "red"),
            ("case.price", "the getter", "returns `self._price`: `349`", "green"),
            ("case.price_with_gst", "a getter", "computes `411.82` each time", "green"))
    for i, (code, runs, res, tone) in enumerate(rows):
        y = 88 + i * 62
        d.box(20, y, 200, 48, f"`{code}`", size=14, tone="blue")
        d.arrow((222, y + 24), (244, y + 24))
        d.box(248, y, 150, 48, runs, size=13)
        d.arrow((400, y + 24), (422, y + 24))
        d.box(426, y, 284, 48, res, size=13, tone=tone)
    d.text(360, 342, "Callers use plain attribute syntax; the class keeps the rules", size=13)
    return d


@diagram("day-14-*", "## 6. Special Methods: Making Objects Work with Operators")
def operator_translate():
    d = D("operator-translate", 720, 350, 'Python turns operators into special method calls. song_a + song_b becomes song_a.__add__(song_b), which returns Duration(8, 15), printed as 8:15. Duration(3, 30) == Duration(0, 210) becomes a call to __eq__, which returns True. len(focus) becomes focus.__len__(), which returns 3. "Deep Work" in focus becomes focus.__contains__("Deep Work"), which returns True.')
    d.title("Operators call special methods")
    for x, head in ((133, "You write"), (411, "Python calls"), (641, "Result")):
        d.text(x, 70, head, size=14)
    rows = (("`song_a + song_b`", "`song_a.__add__(song_b)`", "`Duration(8, 15)`"),
            ("`Duration(3, 30) ==`\n`Duration(0, 210)`", "`Duration(3, 30).__eq__(`\n`Duration(0, 210))`", "`True`"),
            ("`len(focus)`", "`focus.__len__()`", "`3`"),
            ('`"Deep Work" in focus`', '`focus.__contains__("Deep Work")`', "`True`"))
    for i, (write, calls, res) in enumerate(rows):
        y = 86 + i * 58
        d.box(20, y, 226, 48, write, size=14, tone="blue")
        d.arrow((248, y + 24), (262, y + 24))
        d.box(266, y, 290, 48, calls, size=14, tone="yellow")
        d.arrow((558, y + 24), (572, y + 24))
        d.box(576, y, 130, 48, res, size=13, tone="green")
    d.text(360, 332, "`print(song_a + song_b)` shows `8:15`, from `__str__`", size=13)
    return d


@diagram("day-14-*", "## 7. Dataclasses: Less Code for Classes That Hold Data")
def dataclass_writes():
    d = D("dataclass-writes", 720, 340, 'The @dataclass Order lists five fields: order_id: int, customer: str, amount: float, items: list[str] = field(default_factory=list) and status: str = "placed". From them Python writes __init__, which takes the fields in order; __repr__, which shows Order(order_id=48213, ...); and __eq__, which says two orders are equal when all fields are equal. __post_init__ runs right after __init__ and holds the validation.')
    d.title("`@dataclass` writes the repetitive methods")
    d.box(20, 66, 350, 210, tone="blue")
    lines = ("@dataclass", "class Order:", "    order_id: int", "    customer: str", "    amount: float",
             "    items: list[str] = field(default_factory=list)", '    status: str = "placed"')
    for i, line in enumerate(lines):
        d.text(32, 88 + i * 27, f"`{line}`", size=12, anchor="start")
    d.text(195, 300, "You write the fields once", size=13)
    d.arrow((374, 170), (400, 170))
    gen = (("`__init__`", "takes the fields, in order"), ("`__repr__`", "`Order(order_id=48213, ...)`"),
           ("`__eq__`", "equal when all fields are equal"))
    for i, (name, what) in enumerate(gen):
        y = 66 + i * 58
        d.box(404, y, 296, 48, f"{name}\n{what}", size=13, tone="green")
    d.box(404, 240, 296, 48, "`__post_init__` (you write it)\nruns after `__init__`: validation", size=13, tone="orange")
    d.text(552, 314, "The first three are written for you", size=13)
    return d


@diagram("day-14-*", "## 8. Composition or Inheritance?")
def is_a_has_a():
    d = D("is-a-has-a", 720, 350, 'Two ways to reuse code. Is-a, inheritance: a CardPayment is a Payment, written class CardPayment(Payment):. Has-a, composition: a Cart object holds CartLine objects in self.lines, and each CartLine holds a Product in self.product. Writing class Cart(Product) is wrong, because a cart is not a kind of product.')
    d.title("Is it a kind of, or does it hold one?")
    d.line((360, 60), (360, 266), dashed=True)
    d.text(180, 72, "Is a: inheritance", size=15)
    d.box(110, 92, 140, 40, "`Payment`", size=14, tone="purple")
    d.arrow((180, 190), (180, 136))
    d.text(194, 163, "is a", size=13, anchor="start")
    d.box(95, 192, 170, 40, "`CardPayment`", size=14, tone="purple")
    d.text(180, 254, "`class CardPayment(Payment):`", size=13)
    d.text(540, 72, "Has a: composition", size=15)
    d.box(390, 92, 310, 156, tone="purple")
    d.text(406, 110, "`Cart`", size=15, anchor="start")
    d.box(410, 126, 270, 82, tone="purple")
    d.text(424, 144, "`CartLine`", size=14, anchor="start")
    d.text(424, 178, "`quantity`", size=13, anchor="start")
    d.box(540, 160, 124, 36, "`Product`", size=14, tone="purple")
    d.text(545, 230, "`self.lines`, `line.product`", size=13)
    d.box(130, 284, 460, 44, "Wrong: `class Cart(Product)`: a cart is not a product", size=14, tone="red")
    return d


@diagram("day-14-*", "## 9. Week 2 in One Program")
def reading_log_layers():
    d = D("reading-log-layers", 720, 380, 'The three layers of the reading log program. The script under if __name__ == "__main__": calls log.add(), log.read() and log.save(). ReadingLog, the logic layer, holds a list of Book objects, the data layer. save() writes the books to reading_log.json with asdict() and json.dump(), and _load() reads them back with json.load() and Book(**record). read() raises BookNotFoundError for an unknown title, and the script catches it.')
    d.title("Week 2 in one program: three layers")
    d.box(40, 60, 380, 70)
    d.text(230, 82, 'Script: `if __name__ == "__main__":`', size=14)
    d.text(230, 108, "`log.add()`  `log.read()`  `log.save()`", size=13)
    d.arrow((230, 132), (230, 162))
    d.text(244, 147, "uses", size=12, anchor="start")
    d.box(40, 164, 380, 76, tone="purple")
    d.text(230, 186, "Logic: `ReadingLog`", size=14)
    d.text(230, 214, "`_load()` `save()` `add()` `read()` `report()`", size=13)
    d.arrow((230, 242), (230, 272))
    d.text(244, 257, "holds a list of", size=12, anchor="start")
    d.box(40, 274, 380, 70, tone="purple")
    d.text(230, 296, "Data: the `Book` dataclass", size=14)
    d.text(230, 322, "`title`  `pages`  `pages_read`  `percent`", size=13)
    d.box(520, 182, 180, 44, "`reading_log.json`", size=14, tone="gray")
    d.arrow((422, 190), (516, 190))
    d.arrow((516, 218), (422, 218))
    d.text(596, 252, "`save()`: `asdict` + `json.dump`", size=12)
    d.text(596, 272, "`_load()`: `json.load` + `Book(**record)`", size=12)
    d.arrow((422, 176), (450, 176), (450, 96), (424, 96), dashed=True)
    d.text(464, 122, "`read()` raises `BookNotFoundError`;\nthe script catches it", size=12, anchor="start")
    d.text(360, 364, "Each layer has one job, so each can be reused or tested alone", size=13)
    return d
