from site_builder.diagrams import D, diagram

# Diagrams for the Start Here page (start-here/lesson.md), for a reader who has never programmed.
# Colour meaning (see TONES in diagrams.py): blue = code, names, inputs; green = results, output,
# correct; yellow = the one thing to look at; red = errors, wrong, removed; purple = types and
# structure; orange = a step or action; gray = neutral containers. At most 3 tones per diagram.
# Every name and number drawn here comes from the page's own code and output.

PAGE = "start-here"


# ------------------------------------------------------------------ 1. program
@diagram(PAGE, "## 1. What Is a Program?")
def program_recipe():
    d = D("start-program-recipe", 720, 330, 'A program is like a recipe. On the left, a chai recipe has three steps: boil water, add tea leaves and milk, pour into a cup. On the right, the program has three matching lines: print("Boil water"), print("Add tea leaves and milk") and print("Pour into a cup"). Both are followed from top to bottom, exactly as written.')
    d.title("A program is a recipe for the computer")
    d.text(170, 70, "A recipe for a cook", size=14)
    d.text(520, 70, "A program for the computer", size=14)
    steps = [("1. Boil water", '`print("Boil water")`'),
             ("2. Add tea leaves\nand milk", '`print("Add tea leaves and milk")`'),
             ("3. Pour into a cup", '`print("Pour into a cup")`')]
    for i, (step, code) in enumerate(steps):
        y = 92 + i * 66
        d.box(60, y, 220, 52, step, tone="gray", size=14)
        d.arrow((284, y + 26), (346, y + 26), both=True)
        d.box(350, y, 340, 52, code, tone="blue", size=14)
    d.arrow((36, 96), (36, 284))
    d.text(360, 304, "Both are followed from top to bottom, exactly as written", size=14)
    return d


# ------------------------------------------------------------------ 3. interpreter
@diagram(PAGE, "## 3. How Python Runs Your Code")
def code_interpreter_output():
    d = D("start-interpreter", 720, 400, 'Top: your code, three print lines, goes into the Python interpreter, which reads it line by line, top to bottom, and produces the output Line 1 runs first, Line 2 runs second, Line 3 runs last. Bottom: when line 2, print(step_two), has a mistake, line 1 runs and prints Step 1, line 2 stops the program with a NameError, and line 3, print("Step 3"), never runs.')
    d.title("Code in, the interpreter runs it, output out")
    d.text(130, 66, "Your code", size=14)
    d.box(20, 82, 220, 110, None, tone="blue")
    for i, w in enumerate(("first", "second", "last")):
        d.text(30, 106 + i * 30, f'`print("Line {i + 1} runs {w}")`', size=13, anchor="start")
    d.arrow((244, 137), (284, 137))
    d.box(288, 92, 150, 90, "Python\ninterpreter", size=15)
    d.text(363, 204, "Reads one line,\ndoes it, then the next", size=12)
    d.arrow((442, 137), (482, 137))
    d.text(595, 66, "Output", size=14)
    d.box(486, 82, 220, 110, None, tone="green")
    for i, w in enumerate(("first", "second", "last")):
        d.text(498, 106 + i * 30, f"`Line {i + 1} runs {w}`", size=13, anchor="start")
    d.line((20, 238), (700, 238), dashed=True)
    d.text(360, 262, "If line 2 has a mistake", size=14)
    rows = [('`print("Step 1")`', "green", "Runs: prints `Step 1`"),
            ("`print(step_two)`", "red", "Stops: `NameError`"),
            ('`print("Step 3")`', None, "Never runs")]
    for i, (code, tone, note) in enumerate(rows):
        x = 20 + i * 232
        d.box(x, 282, 214, 44, code, tone=tone, dashed=tone is None, size=14)
        d.text(x + 107, 346, note, size=13)
        if i < 2:
            d.arrow((x + 216, 304), (x + 230, 304))
    d.text(360, 380, "Lines above the mistake have already run", size=13)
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
    d = D("start-value-types", 720, 360, 'Each value has a type. 24 is an int, a whole number. 99.5 is a float, a number with a decimal point. "Riya" is a str, text. True is a bool, yes or no. ["rice", "dal", "milk"] is a list, an ordered collection. {"name": "Riya", "city": "Pune"} is a dict, values stored under keys.')
    d.title("Every value has a type")
    items = [("`24`", "`int`", "Whole number"), ("`99.5`", "`float`", "Decimal number"),
             ('`"Riya"`', "`str`", "Text"), ("`True`", "`bool`", "Yes or no")]
    for i, (val, typ, note) in enumerate(items):
        x = 30 + i * 172
        d.box(x, 66, 140, 54, val, tone="blue", size=18)
        d.arrow((x + 70, 122), (x + 70, 142))
        d.box(x + 30, 144, 80, 34, typ, r=17, tone="purple", size=15)
        d.text(x + 70, 196, note, size=13)
    d.line((30, 224), (690, 224), dashed=True)
    d.text(360, 242, "Many values at once", size=13)
    rows = [('`["rice", "dal", "milk"]`', "`list`", "In order"),
            ('`{"name": "Riya", "city": "Pune"}`', "`dict`", "Under keys")]
    for i, (val, typ, note) in enumerate(rows):
        x = 30 + i * 345
        d.box(x, 262, 300, 46, val, tone="blue", size=13)
        d.box(x + 100, 316, 70, 30, typ, r=15, tone="purple", size=14)
        d.text(x + 182, 331, note, size=12, anchor="start")
    return d


