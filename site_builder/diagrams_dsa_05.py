"""DSA Topic 5 diagrams: stacks and queues."""
from collections import deque

from site_builder.diagrams import D, diagram

T = "topic-05-*"


def cells(d, x0, y, vals, cw, ch=36, tones=None, size=14, default="blue"):
    """A row of cells. Values are shown as code. tones: {index: tone}."""
    tones = tones or {}
    for i, v in enumerate(vals):
        d.box(x0 + i * cw, y, cw, ch, f"`{v}`", r=0, tone=tones.get(i, default), size=size)


def vstack(d, x, yb, w, items, cap, h=36, tones=None, size=14, code=True):
    """A stack drawn bottom-up inside an open container. items: bottom first. Returns the y of each slot."""
    tones = tones or {}
    top = yb - cap * h - 8
    d.line((x - 7, top), (x - 7, yb + 7), (x + w + 7, yb + 7), (x + w + 7, top))
    ys = []
    for k, v in enumerate(items):
        y = yb - (k + 1) * h
        ys.append(y)
        d.box(x, y, w, h, f"`{v}`" if code else v, r=0, tone=tones.get(k, "blue"), size=size)
    return ys


@diagram(T, "## 1. What Is a Stack?")
def plates_undo():
    d = D("plates-undo", 720, 340, "A stack drawn as a column with an open top. It holds type: Hello at the bottom, make bold in the middle and insert image at the top, marked top. Push, pop and peek all act on the top only. Beside it, the push order type: Hello, make bold, insert image comes out in reverse as the pop order insert image, make bold, type: Hello.")
    d.title("A stack: one open end, last in, first out")
    items = ["type: Hello", "make bold", "insert image"]
    ys = vstack(d, 90, 290, 190, items, 4, h=42, tones={2: "yellow"}, size=13, code=False)
    d.text(296, ys[2] + 21, "top", anchor="start", size=13)
    d.text(296, ys[0] + 21, "bottom", anchor="start", size=13)
    for x, label, up, dashed in ((125, "`push`", False, False), (185, "`pop`", True, False), (245, "`peek`", True, True)):
        d.arrow(*(((x, 120), (x, 82)) if up else ((x, 82), (x, 120))), dashed=dashed)
        d.text(x, 68, label, size=13)
    d.text(185, 318, "Every operation uses the top: `O(1)`", size=13)
    for k in range(3):
        d.text(386, 120 + k * 44, f"`{k + 1}`", size=13)
    for x, head, col, tone in ((400, "push order", items, "blue"), (572, "pop order", list(reversed(items)), "green")):
        d.text(x + 66, 84, head, size=13)
        for k, name in enumerate(col):
            d.box(x, 102 + k * 44, 132, 36, name, r=0, tone=tone, size=12)
    d.arrow((538, 164), (566, 164))
    d.text(552, 256, "pop order = push order reversed", size=13)
    d.text(552, 290, "LIFO: the newest item leaves first", size=13)
    return d


@diagram(T, "## 2. A Stack in Python: append and pop")
def push_pop_frames():
    d = D("push-pop-frames", 720, 340, "Six snapshots of a list used as a stack. Push red, push blue and push green each add on top. Peek reads green without removing it. Pop removes green, then the next pop removes blue, leaving only red. Only the top ever changes.")
    d.title("Only the top changes")
    steps = [("push red", ["red"], None, None), ("push blue", ["red", "blue"], None, None),
             ("push green", ["red", "blue", "green"], None, None), ("peek", ["red", "blue", "green"], None, "green"),
             ("pop", ["red", "blue"], "green", "green"), ("pop", ["red"], "blue", "blue")]
    pitch, w, yb, h = 114, 86, 250, 36
    for c, (label, items, popped, gives) in enumerate(steps):
        x = 36 + c * pitch
        d.text(x + w / 2, 72, label, size=13)
        tones = {len(items) - 1: "yellow"} if popped is None else {}
        vstack(d, x, yb, w, items, 3, h=h, tones=tones, size=13)
        if popped:
            d.box(x, yb - (len(items) + 1) * h, w, h, f"`{popped}`", r=0, tone="red", size=13)
        if gives:
            d.text(x + w / 2, 280, f"gives `{gives}`", size=12)
    d.text(360, 318, "Push, pop and peek are all `O(1)`", size=14)
    return d


