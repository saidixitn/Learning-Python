"""DSA Topic 4 diagrams: two pointers and sliding window."""
import math

from site_builder.diagrams import D, diagram

T = "topic-04-*"


def cells(d, x0, y, vals, cw, ch=36, tones=None, size=14, default="blue"):
    """A row of list cells. tones: {index: tone}. A value of None draws an empty dashed slot."""
    tones = tones or {}
    for i, v in enumerate(vals):
        x = x0 + i * cw
        if v is None:
            d.box(x, y, cw, ch, None, r=0, dashed=True)
        else:
            d.box(x, y, cw, ch, f"`{v}`", r=0, tone=tones.get(i, default), size=size)


def tags(d, x0, y, cw, marks, size=12):
    """Pointer names under cells. marks: {index: "left"}."""
    for i, name in marks.items():
        d.text(x0 + i * cw + cw / 2, y, f"`{name}`", size=size)


def edge_arrow(d, p, q, r1, r2=None):
    """An arrow from circle p to circle q that stops at both rims."""
    r2 = r1 if r2 is None else r2
    (x1, y1), (x2, y2) = p, q
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    d.arrow((round(x1 + ux * r1, 1), round(y1 + uy * r1, 1)), (round(x2 - ux * (r2 + 2), 1), round(y2 - uy * (r2 + 2), 1)))


@diagram(T, "## 1. What the Two-Pointer Technique Is")
def street_walkers():
    d = D("street-walkers", 720, 320, "An array with indices 0 to 9. The left pointer starts at index 0 and the right pointer at index 9, and each step moves one of them inward until they meet. Checking every pair with nested loops takes n(n - 1)/2 = 45 checks for n = 10; the two pointers make at most n - 1 = 9 moves.")
    d.title("Opposite-end pointers move inward")
    x0, pitch = 59, 62
    for i in range(10):
        d.box(x0 + i * pitch, 80, 62, 44, f"`nums[{i}]`" if i in (0, 9) else None, r=0,
              tone="yellow" if i in (0, 9) else "blue", size=12)
        d.text(x0 + i * pitch + 31, 140, f"`{i}`", size=13)
    d.text(30, 102, "`nums`", anchor="start", size=12)
    d.text(90, 172, "`left = 0`", size=13)
    d.text(617, 172, "`right = n - 1`", size=13)
    d.arrow((90, 190), (90, 210), (230, 210))
    d.arrow((617, 190), (617, 210), (490, 210))
    d.text(360, 210, "stop when `left >= right`", size=13)
    d.box(25, 250, 330, 50, "Nested loops: `n(n - 1)/2 = 45` pairs", tone="red", size=13)
    d.box(365, 250, 330, 50, "Two pointers: `<= n - 1 = 9` moves", tone="green", size=13)
    return d


@diagram(T, "## 2. Opposite Ends: Palindrome Check")
def palindrome_frames():
    d = D("palindrome-frames", 720, 380, "Checking racecar with two pointers. Step 1 compares r and r, step 2 a and a, step 3 c and c; each pair matches, so the pointers move inward until they meet on e, and the answer is True. For rocket the first pair, r and t, differs, so the answer is False at once.")
    d.title("Compare the ends, then step inward")
    x0, cw = 190, 48
    word = "racecar"
    rows = [("Step `1`", word, (0, 6), set(), "`r` = `r`: move in"),
            ("Step `2`", word, (1, 5), {0, 6}, "`a` = `a`: move in"),
            ("Step `3`", word, (2, 4), {0, 1, 5, 6}, "`c` = `c`: move in"),
            ("Done", word, (3, 3), {0, 1, 2, 4, 5, 6}, "pointers met: `True`"),
            ("`rocket`", "rocket", (0, 5), set(), "`r` != `t`: `False`")]
    for r, (label, w, (lo, hi), done, note) in enumerate(rows):
        y = 62 + r * 62
        tones = {i: "green" for i in done}
        bad = w == "rocket"
        tones[lo] = tones[hi] = "red" if bad else "yellow"
        cells(d, x0, y, list(w), cw, tones=tones)
        d.text(40, y + 18, label, anchor="start", size=14)
        d.text(x0 + 7 * cw + 24, y + 18, note, anchor="start", size=13)
        if lo == hi:
            tags(d, x0, y + 48, cw, {lo: "left = right"})
        else:
            tags(d, x0, y + 48, cw, {lo: "left", hi: "right"})
    return d


