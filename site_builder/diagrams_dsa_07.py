"""DSA Topic 7 diagrams: recursion and backtracking."""
from site_builder.diagrams import D, diagram

T = "topic-07-*"


# ---------------------------------------------------------------- helpers
def N(label, tone="purple", kids=(), edge=None, below=None):
    """A tree node for draw_tree."""
    return {"label": label, "tone": tone, "kids": list(kids), "edge": edge, "below": below}


def draw_tree(d, root, x0, slot, y0, dy, w=56, h=28, size=13, edge_size=12):
    """Lay out leaves left to right in slots; parents sit over the middle of their children."""
    leaves = [0]

    def place(n, depth):
        n["y"] = y0 + depth * dy
        if not n["kids"]:
            n["x"] = x0 + leaves[0] * slot
            leaves[0] += 1
        else:
            for k in n["kids"]:
                place(k, depth + 1)
            n["x"] = (n["kids"][0]["x"] + n["kids"][-1]["x"]) / 2

    def draw(n):
        for k in n["kids"]:
            d.line((n["x"], n["y"] + h / 2), (k["x"], k["y"] - h / 2))
            if k["edge"]:
                mx, my = (n["x"] + k["x"]) / 2, (n["y"] + k["y"]) / 2
                dx, dy = k["x"] - n["x"], k["y"] - n["y"]
                if abs(dx) < 1:
                    d.text(mx + 8, my, k["edge"], anchor="start", size=edge_size)
                else:
                    L = (dx * dx + dy * dy) ** 0.5
                    nx, ny = (-dy / L, dx / L) if dx < 0 else (dy / L, -dx / L)
                    d.text(round(mx + nx * 11, 1), round(my + ny * 11, 1), k["edge"], size=edge_size)
            draw(k)
        d.box(n["x"] - w / 2, n["y"] - h / 2, w, h, n["label"], r=4, tone=n["tone"], size=size)
        if n["below"]:
            d.text(n["x"], n["y"] + h / 2 + 13, n["below"], size=12)

    place(root, 0)
    draw(root)
    return root


# ---------------------------------------------------------------- diagrams
@diagram(T, "## 1. What Recursion Is")
def dolls():
    d = D("rec-dolls", 720, 340, "Nested calls of folder_size on a folder tree. The call for project contains a call for data and a call for src, and the call for src contains a call for utils. data and utils have no subfolders, so they are base cases and return 370 and 9. src returns 12 + 9 = 21, and project returns 6 + 370 + 21 = 397.")
    d.title("`folder_size` calls nest like the folders")
    d.box(30, 56, 660, 252, None, r=4, tone="gray")
    d.text(48, 76, "`folder_size(project)`   own files: `6` KB", anchor="start", size=13)
    # data: a base case
    d.box(50, 96, 250, 142, None, r=4, tone="yellow")
    d.text(175, 118, "`folder_size(data)`", size=13)
    d.text(175, 146, "own files: `370` KB", size=13)
    d.text(175, 170, "no subfolders: base case", size=12)
    d.box(115, 196, 120, 28, "returns `370`", r=4, tone="green", size=13)
    # src contains utils
    d.box(320, 96, 350, 142, None, r=4, tone="purple")
    d.text(338, 116, "`folder_size(src)`   own files: `12` KB", anchor="start", size=13)
    d.box(338, 134, 196, 94, None, r=4, tone="yellow")
    d.text(436, 152, "`folder_size(utils)`", size=13)
    d.text(436, 176, "own files: `9` KB", size=12)
    d.box(376, 194, 120, 26, "returns `9`", r=4, tone="green", size=13)
    d.box(550, 160, 106, 52, "returns\n`12 + 9 = 21`", r=4, tone="green", size=12)
    d.box(220, 256, 280, 34, "returns `6 + 370 + 21 = 397`", r=4, tone="green", size=13)
    d.text(360, 326, "A folder with no subfolders is a base case: the loop runs zero times", size=13)
    return d


