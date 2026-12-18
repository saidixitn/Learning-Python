"""DSA Topic 2 diagrams: arrays and strings."""
from site_builder.diagrams import D, diagram

T = "topic-02-*"
INK = "var(--dg-ink,#1b1b1a)"


@diagram(T, "## 1. What an Array Is")
def cinema_row():
    d = D("cinema-row", 720, 320, "A list stored as one contiguous block of seven equal 8-byte slots starting at address 1000. Slot i is at address 1000 plus i times 8, so row[3] is found at 1024 with one multiplication and one addition, without visiting slots 0, 1 and 2. Each slot holds a reference to a value: Asha, Ben, None, Chen, Dev, None, Eva.")
    d.title("Index to address in one calculation")
    values = ["Asha", "Ben", "None", "Chen", "Dev", "None", "Eva"]
    x0, cw = 160, 70
    d.text(x0 - 14, 80, "address", anchor="end", size=13)
    d.text(x0 - 14, 122, "`row`", anchor="end")
    d.text(x0 - 14, 166, "index", anchor="end", size=13)
    for i, v in enumerate(values):
        x = x0 + i * cw
        tone = "yellow" if i == 3 else ("gray" if v == "None" else "blue")
        d.text(x + cw / 2, 80, f"`{1000 + 8 * i}`", size=12)
        d.box(x, 98, cw, 48, f"`{v}`", r=0, tone=tone, size=13)
        d.text(x + cw / 2, 166, f"`{i}`", size=13)
    d.hbracket(x0, x0 + 3 * cw, 182, label="`3 x 8` bytes from the start", size=13)
    d.box(130, 230, 460, 42, "`row[3]` is at `1000 + 3 x 8` = `1024`", tone="orange", size=14)
    d.text(360, 298, "No scan of slots `0`, `1`, `2`: any index is `O(1)`", size=14)
    return d


@diagram(T, "### How a Python List Is Stored")
def list_memory():
    d = D("list-memory", 720, 320, "The list seats is one block of four equal slots side by side. Each slot holds a reference to an object stored elsewhere. Slots 0 and 1 both refer to the same string Asha, slot 2 refers to the integer 42 and slot 3 refers to another list [1, 2].")
    d.title("Slots hold arrows, objects live elsewhere")
    x0, cw = 150, 60
    d.text(x0 - 12, 112, "`seats`", anchor="end")
    for i in range(4):
        d.text(x0 + i * cw + cw / 2, 74, f"`{i}`", size=13)
        d.box(x0 + i * cw, 90, cw, 44, None, r=0, tone="purple")
        d.disc(x0 + i * cw + cw / 2, 112, 4, INK)
    d.bracket(x0 + 4 * cw + 6, 90, 134, label="one block, no gaps", size=13)
    d.text(436, 160, "every slot is the same size", anchor="start", size=13)
    objs = [(120, 110, "`\"Asha\"`"), (268, 74, "`42`"), (380, 100, "`[1, 2]`")]
    for x, w, lab in objs:
        d.box(x, 230, w, 40, lab, tone="blue", size=14)
    targets = [(160, 226), (200, 226), (305, 226), (420, 226)]
    for i, (tx, ty) in enumerate(targets):
        d.arrow((x0 + i * cw + cw / 2, 117), (tx, ty))
    d.text(560, 250, "objects, anywhere\nin memory", size=13)
    d.text(360, 298, "`seats[0] is seats[1]` is `True`: one object, two arrows", size=13)
    return d


@diagram(T, "## 2. Indexing and Negative Indexing")
def neg_index():
    d = D("neg-index", 720, 280, "Five names, Asha to Eva, with two indexes on each slot. Counting from the front the indexes are 0 to 4. Counting from the back they are -5 to -1, so row[-1] is Eva, the same slot as row[4]. row[5] is past the end and raises IndexError.")
    d.title("Two ways to number the same slots")
    names = ["Asha", "Ben", "Chen", "Dev", "Eva"]
    x0, cw = 170, 84
    d.text(x0 - 14, 86, "from the front", anchor="end", size=13)
    d.text(x0 - 14, 180, "from the back", anchor="end", size=13)
    for i, n in enumerate(names):
        x = x0 + i * cw
        d.text(x + cw / 2, 86, f"`{i}`", size=14)
        d.box(x, 108, cw, 48, n, r=0, tone="yellow" if i == 4 else "blue", size=14)
        d.text(x + cw / 2, 180, f"`{i - 5}`", size=14)
    d.box(60, 214, 330, 42, "`row[-k]` = `row[len(row) - k]`", tone="orange", size=14)
    d.box(420, 214, 240, 42, "`row[5]`: IndexError", tone="red", size=14)
    return d


