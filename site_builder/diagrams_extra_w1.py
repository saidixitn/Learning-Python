"""More lesson diagrams for Week 1 (Days 1-7), added to explain each idea for a first-time programmer.

Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output,
correct; yellow = the one thing to look at; red = errors, wrong, removed; purple = types and
structure; orange = a step or action; gray = neutral containers. At most 3 tones per diagram.
Every value drawn here comes from the lesson's own code and output.
"""
from site_builder.diagrams import D, diagram


# ------------------------------------------------------------------ Day 1
@diagram("day-01-*", "## 2. Displaying Output with `print()`")
def print_anatomy():
    d = D("print-anatomy", 720, 290, 'The call print("Hello, world.") has three parts: print is the function name, the parentheses make the call and hold the argument, and the argument is the string "Hello, world.". The output is Hello, world. without the quotes.')
    d.title("The parts of a `print()` call")
    d.text(410, 64, "The argument: a string", size=13)
    d.box(170, 80, 100, 54, "`print`", tone="blue", size=19, r=0)
    d.box(270, 80, 40, 54, "`(`", size=19, r=0)
    d.box(310, 80, 200, 54, '`"Hello, world."`', tone="yellow", size=19, r=0)
    d.box(510, 80, 40, 54, "`)`", size=19, r=0)
    d.text(220, 160, "Function\nname", size=13)
    d.hbracket(270, 550, 142, "Parentheses make the call", size=13)
    d.arrow((410, 184), (410, 214))
    d.box(300, 218, 220, 50, "`Hello, world.`", tone="green", size=16)
    d.text(284, 243, "Output", size=13, anchor="end")
    d.text(536, 243, "No quotes on\nthe screen", size=13, anchor="start")
    return d


@diagram("day-01-*", "### Reassignment")
def reassignment():
    d = D("reassignment-steps", 720, 360, "Three assignments to stock. stock = 120 binds stock to 120. stock = 115 binds it to 115, and 120 is no longer referenced. stock = stock - 3 evaluates the right side first: it reads 115, computes 112, then binds stock to 112.")
    d.title("Reassignment binds the name to a new object")
    rows = [("`stock = 120`", "120", None), ("`stock = 115`", "115", "120"),
            ("`stock = stock - 3`", "112", "115")]
    for i, (code, new, old) in enumerate(rows):
        y = 64 + i * 58
        d.text(30, y + 22, code, size=15, anchor="start")
        d.box(250, y, 110, 44, "`stock`", r=22, tone="blue", size=15)
        d.arrow((362, y + 22), (420, y + 22))
        d.box(424, y, 90, 44, f"`{new}`", tone="yellow", size=16)
        if old:
            d.box(560, y + 4, 80, 36, f"`{old}`", dashed=True, size=14)
    d.text(600, 86, "No longer\nreferenced", size=13)
    d.text(360, 254, "`stock = stock - 3`: the right side is evaluated first", size=14)
    steps = ["1. Look up `stock`:\nit refers to `115`", "2. Evaluate\n`115 - 3`, giving `112`", "3. Bind `stock`\nto `112`"]
    for i, s in enumerate(steps):
        x = 30 + i * 230
        d.box(x, 274, 200, 60, s, size=14, tone="orange" if i == 1 else None)
        if i < 2:
            d.arrow((x + 202, 304), (x + 228, 304))
    return d


@diagram("day-01-*", "### Assigning one variable to another")
def copy_value():
    d = D("copy-value", 720, 280, "Three snapshots. After a = 10, a refers to the object 10. After b = a, b refers to the same object. After a = 99, a refers to a new object 99, while b still refers to 10, so print(b) shows 10.")
    d.title("`b = a` binds `b` to the same object")
    steps = [("After `a = 10`", "`a` refers to `10`"),
             ("After `b = a`", "Both names, one object"),
             ("After `a = 99`", "`print(b)` shows `10`")]
    for i, (head, note) in enumerate(steps):
        x = 20 + i * 235
        d.text(x + 110, 70, head, size=15)
        d.box(x + 15, 100, 60, 40, "`a`", r=20, tone="blue", size=15)
        if i >= 1:
            d.box(x + 15, 172, 60, 40, "`b`", r=20, tone="blue", size=15)
        if i == 0:
            d.box(x + 125, 96, 76, 48, "`10`", tone="yellow", size=17)
            d.arrow((x + 77, 120), (x + 121, 120))
        elif i == 1:
            d.box(x + 125, 132, 76, 48, "`10`", tone="yellow", size=17)
            d.arrow((x + 77, 120), (x + 121, 148))
            d.arrow((x + 77, 192), (x + 121, 166))
        else:
            d.box(x + 125, 96, 76, 48, "`99`", tone="yellow", size=17)
            d.box(x + 125, 168, 76, 48, "`10`", tone="green", size=17)
            d.arrow((x + 77, 120), (x + 121, 120))
            d.arrow((x + 77, 192), (x + 121, 192))
        d.text(x + 110, 248, note, size=13)
        if i < 2:
            d.line((x + 227, 58), (x + 227, 262), dashed=True)
    return d


@diagram("day-01-*", "### Comparison with concatenation")
def concat_vs_fstring():
    d = D("concat-vs-fstring", 720, 340, 'Two ways to build the text Total: Rs. 750 from price 250 and quantity 3. Concatenation joins "Total: Rs. " with str(price * quantity), which converts 750 to the string "750". An f-string does the same in one step. Without str(), joining a string and a number raises a TypeError.')
    d.title("Two ways to build `Total: Rs. 750`")
    d.text(30, 66, "Concatenation: turn the number into text first", size=13, anchor="start")
    d.box(30, 80, 120, 44, '`"Total: Rs. "`', tone="blue", size=14)
    d.text(165, 102, "`+`", size=17)
    d.box(180, 80, 190, 44, "`str(price * quantity)`", tone="blue", size=14)
    d.text(275, 141, '`750` becomes `"750"`', size=12)
    d.arrow((376, 102), (426, 102))
    d.box(430, 80, 180, 44, "`Total: Rs. 750`", tone="green", size=14)
    d.text(30, 172, "f-string: no conversion needed", size=13, anchor="start")
    d.box(30, 186, 340, 44, '`f"Total: Rs. {price * quantity}"`', tone="blue", size=14)
    d.arrow((376, 208), (426, 208))
    d.box(430, 186, 180, 44, "`Total: Rs. 750`", tone="green", size=14)
    d.text(30, 262, "Forgot `str()`: Python stops with an error", size=13, anchor="start")
    d.box(30, 276, 340, 44, '`"Total: Rs. " + price * quantity`', tone="blue", size=14)
    d.arrow((376, 298), (426, 298))
    d.box(430, 276, 180, 44, "`TypeError`", tone="red", size=14)
    return d


# ------------------------------------------------------------------ Day 2
@diagram("day-02-*", "### `input()` always returns a string")
def input_text():
    d = D("input-text", 720, 330, 'The user types 24, but input() returns the string "24". Adding 1 to that string raises a TypeError. Converting it first with int("24") gives the integer 24, and 24 + 1 gives 25.')
    d.title("`input()` always returns a `str`")
    d.box(30, 66, 150, 50, "User types `24`", size=14)
    d.arrow((182, 91), (218, 91))
    d.box(220, 66, 120, 50, "`input()`", size=15)
    d.arrow((342, 91), (378, 91))
    d.box(380, 66, 100, 50, '`"24"`', tone="yellow", size=17)
    d.text(496, 91, "A `str`, not a number", size=14, anchor="start")
    d.arrow((420, 118), (210, 168))
    d.arrow((440, 118), (560, 168))
    d.box(100, 170, 180, 44, '`"24" + 1`', size=15)
    d.arrow((190, 216), (190, 244))
    d.box(100, 246, 180, 44, "`TypeError`", tone="red", size=15)
    d.text(190, 312, "`str + int`: not supported", size=13)
    d.box(470, 170, 180, 44, '`int("24")`', size=15)
    d.arrow((510, 216), (510, 244))
    d.box(480, 246, 60, 44, "`24`", size=16)
    d.arrow((542, 268), (588, 268))
    d.text(565, 254, "`+ 1`", size=13)
    d.box(590, 246, 60, 44, "`25`", tone="green", size=16)
    d.text(560, 312, "Convert first, then calculate", size=13)
    return d


