"""Extra lesson diagrams, Days 18-29.

Colours (see TONES in diagrams.py): blue = code, names, inputs; green = results;
yellow = the one thing to look at; red = errors, removed; purple = types, structure;
orange = a step or action; gray = neutral containers. At most three per diagram.
"""
from site_builder.diagrams import D, diagram


@diagram("day-18-*", "## 2. Why NumPy: Lists Are Not Built for Numbers")
def list_vs_array():
    d = D("list-vs-array", 720, 320, "prices * 2 on a list repeats the list: 100, 250, 400, 100, 250, 400. The same on a NumPy array multiplies every number: 200, 500, 800.")
    d.title("`*` repeats a list but multiplies an array")
    rows = [("List", [100, 250, 400] * 2, "red", "Repeats the list"),
            ("NumPy\narray", [200, 500, 800], "green", "Doubles every number")]
    for i, (lab, out, tone, note) in enumerate(rows):
        y = 84 + i * 110
        d.text(24, y + 22, lab, anchor="start", size=15)
        for j, v in enumerate((100, 250, 400)):
            d.box(110 + j * 62, y, 62, 44, f"`{v}`", r=0, tone="blue", size=14)
        d.text(326, y + 22, "`* 2`", size=15)
        d.arrow((350, y + 22), (392, y + 22))
        cw = 50 if len(out) == 6 else 62
        for j, v in enumerate(out):
            d.box(400 + j * cw, y, cw, 44, f"`{v}`", r=0, tone=tone, size=14)
        d.text(400 + len(out) * cw / 2, y + 64, note, size=13)
    d.text(360, 296, "No loop in your code: NumPy loops in fast C", size=14)
    return d


@diagram("day-18-*", "## 3. The ndarray and Its Attributes")
def ndarray():
    d = D("ndarray", 720, 320, "A 2-D NumPy array with 3 rows and 4 columns. Its shape is (3, 4), ndim is 2 and size is 12. Every value has the same dtype.")
    d.title("A 2-D array has rows and columns")
    rows = [[12, 7, 3, 9], [5, 14, 8, 2], [6, 1, 11, 4]]
    d.grid(200, 80, [[f"`{v}`" for v in r] for r in rows], 70, 52, tones={(r, c): "blue" for r in range(3) for c in range(4)})
    d.text(340, 64, "4 columns", size=14)
    d.bracket(482, 80, 236, label="3 rows", size=14)
    d.text(80, 92, "`axis 0`", size=13)
    d.arrow((80, 104), (80, 220))
    d.arrow((200, 268), (480, 268))
    d.text(340, 290, "`axis 1`", size=13)
    d.box(580, 120, 126, 96, None, tone="purple")
    d.text(592, 168, "`shape (3, 4)`\n`ndim  2`\n`size  12`", anchor="start", size=14, lh=24)
    return d


@diagram("day-18-*", "### Number ranges: `np.arange()` and `np.linspace()`")
def arange_linspace():
    d = D("arange-linspace", 720, 290, "Two ways to make numbers from 0 to 1. np.arange(0, 1, 0.25) steps by 0.25 and stops before 1, giving 0, 0.25, 0.5 and 0.75. np.linspace(0, 1, 5) makes 5 evenly spaced values and includes 1.")
    d.title("`arange` skips the end, `linspace` keeps it")
    x0, span = 120, 480
    rows = [("`np.arange(0, 1, 0.25)`", "Step `0.25`", 4, "Not\nincluded"),
            ("`np.linspace(0, 1, 5)`", "`5` values", 5, "Included")]
    for i, (code, how, n, end) in enumerate(rows):
        y = 112 + i * 120
        d.text(x0, y - 36, code, anchor="start", size=15)
        d.text(x0 + span, y - 36, how, anchor="end", size=14)
        d.line((x0 - 16, y), (x0 + span, y))
        for k in range(5):
            x = x0 + k * span / 4
            if k < n:
                d.circle(x, y, 10, tone="yellow" if k == 4 else "green")
            else:
                d.circle(x, y, 10, tone="red")
            d.text(x, y + 28, f"`{k * 0.25:g}`", size=14)
        d.text(x0 + span + 22, y, end, anchor="start", size=13)
    return d


@diagram("day-18-*", "## 6. Vectorised Arithmetic")
def vectorised():
    d = D("vectorised", 720, 290, "The celsius array 28.0, 31.5, 33.0, 29.5, 35.0, 36.5 and 30.0 goes through times 9 divided by 5 plus 32 on every element at once, giving the fahrenheit array 82.4, 88.7, 91.4, 85.1, 95.0, 97.7 and 86.0.")
    d.title("One formula, every element")
    cel = ["28.0", "31.5", "33.0", "29.5", "35.0", "36.5", "30.0"]
    fah = ["82.4", "88.7", "91.4", "85.1", "95.0", "97.7", "86.0"]
    x0, cw = 130, 80
    d.text(x0 - 14, 88, "`celsius`", anchor="end")
    d.text(x0 - 14, 244, "`fahrenheit`", anchor="end")
    for i in range(7):
        cx = x0 + i * cw + cw / 2
        d.box(x0 + i * cw, 64, cw, 48, f"`{cel[i]}`", r=0, tone="blue")
        d.arrow((cx, 116), (cx, 142))
        d.arrow((cx, 190), (cx, 216))
        d.box(x0 + i * cw, 220, cw, 48, f"`{fah[i]}`", r=0, tone="green")
    d.box(x0, 146, 7 * cw, 40, "`* 9 / 5 + 32`   on each value, no loop", tone="orange")
    return d


@diagram("day-18-*", "## 8. Indexing 2-D Arrays")
def index_2d():
    d = D("index-2d", 720, 345, "The marks array as a grid of 4 rows and 3 columns. marks[0, 2] is row 0, column 2, the value 92, shown shaded. marks[1] is the whole of row 1: 64, 70 and 58, shown with a dashed outline.")
    d.title("Pick a value with [row, column]")
    marks = [[78, 85, 92], [64, 70, 58], [88, 91, 95], [55, 62, 49]]
    x0, y0, cw, ch = 230, 104, 80, 48
    tones = {(0, 2): "yellow"} | {(1, c): "blue" for c in range(3)}
    d.grid(x0, y0, [[f"`{v}`" for v in r] for r in marks], cw, ch, tones=tones)
    d.box(x0 - 6, y0 + ch - 6, 3 * cw + 12, ch + 12, None, dashed=True)
    d.text(x0 + 1.5 * cw, 64, "column", size=14)
    d.text(x0 - 34, 86, "row", size=14)
    for c in range(3):
        d.text(x0 + c * cw + cw / 2, 86, f"`{c}`", size=14)
    for r in range(4):
        d.text(x0 - 34, y0 + r * ch + ch / 2, f"`{r}`", size=14)
    d.arrow((540, y0 + 24), (x0 + 3 * cw + 6, y0 + 24))
    d.text(552, y0 + 24, "`marks[0, 2]`\nis 92", anchor="start", size=14)
    d.arrow((540, y0 + 72), (x0 + 3 * cw + 12, y0 + 72))
    d.text(552, y0 + 72, "`marks[1]`\nall of row `1`", anchor="start", size=14)
    d.text(x0 + 1.5 * cw, 322, "`marks[row, column]`", size=15)
    return d


@diagram("day-18-*", "## 9. Boolean Masks")
def boolean_mask():
    d = D("boolean-mask", 720, 330, "The amounts array 250, 12000, 899, 45000, 150, 7800 and 23000. The mask amounts > 10000 is True at positions 1, 3 and 6, shown shaded. amounts[is_large] keeps only those values: 12000, 45000 and 23000.")
    d.title("A mask keeps the True positions")
    amounts = [250, 12000, 899, 45000, 150, 7800, 23000]
    x0, cw = 110, 84
    d.text(x0 - 14, 93, "`amounts`", anchor="end")
    d.text(x0 - 14, 173, "`is_large`", anchor="end")
    d.text(x0 - 14, 253, "result", anchor="end", size=14)
    for i, v in enumerate(amounts):
        cx = x0 + i * cw + cw / 2
        big = v > 10000
        d.box(x0 + i * cw, 70, cw, 46, f"`{v}`", r=0)
        d.arrow((cx, 120), (cx, 146))
        d.box(x0 + i * cw, 150, cw, 46, f"`{big}`", r=0, tone="yellow" if big else None)
        if big:
            d.arrow((cx, 200), (cx, 226))
            d.box(x0 + i * cw, 230, cw, 46, f"`{v}`", r=0, tone="green")
    d.text(360, 304, "`is_large = amounts > 10000`   then   `amounts[is_large]`", size=14)
    return d


