"""Extra lesson diagrams, Days 1-7."""
from site_builder.diagrams import D, diagram


@diagram("day-01-*", "## 6. f-strings: Building Text from Values")
def f_string():
    d = D("f-string", 720, 330, "An f-string template with the variables name and age. Python replaces each pair of braces with the value, giving the text Hi Asha, you are 24.")
    d.title("An f-string fills in the gaps")
    d.box(70, 70, 230, 46, '`name = "Asha"`', r=23)
    d.box(420, 70, 230, 46, "`age = 24`", r=23)
    d.box(110, 160, 500, 54, '`f"Hi {name}, you are {age}"`')
    d.arrow((185, 118), (250, 156))
    d.arrow((535, 118), (470, 156))
    d.arrow((360, 216), (360, 252))
    d.box(180, 256, 360, 50, "`Hi Asha, you are 24`", fill=True)
    return d


# ------------------------------------------------------------------ Day 2
@diagram("day-02-*", "### Real-world example: floor division and modulo")
def floor_mod():
    d = D("floor-mod", 720, 290, "17 slices shared by 5 friends. The slices make three full rounds of 5, so 17 // 5 is 3, and 2 slices are left over, so 17 % 5 is 2. Together, 17 equals 5 times 3 plus 2.")
    d.title("17 slices shared by 5 friends")
    for g in range(3):
        gx = 40 + g * 185
        d.box(gx, 72, 170, 50, None, dashed=True)
        for k in range(5):
            d.circle(gx + 21 + k * 32, 97, 12)
        d.text(gx + 85, 142, f"Round {g + 1}", size=13)
    d.circle(612, 97, 12, fill=True)
    d.circle(644, 97, 12, fill=True)
    d.hbracket(40, 580, 162, "`17 // 5` is 3 full rounds")
    d.hbracket(598, 658, 162, "`17 % 5` is 2")
    d.text(360, 250, "`17 = 5 * 3 + 2`", size=20)
    return d


@diagram("day-02-*", "### Concatenation and repetition")
def str_join_repeat():
    d = D("str-plus-times", 720, 270, 'Concatenation: "Virat" plus a space plus "Kohli" gives "Virat Kohli". Repetition: "Go " times 3 gives "Go Go Go " with three copies side by side.')
    d.title("Joining and repeating text")
    d.text(40, 70, "Join with `+`", size=14, anchor="start")
    d.box(40, 88, 100, 46, '`"Virat"`')
    d.text(165, 111, "`+`", size=17)
    d.box(190, 88, 60, 46, '`" "`')
    d.text(275, 111, "`+`", size=17)
    d.box(300, 88, 100, 46, '`"Kohli"`')
    d.arrow((410, 111), (456, 111))
    d.box(466, 88, 170, 46, '`"Virat Kohli"`', fill=True)
    d.text(40, 172, "Repeat with `*`", size=14, anchor="start")
    d.box(40, 190, 100, 46, '`"Go "`')
    d.text(172, 213, "`* 3`", size=17)
    d.arrow((205, 213), (251, 213))
    for i in range(3):
        d.box(261 + i * 80, 190, 80, 46, "`Go `", fill=True, r=0)
    d.text(515, 213, '`"Go Go Go "`', size=15, anchor="start")
    return d