@diagram(T, "## 3. What Is a Queue?")
def ticket_line():
    d = D("ticket-line", 720, 330, "A queue drawn as a row of three print jobs. report.pdf is at the front and photo.png and ticket.pdf follow it; invoice.pdf is being enqueued at the back. Dequeue removes report.pdf from the front. The arrival order report.pdf, photo.png, ticket.pdf equals the departure order.")
    d.title("A queue: in at the back, out at the front")
    jobs = ["report.pdf", "photo.png", "ticket.pdf"]
    x0, cw, y = 190, 120, 110
    cells(d, x0, y, jobs, cw, ch=44, tones={0: "yellow"}, size=13)
    d.text(x0 + cw / 2, y + 66, "`front`", size=12)
    d.text(x0 + 2.5 * cw, y + 66, "`back`", size=12)
    d.box(40, y + 2, 110, 40, "`report.pdf`", tone="green", size=12)
    d.arrow((186, y + 22), (154, y + 22))
    d.text(95, y - 22, "`dequeue()`", size=13)
    d.box(590, y + 2, 112, 40, "`invoice.pdf`", tone="orange", size=12)
    d.arrow((586, y + 22), (554, y + 22))
    d.text(646, y - 22, "`enqueue(x)`", size=13)
    d.text(360, 222, "arrival order:   `report.pdf`, `photo.png`, `ticket.pdf`", size=13)
    d.text(360, 252, "departure order: `report.pdf`, `photo.png`, `ticket.pdf`", size=13)
    d.text(360, 300, "FIFO: the item that has waited longest leaves first", size=14)
    return d


@diagram(T, "## 4. Why list.pop(0) Is Slow")
def pop0_shift():
    d = D("pop0-shift", 720, 340, "A list holds A to F. list.pop(0) removes A, and then B, C, D, E and F must each move one slot to the left: 5 moves, O(n). A deque's popleft() removes A and only moves its front marker to B: no items move, O(1).")
    d.title("`pop(0)` shifts everything left")
    x0, cw = 170, 60
    vals = list("ABCDEF")
    cells(d, x0, 70, vals, cw, tones={0: "red"})
    d.text(30, 88, "Before", anchor="start", size=14)
    cells(d, x0, 156, vals[1:], cw, tones={i: "orange" for i in range(5)})
    d.box(x0 + 5 * cw, 156, cw, 36, None, r=0, dashed=True)
    for i in range(1, 6):
        d.arrow((x0 + i * cw + cw / 2, 110), (x0 + (i - 1) * cw + cw / 2 + 6, 150))
    d.text(30, 174, "After `pop(0)`", anchor="start", size=14)
    d.text(x0 + 6 * cw + 22, 174, "`5` moves: `O(n)`", anchor="start", size=13)
    cells(d, x0, 248, vals, cw, tones={0: "red"}, default="green")
    d.text(30, 266, "`deque`", anchor="start", size=14)
    d.arrow((x0 + cw / 2, 304), (x0 + cw + cw / 2, 304))
    d.text(x0 + 2 * cw + 4, 304, "`front` moves on", anchor="start", size=12)
    d.text(x0 + 6 * cw + 22, 266, "`0` moves: `O(1)`", anchor="start", size=13)
    return d


