"""DSA Topic 9 diagrams: binary search."""
from site_builder.diagrams import D, diagram

T = "topic-09-*"
PRICES = [3, 8, 12, 17, 23, 31, 38, 45, 52]


def cells(d, x, y, vals, cw=40, ch=34, tones=None, size=13, default="blue"):
    """A row of list cells. tones: {index: tone}."""
    tones = tones or {}
    for i, v in enumerate(vals):
        d.box(x + i * cw, y, cw, ch, f"`{v}`" if v != "" else None, r=0, tone=tones.get(i, default), size=size)


def under(d, x, y, cw, labels, size=12):
    """Pointer labels under cells. labels: {index: text}."""
    for i, s in labels.items():
        d.text(x + i * cw + cw / 2, y, f"`{s}`", size=size)


def pointer_labels(low, high, mid=None):
    labels = {}
    for name, k in (("low", low), ("mid", mid), ("high", high)):
        if k is not None:
            labels[k] = labels[k] + "/" + name if k in labels else name
    return labels


def frame(d, x0, y, vals, cw, ch, low, high, mid=None, found=False, size=13):
    tones = {k: "gray" for k in range(len(vals)) if k < low or k > high}
    if mid is not None:
        tones[mid] = "green" if found else "yellow"
    cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=size)
    under(d, x0, y + ch + 12, cw, pointer_labels(low, high, mid))


@diagram(T, "## 1. What Binary Search Is")
def guessing():
    d = D("guess-number", 720, 350, "Binary search for 73 in the integers 1 to 100. Compare 50: 73 is larger, so low becomes 51. Compare 75: smaller, high becomes 74. Compare 62: larger, low becomes 63. Compare 68: larger, low becomes 69. Compare 71: larger, low becomes 72. Compare 73: found. The range shrinks from 100 candidates to 50, 24, 12, 6 and 3, so 6 comparisons were needed.")
    d.title("Binary search for `73` in `1..100`")

    def X(v):
        return 66 + (v - 1) * 4.0

    rows = [(1, 100, 50, "`50 < 73`: low = `51`"), (51, 100, 75, "`75 > 73`: high = `74`"),
            (51, 74, 62, "`62 < 73`: low = `63`"), (63, 74, 68, "`68 < 73`: low = `69`"),
            (69, 74, 71, "`71 < 73`: low = `72`"), (72, 74, 73, "`73 == 73`: found")]
    for r, (lo, hi, g, note) in enumerate(rows):
        y = 60 + r * 38
        last = r == len(rows) - 1
        d.box(X(lo), y, X(hi) - X(lo) + 5, 26, None, r=2, tone="green" if last else "blue")
        d.box(X(g) - 5, y - 3, 14, 32, None, r=2, tone="green" if last else "yellow")
        d.text(X(lo) - 8, y + 13, f"`{lo}-{hi}`", anchor="end", size=12)
        d.text(488, y + 13, note, anchor="start", size=13)
    d.line((X(1), 296), (X(100) + 5, 296))
    for v in (1, 25, 50, 75, 100):
        d.line((X(v) + 2, 292), (X(v) + 2, 300))
        d.text(X(v) + 2, 312, f"`{v}`", size=12)
    d.text(360, 336, "Candidates left: `100, 50, 24, 12, 6, 3`. At most `7` comparisons for `100` values", size=13)
    return d


@diagram(T, "### Searching sorted strings")
def dictionary():
    d = D("dictionary-search", 720, 330, "Binary search for Jaipur in the sorted list Agra, Bhopal, Chennai, Delhi, Goa, Jaipur, Kochi, Mumbai, Pune. Step 1: low 0, high 8, mid 4 is Goa, which sorts before Jaipur, so low becomes 5. Step 2: low 5, high 8, mid 6 is Kochi, which sorts after Jaipur, so high becomes 5. Step 3: low and high are 5, mid 5 is Jaipur: found after 3 comparisons.")
    d.title("Binary search on sorted strings: `\"Jaipur\"`")
    cities = ["Agra", "Bhopal", "Chennai", "Delhi", "Goa", "Jaipur", "Kochi", "Mumbai", "Pune"]
    x0, cw, ch = 45, 70, 30
    rows = [(0, 8, 4, "Step 1: `\"Goa\" < \"Jaipur\"`, so low = `5`"),
            (5, 8, 6, "Step 2: `\"Kochi\" > \"Jaipur\"`, so high = `5`"),
            (5, 5, 5, "Step 3: `\"Jaipur\"` found at index `5`")]
    for r, (lo, hi, mid, note) in enumerate(rows):
        y = 60 + r * 88
        frame(d, x0, y, cities, cw, ch, lo, hi, mid, found=r == 2, size=12)
        d.text(x0, y + ch + 34, note, anchor="start", size=13)
    return d