# ------------------------------------------------------------------ 7. variables
@diagram(PAGE, "## 7. Variables: Names for Values")
def variable_label():
    d = D("start-variable-label", 720, 330, 'A variable is a label on a value. name points to "Riya", age points to 24 and city points to "Pune". Then age = 25 moves the label age to the new value 25, and the old value 24 is forgotten.')
    d.title("A variable is a label stuck on a value")
    rows = [("`name`", '`"Riya"`'), ("`age`", "`24`"), ("`city`", '`"Pune"`')]
    for i, (n, v) in enumerate(rows):
        y = 72 + i * 64
        d.box(40, y + 4, 100, 40, n, r=20, tone="blue", size=15)
        d.arrow((142, y + 24), (192, y + 24))
        d.box(196, y, 110, 48, v, size=16)
    d.line((360, 60), (360, 316), dashed=True)
    d.text(540, 72, "Then `age = 25`", size=15)
    d.box(400, 170, 100, 40, "`age`", r=20, tone="blue", size=15)
    d.box(580, 104, 100, 48, "`24`", dashed=True, tone="red", size=16)
    d.box(580, 200, 100, 48, "`25`", tone="yellow", size=16)
    d.line((502, 182), (576, 132), dashed=True)
    d.arrow((502, 196), (576, 222))
    d.text(630, 172, "Forgotten", size=12)
    d.text(540, 286, "`=` means store, not equals", size=14)
    return d


# ------------------------------------------------------------------ 8. = and ==
@diagram(PAGE, "## 8. Calculations and Comparisons")
def assign_vs_compare():
    d = D("start-assign-vs-compare", 720, 290, "Left: quantity = 3 stores the value 3 under the name quantity. Right: quantity == 3 asks a question. Python looks up quantity, compares 3 == 3, and answers True without changing anything.")
    d.title("One `=` stores, two `==` ask")
    d.line((360, 56), (360, 276), dashed=True)
    d.text(180, 78, "`quantity = 3`", size=19)
    d.box(40, 132, 130, 44, "`quantity`", r=22, tone="blue", size=15)
    d.arrow((172, 154), (228, 154))
    d.box(232, 130, 80, 48, "`3`", tone="yellow", size=18)
    d.text(180, 232, "Stores `3` under\nthe name `quantity`", size=14)
    d.text(540, 78, "`quantity == 3`", size=19)
    d.arrow((540, 98), (540, 122))
    d.text(552, 110, "Look up `quantity`", size=12, anchor="start")
    d.box(470, 124, 140, 40, "`3 == 3`", size=16)
    d.arrow((540, 166), (540, 190))
    d.box(495, 192, 90, 40, "`True`", tone="green", size=16)
    d.text(540, 256, "Answers `True` or `False`", size=14)
    return d