@diagram("day-02-*", "### Augmented assignment")
def augmented_steps():
    d = D("augmented-steps", 720, 250, "stock starts at 10. stock += 5 makes it 15, stock -= 2 makes it 13, and stock *= 2 makes it 26. Each line is short for stock = stock, followed by the operator and the number.")
    d.title("Augmented assignment updates `stock`")
    d.text(360, 74, "The value of `stock` after each line", size=13)
    vals = ["10", "15", "13", "26"]
    ops = [("`+= 5`", "`10 + 5`"), ("`-= 2`", "`15 - 2`"), ("`*= 2`", "`13 * 2`")]
    xs = [40, 230, 420, 610]
    for i, v in enumerate(vals):
        d.box(xs[i], 100, 70, 50, f"`{v}`", tone="blue" if i == 0 else "green", size=18)
        d.text(xs[i] + 35, 170, "Start" if i == 0 else "Printed", size=13)
    for i, (op, calc) in enumerate(ops):
        a, b = xs[i] + 72, xs[i + 1] - 2
        d.arrow((a, 125), (b, 125))
        d.text((a + b) / 2, 106, op, size=17)
        d.text((a + b) / 2, 144, calc, size=13)
    d.text(360, 218, "`stock += 5` is short for `stock = stock + 5`", size=15)
    return d


@diagram("day-02-*", "### Strings are immutable")
def string_immutable():
    d = D("string-immutable", 720, 320, 'Left: name.upper() creates a new string "RIYA", but the result is not assigned, so name still refers to "riya" and print(name) shows riya. Right: name = name.upper() assigns the new string to name, so print(name) shows RIYA.')
    d.title("String methods return a new string")
    d.line((360, 56), (360, 304), dashed=True)
    # left: result thrown away
    d.text(180, 70, "`name.upper()`", size=17)
    d.box(30, 106, 80, 40, "`name`", r=20, tone="blue")
    d.arrow((112, 126), (168, 126))
    d.box(170, 101, 120, 50, '`"riya"`', size=16)
    d.arrow((230, 153), (230, 191), dashed=True)
    d.text(242, 172, "`upper()`", size=13, anchor="start")
    d.box(170, 193, 120, 50, '`"RIYA"`', dashed=True, tone="red", size=16)
    d.text(180, 264, "Not assigned, so it is discarded", size=13)
    d.text(180, 292, "`print(name)` shows `riya`", size=14)
    # right: result stored
    d.text(540, 70, "`name = name.upper()`", size=17)
    d.box(390, 150, 80, 40, "`name`", r=20, tone="blue")
    d.box(540, 101, 120, 50, '`"riya"`', dashed=True, size=16)
    d.box(540, 193, 120, 50, '`"RIYA"`', tone="green", size=16)
    d.line((472, 162), (538, 128), dashed=True)
    d.arrow((472, 178), (538, 214))
    d.text(540, 264, "`name` now refers to the new string", size=13)
    d.text(540, 292, "`print(name)` shows `RIYA`", size=14)
    return d


@diagram("day-02-*", "### Real-world example: cleaning user input")
def method_chain():
    d = D("method-chain", 720, 320, 'email.strip().lower() runs from left to right. The input "   Riya.Sharma@Gmail.COM  " goes through strip(), which removes the whitespace at both ends, then lower(), which converts every letter to lowercase, giving "riya.sharma@gmail.com".')
    d.title("A chain runs from left to right")
    d.text(360, 62, "`clean_email = email.strip().lower()`", size=16)
    rows = [('`"   Riya.Sharma@Gmail.COM  "`', "blue", "Raw input"),
            ('`"Riya.Sharma@Gmail.COM"`', None, "Whitespace removed"),
            ('`"riya.sharma@gmail.com"`', "green", "All lowercase")]
    for i, (s, tone, note) in enumerate(rows):
        y = 84 + i * 84
        d.box(110, y, 320, 46, s, tone=tone, size=15)
        d.text(446, y + 23, note, size=13, anchor="start")
        if i < 2:
            d.arrow((270, y + 48), (270, y + 82))
            d.text(284, y + 65, "`.strip()`" if i == 0 else "`.lower()`", size=14, anchor="start")
    return d


@diagram("day-02-*", "### Format specifiers")
def format_spec():
    d = D("format-spec", 720, 320, 'The f-string f"Rs. {amount:,.2f}" with amount 1234567.891. Inside the braces, amount is the value, the colon starts the format specifier, the comma adds thousands separators, .2 keeps 2 decimal places and f selects fixed-point notation. The output is Rs. 1,234,567.89.')
    d.title("Reading `{amount:,.2f}`")
    d.text(360, 64, "`amount = 1234567.891`", size=15)
    d.text(360, 90, '`print(f"Rs. {amount:,.2f}")`', size=15)
    parts = [("`{amount`", 120, "blue", "The\nvalue"), ("`:`", 90, "yellow", "Specifier\nstarts"),
             ("`,`", 90, "yellow", "Add\ncommas"), ("`.2`", 90, "yellow", "Show 2\ndecimals"),
             ("`f`", 90, "yellow", "Fixed-\npoint"), ("`}`", 50, "blue", None)]
    x = 95
    for s, w, tone, lab in parts:
        d.box(x, 112, w, 52, s, tone=tone, r=0, size=19)
        if lab:
            d.text(x + w / 2, 190, lab, size=12)
        x += w
    d.arrow((360, 214), (360, 242))
    d.box(230, 246, 260, 48, "`Rs. 1,234,567.89`", tone="green", size=17)
    return d


@diagram("day-02-*", "### `ValueError`")
def valueerror_cases():
    d = D("valueerror-cases", 720, 275, 'Three conversions. int("hello") raises a ValueError because hello is not a number. int("12.5") also raises a ValueError, because int() does not accept a decimal point in a string. float("12.5") succeeds and returns 12.5.')
    d.title("The string must represent a valid number")
    rows = [('`int("hello")`', "`ValueError`", "red", "Not a number at all"),
            ('`int("12.5")`', "`ValueError`", "red", "`int()` rejects the dot"),
            ('`float("12.5")`', "`12.5`", "green", "`float()` accepts decimals")]
    for i, (code, res, tone, note) in enumerate(rows):
        y = 66 + i * 62
        d.box(40, y, 190, 44, code, tone="blue", size=15)
        d.arrow((234, y + 22), (284, y + 22))
        d.box(288, y, 150, 44, res, tone=tone, size=15)
        d.text(456, y + 22, note, size=13, anchor="start")
    d.text(360, 255, "Each argument is a `str`; its content decides the result", size=13)
    return d


# ------------------------------------------------------------------ Day 3
@diagram("day-03-*", "### `=` and `==` are different operators")
def assign_vs_equals():
    d = D("assign-vs-equals", 720, 300, "Left: age = 20 is assignment. It binds the name age to the value 20. Right: age == 20 is a comparison. Python looks up age, evaluates 20 == 20 and returns the Boolean True without changing anything.")
    d.title("`=` assigns, `==` compares")
    d.line((360, 56), (360, 286), dashed=True)
    d.text(180, 72, "Assignment", size=15)
    d.text(180, 108, "`age = 20`", size=20)
    d.box(50, 150, 90, 44, "`age`", r=22, tone="blue")
    d.arrow((142, 172), (208, 172))
    d.box(212, 148, 90, 48, "`20`", tone="yellow", size=17)
    d.text(180, 246, "The name `age` now\nrefers to `20`", size=14)
    d.text(540, 72, "Comparison", size=15)
    d.text(540, 108, "`age == 20`", size=20)
    d.arrow((540, 126), (540, 150))
    d.text(554, 138, "Look up `age`", size=12, anchor="start")
    d.box(460, 152, 160, 42, "`20 == 20`", size=16)
    d.arrow((540, 196), (540, 220))
    d.text(554, 208, "Compare", size=12, anchor="start")
    d.box(490, 222, 100, 40, "`True`", tone="green", size=16)
    d.text(540, 282, "Gives `True` or `False`", size=13)
    return d


@diagram("day-03-*", "## 3. The `if` Statement")
def if_two_runs():
    d = D("if-two-runs", 720, 345, "Two runs of the free delivery check. With order_total = 250, 250 >= 199 is True, so Free delivery applied prints, then Thank you for your order. With order_total = 150, 150 >= 199 is False, the indented block is skipped and only Thank you for your order prints.")
    d.title("`if` runs its block only when `True`")
    for cx, total, ok in ((180, 250, True), (520, 150, False)):
        d.box(cx - 110, 56, 220, 38, f"`order_total = {total}`", r=19, tone="blue", size=14)
        d.arrow((cx, 96), (cx, 116))
        d.diamond(cx, 154, 220, 72, f"`{total} >= 199`", size=15)
        if ok:
            d.arrow((cx, 190), (cx, 222))
            d.text(cx + 12, 206, "`True`", size=13, anchor="start")
            d.box(cx - 110, 224, 220, 40, "`Free delivery applied`", tone="green", size=13)
            d.arrow((cx, 266), (cx, 290))
        else:
            d.box(cx - 110, 224, 220, 40, "`Free delivery applied`", dashed=True, size=13)
            d.text(cx, 278, "Skipped", size=13)
            d.line((cx + 110, 154), (cx + 160, 154), (cx + 160, 312))
            d.arrow((cx + 160, 312), (cx + 112, 312))
            d.text(cx + 136, 140, "`False`", size=13)
        d.box(cx - 110, 292, 220, 40, "`Thank you for your order`", tone="green", size=13)
    return d


