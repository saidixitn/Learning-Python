"""DSA Topic 11 diagrams: heaps and priority queues."""
from site_builder.diagrams import D, diagram

T = "topic-11-*"


def layout(n, cx, y0, w, dy):
    """x, y of heap index 0..n-1, each level splitting the width evenly."""
    pos = []
    for i in range(n):
        depth = (i + 1).bit_length() - 1
        k = i + 1 - 2 ** depth
        pos.append((cx - w / 2 + (k + 0.5) * w / 2 ** depth, y0 + depth * dy))
    return pos


def heap_tree(d, vals, cx, y0, w, dy=62, r=18, tones=None, size=14, labels=True):
    """A heap list drawn as a tree: edges first, circles on top. tones: {index: tone}."""
    tones = tones or {}
    pos = layout(len(vals), cx, y0, w, dy)
    for i in range(1, len(vals)):
        d.line(pos[(i - 1) // 2], pos[i])
    for i, (x, y) in enumerate(pos):
        d.circle(x, y, r, f"`{vals[i]}`" if labels else None, tone=tones.get(i, "purple"), size=size)
    return pos


def cells(d, x0, y, vals, cw=40, ch=36, tones=None, size=14, default="purple"):
    """A row of list cells. tones: {index: tone}."""
    tones = tones or {}
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, y, cw, ch, f"`{v}`", r=0, tone=tones.get(i, default), size=size)


@diagram(T, "## 1. What a Priority Queue Is")
def er_room():
    d = D("er-room", 720, 340, "The same four patients, stored as (name, urgency) tuples in arrival order: (Asha, 3), (Ben, 1), (Chen, 4), (Dev, 2). A FIFO queue removes them with popleft in arrival order: Asha, Ben, Chen, Dev. A priority queue removes the smallest urgency first: Ben, Dev, Asha, Chen. Lower urgency numbers mean more urgent. Scanning a list for each pop costs O(n); a heap costs O(log n) per push and pop.")
    d.title("FIFO order vs priority order")
    arrivals = [(3, "Asha"), (1, "Ben"), (4, "Chen"), (2, "Dev")]
    d.text(40, 66, "Pushed in arrival order", anchor="start", size=13)
    for i, (u, name) in enumerate(arrivals):
        d.box(40 + i * 150, 80, 138, 38, f"`(\"{name}\", {u})`", tone="blue", size=13)
    rows = [("FIFO queue: `popleft()`", "arrival order", arrivals, "gray"),
            ("Priority queue: pop", "smallest urgency first", sorted(arrivals), "purple")]
    for r, (label, rule, items, tone) in enumerate(rows):
        y = 170 + r * 84
        d.text(40, y - 14, label, anchor="start", size=13)
        d.text(680, y - 14, rule, anchor="end", size=12)
        for i, (u, name) in enumerate(items):
            d.box(40 + i * 150, y, 124, 38, f"`{name}`", tone="yellow" if (r == 1 and i == 0) else tone, size=13)
            if i < 3:
                d.arrow((168 + i * 150, y + 19), (186 + i * 150, y + 19))
    d.text(360, 322, "List scan: `O(n)` per pop. Heap: `O(log n)` per push and pop", size=13)
    return d


@diagram(T, "## 2. What Is a Heap?")
def heap_property():
    d = D("heap-property", 720, 340, "A min-heap of eight values drawn as a tree. The root 1 is the smallest. Every parent is smaller than or equal to its children: 1 is above 3 and 2, 3 is above 7 and 4, 2 is above 5 and 9, and 7 is above 8. Siblings such as 3 and 2 are in no particular order, so the heap is not sorted.")
    d.title("A min-heap: every parent <= its children")
    heap_tree(d, [1, 3, 2, 7, 4, 5, 9, 8], 290, 84, 440, dy=72, r=20, tones={0: "yellow", 1: "orange", 2: "orange"})
    d.text(322, 84, "Root: the smallest", anchor="start", size=14)
    d.text(290, 190, "`3` and `2`: any order", size=12)
    d.box(512, 140, 196, 120, "Parent `<=` child\nat every edge\n\nNot sorted: only\nthe root is known", tone="gray", size=13)
    return d


@diagram(T, "### Complete binary trees")
def complete_or_not():
    d = D("complete-or-not", 720, 300, "Three tree shapes. The first is complete: levels 0 and 1 are full and the last level fills from the left. The second has a gap in the middle of its last level, so it is not complete. The third has a missing node on level 1 while level 2 has nodes, so it is not complete. Only the first shape can be a heap.")
    d.title("Only complete trees can be heaps")
    shapes = [("Complete", [1, 1, 1, 1, 1, 1, 0], None, "green"),
              ("Gap in last level", [1, 1, 1, 1, 0, 1, 0], 4, "red"),
              ("Level 1 not full", [1, 1, 0, 1, 1, 0, 0], 2, "red")]
    for s, (name, present, hole, tone) in enumerate(shapes):
        cx = 125 + s * 235
        d.text(cx, 64, name, size=14)
        pos = layout(7, cx, 100, 200, 64)
        for i in range(1, 7):
            if present[i] and present[(i - 1) // 2]:
                d.line(pos[(i - 1) // 2], pos[i])
        for i, (x, y) in enumerate(pos):
            if present[i]:
                d.circle(x, y, 16, None, tone="purple")
            elif i == hole:
                d.box(x - 15, y - 15, 30, 30, "`?`", dashed=True, tone="red", size=13)
        d.box(cx - 50, 250, 100, 30, "Yes" if tone == "green" else "No", tone=tone, size=14)
    for x in (242, 477):
        d.line((x, 56), (x, 284), dashed=True)
    return d


@diagram(T, "## 3. A Heap Stored in a List")
def heap_array():
    d = D("heap-array", 720, 340, "The heap 1, 3, 2, 7, 4, 5, 9, 8 drawn as a tree with index numbers, and the same values in a list. Node 3 is at index 1. Its children 7 and 4 are at indexes 3 and 4, which are 2 times 1 plus 1 and 2 times 1 plus 2. Its parent 1 is at index 0, which is 1 minus 1, divided by 2.")
    d.title("The tree lives in a plain list")
    vals = [1, 3, 2, 7, 4, 5, 9, 8]
    tones = {0: "orange", 1: "yellow", 3: "green", 4: "green"}
    pos = heap_tree(d, vals, 170, 92, 300, dy=66, r=18, tones=tones)
    for i, (x, y) in enumerate(pos):
        d.text(x - 26, y - 20, f"`{i}`", size=11)
    x0, cw = 360, 42
    for i in range(8):
        d.text(x0 + i * cw + cw / 2, 86, f"`{i}`", size=12)
    cells(d, x0, 96, vals, cw=cw, ch=40, tones=tones)
    c = lambda i: x0 + i * cw + cw / 2
    d.arrow((c(1), 140), (c(1), 160), (c(3), 160), (c(3), 140))
    d.arrow((c(1), 140), (c(1), 176), (c(4), 176), (c(4), 140))
    d.arrow((c(1) + 12, 94), (c(1) + 12, 70), (c(0) + 12, 70), (c(0) + 12, 92))
    d.text(c(0) - 6, 62, "parent", anchor="end", size=12)
    d.box(380, 206, 300, 100, "Children of `i`: `2*i + 1`, `2*i + 2`\nParent of `i`: `(i - 1) // 2`\n\n`i = 1`: children `3`, `4`; parent `0`", tone="blue", size=13)
    return d


@diagram(T, "## 4. Push: Add and Sift Up")
def sift_up():
    d = D("sift-up", 720, 360, "Pushing 1 into the heap 2, 4, 3, 7, 9, 5, 8. The tree shows 1 appended at index 7, under 7. In the list frames, 1 swaps with its parent 7, then with 4, then with 2, and becomes the root. The result is 1, 2, 3, 4, 9, 5, 8, 7.")
    d.title("Push `1`: append, then swap up")
    d.text(150, 62, "After append", size=13)
    heap_tree(d, [2, 4, 3, 7, 9, 5, 8, 1], 150, 98, 260, dy=64, r=15, size=13,
              tones={7: "yellow", 3: "orange", 1: "orange", 0: "orange"})
    d.text(80, 318, "`1` climbs `3` levels", size=13)
    frames = [("add", [2, 4, 3, 7, 9, 5, 8, 1], 7, 3), ("swap", [2, 4, 3, 1, 9, 5, 8, 7], 3, 1),
              ("swap", [2, 1, 3, 4, 9, 5, 8, 7], 1, 0), ("done", [1, 2, 3, 4, 9, 5, 8, 7], 0, None)]
    x0, cw = 320, 40
    for i in range(8):
        d.text(x0 + i * cw + cw / 2, 72, f"`{i}`", size=12)
    for f, (label, vals, me, par) in enumerate(frames):
        y = 84 + f * 60
        tones = {me: "green" if par is None else "yellow"}
        if par is not None:
            tones[par] = "orange"
        cells(d, x0, y, vals, cw=cw, tones=tones)
        d.text(x0 + 8 * cw + 12, y + 18, label, anchor="start", size=13)
    d.box(330, 318, 26, 20, None, r=2, tone="yellow")
    d.text(364, 328, "new value", anchor="start", size=12)
    d.box(490, 318, 26, 20, None, r=2, tone="orange")
    d.text(524, 328, "its parent", anchor="start", size=12)
    return d


@diagram(T, "## 5. Pop: Remove the Smallest and Sift Down")
def sift_down():
    d = D("sift-down", 720, 380, "Popping from the heap 1, 2, 3, 4, 9, 5, 8, 7. The root 1 is removed and returned. The last item, 7, moves to the root. 7 swaps with its smaller child 2, then with its smaller child 4, and stops because it has no children. The heap is 2, 4, 3, 7, 9, 5, 8.")
    d.title("Pop: last item to the root, then sink")
    d.text(150, 62, "After moving `7` to the root", size=13)
    heap_tree(d, [7, 2, 3, 4, 9, 5, 8], 150, 104, 260, dy=74, r=17, size=13,
              tones={0: "yellow", 1: "orange", 3: "orange"})
    d.text(150, 300, "Always swap with the", size=13)
    d.text(150, 322, "smaller child", size=13)
    frames = [("take `1`", [1, 2, 3, 4, 9, 5, 8, 7], {0: "red", 7: "yellow"}),
              ("move", [7, 2, 3, 4, 9, 5, 8], {0: "yellow", 1: "orange"}),
              ("swap", [2, 7, 3, 4, 9, 5, 8], {1: "yellow", 3: "orange"}),
              ("done", [2, 4, 3, 7, 9, 5, 8], {3: "green"})]
    x0, cw = 320, 40
    for i in range(8):
        d.text(x0 + i * cw + cw / 2, 72, f"`{i}`", size=12)
    for f, (label, vals, tones) in enumerate(frames):
        y = 84 + f * 62
        cells(d, x0, y, vals, cw=cw, tones=tones)
        d.text(x0 + 8 * cw + 12, y + 18, label, anchor="start", size=13)
    d.text(500, 352, "Returns `1`. At most `log n` swaps", size=13)
    return d


@diagram(T, "## 6. Heapify: Build a Heap in O(n)")
def heapify_steps():
    d = D("heapify-steps", 720, 330, "Heapify on 9, 5, 7, 1, 3, 8, 2 in four frames. The leaves are already heaps. sift_down at index 2 moves 7 below 2. sift_down at index 1 moves 5 below 1. sift_down at index 0 moves 9 down two levels. The result is the heap 1, 3, 2, 5, 9, 8, 7.")
    d.title("Heapify: sift down from the last parent")
    frames = [("Start", [9, 5, 7, 1, 3, 8, 2], {2: "yellow", 3: "gray", 4: "gray", 5: "gray", 6: "gray"}),
              ("`sift_down(2)`", [9, 5, 2, 1, 3, 8, 7], {2: "green", 5: "green", 6: "green", 1: "yellow"}),
              ("`sift_down(1)`", [9, 1, 2, 5, 3, 8, 7], {1: "green", 3: "green", 4: "green", 0: "yellow"}),
              ("`sift_down(0)`", [1, 3, 2, 5, 9, 8, 7], {i: "green" for i in range(7)})]
    for f, (name, vals, tones) in enumerate(frames):
        cx = 90 + f * 180
        d.text(cx, 64, name, size=14)
        heap_tree(d, vals, cx, 100, 160, dy=58, r=15, tones=tones, size=13)
        cells(d, cx - 77, 250, vals, cw=22, ch=28, tones=tones, size=12)
    for x in (180, 360, 540):
        d.line((x, 56), (x, 284), dashed=True)
    d.text(360, 310, "Yellow: sifted next. Green: already a heap. Gray leaves need no work", size=13)
    return d


@diagram(T, "### Why heapify is O(n)")
def heapify_cost():
    d = D("heapify-cost", 720, 310, "A complete tree of 15 nodes, level by level. The 8 leaves on the bottom do no work. The 4 nodes above them sink at most 1 level, the 2 above those at most 2 levels, and the root at most 3. The total is at most 3 plus 4 plus 4 plus 0, which is 11 swaps, fewer than 15.")
    d.title("Most nodes are near the bottom")
    pos = layout(15, 210, 78, 340, 54)
    for i in range(1, 15):
        d.line(pos[(i - 1) // 2], pos[i])
    for i, (x, y) in enumerate(pos):
        d.circle(x, y, 11, None, tone="gray" if i >= 7 else "orange")
    rows = [("`1` node x `3` levels", "`= 3`"), ("`2` nodes x `2` levels", "`= 4`"),
            ("`4` nodes x `1` level", "`= 4`"), ("`8` leaves x `0`", "`= 0`")]
    for k, (a, b) in enumerate(rows):
        y = 78 + k * 54
        d.text(420, y, a, anchor="start", size=14)
        d.text(640, y, b, anchor="start", size=14)
    d.box(170, 262, 380, 36, "At most `11` swaps for `n = 15`: `O(n)`", tone="green", size=14)
    return d


@diagram(T, "## 7. Python's heapq Module")
def pushpop_replace():
    d = D("pushpop-replace", 720, 300, "The heap 2, 3, 5 and the new value 1. heappushpop pushes first, so 1 is the smallest and comes straight back out; the heap stays 2, 3, 5. heapreplace pops first, so it returns 2 and then adds 1; the heap becomes 1, 3, 5.")
    d.title("`heappushpop` vs `heapreplace`")
    rows = [("`heappushpop(h, 1)`", "push, then pop", "`1`", [2, 3, 5]),
            ("`heapreplace(h, 1)`", "pop, then push", "`2`", [1, 3, 5])]
    for r, (call, how, ret, after) in enumerate(rows):
        y = 76 + r * 100
        d.text(30, y - 8, call, anchor="start", size=15)
        cells(d, 30, y + 12, [2, 3, 5], cw=40, ch=36, tones={0: "yellow"})
        d.arrow((156, y + 30), (196, y + 30))
        d.box(200, y + 12, 160, 36, how, tone="orange", size=13)
        d.arrow((364, y + 30), (404, y + 30))
        d.box(408, y + 12, 110, 36, f"returns {ret}", tone="green", size=13)
        cells(d, 560, y + 12, after, cw=40, ch=36, tones={0: "yellow"})
        d.text(620, y - 8, "heap after", size=12)
    d.text(360, 280, "Both are `O(log n)`: one sift instead of two", size=13)
    return d


@diagram(T, "## 8. Max-Heaps with Negated Values")
def negate():
    d = D("negate", 720, 300, "Prices 30, 10, 50 and 20 are negated to -30, -10, -50 and -20. heapify makes the min-heap -50, -20, -30, -10, with -50 at the root. Negating the root again gives 50, the largest price.")
    d.title("Negated values give a max-heap")
    d.text(150, 92, "Prices", anchor="end", size=14)
    cells(d, 170, 74, [30, 10, 50, 20], cw=56, tones={2: "yellow"}, default="blue")
    d.arrow((282, 116), (282, 146))
    d.text(296, 131, "negate each, then `heapify`", anchor="start", size=13)
    d.text(150, 168, "Min-heap", anchor="end", size=14)
    cells(d, 170, 150, [-50, -20, -30, -10], cw=56, tones={0: "yellow"})
    d.text(198, 202, "root", size=12)
    d.arrow((198, 214), (198, 244))
    d.text(212, 229, "negate back", anchor="start", size=13)
    d.box(160, 248, 76, 36, "`50`", tone="green", size=15)
    d.box(470, 150, 220, 70, "Largest price becomes\nthe smallest number", tone="gray", size=13)
    d.text(580, 262, "Push `-x`, read `-h[0]`", size=14)
    return d


@diagram(T, "## 9. Ties and Tuples: (priority, counter, item)")
def tuple_compare():
    d = D("tuple-compare", 720, 300, "How Python compares the tuples 1, 1, Ben and 1, 3, Dev. The first items, the urgencies, are equal. The second items, the arrival counters, differ: 1 is less than 3, so Ben comes first. The names are never compared.")
    d.title("Python compares tuples left to right")
    heads = ["urgency", "counter", "item"]
    xs, ws = [170, 290, 410], [120, 120, 170]
    for x, w, h in zip(xs, ws, heads):
        d.text(x + w / 2, 66, h, size=13)
    for r, (u, c, name) in enumerate(((1, 1, "\"Ben\""), (1, 3, "\"Dev\""))):
        y = 80 + r * 50
        d.text(150, y + 20, "Ben" if r == 0 else "Dev", anchor="end", size=14)
        for x, w, v, tone in zip(xs, ws, (u, c, name), ("blue", "yellow", "gray")):
            d.box(x, y, w, 44, f"`{v}`", r=0, tone=tone, size=15)
    verdicts = [("equal", "gray"), ("`1 < 3`: decides", "green"), ("never compared", "gray")]
    for x, w, (txt, tone) in zip(xs, ws, verdicts):
        d.box(x + 4, 196, w - 8, 34, txt, tone=tone, size=12)
        d.arrow((x + w / 2, 178), (x + w / 2, 194))
    d.text(360, 268, "The counter is never equal, so the items are never compared", size=13)
    return d


@diagram(T, "## 10. Top K Largest with a Size-K Min-Heap")
def top_k_stream():
    d = D("top-k-stream", 720, 350, "Finding the 3 largest daily order counts from the stream 120, 45, 300, 87, 260, 15, 410, 99 with a min-heap of size 3. The first three are pushed. 87 beats 45 and replaces it. 260 beats 87 and replaces it. 15 is skipped. 410 beats 120 and replaces it. 99 is skipped. The heap ends with 260, 300 and 410; its root is always the smallest of the current top 3.")
    d.title("Top `3` with a min-heap of size `3`")
    stream = [120, 45, 300, 87, 260, 15, 410, 99]
    heaps = [[120], [45, 120], [45, 120, 300], [87, 120, 300], [120, 260, 300], [120, 260, 300],
             [260, 300, 410], [260, 300, 410]]
    actions = ["push", "push", "push", "replace", "replace", "skip", "replace", "skip"]
    x0, cw = 32, 84
    d.text(x0 - 4, 62, "Arrives", anchor="start", size=12)
    d.text(x0 - 4, 156, "Heap", anchor="start", size=12)
    for i, (v, hp, act) in enumerate(zip(stream, heaps, actions)):
        x = x0 + i * cw
        skip = act == "skip"
        d.box(x + 8, 74, 64, 34, f"`{v}`", tone="red" if skip else "blue", size=14)
        d.text(x + 40, 128, act, size=12)
        for j in range(3):
            if j < len(hp):
                d.box(x + 8, 168 + j * 34, 64, 34, f"`{hp[j]}`", r=0, tone="yellow" if j == 0 else "purple", size=13)
            else:
                d.box(x + 8, 168 + j * 34, 64, 34, None, r=0, dashed=True)
    d.text(360, 296, "Yellow root = smallest of the top `3`. Each new value is compared with it", size=13)
    d.text(360, 324, "Each item costs `O(log k)`, so `n` items cost `O(n log k)`", size=13)
    return d


@diagram(T, "## 11. Kth Largest Element")
def podium():
    d = D("podium", 720, 330, "A min-heap of size 3 holding the three largest scores so far, 60, 70 and 90. Its root, 60, is the 3rd largest. The new score 80 is greater than the root, so heapreplace removes 60 and inserts 80, and 80 sinks below its smaller child 70. The heap becomes 70, 80, 90, and the new root 70 is the 3rd largest. A score below the root, such as 20, is discarded after one O(1) comparison.")
    d.title("Size-`k` min-heap: the root is the kth largest")
    d.text(150, 66, "`k = 3`, heap `[60, 70, 90]`", size=13)
    heap_tree(d, [60, 70, 90], 150, 112, 180, dy=76, r=24, tones={0: "yellow"}, size=15)
    d.text(150, 236, "`heap[0]` = 3rd largest: `60`", size=13)
    d.box(290, 92, 140, 40, "new score `80`", tone="blue", size=13)
    d.text(360, 152, "`80 > heap[0]`", size=13)
    d.arrow((290, 180), (430, 180))
    d.text(360, 200, "`heapreplace`", size=13)
    d.text(360, 222, "`O(log k)`", size=12)
    d.text(570, 66, "heap `[70, 80, 90]`", size=13)
    heap_tree(d, [70, 80, 90], 570, 112, 180, dy=76, r=24, tones={0: "yellow", 1: "orange"}, size=15)
    d.text(570, 236, "`heap[0]` = 3rd largest: `70`", size=13)
    d.box(130, 270, 460, 40, "A score `<= heap[0]`, such as `20`, is discarded: `O(1)`", tone="gray", size=13)
    return d


@diagram(T, "## 12. Merge K Sorted Lists")
def merge_k():
    d = D("merge-k", 720, 350, "Merging three sorted lists, 1 4 9, 2 3 10 and 5 6, partway through. 1 and 2 are already in the output. The heap holds one front item from each list as a tuple of value, list number and position: 3 from list 1, 4 from list 0 and 5 from list 2. The root 3 is the next value to output.")
    d.title("The heap holds one front item per list")
    lists = [[1, 4, 9], [2, 3, 10], [5, 6]]
    front = [1, 1, 0]
    x0, cw = 120, 48
    for r, lst in enumerate(lists):
        y = 74 + r * 58
        d.text(100, y + 20, f"list {r}", anchor="end", size=13)
        for j, v in enumerate(lst):
            tone = "gray" if j < front[r] else ("yellow" if j == front[r] else "blue")
            d.box(x0 + j * cw, y, cw, 40, f"`{v}`", r=0, tone=tone, size=14)
    entries = [("(3, 1, 1)", 1), ("(4, 0, 1)", 0), ("(5, 2, 0)", 2)]
    d.text(560, 62, "Min-heap of fronts", size=13)
    for k, (t, src) in enumerate(entries):
        y = 76 + k * 48
        d.box(480, y, 160, 38, f"`{t}`", tone="yellow" if k == 0 else "purple", size=14)
        sy = 74 + src * 58 + 20
        d.arrow((x0 + len(lists[src]) * cw + 6, sy), (474, y + 19), dashed=True)
    d.text(560, 232, "`(value, list, position)`", size=12)
    d.text(100, 290, "Output", anchor="end", size=13)
    for j, v in enumerate([1, 2]):
        d.box(x0 + j * cw, 270, cw, 40, f"`{v}`", r=0, tone="green", size=14)
    d.box(x0 + 2 * cw, 270, cw, 40, "`3`", r=0, dashed=True, tone="yellow", size=14)
    d.arrow((560, 250), (560, 290), (x0 + 3 * cw + 6, 290))
    d.text(450, 330, "Pop `3`, then push the next item of list `1`: `10`", size=13)
    return d


@diagram(T, "## 13. Running Median with Two Heaps")
def two_heaps():
    d = D("two-heaps", 720, 320, "The numbers 5, 15, 1, 3 and 8 split into two heaps. The lower half 5, 3, 1 is a max-heap with 5 on top. The upper half 8, 15 is a min-heap with 8 on top. The two tops are the values closest to the middle. The lower half has one extra item, so the median is its top, 5.")
    d.title("Two heaps split at the median")
    d.text(190, 66, "Lower half: max-heap", size=14)
    heap_tree(d, [5, 3, 1], 190, 110, 180, dy=70, r=22, tones={0: "yellow"}, size=15)
    d.text(530, 66, "Upper half: min-heap", size=14)
    heap_tree(d, [8, 15], 530, 110, 180, dy=70, r=22, tones={0: "yellow"}, size=15)
    d.line((360, 54), (360, 210), dashed=True)
    d.arrow((222, 110), (340, 110))
    d.arrow((498, 110), (380, 110))
    d.text(190, 236, "`low`: largest on top", size=13)
    d.text(530, 236, "`high`: smallest on top", size=13)
    d.box(190, 258, 340, 40, "`low` has one extra: median = `5`", tone="green", size=14)
    return d


@diagram(T, "### Keeping the halves balanced")
def median_steps():
    d = D("median-steps", 720, 350, "Adding 5, 15, 1, 3 and 8 one at a time. After 5: low holds 5, median 5. After 15: low 5, high 15, median 10. After 1: low 1 and 5, high 15, median 5. After 3: low 1 and 3, high 5 and 15, median 4. After 8: low 1, 3 and 5, high 8 and 15, median 5. The tops of both halves are always the values next to the middle.")
    d.title("Add one number, rebalance, read the tops")
    steps = [(5, [5], [], "5"), (15, [5], [15], "10.0"), (1, [1, 5], [15], "5"),
             (3, [1, 3], [5, 15], "4.0"), (8, [1, 3, 5], [8, 15], "5")]
    mid, cw = 380, 44
    d.text(mid - 70, 64, "`low`", size=14)
    d.text(mid + 70, 64, "`high`", size=14)
    d.text(70, 64, "Add", size=13)
    d.text(640, 64, "Median", size=13)
    for r, (x, low, high, med) in enumerate(steps):
        y = 80 + r * 48
        d.box(46, y, 48, 36, f"`{x}`", tone="blue", size=14)
        for j, v in enumerate(low):
            d.box(mid - 4 - (len(low) - j) * cw, y, cw, 36, f"`{v}`", r=0, tone="yellow" if j == len(low) - 1 else "purple", size=14)
        for j, v in enumerate(high):
            d.box(mid + 4 + j * cw, y, cw, 36, f"`{v}`", r=0, tone="yellow" if j == 0 else "purple", size=14)
        d.box(600, y, 80, 36, f"`{med}`", tone="green", size=14)
    d.line((mid, 74), (mid, 324), dashed=True)
    d.text(380, 336, "Tops in yellow. `low` always has the same size as `high`, or one more", size=12)
    return d


@diagram(T, "## 14. Meeting Rooms: A Heap of End Times")
def meeting_rooms():
    d = D("meeting-rooms", 720, 340, "Five meetings on a timeline from 9 to 13 placed in rooms. Room 1 holds 9 to 10, then 10 to 11, then 11 to 13. Room 2 holds 9 to 11. Room 3 holds 10 to 12. At 10:15 all three rooms are busy, and the heap of end times is 11, 11, 12, so three rooms are needed.")
    d.title("A new room only when all are busy")
    tx = lambda t: 160 + (t - 9) * 120
    rooms = [[(9, 10), (10, 11), (11, 13)], [(9, 11)], [(10, 12)]]
    for r, meets in enumerate(rooms):
        y = 70 + r * 52
        d.text(60, y + 18, f"Room {r + 1}", anchor="start", size=13)
        for s, e in meets:
            d.box(tx(s) + 2, y, tx(e) - tx(s) - 4, 36, f"`{s}-{e}`", tone="blue", size=13)
    d.line((tx(9), 234), (tx(13), 234))
    for t in range(9, 14):
        d.line((tx(t), 228), (tx(t), 240))
        d.text(tx(t), 254, f"`{t}:00`", size=12)
    d.line((tx(10.25), 62), (tx(10.25), 228), dashed=True)
    d.text(tx(10.25), 284, "At 10:15 all 3 rooms are busy", size=13)
    d.box(170, 300, 380, 30, "End-time heap at 10:15: `[11, 11, 12]`", tone="yellow", size=13)
    return d


@diagram(T, "## 15. Heap Sort")
def heap_sort():
    d = D("heap-sort", 720, 360, "Heap sort on 4, 10, 3, 5, 1. First the list becomes the max-heap 10, 5, 3, 4, 1. Then the root swaps with the last item of the heap part and the heap shrinks by one, four times. The sorted part grows from the right: 10, then 5 10, then 4 5 10, then 3 4 5 10, and finally the list is 1, 3, 4, 5, 10.")
    d.title("Heap sort: move the maximum to the end")
    rows = [("max-heap", [10, 5, 3, 4, 1], 5), ("swap, sift", [5, 4, 3, 1, 10], 4),
            ("swap, sift", [4, 1, 3, 5, 10], 3), ("swap, sift", [3, 1, 4, 5, 10], 2),
            ("done", [1, 3, 4, 5, 10], 0)]
    x0, cw = 220, 56
    for r, (label, vals, heap_n) in enumerate(rows):
        y = 82 + r * 50
        d.text(200, y + 18, label, anchor="end", size=13)
        tones = {i: ("yellow" if i == 0 and heap_n > 1 else "purple") if i < heap_n else "green" for i in range(5)}
        cells(d, x0, y, vals, cw=cw, tones=tones)
        if 0 < heap_n < 5:
            d.line((x0 + heap_n * cw, y - 6), (x0 + heap_n * cw, y + 42))
    d.arrow((x0 + cw / 2, 78), (x0 + cw / 2, 64), (x0 + 4.5 * cw, 64), (x0 + 4.5 * cw, 78), both=True)
    d.text(x0 + 2.5 * cw, 52, "swap root and last", size=12)
    d.box(540, 96, 26, 22, None, r=2, tone="purple")
    d.text(574, 107, "heap part", anchor="start", size=13)
    d.box(540, 132, 26, 22, None, r=2, tone="green")
    d.text(574, 143, "sorted part", anchor="start", size=13)
    d.text(360, 340, "`O(n log n)` time, `O(1)` extra space", size=14)
    return d