@diagram(T, "## 3. Slicing and Its Cost")
def slice_copy():
    d = D("slice-copy", 720, 300, "The list row holds six names. The slice row[1:4] takes the items at indexes 1, 2 and 3, Ben, Chen and Dev, and copies them into a new list called middle. Copying k items costs O(k) time and O(k) space, and the original list is unchanged.")
    d.title("A slice is a new list")
    names = ["Asha", "Ben", "Chen", "Dev", "Eva", "Farah"]
    x0, cw = 150, 80
    d.text(x0 - 12, 94, "`row`", anchor="end")
    for i, n in enumerate(names):
        d.text(x0 + i * cw + cw / 2, 62, f"`{i}`", size=13)
        d.box(x0 + i * cw, 74, cw, 42, n, r=0, tone="yellow" if 1 <= i <= 3 else "blue", size=13)
    d.hbracket(x0 + cw, x0 + 4 * cw, 122, label="`row[1:4]`", size=14)
    d.arrow((350, 164), (350, 188))
    d.text(x0 + cw - 12, 213, "`middle`", anchor="end")
    for i, n in enumerate(names[1:4]):
        d.box(x0 + cw + i * cw, 192, cw, 42, n, r=0, tone="green", size=13)
    d.text(490, 213, "new list: `3` copies", anchor="start", size=14)
    d.text(360, 272, "Slicing `k` items costs `O(k)` time and `O(k)` space", size=14)
    return d


@diagram(T, "## 4. Inserting and Deleting in the Middle")
def insert_shift():
    d = D("insert-shift", 720, 360, "Inserting Zara at index 2 of Asha, Ben, Chen, Dev, Eva. Step 1: Chen, Dev and Eva each move one slot to the right, leaving slot 2 free. Step 2: Zara is written into slot 2. Inserting at index i moves n - i items, so insert(0, x) moves all of them.")
    d.title("`insert(2, \"Zara\")` shifts the rest right")
    x0, cw = 180, 76
    rows = [("Before", ["Asha", "Ben", "Chen", "Dev", "Eva", None]),
            ("1. Shift 3 right", ["Asha", "Ben", None, "Chen", "Dev", "Eva"]),
            ("2. Write Zara", ["Asha", "Ben", "Zara", "Chen", "Dev", "Eva"])]
    ys = [66, 158, 250]
    for r, (label, cells) in enumerate(rows):
        y = ys[r]
        d.text(x0 - 14, y + 22, label, anchor="end", size=14)
        for i, v in enumerate(cells):
            x = x0 + i * cw
            if v is None:
                d.box(x, y, cw, 44, None, r=0, dashed=True)
                continue
            tone = "blue"
            if r == 1 and i >= 3:
                tone = "orange"
            if r == 2 and i == 2:
                tone = "yellow"
            d.box(x, y, cw, 44, v, r=0, tone=tone, size=13)
    for i in (2, 3, 4):
        d.arrow((x0 + i * cw + cw / 2, ys[0] + 48), (x0 + (i + 1) * cw + cw / 2 - 6, ys[1] - 4))
    d.arrow((x0 + 2 * cw + cw / 2, ys[1] + 48), (x0 + 2 * cw + cw / 2, ys[2] - 4))
    d.text(360, 332, "Insert at `i` moves `n - i` items: `insert(0, x)` moves all `n`", size=14)
    return d


