"""DSA Topic 12 diagrams: graphs, BFS and DFS."""
import math

from site_builder.diagrams import BLUE, D, diagram

T = "topic-12-*"

METRO_EDGES = [("Bay", "Fort"), ("Bay", "Park"), ("Fort", "Mall"), ("Park", "Mall"),
               ("Park", "Zoo"), ("Mall", "Dock"), ("Zoo", "Dock"), ("Dock", "Hill")]
METRO_GRID = {"Bay": (0, 1), "Fort": (1, 0), "Park": (1, 2), "Mall": (2, 1),
              "Zoo": (2, 3), "Dock": (3, 2), "Hill": (4, 2)}


def layout(grid, x0, y0, sx, sy):
    return {k: (x0 + a * sx, y0 + b * sy) for k, (a, b) in grid.items()}


def trim(p, q, r1, r2):
    """The segment from p to q, cut back by r1 at p and r2 at q (to stop at a circle's edge)."""
    (x1, y1), (x2, y2) = p, q
    n = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    return (round(x1 + ux * r1, 1), round(y1 + uy * r1, 1)), (round(x2 - ux * r2, 1), round(y2 - uy * r2, 1))


def edges(d, pos, pairs, r=22, arrow=False, dashed=False):
    for a, b in pairs:
        p, q = trim(pos[a], pos[b], r, r + (2 if arrow else 0))
        if arrow:
            d.arrow(p, q, dashed=dashed)
        else:
            d.line(p, q, dashed=dashed)


def nodes(d, pos, r=22, tones=None, size=13, default="purple"):
    tones = tones or {}
    for k, (x, y) in pos.items():
        d.circle(x, y, r, f"`{k}`", tone=tones.get(k, default), size=size)