@diagram(T, "## 2. The Classic Loop")
def three_cases():
    d = D("three-cases", 720, 370, "The three cases of the classic loop. Compare items[mid] with the target. If they are equal, return mid. If items[mid] is smaller, the left half including mid cannot contain the target and low moves to mid plus 1. If it is larger, the right half including mid is discarded and high moves to mid minus 1.")
    d.title("Look at the middle: three cases")
    x0, cw = 135, 50
    cells(d, x0, 60, PRICES, cw=cw, ch=36, tones={4: "yellow"}, size=14)
    under(d, x0, 110, cw, {0: "low", 4: "mid", 8: "high"})
    cases = [("`items[mid] == target`", "return `mid`", None, "green"),
             ("`items[mid] < target`", "`low = mid + 1`", range(0, 5), "orange"),
             ("`items[mid] > target`", "`high = mid - 1`", range(4, 9), "orange")]
    for r, (cond, action, gone, tone) in enumerate(cases):
        y = 140 + r * 74
        d.text(30, y + 14, cond, anchor="start", size=14)
        d.box(30, y + 30, 170, 30, action, r=3, tone=tone, size=13)
        if gone is None:
            d.text(250, y + 30, "found it: stop", anchor="start", size=14)
            continue
        tones = {k: "red" for k in gone}
        cells(d, 250, y + 14, PRICES, cw=36, ch=30, tones=tones, size=12)
        side = "left" if 0 in gone else "right"
        d.text(250 + 9 * 36 + 14, y + 29, f"drop the {side}\nhalf and `mid`", anchor="start", size=13)
    return d


@diagram(T, "### Tracing low, high and mid")
def trace_found():
    d = D("trace-found", 720, 300, "Searching for 45 in 3, 8, 12, 17, 23, 31, 38, 45, 52. Step 1: low 0, high 8, mid 4 holds 23, smaller than 45, so low moves right. Step 2: low 5, high 8, mid 6 holds 38, still smaller, so low moves right again. Step 3: low 7, high 8, mid 7 holds 45: found. Grey cells are outside the search space.")
    d.title("Searching for `45`, step by step")
    x0, cw, ch = 110, 48, 34
    steps = [(0, 8, 4, "`23 < 45`: go right"), (5, 8, 6, "`38 < 45`: go right"), (7, 8, 7, "`45`: found at `7`")]
    for r, (lo, hi, mid, note) in enumerate(steps):
        y = 60 + r * 66
        frame(d, x0, y, PRICES, cw, ch, lo, hi, mid, found=r == 2)
        d.text(x0 - 14, y + ch / 2, f"Step {r + 1}", anchor="end", size=13)
        d.text(x0 + 9 * cw + 16, y + ch / 2, note, anchor="start", size=13)
    d.text(360, 276, "`3` looks for `9` items. Grey cells are ruled out", size=14)
    return d


@diagram(T, "### When the target is missing")
def trace_missing():
    d = D("trace-missing", 720, 360, "Searching for 20, which is not in the list. mid 4 holds 23, too large, so high moves left. mid 1 holds 8, too small, so low moves right. mid 2 holds 12, low moves right. mid 3 holds 17, low moves right. Now low is 4 and high is 3: the search space is empty and the function returns minus 1. low, 4, is the index where 20 would be inserted.")
    d.title("Searching for `20`: low passes high")
    x0, cw, ch = 90, 44, 30
    steps = [(0, 8, 4, "`23 > 20`: go left"), (0, 3, 1, "`8 < 20`: go right"), (2, 3, 2, "`12 < 20`: go right"),
             (3, 3, 3, "`17 < 20`: go right")]
    for r, (lo, hi, mid, note) in enumerate(steps):
        y = 58 + r * 56
        frame(d, x0, y, PRICES, cw, ch, lo, hi, mid, size=12)
        d.text(x0 + 9 * cw + 16, y + ch / 2, note, anchor="start", size=13)
    y = 58 + 4 * 56
    cells(d, x0, y, PRICES, cw=cw, ch=ch, default="gray", size=12)
    d.box(x0 + 4 * cw - 1, y - 3, 3, ch + 6, None, r=0, tone="red")
    under(d, x0, y + ch + 12, cw, {3: "high", 4: "low"})
    d.text(x0 + 9 * cw + 16, y + ch / 2, "`low > high`: stop, `-1`\n20 would go at `low = 4`", anchor="start", size=13, lh=20)
    return d


@diagram(T, "## 3. The Precondition: Sorted Data")
def precondition():
    d = D("needs-sorted", 720, 330, "Top: binary search for 12 on the unsorted list 31, 8, 52, 17, 3, 45, 23, 12, 38 compares 3, then 23, then 45, and reports not found, although 12 is at index 7: the comparison with 23 discarded it. Bottom: on the sorted list it compares 23, then 8, then 12 and finds it at index 2.")
    d.title("Binary search needs sorted data")
    x0, cw = 60, 50
    shuffled = [31, 8, 52, 17, 3, 45, 23, 12, 38]
    d.text(x0, 66, "Unsorted: search for `12`", anchor="start", size=14)
    order = {4: 1, 6: 2, 5: 3}
    tones = {k: "yellow" for k in order}
    tones[7] = "red"
    cells(d, x0, 96, shuffled, cw=cw, ch=36, tones=tones, size=14)
    for k, n in order.items():
        d.text(x0 + k * cw + cw / 2, 86, f"`{n}`", size=12)
    d.text(x0 + 7 * cw + cw / 2, 148, "cut away", size=12)
    d.text(536, 114, "says `-1`: wrong", anchor="start", size=14)
    d.text(x0, 196, "Sorted: search for `12`", anchor="start", size=14)
    srt = sorted(shuffled)
    order2 = {4: 1, 1: 2, 2: 3}
    tones2 = {4: "yellow", 1: "yellow", 2: "green"}
    cells(d, x0, 226, srt, cw=cw, ch=36, tones=tones2, size=14)
    for k, n in order2.items():
        d.text(x0 + k * cw + cw / 2, 216, f"`{n}`", size=12)
    d.text(536, 244, "found at `2`", anchor="start", size=14)
    d.text(360, 300, "Small numbers above the cells: the order of the looks", size=13)
    return d


