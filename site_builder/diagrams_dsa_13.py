"""DSA Topic 13 diagrams: dynamic programming."""
from site_builder.diagrams import D, diagram

T = "topic-13-*"


@diagram(T, "## 1. What Is Dynamic Programming?")
def shop_notebook():
    d = D("dp-shop-notebook", 720, 380, "The subproblem graph for the fewest coins that make 6 with coins 1, 3 and 4. The states 6, 5, 4, 3, 2, 1 and 0 are drawn in a row. An arrow from amount n to amount n minus c means that coin c was used last: straight arrows for coin 1, arrows above the row for coin 3 and arrows below it for coin 4. States 3, 2 and 1 are orange because two or three larger states depend on each of them, and 0 is the green base case. Beside the graph, the DP table stores one answer per state: 0, 1, 2, 1, 1, 2, 2, so dp[6] = 2 and each state is computed once.")
    d.title("Fewest coins for `6`: states and dependencies")
    y, r = 190, 22
    x = {n: 60 + (6 - n) * 72 for n in range(7)}
    tone = {6: "yellow", 5: "blue", 4: "blue", 3: "orange", 2: "orange", 1: "orange", 0: "green"}
    for n in range(7):
        d.circle(x[n], y, r, f"`{n}`", tone=tone[n], size=15)
    for n in range(6, 0, -1):                       # coin 1: next state to the right
        d.arrow((x[n] + r, y), (x[n - 1] - r - 2, y))
    for k, (a, b) in enumerate(((6, 3), (5, 2), (4, 1), (3, 0))):   # coin 3: above
        lv = 150 - k * 22
        d.arrow((x[a] - 8, y - r + 1), (x[a] - 8, lv), (x[b] + 8, lv), (x[b] + 8, y - r - 2))
    for k, (a, b) in enumerate(((6, 2), (5, 1), (4, 0))):            # coin 4: below
        lv = 230 + k * 22
        d.arrow((x[a] - 8, y + r - 1), (x[a] - 8, lv), (x[b] + 8, lv), (x[b] + 8, y + r + 2))
    d.text(40, 312, "Arrow `n -> n - c`: coin `c` used last", anchor="start", size=13)
    d.text(40, 336, "straight: `c = 1`   above: `c = 3`   below: `c = 4`", anchor="start", size=13)
    d.text(40, 360, "Orange: shared states, needed by several larger ones", anchor="start", size=13)
    answers = [0, 1, 2, 1, 1, 2, 2]
    tx = 560
    d.text(tx + 70, 62, "DP table", size=15)
    d.box(tx, 80, 70, 28, "state", r=0, tone="gray", size=12)
    d.box(tx + 70, 80, 70, 28, "`dp`", r=0, tone="gray", size=13)
    for a, v in enumerate(answers):
        ty = 108 + a * 28
        t = tone[a] if a != 6 else "yellow"
        d.box(tx, ty, 70, 28, f"`{a}`", r=0, tone=t, size=13)
        d.box(tx + 70, ty, 70, 28, f"`{v}`", r=0, tone="green" if a == 6 else None, size=13)
    d.text(tx + 70, 320, "one entry per state", size=12)
    return d


def _fib_layout(n):
    """Return nodes (n, depth, x) of the fib recursion tree, in call order."""
    nodes = []
    leaf = [0]

    def walk(k, depth):
        idx = len(nodes)
        nodes.append([k, depth, 0])
        if k < 2:
            nodes[idx][2] = leaf[0]
            leaf[0] += 1
            return nodes[idx][2]
        a = walk(k - 1, depth + 1)
        b = walk(k - 2, depth + 1)
        nodes[idx][2] = (a + b) / 2
        return nodes[idx][2]

    walk(n, 0)
    return nodes


@diagram(T, "## 2. Fibonacci the Slow Way")
def fib_tree():
    d = D("dp-fib-tree", 720, 400, "The recursion tree of fib(5). fib(5) calls fib(4) and fib(3); fib(4) calls fib(3) and fib(2); and so on down to fib(1) and fib(0). Of the 15 calls, 9 are red because the same call was already computed elsewhere in the tree, such as the whole right-hand fib(3) branch.")
    d.title("`fib(5)`: 15 calls, 9 of them repeats")
    nodes = _fib_layout(5)
    pos = []
    for k, depth, x in nodes:
        pos.append((80 + x * 80, 70 + depth * 60))
    # edges: parent is the closest earlier node one level up
    for i, (k, depth, _) in enumerate(nodes):
        if depth == 0:
            continue
        p = max(j for j in range(i) if nodes[j][1] == depth - 1)
        (px, py), (cx, cy) = pos[p], pos[i]
        d.line((px, py + 15), (cx, cy - 15))
    seen = set()
    for (k, depth, _), (x, y) in zip(nodes, pos):
        tone = "red" if k in seen else "purple"
        seen.add(k)
        d.box(x - 31, y - 15, 62, 30, f"`f({k})`", r=4, tone=tone, size=13)
    d.box(170, 346, 22, 18, None, r=2, tone="purple")
    d.text(202, 355, "first time", anchor="start", size=13)
    d.box(340, 346, 22, 18, None, r=2, tone="red")
    d.text(372, 355, "already worked out: wasted", anchor="start", size=13)
    d.text(360, 382, "`fib(25)` makes `242,785` calls this way", size=13)
    return d


