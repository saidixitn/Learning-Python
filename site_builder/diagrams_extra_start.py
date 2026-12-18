from site_builder.diagrams import D, diagram

# Diagrams for the Start Here page (start-here/lesson.md), for a reader who has never programmed.
# Each diagram shows what Python actually does (names, objects, scopes, modules), not an analogy.
# Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output,
# correct; yellow = the one thing to look at; red = errors, wrong, removed; purple = types and
# structure; orange = a step or action; gray = neutral containers. At most 3 tones per diagram.
# Every name and number drawn here comes from the page's own code and output.

PAGE = "start-here"


# ------------------------------------------------------------------ 1. program
@diagram(PAGE, "## 1. What Is a Program?")
def program_recipe():
    d = D("start-program-recipe", 720, 330, 'A program runs its statements in order, top to bottom. Statement 1, subtotal = 1200, makes the name subtotal refer to 1200. Statement 2, gst = subtotal * 0.18, uses that value and makes gst refer to 216.0. Statement 3, print("Total:", subtotal + gst), writes Total: 1416.0 to the output. Statement 2 depends on statement 1, so the order matters.')
    d.title("A program runs its statements in order")
    d.text(190, 66, "Statements, top to bottom", size=14)
    d.text(540, 66, "Effect", size=14)
    rows = [("`subtotal = 1200`", "`subtotal` refers to `1200`", None),
            ("`gst = subtotal * 0.18`", "`gst` refers to `216.0`", None),
            ('`print("Total:", subtotal + gst)`', None, "`Total: 1416.0`")]
    for i, (code, effect, out) in enumerate(rows):
        y = 84 + i * 66
        d.circle(28, y + 24, 14, str(i + 1), tone="orange", size=13)
        d.box(50, y, 300, 48, code, tone="blue", size=14)
        d.arrow((354, y + 24), (396, y + 24))
        if effect:
            d.text(404, y + 24, effect, size=13, anchor="start")
        else:
            d.text(404, y + 24, "Output:", size=13, anchor="start")
            d.box(490, y + 4, 200, 40, out, tone="green", size=14)
        if i < 2:
            d.arrow((200, y + 50), (200, y + 64))
    d.text(360, 298, "Statement 2 uses the result of statement 1, so the order matters", size=13)
    return d


# ------------------------------------------------------------------ 3. interpreter
@diagram(PAGE, "## 3. How Python Runs Your Code")
def code_interpreter_output():
    d = D("start-interpreter", 720, 400, 'Top: your code, three print lines, goes into the Python interpreter, which compiles it to bytecode and executes it statement by statement, top to bottom, producing the output Line 1 runs first, Line 2 runs second, Line 3 runs last. Bottom: when line 2, print(step_two), uses an undefined name, line 1 has already run and printed Step 1, line 2 raises a NameError that stops the program, and line 3, print("Step 3"), never runs.')
    d.title("Code in, the interpreter runs it, output out")
    d.text(130, 66, "Your code", size=14)
    d.box(20, 82, 220, 110, None, tone="blue")
    for i, w in enumerate(("first", "second", "last")):
        d.text(30, 106 + i * 30, f'`print("Line {i + 1} runs {w}")`', size=13, anchor="start")
    d.arrow((244, 137), (284, 137))
    d.box(288, 92, 150, 90, "Python\ninterpreter", size=15)
    d.text(363, 206, "Compiles to bytecode,\nthen runs it in order", size=12)
    d.arrow((442, 137), (482, 137))
    d.text(595, 66, "Output", size=14)
    d.box(486, 82, 220, 110, None, tone="green")
    for i, w in enumerate(("first", "second", "last")):
        d.text(498, 106 + i * 30, f"`Line {i + 1} runs {w}`", size=13, anchor="start")
    d.line((20, 238), (700, 238), dashed=True)
    d.text(360, 262, "If line 2 raises an exception", size=14)
    rows = [('`print("Step 1")`', "green", "Runs: prints `Step 1`"),
            ("`print(step_two)`", "red", "Stops: `NameError`"),
            ('`print("Step 3")`', None, "Never runs")]
    for i, (code, tone, note) in enumerate(rows):
        x = 20 + i * 232
        d.box(x, 282, 214, 44, code, tone=tone, dashed=tone is None, size=14)
        d.text(x + 107, 346, note, size=13)
        if i < 2:
            d.arrow((x + 216, 304), (x + 230, 304))
    d.text(360, 380, "Lines above the error have already run", size=13)
    return d


