"""DSA Topic 6 diagrams: linked lists."""
import math

from site_builder.diagrams import D, diagram

T = "topic-06-*"
INK = "var(--dg-ink,#1b1b1a)"


# ---------------------------------------------------------------- helpers
def node(d, x, y, label, tone="purple", vw=64, nw=22, h=36, size=14, dashed=False):
    """A node drawn as [value | next]; returns the centre of the next-cell dot."""
    d.box(x, y, vw, h, label, r=0, tone=tone, size=size, dashed=dashed)
    d.box(x + vw, y, nw, h, None, r=0, tone=tone, dashed=dashed)
    d.disc(x + vw + nw / 2, y + h / 2, 3, INK)
    return x + vw + nw / 2, y + h / 2


def chain(d, x, y, labels, vw=64, nw=22, gap=34, h=36, tones=None, size=14,
          end="none", skip=(), dashed=()):
    """Draw nodes left to right with arrows. end: 'none' (text), 'box', or None."""
    tones = tones or {}
    step = vw + nw + gap
    xs = []
    for i, lab in enumerate(labels):
        nx = x + i * step
        xs.append(nx)
        dx, dy = node(d, nx, y, lab, tones.get(i, "purple"), vw, nw, h, size, dashed=i in dashed)
        last = i == len(labels) - 1
        if not last and i not in skip:
            d.arrow((dx + 4, dy), (nx + step - 3, dy))
        if last and end:
            ex = nx + step
            d.arrow((dx + 4, dy), (ex - 3, dy))
            if end == "box":
                d.box(ex, y + h / 2 - 16, 48, 32, "`None`", r=2, tone="gray", size=13)
            else:
                d.text(ex + 2, dy, "`None`", anchor="start", size=13)
    return xs


def tag(d, cx, y, label, tone="yellow", size=12, h=20):
    """A small pointer label at y (its top), with an arrow pointing up to y - 12."""
    w = sum(len(s) for s in label.split("`")) * 0.6 * (size - 1.5) + 16
    d.arrow((cx, y), (cx, y - 11))
    d.box(cx - w / 2, y, w, h, label, r=3, tone=tone, size=size)


def link(d, p, q, r=18):
    """Arrow from circle centre p to circle centre q, stopping at both edges."""
    (x1, y1), (x2, y2) = p, q
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    d.arrow((round(x1 + ux * (r + 2), 1), round(y1 + uy * (r + 2), 1)),
            (round(x2 - ux * (r + 3), 1), round(y2 - uy * (r + 3), 1)))


def hop(d, x1, x2, y, label):
    """A tent-shaped arrow above a chain, from x1 to x2, peaking 14px above y."""
    d.arrow((x1, y), ((x1 + x2) / 2, y - 14), (x2, y))
    d.text((x1 + x2) / 2, y - 24, label, size=12)


# ---------------------------------------------------------------- diagrams
@diagram(T, "## 1. What a Linked List Is")
def treasure_hunt():
    d = D("ll-treasure-hunt", 720, 390, "Memory layout compared. Top: a Python list stores references to Intro, Sunrise, Monsoon and Outro in one contiguous block, so item i is at the start address plus i times 8 bytes and indexing is O(1). Bottom: a linked list stores the same values in four nodes at scattered addresses, 0x7a0, 0x210, 0x5c8 and 0x340. Each node holds a value and a next field with the address of the following node; head refers to the first node and the last next is None.")
    d.title("Contiguous block or linked nodes")
    d.text(30, 64, "Python list: item references in one contiguous block", anchor="start", size=14)
    for i, s in enumerate(["Intro", "Sunrise", "Monsoon", "Outro"]):
        d.text(30 + i * 88 + 44, 88, f"`{i}`", size=12)
        d.box(30 + i * 88, 100, 88, 38, s, r=0, tone="blue", size=12)
    d.text(400, 119, "item `i` is at `start + 8 * i`\nso `my_list[i]` is `O(1)`", anchor="start", size=13)
    d.text(30, 176, "Linked list: nodes anywhere in memory, joined by `next`", anchor="start", size=14)

    def mem_node(x, y, addr, label, nxt, tone="purple"):
        d.text(x, y - 12, f"`{addr}`", anchor="start", size=12)
        d.box(x, y, 86, 38, label, r=0, tone=tone, size=12)
        d.box(x + 86, y, 72, 38, f"`{nxt}`", r=0, tone=tone, size=12)
        return x + 158, y + 19

    e1 = mem_node(30, 222, "0x7a0", "Intro", "0x210")
    e2 = mem_node(440, 212, "0x210", "Sunrise", "0x5c8")
    e3 = mem_node(190, 306, "0x5c8", "Monsoon", "0x340")
    e4 = mem_node(470, 312, "0x340", "Outro", "None")
    d.arrow((e1[0] + 2, e1[1]), (436, 229))
    d.arrow((e2[0] - 36, e2[1] + 20), (e2[0] - 36, 270), (300, 270), (300, 288))
    d.arrow((e3[0] + 2, e3[1]), (466, 331))
    tag(d, 73, 272, "`head`")
    d.text(360, 374, "The order comes from the `next` references, not from memory position", size=13)
    return d