@diagram(T, "## 3. Memoisation: Top-Down DP")
def memo_tree():
    d = D("dp-memo-tree", 720, 380, "The memoised call tree of fib(5). The calls go down one spine: fib(5), fib(4), fib(3), fib(2), fib(1), fib(0). The second requests for fib(3) and fib(2) are green leaves answered from the memo dictionary. Only 9 calls instead of 15. A table shows the memo filling: memo[2] = 1, memo[3] = 2, memo[4] = 3, memo[5] = 5.")
    d.title("Memo: solve once, look up after")
    spine = [(5, 290, 70), (4, 230, 134), (3, 170, 198), (2, 110, 262), (1, 50, 326)]
    hits = [(3, 350, 134, True), (2, 290, 198, True), (1, 230, 262, False), (0, 170, 326, False)]
    for i in range(4):
        k, x, y = spine[i]
        _, nx, ny = spine[i + 1]
        hk, hx, hy, _ = hits[i]
        d.line((x, y + 15), (nx, ny - 15))
        d.line((x, y + 15), (hx, hy - 15))
    for k, x, y in spine:
        d.box(x - 31, y - 15, 62, 30, f"`f({k})`", r=4, tone="purple", size=13)
    for k, x, y, hit in hits:
        d.box(x - 31, y - 15, 62, 30, f"`f({k})`", r=4, tone="green" if hit else "purple", size=13)
        if hit:
            d.text(x + 40, y, "memo", anchor="start", size=12)
    rows = [["`n`", "`memo[n]`"], ["`2`", "`1`"], ["`3`", "`2`"], ["`4`", "`3`"], ["`5`", "`5`"]]
    tones = {(0, 0): "gray", (0, 1): "gray"}
    for r in range(1, 5):
        tones[(r, 0)] = "blue"
        tones[(r, 1)] = "green"
    d.grid(500, 70, rows, 90, 36, size=13, tones=tones)
    d.text(590, 270, "filled in this order:", size=13)
    d.text(590, 292, "`2`, then `3`, `4`, `5`", size=13)
    d.box(400, 316, 22, 18, None, r=2, tone="green")
    d.text(432, 325, "dictionary lookup, O(1)", anchor="start", size=13)
    d.text(560, 358, "`9` calls, not `15`", size=14)
    return d


@diagram(T, "## 4. Tabulation: Bottom-Up DP")
def fib_table():
    d = D("dp-fib-table", 720, 350, "A table of 11 cells for fib(0) to fib(10) filled left to right. First only the base cases 0 and 1 are set. At i = 2 the cell reads the two cells before it, 1 + 0, and gets 1. At i = 5 it reads 3 and 2 and gets 5. When done, the table holds 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, and the last cell is fib(10).")
    d.title("Fill the table left to right")
    vals = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    x0, cw = 130, 42
    for i in range(11):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=12)
    frames = [("Base cases", 1, ""), ("`i = 2`", 2, "`1 + 0`"), ("`i = 5`", 5, "`3 + 2`"), ("Done", 10, "`fib(10)`")]
    for r, (label, upto, note) in enumerate(frames):
        y = 78 + r * 58
        d.text(x0 - 12, y + 18, label, anchor="end", size=14)
        for i in range(11):
            x = x0 + i * cw
            if i > upto:
                d.box(x, y, cw, 36, None, r=0, dashed=True)
                continue
            if r == 0:
                tone = "blue"
            elif r == 3:
                tone = "green"
            elif i == upto:
                tone = "yellow"
            elif i in (upto - 1, upto - 2):
                tone = "orange"
            else:
                tone = "blue"
            d.box(x, y, cw, 36, f"`{vals[i]}`", r=0, tone=tone, size=13)
        if note:
            d.text(x0 + 11 * cw + 16, y + 18, note, anchor="start", size=13)
    d.box(150, 314, 22, 18, None, r=2, tone="orange")
    d.text(182, 323, "read", anchor="start", size=13)
    d.box(270, 314, 22, 18, None, r=2, tone="yellow")
    d.text(302, 323, "being filled", anchor="start", size=13)
    d.box(460, 314, 22, 18, None, r=0, dashed=True)
    d.text(492, 323, "not yet", anchor="start", size=13)
    return d


