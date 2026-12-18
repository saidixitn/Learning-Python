"""DSA Topic 1 diagrams: Big O and complexity."""
import math

from site_builder.diagrams import D, diagram

T = "topic-01-*"


@diagram(T, "## 1. Why Speed Depends on Input Size")
def phone_book():
    d = D("phone-book", 720, 370, "Searching a sorted list of 16 customer IDs for 63. A linear scan checks indexes 0 to 12, 13 checks. Binary search checks the middle and discards half each time: index 7, then 11, then 13, then 12, 4 checks. At n equals 1,000 the scan needs up to 1,000 checks and binary search 10; at one million, 1,000,000 against 20.")
    d.title("Find `63` in a sorted list of 16 IDs")
    ids = [3, 8, 12, 17, 21, 26, 30, 34, 41, 47, 52, 58, 63, 70, 77, 85]
    x0, cw = 24, 36
    probes = {7: 1, 11: 2, 13: 3, 12: 4}
    for i in range(16):
        d.text(x0 + i * cw + cw / 2, 84, f"`{i}`", size=10)
    for row, label in enumerate(("Linear scan: compare from index 0", "Binary search: compare the middle, discard half")):
        y = 98 + row * 88
        d.text(x0, y - 16 if row else 62, label, anchor="start", size=13)
        for i, v in enumerate(ids):
            if row == 0:
                tone = "green" if i == 12 else "orange" if i < 12 else "gray"
            else:
                tone = "green" if i == 12 else "orange" if i in probes else "gray"
            d.box(x0 + i * cw, y, cw, 34, f"`{v}`", r=0, tone=tone, size=12)
            if row == 0 and i <= 12:
                d.text(x0 + i * cw + cw / 2, y + 48, f"`{i + 1}`", size=11)
            if row == 1 and i in probes:
                d.text(x0 + i * cw + cw / 2, y + 48, f"`#{probes[i]}`", size=11)
        d.text(x0 + 16 * cw + 12, y + 17, "`13` checks" if row == 0 else "`4` checks", anchor="start", size=13)
    rows = [["`n`", "linear scan", "binary search"], ["`1,000`", "`1,000`", "`10`"], ["`1,000,000`", "`1,000,000`", "`20`"]]
    d.grid(120, 262, rows, 150, 30, size=12,
           tones={(0, 0): "gray", (0, 1): "gray", (0, 2): "gray", (2, 1): "red", (2, 2): "green", (1, 2): "green"})
    d.text(584, 307, "worst-case\nchecks", size=12, anchor="start")
    return d


@diagram(T, "## 2. Counting Steps, Not Seconds")
def count_steps():
    d = D("count-steps", 720, 300, "largest() reads each number once and does about two steps per number. A list of 10 takes 21 steps, 100 takes 201 steps and 1,000 takes 2,001 steps: ten times the input gives ten times the steps.")
    d.title("Each item costs about 2 steps")
    nums = [4, 17, 9, 23, 8]
    d.text(110, 91, "`numbers`", anchor="end", size=15)
    for i, v in enumerate(nums):
        d.box(120 + i * 74, 70, 74, 42, f"`{v}`", r=0, tone="blue")
        d.box(134 + i * 74, 122, 46, 26, "`+2`", r=3, tone="orange", size=13)
    d.text(110, 135, "steps", anchor="end", size=14)
    d.text(520, 135, "compare, maybe update", anchor="start", size=13)
    for r, (n, steps) in enumerate(((10, 21), (100, 201), (1000, 2001))):
        y = 186 + r * 36
        d.text(150, y + 13, f"`n = {n}`", anchor="end", size=14)
        w = max(6, steps / 2001 * 440)
        d.box(160, y, w, 26, None, r=2, tone="green")
        d.text(160 + w + 10, y + 13, f"`{steps:,}` steps", anchor="start", size=14)
    return d


