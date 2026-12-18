"""Extra lesson diagrams, Days 1-7.

Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output,
correct; yellow = the one thing to look at; red = errors, wrong, removed; purple = types and
structure; orange = a step or action; gray = neutral containers. At most 3 tones per diagram.
"""
from site_builder.diagrams import D, diagram


@diagram("day-01-*", "## 1. What a Program Is")
def program_flow():
    d = D("program-flow", 720, 250, "A program runs in three steps: your code file, the Python interpreter reading it line by line, and the output it prints.")
    d.title("How a program runs")
    d.box(30, 80, 190, 100, "Source code\n`hello.py`", tone="blue")
    d.box(265, 80, 190, 100, "Python\ninterpreter", tone="orange")
    d.box(500, 80, 190, 100, "Output\n`Namaste, Asha`", tone="green")
    d.arrow((222, 130), (262, 130))
    d.arrow((457, 130), (497, 130))
    d.hbracket(265, 455, 196, "Reads top to bottom, one line at a time")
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
    d = D("comments", 720, 270, "Python skips a full comment line and the comment after print(\"Welcome\"). Only print(\"Welcome\") runs, so the output is Welcome.")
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
    d = D("variables", 720, 300, "Three variables. The names city, price and in_stock each point to a value: the text Pune, the whole number 250 and the boolean True.")
    d.title("A variable is a name for a value")
    rows = [("`city`", '`"Pune"`', "str"), ("`price`", "`250`", "int"), ("`in_stock`", "`True`", "bool")]
    for i, (name, val, kind) in enumerate(rows):
        y = 80 + i * 70
        d.box(110, y, 150, 46, name, r=23, tone="blue")
        d.arrow((262, y + 23), (352, y + 23))
        d.box(356, y, 170, 46, val, tone="yellow")
        d.box(556, y + 7, 74, 32, kind, r=16, tone="purple", size=13)
    d.text(185, 278, "Name", size=13)
    d.text(441, 278, "Value", size=13)
    d.text(593, 278, "Type", size=13)
    return d


@diagram("day-01-*", "## 5. Naming Rules and Conventions")
def naming_rules():
    d = D("naming-rules", 720, 315, "Valid and invalid variable names: user_name is fine but user-name is not, price2 is fine but 2price is not, city is fine but class is not, because class is a keyword.")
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
    d = D("data-types", 720, 280, "The four basic data types: int for whole numbers like 42, float for decimals like 3.14, str for text like chai, and bool for True or False.")
    d.title("Four basic data types")
    d.box(55, 85, 100, 100, "`42`", tone="purple", size=17)
    d.circle(275, 135, 52, "`3.14`", tone="purple", size=17)
    d.box(395, 100, 150, 70, '`"chai"`', tone="purple", size=17)
    d.diamond(625, 135, 120, 100, "`True`", tone="purple", size=16)
    for x, s in ((105, "int\nwhole number"), (275, "float\ndecimal"), (470, "str\ntext"), (625, "bool\ntrue or false")):
        d.text(x, 236, s, size=14)
    return d