# ------------------------------------------------------------------ 4. where
@diagram(PAGE, "## 4. Where You Write and Run Code")
def where_code_runs():
    d = D("start-where-code-runs", 720, 380, "Two places to run Python. On this website: an example in the page with a Run button; pressing Run shows the output under it, with nothing to install. On your computer: you write hello.py in a code editor such as VS Code, then type python hello.py in the terminal (python3 on macOS), and the output appears in the terminal.")
    d.title("Two places to run the same Python")
    d.line((360, 56), (360, 366), dashed=True)
    # website
    d.text(180, 74, "On this website", size=15)
    d.box(30, 96, 300, 96, None)
    d.text(46, 124, '`print("Hello, Riya")`', size=14, anchor="start")
    d.box(240, 150, 74, 30, "Run", r=15, tone="orange", size=13)
    d.arrow((180, 196), (180, 232))
    d.box(30, 236, 300, 50, "`Hello, Riya`", tone="green", size=15)
    d.text(180, 320, "Nothing to install", size=13)
    # computer
    d.text(540, 74, "On your computer", size=15)
    d.box(390, 96, 300, 76, None)
    d.text(402, 112, "Editor (VS Code): `hello.py`", size=12, anchor="start")
    d.text(402, 146, '`print("Hello, Riya")`', size=14, anchor="start")
    d.arrow((540, 176), (540, 196))
    d.box(390, 200, 300, 104, None, tone="gray")
    d.text(402, 218, "Terminal", size=12, anchor="start")
    d.box(402, 232, 276, 30, "`python hello.py`", tone="orange", size=14)
    d.text(414, 284, "`Hello, Riya`", size=14, anchor="start")
    d.text(540, 326, "On macOS: `python3 hello.py`", size=13)
    d.text(540, 352, "Setup steps: SETUP.md", size=13)
    return d


# ------------------------------------------------------------------ 6. types
@diagram(PAGE, "## 6. Values and Types")
def value_types():
    d = D("start-value-types", 720, 360, 'Each value has a type. 24 is an int, a whole number. 99.5 is a float, a number with a decimal point. "Riya" is a str, text. True is a bool, a truth value: True or False. Collections hold many values: ["rice", "dal", "milk"] is a list, an ordered sequence, and {"name": "Riya", "city": "Pune"} is a dict, a set of key-value pairs.')
    d.title("Every value has a type")
    items = [("`24`", "`int`", "Whole number"), ("`99.5`", "`float`", "Decimal number"),
             ('`"Riya"`', "`str`", "Text"), ("`True`", "`bool`", "True or False")]
    for i, (val, typ, note) in enumerate(items):
        x = 30 + i * 172
        d.box(x, 66, 140, 54, val, tone="blue", size=18)
        d.arrow((x + 70, 122), (x + 70, 142))
        d.box(x + 30, 144, 80, 34, typ, r=17, tone="purple", size=15)
        d.text(x + 70, 196, note, size=13)
    d.line((30, 224), (690, 224), dashed=True)
    d.text(360, 242, "Collections: many values", size=13)
    rows = [('`["rice", "dal", "milk"]`', "`list`", "Ordered"),
            ('`{"name": "Riya", "city": "Pune"}`', "`dict`", "Key-value pairs")]
    for i, (val, typ, note) in enumerate(rows):
        x = 30 + i * 345
        d.box(x, 262, 300, 46, val, tone="blue", size=13)
        d.box(x + 100, 316, 70, 30, typ, r=15, tone="purple", size=14)
        d.text(x + 182, 331, note, size=12, anchor="start")
    return d