@diagram(T, "### deque: fast at both ends")
def deque_ends():
    d = D("deque-ends", 720, 310, "A deque holding A, B, C, D. On the left end, appendleft adds and popleft removes; on the right end, append adds and pop removes; all four are O(1). Below, a deque with maxlen 3: adding City Lights on the right pushes the oldest song, Intro, off the left end.")
    d.title("A deque opens at both ends")
    cells(d, 230, 86, list("ABCD"), 65, ch=50, tones={0: "yellow", 3: "yellow"})
    d.arrow((150, 98), (224, 98))
    d.arrow((224, 126), (150, 126))
    d.text(140, 98, "`appendleft(x)`", anchor="end", size=13)
    d.text(140, 126, "`popleft()`", anchor="end", size=13)
    d.arrow((570, 98), (496, 98))
    d.arrow((496, 126), (570, 126))
    d.text(580, 98, "`append(x)`", anchor="start", size=13)
    d.text(580, 126, "`pop()`", anchor="start", size=13)
    d.text(360, 162, "All four are `O(1)`", size=13)
    d.text(360, 202, "`maxlen=3`: a new song on the right drops the oldest", size=13)
    d.box(70, 222, 110, 40, "Intro", tone="red", size=13)
    d.arrow((226, 242), (186, 242))
    songs = ["Sunrise", "Monsoon", "City Lights"]
    for k, s in enumerate(songs):
        d.box(230 + k * 120, 222, 120, 40, s, r=0, tone="green" if k == 2 else "blue", size=13)
    d.text(125, 280, "dropped", size=12)
    d.text(530, 280, "just added", size=12)
    return d


@diagram(T, "## 5. Building a Stack Class and a Queue Class")
def class_wrappers():
    d = D("class-wrappers", 720, 330, "Two classes. The Stack class keeps a list called _items: push calls append, pop calls pop and peek reads the last item. The Queue class keeps a deque: enqueue calls append, dequeue calls popleft and peek reads the first item. Both raise IndexError when empty.")
    d.title("A class gives the operations clear names")
    panels = [(30, "`class Stack`", [("`push(x)`", "`append(x)`"), ("`pop()`", "`pop()`"), ("`peek()`", "`[-1]`")], "`_items = []`"),
              (375, "`class Queue`", [("`enqueue(x)`", "`append(x)`"), ("`dequeue()`", "`popleft()`"), ("`peek()`", "`[0]`")], "`_items = deque()`")]
    for x, head, rows, store in panels:
        d.box(x, 60, 315, 232, None, tone="purple")
        d.text(x + 157, 84, head, size=15)
        for r, (method, call) in enumerate(rows):
            y = 108 + r * 46
            d.box(x + 18, y, 126, 36, method, tone="orange", size=13)
            d.arrow((x + 148, y + 18), (x + 176, y + 18))
            d.box(x + 180, y, 116, 36, call, tone="blue", size=13)
        d.box(x + 48, 246, 220, 32, store, tone="gray", size=13)
    d.text(360, 314, "Empty? Raise `IndexError` with a clear message", size=13)
    return d


@diagram(T, "## 6. Valid Brackets")
def bracket_frames():
    d = D("bracket-frames", 720, 370, "Checking {[()]} one character at a time. The three opening brackets are pushed. Then ) pops its match (, ] pops [, and } pops {. The stack is empty at the end, so the text is valid. In (] the ] meets ( on top: the wrong kind, so it is not valid.")
    d.title("Openers wait on the stack for their match")
    text = "{[()]}"
    states = [["{"], ["{", "["], ["{", "[", "("], ["{", "["], ["{"], []]
    popped = [None, None, None, "(", "[", "{"]
    pitch, w, yb, h = 104, 72, 262, 38
    for c, ch in enumerate(text):
        x = 50 + c * pitch
        d.box(x + 14, 62, 44, 40, f"`{ch}`", tone="yellow", size=15)
        items = states[c]
        tones = {len(items) - 1: "orange"} if popped[c] is None else {}
        vstack(d, x, yb, w, items, 3, h=h, tones=tones, size=15)
        if popped[c]:
            d.box(x, yb - (len(items) + 1) * h, w, h, f"`{popped[c]}`", r=0, tone="green", size=15)
            d.text(x + w / 2, 288, "match, pop", size=12)
        else:
            d.text(x + w / 2, 288, "push", size=12)
    d.box(50, 314, 300, 40, "Empty at the end: `True`", tone="green", size=14)
    d.box(380, 314, 300, 40, "`(]`: wrong kind: `False`", tone="red", size=14)
    return d