@diagram(T, "### Reversing and rotating in place")
def rotate_reversals():
    d = D("rotate-reversals", 720, 350, "Rotating the list 1 to 7 right by 3 with three reversals. Reverse the whole list to get 7 6 5 4 3 2 1. Reverse the first 3 to get 5 6 7 4 3 2 1. Reverse the rest to get 5 6 7 1 2 3 4, the rotated list.")
    d.title("Rotate right by `k = 3`: three reversals")
    x0, cw = 230, 56
    rows = [("Start", [1, 2, 3, 4, 5, 6, 7], set(), "blue"),
            ("Reverse all", [7, 6, 5, 4, 3, 2, 1], set(range(7)), "orange"),
            ("Reverse first `3`", [5, 6, 7, 4, 3, 2, 1], {0, 1, 2}, "orange"),
            ("Reverse the rest", [5, 6, 7, 1, 2, 3, 4], {3, 4, 5, 6}, "orange")]
    for r, (label, vals, hot, tone) in enumerate(rows):
        y = 64 + r * 64
        tones = {i: tone for i in hot}
        if r == 3:
            tones = {i: "green" for i in range(7)}
        cells(d, x0, y, vals, cw, ch=40, tones=tones, default="gray" if r else "blue")
        d.text(30, y + 20, label, anchor="start", size=14)
        if hot and r:
            a, b = min(hot), max(hot)
            d.arrow((x0 + a * cw + 14, y + 46), (x0 + b * cw + cw - 14, y + 46), both=True)
    d.text(360, 332, "Each reversal swaps pairs from the ends inward: `O(n)` time, `O(1)` space", size=13)
    return d


@diagram(T, "## 3. Pair Sum in a Sorted List")
def pair_sum_frames():
    d = D("pair-sum-frames", 720, 360, "Finding two prices that add up to 16 in the sorted list 2, 4, 7, 9, 11, 15. 2 plus 15 is 17, too big, so right moves left. 2 plus 11 is 13, too small, so left moves right. 4 plus 11 is 15, too small. 7 plus 11 is 18, too big. 7 plus 9 is 16, found in 5 checks. Items the pointers have passed are crossed out in red.")
    d.title("Gift card `16`: move one pointer per step")
    vals = [2, 4, 7, 9, 11, 15]
    x0, cw = 60, 56
    steps = [(0, 5, "too big: `right` moves"), (0, 4, "too small: `left` moves"),
             (1, 4, "too small: `left` moves"), (2, 4, "too big: `right` moves"), (2, 3, "found")]
    for r, (lo, hi, verdict) in enumerate(steps):
        y = 62 + r * 56
        found = verdict == "found"
        tones = {i: "red" for i in range(6) if i < lo or i > hi}
        tones[lo] = tones[hi] = "green" if found else "yellow"
        cells(d, x0, y, vals, cw, tones=tones)
        tags(d, x0, y + 46, cw, {lo: "L", hi: "R"})
        d.text(x0 + 6 * cw + 24, y + 18, f"`{vals[lo]} + {vals[hi]} = {vals[lo] + vals[hi]}` {verdict}", anchor="start", size=13)
    return d