@diagram(T, "## 4. Why It Is O(log n)")
def log_steps():
    d = D("log-steps", 720, 316, "Left: halving one million items gives 500,000, 250,000, 125,000, 62,500 and so on, reaching 1 item after 20 halvings. Right: the worst-case number of comparisons is 7 for 100 items, 10 for 1,000, 20 for a million and 30 for a billion.")
    d.title("Halving reaches 1 item in about `log2(n)` steps")
    d.text(180, 62, "Halving a million items", size=14)
    sizes = ["1,000,000", "500,000", "250,000", "125,000", "62,500"]
    for k, s in enumerate(sizes):
        y = 80 + k * 34
        w = 220 / 2 ** k
        d.box(30, y, w, 24, None, r=0, tone="blue")
        d.text(30 + w + 8, y + 12, f"`{s}`", anchor="start", size=12)
    d.text(44, 256, "...", anchor="start", size=14)
    d.box(30, 270, 4, 24, None, r=0, tone="green")
    d.text(42, 282, "`1` item after `20` halvings", anchor="start", size=12)
    d.line((360, 60), (360, 300), dashed=True)
    d.text(540, 62, "Most comparisons", size=14)
    rows = [("100", 7), ("1,000", 10), ("1 million", 20), ("1 billion", 30)]
    for k, (n, steps) in enumerate(rows):
        y = 90 + k * 46
        d.text(484, y + 13, f"`{n}`", anchor="end", size=13)
        d.box(494, y, steps * 5, 26, None, r=2, tone="green")
        d.text(494 + steps * 5 + 8, y + 13, f"`{steps}`", anchor="start", size=13)
    d.text(540, 290, "Double `n`: `+1` step", size=14)
    return d


@diagram(T, "## 5. Off-by-One Traps")
def templates():
    d = D("two-templates", 720, 350, "Template A for an exact match: high starts at len minus 1 and points at the last candidate, so the loop runs while low is less than or equal to high. Template B for a boundary: high starts at len, one past the end, so the loop runs while low is less than high and stops when they are equal.")
    d.title("Two templates: where does `high` point?")
    vals = [3, 8, 12, 17, 23]
    x0, cw = 200, 56
    d.text(30, 70, "Template A", anchor="start", size=15)
    d.text(30, 92, "exact match", anchor="start", size=12)
    cells(d, x0, 66, vals, cw=cw, ch=36, size=14)
    under(d, x0, 116, cw, {0: "low", 4: "high = len - 1"})
    d.text(x0 + 5 * cw + 24, 84, "`while low <= high`", anchor="start", size=14)
    d.text(360, 146, "`high` points AT the last candidate", size=13)
    d.text(30, 200, "Template B", anchor="start", size=15)
    d.text(30, 222, "boundary", anchor="start", size=12)
    cells(d, x0, 196, vals, cw=cw, ch=36, size=14)
    d.box(x0 + 5 * cw, 196, cw, 36, None, r=0, dashed=True)
    under(d, x0, 246, cw, {0: "low", 5: "high = len"})
    d.text(x0 + 6 * cw + 24, 214, "`while low < high`", anchor="start", size=14)
    d.text(360, 276, "`high` points ONE PAST the last candidate", size=13)
    d.text(360, 318, "Pick one template per problem. Never mix their lines", size=14)
    return d


@diagram(T, "### Two classic bugs")
def bugs():
    d = D("binary-search-bugs", 720, 320, "Bug 1: with the list [5], low and high are both 0. The condition low less than high is false, so the loop never runs, 5 is never compared and the result is minus 1. Bug 2: with [1, 2] and target 2, mid is 0, and low = mid sets low to 0 again, so the loop repeats forever.")
    d.title("Two classic binary search bugs")
    d.box(20, 54, 330, 250, None, tone="gray")
    d.box(370, 54, 330, 250, None, tone="gray")
    d.text(185, 78, "Bug 1: `while low < high`", size=14)
    d.box(160, 110, 50, 40, "`5`", r=0, tone="red", size=15)
    d.text(185, 166, "`low = high = 0`", size=12)
    d.text(185, 210, "`0 < 0` is false:", size=13)
    d.text(185, 234, "the loop never runs", size=13)
    d.box(85, 254, 200, 32, "returns `-1`: wrong", tone="red", size=13)
    d.text(535, 78, "Bug 2: `low = mid`", size=14)
    cells(d, 485, 110, [1, 2], cw=50, ch=40, tones={0: "yellow"}, size=15)
    d.text(510, 166, "`low/mid`", size=12)
    d.text(560, 166, "`high`", size=12)
    d.arrow((510, 178), (510, 196), (450, 196), (450, 98), (500, 98), (500, 106))
    d.text(535, 218, "`1 < 2`, so `low = mid = 0`", size=13)
    d.text(535, 240, "nothing changes", size=13)
    d.box(435, 254, 200, 32, "loops forever", tone="red", size=13)
    return d


