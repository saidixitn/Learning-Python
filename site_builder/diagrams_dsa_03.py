"""DSA Topic 3 diagrams: hash maps and sets."""
import math

from site_builder.diagrams import D, diagram

T = "topic-03-*"


@diagram(T, "## 1. What a Hash Map Is")
def coat_check():
    d = D("coat-check", 720, 380, "Two ways to find Hamlet. Top: in a list of (title, shelf) pairs, Python compares Hamlet with Dune, Emma and Ulysses before it matches on the fourth comparison, which is O(n). Bottom: in a hash map, Hamlet goes through hash and remainder by 8 to bucket 7 of 8, where one key comparison finds Shelf 8, which is O(1) on average.")
    d.title("Search a list, or compute the position")
    d.text(40, 70, "List of pairs: scan from the start", anchor="start", size=14)
    d.box(40, 94, 110, 40, "`\"Hamlet\"`", tone="blue", size=14)
    d.arrow((154, 114), (176, 114))
    pairs = ["(\"Dune\", 12)", "(\"Emma\", 3)", "(\"Ulysses\", 27)", "(\"Hamlet\", 8)"]
    for i, p in enumerate(pairs):
        x = 180 + i * 125
        d.box(x, 94, 125, 40, f"`{p}`", r=0, tone="green" if i == 3 else "gray", size=12)
        d.text(x + 62, 150, f"{i + 1}. {'match' if i == 3 else 'no'}", size=13)
    d.text(360, 180, "Up to `n` comparisons: `O(n)`", size=14)
    d.line((40, 202), (680, 202), dashed=True)
    d.text(40, 222, "Hash map: compute the bucket", anchor="start", size=14)
    d.box(40, 246, 110, 40, "`\"Hamlet\"`", tone="blue", size=14)
    d.arrow((154, 266), (190, 266))
    d.box(194, 246, 120, 40, "`hash % 8`", tone="orange", size=14)
    d.arrow((318, 266), (356, 266))
    for b in range(8):
        d.box(360 + b * 40, 246, 40, 40, f"`{b}`", r=0, tone="yellow" if b == 7 else "gray", size=13)
    d.arrow((660, 290), (660, 312))
    d.box(540, 316, 140, 34, "`\"Shelf 8\"`", tone="green", size=13)
    d.text(380, 333, "1 key comparison in bucket `7`", size=13)
    d.text(360, 364, "Index computed from the key: `O(1)` on average", size=14)
    return d


@diagram(T, "## 2. What Hashing Is")
def hash_function():
    d = D("hash-function", 720, 300, "Three keys, Dune, Emma and Ulysses, go into the toy_hash function, which combines every character. It returns three integers: 2141736, 2163804 and 78645046960. The same key always gives the same integer.")
    d.title("A hash function turns a key into a number")
    keys = ["Dune", "Emma", "Ulysses"]
    vals = ["2141736", "2163804", "78645046960"]
    for i, (k, v) in enumerate(zip(keys, vals)):
        y = 80 + i * 60
        d.box(40, y, 130, 40, f"`\"{k}\"`", tone="blue", size=14)
        d.arrow((174, y + 20), (236, 150 + (i - 1) * 30))
        d.arrow((404, 150 + (i - 1) * 30), (466, y + 20))
        d.box(470, y, 200, 40, f"`{v}`", tone="green", size=14)
    d.box(240, 80, 160, 160, "`toy_hash()`\ncombines\nevery character", tone="orange", size=14)
    d.text(360, 276, "Equal keys always give equal hash values", size=14)
    return d


@diagram(T, "### From Hash to Bucket Index")
def bucket_index():
    d = D("bucket-index", 720, 350, "Each hash value is reduced with remainder by 8 to a bucket index from 0 to 7. Dune and Ulysses both give 0, Emma gives 4 and Hamlet gives 7. Two keys in bucket 0 is a collision.")
    d.title("`%` folds a big number into a bucket")
    rows = [("Dune", "2141736", 0), ("Ulysses", "78645046960", 0), ("Emma", "2163804", 4), ("Hamlet", "2154234663", 7)]
    bx, bw, bh, by = 520, 90, 30, 62
    for b in range(8):
        d.box(bx, by + b * bh, bw, bh, None, r=0, tone="yellow" if b == 0 else ("blue" if b in (4, 7) else "gray"))
        d.text(bx - 12, by + b * bh + bh / 2, f"`{b}`", anchor="end", size=13)
    d.text(bx + bw / 2, by + bh / 2, "`2 keys`", size=12)
    d.text(bx + bw + 14, by + bh / 2, "collision", anchor="start", size=13)
    for i, (k, h, b) in enumerate(rows):
        y = 92 + i * 54
        d.text(40, y, f"`\"{k}\"`", anchor="start", size=14)
        d.text(40, y + 20, f"`{h} % 8 = {b}`", anchor="start", size=13)
        d.arrow((230, y + 10), (bx - 36, by + b * bh + bh / 2))
    d.text(360, 330, "`hash % size` always lands in `0` to `size - 1`", size=14)
    return d