@diagram(T, "## 2. The Node Class")
def node_chain():
    d = D("ll-node-chain", 720, 310, "One node drawn large: a value field holding the string Sunrise and a next field whose arrow refers to the next node. Below, three nodes Sunrise, Monsoon and Outro linked in a chain, with head referring to the first node and the last next referring to None.")
    d.title("A node: a value and a reference")
    d.text(290, 64, "`value`", size=14)
    d.text(412, 64, "`next`", size=14)
    d.box(200, 80, 180, 56, "`\"Sunrise\"`", r=0, tone="purple", size=16)
    d.box(380, 80, 64, 56, None, r=0, tone="purple")
    d.disc(412, 108, 4, INK)
    d.arrow((418, 108), (500, 108))
    d.text(508, 108, "the next node", anchor="start", size=13)
    d.text(322, 156, "`Node(\"Sunrise\", second)`", size=13)
    xs = chain(d, 80, 196, ["`\"Sunrise\"`", "`\"Monsoon\"`", "`\"Outro\"`"], vw=112, nw=22, gap=40, h=38, size=13)
    tag(d, xs[0] + 56, 248, "`head`")
    d.text(520, 260, "The last `next` is `None`:\nthe end of the list", size=13)
    return d


@diagram(T, "## 3. Walking Through a List")
def traverse():
    d = D("ll-traverse", 720, 330, "Traversal frame by frame. The reference cur starts on Intro and the count is 1, then moves to Sunrise with count 2, Monsoon with count 3 and Outro with count 4. In the last frame cur is None, so the loop stops and the length is 4.")
    d.title("`cur` walks one hop at a time")
    songs = ["Intro", "Sunrise", "Monsoon", "Outro"]
    for k in range(5):
        y = 62 + k * 48
        tones = {k: "yellow"} if k < 4 else {}
        chain(d, 130, y, songs, vw=74, nw=20, gap=28, h=34, tones=tones, size=13, end=None)
        last_dot = 130 + 3 * 122 + 74 + 10
        d.arrow((last_dot + 4, y + 17), (617, y + 17))
        d.box(620, y + 1, 52, 32, "`None`", r=2, tone="yellow" if k == 4 else "gray", size=13)
        label = f"`count = {k + 1}`" if k < 4 else "`cur is None`"
        d.text(118, y + 17, label, anchor="end", size=13)
    d.text(360, 312, "Each step: use `cur.value`, then `cur = cur.next`", size=13)
    return d


@diagram(T, "## 4. Why Linked Lists Exist")
def insert_shift():
    d = D("ll-insert-shift", 720, 340, "Inserting Intro at the front. In a Python list, Sunrise, Monsoon and Outro each shift one position right before Intro fits at index 0: O(n) moves. In a linked list, a new Intro node refers to the old head Sunrise and becomes the new head: one new reference, O(1).")
    d.title("Insert at the front: shift or relink")
    d.text(30, 64, "Python list: every item shifts right", anchor="start", size=14)
    for i, s in enumerate(["Sunrise", "Monsoon", "Outro"]):
        d.box(30 + i * 76, 80, 76, 38, s, r=0, tone="blue", size=12)
    d.box(258, 80, 76, 38, None, r=0, dashed=True)
    d.arrow((342, 99), (372, 99))
    for i, s in enumerate(["Intro", "Sunrise", "Monsoon", "Outro"]):
        d.box(380 + i * 76, 80, 76, 38, s, r=0, tone="yellow" if i == 0 else "orange", size=12)
    d.text(512, 140, "`3` items moved: `O(n)`", size=13)
    d.text(30, 180, "Linked list: one new node, one new reference", anchor="start", size=14)
    nx, ny = node(d, 30, 198, "Intro", "yellow", vw=76, nw=20, h=38, size=12)
    xs = chain(d, 170, 198, ["Sunrise", "Monsoon", "Outro"], vw=76, nw=20, gap=28, h=38, size=12)
    d.arrow((nx + 4, ny), (167, ny))
    tag(d, 65, 250, "`head`")
    tag(d, xs[0] + 35, 250, "`old head`", tone="gray")
    d.text(642, 217, "`1` new\nreference:\n`O(1)`", size=13)
    d.text(360, 310, "The longer the list, the bigger the gap between the two", size=13)
    return d