@diagram(T, "## 2. Base Case and Recursive Case")
def count_up():
    d = D("rec-countdown", 720, 340, "count_up(3) calls count_up(2), which calls count_up(1), which calls count_up(0), the base case, which returns at once. On the way back up, count_up(1) prints 1 first, then count_up(2) prints 2, then count_up(3) prints 3.")
    d.title("Down to the base case, then back up")
    for k in range(4):
        x, y = 40 + k * 50, 64 + k * 58
        n = 3 - k
        d.box(x, y, 160, 40, f"`count_up({n})`", tone="yellow" if n == 0 else "purple", size=14)
        if k < 3:
            d.arrow((x + 30, y + 42), (x + 80, y + 56))
        note = "base case: return" if n == 0 else f"then prints `{n}`"
        tone = "gray" if n == 0 else "green"
        d.arrow((x + 164, y + 20), (416, y + 20), dashed=True)
        d.box(420, y + 2, 170, 36, note, tone=tone, size=13)
        if n:
            d.text(600, y + 20, ["", "1st", "2nd", "3rd"][n], anchor="start", size=13)
    d.arrow((672, 240), (672, 80))
    d.text(688, 160, "back\nup", size=13)
    d.text(360, 318, "Code after the call runs on the way back, in reverse order", size=13)
    return d


@diagram(T, "## 3. The Call Stack, Frame by Frame")
def factorial_stack():
    d = D("rec-factorial-stack", 720, 370, "Seven snapshots of the call stack for factorial(4), written f. Frames are pushed one at a time: f(4), then f(3), f(2) and f(1) on top. Then they are popped: f(1) returns 1, f(2) returns 2, f(3) returns 6, leaving f(4), which returns 24. The top frame is the one running.")
    d.title("The call stack for `factorial(4)`")
    d.text(360, 64, "`f` means `factorial`. The top frame (yellow) runs, the rest wait", size=13)
    stacks = [[4], [4, 3], [4, 3, 2], [4, 3, 2, 1], [4, 3, 2], [4, 3], [4]]
    notes = ["push", "push", "push", "push", "pop: `1`", "pop: `2`", "pop: `6`"]
    for c, (st, note) in enumerate(zip(stacks, notes)):
        x = 32 + c * 94
        d.line((x - 4, 300), (x + 84, 300))
        for k, n in enumerate(st):
            y = 300 - (k + 1) * 38
            d.box(x, y, 80, 34, f"`f({n})`", r=2, tone="yellow" if k == len(st) - 1 else "purple", size=14)
        d.text(x + 40, 318, note, size=13)
    d.text(360, 350, "Then `f(4)` gets `6` back and returns `4 x 6 = 24`", size=13)
    return d


@diagram(T, "### Summing a List")
def sum_list():
    d = D("rec-sum-list", 720, 320, "total([3, 1, 4]) becomes 3 plus total([1, 4]), which becomes 1 plus total([4]), which becomes 4 plus total([]). total([]) is the base case and returns 0. The answers flow back up: 4, then 5, then 8.")
    d.title("`total([3, 1, 4])`: down, then back up")
    rows = [("[3, 1, 4]", "3 + total([1, 4])", 8), ("[1, 4]", "1 + total([4])", 5),
            ("[4]", "4 + total([])", 4), ("[]", None, 0)]
    for k, (arg, expr, val) in enumerate(rows):
        y = 64 + k * 56
        d.box(30, y, 190, 40, f"`total({arg})`", tone="yellow" if expr is None else "purple", size=13)
        d.text(240, y + 20, f"= `{expr}`" if expr else "base case: `0`", anchor="start", size=14)
        d.arrow((440, y + 20), (536, y + 20), dashed=True)
        d.box(540, y, 100, 40, f"`{val}`", tone="green", size=15)
        if k < 3:
            d.arrow((125, y + 42), (125, y + 54))
            d.arrow((590, y + 54), (590, y + 42))
    d.text(360, 298, "Each frame waits for the one below, then adds its first item", size=13)
    return d