@diagram(T, "## 6. First and Last Position of a Target")
def bounds():
    d = D("lower-upper-bound", 720, 330, "The sorted list 5, 7, 7, 8, 8, 8, 10 with three copies of 8 at indexes 3, 4 and 5. The lower bound, bisect_left, is 3: the first element that is at least 8. The upper bound, bisect_right, is 6: the first element greater than 8. The last 8 is at 6 minus 1, which is 5, and the count is 6 minus 3, which is 3.")
    d.title("Lower bound and upper bound of `8`")
    days = [5, 7, 7, 8, 8, 8, 10]
    x0, cw = 164, 56
    for i in range(7):
        d.text(x0 + i * cw + cw / 2, 68, f"`{i}`", size=12)
    cells(d, x0, 82, days, cw=cw, ch=40, tones={3: "yellow", 4: "yellow", 5: "yellow"}, size=15)
    for idx, lab, sub in ((3, "lower bound = `3`", "first item `>= 8`"), (6, "upper bound = `6`", "first item `> 8`")):
        x = x0 + idx * cw + cw / 2
        d.arrow((x, 166), (x, 128))
        d.text(x, 182, lab, size=13)
        d.text(x, 202, sub, size=12)
    d.hbracket(x0 + 3 * cw + 2, x0 + 6 * cw - 2, 226, "three `8`s", size=13)
    d.text(360, 290, "first `8` at `3`, last `8` at `6 - 1 = 5`, count `= 6 - 3 = 3`", size=14)
    return d


@diagram(T, "### Lower bound step by step")
def lower_bound_frames():
    d = D("lower-bound-steps", 720, 340, "Template B finding the first 8 in 5, 7, 7, 8, 8, 8, 10. high starts at 7, one past the end. Step 1: mid 3 holds 8, which is not less than 8, so high moves to 3 and mid stays a candidate. Step 2: mid 1 holds 7, less than 8, so low moves to 2. Step 3: mid 2 holds 7, so low moves to 3. Now low equals high equals 3, the answer.")
    d.title("Lower bound: on a match, keep looking left")
    days = [5, 7, 7, 8, 8, 8, 10]
    x0, cw, ch = 100, 48, 32
    steps = [(0, 7, 3, "`8`: not `< 8`, `high = 3`"), (0, 3, 1, "`7 < 8`: `low = 2`"), (2, 3, 2, "`7 < 8`: `low = 3`")]
    for r, (lo, hi, mid, note) in enumerate(steps):
        y = 58 + r * 62
        tones = {k: "gray" for k in range(7) if k < lo or k >= hi}
        tones[mid] = "yellow"
        cells(d, x0, y, days, cw=cw, ch=ch, tones=tones, size=13)
        d.box(x0 + 7 * cw, y, cw, ch, None, r=0, dashed=True)
        under(d, x0, y + ch + 12, cw, pointer_labels(lo, hi, mid))
        d.text(x0 + 8 * cw + 16, y + ch / 2, note, anchor="start", size=13)
    y = 58 + 3 * 62
    tones = {k: "gray" for k in range(7)}
    tones[3] = "green"
    cells(d, x0, y, days, cw=cw, ch=ch, tones=tones, size=13)
    d.box(x0 + 7 * cw, y, cw, ch, None, r=0, dashed=True)
    under(d, x0, y + ch + 12, cw, {3: "low/high"})
    d.text(x0 + 8 * cw + 16, y + ch / 2, "`low == high == 3`: answer", anchor="start", size=13)
    d.text(360, 318, "The dashed cell is index `7`, one past the end", size=13)
    return d


@diagram(T, "## 7. The bisect Module")
def grade_bands():
    d = D("grade-bands", 720, 340, "Exam scores from 0 to 100 split into grade bands by the cutoffs 60, 70, 80 and 90: F below 60, then D, C, B, and A from 90. bisect_right on the cutoffs returns the number of cutoffs less than or equal to the score. For 75 that is 2, so letters[2] gives C. 33 gives F, 60 gives D and 95 gives A.")
    d.title("`bisect_right` turns a score into a grade")

    def X(v):
        return 60 + v * 6

    bands = [(0, 60, "F", "red"), (60, 70, "D", "gray"), (70, 80, "C", "yellow"), (80, 90, "B", "gray"), (90, 100, "A", "green")]
    for a, b, lab, tone in bands:
        d.box(X(a), 96, X(b) - X(a), 44, f"`{lab}`", r=0, tone=tone, size=16)
    for c in (0, 60, 70, 80, 90, 100):
        d.text(X(c), 82, f"`{c}`", size=12)
    for s, g in ((33, "F"), (60, "D"), (75, "C"), (95, "A")):
        d.arrow((X(s), 186), (X(s), 146))
        d.text(X(s), 200, f"`{s}`: {g}", size=13)
    d.text(360, 246, "`bisect_right((60, 70, 80, 90), 75)` is `2`", size=14)
    d.text(360, 272, "`\"FDCBA\"[2]` is `\"C\"`", size=14)
    d.text(360, 312, "The same trick works for tax bands and shipping prices", size=13)
    return d