@diagram(T, "### Why moving a pointer is safe")
def pair_grid():
    d = D("pair-grid", 720, 350, "Every pair of the six prices drawn as a grid cell, rows for the left item and columns for the right item. The five checks are yellow, the answer 7 plus 9 is green, and every other pair is red: it was ruled out without a check, a whole column for each too-big answer and a whole row for each too-small answer.")
    d.title("Each check rules out a row or a column")
    vals = [2, 4, 7, 9, 11, 15]
    x0, y0, c = 110, 92, 36
    d.text(x0 + 3 * c, 60, "right item", size=13)
    d.text(x0 - 14, 60, "left item", anchor="end", size=13)
    for k, v in enumerate(vals):
        d.text(x0 + k * c + c / 2, 80, f"`{v}`", size=13)
        d.text(x0 - 10, y0 + k * c + c / 2, f"`{v}`", anchor="end", size=13)
    state = {}
    lo, hi, n = 0, 5, 1
    while lo < hi:
        s = vals[lo] + vals[hi]
        if s == 16:
            state[(lo, hi)] = ("green", n)
            break
        state[(lo, hi)] = ("yellow", n)
        if s > 16:
            for i in range(lo, hi):
                state.setdefault((i, hi), ("red", None))
            hi -= 1
        else:
            for j in range(lo + 1, hi + 1):
                state.setdefault((lo, j), ("red", None))
            lo += 1
        n += 1
    for i in range(6):
        for j in range(6):
            x, y = x0 + j * c, y0 + i * c
            if j <= i:
                d.box(x, y, c, c, None, r=0, tone="gray")
            else:
                tone, num = state.get((i, j), ("red", None))
                d.box(x, y, c, c, f"`{num}`" if num else None, r=0, tone=tone, size=13)
    lx = 380
    for k, (tone, label) in enumerate((("yellow", "checked, step number"), ("green", "the answer"),
                                      ("red", "ruled out, never checked"), ("gray", "not a pair"))):
        y = 100 + k * 36
        d.box(lx, y, 26, 22, None, r=2, tone=tone)
        d.text(lx + 38, y + 11, label, anchor="start", size=13)
    d.text(lx, 262, "Too big: cross out a column", anchor="start", size=13)
    d.text(lx, 288, "Too small: cross out a row", anchor="start", size=13)
    d.text(360, 330, "`5` checks settle all `15` pairs", size=14)
    return d


@diagram(T, "## 4. Container With Most Water")
def container_water():
    d = D("container-water", 720, 370, "Nine vertical lines with heights 1, 8, 6, 2, 5, 4, 8, 3 and 7 at indices 0 to 8. The best pair is index 1, height 8, and index 8, height 7. The area between them is width 7 times height min(8, 7) = 7, which is 49.")
    d.title("Area is limited by the shorter line")
    hs = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    x0, pitch, bw, unit, base = 100, 60, 40, 22, 306
    d.box(x0 + pitch + bw, base - 7 * unit, 7 * pitch - bw, 7 * unit, None, r=0, tone="green")
    for i, h in enumerate(hs):
        x = x0 + i * pitch
        d.box(x, base - h * unit, bw, h * unit, None, r=0, tone="yellow" if i in (1, 8) else "gray")
        d.text(x + bw / 2, base - h * unit - 12 if i not in (1, 6) else base - h * unit + 14, f"`{h}`", size=13)
        d.text(x + bw / 2, base + 14, f"`{i}`", size=12)
    d.line((x0 - 20, base), (x0 + 9 * pitch, base))
    d.text(x0 + pitch + bw / 2, base + 34, "`left`", size=12)
    d.text(x0 + 8 * pitch + bw / 2, base + 34, "`right`", size=12)
    d.text(360, 66, "width `8 - 1 = 7` x height `min(8, 7) = 7` = `49`", size=14)
    d.text(360, 92, "Then move the pointer at the shorter line inward", size=13)
    return d