def fib_tree(n, memo=None):
    tone = {3: "yellow", 2: "red"}.get(n, "gray" if n < 2 else "purple")
    if n < 2:
        return N(f"`f({n})`", tone)
    return N(f"`f({n})`", tone, [fib_tree(n - 1), fib_tree(n - 2)])


@diagram(T, "## 4. Recursion Trees and Repeated Work")
def fib_calls():
    d = D("rec-fib-tree", 720, 380, "The recursion tree of fib(5), written f. f(5) calls f(4) and f(3); every call below 2 is a leaf. f(3) is computed twice and f(2) three times, highlighted. The tree has 15 calls in all, and it roughly doubles with every extra level.")
    d.title("`fib(5)` repeats the same work")
    root = fib_tree(5)
    root["tone"] = "purple"
    draw_tree(d, root, 62, 85, 72, 60, w=56, h=30, size=13)
    for i, (tone, label) in enumerate((("yellow", "`f(3)`: computed 2 times"), ("red", "`f(2)`: computed 3 times"))):
        x = 60 + i * 300
        d.box(x, 348, 26, 22, None, r=2, tone=tone)
        d.text(x + 36, 359, label, anchor="start", size=13)
    d.text(690, 359, "`15` calls", anchor="end", size=13)
    return d


@diagram(T, "### A Preview of Memoisation")
def fib_memo():
    d = D("rec-fib-memo", 720, 360, "fib(5) with memoisation. The calls go straight down the left side: f(5), f(4), f(3), f(2), f(1) and f(0) are each computed once and stored in a memo table. The right-hand calls f(3) and f(2) become instant lookups, shown in green. 9 calls instead of 15; for fib(20), 39 calls instead of 21,891.")
    d.title("With a memo, each value is computed once")
    hit = "green"
    root = N("`f(5)`", kids=[
        N("`f(4)`", kids=[
            N("`f(3)`", kids=[
                N("`f(2)`", kids=[N("`f(1)`", "gray"), N("`f(0)`", "gray")]),
                N("`f(1)`", "gray")]),
            N("`f(2)`", hit, below="lookup")]),
        N("`f(3)`", hit, below="lookup")])
    draw_tree(d, root, 80, 80, 72, 56, w=56, h=30, size=13)
    rows = [["`n`", "`fib(n)`"]] + [[f"`{n}`", f"`{v}`"] for n, v in enumerate((0, 1, 1, 2, 3, 5))]
    d.text(560, 64, "memo", size=14)
    tones = {(0, 0): "gray", (0, 1): "gray"}
    tones.update({(r, 1): "blue" for r in range(1, 7)})
    d.grid(480, 80, rows, 70, 30, size=13, tones=tones)
    d.text(360, 340, "`9` calls instead of `15`. For `fib(20)`: `39` instead of `21,891`", size=13)
    return d


@diagram(T, "## 5. Recursion on Strings")
def palindrome():
    d = D("rec-palindrome", 720, 340, "Checking racecar. The outer letters r and r match, so check aceca. a and a match, so check cec. c and c match, leaving e, one letter, the base case, which is True. For python, p and n differ, so the answer is False at once.")
    d.title("Peel off both ends of `racecar`")
    words = ["racecar", "aceca", "cec", "e"]
    cw = 40
    for k, w in enumerate(words):
        y = 62 + k * 52
        x0 = 280 - len(w) * cw / 2
        for i, ch in enumerate(w):
            outer = i in (0, len(w) - 1)
            tone = "yellow" if len(w) == 1 else "green" if outer else "blue"
            d.box(x0 + i * cw, y, cw, 36, f"`{ch}`", r=0, tone=tone, size=15)
        note = f"`{w[0]} == {w[-1]}`: check inside" if len(w) > 1 else "one letter: base case, `True`"
        d.text(460, y + 18, note, anchor="start", size=13)
        if k < 3:
            d.arrow((280, y + 38), (280, y + 50))
    y = 282
    for i, ch in enumerate("python"):
        d.box(160 + i * cw, y, cw, 36, f"`{ch}`", r=0, tone="red" if i in (0, 5) else "gray", size=15)
    d.text(460, y + 18, "`p != n`: `False` at once", anchor="start", size=13)
    return d