@diagram(T, "## 5. 2-D Grids: Lists of Lists")
def grid_hall():
    d = D("grid-hall", 720, 330, "A seat map stored as a grid. The outer list hall has three slots, one per row, and each slot refers to a row list of six seats holding 1 for booked or 0 for free. hall[1] selects row 1, then [3] selects seat 3 in that row. Visiting every cell costs O(rows x cols).")
    d.title("A grid is a list of rows")
    gx, gy, cw, ch = 220, 92, 56, 44
    hall = [[1, 1, 0, 0, 1, 1], [0, 1, 1, 1, 1, 0], [0, 0, 0, 1, 0, 0]]
    d.text(85, 76, "`hall`", size=14)
    d.text(gx + 3 * cw, 60, "seat `c`", size=13)
    for c in range(6):
        d.text(gx + c * cw + cw / 2, 80, f"`{c}`", size=13)
    for r, row in enumerate(hall):
        y = gy + r * ch
        d.box(60, y, 50, ch, f"`{r}`", r=0, tone="yellow" if r == 1 else "purple", size=13)
        d.arrow((96, y + ch / 2), (gx - 4, y + ch / 2))
        for c, v in enumerate(row):
            tone = "yellow" if (r, c) == (1, 3) else ("blue" if v else "gray")
            d.box(gx + c * cw, y, cw, ch, f"`{v}`", r=0, tone=tone, size=13)
    d.box(590, 100, 26, 22, None, r=2, tone="blue")
    d.text(626, 111, "booked", anchor="start", size=13)
    d.box(590, 136, 26, 22, None, r=2, tone="gray")
    d.text(626, 147, "free", anchor="start", size=13)
    d.text(360, 258, "`hall[1]` picks row 1, then `[3]` picks seat 3", size=14)
    d.text(360, 290, "Visit every cell: `O(rows x cols)`", size=14)
    return d


@diagram(T, "### The Aliasing Trap")
def alias_trap():
    d = D("alias-trap", 720, 330, "Left: [[0] * 3] * 3 makes an outer list whose three slots all refer to one single row, so setting bad[0][0] to 9 shows a 9 in every row. Right: the list comprehension builds a new row for each slot, so only the first row changes.")
    d.title("Three arrows to one row, or three rows")
    d.text(180, 66, "`[[0] * 3] * 3`", size=15)
    for r in range(3):
        y = 88 + r * 46
        d.box(50, y, 50, 46, f"`{r}`", r=0, tone="purple", size=13)
        d.arrow((88, y + 23), (186, 157 + (r - 1) * 8))
    for c, v in enumerate(["9", "0", "0"]):
        d.box(190 + c * 46, 134, 46, 46, f"`{v}`", r=0, tone="red" if c == 0 else "blue", size=14)
    d.box(40, 242, 280, 36, "Bug: one row, three arrows", tone="red", size=14)
    d.text(180, 302, "`[[9,0,0],[9,0,0],[9,0,0]]`", size=14)
    d.line((360, 60), (360, 300), dashed=True)
    d.text(545, 66, "`[[0] * 3 for _ in range(3)]`", size=15)
    for r in range(3):
        y = 88 + r * 46
        d.box(400, y, 50, 46, f"`{r}`", r=0, tone="purple", size=13)
        d.arrow((438, y + 23), (520, y + 23))
        for c in range(3):
            v = "9" if (r, c) == (0, 0) else "0"
            d.box(524 + c * 46, y, 46, 46, f"`{v}`", r=0, tone="yellow" if v == "9" else "blue", size=14)
    d.box(400, 242, 280, 36, "Fix: a new row each time", tone="green", size=14)
    d.text(540, 302, "`[[9,0,0],[0,0,0],[0,0,0]]`", size=14)
    return d


@diagram(T, "## 6. Strings Are Immutable Sequences")
def string_immutable():
    d = D("string-immutable", 720, 320, "The string ticket holds SEAT-A7. Trying ticket[5] = B raises TypeError because strings are immutable. Instead a new string fixed is built: the first five characters and the last one are copied and a new B goes in the middle. ticket itself is unchanged.")
    d.title("Strings never change: you build a new one")
    x0, cw = 200, 48
    d.text(x0 - 12, 94, "`ticket`", anchor="end")
    for i, ch in enumerate("SEAT-A7"):
        d.box(x0 + i * cw, 72, cw, 44, f"`{ch}`", r=0, tone="red" if i == 5 else "blue", size=15)
    d.text(560, 80, "`ticket[5] = \"B\"`", anchor="start", size=14)
    d.box(560, 96, 120, 30, "TypeError", tone="red", size=13)
    for i in (0, 1, 2, 3, 4, 6):
        cx = x0 + i * cw + cw / 2
        d.arrow((cx, 120), (cx, 164))
    d.text(x0 - 12, 190, "`fixed`", anchor="end")
    for i, ch in enumerate("SEAT-B7"):
        d.box(x0 + i * cw, 168, cw, 44, f"`{ch}`", r=0, tone="yellow" if i == 5 else "green", size=15)
    d.text(560, 190, "a new string", anchor="start", size=14)
    d.box(130, 248, 460, 44, "Many edits? `list(s)`, edit, then `\"\".join(chars)`", tone="orange", size=14)
    return d


