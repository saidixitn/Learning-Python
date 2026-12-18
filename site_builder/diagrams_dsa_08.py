"""DSA Topic 8 diagrams: sorting algorithms."""
from site_builder.diagrams import D, diagram

T = "topic-08-*"


def cells(d, x, y, vals, cw=40, ch=34, tones=None, size=13, default="blue"):
    """A row of list cells. tones: {index: tone}."""
    tones = tones or {}
    for i, v in enumerate(vals):
        d.box(x + i * cw, y, cw, ch, f"`{v}`" if v != "" else None, r=0, tone=tones.get(i, default), size=size)


def under(d, x, y, cw, labels, size=12):
    """Pointer labels under cells. labels: {index: text}."""
    for i, s in labels.items():
        d.text(x + i * cw + cw / 2, y, f"`{s}`", size=size)


@diagram(T, "## 1. Why Sorting Matters")
def why_sort():
    d = D("why-sort", 720, 380, "The unsorted prices 42, 7, 19, 7, 88, 19, 3 become 3, 7, 7, 19, 19, 42, 88 after sorting. Sorted data enables three techniques: binary search discards half of the remaining range per comparison, two pointers move inward from both ends, and grouping finds equal items in adjacent positions.")
    d.title("Sorted data enables three techniques")
    messy = [42, 7, 19, 7, 88, 19, 3]
    tidy = sorted(messy)
    d.text(180, 64, "Unsorted", size=14)
    cells(d, 40, 78, messy, cw=40, default="gray")
    d.arrow((330, 95), (384, 95))
    d.text(357, 72, "`sorted()`", size=13)
    d.text(540, 64, "Sorted", size=14)
    cells(d, 400, 78, tidy, cw=40, default="blue")
    panels = [(20, "Binary search", "`O(log n)`"), (255, "Two pointers", "`O(n)`"), (490, "Grouping", "`O(n)`")]
    for px, name, cost in panels:
        d.box(px, 150, 210, 210, None, tone="gray")
        d.text(px + 105, 174, name, size=14)
        d.text(px + 105, 336, cost, size=14)
    cw, x1 = 26, 34
    # binary search: look at the middle, keep one half
    cells(d, x1, 200, tidy, cw=cw, tones={3: "yellow"}, size=12)
    d.text(x1 + 3 * cw + 13, 250, "middle", size=12)
    cells(d, x1 + 4 * cw, 270, tidy[4:], cw=cw, tones={}, size=12)
    d.text(x1 + 50, 285, "keep half", size=12)
    # two pointers
    x2 = 269
    cells(d, x2, 200, tidy, cw=cw, tones={0: "yellow", 6: "yellow"}, size=12)
    under(d, x2, 248, cw, {0: "L", 6: "R"})
    d.arrow((x2 + 22, 248), (x2 + 60, 248))
    d.arrow((x2 + 160, 248), (x2 + 122, 248))
    d.text(x2 + 91, 285, "move inward", size=12)
    # grouping
    x3 = 504
    cells(d, x3, 200, tidy, cw=cw, tones={1: "green", 2: "green", 3: "green", 4: "green"}, size=12)
    d.hbracket(x3 + cw, x3 + 3 * cw, 238, None)
    d.hbracket(x3 + 3 * cw, x3 + 5 * cw, 238, None)
    d.text(x3 + 91, 280, "equal items adjacent", size=12)
    return d


@diagram(T, "## 2. Bubble Sort")
def bubble():
    d = D("bubble-passes", 720, 400, "Bubble sort on 5, 1, 4, 2, 8. In pass 1 the pair being compared moves right: 5 and 1 swap, 5 and 4 swap, 5 and 2 swap, 5 and 8 stay. After pass 1 the 8 is in its final place. After pass 2 the list is 1, 2, 4, 5, 8. Pass 3 makes no swaps, so the sort stops early.")
    d.title("Bubble sort: compare and swap neighbours")
    x0, cw, ch = 200, 48, 34
    rows = [
        ([5, 1, 4, 2, 8], (0, 1), set(), "`5 > 1`: swap"),
        ([1, 5, 4, 2, 8], (1, 2), set(), "`5 > 4`: swap"),
        ([1, 4, 5, 2, 8], (2, 3), set(), "`5 > 2`: swap"),
        ([1, 4, 2, 5, 8], (3, 4), set(), "`5 < 8`: keep"),
        ([1, 4, 2, 5, 8], (), {4}, "`8` is in its final place"),
        ([1, 2, 4, 5, 8], (), {3, 4}, "`5` is in place too"),
        ([1, 2, 4, 5, 8], (), {0, 1, 2, 3, 4}, "no swaps: stop early"),
    ]
    labels = {4: "After pass 1", 5: "After pass 2", 6: "Pass 3"}
    for r, (vals, pair, done, note) in enumerate(rows):
        y = 60 + r * 42
        tones = {i: "green" for i in done}
        tones.update({i: "yellow" for i in pair})
        cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=14)
        d.text(x0 + 5 * cw + 22, y + ch / 2, note, anchor="start", size=14)
        if r in labels:
            d.text(x0 - 16, y + ch / 2, labels[r], anchor="end", size=14)
    d.bracket(x0 - 8, 60, 60 + 3 * 42 + ch, side="left", label="Pass 1", size=14)
    d.text(360, 376, "Up to `n` passes of up to `n` compares: `O(n^2)`", size=14)
    return d