@diagram(T, "## 6. Fast Power by Halving")
def fast_power():
    d = D("rec-power", 720, 340, "power(2, 10) calls power(2, 5), which calls power(2, 2), then power(2, 1), then power(2, 0), the base case, which returns 1. On the way back: 1 times 1 times 2 is 2, 2 times 2 is 4, 4 times 4 times 2 is 32, and 32 times 32 is 1024. Five calls instead of ten multiplications.")
    d.title("`2^10` by halving the power")
    rows = [(10, "32 * 32", 1024), (5, "4 * 4 * 2", 32), (2, "2 * 2", 4), (1, "1 * 1 * 2", 2), (0, None, 1)]
    for k, (n, expr, val) in enumerate(rows):
        y = 60 + k * 52
        d.box(40, y, 170, 38, f"`power(2, {n})`", tone="yellow" if expr is None else "purple", size=13)
        if expr:
            kind = "even" if n % 2 == 0 else "odd"
            d.text(240, y + 19, f"`{n}` is {kind}: `{expr}`", anchor="start", size=13)
        else:
            d.text(240, y + 19, "base case", anchor="start", size=13)
        d.arrow((450, y + 19), (526, y + 19), dashed=True)
        d.box(530, y, 100, 38, f"`{val}`", tone="green", size=15)
        if k < 4:
            d.arrow((125, y + 40), (125, y + 50))
            d.arrow((580, y + 50), (580, y + 40))
    d.text(360, 326, "Halve `n` each call: `O(log n)`. A million needs only `20` calls", size=13)
    return d


@diagram(T, "## 7. The Tower of Hanoi")
def hanoi():
    d = D("rec-hanoi", 720, 360, "Four snapshots of the Tower of Hanoi with 3 disks. Start: all three disks on peg A. After moves 1 to 3: the two small disks are on peg B, out of the way. After move 4: the biggest disk is on peg C. After moves 5 to 7: the two small disks are back on top of it on peg C.")
    d.title("Tower of Hanoi: 3 disks in 7 moves")
    frames = [("Start", {"A": [3, 2, 1], "B": [], "C": []}, ()),
              ("Moves 1-3: small disks to `B`", {"A": [3], "B": [2, 1], "C": []}, (1, 2)),
              ("Move 4: biggest disk to `C`", {"A": [], "B": [2, 1], "C": [3]}, (3,)),
              ("Moves 5-7: small disks onto `C`", {"A": [], "B": [], "C": [3, 2, 1]}, (1, 2))]
    widths = {1: 40, 2: 66, 3: 92}
    for f, (title, pegs, moved) in enumerate(frames):
        fx, fy = 20 + (f % 2) * 350, 58 + (f // 2) * 148
        d.text(fx + 165, fy + 10, title, size=13)
        base = fy + 112
        d.line((fx + 10, base), (fx + 320, base))
        for p, name in enumerate("ABC"):
            px = fx + 60 + p * 105
            d.line((px, base), (px, base - 78))
            d.text(px, base + 14, f"`{name}`", size=13)
            for s, disk in enumerate(pegs[name]):
                w = widths[disk]
                tone = "green" if f == 3 else "yellow" if disk in moved else "purple"
                d.box(px - w / 2, base - (s + 1) * 18, w, 17, None, r=3, tone=tone)
    return d


@diagram(T, "## 8. Backtracking: Try, Step Back, Try Again")
def maze():
    d = D("rec-maze", 720, 340, "A 4 by 4 maze with walls. Starting at S in the top-left corner, the search first goes right along the top row and down into a dead end at row 1, column 3, shown in red. It steps back to S, goes down the left side, then right along the bottom to the exit E, shown in green.")
    d.title("Try a path, step back at a dead end")
    grid = ["S...", ".##.", "..##", "#..E"]
    dead = {(0, 1), (0, 2), (0, 3), (1, 3)}
    good = {(1, 0), (2, 0), (2, 1), (3, 1), (3, 2)}
    cs, x0, y0 = 56, 50, 66
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            x, y = x0 + c * cs, y0 + r * cs
            if ch == "#":
                d.box(x, y, cs, cs, None, r=0, tone="gray", fill=True)
            else:
                tone = "blue" if ch == "S" else "green" if ch == "E" or (r, c) in good else "red" if (r, c) in dead else None
                d.box(x, y, cs, cs, f"`{ch}`" if ch in "SE" else None, r=0, tone=tone, size=16)

    def centre(rc):
        return x0 + rc[1] * cs + cs / 2, y0 + rc[0] * cs + cs / 2

    dead_path = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3)]
    good_path = [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (3, 3)]
    pts = [centre(p) for p in dead_path]
    pts[0] = (pts[0][0] + 14, pts[0][1] - 10)
    d.arrow(*[(x, y - 10 if i else y) for i, (x, y) in enumerate(pts)], dashed=True)
    pts = [centre(p) for p in good_path]
    pts[0] = (pts[0][0], pts[0][1] + 14)
    pts[-1] = (pts[-1][0] - 16, pts[-1][1])
    d.arrow(*pts)
    steps = ["1. Try right along the top row",
             "2. Dead end at `(1, 3)`: step back",
             "3. Back at `S`, try down instead",
             "4. Right along the bottom: exit `E`"]
    for i, s in enumerate(steps):
        d.text(330, 92 + i * 44, s, anchor="start", size=14)
    d.box(330, 262, 24, 20, None, r=2, tone="red")
    d.text(364, 272, "dead end", anchor="start", size=13)
    d.box(480, 262, 24, 20, None, r=2, tone="green")
    d.text(514, 272, "the path found", anchor="start", size=13)
    d.text(360, 318, "Stepping back is a `return` to the caller's frame", size=13)
    return d