@diagram(T, "## 3. Collisions and Chaining")
def chaining():
    d = D("chaining", 720, 360, "A table of 8 buckets using chaining. Bucket 0 holds a chain of two pairs, Dune 12 then Ulysses 27. Bucket 3 holds Jaws, bucket 4 holds Emma, and bucket 7 holds Hamlet then Kim. To get Ulysses, hash to bucket 0, compare with Dune, which does not match, then with Ulysses, which does, and return 27.")
    d.title("Chaining: each bucket keeps a small list")
    bx, bh, by = 110, 34, 60
    chains = {0: [("Dune", 12), ("Ulysses", 27)], 3: [("Jaws", 4)], 4: [("Emma", 3)], 7: [("Hamlet", 8), ("Kim", 15)]}
    for b in range(8):
        y = by + b * bh
        d.box(bx, y, 50, bh, None, r=0, tone="yellow" if b == 0 else "purple")
        d.text(bx - 12, y + bh / 2, f"`{b}`", anchor="end", size=13)
        for j, (k, v) in enumerate(chains.get(b, [])):
            nx = 190 + j * 150
            tone = "blue"
            if b == 0:
                tone = "gray" if j == 0 else "green"
            d.box(nx, y + 4, 130, bh - 8, f"`(\"{k}\", {v})`", tone=tone, size=12)
            d.arrow((nx - 26 if j == 0 else nx - 16, y + bh / 2), (nx - 4, y + bh / 2))
    d.text(510, 92, "`get(\"Ulysses\")`", anchor="start", size=14)
    d.text(510, 122, "1. hash: bucket `0`", anchor="start", size=13)
    d.text(510, 148, "2. check each pair", anchor="start", size=13)
    d.text(510, 174, "3. match: return `27`", anchor="start", size=13)
    d.text(510, 260, "A long chain is slow:\nworst case `O(n)`", anchor="start", size=13)
    return d


@diagram(T, "### Open Addressing")
def probing():
    d = D("probing", 720, 380, "Linear probing in a table of 8 slots. Kim hashes to slot 7, which Hamlet holds, so it tries slot 0, Dune, and slot 1, Ulysses, wrapping round the end, and lands in free slot 2 on the fourth try. A table below lists each key's wanted slot and the slot it got: only Ulysses and Kim moved.")
    d.title("Open addressing: try the next slot")
    final = ["Dune", "Ulysses", "Kim", "Jaws", "Emma", None, None, "Hamlet"]
    x0, cw = 40, 80
    for i, k in enumerate(final):
        x = x0 + i * cw
        d.text(x + cw / 2, 68, f"`{i}`", size=13)
        tone = "yellow" if k == "Kim" else ("gray" if k is None else "blue")
        d.box(x, 82, cw, 44, k, r=0, tone=tone, size=13)
    tries = {7: "1. taken", 0: "2. taken", 1: "3. taken", 2: "4. free"}
    for slot, label in tries.items():
        d.text(x0 + slot * cw + cw / 2, 144, label, size=13)
    d.arrow((x0 + 7 * cw + cw / 2, 160), (x0 + 7 * cw + cw / 2, 180), (x0 + cw / 2, 180), (x0 + cw / 2, 162))
    d.text(360, 196, "`\"Kim\"` wraps round the end", size=13)
    keys = ["Dune", "Emma", "Ulysses", "Hamlet", "Kim", "Jaws"]
    wants = [0, 4, 0, 7, 7, 3]
    lands = [0, 4, 1, 7, 2, 3]
    rows = [["key"] + keys, ["wants"] + [f"`{w}`" for w in wants], ["gets"] + [f"`{g}`" for g in lands]]
    tones = {(r, 0): "gray" for r in range(3)}
    for c in range(1, 7):
        tones[(0, c)] = "blue"
        tones[(1, c)] = "gray"
        moved = wants[c - 1] != lands[c - 1]
        tones[(2, c)] = ("yellow" if keys[c - 1] == "Kim" else "orange") if moved else "green"
    d.grid(45, 228, rows, 90, 34, size=13, tones=tones)
    d.text(360, 350, "Orange and yellow keys did not get the slot they wanted", size=13)
    return d


