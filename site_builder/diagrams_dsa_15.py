"""DSA Topic 15 diagrams: tries and union-find."""
import math

from site_builder.diagrams import D, diagram

T = "topic-15-*"


# ------------------------------------------------------------------ helpers
def trim(p, q, r1, r2):
    (x1, y1), (x2, y2) = p, q
    n = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    return (round(x1 + ux * r1, 1), round(y1 + uy * r1, 1)), (round(x2 - ux * r2, 1), round(y2 - uy * r2, 1))


def trie_layout(words):
    """[(path, depth, slot)] for every node; leaves get slots 0, 1, 2...; a parent sits over its children."""
    root, ends = {}, set(words)
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
    out, leaf = [], [0]

    def rec(node, path, depth):
        slots = [rec(node[ch], path + ch, depth + 1) for ch in node]
        if slots:
            slot = sum(slots) / len(slots)
        else:
            slot = leaf[0]
            leaf[0] += 1
        out.append((path, depth, slot))
        return slot

    rec(root, "", 0)
    return out, ends


def draw_trie(d, words, ox, oy, sd, sl, horizontal=False, r=15, tones=None, ring=True,
              skip=(), dashed=(), size=13, ends=None):
    """Draw a trie. sd = gap between depths, sl = gap between leaves. Returns {path: (x, y)}."""
    tones = tones or {}
    nodes, word_ends = trie_layout(words)
    if ends is not None:
        word_ends = set(ends)
    pos = {}
    for path, depth, slot in nodes:
        pos[path] = (ox + depth * sd, oy + slot * sl) if horizontal else (ox + slot * sl, oy + depth * sd)
    for path in pos:
        if path and path not in skip:
            a, b = trim(pos[path[:-1]], pos[path], r, r + (5 if ring and path in word_ends else 0))
            d.line(a, b, dashed=path in dashed)
    for path, (x, y) in pos.items():
        if path in skip:
            continue
        if path in dashed:
            d.shapes.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="dg-red"/>'
                            f'<circle cx="{x}" cy="{y}" r="{r}" class="dg-s" stroke-dasharray="4 4"/>')
            d.text(x, y, f"`{path[-1]}`", size)
            continue
        if ring and path in word_ends:
            d.circle(x, y, r + 5, tone="green")
        if path == "":
            d.circle(x, y, r, tone=tones.get("", "gray"))
        else:
            d.circle(x, y, r, f"`{path[-1]}`", tone=tones.get(path, "purple"), size=size)
    return pos


def ring_legend(d, x, y, text="green ring: a word ends here (`is_end`)"):
    d.circle(x, y, 13, tone="green")
    d.circle(x, y, 8, tone="purple")
    d.text(x + 22, y, text, anchor="start", size=12)


# ------------------------------------------------------------------ tries
@diagram(T, "## 1. Why a Trie")
def why_trie():
    d = D("why-trie", 720, 370, "On the left, a phone search box with car typed, suggesting car, card and care. On the right, two ways to find the words starting with car. A list checks all 8 words, one by one, every time a key is pressed. A trie walks just three letters, c, a, r, and every word below that node is an answer; the branches for cat and for dog and dot are never touched.")
    d.title("Which words start with `car`?")
    d.box(40, 60, 160, 290, None, r=18, tone="gray")
    d.box(56, 82, 128, 32, "`car|`", r=8, tone="blue", size=13)
    for i, w in enumerate(["car", "card", "care"]):
        d.box(56, 124 + i * 32, 128, 28, f"`{w}`", r=3, tone="green", size=12)
    for row in range(3):
        for k in range(7 - row):
            d.box(58 + row * 8 + k * 18, 244 + row * 22, 14, 16, None, r=2)
    d.box(90, 312, 60, 16, None, r=2)
    d.text(240, 72, "A list: check every word", anchor="start", size=14)
    words = ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]
    for i, w in enumerate(words):
        d.box(240 + i * 58, 90, 54, 30, f"`{w}`", r=3, tone="green" if w.startswith("car") else "orange", size=12)
    d.text(240, 140, "`8` checks per key press; more words, more checks", anchor="start", size=12)
    d.text(240, 186, "A trie: walk `3` letters", anchor="start", size=14)
    pos = {"": (262, 250), "c": (322, 250), "a": (382, 250), "r": (442, 250)}
    for a, b in (("", "c"), ("c", "a"), ("a", "r")):
        p, q = trim(pos[a], pos[b], 16, 16)
        d.arrow(p, q)
    d.line(*trim((382, 250), (420, 306), 16, 12))
    d.circle(420, 312, 12, "`t`", tone="gray", size=12)
    d.line(*trim((262, 250), (300, 306), 16, 12))
    d.circle(300, 312, 12, "`d`", tone="gray", size=12)
    d.text(300, 340, "never touched", size=12)
    d.circle(*pos[""], 16, tone="gray")
    for k in "car":
        d.circle(*pos[k], 16, f"`{k}`", tone="yellow", size=13)
    d.line((458, 250), (500, 250))
    d.box(500, 226, 200, 48, "`car card care`\n`careful cart`", r=3, tone="green", size=12)
    d.text(600, 296, "everything below `r`", size=12)
    return d