@diagram(T, "## 3. Big O Notation")
def growth_curves():
    d = D("growth-curves", 720, 370, "Five growth curves on the same axes. O(1) is a horizontal line. O(log n) rises slowly and flattens. O(n) is a straight line. O(n log n) curves upward. O(n squared) rises steeply and leaves the chart first.")
    d.title("How the step count grows")
    x0, y0, w, h = 80, 320, 540, 250
    d.arrow((x0, y0), (x0 + w + 20, y0))
    d.arrow((x0, y0), (x0, y0 - h - 20))
    d.text(x0 + w / 2, y0 + 26, "Input size `n`", size=14)
    d.text(x0 + 10, y0 - h - 26, "Steps", anchor="start", size=14)
    top = 100

    def curve(f, label, ly=None):
        pts = []
        for k in range(0, 59):
            n = 1 + k * 0.5
            v = f(n)
            if v > top:
                break
            pts.append((round(x0 + (n - 1) / 29 * w, 1), round(y0 - v / top * h, 1)))
        d.line(*pts)
        lx, ly_ = pts[-1]
        if ly is not None:
            ly_ = ly
        d.text(lx + 8, ly_, f"`{label}`", anchor="start", size=14)

    curve(lambda n: 4, "O(1)")
    curve(lambda n: 3 * math.log2(n) + 4, "O(log n)")
    curve(lambda n: n * 1.0 + 4, "O(n)")
    curve(lambda n: n * math.log2(n) / 1.3 + 4, "O(n log n)", ly=y0 - h + 12)
    curve(lambda n: n * n / 1.2 + 4, "O(n^2)", ly=y0 - h + 12)
    return d


@diagram(T, "### Watch the growth")
def growth_table():
    d = D("growth-table", 720, 330, "Steps for each growth rate at four input sizes. At n equals one million, O(1) is 1 step, O(log n) is 20, O(n) is one million, O(n log n) is 20 million and O(n squared) is one trillion. Green is under a tenth of a second in Python, yellow is seconds, red is hours or more.")
    d.title("Steps at four input sizes")
    head = ["", "`O(1)`", "`O(log n)`", "`O(n)`", "`O(n log n)`", "`O(n^2)`"]
    data = [("10", "1", "3", "10", "33", "100"),
            ("100", "1", "7", "100", "664", "10,000"),
            ("1,000", "1", "10", "1,000", "9,966", "1,000,000"),
            ("1,000,000", "1", "20", "1,000,000", "20 million", "1 trillion")]
    rows = [head] + [[f"`n = {r[0]}`"] + [f"`{v}`" for v in r[1:]] for r in data]
    tones = {(0, c): "gray" for c in range(6)}
    for r in range(1, 5):
        tones[(r, 0)] = "blue"
        for c in range(1, 6):
            v = data[r - 1][c].replace(",", "")
            num = 20_000_000 if "million" in v else 10 ** 12 if "trillion" in v else int(v)
            tones[(r, c)] = "green" if num <= 1_000_000 else "yellow" if num <= 100_000_000 else "red"
    d.grid(24, 62, rows, 112, 40, size=13, tones=tones)
    for i, (tone, label) in enumerate((("green", "under 0.1 s"), ("yellow", "seconds"), ("red", "hours or more"))):
        x = 120 + i * 180
        d.box(x, 278, 26, 22, None, r=2, tone=tone)
        d.text(x + 36, 289, label, anchor="start", size=13)
    return d


@diagram(T, "## 4. O(1): Constant Time")
def o1_index():
    d = D("o1-index", 720, 300, "A list stores its slots side by side in memory, each 8 bytes wide, starting at address 1000. To read scores[3] the computer computes 1000 plus 3 times 8, which is 1024, and reads that one slot. One calculation, however long the list is.")
    d.title("Index = one calculation")
    vals = [72, 88, 95, 61, 79, 84]
    x0, cw = 150, 70
    d.text(x0 - 12, 103, "`scores`", anchor="end")
    for i, v in enumerate(vals):
        d.text(x0 + i * cw + cw / 2, 66, f"`{i}`", size=13)
        d.box(x0 + i * cw, 80, cw, 46, f"`{v}`", r=0, tone="yellow" if i == 3 else "blue")
        d.text(x0 + i * cw + cw / 2, 142, f"`@{1000 + 8 * i}`", size=12)
    d.text(360, 182, "Address = start + `i` x slot size", size=14)
    d.box(190, 202, 340, 46, "`1000 + 3 * 8 = 1024`", tone="orange")
    d.arrow((400, 202), (400, 156))
    d.text(360, 278, "Same single step for 6 items or 6 million", size=14)
    return d