@diagram(T, "### The Cost: No Jumping to an Index")
def no_index():
    d = D("ll-no-index", 720, 300, "Reading item 3. A Python list computes the address of index 3, Outro, in one step. A linked list starts at the head and follows three references, Intro to Sunrise to Monsoon to Outro, so reading item i costs O(i), O(n) in the worst case.")
    d.title("Reaching item `3`")
    d.text(30, 62, "Python list: jump straight to slot `3`", anchor="start", size=14)
    songs = ["Intro", "Sunrise", "Monsoon", "Outro", "Encore"]
    for i, s in enumerate(songs):
        d.text(30 + i * 80 + 40, 88, f"`{i}`", size=12)
        d.box(30 + i * 80, 100, 80, 38, s, r=0, tone="yellow" if i == 3 else "blue", size=12)
    d.text(440, 119, "`1` step: `O(1)`", anchor="start", size=13)
    d.text(30, 160, "Linked list: follow `3` references from the head", anchor="start", size=14)
    xs = chain(d, 30, 204, songs, vw=78, nw=20, gap=26, h=36, tones={3: "yellow"}, size=12)
    for i in range(3):
        hop(d, xs[i] + 47, xs[i + 1] + 31, 200, f"`{i + 1}`")
    d.text(360, 272, "Reading item `i` costs `O(i)`: `O(n)` in the worst case", size=13)
    return d


@diagram(T, "## 5. Inserting a Node")
def insert_ends():
    d = D("ll-insert-ends", 720, 310, "Two inserts. At the head, a new node 0 refers to the old first node 1 and becomes the head, in O(1). At the tail, cur walks from 1 to 2 to 3, the last node, and then 3 refers to the new node 4, in O(n). Keeping a tail reference makes the tail insert O(1) too.")
    d.title("Insert at the head and at the tail")
    d.text(30, 62, "At the head: `O(1)`", anchor="start", size=14)
    nx, ny = node(d, 30, 82, "`0`", "yellow", vw=50, nw=20, h=36)
    chain(d, 150, 82, ["`1`", "`2`", "`3`"], vw=50, nw=20, gap=30, h=36)
    d.arrow((nx + 4, ny), (147, ny))
    tag(d, 55, 132, "`head`")
    d.text(500, 100, "The new node refers\nto the old head", anchor="start", size=13)
    d.text(30, 176, "At the tail: walk to the last node, `O(n)`", anchor="start", size=14)
    xs = chain(d, 30, 208, ["`1`", "`2`", "`3`", "`4`"], vw=50, nw=20, gap=30, h=36, tones={3: "yellow"})
    for i in range(2):
        hop(d, xs[i] + 25, xs[i + 1] + 25, 204, "")
    tag(d, xs[2] + 25, 258, "`cur`")
    d.text(500, 226, "Keep a `tail` reference\nto make this `O(1)` too", anchor="start", size=13)
    return d