@diagram(T, "## 7. Evaluate Reverse Polish Notation")
def rpn_frames():
    d = D("rpn-frames", 720, 340, "Evaluating 3 4 + 2 * with a stack. 3 is pushed, then 4. The plus pops 4 and 3 and pushes 7. 2 is pushed. The times sign pops 2 and 7 and pushes 14, the answer.")
    d.title("Numbers wait, operators combine")
    toks = ["3", "4", "+", "2", "*"]
    states = [[3], [3, 4], [7], [7, 2], [14]]
    notes = ["push", "push", "`3 + 4 = 7`", "push", "`7 * 2 = 14`"]
    pitch, w, yb, h = 130, 90, 250, 40
    for c, tok in enumerate(toks):
        x = 50 + c * pitch
        op = tok in "+*"
        d.box(x + 23, 62, 44, 40, f"`{tok}`", tone="orange" if op else "yellow", size=15)
        items = states[c]
        tones = {len(items) - 1: "green" if c == 4 else ("orange" if op else "blue")}
        vstack(d, x, yb, w, items, 2, h=h, tones=tones, size=15)
        d.text(x + w / 2, 278, notes[c], size=12)
    d.text(360, 318, "The last number left is the answer: `14`", size=14)
    return d


@diagram(T, "## 8. Min Stack")
def min_stack():
    d = D("min-stack", 720, 340, "A min stack after pushing 5, 3, 7, 2 and 8. Each entry stores the value and the smallest value so far: 5 with 5, 3 with 3, 7 with 3, 2 with 2, 8 with 2. After two pops remove 8 and 2, the top entry is 7 with minimum 3, so get_min() returns 3 at once.")
    d.title("Store the minimum with every item")
    pairs = [(5, 5), (3, 3), (7, 3), (2, 2), (8, 2)]
    x, w, h, yb = 250, 110, 38, 292
    d.text(x + w / 2, 80, "value", size=13)
    d.text(x + w + w / 2, 80, "min so far", size=13)
    d.line((x - 7, 94), (x - 7, yb + 7), (x + 2 * w + 7, yb + 7), (x + 2 * w + 7, 94))
    for k, (v, m) in enumerate(pairs):
        y = yb - (k + 1) * h
        gone = k >= 3
        top = k == 2
        d.box(x, y, w, h, f"`{v}`", r=0, tone="red" if gone else ("yellow" if top else "blue"), size=14)
        d.box(x + w, y, w, h, f"`{m}`", r=0, tone="red" if gone else ("yellow" if top else "green"), size=14)
    d.text(x + 2 * w + 24, 140, "popped twice", anchor="start", size=13)
    d.text(x + 2 * w + 24, 197, "top now: min `3`", anchor="start", size=13)
    d.arrow((220, 290), (220, 110))
    d.text(206, 200, "push order", anchor="end", size=13)
    d.text(360, 322, "`get_min()` reads the top pair: `O(1)`", size=14)
    return d