@diagram(T, "### The Backtracking Template")
def template():
    d = D("rec-template", 720, 340, "The backtracking template as a flow chart. Call backtrack(state). If the state is complete, record a copy and return. If not, for each choice: 1, choose by appending it; 2, explore by calling backtrack again; 3, un-choose by popping it; then move on to the next choice.")
    d.title("Choose, explore, un-choose")
    d.box(30, 62, 230, 40, "call `backtrack(state)`", tone="blue", size=14)
    d.arrow((100, 104), (100, 116))
    d.diamond(100, 148, 150, 60, "complete?", tone="gray", size=13)
    d.arrow((175, 148), (210, 148))
    d.text(192, 134, "yes", size=12)
    d.box(214, 128, 200, 40, "record a copy, return", tone="green", size=13)
    d.arrow((100, 178), (100, 212))
    d.text(112, 195, "no", anchor="start", size=12)
    boxes = [("for each\nchoice", "gray"), ("1. choose\n`append(x)`", "orange"),
             ("2. explore\n`backtrack()`", "orange"), ("3. un-choose\n`pop()`", "orange")]
    for i, (label, tone) in enumerate(boxes):
        x = 30 + i * 176
        d.box(x, 214, 140, 48, label, tone=tone, size=13)
        if i < 3:
            d.arrow((x + 142, 238), (x + 172, 238))
    d.arrow((628, 264), (628, 292), (100, 292), (100, 266))
    d.text(364, 304, "next choice", size=12)
    d.arrow((452, 212), (452, 82), (264, 82), dashed=True)
    d.text(462, 150, "recurse", anchor="start", size=12)
    d.text(360, 328, "Every choose has a matching un-choose", size=13)
    return d