@diagram(T, "## 7. Building Strings with join")
def join_vs_plus():
    d = D("join-vs-plus", 720, 320, "Left: building ABCD with s = s + piece copies the whole string every time: 1, then 2, then 3, then 4 characters, which adds up to about n^2 / 2 copies. Right: join takes the list of pieces A, B, C and D and copies each one once into a single result, which is O(n).")
    d.title("`+=` copies again and again, `join` copies once")
    d.text(180, 66, "`s = s + piece`", size=15)
    x0, cw = 70, 34
    for k in range(4):
        y = 90 + k * 38
        for j in range(k + 1):
            d.box(x0 + j * cw, y, cw, 30, f"`{'ABCD'[j]}`", r=0, tone="yellow" if j == k else "orange", size=13)
        d.text(x0 + 4 * cw + 20, y + 15, f"copies `{k + 1}`", anchor="start", size=13)
    d.box(50, 252, 260, 38, "`n^2 / 2` copies: `O(n^2)`", tone="red", size=14)
    d.line((360, 56), (360, 300), dashed=True)
    d.text(540, 66, "`\"\".join(parts)`", size=15)
    d.text(424, 112, "`parts`", anchor="end", size=14)
    for i, ch in enumerate("ABCD"):
        d.box(432 + i * 56, 94, 40, 36, f"`{ch}`", tone="blue", size=13)
    d.text(480, 214, "result", anchor="end", size=13)
    for i, ch in enumerate("ABCD"):
        d.box(490 + i * 40, 196, 40, 36, f"`{ch}`", r=0, tone="green", size=13)
        d.arrow((452 + i * 56, 134), (510 + i * 40, 192))
    d.box(420, 252, 260, 38, "One copy each: `O(n)`", tone="green", size=14)
    return d


@diagram(T, "## 8. Prefix Sums")
def prefix_sums():
    d = D("prefix-sums", 720, 370, "Daily ticket sales 12, 7, 3, 9, 15, 4, 8 and their prefix sum array 0, 12, 19, 22, 31, 46, 50, 58, where each prefix value is the previous one plus that day's sales. The total of days 2 to 5, highlighted, is prefix[6] - prefix[2], which is 50 - 19 = 31: one subtraction.")
    d.title("Running totals answer any range in one step")
    sales = [12, 7, 3, 9, 15, 4, 8]
    prefix = [0, 12, 19, 22, 31, 46, 50, 58]
    sx, px, cw = 170, 140, 60
    d.text(sx - 12, 100, "`sales`", anchor="end")
    for i, v in enumerate(sales):
        d.text(sx + i * cw + cw / 2, 64, f"`{i}`", size=13)
        d.box(sx + i * cw, 80, cw, 40, f"`{v}`", r=0, tone="yellow" if 2 <= i <= 5 else "blue", size=14)
        d.arrow((sx + i * cw + cw / 2, 124), (px + (i + 1) * cw + cw / 2 - 4, 166))
    d.text(px - 12, 190, "`prefix`", anchor="end")
    for i, v in enumerate(prefix):
        tone = "green" if i == 6 else ("orange" if i == 2 else "purple")
        d.box(px + i * cw, 170, cw, 40, f"`{v}`", r=0, tone=tone, size=14)
        d.text(px + i * cw + cw / 2, 226, f"`{i}`", size=13)
    d.box(80, 258, 560, 44, "`range_sum(2, 5)` = `prefix[6] - prefix[2]` = `50 - 19` = `31`", tone="orange", size=14)
    d.text(360, 336, "Build once in `O(n)`, then every question is `O(1)`", size=14)
    return d