# ------------------------------------------------------------------ 9. if
@diagram(PAGE, "## 9. Making Decisions: if, elif and else")
def if_fork():
    d = D("start-if-fork", 720, 420, "A fork in the road for total = 650. The first question, total >= 500, is True, so Python prints Free delivery and skips the rest. If it were False, the next question, total >= 300, would decide between Delivery fee: Rs. 20 and, through else, Delivery fee: Rs. 40. Every road then joins and prints Thank you for your order.")
    d.title("`if` takes the first road that matches")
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
    d = D("start-loop-circle", 720, 350, 'The for loop goes round once for each name in the list "Riya", "Asha", "Arjun". Each time round, it takes the next name, stores it in name, and runs the indented line, which prints Good morning, Riya, then Asha, then Arjun. When no names are left, the loop ends.')
    d.title("A loop goes round once for each item")
    d.text(220, 66, "The list", size=13)
    for i, n in enumerate(("Riya", "Asha", "Arjun")):
        d.box(100 + i * 80, 80, 80, 38, f'`"{n}"`', r=0, tone="blue", size=13)
    d.box(100, 158, 240, 44, "1. Take the next name", tone="orange", size=13)
    d.box(100, 228, 240, 44, "2. Store it in `name`", tone="orange", size=13)
    d.box(100, 298, 240, 44, '3. Run `print(f"... {name}")`', tone="orange", size=12)
    d.arrow((220, 120), (220, 156))
    d.arrow((220, 204), (220, 226))
    d.arrow((220, 274), (220, 296))
    d.line((100, 320), (72, 320), (72, 180))
    d.arrow((72, 180), (98, 180))
    d.text(64, 250, "Again", size=12, anchor="end")
    d.line((342, 180), (366, 180), (366, 140))
    d.arrow((366, 140), (388, 140))
    d.box(392, 120, 104, 40, "Loop ends", size=13)
    d.text(376, 196, "No names left", size=12, anchor="start")
    d.text(600, 206, "Output", size=13)
    for i, n in enumerate(("Riya", "Asha", "Arjun")):
        d.box(510, 222 + i * 40, 190, 36, f"`Good morning, {n}`", tone="green", size=13)
    d.arrow((342, 320), (506, 300), dashed=True)
    return d


# ------------------------------------------------------------------ 11. functions
@diagram(PAGE, "## 11. Functions: Named, Reusable Actions")
def function_machine():
    d = D("start-function-machine", 720, 320, "A function is a machine. The argument 100 goes into add_gst. Inside, the parameter amount holds 100 and the body runs return round(amount * 1.18, 2). The return value 118.0 comes out, and add_gst(100) is replaced by 118.0.")
    d.title("A function: values in, a result out")
    d.text(360, 66, "`add_gst(100)`", size=17)
    d.box(30, 136, 100, 52, "`100`", tone="blue", size=18)
    d.text(80, 210, "Argument", size=13)
    d.arrow((134, 162), (190, 162))
    d.box(194, 100, 330, 128, None, tone="gray")
    d.text(359, 120, "`def add_gst(amount):`", size=14)
    d.box(214, 140, 290, 34, "`amount` holds `100`", tone="yellow", size=13)
    d.text(359, 202, "`return round(amount * 1.18, 2)`", size=13)
    d.arrow((528, 162), (584, 162))
    d.box(588, 136, 104, 52, "`118.0`", tone="green", size=18)
    d.text(640, 210, "Return value", size=13)
    d.text(359, 252, "Parameter `amount` receives the argument", size=13)
    d.text(360, 292, "The call `add_gst(100)` is replaced by `118.0`", size=14)
    return d


# ------------------------------------------------------------------ 12. methods
@diagram(PAGE, "## 12. Methods and the Dot")
def method_dot():
    d = D("start-method-dot", 720, 300, 'The dot means "use the tool that belongs to this value". name.upper(): the value name, which is "riya sharma", then the dot, then its method upper(), gives "RIYA SHARMA". cart.append("milk"): the list cart, then the dot, then its method append, adds "milk", so cart becomes rice, dal, milk.')
    d.title("The dot: use a tool that belongs to this value")
    rows = [("`name`", "`.`", "`upper()`", '`"RIYA SHARMA"`', '`name` holds `"riya sharma"`'),
            ("`cart`", "`.`", '`append("milk")`', "`['rice', 'dal', 'milk']`", "`cart` holds `['rice', 'dal']`")]
    for lab, x in (("The value", 75), ("The dot", 137), ("Its method", 239), ("The result", 534)):
        d.text(x, 78 if lab != "The dot" else 60, lab, size=13)
    d.line((137, 70), (137, 92))
    for i, (val, dot, meth, res, holds) in enumerate(rows):
        y = 96 + i * 104
        d.box(30, y, 90, 48, val, tone="blue", size=16, r=0)
        d.box(120, y, 34, 48, dot, tone="yellow", size=22, r=0)
        d.box(154, y, 170, 48, meth, tone="blue", size=15, r=0)
        d.text(30, y + 66, holds, size=12, anchor="start")
        d.arrow((330, y + 24), (380, y + 24))
        d.box(384, y, 300, 48, res, tone="green", size=14)
    return d