@diagram(T, "## 4. Load Factor and Resizing")
def resize():
    d = D("resize", 720, 370, "Resizing a table of 8 buckets holding 6 keys, a load factor of 0.75, into 16 buckets. Every key is rehashed: Dune moves from 0 to 8, Ulysses stays in 0, Jaws stays in 3, Emma moves from 4 to 12, Hamlet stays in 7 and Kim moves from 7 to 15. The two collisions split apart and the load drops to 0.375.")
    d.title("Too full: double the table and rehash")
    top = {0: "D U", 3: "J", 4: "E", 7: "H K"}
    x0, cw = 140, 60
    for b in range(8):
        x = x0 + b * cw
        d.text(x + cw / 2, 64, f"`{b}`", size=12)
        v = top.get(b)
        tone = "yellow" if v and " " in v else ("blue" if v else "gray")
        d.box(x, 76, cw, 40, f"`{v}`" if v else None, r=0, tone=tone, size=13)
    d.text(x0 - 14, 96, "`8` buckets", anchor="end", size=13)
    d.text(x0 + 8 * cw + 14, 96, "load `0.75`", anchor="start", size=13)
    bottom = {0: "U", 3: "J", 7: "H", 8: "D", 12: "E", 15: "K"}
    x1, cw2 = 56, 38
    for b in range(16):
        x = x1 + b * cw2
        v = bottom.get(b)
        d.box(x, 206, cw2, 40, f"`{v}`" if v else None, r=0, tone="green" if v else "gray", size=13)
        d.text(x + cw2 / 2, 260, f"`{b}`", size=12)
    moves = [(0, 8, -10), (0, 0, 10), (3, 3, 0), (4, 12, 0), (7, 7, -10), (7, 15, 10)]
    for a, b, off in moves:
        d.arrow((x0 + a * cw + cw / 2 + off, 120), (x1 + b * cw2 + cw2 / 2, 202))
    d.text(360, 292, "`16` buckets, load `0.375`: the collisions split up", size=14)
    d.text(360, 320, "Each key's new bucket is `hash % 16`, so every key is rehashed", size=13)
    d.text(360, 348, "D Dune, U Ulysses, J Jaws, E Emma, H Hamlet, K Kim", size=12)
    return d


@diagram(T, "## 5. Why Keys Must Be Hashable")
def lost_key():
    d = D("lost-key", 720, 320, "The key Dune is stored in bucket 0. If the key could change to Duna, its hash would point to bucket 4, which is empty, so the entry could not be found. Python prevents this by rejecting mutable keys such as lists with TypeError: unhashable type list, and accepting immutable keys such as str, int and tuple.")
    d.title("A key that changes cannot be found")
    x0, cw = 220, 56
    for b in range(8):
        x = x0 + b * cw
        d.text(x + cw / 2, 106, f"`{b}`", size=12)
        tone = "green" if b == 0 else ("red" if b == 4 else "gray")
        d.box(x, 120, cw, 44, "`\"Dune\"`" if b == 0 else None, r=0, tone=tone, size=12)
    d.box(40, 60, 120, 40, "`\"Dune\"`", tone="blue", size=14)
    d.text(100, 116, "stored in `0`", size=13)
    d.arrow((164, 80), (x0 - 4, 132))
    d.text(100, 200, "the key changes", size=13)
    d.box(40, 216, 120, 40, "`\"Duna\"`", tone="red", size=14)
    d.text(100, 272, "looks in `4`", size=13)
    d.arrow((164, 236), (x0 + 4 * cw + cw / 2, 168))
    d.text(x0 + 5 * cw + 6, 184, "empty: entry not found", anchor="start", size=13)
    d.box(470, 52, 230, 36, "`d[[2, 5]]`: TypeError", tone="red", size=13)
    d.text(360, 302, "Keys must be immutable: `str`, `int`, `tuple`, not `list`", size=14)
    return d