@diagram(T, "## 2. The Trie Node")
def trie_node():
    d = D("trie-node", 720, 300, "One TrieNode, the node for the prefix ca. Its children dictionary has two entries: the letter r points to the node for car, and the letter t points to the node for cat. Its is_end flag is False because ca is not a stored word. The car and cat nodes have is_end set to True, shown by a green ring.")
    d.title("Inside one `TrieNode`")
    d.circle(90, 166, 18, "`c`", tone="purple")
    d.arrow((110, 166), (196, 166))
    d.text(152, 146, "`'a'`", size=12)
    d.box(200, 70, 260, 196, None, r=6, tone="purple")
    d.text(330, 90, "node for `\"ca\"`", size=13)
    d.text(220, 120, "`children`", anchor="start", size=13)
    d.box(220, 134, 220, 34, "`'r'`  ->", r=3, tone="blue", size=13)
    d.box(220, 174, 220, 34, "`'t'`  ->", r=3, tone="blue", size=13)
    d.text(220, 238, "`is_end = False`", anchor="start", size=13)
    d.arrow((444, 151), (566, 118))
    d.arrow((444, 191), (566, 222))
    for y, k, word in ((110, "r", "car"), (230, "t", "cat")):
        d.circle(590, y, 25, tone="green")
        d.circle(590, y, 19, f"`{k}`", tone="purple")
        d.text(624, y, f"`{word}`", anchor="start", size=13)
    d.text(590, 166, "`is_end = True`", size=12)
    d.text(330, 286, "letters live on the links, words end at green rings", size=12)
    return d


@diagram(T, "## 3. Inserting Words")
def trie_insert():
    d = D("trie-insert", 720, 384, "Three frames of inserting into an empty trie. Insert car: three new nodes c, a, r, and r gets a green ring because a word ends there. Insert cat: c and a are reused, one new node t. Insert cart: c, a and r are reused, one new node t below r. New nodes are orange.")
    d.title("Insert: reuse what exists, add what is new")
    frames = [("car", ["car"], {"c", "ca", "car"}, 3),
              ("cat", ["car", "cat"], {"cat"}, 1),
              ("cart", ["car", "cat", "cart"], {"cart"}, 1)]
    for i, (w, words, new, n) in enumerate(frames):
        cx = 120 + i * 240
        d.text(cx, 66, f"insert `{w}`", size=14)
        nodes, _ = trie_layout(words)
        width = max(s for _, _, s in nodes)
        tones = {p: ("orange" if p in new else "purple") for p, _, _ in nodes}
        draw_trie(d, words, cx - width * 30, 96, 46, 60, tones=tones)
        d.text(cx, 334, f"`{n}` new node{'s' if n > 1 else ''}", size=13)
    d.text(20, 366, "orange: new", anchor="start", size=12)
    ring_legend(d, 180, 366)
    return d