@diagram(T, "### Inserting in the Middle")
def insert_middle():
    d = D("ll-insert-middle", 720, 380, "Inserting X after A, in three frames. Before: cur is on A and the new node X is not yet linked. Step 1, new.next = cur.next: X refers to B, and A still refers to B, so nothing is lost. Step 2, cur.next = new: A refers to X, giving A, X, B, C, None.")
    d.title("Insert after `cur`: link the new node first")
    labels = ["`A`", "`B`", "`C`"]
    kw = dict(vw=50, nw=20, gap=50, h=34)
    d.text(30, 60, "Before: `cur` is on `A`", anchor="start", size=14)
    chain(d, 40, 76, labels, tones={0: "yellow"}, **kw)
    node(d, 100, 124, "`X`", "orange", vw=50, nw=20, h=34)
    d.text(470, 110, "Make the new node.\nNothing changes yet.", anchor="start", size=13)
    d.text(30, 184, "Step 1: `new.next = cur.next`", anchor="start", size=14)
    chain(d, 40, 200, labels, tones={0: "yellow"}, **kw)
    xd, yd = node(d, 100, 248, "`X`", "orange", vw=50, nw=20, h=34)
    d.arrow((xd + 3, yd - 4), (180, 237))
    d.text(470, 234, "`X` points at `B`.\nThe chain is still whole.", anchor="start", size=13)
    d.text(30, 308, "Step 2: `cur.next = new`", anchor="start", size=14)
    chain(d, 40, 324, ["`A`", "`X`", "`B`", "`C`"], tones={0: "yellow", 1: "orange"}, **kw)
    d.text(640, 341, "Done: `O(1)`", size=13)
    return d


@diagram(T, "## 6. Deleting a Node")
def delete_node():
    d = D("ll-delete", 720, 320, "Deleting Monsoon. First cur stops on Sunrise, the node before the target. Then cur.next = cur.next.next makes Sunrise refer directly to Outro, skipping Monsoon. No reference to Monsoon remains, so Python frees it.")
    d.title("Delete: skip over the node")
    songs = ["Intro", "Sunrise", "Monsoon", "Outro"]
    kw = dict(vw=74, nw=20, gap=30, h=36, size=13)
    d.text(30, 62, "Stand on the node before the target", anchor="start", size=14)
    xs = chain(d, 40, 78, songs, tones={1: "yellow", 2: "red"}, **kw)
    tag(d, xs[1] + 37, 128, "`cur`")
    d.text(30, 180, "`cur.next = cur.next.next`", anchor="start", size=14)
    xs = chain(d, 40, 226, songs, tones={1: "yellow", 2: "red"}, skip={1}, dashed={2}, **kw)
    sx = xs[1] + 84
    d.arrow((sx, 240), (sx, 206), (xs[3] + 30, 206), (xs[3] + 30, 222))
    d.text((sx + xs[3] + 30) / 2, 194, "skip", size=12)
    d.text(360, 296, "No reference to `Monsoon` remains, so Python frees it", size=13)
    return d


@diagram(T, "## 7. The Dummy Head Trick")
def dummy_head():
    d = D("ll-dummy", 720, 320, "A dummy node sits in front of the list 7, 7, 3, 7, 5. Because even the first 7 has a node before it, one rule deletes every 7 with no special case for the head. Afterwards the dummy refers to 3, then 5, and the function returns dummy.next.")
    d.title("A dummy node in front of the head")
    kw = dict(vw=48, nw=20, gap=30, h=36, size=13)
    d.text(30, 62, "Before: delete every `7`", anchor="start", size=14)
    vals = ["`dummy`", "`7`", "`7`", "`3`", "`7`", "`5`"]
    chain(d, 30, 78, vals, tones={0: "gray", 1: "red", 2: "red", 4: "red"}, **kw)
    tag(d, 152, 128, "`head`")
    d.text(30, 184, "After: return `dummy.next`", anchor="start", size=14)
    chain(d, 30, 202, ["`dummy`", "`3`", "`5`"], tones={0: "gray", 1: "green", 2: "green"}, **kw)
    tag(d, 152, 252, "`dummy.next`", tone="green")
    d.text(430, 220, "The first real node\nhas a node before it,\nlike every other node", anchor="start", size=13)
    d.text(360, 300, "No special case for the head", size=13)
    return d