@diagram(T, "## 8. Search Insert Position")
def insert_pos():
    d = D("insert-position", 720, 300, "Booking slots at 9, 11, 13 and 16 o'clock. A new 14 o'clock booking goes at index 3, between 13 and 16, which is the lower bound of 14. A booking at 8 would go at index 0 and one at 17 at index 4, the end.")
    d.title("Where does a 14:00 booking go?")
    x0, cw = 180, 80
    slots = [9, 11, 13, 16]
    for i in range(5):
        d.text(x0 + i * cw + cw / 2, 140, f"`{i}`", size=12)
    cells(d, x0, 154, slots, cw=cw, ch=42, size=15)
    d.box(x0 + 4 * cw, 154, cw, 42, None, r=0, dashed=True)
    d.box(x0 + 3 * cw - 28, 66, 56, 40, "`14`", r=3, tone="yellow", size=15)
    d.arrow((x0 + 3 * cw, 108), (x0 + 3 * cw, 150))
    d.text(x0 + 3 * cw + 40, 86, "goes at index `3`", anchor="start", size=14)
    d.text(x0 - 30, 175, "`8` goes\nat `0`", anchor="end", size=13)
    d.text(x0 + 4 * cw + cw / 2, 218, "`17` goes at `4`", size=13)
    d.text(360, 268, "Search insert position = lower bound = `bisect_left`", size=14)
    return d


@diagram(T, "## 9. Search in a Rotated Sorted Array")
def rotated():
    d = D("rotated-search", 720, 400, "The night bus departure hours 18, 20, 22, 23, 1, 3, 5 drawn as bar heights: two ascending runs with a drop after 23. Searching for 3: mid is index 3, value 23. The left half 18 to 23 is sorted and 3 is not in its range, so the search continues to the right. In the range 1, 3, 5, mid is index 5, value 3: found.")
    d.title("Rotated list: one half is always sorted")
    buses = [18, 20, 22, 23, 1, 3, 5]
    x0, cw = 170, 50
    base = 160
    for i, v in enumerate(buses):
        h = 10 + v * 4.6
        d.box(x0 + i * cw + 8, base - h, cw - 16, h, None, r=0, tone="green" if i <= 3 else "blue")
        d.text(x0 + i * cw + cw / 2, base + 14, f"`{v}`", size=12)
    d.text(x0 + 4 * cw + 50, 76, "the cut", anchor="start", size=13)
    d.arrow((x0 + 4 * cw + 44, 80), (x0 + 4 * cw + 2, 130))
    d.text(x0 - 16, 110, "bus\nhours", anchor="end", size=13)
    y1 = 238
    frame(d, x0, y1, buses, cw, 32, 0, 6, 3)
    d.hbracket(x0 + 2, x0 + 4 * cw - 2, y1 - 6, None, down=False)
    d.text(x0 + 2 * cw, y1 - 30, "sorted half", size=12)
    d.text(x0 + 7 * cw + 16, y1 + 16, "`3` is not in `18..23`:\ngo right", anchor="start", size=13, lh=20)
    y2 = 322
    frame(d, x0, y2, buses, cw, 32, 4, 6, 5, found=True)
    d.text(x0 + 7 * cw + 16, y2 + 16, "`3`: found at `5`", anchor="start", size=13)
    return d


@diagram(T, "### Finding the rotation point")
def rotation_point():
    d = D("rotation-point", 720, 340, "Finding the smallest departure hour in 18, 20, 22, 23, 1, 3, 5 by comparing mid with the last element of the range. mid 3 holds 23, greater than 5, so the drop is to the right: low becomes 4. mid 5 holds 3, not greater than 5, so high becomes 5. mid 4 holds 1, not greater than 3, so high becomes 4. low equals high equals 4: the smallest element is 1.")
    d.title("Find the drop: compare `mid` with `high`")
    buses = [18, 20, 22, 23, 1, 3, 5]
    x0, cw, ch = 120, 50, 32
    steps = [(0, 6, 3, "`23 > 5`: go right, `low = 4`"), (4, 6, 5, "`3 <= 5`: `high = 5`"),
             (4, 5, 4, "`1 <= 3`: `high = 4`")]
    for r, (lo, hi, mid, note) in enumerate(steps):
        y = 58 + r * 64
        tones = {k: "gray" for k in range(7) if k < lo or k > hi}
        tones[hi] = "orange"
        tones[mid] = "yellow"
        cells(d, x0, y, buses, cw=cw, ch=ch, tones=tones, size=13)
        under(d, x0, y + ch + 12, cw, pointer_labels(lo, hi, mid))
        d.text(x0 + 7 * cw + 16, y + ch / 2, note, anchor="start", size=13)
    y = 58 + 3 * 64
    tones = {k: "gray" for k in range(7)}
    tones[4] = "green"
    cells(d, x0, y, buses, cw=cw, ch=ch, tones=tones, size=13)
    under(d, x0, y + ch + 12, cw, {4: "low/high"})
    d.text(x0 + 7 * cw + 16, y + ch / 2, "smallest: `1` at index `4`", anchor="start", size=13)
    d.text(360, 322, "Yellow: `mid`.  Orange: the item at `high`", size=13)
    return d