@diagram(T, "## 3. Selection Sort")
def selection():
    d = D("selection-passes", 720, 380, "Selection sort on 5, 1, 4, 2, 8. For place 0 the smallest item, 1, swaps with 5. For place 1 the smallest of the rest, 2, swaps with 5. For places 2 and 3 the smallest is already there. The sorted part, in green, grows from the left by one item each round.")
    d.title("Selection sort: pick the smallest, put it in front")
    x0, cw, ch = 170, 48, 34
    rows = [([5, 1, 4, 2, 8], 0, 1, "smallest is `1`: swap with `5`"),
            ([1, 5, 4, 2, 8], 1, 3, "smallest is `2`: swap with `5`"),
            ([1, 2, 4, 5, 8], 2, 2, "`4` is already in place"),
            ([1, 2, 4, 5, 8], 3, 3, "`5` is already in place")]
    for r, (vals, start, small, note) in enumerate(rows):
        y = 78 + r * 64
        tones = {i: "green" for i in range(start)}
        tones[small] = "yellow"
        cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=14)
        d.text(x0 - 16, y + ch / 2, f"Place `{start}`", anchor="end", size=14)
        d.text(x0 + 5 * cw + 20, y + ch / 2, note, anchor="start", size=13)
        if small != start:
            xa, xb = x0 + start * cw + cw / 2, x0 + small * cw + cw / 2
            d.arrow((xa, y - 2), (xa, y - 13), (xb, y - 13), (xb, y - 2), both=True)
    y = 78 + 4 * 64
    cells(d, x0, y, [1, 2, 4, 5, 8], cw=cw, ch=ch, tones={i: "green" for i in range(5)}, size=14)
    d.text(x0 - 16, y + ch / 2, "Done", anchor="end", size=14)
    d.text(x0 + 5 * cw + 20, y + ch / 2, "always scans the rest: `O(n^2)`", anchor="start", size=13)
    return d


@diagram(T, "## 4. Insertion Sort")
def cards():
    d = D("card-hand", 720, 380, "One insertion sort step on 1, 4, 5, 2, 8 with i = 3. The sorted prefix values[0:3] is 1, 4, 5 and the unsorted suffix is 2, 8. current = 2 is saved. 5 shifts from index 2 to index 3 and 4 shifts from index 1 to index 2, because both are greater than 2. 1 is not greater, so 2 is written at index 1. The sorted prefix values[0:4] is now 1, 2, 4, 5.")
    d.title("Insertion sort: one step, `i = 3`")
    x0, cw, ch = 200, 56, 36
    idx_y = 62

    for k in range(5):
        d.text(x0 + k * cw + cw / 2, idx_y, f"`{k}`", size=12)
    d.text(x0 - 16, idx_y, "index", anchor="end", size=12)
    # Row 1: before the step
    y1 = 76
    cells(d, x0, y1, [1, 4, 5, 2, 8], cw=cw, ch=ch, tones={0: "green", 1: "green", 2: "green", 3: "yellow"}, size=15)
    d.text(x0 - 16, y1 + ch / 2, "before", anchor="end", size=14)
    d.hbracket(x0 + 2, x0 + 3 * cw - 2, y1 + ch + 4, "sorted prefix `[0:3]`", size=12)
    d.hbracket(x0 + 3 * cw + 2, x0 + 5 * cw - 2, y1 + ch + 4, "unsorted", size=12)
    d.text(x0 + 5 * cw + 20, y1 + ch / 2, "`current = values[3]`  (`2`)", anchor="start", size=13)
    # Row 2: shifting
    y2 = 190
    cells(d, x0, y2, [1, 4, 4, 5, 8], cw=cw, ch=ch, tones={0: "green", 1: "gray", 2: "orange", 3: "orange"}, size=15)
    d.text(x0 - 16, y2 + ch / 2, "shift", anchor="end", size=14)
    for src in (2, 1):
        xs, xd = x0 + src * cw + cw / 2, x0 + (src + 1) * cw + cw / 2
        d.arrow((xs, y2 - 6), (xs + 8, y2 - 16), (xd - 8, y2 - 16), (xd, y2 - 6))
    d.text(x0 + 5 * cw + 20, y2 + ch / 2, "`5 > 2`, `4 > 2`: move right", anchor="start", size=13)
    d.text(x0 + 5 * cw + 20, y2 + ch / 2 + 22, "`1 > 2` is false: stop", anchor="start", size=13)
    # Row 3: after
    y3 = 284
    cells(d, x0, y3, [1, 2, 4, 5, 8], cw=cw, ch=ch, tones={0: "green", 1: "yellow", 2: "green", 3: "green"}, size=15)
    d.text(x0 - 16, y3 + ch / 2, "after", anchor="end", size=14)
    d.arrow((x0 + 1.5 * cw, y2 + ch + 4), (x0 + 1.5 * cw, y3 - 6))
    d.text(x0 + 1.5 * cw + 10, (y2 + ch + y3) / 2, "write `current`", anchor="start", size=12)
    d.text(x0 + 5 * cw + 20, y3 + ch / 2, "`values[0:4]` is sorted", anchor="start", size=13)
    d.text(360, 356, "Invariant: before step `i`, `values[0:i]` is sorted", size=14)
    return d