@diagram("day-03-*", "### Blocks and indentation")
def if_block():
    d = D("if-block", 720, 270, 'The if statement from the lesson. The header if order_total >= 199: ends with a colon. The two print lines below it are indented by 4 spaces, so they form the block that runs only when the condition is True. print("Done") is back at the left edge, so it is outside the if and always runs.')
    d.title("Indentation marks the block")
    d.box(120, 64, 300, 40, None, tone="blue")
    d.box(120, 114, 300, 80, None, dashed=True)
    d.box(130, 117, 36, 74, None, tone="yellow", r=0)
    d.box(120, 206, 300, 40, None)
    lines = [(84, "if order_total >= 199:"), (134, '    print("Free delivery")'),
             (174, '    print("Saving Rs. 30")'), (226, 'print("Done")')]
    for y, s in lines:
        d.text(132, y, f"`{s}`", size=16, anchor="start")
    d.text(110, 154, "4 spaces", size=13, anchor="end")
    d.text(450, 84, "Header: ends\nwith a colon", size=13, anchor="start")
    d.bracket(428, 116, 192, label="The block: runs\nonly when the\ncondition is True", size=13)
    d.text(450, 226, "Back at the left edge:\noutside the `if`", size=13, anchor="start")
    return d


@diagram("day-03-*", "### Ordering branches correctly")
def branch_order():
    d = D("branch-order", 720, 340, "marks = 95. Wrong order: marks >= 40 is tested first. It is True, so Pass prints and the Distinction branch is never reached. Right order: marks >= 90 is tested first, so Distinction prints. A number line shows why: every mark of 90 or more is also 40 or more.")
    d.title("Put the narrow condition first")
    d.line((360, 56), (360, 214), dashed=True)
    cols = ((180, "Wrong order", [("`marks >= 40`", "`Pass`", True), ("`marks >= 90`", "`Distinction`", False)], "`Distinction` can never print"),
            (540, "Right order", [("`marks >= 90`", "`Distinction`", True), ("`marks >= 40`", "`Pass`", False)], "`95` gets `Distinction`"))
    for cx, head, rows, note in cols:
        d.text(cx, 68, head, size=15)
        for j, (cond, out, hit) in enumerate(rows):
            y = 86 + j * 54
            d.box(cx - 165, y, 160, 42, cond, tone="yellow" if hit else None, dashed=not hit, size=14)
            d.arrow((cx - 3, y + 21), (cx + 37, y + 21), dashed=not hit)
            d.box(cx + 40, y, 125, 42, out, tone="green" if hit else None, dashed=not hit, size=14)
        d.text(cx, 204, note, size=13)
    # number line 0..100
    x0, k = 80, 4.8
    d.line((x0, 280), (x0 + 100 * k, 280))
    for v in (0, 40, 90, 100):
        d.line((x0 + v * k, 275), (x0 + v * k, 285))
        d.text(x0 + v * k, 298, f"`{v}`", size=12)
    d.box(x0 + 40 * k, 252, 60 * k, 14, None, fill=True, r=0)
    d.box(x0 + 90 * k, 232, 10 * k, 14, None, tone="yellow", r=0)
    d.text(x0 + 40 * k - 8, 259, "`marks >= 40`", size=13, anchor="end")
    d.text(x0 + 90 * k - 8, 239, "`marks >= 90`", size=13, anchor="end")
    d.line((x0 + 95 * k, 226), (x0 + 95 * k, 280), dashed=True)
    d.text(x0 + 100 * k + 20, 252, "`95` is in both", size=13, anchor="start")
    d.text(360, 324, "Every mark of 90 or more is also 40 or more", size=13)
    return d


@diagram("day-03-*", "### Examples")
def and_or_steps():
    d = D("and-or-steps", 720, 370, 'Left: the refund check with status = "delivered" and days_since_delivery = 3. status == "delivered" is True and days_since_delivery <= 7 is True, so True and True gives True and Refund approved prints. Right: the discount check with is_student = False and age = 67. is_student is False and 67 >= 60 is True, so False or True gives True and 50% discount applied prints.')
    d.title("Evaluating `and`, `or`")
    d.line((360, 56), (360, 356), dashed=True)
    # and
    d.text(180, 68, "`and`: both must be `True`", size=14)
    d.box(14, 86, 164, 40, '`status == "delivered"`', tone="blue", size=12)
    d.box(184, 86, 172, 40, "`days_since_delivery <= 7`", tone="blue", size=11)
    for x in (96, 270):
        d.arrow((x, 128), (x, 148))
        d.box(x - 35, 150, 70, 34, "`True`", tone="green", size=14)
    d.arrow((96, 186), (150, 212))
    d.arrow((270, 186), (212, 212))
    d.box(105, 214, 150, 40, "`True and True`", size=14)
    d.arrow((180, 256), (180, 280))
    d.box(140, 282, 80, 38, "`True`", tone="green", size=15)
    d.text(180, 342, "`Refund approved`", size=13)
    # or
    d.text(540, 68, "`or`: one `True` is enough", size=14)
    d.box(395, 86, 140, 40, "`is_student`", tone="blue", size=13)
    d.box(555, 86, 140, 40, "`age >= 60`", tone="blue", size=13)
    d.arrow((465, 128), (465, 148))
    d.box(430, 150, 70, 34, "`False`", tone="gray", size=14)
    d.arrow((625, 128), (625, 148))
    d.text(637, 138, "`67 >= 60`", size=11, anchor="start")
    d.box(590, 150, 70, 34, "`True`", tone="green", size=14)
    d.arrow((465, 186), (515, 212))
    d.arrow((625, 186), (570, 212))
    d.box(465, 214, 150, 40, "`False or True`", size=14)
    d.arrow((540, 256), (540, 280))
    d.box(500, 282, 80, 38, "`True`", tone="green", size=15)
    d.text(540, 342, "`50% discount applied`", size=13)
    return d


@diagram("day-03-*", "## 7. Nested `if` Statements")
def nested_if_atm():
    d = D("nested-if-atm", 720, 385, "The ATM example with pin_is_correct = True, balance = 3000 and withdrawal = 5000. The outer if checks pin_is_correct, which is True, so the inner if checks withdrawal <= balance. 5000 <= 3000 is False, so the inner else prints Insufficient balance. Incorrect PIN and Please collect your cash are not printed.")
    d.title("The inner `if` runs only if the outer is `True`")
    d.box(110, 50, 500, 34, "`pin_is_correct = True`   `balance = 3000`   `withdrawal = 5000`", r=17, tone="blue", size=13)
    d.arrow((360, 86), (360, 104))
    d.diamond(360, 140, 220, 68, "`pin_is_correct`", size=14)
    d.line((250, 140), (130, 140))
    d.arrow((130, 140), (130, 174))
    d.text(190, 128, "`False`", size=12)
    d.box(40, 176, 180, 40, "`Incorrect PIN`", dashed=True, size=13)
    d.arrow((360, 176), (360, 200))
    d.text(372, 188, "`True`", size=12, anchor="start")
    d.diamond(360, 246, 290, 88, "`withdrawal <= balance`\n`5000 <= 3000`", tone="yellow", size=13)
    d.line((215, 246), (130, 246))
    d.arrow((130, 246), (130, 298))
    d.text(172, 234, "`True`", size=12)
    d.box(20, 300, 220, 40, "`Please collect your cash`", dashed=True, size=13)
    d.line((505, 246), (600, 246))
    d.arrow((600, 246), (600, 298))
    d.text(552, 234, "`False`", size=12)
    d.box(490, 300, 220, 40, "`Insufficient balance`", tone="green", size=13)
    d.text(360, 364, "`5000 <= 3000` is `False`, so the inner `else` runs", size=13)
    return d