@diagram(T, "## 10. Find a Peak Element")
def peak():
    d = D("find-peak", 720, 340, "The readings 1, 3, 7, 4, 2, 6, 5 drawn as a line with two peaks, 7 and 6. Step 1: mid 3 holds 4 and the next reading is 2, a decrease, so high becomes 3. Step 2: mid 1 holds 3 and the next is 7, an increase, so low becomes 2. Step 3: mid 2 holds 7 and the next is 4, a decrease, so high becomes 2 and equals low: the peak is at index 2.")
    d.title("Find a peak: move toward the larger neighbour")
    readings = [1, 3, 7, 4, 2, 6, 5]
    pts = [(60 + i * 56, 286 - h * 28) for i, h in enumerate(readings)]
    d.line((40, 300), (420, 300))
    d.line(*pts)
    visit = {3: "1", 1: "2", 2: "3"}
    for i, (x, y) in enumerate(pts):
        tone = "green" if i == 2 else "yellow" if i in visit else "blue"
        d.circle(x, y, 15, f"`{readings[i]}`", tone=tone, size=12)
        d.text(x, 316, f"`{i}`", size=12)
        if i in visit and i != 2:
            d.text(x, y - 28, f"step `{visit[i]}`", size=12)
    d.text(pts[2][0], pts[2][1] - 28, "step `3`: peak", size=12)
    notes = [("mid `3`: `4 > 2`, falling\n`high = 3`", "orange"),
             ("mid `1`: `3 < 7`, rising\n`low = 2`", "orange"),
             ("mid `2`: `7 > 4`, falling\n`high = 2 = low`: peak", "green")]
    for k, (txt, tone) in enumerate(notes):
        d.box(450, 60 + k * 76, 250, 60, txt, tone=tone, size=12)
    d.text(575, 300, "Rising: a peak lies to the right", size=12)
    return d


@diagram(T, "## 11. Square Root by Binary Search")
def sqrt_tiles():
    d = D("sqrt-tiles", 720, 330, "Candidate roots 0 to 10 with their squares. r times r is at most 50 for r from 0 to 7, shown green with the answer 7 in yellow, and greater than 50 from 8, shown red. Binary search on the range 0 to 50 compares mid values 25, 12, 5, 8, 6 and 7, and returns 7, the last candidate whose square is at most 50.")
    d.title("Integer square root of `50`")
    x0, cw = 150, 40
    d.text(x0 - 10, 88, "`r`", anchor="end", size=13)
    vals = list(range(11))
    tones = {r: ("green" if r * r <= 50 else "red") for r in vals}
    tones[7] = "yellow"
    cells(d, x0, 70, vals, cw=cw, ch=36, tones=tones, size=14)
    d.text(x0 - 10, 124, "`r*r`", anchor="end", size=12)
    for r in vals:
        d.text(x0 + r * cw + cw / 2, 124, f"`{r * r}`", size=11)
    d.hbracket(x0 + 2, x0 + 8 * cw - 2, 142, "yes: `r*r <= 50`", size=13)
    d.hbracket(x0 + 8 * cw + 2, x0 + 11 * cw - 2, 142, "no", size=13)
    steps = ["mid `25`: `625 > 50`, high = `24`",
             "mid `12`: `144 > 50`, high = `11`",
             "mid `5`: `25 <= 50`, answer `5`, low = `6`",
             "mid `8`: `64 > 50`, high = `7`",
             "mid `6`: `36 <= 50`, answer `6`, low = `7`",
             "mid `7`: `49 <= 50`, answer `7`, low = `8`"]
    for k, s in enumerate(steps):
        col, row = divmod(k, 3)
        d.text(30 + col * 360, 200 + row * 28, f"`{k + 1}`  {s}", anchor="start", size=13)
    d.text(360, 298, "`low > high`: stop and return `7`, the last yes", size=14)
    return d