@diagram(T, "## 9. Subsets")
def subsets_tree():
    d = D("rec-subsets", 720, 360, "The decision tree for subsets of the features age, income and city, written A, I and C. At each level the left branch takes the item and the right branch skips it. The 8 leaves are the 8 subsets: AIC, AI, AC, A, IC, I, C and the empty set.")
    d.title("Take or skip each item: `2^3 = 8` subsets")

    def build(i, chosen):
        label = "`[" + ",".join(chosen) + "]`"
        if i == 3:
            return N(label, "green")
        item = "AIC"[i]
        take = build(i + 1, chosen + [item])
        skip = build(i + 1, chosen)
        take["edge"], skip["edge"] = f"`+{item}`", None
        return N(label, "purple", [take, skip])

    root = build(0, [])
    draw_tree(d, root, 52, 88, 70, 70, w=76, h=28, size=12)
    d.text(360, 330, "Left: take the item. Right: skip it.  `A` age, `I` income, `C` city", size=13)
    return d


@diagram(T, "## 10. Permutations")
def perms_tree():
    d = D("rec-perms", 720, 340, "The decision tree for ordering A, B and C. The first level chooses the first item: A, B or C. The second level chooses from the two items left, and the third level takes the last one. The 6 leaves are ABC, ACB, BAC, BCA, CAB and CBA.")
    d.title("Choose the first, second and third item")

    def build(chosen):
        label = "`" + ("".join(chosen) or "[]") + "`"
        left = [p for p in "ABC" if p not in chosen]
        if not left:
            return N(label, "green")
        return N(label, "purple", [build(chosen + [p]) for p in left])

    draw_tree(d, build([]), 150, 104, 70, 66, w=56, h=28, size=13)
    for y, txt in ((136, "`3` choices"), (202, "`2` left"), (268, "`1` left")):
        d.text(14, y, txt, anchor="start", size=12)
    d.text(360, 318, "`3 x 2 x 1 = 6` orders. With `n` items: `n!`", size=13)
    return d


@diagram(T, "## 11. Combinations")
def combos_tree():
    d = D("rec-combos", 720, 330, "The decision tree for choosing 2 of Asha, Ben, Chen and Dev, written A, B, C and D. After a person is chosen, only people later in the list can be added: A pairs with B, C or D; B with C or D; C with D; D has nobody after it, a dead end. The 6 pairs are AB, AC, AD, BC, BD and CD.")
    d.title("Pairs of 2: add only later items")
    names = "ABCD"
    kids = []
    for i, a in enumerate(names):
        later = [N(f"`{a}{b}`", "green") for b in names[i + 1:]]
        kids.append(N(f"`{a}`", "red" if not later else "purple", later))
    root = N("`[]`", "purple", kids)
    draw_tree(d, root, 60, 96, 70, 80, w=50, h=28, size=13)
    d.text(root["kids"][3]["x"], 180, "none after `D`", size=12)
    d.text(360, 288, "`AB` and `BA` are the same pair, so `B` never adds `A`", size=13)
    d.text(360, 312, "`A` Asha, `B` Ben, `C` Chen, `D` Dev", size=13)
    return d


@diagram(T, "### Combination Sum")
def combo_sum_tree():
    d = D("rec-combo-sum", 720, 380, "The search tree for making exactly 7 from coin values 2, 3 and 5. Each node shows the amount remaining. Starting from 7, taking 2 leaves 5, 3 leaves 4, 5 leaves 2. Branches that reach 0 are answers, shown in green: 2, 2, 3 and 2, 5. Branches that go below 0, or reach 1 where every coin is too big, are dead ends, shown in red.")
    d.title("Make exactly `7` from coins `2`, `3`, `5`")

    def n(rem, edge, kids=(), below=None):
        tone = "green" if rem == 0 else "red" if rem < 0 or (rem == 1) else "purple"
        return N(f"`{rem}`", tone, kids, f"`{edge}`" if edge else None, below)

    root = n(7, None, [
        n(5, 2, [
            n(3, 2, [n(1, 2), n(0, 3, below="`[2,2,3]`"), n(-2, 5)]),
            n(2, 3, [n(-1, 3), n(-3, 5)]),
            n(0, 5, below="`[2,5]`")]),
        n(4, 3, [n(1, 3), n(-1, 5)]),
        n(2, 5, [n(-3, 5)])])
    draw_tree(d, root, 48, 78, 70, 72, w=42, h=28, size=13)
    d.text(360, 360, "Each node is the amount left. Green: exactly `0`. Red: overshot or stuck", size=13)
    return d