@diagram("day-02-*", "## 6. Type Conversion")
def type_conversion():
    d = D("type-conversion", 720, 250, "input() always returns text. The text 42 must be converted with int() before you can do maths with it, giving the number 42 and then 84.")
    d.title("input() always gives you text")
    d.box(20, 90, 120, 60, "`input()`", tone="orange")
    d.box(180, 90, 110, 60, '`"42"`', tone="yellow")
    d.box(330, 90, 110, 60, "`int()`", tone="orange")
    d.box(480, 90, 90, 60, "`42`")
    d.box(610, 90, 90, 60, "`84`", tone="green")
    for a, b in ((142, 177), (292, 327), (442, 477), (572, 607)):
        d.arrow((a, 120), (b, 120))
    d.text(235, 172, "str", size=14)
    d.text(525, 172, "int", size=14)
    d.text(589, 100, "`* 2`", size=13)
    d.hbracket(180, 290, 196, "Text, not a number", size=13)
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
    d = D("elif-flow", 720, 600, "An if, elif, else chain checked from top to bottom with score equal to 72. 72 is not 90 or more, not 75 or more, but is 60 or more, so grade C runs and the rest are skipped.")
    d.title("Python checks each condition in order")
    d.box(150, 62, 160, 42, "`score = 72`", r=21, tone="blue")
    conds = [("`score >= 90`", "Grade A"), ("`score >= 75`", "Grade B"), ("`score >= 60`", "Grade C")]
    y = 165
    d.arrow((230, 106), (230, y - 38))
    for i, (cond, grade) in enumerate(conds):
        taken = grade == "Grade C"
        d.diamond(230, y, 210, 74, cond, tone="yellow" if taken else None)
        d.arrow((336, y), (436, y))
        d.text(386, y - 14, "yes", size=13)
        d.box(440, y - 22, 150, 44, grade, tone="green" if taken else None)
        d.line((590, y), (650, y))
        d.arrow((230, y + 38), (230, y + 72))
        d.text(250, y + 55, "no", size=13, anchor="start")
        y += 110
    d.box(150, y - 36, 160, 44, "else: Grade D")
    d.line((650, 165), (650, 568))
    d.arrow((650, 568), (312, 568))
    d.arrow((230, y + 9), (230, 546))
    d.box(150, 548, 160, 40, "Continue", r=20)
    d.text(515, 424, "72 takes this branch", size=13)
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
    d = D("break-continue", 720, 340, "Two loops over items 1 to 5. With continue, item 3 is skipped and the loop goes on to 4 and 5. With break, items 1 to 3 run, the loop stops after 3, and items 4 and 5 never run.")
    d.title("`continue` skips one, `break` stops all")
    xs = [170 + i * 100 for i in range(5)]
    # continue row
    d.text(30, 108, "`continue`", size=16, anchor="start")
    d.text(30, 132, "Skips one", size=13, anchor="start")
    for i, x in enumerate(xs):
        if i == 2:
            d.box(x, 98, 70, 46, f"`{i + 1}`", dashed=True, size=16)
        else:
            d.box(x, 98, 70, 46, f"`{i + 1}`", tone="green", size=16)
    d.arrow((xs[0] + 72, 121), (xs[1] - 2, 121))
    d.arrow((xs[3] + 72, 121), (xs[4] - 2, 121))
    d.arrow((xs[1] + 35, 95), (xs[1] + 35, 74), (xs[3] + 35, 74), (xs[3] + 35, 95))
    d.text(xs[2] + 35, 164, "Skipped", size=13)
    # break row
    d.text(30, 238, "`break`", size=16, anchor="start")
    d.text(30, 262, "Stops the loop", size=13, anchor="start")
    for i, x in enumerate(xs):
        if i >= 3:
            d.box(x, 228, 70, 46, f"`{i + 1}`", dashed=True, size=16)
        else:
            d.box(x, 228, 70, 46, f"`{i + 1}`", tone="green", size=16)
    d.arrow((xs[0] + 72, 251), (xs[1] - 2, 251))
    d.arrow((xs[1] + 72, 251), (xs[2] - 2, 251))
    d.box(451, 212, 8, 78, None, tone="red", r=0)
    d.text(455, 192, "Exit here", size=13)
    d.hbracket(xs[3], xs[4] + 70, 284, "Never run", size=13)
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
    d = D("list-index", 720, 300, "The list scores holds 87, 45, 92, 60 and 71. Positive indexes count from 0 on the left. Negative indexes count from -1 on the right. The slice scores[1:4] takes positions 1, 2 and 3.")
    d.title("Indexing a list")
    vals = [87, 45, 92, 60, 71]
    x0, cw = 135, 90
    d.text(x0 - 18, 140, "`scores`", anchor="end")
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, 110, cw, 60, f"`{v}`", tone="yellow" if 1 <= i <= 3 else None, r=0, size=17)
        d.text(x0 + i * cw + cw / 2, 90, f"`{i}`", size=14)
        d.text(x0 + i * cw + cw / 2, 190, f"`{i - 5}`", size=14)
    d.text(x0 + 5 * cw + 18, 90, "From left", size=13, anchor="start")
    d.text(x0 + 5 * cw + 18, 190, "From right", size=13, anchor="start")
    d.hbracket(x0 + cw, x0 + 4 * cw, 212, "`scores[1:4]` stops before index 4", size=14)
    return d