@diagram(T, "## 5. O(n): Linear Time")
def linear_scan():
    d = D("linear-scan", 720, 300, "Linear search through a playlist of five songs. Finding City Lights checks four songs and stops at index 3. Finding Encore checks all five songs and returns minus 1, the worst case.")
    d.title("Linear search checks one item at a time")
    songs = ["Intro", "Sunrise", "Monsoon", "City Lights", "Outro"]
    x0, cw = 60, 120
    for row, (target, hit) in enumerate((("City Lights", 3), ("Encore", None))):
        y = 92 + row * 112
        checks = hit + 1 if hit is not None else 5
        note = f"Find `\"{target}\"`: `{checks}` checks" + ("" if hit is not None else ", the worst case")
        d.text(x0, y - 22, note, anchor="start", size=14)
        for i, s in enumerate(songs):
            tone = "green" if i == hit else ("orange" if i < checks else "gray")
            d.box(x0 + i * cw, y, cw, 44, s, r=0, size=13, tone=tone)
            if i < checks:
                d.text(x0 + i * cw + cw / 2, y + 58, f"`{i + 1}`", size=12)
    d.text(360, 286, "Result: `3`, then `-1`", size=13)
    return d


@diagram(T, "## 6. O(n^2): Quadratic Time")
def handshakes():
    d = D("handshakes", 720, 370, "A 5 by 5 grid of index pairs for the list 3, 8, 1, 9, 8. The nested loops compare only the cells above the diagonal, where j is greater than i: 10 pairs. The loop stops early at the seventh pair, (1, 4), where both values are 8, so pairs 8 to 10 are never compared. A table shows the pair count: 10 items give 45 pairs, 100 give 4,950 and 1,000 give 499,500, which is n times n minus 1 over 2.")
    d.title("Nested loops compare every pair `i < j`")
    vals = [3, 8, 1, 9, 8]
    x0, y0, c = 130, 100, 44
    d.text(x0 + 2.5 * c, 62, "`j` (value)", size=13)
    d.text(x0 - 62, y0 + 2.5 * c, "`i`", size=13)
    for k, v in enumerate(vals):
        d.text(x0 + k * c + c / 2, 86, f"`{k}` ({v})", size=11)
        d.text(x0 - 8, y0 + k * c + c / 2, f"`{k}` ({v})", size=11, anchor="end")
    order = 0
    for i in range(5):
        for j in range(5):
            if j > i:
                order += 1
                found = (i, j) == (1, 4)
                d.box(x0 + j * c, y0 + i * c, c, c, f"`{order}`", r=0, size=12, dashed=order > 7,
                      tone="green" if found else "orange" if order < 7 else None)
            else:
                d.box(x0 + j * c, y0 + i * c, c, c, None, r=0, tone="gray")
    d.text(x0 + 2.5 * c, 336, "`10` pairs in all; returns `True` at `#7`", size=13)
    rows = [["`n`", "pairs"], ["`5`", "`10`"], ["`10`", "`45`"], ["`100`", "`4,950`"], ["`1,000`", "`499,500`"]]
    tones = {(0, 0): "gray", (0, 1): "gray", (4, 1): "red", (3, 1): "yellow"}
    d.grid(450, 90, rows, 115, 38, size=13, tones=tones)
    d.text(565, 300, "`n(n - 1) / 2` = `O(n^2)`", size=14)
    return d


@diagram(T, "### Hidden nested loops")
def hidden_loop():
    d = D("hidden-loop", 720, 290, "The code for x in a, if x in b looks like one loop. When b is a list, each in check scans every item of b, so the work is a times b. When b is a set, the hash of x points to one slot, so each check is one step and the total is a plus b.")
    d.title("`x in b` can hide a second loop")
    d.box(30, 74, 250, 80, None, tone="blue")
    d.text(48, 100, "`for x in a:`", anchor="start", size=15)
    d.text(48, 128, "`    if x in b:`", anchor="start", size=15)
    d.text(155, 190, "list `b`: `O(a x b)`", size=14)
    d.text(155, 218, "set `b`: `O(a + b)`", size=14)
    d.text(340, 64, "`b` is a list: scan every item", anchor="start", size=13)
    for i in range(6):
        d.box(340 + i * 50, 78, 50, 38, f"`{i * 3 + 2}`", r=0, tone="orange", size=13)
    d.arrow((346, 130), (634, 130))
    d.text(340, 172, "`b` is a set: jump to one slot", anchor="start", size=13)
    for i in range(6):
        d.box(340 + i * 50, 186, 50, 38, None, r=0, tone="green" if i == 4 else "gray")
    d.text(565, 205, "`x`", size=13)
    d.arrow((565, 262), (565, 228))
    d.text(552, 266, "`hash(x)`", anchor="end", size=13)
    d.arrow((282, 104), (332, 97))
    return d