@diagram(T, "## 9. Browser Back and Forward With Two Stacks")
def browser_stacks():
    d = D("browser-stacks", 720, 380, "Three moments of a browser's history. After visiting news, sport and scores, the back stack holds home, news and sport, and the current page is scores. After pressing Back twice, the current page is news, back holds home, and forward holds scores and sport. After Forward and then visiting weather, back holds home, news and sport, and the forward stack is cleared.")
    d.title("Back and forward are two stacks")
    cw, cx = 80, 300
    panels = [("Visit news, sport, scores", ["home", "news", "sport"], "scores", [], None),
              ("Back, back", ["home"], "news", ["scores", "sport"], None),
              ("Forward, then visit weather", ["home", "news", "sport"], "weather", [], "scores")]
    for r, (title, back, cur, fwd, cleared) in enumerate(panels):
        y = 84 + r * 104
        d.text(30, y - 18, title, anchor="start", size=14)
        for k, page in enumerate(back):
            d.box(cx - (len(back) - k) * cw - 10, y, cw, 40, f"`{page}`", r=0, tone="blue", size=13)
        d.box(cx, y - 4, 110, 48, f"`{cur}`", tone="yellow", size=14)
        for k, page in enumerate(reversed(fwd)):
            d.box(cx + 120 + k * cw, y, cw, 40, f"`{page}`", r=0, tone="purple", size=13)
        if cleared:
            d.box(cx + 120, y, cw, 40, f"`{cleared}`", r=0, tone="red", size=13)
            d.text(cx + 120 + cw + 14, y + 20, "cleared", anchor="start", size=12)
        d.text(cx - 10 - 1.5 * cw, y + 58, "`back_stack`, top at right", size=12)
        d.text(cx + 120 + cw, y + 58, "`forward_stack`, top at left", size=12)
    return d


@diagram(T, "## 10. A Queue Made From Two Stacks")
def two_stack_queue():
    d = D("two-stack-queue", 720, 340, "A queue built from two stacks. New items A, B and C are pushed onto the inbox, with C on top. When the outbox is empty, the inbox is poured into it, which reverses the order: now A is on top of the outbox and leaves first, just like a queue.")
    d.title("Pouring one stack into another reverses it")
    yb, h, w = 270, 42, 120
    vstack(d, 110, yb, w, ["A", "B", "C"], 3, h=h, tones={2: "orange"}, size=15)
    vstack(d, 480, yb, w, ["C", "B", "A"], 3, h=h, tones={2: "yellow"}, size=15)
    d.arrow((170, 88), (170, 136))
    d.text(170, 74, "`enqueue`", size=13)
    d.arrow((540, 136), (540, 88))
    d.text(540, 74, "`dequeue`: `A` first", size=13)
    d.arrow((250, 210), (464, 210))
    d.text(357, 190, "pour when outbox is empty", size=13)
    d.text(170, 298, "`inbox`", size=13)
    d.text(540, 298, "`outbox`", size=13)
    d.text(360, 324, "Each item is poured once: `O(1)` amortized", size=14)
    return d


@diagram(T, "## 11. Monotonic Stack: Next Greater Element")
def people_line():
    d = D("people-line", 720, 300, "An array 2, 1, 5, 3, 4, 6 with indexes 0 to 5. An arrow goes from each element to the first larger element on its right: 2 and 1 both point to 5, 5 points to 6, 3 points to 4, and 4 points to 6. 6 has no larger element to its right. The answer row below reads 5, 5, 6, 4, 6, -1.")
    d.title("The first larger element to the right")
    nums = [2, 1, 5, 3, 4, 6]
    ans = [5, 5, 6, 4, 6, -1]
    x0, cw, y = 170, 70, 160
    cells(d, x0, y, nums, cw, ch=42)
    cells(d, x0, y + 62, ans, cw, ch=38, default="green", tones={5: "gray"})
    d.text(x0 - 14, y + 21, "`nums`", anchor="end", size=13)
    d.text(x0 - 14, y + 81, "`answer`", anchor="end", size=13)
    for i in range(6):
        d.text(x0 + i * cw + cw / 2, y + 120, f"`{i}`", size=12)
    d.text(x0 - 14, y + 120, "index", anchor="end", size=13)
    links = [(0, 2, 120), (1, 2, 142), (2, 5, 76), (3, 4, 142), (4, 5, 120)]
    for i, j, lvl in links:
        xi, xj = x0 + i * cw + cw / 2 + 8, x0 + j * cw + cw / 2 - 8
        d.arrow((xi, y - 4), (xi, lvl), (xj, lvl), (xj, y - 4))
    return d