@diagram("day-19-*", "## 2. Aggregating Along an Axis")
def axis_sum():
    d = D("axis-sum", 720, 350, "sum with axis=0 adds down each column and gives one total per column: 23, 22, 22, 15. sum with axis=1 adds across each row and gives one total per row: 31, 29, 22.")
    d.title("axis=0 goes down, axis=1 goes across")
    rows = [[12, 7, 3, 9], [5, 14, 8, 2], [6, 1, 11, 4]]
    x0, y0, cw, ch = 160, 70, 66, 48
    d.grid(x0, y0, [[f"`{v}`" for v in r] for r in rows], cw, ch)
    cols = [23, 22, 22, 15]
    for c in range(4):
        cx = x0 + c * cw + cw / 2
        d.arrow((cx, y0 + 3 * ch + 6), (cx, y0 + 3 * ch + 40))
        d.box(x0 + c * cw, y0 + 3 * ch + 44, cw, 44, f"`{cols[c]}`", r=0, tone="green")
    d.text(x0 + 2 * cw, 330, "`a.sum(axis=0)`", size=14)
    for r, tot in enumerate((31, 29, 22)):
        cy = y0 + r * ch + ch / 2
        d.arrow((x0 + 4 * cw + 6, cy), (x0 + 4 * cw + 50, cy))
        d.box(x0 + 4 * cw + 54, y0 + r * ch, 66, ch, f"`{tot}`", r=0, tone="green")
    d.text(x0 + 4 * cw + 87, y0 + 3 * ch + 22, "`a.sum(axis=1)`", size=14)
    return d


@diagram("day-19-*", "## 3. Reshaping, Transposing and Flattening")
def reshape():
    d = D("reshape", 720, 370, "np.arange(12) is one row of 12 numbers, 0 to 11. reshape(3, 4) puts the same numbers into 3 rows and 4 columns, filling row by row, so row 1 holds 4, 5, 6 and 7.")
    d.title("`reshape()` keeps the order, changes the shape")
    x0, cw = 60, 50
    d.text(360, 66, "`np.arange(12)`   shape `(12,)`", size=14)
    for i in range(12):
        d.box(x0 + i * cw, 84, cw, 44, f"`{i}`", r=0, size=14, tone="yellow" if 4 <= i <= 7 else None)
    d.arrow((360, 134), (360, 176))
    d.text(374, 155, "`.reshape(3, 4)`", anchor="start", size=14)
    gx, gy, gw, gh = 230, 182, 65, 44
    d.grid(gx, gy, [[f"`{r * 4 + c}`" for c in range(4)] for r in range(3)], gw, gh, tones={(1, c): "yellow" for c in range(4)})
    d.text(gx - 20, gy + 1.5 * gh, "shape `(3, 4)`", anchor="end", size=14)
    for r in range(3):
        d.text(gx + 4 * gw + 16, gy + r * gh + gh / 2, f"row `{r}`", anchor="start", size=13)
    d.text(360, 342, "Elements fill the new shape row by row", size=14)
    return d


@diagram("day-19-*", "## 4. Broadcasting")
def broadcasting():
    d = D("broadcasting", 720, 280, "Broadcasting. Adding a row of three numbers, 10, 20 and 30, to a 3 by 3 array. NumPy reuses the same row for each of the three rows (the dashed cells), without copying it, then adds element by element. The result has shape (3, 3).")
    d.title("Broadcasting reuses the smaller array")
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    d.grid(30, 80, [[f"`{v}`" for v in r] for r in m], 50, 44)
    d.text(205, 146, "+", size=26)
    d.grid(240, 80, [["`10`", "`20`", "`30`"]], 50, 44, tones={(0, c): "blue" for c in range(3)})
    for r in (1, 2):
        for c in range(3):
            d.box(240 + c * 50, 80 + r * 44, 50, 44, None, dashed=True)
            d.text(240 + c * 50 + 25, 80 + r * 44 + 22, f"`{(c + 1) * 10}`", size=12)
    d.text(425, 146, "=", size=26)
    res = [[11, 22, 33], [14, 25, 36], [17, 28, 39]]
    d.grid(460, 80, [[f"`{v}`" for v in r] for r in res], 56, 44, tones={(r, c): "green" for r in range(3) for c in range(3)})
    d.text(315, 236, "Dashed: reused, not copied", size=13)
    d.text(544, 236, "Shape (3, 3)", size=13)
    return d


@diagram("day-19-*", "## 5. Joining Arrays")
def join_arrays():
    d = D("join-arrays", 720, 340, "week1 holds 120, 135 and 150, and week2 holds 160, 140 and 155. np.concatenate joins them into one row of six. np.vstack makes each one a row, shape (2, 3). np.column_stack makes each one a column, shape (3, 2).")
    d.title("Three ways to join two arrays")
    w1, w2 = [120, 135, 150], [160, 140, 155]
    for name, vals, tone, x in (("`week1`", w1, "blue", 170), ("`week2`", w2, "yellow", 480)):
        d.text(x - 12, 86, name, anchor="end", size=15)
        for j, v in enumerate(vals):
            d.box(x + j * 56, 66, 56, 40, f"`{v}`", r=0, tone=tone, size=14)
    y = 176
    d.text(152, 150, "`np.concatenate`", size=14)
    for j, v in enumerate(w1 + w2):
        d.box(20 + j * 44, y, 44, 40, f"`{v}`", r=0, tone="blue" if j < 3 else "yellow", size=13)
    d.text(152, y + 60, "shape `(6,)`", size=13)
    d.text(392, 150, "`np.vstack`", size=14)
    for r, (vals, tone) in enumerate(((w1, "blue"), (w2, "yellow"))):
        for j, v in enumerate(vals):
            d.box(320 + j * 48, y + r * 40, 48, 40, f"`{v}`", r=0, tone=tone, size=13)
    d.text(392, y + 100, "shape `(2, 3)`", size=13)
    d.text(590, 150, "`np.column_stack`", size=14)
    for c, (vals, tone) in enumerate(((w1, "blue"), (w2, "yellow"))):
        for r, v in enumerate(vals):
            d.box(534 + c * 56, y + r * 40, 56, 40, f"`{v}`", r=0, tone=tone, size=13)
    d.text(590, y + 140, "shape `(3, 2)`", size=13)
    return d


@diagram("day-19-*", "### Seeds and reproducibility")
def rng_seed():
    d = D("rng-seed", 720, 300, "Two generators made with the same seed, 7. rng_a and rng_b both produce the same five numbers: 94, 62, 68, 89 and 57.")
    d.title("Same seed, same numbers")
    d.circle(80, 163, 46, "Seed\n`7`", tone="yellow")
    nums = [94, 62, 68, 89, 57]
    for i, name in enumerate(("`rng_a`", "`rng_b`")):
        y = 80 + i * 110
        cy = y + 28
        d.arrow((120, 140 if i == 0 else 186), (196, cy))
        d.box(200, y, 130, 56, name, tone="orange")
        d.arrow((332, cy), (372, cy))
        for j, v in enumerate(nums):
            d.box(376 + j * 64, y + 6, 64, 44, f"`{v}`", r=0, tone="green", size=14)
    d.text(360, 272, "No seed: different numbers on every run", size=14)
    return d


@diagram("day-19-*", "## 7. Matrix Multiplication with `@`")
def dot_product():
    d = D("dot-product", 720, 340, "The dot product of quantities 2, 1 and 3 with prices 60.0, 150.0 and 56.0. Each pair is multiplied, giving 120, 150 and 168, and the products are added to give 438.0, which is quantities @ prices.")
    d.title("The dot product: multiply pairs, then add")
    rows = [("rice", 2, "60.0", "120.0"), ("oil", 1, "150.0", "150.0"), ("milk", 3, "56.0", "168.0")]
    d.text(210, 70, "`quantities`", size=14)
    d.text(380, 70, "`prices`", size=14)
    d.text(540, 70, "product", size=14)
    for i, (item, q, p, prod) in enumerate(rows):
        y = 90 + i * 56
        d.text(100, y + 23, item, size=14)
        d.box(170, y, 80, 46, f"`{q}`", r=0, tone="blue")
        d.text(295, y + 23, "×", size=20)
        d.box(330, y, 100, 46, f"`{p}`", r=0, tone="blue")
        d.text(460, y + 23, "=", size=20)
        d.box(490, y, 100, 46, f"`{prod}`", r=0)
    d.bracket(598, 90, 248)
    d.arrow((610, 169), (634, 169))
    d.box(638, 145, 72, 48, "`438.0`", tone="green")
    d.text(360, 284, "`2*60 + 1*150 + 3*56 = 438`", size=15)
    d.text(360, 314, "`quantities @ prices`  gives  `438.0`", size=15)
    return d