@diagram(T, "## 8. Reversing a Linked List")
def reverse_frames():
    d = D("ll-reverse", 720, 400, "Reversing 1, 2, 3, 4 frame by frame. At the start prev is None and cur is on 1. After step 1, node 1 refers to None, prev is on 1 and cur on 2. After step 2, 2 refers to 1. After step 3, 3 refers to 2. After step 4, 4 refers to 3, prev is on 4, the new head, and cur is None.")
    d.title("Reverse: redirect one reference per step")
    xs = [230, 330, 430, 530]
    for k in range(5):
        cy = 78 + k * 68
        d.text(30, cy, "Start" if k == 0 else f"Step {k}", anchor="start", size=14)
        d.text(140, cy, "`None`", size=13)
        d.text(620, cy, "`None`", size=13)
        for i, x in enumerate(xs):
            tone = "green" if i < k else "yellow" if i == k else "purple"
            d.circle(x, cy, 17, f"`{i + 1}`", tone=tone, size=14)
        for i in range(1, k):
            d.arrow((xs[i] - 20, cy), (xs[i - 1] + 21, cy))
        if k >= 1:
            d.arrow((xs[0] - 20, cy), (160, cy))
        for i in range(k, 3):
            d.arrow((xs[i] + 20, cy), (xs[i + 1] - 21, cy))
        if k <= 3:
            d.arrow((xs[3] + 20, cy), (600, cy))
        px = 140 if k == 0 else xs[k - 1]
        cx = 620 if k == 4 else xs[k]
        tag(d, px, cy + 27, "`prev`", tone="blue", h=18)
        tag(d, cx, cy + 27, "`cur`", h=18)
    return d


@diagram(T, "### Reversing with Recursion")
def reverse_recursive():
    d = D("ll-reverse-rec", 720, 350, "Recursive reversal unwinding. reverse_rec(4) is the base case and returns node 4, the new head. Back in reverse_rec(3), node 4 is made to refer to 3. Back in reverse_rec(2), 3 refers to 2. Back in reverse_rec(1), 2 refers to 1 and 1 refers to None, so the list reads 4, 3, 2, 1.")
    d.title("Reverse the rest, then fix one reference")
    xs = [330, 420, 510, 600]
    notes = ["base case: return `4`", "`4` now points to `3`", "`3` now points to `2`", "`2` now points to `1`"]
    for k in range(4):
        top = 64 + k * 66
        cy = top + 22
        d.box(30, top, 210, 44, f"`reverse_rec({4 - k})`\n{notes[k]}", tone="purple", size=13)
        cur = 3 - k
        for i, x in enumerate(xs):
            tone = "green" if i == 3 else "yellow" if i == cur else "gray"
            d.circle(x, cy, 18, f"`{i + 1}`", tone=tone, size=14)
        for i in range(3):
            if i < cur:
                d.arrow((xs[i] + 20, cy), (xs[i + 1] - 21, cy))
            else:
                d.arrow((xs[i + 1] - 20, cy), (xs[i] + 21, cy))
        if k == 3:
            d.arrow((xs[0] - 20, cy), (290, cy))
            d.text(268, cy, "`None`", size=13)
    d.text(360, 332, "Calls go down to `4`, then each return redirects one reference", size=13)
    return d


@diagram(T, "## 9. Fast and Slow Pointers: Finding the Middle")
def middle_pointers():
    d = D("ll-middle", 720, 370, "Finding the middle of 1, 2, 3, 4, 5. At the start slow and fast are both on 1. After step 1 slow is on 2 and fast on 3. After step 2 slow is on 3 and fast on 5, whose next is None, so the loop stops and slow is on the middle node 3.")
    d.title("Slow takes 1 step, fast takes 2")
    xs = [160 + i * 100 for i in range(5)]
    for k, (s, f) in enumerate(((0, 0), (1, 2), (2, 4))):
        cy = 86 + k * 100
        d.text(30, cy, "Start" if k == 0 else f"Step {k}", anchor="start", size=14)
        for i, x in enumerate(xs):
            tone = ("green" if k == 2 else "yellow") if i == s else "orange" if i == f else "purple"
            d.circle(x, cy, 18, f"`{i + 1}`", tone=tone, size=14)
            if i < 4:
                d.arrow((x + 20, cy), (xs[i + 1] - 21, cy))
        d.arrow((xs[4] + 20, cy), (628, cy))
        d.text(652, cy, "`None`", size=13)
        tag(d, xs[s], cy + 33, "`slow`", tone="green" if k == 2 else "yellow")
        tag(d, xs[f], cy + (57 if s == f else 33), "`fast`", tone="orange")
    d.text(360, 352, "When fast reaches the end, slow is in the middle", size=13)
    return d


def rho(d, tones=None, labels=True):
    """Nodes 1..6 where 6 points back to 3. Returns the positions."""
    tones = tones or {}
    pos = {1: (60, 180), 2: (150, 180), 3: (250, 180), 4: (340, 100), 5: (430, 180), 6: (340, 260)}
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)):
        link(d, pos[a], pos[b], r=22)
    for n, (x, y) in pos.items():
        d.circle(x, y, 22, f"`{n}`", tone=tones.get(n, "purple"), size=14)
    return pos