@diagram(T, "## 4. Searching for Words and Prefixes")
def trie_search():
    d = D("trie-search", 720, 372, "Three walks in the trie of car, cat and cart. search car: the walk reaches r, which has a green ring, so the answer is True. search ca: the walk reaches a, but no word ends there, so the answer is False, although starts_with ca is True. search cap: a has no child p, so the walk fails and both answers are False.")
    d.title("Walk the letters, then check `is_end`")
    words = ["car", "cat", "cart"]
    cases = [("car", {"", "c", "ca", "car"}, "green", "`True`: a word ends at `r`"),
             ("ca", {"", "c", "ca"}, "red", "`False`: the walk works,\nbut no word ends at `a`"),
             ("cap", {"", "c", "ca"}, "red", "`False`: no `p` below `a`")]
    for i, (q, walk, tone, note) in enumerate(cases):
        cx = 120 + i * 240
        d.text(cx, 66, f"search `\"{q}\"`", size=14)
        tones = {p: "yellow" for p in walk}
        tones[""] = "yellow"
        pos = draw_trie(d, words, cx - 30, 92, 44, 60, tones=tones)
        if q == "cap":
            x, y = pos["ca"]
            px, py = x - 84, y + 36
            d.line(*trim((x, y), (px, py), 15, 15), dashed=True)
            d.shapes.append(f'<circle cx="{px}" cy="{py}" r="15" class="dg-red"/>'
                            f'<circle cx="{px}" cy="{py}" r="15" class="dg-s" stroke-dasharray="4 4"/>')
            d.text(px, py, "`p`", 13)
        d.box(cx - 104, 302, 208, 52, None, r=3, tone=tone)
        d.text(cx, 328, note, size=12, lh=18)
    return d


SHOP = ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]


@diagram(T, "## 5. Autocomplete")
def autocomplete():
    d = D("autocomplete", 720, 370, "The trie of car, card, care, careful, cart, cat, dog and dot, drawn from left to right. Typing car walks the yellow path c, a, r. A depth-first search below r collects every green-ringed word in alphabetical order: car, card, care, careful, cart. The branches for cat and for dog and dot are never visited.")
    d.title("Autocomplete: walk the prefix, then DFS below it")
    nodes, _ = trie_layout(SHOP)
    under = {p for p, _, _ in nodes if p.startswith("car")}
    tones = {p: ("yellow" if p in ("", "c", "ca") else "purple" if p in under else "gray") for p, _, _ in nodes}
    tones["car"] = "yellow"
    draw_trie(d, SHOP, 50, 86, 50, 44, horizontal=True, tones=tones, r=15)
    d.text(540, 70, "suggestions, in order", size=13)
    for i, w in enumerate(["car", "card", "care", "careful", "cart"]):
        d.box(470, 86 + i * 36, 120, 30, f"`{w}`", r=3, tone="green", size=12)
        d.text(604, 101 + i * 36, f"`{i + 1}`", anchor="start", size=12)
    d.text(620, 280, "gray: never", size=12)
    d.text(620, 300, "visited", size=12)
    d.text(60, 336, "yellow: the typed prefix", anchor="start", size=12)
    ring_legend(d, 290, 336, "green ring: a whole word")
    return d


@diagram(T, "### Counting words with a prefix")
def prefix_count():
    d = D("prefix-count", 720, 360, "The same trie with a count on every node: how many words pass through it. The c node and the a node below it have count 6, so 6 words start with ca. The r node has 5, the e node 2, and the d node of dog and dot has 2. Answering count_prefix is a walk to the node and one read.")
    d.title("Each node counts the words that pass through it")
    nodes, _ = trie_layout(SHOP)
    counts = {}
    for w in SHOP:
        for i in range(1, len(w) + 1):
            counts[w[:i]] = counts.get(w[:i], 0) + 1
    tones = {p: ("yellow" if p == "ca" else "purple") for p, _, _ in nodes}
    pos = draw_trie(d, SHOP, 50, 86, 58, 44, horizontal=True, tones=tones, r=15, ring=False)
    for p, (x, y) in pos.items():
        if p:
            d.box(x + 4, y - 30, 22, 18, f"`{counts[p]}`", r=4, tone="orange" if p != "ca" else "yellow", size=12)
    d.box(520, 120, 180, 84, None, r=6, tone="green")
    d.text(610, 140, "`count_prefix(\"ca\")`", size=12)
    d.text(610, 164, "walk `c`, `a`", size=12)
    d.text(610, 186, "read `6`", size=13)
    d.text(610, 236, "orange: words below", size=12)
    d.text(610, 256, "this node", size=12)
    d.text(360, 340, "`insert` adds `1` to every node on the word's path", size=13)
    return d