@diagram("day-20-*", "## 3. The Series")
def series():
    d = D("series", 720, 345, "The parts of a Series. The shaded index column holds 0 to 4, made by pandas because no index was given. The values column holds 120, 135, 98, 160 and 210. The data type is int64.")
    d.title("A Series: an index plus values")
    vals = [120, 135, 98, 160, 210]
    x0, y0, ch = 240, 90, 40
    for i, v in enumerate(vals):
        d.box(x0, y0 + i * ch, 70, ch, f"`{i}`", r=0, tone="gray")
        d.box(x0 + 70, y0 + i * ch, 120, ch, f"`{v}`", r=0, tone="blue")
    d.hbracket(x0, x0 + 70, y0 - 6, "index", down=False, size=14)
    d.hbracket(x0 + 70, x0 + 190, y0 - 6, "values", down=False, size=14)
    d.box(x0 + 60, y0 + 5 * ch + 14, 140, 32, "`dtype: int64`", r=16, tone="purple", size=14)
    d.text(470, 150, "No index given,\nso pandas creates\na RangeIndex 0, 1, 2 ...", anchor="start", size=14)
    d.text(470, 232, "Each value has\nan index label", anchor="start", size=14)
    return d


@diagram("day-20-*", "## 4. The DataFrame")
def dataframe():
    d = D("dataframe", 720, 368, "The parts of a DataFrame. Column names run along the top, the index runs down the left side, each row is one record, and each single column is a Series.")
    d.title("The parts of a DataFrame")
    head = ["", "`city`", "`orders`", "`rating`"]
    body = [["`0`", "`Pune`", "`120`", "`4.3`"], ["`1`", "`Delhi`", "`95`", "`4.1`"], ["`2`", "`Goa`", "`40`", "`4.6`"], ["`3`", "`Mumbai`", "`150`", "`3.9`"]]
    x0, y0, cw, ch = 140, 100, 100, 42
    tones = {(0, c): "purple" for c in range(1, 4)} | {(r, 0): "gray" for r in range(1, 5)} | {(r, 2): "yellow" for r in range(1, 5)}
    d.grid(x0, y0, [head] + body, cw, ch, tones=tones)
    d.hbracket(x0 + cw, x0 + 4 * cw, y0 - 4, "Columns", down=False, size=14)
    d.bracket(x0 - 4, y0 + ch, y0 + 5 * ch, side="left", label="Index", size=14)
    d.hbracket(x0 + 2 * cw, x0 + 3 * cw, y0 + 5 * ch + 4, "One column = a Series", size=14)
    d.arrow((x0 + 4 * cw + 64, y0 + 2.5 * ch), (x0 + 4 * cw + 8, y0 + 2.5 * ch))
    d.text(x0 + 4 * cw + 72, y0 + 2.5 * ch, "A row", anchor="start", size=14)
    return d


@diagram("day-20-*", "## 7. Selecting Columns")
def select_columns():
    d = D("select-columns", 720, 345, "orders[\"order_value\"], with one name, returns a Series: one column of 340, 547 and 273. orders[[\"order_id\", \"cuisine\", \"order_value\"]], with a list of names, returns a DataFrame with those three columns.")
    d.title("One name: a Series. A list: a DataFrame.")
    rows = [("100001", "Chinese", "340"), ("100002", "North Indian", "547"), ("100003", "Desserts", "273")]
    y0, ch = 126, 38
    d.text(135, 76, '`orders["order_value"]`', size=14)
    d.arrow((135, 90), (135, 120))
    d.box(75, y0, 120, ch, "`order_value`", r=0, size=13)
    for r, row in enumerate(rows):
        d.box(75, y0 + (r + 1) * ch, 120, ch, f"`{row[2]}`", r=0, tone="green", size=14)
    d.box(80, 292, 110, 32, "Series", r=16, tone="purple", size=14)
    d.text(500, 76, '`orders[["order_id", "cuisine", "order_value"]]`', size=14)
    d.arrow((500, 90), (500, 120))
    cols = [(325, 100, "order_id"), (425, 130, "cuisine"), (555, 120, "order_value")]
    for c, (x, w, head) in enumerate(cols):
        d.box(x, y0, w, ch, f"`{head}`", r=0, size=13)
        for r, row in enumerate(rows):
            d.box(x, y0 + (r + 1) * ch, w, ch, f"`{row[c]}`", r=0, tone="green", size=14)
    d.box(435, 292, 130, 32, "DataFrame", r=16, tone="purple", size=14)
    return d


@diagram("day-20-*", "## 8. Selecting Rows: `loc` and `iloc`")
def loc_iloc():
    d = D("loc-iloc", 720, 360, "orders_by_id has the order IDs 100001, 100002 and 100003 as its index labels, at positions 0, 1 and 2. iloc[1] picks position 1 and loc[100002] picks the label 100002. Here both give the same shaded row: North Indian, 547.")
    d.title("iloc counts positions, loc reads labels")
    cols = [(175, 110, "`order_id`"), (285, 130, "`cuisine`"), (415, 110, "`order_value`")]
    rows = [("100001", "Chinese", "340"), ("100002", "North Indian", "547"), ("100003", "Desserts", "273")]
    y0, ch = 110, 44
    for x, w, head in cols:
        d.box(x, y0, w, ch, head, r=0, size=14, tone="purple")
    for r, vals in enumerate(rows):
        y = y0 + (r + 1) * ch
        for (x, w, _), v in zip(cols, vals):
            d.box(x, y, w, ch, f"`{v}`", r=0, size=14, tone="yellow" if r == 1 else None)
        d.text(135, y + ch / 2, f"`{r}`", size=14)
    d.text(135, 90, "position", size=13)
    d.text(230, 90, "label", size=13)
    yr = y0 + 2 * ch + ch / 2
    d.text(100, yr, "`.iloc[1]`", anchor="end", size=15)
    d.arrow((106, yr), (121, yr))
    d.arrow((582, yr), (530, yr))
    d.text(590, yr, "`.loc[100002]`", anchor="start", size=14)
    d.text(360, 310, "`iloc`: by position, from 0      `loc`: by index label", size=14)
    d.text(360, 336, "Here both pick the same row", size=14)
    return d


@diagram("day-21-*", "## 1. The Data Cleaning Workflow")
def cleaning_flow():
    d = D("cleaning-flow", 720, 310, "The six data cleaning steps in order: inspect with info, missing values with isna, duplicates with duplicated, text with the str methods, types with astype, and validate and save with to_csv. Never edit the raw file.")
    d.title("Clean data in six steps")
    steps = ["Inspect\n`info()`", "Missing values\n`isna()`", "Duplicates\n`duplicated()`", "Text\n`.str` methods", "Types\n`astype()`", "Validate, save\n`to_csv()`"]
    for i, s in enumerate(steps):
        row, col = divmod(i, 3)
        col = col if row == 0 else 2 - col
        x, y = 30 + col * 235, 66 + row * 110
        d.box(x, y, 190, 72, s, size=14, tone="green" if i == 5 else "orange")
        d.text(x + 12, y + 14, f"`{i + 1}`", anchor="start", size=12)
    for c in range(2):
        d.arrow((30 + c * 235 + 192, 102), (30 + (c + 1) * 235 - 2, 102))
        d.arrow((30 + (2 - c) * 235 - 2, 212), (30 + (1 - c) * 235 + 192, 212))
    d.arrow((595, 140), (595, 174))
    d.text(360, 284, "Never edit the raw file: clean in code, save a new file", size=14)
    return d


@diagram("day-21-*", "## 3. Handling Missing Values")
def fill_or_drop():
    d = D("fill-or-drop", 720, 325, "Three rows of delivery_minutes: 36.0, a missing value and 56.0. Keeping leaves the NaN in place. fillna(34.0) puts the median, 34.0, in the gap. dropna() removes the row with the gap.")
    d.title("Three ways to handle a missing value")
    src = ["36.0", "NaN", "56.0"]
    d.box(180, 84, 530, 220, None, dashed=True)
    d.text(75, 114, "`delivery_minutes`", size=14)
    for i, v in enumerate(src):
        d.box(30, 138 + i * 44, 90, 44, f"`{v}`", r=0, size=14, tone="red" if v == "NaN" else None)
    d.arrow((124, 204), (176, 204))
    outs = [("Keep `NaN`", ["36.0", "NaN", "56.0"], "Gap has meaning"),
            ("`fillna(34.0)`", ["36.0", "34.0", "56.0"], "Median fills it"),
            ("`dropna()`", ["36.0", "56.0"], "Row removed")]
    for k, (head, vals, note) in enumerate(outs):
        cx = 270 + k * 175
        d.box(cx - 75, 96, 150, 30, head, r=15, tone="orange", size=14)
        for i, v in enumerate(vals):
            tone = "red" if v == "NaN" else "green" if v == "34.0" else None
            d.box(cx - 45, 138 + i * 44, 90, 44, f"`{v}`", r=0, size=14, tone=tone)
        d.text(cx, 284, note, size=13)
    return d