@diagram(T, "## 9. In-Place Reverse and Rotate")
def rotate_reversal():
    d = D("rotate-reversal", 720, 370, "Rotating 1 to 7 right by 3 with three reversals. Reverse the whole list to get 7 6 5 4 3 2 1. Reverse the first 3 to get 5 6 7 4 3 2 1. Reverse the rest to get 5 6 7 1 2 3 4. O(n) time and O(1) extra space.")
    d.title("Rotate right by 3 with three reversals")
    x0, cw = 230, 56
    rows = [("Start", [1, 2, 3, 4, 5, 6, 7], range(0)),
            ("1. Reverse all", [7, 6, 5, 4, 3, 2, 1], range(0, 7)),
            ("2. Reverse first `3`", [5, 6, 7, 4, 3, 2, 1], range(0, 3)),
            ("3. Reverse the rest", [5, 6, 7, 1, 2, 3, 4], range(3, 7))]
    for r, (label, vals, changed) in enumerate(rows):
        y = 62 + r * 70
        d.text(x0 - 14, y + 20, label, anchor="end", size=14)
        for i, v in enumerate(vals):
            if r == 0:
                tone = "blue"
            elif r == 3:
                tone = "green"
            else:
                tone = "orange" if i in changed else "gray"
            d.box(x0 + i * cw, y, cw, 40, f"`{v}`", r=0, tone=tone, size=14)
        if r == 3:
            d.text(x0 + 7 * cw + 14, y + 20, "done", anchor="start", size=13)
    d.text(360, 348, "Each item moves at most twice: `O(n)` time, `O(1)` extra space", size=14)
    return d


@diagram(T, "### Move Zeroes")
def move_zeroes():
    d = D("move-zeroes", 720, 400, "Moving zeroes to the end of 0 4 0 0 7 2 0 5. The read pointer r visits every slot; the write pointer w marks where the next non-zero goes. When r finds 4, 7, 2 and then 5, each is swapped into slot w, which then advances. The result is 4 7 2 5 0 0 0 0.")
    d.title("Read pointer scans, write pointer fills")
    x0, cw, ch = 220, 52, 34
    rows = [("Start", [0, 4, 0, 0, 7, 2, 0, 5], 0, 0),
            ("`r=1`: swap `4`", [4, 0, 0, 0, 7, 2, 0, 5], 0, 1),
            ("`r=4`: swap `7`", [4, 7, 0, 0, 0, 2, 0, 5], 1, 4),
            ("`r=5`: swap `2`", [4, 7, 2, 0, 0, 0, 0, 5], 2, 5),
            ("`r=7`: swap `5`", [4, 7, 2, 5, 0, 0, 0, 0], 3, 7)]
    for k, (label, vals, w, rd) in enumerate(rows):
        y = 62 + k * 62
        d.text(x0 - 14, y + ch / 2, label, anchor="end", size=14)
        last = k == len(rows) - 1
        for i, v in enumerate(vals):
            if k > 0 and i == w:
                tone = "yellow"
            elif v == 0:
                tone = "gray"
            else:
                tone = "green" if last else "blue"
            d.box(x0 + i * cw, y, cw, ch, f"`{v}`", r=0, tone=tone, size=14)
        if w == rd:
            d.text(x0 + w * cw + cw / 2, y + ch + 12, "`w r`", size=12)
        else:
            d.text(x0 + w * cw + cw / 2, y + ch + 12, "`w`", size=12)
            d.text(x0 + rd * cw + cw / 2, y + ch + 12, "`r`", size=12)
    d.text(360, 384, "`r` visits every slot once, `w` marks the next free spot: `O(n)`, `O(1)` space", size=13)
    return d