@diagram(T, "## 6. Deleting a Word")
def trie_delete():
    d = D("trie-delete", 720, 370, "Three frames of a trie with car, cart and cat. Before: 6 nodes, with green rings at r, the t of cart and the t of cat. Delete car: the r node only loses its ring, because cart still needs it; still 6 nodes. Delete cart: its t node is removed, and then r, which now has no children and no ring; 4 nodes are left.")
    d.title("Delete: clear the flag, prune empty branches")
    words = ["car", "cart", "cat"]
    frames = [("Before", ["car", "cart", "cat"], (), "`6` nodes"),
              ("Delete `car`", ["cart", "cat"], (), "only the flag clears: `6` nodes"),
              ("Delete `cart`", ["cat"], ("car", "cart"), "`r` and `t` pruned: `4` nodes")]
    for i, (head, ends, removed, note) in enumerate(frames):
        cx = 120 + i * 240
        d.text(cx, 66, head, size=14)
        tones = {"car": "yellow"} if i == 1 else {}
        draw_trie(d, words, cx - 30, 96, 48, 60, tones=tones, ends=ends, dashed=removed)
        d.text(cx, 318, note, size=12)
    d.text(20, 350, "red dashed: removed", anchor="start", size=12)
    ring_legend(d, 230, 350)
    return d


@diagram(T, "## 7. The Space Cost of a Trie")
def trie_space():
    d = D("trie-space", 720, 340, "On the left, the five words inter, internal, internet, interview and interval written out in full: 38 letters. On the right, their trie: the shared start i, n, t, e, r is stored once, then it splits into the endings. The trie has only 16 nodes.")
    d.title("Shared starts are stored once")
    words = ["inter", "internal", "internet", "interview", "interval"]
    for r, w in enumerate(words):
        for c, ch in enumerate(w):
            d.box(24 + c * 21, 80 + r * 30, 21, 24, f"`{ch}`", r=0, tone="yellow" if c < 5 else "blue", size=12)
    d.text(118, 246, "`38` letters", size=13)
    nodes, _ = trie_layout(words)
    tones = {p: ("yellow" if 0 < len(p) <= 5 else "purple") for p, _, _ in nodes}
    draw_trie(d, words, 252, 100, 48, 44, horizontal=True, tones=tones, r=14, size=12)
    d.text(460, 262, "`16` nodes, plus the root", size=13)
    d.text(360, 304, "Each node is a Python object with its own dictionary: far more bytes than a letter", size=12)
    return d


@diagram(T, "## 8. Longest Common Prefix and Wildcard Search")
def lcp():
    d = D("lcp", 720, 300, "The trie of flower, flow and flight. Walking from the root, f has one child and l has one child, but below l the path forks into o and i, so the walk stops there. The longest common prefix is fl.")
    d.title("Walk down until the path forks")
    words = ["flower", "flow", "flight"]
    tones = {"": "yellow", "f": "yellow", "fl": "yellow"}
    pos = draw_trie(d, words, 60, 110, 70, 90, horizontal=True, tones=tones, r=16)
    x, y = pos["fl"]
    d.box(x - 150, y + 50, 130, 46, "fork: `2`\nchildren, stop", r=3, tone="red", size=12)
    d.line((x - 10, y + 15), (x - 60, y + 50))
    d.box(560, 100, 140, 50, "answer `\"fl\"`", r=3, tone="green", size=14)
    d.text(630, 186, "also stop where", size=12)
    d.text(630, 206, "a word ends", size=12)
    return d


