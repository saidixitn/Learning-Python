"""Extra lesson diagrams, Days 1-7.

Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output,
correct; yellow = the one thing to look at; red = errors, wrong, removed; purple = types and
structure; orange = a step or action; gray = neutral containers. At most 3 tones per diagram.
"""
from site_builder.diagrams import D, diagram


@diagram("day-01-*", "## 1. What a Program Is")
def program_flow():
    d = D("program-flow", 720, 270, "The script hello.py goes to the Python interpreter, which compiles it to bytecode and executes its statements from top to bottom. The result is the output the script prints, starting with Hello, world.")
    d.title("How Python runs a script")
    d.box(20, 70, 170, 110, "Script\n`hello.py`\nsource code", tone="blue")
    d.box(245, 70, 230, 110, "Interpreter\n1. Compile to bytecode\n2. Execute statements", tone="orange", size=14)
    d.box(530, 70, 170, 110, "Output\n`Hello, world.`", tone="green")
    d.arrow((192, 125), (241, 125))
    d.arrow((477, 125), (526, 125))
    d.text(105, 200, "`python hello.py`", size=14)
    d.hbracket(245, 475, 196, "Statements run top to bottom")
    d.text(615, 200, "Shown in\nthe terminal", size=13)
    return d


@diagram("day-01-*", "### Passing multiple arguments")
def print_sep_end():
    d = D("print-sep-end", 720, 290, 'print("2026", "12", "18", sep="-") puts the sep text "-" between the three values and the end text, a new line, after the last one, giving 2026-12-18.')
    d.title("`sep` goes between, `end` goes after")
    d.text(360, 74, '`print("2026", "12", "18", sep="-")`', size=15)
    cells = [('`"2026"`', 84, "blue"), ('`"-"`', 50, "yellow"), ('`"12"`', 70, "blue"),
             ('`"-"`', 50, "yellow"), ('`"18"`', 70, "blue"), ('`"\\n"`', 60, "yellow")]
    x = 168
    for label, w, tone in cells:
        d.box(x, 100, w, 46, label, r=0, tone=tone, size=15)
        if tone == "yellow":
            d.text(x + w / 2, 164, "end" if label == '`"\\n"`' else "sep", size=13)
        x += w
    d.arrow((360, 182), (360, 214))
    d.box(260, 218, 200, 44, "`2026-12-18`", tone="green", size=16)
    d.text(476, 240, "Then a new line", size=13, anchor="start")
    return d


@diagram("day-01-*", "## 3. Comments")
def comments():
    d = D("comments", 720, 270, "The interpreter skips the full comment line and the comment after print(\"Welcome\"). Only print(\"Welcome\") runs, so the output is Welcome.")
    d.title("Python skips comments")
    d.box(130, 70, 370, 40, "`# Calculates the delivery fee for an order`", tone="gray", size=14)
    d.box(130, 126, 150, 40, '`print("Welcome")`', tone="blue", size=14)
    d.box(290, 126, 240, 40, "`# greeting shown on startup`", tone="gray", size=14)
    d.text(552, 90, "Skipped", size=14, anchor="start")
    d.text(552, 146, "Skipped", size=14, anchor="start")
    d.arrow((205, 168), (205, 200))
    d.box(130, 202, 150, 40, "`Welcome`", tone="green", size=15)
    d.text(296, 222, "Output", size=14, anchor="start")
    return d


@diagram("day-01-*", "## 4. Variables and Assignment")
def variables():
    d = D("variables", 720, 320, 'The names name, age and city in the script\'s namespace each refer to an object in memory: the str object "Riya", the int object 24 and the str object "Hyderabad".')
    d.title("Names refer to objects")
    d.box(70, 62, 210, 232, dashed=True, tone="gray")
    d.text(175, 82, "Namespace (names)", size=14)
    d.box(400, 62, 260, 232, dashed=True, tone="gray")
    d.text(530, 82, "Objects in memory", size=14)
    rows = [("`name`", '`"Riya"`', "str"), ("`age`", "`24`", "int"), ("`city`", '`"Hyderabad"`', "str")]
    for i, (name, val, kind) in enumerate(rows):
        y = 108 + i * 62
        d.box(110, y, 130, 44, name, r=22, tone="blue")
        d.arrow((242, y + 22), (418, y + 22))
        d.box(422, y, 150, 44, val, tone="yellow")
        d.box(582, y + 7, 62, 30, kind, r=15, tone="purple", size=13)
    d.text(330, 104, "refers to", size=13)
    return d


@diagram("day-01-*", "## 5. Naming Rules and Conventions")
def naming_rules():
    d = D("naming-rules", 720, 315, "Valid and invalid identifiers: user_name is valid but user-name is not, price2 is valid but 2price is not, city is valid but class is not, because class is a keyword.")
    d.title("Good names and bad names")
    d.text(175, 72, "Valid", size=15)
    d.text(545, 72, "Invalid", size=15)
    rows = [("`user_name`", "`user-name`", "No dashes"), ("`price2`", "`2price`", "No digit first"), ("`city`", "`class`", "No keywords")]
    for i, (ok, bad, why) in enumerate(rows):
        y = 92 + i * 58
        d.box(90, y, 170, 44, ok, r=22, tone="green", size=16)
        d.box(460, y, 170, 44, bad, r=22, tone="red", size=16)
        d.text(360, y + 22, why, size=13)
    d.text(360, 288, "Python style: `snake_case`, like `total_price`", size=14)
    return d


@diagram("day-02-*", "## 1. Data Types")
def data_types():
    d = D("data-types", 720, 280, "The four basic data types: int for whole numbers such as 42, float for numbers with a fractional part such as 3.14, str for text such as Riya, and bool for the two values True and False.")
    d.title("Four basic data types")
    d.box(55, 85, 100, 100, "`42`", tone="purple", size=17)
    d.circle(275, 135, 52, "`3.14`", tone="purple", size=17)
    d.box(395, 100, 150, 70, '`"Riya"`', tone="purple", size=17)
    d.diamond(625, 135, 120, 100, "`True`", tone="purple", size=16)
    for x, s in ((105, "int\nwhole number"), (275, "float\nfractional part"), (470, "str\ntext"), (625, "bool\n`True` or `False`")):
        d.text(x, 236, s, size=14)
    return d