@diagram("day-21-*", "## 5. Cleaning Text with the `.str` Accessor")
def str_chain():
    d = D("str-chain", 720, 345, "Four messy city values pass through three steps. str.strip() removes the space in \" Pune\". str.title() turns PUNE and pune into Pune. replace() changes Bangalore to Bengaluru. The result is two clean names.")
    d.title("Clean text one step at a time")
    cols = [("Raw", None, [" Pune", "PUNE", "pune", "Bangalore"], set()),
            ("`.str.strip()`", "orange", ["Pune", "PUNE", "pune", "Bangalore"], {0}),
            ("`.str.title()`", "orange", ["Pune", "Pune", "Pune", "Bangalore"], {1, 2}),
            ("`.replace()`", "orange", ["Pune", "Pune", "Pune", "Bengaluru"], {3})]
    for c, (head, tone, vals, changed) in enumerate(cols):
        x = 20 + c * 180
        d.box(x, 70, 140, 36, head, r=18, tone=tone, size=14)
        for r, v in enumerate(vals):
            d.box(x, 120 + r * 44, 140, 44, f'`"{v}"`', r=0, size=14, tone="yellow" if r in changed else None)
        if c:
            d.arrow((x - 36, 208), (x - 4, 208))
    d.text(360, 318, "Highlighted: the values each step changed", size=13)
    return d


@diagram("day-21-*", "## 8. Group-By Aggregation with `groupby()`")
def groupby():
    d = D("groupby", 720, 360, "groupby works in three steps. Split the rows into groups by city. Apply a function, here the mean, to each group. Combine the results into one small table: Delhi 4.0, Goa 4.6, Pune 4.4.")
    d.title("Split, apply, combine")
    rows = [("Pune", "4.3"), ("Goa", "4.6"), ("Delhi", "4.1"), ("Pune", "4.5"), ("Delhi", "3.9")]
    d.grid(20, 80, [["`city`", "`rating`"]] + [[f"`{a}`", f"`{b}`"] for a, b in rows], 80, 38)
    groups = [("Delhi", ["4.1", "3.9"]), ("Goa", ["4.6"]), ("Pune", ["4.3", "4.5"])]
    y = 70
    for g, vals in groups:
        h = 30 * len(vals)
        d.arrow((185, 180), (262, y + h / 2))
        d.grid(265, y, [[f"`{g}`", f"`{v}`"] for v in vals], 75, 30, tones={(r, c): "blue" for r in range(len(vals)) for c in range(2)})
        d.arrow((418, y + h / 2), (478, y + h / 2))
        d.text(448, y + h / 2 - 12, "`mean`", size=12)
        y += h + 34
    d.grid(560, 115, [["`Delhi`", "`4.0`"], ["`Goa`", "`4.6`"], ["`Pune`", "`4.4`"]], 75, 40, tones={(r, 1): "green" for r in range(3)})
    d.line((482, 100), (520, 100), (520, 258), (482, 258))
    d.line((482, 179), (520, 179))
    d.arrow((520, 175), (556, 175))
    for x, s in ((100, "Split"), (340, "Apply"), (635, "Combine")):
        d.text(x, 335, s, size=15)
    return d


@diagram("day-21-*", "## 9. Combining Tables with `merge()`")
def merge():
    d = D("merge", 720, 300, "merge joins two tables on a shared key column. Orders has order_id and cust_id. Customers has cust_id and name. Matching rows on cust_id gives one table with order_id, cust_id and name.")
    d.title("merge() matches rows on a key")
    d.text(105, 66, "orders", size=14)
    d.grid(25, 80, [["`order_id`", "`cust_id`"], ["`101`", "`C1`"], ["`102`", "`C2`"], ["`103`", "`C1`"]], 80, 36, tones={(r, 1): "yellow" for r in range(4)})
    d.text(310, 66, "customers", size=14)
    d.grid(230, 80, [["`cust_id`", "`name`"], ["`C1`", "`Asha`"], ["`C2`", "`Ravi`"]], 80, 36, tones={(r, 0): "yellow" for r in range(3)})
    d.arrow((400, 150), (445, 150))
    d.grid(450, 80, [["`order_id`", "`cust_id`", "`name`"], ["`101`", "`C1`", "`Asha`"], ["`102`", "`C2`", "`Ravi`"], ["`103`", "`C1`", "`Asha`"]], 85, 36,
           tones={(r, 1): "yellow" for r in range(4)} | {(r, 2): "green" for r in range(1, 4)})
    d.text(360, 256, "`pd.merge(orders, customers, on=\"cust_id\")`", size=14)
    return d


@diagram("day-21-*", "## 11. Pivot Tables")
def pivot_table():
    d = D("pivot-table", 720, 330, "A small example of pivot_table. A long table of orders with city and payment_method becomes a grid with one row per city and one column per payment method. Each cell counts the orders, so Pune paid by UPI twice.")
    d.title("pivot_table turns long rows into a grid")
    long_rows = [("Pune", "UPI"), ("Delhi", "Card"), ("Pune", "UPI"), ("Delhi", "UPI"), ("Pune", "Cash"), ("Delhi", "UPI")]
    hot = {(1, 0), (1, 1), (3, 0), (3, 1)}
    d.grid(20, 70, [["`city`", "`payment_method`"]] + [[f"`{a}`", f"`{b}`"] for a, b in long_rows], 120, 32, size=14, tones={k: "yellow" for k in hot})
    d.arrow((272, 182), (356, 182))
    d.text(314, 164, "`pivot_table`", size=14)
    grid = [["", "`Card`", "`Cash`", "`UPI`"], ["`Delhi`", "`1`", "`0`", "`2`"], ["`Pune`", "`0`", "`1`", "`2`"]]
    heads = {(0, c): "gray" for c in range(1, 4)} | {(r, 0): "gray" for r in range(1, 3)}
    d.grid(370, 124, grid, 80, 44, size=14, tones=heads | {(2, 3): "yellow"})
    d.text(570, 104, "`columns=\"payment_method\"`", size=13)
    d.text(530, 278, "`index=\"city\"`, each cell is a count", size=13)
    return d


@diagram("day-22-*", "## 2. The Figure and the Axes")
def figure_axes():
    d = D("figure-axes", 720, 400, "A Matplotlib figure is the whole canvas. The axes inside it is the chart area, with a title, x axis label, y axis label, tick marks and a legend.")
    d.title("Figure and axes")
    d.box(120, 60, 480, 310, None, tone="gray")
    d.text(135, 80, "Figure", anchor="start", size=15)
    d.box(185, 110, 380, 210, None)
    d.text(375, 128, "Title", size=14)
    d.path("M200 300 L245 268 L290 280 L335 225 L380 238 L425 190 L470 205 L515 160 L550 150")
    for x in range(220, 560, 60):
        d.line((x, 320), (x, 328))
    d.text(375, 348, "x label", size=13)
    d.text(153, 215, "y\nlabel", size=13)
    d.box(470, 236, 80, 40, None, tone="blue")
    d.text(510, 256, "legend", size=12)
    d.arrow((640, 150), (568, 150))
    d.text(645, 150, "Axes", anchor="start", size=14)
    d.arrow((640, 330), (602, 330))
    d.text(645, 330, "Ticks", anchor="start", size=13)
    return d


@diagram("day-24-*", "## 2. The EDA Workflow")
def eda_flow():
    d = D("eda-flow", 720, 290, "The eight EDA steps: write the questions, first look, quality checks, clean and log, univariate analysis, bivariate analysis, segments, and write the findings.")
    d.title("The EDA workflow")
    steps = ["Write the\nquestions", "First\nlook", "Quality\nchecks", "Clean and\nlog it", "One column\nat a time", "Two columns\ntogether", "Segments", "Write the\nfindings"]
    for i, s in enumerate(steps):
        row, col = divmod(i, 4)
        col = col if row == 0 else 3 - col
        x, y = 20 + col * 175, 70 + row * 110
        d.box(x, y, 150, 70, s, size=13, tone="green" if i == 7 else "orange")
        d.text(x + 10, y + 12, f"`{i + 1}`", anchor="start", size=12)
    for c in range(3):
        d.arrow((20 + c * 175 + 152, 105), (20 + (c + 1) * 175 - 2, 105))
        d.arrow((20 + (3 - c) * 175 - 2, 215), (20 + (2 - c) * 175 + 152, 215))
    d.arrow((620, 142), (620, 178))
    return d