@diagram(T, "### Watching the stack")
def next_greater_frames():
    d = D("next-greater-frames", 720, 370, "The monotonic stack for 2, 1, 5, 3, 4, 6, one row per number. The stack keeps values that decrease from bottom to top. 2 and 1 are pushed. 5 pops 1 and 2, which get the answer 5. 3 is pushed. 4 pops 3. 6 pops 4 and 5. 6 is never popped, so its answer is -1.")
    d.title("Pop everything smaller, then push")
    hs = [2, 1, 5, 3, 4, 6]
    stack = []
    x0, cw, px = 160, 50, 380
    d.text(x0, 60, "stack, bottom to top", anchor="start", size=12)
    d.text(px, 60, "popped: answer found", anchor="start", size=12)
    for r, x in enumerate(hs):
        y = 74 + r * 44
        popped = []
        while stack and stack[-1] < x:
            popped.append(stack.pop())
        stack.append(x)
        d.text(30, y + 17, f"see `{x}`", anchor="start", size=14)
        cells(d, x0, y, stack, cw, ch=34, tones={len(stack) - 1: "yellow"})
        if popped:
            cells(d, px, y, popped, cw, ch=34, default="red")
            d.text(px + len(popped) * cw + 16, y + 17, f"answer `{x}`", anchor="start", size=13)
    d.text(360, 350, "`6` is never popped: answer `-1`", size=13)
    return d


@diagram(T, "### Daily temperatures")
def warmer_days():
    d = D("warmer-days", 720, 320, "Eight daily temperatures: 23, 24, 25, 21, 19, 22, 26 and 23. Arrows jump from each day to its next warmer day: day 2 at 25 waits 4 days for 26, day 3 at 21 waits 2 days for 22, and most other days wait 1. The last two days have no warmer day, so they wait 0.")
    d.title("How many days until a warmer day?")
    temps = [23, 24, 25, 21, 19, 22, 26, 23]
    wait = [1, 1, 4, 2, 1, 1, 0, 0]
    x0, cw, y = 130, 64, 190
    cells(d, x0, y, temps, cw, ch=40, tones={2: "yellow"})
    cells(d, x0, y + 56, wait, cw, ch=36, default="green", tones={2: "yellow"})
    d.text(x0 - 12, y + 20, "temp", anchor="end", size=13)
    d.text(x0 - 12, y + 74, "wait", anchor="end", size=13)
    for i in range(8):
        d.text(x0 + i * cw + cw / 2, y + 108, f"`{i}`", size=12)
    d.text(x0 - 12, y + 108, "day", anchor="end", size=13)
    links = [(0, 1, 168), (1, 2, 168), (2, 6, 96), (3, 5, 132), (4, 5, 168), (5, 6, 168)]
    for i, j, lvl in links:
        xi, xj = x0 + i * cw + cw / 2 + 8, x0 + j * cw + cw / 2 - 8
        d.arrow((xi, y - 4), (xi, lvl), (xj, lvl), (xj, y - 4))
        d.text((xi + xj) / 2, lvl - 10, f"`{j - i}`", size=12)
    return d