@diagram(T, "### Two variables instead of a table")
def two_vars():
    d = D("dp-two-vars", 720, 370, "Two variables move along the Fibonacci numbers. At the start prev is 0 and curr is 1. After step 1 they hold 1 and 1, after step 2 they hold 1 and 2, and after step 5 they hold 5 and 8. Older numbers are dashed because they have been dropped: only two values are kept at any time, so the extra space is O(1).")
    d.title("Keep only the last two values")
    vals = [0, 1, 1, 2, 3, 5, 8, 13]
    x0, cw = 160, 54
    frames = [("Start", 0), ("Step 1", 1), ("Step 2", 2), ("Step 5", 5)]
    for r, (label, s) in enumerate(frames):
        y = 64 + r * 64
        d.text(x0 - 14, y + 17, label, anchor="end", size=14)
        for i in range(8):
            x = x0 + i * cw
            if i == s:
                d.box(x, y, cw, 34, f"`{vals[i]}`", r=0, tone="orange", size=13)
                d.text(x + cw / 2, y + 46, "`prev`", size=12)
            elif i == s + 1:
                d.box(x, y, cw, 34, f"`{vals[i]}`", r=0, tone="yellow", size=13)
                d.text(x + cw / 2, y + 46, "`curr`", size=12)
            elif i < s:
                d.box(x, y, cw, 34, None, r=0, dashed=True)
            else:
                d.box(x, y, cw, 34, None, r=0, tone="gray")
    lx = x0 + 8 * cw + 8
    d.box(lx, 137, 22, 18, None, r=0, dashed=True)
    d.text(lx + 28, 146, "dropped", anchor="start", size=13)
    d.box(lx, 201, 22, 18, None, r=0, tone="gray")
    d.text(lx + 28, 210, "not yet", anchor="start", size=13)
    d.box(150, 320, 420, 38, "`prev, curr = curr, prev + curr`", tone="blue", size=14)
    return d


@diagram(T, "## 5. A Five-Step Method for DP Problems")
def recipe():
    d = D("dp-recipe", 720, 330, "The five steps of a DP solution, with climbing stairs as the example. 1 State: dp[i] is the number of ways to reach stair i. 2 Choice: the last move was 1 step or 2 steps. 3 Recurrence: dp[i] = dp[i-1] + dp[i-2]. 4 Base cases: dp[0] = 1 and dp[1] = 1. 5 Order: i from 2 up to n, and the answer is dp[n].")
    d.title("Five questions before any code")
    steps = [("State", "`dp[i]` = ways to reach stair `i`"),
             ("Choice", "last move: `1` step or `2` steps"),
             ("Recurrence", "`dp[i] = dp[i-1] + dp[i-2]`"),
             ("Base cases", "`dp[0] = 1`, `dp[1] = 1`"),
             ("Order", "`i` from `2` up to `n`; answer `dp[n]`")]
    for r, (name, ex) in enumerate(steps):
        y = 80 + r * 50
        d.circle(70, y, 18, f"`{r + 1}`", tone="orange", size=14)
        if r < 4:
            d.arrow((70, y + 19), (70, y + 31))
        d.box(104, y - 18, 160, 36, name, tone="purple", size=14)
        d.arrow((268, y), (300, y))
        d.text(310, y, ex, anchor="start", size=14)
    d.text(360, 314, "An imprecise state (step 1) causes most incorrect DP solutions", size=13)
    return d


@diagram(T, "### Example: Climbing Stairs")
def stairs():
    d = D("dp-stairs", 720, 340, "A staircase of stairs 0 to 6. The number of ways to stand on each stair is written above it: 1, 1, 2, 3, 5, 8 and 13. Stair 6 is highlighted: its 13 ways are the 8 ways to reach stair 5 followed by a 1-step, plus the 5 ways to reach stair 4 followed by a 2-step.")
    d.title("Ways to reach each stair")
    ways = [1, 1, 2, 3, 5, 8, 13]
    x0, sw = 45, 90
    for i in range(7):
        top = 296 - i * 32
        tone = "yellow" if i == 6 else "orange" if i in (4, 5) else "gray"
        d.box(x0 + i * sw, top, sw, 320 - top, None, r=0, tone=tone)
        d.text(x0 + i * sw + sw / 2, 308, f"`{i}`", size=12)
        d.circle(x0 + i * sw + sw / 2, top - 20, 16, f"`{ways[i]}`", tone="green" if i == 6 else "blue", size=13)
    c4, c5, c6 = (450, 148), (540, 116), (630, 84)
    d.arrow((556, 110), (612, 90))
    d.text(572, 88, "`+1`", size=12)
    d.arrow((450, 132), (450, 62), (630, 62), (630, 66))
    d.text(540, 52, "`+2`", size=12)
    d.text(60, 104, "Ways to stand on stair `6`:", anchor="start", size=13)
    d.text(60, 128, "`8` from stair `5`, plus", anchor="start", size=13)
    d.text(60, 150, "`5` from stair `4` = `13`", anchor="start", size=13)
    return d