@diagram(T, "## 7. O(log n): Logarithmic Time")
def halving():
    d = D("halving", 720, 340, "Binary search on 16 items. Each step keeps one half: 16 items, then 8, then 4, then 2, then the single item searched for. Four halvings for 16 items; a million items need only 20.")
    d.title("Halve until one item is left")
    x0, cw, target = 150, 34, 11
    ranges = [(0, 16), (8, 16), (8, 12), (10, 12), (11, 12)]
    for r, (a, b) in enumerate(ranges):
        y = 66 + r * 48
        d.text(x0 - 14, y + 16, f"`{b - a}` left", anchor="end", size=14)
        for j in range(a, b):
            d.box(x0 + j * cw, y, cw, 32, f"`{j}`" if r == 4 or b - a <= 4 else None, r=0,
                  tone="yellow" if r == 4 else "blue", size=12)
    d.text(360, 318, "`16` items: `4` halvings. A million items: only `20`", size=14)
    return d


@diagram(T, "## 8. O(n log n): Linearithmic Time")
def nlogn_levels():
    d = D("nlogn-levels", 720, 340, "Merge sort on 8 numbers splits the list in half three times: one group of 8, two of 4, four of 2 and eight of 1. That is log n levels, and every level touches all n items, so the total is n log n.")
    d.title("`log n` levels, `n` steps on each")
    vals = [38, 27, 43, 3, 9, 82, 10, 15]
    cw, ch, cx = 34, 34, 330
    centres_prev = []
    for lvl in range(4):
        groups = 2 ** lvl
        size = 8 // groups
        gap = [0, 30, 24, 14][lvl]
        total = 8 * cw + (groups - 1) * gap
        x = cx - total / 2
        y = 70 + lvl * 64
        centres = []
        for g in range(groups):
            gx = x + g * (size * cw + gap)
            chunk = vals[g * size:(g + 1) * size]
            d.grid(gx, y, [[f"`{v}`" for v in chunk]], cw, ch, size=12,
                   tones={(0, c): ("green" if lvl == 3 else "blue") for c in range(size)})
            centres.append((gx + size * cw / 2, y))
        for i, (px, py) in enumerate(centres_prev):
            for k in (0, 1):
                qx, qy = centres[2 * i + k]
                d.line((px, py + ch + 2), (qx, qy - 2))
        centres_prev = centres
        d.text(30, y + ch / 2, f"Level {lvl}", anchor="start", size=13)
        d.text(560, y + ch / 2, f"`8` steps", anchor="start", size=13)
    d.text(360, 322, "`3` levels x `8` items = `n log n`", size=14)
    return d


@diagram(T, "## 9. Rules for Simplifying Big O")
def drop_terms():
    d = D("drop-terms", 720, 310, "The three terms of n squared plus 100n plus 5000 at n equals one million. n squared is one trillion and fills the whole bar. 100n is one hundred million and 5000 is five thousand; both bars are almost invisible. So the expression is O(n squared).")
    d.title("At `n = 1,000,000` only `n^2` matters")
    rows = [("n^2", "1,000,000,000,000", 520), ("100n", "100,000,000", 4), ("5000", "5,000", 2)]
    for r, (label, val, w) in enumerate(rows):
        y = 74 + r * 58
        d.text(130, y + 20, f"`{label}`", anchor="end", size=15)
        d.box(140, y, w, 40, f"`{val}`" if w > 100 else None, r=2, tone="red" if r == 0 else "gray", size=14)
        if w < 100:
            d.text(156, y + 20, f"`{val}`", anchor="start", size=14)
    d.box(160, 252, 400, 42, "`n^2 + 100n + 5000` is `O(n^2)`", tone="yellow")
    return d