@diagram("day-02-*", "## 6. Type Conversion")
def type_conversion():
    d = D("type-conversion", 720, 300, 'The four conversion functions from the lesson table: int("42") returns the integer 42, float("99.5") returns the float 99.5, str(42) returns the string "42", and bool(0) returns False.')
    d.title("Each type has a conversion function")
    rows = [('`int("42")`', "`42`", "Text to whole number"), ('`float("99.5")`', "`99.5`", "Text to decimal"),
            ("`str(42)`", '`"42"`', "Number to text"), ("`bool(0)`", "`False`", "Zero converts to False")]
    for i, (code, res, note) in enumerate(rows):
        y = 64 + i * 56
        d.box(70, y, 190, 42, code, tone="blue", size=15)
        d.arrow((264, y + 21), (314, y + 21))
        d.box(318, y, 120, 42, res, tone="green", size=15)
        d.text(460, y + 21, note, size=14, anchor="start")
    return d


@diagram("day-03-*", "## 4. `else`: The Alternative Branch")
def if_else_fork():
    d = D("if-else-fork", 720, 310, "With balance 500 and amount 800, the check balance >= amount is False, so the else branch runs and prints Payment declined. The if branch is skipped.")
    d.title("`if` or `else`: exactly one runs")
    d.box(220, 60, 280, 36, "`balance = 500`   `amount = 800`", r=19, tone="blue", size=14)
    d.arrow((360, 98), (360, 116))
    d.diamond(360, 160, 260, 84, "`balance >= amount`", size=14)
    d.line((230, 160), (130, 160))
    d.arrow((130, 160), (130, 236))
    d.text(180, 144, "`True`", size=13)
    d.box(40, 238, 180, 52, "Payment\nsuccessful", dashed=True, size=14)
    d.line((490, 160), (590, 160))
    d.arrow((590, 160), (590, 236))
    d.text(540, 144, "`False`", size=13)
    d.box(500, 238, 180, 52, "Payment\ndeclined", tone="yellow", size=14)
    d.text(360, 264, "500 is less\nthan 800", size=13)
    return d


@diagram("day-03-*", "## 5. `elif`: More Than Two Branches")
def elif_flow():
    d = D("elif-flow", 720, 600, "The weather if, elif, else chain checked from top to bottom with temperature equal to 38. 38 is not 40 or more, but it is 30 or more, so the Hot day branch runs. The rest are skipped, even though 38 is also 20 or more.")
    d.title("Python checks each condition in order")
    d.box(130, 62, 200, 42, "`temperature = 38`", r=21, tone="blue", size=14)
    conds = [("`temperature >= 40`", "Extreme heat"), ("`temperature >= 30`", "Hot day"), ("`temperature >= 20`", "Pleasant weather")]
    y = 165
    d.arrow((230, 106), (230, y - 38))
    for i, (cond, out) in enumerate(conds):
        taken = i == 1
        d.diamond(230, y, 240, 74, cond, tone="yellow" if taken else None, size=13)
        d.arrow((352, y), (436, y))
        d.text(394, y - 14, "yes", size=13)
        d.box(440, y - 22, 180, 44, out, tone="green" if taken else None, size=13)
        d.line((620, y), (660, y))
        d.arrow((230, y + 38), (230, y + 72))
        d.text(250, y + 55, "no", size=13, anchor="start")
        y += 110
    d.box(140, y - 36, 180, 44, "else: Cool day", size=13)
    d.line((660, 165), (660, 568))
    d.arrow((660, 568), (322, 568))
    d.arrow((230, y + 9), (230, 546))
    d.box(140, 548, 180, 40, "Continue", r=20)
    d.text(530, 316, "38 takes this branch", size=13)
    d.text(530, 426, "Also true, but skipped", size=13)
    return d


@diagram("day-03-*", "## 6. Logical Operators: `and`, `or`, `not`")
def truth_table():
    d = D("logic-truth-table", 720, 340, "A truth table for a and b, a or b, and not a. a and b is True only when both are True. a or b is True when at least one is True. not a flips a.")
    d.title("Truth table: `and`, `or`, `not`")
    t, f = "`True`", "`False`"
    rows = [
        ["`a`", "`b`", "`a and b`", "`a or b`", "`not a`"],
        [t, t, t, t, f],
        [t, f, f, t, f],
        [f, t, f, t, t],
        [f, f, f, f, t],
    ]
    tones = {(0, c): "gray" for c in range(5)}
    tones.update({(r, c): "green" for r in range(1, 5) for c in range(2, 5) if rows[r][c] == t})
    d.grid(60, 65, rows, 120, 40, size=15, tones=tones)
    d.text(360, 292, "`and`: both must be True      `or`: at least one is True", size=14)
    d.text(360, 318, "`not`: flips the value", size=14)
    return d