@diagram(T, "## 6. House Robber")
def house_robber():
    d = D("dp-house-robber", 720, 350, "The amounts 2, 7, 9, 3 and 1 in a row, at indexes 0 to 4. Indexes 0, 2 and 4 are green: choosing them gives 12, the best total with no two adjacent elements. Below, the dp row reads 2, 7, 11, 11, 12. The cell for index 2 is the larger of skipping it, 7, and taking it, 2 + 9 = 11.")
    d.title("Maximum sum with no two adjacent elements")
    money = [2, 7, 9, 3, 1]
    dp = [2, 7, 11, 11, 12]
    x0, sp, w = 120, 110, 80
    for i, m in enumerate(money):
        d.text(x0 + i * sp + w / 2, 80, f"`{i}`", size=13)
        d.box(x0 + i * sp, 96, w, 50, f"`{m}`", r=0, tone="green" if i in (0, 2, 4) else "gray", size=15)
    d.text(x0 - 16, 80, "index", anchor="end", size=13)
    d.text(x0 - 16, 121, "`money`", anchor="end", size=15)
    d.text(x0 - 16, 220, "`dp`", anchor="end", size=15)
    for i, v in enumerate(dp):
        tone = "yellow" if i == 2 else "orange" if i in (0, 1) else "green" if i == 4 else "blue"
        d.box(x0 + i * sp, 200, w, 40, f"`{v}`", r=0, tone=tone, size=14)
    c0, c1, c2 = x0 + 40, x0 + sp + 40, x0 + 2 * sp + 40
    d.arrow((c1, 242), (c1, 262), (c2 - 10, 262), (c2 - 10, 244))
    d.arrow((c0, 242), (c0, 284), (c2 + 10, 284), (c2 + 10, 244))
    d.text(c2 + 50, 262, "skip index `2`: `7`", anchor="start", size=13)
    d.text(c2 + 50, 286, "take index `2`: `2 + 9 = 11`", anchor="start", size=13)
    d.text(360, 326, "Best: indexes `0`, `2`, `4` = `12`", size=14)
    return d


@diagram(T, "## 7. Coin Change: Fewest Coins")
def coin_table():
    d = D("dp-coin-table", 720, 370, "The fewest-coins table for coins 1, 3 and 4 and amounts 0 to 6, filled step by step. At the start dp[0] is 0 and every other cell is infinity. Amount 1 uses coin 1: 1 coin. Amount 3 uses coin 3 from dp[0]: 1 coin. Amount 5 uses coin 1 or 4: 2 coins. Amount 6 uses coin 3 from dp[3]: 2 coins. The final table is 0, 1, 2, 1, 1, 2, 2.")
    d.title("Coins `1`, `3`, `4`: fill amounts `0` to `6`")
    final = [0, 1, 2, 1, 1, 2, 2]
    x0, cw = 120, 50
    d.text(x0 - 12, 64, "amount", anchor="end", size=13)
    for i in range(7):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=12)
    frames = [("Start", 0, (), ""), ("`a = 1`", 1, (0,), "coin `1`: `dp[0] + 1 = 1`"),
              ("`a = 3`", 3, (0,), "coin `3`: `dp[0] + 1 = 1`"),
              ("`a = 5`", 5, (4, 1), "coin `1` or `4`: `1 + 1 = 2`"),
              ("`a = 6`", 6, (3,), "coin `3`: `dp[3] + 1 = 2`")]
    for r, (label, a, reads, note) in enumerate(frames):
        y = 78 + r * 52
        d.text(x0 - 12, y + 18, label, anchor="end", size=14)
        for i in range(7):
            x = x0 + i * cw
            if i > a:
                d.box(x, y, cw, 36, "`inf`", r=0, dashed=True, size=12)
                continue
            if r == 0:
                tone = "green"
            elif i == a:
                tone = "green" if r == 4 else "yellow"
            elif i in reads:
                tone = "orange"
            else:
                tone = "blue"
            d.box(x, y, cw, 36, f"`{final[i]}`", r=0, tone=tone, size=13)
        if note:
            d.text(x0 + 7 * cw + 16, y + 18, note, anchor="start", size=13)
    d.text(360, 350, "Each cell tries every coin: `O(amount x coins)`", size=13)
    return d


@diagram(T, "### One cell up close")
def coin_cell():
    d = D("dp-coin-cell", 720, 330, "How dp[6] is decided. Using coin 1 leaves 5, which needs 2 coins, so 3 in total. Using coin 3 leaves 3, which needs 1 coin, so 2 in total. Using coin 4 leaves 2, which needs 2 coins, so 3 in total. The smallest is 2, so dp[6] = 2 with coin 3 last; walking back gives 3 + 3.")
    d.title("How `dp[6]` picks the best coin")
    rows = [(1, 5, 2), (3, 3, 1), (4, 2, 2)]
    for r, (c, left, need) in enumerate(rows):
        y = 70 + r * 70
        d.box(30, y, 150, 44, f"use coin `{c}`", tone="orange", size=14)
        d.arrow((182, y + 22), (208, y + 22))
        d.box(212, y, 196, 44, f"owe `{left}`: `dp[{left}] = {need}`", tone="blue", size=14)
        d.arrow((410, y + 22), (436, y + 22))
        best = c == 3
        d.box(440, y, 120, 44, f"`{need} + 1 = {need + 1}`", tone="green" if best else "gray", size=14)
        d.arrow((562, y + 22), (592, 162 + (r - 1) * 10))
    d.box(596, 136, 108, 52, "`dp[6] = 2`", tone="yellow", size=14)
    d.text(650, 118, "`min`", size=14)
    d.text(360, 296, "Store coin `3` in `last[6]`, then `last[3]`: coins `[3, 3]`", size=14)
    return d