# ------------------------------------------------------------------ 7. variables
@diagram(PAGE, "## 7. Variables: Names for Values")
def variable_label():
    d = D("start-variable-label", 720, 340, 'A variable is a name that refers to an object. Left: the namespace holds the names name, age and city, which refer to the objects "Riya", 24 and "Pune". Right: after age = 25, the name age refers to a new object, 25. The object 24 is not changed, and no name refers to it any more.')
    d.title("A variable is a name that refers to an object")
    d.text(90, 66, "Namespace", size=14)
    d.text(251, 66, "Objects", size=14)
    d.box(26, 82, 128, 200, None, tone="gray")
    rows = [("`name`", '`"Riya"`'), ("`age`", "`24`"), ("`city`", '`"Pune"`')]
    for i, (n, v) in enumerate(rows):
        y = 94 + i * 62
        d.box(40, y + 4, 100, 40, n, r=20, tone="blue", size=15)
        d.arrow((142, y + 24), (192, y + 24))
        d.box(196, y, 110, 48, v, size=16)
    d.text(180, 306, "Each name refers to one object", size=13)
    d.line((360, 56), (360, 326), dashed=True)
    d.text(540, 66, "Then `age = 25`", size=15)
    d.box(400, 170, 100, 40, "`age`", r=20, tone="blue", size=15)
    d.box(580, 104, 100, 48, "`24`", dashed=True, tone="red", size=16)
    d.box(580, 200, 100, 48, "`25`", tone="yellow", size=16)
    d.line((502, 182), (576, 132), dashed=True)
    d.arrow((502, 196), (576, 222))
    d.text(630, 176, "No name refers to it", size=11)
    d.text(540, 292, "`age` now refers to `25`;\nthe object `24` is unchanged", size=13)
    return d


# ------------------------------------------------------------------ 8. = and ==
@diagram(PAGE, "## 8. Calculations and Comparisons")
def assign_vs_compare():
    d = D("start-assign-vs-compare", 720, 290, "Left: quantity = 3 is an assignment that binds the name quantity to the object 3. Right: quantity == 3 is a comparison. Python looks up quantity, evaluates 3 == 3, and returns True without changing anything.")
    d.title("`=` assigns, `==` compares")
    d.line((360, 56), (360, 276), dashed=True)
    d.text(180, 78, "`quantity = 3`", size=19)
    d.box(40, 132, 130, 44, "`quantity`", r=22, tone="blue", size=15)
    d.arrow((172, 154), (228, 154))
    d.box(232, 130, 80, 48, "`3`", tone="yellow", size=18)
    d.text(180, 232, "Binds the name\n`quantity` to `3`", size=14)
    d.text(540, 78, "`quantity == 3`", size=19)
    d.arrow((540, 98), (540, 122))
    d.text(552, 110, "Look up `quantity`", size=12, anchor="start")
    d.box(470, 124, 140, 40, "`3 == 3`", size=16)
    d.arrow((540, 166), (540, 190))
    d.box(495, 192, 90, 40, "`True`", tone="green", size=16)
    d.text(540, 256, "Returns `True` or `False`", size=14)
    return d