@diagram(T, "## 5. Same Direction: Read and Write Pointers")
def dedupe_frames():
    d = D("dedupe-frames", 720, 360, "Removing repeats from the sorted list 1, 1, 2, 3, 3, 3, 5. The read pointer visits every item. When it finds a new value, the value is copied to the write slot and write moves on: 2 goes to slot 1, 3 to slot 2 and 5 to slot 3. The first 4 slots, 1, 2, 3, 5, are the answer; the rest is left-over data.")
    d.title("The reader looks, the writer keeps")
    x0, cw = 180, 52
    rows = [("Start", [1, 1, 2, 3, 3, 3, 5], 1, 1, None, "`1` = `1`: skip"),
            ("`read = 2`", [1, 2, 2, 3, 3, 3, 5], 1, 2, 1, "new: copy `2`"),
            ("`read = 3`", [1, 2, 3, 3, 3, 3, 5], 2, 3, 2, "new: copy `3`"),
            ("`read = 6`", [1, 2, 3, 5, 3, 3, 5], 3, 6, 3, "new: copy `5`")]
    for r, (label, vals, w, rd, wrote, note) in enumerate(rows):
        y = 64 + r * 62
        if r == 3:
            tones = {i: "green" if i < 4 else "gray" for i in range(7)}
        else:
            tones = {i: "green" for i in range(w)}
            tones[rd] = "yellow"
            if wrote is not None:
                tones[wrote] = "orange"
        cells(d, x0, y, vals, cw, tones=tones)
        d.text(30, y + 18, label, anchor="start", size=14)
        d.text(x0 + 7 * cw + 20, y + 18, note, anchor="start", size=13)
        tags(d, x0, y + 48, cw, {w: "W R"} if w == rd else {w: "W", rd: "R"})
    d.text(360, 330, "First `4` slots are the answer; the gray tail is junk", size=14)
    return d


@diagram(T, "### Move zeroes to the end")
def zero_frames():
    d = D("zero-frames", 720, 350, "Moving zeroes to the end of 0, 3, 0, 0, 7, 2. Each non-zero item found by the reader is swapped into the write slot: 3 into slot 0, then 7 into slot 1, then 2 into slot 2. The result is 3, 7, 2, 0, 0, 0, with the non-zero items in their old order.")
    d.title("Swap each non-zero item into the write slot")
    x0, cw = 180, 56
    rows = [("Start", [0, 3, 0, 0, 7, 2], None, "`write = 0`"),
            ("`read = 1`", [3, 0, 0, 0, 7, 2], (0, 1), "`3` to slot `0`"),
            ("`read = 4`", [3, 7, 0, 0, 0, 2], (1, 4), "`7` to slot `1`"),
            ("`read = 5`", [3, 7, 2, 0, 0, 0], (2, 5), "`2` to slot `2`")]
    for r, (label, vals, swap, note) in enumerate(rows):
        y = 74 + r * 68
        tones = {i: "gray" for i, v in enumerate(vals) if v == 0}
        if swap:
            for i in range(swap[0]):
                tones[i] = "green"
            tones[swap[0]] = tones[swap[1]] = "orange"
            a, b = swap
            d.arrow((x0 + a * cw + cw / 2, y - 3), (x0 + a * cw + cw / 2, y - 12),
                    (x0 + b * cw + cw / 2, y - 12), (x0 + b * cw + cw / 2, y - 3), both=True)
        if r == 3:
            tones = {i: "green" if v else "gray" for i, v in enumerate(vals)}
        cells(d, x0, y, vals, cw, tones=tones)
        d.text(30, y + 18, label, anchor="start", size=14)
        d.text(x0 + 6 * cw + 22, y + 18, note, anchor="start", size=13)
    d.text(360, 334, "Result: `[3, 7, 2, 0, 0, 0]`, order kept", size=14)
    return d


@diagram(T, "## 6. Fast and Slow Pointers")
def fast_slow_middle():
    d = D("fast-slow-middle", 720, 330, "Finding the middle of a, b, c, d, e. Slow moves one step and fast moves two. They start together at a. After one turn slow is on b and fast on c. After two turns slow is on c and fast is on e, the last item, so slow points at the middle, c.")
    d.title("Slow moves `1`, fast moves `2`")
    x0, cw = 200, 60
    items = list("abcde")
    rows = [("Start", 0, 0, "both at `0`"), ("Turn `1`", 1, 2, "slow `+1`, fast `+2`"), ("Turn `2`", 2, 4, "fast is at the end")]
    for r, (label, s, f, note) in enumerate(rows):
        y = 66 + r * 72
        tones = {s: "yellow", f: "orange"}
        if r == 2:
            tones[s] = "green"
        cells(d, x0, y, items, cw, ch=38, tones=tones)
        d.text(40, y + 19, label, anchor="start", size=14)
        d.text(x0 + 5 * cw + 22, y + 19, note, anchor="start", size=13)
        tags(d, x0, y + 50, cw, {s: "slow fast"} if s == f else {s: "slow", f: "fast"})
    d.box(170, 280, 380, 40, "Slow is at the middle: `c`", tone="green", size=14)
    return d