@diagram("day-05-*", "## 4. Adding and Removing Elements")
def list_methods():
    d = D("list-methods", 720, 410, 'The cart list step by step: append adds eggs at the end, insert(0, "coffee") adds coffee at the front, extend adds jam and rice, remove("bread") takes out bread and pop() takes out the last item, rice.')
    d.title("Adding and removing list items")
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
    d = D("sort-vs-sorted", 720, 320, "Left: scores.sort() reorders the same list in place and returns None. Right: sorted(scores) builds a new sorted list and the original scores list stays the same.")
    old, new = "`[72, 95, 58, 88, 95]`", "`[58, 72, 88, 95, 95]`"
    d.text(180, 36, "`scores.sort()`", size=18)
    d.text(540, 36, "`sorted(scores)`", size=18)
    d.line((360, 60), (360, 300), dashed=True)
    # left: in place
    d.box(70, 72, 220, 44, old, tone="blue")
    d.arrow((180, 118), (180, 172))
    d.text(194, 145, "Same list", size=13, anchor="start")
    d.box(70, 176, 220, 44, new, tone="green")
    d.text(180, 248, "The list itself changes", size=14)
    d.text(180, 280, "Returns `None`", size=14)
    # right: new list
    d.box(430, 72, 220, 44, old, tone="blue")
    d.arrow((540, 118), (540, 172))
    d.text(554, 145, "Copy, then sort", size=13, anchor="start")
    d.box(430, 176, 220, 44, new, tone="green")
    d.text(540, 248, "Returns a new list", size=14)
    d.text(540, 280, "`scores` stays the same", size=14)
    return d


@diagram("day-05-*", "## 7. Strings and Lists: `split()` and `join()`")
def split_join():
    d = D("split-join", 720, 360, 'The text "milk,eggs,bread" is split on commas into a list of three strings: milk, eggs and bread. Joining that list with ", " gives back one string: "milk, eggs, bread".')
    d.title("`split()` breaks text, `join()` glues it")
    d.text(170, 92, "`text`", size=15, anchor="end")
    d.box(250, 70, 220, 44, '`"milk,eggs,bread"`', tone="blue")
    d.arrow((360, 116), (360, 168))
    d.text(376, 142, '`text.split(",")`', size=15, anchor="start")
    d.text(170, 194, "`items`", size=15, anchor="end")
    for i, w in enumerate(['`"milk"`', '`"eggs"`', '`"bread"`']):
        d.box(195 + i * 115, 172, 100, 44, w, tone="yellow")
    d.arrow((360, 218), (360, 270))
    d.text(376, 236, '`", ".join(items)`', size=15, anchor="start")
    d.text(376, 258, "Called on the separator", size=13, anchor="start")
    d.text(170, 296, "Result", size=14, anchor="end")
    d.box(240, 274, 240, 44, '`"milk, eggs, bread"`', tone="green")
    d.text(360, 340, "A list of 3 strings in the middle", size=13)
    return d


@diagram("day-05-*", "## 9. Aliasing and Copying")
def aliasing():
    d = D("aliasing", 720, 300, "Left: after b = a, both names point to the same list, so a change through b shows in a. Right: after b = a.copy(), b points to a separate list.")
    d.text(180, 34, "`b = a`", size=18)
    d.text(540, 34, "`b = a.copy()`", size=18)
    d.box(40, 80, 70, 40, "`a`", r=20, tone="blue")
    d.box(40, 170, 70, 40, "`b`", r=20, tone="blue")
    d.box(190, 120, 140, 50, "`[1, 2, 3]`", tone="yellow")
    d.arrow((112, 100), (188, 135))
    d.arrow((112, 190), (188, 155))
    d.text(180, 245, "One list, two names", size=14)
    d.line((360, 60), (360, 270), dashed=True)
    d.box(400, 80, 70, 40, "`a`", r=20, tone="blue")
    d.box(400, 170, 70, 40, "`b`", r=20, tone="blue")
    d.box(540, 75, 140, 50, "`[1, 2, 3]`")
    d.box(540, 165, 140, 50, "`[1, 2, 3]`", tone="green")
    d.arrow((472, 100), (537, 100))
    d.arrow((472, 190), (537, 190))
    d.text(540, 245, "Two separate lists", size=14)
    return d