@diagram(T, "## 8. Coin Change: Counting the Ways")
def coin_ways():
    d = D("dp-coin-ways", 720, 340, "The ways table for coins 1, 2 and 5 and amounts 0 to 5. At the start only ways[0] = 1. After coin 1 every amount has 1 way. After coin 2 the row is 1, 1, 2, 2, 3, 3. After coin 5 the last cell becomes 4. Changed cells are yellow. The four ways to make 5 are listed: 5, 2+2+1, 2+1+1+1 and 1+1+1+1+1.")
    d.title("Add one coin type at a time")
    rows = [("Start", [1, 0, 0, 0, 0, 0]), ("Coin `1`", [1, 1, 1, 1, 1, 1]),
            ("Coin `2`", [1, 1, 2, 2, 3, 3]), ("Coin `5`", [1, 1, 2, 2, 3, 4])]
    x0, cw = 150, 50
    for i in range(6):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=12)
    for r, (label, vals) in enumerate(rows):
        y = 78 + r * 56
        d.text(x0 - 12, y + 18, label, anchor="end", size=14)
        for i, v in enumerate(vals):
            changed = r > 0 and v != rows[r - 1][1][i]
            tone = "green" if (r == 3 and i == 5) else "yellow" if changed else "blue"
            d.box(x0 + i * cw, y, cw, 36, f"`{v}`", r=0, tone=tone, size=13)
    d.text(600, 64, "Ways to pay `5`", size=14)
    for k, w in enumerate(("5", "2+2+1", "2+1+1+1", "1+1+1+1+1")):
        d.box(510, 80 + k * 44, 180, 34, f"`{w}`", r=3, tone="green", size=13)
    d.text(360, 318, "`ways[a] += ways[a - coin]`, coins in the outer loop", size=13)
    return d


@diagram(T, "## 9. 0/1 Knapsack")
def backpack():
    d = D("dp-backpack", 720, 380, "A 0/1 knapsack instance with a capacity of 7 days. The items are export, 1 day and value 1; search, 3 days and value 4; alerts, 4 days and value 5; and billing, 5 days and value 7. Each item has a take bit, 0 or 1. Four candidate subsets are compared: billing alone, 5 days and value 7; billing and export, 6 days and value 8; search and billing, 8 days, red because it exceeds the capacity; search and alerts, 7 days and value 9, green, the best. The best choice is the bit vector 0 1 1 0.")
    d.title("0/1 knapsack: capacity `7` days")
    items = [("export", 1, 1), ("search", 3, 4), ("alerts", 4, 5), ("billing", 5, 7)]
    best = (0, 1, 1, 0)
    x0, y0 = 30, 60
    cols = [("item", 100), ("days", 64), ("value", 70), ("take", 64)]
    cx = x0
    for name, w in cols:
        d.box(cx, y0, w, 32, name, r=0, tone="gray", size=13)
        cx += w
    for r, (name, wt, val) in enumerate(items):
        y = y0 + 32 + r * 36
        tone = "green" if best[r] else None
        cells = [f"`{name}`", f"`{wt}`", f"`{val}`", f"`{best[r]}`"]
        cx = x0
        for (_, w), label in zip(cols, cells):
            d.box(cx, y, w, 36, label, r=0, tone=tone, size=13)
            cx += w
    d.text(x0 + 149, y0 + 32 + 4 * 36 + 24, "take bits of the best subset: `0 1 1 0`", size=13)
    combos = [("`billing`", "`5` days", "value `7`", "gray"),
              ("`billing + export`", "`6` days", "value `8`", "gray"),
              ("`search + billing`", "`8` days > `7`", "not allowed", "red"),
              ("`search + alerts`", "`7` days", "value `9`, best", "green")]
    d.text(545, y0 + 16, "Candidate subsets", size=14)
    for r, (name, wt, val, tone) in enumerate(combos):
        y = y0 + 36 + r * 62
        d.box(380, y, 330, 50, None, r=3, tone=tone)
        d.text(395, y + 15, name, anchor="start", size=13)
        d.text(395, y + 36, f"{wt}, {val}", anchor="start", size=13)
    d.text(360, 362, "Brute force checks all `2^n` subsets; the DP table does `O(n x W)` work", size=13)
    return d


@diagram(T, "### Filling the knapsack table")
def knap_table():
    d = D("dp-knap-table", 720, 340, "The knapsack table with one row per item and one column per capacity from 0 to 7 days. The alerts row at 7 days is highlighted: leaving alerts gives 5, the cell above; taking it gives 5 plus the search row at 3 days, which is 4, so 9. The bottom-right cell, 9, is the answer.")
    d.title("Each row adds one item")
    table = [[0] * 8, [0, 1, 1, 1, 1, 1, 1, 1], [0, 1, 1, 4, 5, 5, 5, 5],
             [0, 1, 1, 4, 5, 6, 6, 9], [0, 1, 1, 4, 5, 7, 8, 9]]
    names = ["none", "export `1`", "search `3`", "alerts `4`", "billing `5`"]
    x0, y0, cw, ch = 140, 60, 46, 38
    d.box(x0 - 110, y0, 110, ch, "days", r=0, tone="gray", size=13)
    for c in range(8):
        d.box(x0 + c * cw, y0, cw, ch, f"`{c}`", r=0, tone="gray", size=13)
    for r, row in enumerate(table):
        y = y0 + (r + 1) * ch
        d.box(x0 - 110, y, 110, ch, names[r], r=0, tone="blue", size=13)
        for c, v in enumerate(row):
            tone = None
            if (r, c) == (3, 7):
                tone = "yellow"
            elif (r, c) in ((2, 7), (2, 3)):
                tone = "orange"
            elif (r, c) == (4, 7):
                tone = "green"
            d.box(x0 + c * cw, y, cw, ch, f"`{v}`", r=0, tone=tone, size=13)
    nx = x0 + 8 * cw + 20
    d.text(nx, 100, "Alerts row, `7` days:", anchor="start", size=13)
    d.text(nx, 130, "leave it: `5`", anchor="start", size=13)
    d.text(nx, 152, "(the cell above)", anchor="start", size=13)
    d.text(nx, 182, "take it: `5 + 4 = 9`", anchor="start", size=13)
    d.text(nx, 204, "(row above, `7 - 4`", anchor="start", size=13)
    d.text(nx, 226, "= `3` days)", anchor="start", size=13)
    d.text(360, 316, "Bottom-right cell = answer: `9`", size=14)
    return d