@diagram(T, "### Pass by pass")
def insertion_frames():
    d = D("insertion-passes", 720, 380, "Insertion sort on 5, 1, 4, 2, 8, one row per step. The green sorted part grows from the left. 1 slides past 5. 4 slides past 5. 2 slides past 5 and 4. 8 stays where it is because nothing in the sorted part is bigger.")
    d.title("Insertion sort, pass by pass")
    x0, cw, ch = 190, 48, 32
    rows = [([5, 1, 4, 2, 8], None, None, 1, "Start", "`values[0:1]` is sorted"),
            ([1, 5, 4, 2, 8], 1, 0, 2, "Insert `1`", "`1` slides past `5`"),
            ([1, 4, 5, 2, 8], 2, 1, 3, "Insert `4`", "`4` slides past `5`"),
            ([1, 2, 4, 5, 8], 3, 1, 4, "Insert `2`", "`2` slides past `5` and `4`"),
            ([1, 2, 4, 5, 8], 4, 4, 5, "Insert `8`", "`8` stays: nothing is bigger")]
    for r, (vals, old, new, sorted_len, label, note) in enumerate(rows):
        y = 60 + r * 58
        tones = {i: "green" for i in range(sorted_len)}
        if new is not None:
            tones[new] = "yellow"
        cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=14)
        d.text(x0 - 16, y + ch / 2, label, anchor="end", size=14)
        d.text(x0 + 5 * cw + 20, y + ch / 2, note, anchor="start", size=13)
        if new is not None and old != new:
            xo, xn = x0 + old * cw + cw / 2, x0 + new * cw + cw / 2
            d.arrow((xo, y + ch + 2), (xo, y + ch + 12), (xn, y + ch + 12), (xn, y + ch + 3))
    d.box(196, 348, 22, 18, None, r=2, tone="green")
    d.text(226, 357, "sorted part", anchor="start", size=13)
    d.box(380, 348, 22, 18, None, r=2, tone="yellow")
    d.text(410, 357, "item just inserted", anchor="start", size=13)
    return d


@diagram(T, "## 5. Merge Sort")
def exam_papers():
    d = D("exam-papers", 720, 380, "One call of merge_sort on 38, 27, 43, 3, 9, 82, 10, 15. Divide: compute mid = 4 and split into 38, 27, 43, 3 and 9, 82, 10, 15, which costs O(1) plus the slice copies. Conquer: two recursive calls sort the halves into 3, 27, 38, 43 and 9, 10, 15, 82. Combine: merge(left, right) builds 3, 9, 10, 15, 27, 38, 43, 82 in O(n). The running time follows T(n) = 2T(n/2) + O(n), which solves to O(n log n).")
    d.title("Merge sort: divide, conquer, combine")
    cw, ch = 34, 30
    vals = [38, 27, 43, 3, 9, 82, 10, 15]
    lx, rx = 124, 460          # left edges of the two half rows

    d.text(40, 83, "Divide", anchor="start", size=14)
    cells(d, 360 - 4 * cw, 68, vals, cw=cw, ch=ch, default="blue", size=13)
    d.text(360 + 4 * cw + 14, 83, "`mid = len(items) // 2`", anchor="start", size=12)
    d.arrow((300, 102), (lx + 2 * cw, 140))
    d.arrow((420, 102), (rx + 2 * cw, 140))

    d.text(40, 159, "Conquer", anchor="start", size=14)
    cells(d, lx, 144, vals[:4], cw=cw, ch=ch, default="blue", size=13)
    cells(d, rx, 144, vals[4:], cw=cw, ch=ch, default="blue", size=13)
    d.box(lx - 24, 186, 4 * cw + 48, 30, "`merge_sort(items[:mid])`", r=4, tone="orange", size=12)
    d.box(rx - 24, 186, 4 * cw + 48, 30, "`merge_sort(items[mid:])`", r=4, tone="orange", size=12)
    d.arrow((lx + 2 * cw, 218), (lx + 2 * cw, 232))
    d.arrow((rx + 2 * cw, 218), (rx + 2 * cw, 232))
    cells(d, lx, 236, sorted(vals[:4]), cw=cw, ch=ch, default="green", size=13)
    cells(d, rx, 236, sorted(vals[4:]), cw=cw, ch=ch, default="green", size=13)

    d.text(40, 311, "Combine", anchor="start", size=14)
    d.arrow((lx + 2 * cw, 270), (300, 292))
    d.arrow((rx + 2 * cw, 270), (420, 292))
    cells(d, 360 - 4 * cw, 296, sorted(vals), cw=cw, ch=ch, default="green", size=13)
    d.text(360 + 4 * cw + 14, 311, "`merge(left, right)`: `O(n)`", anchor="start", size=12)
    d.text(360, 360, "`T(n) = 2T(n/2) + O(n)`  gives  `O(n log n)`", size=14)
    return d