@diagram(T, "### Adding and multiplying")
def add_multiply():
    d = D("add-multiply", 720, 310, "Two loops one after the other add: n plus n steps, which is O(n). A loop inside a loop multiplies: the inner n steps run n times, which is O(n squared).")
    d.title("Sequence adds, nesting multiplies")
    d.text(170, 66, "One after the other", size=14)
    d.box(50, 84, 240, 46, "Loop A: `n` steps", tone="orange", size=14)
    d.arrow((170, 132), (170, 154))
    d.box(50, 156, 240, 46, "Loop B: `n` steps", tone="orange", size=14)
    d.box(70, 236, 200, 44, "`n + n` = `O(n)`", tone="green", size=14)
    d.text(540, 66, "One inside the other", size=14)
    d.box(400, 84, 280, 132, None, tone="gray")
    d.text(540, 104, "Loop A: `n` times", size=14)
    d.box(430, 124, 220, 76, "Loop B: `n` steps\neach time", tone="orange", size=14)
    d.box(440, 236, 200, 44, "`n x n` = `O(n^2)`", tone="red", size=14)
    return d


@diagram(T, "## 10. Best, Average and Worst Case")
def best_worst():
    d = D("best-worst", 720, 300, "Linear search in the list 5, 12, 7, 30, 18, 9. Finding 5 takes one check, the best case. Finding 30 takes four checks, a typical case. Finding 99 checks all six items and fails, the worst case, which is what Big O describes.")
    d.title("Same list, different inputs")
    vals = [5, 12, 7, 30, 18, 9]
    cases = [("Best case", 5, 0), ("Typical case", 30, 3), ("Worst case", 99, None)]
    x0, cw = 330, 60
    for r, (name, target, hit) in enumerate(cases):
        y = 66 + r * 68
        checks = hit + 1 if hit is not None else 6
        d.text(40, y + 20, f"{name}\nFind `{target}`: `{checks}` check{'s' if checks > 1 else ''}", anchor="start", size=14, lh=21)
        for i, v in enumerate(vals):
            tone = "green" if i == hit else ("orange" if i < checks else "gray")
            d.box(x0 + i * cw, y, cw, 40, f"`{v}`", r=0, tone=tone, size=14)
    d.text(360, 280, "Big O promises the worst case: `O(n)`", size=14)
    return d


@diagram(T, "## 11. Amortized Time")
def amortized():
    d = D("amortized", 720, 330, "A list with 4 slots fills up. The next append moves the 4 items into a bigger block of 8 and adds the new item. Later, a full block of 8 moves into 16. Only 2 copies happen in 9 appends, so on average each append costs O(1). The picture doubles the size; Python grows by a smaller step.")
    d.title("Rare copies, cheap on average")
    cw, x0 = 34, 130
    rows = [(4, 4, None), (8, 4, 4), (16, 8, 8)]
    for r, (cap, copied, new) in enumerate(rows):
        y = 66 + r * 74
        d.text(x0 - 14, y + 18, f"`{cap}` slots", anchor="end", size=14)
        for j in range(cap):
            if j < copied:
                d.box(x0 + j * cw, y, cw, 36, f"`{j}`", r=0, tone="blue", size=12)
            elif j == new:
                d.box(x0 + j * cw, y, cw, 36, f"`{j}`", r=0, tone="yellow", size=12)
            else:
                d.box(x0 + j * cw, y, cw, 36, None, r=0, dashed=True)
        if r < 2:
            d.arrow((x0 + 14, y + 40), (x0 + 14, y + 70))
            d.text(x0 + 28, y + 55, f"full: copy `{rows[r + 1][1]}` items", anchor="start", size=12)
    d.text(360, 286, "`2` copies in `9` appends", size=14)
    d.text(360, 310, "Spread out, each append costs `O(1)` on average", size=13)
    return d


@diagram(T, "## 12. Space Complexity")
def in_place():
    d = D("in-place", 720, 300, "Reversing in place swaps the outer pair, then moves left and right inward, using only two index variables: O(1) extra space. Slicing items[::-1] builds a whole new list of n items: O(n) extra space.")
    d.title("Extra memory: in place or a copy")
    x0, cw = 70, 56
    for i in range(5):
        d.box(x0 + i * cw, 86, cw, 44, f"`{i + 1}`", r=0, tone="yellow" if i in (0, 4) else "blue")
    d.arrow((x0 + 28, 82), (x0 + 28, 64), (x0 + 4 * cw + 28, 64), (x0 + 4 * cw + 28, 82), both=True)
    d.text(x0 + 28, 146, "`left`", size=13)
    d.text(x0 + 4 * cw + 28, 146, "`right`", size=13)
    d.box(430, 86, 250, 44, "In place: `O(1)` extra", tone="green", size=14)
    for i in range(3):
        d.box(x0 + i * cw, 196, cw, 44, f"`{i + 1}`", r=0, tone="blue")
    d.arrow((x0 + 3 * cw + 6, 218), (x0 + 3 * cw + 46, 218))
    for i in range(3):
        d.box(x0 + 3 * cw + 52 + i * cw, 196, cw, 44, f"`{3 - i}`", r=0, tone="orange")
    d.text(x0 + 3 * cw + 24, 262, "`items[::-1]` builds a new list", size=13)
    d.box(500, 196, 180, 44, "Copy: `O(n)` extra", tone="red", size=14)
    return d