@diagram(T, "## 10. Kadane's Maximum Subarray")
def kadane():
    d = D("kadane", 720, 370, "Kadane's algorithm on the daily profits -2, 1, -3, 4, -1, 2, 1, -5, 4. Under each day, cur is the best sum of a subarray ending that day and best is the best seen so far. On days 1 and 3 the previous run was worse than the day alone, so a new run starts. best reaches 6 with the run 4, -1, 2, 1.")
    d.title("Extend the run, or start again")
    profit = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    cur = [-2, 1, -2, 4, 3, 5, 6, 1, 5]
    best = [-2, 1, 1, 4, 4, 5, 6, 6, 6]
    x0, cw = 140, 60
    labels = [("`x`", 70), ("`cur`", 136), ("`best`", 192)]
    for lab, y in labels:
        d.text(x0 - 14, y + 18, lab, anchor="end", size=15)
    for i in range(9):
        x = x0 + i * cw
        d.box(x, 70, cw, 36, f"`{profit[i]}`", r=0, tone="green" if 3 <= i <= 6 else "blue", size=14)
        d.box(x, 136, cw, 36, f"`{cur[i]}`", r=0, tone="orange" if i in (1, 3) else "gray", size=14)
        d.box(x, 192, cw, 36, f"`{best[i]}`", r=0, tone="yellow" if i == 6 else "gray", size=14)
    d.hbracket(x0 + 3 * cw, x0 + 7 * cw, 110, label=None)
    d.text(x0 + 5 * cw, 246, "best run `[4, -1, 2, 1]` = `6`", size=14)
    d.box(150, 272, 26, 22, None, r=2, tone="orange")
    d.text(186, 283, "start a new run here", anchor="start", size=13)
    d.box(430, 272, 26, 22, None, r=2, tone="yellow")
    d.text(466, 283, "best total", anchor="start", size=13)
    d.text(360, 334, "`cur = max(x, cur + x)`     `best = max(best, cur)`", size=15)
    return d


@diagram(T, "## 11. Matrix Traversal: Transpose and Spiral")
def rotate_matrix():
    d = D("rotate-matrix", 720, 310, "Rotating a 3 by 3 image 90 degrees clockwise in two steps. The original has rows 1 2 3, 4 5 6, 7 8 9. Transposing swaps rows and columns, so the top row 1 2 3 becomes the left column. Reversing each row then moves it to the right column, giving 7 4 1, 8 5 2, 9 6 3.")
    d.title("Rotate 90 degrees: transpose, then flip rows")
    grids = [(60, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], {(0, 0), (0, 1), (0, 2)}, "Original"),
             (290, [[1, 4, 7], [2, 5, 8], [3, 6, 9]], {(0, 0), (1, 0), (2, 0)}, "Transposed"),
             (520, [[7, 4, 1], [8, 5, 2], [9, 6, 3]], {(0, 2), (1, 2), (2, 2)}, "Rotated")]
    for gx, g, marked, label in grids:
        tones = {(r, c): ("orange" if (r, c) in marked else "blue") for r in range(3) for c in range(3)}
        if label == "Rotated":
            tones = {k: ("orange" if k in marked else "green") for k in tones}
        d.grid(gx, 92, [[f"`{v}`" for v in row] for row in g], 44, 44, size=14, tones=tones)
        d.text(gx + 66, 254, label, size=14)
    d.arrow((200, 158), (282, 158))
    d.text(241, 140, "transpose", size=12)
    d.arrow((430, 158), (512, 158))
    d.text(471, 132, "reverse\neach row", size=12, lh=16)
    d.text(360, 288, "`[r][c]` moves to `[c][r]`, then each row flips: the top row ends on the right", size=13)
    return d


@diagram(T, "### Spiral Order")
def spiral():
    d = D("spiral", 720, 330, "Spiral order on a 3 by 4 grid numbered 1 to 12. The path goes right along the top row 1 to 4, down the right column to 8 and 12, left along the bottom row to 9, up to 5, then around the inner ring 6 and 7. After each side, that boundary moves one step inwards.")
    d.title("Walk the outside, then move inwards")
    gx, gy, cw, ch = 80, 76, 64, 52
    inner = {(1, 1), (1, 2)}
    for r in range(3):
        for c in range(4):
            v = r * 4 + c + 1
            x, y = gx + c * cw, gy + r * ch
            d.box(x, y, cw, ch, None, r=0, tone="yellow" if (r, c) in inner else "orange")
            d.text(x + 20, y + 16, f"`{v}`", size=14)
    path = [(0, 0), (0, 3), (2, 3), (2, 0), (1, 0), (1, 2)]
    pts = [(gx + c * cw + 44, gy + r * ch + 36) for r, c in path]
    pts[0] = (gx + 12, pts[0][1])
    d.arrow(*pts)
    d.text(gx + 2 * cw, 62, "`top`", size=13)
    d.text(gx + 2 * cw, gy + 3 * ch + 14, "`bottom`", size=13)
    d.text(gx - 8, gy + 1.5 * ch, "`left`", anchor="end", size=13)
    d.text(gx + 4 * cw + 8, gy + 1.5 * ch, "`right`", anchor="start", size=13)
    steps = ["1. Top row, then `top += 1`", "2. Right column, then `right -= 1`",
             "3. Bottom row, then `bottom -= 1`", "4. Left column, then `left += 1`",
             "Repeat on the inner ring"]
    for i, s in enumerate(steps):
        d.text(420, 92 + i * 30, s, anchor="start", size=13)
    d.text(360, 296, "`[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]`", size=14)
    return d