@diagram(T, "## 6. Dictionary Operations and Their Cost")
def lookup_steps():
    d = D("lookup-steps", 720, 300, "Two lookups in stock. For mango: hash, go to bucket 2, which holds apple and mango, compare keys, find mango and return 12. For kiwi: hash, go to bucket 0, which is empty, so d[kiwi] raises KeyError while get returns the default 0. Every step is O(1) on average.")
    d.title("Every key operation: hash, bucket, compare")
    cols = [(24, 120), (174, 96), (300, 110), (440, 130), (600, 100)]
    rows = [(70, ["`\"mango\"`", "`hash()`", "bucket `2`", "`apple`? no\n`mango`? yes", "`12`"],
             ["blue", "orange", "orange", "orange", "green"]),
            (168, ["`\"kiwi\"`", "`hash()`", "bucket `0`", "empty", "`KeyError`"],
             ["blue", "orange", "orange", "orange", "red"])]
    for y, labels, tones in rows:
        for (x, w), lab, tone in zip(cols, labels, tones):
            d.box(x, y, w, 52, lab, tone=tone, size=13)
        for (x, w), (nx, _) in zip(cols, cols[1:]):
            d.arrow((x + w + 4, y + 26), (nx - 4, y + 26))
    d.text(360, 246, "`stock.get(\"kiwi\", 0)` returns `0` instead of raising", size=13)
    d.text(360, 276, "Each step is `O(1)`, so lookup, insert and delete are `O(1)` on average", size=13)
    return d


def _lens(cx, cy, r, dx):
    h = math.sqrt(r * r - dx * dx)
    return f"M{cx},{cy - h:.1f} A{r},{r} 0 0,1 {cx},{cy + h:.1f} A{r},{r} 0 0,1 {cx},{cy - h:.1f} Z"


def _ring(cx, cy, r):
    return f"M{cx - r},{cy} a{r},{r} 0 1,0 {2 * r},0 a{r},{r} 0 1,0 {-2 * r},0"


@diagram(T, "## 7. Sets and Set Algebra")
def venn():
    d = D("venn", 720, 370, "Left: two club membership sets drawn as overlapping circles. Chess only has Asha and Ben, both clubs have Chen and Dev, drama only has Eva. Right: four small diagrams with the result shaded. Union a or b is everyone. Intersection a and b is Chen and Dev. Difference a minus b is Asha and Ben. Symmetric difference is Asha, Ben and Eva.")
    d.title("Set algebra with two clubs")
    cx, cy, r, dx = 160, 200, 92, 52
    d.circle(cx - dx, cy, r, tone="blue")
    d.circle(cx + dx, cy, r, tone="purple")
    d.path(_lens(cx, cy, r, dx), tone="yellow")
    d.path(_ring(cx - dx, cy, r))
    d.path(_ring(cx + dx, cy, r))
    d.text(cx - dx - 20, 94, "`chess`", size=14)
    d.text(cx + dx + 20, 94, "`drama`", size=14)
    d.text(cx - dx - 36, cy, "Asha\nBen", size=13, lh=22)
    d.text(cx, cy, "Chen\nDev", size=13, lh=22)
    d.text(cx + dx + 36, cy, "Eva", size=13)
    d.line((330, 60), (330, 350), dashed=True)
    small = [(450, 120, "`a | b`  union", "Asha Ben Chen Dev Eva", "union"),
             (620, 120, "`a & b`  both", "Chen Dev", "inter"),
             (450, 280, "`a - b`  a only", "Asha Ben", "diff"),
             (620, 280, "`a ^ b`  one only", "Asha Ben Eva", "sym")]
    sr, sdx = 34, 20
    for sx, sy, label, result, kind in small:
        left_t = "green" if kind in ("union", "diff", "sym") else "gray"
        right_t = "green" if kind in ("union", "sym") else "gray"
        d.circle(sx - sdx, sy, sr, tone=left_t)
        d.circle(sx + sdx, sy, sr, tone=right_t)
        if kind == "inter":
            d.path(_lens(sx, sy, sr, sdx), tone="green")
        elif kind == "diff":
            d.path(_lens(sx, sy, sr, sdx), tone="gray")
        elif kind == "sym":
            d.path(_lens(sx, sy, sr, sdx), paper=True)
        elif kind == "union":
            d.path(_lens(sx, sy, sr, sdx), tone="green")
        d.path(_ring(sx - sdx, sy, sr))
        d.path(_ring(sx + sdx, sy, sr))
        d.text(sx, sy - 50, label, size=13)
        d.text(sx, sy + 50, result, size=11)
    return d