@diagram("day-03-*", "## 8. Truthy and Falsy Values")
def truthy_falsy():
    d = D("truthy-falsy", 720, 300, 'Falsy values: False, 0, 0.0, the empty string and None. Truthy values: True, 1, -5, "hi", a string with one space and the string "0".')
    d.title("Which values count as false?")
    d.box(30, 60, 320, 180, None, dashed=True)
    d.box(370, 60, 320, 180, None, dashed=True)
    d.text(190, 86, "Falsy: `bool(x)` is `False`", size=14)
    d.text(530, 86, "Truthy: `bool(x)` is `True`", size=14)
    falsy = ["`False`", "`0`", "`0.0`", '`""`', "`None`"]
    truthy = ["`True`", "`1`", "`-5`", '`"hi"`', '`" "`', '`"0"`']
    for i, v in enumerate(falsy):
        d.box(45 + (i % 3) * 100, 112 + (i // 3) * 60, 90, 40, v, tone="red", r=20)
    for i, v in enumerate(truthy):
        d.box(385 + (i % 3) * 100, 112 + (i // 3) * 60, 90, 40, v, tone="green", r=20)
    d.text(360, 270, "Zero, empty or `None` is falsy. Almost everything else is truthy.", size=14)
    return d


@diagram("day-03-*", "## 9. The `match` Statement")
def match_cases():
    d = D("match-cases", 720, 320, 'match day with day equal to "sat". Python tests the cases from top to bottom. The first case, "sat" or "sun", matches, so it prints Weekend and the other cases are skipped.')
    d.title("`match` runs the first case that fits")
    d.box(165, 58, 170, 36, '`day = "sat"`', r=18, tone="blue", size=15)
    d.arrow((250, 96), (250, 116))
    cases = [('`case "sat" | "sun":`', "`Weekend`"), ('`case "mon":`', "`Start of the working week`"), ("`case _:`", "`Working day`")]
    for i, (case, out) in enumerate(cases):
        y = 118 + i * 58
        hit = i == 0
        d.box(120, y, 260, 42, case, tone="yellow" if hit else None, size=14)
        d.arrow((382, y + 21), (456, y + 21), dashed=not hit)
        if hit:
            d.box(460, y, 230, 42, out, tone="green", size=14)
        else:
            d.box(460, y, 230, 42, out, dashed=True, size=13)
    d.arrow((96, 120), (96, 274))
    d.text(84, 197, "Tests\nin order", size=13, anchor="end")
    d.text(405, 300, "Only the first match runs", size=14)
    return d


@diagram("day-04-*", "## 1. What a Loop Is")
def loop_flow():
    d = D("loop-flow", 720, 400, "A loop flowchart. Python checks whether there are items left. If yes it runs the loop body and comes back to check again. If no, it leaves the loop and continues.")
    d.title("A loop repeats until there is nothing left")
    d.box(250, 62, 200, 42, "`for item in items:`", r=21, tone="blue")
    d.arrow((350, 106), (350, 134))
    d.diamond(350, 175, 210, 76, "Items left?")
    d.arrow((350, 214), (350, 256))
    d.text(366, 236, "yes", size=13, anchor="start")
    d.box(250, 258, 200, 64, "Run the\nloop body", tone="orange")
    d.line((250, 290), (150, 290), (150, 175))
    d.arrow((150, 175), (243, 175))
    d.text(120, 232, "next item", size=13, anchor="end")
    d.arrow((456, 175), (536, 175))
    d.text(496, 160, "no", size=13)
    d.box(540, 150, 150, 50, "After the loop", tone="green")
    d.hbracket(250, 450, 340, "Each pass is one iteration", size=13)
    return d


@diagram("day-04-*", "### The accumulator pattern")
def accumulator():
    d = D("accumulator", 720, 270, "The accumulator pattern in three steps: set total = 0 before the loop, run total += number inside the loop 100 times, then print(total) after the loop, which shows 5050.")
    d.title("Build a result one pass at a time")
    steps = [("1. Before", "`total = 0`", "blue"), ("2. Inside the loop", "`total += number`", "orange"), ("3. After", "`print(total)`", None)]
    for i, (head, code, tone) in enumerate(steps):
        x = 30 + i * 235
        d.text(x + 95, 78, head, size=14)
        d.box(x, 96, 190, 70, code, tone=tone, size=15)
        if i < 2:
            d.arrow((x + 192, 131), (x + 232, 131))
    d.line((400, 168), (400, 196), (320, 196))
    d.arrow((320, 196), (320, 170))
    d.text(360, 216, "100 times", size=13)
    d.arrow((595, 168), (595, 200))
    d.box(545, 202, 100, 40, "`5050`", r=20, tone="green", size=16)
    return d


@diagram("day-04-*", "## 5. The `while` Loop")
def while_check():
    d = D("while-check", 720, 270, "The while loop checks count <= 3 before every pass. For count 1, 2 and 3 the check is True and it prints Round 1 to Round 3. When count is 4 the check is False, the loop ends and Done is printed.")
    d.title("`while` checks before every pass")
    t, f = "`True`", "`False`"
    rows = [["`1`", "`2`", "`3`", "`4`"], [t, t, t, f], ["`Round 1`", "`Round 2`", "`Round 3`", "`Done`"]]
    tones = {(1, 0): "green", (1, 1): "green", (1, 2): "green", (1, 3): "red"}
    d.grid(180, 70, rows, 115, 46, size=15, tones=tones)
    for i, label in enumerate(("`count`", "`count <= 3`", "Prints")):
        d.text(164, 93 + i * 46, label, size=14, anchor="end")
    d.text(410, 240, "`False` ends the loop, then `Done` prints", size=14)
    return d


@diagram("day-04-*", "## 6. `break` and `continue`")
def break_continue():
    d = D("break-continue", 720, 320, "Top, continue: the loop over 1 to 10 skips 3, 6 and 9, so it prints 1 2 4 5 7 8 10. Bottom, break: the search checks 101, 102 and 103, finds that 104 divides by 13, prints Found: 104 and stops, so 105 to 199 are never checked.")
    d.title("`continue` skips one, `break` stops all")
    # continue row: range(1, 11), skipping multiples of 3
    d.text(24, 96, "`continue`", size=16, anchor="start")
    d.text(24, 120, "Skips a pass", size=13, anchor="start")
    for i in range(10):
        n, x = i + 1, 170 + i * 52
        if n % 3 == 0:
            d.box(x, 86, 46, 44, f"`{n}`", dashed=True, size=15)
        else:
            d.box(x, 86, 46, 44, f"`{n}`", tone="green", size=15)
    d.text(427, 152, "Skips `3`, `6`, `9`. Prints `1 2 4 5 7 8 10`", size=13)
    # break row: range(101, 200), stop at the first multiple of 13
    d.text(24, 220, "`break`", size=16, anchor="start")
    d.text(24, 244, "Ends the loop", size=13, anchor="start")
    for i, n in enumerate((101, 102, 103)):
        d.box(170 + i * 66, 210, 60, 44, f"`{n}`", size=15)
    d.box(368, 210, 60, 44, "`104`", tone="green", size=15)
    d.box(440, 194, 8, 76, None, tone="red", r=0)
    d.text(444, 180, "Exit here", size=13)
    d.box(462, 210, 220, 44, "`105` to `199`", dashed=True, size=14)
    d.text(398, 274, "Found", size=13)
    d.text(572, 274, "Never checked", size=13)
    d.text(427, 302, "Prints `Found: 104`, then stops", size=13)
    return d


@diagram("day-04-*", "## 8. The `for-else` Construct")
def for_else():
    d = D("for-else", 720, 300, "Two runs of the PIN loop. Left: all three attempts are wrong, the loop ends normally and the else block runs: card blocked. Right: attempt 2 is right, break ends the loop and the else block is skipped.")
    d.title("`else` runs only if there was no `break`")
    d.line((360, 60), (360, 246), dashed=True)
    d.text(180, 74, "All 3 PINs wrong", size=14)
    d.text(540, 74, "Right PIN on try 2", size=14)
    for i in range(3):
        d.box(85 + i * 70, 94, 50, 44, f"`{i + 1}`", tone="red", size=16)
    d.arrow((180, 142), (180, 178))
    d.box(80, 182, 200, 54, "`else` runs\nCard blocked", tone="yellow", size=14)
    d.box(445, 94, 50, 44, "`1`", tone="red", size=16)
    d.box(515, 94, 50, 44, "`2`", tone="green", size=16)
    d.box(585, 94, 50, 44, "`3`", dashed=True, size=16)
    d.text(540, 158, "`break`", size=14)
    d.box(440, 182, 200, 54, "`else` skipped", dashed=True, size=14)
    d.text(360, 268, "Wrong = red    Right = green", size=13)
    return d


@diagram("day-05-*", "## 2. Indexing")
def list_index():
    d = D("list-index", 720, 290, "The list cities holds Pune, Mumbai, Delhi and Chennai. Positive indexes 0 to 3 count from the left, so the last index is 3. Negative indexes -4 to -1 count from the right. cities[2] and cities[-2] refer to the same element, Delhi.")
    d.title("Indexing a list")
    cities = ["Pune", "Mumbai", "Delhi", "Chennai"]
    x0, cw = 160, 125
    d.text(x0 - 16, 140, "`cities`", anchor="end", size=15)
    d.text(x0 - 16, 90, "Index", size=13, anchor="end")
    d.text(x0 - 16, 192, "Negative index", size=13, anchor="end")
    d.circle(x0 + 2.5 * cw, 90, 15, tone="yellow")
    d.circle(x0 + 2.5 * cw, 192, 17, tone="yellow")
    for i, s in enumerate(cities):
        cx = x0 + i * cw + cw / 2
        d.box(x0 + i * cw, 112, cw, 56, f'`"{s}"`', tone="yellow" if i == 2 else None, r=0, size=15)
        d.text(cx, 90, f"`{i}`", size=15)
        d.text(cx, 192, f"`{i - 4}`", size=15)
    d.text(360, 234, '`cities[2]` and `cities[-2]` both give `"Delhi"`', size=14)
    d.text(360, 262, "The last index is `len(cities) - 1`, which is `3`", size=14)
    return d


@diagram("day-05-*", "## 4. Adding and Removing Elements")
def list_methods():
    d = D("list-methods", 720, 410, 'The cart list step by step: append adds eggs at the end, insert(0, "coffee") adds coffee at the front, extend adds jam and rice, remove("bread") removes bread and pop() removes and returns the last element, rice.')
    d.title("List methods modify the list in place")
    steps = [
        ('`cart = ["milk", "bread"]`', ["milk", "bread"], {}),
        ('`cart.append("eggs")`', ["milk", "bread", "eggs"], {2: "green"}),
        ('`cart.insert(0, "coffee")`', ["coffee", "milk", "bread", "eggs"], {0: "green"}),
        ('`cart.extend(["jam", "rice"])`', ["coffee", "milk", "bread", "eggs", "jam", "rice"], {4: "green", 5: "green"}),
        ('`cart.remove("bread")`', ["coffee", "milk", "bread", "eggs", "jam", "rice"], {2: "red"}),
        ("`cart.pop()`", ["coffee", "milk", "eggs", "jam", "rice"], {4: "red"}),
    ]
    for i, (code, items, tones) in enumerate(steps):
        y = 66 + i * 52
        d.text(24, y + 19, code, size=13, anchor="start")
        for j, item in enumerate(items):
            d.box(236 + j * 76, y, 76, 38, f"`{item}`", r=0, size=13, tone=tones.get(j))
    d.box(236, 381, 22, 18, None, tone="green", r=2)
    d.text(268, 390, "Added", size=13, anchor="start")
    d.box(356, 381, 22, 18, None, tone="red", r=2)
    d.text(388, 390, "Removed", size=13, anchor="start")
    return d


@diagram("day-05-*", "## 6. Sorting: In-Place versus a New List")
def sort_vs_sorted():
    d = D("sort-vs-sorted", 720, 320, "Left: marks.sort() reorders the marks list itself, from [72, 95, 58, 88, 95] to [58, 72, 88, 95, 95], and returns None. Right: sorted(names) builds a new list, sorted_names, holding arjun, meera and zara, while names stays zara, arjun, meera.")
    old, new = "`[72, 95, 58, 88, 95]`", "`[58, 72, 88, 95, 95]`"
    d.text(180, 36, "`marks.sort()`", size=18)
    d.text(540, 36, "`sorted(names)`", size=18)
    d.line((360, 60), (360, 300), dashed=True)
    # left: in place
    d.box(70, 72, 220, 44, old, tone="blue")
    d.arrow((180, 118), (180, 172))
    d.text(194, 145, "Same list object", size=13, anchor="start")
    d.box(70, 176, 220, 44, new, tone="green")
    d.text(180, 248, "Modified in place", size=14)
    d.text(180, 280, "Returns `None`", size=14)
    # right: new list
    d.box(410, 72, 260, 44, '`["zara", "arjun", "meera"]`', tone="blue", size=14)
    d.arrow((540, 118), (540, 172))
    d.text(554, 145, "New list object", size=13, anchor="start")
    d.box(410, 176, 260, 44, '`["arjun", "meera", "zara"]`', tone="green", size=14)
    d.text(540, 248, "New list: `sorted_names`", size=14)
    d.text(540, 280, "`names` stays the same", size=14)
    return d


@diagram("day-05-*", "## 7. Strings and Lists: `split()` and `join()`")
def split_join():
    d = D("split-join", 720, 300, 'Top: "milk,eggs,bread".split(",") splits the string at each comma into a list of three strings: milk, eggs and bread. Bottom: ", ".join(tags) combines the list python, ai, coding into one string, "python, ai, coding". join() is called on the separator string.')
    d.title("`split()`: string to list. `join()`: list to string")
    d.text(30, 74, "Split", size=15, anchor="start")
    d.box(30, 90, 200, 44, '`"milk,eggs,bread"`', tone="blue", size=14)
    d.arrow((234, 112), (318, 112))
    d.text(276, 98, '`.split(",")`', size=13)
    for i, w in enumerate(['"milk"', '"eggs"', '"bread"']):
        d.box(322 + i * 120, 90, 120, 44, f"`{w}`", tone="yellow", r=0, size=14)
    d.text(502, 152, "A list of 3 strings", size=13)
    d.text(30, 190, "Join", size=15, anchor="start")
    for i, w in enumerate(['"python"', '"ai"', '"coding"']):
        d.box(30 + i * 100, 206, 100, 44, f"`{w}`", tone="yellow", r=0, size=14)
    d.text(180, 268, "`tags`", size=13)
    d.arrow((334, 228), (458, 228))
    d.text(396, 214, '`", ".join(tags)`', size=13)
    d.text(396, 262, "Called on\nthe separator", size=12)
    d.box(462, 206, 230, 44, '`"python, ai, coding"`', tone="green", size=14)
    return d


@diagram("day-05-*", "## 9. Aliasing and Copying")
def aliasing():
    d = D("aliasing", 720, 330, "Names refer to objects. Left: after b = a, the names a and b refer to the same list object, so b.append(4) modifies that one object, a also shows [1, 2, 3, 4], and a is b is True. Right: c = a.copy() creates a second list object, so c.append(5) modifies only that object: a stays [1, 2, 3], c is [1, 2, 3, 5], and a is c is False.")
    d.text(180, 34, "`b = a`, then `b.append(4)`", size=16)
    d.text(540, 34, "`c = a.copy()`, then `c.append(5)`", size=16)
    d.text(75, 64, "Names", size=13)
    d.text(255, 64, "Objects", size=13)
    d.text(435, 64, "Names", size=13)
    d.text(605, 64, "Objects", size=13)
    # left: aliasing, one object
    d.box(40, 90, 70, 40, "`a`", r=20, tone="blue")
    d.box(40, 180, 70, 40, "`b`", r=20, tone="blue")
    d.box(180, 122, 150, 56, "`[1, 2, 3, 4]`", tone="yellow")
    d.text(255, 196, "list object", size=12)
    d.arrow((112, 110), (178, 140))
    d.arrow((112, 200), (178, 166))
    d.text(180, 272, "Two names, one list object", size=14)
    d.text(180, 304, "`a is b`  ->  `True`", size=14)
    d.line((360, 54), (360, 316), dashed=True)
    # right: copy, two objects
    d.box(400, 90, 70, 40, "`a`", r=20, tone="blue")
    d.box(400, 180, 70, 40, "`c`", r=20, tone="blue")
    d.box(530, 85, 150, 50, "`[1, 2, 3]`")
    d.text(605, 150, "list object", size=12)
    d.box(520, 175, 170, 50, "`[1, 2, 3, 5]`", tone="green")
    d.text(605, 240, "list object", size=12)
    d.arrow((472, 110), (527, 110))
    d.arrow((472, 200), (517, 200))
    d.text(540, 272, "Two names, two list objects", size=14)
    d.text(540, 304, "`a is c`  ->  `False`", size=14)
    return d


@diagram("day-05-*", "## 11. Tuples")
def tuple_locked():
    d = D("tuple-locked", 720, 330, "The name location refers to one immutable tuple object holding 18.52 at index 0 and 73.857 at index 1. Reading location[0] returns 18.52. The assignment location[0] = 20 raises TypeError: 'tuple' object does not support item assignment, and the tuple is unchanged.")
    d.title("A tuple is immutable")
    d.box(110, 92, 110, 40, "`location`", r=20, tone="blue")
    d.arrow((222, 112), (282, 112))
    d.box(286, 70, 250, 84, None, tone="gray", r=6)
    d.text(411, 168, "tuple object (immutable)", size=12)
    for i, v in enumerate(("18.52", "73.857")):
        d.box(300 + i * 112, 96, 110, 44, f"`{v}`", r=0, tone="purple", size=16)
        d.text(355 + i * 112, 83, f"`{i}`", size=12)
    d.text(190, 204, "`location[0]`", size=15)
    d.arrow((190, 218), (190, 244))
    d.box(125, 246, 130, 44, "`18.52`", tone="green", size=16)
    d.text(190, 310, "Indexing returns the element", size=13)
    d.text(500, 204, "`location[0] = 20`", size=15)
    d.arrow((500, 218), (500, 244))
    d.box(330, 246, 340, 44, "`TypeError: 'tuple' object does not`\n`support item assignment`", tone="red", size=12, )
    d.text(500, 310, "Item assignment is not allowed", size=13)
    return d


@diagram("day-06-*", "## 1. What a Dictionary Is")
def dict_diagram():
    d = D("dict", 720, 345, "The dictionary contact maps four keys to their values: name to Riya Sharma, phone to 98765-43210, city to Pune and age to 24. Keys are unique, values can be of any type, and values are retrieved by key, not by position.")
    d.title("A dictionary maps keys to values")
    d.box(120, 56, 480, 254, None, dashed=True)
    d.text(140, 76, "`contact`", anchor="start", size=15)
    rows = [('`"name"`', '`"Riya Sharma"`'), ('`"phone"`', '`"98765-43210"`'), ('`"city"`', '`"Pune"`'), ('`"age"`', "`24`")]
    for i, (k, v) in enumerate(rows):
        y = 96 + i * 52
        d.box(150, y, 140, 40, k, tone="blue")
        d.arrow((292, y + 20), (352, y + 20))
        d.box(356, y, 190, 40, v, tone="yellow")
    d.text(220, 328, "Keys: unique", size=13)
    d.text(451, 328, "Values: any type", size=13)
    d.bracket(612, 96, 292, label="Look up\nby key", size=13)
    return d


@diagram("day-06-*", "## 3. Adding, Updating and Deleting")
def dict_changes():
    d = D("dict-changes", 720, 325, 'The contact dictionary after the changes: email is a new key that was added, city was updated from Pune to Mumbai, and the phone and age pairs were deleted with pop() and del.')
    d.title("Change a dictionary in place")
    d.text(130, 64, "`contact`", size=15, anchor="start")
    rows = [
        ('`"name"`', '`"Riya Sharma"`', None, "No change"),
        ('`"phone"`', '`"98765-43210"`', "red", "Deleted by `pop()`"),
        ('`"city"`', '`"Mumbai"`', "yellow", 'Updated, was `"Pune"`'),
        ('`"age"`', "`24`", "red", "Deleted by `del`"),
        ('`"email"`', '`"riya@mail.com"`', "green", "Added: new key"),
    ]
    for i, (k, v, tone, note) in enumerate(rows):
        y = 80 + i * 44
        d.box(130, y, 130, 44, k, r=0, tone=tone, size=14)
        d.box(260, y, 190, 44, v, r=0, tone=tone, size=14)
        d.text(470, y + 22, note, size=14, anchor="start")
    return d


@diagram("day-06-*", "### Set operations")
def sets_venn():
    d = D("sets-venn", 720, 330, "Two overlapping sets from the skill-gap example. my_skills holds python, sql, excel and git. job_needs holds python, sql, docker and fastapi. The shaded overlap, python and sql, is my_skills & job_needs. docker and fastapi, only in job_needs, are job_needs - my_skills. Both circles together are the union my_skills | job_needs.")
    d.title("Set operations")
    n = d.name
    d.shapes.append(f'<clipPath id="cp-{n}"><circle cx="290" cy="175" r="110"/></clipPath>')
    d.shapes.append('<circle cx="290" cy="175" r="110" class="dg-gray"/><circle cx="430" cy="175" r="110" class="dg-gray"/>')
    d.shapes.append(f'<circle cx="430" cy="175" r="110" class="dg-yellow" clip-path="url(#cp-{n})"/>')
    d.shapes.append('<circle cx="290" cy="175" r="110" class="dg-s"/><circle cx="430" cy="175" r="110" class="dg-s"/>')
    d.text(244, 160, '`"excel"`', size=14)
    d.text(244, 190, '`"git"`', size=14)
    d.text(360, 160, '`"python"`', size=14)
    d.text(360, 190, '`"sql"`', size=14)
    d.text(474, 160, '`"docker"`', size=14)
    d.text(474, 190, '`"fastapi"`', size=14)
    d.text(180, 66, "`my_skills`", size=17)
    d.text(540, 66, "`job_needs`", size=17)
    d.text(360, 306, "`&` in both      `-` in the first only      `|` in either", size=14)
    return d


@diagram("day-06-*", "## 8. Choosing a Data Structure")
def choose_structure():
    d = D("choose-structure", 720, 345, "A comparison grid of list, tuple, dict and set. Ordered: list yes, tuple yes, dict yes by insertion order, set no. Mutable: list yes, tuple no, dict yes, set yes. Duplicates: list yes, tuple yes, dict no for keys, set no. Access: list and tuple by index, dict by key, set by an in test only.")
    d.title("Four collection types compared")
    x0, lw, cw, y0, hh, rh = 20, 140, 135, 62, 56, 50
    heads = ["List\n`[3, 1, 3]`", "Tuple\n`(17.4, 78.5)`", 'Dict\n`{"city": "Pune"}`', 'Set\n`{"py", "sql"}`']
    for c, head in enumerate(heads):
        d.box(x0 + lw + c * cw, y0, cw, hh, head, r=0, tone="purple", size=13)
    rows = [
        ("Ordered", ["Yes", "Yes", "Yes, by\ninsertion", "No"]),
        ("Mutable", ["Yes", "No", "Yes", "Yes"]),
        ("Duplicates", ["Yes", "Yes", "Keys: no\nvalues: yes", "No"]),
        ("Access by", ["Index\n`xs[0]`", "Index\n`t[0]`", 'Key\n`d["city"]`', "`x in s`\nonly"]),
    ]
    for r, (label, cells) in enumerate(rows):
        y = y0 + hh + r * rh
        d.box(x0, y, lw, rh, label, r=0, size=13)
        for c, val in enumerate(cells):
            tone = "green" if val.startswith("Yes") else "red" if val == "No" else None
            d.box(x0 + lw + c * cw, y, cw, rh, val, r=0, tone=tone, size=13)
    return d


@diagram("day-06-*", "## 5. The Counting Pattern")
def counting():
    d = D("count-words", 720, 450, "The text chai coffee chai tea chai coffee is split into six words. Each word goes through counts[word] = counts.get(word, 0) + 1, which fills a dictionary: chai 3, coffee 2, tea 1.")
    d.title("Counting words with a dictionary")
    d.text(360, 66, '`text = "chai coffee chai tea chai coffee"`', size=15)
    words = "chai coffee chai tea chai coffee".split()
    for i, w in enumerate(words):
        d.box(50 + i * 105, 88, 95, 40, f"`{w}`", tone="yellow" if w == "chai" else None)
    d.hbracket(50, 670, 136, "`for word in text.split():`", size=14)
    d.arrow((360, 174), (360, 196))
    d.box(160, 200, 400, 46, "`counts[word] = counts.get(word, 0) + 1`", tone="orange", size=14)
    d.arrow((360, 248), (360, 274))
    d.text(214, 332, "`counts`", size=15, anchor="end")
    rows = [["Key", "Count"], ['`"chai"`', "`3`"], ['`"coffee"`', "`2`"], ['`"tea"`', "`1`"]]
    d.grid(230, 278, rows, 130, 36, size=14, tones={(0, 0): "gray", (0, 1): "gray", (1, 0): "yellow", (1, 1): "yellow"})
    d.text(510, 332, "`get(word, 0)` gives 0\nthe first time", size=13, anchor="start")
    return d


@diagram("day-06-*", "## 6. Nested Data Structures")
def nested_orders():
    d = D("list-of-dicts", 720, 370, 'The list orders holds three dictionaries for orders 101 Biryani 320, 102 Pizza 450 and 103 Dosa 120. orders[1]["price"] first picks the dictionary at index 1, then the value for the key price, which is 450.')
    d.title("A list of dictionaries")
    d.box(20, 66, 680, 196, None, dashed=True)
    d.text(36, 86, "`orders`", size=15, anchor="start")
    data = [(101, '"Biryani"', 320, "True"), (102, '"Pizza"', 450, "False"), (103, '"Dosa"', 120, "True")]
    for i, (oid, food, price, done) in enumerate(data):
        x = 40 + i * 215
        d.text(x + 100, 86, f"`[{i}]`", size=15)
        d.box(x, 104, 200, 140, None, tone="yellow" if i == 1 else None)
        for j, line in enumerate((f'"id": {oid}', f'"food": {food}', f'"price": {price}', f'"delivered": {done}')):
            d.text(x + 16, 130 + j * 29, f"`{line}`", size=14, anchor="start")
    d.text(270, 296, '`orders[1]["price"]`', size=20)
    d.hbracket(170, 268, 312, "Index first", size=13)
    d.hbracket(272, 370, 312, "Then key", size=13)
    d.arrow((384, 296), (434, 296))
    d.box(444, 274, 80, 44, "`450`", tone="green", size=17)
    return d


@diagram("day-07-*", "### Reading a traceback from the bottom up")
def traceback():
    d = D("traceback-parts", 720, 330, "The traceback from shop.py. The File line shows the file and line number, line 7. The next line shows the statement that failed, total = price * qty. The last line, the exception type TypeError and its message, is the part to read first.")
    d.title("Read a traceback from the bottom up")
    d.box(14, 62, 492, 192, None, tone="gray")
    d.box(24, 205, 472, 38, None, tone="red")
    lines = [
        (86, "Traceback (most recent call last):"),
        (118, '  File "...shop.py", line 7, in <module>'),
        (148, "    total = price * qty"),
        (172, "            ~~~~~~^~~~~"),
        (224, "TypeError: can't multiply sequence by non-int of type 'str'"),
    ]
    for y, s in lines:
        d.text(36, y, f"`{s}`", size=14, anchor="start")
    d.arrow((528, 100), (352, 116))
    d.text(540, 100, "File and\nline number", size=14, anchor="start")
    d.arrow((528, 160), (222, 150))
    d.text(540, 160, "The statement\nthat failed", size=14, anchor="start")
    d.arrow((260, 286), (260, 257))
    d.text(260, 304, "Read first: exception type and message", size=14)
    return d


@diagram("day-07-*", "## 6. A Five-Step Debugging Method")
def debugging():
    d = D("debugging", 720, 260, "The five debugging steps from the lesson: read the error, reproduce the bug, inspect the values, reduce the problem, and explain the code. If the bug remains, repeat the cycle.")
    d.title("The debugging cycle")
    steps = ["Read the\nerror", "Reproduce\nthe bug", "Inspect\nthe values", "Reduce the\nproblem", "Explain\nthe code"]
    tones = {0: "red", 2: "yellow", 4: "green"}
    for i, s in enumerate(steps):
        x = 20 + i * 140
        d.box(x, 85, 115, 80, s, tone=tones.get(i), size=14)
        d.text(x + 57, 70, f"`{i + 1}`", size=14)
        if i < 4:
            d.arrow((x + 117, 125), (x + 137, 125))
    d.line((637, 167), (637, 215), (77, 215))
    d.arrow((77, 215), (77, 170))
    d.text(357, 232, "Bug remains: repeat the cycle", size=13)
    return d


@diagram("day-07-*", "## 7. Logic Errors")
def logic_error():
    d = D("logic-error", 720, 325, "The average of 80, 90 and 70. Left: the average is calculated and printed inside the loop, so the program prints 26.67, 56.67 and 80.0, and the first two values are wrong. Right: calculated after the loop, it prints only the correct 80.0.")
    d.title("A logic error: no exception, wrong result")
    d.line((360, 60), (360, 310), dashed=True)
    d.text(180, 72, "Bug: inside the loop", size=14)
    d.text(540, 72, "Fix: after the loop", size=14)
    d.box(30, 92, 300, 112, None)
    d.box(390, 92, 300, 112, None)
    d.box(36, 148, 288, 48, None, tone="yellow", r=2)
    left = ["for mark in marks:", "    total += mark", "    average = total / len(marks)", "    print(average)"]
    right = ["for mark in marks:", "    total += mark", "average = total / len(marks)", "print(average)"]
    for j, (a, b) in enumerate(zip(left, right)):
        d.text(44, 112 + j * 24, f"`{a}`", size=14, anchor="start")
        d.text(404, 112 + j * 24, f"`{b}`", size=14, anchor="start")
    d.arrow((180, 206), (180, 236))
    for j, (v, tone) in enumerate((("26.666…", "red"), ("56.666…", "red"), ("80.0", "green"))):
        d.box(45 + j * 90, 238, 90, 40, f"`{v}`", r=0, tone=tone, size=14)
    d.arrow((540, 206), (540, 236))
    d.box(495, 238, 90, 40, "`80.0`", r=0, tone="green", size=14)
    d.text(180, 300, "Prints 3 times, 2 wrong", size=13)
    d.text(540, 300, "Prints once, correct", size=13)
    return d


@diagram("day-01-*", "## 6. f-strings: Building Text from Values")
def f_string():
    d = D("f-string", 720, 330, "An f-string with the variables customer and items. Python evaluates each pair of braces and inserts the result, giving the text Riya ordered 3 items.")
    d.title("Each `{expression}` is evaluated and inserted")
    d.box(70, 70, 230, 46, '`customer = "Riya"`', r=23, tone="blue")
    d.box(420, 70, 230, 46, "`items = 3`", r=23, tone="blue")
    d.box(90, 160, 540, 54, '`f"{customer} ordered {items} items"`', tone="yellow")
    d.arrow((185, 118), (190, 156))
    d.arrow((535, 118), (420, 156))
    d.arrow((360, 216), (360, 252))
    d.box(200, 256, 320, 50, "`Riya ordered 3 items`", tone="green")
    return d


# ------------------------------------------------------------------ Day 2
@diagram("day-02-*", "### Real-world example: floor division and modulo")
def floor_mod():
    d = D("floor-mod", 720, 290, "135 minutes drawn as a bar split into 60, 60 and 15. Two full blocks of 60 fit, so 135 // 60 is 2. The 15 minutes left over are the remainder, so 135 % 60 is 15. Together, 135 equals 60 times 2 plus 15.")
    d.title("Splitting 135 minutes with `//` and `%`")
    # 4 px per minute: 60 -> 240 px, 15 -> 60 px
    d.box(60, 80, 240, 54, "`60`", tone="blue", r=0, size=17)
    d.box(300, 80, 240, 54, "`60`", tone="blue", r=0, size=17)
    d.box(540, 80, 60, 54, "`15`", tone="yellow", r=0, size=17)
    d.text(180, 66, "Hour 1", size=13)
    d.text(420, 66, "Hour 2", size=13)
    d.text(570, 66, "Remainder", size=13)
    d.hbracket(60, 540, 144, "`135 // 60` is `2` full hours")
    d.hbracket(540, 600, 144, "`135 % 60` is `15`")
    d.text(360, 236, "`135 = 60 * 2 + 15`", size=20)
    return d


@diagram("day-02-*", "### Operator precedence")
def precedence():
    d = D("precedence", 720, 310, "Operator order from first to last: parentheses, then **, then * / // %, then + and -. So 2 + 3 * 4 evaluates 3 * 4 first to get 2 + 12, which is 14.")
    d.title("Python evaluates `*` before `+`")
    d.text(185, 72, "First", size=14)
    for i, ops in enumerate(("`( )`", "`**`", "`*  /  //  %`", "`+  -`")):
        y = 92 + i * 46
        d.text(81, y + 19, f"`{i + 1}`", size=14)
        d.box(95, y, 180, 38, ops, tone="yellow" if i == 2 else None, size=15)
    d.text(185, 290, "Last", size=14)
    d.box(465, 92, 180, 40, "`2 + 3 * 4`", size=16)
    d.arrow((555, 134), (555, 170))
    d.text(540, 152, "`3 * 4` first", size=14, anchor="end")
    d.box(465, 172, 180, 40, "`2 + 12`", size=16)
    d.arrow((555, 214), (555, 250))
    d.text(540, 232, "Then `+`", size=14, anchor="end")
    d.box(465, 252, 180, 40, "`14`", tone="green", size=16)
    return d


@diagram("day-02-*", "### Concatenation and repetition")
def str_join_repeat():
    d = D("str-plus-times", 720, 270, 'Concatenation: "Riya" plus a space plus "Sharma" gives "Riya Sharma". Repetition: "=" times 30 gives a string of 30 equals signs.')
    d.title("Concatenation and repetition")
    d.text(40, 70, "Join with `+`", size=14, anchor="start")
    d.box(40, 88, 100, 46, '`"Riya"`', tone="blue")
    d.text(165, 111, "`+`", size=17)
    d.box(190, 88, 60, 46, '`" "`', tone="blue")
    d.text(275, 111, "`+`", size=17)
    d.box(300, 88, 110, 46, '`"Sharma"`', tone="blue")
    d.arrow((416, 111), (456, 111))
    d.box(466, 88, 190, 46, '`"Riya Sharma"`', tone="green")
    d.text(40, 172, "Repeat with `*`", size=14, anchor="start")
    d.box(40, 190, 80, 46, '`"="`', tone="blue")
    d.text(152, 213, "`* 30`", size=17)
    d.arrow((188, 213), (234, 213))
    d.box(244, 190, 300, 46, "`" + "=" * 30 + "`", tone="green", size=15)
    d.text(560, 213, "30 characters", size=13, anchor="start")
    return d


# ------------------------------------------------------------------ Day 4
@diagram("day-04-*", "### Start, stop and step")
def range_line():
    d = D("range-stop", 720, 270, "Number boxes 0 to 6. range(1, 6) starts at 1 and stops before 6, so it gives 1, 2, 3, 4 and 5. The stop value 6 is not included.")
    d.title("`range(1, 6)` stops before 6")
    x0, cw = 115, 70
    d.text(x0 + cw * 1.5, 72, "Start", size=14)
    d.text(x0 + cw * 6.5, 72, "Stop: not included", size=14)
    for i in range(7):
        if i == 6:
            d.box(x0 + i * cw, 92, cw, 56, f"`{i}`", dashed=True, tone="red", size=17)
        else:
            d.box(x0 + i * cw, 92, cw, 56, f"`{i}`", tone="green" if 1 <= i <= 5 else None, r=0, size=17)
    d.hbracket(x0 + cw, x0 + 6 * cw, 160, "`range(1, 6)` gives 1, 2, 3, 4, 5")
    d.text(360, 238, "`list(range(1, 6))` is `[1, 2, 3, 4, 5]`", size=15)
    return d


@diagram("day-04-*", "## 9. Nested Loops")
def nested_loops():
    d = D("nested-grid", 720, 360, "The 3 by 3 multiplication grid. The outer loop picks row 1, 2, 3 going down. For each row the inner loop runs col 1, 2, 3 across, printing row times col. The inner body runs 9 times.")
    d.title("The inner loop finishes each row")
    gx, gy, cw, ch = 240, 110, 110, 54
    d.arrow((gx, 66), (gx + 3 * cw, 66))
    d.text(gx + 3 * cw + 16, 66, "Inner loop", size=14, anchor="start")
    d.arrow((140, gy), (140, gy + 3 * ch))
    d.text(124, gy + 1.5 * ch, "Outer\nloop", size=14, anchor="end")
    for c in range(3):
        d.text(gx + c * cw + cw / 2, 92, f"`col = {c + 1}`", size=14)
    for r in range(3):
        d.text(gx - 16, gy + r * ch + ch / 2, f"`row = {r + 1}`", size=14, anchor="end")
        for c in range(3):
            d.box(gx + c * cw, gy + r * ch, cw, ch, f"`{r + 1} * {c + 1} = {(r + 1) * (c + 1)}`", tone="yellow" if r == 0 else None, r=0, size=14)
    d.text(360, 300, "Row 1 runs all 3 columns before row 2 starts", size=14)
    d.text(360, 328, "3 rows x 3 columns = 9 runs", size=14)
    return d