@diagram(T, "### The split tree")
def split_tree():
    d = D("merge-sort-tree", 720, 400, "Merge sort on 38, 27, 43, 3, 9, 82, 10, 15. Three rows of splitting halve the list until every piece has one item. Three rows of merging then build sorted pairs 27 38, 3 43, 9 82, 10 15, then sorted fours 3 27 38 43 and 9 10 15 82, then the sorted list 3, 9, 10, 15, 27, 38, 43, 82.")
    d.title("Split down to single items, then merge up")
    vals = [38, 27, 43, 3, 9, 82, 10, 15]
    rows = [[vals], [vals[:4], vals[4:]], [vals[0:2], vals[2:4], vals[4:6], vals[6:8]], [[v] for v in vals],
            [[27, 38], [3, 43], [9, 82], [10, 15]], [[3, 27, 38, 43], [9, 10, 15, 82]], [sorted(vals)]]
    gaps = {1: 0, 2: 40, 4: 26, 8: 14}
    tones = ["blue", "blue", "blue", "yellow", "orange", "orange", "green"]
    names = ["Split", "Split", "Split", "One item each", "Merge", "Merge", "Merge"]
    cw, ch, cx = 32, 30, 400
    prev = []
    for r, groups in enumerate(rows):
        y = 56 + r * 46
        gap = gaps[len(groups)]
        total = 8 * cw + (len(groups) - 1) * gap
        x = cx - total / 2
        centres = []
        for g in groups:
            cells(d, x, y, g, cw=cw, ch=ch, default=tones[r], size=12)
            centres.append(x + len(g) * cw / 2)
            x += len(g) * cw + gap
        if prev:
            if len(centres) > len(prev):
                for i, px in enumerate(prev):
                    for c in centres[2 * i:2 * i + 2]:
                        d.line((px, y - 14), (c, y - 2))
            else:
                for i, c in enumerate(centres):
                    for px in prev[2 * i:2 * i + 2]:
                        d.line((px, y - 14), (c, y - 2))
        prev = centres
        d.text(30, y + ch / 2, names[r], anchor="start", size=13)
    d.text(400, 384, "`log n` levels, `n` items on each level: `O(n log n)`", size=14)
    return d


@diagram(T, "### The merge step")
def merge_step():
    d = D("merge-step", 720, 380, "Merging the sorted lists 3, 27, 38, 43 and 9, 10, 15, 82 with two pointers i and j. Step 1 compares 3 and 9 and takes 3. Step 2 compares 27 and 9 and takes 9. Step 3 compares 27 and 10 and takes 10. Later the right list has only 82 left after the left list empties, so 82 is copied to the end, giving 3, 9, 10, 15, 27, 38, 43, 82.")
    d.title("Merge: compare the two fronts, take the smaller")
    left, right = [3, 27, 38, 43], [9, 10, 15, 82]
    xl, xr, xo, cw, ch = 40, 210, 400, 34, 30
    d.text(xl + 68, 62, "`left`", size=14)
    d.text(xr + 68, 62, "`right`", size=14)
    d.text(xo + 136, 62, "`result`", size=14)
    frames = [(0, 0, 1, "`3 <= 9`: take `3`"), (1, 0, 2, "`27 > 9`: take `9`"),
              (1, 1, 3, "`27 > 10`: take `10`"), (4, 3, 8, "after 7 takes, left is empty: copy `82`")]
    for r, (i, j, n_out, note) in enumerate(frames):
        y = 80 + r * 68
        lt = {k: "gray" for k in range(i)}
        rt = {k: "gray" for k in range(j)}
        if i < 4:
            lt[i] = "yellow"
        rt[j] = "yellow"
        cells(d, xl, y, left, cw=cw, ch=ch, tones=lt, size=12)
        cells(d, xr, y, right, cw=cw, ch=ch, tones=rt, size=12)
        out = sorted(left + right)[:n_out]
        cells(d, xo, y, out, cw=cw, ch=ch, default="green", size=12)
        if i < 4:
            under(d, xl, y + ch + 11, cw, {i: "i"})
        under(d, xr, y + ch + 11, cw, {j: "j"})
        d.text(xo, y + ch + 13, note, anchor="start", size=12)
    d.text(360, 362, "Every item is taken once: merging is `O(n)`", size=14)
    return d


@diagram(T, "## 6. Quick Sort")
def quick_idea():
    d = D("quick-sort-idea", 720, 340, "Quick sort on 7, 2, 9, 4, 3, 8, 5. The pivot 5 splits the list into smaller items 2, 4, 3 on the left and bigger items 7, 9, 8 on the right, and 5 is now in its final place. The left part uses pivot 3 and the right part uses pivot 8. Every pivot lands in its final place, giving 2, 3, 4, 5, 7, 8, 9.")
    d.title("Quick sort: split around a pivot")
    cw, ch = 40, 34

    def groups(y, parts, x0):
        x = x0
        for vals, tone in parts:
            cells(d, x, y, vals, cw=cw, ch=ch, default=tone, size=14)
            x += len(vals) * cw + 18

    groups(66, [([7, 2, 9, 4, 3, 8], "blue"), ([5], "orange")], 220)
    d.text(204, 83, "pivot `5`", anchor="end", size=14)
    groups(146, [([2, 4], "blue"), ([3], "orange"), ([5], "green"), ([7, 9], "blue"), ([8], "orange")], 182)
    d.text(166, 163, "pivots `3`, `8`", anchor="end", size=14)
    groups(226, [([2], "green"), ([3], "green"), ([4], "green"), ([5], "green"), ([7], "green"), ([8], "green"), ([9], "green")], 146)
    d.text(130, 243, "all placed", anchor="end", size=14)
    d.arrow((360, 104), (360, 140))
    d.text(372, 122, "smaller left, bigger right", anchor="start", size=13)
    d.arrow((360, 184), (360, 220))
    d.text(372, 202, "same again on each side", anchor="start", size=13)
    d.box(180, 286, 26, 20, None, r=2, tone="orange")
    d.text(214, 296, "pivot", anchor="start", size=13)
    d.box(330, 286, 26, 20, None, r=2, tone="green")
    d.text(364, 296, "in its final place", anchor="start", size=13)
    return d