@diagram(T, "### Wildcard search")
def wildcard():
    d = D("wildcard", 720, 350, "Matching the pattern dot a d in the trie of bad, bed, dad, mad and pad. The dot can be any letter, so the search may try every child of the root. It tries b first, then the fixed letters a and d, and reaches the end of bad: True. Because any() stops at the first match, the d, m and p branches are never tried.")
    d.title("`.ad`: the dot tries the children")
    words = ["bad", "bed", "dad", "mad", "pad"]
    nodes, _ = trie_layout(words)
    tones = {p: "gray" for p, _, _ in nodes}
    tones.update({"": "yellow", "b": "yellow", "ba": "yellow", "bad": "yellow"})
    draw_trie(d, words, 80, 96, 56, 72, tones=tones, r=16)
    d.text(80, 322, "pattern:", anchor="start", size=13)
    for i, (ch, tone) in enumerate(((".", "orange"), ("a", "blue"), ("d", "blue"))):
        d.box(170 + i * 40, 306, 36, 32, f"`{ch}`", r=3, tone=tone, size=13)
    d.text(500, 152, "`.` any child: try `b` first", anchor="start", size=12)
    d.text(500, 208, "`a` one child only", anchor="start", size=12)
    d.text(500, 264, "`d` ends a word: `True`", anchor="start", size=12)
    d.text(500, 306, "gray: never tried,", anchor="start", size=12)
    d.text(500, 326, "`any()` stopped early", anchor="start", size=12)
    return d


# ------------------------------------------------------------------ union-find
GUESTS = ["Asha", "Ben", "Chen", "Dev", "Eva", "Gus"]