# ------------------------------------------------------------------ 13. classes
@diagram(PAGE, "## 13. Objects and Classes")
def class_blueprint():
    d = D("start-class-blueprint", 720, 340, 'A class is a blueprint, and objects are the houses built from it. The class MetroCard describes an owner and a balance. Two separate objects are built from it: riya_card, with owner "Riya" and balance 200, and asha_card, with owner "Asha" and balance 500.')
    d.title("One blueprint, many objects")
    d.box(230, 56, 260, 92, None, tone="purple")
    d.text(360, 76, "Class (blueprint)", size=13)
    d.text(360, 102, "`class MetroCard:`", size=16)
    d.text(360, 128, "has an `owner` and a `balance`", size=13)
    cards = [(80, "`riya_card`", '`"Riya"`', "`200`"), (420, "`asha_card`", '`"Asha"`', "`500`")]
    for x, name, owner, bal in cards:
        d.arrow((360, 150), (x + 110, 196))
        d.box(x, 200, 220, 100, None, tone="blue")
        d.text(x + 110, 218, "Object", size=12)
        d.text(x + 110, 242, name, size=16)
        d.text(x + 110, 266, f"`owner` = {owner}", size=13)
        d.text(x + 110, 286, f"`balance` = {bal}", size=13)
    d.text(360, 172, "`MetroCard(...)`", size=12)
    d.text(360, 322, "Each object is separate, with its own data", size=13)
    return d


# ------------------------------------------------------------------ 14. import
@diagram(PAGE, "## 14. Modules and import")
def import_toolbox():
    d = D("start-import-toolbox", 720, 400, "Importing is bringing a toolbox onto your desk. The cupboard, the standard library, holds toolboxes called math, random, datetime and statistics. Your program, the desk, starts with only everyday tools such as print and len. The line import math brings the math toolbox, which holds sqrt, pi and ceil, onto the desk. Then math.sqrt(16) reaches inside it for sqrt and gives 4.0.")
    d.title("`import` brings a toolbox onto your desk")
    # cupboard
    d.text(130, 66, "The cupboard", size=14)
    d.box(30, 82, 200, 236, None, tone="gray")
    for i, m in enumerate(("math", "random", "datetime", "statistics")):
        y = 96 + i * 54
        d.box(48, y, 164, 42, f"`{m}`", tone="purple", dashed=(m == "math"), size=15)
    d.text(130, 336, "Standard library:\ncomes with Python", size=12)
    # arrow
    d.arrow((216, 117), (336, 150))
    d.text(278, 96, "`import math`", size=15)
    # desk
    d.text(530, 66, "Your desk: your program", size=14)
    d.box(340, 82, 360, 236, None)
    d.text(360, 104, "Always there: `print`, `len`", size=13, anchor="start")
    d.box(360, 126, 180, 120, None, tone="purple")
    d.text(450, 142, "`math` toolbox", size=14)
    for i, t in enumerate(("sqrt", "pi", "ceil")):
        d.box(372 + i * 54, 162, 50, 34, f"`{t}`", size=13, tone="yellow" if t == "sqrt" else None)
    d.box(360, 262, 160, 40, "`math.sqrt(16)`", tone="yellow", size=14)
    d.arrow((440, 260), (397, 200))
    d.arrow((524, 282), (580, 282))
    d.box(584, 262, 96, 40, "`4.0`", tone="green", size=15)
    d.text(560, 214, "Dot: reach\ninside `math`", size=12, anchor="start")
    return d


@diagram(PAGE, "### Standard library, third-party and your own modules")
def module_sources():
    d = D("start-module-sources", 720, 360, "Modules come from three places, and all are used with import. The standard library, such as math, random and datetime, comes with Python. Third-party libraries, such as pandas, numpy and requests, are downloaded once from PyPI with pip. Your own module is a file you wrote, such as pricing.py, in the same folder. All three arrows end at your program, shop.py.")
    d.title("Where modules come from")
    cols = [(20, "Standard library", "Comes with Python", ("math", "random", "datetime"), None),
            (255, "Third-party library", "From PyPI, with pip", ("pandas", "numpy", "requests"), "pip"),
            (490, "Your own module", "A file you wrote", ("pricing.py",), None)]
    for x, head, sub, mods, act in cols:
        d.text(x + 105, 70, head, size=14)
        d.text(x + 105, 92, sub, size=12)
        d.box(x, 108, 210, 150, None, tone="gray")
        for j, m in enumerate(mods):
            d.box(x + 30, 122 + j * 44, 150, 34, f"`{m}`", tone="purple", size=14)
        d.arrow((x + 105, 262), (x + 105 + (360 - x - 105) * 0.35, 292))
    d.box(230, 296, 260, 48, "`import ...` in `shop.py`", tone="blue", size=14)
    return d