@diagram(T, "### Partition in place")
def lomuto():
    d = D("lomuto-partition", 720, 400, "Lomuto partition of 7, 2, 9, 4, 3, 8 with pivot 5 at the end. Each row shows the list before one step. Pointer j scans left to right and b marks the end of the smaller zone. 7 is skipped. 2 is smaller, so it swaps with a[b] and b moves right. 9 is skipped. 4 and then 3 are swapped into the smaller zone. 8 is skipped. Finally the pivot swaps into position b, index 3, giving 2, 4, 3, 5, 9, 8, 7.")
    d.title("Partition: smaller items move left of `b`")
    x0, cw, ch = 150, 44, 32
    frames = [([7, 2, 9, 4, 3, 8, 5], 0, 0, "`7 > 5`: skip"),
              ([7, 2, 9, 4, 3, 8, 5], 0, 1, "`2 < 5`: swap with `a[b]`, `b += 1`"),
              ([2, 7, 9, 4, 3, 8, 5], 1, 3, "`4 < 5`: swap with `a[b]`, `b += 1`"),
              ([2, 4, 9, 7, 3, 8, 5], 2, 4, "`3 < 5`: swap with `a[b]`, `b += 1`"),
              ([2, 4, 3, 7, 9, 8, 5], 3, 5, "`8 > 5`: skip. Loop ends"),
              ([2, 4, 3, 5, 9, 8, 7], 3, None, "pivot swaps with `a[b]`: home")]
    for r, (vals, b, j, note) in enumerate(frames):
        y = 58 + r * 54
        if j is None:
            tones = {k: "green" for k in range(3)}
            tones[3] = "orange"
            labels = {3: "b"}
        else:
            tones = {k: "green" for k in range(b)}
            tones[6] = "orange"
            tones[j] = "yellow"
            labels = {b: "b j"} if b == j else {b: "b", j: "j"}
        cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=14)
        under(d, x0, y + ch + 8, cw, labels)
        d.text(x0 + 7 * cw + 20, y + ch / 2, note, anchor="start", size=13)
        d.text(x0 - 16, y + ch / 2, f"`{r + 1}`", anchor="end", size=13)
    d.text(360, 388, "Green: smaller than `5`.  Orange: the pivot.  Yellow: `a[j]`", size=13)
    return d


@diagram(T, "### The worst case: already sorted input")
def worst_case():
    d = D("quick-sort-worst", 720, 370, "Left: on mixed input the pivot splits the list into halves, 8 then 4 and 4, then 2s, then 1s: about log n levels, O(n log n). Right: on sorted input 1 to 8 the last item is always the largest, so each level only removes the pivot: 8 items, then 7, then 6, down to 1. That is n levels and O(n squared) work.")
    d.title("Good pivots vs a sorted list")
    d.text(180, 64, "Mixed input: halves", size=14)
    widths = [(1, 272), (2, 128), (4, 56), (8, 20)]
    prev = []
    for r, (n, w) in enumerate(widths):
        y = 84 + r * 56
        gap = (272 - n * w) / max(1, n - 1) if n > 1 else 0
        centres = []
        for k in range(n):
            x = 44 + k * (w + gap)
            d.box(x, y, w, 30, f"`{8 // n}`", r=0, tone="blue", size=12)
            centres.append(x + w / 2)
        for i, px in enumerate(prev):
            for c in centres[2 * i:2 * i + 2]:
                d.line((px, y - 24), (c, y - 2))
        prev = centres
    d.text(180, 330, "`log n` levels: `O(n log n)`", size=14)
    d.text(536, 64, "Sorted input: `1..8`", size=14)
    cw = 30
    for k in range(8):
        y = 80 + k * 29
        n = 8 - k
        cells(d, 416, y, list(range(1, n + 1)), cw=cw, ch=24, tones={n - 1: "orange"}, size=11)
    d.text(560, 330, "`n` levels: `O(n^2)`", size=14)
    d.line((360, 60), (360, 320), dashed=True)
    return d


@diagram(T, "## 7. Stability: Sorting by Two Keys")
def stability():
    d = D("stable-sort", 720, 350, "Students sorted by name: Asha B, Ben A, Chen B, Dev A, Eva C. After a stable sort by grade: Ben A, Dev A, Asha B, Chen B, Eva C. Ben is still before Dev and Asha is still before Chen, because equal grades keep their earlier order.")
    d.title("A stable sort keeps ties in their old order")
    before = [("Asha", "B"), ("Ben", "A"), ("Chen", "B"), ("Dev", "A"), ("Eva", "C")]
    after = sorted(before, key=lambda s: s[1])
    xl, xr, w, h = 70, 440, 150, 36
    d.text(xl + w / 2, 62, "Sorted by name", size=14)
    d.text(xr + w / 2, 62, "Then sorted by grade", size=14)
    tie = {"Ben", "Dev"}
    for k, (name, g) in enumerate(before):
        y = 80 + k * 46
        d.box(xl, y, w, h, f"{name}   `{g}`", tone="yellow" if name in tie else "blue", size=14)
        j = after.index((name, g))
        d.arrow((xl + w + 6, y + h / 2), (xr - 8, 80 + j * 46 + h / 2))
    for k, (name, g) in enumerate(after):
        y = 80 + k * 46
        d.box(xr, y, w, h, f"{name}   `{g}`", tone="yellow" if name in tie else "green", size=14)
    d.bracket(xr + w + 6, 80, 80 + 46 + h, label="still\nBen, Dev", size=13)
    d.text(360, 328, "Python's `sorted()` is always stable", size=14)
    return d