@diagram("day-25-*", "## 1. What Machine Learning Is")
def ml_vs_rules():
    d = D("ml-vs-rules", 720, 290, "Traditional programming: hand-written rules and input data go into a program, which produces answers. Machine learning: input data and the known answers go into training, which produces the rules in the form of a model.")
    d.title("Hand-written rules versus learned rules")
    d.text(20, 90, "Traditional", anchor="start", size=14)
    d.box(150, 70, 130, 44, "Rules", tone="blue")
    d.box(150, 122, 130, 44, "Data", tone="blue")
    d.box(340, 90, 140, 56, "`program`", tone="orange")
    d.box(540, 90, 150, 56, "Answers", tone="green")
    d.line((282, 92), (310, 92), (310, 144), (282, 144))
    d.arrow((310, 118), (337, 118))
    d.arrow((482, 118), (537, 118))
    d.text(20, 220, "Machine\nlearning", anchor="start", size=14)
    d.box(150, 182, 130, 44, "Data", tone="blue")
    d.box(150, 234, 130, 44, "Answers", tone="blue")
    d.box(340, 202, 140, 56, "Training", tone="orange")
    d.hexagon(615, 230, 52, "Model", tone="green")
    d.line((282, 204), (310, 204), (310, 256), (282, 256))
    d.arrow((310, 230), (337, 230))
    d.arrow((482, 230), (560, 230))
    return d


@diagram("day-25-*", "## 3. Features, Target and Samples")
def features_target():
    d = D("features-target", 720, 320, "The first three rows of the house table. The five feature columns, area_sqft, bedrooms, bathrooms, age_years and parking, form X. The shaded price_lakh column is the target y. Each row, one flat, is one sample.")
    d.title("Features in, target out")
    head = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking", "price_lakh"]
    body = [[1230, 3, 3, 4, 0, "117.0"], [1720, 3, 3, 13, 1, "241.0"], [1140, 2, 2, 9, 2, "67.0"]]
    x0, y0, cw, ch = 110, 100, 98, 42
    tones = {(0, c): "blue" for c in range(5)} | {(r, 5): "green" for r in range(4)}
    d.grid(x0, y0, [[f"`{h}`" for h in head]] + [[f"`{v}`" for v in r] for r in body], cw, ch, size=14, tones=tones)
    d.hbracket(x0, x0 + 5 * cw, y0 - 4, "Features `X`", down=False, size=14)
    d.hbracket(x0 + 5 * cw, x0 + 6 * cw, y0 - 4, "Target `y`", down=False, size=14)
    d.bracket(x0 - 6, y0 + ch, y0 + 2 * ch, side="left", label="One\nsample", size=13)
    d.text(360, 292, "`X = houses[feature_columns]`   `y = houses[\"price_lakh\"]`", size=14)
    return d


@diagram("day-25-*", "## 4. Training Set and Test Set")
def train_test():
    d = D("train-test", 720, 285, "train_test_split divides the rows: 80 percent for training, which the model learns from with fit, and 20 percent for testing, which it never sees until you score it.")
    d.title("Hold back data the model never sees")
    for i in range(10):
        d.box(60 + i * 60, 105, 60, 60, None, r=0, tone="yellow" if i >= 8 else "blue")
    d.hbracket(60, 540, 89, "Train 80%", down=False, size=14)
    d.hbracket(540, 660, 89, "Test 20%", down=False, size=14)
    d.arrow((300, 167), (300, 207))
    d.box(220, 211, 160, 44, "`model.fit()`", tone="orange")
    d.arrow((600, 167), (600, 207))
    d.box(510, 211, 180, 44, "`model.score()`", tone="orange")
    d.text(200, 233, "Learn", anchor="end", size=13)
    d.text(495, 233, "Check", anchor="end", size=13)
    return d


@diagram("day-25-*", "## 8. Classification with Logistic Regression")
def predict_proba():
    d = D("predict-proba", 720, 310, "A new flower with measurements 5.0, 3.4, 1.5 and 0.2 goes into predict_proba. It gives one probability per class: setosa 0.972, versicolor 0.028 and virginica 0.000. The model predicts the class with the highest probability, setosa.")
    d.title("Predict the class with the highest probability")
    d.box(20, 120, 150, 70, "New flower\n`5.0 3.4 1.5 0.2`", size=13, tone="blue")
    d.arrow((172, 155), (200, 155))
    d.box(204, 125, 150, 60, "`predict_proba()`", size=14, tone="orange")
    d.arrow((356, 155), (396, 155))
    probs = [("setosa", 0.972), ("versicolor", 0.028), ("virginica", 0.000)]
    for i, (name, p) in enumerate(probs):
        cy = 110 + i * 45
        d.text(406, cy, name, anchor="start", size=14)
        w = max(p * 130, 2)
        d.box(512, cy - 14, w, 28, None, r=0, tone="green" if i == 0 else None)
        d.text(512 + w + 10, cy, f"`{p:.3f}`", anchor="start", size=14)
    d.text(360, 248, "The three probabilities add up to `1`", size=14)
    d.text(360, 280, "Highest wins: `predict()` gives `setosa`", size=15)
    return d


@diagram("day-26-*", "## 1. Regression Metrics")
def mae_errors():
    d = D("mae-errors", 720, 340, "Four flats on a price scale. Each has an actual price and a predicted price, and the gap between them is the error: 5, 10, 5 and 40 lakh. MAE is the average gap: (5 + 10 + 5 + 40) / 4 = 15.")
    d.title("MAE: the average size of the errors")
    flats = [("A", 50, 55), ("B", 80, 70), ("C", 120, 125), ("D", 200, 160)]

    def x(v):
        return 110 + v * 2.3

    d.circle(150, 74, 6, tone="blue")
    d.text(164, 74, "Actual", anchor="start", size=13)
    d.diamond(270, 74, 16, 16, tone="green")
    d.text(284, 74, "Predicted", anchor="start", size=13)
    d.text(670, 74, "Error", size=13)
    for i, (name, a, p) in enumerate(flats):
        y = 110 + i * 42
        d.text(30, y, f"Flat {name}", anchor="start", size=14)
        lo, hi = sorted((x(a), x(p)))
        d.box(lo, y - 5, hi - lo, 10, None, r=0, tone="red")
        d.circle(x(a), y, 6, tone="blue")
        d.diamond(x(p), y, 16, 16, tone="green")
        d.text(670, y, f"`{abs(a - p)}`", size=14)
    d.line((110, 266), (x(220), 266))
    for v in (0, 100, 200):
        d.line((x(v), 262), (x(v), 270))
        d.text(x(v), 286, f"`{v}`", size=13)
    d.text(x(220) + 12, 266, "lakh", anchor="start", size=13)
    d.text(360, 318, "MAE = `(5 + 10 + 5 + 40) / 4 = 15`", size=15)
    return d


@diagram("day-26-*", "### The confusion matrix")
def confusion():
    d = D("confusion-matrix", 720, 350, "The confusion matrix for 10 patients. Rows are the actual class and columns the predicted class. True negatives 5 and true positives 2 are on the shaded diagonal of correct answers. There is 1 false positive and 2 false negatives, so recall is 2 out of 4, which is 0.5.")
    d.title("The confusion matrix")
    x0, y0, cw, ch = 260, 120, 140, 70
    cells = [["TN\n`5`", "FP\n`1`"], ["FN\n`2`", "TP\n`2`"]]
    d.grid(x0, y0, cells, cw, ch, size=15, tones={(0, 0): "green", (1, 1): "green", (0, 1): "red", (1, 0): "red"})
    d.text(x0 + cw / 2, 88, "Predicted `0`\nhealthy", size=13)
    d.text(x0 + 1.5 * cw, 88, "Predicted `1`\ndisease", size=13)
    d.text(x0 - 14, y0 + ch / 2, "Actual `0`\nhealthy", anchor="end", size=13)
    d.text(x0 - 14, y0 + 1.5 * ch, "Actual `1`\ndisease", anchor="end", size=13)
    d.text(x0 + 2 * cw + 18, y0 + ch, "Diagonal:\ncorrect", anchor="start", size=13)
    d.text(360, 290, "Recall = `TP / (TP + FN)` = `2 / 4` = `0.5`", size=14)
    d.text(360, 320, "Precision = `TP / (TP + FP)` = `2 / 3` = `0.667`", size=14)
    return d


@diagram("day-26-*", "## 3. Overfitting and Underfitting")
def fit_curves():
    d = D("fit-curves", 720, 280, "Three models on the same points. Underfitting: a straight line misses the curve. A good fit follows the trend. Overfitting: a wiggly line passes through every point, including the noise.")
    pts = [(20, 150), (45, 118), (70, 104), (95, 88), (120, 92), (145, 76), (170, 82)]
    labels = [("Underfit", "red"), ("Good fit", "green"), ("Overfit", "red")]
    for i, (lab, tone) in enumerate(labels):
        ox = 30 + i * 235
        d.line((ox, 50), (ox, 220), (ox + 200, 220))
        if i == 0:
            d.line((ox + 10, 175), (ox + 190, 120))
        elif i == 1:
            d.path(f"M{ox + 12} {196} C{ox + 60} {140} {ox + 110} {128} {ox + 188} {116}")
        else:
            d.path(f"M{ox + 14} {194} C{ox + 30} {150} {ox + 40} {150} {ox + 45} {158} S{ox + 60} {140} {ox + 70} {144} S{ox + 85} {125} {ox + 95} {128} S{ox + 110} {140} {ox + 120} {132} S{ox + 135} {110} {ox + 145} {116} S{ox + 160} {130} {ox + 172} {122} L{ox + 190} {108}")
        for x, y in pts:
            d.circle(ox + x, y + 40, 4.5, tone="blue")
        d.box(ox + 45, 236, 110, 30, lab, r=15, tone=tone, size=14)
    return d