@diagram("day-05-*", "## 11. Tuples")
def tuple_locked():
    d = D("tuple-locked", 720, 305, "The tuple location holds 17.385 and 78.486. Reading location[0] works and gives 17.385. Changing it with location[0] = 20 fails with a TypeError, because a tuple cannot change.")
    d.title("A tuple cannot change")
    d.text(238, 105, "`location`", size=15, anchor="end")
    for i, v in enumerate(("17.385", "78.486")):
        d.box(255 + i * 110, 80, 110, 50, f"`{v}`", r=0, tone="purple", size=16)
        d.text(310 + i * 110, 66, f"`{i}`", size=13)
    d.box(494, 98, 28, 22, None, r=3)
    d.path("M499 98 v-7 a9 9 0 0 1 18 0 v7")
    d.text(190, 172, "`location[0]`", size=15)
    d.arrow((190, 186), (190, 214))
    d.box(125, 216, 130, 44, "`17.385`", tone="green", size=16)
    d.text(190, 282, "Reading works", size=14)
    d.text(530, 172, "`location[0] = 20`", size=15)
    d.arrow((530, 186), (530, 214))
    d.box(430, 216, 200, 44, "`TypeError`", tone="red", size=16)
    d.text(530, 282, "Changing fails", size=14)
    return d


@diagram("day-06-*", "## 1. What a Dictionary Is")
def dict_diagram():
    d = D("dict", 720, 320, "A dictionary named student. Each key points to its value: name to Asha, age to 21 and city to Pune. You look values up by key, not by position.")
    d.title("A dictionary maps keys to values")
    d.box(140, 62, 440, 226, None, dashed=True)
    d.text(160, 80, "`student`", anchor="start", size=15)
    rows = [('`"name"`', '`"Asha"`'), ('`"age"`', "`21`"), ('`"city"`', '`"Pune"`')]
    for i, (k, v) in enumerate(rows):
        y = 105 + i * 60
        d.box(175, y, 140, 42, k, tone="blue")
        d.arrow((317, y + 21), (397, y + 21))
        d.box(400, y, 145, 42, v, tone="yellow")
    d.text(245, 300, "Keys: unique", size=13)
    d.text(472, 300, "Values: anything", size=13)
    d.bracket(592, 105, 267, label="Look up\nby key", size=13)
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


@diagram("day-06-*", "## 7. Sets")
def sets_venn():
    d = D("sets-venn", 720, 320, "Two overlapping sets. a holds python, sql and excel. b holds sql, excel and tableau. The shaded overlap, sql and excel, is the intersection a & b. Both circles together are the union a | b.")
    d.title("Set operations")
    n = d.name
    d.shapes.append(f'<clipPath id="cp-{n}"><circle cx="290" cy="175" r="110"/></clipPath>')
    d.shapes.append('<circle cx="290" cy="175" r="110" class="dg-gray"/><circle cx="430" cy="175" r="110" class="dg-gray"/>')
    d.shapes.append(f'<circle cx="430" cy="175" r="110" class="dg-yellow" clip-path="url(#cp-{n})"/>')
    d.shapes.append('<circle cx="290" cy="175" r="110" class="dg-s"/><circle cx="430" cy="175" r="110" class="dg-s"/>')
    d.text(235, 175, '`"python"`')
    d.text(360, 160, '`"sql"`')
    d.text(360, 190, '`"excel"`')
    d.text(488, 175, '`"tableau"`')
    d.text(195, 70, "`a`", size=18)
    d.text(525, 70, "`b`", size=18)
    d.text(360, 306, "`a & b`  overlap      `a | b`  everything      `a - b`  only in a", size=14)
    return d