@diagram(PAGE, "### What happens when you import")
def import_steps():
    d = D("start-import-steps", 720, 330, "What import math does, in three steps. Step 1, find the file: Python looks in your program's folder, then the standard library, then the installed libraries, and uses the first match. Step 2, run it once: the module's code runs top to bottom and creates sqrt, pi and ceil. Step 3, give you a name: the name math now refers to the module, so math.sqrt(16) gives 4.0.")
    d.title("What `import math` does")
    steps = [("1. Find the file", "Your folder,\nthen the standard\nlibrary, then\ninstalled libraries"),
             ("2. Run it once", "Creates `sqrt`,\n`pi` and `ceil`"),
             ("3. Give you a name", "`math` now means\nthe module")]
    for i, (head, body) in enumerate(steps):
        x = 20 + i * 236
        d.box(x, 70, 210, 42, head, tone="orange", size=14)
        d.box(x, 112, 210, 110, body, size=13)
        if i < 2:
            d.arrow((x + 212, 91), (x + 234, 91))
    d.arrow((537, 226), (537, 254))
    d.box(462, 258, 150, 42, "`math.sqrt(16)`", tone="blue", size=14)
    d.arrow((616, 279), (640, 279))
    d.box(644, 258, 62, 42, "`4.0`", tone="green", size=15)
    d.text(240, 279, "First match wins: a file of yours\nnamed `random.py` hides the real one", size=12)
    return d


# ------------------------------------------------------------------ 15. pip
@diagram(PAGE, "## 15. Libraries, Packages, pip and Virtual Environments")
def pip_venv():
    d = D("start-pip-venv", 720, 380, "pip downloads libraries from PyPI into one project's virtual environment. PyPI, at pypi.org, holds libraries such as requests, pandas and numpy. Typing python -m pip install requests in the terminal downloads requests into the .venv folder of project A, its private shelf. Project B has its own .venv shelf with its own libraries, so the two projects never clash.")
    d.title("pip fetches libraries onto a project's own shelf")
    d.text(130, 66, "PyPI (pypi.org)", size=14)
    d.box(30, 82, 200, 170, None, tone="gray")
    for j, m in enumerate(("requests", "pandas", "numpy")):
        d.box(55, 98 + j * 48, 150, 36, f"`{m}`", tone="purple", size=14)
    d.text(130, 270, "Shared online,\nfree to download", size=12)
    d.box(246, 140, 226, 40, "`python -m pip install requests`", tone="orange", size=12)
    d.text(359, 122, "In the terminal", size=12)
    d.arrow((206, 116), (242, 146))
    d.arrow((476, 160), (496, 150))
    # projects
    for k, (label, libs) in enumerate((("Project A", ("requests",)), ("Project B", ("pandas", "numpy")))):
        y = 66 + k * 160
        d.box(500, y, 200, 140, None)
        d.text(600, y + 18, label, size=13)
        d.box(516, y + 38, 168, 90, None, tone="gray", dashed=True)
        d.text(600, y + 52, "`.venv` shelf", size=12)
        for j, m in enumerate(libs):
            d.box(530 + j * 78, y + 70, 70 if len(libs) > 1 else 140, 34, f"`{m}`", tone="purple", size=12)
    d.text(260, 340, "Each project has its own shelf, so they never clash", size=13)
    return d


# ------------------------------------------------------------------ 16. traceback
@diagram(PAGE, "## 16. Errors Are Normal")
def traceback_bottom_up():
    d = D("start-traceback", 720, 340, "Read a traceback from the bottom up. 1, the last line: NameError: name 'totl' is not defined. Did you mean: 'total'? says what went wrong. 2, the line above shows the code that failed, print(totl), with markers under totl. 3, the File line gives the line number, line 5. 4, the top line, Traceback (most recent call last), is only a heading. The fix is print(total).")
    d.title("Read a traceback from the bottom up")
    lines = [("`Traceback (most recent call last):`", None, "4. Heading only", 40),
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
    d = D("start-program-flow", 720, 490, 'How the shopping program runs, top to bottom. import math fetches the math toolbox. def add_gst defines the function, and nothing runs yet. prices holds 120, 45, 250 and 80. The for loop adds them, so total goes 120, 165, 415, 495. add_gst(495) returns 584.1, stored in final. The first print shows Items: 4, total with GST: Rs. 584.1. The if checks 584.1 >= 500, which is True, so it prints Free delivery. math.ceil(4 / 3) rounds 1.33 up to 2, and the last print shows Boxes needed: 2.')
    d.title("The shopping program, step by step")
    d.text(170, 62, "Code, in order", size=13)
    d.text(520, 62, "What happens", size=13)
    rows = [("`import math`", "Fetch the `math` toolbox", None),
            ("`def add_gst(amount):`", "Define the function; nothing runs yet", None),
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