@diagram("day-26-*", "## 4. Feature Scaling")
def scaling():
    d = D("feature-scaling", 720, 320, "Before scaling, mean area runs from 143.5 to 2,501, a long bar, while mean smoothness runs from 0.053 to 0.163, too small to see. After StandardScaler, both columns are centred on 0 with a similar spread: mean 0 and standard deviation 1.")
    d.title("`StandardScaler` puts features on one scale")
    d.text(200, 70, "Before", size=15)
    d.text(555, 70, "After `StandardScaler`", size=15)
    d.line((375, 60), (375, 290), dashed=True)
    # before: same axis, 0 to 2501 over 280 px
    d.text(40, 104, "`mean area`", anchor="start", size=14)
    d.box(76, 120, 264, 26, None, r=0, tone="blue")
    d.text(208, 164, "`143.5` to `2,501`", size=14)
    d.text(40, 196, "`mean smoothness`", anchor="start", size=14)
    d.box(60, 212, 3, 26, None, r=0, tone="blue")
    d.text(76, 225, "Too small to see", anchor="start", size=13)
    d.text(40, 256, "`0.053` to `0.163`", anchor="start", size=14)
    # after: centred on 0, about 28 px per standard deviation
    d.text(700, 104, "`mean area`", anchor="end", size=14)
    d.box(481, 120, 188, 26, None, r=0, tone="green")
    d.text(700, 196, "`mean smoothness`", anchor="end", size=14)
    d.box(435, 212, 221, 26, None, r=0, tone="green")
    d.line((522, 100), (522, 262), dashed=True)
    d.text(522, 276, "`0`", size=14)
    d.text(200, 300, "Ranges differ by over `10,000` times", size=13)
    d.text(555, 300, "Both: mean `0`, std `1`", size=13)
    return d


@diagram("day-26-*", "## 5. Pipelines")
def ml_pipeline():
    d = D("ml-pipeline", 720, 340, "The pipeline cancer_model holds StandardScaler followed by LogisticRegression. During fit, the scaler runs fit_transform on X_train and the classifier is fitted on the scaled result with y_train. During predict, the scaler runs transform on X_test with the stored training mean and standard deviation, and the classifier predicts from the scaled data.")
    d.title("What `cancer_model` runs on `fit` and `predict`")
    d.box(186, 62, 378, 236, None, dashed=True)
    d.text(285, 84, "`StandardScaler`", size=14)
    d.text(470, 84, "`LogisticRegression`", size=14)
    rows = [
        (106, "`fit(Xc_train,`\n`yc_train)`", "`fit_transform`\nlearns mean, std", "`fit`\nlearns weights", "Fitted\npipeline"),
        (214, "`predict(Xc_test)`", "`transform`\nstored mean, std", "`predict`\nfrom scaled data", "`yc_pred`"),
    ]
    for y, call, scale, model, out in rows:
        cy = y + 35
        d.box(16, y, 150, 70, call, tone="blue", size=13)
        d.box(202, y, 166, 70, scale, tone="orange", size=13)
        d.box(388, y, 164, 70, model, tone="orange", size=13)
        d.box(592, y, 112, 70, out, tone="green", size=13)
        d.arrow((168, cy), (199, cy))
        d.arrow((370, cy), (385, cy))
        d.arrow((554, cy), (589, cy))
    d.text(375, 318, "`Pipeline`: every step is fitted on training data only", size=13)
    return d


@diagram("day-26-*", "## 6. One-Hot Encoding")
def one_hot():
    d = D("one-hot", 720, 320, "One-hot encoding. The city column Pune, Mumbai, Chennai, Pune becomes three 0 or 1 columns: city_Chennai, city_Mumbai and city_Pune. Each row has a single 1, shaded, in the column of its own city.")
    d.title("One-hot: one `0`/`1` column per category")
    cities = ["Pune", "Mumbai", "Chennai", "Pune"]
    names = ["Chennai", "Mumbai", "Pune"]
    d.grid(30, 76, [["`city`"]] + [[f"`{c}`"] for c in cities], 110, 40, size=14, tones={(r, 0): "blue" for r in range(1, 5)})
    d.arrow((160, 176), (270, 176))
    d.text(215, 158, "`OneHotEncoder`", size=14)
    rows = [[f"`city_{n}`" for n in names]] + [[f"`{int(c == n)}`" for n in names] for c in cities]
    ones = {(r + 1, names.index(c)): "yellow" for r, c in enumerate(cities)}
    d.grid(290, 76, rows, 130, 40, size=14, tones=ones)
    d.text(360, 296, "Columns sorted A to Z. Each row has a single `1`.", size=14)
    return d


@diagram("day-26-*", "## 7. ColumnTransformer: Different Steps for Different Columns")
def column_transformer():
    d = D("column-transformer", 720, 345, "ColumnTransformer sends the 5 number columns through StandardScaler and the 3 text columns through OneHotEncoder. The results, 5 scaled columns and 11 one-hot columns, are joined side by side into 16 model inputs.")
    d.title("Each group of columns gets its own step")
    d.box(186, 78, 370, 214, None, dashed=True)
    d.text(371, 62, "`ColumnTransformer`", size=14)
    d.box(20, 143, 120, 80, "Raw `X`\n`8` columns", tone="blue", size=14)
    rows = [(96, "`5` numbers\n`StandardScaler`", "`5` scaled"), (206, "`3` text\n`OneHotEncoder`", "`11` one-hot")]
    for y, step, out in rows:
        cy = y + 32
        d.box(200, y, 180, 64, step, tone="orange", size=14)
        d.arrow((382, cy), (420, cy))
        d.box(424, y, 120, 64, out, size=14)
    d.arrow((142, 170), (196, 128))
    d.arrow((142, 196), (196, 238))
    d.arrow((546, 128), (586, 170))
    d.arrow((546, 238), (586, 196))
    d.box(590, 143, 110, 80, "`16`\ninputs", tone="green")
    d.text(360, 318, "Then the results are joined side by side", size=14)
    return d


@diagram("day-26-*", "## 8. Cross-Validation")
def cross_val():
    d = D("cross-val", 720, 330, "Five-fold cross-validation. The training data is split into five folds. In each round, a different fold is used for scoring and the other four train the model. The five scores are averaged.")
    d.title("5-fold cross-validation")
    for r in range(5):
        y = 70 + r * 46
        d.text(40, y + 19, f"Round {r + 1}", anchor="start", size=13)
        for c in range(5):
            d.box(140 + c * 70, y, 70, 38, None, r=0, tone="yellow" if c == r else "blue")
        d.arrow((496, y + 19), (540, y + 19))
        d.text(552, y + 19, f"Score {r + 1}", anchor="start", size=13)
    d.bracket(640, 70, 292, label="", size=13)
    d.box(468, 298, 230, 28, "Average = final score", r=14, tone="green", size=14)
    d.text(140, 312, "Highlighted: the scoring fold", anchor="start", size=13)
    return d


@diagram("day-26-*", "## 9. Saving and Loading a Model with joblib")
def joblib_save():
    d = D("joblib-save", 720, 270, "Train once and save the whole pipeline with joblib.dump to house_price_model.joblib. Later, joblib.load reads the file and the loaded model predicts at once: Rs. 84.0 lakh for a new listing. Only load files you trust.")
    d.title("Save once, load many times")
    d.box(20, 90, 150, 70, "Trained\n`price_model`", tone="orange", size=14)
    d.arrow((172, 125), (244, 125))
    d.text(208, 108, "`dump`", size=13)
    d.path("M250 84 L440 84 L460 104 L460 166 L250 166 Z", paper=True)
    d.path("M440 84 L440 104 L460 104")
    d.text(355, 125, "`house_price_model`\n`.joblib`", size=13)
    d.arrow((462, 125), (534, 125))
    d.text(498, 108, "`load`", size=13)
    d.box(540, 90, 160, 70, "Predict\n`Rs. 84.0 lakh`", tone="green", size=14)
    d.text(95, 186, "Slow, once", size=13)
    d.text(620, 186, "Fast, every time", size=13)
    d.box(230, 214, 260, 34, "Only load files you trust", r=17, tone="red", size=13)
    return d