@diagram(T, "## 12. Common String Problems")
def palindrome():
    d = D("palindrome", 720, 310, "Two pointers check Never odd or even. i starts at the left and j at the right. Spaces are skipped, and each pair of letters compared, N and n, e and e, v and v, e and e, r and r, o and o, d and d, matches, so it is a palindrome. In race a car the fourth pair, e and a, differs, so the answer is False.")
    d.title("Compare from both ends, skip the spaces")
    s = "Never odd or even"
    x0, cw = 54, 36
    pairs = [(0, 16), (1, 15), (2, 14), (3, 13), (4, 11), (6, 10), (7, 8)]
    for i, ch in enumerate(s):
        d.box(x0 + i * cw, 76, cw, 40, f"`{ch}`" if ch != " " else None, r=0,
              tone="gray" if ch == " " else "green", size=14)
    d.text(x0 + cw / 2, 60, "`i`", size=14)
    d.arrow((x0 + cw / 2 + 10, 60), (x0 + cw / 2 + 40, 60))
    d.text(x0 + 16 * cw + cw / 2, 60, "`j`", size=14)
    d.arrow((x0 + 16 * cw + cw / 2 - 10, 60), (x0 + 16 * cw + cw / 2 - 40, 60))
    for k, (i, j) in enumerate(pairs):
        depth = 120 + (len(pairs) - k) * 11
        xi, xj = x0 + i * cw + cw / 2, x0 + j * cw + cw / 2
        d.line((xi, 120), (xi, depth), (xj, depth), (xj, 120))
    d.text(360, 222, "Every pair matches: `True`", size=14)
    t = "race a car"
    t0 = 60
    tones = {0: "green", 9: "green", 1: "green", 8: "green", 2: "green", 7: "green", 3: "red", 5: "red"}
    for i, ch in enumerate(t):
        d.box(t0 + i * cw, 250, cw, 36, f"`{ch}`" if ch != " " else None, r=0,
              tone=tones.get(i, "gray"), size=14)
    d.text(t0 + 10 * cw + 24, 268, "`e` and `a` differ: `False`", anchor="start", size=14)
    return d


@diagram(T, "### Anagrams by Counting")
def anagram_counts():
    d = D("anagram-counts", 720, 370, "Counting letters to test anagrams. Each letter of listen adds 1 to its slot, so e, i, l, n, s and t each hold 1. Each letter of silent subtracts 1, and every slot ends at 0, so they are anagrams. For rat and car the slots for c and t end at -1 and 1, so they are not.")
    d.title("Add for one word, take away for the other")
    gx, cw, ch = 340, 52, 32
    letters = "eilnst"
    d.text(gx - 14, 80, "letter", anchor="end", size=13)
    d.text(gx - 14, 112, "after `listen` (add `1`)", anchor="end", size=13)
    d.text(gx - 14, 144, "after `silent` (take `1`)", anchor="end", size=13)
    for c, ch_ in enumerate(letters):
        x = gx + c * cw
        d.box(x, 64, cw, ch, f"`{ch_}`", r=0, tone="gray", size=14)
        d.box(x, 96, cw, ch, "`1`", r=0, tone="orange", size=14)
        d.box(x, 128, cw, ch, "`0`", r=0, tone="green", size=14)
    d.text(gx + 6 * cw + 14, 144, "all `0`", anchor="start", size=13)
    d.text(360, 192, "`listen` and `silent` are anagrams", size=14)
    d.line((40, 214), (680, 214), dashed=True)
    d.text(gx - 14, 248, "letter", anchor="end", size=13)
    d.text(gx - 14, 280, "after `rat`, then `car`", anchor="end", size=13)
    vals = [("a", 0), ("c", -1), ("r", 0), ("t", 1)]
    for c, (ch_, v) in enumerate(vals):
        x = gx + c * cw
        d.box(x, 232, cw, ch, f"`{ch_}`", r=0, tone="gray", size=14)
        d.box(x, 264, cw, ch, f"`{v}`", r=0, tone="red" if v else "green", size=14)
    d.text(gx + 4 * cw + 14, 280, "not all `0`", anchor="start", size=13)
    d.text(360, 322, "`rat` and `car` are not anagrams", size=14)
    d.text(360, 350, "26 slots whatever the word length: `O(n)` time, `O(1)` space", size=13)
    return d