@diagram(T, "## 10. Detecting a Cycle")
def cycle_detect():
    d = D("ll-cycle", 720, 340, "A list 1, 2, 3, 4, 5, 6 where node 6 refers back to node 3, forming a cycle. A table follows slow and fast: at step 0 both are on 1, then slow 2 and fast 3, slow 3 and fast 5, slow 4 and fast 3, and at step 4 both are on node 5, where they meet.")
    d.title("A cycle: fast catches up with slow")
    rho(d, tones={5: "yellow"})
    d.text(60, 140, "`head`", size=13)
    rows = [["step", "`slow`", "`fast`"], ["`0`", "`1`", "`1`"], ["`1`", "`2`", "`3`"], ["`2`", "`3`", "`5`"],
            ["`3`", "`4`", "`3`"], ["`4`", "`5`", "`5`"]]
    tones = {(0, c): "gray" for c in range(3)}
    tones.update({(5, c): "yellow" for c in range(3)})
    d.grid(480, 64, rows, 70, 32, size=13, tones=tones)
    d.text(585, 278, "they meet on node `5`", size=13)
    d.text(360, 318, "Inside the loop the gap shrinks by one node each step", size=13)
    return d


@diagram(T, "### Finding Where the Cycle Starts")
def cycle_start():
    d = D("ll-cycle-start", 720, 340, "Finding the cycle start. The distance from the head to the cycle start, node 3, is a equals 2. Slow and fast met at node 5, which is b equals 2 steps into the cycle, and 2 more steps around the cycle lead back to node 3. Phase 2: p1 starts at the head and p2 at node 5, both move one step: 2 and 6, then 3 and 3. They meet at node 3, the cycle start.")
    d.title("Then both walk 1 step to the cycle start")
    rho(d, tones={3: "green", 5: "yellow"})
    d.text(155, 140, "`a = 2`", size=13)
    d.text(412, 118, "`b = 2`", anchor="start", size=13)
    d.text(300, 292, "from `5`, `2` steps reach `3`", anchor="end", size=13)
    d.text(585, 76, "`p1` from the head,\n`p2` from node `5`", size=13)
    rows = [["step", "`p1`", "`p2`"], ["`0`", "`1`", "`5`"], ["`1`", "`2`", "`6`"], ["`2`", "`3`", "`3`"]]
    tones = {(0, c): "gray" for c in range(3)}
    tones.update({(3, c): "green" for c in range(3)})
    d.grid(480, 110, rows, 70, 34, size=13, tones=tones)
    d.text(360, 318, "Both walk `a` steps and meet at the cycle start: node `3`", size=13)
    return d


@diagram(T, "## 11. Merging Two Sorted Lists")
def merge_lists():
    d = D("ll-merge", 720, 350, "Merging a = 1, 4, 6 with b = 2, 3, 7, 9. A table shows each comparison of the two front values: take 1 from a, then 2 and 3 from b, then 4 and 6 from a; a is then empty, so 7 and 9 from b are attached in one step. The result after the dummy node is 1, 2, 3, 4, 6, 7, 9, with each node labelled by the list it came from.")
    d.title("Merge: always take the smaller front")
    d.text(40, 90, "`a`", size=15)
    d.text(40, 150, "`b`", size=15)
    for row, (vals, cy, tone) in enumerate((([1, 4, 6], 90, "blue"), ([2, 3, 7, 9], 150, "purple"))):
        for i, v in enumerate(vals):
            x = 90 + i * 64
            d.circle(x, cy, 17, f"`{v}`", tone=tone, size=14)
            if i < len(vals) - 1:
                d.arrow((x + 19, cy), (x + 44, cy))
    rows = [["`a` front", "`b` front", "take"], ["`1`", "`2`", "`1`"], ["`4`", "`2`", "`2`"], ["`4`", "`3`", "`3`"],
            ["`4`", "`7`", "`4`"], ["`6`", "`7`", "`6`"], ["empty", "`7`", "`7 9`"]]
    tones = {(0, c): "gray" for c in range(3)}
    tones.update({(r, 2): "green" for r in range(1, 7)})
    d.grid(380, 54, rows, 100, 26, size=13, tones=tones)
    d.text(30, 246, "Result, built left to right", anchor="start", size=14)
    d.box(30, 272, 64, 36, "`dummy`", r=2, tone="gray", size=12)
    res = [(1, "a"), (2, "b"), (3, "b"), (4, "a"), (6, "a"), (7, "b"), (9, "b")]
    d.arrow((96, 290), (120, 290))
    for i, (v, src) in enumerate(res):
        x = 140 + i * 70
        d.circle(x, 290, 17, f"`{v}`", tone="blue" if src == "a" else "purple", size=14)
        d.text(x, 324, f"`{src}`", size=12)
        if i < 6:
            d.arrow((x + 19, 290), (x + 50, 290))
    d.arrow((579, 290), (604, 290))
    d.text(608, 290, "`None`", anchor="start", size=13)
    return d