def weight(d, p, q, w, dx=0, dy=0):
    mx, my = (p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy
    d.box(mx - 12, my - 11, 24, 22, f"`{w}`", r=6, size=13, tone="gray")


def badge(d, x, y, label, tone="orange"):
    d.circle(x, y, 11, f"`{label}`", tone=tone, size=12)


@diagram(T, "## 1. What Is a Graph")
def metro_graph():
    d = D("metro-graph", 720, 390, "On the left, a metro map with seven stations: Bay, Fort, Park, Mall, Zoo, Dock and Hill, joined by tracks. On the right, the same map as a graph: each station is a circle, called a vertex, and each track is a line, called an edge. The graph keeps only which station connects to which: 7 vertices and 8 edges.")
    d.title("A metro map is a graph")
    d.text(170, 66, "Metro map", size=15)
    d.text(560, 66, "Graph", size=15)
    m = {"Bay": (60, 200), "Fort": (140, 120), "Mall": (220, 120), "Dock": (280, 220),
         "Hill": (280, 300), "Park": (140, 200), "Zoo": (140, 290)}
    d.line(m["Bay"], (60, 120), m["Fort"], m["Mall"], (280, 180), m["Dock"], m["Hill"])
    d.line(m["Bay"], m["Park"], m["Zoo"], (210, 290), m["Dock"])
    d.line(m["Park"], m["Mall"], dashed=True)
    for x, y in m.values():
        d.disc(x, y, 8, BLUE)
    d.text(44, 200, "Bay", anchor="end", size=13)
    d.text(140, 98, "Fort", size=13)
    d.text(220, 98, "Mall", size=13)
    d.text(298, 220, "Dock", anchor="start", size=13)
    d.text(298, 300, "Hill", anchor="start", size=13)
    d.text(154, 218, "Park", anchor="start", size=13)
    d.text(124, 290, "Zoo", anchor="end", size=13)
    d.text(170, 340, "real shape, curves, colours", size=12)
    d.arrow((340, 210), (392, 210))
    d.text(366, 176, "keep the\nlinks", size=12, lh=16)
    pos = layout(METRO_GRID, 420, 110, 64, 62)
    edges(d, pos, METRO_EDGES)
    nodes(d, pos)
    d.circle(436, 336, 11, tone="purple")
    d.text(456, 336, "vertex = a station", anchor="start", size=12)
    d.line((424, 364), (448, 364))
    d.text(456, 364, "edge = a track", anchor="start", size=12)
    d.text(620, 350, "`V = 7`, `E = 8`", anchor="start", size=12)
    return d


@diagram(T, "### Directed and weighted graphs")
def graph_kinds():
    d = D("graph-kinds", 720, 310, "Three kinds of graph. Undirected: asha, ben and chen are friends, and each line works both ways. Directed: arrows show who follows whom; asha follows ben, but ben does not follow asha. Weighted: roads between Home, Park and Shop are labelled with minutes, 1, 2 and 4.")
    d.title("Undirected, directed, weighted")
    heads = [("Undirected", "friends: both ways"), ("Directed", "follows: one way"), ("Weighted", "roads: minutes")]
    for i, (h, cap) in enumerate(heads):
        cx = 120 + i * 240
        d.text(cx, 66, h, size=15)
        d.text(cx, 282, cap, size=13)
    tri = lambda cx, a, b, c: {a: (cx, 112), b: (cx - 62, 218), c: (cx + 62, 218)}
    p1 = tri(120, "asha", "ben", "chen")
    edges(d, p1, [("asha", "ben"), ("asha", "chen"), ("ben", "chen")], r=25)
    nodes(d, p1, r=25, size=12, default="blue")
    p2 = tri(360, "asha", "ben", "chen")
    edges(d, p2, [("asha", "ben"), ("asha", "chen"), ("ben", "chen")], r=25, arrow=True)
    nodes(d, p2, r=25, size=12, default="blue")
    p3 = tri(600, "Home", "Park", "Shop")
    edges(d, p3, [("Home", "Park"), ("Home", "Shop"), ("Park", "Shop")], r=25)
    weight(d, p3["Home"], p3["Park"], 1, dx=-14, dy=-6)
    weight(d, p3["Home"], p3["Shop"], 4, dx=14, dy=-6)
    weight(d, p3["Park"], p3["Shop"], 2, dy=12)
    nodes(d, p3, r=25, size=12, default="blue")
    return d


@diagram(T, "## 2. Degree, Path, Cycle and Component")
def graph_vocab():
    d = D("graph-vocab", 720, 320, "Four small graphs. Degree: vertex C touches three edges, so its degree is 3. Path: A, B, C, D are joined one after another, a path of length 3. Cycle: A, B, C, D and back to A. Components: A, B and C are joined to each other and D and E to each other, with no edge between the groups, so there are 2 components.")
    d.title("Four words with one picture each")
    r = 17
    # Degree
    p = {"A": (50, 110), "B": (140, 110), "C": (95, 180), "D": (95, 250)}
    edges(d, p, [("A", "B")], r=r)
    edges(d, p, [("C", "A"), ("C", "B"), ("C", "D")], r=r)
    nodes(d, p, r=r, tones={"C": "yellow"})
    d.text(95, 66, "Degree", size=15)
    d.text(95, 292, "C has degree `3`", size=12)
    # Path
    p = {"A": (230, 100), "B": (310, 140), "C": (230, 190), "D": (310, 240), "E": (230, 260)}
    edges(d, p, [("A", "B"), ("B", "C"), ("C", "D")], r=r, arrow=True)
    edges(d, p, [("C", "E")], r=r, dashed=True)
    nodes(d, p, r=r, tones={"E": "gray"}, default="green")
    d.text(275, 66, "Path", size=15)
    d.text(275, 292, "A, B, C, D: length `3`", size=12)
    # Cycle
    p = {"A": (410, 110), "B": (500, 110), "C": (500, 220), "D": (410, 220)}
    edges(d, p, [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")], r=r, arrow=True)
    nodes(d, p, r=r, default="yellow")
    d.text(455, 66, "Cycle", size=15)
    d.text(455, 292, "A, B, C, D, back to A", size=12)
    # Components
    d.box(560, 86, 140, 96, None, dashed=True, tone="gray")
    d.box(560, 196, 140, 76, None, dashed=True, tone="gray")
    p = {"A": (590, 116), "B": (670, 116), "C": (630, 156), "D": (595, 234), "E": (665, 234)}
    edges(d, p, [("A", "B"), ("A", "C"), ("B", "C"), ("D", "E")], r=r)
    nodes(d, p, r=r)
    d.text(630, 66, "Components", size=15)
    d.text(630, 292, "`2` separate groups", size=12)
    return d


@diagram(T, "## 3. Three Ways to Store a Graph")
def three_ways():
    d = D("three-ways", 720, 420, "One graph with vertices A, B, C and D and edges A-B, A-C, B-C and C-D, stored three ways. The adjacency list maps A to B and C, B to A and C, C to A, B and D, and D to C. The adjacency matrix is a 4 by 4 grid with a 1 for each edge, in both directions; the cell for B and D is 0. The edge list holds the four pairs.")
    d.title("One graph, three ways to store it")
    d.text(150, 66, "The graph", size=15)
    p = {"A": (80, 110), "B": (80, 200), "C": (170, 155), "D": (260, 155)}
    edges(d, p, [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")], r=20)
    nodes(d, p, r=20)
    # adjacency list
    d.text(340, 66, "Adjacency list (a dict)", anchor="start", size=15)
    rows = [("A", "BC"), ("B", "AC"), ("C", "ABD"), ("D", "C")]
    for i, (k, nb) in enumerate(rows):
        y = 86 + i * 40
        d.box(340, y, 44, 32, f"`{k}`", r=3, tone="purple", size=13)
        d.arrow((388, y + 16), (404, y + 16))
        for j, v in enumerate(nb):
            d.box(410 + j * 40, y, 40, 32, f"`{v}`", r=0, tone="blue", size=13)
    d.text(550, 102, "memory `O(V + E)`", anchor="start", size=12)
    d.text(550, 128, "neighbours of `u`:", anchor="start", size=12)
    d.text(550, 148, "`O(degree)`", anchor="start", size=12)
    # matrix
    d.text(160, 262, "Adjacency matrix", size=15)
    names = "ABCD"
    edge = {("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")}
    x0, y0, cw = 100, 296, 30
    for i, a in enumerate(names):
        d.text(x0 + i * cw + cw / 2, y0 - 12, f"`{a}`", size=12)
        d.text(x0 - 12, y0 + i * cw + cw / 2, f"`{a}`", size=12)
        for j, b in enumerate(names):
            on = (a, b) in edge or (b, a) in edge
            tone = "yellow" if (a, b) == ("B", "D") else ("green" if on else None)
            d.box(x0 + j * cw, y0 + i * cw, cw, cw, f"`{int(on)}`", r=0, size=12, tone=tone)
    d.text(240, 316, "memory `O(V^2)`", anchor="start", size=12)
    d.text(240, 342, "edge `B-D`? `O(1)`", anchor="start", size=12)
    # edge list
    d.text(430, 262, "Edge list", anchor="start", size=15)
    for i, (a, b) in enumerate(sorted(edge)):
        d.box(430 + i * 68, 290, 62, 34, f"`({a}, {b})`", r=3, tone="blue", size=12)
    d.text(430, 350, "memory `O(E)`, easy to sort", anchor="start", size=12)
    d.text(430, 374, "by weight (Topic 15)", anchor="start", size=12)
    return d


@diagram(T, "## 4. Building a Graph from an Edge List")
def build_graph():
    d = D("build-graph", 720, 370, "Building an undirected adjacency list from an edge list of four friendship pairs. The first pair, Asha and Ben, adds two entries: Ben to Asha's list and Asha to Ben's list. After all four pairs, Asha has Ben and Chen, Ben has Asha and Chen, Chen has Ben and Asha, Dev has Eva and Eva has Dev. Gus has no edges, so Gus is missing unless every vertex is added first. Time and space are O(V + E).")
    d.title("Each edge is written at both ends")
    d.text(120, 66, "Edge list", size=15)
    pairs = [("Asha", "Ben"), ("Ben", "Chen"), ("Dev", "Eva"), ("Asha", "Chen")]
    for i, (a, b) in enumerate(pairs):
        d.box(40, 86 + i * 42, 160, 34, f"`(\"{a}\", \"{b}\")`", r=3, tone="yellow" if i == 0 else "blue", size=12)
    d.arrow((204, 103), (246, 103))
    d.text(345, 66, "After edge 1", size=15)
    for i, (k, v) in enumerate((("Asha", "Ben"), ("Ben", "Asha"))):
        y = 86 + i * 42
        d.box(260, y, 60, 34, f"`{k}`", r=3, tone="purple", size=12)
        d.box(330, y, 60, 34, f"`{v}`", r=0, tone="orange", size=12)
    d.text(330, 196, "`graph[a].append(b)`", size=12)
    d.text(330, 218, "`graph[b].append(a)`", size=12)
    d.text(580, 66, "After all 4 edges", size=15)
    final = [("Asha", ["Ben", "Chen"]), ("Ben", ["Asha", "Chen"]), ("Chen", ["Ben", "Asha"]),
             ("Dev", ["Eva"]), ("Eva", ["Dev"])]
    for i, (k, vs) in enumerate(final):
        y = 86 + i * 42
        d.box(470, y, 60, 34, f"`{k}`", r=3, tone="purple", size=12)
        for j, v in enumerate(vs):
            d.box(540 + j * 62, y, 62, 34, f"`{v}`", r=0, tone="blue", size=12)
    d.box(470, 302, 60, 34, "`Gus`", r=3, dashed=True, tone="red", size=12)
    d.text(540, 319, "no edges: missing", anchor="start", size=12)
    d.text(40, 302, "`O(V + E)` time and space", anchor="start", size=13)
    d.text(40, 326, "start with every vertex", anchor="start", size=12)
    d.text(40, 346, "to keep isolated ones", anchor="start", size=12)
    return d


@diagram(T, "## 5. Breadth-First Search")
def bfs_frames():
    d = D("bfs-frames", 720, 400, "BFS on the metro from Bay, one row per step. Take Bay: the queue becomes Fort, Park. Take Fort: Park, Mall. Take Park: Mall, Zoo. Take Mall: Zoo, Dock. Take Zoo: Dock. Take Dock: Hill. Take Hill: empty. The visited set grows as stations are added to the queue. The map shows the visit order 1 to 7.")
    d.title("BFS: take from the front, add to the back")
    pos = layout(METRO_GRID, 44, 118, 54, 62)
    edges(d, pos, METRO_EDGES, r=20)
    nodes(d, pos, r=20, size=12, tones={"Bay": "yellow"})
    order = ["Bay", "Fort", "Park", "Mall", "Zoo", "Dock", "Hill"]
    for i, s in enumerate(order):
        x, y = pos[s]
        badge(d, x + 17, y - 19, i + 1)
    d.text(152, 330, "numbers: visit order", size=12)
    steps = [("Bay", ["Fort", "Park"], 2, "B F P"), ("Fort", ["Park", "Mall"], 1, "B F P M"),
             ("Park", ["Mall", "Zoo"], 1, "B F P M Z"), ("Mall", ["Zoo", "Dock"], 1, "B F P M Z D"),
             ("Zoo", ["Dock"], 0, "B F P M Z D"), ("Dock", ["Hill"], 1, "all 7"), ("Hill", [], 0, "all 7")]
    d.text(335, 66, "take", size=13)
    d.text(386, 66, "queue after", anchor="start", size=13)
    d.text(540, 66, "visited", anchor="start", size=13)
    for r, (take, q, new, seen) in enumerate(steps):
        y = 84 + r * 36
        d.box(300, y, 70, 30, f"`{take}`", r=3, tone="yellow", size=12)
        if not q:
            d.text(386, y + 15, "empty: done", anchor="start", size=12)
        for j, s in enumerate(q):
            d.box(386 + j * 64, y, 60, 30, f"`{s}`", r=0, tone="orange" if j >= len(q) - new else "blue", size=12)
        d.text(540, y + 15, f"`{{{seen}}}`" if seen != "all 7" else "all 7", anchor="start", size=12)
    d.text(386, 352, "orange: just added at the back", anchor="start", size=12)
    d.text(360, 382, "Each station enters and leaves the queue once: `O(V + E)`", size=13)
    return d


@diagram(T, "### Distance layers")
def bfs_layers():
    d = D("bfs-layers", 720, 330, "The metro redrawn by BFS layer from Bay. Layer 0 is Bay. Layer 1 is Fort and Park. Layer 2 is Mall and Zoo. Layer 3 is Dock. Layer 4 is Hill. The layer number is the distance from Bay in edges. In this graph every edge joins two adjacent layers, and BFS finishes one layer before it starts the next.")
    d.title("BFS layers: distance in edges from Bay")
    xs = [100, 230, 360, 490, 620]
    for k, x in enumerate(xs):
        d.box(x - 54, 62, 108, 218, None, dashed=True, tone="gray")
        d.text(x, 82, f"`{k}` stop{'s' if k != 1 else ''}", size=13)
    pos = {"Bay": (100, 180), "Fort": (230, 135), "Park": (230, 235), "Mall": (360, 135),
           "Zoo": (360, 235), "Dock": (490, 180), "Hill": (620, 180)}
    edges(d, pos, METRO_EDGES)
    nodes(d, pos, tones={"Bay": "yellow"})
    d.text(360, 306, "BFS finishes a layer before it starts the next one", size=13)
    return d


@diagram(T, "## 6. Shortest Path with BFS")
def shortest_path():
    d = D("shortest-path", 720, 410, "BFS from Bay records a parent for each station: Fort and Park came from Bay, Mall from Fort, Zoo from Park, Dock from Mall and Hill from Dock. To rebuild the route, start at Hill and follow the parents back: Hill, Dock, Mall, Fort, Bay, then None. Reversed, the route is Bay, Fort, Mall, Dock, Hill: 4 stops.")
    d.title("Follow the parents back from the goal")
    pos = layout(METRO_GRID, 70, 90, 100, 46)
    parent = {"Fort": "Bay", "Park": "Bay", "Mall": "Fort", "Zoo": "Park", "Dock": "Mall", "Hill": "Dock"}
    tree = {(parent[k], k) for k in parent}
    other = [(a, b) for a, b in METRO_EDGES if (a, b) not in tree and (b, a) not in tree]
    edges(d, pos, other, r=20, dashed=True)
    edges(d, pos, [(k, v) for k, v in parent.items()], r=20, arrow=True)
    route = {"Bay", "Fort", "Mall", "Dock", "Hill"}
    nodes(d, pos, r=20, size=12, tones={k: ("green" if k in route else "purple") for k in pos})
    d.text(270, 262, "arrows point to the parent", size=12)
    d.text(612, 62, "`parent`", size=13)
    rows = [("Bay", "None")] + list(parent.items())
    for i, (k, v) in enumerate(rows):
        y = 76 + i * 28
        d.box(540, y, 66, 28, f"`{k}`", r=0, tone="purple", size=12)
        d.box(606, y, 76, 28, f"`{v}`", r=0, tone="blue", size=12)
    d.text(70, 296, "Walk back from the goal:", anchor="start", size=13)
    chain = ["Hill", "Dock", "Mall", "Fort", "Bay", "None"]
    for i, s in enumerate(chain):
        x = 70 + i * 100
        d.box(x, 312, 70, 32, f"`{s}`", r=3, tone="yellow" if i == 0 else ("gray" if s == "None" else "green"), size=12)
        if i < 5:
            d.arrow((x + 72, 328), (x + 98, 328))
    d.box(130, 360, 460, 34, "reversed: `Bay Fort Mall Dock Hill` = `4` stops", r=3, tone="green", size=13)
    return d


@diagram(T, "## 7. Depth-First Search")
def dfs_order():
    d = D("dfs-order", 720, 380, "Recursive DFS from Bay goes Bay, Fort, Mall, Park, Zoo, Dock, Hill: one long path before it backs up. Solid arrows are the calls DFS made; dashed lines lead to stations that were already visited. At the deepest point seven calls are waiting on the call stack, from dfs Bay at the bottom to dfs Hill on top.")
    d.title("DFS goes deep before it goes wide")
    pos = layout(METRO_GRID, 60, 110, 64, 62)
    calls = [("Bay", "Fort"), ("Fort", "Mall"), ("Mall", "Park"), ("Park", "Zoo"), ("Zoo", "Dock"), ("Dock", "Hill")]
    edges(d, pos, [("Bay", "Park"), ("Mall", "Dock")], r=22, dashed=True)
    edges(d, pos, calls, r=22, arrow=True)
    nodes(d, pos, tones={"Bay": "yellow"}, size=12)
    order = ["Bay", "Fort", "Mall", "Park", "Zoo", "Dock", "Hill"]
    for i, s in enumerate(order):
        x, y = pos[s]
        badge(d, x + 19, y - 20, i + 1)
    d.text(190, 330, "dashed: already visited", size=12)
    d.text(190, 352, "numbers: visit order", size=12)
    d.text(520, 66, "Call stack at the deepest point", size=13)
    for k, s in enumerate(order):
        y = 314 - k * 34
        d.box(430, y, 180, 30, f"`dfs({s})`", r=3, tone="yellow" if s == "Hill" else "purple", size=12)
    d.bracket(618, 110, 344, label="`7` frames", size=12)
    return d


@diagram(T, "### DFS with a stack")
def dfs_stack():
    d = D("dfs-stack", 720, 400, "Iterative DFS with a stack, one row per pop. Took Bay: stack Park, Fort. Took Fort: Park, Mall. Took Mall: Park, Dock, Park. Took Park: Park, Dock, Zoo. Took Zoo: Park, Dock, Dock. Took Dock: Park, Dock, Hill. Took Hill: Park, Dock. Then Dock and Park are popped again and skipped because they were already visited.")
    d.title("DFS with a stack: pop from the top")
    rows = [("took", "Bay", ["Park", "Fort"], 2, ""),
            ("took", "Fort", ["Park", "Mall"], 1, ""),
            ("took", "Mall", ["Park", "Dock", "Park"], 2, "Park is on the stack twice"),
            ("took", "Park", ["Park", "Dock", "Zoo"], 1, ""),
            ("took", "Zoo", ["Park", "Dock", "Dock"], 1, ""),
            ("took", "Dock", ["Park", "Dock", "Hill"], 1, ""),
            ("took", "Hill", ["Park", "Dock"], 0, "a dead end: back up"),
            ("skip", "Dock", ["Park"], 0, "already visited: skip"),
            ("skip", "Park", [], 0, "stack empty: done")]
    d.text(110, 62, "pop", size=13)
    d.text(190, 62, "stack after (top on the right)", anchor="start", size=13)
    for r, (act, s, st, new, note) in enumerate(rows):
        y = 76 + r * 32
        d.box(50, y, 120, 28, f"{act} `{s}`", r=3, tone="yellow" if act == "took" else "red", size=12)
        for j, v in enumerate(st):
            d.box(190 + j * 64, y, 60, 28, f"`{v}`", r=0, tone="orange" if j >= len(st) - new else "blue", size=12)
        if note:
            d.text(400, y + 14, note, anchor="start", size=12)
    d.text(360, 386, "Visit order: `Bay Fort Mall Park Zoo Dock Hill`, the same as the recursive DFS", size=12)
    return d


@diagram(T, "## 8. Connected Components")
def components():
    d = D("components", 720, 330, "A friendship graph of six users with three connected components. Asha, Ben and Chen are joined by friendship edges. Dev and Eva are joined by one edge. Gus has no edges. The outer loop starts a new search at the first unvisited user of each component, Asha, Dev and Gus, so three searches means three components.")
    d.title("One search per connected component")
    d.box(30, 62, 270, 204, None, dashed=True, tone="gray")
    d.box(320, 62, 220, 204, None, dashed=True, tone="gray")
    d.box(560, 62, 130, 204, None, dashed=True, tone="gray")
    d.text(165, 84, "Component 1", size=14)
    d.text(430, 84, "Component 2", size=14)
    d.text(625, 84, "Component 3", size=13)
    p = {"Asha": (90, 140), "Ben": (240, 140), "Chen": (165, 225), "Dev": (380, 180), "Eva": (480, 180), "Gus": (625, 180)}
    edges(d, p, [("Asha", "Ben"), ("Ben", "Chen"), ("Asha", "Chen"), ("Dev", "Eva")], r=26)
    nodes(d, p, r=26, size=12, tones={"Asha": "yellow", "Dev": "yellow", "Gus": "yellow"})
    d.text(165, 290, "search 1 starts at `Asha`", size=12)
    d.text(430, 290, "search 2 starts at `Dev`", size=12)
    d.text(625, 290, "search 3: `Gus`", size=12)
    d.text(360, 316, "yellow: where a new search starts. `3` searches = `3` components", size=12)
    return d


@diagram(T, "## 9. Number of Islands")
def islands():
    d = D("islands", 720, 370, "On the left, a 4 by 5 grid of land and water. Island A covers four cells in the top left, island B three cells on the right, and island C one cell in the bottom left. On the right, one land cell is a vertex with up to four neighbours: up, down, left and right; diagonal cells are not neighbours.")
    d.title("A grid is a graph in disguise")
    sea = ["11000", "11010", "00011", "10000"]
    label = {(0, 0): "A", (0, 1): "A", (1, 0): "A", (1, 1): "A", (1, 3): "B", (2, 3): "B", (2, 4): "B", (3, 0): "C"}
    starts = {(0, 0), (1, 3), (3, 0)}
    x0, y0, cw = 60, 92, 50
    for c in range(5):
        d.text(x0 + c * cw + cw / 2, y0 - 14, f"`{c}`", size=12)
    for r in range(4):
        d.text(x0 - 14, y0 + r * cw + cw / 2, f"`{r}`", size=12)
        for c in range(5):
            land = sea[r][c] == "1"
            tone = ("yellow" if (r, c) in starts else "green") if land else "blue"
            d.box(x0 + c * cw, y0 + r * cw, cw, cw, f"`{label[(r, c)]}`" if land else None, r=0, tone=tone, size=13)
    d.text(185, 312, "green: land   blue: water", size=12)
    d.text(185, 334, "yellow: a new island starts", size=12)
    cx, cy, s = 550, 192, 56
    d.text(cx, 66, "One cell, `4` neighbours", size=14)
    d.box(cx - s / 2, cy - s / 2, s, s, "`(r, c)`", r=0, tone="yellow", size=12)
    for dx, dy, lab in ((0, -1, "(r-1, c)"), (0, 1, "(r+1, c)"), (-1, 0, "(r, c-1)"), (1, 0, "(r, c+1)")):
        bx, by = cx + dx * (s + 40), cy + dy * (s + 22)
        d.box(bx - 38, by - s / 2, 76, s, f"`{lab}`", r=0, tone="green", size=12)
        d.arrow((cx + dx * (s / 2 + 2), cy + dy * (s / 2 + 2)), (bx - dx * 40, by - dy * (s / 2 + 2)))
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.box(cx + dx * (s + 40) - 38, cy + dy * (s + 22) - s / 2, 76, s, None, r=0, dashed=True)
    d.text(cx, 334, "diagonals (dashed) are not neighbours", size=12)
    return d


@diagram(T, "## 10. Cycle Detection")
def cycle_undirected():
    d = D("cycle-undirected", 720, 320, "Two undirected graphs searched with DFS. Left: the line A, B, C. From B, the visited neighbour A is B's parent, the edge it arrived on, so there is no cycle. Right: Bay, Fort, Mall and Park in a square. DFS goes Bay, Fort, Mall, Park; from Park it sees Bay, which is visited and is not Park's parent, so there is a cycle.")
    d.title("Visited, and not where I came from")
    d.text(180, 66, "No cycle", size=15)
    p = {"A": (80, 150), "B": (180, 150), "C": (280, 150)}
    edges(d, p, [("A", "B"), ("B", "C")], arrow=True)
    nodes(d, p, tones={"A": "green", "B": "yellow", "C": "purple"})
    d.path("M168 128 Q130 96 92 128")
    d.text(130, 96, "back to `A`?", size=12)
    d.text(180, 226, "`A` is `B`'s parent:", size=12)
    d.text(180, 248, "the way back, not a loop", size=12)
    d.text(520, 66, "Cycle", size=15)
    p = {"Bay": (430, 110), "Fort": (610, 110), "Mall": (610, 230), "Park": (430, 230)}
    edges(d, p, [("Bay", "Fort"), ("Fort", "Mall"), ("Mall", "Park")], arrow=True)
    edges(d, p, [("Park", "Bay")], dashed=True)
    nodes(d, p, tones={"Bay": "green", "Fort": "green", "Mall": "green", "Park": "yellow"}, size=12)
    d.box(462, 152, 116, 36, "`Park` sees `Bay`", r=3, tone="red", size=12)
    d.text(520, 280, "`Bay` is visited and is not `Park`'s parent", size=12)
    d.text(520, 302, "(`Mall` is): a second way in = a cycle", size=12)
    return d


@diagram(T, "### Cycles in directed graphs")
def cycle_directed():
    d = D("cycle-directed", 720, 340, "Three colours for directed cycle detection. Left: Maths, Physics and Robotics are finished, marked black. Art also points to Robotics, but a finished course is safe, so there is no cycle. Right: Maths points to Physics, Physics to Robotics, and Robotics back to Maths. All three are gray, on the current path, so the arrow back to Maths closes a cycle.")
    d.title("An arrow back into the current path")

    def course(x, y, name, tone):
        d.box(x - 50, y - 18, 100, 36, f"`{name}`", r=8, tone=tone, size=12)

    d.text(180, 66, "No cycle", size=15)
    course(100, 110, "Maths", "green")
    course(100, 190, "Physics", "green")
    course(100, 270, "Robotics", "green")
    course(270, 190, "Art", "yellow")
    d.arrow((100, 130), (100, 168))
    d.arrow((100, 210), (100, 248))
    d.arrow((240, 210), (152, 258))
    d.text(230, 262, "already `BLACK`:", anchor="start", size=12)
    d.text(230, 282, "safe", anchor="start", size=12)
    d.text(520, 66, "Cycle", size=15)
    course(470, 110, "Maths", "yellow")
    course(620, 190, "Physics", "yellow")
    course(470, 270, "Robotics", "yellow")
    d.arrow((522, 118), (610, 168))
    d.arrow((610, 212), (522, 262))
    d.arrow((450, 250), (450, 130), dashed=True)
    d.text(436, 190, "back to", anchor="end", size=12)
    d.text(436, 210, "`GRAY`!", anchor="end", size=12)
    for i, (tone, lab) in enumerate(((None, "`WHITE` new"), ("yellow", "`GRAY` on path"), ("green", "`BLACK` done"))):
        x = 120 + i * 180
        d.box(x, 312, 22, 20, None, r=3, tone=tone)
        d.text(x + 30, 322, lab, anchor="start", size=12)
    return d


@diagram(T, "## 11. Topological Sort")
def kahn():
    d = D("kahn", 720, 420, "A data pipeline as a directed acyclic graph. Arrows: orders to clean, clean to convert, rates to convert, convert to join, users to join, join to report. Each task shows its in-degree. Kahn's algorithm starts with orders, rates and users, which have in-degree 0, takes tasks from the front of the queue one at a time, and adds a task to the back when its in-degree drops to 0. The final order is orders, rates, users, clean, convert, join, report.")
    d.title("Kahn's algorithm on a data pipeline")
    pos = {"orders": (70, 110), "clean": (190, 110), "convert": (320, 110),
           "rates": (190, 200), "join": (320, 200), "users": (190, 290), "report": (320, 290)}
    indeg = {"orders": 0, "rates": 0, "users": 0, "clean": 1, "convert": 2, "join": 2, "report": 1}
    arrows = [((110, 110), (148, 110)), ((230, 110), (278, 110)), ((232, 190), (280, 124)),
              ((320, 127), (320, 181)), ((232, 280), (280, 214)), ((320, 217), (320, 271))]
    for p, q in arrows:
        d.arrow(p, q)
    for k, (x, y) in pos.items():
        d.box(x - 40, y - 17, 80, 34, f"`{k}`", r=8, tone="purple", size=12)
        badge(d, x + 40, y - 17, indeg[k], tone="green" if indeg[k] == 0 else "gray")
    d.text(200, 340, "badge: in-degree (green: ready)", size=12)
    steps = [("start", ["orders", "rates", "users"]), ("orders", ["rates", "users", "clean"]), ("rates", ["users", "clean"]),
             ("users", ["clean"]), ("clean", ["convert"]), ("convert", ["join"]),
             ("join", ["report"]), ("report", [])]
    d.text(463, 62, "take", size=13)
    d.text(510, 62, "queue after", anchor="start", size=13)
    for r, (take, q) in enumerate(steps):
        y = 76 + r * 34
        d.box(430, y, 66, 30, f"`{take}`" if take != "start" else "start", r=3, tone="gray" if take == "start" else "yellow", size=12)
        for j, s in enumerate(q):
            d.box(510 + j * 62, y, 58, 30, f"`{s}`", r=0, tone="blue", size=12)
        if not q:
            d.text(510, y + 15, "empty: done", anchor="start", size=12)
    d.text(60, 386, "order", anchor="start", size=13)
    for i, s in enumerate(["orders", "rates", "users", "clean", "convert", "join", "report"]):
        d.box(122 + i * 82, 370, 76, 32, f"`{s}`", r=3, tone="green", size=12)
    return d


TOWN = {"Home": (90, 196), "Park": (230, 100), "Shop": (260, 280), "Bank": (430, 196), "Work": (600, 196)}
ROADS = [("Home", "Park", 1), ("Home", "Shop", 4), ("Park", "Shop", 2), ("Park", "Bank", 5),
         ("Shop", "Bank", 1), ("Shop", "Work", 6), ("Bank", "Work", 3)]


@diagram(T, "## 12. Dijkstra's Algorithm")
def dijkstra_map():
    d = D("dijkstra-map", 720, 400, "A town with five places joined by roads labelled with minutes. The fastest route from Home to Work, drawn with arrows, is Home, Park, Shop, Bank, Work: 1 plus 2 plus 1 plus 3 is 7 minutes. The route with the fewest roads, Home, Shop, Work, takes 4 plus 6, which is 10 minutes. Each place shows its best time from Home: 0, 1, 3, 4 and 7.")
    d.title("Fewest roads is not always fastest")
    path = {("Home", "Park"), ("Park", "Shop"), ("Shop", "Bank"), ("Bank", "Work")}
    for a, b, w in ROADS:
        if (a, b) in path:
            edges(d, TOWN, [(a, b)], r=24, arrow=True)
        else:
            edges(d, TOWN, [(a, b)], r=24)
    offs = {("Home", "Park"): (-14, -6), ("Home", "Shop"): (-14, 8), ("Park", "Shop"): (-16, 0), ("Park", "Bank"): (8, -14),
            ("Shop", "Bank"): (6, -14), ("Shop", "Work"): (0, 14), ("Bank", "Work"): (0, -16)}
    for a, b, w in ROADS:
        weight(d, TOWN[a], TOWN[b], w, *offs[(a, b)])
    nodes(d, TOWN, r=24, size=12, tones={"Home": "yellow"}, default="purple")
    best = {"Home": 0, "Park": 1, "Shop": 3, "Bank": 4, "Work": 7}
    for k, (x, y) in TOWN.items():
        badge(d, x + 22, y + (24 if k == "Shop" else -24), best[k], tone="green")
    d.text(612, 252, "green badge:", size=12)
    d.text(612, 272, "best time", size=12)
    d.box(70, 322, 580, 30, "Fastest: Home, Park, Shop, Bank, Work = `1+2+1+3 = 7` min", r=3, tone="green", size=12)
    d.box(70, 360, 580, 30, "Fewest roads: Home, Shop, Work = `4+6 = 10` min", r=3, tone="red", size=12)
    return d


@diagram(T, "### Dijkstra step by step")
def dijkstra_table():
    d = D("dijkstra-table", 720, 400, "Dijkstra from Home, one row per heap pop, with the best known time to each place and the heap after the step. Settle Home 0: Park 1, Shop 4. Settle Park 1: Shop improves to 3, Bank 6. Settle Shop 3: Bank improves to 4, Work 9. Settle Bank 4: Work improves to 7. Old entries Shop 4 and Bank 6 are skipped. Settle Work 7. The old entry Work 9 is skipped and the heap is empty.")
    d.title("Settle the closest, then try its roads")
    names = ["Home", "Park", "Shop", "Bank", "Work"]
    x0, cw = 176, 56
    for j, n in enumerate(names):
        d.text(x0 + j * cw + cw / 2, 64, f"`{n}`", size=12)
    d.text(500, 64, "heap after (smallest first)", anchor="start", size=12)
    I = None
    rows = [("settle", "Home 0", [0, 1, 4, I, I], {"Home"}, {"Park", "Shop"}, "Home", ["1 Park", "4 Shop"]),
            ("settle", "Park 1", [0, 1, 3, 6, I], {"Home"}, {"Shop", "Bank"}, "Park", ["3 Shop", "4 Shop", "6 Bank"]),
            ("settle", "Shop 3", [0, 1, 3, 4, 9], {"Home", "Park"}, {"Bank", "Work"}, "Shop", ["4 Bank", "4 Shop", "6 Bank", "9 Work"]),
            ("settle", "Bank 4", [0, 1, 3, 4, 7], {"Home", "Park", "Shop"}, {"Work"}, "Bank", ["4 Shop", "6 Bank", "7 Work", "9 Work"]),
            ("skip", "Shop 4", [0, 1, 3, 4, 7], {"Home", "Park", "Shop", "Bank"}, set(), None, ["6 Bank", "7 Work", "9 Work"]),
            ("skip", "Bank 6", [0, 1, 3, 4, 7], {"Home", "Park", "Shop", "Bank"}, set(), None, ["7 Work", "9 Work"]),
            ("settle", "Work 7", [0, 1, 3, 4, 7], {"Home", "Park", "Shop", "Bank"}, set(), "Work", ["9 Work"]),
            ("skip", "Work 9", [0, 1, 3, 4, 7], set(names), set(), None, [])]
    for r, (act, what, dist, done, changed, now, heap) in enumerate(rows):
        y = 78 + r * 36
        d.box(30, y, 136, 30, f"{act} `{what}`", r=3, tone="yellow" if act == "settle" else "red", size=12)
        for j, n in enumerate(names):
            v = dist[j]
            tone = ("yellow" if n == now else "green" if n in done else "orange" if n in changed
                    else "gray" if v is None else "blue")
            d.box(x0 + j * cw, y, cw, 30, f"`{'-' if v is None else v}`", r=0, tone=tone, size=12)
        for k, h in enumerate(heap):
            d.box(500 + k * 54, y, 50, 30, f"`{h}`", r=3, tone="purple", size=12)
        if not heap:
            d.text(500, y + 15, "empty: done", anchor="start", size=12)
    d.text(360, 382, "yellow: settled now   green: final   orange: just improved   red: old entry", size=12)
    return d


@diagram(T, "## 13. Choosing BFS, DFS or Dijkstra")
def choose_search():
    d = D("choose-search", 720, 400, "A decision chart. If the edges have weights, use Dijkstra with a heap. If not, and the question asks for the fewest steps or for levels, use BFS with a queue. If not, and tasks depend on each other, use topological sort. Otherwise, to check reachability, count groups or find cycles, use DFS with a stack or recursion.")
    d.title("Which search? Ask three questions")
    qs = [("Edges have weights?", "Dijkstra: a heap", "cheapest route"),
          ("Fewest steps or levels?", "BFS: a queue", "shortest by stops"),
          ("Tasks depend on others?", "Topological sort", "Kahn: in-degree queue")]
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
    d.box(70, 342, 240, 46, "DFS: a stack", r=3, tone="green", size=13)
    d.text(330, 356, "can A reach B? count groups,", anchor="start", size=12)
    d.text(330, 376, "find a cycle, try every path", anchor="start", size=12)
    return d


@diagram(T, "## 14. Big O of Graph Algorithms")
def big_o_ve():
    d = D("big-o-ve", 720, 370, "The metro's adjacency list. BFS takes each of the 7 stations out of the queue once, and reads each of the 16 neighbour entries once, because the 8 edges appear at both ends. That is 7 plus 16, 23 steps: O(V plus E), not V times E.")
    d.title("Every vertex once, every edge twice")
    d.text(150, 62, "dequeued once", size=12)
    d.text(320, 62, "read once each", size=12)
    adj = [("Bay", ["Fort", "Park"]), ("Fort", ["Bay", "Mall"]), ("Park", ["Bay", "Mall", "Zoo"]),
           ("Mall", ["Fort", "Park", "Dock"]), ("Zoo", ["Park", "Dock"]), ("Dock", ["Mall", "Zoo", "Hill"]), ("Hill", ["Dock"])]
    for i, (k, nb) in enumerate(adj):
        y = 76 + i * 34
        d.box(116, y, 66, 30, f"`{k}`", r=3, tone="purple", size=12)
        for j, v in enumerate(nb):
            d.box(196 + j * 62, y, 60, 30, f"`{v}`", r=0, tone="blue", size=12)
    d.hbracket(116, 182, 318, "`V = 7`", size=13)
    d.hbracket(196, 380, 318, "`2E = 16`", size=13)
    d.box(450, 120, 240, 110, None, r=6, tone="green")
    d.text(570, 146, "`7 + 16 = 23` steps", size=13)
    d.text(570, 176, "grows like `V + E`", size=13)
    d.text(570, 206, "not `V x E`", size=13)
    return d