@diagram(T, "### Detecting a loop")
def tortoise_hare():
    d = D("tortoise-hare", 720, 410, "A list next_index = [1, 2, 3, 4, 2] drawn as indices 0 to 4 with an arrow from each index to the index it stores: 0 to 1, 1 to 2, 2 to 3, 3 to 4 and 4 back to 2, which forms a cycle. A table traces the pointers: iteration 0 slow 0, fast 0; iteration 1 slow 1, fast 2; iteration 2 slow 2, fast 4; iteration 3 slow 3, fast 3, so they meet and a cycle exists.")
    d.title("Floyd's algorithm: slow moves 1 link, fast moves 2")
    d.text(40, 83, "`next_index`", anchor="start", size=13)
    cells(d, 160, 64, [1, 2, 3, 4, 2], 52, ch=38, tones={4: "yellow"}, size=14)
    for i in range(5):
        d.text(160 + i * 52 + 26, 116, f"`{i}`", size=12)
    d.text(450, 83, "index `4` links back to `2`", anchor="start", size=13)
    pos = {0: (70, 190), 1: (180, 190), 2: (290, 190), 3: (390, 285), 4: (230, 310)}
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 2)):
        edge_arrow(d, pos[a], pos[b], 24)
    for k, (x, y) in pos.items():
        d.circle(x, y, 24, f"`{k}`", tone="yellow" if k == 3 else "purple", size=14)
    d.text(305, 260, "cycle", size=13)
    d.text(70, 152, "start", size=13)
    rows = [["iter", "`slow`", "`fast`"], ["`0`", "`0`", "`0`"], ["`1`", "`1`", "`2`"],
            ["`2`", "`2`", "`4`"], ["`3`", "`3`", "`3`"]]
    tones = {(0, c): "gray" for c in range(3)}
    tones.update({(4, c): "green" for c in range(3)})
    d.grid(470, 146, rows, 66, 34, size=13, tones=tones)
    d.text(569, 336, "`slow == fast`: cycle found", size=13)
    d.text(360, 384, "Without a cycle, `fast` reaches `-1` and the loop ends", size=14)
    return d


@diagram(T, "## 7. Merging Two Sorted Lists")
def merge_frames():
    d = D("merge-frames", 720, 390, "Merging two sorted lists of departure times. At the start the front items 06:05 and 06:15 are compared and the earlier, 06:05, is copied first. After five copies list b is used up, so the rest of list a, 07:55 and 09:10, is copied to the end of the merged list.")
    d.title("Copy the earlier front item, then move on")
    a = ["06:05", "06:40", "07:55", "09:10"]
    b = ["06:15", "07:00", "07:20"]
    merged = ["06:05", "06:15", "06:40", "07:00", "07:20", "07:55", "09:10"]
    cw = 64
    ax, bx, mx = 90, 440, 136

    def frame(y, title, i, j, done, tail):
        d.text(40, y, title, anchor="start", size=14)
        ta = {k: "red" for k in range(i)}
        tb = {k: "red" for k in range(j)}
        if tail:
            ta.update({k: "orange" for k in range(i, 4)})
        else:
            ta[i] = "yellow"
            tb[j] = "yellow"
        cells(d, ax, y + 22, a, cw, ch=34, tones=ta, size=12)
        cells(d, bx, y + 22, b, cw, ch=34, tones=tb, size=12)
        d.text(ax - 10, y + 39, "`a`", anchor="end", size=14)
        d.text(bx - 10, y + 39, "`b`", anchor="end", size=14)
        if i < 4:
            tags(d, ax, y + 68, cw, {i: "i"})
        if j < 3:
            tags(d, bx, y + 68, cw, {j: "j"})
        mv = [merged[k] if k < done else None for k in range(7)]
        mt = {k: "green" for k in range(done)}
        if tail:
            mv = merged
            mt.update({k: "orange" for k in range(done, 7)})
        cells(d, mx, y + 84, mv, cw, ch=34, tones=mt, size=12)
        d.text(mx - 10, y + 101, "`merged`", anchor="end", size=13)

    frame(70, "Start: `06:05` is earlier, copy it", 0, 0, 0, False)
    d.arrow((ax + cw - 8, 128), (mx + cw / 2 + 6, 152))
    frame(228, "After `5` copies: `b` is used up, copy the rest of `a`", 2, 3, 5, True)
    return d