@diagram(T, "## 10. Longest Common Subsequence")
def lcs_grid():
    d = D("dp-lcs-grid", 720, 400, "The LCS table for HOUSE down the side and HORSE across the top. The walk back from the bottom-right cell, 4, is marked: diagonal steps on matching letters E, S, O and H are green; at U against R it moves left and then up, yellow. On the right the diff reads: H kept, O kept, U removed, R added, S kept, E kept.")
    d.title("`HOUSE` vs `HORSE`: LCS `HOSE`")
    a, b = "HOUSE", "HORSE"
    dp = [[0] * 6 for _ in range(6)]
    for i in range(1, 6):
        for j in range(1, 6):
            dp[i][j] = dp[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(dp[i - 1][j], dp[i][j - 1])
    x0, y0, cw, ch = 40, 58, 52, 44
    green = {(5, 5), (4, 4), (2, 2), (1, 1)}
    yellow = {(3, 3), (3, 2)}
    for j, letter in enumerate(" " + b):
        d.box(x0 + (j + 1) * cw, y0, cw, ch, f"`{letter}`" if letter != " " else None, r=0, tone="gray", size=14)
    d.box(x0, y0, cw, ch, None, r=0, tone="gray")
    for i, letter in enumerate(" " + a):
        y = y0 + (i + 1) * ch
        d.box(x0, y, cw, ch, f"`{letter}`" if letter != " " else None, r=0, tone="gray", size=14)
        for j in range(6):
            tone = "green" if (i, j) in green else "yellow" if (i, j) in yellow else None
            d.box(x0 + (j + 1) * cw, y, cw, ch, f"`{dp[i][j]}`", r=0, tone=tone, size=14)

    def centre(i, j):
        return x0 + (j + 1) * cw + cw / 2, y0 + (i + 1) * ch + ch / 2

    path = [(5, 5), (4, 4), (3, 3), (3, 2), (2, 2), (1, 1), (0, 0)]
    for (i1, j1), (i2, j2) in zip(path, path[1:]):
        (xa, ya), (xb, yb) = centre(i1, j1), centre(i2, j2)
        dx, dy = (xb - xa), (yb - ya)
        sx = 12 if dx else 0
        sy = 12 if dy else 0
        d.arrow((xa - sx, ya - sy), (xb + sx, yb + sy))
    px = 440
    d.box(px, 70, 22, 18, None, r=2, tone="green")
    d.text(px + 32, 79, "match: diagonal `+1`", anchor="start", size=13)
    d.box(px, 100, 22, 18, None, r=2, tone="yellow")
    d.text(px + 32, 109, "no match: `max(up, left)`", anchor="start", size=13)
    d.text(px, 150, "Walk back = the diff", anchor="start", size=14)
    diff = [("  H", "blue"), ("  O", "blue"), ("- U", "red"), ("+ R", "green"), ("  S", "blue"), ("  E", "blue")]
    for k, (line, tone) in enumerate(diff):
        d.box(px, 168 + k * 34, 120, 30, f"`{line}`", r=0, tone=tone, size=13)
    notes = {2: "removed", 3: "added"}
    for k, note in notes.items():
        d.text(px + 132, 183 + k * 34, note, anchor="start", size=13)
    return d


@diagram(T, "## 11. Edit Distance")
def edit_steps():
    d = D("dp-edit-steps", 720, 340, "Turning horse into ros in three edits. Replace h with r gives rorse. Delete the second letter r gives rose. Delete e gives ros. Each frame shows the word with the changed letter highlighted: yellow for a replace, red for a delete.")
    d.title("`horse` to `ros` in `3` edits")
    frames = [("horse", None, None, "Start"),
              ("rorse", 0, "yellow", "Replace `h` with `r`"),
              ("rorse", 2, "red", "Delete `r`"),
              ("rose", 3, "red", "Delete `e`"),
              ("ros", None, None, "Done: `ros`")]
    x0, cw = 70, 46
    for r, (word, k, tone, label) in enumerate(frames):
        y = 62 + r * 52
        for i, ch in enumerate(word):
            t = tone if i == k else ("green" if r == 4 else "blue")
            d.box(x0 + i * cw, y, cw, 38, f"`{ch}`", r=0, tone=t, size=15)
        d.box(360, y + 2, 250, 34, label, tone="green" if r == 4 else "orange" if r else "gray", size=14)
        if 0 < r:
            d.text(640, y + 19, f"`{min(r, 3)}`", size=14)
    d.text(640, 50, "edits", size=13)
    d.text(360, 326, "Each cell: same letter is free, else `1 + min(replace, delete, insert)`", size=12)
    return d


def _robot_grid(d, x0, y0, counts, blocked=(), cw=80, ch=60, hot=None, feed=()):
    for r, row in enumerate(counts):
        for c, v in enumerate(row):
            x, y = x0 + c * cw, y0 + r * ch
            if (r, c) in blocked:
                d.box(x, y, cw, ch, "blocked", r=0, tone="red", size=13)
                continue
            tone = "yellow" if (r, c) == hot else "orange" if (r, c) in feed else "blue"
            d.box(x, y, cw, ch, f"`{v}`", r=0, tone=tone, size=16)


def _moves(d, cx, cy):
    """The two allowed moves: one cell right, one cell down."""
    d.box(cx - 30, cy - 30, 60, 60, "cell", r=0, tone="gray", size=12)
    d.arrow((cx + 32, cy), (cx + 82, cy))
    d.text(cx + 92, cy, "right", anchor="start", size=13)
    d.arrow((cx, cy + 32), (cx, cy + 74))
    d.text(cx, cy + 90, "down", size=13)


@diagram(T, "## 12. Grid Paths")
def robot_grid():
    d = D("dp-robot-grid", 720, 320, "A 3 by 4 grid of cells. Paths start at the top-left cell and may move only right or down; the two allowed moves are shown as arrows beside the grid. Each cell shows the number of paths that reach it: the top row and left column are all 1, then 2, 3, 4 in the middle row and 3, 6, 10 in the bottom row. The bottom-right cell, 10, is the sum of the cell above it, 4, and the cell to its left, 6.")
    d.title("Paths = from above + from the left")
    counts = [[1, 1, 1, 1], [1, 2, 3, 4], [1, 3, 6, 10]]
    x0, y0 = 60, 66
    _robot_grid(d, x0, y0, counts, hot=(2, 3), feed=((1, 3), (2, 2)))
    d.arrow((x0 + 3 * 80 + 40, y0 + 2 * 60 - 14), (x0 + 3 * 80 + 40, y0 + 2 * 60 + 12))
    d.arrow((x0 + 3 * 80 - 14, y0 + 2 * 60 + 30), (x0 + 3 * 80 + 12, y0 + 2 * 60 + 30))
    d.text(x0 + 40, y0 + 48, "start", size=11)
    d.text(x0 + 280, y0 + 168, "end", size=11)
    d.text(560, 70, "Allowed moves", size=13)
    _moves(d, 500, 118)
    d.text(560, 254, "`10 = 4 + 6`", size=15)
    d.text(220, 270, "Top row and left column: `1` path each", size=13)
    d.text(220, 294, "`3 x 4` grid: `10` paths", size=13)
    return d


@diagram(T, "### Blocked aisles")
def blocked_grid():
    d = D("dp-blocked-grid", 720, 300, "The same 3 by 4 grid with the cell in the middle row, second column blocked. The blocked cell has 0 paths. The counts become 1, 1, 1, 1 on the top row, 1, blocked, 1, 2 in the middle row and 1, 1, 2, 4 on the bottom row. The obstacle reduces the paths to the bottom-right cell from 10 to 4.")
    d.title("A blocked cell has `0` paths through it")
    counts = [[1, 1, 1, 1], [1, 0, 1, 2], [1, 1, 2, 4]]
    _robot_grid(d, 60, 62, counts, blocked=((1, 1),), hot=(2, 3))
    d.text(410, 100, "Blocked cell: skipped, stays `0`", anchor="start", size=13)
    d.text(410, 136, "Its neighbours add `0` from it", anchor="start", size=13)
    d.text(410, 172, "Paths to the end: `4`", anchor="start", size=13)
    d.text(410, 196, "(`10` without the obstacle)", anchor="start", size=13)
    d.text(220, 270, "Still `O(rows x cols)`", size=14)
    return d


@diagram(T, "## 13. Longest Increasing Subsequence")
def lis_diagram():
    d = D("dp-lis", 720, 340, "The list 10, 9, 2, 5, 3, 7, 101, 18 with its dp values below: 1, 1, 1, 2, 2, 3, 4, 4. dp[i] is the length of the longest increasing subsequence that ends at item i. Arrows link 2, 5, 7 and 101, an increasing subsequence of length 4. For item 7 the function looks back at the smaller earlier items 2, 5 and 3 and takes 1 plus the best, 2, to get 3.")
    d.title("`dp[i]` = longest run ending at `i`")
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    dp = [1, 1, 1, 2, 2, 3, 4, 4]
    chosen = (2, 3, 5, 6)
    x0, cw = 130, 64
    d.text(x0 - 12, 136, "`nums`", anchor="end", size=14)
    d.text(x0 - 12, 196, "`dp`", anchor="end", size=14)
    for i, (v, k) in enumerate(zip(nums, dp)):
        x = x0 + i * cw
        d.box(x, 116, cw, 40, f"`{v}`", r=0, tone="green" if i in chosen else "blue", size=14)
        d.box(x, 176, cw, 40, f"`{k}`", r=0, tone="yellow" if i == 5 else "green" if k == 4 else None, size=14)
    for a, b, h in ((2, 3, 92), (3, 5, 78), (5, 6, 92)):
        xa, xb = x0 + a * cw + cw / 2 + 8, x0 + b * cw + cw / 2 - 8
        d.arrow((xa, 112), (xa, h), (xb, h), (xb, 112))
    d.text(360, 246, "For `7`: earlier smaller items `2`, `5`, `3` have dp `1`, `2`, `2`", size=13)
    d.text(360, 270, "so `dp = 1 + 2 = 3`", size=13)
    d.text(360, 312, "Answer: `max(dp) = 4`, e.g. `2, 5, 7, 101`", size=14)
    return d


@diagram(T, "## 14. How to Spot a DP Problem")
def spot_dp():
    d = D("dp-spot", 720, 400, "A checklist and a decision. Signs of DP: it asks for a count, minimum, maximum or yes or no; it is a chain of choices; brute force is O(2 to the n); the same arguments repeat; n fits a table. Then: if the problem asks to list every option, use backtracking; if it asks for a count or best value and subproblems repeat, use DP; if one safe choice works at every step, use greedy.")
    d.title("Is it a DP problem?")
    checks = ["Asks for a count, min, max or yes/no", "A chain of choices", "Brute force is `O(2^n)`",
              "Same arguments repeat", "`n` fits a table"]
    for k, c in enumerate(checks):
        y = 70 + k * 30
        d.box(60, y - 10, 20, 20, None, r=2, tone="green")
        d.line((64, y), (69, y + 6), (77, y - 6))
        d.text(92, y, c, anchor="start", size=13)
    d.box(250, 230, 220, 40, "What does it ask?", tone="yellow", size=14)
    cols = [(130, "List every\noption", "Backtracking", "purple"),
            (360, "Count or best,\nrepeats", "DP table", "green"),
            (590, "One safe choice\neach step", "Greedy", "blue")]
    for cx, cond, res, tone in cols:
        d.arrow((360, 272), (cx, 290))
        d.box(cx - 100, 292, 200, 46, cond, tone="gray", size=13)
        d.arrow((cx, 340), (cx, 358))
        d.box(cx - 80, 360, 160, 32, res, tone=tone, size=14)
    return d


@diagram(T, "### Top-down or bottom-up?")
def two_ways():
    d = D("dp-two-ways", 720, 360, "Top-down starts at f(5) and requests f(4), then f(3), down to the base case, and the results return up the call chain. Bottom-up starts at the base cases f(0) and f(1) and fills f(2), f(3), f(4), f(5) left to right with a loop. Both compute each state once.")
    d.title("Same states, opposite directions")
    d.text(170, 66, "Top-down: ask, then return", size=14)
    for k, n in enumerate(range(5, 0, -1)):
        y = 82 + k * 52
        d.box(110, y, 120, 30, f"`f({n})`", tone="purple" if n > 1 else "green", size=13)
        if n > 1:
            d.arrow((150, y + 32), (150, y + 50))
            d.arrow((190, y + 50), (190, y + 32))
    d.text(140, 123, "asks", anchor="end", size=12)
    d.text(200, 123, "returns", anchor="start", size=12)
    d.text(540, 66, "Bottom-up: fill a loop", size=14)
    for i in range(6):
        x = 390 + i * 52
        d.box(x, 150, 52, 40, f"`f({i})`", r=0, tone="green" if i < 2 else "blue", size=12)
    d.arrow((400, 210), (690, 210))
    d.text(540, 234, "`for i in range(2, n + 1)`", size=13)
    d.text(540, 120, "base cases first", size=13)
    d.text(360, 342, "Both: each state once, `O(n)` time", size=14)
    return d


@diagram(T, "## 15. Big O of Dynamic Programming")
def big_o():
    d = D("dp-big-o", 720, 316, "Time equals states times work per state. On the left, the LCS table for two 5-letter words has 25 cells, each filled in one step: O(m times n). On the right, longest increasing subsequence: item i looks back at i earlier items, drawn as a triangle of 28 look-backs for 8 items: O(n squared).")
    d.title("Time = states x work per state")
    d.text(170, 70, "LCS: `5 x 5` cells, `1` step each", size=13)
    for r in range(5):
        for c in range(5):
            d.box(95 + c * 30, 88 + r * 30, 30, 30, None, r=0, tone="orange")
    d.box(70, 260, 200, 36, "`25` steps: `O(m x n)`", tone="green", size=14)
    d.text(530, 70, "LIS: item `i` looks back `i` times", size=13)
    for r in range(8):
        for c in range(r):
            d.box(420 + c * 26, 88 + r * 20, 26, 20, None, r=0, tone="orange")
        d.text(410, 98 + r * 20, f"`{r}`", anchor="end", size=11)
    d.box(430, 260, 200, 36, "`28` steps: `O(n^2)`", tone="yellow", size=14)
    return d