@diagram("day-06-*", "## 8. Choosing a Data Structure")
def choose_structure():
    d = D("choose-structure", 720, 270, "Four containers side by side. A list is an ordered series that can change. A tuple is a fixed record that cannot change. A dictionary looks values up by name. A set keeps unique items only.")
    d.title("Pick the right container")
    heads = ["List `[ ]`", "Tuple `( )`", "Dict `{k: v}`", "Set `{ }`"]
    uses = ["Ordered items\nthat change", "Fixed record,\nno changes", "Look up\nby name", "Unique items\nonly"]
    for i, (head, use) in enumerate(zip(heads, uses)):
        cx = 98 + i * 175
        d.box(cx - 72, 58, 144, 36, head, r=18, tone="purple", size=14)
        d.text(cx, 228, use, size=13)
    # list: cells with indexes
    cx = 98
    for j, v in enumerate((5, 2, 5, 8)):
        d.box(cx - 60 + j * 30, 140, 30, 34, f"`{v}`", r=0, size=14)
        d.text(cx - 45 + j * 30, 124, f"`{j}`", size=12)
    # tuple: two cells and a lock
    cx = 273
    d.box(cx - 10, 116, 20, 16, None, r=2)
    d.path(f"M{cx - 6} 116 v-5 a6 6 0 0 1 12 0 v5")
    for j, v in enumerate(("17.4", "78.5")):
        d.box(cx - 56 + j * 56, 140, 56, 34, f"`{v}`", r=0, size=13)
    # dict: key -> value
    cx = 448
    for j, (k, v) in enumerate((("name", "Riya"), ("city", "Pune"))):
        y = 120 + j * 40
        d.box(cx - 76, y, 52, 30, f"`{k}`", size=13)
        d.arrow((cx - 22, y + 15), (cx + 18, y + 15))
        d.box(cx + 22, y, 54, 30, f"`{v}`", size=13)
    # set: a bag of unique items
    cx = 623
    d.circle(cx, 155, 44)
    for dx, dy, v in ((-18, -14, "py"), (16, -10, "sql"), (0, 18, "ml")):
        d.text(cx + dx, 155 + dy, f"`{v}`", size=13)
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
    d = D("traceback-parts", 720, 330, "The traceback from shop.py. The File line shows which file and line, line 7. The next line shows the code that failed, total = price * qty. The last line, TypeError and its message, is the part to read first.")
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
    d.text(540, 100, "Which file\nand line", size=14, anchor="start")
    d.arrow((528, 160), (222, 150))
    d.text(540, 160, "The line\nthat failed", size=14, anchor="start")
    d.arrow((260, 286), (260, 257))
    d.text(260, 304, "Read this first: error type and message", size=14)
    return d


@diagram("day-07-*", "## 6. A Five-Step Debugging Method")
def debugging():
    d = D("debugging", 720, 260, "The five debugging steps from the lesson: read the error, reproduce the bug, inspect the values, reduce the problem, and explain the code aloud. If the bug is still there, start again.")
    d.title("Debugging is a loop")
    steps = ["Read the\nerror", "Reproduce\nthe bug", "Inspect\nthe values", "Reduce the\nproblem", "Explain it\naloud"]
    tones = {0: "red", 2: "yellow", 4: "green"}
    for i, s in enumerate(steps):
        x = 20 + i * 140
        d.box(x, 85, 115, 80, s, tone=tones.get(i), size=14)
        d.text(x + 57, 70, f"`{i + 1}`", size=14)
        if i < 4:
            d.arrow((x + 117, 125), (x + 137, 125))
    d.line((637, 167), (637, 215), (77, 215))
    d.arrow((77, 215), (77, 170))
    d.text(357, 232, "Still broken? Start again", size=13)
    return d