@diagram(T, "## 12. Sliding Window Maximum With a Monotonic Deque")
def window_max_frames():
    d = D("window-max-frames", 720, 390, "The window maximum of 1, 3, -1, -3, 5, 3, 6, 7 with a window of 3. Each row shows the window and the deque, whose values go down from front to back. The front of the deque is always the window maximum: 3, 3, 5, 5, 6 and 7.")
    d.title("The front of the deque is the maximum")
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    x0, cw, qx, qw = 110, 42, 470, 42
    dq = deque()
    d.text(x0 + 4 * cw, 60, "`nums`, window of `3`", size=12)
    d.text(qx + 1.5 * qw, 60, "deque, front first", size=12)
    for i, x in enumerate(nums):
        y = 72 + i * 38
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        tones = {j: "gray" for j in range(8)}
        for j in range(max(0, i - k + 1), i + 1):
            tones[j] = "blue"
        tones[i] = "yellow"
        cells(d, x0, y, nums, cw, ch=30, tones=tones, size=13)
        d.text(30, y + 15, f"`i = {i}`", anchor="start", size=13)
        vals = [nums[j] for j in dq]
        cells(d, qx, y, vals, qw, ch=30, tones={0: "green" if i >= k - 1 else "blue"}, size=13)
        if i >= k - 1:
            d.text(qx + 3 * qw + 20, y + 15, f"max `{vals[0]}`", anchor="start", size=13)
    return d


@diagram(T, "## 13. Breadth-First Search Preview With a Queue")
def bfs_levels():
    d = D("bfs-levels", 720, 340, "A contact network explored from Asha with a queue. Ben and Chen are 1 step away, Dev and Eva 2 steps, and Farah 3 steps. The queue column shows the order: Asha; then Ben, Chen; then Chen, Dev; then Dev, Eva; then Eva, Farah; then Farah; then empty.")
    d.title("A queue explores level by level")
    pos = {"Asha": (80, 180), "Ben": (210, 120), "Chen": (210, 250), "Dev": (350, 120), "Eva": (350, 260), "Farah": (480, 120)}
    edges = [("Asha", "Ben"), ("Asha", "Chen"), ("Ben", "Dev"), ("Chen", "Dev"), ("Chen", "Eva"), ("Dev", "Farah")]
    for a, b in edges:
        d.line(pos[a], pos[b])
    for name, (x, y) in pos.items():
        d.circle(x, y, 32, name, tone="yellow" if name == "Asha" else "purple", size=12)
    for lx, lab in ((80, "`0` steps"), (210, "`1` step"), (350, "`2` steps"), (480, "`3` steps")):
        d.text(lx, 66, lab, size=12)
    d.text(630, 62, "queue", size=13)
    states = ["Asha", "Ben, Chen", "Chen, Dev", "Dev, Eva", "Eva, Farah", "Farah", "empty"]
    for r, s in enumerate(states):
        y = 78 + r * 34
        d.box(560, y, 140, 28, s if s == "empty" else f"`{s}`", r=2, tone="gray" if s == "empty" else "blue", size=12)
    d.text(280, 322, "Found first, explored first", size=13)
    return d


@diagram(T, "## 14. The Function Call Stack")
def call_frames():
    d = D("call-frames", 720, 340, "The call stack over time. main starts and calls load_orders, which calls parse_row, so three frames are stacked with parse_row on top. parse_row returns first and its frame is popped, then load_orders, then main: the last call to start is the first to finish.")
    d.title("Last called, first to return")
    frames = [["main"], ["main", "load_orders"], ["main", "load_orders", "parse_row"],
              ["main", "load_orders"], ["main"]]
    labels = ["start `main`", "start `load_orders`", "start `parse_row`", "end `parse_row`", "end `load_orders`"]
    popped = [None, None, None, "parse_row", "load_orders"]
    pitch, w, yb, h = 138, 112, 266, 40
    for c, items in enumerate(frames):
        x = 34 + c * pitch
        d.text(x + w / 2, 70, labels[c], size=12)
        tones = {k: "purple" for k in range(len(items))}
        tones[len(items) - 1] = "yellow"
        vstack(d, x, yb, w, items, 3, h=h, tones=tones, size=12)
        if popped[c]:
            d.box(x, yb - (len(items) + 1) * h, w, h, f"`{popped[c]}`", r=0, tone="red", size=12)
    d.text(360, 300, "yellow = running now, purple = waiting, red = just returned", size=12)
    d.text(360, 324, "Each call pushes a frame; each return pops one", size=13)
    return d