@diagram(T, "## 8. Python's sorted() and sort()")
def key_func():
    d = D("sort-key", 720, 340, "sorted(words, key=len). Each word, banana, apple, Fig and cherry, is turned into its key: 6, 5, 3 and 6. The list is sorted by the keys, giving Fig, apple, banana, cherry. banana stays before cherry because their keys tie and the sort is stable.")
    d.title("`key=` turns each item into a sort value")
    words = ["banana", "apple", "Fig", "cherry"]
    x0, cw = 170, 120
    d.text(x0 - 16, 81, "items", anchor="end", size=14)
    d.text(x0 - 16, 151, "`len(w)`", anchor="end", size=14)
    d.text(x0 - 16, 251, "sorted", anchor="end", size=14)
    for i, w in enumerate(words):
        x = x0 + i * cw
        d.box(x + 6, 64, cw - 12, 34, f"`'{w}'`", r=2, tone="blue", size=14)
        d.arrow((x + cw / 2, 100), (x + cw / 2, 130))
        d.box(x + 30, 134, cw - 60, 34, f"`{len(w)}`", r=2, tone="orange", size=14)
    d.arrow((x0 + 2 * cw, 172), (x0 + 2 * cw, 228))
    d.text(x0 + 2 * cw + 14, 200, "sort by the keys, smallest first", anchor="start", size=13)
    for i, w in enumerate(sorted(words, key=len)):
        x = x0 + i * cw
        d.box(x + 6, 234, cw - 12, 34, f"`'{w}'`", r=2, tone="green", size=14)
        d.text(x + cw / 2, 282, f"`{len(w)}`", size=12)
    d.text(360, 318, "Keys tie at `6`: `banana` stays before `cherry`", size=14)
    return d


@diagram(T, "### How Python sorts: Timsort")
def timsort():
    d = D("timsort-runs", 720, 330, "Timsort on 1, 4, 7, 9, 8, 5, 2, 3, 6, 10, 11. It finds three runs: 1 4 7 9 going up, 8 5 2 going down which it reverses to 2 5 8, and 3 6 10 11 going up. It merges the first two runs into 1 2 4 5 7 8 9, then merges with the last run to get the sorted list.")
    d.title("Timsort: find sorted runs, then merge them")
    x0, cw, ch = 150, 40, 32
    vals = [1, 4, 7, 9, 8, 5, 2, 3, 6, 10, 11]
    d.text(x0 - 16, 76, "Input", anchor="end", size=14)
    cells(d, x0, 60, vals, cw=cw, ch=ch, size=13)
    d.hbracket(x0 + 2, x0 + 4 * cw - 2, 98, "run: up", size=12)
    d.hbracket(x0 + 4 * cw + 2, x0 + 7 * cw - 2, 98, "run: down, reverse", size=12)
    d.hbracket(x0 + 7 * cw + 2, x0 + 11 * cw - 2, 98, "run: up", size=12)

    def row(y, label, parts, tone):
        d.text(x0 - 16, y + ch / 2, label, anchor="end", size=14)
        x = x0
        for p in parts:
            cells(d, x, y, p, cw=cw, ch=ch, default=tone, size=13)
            x += len(p) * cw + 10

    row(150, "Runs", [[1, 4, 7, 9], [2, 5, 8], [3, 6, 10, 11]], "purple")
    row(206, "Merge", [[1, 2, 4, 5, 7, 8, 9], [3, 6, 10, 11]], "orange")
    row(262, "Merge", [sorted(vals)], "green")
    d.text(360, 314, "Already sorted input is one long run: `O(n)`", size=13)
    return d


@diagram(T, "## 9. Sorting by Multiple Keys")
def tuple_keys():
    d = D("tuple-keys", 720, 360, "Each player becomes a key tuple: Riya 88 becomes minus 88 and Riya, Arjun 95 becomes minus 95 and Arjun, and so on. Tuples compare their first items first. Arjun and Aditi tie on minus 95, so their names decide and Aditi comes first. The result is Aditi 95, Arjun 95, Meera 88, Riya 88, Kabir 72.")
    d.title("Tuple keys: compare the first item, then the next")
    players = [("Riya", 88), ("Arjun", 95), ("Meera", 88), ("Kabir", 72), ("Aditi", 95)]
    ranked = sorted(players, key=lambda p: (-p[1], p[0]))
    d.text(105, 62, "players", size=14)
    d.text(345, 62, "`(-points, name)`", size=14)
    d.text(600, 62, "sorted", size=14)
    for k, (n, s) in enumerate(players):
        y = 78 + k * 44
        d.box(30, y, 150, 34, f"{n} `{s}`", tone="blue", size=14)
        d.arrow((184, y + 17), (232, y + 17))
        d.box(236, y, 218, 34, f"`(-{s}, '{n}')`", tone="orange", size=13)
    d.arrow((460, 176), (508, 176))
    for k, (n, s) in enumerate(ranked):
        y = 78 + k * 44
        d.box(520, y, 160, 34, f"{n} `{s}`", tone="yellow" if s == 95 else "green", size=14)
    d.text(360, 316, "`-95` ties, so the names decide: `'Aditi' < 'Arjun'`", size=14)
    d.text(360, 340, "Minus turns high-to-low into low-to-high", size=13)
    return d