# ------------------------------------------------------------------ 9. if
@diagram(PAGE, "## 9. Making Decisions: if, elif and else")
def if_fork():
    d = D("start-if-fork", 720, 420, "A flowchart for total = 650. The first condition, total >= 500, is True, so Python prints Free delivery and skips the other branches. If it were False, the next condition, total >= 300, would choose between Delivery fee: Rs. 20 and, through else, Delivery fee: Rs. 40. Every branch then continues to the unindented line, which prints Thank you for your order.")
    d.title("`if`: the first true condition wins")
    d.box(280, 52, 160, 36, "`total = 650`", r=18, tone="blue", size=15)
    d.arrow((360, 90), (360, 108))
    d.diamond(360, 146, 220, 72, "`total >= 500`", tone="yellow", size=15)
    d.line((250, 146), (130, 146))
    d.arrow((130, 146), (130, 232))
    d.text(190, 132, "`True`", size=13)
    d.box(30, 234, 200, 42, "`Free delivery`", tone="green", size=14)
    d.arrow((360, 182), (360, 204))
    d.text(372, 193, "`False`", size=12, anchor="start")
    d.diamond(360, 240, 220, 70, "`total >= 300`", size=15)
    d.arrow((360, 275), (360, 300))
    d.text(372, 288, "`True`", size=12, anchor="start")
    d.box(260, 302, 200, 42, "`Delivery fee: Rs. 20`", dashed=True, size=13)
    d.line((470, 240), (590, 240))
    d.arrow((590, 240), (590, 300))
    d.text(530, 226, "`else`", size=12)
    d.box(490, 302, 200, 42, "`Delivery fee: Rs. 40`", dashed=True, size=13)
    d.line((130, 278), (130, 380))
    d.line((360, 346), (360, 366))
    d.line((590, 346), (590, 366), (360, 366))
    d.arrow((130, 380), (226, 380))
    d.arrow((360, 366), (360, 372))
    d.box(230, 374, 260, 38, "`Thank you for your order`", tone="green", size=13)
    d.text(600, 140, "`650 >= 500`\nis `True`", size=13)
    return d


# ------------------------------------------------------------------ 10. loops
@diagram(PAGE, "## 10. Repeating: for and while Loops")
def loop_circle():
    d = D("start-loop-circle", 720, 350, 'A for loop over the list "Riya", "Asha", "Arjun". On each iteration it gets the next item, binds it to the name name, and runs the indented body, which prints Good morning, Riya, then Asha, then Arjun. When no items are left, the loop ends.')
    d.title("A `for` loop runs its body once per item")
    d.text(220, 66, "The list", size=13)
    for i, n in enumerate(("Riya", "Asha", "Arjun")):
        d.box(100 + i * 80, 80, 80, 38, f'`"{n}"`', r=0, tone="blue", size=13)
    d.box(100, 158, 240, 44, "1. Get the next item", tone="orange", size=13)
    d.box(100, 228, 240, 44, "2. Bind it to `name`", tone="orange", size=13)
    d.box(100, 298, 240, 44, '3. Run `print(f"... {name}")`', tone="orange", size=12)
    d.arrow((220, 120), (220, 156))
    d.arrow((220, 204), (220, 226))
    d.arrow((220, 274), (220, 296))
    d.line((100, 320), (72, 320), (72, 180))
    d.arrow((72, 180), (98, 180))
    d.text(64, 250, "Next\nitem", size=12, anchor="end")
    d.line((342, 180), (366, 180), (366, 140))
    d.arrow((366, 140), (388, 140))
    d.box(392, 120, 104, 40, "Loop ends", size=13)
    d.text(376, 196, "No items left", size=12, anchor="start")
    d.text(600, 206, "Output", size=13)
    for i, n in enumerate(("Riya", "Asha", "Arjun")):
        d.box(510, 222 + i * 40, 190, 36, f"`Good morning, {n}`", tone="green", size=13)
    d.arrow((342, 320), (506, 300), dashed=True)
    return d