@diagram(T, "## 8. Counter and defaultdict")
def counter_tally():
    d = D("counter-tally", 720, 320, "Six survey answers, tea, coffee, tea, juice, tea, coffee, go into Counter, which builds a count for each drink: tea 3, coffee 2, juice 1, drawn as bars. most_common(2) returns tea 3 and coffee 2, and a missing key such as water counts as 0.")
    d.title("`Counter` turns a list into counts")
    votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"]
    x0, cw = 90, 80
    for i, v in enumerate(votes):
        d.box(x0 + i * cw, 64, cw, 38, f"`{v}`", r=0, tone="blue", size=13)
    d.arrow((330, 106), (330, 136))
    d.text(346, 121, "`Counter(votes)`", anchor="start", size=13)
    counts = [("tea", 3), ("coffee", 2), ("juice", 1)]
    for i, (k, n) in enumerate(counts):
        y = 146 + i * 42
        d.text(160, y + 16, f"`{k}`", anchor="end", size=14)
        d.box(170, y, n * 80, 32, None, r=2, tone="yellow" if i == 0 else "green")
        d.text(170 + n * 80 + 12, y + 16, f"`{n}`", anchor="start", size=14)
    d.text(560, 170, "`most_common(2)`", size=14)
    d.text(560, 196, "`[('tea', 3), ('coffee', 2)]`", size=13)
    d.text(360, 296, "`counts[\"water\"]` is `0`: a missing key counts as zero", size=14)
    return d


@diagram(T, "## 9. Pattern: Two Sum")
def two_sum():
    d = D("two-sum", 720, 390, "Two sum on prices 8, 3, 11, 5, 7 with target 12, one row per step. Each step computes need equals 12 minus x and checks the seen dictionary. Steps 0 to 3 find nothing and add x with its index to seen. At step 4, x is 7, need is 5, and 5 is in seen at index 3, so the answer is [3, 4].")
    d.title("Two sum: look for `target - x` in `seen`")
    heads = [(60, "`i`"), (110, "`x`"), (205, "`12 - x`"), (335, "in `seen`?"), (540, "`seen` after this step")]
    for x, h in heads:
        d.text(x, 70, h, size=14)
    nums = [8, 3, 11, 5, 7]
    for k, x in enumerate(nums):
        y = 92 + k * 50
        need = 12 - x
        d.text(60, y + 19, f"`{k}`", size=14)
        d.box(90, y, 40, 38, f"`{x}`", tone="yellow" if k == 4 else "blue", size=14)
        d.box(160, y, 90, 38, f"`{need}`", tone="orange", size=14)
        if k == 4:
            d.box(275, y, 120, 38, "yes: `[3, 4]`", tone="green", size=13)
        else:
            d.text(335, y + 19, "no", size=14)
        shown = k if k == 4 else k + 1
        for j in range(shown):
            tone = "yellow" if (k == 4 and j == 3) else "purple"
            d.box(420 + j * 60, y + 4, 54, 30, f"`{nums[j]}:{j}`", tone=tone, size=12)
    d.text(360, 360, "One pass, `O(1)` lookups: `O(n)` time, `O(n)` space", size=14)
    return d