@diagram(T, "## 10. Counting Sort for Small Ranges")
def counting():
    d = D("counting-sort", 720, 350, "Counting sort on the marks 7, 3, 10, 3, 7, 0, 9, 7, which range from 0 to 10. One counter per mark: mark 0 appears once, 3 twice, 7 three times, 9 once, 10 once, the rest zero. Writing each mark as many times as its count gives 0, 3, 3, 7, 7, 7, 9, 10. No comparisons are needed.")
    d.title("Counting sort: one pile per possible mark")
    marks = [7, 3, 10, 3, 7, 0, 9, 7]
    d.text(170, 80, "marks", anchor="end", size=14)
    cells(d, 184, 64, marks, cw=44, ch=32, size=13)
    d.arrow((360, 100), (360, 136))
    d.text(372, 118, "add 1 to the pile of each mark", anchor="start", size=13)
    counts = [marks.count(v) for v in range(11)]
    x0, cw = 90, 50
    for v in range(11):
        d.text(x0 + v * cw + cw / 2, 154, f"`{v}`", size=12)
    cells(d, x0, 166, counts, cw=cw, ch=34, tones={7: "yellow"}, default="purple", size=14)
    d.text(x0 - 10, 183, "count", anchor="end", size=13)
    d.text(x0 - 10, 154, "mark", anchor="end", size=12)
    d.arrow((360, 206), (360, 242))
    d.text(372, 224, "write each mark `count` times", anchor="start", size=13)
    out = sorted(marks)
    cells(d, 184, 248, out, cw=44, ch=32, tones={3: "yellow", 4: "yellow", 5: "yellow"}, default="green", size=13)
    d.text(170, 264, "sorted", anchor="end", size=14)
    d.text(360, 318, "`O(n + k)`: `n = 8` papers, `k = 11` possible marks", size=14)
    return d


@diagram(T, "## 11. Big O of the Sorting Algorithms")
def compare_table():
    d = D("sort-compare", 720, 370, "A colour-coded table of the sorting algorithms. Bubble, selection and insertion sort are O(n squared) on average; bubble and insertion are O(n) at best. Merge sort is O(n log n) always with O(n) space and is stable. Quick sort is O(n log n) on average, O(n squared) worst, O(log n) space, not stable. Timsort is O(n) best, O(n log n) worst, stable. Counting sort is O(n plus k).")
    d.title("Sorting algorithms side by side")
    head = ["", "Best", "Average", "Worst", "Space", "Stable"]
    rows = [("Bubble", "O(n)", "O(n^2)", "O(n^2)", "O(1)", "yes"),
            ("Selection", "O(n^2)", "O(n^2)", "O(n^2)", "O(1)", "no"),
            ("Insertion", "O(n)", "O(n^2)", "O(n^2)", "O(1)", "yes"),
            ("Merge", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "yes"),
            ("Quick", "O(n log n)", "O(n log n)", "O(n^2)", "O(log n)", "no"),
            ("Timsort", "O(n)", "O(n log n)", "O(n log n)", "O(n)", "yes"),
            ("Counting", "O(n + k)", "O(n + k)", "O(n + k)", "O(k)", "yes")]
    xs = [30, 150, 270, 390, 510, 620]
    ws = [120, 120, 120, 120, 110, 70]
    y0, h = 54, 38
    for c, lab in enumerate(head):
        if lab:
            d.box(xs[c], y0, ws[c], h, lab, r=0, tone="gray", size=14)
    for r, row in enumerate(rows):
        y = y0 + (r + 1) * h
        d.box(xs[0], y, ws[0], h, row[0], r=0, tone="blue", size=14)
        for c in range(1, 6):
            v = row[c]
            if c == 5:
                tone = "green" if v == "yes" else "red"
                lab = v
            else:
                bad = v == "O(n^2)" or (c == 4 and v == "O(n)")
                tone = "red" if v == "O(n^2)" else "yellow" if bad else "green"
                lab = f"`{v}`"
            d.box(xs[c], y, ws[c], h, lab, r=0, tone=tone, size=13)
    return d


@diagram(T, "## 12. Interview Problem: Sort Colours")
def dutch_flag():
    d = D("sort-colours", 720, 400, "Sort colours on 2, 0, 2, 1, 1, 0 with three pointers L for low, M for mid and H for high. Each row shows the list before one decision. A 2 at M swaps with H and H moves left. A 0 at M swaps with L and both move right. A 1 at M only advances M. The green zones at both ends are finished. It stops when M passes H, with 0, 0, 1, 1, 2, 2.")
    d.title("Sort colours with `low`, `mid` and `high`")
    x0, cw, ch = 150, 42, 30
    frames = [([2, 0, 2, 1, 1, 0], 0, 0, 5, "`2`: swap with H, H moves left"),
              ([0, 0, 2, 1, 1, 2], 0, 0, 4, "`0`: swap with L, L and M move right"),
              ([0, 0, 2, 1, 1, 2], 1, 1, 4, "`0`: swap with L, L and M move right"),
              ([0, 0, 2, 1, 1, 2], 2, 2, 4, "`2`: swap with H, H moves left"),
              ([0, 0, 1, 1, 2, 2], 2, 2, 3, "`1`: M moves right"),
              ([0, 0, 1, 1, 2, 2], 2, 3, 3, "`1`: M moves right"),
              ([0, 0, 1, 1, 2, 2], 2, 4, 3, "M passed H: done")]
    for r, (vals, lo, mid, hi, note) in enumerate(frames):
        y = 56 + r * 47
        tones = {}
        for k in range(6):
            if k < lo or k > hi:
                tones[k] = "green"
            elif k < mid:
                tones[k] = "gray"
        if mid <= hi:
            tones[mid] = "yellow"
        cells(d, x0, y, vals, cw=cw, ch=ch, tones=tones, size=13)
        labels = {}
        for name, k in (("L", lo), ("M", mid), ("H", hi)):
            if 0 <= k < 6:
                labels[k] = (labels[k] + " " + name) if k in labels else name
        under(d, x0, y + ch + 8, cw, labels, size=11)
        d.text(x0 + 6 * cw + 20, y + ch / 2, note, anchor="start", size=13)
        d.text(x0 - 16, y + ch / 2, f"`{r + 1}`", anchor="end", size=13)
    return d