@diagram(T, "## 12. Pruning: Cut Dead Branches Early")
def pruning():
    d = D("rec-pruning", 720, 350, "How many positions are looked at for 8 queens. Trying any column in every row means 16,777,216 boards, a full-length red bar. Using each column once means 40,320, and backtracking that skips attacked squares makes only 2,057 calls; both bars are tiny slivers on the same scale. Below, a 4 by 4 board with a queen in the corner and the squares it attacks marked red, which are skipped without being tried.")
    d.title("8 queens: how much work pruning saves")
    rows = [("Any column in every row", 16_777_216, "red"), ("Each column used once", 40_320, "yellow"),
            ("Backtracking with pruning", 2_057, "green")]
    for r, (label, val, tone) in enumerate(rows):
        y = 62 + r * 58
        d.text(30, y + 18, label, anchor="start", size=14)
        w = max(4, val / 16_777_216 * 380)
        d.box(290, y, w, 36, f"`{val:,}`" if w > 150 else None, r=2, tone=tone, size=14)
        if w <= 150:
            d.text(290 + w + 12, y + 18, f"`{val:,}`", anchor="start", size=14)
    cs, bx, by = 22, 520, 238
    for r in range(4):
        for c in range(4):
            q = (r, c) == (0, 0)
            attacked = r == 0 or c == 0 or r == c
            d.box(bx + c * cs, by + r * cs, cs, cs, "`Q`" if q else "`x`" if attacked else None, r=0,
                  tone="yellow" if q else "red" if attacked else "gray", size=12)
    d.text(500, 262, "A queen in the corner:", anchor="end", size=13)
    d.text(500, 286, "red squares are skipped", anchor="end", size=13)
    d.text(500, 310, "without ever being tried", anchor="end", size=13)
    return d


def board(d, x, y, queens, cs=24, dead_row=None, done=False):
    n = 4
    for r in range(n):
        for c in range(n):
            label, tone = None, "gray" if (r + c) % 2 else None
            if r < len(queens) and queens[r] == c:
                label = "`Q`"
                tone = "green" if done else "yellow" if r == len(queens) - 1 else "purple"
            elif r == dead_row:
                label, tone = "`x`", "red"
            d.box(x + c * cs, y + r * cs, cs, cs, label, r=0, tone=tone, size=13)