@diagram(T, "## 13. Worked Problem: Best Time to Buy and Sell")
def buy_sell():
    d = D("buy-sell", 720, 350, "Prices 7, 1, 5, 3, 6, 4 over six days. Under each day are the lowest price so far, the profit from selling that day, and the best profit so far. The lowest price drops to 1 on day 1; selling on day 4 at 6 gives the best profit, 5.")
    d.title("Remember the cheapest day so far")
    prices = [7, 1, 5, 3, 6, 4]
    lowest = [7, 1, 1, 1, 1, 1]
    today = [0, 0, 4, 2, 5, 3]
    best = [0, 0, 4, 4, 5, 5]
    x0, cw = 200, 70
    rows = [("`prices`", 86, prices), ("`lowest`", 150, lowest), ("`p - lowest`", 196, today), ("`best`", 242, best)]
    for r, (label, y, vals) in enumerate(rows):
        d.text(x0 - 14, y + 19, label, anchor="end", size=14)
        for i, v in enumerate(vals):
            if r == 0:
                tone = "yellow" if i == 1 else ("green" if i == 4 else "blue")
            elif r == 2 and i == 4:
                tone = "green"
            elif r == 3 and i == 5:
                tone = "green"
            else:
                tone = "gray"
            d.box(x0 + i * cw, y, cw, 38, f"`{v}`", r=0, tone=tone, size=14)
    bx, sx = x0 + cw + cw / 2, x0 + 4 * cw + cw / 2
    d.arrow((bx, 82), (bx, 64), (sx, 64), (sx, 82))
    d.text(360, 304, "Buy at `1`, sell at `6`: profit `5`", size=14)
    d.text(360, 330, "One pass: `O(n)` time, `O(1)` space", size=14)
    return d


@diagram(T, "## 14. Worked Problem: Product of Array Except Self")
def product_except_self():
    d = D("product-except-self", 720, 350, "For nums 2, 3, 4, 5, pass 1 fills the product of everything to the left of each slot, 1, 2, 6, 24. Pass 2 multiplies by the product of everything to the right, 60, 20, 5, 1. The answer is 60, 40, 30, 24. For index 1 that is 2 x 20, everything except the 3.")
    d.title("Left products times right products")
    x0, cw = 200, 80
    rows = [("`nums`", 70, [2, 3, 4, 5]), ("left of `i`", 130, [1, 2, 6, 24]),
            ("right of `i`", 190, [60, 20, 5, 1]), ("`answer`", 262, [60, 40, 30, 24])]
    for r, (label, y, vals) in enumerate(rows):
        d.text(x0 - 14, y + 20, label, anchor="end", size=14)
        for i, v in enumerate(vals):
            if i == 1:
                tone = ["red", "yellow", "yellow", "green"][r]
            else:
                tone = "blue" if r == 0 else ("green" if r == 3 else "gray")
            d.box(x0 + i * cw, y, cw, 40, f"`{v}`", r=0, tone=tone, size=14)
    d.arrow((x0, 180), (x0 + 4 * cw, 180))
    d.text(x0 + 4 * cw + 16, 150, "pass 1\nleft to right", anchor="start", size=13, lh=17)
    d.arrow((x0 + 4 * cw, 240), (x0, 240))
    d.text(x0 + 4 * cw + 16, 210, "pass 2\nright to left", anchor="start", size=13, lh=17)
    d.text(360, 326, "`answer[1]` = `2 x 20` = `40`: everything except the `3`", size=14)
    return d