@diagram(T, "## 9. Union-Find: Groups That Merge")
def uf_forest():
    d = D("uf-forest", 720, 490, "Four frames of the party. Start: six guests, each the root of their own group, and the parent list is 0 to 5. Asha meets Ben: Asha points to Ben, parent of 0 becomes 1. Chen meets Dev: parent of 2 becomes 3. Ben meets Dev: Ben's root, Ben, points to Dev's root, Dev, so parent of 1 becomes 3. Dev is now the root of a group of four.")
    d.title("Groups as trees, stored in one list")
    frames = [("Start: everyone alone", {}, [0, 1, 2, 3, 4, 5], None),
              ("`union(Asha, Ben)`", {0: 1}, [1, 1, 2, 3, 4, 5], 0),
              ("`union(Chen, Dev)`", {0: 1, 2: 3}, [1, 1, 3, 3, 4, 5], 2),
              ("`union(Ben, Dev)`", {0: 1, 2: 3, 1: 3}, [1, 3, 3, 3, 4, 5], 1)]
    for f, (head, par, arr, changed) in enumerate(frames):
        fx, fy = 20 + (f % 2) * 360, 54 + (f // 2) * 206
        d.text(fx + 170, fy + 10, head, size=13)

        def level(i):
            k = 0
            while i in par:
                i = par[i]
                k += 1
            return k

        pos = {i: (fx + 34 + i * 56, fy + 44 + level(i) * 42) for i in range(6)}
        for i, p in par.items():
            d.arrow(*trim(pos[i], pos[p], 20, 22))
        for i, (x, y) in pos.items():
            d.circle(x, y, 20, f"`{GUESTS[i]}`", tone="green" if i not in par else "purple", size=12)
        for i in range(6):
            x = fx + 34 + i * 56
            d.text(x, fy + 160, f"`{i}`", size=12)
            d.box(x - 20, fy + 170, 40, 26, f"`{arr[i]}`", r=0, tone="orange" if i == changed else "blue", size=12)
    d.text(360, 474, "green: a root (the group's name)   orange: the one entry a union changes", size=12)
    return d


@diagram(T, "## 10. Find with Path Compression")
def path_compression():
    d = D("path-compression", 720, 350, "Before: a chain where 5 points to 4, 4 to 3, down to 0, the root; find of 5 walks 5 steps up. After find of 5 with path compression, every item on the path points straight at 0, so the chain becomes a star and the parent list changes from 0, 0, 1, 2, 3, 4 to all zeros.")
    d.title("`find_root(5)` flattens the path it walks")
    d.text(110, 64, "Before: a chain", size=14)
    for k in range(6):
        y = 96 + k * 44
        if k > 0:
            d.arrow((110, y - 17), (110, y - 26))
        d.circle(110, y, 16, f"`{k}`", tone="yellow" if k == 5 else ("green" if k == 0 else "orange"), size=13)
    d.text(134, 96, "root", anchor="start", size=12)
    d.text(134, 316, "start", anchor="start", size=12)
    d.arrow((210, 160), (370, 160))
    d.text(290, 142, "`find_root(5)`", size=13)
    d.text(290, 180, "`5` steps up", size=12)
    d.text(540, 64, "After: a star", size=14)
    d.circle(540, 104, 18, "`0`", tone="green", size=13)
    for k in range(1, 6):
        x = 420 + (k - 1) * 60
        d.arrow(*trim((x, 200), (540, 104), 17, 20))
        d.circle(x, 200, 17, f"`{k}`", tone="yellow" if k == 5 else "purple", size=13)
    d.text(540, 240, "next `find` of any item: `1` step", size=12)
    x0 = 440
    for i in range(6):
        d.text(x0 + i * 36 + 18, 262, f"`{i}`", size=12)
    for j, arr in enumerate(([0, 0, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0])):
        y = 274 + j * 34
        d.text(x0 - 10, y + 14, "`parent` before" if j == 0 else "after", anchor="end", size=12)
        for i, v in enumerate(arr):
            d.box(x0 + i * 36, y, 36, 28, f"`{v}`", r=0, tone="orange" if j == 1 and i >= 2 else "blue", size=12)
    return d


@diagram(T, "## 11. Union by Size")
def union_size():
    d = D("union-size", 720, 350, "Two groups: item 0 alone, size 1, and root 2 with children 3 and 4, size 3. Right: the small root 0 goes under the big root 2, and the tree stays 1 level deep. Wrong: the big root 2 goes under 0, and items 3 and 4 are now 2 steps from the root. Repeated, the wrong way builds long chains.")
    d.title("Small group under big group")

    def tree(edges_, pos, tones):
        for a, b in edges_:
            d.arrow(*trim(pos[a], pos[b], 17, 19))
        for k, (x, y) in pos.items():
            d.circle(x, y, 17, f"`{k}`", tone=tones.get(k, "purple"), size=13)

    d.text(120, 64, "Before", size=14)
    tree([], {0: (60, 110)}, {0: "green"})
    tree([(3, 2), (4, 2)], {2: (180, 110), 3: (150, 180), 4: (210, 180)}, {2: "green"})
    d.text(60, 222, "size `1`", size=12)
    d.text(180, 222, "size `3`", size=12)
    d.text(380, 64, "Right: `0` under `2`", size=14)
    tree([(0, 2), (3, 2), (4, 2)], {2: (380, 110), 0: (320, 180), 3: (380, 180), 4: (440, 180)}, {2: "green", 0: "orange"})
    d.box(310, 290, 140, 30, "depth `1`", r=3, tone="green", size=13)
    d.text(610, 64, "Wrong: `2` under `0`", size=14)
    tree([(2, 0), (3, 2), (4, 2)], {0: (610, 110), 2: (610, 180), 3: (580, 250), 4: (640, 250)}, {0: "green", 2: "orange"})
    d.box(540, 290, 140, 30, "depth `2`", r=3, tone="red", size=13)
    d.text(360, 338, "`1,000` joins in a row: simple union `999` deep, by size `1` deep", size=12)
    return d


@diagram(T, "## 12. Counting Connected Groups")
def uf_count():
    d = D("uf-count", 720, 360, "Seven office computers, numbered 0 to 6, are joined by cables one at a time. Cables 1 and 2 join 0, 1 and 2. Cables 3, 4 and 5 join 3, 4, 5 and 6. The groups count goes 7, 6, 5, 4, 3, 2. Cable 6, from 2 to 0, joins two computers that are already connected, so the count stays at 2 and the cable closes a loop.")
    d.title("Every successful union: one group fewer")
    pc = {0: (70, 110), 1: (210, 110), 2: (140, 220), 3: (300, 110), 4: (300, 220), 5: (410, 220), 6: (410, 110)}
    cables = [(0, 1), (1, 2), (3, 4), (5, 6), (4, 5), (2, 0)]
    for k, (a, b) in enumerate(cables):
        p, q = trim(pc[a], pc[b], 26, 26)
        d.line(p, q, dashed=k == 5)
        mx, my = (pc[a][0] + pc[b][0]) / 2, (pc[a][1] + pc[b][1]) / 2
        d.circle(mx, my, 11, f"`{k + 1}`", tone="red" if k == 5 else "orange", size=12)
    for k, (x, y) in pc.items():
        d.box(x - 22, y - 16, 44, 30, f"`{k}`", r=3, tone="blue", size=13)
        d.line((x, y + 14), (x, y + 22))
        d.line((x - 12, y + 22), (x + 12, y + 22))
    d.text(240, 290, "badge: the order the cables arrive", size=12)
    d.text(600, 64, "groups after each cable", size=13)
    for k, (a, b) in enumerate(cables):
        y = 80 + k * 38
        ok = k < 5
        d.box(480, y, 70, 30, f"`{a}-{b}`", r=3, tone="orange" if ok else "red", size=12)
        d.text(562, y + 15, "joined" if ok else "already", anchor="start", size=12)
        d.box(650, y, 44, 30, f"`{6 - k if ok else 2}`", r=0, tone="green", size=13)
    d.text(360, 330, "a union that returns `False` = a cable that closes a loop", size=13)
    return d


@diagram(T, "## 13. Cycles and the Redundant Connection")
def redundant():
    d = D("redundant", 720, 350, "The edges 1-2, 2-3, 3-4, 1-4 and 1-5, processed in order. After 1-2 the group is 1 and 2; after 2-3 it is 1, 2, 3; after 3-4 it is 1 to 4. For edge 1-4, find 1 and find 4 give the same root, so 1-4 is the redundant connection that closes the loop. Edge 1-5 is never needed for the answer.")
    d.title("Same root before the union? That edge is extra")
    pos = {1: (90, 110), 2: (230, 110), 3: (230, 250), 4: (90, 250), 5: (40, 180)}
    for a, b in ((1, 2), (2, 3), (3, 4), (1, 5)):
        d.line(*trim(pos[a], pos[b], 22, 22))
    d.line(*trim(pos[1], pos[4], 22, 22), dashed=True)
    for k, (x, y) in pos.items():
        d.circle(x, y, 22, f"`{k}`", tone="purple", size=13)
    d.box(110, 166, 100, 28, "`[1, 4]`", r=3, tone="red", size=12)
    steps = [("[1, 2]", "{1, 2}", "green"), ("[2, 3]", "{1, 2, 3}", "green"),
             ("[3, 4]", "{1, 2, 3, 4}", "green"), ("[1, 4]", "same root: redundant", "red")]
    d.text(330, 66, "edge", size=13)
    d.text(420, 66, "group after the union", anchor="start", size=13)
    for i, (e, g, tone) in enumerate(steps):
        y = 82 + i * 44
        d.box(290, y, 80, 34, f"`{e}`", r=3, tone="orange" if tone == "green" else "red", size=12)
        d.box(420, y, 240, 34, f"`{g}`" if tone == "green" else g, r=3, tone=tone, size=12)
    d.text(475, 280, "return `[1, 4]`; `[1, 5]` is never reached", size=12)
    d.text(475, 306, "undirected graphs only", size=12)
    return d


@diagram(T, "## 14. Kruskal's Minimum Spanning Tree")
def kruskal():
    d = D("kruskal", 720, 390, "Five offices, HQ, Lab, Shop, Depot and Cafe, with seven possible cable routes and their costs. Kruskal's algorithm takes the cheapest first: HQ-Shop 1, Lab-Shop 2, Shop-Cafe 3. It skips HQ-Lab 4, because HQ and Lab are already connected through Shop. It takes Lab-Depot 5, and with 4 cables for 5 offices it stops. Total cost 11; routes costing 6 and 8 are never needed.")
    d.title("Kruskal: cheapest cables first, no loops")
    off = {"HQ": (80, 130), "Lab": (290, 96), "Shop": (190, 240), "Depot": (430, 200), "Cafe": (350, 320)}
    routes = [(1, "HQ", "Shop", "take"), (2, "Lab", "Shop", "take"), (3, "Shop", "Cafe", "take"),
              (4, "HQ", "Lab", "skip"), (5, "Lab", "Depot", "take"), (6, "Depot", "Cafe", "unused"),
              (8, "Shop", "Depot", "unused")]
    tone_of = {"take": "green", "skip": "red", "unused": "gray"}
    for cost, a, b, kind in routes:
        p, q = trim(off[a], off[b], 28, 28)
        d.line(p, q, dashed=kind != "take")
        mx, my = (off[a][0] + off[b][0]) / 2, (off[a][1] + off[b][1]) / 2
        d.box(mx - 12, my - 11, 24, 22, f"`{cost}`", r=6, tone=tone_of[kind], size=13)
    for k, (x, y) in off.items():
        d.circle(x, y, 28, f"`{k}`", tone="purple", size=12)
    d.text(520, 64, "sorted by cost", size=13)
    notes = {"take": "take", "skip": "skip: a loop", "unused": "not needed"}
    for i, (cost, a, b, kind) in enumerate(routes):
        y = 80 + i * 38
        d.box(490, y, 106, 30, f"`{cost}` `{a}-{b}`", r=3, tone=tone_of[kind], size=12)
        d.text(606, y + 15, notes[kind], anchor="start", size=12)
    d.box(490, 352, 200, 30, "total `1+2+3+5 = 11`", r=3, tone="green", size=13)
    return d


@diagram(T, "## 15. Big O of Tries and Union-Find")
def uf_heights():
    d = D("uf-heights", 720, 350, "Eight items joined three ways. With no fixes they can form a chain 7 steps deep. With union by size the tree is at most 3 deep, log2 of 8. With path compression as well, finds flatten the tree until almost every item points straight at the root, so each operation is nearly constant time.")
    d.title("Flatter trees, faster finds")

    def tree(edges_, pos, root):
        for a, b in edges_:
            d.line(*trim(pos[a], pos[b], 13, 13))
        for k, (x, y) in pos.items():
            d.circle(x, y, 13, f"`{k}`", tone="green" if k == root else "purple", size=12)

    d.text(110, 64, "No fixes", size=14)
    tree([(k, k + 1) for k in range(7)], {k: (110, 88 + (7 - k) * 30) for k in range(8)}, 7)
    d.box(160, 190, 110, 28, "depth `7`", r=3, tone="red", size=12)
    d.text(380, 64, "Union by size", size=14)
    pos = {0: (380, 100), 1: (300, 170), 2: (380, 170), 4: (460, 170), 3: (380, 240), 5: (430, 240), 6: (490, 240), 7: (490, 300)}
    tree([(0, 1), (0, 2), (0, 4), (2, 3), (4, 5), (4, 6), (6, 7)], pos, 0)
    d.box(296, 290, 140, 28, "depth `3` = `log2(8)`", r=3, tone="yellow", size=12)
    d.text(610, 64, "Plus compression", size=14)
    star = {0: (610, 110)}
    for k in range(1, 8):
        ang = math.radians(155 - (k - 1) * 130 / 6)
        star[k] = (round(610 + 92 * math.cos(ang), 1), round(110 + 92 * math.sin(ang), 1))
    tree([(0, k) for k in range(1, 8)], star, 0)
    d.box(540, 250, 140, 28, "depth about `1`", r=3, tone="green", size=12)
    d.text(610, 300, "about `O(1)` per operation", size=12)
    return d


@diagram(T, "### Choosing the right tool")
def choose_tool():
    d = D("choose-tool", 720, 400, "A decision chart. If the question is about the start of words, use a trie. If not, and it only asks whether an exact item is present, use a set. If not, and groups only ever merge, use union-find. Otherwise, when you need the path, the distance or links that can be removed, use BFS or DFS from Topic 12.")
    d.title("Trie, set, union-find or BFS?")
    qs = [("About word starts?", "Trie", "prefixes, autocomplete"),
          ("Only: is x present?", "Set", "exact lookup, `O(1)` average"),
          ("Groups only merge?", "Union-find", "same group? how many?")]
    for i, (q, ans, note) in enumerate(qs):
        y = 92 + i * 92
        d.diamond(190, y, 300, 66, q, tone="blue", size=13)
        d.arrow((342, y), (406, y))
        d.text(374, y - 12, "yes", size=12)
        d.box(410, y - 28, 260, 56, None, r=3, tone="green")
        d.text(540, y - 10, ans, size=13)
        d.text(540, y + 12, note, size=12)
        d.arrow((190, y + 34), (190, y + 58) if i < 2 else (190, y + 64))
        d.text(204, y + 46, "no", anchor="start", size=12)
    d.box(70, 342, 240, 46, "BFS or DFS", r=3, tone="green", size=13)
    d.text(330, 356, "paths, distances, or links", anchor="start", size=12)
    d.text(330, 376, "that can also be removed", anchor="start", size=12)
    return d