@diagram(T, "## 13. N-Queens")
def queens():
    d = D("rec-queens", 720, 380, "Eight snapshots of solving 4 queens. 1: a queen in row 0, column 0. 2: row 1, column 2. 3: every square in row 2 is attacked, so step back. 4: row 1 moves to column 3 and row 2 takes column 1. 5: every square in row 3 is attacked, so step back all the way to row 0. 6: row 0 moves to column 1. 7: row 1 takes column 3 and row 2 column 0. 8: row 3 takes column 2, and the board is solved.")
    d.title("4 queens: place, check, step back")
    frames = [([0], None, "1. Row 0: column 0"), ([0, 2], None, "2. Row 1: column 2"),
              ([0, 2], 2, "3. Row 2 all attacked:\nstep back"), ([0, 3, 1], None, "4. Back: row 1 col 3,\nrow 2 col 1"),
              ([0, 3, 1], 3, "5. Row 3 attacked:\nback to row 0"), ([1], None, "6. Row 0: column 1"),
              ([1, 3, 0], None, "7. Rows 1, 2:\ncolumns 3, 0"), ([1, 3, 0, 2], None, "8. Row 3: column 2.\nSolved!")]
    for i, (qs, dead, cap) in enumerate(frames):
        x = 60 + (i % 4) * 170
        y = 60 + (i // 4) * 160
        board(d, x, y, qs, dead_row=dead, done=i == 7)
        d.text(x + 48, y + 120, cap, size=12, lh=17)
    return d


@diagram(T, "## 14. Word Search in a Grid")
def word_search():
    d = D("rec-word-search", 720, 330, "A 3 by 4 letter grid: CATS, ORAP, DEMS. The path for CORE goes from C down to O, right to R, and down to E, shown in green with arrows. A second copy of the grid shows the search in progress: C, O and R are marked with a hash so they cannot be reused, and E is being checked.")
    d.title("Find `CORE`: mark, explore, unmark")
    grid = ["CATS", "ORAP", "DEMS"]
    path = [(0, 0), (1, 0), (1, 1), (2, 1)]
    cs, x0, y0 = 52, 40, 76
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            d.box(x0 + c * cs, y0 + r * cs, cs, cs, f"`{ch}`", r=0,
                  tone="green" if (r, c) in path else "blue", size=16)
    pts = [(x0 + c * cs + cs / 2, y0 + r * cs + cs / 2) for r, c in path]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        if ax == bx:
            d.arrow((ax + 12, ay + 12), (bx + 12, by - 12))
        else:
            d.arrow((ax + 12, ay + 12), (bx - 12, by + 12))
    d.text(x0 + 2 * cs, y0 + 3 * cs + 18, "The path for `CORE`", size=13)
    cs2, x1 = 40, 310
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if (r, c) in path[:3]:
                label, tone = "`#`", "yellow"
            elif (r, c) == path[3]:
                label, tone = f"`{ch}`", "orange"
            else:
                label, tone = f"`{ch}`", "gray"
            d.box(x1 + c * cs2, y0 + r * cs2, cs2, cs2, label, r=0, tone=tone, size=15)
    d.text(x1 + 2 * cs2, y0 + 3 * cs2 + 18, "While checking `E`", size=13)
    steps = ["`#` = used on this path", "orange = being checked", "Unmark each cell", "on the way back"]
    for i, s in enumerate(steps):
        d.text(498, 92 + i * 30, s, anchor="start", size=13)
    d.text(360, 306, "`CATAT` fails: the second `T` would reuse a marked cell", size=13)
    return d


@diagram(T, "## 15. Big O of Recursion")
def complexity():
    d = D("rec-complexity", 720, 340, "A recursion tree with 2 branches per call and depth 3. Level 0 has 1 call, level 1 has 2, level 2 has 4 and level 3 has 8: about 2 to the power d calls in total. One path from the root to a leaf is highlighted; only that path is on the stack at once, so the space is d frames. A side box lists examples: fib is 2 to the n, subsets 2 to the n, permutations n factorial, fast power log n.")
    d.title("Calls = branches ^ depth")
    levels = 4
    path = [0, 0, 1, 2]
    for lvl in range(levels):
        count = 2 ** lvl
        y = 80 + lvl * 62
        span = 360
        for i in range(count):
            x = 40 + span * (i + 0.5) / count
            if lvl:
                px = 40 + span * (i // 2 + 0.5) / (count // 2)
                d.line((px, y - 62 + 11), (x, y - 11))
        for i in range(count):
            x = 40 + span * (i + 0.5) / count
            d.circle(x, y, 11, tone="yellow" if path[lvl] == i else "purple")
        d.text(430, y, f"level {lvl}: `{count}` call{'s' if count > 1 else ''}", anchor="start", size=13)
    d.box(590, 70, 116, 150, None, tone="gray")
    d.text(648, 90, "examples", size=13)
    for i, s in enumerate(("fib: `2^n`", "subsets: `2^n`", "perms: `n!`", "power: `log n`")):
        d.text(604, 120 + i * 26, s, anchor="start", size=12)
    d.text(360, 312, "Time: about `b^d` calls. Space: one yellow path, `d` frames", size=13)
    return d