@diagram("day-03-*", "## 10. Conditional Expressions")
def conditional_expression():
    d = D("conditional-expression", 720, 325, 'The conditional expression status = "Adult" if age >= 18 else "Minor" with age = 16. Python checks the condition first: 16 >= 18 is False, so it takes the value after else, and status becomes "Minor". "Adult" is not used.')
    d.title("Pick one of two values")
    d.text(360, 64, "`age = 16`", size=15)
    d.text(120, 120, "`status =`", size=16, anchor="end")
    d.box(130, 98, 110, 44, '`"Adult"`', dashed=True, size=15)
    d.box(250, 98, 170, 44, "`if age >= 18`", tone="yellow", size=15)
    d.box(430, 98, 170, 44, '`else "Minor"`', size=15)
    d.text(185, 160, "If True", size=13)
    d.text(335, 160, "Condition", size=13)
    d.text(515, 160, "If False", size=13)
    d.arrow((335, 174), (335, 196))
    d.text(335, 212, "`16 >= 18` is `False`", size=14)
    d.arrow((515, 174), (515, 238))
    d.box(430, 240, 170, 44, '`"Minor"`', tone="green", size=15)
    d.text(420, 262, "`status` gets", size=14, anchor="end")
    d.text(360, 306, "`print(status)` shows `Minor`", size=14)
    return d


# ------------------------------------------------------------------ Day 4
@diagram("day-04-*", "## 2. The `for` Loop and `range()`")
def for_range_trace():
    d = D("for-range-trace", 720, 295, "for i in range(5) runs the body 5 times. On pass 1, i is 0 and it prints Batch 0. Then i is 1, 2, 3 and 4, printing Batch 1 to Batch 4. After 4, range(5) has no values left and the loop ends.")
    d.title("One pass for each number from `range(5)`")
    d.text(270, 64, "`for i in range(5):`", size=15, anchor="start")
    d.text(270, 86, '`    print("Batch", i)`', size=15, anchor="start")
    rows = [[f"Pass {i + 1}" for i in range(5)], [f"`{i}`" for i in range(5)], [f"`Batch {i}`" for i in range(5)]]
    tones = {(1, c): "yellow" for c in range(5)}
    tones.update({(2, c): "green" for c in range(5)})
    d.grid(170, 108, rows, 100, 44, size=14, tones=tones)
    for i, lab in enumerate(("", "`i` is", "Prints")):
        d.text(156, 130 + i * 44, lab, size=14, anchor="end")
    d.text(360, 266, "After `4`, `range(5)` has no values left, so the loop ends", size=14)
    return d


@diagram("day-04-*", "### Example: counting vowels")
def vowel_count_trace():
    d = D("vowel-count-trace", 720, 275, "The loop goes through programming one character at a time. The vowels o, a and i are in aeiou, so vowel_count goes up by 1 at each of them: 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3. The program prints 'programming' has 3 vowels.")
    d.title('Counting vowels in `"programming"`')
    word, count, counts = "programming", 0, []
    for ch in word:
        count += ch in "aeiou"
        counts.append(count)
    rows = [[f"`{c}`" for c in word], ["`+1`" if c in "aeiou" else "" for c in word], [f"`{n}`" for n in counts]]
    tones = {(r, i): "yellow" for i, c in enumerate(word) if c in "aeiou" for r in (0, 1)}
    tones[(2, 10)] = "green"
    d.grid(160, 62, rows, 50, 42, size=15, tones=tones)
    for i, lab in enumerate(("`character`", "Vowel?", "`vowel_count`")):
        d.text(148, 83 + i * 42, lab, size=14, anchor="end")
    d.box(210, 212, 300, 42, "`'programming' has 3 vowels`", tone="green", size=14)
    return d


@diagram("day-04-*", "### Real-world example: PIN entry")
def pin_while_trace():
    d = D("pin-while-trace", 720, 290, 'The PIN loop with correct_pin "4321" and the sample run. The user types 1111: 1111 != 4321 is True, so it asks again. 2222: True, so it asks again. 4321: the check is False, so the loop ends and Unlocked prints.')
    d.title("`while` keeps asking until the PIN matches")
    rows = [['`"1111"`', '`"2222"`', '`"4321"`'], ["`True`", "`True`", "`False`"], ["Ask again", "Ask again", "Leave loop"]]
    d.grid(230, 66, rows, 150, 44, size=15, tones={(1, 2): "yellow", (2, 2): "yellow"})
    for i, lab in enumerate(("`pin` typed", "`pin != correct_pin`", "Then")):
        d.text(216, 88 + i * 44, lab, size=14, anchor="end")
    d.text(30, 248, '`correct_pin = "4321"`', size=14, anchor="start")
    d.arrow((605, 200), (605, 226))
    d.box(545, 228, 120, 40, "`Unlocked`", tone="green", size=15)
    return d


@diagram("day-04-*", "### The infinite loop")
def infinite_loop():
    d = D("infinite-loop", 720, 320, "An infinite loop. count starts at 1. The check count <= 3 is True, so the body prints count. The body has no count += 1, so count stays 1 and the check is True every time. The way out of the loop is never reached. Press Ctrl + C to stop it.")
    d.title("Nothing changes `count`, so the loop never ends")
    d.box(160, 52, 180, 36, "`count = 1`", r=18, tone="blue", size=15)
    d.arrow((250, 90), (250, 110))
    d.diamond(250, 150, 210, 76, "`count <= 3`", size=15)
    d.arrow((357, 150), (418, 150))
    d.text(388, 136, "`True`", size=12)
    d.box(420, 112, 200, 78, None, tone="orange")
    d.text(520, 132, "`print(count)`", size=15)
    d.box(434, 152, 172, 28, "No `count += 1`", dashed=True, tone="red", size=13)
    d.line((520, 192), (520, 238), (250, 238))
    d.arrow((250, 238), (250, 192))
    d.text(385, 256, "`count` is still `1`", size=13)
    d.line((145, 150), (70, 150), dashed=True)
    d.arrow((70, 150), (70, 216), dashed=True)
    d.text(108, 136, "`False`", size=12)
    d.box(16, 218, 108, 44, "Never\nreached", dashed=True, size=13)
    d.text(360, 298, "Prints `1` forever. Press `Ctrl + C` to stop it.", size=14)
    return d


@diagram("day-04-*", "## 7. `while True` with `break`: The Menu Loop")
def menu_loop():
    d = D("menu-loop", 720, 490, 'The input loop. while True: repeats until break. Each pass reads entry with input().strip().lower(). If entry == "done" is True, break leaves the loop and the total is printed. Otherwise total += float(entry) adds the amount and the loop goes back to the top. In the sample run, 450 and 1200.50 are added, and DONE becomes done, which ends the loop with Total: Rs. 1,650.50.')
    d.title("`while True` runs until `break`")
    d.box(270, 54, 180, 34, "`total = 0.0`", r=17, tone="blue", size=15)
    d.arrow((360, 90), (360, 104))
    d.box(250, 106, 220, 34, "`while True:`", r=17, tone="blue", size=15)
    d.arrow((360, 142), (360, 158))
    d.box(170, 160, 380, 42, "`entry = input(...).strip().lower()`", tone="orange", size=13)
    d.arrow((360, 204), (360, 222))
    d.diamond(360, 260, 240, 76, '`entry == "done"`', size=14)
    d.line((480, 260), (610, 260))
    d.arrow((610, 260), (610, 282))
    d.text(545, 248, "yes", size=13)
    d.box(560, 284, 100, 36, "`break`", size=15)
    d.arrow((610, 322), (610, 342))
    d.box(500, 344, 210, 40, '`print(f"Total: ...")`', tone="green", size=13)
    d.text(605, 400, "After the loop", size=13)
    d.arrow((360, 298), (360, 322))
    d.text(372, 310, "no", size=13, anchor="start")
    d.box(230, 324, 260, 40, "`total += float(entry)`", tone="orange", size=13)
    d.line((230, 344), (150, 344), (150, 123))
    d.arrow((150, 123), (248, 123))
    d.text(162, 240, "Repeat", size=13, anchor="start")
    d.text(30, 412, "Sample run", size=13, anchor="start")
    d.text(30, 436, "`450` → no → `total` is `450.0`", size=13, anchor="start")
    d.text(30, 458, "`1200.50` → no → `total` is `1650.5`", size=13, anchor="start")
    d.text(30, 480, "`DONE` → `done` → yes → `Total: Rs. 1,650.50`", size=13, anchor="start")
    return d