# ------------------------------------------------------------------ 11. functions
@diagram(PAGE, "## 11. Functions: Named, Reusable Actions")
def function_machine():
    d = D("start-function-machine", 720, 310, "A function call. The caller runs price = add_gst(100) and passes the argument 100. Python creates a local scope for the call, binds the parameter amount to 100, and runs the body, return round(amount * 1.18, 2). The return value 118.0 goes back to the caller, where the name price is bound to it. The local scope exists only during the call.")
    d.title("A function call: argument in, return value out")
    d.text(120, 80, "Caller", size=13)
    d.box(20, 98, 200, 56, "`price = add_gst(100)`", tone="blue", size=14)
    d.arrow((222, 126), (296, 126))
    d.text(259, 112, "`100`", size=14)
    d.text(259, 142, "Argument", size=12)
    d.box(300, 66, 260, 150, None, tone="gray")
    d.text(430, 86, "Local scope of `add_gst`", size=13)
    d.box(318, 106, 224, 38, "`amount` refers to `100`", tone="yellow", size=13)
    d.text(430, 176, "`return round(amount * 1.18, 2)`", size=12)
    d.text(430, 236, "Exists only during the call", size=12)
    d.arrow((562, 141), (596, 141))
    d.box(600, 116, 100, 50, "`118.0`", tone="green", size=18)
    d.text(650, 184, "Return value", size=12)
    d.arrow((650, 198), (650, 278), (120, 278), (120, 158))
    d.text(385, 262, "Back in the caller: `price` refers to `118.0`", size=13)
    return d


# ------------------------------------------------------------------ 12. methods
@diagram(PAGE, "## 12. Methods and the Dot")
def method_dot():
    d = D("start-method-dot", 720, 300, 'Calling a method with the dot. name.upper(): on the string object "riya sharma", the method upper() returns a new string, "RIYA SHARMA", and name is unchanged. cart.append("milk"): on the list [\'rice\', \'dal\'], the method append changes the same list in place, so cart becomes [\'rice\', \'dal\', \'milk\'].')
    d.title("`object.method()`: call a method on an object")
    rows = [("`name`", "`.`", "`upper()`", '`"RIYA SHARMA"`', '`name` holds `"riya sharma"`', "New string; `name` is unchanged"),
            ("`cart`", "`.`", '`append("milk")`', "`['rice', 'dal', 'milk']`", "`cart` holds `['rice', 'dal']`", "Same list, changed in place")]
    for lab, x in (("Object", 75), ("Dot", 137), ("Method call", 239), ("Result", 534)):
        d.text(x, 78 if lab != "Dot" else 60, lab, size=13)
    d.line((137, 70), (137, 92))
    for i, (val, dot, meth, res, holds, note) in enumerate(rows):
        y = 96 + i * 104
        d.box(30, y, 90, 48, val, tone="blue", size=16, r=0)
        d.box(120, y, 34, 48, dot, tone="yellow", size=22, r=0)
        d.box(154, y, 170, 48, meth, tone="blue", size=15, r=0)
        d.text(30, y + 66, holds, size=12, anchor="start")
        d.arrow((330, y + 24), (380, y + 24))
        d.box(384, y, 300, 48, res, tone="green", size=14)
        d.text(534, y + 66, note, size=12)
    return d


# ------------------------------------------------------------------ 13. classes
@diagram(PAGE, "## 13. Objects and Classes")
def class_blueprint():
    d = D("start-class-blueprint", 720, 370, 'A class and its instances. The class MetroCard is an object that defines the method __init__. Calling MetroCard("Riya", 200) creates the instance riya_card, with the attributes owner = "Riya" and balance = 200. Calling MetroCard("Asha", 500) creates a separate instance, asha_card, with owner = "Asha" and balance = 500. The type of each instance is MetroCard.')
    d.title("A class and its instances")
    d.box(230, 56, 260, 96, None, tone="purple")
    d.text(360, 74, "Class", size=13)
    d.text(360, 100, "`MetroCard`", size=17)
    d.text(360, 128, "Defines `__init__`", size=13)
    cards = [(80, "`riya_card`", '`"Riya"`', "`200`", '`MetroCard("Riya", 200)`', 110),
             (420, "`asha_card`", '`"Asha"`', "`500`", '`MetroCard("Asha", 500)`', 610)]
    for x, name, owner, bal, call, lx in cards:
        d.arrow((360 + (x - 250) * 0.25, 154), (x + 110, 200))
        d.text(lx, 174, call, size=13)
        d.box(x, 204, 220, 104, None, tone="blue")
        d.text(x + 110, 222, "Instance", size=12)
        d.text(x + 110, 246, name, size=16)
        d.text(x + 110, 270, f"`owner` = {owner}", size=13)
        d.text(x + 110, 292, f"`balance` = {bal}", size=13)
    d.text(360, 340, "Each instance stores its own attributes;\n`type(riya_card)` is the class `MetroCard`", size=13)
    return d