@diagram("day-27-*", "## 1. What an API Server Does")
def api_server():
    d = D("api-server", 720, 330, "One request through a FastAPI prediction API. The client sends an HTTP request, and Uvicorn, the server, passes it to the FastAPI application. FastAPI matches POST /predict to its function, validates the JSON body with a Pydantic model, calls the function, which runs the model, and converts the return value to JSON. The client receives 200 OK with the prediction. If validation fails, FastAPI sends a 422 error and the function is not called.")
    d.title("One request through a FastAPI application")
    d.box(20, 110, 110, 64, "Client", tone="blue", size=14)
    d.arrow((132, 142), (162, 142))
    d.box(166, 110, 100, 64, "Uvicorn\nserver", size=13)
    d.arrow((268, 142), (296, 142))
    d.box(300, 60, 270, 212, None, dashed=True)
    d.text(435, 77, "FastAPI application", size=13)
    steps = (("1. Match `POST /predict`", None), ("2. Validate body (Pydantic)", "purple"),
             ("3. Call `predict()`: model runs", "orange"), ("4. Return value -> JSON", "green"))
    for i, (label, tone) in enumerate(steps):
        y = 90 + i * 46
        d.box(314, y, 242, 32, label, tone=tone, size=13)
        if i < 3:
            d.arrow((435, y + 33), (435, y + 45))
    d.arrow((558, 152), (586, 152))
    d.box(590, 136, 110, 32, "`422` error", tone="red", size=13)
    d.text(645, 204, "invalid input;\nfunction is\nnot called", size=11)
    d.arrow((435, 274), (435, 302), (75, 302), (75, 177))
    d.text(255, 290, "`200 OK` + JSON response", size=12)
    return d


@diagram("day-27-*", "## 8. Query Parameters")
def url_params():
    d = D("url-params", 720, 300, "Two URLs. In /orders/101 the last part, 101, is a path parameter that fills order_id. In /restaurants?city=Pune&min_rating=4.0&limit=5 the part after the question mark is the query string: name=value pairs joined by ampersands.")
    d.title("Path parameters and query parameters")
    x0, cw = 132, 9.9  # monospace at size 18: 16.5 px font, 0.6 em per character
    d.box(x0 + 8 * cw, 80, 3 * cw + 6, 32, None, r=4, tone="yellow")
    d.box(x0 + 13 * cw, 174, 32 * cw + 6, 32, None, r=4, tone="blue")
    d.text(20, 96, "Path\nparameter", anchor="start", size=13)
    d.text(x0, 96, "`/orders/101`", anchor="start", size=18)
    d.hbracket(x0 + 8 * cw, x0 + 11 * cw, 116, "path parameter `order_id`", size=14)
    d.text(400, 96, "route  `/orders/{order_id}`", anchor="start", size=14)
    d.text(20, 190, "Query\nparameters", anchor="start", size=13)
    d.text(x0, 190, "`/restaurants?city=Pune&min_rating=4.0&limit=5`", anchor="start", size=18)
    d.hbracket(x0, x0 + 12 * cw, 210, "path", size=14)
    d.hbracket(x0 + 13 * cw, x0 + 45 * cw, 210, "query string, after the ?", size=14)
    d.text(x0 + 29 * cw, 266, "`name=value` pairs joined by `&`", size=14)
    return d


@diagram("day-27-*", "## 9. Returning Errors with `HTTPException`")
def http_404():
    d = D("http-404", 720, 315, "A request for GET /orders/99. get_order checks whether order 99 exists. If it did, the order would come back as JSON with status 200. It does not, so raise HTTPException sends status 404 with the detail Order 99 not found.")
    d.title("`HTTPException` sends a clear error")
    d.box(20, 136, 170, 48, "`GET /orders/99`", tone="blue", size=14)
    d.arrow((192, 160), (232, 160))
    d.diamond(310, 160, 150, 90, "Order\nexists?", size=14)
    d.line((310, 115), (310, 92))
    d.arrow((310, 92), (436, 92))
    d.text(372, 78, "yes", size=13)
    d.box(440, 68, 260, 48, "`200`  the order as JSON", tone="green", size=14)
    d.line((310, 205), (310, 238))
    d.arrow((310, 238), (436, 238))
    d.text(372, 224, "no", size=13)
    d.box(440, 206, 260, 64, '`404`\n`{"detail": "Order 99 not found"}`', tone="red", size=13)
    d.text(570, 292, "Sent by `raise HTTPException`", size=13)
    return d


@diagram("day-27-*", "## 10. Pydantic Models")
def pydantic():
    d = D("pydantic-validate", 720, 300, "Data goes into the Customer model, where age is declared as int. The text \"31\" is converted safely to the integer 31. The text \"twenty\" cannot be converted, so Pydantic raises a ValidationError.")
    d.title("Pydantic checks and converts input")
    d.text(115, 74, "Input", size=14)
    d.text(605, 74, "Result", size=14)
    d.box(20, 96, 190, 50, '`age="31"`')
    d.box(20, 196, 190, 50, '`age="twenty"`')
    d.box(270, 106, 180, 130, "`Customer`\n\n`age: int`", tone="purple")
    d.arrow((212, 121), (266, 146))
    d.arrow((212, 221), (266, 196))
    d.arrow((452, 146), (506, 121))
    d.arrow((452, 196), (506, 221))
    d.box(510, 96, 190, 50, "`age=31`  int", tone="green")
    d.box(510, 196, 190, 50, "`ValidationError`", tone="red")
    d.text(605, 164, "converted", size=13)
    d.text(605, 264, "rejected", size=13)
    d.text(360, 280, "FastAPI sends this error back as a 422 response", size=13)
    return d


@diagram("day-27-*", "## 13. Response Models")
def response_model():
    d = D("response-model", 720, 305, "The function returns username, email and password_hash. The response model declares only username and email, so only those two fields reach the client. The password hash is never sent.")
    d.title("The response model filters what is sent")
    fields = ["username", "email", "password_hash"]
    d.text(115, 82, "Function returns", size=14)
    for i, f in enumerate(fields):
        d.box(30, 104 + i * 44, 170, 44, f"`{f}`", r=0, size=14, tone="red" if i == 2 else None)
        d.arrow((202, 126 + i * 44), (266, 126 + i * 44))
    d.box(270, 104, 180, 132, "Response model\n`username`\n`email`", tone="purple", size=14)
    d.text(605, 82, "Client gets", size=14)
    for i, f in enumerate(fields[:2]):
        d.box(520, 104 + i * 44, 170, 44, f"`{f}`", r=0, size=14, tone="green")
        d.arrow((452, 126 + i * 44), (516, 126 + i * 44))
    d.text(605, 226, "`password_hash`\nnever sent", size=13)
    d.text(360, 278, "Only the declared fields leave your API", size=14)
    return d


@diagram("day-28-*", "## 2. A Method for Solving Coding Problems")
def solve_steps():
    d = D("solve-steps", 720, 310, "Six steps for a coding problem: understand it and ask questions, write examples with edge cases, describe a brute force, improve it with a better data structure, write clean code, and test it and state the Big O.")
    d.title("Solve any problem in six steps")
    steps = ["Understand\nask questions", "Examples\nwith edge cases", "Brute force\nsimplest first", "Improve\nremove repeats", "Code\nclear names", "Test\nstate the Big O"]
    for i, s in enumerate(steps):
        row, col = divmod(i, 3)
        col = col if row == 0 else 2 - col
        x, y = 30 + col * 235, 66 + row * 110
        d.box(x, y, 190, 72, s, size=14, tone="green" if i == 5 else "orange")
        d.text(x + 12, y + 14, f"`{i + 1}`", anchor="start", size=12)
    for c in range(2):
        d.arrow((30 + c * 235 + 192, 102), (30 + (c + 1) * 235 - 2, 102))
        d.arrow((30 + (2 - c) * 235 - 2, 212), (30 + (1 - c) * 235 + 192, 212))
    d.arrow((595, 140), (595, 174))
    d.text(360, 284, "Say the brute force out loud before you optimise", size=14)
    return d


@diagram("day-28-*", "## 3. Big O Notation")
def big_o():
    d = D("big-o", 720, 340, "How running time grows as input size n grows. O(1) stays flat. O(log n) grows slowly. O(n) grows in a straight line. O(n squared) climbs steeply.")
    d.title("How work grows with input size")
    d.line((120, 60), (120, 290), (600, 290))
    d.text(360, 318, "Input size n", size=14)
    d.text(80, 175, "Time", size=14)
    d.path("M120 290 C 240 286 300 270 340 210 S 380 100 400 62")
    d.path("M120 290 L 560 110")
    d.path("M120 276 C 200 236 300 222 560 206")
    d.path("M120 272 L 560 272")
    d.box(410, 52, 60, 28, "`O(n²)`", r=14, tone="red")
    d.box(566, 94, 56, 28, "`O(n)`", r=14, tone="yellow")
    d.box(566, 190, 86, 28, "`O(log n)`", r=14, tone="green")
    d.box(566, 258, 56, 28, "`O(1)`", r=14, tone="green")
    return d