@diagram("day-04-*", "### Format width specifiers")
def format_width():
    d = D("format-width", 720, 345, "Format widths drawn as character boxes, where an empty box is a space. f\"{7:3}\" fills 3 boxes: two spaces, then 7. f\"{'ab':>5}\" puts ab at the right of 5 boxes, and f\"{'ab':<5}\" puts it at the left. In the grid, {row * col:3} gives each number 3 boxes, so row 1 prints as two spaces and 1, two spaces and 2, two spaces and 3, and the columns line up.")
    d.title("A width reserves a fixed number of spaces")
    x0, cw = 230, 38
    rows = [('`f"{7:3}"`', ["", "", "7"], "Numbers go right"),
            ("`f\"{'ab':>5}\"`", ["", "", "", "a", "b"], "`>` right-aligns"),
            ("`f\"{'ab':<5}\"`", ["a", "b", "", "", ""], "`<` left-aligns")]
    for i, (code, cells, note) in enumerate(rows):
        y = 66 + i * 54
        d.text(x0 - 16, y + 20, code, size=15, anchor="end")
        for j, c in enumerate(cells):
            d.box(x0 + j * cw, y, cw, 40, f"`{c}`" if c else None, r=0, tone="yellow" if c else None, size=16)
        d.text(x0 + 5 * cw + 24, y + 20, note, size=13, anchor="start")
    d.text(x0 - 16, 252, "`{row * col:3}`", size=15, anchor="end")
    for j, c in enumerate(["", "", "1", "", "", "2", "", "", "3"]):
        d.box(x0 + j * cw, 232, cw, 40, f"`{c}`" if c else None, r=0, tone="yellow" if c else None, size=16)
    for g in range(3):
        d.hbracket(x0 + g * 3 * cw + 2, x0 + (g + 1) * 3 * cw - 2, 278, "3 wide", size=12)
    d.text(360, 330, "An empty box is a space", size=13)
    return d


# ------------------------------------------------------------------ Day 5
@diagram("day-05-*", "### Changing an element")
def list_change():
    d = D("list-change", 720, 280, 'Before: cities holds Pune, Mumbai, Delhi and Chennai. cities[1] = "Nagpur" replaces the element at index 1. After: Pune, Nagpur, Delhi, Chennai. It is the same list object with one element replaced.')
    d.title("Item assignment replaces one element")
    cities = ["Pune", "Mumbai", "Delhi", "Chennai"]
    x0, cw = 130, 140
    for i in range(4):
        d.text(x0 + i * cw + cw / 2, 66, f"`{i}`", size=14)
    d.text(x0 - 14, 102, "Before", size=14, anchor="end")
    for i, s in enumerate(cities):
        d.box(x0 + i * cw, 80, cw, 44, f'`"{s}"`', r=0, size=14, tone="red" if i == 1 else None)
    d.arrow((x0 + cw * 1.5, 126), (x0 + cw * 1.5, 172))
    d.text(x0 + cw * 1.5 + 14, 149, '`cities[1] = "Nagpur"`', size=14, anchor="start")
    d.text(x0 - 14, 196, "After", size=14, anchor="end")
    cities[1] = "Nagpur"
    for i, s in enumerate(cities):
        d.box(x0 + i * cw, 174, cw, 44, f'`"{s}"`', r=0, size=14, tone="green" if i == 1 else None)
    d.text(360, 250, "Same list object: only index 1 changed", size=14)
    return d


@diagram("day-05-*", "## 3. Slicing")
def slicing():
    d = D("slicing", 720, 370, "The list numbers holds 10, 20, 30, 40, 50 and 60 at indexes 0 to 5. numbers[1:4] takes indexes 1, 2 and 3: [20, 30, 40]. numbers[:3] gives [10, 20, 30]. numbers[3:] gives [40, 50, 60]. numbers[-2:] gives [50, 60]. numbers[::2] takes every second element: [10, 30, 50].")
    d.title("A slice stops before the `stop` index")
    nums = [10, 20, 30, 40, 50, 60]
    x0, cw = 210, 58
    d.text(x0 - 12, 68, "Index", size=13, anchor="end")
    for i in range(6):
        d.text(x0 + i * cw + cw / 2, 68, f"`{i}`", size=13)
    slices = [("numbers[1:4]", [1, 2, 3]), ("numbers[:3]", [0, 1, 2]), ("numbers[3:]", [3, 4, 5]),
              ("numbers[-2:]", [4, 5]), ("numbers[::2]", [0, 2, 4])]
    for r, (code, idx) in enumerate(slices):
        y = 84 + r * 52
        d.text(x0 - 12, y + 20, f"`{code}`", size=15, anchor="end")
        for i, v in enumerate(nums):
            d.box(x0 + i * cw, y, cw, 40, f"`{v}`", r=0, size=14, tone="yellow" if i in idx else None)
        d.text(x0 + 6 * cw + 16, y + 20, f"`{[nums[i] for i in idx]}`", size=14, anchor="start")
    d.text(360, 350, "The element at the `stop` index is never included", size=13)
    return d


@diagram("day-05-*", "### Getting the position with `enumerate()`")
def enumerate_pairs():
    d = D("enumerate-pairs", 720, 285, "enumerate(cities, start=1) pairs each city with a counter that starts at 1: 1 with Pune, 2 with Mumbai, 3 with Delhi. The loop unpacks each pair into position and city and prints 1. Pune, 2. Mumbai and 3. Delhi.")
    d.title("`enumerate()` yields (counter, element) pairs")
    cities = ["Pune", "Mumbai", "Delhi"]
    d.text(120, 70, "`cities`", size=14)
    d.text(355, 70, "`enumerate(cities, start=1)`", size=14)
    d.text(600, 70, "Printed", size=14)
    for i, s in enumerate(cities):
        y = 88 + i * 56
        d.box(40, y, 160, 42, f'`"{s}"`', tone="blue", size=14)
        d.arrow((204, y + 21), (246, y + 21))
        d.box(250, y, 50, 42, f"`{i + 1}`", tone="yellow", r=0, size=15)
        d.box(300, y, 160, 42, f'`"{s}"`', r=0, size=14)
        d.arrow((464, y + 21), (506, y + 21))
        d.box(510, y, 180, 42, f"`{i + 1}. {s}`", tone="green", size=14)
    d.text(275, 262, "`position`", size=13)
    d.text(380, 262, "`city`", size=13)
    return d


@diagram("day-05-*", "### The filter pattern")
def filter_pattern():
    d = D("filter-pattern", 720, 310, "The filter pattern. Each price is checked with price < 1000. 499, 199 and 799 pass and are appended to under_1000. 1299 and 2499 fail and are left out. print(under_1000) shows [499, 199, 799].")
    d.title("Keep the elements that pass a test")
    prices = [499, 1299, 199, 2499, 799]
    x0, cw = 165, 90
    d.text(x0 - 14, 102, "`prices`", size=15, anchor="end")
    d.text(x0 - 14, 146, "`price < 1000`?", size=14, anchor="end")
    for i, p in enumerate(prices):
        ok = p < 1000
        cx = x0 + i * cw + cw / 2
        d.box(x0 + i * cw, 80, cw, 44, f"`{p}`", r=0, tone="green" if ok else "red", size=15)
        d.text(cx, 146, "yes" if ok else "no", size=13)
    for src, dst in ((210, 270), (390, 360), (570, 450)):
        d.arrow((src, 160), (dst, 206))
    d.text(x0 - 14, 230, "`under_1000`", size=15, anchor="end")
    for i, p in enumerate((499, 199, 799)):
        d.box(225 + i * 90, 208, 90, 44, f"`{p}`", r=0, tone="green", size=15)
    d.text(360, 288, "`print(under_1000)` shows `[499, 199, 799]`", size=14)
    return d


@diagram("day-05-*", "## 10. Nested Lists")
def nested_list():
    d = D("nested-list", 720, 275, "students is a list of three rows: Riya 91, Arjun 78 and Sana 85. students[1] selects the row at index 1, the list ['Arjun', 78]. students[1][0] then selects index 0 of that row, 'Arjun'.")
    d.title("A nested list: row index, then column index")
    data = [("Riya", 91), ("Arjun", 78), ("Sana", 85)]
    gx, gy, cw, ch = 130, 90, 130, 46
    d.text(gx - 14, 72, "`students`", size=14, anchor="end")
    d.text(gx + cw / 2, 72, "`[0]`", size=13)
    d.text(gx + cw * 1.5, 72, "`[1]`", size=13)
    for r, (n, m) in enumerate(data):
        d.text(gx - 14, gy + r * ch + ch / 2, f"`[{r}]`", size=13, anchor="end")
        d.box(gx, gy + r * ch, cw, ch, f"`'{n}'`", r=0, tone="green" if r == 1 else None, size=15)
        d.box(gx + cw, gy + r * ch, cw, ch, f"`{m}`", r=0, tone="yellow" if r == 1 else None, size=15)
    d.text(440, 112, "`students[1]`", size=15, anchor="start")
    d.arrow((540, 112), (574, 112))
    d.box(578, 92, 124, 40, "`['Arjun', 78]`", tone="yellow", size=13)
    d.text(440, 182, "`students[1][0]`", size=15, anchor="start")
    d.arrow((562, 182), (590, 182))
    d.box(594, 162, 108, 40, "`'Arjun'`", tone="green", size=14)
    d.text(260, 250, "Row index first, then column", size=13)
    return d