@diagram(T, "## 12. Binary Search on the Answer")
def truck_capacity():
    d = D("truck-capacity", 720, 350, "The smallest truck capacity that delivers parcels weighing 1 to 10 within 5 days. Capacities 10 to 14 need more than 5 days and fail, shown red; 15 and above need 5 days or fewer, shown green. Binary search between 10 and 55 tries 32 yes, 21 yes, 15 yes, 12 no and 14 no, and returns 15, the first capacity that works.")
    d.title("The smallest truck that delivers in `5` days")
    # truck
    d.box(40, 66, 120, 52, "capacity `c`?", r=3, tone="blue", size=12)
    d.box(160, 82, 44, 36, None, r=6, tone="gray")
    d.circle(70, 124, 10, tone="gray")
    d.circle(176, 124, 10, tone="gray")
    d.arrow((216, 96), (262, 96))
    d.text(274, 96, "done within `5` days?", anchor="start", size=14)
    weights = list(range(1, 11))

    def days(cap):
        n, load = 1, 0
        for w in weights:
            if load + w > cap:
                n, load = n + 1, 0
            load += w
        return n

    x0, cw = 130, 50
    caps = list(range(10, 21))
    d.text(x0 - 12, 177, "`c`", anchor="end", size=13)
    tones = {i: ("green" if days(c) <= 5 else "red") for i, c in enumerate(caps)}
    cells(d, x0, 160, caps, cw=cw, ch=34, tones=tones, size=13)
    for i, c in enumerate(caps):
        d.text(x0 + i * cw + cw / 2, 208, f"`{days(c)}`", size=12)
    d.text(x0 - 12, 208, "days", anchor="end", size=12)
    d.arrow((x0 + 5.5 * cw, 150), (x0 + 5.5 * cw, 132))
    d.text(x0 + 5.5 * cw + 14, 134, "first yes", anchor="start", size=13)
    low, high, tries = max(weights), sum(weights), []
    while low < high:
        mid = (low + high) // 2
        ok = days(mid) <= 5
        tries.append((mid, ok))
        if ok:
            high = mid
        else:
            low = mid + 1
    d.text(360, 252, f"Binary search from `{max(weights)}` to `{sum(weights)}`:", size=14)
    for k, (m, ok) in enumerate(tries):
        d.box(40 + k * 108, 272, 98, 32, f"`{m}`: {'yes' if ok else 'no'}", tone="green" if ok else "red", size=13)
    d.box(40 + len(tries) * 108, 272, 98, 32, f"answer `{low}`", tone="yellow", size=13)
    d.text(360, 330, "Monotonic: once a capacity works, every bigger one works", size=13)
    return d


@diagram(T, "### Checking one capacity")
def loading():
    d = D("truck-loading", 720, 340, "Loading parcels 1 to 10 in order with capacity 15. Day 1 carries 1, 2, 3, 4 and 5, exactly 15. Day 2 carries 6 and 7, a load of 13, because adding 8 would exceed 15. Day 3 carries 8, day 4 carries 9 and day 5 carries 10. Five days in total, so capacity 15 meets a 5-day deadline.")
    d.title("Capacity `15`: load parcels in order")
    x0, unit = 140, 14
    loads = [[1, 2, 3, 4, 5], [6, 7], [8], [9], [10]]
    nxt = [6, 8, 9, 10, None]
    for k, parcels in enumerate(loads):
        y = 64 + k * 44
        d.text(x0 - 14, y + 15, f"Day {k + 1}", anchor="end", size=14)
        x = x0
        for w in parcels:
            d.box(x, y, w * unit, 30, f"`{w}`", r=2, tone="blue", size=12)
            x += w * unit
        if nxt[k]:
            d.box(x, y, nxt[k] * unit, 30, None, r=2, dashed=True, tone="red")
        d.text(x0 + 15 * unit + 120, y + 15, f"load `{sum(parcels)}`", anchor="start", size=13)
    xl = x0 + 15 * unit
    d.line((xl, 56), (xl, 290), dashed=True)
    d.text(xl, 306, "capacity `15`", size=13)
    d.text(360, 330, "Red dashed: the next parcel would go over, so a new day starts", size=13)
    return d


@diagram(T, "## 13. Search a 2-D Sorted Matrix")
def matrix_flat():
    d = D("matrix-as-list", 720, 350, "A fully sorted 3 by 4 matrix, rows 1 3 5 7, 10 11 16 20 and 23 30 34 60, read row by row as one sorted list of 12 items. Position 6 of the flat list is row 6 // 4 = 1 and column 6 % 4 = 2, which holds 16. Binary search on the flat list checks positions 5, 8 and 6.")
    d.title("A fully sorted grid is one long list")
    grid = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    gx, gy, gw, gh = 60, 64, 56, 38
    for r in range(3):
        d.text(gx - 12, gy + r * gh + gh / 2, f"`{r}`", anchor="end", size=12)
        cells(d, gx, gy + r * gh, grid[r], cw=gw, ch=gh, tones={2: "yellow"} if r == 1 else {}, size=13)
    for c in range(4):
        d.text(gx + c * gw + gw / 2, gy - 12, f"`{c}`", size=12)
    d.text(330, 90, "`r, c = divmod(6, 4)`", anchor="start", size=14)
    d.text(330, 118, "row `1`, column `2`: value `16`", anchor="start", size=14)
    flat = [v for row in grid for v in row]
    x0, cw = 60, 50
    for i in range(12):
        d.text(x0 + i * cw + cw / 2, 222, f"`{i}`", size=11)
    cells(d, x0, 236, flat, cw=cw, ch=34, tones={6: "yellow"}, size=12)
    d.text(360, 296, "Binary search checks positions `5` (11), `8` (23), `6` (16)", size=13)
    d.text(360, 322, "`O(log(rows x cols))`", size=13)
    return d