# ------------------------------------------------------------------ 14. import
@diagram(PAGE, "## 14. Modules and import")
def import_toolbox():
    d = D("start-import-toolbox", 720, 340, "What import math leaves in your program. The name math in your program's namespace refers to a module object. The module object holds the attributes created when the module's code ran, such as sqrt, pi and ceil. The expression math.sqrt(16) looks up the attribute sqrt on the module and calls it, giving 4.0.")
    d.title("`import math` binds a name to a module object")
    d.text(155, 70, "Your program's namespace", size=13)
    d.box(30, 84, 250, 130, None, tone="gray")
    d.box(60, 104, 110, 40, "`math`", r=20, tone="blue", size=15)
    d.text(155, 180, "Bound by `import math`", size=12)
    d.arrow((172, 124), (396, 124))
    d.text(338, 110, "Refers to", size=12)
    d.text(545, 70, "Module object", size=13)
    d.box(400, 84, 290, 130, None, tone="purple")
    for i, t in enumerate(("sqrt", "pi", "ceil", "...")):
        d.box(418 + i * 66, 102, 58, 36, f"`{t}`", size=13, tone="yellow" if t == "sqrt" else None, dashed=(t == "..."))
    d.text(545, 180, "Attributes created when\nthe module's code ran", size=12)
    d.box(190, 262, 170, 42, "`math.sqrt(16)`", tone="yellow", size=14)
    d.arrow((300, 260), (444, 142), dashed=True)
    d.arrow((364, 283), (420, 283))
    d.box(424, 262, 90, 42, "`4.0`", tone="green", size=15)
    d.text(360, 326, "Look up `sqrt` on the module, then call it", size=13)
    return d


@diagram(PAGE, "### What happens when you import")
def import_steps():
    d = D("start-import-steps", 720, 360, "What import math does, in four steps. Step 1, check the cache: if math is already in sys.modules, reuse it and go to step 4. Step 2, find the module: Python checks the modules built into the interpreter, then each folder in sys.path in order: the script's folder, the standard library, then site-packages. Step 3, run it once: create the module object, add it to sys.modules, and run the module's code from top to bottom. Step 4, bind the name: assign the module object to the name math in your namespace. Then math.sqrt(16) gives 4.0. Because the script's folder is searched first, a file named random.py there hides the standard random module.")
    d.title("What `import math` does")
    steps = [("1. Check cache", "Is `math` in\n`sys.modules`?\nYes: reuse it\nand go to step 4"),
             ("2. Find", "Built-in modules,\nthen each folder\nin `sys.path`:\nscript's folder,\nstandard library,\n`site-packages`"),
             ("3. Run once", "Create the\nmodule object,\nadd it to\n`sys.modules`,\nrun its code"),
             ("4. Bind name", "Assign the\nmodule object\nto the name `math`\nin your namespace")]
    for i, (head, body) in enumerate(steps):
        x = 20 + i * 176
        d.box(x, 92, 160, 40, head, tone="orange", size=14)
        d.box(x, 132, 160, 132, body, size=12)
        if i < 3:
            d.arrow((x + 162, 112), (x + 174, 112))
    d.line((100, 90), (100, 76), (568, 76))
    d.arrow((568, 76), (628, 76), (628, 90))
    d.text(364, 64, "Already loaded", size=12)
    d.text(230, 316, "Your script's folder is searched first:\na file named `random.py` there\nhides the standard `random` module", size=12)
    d.arrow((628, 266), (600, 290))
    d.box(470, 292, 150, 40, "`math.sqrt(16)`", tone="blue", size=14)
    d.arrow((624, 312), (642, 312))
    d.box(646, 292, 60, 40, "`4.0`", tone="green", size=15)
    return d


