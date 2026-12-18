"""DSA Topic 10 diagrams: trees and binary search trees."""
from site_builder.diagrams import BLUE, YELLOW, D, diagram

T = "topic-10-*"
GREEN = "#3f9d5c"

# Heap-style index lists: index i has children 2i+1 and 2i+2, None = no node.
LETTERS = ["A", "B", "C", "D", "E", None, "F"]
NUMS = [4, 9, 2, 3, None, 7, 1]
BST = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, None, None, 13, None]
BST_INDEX = {8: 0, 3: 1, 10: 2, 1: 3, 6: 4, 14: 6, 4: 9, 7: 10, 13: 13, 5: 20}


def layout(vals, cx, y0, w, dy):
    """x, y of every node of a heap-indexed list, each level splitting the width evenly."""
    pos = {}
    for i, v in enumerate(vals):
        if v is None:
            continue
        depth = (i + 1).bit_length() - 1
        k = i + 1 - 2 ** depth
        pos[i] = (cx - w / 2 + (k + 0.5) * w / 2 ** depth, y0 + depth * dy)
    return pos


def btree(d, vals, cx, y0, w, dy=64, r=19, tones=None, size=14):
    """Edges first, then circles on top. tones: {index: tone}. Returns {index: (x, y)}."""
    tones = tones or {}
    pos = layout(vals, cx, y0, w, dy)
    for i in pos:
        if i:
            d.line(pos[(i - 1) // 2], pos[i])
    for i, (x, y) in pos.items():
        d.circle(x, y, r, f"`{vals[i]}`", tone=tones.get(i, "purple"), size=size)
    return pos


def bst_list(with_five=False):
    vals = BST + [None] * 6
    if with_five:
        vals[20] = 5
    return vals


def bst_tones(**by_value):
    """bst_tones(orange=[8, 3], green=[6]) -> {index: tone}."""
    return {BST_INDEX[v]: tone for tone, vs in by_value.items() for v in vs}


@diagram(T, "## 1. What Is a Tree?")
def org_chart():
    d = D("org-chart", 720, 320, "A company org chart drawn as a tree. Meera the CEO is the root at the top. Priya in Engineering and Karan in Sales report to her. Ravi, Sara and Tom report to Priya; Uma and Vik report to Karan. The five people at the bottom have nobody reporting to them, so they are leaves.")
    d.title("An org chart is a tree")
    people = {
        "Meera, CEO": (420, 66, 150, "yellow"),
        "Priya, Eng": (270, 150, 140, "purple"), "Karan, Sales": (570, 150, 156, "purple"),
        "Ravi": (170, 234, 88, "green"), "Sara": (270, 234, 88, "green"), "Tom": (370, 234, 88, "green"),
        "Uma": (520, 234, 88, "green"), "Vik": (620, 234, 88, "green"),
    }
    links = [("Meera, CEO", "Priya, Eng"), ("Meera, CEO", "Karan, Sales"), ("Priya, Eng", "Ravi"),
             ("Priya, Eng", "Sara"), ("Priya, Eng", "Tom"), ("Karan, Sales", "Uma"), ("Karan, Sales", "Vik")]
    h = 36
    for boss, person in links:
        bx, by, _, _ = people[boss]
        px, py, _, _ = people[person]
        mid = (by + h + py) / 2
        d.line((bx, by + h), (bx, mid), (px, mid), (px, py))
    for name, (x, y, w, tone) in people.items():
        d.box(x - w / 2, y, w, h, name, tone=tone, size=14)
    for lvl, y in enumerate((84, 168, 252)):
        d.text(24, y, f"Level {lvl}", anchor="start", size=13)
    d.text(330, 84, "Root", anchor="end", size=14)
    d.text(390, 298, "Leaves (green): nobody reports to them", size=14)
    return d


@diagram(T, "### Folder trees")
def folder_tree():
    d = D("folder-tree", 720, 360, "A folder tree. The drive C: is the root. It holds Users and Windows. Users holds asha, which holds Photos and notes.txt. Photos holds beach.jpg and cat.png, and Windows holds system.dll. The path C:/Users/asha/Photos/beach.jpg is highlighted from the root down to the leaf.")
    d.title("Folders are nodes, files are leaves")
    nodes = {
        "C:": (300, 64, "yellow"), "Users": (220, 120, "yellow"), "Windows": (450, 120, "purple"),
        "asha": (220, 176, "yellow"), "system.dll": (450, 176, "gray"),
        "Photos": (150, 232, "yellow"), "notes.txt": (300, 232, "gray"),
        "beach.jpg": (90, 288, "yellow"), "cat.png": (210, 288, "gray"),
    }
    edges = [("C:", "Users"), ("C:", "Windows"), ("Users", "asha"), ("Windows", "system.dll"),
             ("asha", "Photos"), ("asha", "notes.txt"), ("Photos", "beach.jpg"), ("Photos", "cat.png")]
    for a, b in edges:
        d.line(nodes[a][:2], nodes[b][:2])
    for name, (x, y, tone) in nodes.items():
        d.box(x - 54, y - 16, 108, 32, f"`{name}`", tone=tone, size=14)
    d.box(540, 150, 26, 22, None, r=2, tone="purple")
    d.text(576, 161, "Folder: a node", anchor="start", size=13)
    d.box(540, 188, 26, 22, None, r=2, tone="gray")
    d.text(576, 199, "File: a leaf", anchor="start", size=13)
    d.box(540, 226, 26, 22, None, r=2, tone="yellow")
    d.text(576, 237, "The path", anchor="start", size=13)
    d.text(360, 336, "Path: `C:/Users/asha/Photos/beach.jpg`", size=14)
    return d


@diagram(T, "## 2. Tree Vocabulary")
def tree_vocab():
    d = D("tree-vocab", 720, 380, "A binary tree with root A, children B and C, and leaves D, E, F and G. Depth labels on the left show depth 0 for A, 1 for B and C, and 2 for the leaves. A dashed outline marks the subtree of B, which is B, D and E. C is labelled the parent of F and G. A bracket on the right shows the height is 3. The tree has 7 nodes and 6 edges.")
    d.title("Tree terminology on one tree")
    vals = ["A", "B", "C", "D", "E", "F", "G"]
    tones = {0: "yellow", 3: "green", 4: "green", 5: "green", 6: "green"}
    pos = btree(d, vals, 360, 90, 400, dy=90, r=22, tones=tones, size=15)
    d.box(176, 152, 168, 142, None, dashed=True)
    d.text(176, 138, "Subtree of B", anchor="start", size=13)
    d.text(394, 90, "Root: no parent", anchor="start", size=14)
    d.text(442, 128, "Edge", anchor="start", size=13)
    d.text(494, 180, "Parent of F and G", anchor="start", size=14)
    for lvl in range(3):
        d.text(30, 90 + lvl * 90, f"Depth {lvl}", anchor="start", size=13)
    d.bracket(652, 68, 292, side="right")
    d.text(662, 54, "Height", size=13)
    d.text(684, 180, "`3`", anchor="start", size=14)
    d.hbracket(188, 532, 302, label="Leaves (green): no children", size=13)
    d.text(360, 360, "`7` nodes, `6` edges: always `n - 1` edges", size=14)
    return d


@diagram(T, "## 3. Binary Trees and the TreeNode Class")
def treenode_links():
    d = D("treenode-links", 720, 340, "Each TreeNode drawn as three cells: a left link, the value and a right link. Root points to A. A's links point to B and C. B's links point to D and E. C's left link is None and its right link points to F. D, E and F have None in both links.")
    d.title("Each node: a value and two links")
    nodes = {"A": (360, 80), "B": (200, 170), "C": (520, 170), "D": (110, 260), "E": (290, 260), "F": (610, 260)}
    kids = {"A": ("B", "C"), "B": ("D", "E"), "C": (None, "F")}
    cw, ch = 34, 34
    for name, (x, y) in nodes.items():
        left, right = kids.get(name, (None, None))
        for side, child in ((-1, left), (1, right)):
            cx = x + side * cw
            if child:
                tx, ty = nodes[child]
                d.arrow((cx, y + 6), (tx, ty - ch / 2 - 4))
    for name, (x, y) in nodes.items():
        left, right = kids.get(name, (None, None))
        for side, child in ((-1, left), (1, right)):
            cx = x + side * cw
            d.box(cx - cw / 2, y - ch / 2, cw, ch, None if child else "`None`", r=0, tone="blue" if child else "gray", size=10)
            if child:
                d.disc(cx, y + 2, 4, BLUE)
        d.box(x - cw / 2, y - ch / 2, cw, ch, f"`{name}`", r=0, tone="purple", size=15)
    d.text(250, 80, "`root`", anchor="end", size=15)
    d.arrow((256, 80), (304, 80))
    d.text(360, 318, "Cells: `left`, `val`, `right`. A missing child is `None`", size=14)
    return d


@diagram(T, "### Building a tree from a list")
def build_from_list():
    d = D("build-from-list", 720, 340, "The level-order list A, B, C, D, E, None, F becomes a tree. A takes the next two values, B and C, as its children. B takes D and E. C takes None and F, so C has no left child and F as its right child.")
    d.title("A list in level order becomes a tree")
    vals = ["A", "B", "C", "D", "E", None, "F"]
    x0, cw = 136, 64
    for i, v in enumerate(vals):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=12)
        d.box(x0 + i * cw, 74, cw, 38, "`None`" if v is None else f"`{v}`", r=0,
              tone="gray" if v is None else ("yellow" if i == 0 else "blue"), size=14)
    for k, parent in enumerate("ABC"):
        a = x0 + (1 + 2 * k) * cw + 4
        d.hbracket(a, a + 2 * cw - 8, 118, label=f"Children of {parent}", size=12)
    btree(d, vals, 360, 196, 400, dy=58, r=19, tones={0: "yellow"})
    d.text(600, 236, "Each node takes\nthe next two values", size=13, lh=20)
    d.text(120, 236, "A queue keeps\nthe waiting nodes", size=13, lh=20)
    return d


@diagram(T, "## 4. Depth-First Traversals")
def dfs_orders():
    d = D("dfs-orders", 720, 330, "The same tree three times with the visit order written beside each node. Preorder visits A, B, D, E, C, F. Inorder visits D, B, E, A, C, F. Postorder visits D, E, B, F, C, A.")
    d.title("Three depth-first orders")
    orders = [("Preorder", "node, L, R", "ABDECF"), ("Inorder", "L, node, R", "DBEACF"), ("Postorder", "L, R, node", "DEBFCA")]
    for p, (name, rule, seq) in enumerate(orders):
        cx = 125 + p * 235
        d.text(cx, 64, name, size=15)
        pos = btree(d, LETTERS, cx, 104, 210, dy=60, r=17, size=14)
        for i, (x, y) in pos.items():
            n = seq.index(LETTERS[i]) + 1
            bx = x - 31 if i % 2 else x + 11          # left children: badge on the left, clear of the edge
            d.box(bx, y - 32, 20, 18, f"`{n}`", r=2, tone="yellow", size=12)
        d.text(cx, 270, "`" + " ".join(seq) + "`", size=15)
        d.text(cx, 298, rule, size=13)
    for x in (242, 477):
        d.line((x, 56), (x, 310), dashed=True)
    return d


@diagram(T, "### The Euler tour")
def euler_walk():
    d = D("euler-walk", 720, 370, "A dashed line traces an Euler tour around the outside of the tree, starting at the left of A and ending at its right. Each node is passed three times. A blue dot on its left side marks the preorder visit, a yellow dot below marks the inorder visit, and a green dot on its right marks the postorder visit.")
    d.title("Euler tour: each node is passed three times")
    vals = ["A", "B", "C", "D", "E", None, "F"]
    pos = layout(vals, 300, 92, 400, 88)
    o = 36
    pts, dots = [], []

    def walk(i):
        if i >= len(vals) or vals[i] is None:
            return
        x, y = pos[i]
        pts.append((x - o, y)); dots.append((x - o, y, BLUE))
        walk(2 * i + 1)
        pts.append((x, y + o)); dots.append((x, y + o, YELLOW))
        walk(2 * i + 2)
        pts.append((x + o, y)); dots.append((x + o, y, GREEN))

    walk(0)
    d.arrow(*pts, dashed=True)
    btree(d, vals, 300, 92, 400, dy=88, r=22, size=15)
    for x, y, c in dots:
        d.disc(x, y, 6, c)
    d.text(250, 62, "Start", anchor="end", size=13)
    for k, (c, label) in enumerate(((BLUE, "1st pass: preorder"), (YELLOW, "2nd pass: inorder"), (GREEN, "3rd pass: postorder"))):
        d.disc(522, 120 + k * 42, 7, c)
        d.text(536, 120 + k * 42, label, anchor="start", size=13)
    d.text(360, 344, "Pre `A B D E C F`    In `D B E A C F`    Post `D E B F C A`", size=13)
    return d


@diagram(T, "## 5. Breadth-First Traversal: Level by Level")
def bfs_queue():
    d = D("bfs-queue", 720, 340, "Level order with a queue. The tree A, B, C, D, E, F is drawn on the left. On the right, each round starts with the queue holding exactly one level: first A, then B and C, then D, E and F. Each round empties those nodes into a level list and adds their children to the back of the queue.")
    d.title("A queue reads the tree level by level")
    btree(d, LETTERS, 170, 100, 260, dy=80, r=20)
    d.text(451, 64, "Queue at round start", size=13)
    d.text(612, 64, "Level list", size=13)
    rows = [["A"], ["B", "C"], ["D", "E", "F"]]
    for r, row in enumerate(rows):
        y = 100 + r * 80
        d.text(310, y, f"Level {r}", anchor="start", size=13)
        for j, v in enumerate(row):
            d.box(400 + j * 34, y - 17, 34, 34, f"`{v}`", r=0, tone="yellow" if j == 0 else "blue", size=14)
        d.arrow((512, y), (552, y))
        for j, v in enumerate(row):
            d.box(562 + j * 34, y - 17, 34, 34, f"`{v}`", r=0, tone="green", size=14)
        d.text(400, y + 30, "front", anchor="start", size=11)
    d.text(360, 318, "Children join the back of the queue, behind their whole level", size=13)
    return d


@diagram(T, "## 6. Recursion on Trees")
def depth_returns():
    d = D("depth-returns", 720, 340, "max_depth on the tree 4, 9, 2, 3, 7, 1. Each node shows in green the number its call returns. The empty right child of 9 returns 0. The leaves 3, 7 and 1 return 1. Nodes 9 and 2 return 2, and the root 4 returns 1 plus the bigger of 2 and 2, which is 3.")
    d.title("Answers flow up from the leaves")
    pos = btree(d, NUMS, 330, 90, 440, dy=90, r=22, size=15)
    returns = {0: 3, 1: 2, 2: 2, 3: 1, 5: 1, 6: 1}
    for i, (x, y) in pos.items():
        d.box(x + 18, y - 40, 26, 22, f"`{returns[i]}`", r=2, tone="green", size=13)
    d.line((232, 199), (262, 248), dashed=True)
    d.box(240, 252, 52, 26, "`None`", dashed=True, size=12)
    d.box(296, 230, 26, 22, "`0`", r=2, tone="green", size=13)
    d.box(560, 74, 150, 40, "`1 + max(L, R)`", tone="blue", size=14)
    d.text(635, 132, "Empty tree: `0`", size=13)
    d.text(360, 322, "Each node adds 1 to the deeper of its two children", size=13)
    return d


@diagram(T, "### Mirror a tree")
def mirror():
    d = D("mirror", 720, 300, "Mirroring the tree. Before: 4 has left subtree 9 with child 3, and right subtree 2 with children 7 and 1. After: the subtrees swap sides at every node, so 2 with children 1 and 7 is on the left and 9 with child 3 is on the right.")
    d.title("Mirror: swap left and right everywhere")
    left_side = {1: "orange", 3: "orange", 2: "blue", 5: "blue", 6: "blue"}
    d.text(180, 58, "Before", size=14)
    btree(d, NUMS, 180, 92, 260, dy=72, r=20, tones=left_side)
    after = [4, 2, 9, 1, 7, None, 3]
    d.text(540, 58, "After", size=14)
    btree(d, after, 540, 92, 260, dy=72, r=20, tones={2: "orange", 6: "orange", 1: "blue", 3: "blue", 4: "blue"})
    d.line((360, 70), (360, 250), dashed=True)
    d.text(360, 280, "`node.left, node.right = mirror(node.right), mirror(node.left)`", size=13)
    return d


@diagram(T, "## 7. Balanced and Skewed Trees")
def balanced_skewed():
    d = D("balanced-skewed", 720, 400, "The values 1 to 7 in two shapes. Inserted as 4, 2, 6, 1, 3, 5, 7 they form a balanced tree of height 3. Inserted as 1 to 7 in order, each node becomes the right child of the last, a skewed chain of height 7. A million nodes would need about 20 levels balanced, but a million levels skewed.")
    d.title("Same 7 values, two shapes")
    d.text(180, 64, "Insert `4 2 6 1 3 5 7`", size=14)
    btree(d, [4, 2, 6, 1, 3, 5, 7], 180, 104, 280, dy=78, r=20, tones={0: "green"})
    d.text(180, 304, "Height `3`", size=15)
    d.text(180, 332, "A million nodes: `20` levels", size=13)
    chain = [(400 + k * 44, 80 + k * 44) for k in range(7)]
    d.line(*chain)
    for k, (x, y) in enumerate(chain):
        d.circle(x, y, 18, f"`{k + 1}`", tone="red" if k == 6 else "purple", size=14)
    d.text(570, 64, "Insert `1 2 3 4 5 6 7`", size=14)
    d.text(470, 304, "Height `7`", size=15)
    d.text(470, 332, "A million nodes:", size=13)
    d.text(470, 354, "a million levels", size=13)
    return d


@diagram(T, "## 8. The Binary Search Tree Property")
def bst_property():
    d = D("bst-property", 720, 370, "A binary search tree with root 8. Everything in the left subtree, 3, 1, 6, 4 and 7, is smaller than 8 and drawn in blue. Everything in the right subtree, 10, 14 and 13, is bigger than 8 and drawn in green. The same rule holds again at every node.")
    d.title("Left is smaller, right is bigger")
    tones = bst_tones(yellow=[8], blue=[3, 1, 6, 4, 7], green=[10, 14, 13])
    btree(d, BST, 360, 90, 520, dy=70, tones=tones)
    d.box(140, 134, 214, 192, None, dashed=True)
    d.box(462, 134, 128, 192, None, dashed=True)
    d.text(247, 346, "All smaller than `8`", size=14)
    d.text(526, 346, "All bigger than `8`", size=14)
    d.text(394, 82, "The rule holds at", anchor="start", size=13)
    d.text(394, 102, "every node", anchor="start", size=13)
    return d


@diagram(T, "## 9. Searching and Inserting in a BST")
def bst_search():
    d = D("bst-search", 720, 360, "Searching the BST for 6. At 8, 6 is smaller, so go left. At 3, 6 is bigger, so go right. The next node is 6: found in 3 steps. The other subtrees are never looked at.")
    d.title("Search for `6`: one path down")
    tones = bst_tones(orange=[8, 3], green=[6])
    btree(d, BST, 360, 90, 520, dy=70, tones=tones)
    d.text(394, 90, "`6 < 8`: go left", anchor="start", size=14)
    d.text(204, 160, "`6 > 3`: go right", anchor="end", size=14)
    d.text(326, 230, "Found in `3` steps", anchor="start", size=14)
    d.text(360, 344, "Each step throws away one whole subtree: `O(h)`", size=14)
    return d


@diagram(T, "### Inserting a value")
def bst_insert():
    d = D("bst-insert", 720, 390, "Inserting 5 into the BST. 5 is smaller than 8, go left. 5 is bigger than 3, go right. 5 is smaller than 6, go left. 5 is bigger than 4, and 4 has no right child, so 5 becomes the new right child of 4. No other node moves.")
    d.title("Insert `5`: walk down, fill the empty spot")
    tones = bst_tones(orange=[8, 3, 6, 4], yellow=[5])
    btree(d, bst_list(True), 360, 84, 520, dy=66, r=18, tones=tones)
    d.text(394, 84, "`5 < 8`: left", anchor="start", size=14)
    d.text(204, 150, "`5 > 3`: right", anchor="end", size=14)
    d.text(328, 216, "`5 < 6`: left", anchor="start", size=14)
    d.text(236, 282, "`5 > 4`: right is empty", anchor="end", size=14)
    d.text(308, 348, "New leaf", anchor="start", size=14)
    return d


@diagram(T, "## 10. Inorder of a BST Is Sorted")
def inorder_sorted():
    d = D("inorder-sorted", 720, 384, "The BST drawn so that each node sits above its place in sorted order. Dashed lines drop from every node to a row below, which reads 1, 3, 4, 5, 6, 7, 8, 10, 13, 14 from left to right: the inorder traversal, in sorted order.")
    d.title("Projected onto a line, a BST is sorted")
    order = [1, 3, 4, 5, 6, 7, 8, 10, 13, 14]
    depth = {8: 0, 3: 1, 10: 1, 1: 2, 6: 2, 14: 2, 4: 3, 7: 3, 13: 3, 5: 4}
    parent = {3: 8, 10: 8, 1: 3, 6: 3, 14: 10, 4: 6, 7: 6, 13: 14, 5: 4}
    xy = {v: (63 + i * 66, 76 + depth[v] * 52) for i, v in enumerate(order)}
    for v, (x, y) in xy.items():
        d.line((x, y + 17), (x, 314), dashed=True)
    for c, p in parent.items():
        d.line(xy[p], xy[c])
    for v, (x, y) in xy.items():
        d.circle(x, y, 17, f"`{v}`", tone="yellow" if v == 8 else "purple", size=13)
    for i, v in enumerate(order):
        d.box(63 + i * 66 - 26, 316, 52, 36, f"`{v}`", r=0, tone="green", size=14)
    d.text(360, 368, "Left subtree, then the node, then the right subtree", size=13)
    return d


@diagram(T, "## 11. Deleting from a BST")
def bst_delete_simple():
    d = D("bst-delete-simple", 720, 390, "The two simple delete cases. Case 1: 7 is a leaf under 6, so it is removed and 6 keeps only its left child 4. Case 2: 14 has one child, 13, so 13 moves up and becomes the right child of 10.")
    d.title("Delete a leaf, or a node with one child")
    # case 1
    d.line((110, 84), (70, 148)); d.line((110, 84), (150, 148))
    d.circle(110, 84, 19, "`6`", tone="purple", size=14)
    d.circle(70, 148, 19, "`4`", tone="purple", size=14)
    d.circle(150, 148, 19, "`7`", tone="red", size=14)
    d.arrow((196, 116), (250, 116))
    d.line((320, 84), (280, 148))
    d.circle(320, 84, 19, "`6`", tone="purple", size=14)
    d.circle(280, 148, 19, "`4`", tone="purple", size=14)
    d.text(560, 100, "Case 1: a leaf", size=15)
    d.text(560, 128, "Parent link becomes `None`", size=13)
    d.line((30, 196), (690, 196), dashed=True)
    # case 2
    d.line((110, 228), (150, 290), (110, 352))
    d.circle(110, 228, 19, "`10`", tone="purple", size=14)
    d.circle(150, 290, 19, "`14`", tone="red", size=14)
    d.circle(110, 352, 19, "`13`", tone="yellow", size=14)
    d.arrow((196, 290), (250, 290))
    d.line((320, 228), (360, 290))
    d.circle(320, 228, 19, "`10`", tone="purple", size=14)
    d.circle(360, 290, 19, "`13`", tone="yellow", size=14)
    d.text(560, 274, "Case 2: one child", size=15)
    d.text(560, 302, "The child takes its place", size=13)
    return d


@diagram(T, "### Two children: use the successor")
def bst_delete_two():
    d = D("bst-delete-two", 720, 370, "Deleting 3, which has two children, in three frames. Frame 1: find the successor by going right once to 6, then left to 4. Frame 2: copy 4 into the node that held 3. Frame 3: delete the old 4, a leaf. The tree now reads 1, 4, 6, 8, 10, 13 in order.")
    d.title("Delete `3`: copy the successor up")
    base = [8, 3, 10, 1, 6, None, 13, None, None, 4]
    frames = [
        ("1. Find successor", base, {1: "red", 4: "orange", 9: "yellow"}, "Right once, then left: `4`"),
        ("2. Copy `4` up", [8, 4, 10, 1, 6, None, 13, None, None, 4], {1: "yellow", 9: "red"}, "Two copies of `4` for now"),
        ("3. Delete old `4`", [8, 4, 10, 1, 6, None, 13], {1: "green"}, "Old `4` was a leaf: case 1"),
    ]
    for f, (name, vals, tones, note) in enumerate(frames):
        cx = 120 + f * 240
        d.text(cx, 64, name, size=14)
        btree(d, vals, cx, 102, 220, dy=60, r=16, tones=tones, size=13)
        d.text(cx, 306, note, size=13)
    for x in (240, 480):
        d.line((x, 52), (x, 318), dashed=True)
    d.text(360, 348, "Inorder is still sorted: `1 4 6 8 10 13`", size=14)
    return d


@diagram(T, "## 12. Validating a BST")
def validate_bounds():
    d = D("validate-bounds", 720, 350, "The trap tree 10, 5, 15, 6, 20 with the allowed range written beside each node. The root allows anything. 5 must be under 10. 15 must be above 10. 6 is the left child of 15, so it must be between 10 and 15, but 6 is less than 10, so it is shown in red and the tree is not a valid BST. 20 must be above 15.")
    d.title("Pass the allowed range down")
    vals = [10, 5, 15, None, None, 6, 20]
    btree(d, vals, 300, 92, 400, dy=90, r=22, tones={0: "green", 1: "green", 2: "green", 5: "red", 6: "green"}, size=15)
    d.text(332, 92, "`(-inf, inf)`", anchor="start", size=14)
    d.text(168, 182, "`(-inf, 10)`", anchor="end", size=14)
    d.text(432, 182, "`(10, inf)`", anchor="start", size=14)
    d.text(318, 272, "`(10, 15)`", anchor="end", size=14)
    d.text(482, 272, "`(15, inf)`", anchor="start", size=14)
    d.box(520, 66, 190, 76, "Go left: `high` = node\nGo right: `low` = node", tone="blue", size=13)
    d.text(360, 326, "`6` is below `15` but it is in the right subtree of `10`: invalid", size=13)
    return d


@diagram(T, "## 13. Lowest Common Ancestor in a BST")
def lca_bst():
    d = D("lca-bst", 720, 370, "Finding the lowest common ancestor of 4 and 7 in the BST. At 8, both are smaller, so go left. At 3, both are bigger, so go right. At 6, 4 is smaller and 7 is bigger, so they split here: 6 is the lowest common ancestor.")
    d.title("LCA of `4` and `7`: follow until they split")
    tones = bst_tones(orange=[8, 3], green=[6], yellow=[4, 7])
    btree(d, BST, 360, 90, 520, dy=70, tones=tones)
    d.text(394, 90, "Both `< 8`: go left", anchor="start", size=14)
    d.text(204, 160, "Both `> 3`: go right", anchor="end", size=14)
    d.text(326, 230, "They split: LCA = `6`", anchor="start", size=14)
    d.text(360, 350, "Walks one path, so `O(h)` time and `O(1)` space", size=14)
    return d


@diagram(T, "## 14. Path Sum")
def path_sum():
    d = D("path-sum", 720, 380, "Path sum with target 22. The remaining amount is passed down: 22 minus 5 leaves 17, minus 4 leaves 13, minus 11 leaves 2, and minus 2 leaves 0 at a leaf, so the green path 5, 4, 11, 2 adds up to 22.")
    d.title("Subtract on the way down")
    vals = [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, None, None, 1]
    btree(d, vals, 330, 88, 520, dy=74, tones={0: "green", 1: "green", 3: "green", 8: "green"})
    d.box(580, 64, 130, 40, "Target `22`", tone="blue", size=14)
    d.text(362, 88, "`22 - 5 = 17`", anchor="start", size=14)
    d.text(172, 162, "`17 - 4 = 13`", anchor="end", size=14)
    d.text(108, 236, "`13 - 11 = 2`", anchor="end", size=14)
    d.text(196, 310, "`2 - 2 = 0` at a leaf: found", anchor="start", size=14)
    d.text(360, 360, "Check for `0` only at a leaf", size=14)
    return d


@diagram(T, "## 15. Serialising a Tree as a List")
def serialise():
    d = D("serialise", 720, 320, "Saving the tree A, B, C, D, E, F as the level-order list A, B, C, D, E, None, F, where None marks the missing left child of C. build_tree reads the list and builds the same tree back.")
    d.title("Save as a list, build it back")
    btree(d, LETTERS, 150, 96, 240, dy=70, r=19)
    d.line((201, 183), (183, 224), dashed=True)
    d.box(158, 226, 44, 24, "`None`", dashed=True, size=11)
    vals = ["A", "B", "C", "D", "E", None, "F"]
    x0, cw = 324, 52
    for i, v in enumerate(vals):
        d.text(x0 + i * cw + cw / 2, 138, f"`{i}`", size=12)
        d.box(x0 + i * cw, 148, cw, 40, "`None`" if v is None else f"`{v}`", r=0,
              tone="gray" if v is None else "blue", size=13)
    d.arrow((286, 96), (506, 96), (506, 124))
    d.text(396, 80, "Serialise: level order", size=13)
    d.arrow((560, 194), (560, 256), (300, 256))
    d.text(430, 276, "`build_tree()` builds it back", size=13)
    d.text(360, 306, "`json.dumps` writes `None` as `null`", size=13)
    return d