@diagram(T, "## 10. Pattern: Frequency Counting")
def first_unique():
    d = D("first-unique", 720, 310, "First unique character in swiss. Pass 1 counts the letters: s 3, w 1, i 1. Pass 2 walks the string again from the left: s has count 3, so skip it; w has count 1, so return its index, 1.")
    d.title("Count first, then walk again in order")
    s = "swiss"
    x0, cw = 220, 56
    d.text(x0 - 14, 88, "`\"swiss\"`", anchor="end", size=14)
    for i, ch in enumerate(s):
        d.text(x0 + i * cw + cw / 2, 58, f"`{i}`", size=12)
        d.box(x0 + i * cw, 68, cw, 40, f"`{ch}`", r=0, tone="blue", size=14)
    d.text(x0 - 14, 164, "Pass 1: count", anchor="end", size=13)
    for j, (ch, n) in enumerate([("s", 3), ("w", 1), ("i", 1)]):
        d.box(x0 + j * 90, 146, 78, 36, f"`{ch}`: `{n}`", tone="gray" if n > 1 else "green", size=14)
    d.text(x0 - 14, 244, "Pass 2: find", anchor="end", size=13)
    for i, ch in enumerate(s):
        tone = "red" if i == 0 else ("yellow" if i == 1 else "gray")
        d.box(x0 + i * cw, 224, cw, 40, f"`{ch}`", r=0, tone=tone, size=14)
    d.text(x0 + cw / 2, 280, "`3`: skip", size=12)
    d.text(x0 + cw + cw / 2 + 8, 280, "`1`: found", size=12)
    d.box(530, 224, 160, 40, "return `1`", tone="green", size=14)
    return d