@diagram(T, "## 12. Removing the N-th Node from the End")
def nth_from_end():
    d = D("ll-nth-end", 720, 380, "Removing the 2nd node from the end of 1, 2, 3, 4, 5 with a dummy node in front. First fast moves 2 nodes ahead while slow stays on the dummy. Then both move together until fast is on 5, the last node; slow is now on 3. Finally slow.next = slow.next.next makes 3 skip over 4.")
    d.title("Remove 2nd from the end: keep a gap of 2")
    xs = [100 + i * 90 for i in range(6)]
    labels = ["`D`", "`1`", "`2`", "`3`", "`4`", "`5`"]
    frames = [("1. `fast` moves `n = 2` ahead: a gap of `2`", 0, 2),
              ("2. Move both until `fast.next` is `None`", 3, 5),
              ("3. `slow.next = slow.next.next`", None, None)]
    for k, (title, s, f) in enumerate(frames):
        cy = 92 + k * 110
        d.text(30, cy - 34, title, anchor="start", size=14)
        for i, x in enumerate(xs):
            tone = "gray" if i == 0 else "red" if (k == 2 and i == 4) else "yellow" if i == s else "orange" if i == f else "purple"
            d.circle(x, cy, 18, labels[i], tone=tone, size=14)
            if i < 5 and not (k == 2 and i == 3):
                d.arrow((x + 20, cy), (xs[i + 1] - 21, cy))
        d.arrow((xs[5] + 20, cy), (618, cy))
        d.text(640, cy, "`None`", size=13)
        if s is not None:
            tag(d, xs[s], cy + 33, "`slow`")
            tag(d, xs[f], cy + 33, "`fast`", tone="orange")
    cy = 312
    d.arrow((xs[3], cy + 20), (xs[3], cy + 40), (xs[5], cy + 40), (xs[5], cy + 21))
    d.text((xs[3] + xs[5]) / 2, cy + 54, "skip `4`", size=12)
    return d


@diagram(T, "## 13. Doubly Linked Lists")
def doubly():
    d = D("ll-doubly", 720, 360, "A doubly linked list with sentinel nodes head and tail at the ends and Intro, Sunrise and Outro in between. Top arrows are next references pointing right; bottom arrows are prev references pointing left. Removing Sunrise changes two references, node.prev.next = node.next and node.next.prev = node.prev, so Intro and Outro now refer to each other.")
    d.title("Doubly linked: references both ways")

    def dnode(x, y, label, vw, tone, dashed=False, dots=(True, True)):
        d.box(x, y, 18, 44, None, r=0, tone=tone, dashed=dashed)
        d.box(x + 18, y, vw, 44, label, r=0, tone=tone, size=13, dashed=dashed)
        d.box(x + 18 + vw, y, 18, 44, None, r=0, tone=tone, dashed=dashed)
        if dots[0]:
            d.disc(x + 9, y + 30, 3, INK)
        if dots[1]:
            d.disc(x + 27 + vw, y + 14, 3, INK)
        return x + 36 + vw

    def row(y, items, gap):
        x = 37
        spans = []
        for i, (label, vw, tone) in enumerate(items):
            right = dnode(x, y, label, vw, tone, dots=(i > 0, i < len(items) - 1))
            spans.append((x, right))
            x = right + gap
        for (l1, r1), (l2, r2) in zip(spans, spans[1:]):
            d.arrow((r1 - 5, y + 14), (l2 - 3, y + 14))
            d.arrow((l2 + 5, y + 30), (r1 + 3, y + 30))
        return spans

    row(70, [("head", 48, "gray"), ("Intro", 66, "purple"), ("Sunrise", 66, "purple"),
             ("Outro", 66, "purple"), ("tail", 44, "gray")], 44)
    d.text(360, 140, "top arrows: `next`      bottom arrows: `prev`", size=13)
    d.text(30, 180, "Remove `Sunrise`: two references change, `O(1)`", anchor="start", size=14)
    spans = row(204, [("head", 48, "gray"), ("Intro", 66, "purple"), ("Outro", 66, "purple"), ("tail", 44, "gray")], 70)
    mid = (spans[1][1] + spans[2][0]) / 2
    dnode(mid - 51, 262, "Sunrise", 66, "red", dashed=True, dots=(False, False))
    d.text(360, 334, "`node.prev.next = node.next`    `node.next.prev = node.prev`", size=13)
    return d