@diagram(PAGE, "### Standard library, third-party and your own modules")
def module_sources():
    d = D("start-module-sources", 720, 380, "Modules come from three places, and all are imported the same way. The standard library, such as math, random and datetime, ships with Python and is stored in the standard library folder. Third-party libraries, such as pandas, numpy and requests, are installed from PyPI with pip into site-packages. Your own module, such as pricing.py, is a file you wrote, stored in your script's folder. All three are imported in your program, shop.py.")
    d.title("Where modules come from")
    cols = [(20, "Standard library", "Ships with Python", "Standard library folder", ("math", "random", "datetime")),
            (255, "Third-party library", "From PyPI, with pip", "Folder: `site-packages`", ("pandas", "numpy", "requests")),
            (490, "Your own module", "A file you wrote", "Your script's folder", ("pricing.py",))]
    for x, head, sub, where, mods in cols:
        d.text(x + 105, 66, head, size=14)
        d.text(x + 105, 88, sub, size=12)
        d.text(x + 105, 110, where, size=11)
        d.box(x, 126, 210, 150, None, tone="gray")
        for j, m in enumerate(mods):
            d.box(x + 30, 140 + j * 44, 150, 34, f"`{m}`", tone="purple", size=14)
        d.arrow((x + 105, 280), (x + 105 + (360 - x - 105) * 0.35, 312))
    d.box(230, 316, 260, 48, "`import ...` in `shop.py`", tone="blue", size=14)
    return d


# ------------------------------------------------------------------ 15. pip
@diagram(PAGE, "## 15. Libraries, Packages, pip and Virtual Environments")
def pip_venv():
    d = D("start-pip-venv", 720, 380, "pip installs packages from PyPI into one project's virtual environment. PyPI, at pypi.org, hosts packages such as requests, pandas and numpy. Running python -m pip install requests in the terminal, with project A's environment active, installs requests into project A's .venv folder, under site-packages. Project B has its own .venv with its own packages, so the two projects' versions never conflict.")
    d.title("pip installs packages into a `.venv`")
    d.text(130, 66, "PyPI (pypi.org)", size=14)
    d.box(30, 82, 200, 170, None, tone="gray")
    for j, m in enumerate(("requests", "pandas", "numpy")):
        d.box(55, 98 + j * 48, 150, 36, f"`{m}`", tone="purple", size=14)
    d.text(130, 274, "Public package\nrepository", size=12)
    d.box(246, 140, 226, 40, "`python -m pip install requests`", tone="orange", size=12)
    d.text(359, 122, "In the terminal", size=12)
    d.arrow((206, 116), (242, 146))
    d.arrow((476, 160), (496, 150))
    # projects
    for k, (label, libs) in enumerate((("Project A (active)", ("requests",)), ("Project B", ("pandas", "numpy")))):
        y = 66 + k * 160
        d.box(500, y, 200, 140, None)
        d.text(600, y + 18, label, size=13)
        d.box(516, y + 38, 168, 90, None, tone="gray", dashed=True)
        d.text(600, y + 54, "`.venv/.../site-packages`", size=12)
        for j, m in enumerate(libs):
            d.box(530 + j * 78, y + 74, 70 if len(libs) > 1 else 140, 34, f"`{m}`", tone="purple", size=12)
    d.text(260, 340, "Separate environments, so versions never conflict", size=13)
    return d