@diagram(T, "## 8. Three Sum: Sort, Then Two Pointers")
def three_sum_frames():
    d = D("three-sum-frames", 720, 370, "Three-sum on the sorted list -4, -1, -1, 0, 1, 2. With i on -4 no pair adds to 4. With i on the first -1, the pointers find -1 and 2, then 0 and 1: two triples. i on the second -1 is skipped because it repeats. With i on 0 the smallest pair, 1 and 2, is already too big.")
    d.title("Fix `i`, then two pointers on the rest")
    vals = [-4, -1, -1, 0, 1, 2]
    x0, cw = 140, 56
    rows = [("`i = 0`", 0, 1, 5, "need `4`: no pair", None),
            ("`i = 1`", 1, 2, 5, "`[-1, -1, 2]` found", "green"),
            ("`i = 1`", 1, 3, 4, "`[-1, 0, 1]` found", "green"),
            ("`i = 2`", 2, None, None, "repeat of `-1`: skip", "red"),
            ("`i = 3`", 3, 4, 5, "`0 + 1 + 2 = 3`: too big", None)]
    for r, (label, i, lo, hi, note, mood) in enumerate(rows):
        y = 62 + r * 58
        tones = {k: "gray" for k in range(i)}
        tones[i] = "red" if mood == "red" else "purple"
        marks = {i: "i"}
        if lo is not None:
            tones[lo] = tones[hi] = "green" if mood == "green" else "yellow"
            if mood == "green":
                tones[i] = "green"
            marks.update({lo: "L", hi: "R"})
        cells(d, x0, y, vals, cw, tones=tones)
        tags(d, x0, y + 46, cw, marks)
        d.text(30, y + 18, label, anchor="start", size=14)
        d.text(x0 + 6 * cw + 22, y + 18, note, anchor="start", size=13)
    return d


@diagram(T, "## 9. Fixed-Size Sliding Window")
def train_window():
    d = D("train-window", 720, 350, "The array 4, 2, 12, 3, 8, 5, 1, 9 with indices 0 to 7. The window [left, right] of size 3 moves from indices 1 to 3, total 17, to indices 2 to 4. Index 1, value 2, leaves the window and index 4, value 8, enters it, so the new total is 17 - 2 + 8 = 23. The invariant total == sum(sales[left:right + 1]) holds after every step.")
    d.title("One slide: one element leaves, one enters")
    sales = [4, 2, 12, 3, 8, 5, 1, 9]
    x0, cw = 150, 64
    for i in range(8):
        d.text(x0 + i * cw + cw / 2, 66, f"`{i}`", size=12)
    before = {i: "gray" for i in range(8)}
    before.update({1: "blue", 2: "blue", 3: "blue"})
    cells(d, x0, 80, sales, cw, ch=38, tones=before, size=14)
    d.text(30, 99, "before", anchor="start", size=14)
    d.hbracket(x0 + cw, x0 + 4 * cw, 124, "`left = 1`, `right = 3`, `total = 17`", size=13)
    after = {i: "gray" for i in range(8)}
    after.update({1: "red", 2: "blue", 3: "blue", 4: "green"})
    cells(d, x0, 178, sales, cw, ch=38, tones=after, size=14)
    d.text(30, 197, "after", anchor="start", size=14)
    d.hbracket(x0 + 2 * cw, x0 + 5 * cw, 222, "`left = 2`, `right = 4`, `total = 17 - 2 + 8 = 23`", size=13)
    d.text(360, 284, "`sales[1] = 2` leaves (red), `sales[4] = 8` enters (green)", size=13)
    d.text(360, 316, "Invariant: `total == sum(sales[left:right + 1])`, O(1) work per slide", size=13)
    return d