@diagram(T, "## 14. An LRU Cache")
def lru_cache():
    d = D("ll-lru", 720, 380, "An LRU cache of size 3 as a doubly linked list, most recently used on the left and least recently used on the right. After putting home, cart and profile the order is profile, cart, home. get home moves home to the front: home, profile, cart. put search on the full cache adds search at the front and evicts cart, the least recently used. A dict called map finds any key's node in O(1).")
    d.title("LRU cache: most recent at the front")

    def row(y, keys, tones, dashed=()):
        for i, k in enumerate(keys):
            x = 150 + i * 130
            d.box(x, y, 100, 38, f"`{k}`", r=3, tone=tones.get(i, "purple"), size=13, dashed=i in dashed)
            if i < len(keys) - 1:
                d.arrow((x + 104, y + 19), (x + 126, y + 19), both=True)
        d.text(140, y + 19, "most\nrecent", anchor="end", size=13)

    d.text(30, 62, "After `put` home, cart, profile", anchor="start", size=14)
    row(78, ["profile", "cart", "home"], {})
    d.text(520, 97, "least\nrecent", anchor="start", size=13)
    d.text(30, 160, "`get(\"home\")`: move it to the front", anchor="start", size=14)
    row(176, ["home", "profile", "cart"], {0: "yellow"})
    d.text(520, 195, "least\nrecent", anchor="start", size=13)
    d.text(30, 258, "`put(\"search\")`: full, so evict the least recent", anchor="start", size=14)
    row(274, ["search", "home", "profile", "cart"], {0: "green", 3: "red"}, dashed={3})
    d.text(590, 330, "evicted", size=13)
    d.box(590, 64, 116, 134, None, tone="gray")
    d.text(648, 84, "`map`", size=14)
    for i, k in enumerate(["home", "cart", "profile"]):
        d.text(648, 112 + i * 26, f"`{k} -> node`", size=12)
    d.text(360, 360, "dict: find a node in `O(1)`. List: move or evict a node in `O(1)`", size=13)
    return d


@diagram(T, "## 15. Big O of Linked List Operations")
def compare_table():
    d = D("ll-compare", 720, 370, "Python list against linked list. Reading item i is O(1) for a list and O(n) for a linked list. Inserting at the front is O(n) for a list and O(1) for a linked list. Inserting after a known node is O(n) against O(1). Adding at the end is O(1) for both when the linked list keeps a tail. Searching is O(n) for both. A linked list uses more memory per item.")
    d.title("Python list or linked list?")
    xs = [330, 510]
    for x, c in zip(xs, ["Python list", "Linked list"]):
        d.box(x, 56, 170, 36, c, tone="gray", size=14)
    rows = [("Read item `i`", ("O(1)", "green"), ("O(n)", "red")),
            ("Insert at the front", ("O(n)", "red"), ("O(1)", "green")),
            ("Insert after a known node", ("O(n)", "red"), ("O(1)", "green")),
            ("Add at the end", ("O(1)", "green"), ("O(1) with `tail`", "green")),
            ("Search for a value", ("O(n)", "yellow"), ("O(n)", "yellow")),
            ("Memory per item", ("small", "green"), ("bigger", "yellow"))]
    for r, (label, *cells) in enumerate(rows):
        y = 100 + r * 44
        d.text(30, y + 20, label, anchor="start", size=14)
        for x, (v, tone) in zip(xs, cells):
            text = v if "`" in v else (f"`{v}`" if v.startswith("O(") else v)
            if v.startswith("O(1) with"):
                text = "`O(1)` with `tail`"
            d.box(x, y, 170, 40, text, r=0, tone=tone, size=14)
    return d