@diagram("day-28-*", "## 6. Pattern 1: Hash Map")
def two_sum():
    d = D("two-sum", 720, 410, "two_sum walks the prices 450, 1200, 799, 350, 2100 and 650 with a budget of 1000, storing each price and its index in the dictionary seen. At index 5 the price is 650, so it needs 350. 350 is already in seen at index 3, so it returns (3, 5).")
    d.title("Two Sum: remember what you have seen")
    prices = [450, 1200, 799, 350, 2100, 650]
    x0, cw = 150, 80
    d.text(x0 - 14, 103, "`prices`", anchor="end")
    for i, p in enumerate(prices):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=13)
        d.box(x0 + i * cw, 80, cw, 46, f"`{p}`", r=0, tone="yellow" if i in (3, 5) else None)
    d.arrow((x0 + 5.5 * cw, 130), (x0 + 5.5 * cw, 192))
    d.text(250, 184, "`seen`: price to index", size=14)
    rows = [["`price`", "`index`"]] + [[f"`{p}`", f"`{i}`"] for i, p in enumerate(prices[:5])]
    d.grid(170, 204, rows, 80, 26, size=13, tones={(4, 0): "yellow", (4, 1): "yellow"})
    d.text(420, 212, "At index 5, price `650`", anchor="start", size=14)
    d.text(420, 246, "Needed: `1000 - 650 = 350`", anchor="start", size=14)
    d.arrow((410, 321), (336, 321))
    d.text(420, 321, "`350` is in `seen`: index 3", anchor="start", size=14)
    d.box(420, 348, 180, 44, "`return (3, 5)`", tone="green")
    return d


@diagram("day-28-*", "## 8. Pattern 3: Two Pointers")
def two_pointers():
    d = D("two-pointers", 720, 260, "Two pointers on a sorted list. Left starts at the smallest value and right at the largest. If the sum is too small, move left inward. If it is too big, move right inward.")
    d.title("Two pointers walk toward each other")
    vals = [1, 3, 4, 6, 8, 11, 15]
    x0, cw = 115, 70
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, 112, cw, 56, f"`{v}`", r=0, tone="yellow" if i in (0, 6) else None)
    d.arrow((x0 + 35, 214), (x0 + 35, 174))
    d.text(x0 + 35, 232, "left", size=14)
    d.arrow((x0 + 6 * cw + 35, 214), (x0 + 6 * cw + 35, 174))
    d.text(x0 + 6 * cw + 35, 232, "right", size=14)
    d.arrow((x0 + 20, 94), (x0 + 110, 94))
    d.arrow((x0 + 7 * cw - 20, 94), (x0 + 7 * cw - 110, 94))
    d.text(360, 66, "Sum too small: move left in.   Too big: move right in.", size=13)
    return d


@diagram("day-28-*", "## 9. Pattern 4: Sliding Window")
def sliding_window():
    d = D("sliding-window", 720, 330, "A sliding window of 3 days over ten daily step counts. The first window, days 0 to 2, totals 18,800. Sliding one day adds 12,000 and subtracts 4,200, giving 26,600. The best window, days 5 to 7, shaded, totals 28,500.")
    d.title("Sliding window, `k = 3` days")
    steps = [4200, 8100, 6500, 12000, 3000, 9900, 11000, 7600, 5000, 10400]
    x0, cw = 50, 62
    for i, s in enumerate(steps):
        d.text(x0 + i * cw + cw / 2, 66, f"`{i}`", size=13)
        d.box(x0 + i * cw, 82, cw, 44, f"`{s}`", r=0, size=13, tone="blue" if i < 3 else None)
        d.box(x0 + i * cw, 202, cw, 44, f"`{s}`", r=0, size=13, tone="green" if 5 <= i <= 7 else None)
    d.box(x0 - 4, 78, 3 * cw + 8, 52, None, dashed=True)
    d.hbracket(x0, x0 + 3 * cw, 136, "First window: `18800`", size=14)
    d.text(300, 162, "Next: `18800 + 12000 - 4200 = 26600`", anchor="start", size=14)
    d.hbracket(x0 + 5 * cw, x0 + 8 * cw, 252, "Best, days 5 to 7: `28500`", size=14)
    d.text(360, 308, "Each slide adds the day entering and drops the day leaving", size=13)
    return d


@diagram("day-28-*", "## 12. A Systematic Debugging Method")
def debug_method():
    d = D("debug-method", 720, 325, "Seven debugging steps: reproduce the bug, read the traceback, isolate it, form a hypothesis, test it and go back if it was wrong, fix it, and protect the fix with a test.")
    d.title("Debug with evidence, not guesses")
    top = ["Reproduce", "Read the\ntraceback", "Isolate", "Hypothesise"]
    bottom = ["Test the\nguess", "Fix", "Protect\nwith a test"]
    for i, s in enumerate(top):
        x = 30 + i * 175
        d.box(x, 70, 140, 72, s, size=14, tone="orange")
        d.text(x + 10, 82, f"`{i + 1}`", anchor="start", size=12)
        if i < 3:
            d.arrow((x + 142, 106), (x + 173, 106))
    for k, s in enumerate(bottom):
        x = 30 + (3 - k) * 175
        d.box(x, 206, 140, 72, s, size=14, tone="green" if k == 2 else "orange")
        d.text(x + 10, 218, f"`{k + 5}`", anchor="start", size=12)
        if k < 2:
            d.arrow((x - 2, 242), (x - 33, 242))
    d.arrow((600, 144), (600, 204))
    d.arrow((650, 204), (650, 144))
    d.text(662, 174, "wrong", anchor="start", size=12)
    d.text(360, 304, "Step 7 stops the bug from coming back", size=14)
    return d


@diagram("day-29-30-*", "## 3. Project Structure")
def capstone():
    d = D("capstone", 720, 430, "How the capstone fits together. Training, run once: src/train.py reads data/used_cars.csv, calls clean_data() and add_features(), fits the pipeline and saves models/car_price_model.joblib. Serving, on every request: src/api.py loads that file once at startup; a client such as curl, the /docs page or a mobile app sends JSON to POST /predict, and the API validates it, calls the same add_features(), predicts and returns a JSON estimate. tests/test_cleaning.py checks the cleaning code and tests/test_api.py checks the endpoints.")
    d.title("Training and serving the price model")
    d.text(140, 70, "Training: run once", size=14)
    d.text(565, 70, "Serving: every request", size=14)
    d.box(40, 86, 200, 44, "`data/used_cars.csv`", tone="blue", size=12)
    d.arrow((140, 132), (140, 160))
    d.box(40, 164, 200, 80, "`src/train.py`\n`clean_data()`, `add_features()`,\nfit the pipeline", tone="orange", size=12)
    d.arrow((140, 246), (140, 274))
    d.text(152, 260, "saves", anchor="start", size=12)
    d.box(20, 278, 240, 44, "`models/car_price_model.joblib`", tone="yellow", size=12)
    d.box(440, 86, 250, 44, "Client: `curl`, `/docs`, mobile app", tone="blue", size=12)
    d.arrow((520, 132), (520, 160))
    d.text(512, 146, "request", anchor="end", size=12)
    d.arrow((610, 160), (610, 132))
    d.text(618, 146, "response", anchor="start", size=12)
    d.box(440, 164, 250, 80, "`src/api.py`  `POST /predict`\nvalidate, `add_features()`,\npredict", tone="orange", size=12)
    d.arrow((262, 300), (565, 300), (565, 248))
    d.text(413, 284, "loaded once at startup", size=12)
    d.box(20, 356, 670, 50, "`tests/test_cleaning.py` checks the cleaning code;  `tests/test_api.py` checks the endpoints", tone="gray", size=12)
    return d


@diagram("day-29-30-*", "## 4. The Two-Day Plan")
def two_day_plan():
    d = D("two-day-plan", 720, 290, "The ten capstone milestones as a timeline. Day 29: set up, load and inspect, clean, features and EDA, train models. Day 30: evaluate, save the model, serve the API, test, and publish.")
    d.title("Ten milestones over two days")
    days = [["Set up", "Load and\ninspect", "Clean", "Features\nand EDA", "Train\nmodels"],
            ["Evaluate", "Save the\nmodel", "Serve\nthe API", "Test", "Publish"]]
    x0, w, gap = 110, 98, 20
    for r, labels in enumerate(days):
        y = 70 + r * 130
        d.text(20, y + 32, f"Day {29 + r}", anchor="start", size=15)
        for i, s in enumerate(labels):
            x = x0 + i * (w + gap)
            d.box(x, y, w, 64, s, size=13, tone="green" if r == 1 and i == 4 else "orange")
            if i < 4:
                d.arrow((x + w + 2, y + 32), (x + w + gap - 2, y + 32))
    end = x0 + 4 * (w + gap) + w
    d.line((end + 2, 102), (706, 102), (706, 167), (90, 167), (90, 232))
    d.arrow((90, 232), (x0 - 4, 232))
    return d