@diagram(T, "### Slide, do not recompute")
def window_slide_frames():
    d = D("window-slide-frames", 720, 350, "A window of 3 days slides along the sales 4, 2, 12, 3, 8, 5, 1, 9. Each row shows the window in blue, the day that just entered in green and the day that just left in red. The totals are 18, 17, 23, 16, 14 and 15, each found by one addition and one subtraction. 23 is the best.")
    d.title("Each slide: add one day, subtract one day")
    sales = [4, 2, 12, 3, 8, 5, 1, 9]
    x0, cw = 50, 44
    total = sum(sales[:3])
    for r in range(6):
        y = 60 + r * 46
        lo, hi = r, r + 2
        tones = {i: "gray" for i in range(8)}
        for i in range(lo, hi + 1):
            tones[i] = "blue"
        if r:
            tones[hi] = "green"
            tones[lo - 1] = "red"
            new = total + sales[hi] - sales[lo - 1]
            note = f"`{total} + {sales[hi]} - {sales[lo - 1]} = {new}`"
            total = new
        else:
            note = f"first window: `{total}`"
        cells(d, x0, y, sales, cw, ch=34, tones=tones, size=13)
        d.text(x0 + 8 * cw + 24, y + 17, note, anchor="start", size=13)
        if total == 23:
            d.box(x0 + 8 * cw + 160, y + 3, 64, 28, "best", tone="green", size=13)
    return d


@diagram(T, "## 10. Variable-Size Window: Longest Run Without Repeats")
def longest_unique_frames():
    d = D("longest-unique-frames", 720, 360, "The variable window on pwwkew. Add p: size 1. Add w: size 2. The second w is a repeat, so p and the first w are dropped and the window is just w. Add k: size 2. Add e: wke, size 3, the best. The last w repeats, so the old w is dropped and the window is kew, still size 3.")
    d.title("Grow on the right, shrink on the left")
    s = "pwwkew"
    x0, cw = 170, 50
    rows = [(0, 0, set(), "add `p`: size `1`"),
            (0, 1, set(), "add `w`: size `2`"),
            (2, 2, {0, 1}, "repeat: drop `p`, `w`"),
            (2, 3, set(), "add `k`: size `2`"),
            (2, 4, set(), "add `e`: size `3`, best"),
            (3, 5, {2}, "repeat: drop `w`")]
    for r, (lo, hi, dropped, note) in enumerate(rows):
        y = 60 + r * 46
        tones = {i: "gray" for i in range(6)}
        for i in range(lo, hi + 1):
            tones[i] = "green" if r == 4 else "blue"
        tones[hi] = "green" if r == 4 else "yellow"
        for i in dropped:
            tones[i] = "red"
        cells(d, x0, y, list(s), cw, ch=34, tones=tones)
        d.text(30, y + 17, f"`right = {hi}`", anchor="start", size=13)
        d.text(x0 + 6 * cw + 24, y + 17, note, anchor="start", size=13)
    d.text(360, 340, "Each letter enters once and leaves at most once: `O(n)`", size=13)
    return d