@diagram("day-05-*", "### Swapping two variables")
def swap_unpack():
    d = D("swap-unpack", 720, 285, "Swapping with a, b = b, a. Before: a is 1 and b is 2. Step 1: Python evaluates the right side b, a and packs the values into the tuple (2, 1). Step 2: it unpacks that tuple, so a gets 2 and b gets 1. print(a, b) shows 2 1.")
    d.title("`a, b = b, a` in two steps")
    d.text(110, 66, "Before", size=14)
    d.text(345, 66, "1. Right side packs", size=14)
    d.text(590, 66, "2. Then unpacks", size=14)
    for j, (name, val) in enumerate((("a", "1"), ("b", "2"))):
        y = 90 + j * 80
        d.box(30, y + 4, 60, 40, f"`{name}`", r=20, tone="blue", size=15)
        d.arrow((92, y + 24), (128, y + 24))
        d.box(130, y, 60, 48, f"`{val}`", size=17)
    d.text(360, 204, "`b, a` packs into a tuple", size=13)
    d.box(290, 120, 110, 56, "`(2, 1)`", tone="yellow", size=18)
    d.arrow((192, 114), (372, 118))
    d.arrow((192, 194), (330, 178))
    for j, (name, val) in enumerate((("a", "2"), ("b", "1"))):
        y = 90 + j * 80
        d.box(470, y + 4, 60, 40, f"`{name}`", r=20, tone="blue", size=15)
        d.arrow((532, y + 24), (558, y + 24))
        d.box(560, y, 60, 48, f"`{val}`", tone="green", size=17)
    d.arrow((402, 138), (468, 114))
    d.arrow((402, 160), (468, 194))
    d.text(345, 262, "`print(a, b)` shows `2 1`", size=14)
    return d


# ------------------------------------------------------------------ Day 6
@diagram("day-06-*", "### Safe lookup with `get()`")
def get_default():
    d = D("get-default", 720, 320, 'Four lookups of keys in contact. contact["email"] raises a KeyError because email is not a key. contact.get("email") returns None. contact.get("email", "not added yet") returns the default, not added yet. contact.get("city", "unknown") finds the key and returns Pune; the default is not used.')
    d.title("`[ ]` versus `get()` for a missing key")
    d.text(360, 62, "`contact` has `name`, `phone`, `city` and `age`, but no `email`", size=13)
    rows = [('`contact["email"]`', "`KeyError`", "red", "Missing: raises\n`KeyError`"),
            ('`contact.get("email")`', "`None`", None, "Missing:\nreturns `None`"),
            ('`contact.get("email", "not added yet")`', "`not added yet`", "green", "Missing:\nreturns the default"),
            ('`contact.get("city", "unknown")`', "`Pune`", "green", "Found: the\ndefault is not used")]
    for i, (code, res, tone, note) in enumerate(rows):
        y = 80 + i * 58
        d.box(20, y, 300, 44, code, tone="blue", size=13)
        d.arrow((324, y + 22), (360, y + 22))
        d.box(364, y, 150, 44, res, tone=tone, size=13)
        d.text(530, y + 22, note, size=12, anchor="start")
    return d


@diagram("day-06-*", "## 4. Membership Tests and Iteration")
def dict_in_keys():
    d = D("dict-in-keys", 720, 300, 'The dictionary prices maps chai to 20, samosa to 15 and vada pav to 25. "chai" in prices is True because chai is a key. 20 in prices is False because 20 is a value, not a key. 20 in prices.values() is True because it searches the values.')
    d.title("`in` looks at the keys")
    d.text(125, 76, "Keys", size=14)
    d.text(245, 76, "Values", size=14)
    for i, (k, v) in enumerate((("chai", 20), ("samosa", 15), ("vada pav", 25))):
        y = 92 + i * 46
        d.box(50, y, 150, 46, f'`"{k}"`', r=0, tone="yellow", size=15)
        d.box(200, y, 90, 46, f"`{v}`", r=0, size=15)
    d.text(170, 250, "`prices`", size=14)
    qs = [('`"chai" in prices`', "`True`", "green", '`"chai"` is a key'),
          ("`20 in prices`", "`False`", "gray", "`20` is a value, not a key"),
          ("`20 in prices.values()`", "`True`", "green", "Searches the values")]
    for i, (code, ans, tone, note) in enumerate(qs):
        y = 86 + i * 58
        d.text(340, y + 18, code, size=15, anchor="start")
        d.box(600, y, 90, 36, ans, tone=tone, size=15)
        d.text(340, y + 42, note, size=12, anchor="start")
    d.text(360, 284, "`in` on a dictionary checks the keys only", size=13)
    return d


@diagram("day-06-*", "### View objects: `keys()`, `values()` and `items()`")
def dict_views():
    d = D("dict-views", 720, 330, "The dictionary prices with keys chai, samosa and vada pav and values 20, 15 and 25. prices.keys() gives the keys, prices.values() gives the values 20, 15 and 25, and prices.items() gives each pair as a tuple: (chai, 20), (samosa, 15) and (vada pav, 25).")
    d.title("Three views of one dictionary")
    items = [("chai", 20), ("samosa", 15), ("vada pav", 25)]
    d.text(135, 94, "`prices`", size=15)
    for i, (k, v) in enumerate(items):
        y = 110 + i * 46
        d.box(30, y, 140, 46, f'`"{k}"`', r=0, tone="blue", size=14)
        d.box(170, y, 70, 46, f"`{v}`", r=0, tone="yellow", size=14)
    d.text(290, 66, "`prices.keys()`", size=14, anchor="start")
    for i, (k, _) in enumerate(items):
        d.box(290 + i * 130, 78, 130, 40, f"`'{k}'`", r=0, tone="blue", size=13)
    d.text(290, 146, "`prices.values()`", size=14, anchor="start")
    for i, (_, v) in enumerate(items):
        d.box(290 + i * 70, 158, 70, 40, f"`{v}`", r=0, tone="yellow", size=13)
    d.text(290, 226, "`prices.items()`", size=14, anchor="start")
    for i, (k, v) in enumerate(items):
        d.box(290 + i * 135, 238, 135, 40, f"`('{k}', {v})`", r=0, tone="purple", size=13)
    d.text(360, 308, "`for item, price in prices.items():` unpacks each pair", size=13)
    return d


@diagram("day-06-*", "### Dictionaries inside dictionaries: reading an API response")
def api_response_path():
    d = D("api-response-path", 720, 405, 'The response dictionary holds model, content and usage. content is a list whose item [0] is a dictionary with type and text. usage is a dictionary with input_tokens 12 and output_tokens 8. response["content"][0]["text"] goes step by step: ["content"] gives the list, [0] gives the first dictionary, and ["text"] gives the string Hello. How can I help you today?')
    d.title("Follow the path one step at a time")
    d.box(20, 54, 680, 246, None, dashed=True)
    d.text(36, 74, "`response`", size=15, anchor="start")
    d.text(40, 104, '`"model": "example-model"`', size=13, anchor="start")
    d.text(40, 172, '`"content":`', size=13, anchor="start")
    d.box(140, 124, 545, 96, None, tone="purple")
    d.text(170, 172, "`[0]`", size=13)
    d.box(200, 138, 470, 68, None, tone="yellow")
    d.text(214, 160, '`"type": "text"`', size=13, anchor="start")
    d.text(214, 186, '`"text": "Hello. How can I help you today?"`', size=13, anchor="start")
    d.text(40, 258, '`"usage":`', size=13, anchor="start")
    d.box(140, 236, 400, 44, '`{"input_tokens": 12, "output_tokens": 8}`', size=13)
    d.text(30, 345, "`response`", size=15, anchor="start")
    d.box(108, 326, 120, 38, '`["content"]`', tone="purple", size=14)
    d.arrow((230, 345), (250, 345))
    d.box(252, 326, 60, 38, "`[0]`", tone="yellow", size=14)
    d.arrow((314, 345), (334, 345))
    d.box(336, 326, 96, 38, '`["text"]`', size=14)
    d.arrow((434, 345), (454, 345))
    d.box(456, 326, 256, 38, "`Hello. How can I help you today?`", tone="green", size=12)
    d.text(168, 384, "A list", size=12)
    d.text(282, 384, "First dict", size=12)
    d.text(384, 384, "The text", size=12)
    return d