@diagram(T, "### Staircase search")
def staircase():
    d = D("staircase-search", 720, 320, "Staircase search for 5 in a 4 by 4 grid whose rows and columns are sorted. Start at the top-right, 11: too large, so the whole last column is discarded; move left to 7: too large, move left to 4: too small, so the rest of the top row is discarded; move down to 5: found. Red cells are discarded.")
    d.title("Staircase search from the top-right corner")
    grid = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
    gx, gy, cw, ch = 60, 64, 64, 46
    out = {(r, 3) for r in range(4)} | {(r, 2) for r in range(4)} | {(0, 0), (0, 1)}
    path = [(0, 3), (0, 2), (0, 1), (1, 1)]
    for r in range(4):
        for c in range(4):
            tone = "green" if (r, c) == (1, 1) else "yellow" if (r, c) in path else "red" if (r, c) in out else "blue"
            d.box(gx + c * cw, gy + r * ch, cw, ch, f"`{grid[r][c]}`", r=0, tone=tone, size=14)
    centres = [(gx + c * cw + cw / 2, gy + r * ch + ch / 2) for r, c in path]
    for (ax, ay), (bx, by) in zip(centres, centres[1:]):
        if ay == by:
            d.arrow((ax - 14, ay + 12), (bx + 14, by + 12))
        else:
            d.arrow((ax + 14, ay + 14), (bx + 14, by - 12))
    notes = ["`11 > 5`: column out, go left", "`7 > 5`: column out, go left", "`4 < 5`: row out, go down", "`5`: found at `(1, 1)`"]
    for k, n in enumerate(notes):
        d.text(360, 84 + k * 44, f"`{k + 1}`  {n}", anchor="start", size=14)
    d.text(360, 296, "Each step removes a row or a column: `O(rows + cols)`", size=13)
    return d


@diagram(T, "## 14. Recursive vs Iterative")
def rec_vs_iter():
    d = D("recursive-vs-loop", 720, 300, "Left: the recursive search for 45 holds three frames on the call stack at once, search(0, 8), search(5, 8) and search(7, 8), so it uses O(log n) space. Right: the iterative version keeps three variables, low, high and mid, and updates them in place, so it uses O(1) space.")
    d.title("Same steps, different memory")
    d.text(190, 64, "Recursive", size=15)
    frames = ["`search(0, 8)`", "`search(5, 8)`", "`search(7, 8)`"]
    for k, f in enumerate(frames):
        y = 206 - k * 48
        d.box(80, y, 220, 40, f, tone="yellow" if k == 2 else "purple", size=14)
    d.bracket(306, 110, 246, label="`log n`\nframes", size=13)
    d.text(190, 276, "`O(log n)` stack space", size=14)
    d.text(540, 64, "Loop", size=15)
    d.box(420, 96, 240, 150, None, tone="gray")
    for k, (name, val) in enumerate((("low", 7), ("high", 8), ("mid", 7))):
        d.box(450, 112 + k * 42, 180, 34, f"`{name} = {val}`", tone="blue", size=14)
    d.text(540, 276, "`O(1)` space: `3` variables", size=14)
    return d


@diagram(T, "## 16. Binary Search in Real Software")
def git_bisect():
    d = D("git-bisect", 720, 340, "git bisect on 16 commits, numbered 0 to 15. Commit 0 is known good and commit 15 is known bad. Test 1 checks commit 7: good. Test 2 checks commit 11: bad. Test 3 checks commit 9: good. Test 4 checks commit 10: good. So commit 11 is the first bad commit, found in 4 tests instead of 15.")
    d.title("`git bisect`: find the first bad commit")
    tests = {7: (1, "good"), 11: (2, "bad"), 9: (3, "good"), 10: (4, "good")}
    for i in range(16):
        x = 62 + i * 40
        if i == 0:
            tone = "green"
        elif i == 15:
            tone = "red"
        elif i in tests:
            tone = "yellow" if i == 11 else ("green" if tests[i][1] == "good" else "red")
        else:
            tone = "gray"
        if i:
            d.line((x - 25, 120), (x - 15, 120))
        d.circle(x, 120, 15, f"`{i}`", tone=tone, size=11)
        if i in tests:
            d.text(x, 88, f"`{tests[i][0]}`", size=12)
    d.text(62, 154, "good", size=12)
    d.text(662, 154, "bad", size=12)
    d.arrow((502, 186), (502, 142))
    d.text(502, 200, "first bad commit", size=13)
    lines = ["Test `1`: commit `7` works: the bug came later",
             "Test `2`: commit `11` is broken: the bug is at `11` or before",
             "Tests `3` and `4`: commits `9` and `10` work: so it is `11`"]
    for k, s in enumerate(lines):
        d.text(40, 236 + k * 24, s, anchor="start", size=13)
    d.text(360, 318, "`16` commits: `4` tests.  `1,000` commits: about `10`", size=14)
    return d