@diagram(T, "## 11. Variable-Size Window: Shortest Stretch With Enough")
def min_window_frames():
    d = D("min-window-frames", 720, 370, "Finding the fewest days in a row with at least 7 orders in 2, 3, 1, 2, 4, 3. Grow to 2, 3, 1, 2 with total 8, size 4. Shrink by dropping 2: total 6 is too small. Grow and shrink to 1, 2, 4 with total 7, size 3. Drop 1 and add 3 to get 2, 4, 3 with total 9. Shrink to 4, 3 with total 7, size 2, the best.")
    d.title("Shortest window with total at least `7`")
    vals = [2, 3, 1, 2, 4, 3]
    x0, cw = 160, 54
    rows = [("Grow", 0, 3, None, "`2+3+1+2 = 8`, size `4`"),
            ("Shrink", 1, 3, 0, "drop `2`: `6`, too small"),
            ("Grow, shrink", 2, 4, 1, "`1+2+4 = 7`, size `3`"),
            ("Shrink, grow", 3, 5, 2, "drop `1`, add `3`: `9`"),
            ("Shrink", 4, 5, 3, "`4+3 = 7`, size `2`")]
    for r, (label, lo, hi, dropped, note) in enumerate(rows):
        y = 62 + r * 54
        tones = {i: "gray" for i in range(6)}
        for i in range(lo, hi + 1):
            tones[i] = "green" if r == 4 else "blue"
        if dropped is not None:
            tones[dropped] = "red"
        cells(d, x0, y, vals, cw, tones=tones)
        d.text(30, y + 18, label, anchor="start", size=14)
        d.text(x0 + 6 * cw + 22, y + 18, note, anchor="start", size=13)
    d.text(360, 346, "Best: `2` days, `4 + 3`", size=14)
    return d


@diagram(T, "## 12. A Window With a Counter: Finding Anagrams")
def anagram_window():
    d = D("anagram-window", 720, 340, "Looking for anagrams of abc in cbaebabacd with a window of 3 letters and a Counter. At start 0 the window cba counts a 1, b 1, c 1, which matches. At start 1 the window bae counts a 1, b 1, e 1, no match. At start 6 the window bac matches again. The answer is 0 and 6.")
    d.title("Same letter counts means an anagram")
    text = "cbaebabacd"
    x0, cw = 130, 38
    d.text(360, 64, "`abc` needs `a:1 b:1 c:1`", size=14)
    for i in range(10):
        d.text(x0 + i * cw + cw / 2, 92, f"`{i}`", size=12)
    rows = [(0, True, "`a:1 b:1 c:1` match"), (1, False, "`a:1 b:1 e:1` no"), (6, True, "`a:1 b:1 c:1` match")]
    for r, (start, ok, note) in enumerate(rows):
        y = 106 + r * 62
        tones = {i: "gray" for i in range(10)}
        for i in range(start, start + 3):
            tones[i] = "green" if ok else "red"
        cells(d, x0, y, list(text), cw, ch=36, tones=tones)
        d.text(x0 - 12, y + 18, f"start `{start}`", anchor="end", size=13)
        d.text(x0 + 10 * cw + 20, y + 18, note, anchor="start", size=13)
    d.text(360, 306, "Slide: `+1` for the letter entering, `-1` for the letter leaving", size=13)
    return d


@diagram(T, "## 13. Which Pattern Does a Problem Need?")
def pattern_chooser():
    d = D("pattern-chooser", 720, 400, "Three questions pick the pattern. Is the input sorted, or may I sort it? If yes, use opposite-end pointers. If not, is the answer a run of neighbouring items? If yes, use a sliding window. If not, must I edit in place or move at two speeds? If yes, use same-direction pointers. Otherwise try a hash map.")
    d.title("Three questions pick the pattern")
    qs = [("Sorted, or may\nI sort it?", "Opposite-end pointers\npair sum, three-sum, palindrome"),
          ("Answer is a run of\nneighbouring items?", "Sliding window\nfixed `k`, or grow and shrink"),
          ("Edit in place, or\nmove at two speeds?", "Same-direction pointers\nread and write, fast and slow")]
    for r, (q, ans) in enumerate(qs):
        cy = 92 + r * 94
        d.diamond(190, cy, 290, 74, q, tone="blue", size=13)
        d.arrow((336, cy), (384, cy))
        d.text(360, cy - 14, "yes", size=12)
        d.box(388, cy - 30, 300, 60, ans, tone="green", size=13)
        d.arrow((190, cy + 38), (190, cy + 56 if r < 2 else cy + 52))
        d.text(206, cy + 47, "no", anchor="start", size=12)
    d.box(70, 340, 240, 40, "Try a hash map (Topic 3)", tone="gray", size=13)
    return d