@diagram("day-06-*", "### JSON")
def json_loads():
    d = D("json-loads", 720, 400, "raw is one string of JSON text. json.loads(raw) parses it into a Python dictionary: city is Pune, temp_c is 29.5, is_raining is False and alerts is None. The JSON false became the Python False and null became None. data[\"temp_c\"] gives 29.5.")
    d.title("`json.loads()` turns text into a dictionary")
    d.text(360, 64, "`raw`: one long string of text", size=14)
    d.box(20, 78, 680, 44, "`'{\"city\": \"Pune\", \"temp_c\": 29.5, \"is_raining\": false, \"alerts\": null}'`", tone="blue", size=13)
    d.arrow((360, 124), (360, 168))
    d.text(376, 146, "`data = json.loads(raw)`", size=14, anchor="start")
    rows = [('"city"', "'Pune'", None), ('"temp_c"', "29.5", None),
            ('"is_raining"', "False", "`false` became `False`"), ('"alerts"', "None", "`null` became `None`")]
    d.text(136, 196, "`data`", size=14, anchor="end")
    for i, (k, v, note) in enumerate(rows):
        y = 174 + i * 44
        d.box(150, y, 170, 44, f"`{k}`", r=0, size=14)
        d.box(320, y, 150, 44, f"`{v}`", r=0, tone="yellow" if note else None, size=14)
        if note:
            d.text(490, y + 22, note, size=13, anchor="start")
    d.text(360, 378, '`data["temp_c"]` gives `29.5`', size=13)
    return d


@diagram("day-06-*", "## 7. Sets")
def set_unique():
    d = D("set-unique", 720, 290, "tags is written with five items: python, ai, python, coding and ai. The second python and the second ai are duplicates and are dropped, so the set holds three items, python, ai and coding, and len(tags) is 3.")
    d.title("A set keeps one copy of each item")
    d.text(360, 64, '`tags = {"python", "ai", "python", "coding", "ai"}`', size=14)
    for i, w in enumerate(["python", "ai", "python", "coding", "ai"]):
        dup = i in (2, 4)
        d.box(85 + i * 110, 84, 100, 42, f'`"{w}"`', dashed=dup, tone="red" if dup else None, size=14)
        if dup:
            d.text(135 + i * 110, 142, "Duplicate", size=12)
    d.arrow((360, 156), (360, 184))
    d.box(190, 188, 340, 54, '`"python"`    `"ai"`    `"coding"`', r=27, tone="green", size=15)
    d.text(360, 268, "`len(tags)` is `3`. A set has no positions, so no `tags[0]`", size=13)
    return d


@diagram("day-06-*", "## 9. Combined Example: An Expense Analyzer")
def group_by_category():
    d = D("group-by-category", 720, 380, "The five expenses: Zomato food 450, Uber travel 230, Swiggy food 380, Netflix media 199 and Metro travel 60. Each amount is added to the total for its category: food 450 + 380 = 830, travel 230 + 60 = 290 and media 199. by_category ends as food 830, travel 290 and media 199.")
    d.title("Add up the amounts for each category")
    recs = [("Zomato", "food", 450), ("Uber", "travel", 230), ("Swiggy", "food", 380), ("Netflix", "media", 199), ("Metro", "travel", 60)]
    tones = {"food": "yellow", "travel": "orange", "media": "purple"}
    d.text(155, 64, "`expenses`", size=14)
    d.text(580, 64, "`by_category`", size=14)
    ends = {"food": [104, 120], "travel": [204, 220], "media": [312]}
    for i, (item, cat, amt) in enumerate(recs):
        y = 80 + i * 52
        d.box(30, y, 100, 40, f'`"{item}"`', r=0, size=13)
        d.box(130, y, 90, 40, f'`"{cat}"`', r=0, size=13, tone=tones[cat])
        d.box(220, y, 60, 40, f"`{amt}`", r=0, size=13)
        d.arrow((284, y + 20), (466, ends[cat].pop(0)))
    for cat, calc, y in (("food", "`450 + 380` = `830`", 80), ("travel", "`230 + 60` = `290`", 180), ("media", "`199`", 280)):
        d.box(470, y, 220, 64, f'`"{cat}"`\n{calc}', tone=tones[cat], size=14)
    d.text(360, 362, "`by_category` is `{'food': 830, 'travel': 290, 'media': 199}`", size=13)
    return d