@diagram(T, "### Recursion uses space too")
def call_stack():
    d = D("call-stack", 720, 350, "The call stack for factorial(5). factorial(5) waits for factorial(4), which waits for factorial(3), down to factorial(1) at the top. Five frames are on the stack at once. Then each returns: 1, 2, 6, 24 and finally 120. Depth n means O(n) stack space.")
    d.title("Each waiting call keeps a frame")
    returns = {1: 1, 2: 2, 3: 6, 4: 24, 5: 120}
    for k, n in enumerate(range(5, 0, -1)):
        y = 270 - k * 46
        d.box(210, y, 240, 40, f"`factorial({n})`", tone="yellow" if n == 1 else "purple", size=14)
        d.text(470, y + 20, f"returns `{returns[n]}`", anchor="start", size=14)
    d.bracket(198, 86, 310, side="left", label="5 frames", size=14)
    d.text(330, 66, "top of the stack", size=13)
    d.text(360, 334, "Depth `n` means `O(n)` stack space", size=14)
    return d


@diagram(T, "## 13. The Cost of Python Operations")
def op_costs():
    d = D("op-costs", 720, 360, "Cost of common operations. Membership with in is O(n) for a list but O(1) for a dict or set. Reading by index or key is O(1). Adding is O(1). Removing the first list item is O(n), while deleting a dict key or discarding from a set is O(1). Sorting is O(n log n) for all three.")
    d.title("Green is cheap, red hides a loop")
    cols = ["List", "Dict", "Set"]
    xs = [260, 410, 560]
    for x, c in zip(xs, cols):
        d.box(x, 58, 140, 36, c, tone="gray", size=14)
    rows = [("Membership `in`", ("O(n)", "O(1)", "O(1)")),
            ("Read `[i]` `[k]`", ("O(1)", "O(1)", "-")),
            ("Add an item", ("O(1)", "O(1)", "O(1)")),
            ("Remove an item", ("O(n)", "O(1)", "O(1)")),
            ("Sort", ("O(n log n)", "O(n log n)", "O(n log n)"))]
    for r, (label, vals) in enumerate(rows):
        y = 100 + r * 44
        d.text(40, y + 20, label, anchor="start", size=14)
        for x, v in zip(xs, vals):
            tone = "gray" if v == "-" else "green" if v == "O(1)" else "red" if v == "O(n)" else "yellow"
            d.box(x, y, 140, 40, f"`{v}`", r=0, tone=tone, size=14)
    d.text(360, 336, "`append` is `O(1)` amortized; `pop(0)` and `insert(0, x)` shift every item", size=13)
    return d


@diagram(T, "## 14. Reading Constraints in an Interview")
def constraints():
    d = D("constraints", 720, 350, "How the largest input size points to the complexity you need. n up to 10 allows O(n factorial). Up to 20 allows O(2 to the n). Up to 500 allows O(n cubed). Up to 5,000 allows O(n squared). Up to a million needs O(n log n) or O(n). Larger needs O(log n) or O(1).")
    d.title("Read `n`, then pick the complexity")
    rows = [("n <= 10", "O(n!)", "red", "every ordering"),
            ("n <= 20", "O(2^n)", "red", "every subset"),
            ("n <= 500", "O(n^3)", "orange", "three nested loops"),
            ("n <= 5,000", "O(n^2)", "yellow", "two nested loops"),
            ("n <= 1,000,000", "O(n log n)", "green", "sort, hash map, heap"),
            ("bigger", "O(log n)", "green", "binary search, formula")]
    for r, (n, o, tone, how) in enumerate(rows):
        y = 62 + r * 46
        d.box(60, y, 180, 38, f"`{n}`" if n != "bigger" else "Bigger", tone="blue", size=14)
        d.arrow((244, y + 19), (282, y + 19))
        d.box(286, y, 140, 38, f"`{o}`", tone=tone, size=14)
        d.text(446, y + 19, how, anchor="start", size=13)
    return d