# ------------------------------------------------------------------ 16. traceback
@diagram(PAGE, "## 16. Errors Are Normal")
def traceback_bottom_up():
    d = D("start-traceback", 720, 340, "Read a traceback from the bottom up. 1, the last line: NameError: name 'totl' is not defined. Did you mean: 'total'? gives the exception type and message. 2, the line above shows the source line that failed, print(totl), with markers under totl. 3, the File line gives the line number, line 5. 4, the top line, Traceback (most recent call last), is a heading. The fix is print(total).")
    d.title("Read a traceback from the bottom up")
    lines = [("`Traceback (most recent call last):`", None, "4. Heading", 40),
             ('`  File ".../shop.py", line 5, in <module>`', None, "3. Which line", 40),
             ("`    print(totl)`\n`          ^^^^`", None, "2. The code", 56),
             ("`NameError: name 'totl' is not defined.`\n`Did you mean: 'total'?`", "red", "1. Start here", 60)]
    y = 64
    for i, (s, tone, note, h) in enumerate(lines):
        d.box(20, y, 450, h, None, tone=tone, r=0)
        d.text(32, y + h / 2, s, size=13, anchor="start")
        d.box(510, y + h / 2 - 17, 190, 34, note, tone="yellow" if i == 3 else None, size=13)
        d.line((472, y + h / 2), (506, y + h / 2), dashed=True)
        y += h
    d.arrow((490, 256), (490, 70))
    d.text(360, 300, "Fix:", size=14, anchor="end")
    d.box(372, 280, 160, 40, "`print(total)`", tone="green", size=14)
    return d


# ------------------------------------------------------------------ 17. full program
@diagram(PAGE, "## 17. Putting It Together: One Small Program")
def program_flow():
    d = D("start-program-flow", 720, 490, 'How the shopping program runs, top to bottom. import math imports the math module. def add_gst defines the function; its body does not run yet. prices holds 120, 45, 250 and 80. The for loop adds them, so total goes 120, 165, 415, 495. add_gst(495) returns 584.1, which is assigned to final. The first print shows Items: 4, total with GST: Rs. 584.1. The if checks 584.1 >= 500, which is True, so it prints Free delivery. math.ceil(4 / 3) rounds 1.33 up to 2, and the last print shows Boxes needed: 2.')
    d.title("The shopping program, step by step")
    d.text(170, 62, "Code, in order", size=13)
    d.text(520, 62, "What happens", size=13)
    rows = [("`import math`", "Import the `math` module", None),
            ("`def add_gst(amount):`", "Define the function; body not run yet", None),
            ("`prices = [120, 45, 250, 80]`", "A list of 4 prices", None),
            ("`for price in prices:`", "`total`: 120, 165, 415, then `495`", None),
            ("`final = add_gst(total)`", "`add_gst(495)` returns `584.1`", None),
            ('`print(f"Items: ...")`', None, "`Items: 4, total with GST: Rs. 584.1`"),
            ("`if final >= 500:`", "`584.1 >= 500` is `True`, so:", "`Free delivery`"),
            ("`boxes = math.ceil(len(prices) / 3)`", "`4 / 3` is 1.33, rounded up to `2`", None),
            ('`print(f"Boxes needed: {boxes}")`', None, "`Boxes needed: 2`")]
    for i, (code, note, out) in enumerate(rows):
        y = 80 + i * 42
        d.box(20, y, 300, 32, code, tone="blue", size=12)
        d.arrow((324, y + 16), (344, y + 16))
        if note:
            d.text(356, y + 16, note, size=12, anchor="start")
        if out:
            x = 560 if note else 348
            d.box(x, y, 700 - x, 32, out, tone="green", size=12)
        if i < len(rows) - 1:
            d.line((170, y + 32), (170, y + 42))
    d.text(360, 470, "The green boxes are the three lines of output", size=12)
    return d