# ------------------------------------------------------------------ Day 7
@diagram("day-07-*", "## 1. Week 1 on One Page")
def week1_map():
    d = D("week1-map", 720, 400, 'Week 1 summarised as six topics, each with its core syntax. Day 1, names and output: name = value binds a name to an object, and print(f"{name}") displays it. Day 2, types and input: int, float, str and bool, and input() returns a str that int() or float() converts. Day 3, conditions: if, elif and else, where only the first true branch runs. Day 4, loops: for item in iterable, and while condition. Day 5, sequences: list is ordered and mutable, tuple is ordered and immutable, indexes start at 0. Day 6, mappings and sets: dict maps keys to values, set holds unique items. The topics are grouped as values, control flow and collections.')
    d.title("Week 1: core syntax")
    items = [(1, "Names and output", ["`name = value`", '`print(f"{name}")`'], "blue"),
             (2, "Types and input", ["`int float str bool`", "`int(input())`"], "blue"),
             (3, "Conditions", ["`if` / `elif` / `else`", "first true branch runs"], "orange"),
             (4, "Loops", ["`for item in iterable:`", "`while condition:`"], "orange"),
             (5, "Sequences", ["`list`: mutable", "`tuple`: immutable"], "purple"),
             (6, "Mappings and sets", ["`dict`: key -> value", "`set`: unique items"], "purple")]
    for i, (n, topic, code, tone) in enumerate(items):
        x, y = 15 + (i % 3) * 235, 56 + (i // 3) * 134
        d.box(x, y, 220, 118, None, tone=tone)
        d.text(x + 110, y + 20, f"Day {n}", size=14)
        d.text(x + 110, y + 44, topic, size=14)
        d.text(x + 110, y + 74, code[0], size=13)
        d.text(x + 110, y + 98, code[1], size=13)
    for i, (tone, lab) in enumerate((("blue", "Values"), ("orange", "Control flow"), ("purple", "Collections"))):
        x = 150 + i * 160
        d.box(x, 344, 22, 18, None, tone=tone, r=2)
        d.text(x + 30, 353, lab, size=13, anchor="start")
    return d


@diagram("day-07-*", "## 2. Everything in One Program")
def food_app_flow():
    d = D("food-app-flow", 720, 450, 'Control flow of the order-entry program. Inside while True (Day 4) it prints the menu, reads choice with input().strip().lower() (Day 2) and checks choice == "done" (Day 3). If not done and choice is in menu (Day 6), it runs cart.append(choice) (Day 5) and loops again. On done, break leaves the loop: if cart (Day 3), it adds up total (Day 4), applies total *= 0.9 when total >= 300 (Day 2) and prints the total. In the sample run the user adds wrap twice, so the total of 300 becomes 270.0 and the program prints 2 items. Total: Rs. 270.00.')
    d.title("Control flow of the order-entry program")
    d.box(20, 50, 410, 370, None, dashed=True)
    d.text(36, 68, "`while True:`  Day 4", size=13, anchor="start")
    d.box(80, 84, 280, 38, "Print the menu", size=13)
    d.text(368, 103, "Day 4, 6", size=12, anchor="start")
    d.arrow((220, 124), (220, 140))
    d.box(80, 142, 280, 38, "`choice = input().strip().lower()`", tone="blue", size=12)
    d.text(368, 161, "Day 2", size=12, anchor="start")
    d.arrow((220, 182), (220, 196))
    d.diamond(220, 226, 220, 56, '`choice == "done"`', size=13)
    d.text(300, 262, "Day 3", size=12, anchor="start")
    d.arrow((330, 226), (488, 226))
    d.text(380, 212, "yes: `break`", size=12)
    d.arrow((220, 254), (220, 276))
    d.text(232, 265, "no", size=12, anchor="start")
    d.diamond(220, 306, 220, 56, "`choice in menu`", size=13)
    d.text(340, 306, "Day 6", size=12, anchor="start")
    d.arrow((220, 334), (220, 360))
    d.text(232, 347, "yes", size=12, anchor="start")
    d.box(80, 362, 280, 38, "`cart.append(choice)`", size=13)
    d.text(368, 381, "Day 5", size=12, anchor="start")
    d.line((110, 306), (50, 306))
    d.text(80, 294, "no", size=12)
    d.line((80, 381), (50, 381), (50, 103))
    d.arrow((50, 103), (78, 103))
    # after the loop
    d.box(490, 58, 210, 120, "Sample run\n`wrap`, `Wrap`, `done`\n`cart = ['wrap', 'wrap']`\n`total`: `300` then `270.0`", tone="yellow", size=12)
    steps = [("`if cart:`  (Day 3)", None, None), ("`total += menu[item]`", "Day 4", None),
             ("`total >= 300`: `*= 0.9`", "Day 2", None), ("`2 items. Total: Rs. 270.00`", "Day 1", "green")]
    for i, (s, tag, tone) in enumerate(steps):
        y = 206 + i * 62
        d.box(490, y, 210, 40, s, tone=tone, size=12)
        if tag:
            d.text(484, y + 20, tag, size=11, anchor="end")
        if i < 3:
            d.arrow((595, y + 42), (595, y + 60))
    return d


@diagram("day-07-*", "## 3. Exceptions and Tracebacks")
def crash_stops():
    d = D("crash-stops", 720, 350, "shop.py runs from the top. Lines 1 to 6 run normally and line 2 prints Shop calculator. Line 7, total = price * qty, raises a TypeError, so the program stops there. Line 8, print(total), never runs.")
    d.title("Python stops at the failing line")
    lines = ["# Simple shop calculator", 'print("Shop calculator")', "", 'price = "500"', 'qty = "2"', "",
             "total = price * qty", "print(total)"]
    top, h = 58, 34
    d.box(30, top, 300, 6 * h, None, tone="green")
    d.box(30, top + 6 * h, 300, h, None, tone="red")
    d.box(30, top + 7 * h, 300, h, None, dashed=True)
    for i, s in enumerate(lines):
        y = top + i * h + h / 2
        d.text(48, y, f"`{i + 1}`", size=13)
        if s:
            d.text(68, y, f"`{s}`", size=14, anchor="start")
    d.bracket(342, top + 4, top + 6 * h - 4, label="Lines 1 to 6 run.\nLine 2 prints\n`Shop calculator`", size=13)
    d.text(368, top + 6.5 * h, "Line 7 raises a `TypeError`:\nthe program stops here", size=13, anchor="start")
    d.text(368, top + 7.5 * h + 4, "Line 8 never runs", size=13, anchor="start")
    return d


@diagram("day-07-*", "### `SyntaxError` versus runtime exceptions")
def parse_then_run():
    d = D("parse-then-run", 720, 300, "Python works in two stages. A file with a syntax error, such as for i in range(3) without its colon, fails at the parsing stage with a SyntaxError, so nothing runs and there is no output. shop.py passes parsing, then runs: lines 1 to 6 run and print Shop calculator, and line 7 raises a TypeError.")
    d.title("Two stages: check the grammar, then run")
    d.text(265, 72, "1. Parsing", size=14)
    d.text(465, 72, "2. Execution", size=14)
    d.text(640, 72, "Output", size=14)
    rows = [("Syntax error\n`for i in range(3)`", ("`SyntaxError`\nfound", "red", False), ("Nothing runs", None, True), ("No output", None, True)),
            ("Runtime error\n`shop.py`", ("Grammar OK", "green", False), ("Lines 1 to 6 run,\nline 7 raises\n`TypeError`", None, False), ("`Shop calculator`", "green", False))]
    for r, (label, parse, run, out) in enumerate(rows):
        y = 90 + r * 96
        d.text(95, y + 35, label, size=13)
        d.box(190, y, 150, 70, parse[0], tone=parse[1], size=13)
        d.box(380, y, 170, 70, run[0], dashed=run[2], size=13)
        d.box(580, y, 125, 70, out[0], tone=out[1], dashed=out[2], size=13)
        d.arrow((342, y + 35), (378, y + 35), dashed=r == 0)
        d.arrow((552, y + 35), (578, y + 35), dashed=r == 0)
    d.text(360, 282, "A `SyntaxError` means no line runs, not even line 1", size=13)
    return d


@diagram("day-07-*", "## 4. Common Exception Types")
def error_types():
    d = D("error-types", 720, 395, 'Four runtime exceptions. IndexError: scores holds 90, 85 and 77 at indexes 0 to 2, so scores[3] is past the end. KeyError: user has the key "name", so user["Name"] with a capital N is not found. TypeError: "Age: " + 5 applies + to a str and an int, which is not supported. ValueError: int("12.5") receives a str, the correct type, but its content is not an integer.')
    d.title("Four common runtime exceptions")
    # IndexError
    px, py = 15, 52
    d.box(px, py, 340, 160, None, dashed=True)
    d.box(px + 12, py + 12, 130, 30, "`IndexError`", tone="red", r=15, size=14)
    d.text(px + 156, py + 27, "`scores[3]`", size=14, anchor="start")
    for i, v in enumerate((90, 85, 77)):
        d.text(px + 70 + i * 60, py + 60, f"`{i}`", size=12)
        d.box(px + 40 + i * 60, py + 72, 60, 40, f"`{v}`", r=0, tone="blue", size=14)
    d.text(px + 250, py + 60, "`3`", size=12)
    d.box(px + 220, py + 72, 60, 40, "`?`", r=0, dashed=True, tone="red", size=14)
    d.text(px + 170, py + 136, "Indexes stop at 2", size=13)
    # KeyError
    px, py = 365, 52
    d.box(px, py, 340, 160, None, dashed=True)
    d.box(px + 12, py + 12, 120, 30, "`KeyError`", tone="red", r=15, size=14)
    d.text(px + 146, py + 27, '`user["Name"]`', size=14, anchor="start")
    d.box(px + 30, py + 60, 90, 34, '`"name"`', tone="blue", size=14)
    d.arrow((px + 122, py + 77), (px + 166, py + 77))
    d.box(px + 170, py + 60, 90, 34, '`"Riya"`', size=14)
    d.box(px + 30, py + 102, 90, 30, '`"Name"`', dashed=True, tone="red", size=14)
    d.text(px + 134, py + 117, "Not a key", size=13, anchor="start")
    d.text(px + 170, py + 146, "Keys are case-sensitive", size=13)
    # TypeError
    px, py = 15, 222
    d.box(px, py, 340, 160, None, dashed=True)
    d.box(px + 12, py + 12, 130, 30, "`TypeError`", tone="red", r=15, size=14)
    d.text(px + 156, py + 27, '`"Age: " + 5`', size=14, anchor="start")
    d.box(px + 50, py + 64, 100, 40, '`"Age: "`', tone="blue", size=14)
    d.text(px + 170, py + 84, "`+`", size=17)
    d.box(px + 190, py + 64, 60, 40, "`5`", tone="blue", size=14)
    d.text(px + 100, py + 120, "`str`", size=13)
    d.text(px + 220, py + 120, "`int`", size=13)
    d.text(px + 170, py + 144, "`+` is not defined for `str` and `int`", size=13)
    # ValueError
    px, py = 365, 222
    d.box(px, py, 340, 160, None, dashed=True)
    d.box(px + 12, py + 12, 130, 30, "`ValueError`", tone="red", r=15, size=14)
    d.text(px + 156, py + 27, '`int("12.5")`', size=14, anchor="start")
    d.box(px + 30, py + 64, 90, 40, '`"12.5"`', tone="blue", size=14)
    d.arrow((px + 122, py + 84), (px + 150, py + 84))
    d.box(px + 152, py + 64, 70, 40, "`int()`", size=14)
    d.arrow((px + 224, py + 84), (px + 252, py + 84))
    d.box(px + 254, py + 64, 60, 40, "`?`", dashed=True, tone="red", size=14)
    d.text(px + 170, py + 132, "Correct type (`str`), but the\ncontent is not an integer", size=13)
    return d


@diagram("day-07-*", "### Step 3: Inspect the values")
def debug_print_trace():
    d = D("debug-print-trace", 720, 320, "The debug print inside the loop over prices [500, \"250\", 120]. Pass 1: price is 500, an int, and total goes from 0 to 500. Pass 2: price shows as '250' with quotes, a str, and total += price raises a TypeError. Pass 3 never runs. The !r flag makes the quotes visible.")
    d.title("Print debugging shows the real values")
    d.text(360, 60, '`prices = [500, "250", 120]`', size=15)
    rows = [["Pass 1", "Pass 2"], ["`500`", "`'250'`"], ["`int`", "`str`"], ["`0`", "`500`"], ["`500`", "`TypeError`"]]
    tones = {(1, 1): "yellow", (2, 1): "yellow", (4, 0): "green", (4, 1): "red"}
    d.grid(210, 78, rows, 160, 40, size=14, tones=tones)
    d.box(530, 78, 160, 40, "Pass 3", r=0, size=14)
    d.box(530, 118, 160, 160, "Never runs", r=0, dashed=True, size=14)
    for i, lab in enumerate(("", "`price` with `!r`", "`type(price)`", "`total` before", "`total += price`")):
        if lab:
            d.text(196, 98 + i * 40, lab, size=14, anchor="end")
    d.text(360, 302, "`!r` shows the quotes: `'250'` is text, not a number", size=13)
    return d