@diagram(T, "## 11. Pattern: Grouping by a Key")
def group_anagrams():
    d = D("group-anagrams", 720, 350, "Grouping anagrams. Each word, eat, tea, tan, ate, nat and bat, is turned into a key by sorting its letters: aet, aet, ant, aet, ant and abt. Words with the same key go into the same list: aet holds eat, tea and ate; ant holds tan and nat; abt holds bat.")
    d.title("Same letters, same key, same group")
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    keys = ["aet", "aet", "ant", "aet", "ant", "abt"]
    gy = {"aet": 80, "ant": 176, "abt": 262}
    groups = {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"], "abt": ["bat"]}
    d.text(80, 56, "word", size=13)
    d.text(210, 56, "sorted key", size=13)
    for i, (w, k) in enumerate(zip(words, keys)):
        y = 70 + i * 42
        d.box(40, y, 80, 34, f"`{w}`", tone="blue", size=14)
        d.arrow((124, y + 17), (166, y + 17))
        d.box(170, y, 80, 34, f"`{k}`", tone="orange", size=14)
        d.arrow((254, y + 17), (376, gy[k] + 17))
    for k, y in gy.items():
        d.box(380, y, 70, 34, f"`{k}`", tone="purple", size=14)
        for j, w in enumerate(groups[k]):
            d.box(470 + j * 72, y, 64, 34, f"`{w}`", tone="green", size=14)
    d.text(360, 330, "`defaultdict(list)`: `groups[key].append(word)`", size=14)
    return d


@diagram(T, "## 12. Pattern: Longest Consecutive Sequence")
def streaks():
    d = D("streaks", 720, 310, "The login days 100, 4, 200, 1, 3, 2, 101 drawn on a number line. Days in the set are blue and missing days are dashed. Only 1, 100 and 200 start a streak, because the day before each is missing. Counting up from each start gives streaks of 4, 2 and 1, so the answer is 4.")
    d.title("Only count up from the start of a streak")
    present = {100, 4, 200, 1, 3, 2, 101}
    starts = {1, 100, 200}
    segments = [(40, list(range(0, 6))), (334, list(range(99, 103))), (540, list(range(199, 202)))]
    cw = 44
    pos = {}
    for sx, days in segments:
        for i, v in enumerate(days):
            x = sx + i * cw
            pos[v] = x
            if v in present:
                d.box(x, 100, cw, 44, f"`{v}`", r=0, tone="yellow" if v in starts else "blue", size=13)
            else:
                d.box(x, 100, cw, 44, f"`{v}`", r=0, dashed=True, size=13)
            if v in starts:
                d.text(x + cw / 2, 84, "start", size=12)
    d.text(316, 122, "...", size=14)
    d.text(522, 122, "...", size=14)
    for a, b, n in ((1, 4, 4), (100, 101, 2), (200, 200, 1)):
        d.hbracket(pos[a] + 4, pos[b] + cw - 4, 150, label=f"`{n}`", size=14)
    d.text(360, 220, "Blue days are skipped as starts: the day before is in the set", size=13)
    d.box(210, 246, 300, 40, "Longest streak `1, 2, 3, 4` = `4`", tone="green", size=14)
    return d


@diagram(T, "## 13. Pattern: Subarray Sum Equals K")
def subarray_k():
    d = D("subarray-k", 720, 400, "Counting subarrays that total 7 in 3, 4, 7, 2, -3, 1, 4, 2. Under each item: the running total, the earlier total needed, total minus 7, and the count so far. The need is found at items 1, 2, 5 and 7, giving count 4. The four runs are 3 4, then 7, then 7 2 -3 1, then 1 4 2.")
    d.title("Running total, and the total we need to have seen")
    nums = [3, 4, 7, 2, -3, 1, 4, 2]
    total = [3, 7, 14, 16, 13, 14, 18, 20]
    need = [-4, 0, 7, 9, 6, 7, 11, 13]
    count = [0, 1, 2, 2, 2, 3, 3, 4]
    found = {1, 2, 5, 7}
    x0, cw = 170, 60
    rows = [("`nums`", 62, nums), ("`total`", 108, total), ("`total - 7`", 154, need), ("`count`", 200, count)]
    for r, (label, y, vals) in enumerate(rows):
        d.text(x0 - 14, y + 17, label, anchor="end", size=14)
        for i, v in enumerate(vals):
            if r == 0:
                tone = "blue"
            elif r == 2:
                tone = "green" if i in found else "gray"
            elif r == 3:
                tone = "yellow" if i == 7 else "gray"
            else:
                tone = "purple"
            d.box(x0 + i * cw, y, cw, 34, f"`{v}`", r=0, tone=tone, size=14)
    d.text(x0 - 14, 276, "runs that total `7`", anchor="end", size=13)
    runs = [(0, 1, 0, "`[3, 4]`"), (2, 2, 0, "`[7]`"), (2, 5, 1, "`[7, 2, -3, 1]`"), (5, 7, 2, "`[1, 4, 2]`")]
    for a, b, track, label in runs:
        y = 252 + track * 32
        d.box(x0 + a * cw + 4, y, (b - a + 1) * cw - 8, 24, label, tone="green", size=12)
    d.text(360, 372, "`count += seen.get(total - k, 0)`: each match is one run ending here", size=13)
    return d


@diagram(T, "## 14. Caching with a Dictionary")
def memo_tree():
    d = D("memo-tree", 720, 400, "The call tree of fib(5). Without a memo it has 15 calls, and fib(3), fib(2) and fib(1) are computed repeatedly. With a memo, fib(5), fib(4), fib(3), fib(2), fib(1) and fib(0) are each computed once, the second calls to fib(1), fib(2) and fib(3) are memo hits that return immediately, and the six dashed calls below the hits never happen.")
    d.title("A memo solves each `fib(n)` once")
    nodes = {
        "a": (360, 76, 5, "solved"), "b": (200, 140, 4, "solved"), "c": (540, 140, 3, "hit"),
        "d": (120, 204, 3, "solved"), "e": (280, 204, 2, "hit"), "f": (480, 204, 2, "skip"), "g": (620, 204, 1, "skip"),
        "h": (70, 268, 2, "solved"), "i": (170, 268, 1, "hit"), "j": (245, 268, 1, "skip"), "k": (315, 268, 0, "skip"),
        "l": (445, 268, 1, "skip"), "m": (515, 268, 0, "skip"), "n": (40, 332, 1, "solved"), "o": (100, 332, 0, "solved"),
    }
    edges = [("a", "b"), ("a", "c"), ("b", "d"), ("b", "e"), ("c", "f"), ("c", "g"), ("d", "h"), ("d", "i"),
             ("e", "j"), ("e", "k"), ("f", "l"), ("f", "m"), ("h", "n"), ("h", "o")]
    r = 22
    for p, q in edges:
        (x1, y1, _, _), (x2, y2, _, st) = nodes[p], nodes[q]
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        d.line((round(x1 + ux * r, 1), round(y1 + uy * r, 1)), (round(x2 - ux * r, 1), round(y2 - uy * r, 1)), dashed=st == "skip")
    tone = {"solved": "blue", "hit": "green", "skip": "gray"}
    for x, y, n, st in nodes.values():
        d.circle(x, y, r, f"`f({n})`", tone=tone[st], size=12)
    for x, st, label in ((310, "solved", "computed once"), (450, "hit", "memo hit"), (570, "skip", "never called")):
        d.circle(x, 336, 10, tone=tone[st])
        d.text(x + 16, 336, label, anchor="start", size=13)
    d.text(360, 378, "Without a memo: `15` calls. With a memo: `9`. For `fib(20)`: `21,891` against `39`", size=13)
    return d