@diagram("day-07-*", "## 7. Logic Errors")
def logic_error():
    d = D("logic-error", 720, 325, "The average of 80, 90 and 70. Left: the average is printed inside the loop, so it prints 26.67, 56.67 and 80.0, and the first two are wrong. Right: printed after the loop, it prints only the correct 80.0.")
    d.title("A logic error runs but gives a wrong answer")
    d.line((360, 60), (360, 310), dashed=True)
    d.text(180, 72, "Bug: inside the loop", size=14)
    d.text(540, 72, "Fix: after the loop", size=14)
    d.box(36, 148, 288, 48, None, tone="yellow", r=2)
    d.box(30, 92, 300, 112, None)
    d.box(390, 92, 300, 112, None)
    left = ["for m in marks:", "    total += m", "    average = total / len(marks)", "    print(average)"]
    right = ["for m in marks:", "    total += m", "average = total / len(marks)", "print(average)"]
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
    d = D("f-string", 720, 330, "An f-string template with the variables name and age. Python replaces each pair of braces with the value, giving the text Hi Asha, you are 24.")
    d.title("An f-string fills in the gaps")
    d.box(70, 70, 230, 46, '`name = "Asha"`', r=23, tone="blue")
    d.box(420, 70, 230, 46, "`age = 24`", r=23, tone="blue")
    d.box(110, 160, 500, 54, '`f"Hi {name}, you are {age}"`', tone="yellow")
    d.arrow((185, 118), (250, 156))
    d.arrow((535, 118), (470, 156))
    d.arrow((360, 216), (360, 252))
    d.box(180, 256, 360, 50, "`Hi Asha, you are 24`", tone="green")
    return d


# ------------------------------------------------------------------ Day 2
@diagram("day-02-*", "### Real-world example: floor division and modulo")
def floor_mod():
    d = D("floor-mod", 720, 290, "17 slices shared by 5 friends. The slices make three full rounds of 5, so 17 // 5 is 3, and 2 slices are left over, so 17 % 5 is 2. Together, 17 equals 5 times 3 plus 2.")
    d.title("17 slices shared by 5 friends")
    for g in range(3):
        gx = 40 + g * 185
        d.box(gx, 72, 170, 50, None, dashed=True, tone="gray")
        for k in range(5):
            d.circle(gx + 21 + k * 32, 97, 12, tone="blue")
        d.text(gx + 85, 142, f"Round {g + 1}", size=13)
    d.circle(612, 97, 12, tone="yellow")
    d.circle(644, 97, 12, tone="yellow")
    d.hbracket(40, 580, 162, "`17 // 5` is 3 full rounds")
    d.hbracket(598, 658, 162, "`17 % 5` is 2")
    d.text(360, 250, "`17 = 5 * 3 + 2`", size=20)
    return d


@diagram("day-02-*", "### Operator precedence")
def precedence():
    d = D("precedence", 720, 310, "Operator order from first to last: parentheses, then **, then * / // %, then + and -. So 2 + 3 * 4 works out 3 * 4 first to get 2 + 12, which is 14.")
    d.title("Python does `*` before `+`")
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
    d = D("str-plus-times", 720, 270, 'Concatenation: "Virat" plus a space plus "Kohli" gives "Virat Kohli". Repetition: "Go " times 3 gives "Go Go Go " with three copies side by side.')
    d.title("Joining and repeating text")
    d.text(40, 70, "Join with `+`", size=14, anchor="start")
    d.box(40, 88, 100, 46, '`"Virat"`', tone="blue")
    d.text(165, 111, "`+`", size=17)
    d.box(190, 88, 60, 46, '`" "`', tone="blue")
    d.text(275, 111, "`+`", size=17)
    d.box(300, 88, 100, 46, '`"Kohli"`', tone="blue")
    d.arrow((410, 111), (456, 111))
    d.box(466, 88, 170, 46, '`"Virat Kohli"`', tone="green")
    d.text(40, 172, "Repeat with `*`", size=14, anchor="start")
    d.box(40, 190, 100, 46, '`"Go "`', tone="blue")
    d.text(172, 213, "`* 3`", size=17)
    d.arrow((205, 213), (251, 213))
    for i in range(3):
        d.box(261 + i * 80, 190, 80, 46, "`Go `", tone="green", r=0)
    d.text(515, 213, '`"Go Go Go "`', size=15, anchor="start")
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