# ------------------------------------------------------------------ Day 3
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
    fills = {(r, c) for r in range(1, 5) for c in range(2, 5) if rows[r][c] == t}
    d.grid(60, 65, rows, 120, 40, fill_cells=fills, size=15)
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
        d.box(45 + (i % 3) * 100, 112 + (i // 3) * 60, 90, 40, v, fill=True, r=20)
    for i, v in enumerate(truthy):
        d.box(385 + (i % 3) * 100, 112 + (i // 3) * 60, 90, 40, v, r=20)
    d.text(360, 270, "Zero, empty or `None` is falsy. Almost everything else is truthy.", size=14)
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
            d.box(x0 + i * cw, 92, cw, 56, f"`{i}`", dashed=True, size=17)
        else:
            d.box(x0 + i * cw, 92, cw, 56, f"`{i}`", fill=1 <= i <= 5, r=0, size=17)
    d.hbracket(x0 + cw, x0 + 6 * cw, 160, "`range(1, 6)` gives 1, 2, 3, 4, 5")
    d.text(360, 238, "`list(range(1, 6))` is `[1, 2, 3, 4, 5]`", size=15)
    return d


@diagram("day-04-*", "## 6. `break` and `continue`")
def break_continue():
    d = D("break-continue", 720, 340, "Two loops over items 1 to 5. With continue, item 3 is skipped and the loop goes on to 4 and 5. With break, items 1 to 3 run, the loop stops after 3, and items 4 and 5 never run.")
    d.title("`continue` skips one, `break` stops all")
    xs = [170 + i * 100 for i in range(5)]
    # continue row
    d.text(30, 108, "`continue`", size=16, anchor="start")
    d.text(30, 132, "Skips one item", size=13, anchor="start")
    for i, x in enumerate(xs):
        if i == 2:
            d.box(x, 98, 70, 46, f"`{i + 1}`", dashed=True, size=16)
        else:
            d.box(x, 98, 70, 46, f"`{i + 1}`", fill=True, size=16)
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
            d.box(x, 228, 70, 46, f"`{i + 1}`", fill=True, size=16)
    d.arrow((xs[0] + 72, 251), (xs[1] - 2, 251))
    d.arrow((xs[1] + 72, 251), (xs[2] - 2, 251))
    d.box(451, 212, 8, 78, None, fill=True, r=0)
    d.text(455, 192, "Exit here", size=13)
    d.hbracket(xs[3], xs[4] + 70, 284, "Never run", size=13)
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
            d.box(gx + c * cw, gy + r * ch, cw, ch, f"`{r + 1} * {c + 1} = {(r + 1) * (c + 1)}`", fill=r == 0, r=0, size=14)
    d.text(360, 300, "Row 1 runs all 3 columns before row 2 starts", size=14)
    d.text(360, 328, "3 rows x 3 columns = 9 runs of the inner body", size=14)
    return d


# ------------------------------------------------------------------ Day 5
@diagram("day-05-*", "## 6. Sorting: In-Place versus a New List")
def sort_vs_sorted():
    d = D("sort-vs-sorted", 720, 320, "Left: scores.sort() reorders the same list in place and returns None. Right: sorted(scores) builds a new sorted list and the original scores list stays the same.")
    old, new = "`[72, 95, 58, 88, 95]`", "`[58, 72, 88, 95, 95]`"
    d.text(180, 36, "`scores.sort()`", size=18)
    d.text(540, 36, "`sorted(scores)`", size=18)
    d.line((360, 60), (360, 300), dashed=True)
    # left: in place
    d.box(70, 72, 220, 44, old)
    d.arrow((180, 118), (180, 172))
    d.text(194, 145, "Same list", size=13, anchor="start")
    d.box(70, 176, 220, 44, new, fill=True)
    d.text(180, 248, "The list itself changes", size=14)
    d.text(180, 280, "Returns `None`", size=14)
    # right: new list
    d.box(430, 72, 220, 44, old)
    d.arrow((540, 118), (540, 172))
    d.text(554, 145, "Copy, then sort", size=13, anchor="start")
    d.box(430, 176, 220, 44, new, fill=True)
    d.text(540, 248, "Returns a new list", size=14)
    d.text(540, 280, "`scores` stays the same", size=14)
    return d


@diagram("day-05-*", "## 7. Strings and Lists: `split()` and `join()`")
def split_join():
    d = D("split-join", 720, 360, 'The text "milk,eggs,bread" is split on commas into a list of three strings: milk, eggs and bread. Joining that list with ", " gives back one string: "milk, eggs, bread".')
    d.title("`split()` breaks text, `join()` glues it")
    d.text(170, 92, "`text`", size=15, anchor="end")
    d.box(250, 70, 220, 44, '`"milk,eggs,bread"`')
    d.arrow((360, 116), (360, 168))
    d.text(376, 142, '`text.split(",")`', size=15, anchor="start")
    d.text(170, 194, "`items`", size=15, anchor="end")
    for i, w in enumerate(['`"milk"`', '`"eggs"`', '`"bread"`']):
        d.box(195 + i * 115, 172, 100, 44, w, fill=True)
    d.arrow((360, 218), (360, 270))
    d.text(376, 236, '`", ".join(items)`', size=15, anchor="start")
    d.text(376, 258, "Called on the separator", size=13, anchor="start")
    d.text(170, 296, "Result", size=14, anchor="end")
    d.box(240, 274, 240, 44, '`"milk, eggs, bread"`')
    d.text(360, 340, "A list of 3 strings sits in the middle", size=13)
    return d


# ------------------------------------------------------------------ Day 6
@diagram("day-06-*", "## 5. The Counting Pattern")
def counting():
    d = D("count-words", 720, 450, "The text chai coffee chai tea chai coffee is split into six words. Each word goes through counts[word] = counts.get(word, 0) + 1, which fills a dictionary: chai 3, coffee 2, tea 1.")
    d.title("Counting words with a dictionary")
    d.text(360, 66, '`text = "chai coffee chai tea chai coffee"`', size=15)
    words = "chai coffee chai tea chai coffee".split()
    for i, w in enumerate(words):
        d.box(50 + i * 105, 88, 95, 40, f"`{w}`", fill=w == "chai")
    d.hbracket(50, 670, 136, "`for word in text.split():`", size=14)
    d.arrow((360, 174), (360, 196))
    d.box(160, 200, 400, 46, "`counts[word] = counts.get(word, 0) + 1`", size=14)
    d.arrow((360, 248), (360, 274))
    d.text(214, 332, "`counts`", size=15, anchor="end")
    rows = [["Key", "Count"], ['`"chai"`', "`3`"], ['`"coffee"`', "`2`"], ['`"tea"`', "`1`"]]
    d.grid(230, 278, rows, 130, 36, fill_cells={(1, 0), (1, 1)}, size=14)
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
        d.box(x, 104, 200, 140, None, fill=i == 1)
        for j, line in enumerate((f'"id": {oid}', f'"food": {food}', f'"price": {price}', f'"delivered": {done}')):
            d.text(x + 16, 130 + j * 29, f"`{line}`", size=14, anchor="start")
    d.text(270, 296, '`orders[1]["price"]`', size=20)
    d.hbracket(170, 268, 312, "Index first", size=13)
    d.hbracket(272, 370, 312, "Then key", size=13)
    d.arrow((384, 296), (434, 296))
    d.box(444, 274, 80, 44, "`450`", fill=True, size=17)
    return d


# ------------------------------------------------------------------ Day 7
@diagram("day-07-*", "### Reading a traceback from the bottom up")
def traceback():
    d = D("traceback-parts", 720, 330, "The traceback from shop.py. The File line shows which file and line, line 7. The next line shows the code that failed, total = price * qty. The last line, TypeError and its message, is the part to read first.")
    d.title("Read a traceback from the bottom up")
    d.box(14, 62, 492, 192, None)
    d.box(24, 205, 472, 38, None, fill=True)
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