@diagram(T, "## 13. Interview Problem: Merge Intervals (Preview)")
def intervals():
    d = D("merge-intervals", 720, 340, "Meetings 9 to 11, 10 to 12, 11 to 12, 13 to 14 and 15 to 16 drawn on a time line after sorting by start time. The first three overlap and merge into one busy block from 9 to 12. 13 to 14 and 15 to 16 stay separate. Result: 9 to 12, 13 to 14, 15 to 16.")
    d.title("Sort by start, then merge overlaps")
    x9, step = 150, 66

    def X(t):
        return x9 + (t - 9) * step

    meets = sorted([[9, 11], [15, 16], [10, 12], [13, 14], [11, 12]])
    d.text(132, 74, "sorted\nby start", anchor="end", size=13)
    for k, (a, b) in enumerate(meets):
        y = 60 + k * 30
        d.box(X(a), y, X(b) - X(a), 24, f"`{a}-{b}`", r=4, tone="yellow" if a < 12 else "blue", size=12)
    d.line((X(9), 222), (X(16) + 10, 222))
    for t in range(9, 17):
        d.line((X(t), 218), (X(t), 226))
        d.text(X(t), 240, f"`{t}`", size=12)
    d.text(X(16) + 22, 222, "hour", anchor="start", size=12)
    d.text(132, 285, "busy\nblocks", anchor="end", size=13)
    for a, b in [[9, 12], [13, 14], [15, 16]]:
        d.box(X(a), 270, X(b) - X(a), 30, f"`{a}-{b}`", r=4, tone="green", size=13)
    d.text(360, 322, "After sorting, only the last block can overlap the next meeting", size=13)
    return d


@diagram(T, "## 14. Interview Problem: Kth Largest Element")
def quickselect():
    d = D("quickselect", 720, 340, "Quickselect for the 2nd largest of 3, 2, 1, 5, 6, 4, which is index 4 in sorted order. Partitioning around 4 puts 4 at index 3, so the answer must be on the right: the left part 3, 2, 1 is thrown away. Partitioning 6, 5 around 5 puts 5 at index 4, the target, so the answer is 5.")
    d.title("Quickselect: partition, keep only one side")
    x0, cw, ch = 140, 50, 34
    for i in range(6):
        d.text(x0 + i * cw + cw / 2, 62, f"`{i}`", size=12)
    d.text(x0 - 14, 93, "Input", anchor="end", size=14)
    cells(d, x0, 76, [3, 2, 1, 5, 6, 4], cw=cw, ch=ch, tones={5: "orange"}, size=14)
    d.text(x0 + 6 * cw + 20, 93, "target index `6 - 2 = 4`", anchor="start", size=13)
    d.text(x0 - 14, 173, "Pivot `4`", anchor="end", size=14)
    cells(d, x0, 156, [3, 2, 1, 4, 6, 5], cw=cw, ch=ch, tones={0: "red", 1: "red", 2: "red", 3: "orange"}, size=14)
    d.text(x0 + 6 * cw + 20, 173, "`4` lands at `3 < 4`:\ndrop the left side", anchor="start", size=13, lh=20)
    d.text(x0 - 14, 253, "Pivot `5`", anchor="end", size=14)
    cells(d, x0, 236, [3, 2, 1, 4, 5, 6], cw=cw, ch=ch, tones={0: "gray", 1: "gray", 2: "gray", 3: "gray", 4: "green"}, size=14)
    d.text(x0 + 6 * cw + 20, 253, "`5` lands at `4`: found", anchor="start", size=13)
    d.text(360, 312, "Work `n + n/2 + n/4 + ...` is about `2n`: `O(n)` on average", size=14)
    return d


@diagram(T, "## 15. Custom Comparators: Largest Number")
def largest_number():
    d = D("largest-number", 720, 330, "Comparing 3 and 30 by joining them both ways: 3 then 30 gives 330, and 30 then 3 gives 303. 330 is bigger, so 3 goes first. Sorting as plain numbers, biggest first, gives 34, 30, 9, 5, 3 and the number 3430953, which is wrong. Sorting with the pair rule gives 9, 5, 34, 3, 30 and the number 9534330, the largest.")
    d.title("Compare two items by joining them both ways")
    d.box(60, 64, 260, 44, "`'3' + '30'` = `'330'`", tone="green", size=14)
    d.box(400, 64, 260, 44, "`'30' + '3'` = `'303'`", tone="red", size=14)
    d.text(360, 86, "vs", size=14)
    d.text(360, 132, "`330` is bigger, so `3` goes before `30`", size=14)

    def row(y, label, vals, tone, result):
        d.text(30, y - 14, label, anchor="start", size=13)
        cells(d, 30, y, vals, cw=56, ch=34, default=tone, size=14)
        d.arrow((318, y + 17), (360, y + 17))
        d.box(372, y, 180, 34, f"`{result}`", tone=tone, size=15)

    row(184, "As numbers, biggest first: wrong", [34, 30, 9, 5, 3], "red", "3430953")
    row(262, "With the pair rule: largest", [9, 5, 34, 3, 30], "green", "9534330")
    return d
