# Topic 12: Graphs: BFS and DFS

A city metro map is a graph. Each station is a point, and each track between two stations is a line joining them. Your friends on a social app form a graph too: each person is a point, and each friendship is a line. Graphs are the most common structure in hard interview questions, because so many real problems are about things that are connected: roads, flights, web pages, computers, course prerequisites, cells of a grid. This topic teaches you how to store a graph in Python, and how to walk through it with the two searches that solve most graph problems: breadth-first search (BFS), which spreads out level by level like ripples in a pond, and depth-first search (DFS), which follows one route as far as it goes before turning back. You will use them to find the fewest metro stops, count islands on a map, spot cycles, order tasks that depend on each other, and, with Dijkstra's algorithm, find the fastest route on a road map with travel times.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain vertices, edges, directed and weighted graphs, degree, path, cycle and connected component with a drawing
- Store a graph as an adjacency list, an adjacency matrix or an edge list, and say when each is best
- Build an adjacency list from a list of edges
- Run BFS by hand, writing down the queue and the visited set after every step
- Find the fewest stops between two stations with BFS and rebuild the route with a parent dictionary
- Write DFS both recursively and with an explicit stack
- Count connected components and islands on a grid
- Detect a cycle in an undirected and in a directed graph
- Order tasks with dependencies using topological sort (Kahn's algorithm)
- Find the cheapest route in a weighted graph with Dijkstra's algorithm and `heapq`
- Choose between BFS, DFS and Dijkstra, and state the O(V + E) cost of each search

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Graph** | A set of points joined by lines | a metro map |
| **Vertex (node)** | One point of a graph; V is the number of vertices | a station |
| **Edge** | A line joining two vertices; E is the number of edges | the track between two stations |
| **Neighbour** | A vertex joined to another by one edge | the stations one stop away |
| **Undirected graph** | Edges work both ways | friendship: if Asha is Ben's friend, Ben is Asha's |
| **Directed graph** | Each edge has a direction, drawn as an arrow | following someone on a social app |
| **Weighted graph** | Each edge has a number, such as a distance or a cost | roads labelled with minutes |
| **Degree** | The number of edges touching a vertex | a station where 3 lines meet has degree 3 |
| **Path** | A sequence of vertices where each one is joined to the next | Bay, Park, Zoo |
| **Cycle** | A path that comes back to where it started | a circle line |
| **Connected component** | A group of vertices that can all reach each other, with no edge to the rest | one friend group |
| **Adjacency list** | A dictionary from each vertex to the list of its neighbours | `{"Bay": ["Fort", "Park"]}` |
| **Adjacency matrix** | A V x V grid where cell `[i][j]` is 1 if there is an edge from `i` to `j` | `m[0][1] == 1` |
| **Edge list** | A plain list of the edges as pairs | `[("Bay", "Fort"), ...]` |
| **BFS** | Breadth-first search: visit all vertices 1 step away, then 2 steps, and so on, using a queue | fewest metro stops |
| **DFS** | Depth-first search: follow one path as deep as it goes, then back up, using a stack or recursion | exploring a maze |
| **Visited set** | The vertices already reached, so none is processed twice | `seen = {"Bay"}` |
| **Topological order** | An order of a directed graph's vertices where every arrow points forward | socks before shoes |
| **In-degree** | The number of arrows pointing into a vertex | shoes need 2 things first |
| **Out-degree** | The number of arrows leaving a vertex | pants come before 2 things |
| **Sparse graph** | A graph with few edges compared with the V x V possible pairs | a social network |
| **Kahn's algorithm** | A topological sort that repeatedly takes a vertex with in-degree 0 from a queue | the getting-dressed order |
| **DAG** | A directed acyclic graph: a directed graph with no cycles | course prerequisites |
| **Dijkstra's algorithm** | Finds the cheapest path when edges have non-negative weights, using a heap | fastest route on a road map |

Terms used from earlier topics: Big O (Topic 1); dictionary and set (Topic 3); stack, queue and `deque` (Topic 5); recursion and the call stack (Topic 7); trees (Topic 10); heaps and `heapq` (Topic 11).

## Recall

1. Which end of a `deque` does `popleft()` remove from, and what is its cost?
2. What is the difference between a stack and a queue?
3. What does `heapq.heappop(h)` return when `h` holds `(distance, name)` tuples?

<details>
<summary>Answers</summary>

1. The left end, the front. It is O(1), while `list.pop(0)` is O(n) (Topic 5).
2. A stack is last in, first out, like a pile of plates. A queue is first in, first out, like a line at a ticket counter (Topic 5).
3. The tuple with the smallest distance. Tuples compare by their first item, then the second when the first items are equal (Topic 11).

</details>

---

## 1. What Is a Graph

Look at a metro map. It does not show the real shape of the city: the tracks are drawn as straight lines and the stations as dots. All it keeps is **which station connects to which**. That is exactly a graph. The stations are the **vertices** (also called **nodes**) and the tracks between them are the **edges**.

![On the left, a metro map with seven stations: Bay, Fort, Park, Mall, Zoo, Dock and Hill, joined by tracks. On the right, the same map as a graph: each station is a circle, called a vertex, and each track is a line, called an edge. The graph keeps only which station connects to which: 7 vertices and 8 edges.](images/metro-graph.svg)

A tree from Topic 10 is a special graph: it has a root, every node has one parent, and there are no loops. A general graph has no root, any vertex can join any other, and you can go round in circles. That freedom is why graph code always needs a **visited set**: without one, a search would walk round a loop forever.

In Python the most common way to store a graph is a dictionary where each vertex maps to the list of its neighbours:

```python
metro = {
    "Bay":  ["Fort", "Park"],
    "Fort": ["Bay", "Mall"],
    "Park": ["Bay", "Mall", "Zoo"],
    "Mall": ["Fort", "Park", "Dock"],
    "Zoo":  ["Park", "Dock"],
    "Dock": ["Mall", "Zoo", "Hill"],
    "Hill": ["Dock"],
}

print(len(metro), "stations")
print("One stop from Park:", metro["Park"])
tracks = sum(len(nbrs) for nbrs in metro.values()) // 2
print(tracks, "tracks")
```

Output:

```
7 stations
One stop from Park: ['Bay', 'Mall', 'Zoo']
8 tracks
```

Each track appears twice in the dictionary, once from each end, so the count of tracks is the total length of all lists divided by 2. In graph language this metro has V = 7 vertices and E = 8 edges. This `metro` graph is used all through the topic.

### Directed and weighted graphs

Not every connection works both ways. On a social app, you can follow a singer without the singer following you back. That is a **directed** graph: each edge is an arrow from one vertex to another. And not every edge is equal. On a road map, one road takes 2 minutes and another takes 10. That is a **weighted** graph: each edge carries a number.

![Three kinds of graph. Undirected: asha, ben and chen are friends, and each line works both ways. Directed: arrows show who follows whom; asha follows ben, but ben does not follow asha. Weighted: roads between Home, Park and Shop are labelled with minutes, 1, 2 and 4.](images/graph-kinds.svg)

```python
follows = {                      # directed: an arrow from a person to each person they follow
    "asha": ["ben", "chen"],
    "ben":  ["chen"],
    "chen": [],
}
print("asha follows ben:", "ben" in follows["asha"])
print("ben follows asha:", "asha" in follows["ben"])

roads = {                        # weighted: minutes on each road
    "Home": {"Shop": 4, "Park": 1},
    "Park": {"Home": 1, "Shop": 2},
    "Shop": {"Home": 4, "Park": 2},
}
print("Home to Shop takes", roads["Home"]["Shop"], "minutes")
```

Output:

```
asha follows ben: True
ben follows asha: False
Home to Shop takes 4 minutes
```

For a directed graph, store each edge only once, under the vertex the arrow leaves. For a weighted graph, use a dictionary of dictionaries, or a list of `(neighbour, weight)` pairs.

---

## 2. Degree, Path, Cycle and Component

Four more words come up in almost every graph question. Each one has a simple picture.

![Four small graphs. Degree: vertex C touches three edges, so its degree is 3. Path: A, B, C, D are joined one after another, a path of length 3. Cycle: A, B, C, D and back to A. Components: A, B and C are joined to each other and D and E to each other, with no edge between the groups, so there are 2 components.](images/graph-vocab.svg)

- The **degree** of a vertex is the number of edges touching it. In a directed graph, the **in-degree** counts arrows coming in and the **out-degree** counts arrows going out.
- A **path** is a list of vertices where each one is joined to the next. Its **length** is the number of edges, which is the number of stops you ride.
- A **cycle** is a path that ends where it started without reusing an edge. The metro has the loop Bay, Fort, Mall, Park, Bay.
- A **connected component** is a group of vertices that can all reach each other. A friend network may split into several separate groups.

```python
degree = {station: len(nbrs) for station, nbrs in metro.items()}
print(degree)
print("Busiest station:", max(degree, key=degree.get))

def is_path(graph, stops):
    return all(b in graph[a] for a, b in zip(stops, stops[1:]))

print(is_path(metro, ["Bay", "Park", "Zoo", "Dock", "Hill"]))
print(is_path(metro, ["Bay", "Zoo"]))
print(is_path(metro, ["Bay", "Fort", "Mall", "Park", "Bay"]))   # a cycle
```

Output:

```
{'Bay': 2, 'Fort': 2, 'Park': 3, 'Mall': 3, 'Zoo': 2, 'Dock': 3, 'Hill': 1}
Busiest station: Park
True
False
True
```

`max` returns the first of the three stations with degree 3. A useful fact for interviews: the degrees always add up to `2 * E`, because each edge adds 1 to the degree of both its ends. Here `2 + 2 + 3 + 3 + 2 + 3 + 1 = 16 = 2 * 8`.

---

## 3. Three Ways to Store a Graph

The same graph can be written down in three ways. Each one is fast at a different question.

![One graph with vertices A, B, C and D and edges A-B, A-C, B-C and C-D, stored three ways. The adjacency list maps A to B and C, B to A and C, C to A, B and D, and D to C. The adjacency matrix is a 4 by 4 grid with a 1 for each edge, in both directions; the cell for B and D is 0. The edge list is just the four pairs.](images/three-ways.svg)

- An **adjacency list** maps each vertex to its neighbours. It uses O(V + E) memory and lists the neighbours of a vertex in O(degree). This is the default choice in interviews.
- An **adjacency matrix** is a V x V grid of 0s and 1s. Cell `[i][j]` is 1 when there is an edge from `i` to `j`. It answers "is there an edge between these two?" in O(1), but it always uses O(V^2) memory, even when there are few edges.
- An **edge list** is a plain list of pairs. It is how graphs usually arrive in a problem statement or a file, and what Kruskal's algorithm sorts (Topic 15).

```python
names = ["A", "B", "C", "D"]
edge_list = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]

adj_list = {name: [] for name in names}
for a, b in edge_list:
    adj_list[a].append(b)
    adj_list[b].append(a)

index = {name: i for i, name in enumerate(names)}
matrix = [[0] * len(names) for _ in names]
for a, b in edge_list:
    matrix[index[a]][index[b]] = 1
    matrix[index[b]][index[a]] = 1

print(adj_list)
for name, row in zip(names, matrix):
    print(name, row)
print("Edge B-D?", matrix[index["B"]][index["D"]] == 1)
```

Output:

```
{'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B', 'D'], 'D': ['C']}
A [0, 1, 1, 0]
B [1, 0, 1, 0]
C [1, 1, 0, 1]
D [0, 0, 1, 0]
Edge B-D? False
```

| Question | Adjacency list | Adjacency matrix | Edge list |
|---|---|---|---|
| Memory | O(V + E) | O(V^2) | O(E) |
| Is there an edge from `u` to `v`? | O(degree of `u`), or O(1) with sets | O(1) | O(E) |
| List the neighbours of `u` | O(degree of `u`) | O(V) | O(E) |
| Best for | BFS, DFS, almost everything | small, dense graphs | sorting edges by weight |

A matrix of an undirected graph is symmetric: row `i` and column `i` are the same. Most real graphs are **sparse**: each vertex has a few neighbours out of millions. A matrix for a social network of 1 million people would need a trillion cells, while the adjacency list stores only the friendships.

---

## 4. Building a Graph from an Edge List

Interview problems rarely hand you an adjacency list. They give you `n` and a list of edges, such as `[[0, 1], [1, 2]]`, or pairs of names. The first lines of your solution turn that into an adjacency list. `collections.defaultdict(list)` makes this short: a missing key starts as an empty list.

![Building an adjacency list from four friendship pairs. The first pair, Asha and Ben, adds two entries: Ben to Asha's list and Asha to Ben's list. After all four pairs, Asha has Ben and Chen, Ben has Asha and Chen, Chen has Ben and Asha, Dev has Eva and Eva has Dev. Gus has no friendships, so Gus never appears unless every person is added first.](images/build-graph.svg)

```python
from collections import defaultdict

def build_graph(pairs, directed=False):
    graph = defaultdict(list)
    for a, b in pairs:
        graph[a].append(b)
        if not directed:
            graph[b].append(a)
    return graph

friendships = [("Asha", "Ben"), ("Ben", "Chen"), ("Dev", "Eva"), ("Asha", "Chen")]
friends = build_graph(friendships)
print(dict(friends))
print(friends["Gus"])            # a person with no friends yet
```

Output:

```
{'Asha': ['Ben', 'Chen'], 'Ben': ['Asha', 'Chen'], 'Chen': ['Ben', 'Asha'], 'Dev': ['Eva'], 'Eva': ['Dev']}
[]
```

Building the graph is O(V + E) time and space: each edge is handled once. One trap: a vertex with no edges never appears in the dictionary. If the problem says there are `n` vertices, start with `graph = {i: [] for i in range(n)}` so that lonely vertices are not lost. Reading `friends["Gus"]` above also quietly added `"Gus"` to the `defaultdict`, which can surprise you inside a loop over the keys.

---

## 5. Breadth-First Search

Drop a stone in a pond. The ripple reaches everything 1 metre away, then everything 2 metres away, then 3. **Breadth-first search** explores a graph the same way: first the start, then every vertex 1 edge away, then every vertex 2 edges away, and so on.

![BFS on the metro from Bay, one row per step. Take Bay: the queue becomes Fort, Park. Take Fort: Park, Mall. Take Park: Mall, Zoo. Take Mall: Zoo, Dock. Take Zoo: Dock. Take Dock: Hill. Take Hill: empty. The visited set grows as stations are added to the queue. The map shows the visit order 1 to 7.](images/bfs-frames.svg)

The tool that keeps this order is a **queue** (Topic 5): first in, first out. Take the vertex at the front, look at its neighbours, and add every neighbour you have not seen before to the back. Mark a vertex as visited **when you add it to the queue**, not when you take it out. That way no vertex is ever added twice.

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        station = queue.popleft()                 # O(1) from the front
        order.append(station)
        for nxt in graph[station]:
            if nxt not in visited:
                visited.add(nxt)                  # mark when added, not when taken
                queue.append(nxt)
        print(f"took {station:<4}  queue: {list(queue)}")
    return order

print(bfs(metro, "Bay"))
```

Output:

```
took Bay   queue: ['Fort', 'Park']
took Fort  queue: ['Park', 'Mall']
took Park  queue: ['Mall', 'Zoo']
took Mall  queue: ['Zoo', 'Dock']
took Zoo   queue: ['Dock']
took Dock  queue: ['Hill']
took Hill  queue: []
['Bay', 'Fort', 'Park', 'Mall', 'Zoo', 'Dock', 'Hill']
```

Read the queue column from top to bottom. When Park is taken, Mall is already in the queue (Fort found it first), so Park only adds Zoo. Each station enters the queue once and leaves once, and each list of neighbours is read once. That makes BFS **O(V + E) time** and **O(V) space** for the visited set and the queue.

### Distance layers

Because BFS finishes everything 1 step away before it starts on anything 2 steps away, the first time it reaches a vertex is always by the fewest edges. Keep a dictionary of distances instead of a plain visited set, and BFS gives you the number of stops from the start to every station.

![The metro redrawn by BFS layer from Bay. Layer 0 is Bay. Layer 1 is Fort and Park. Layer 2 is Mall and Zoo. Layer 3 is Dock. Layer 4 is Hill. Every edge joins neighbouring layers, so each layer is the number of stops from Bay, like ripples spreading from a stone dropped in a pond.](images/bfs-layers.svg)

```python
def bfs_distances(graph, start):
    dist = {start: 0}                             # also works as the visited set
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

stops = bfs_distances(metro, "Bay")
print(stops)
layers = defaultdict(list)
for station, d in stops.items():
    layers[d].append(station)
for d in sorted(layers):
    print(d, "stops:", layers[d])
```

Output:

```
{'Bay': 0, 'Fort': 1, 'Park': 1, 'Mall': 2, 'Zoo': 2, 'Dock': 3, 'Hill': 4}
0 stops: ['Bay']
1 stops: ['Fort', 'Park']
2 stops: ['Mall', 'Zoo']
3 stops: ['Dock']
4 stops: ['Hill']
```

This is the "people you may know" idea on a social app: friends are layer 1, friends of friends are layer 2.

---

## 6. Shortest Path with BFS

A journey planner asks: what is the route from Bay to Hill with the **fewest stops**? In an unweighted graph, BFS answers this directly. The only extra piece is a **parent** dictionary: when BFS reaches a station for the first time, write down which station it came from. At the end, start at the destination and follow the parents back to the start, then reverse the list.

![BFS from Bay records a parent for each station: Fort and Park came from Bay, Mall from Fort, Zoo from Park, Dock from Mall and Hill from Dock. To rebuild the route, start at Hill and follow the parents back: Hill, Dock, Mall, Fort, Bay, then None. Reversed, the route is Bay, Fort, Mall, Dock, Hill: 4 stops.](images/shortest-path.svg)

```python
def fewest_stops(graph, start, goal):
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            break                                 # BFS reached it first by the fewest edges
        for nxt in graph[node]:
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    if goal not in parent:
        return None                               # no route at all
    path = []
    node = goal
    while node is not None:                       # walk back: Hill, Dock, Mall, Fort, Bay
        path.append(node)
        node = parent[node]
    return path[::-1]

route = fewest_stops(metro, "Bay", "Hill")
print(route, "-", len(route) - 1, "stops")
print(fewest_stops(metro, "Zoo", "Fort"))
print(fewest_stops({"X": [], "Y": []}, "X", "Y"))
```

Output:

```
['Bay', 'Fort', 'Mall', 'Dock', 'Hill'] - 4 stops
['Zoo', 'Park', 'Bay', 'Fort']
None
```

There are other 4-stop routes, such as Bay, Park, Zoo, Dock, Hill. BFS returns the one it found first, which depends on the order of the neighbour lists. Time O(V + E), space O(V).

Remember the limit: BFS counts **edges**, not minutes. If tracks take different times, the fewest stops may not be the fastest journey. That needs Dijkstra's algorithm (Section 12).

---

## 7. Depth-First Search

Imagine exploring a maze with one rule: keep walking forward; when you hit a dead end, walk back to the last junction and try the next way. That is **depth-first search**. It goes as deep as it can along one path before it tries another.

![Recursive DFS from Bay goes Bay, Fort, Mall, Park, Zoo, Dock, Hill: one long path before it backs up. Solid arrows are the calls DFS made; dashed lines lead to stations that were already visited. At the deepest point seven calls are waiting on the call stack, from dfs Bay at the bottom to dfs Hill on top.](images/dfs-order.svg)

Recursion (Topic 7) gives DFS almost for free, because the call stack remembers the way back. Visit a vertex, then call DFS on each neighbour you have not seen.

```python
def dfs(graph, node, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(node)
    order.append(node)
    for nxt in graph[node]:
        if nxt not in visited:
            dfs(graph, nxt, visited, order)       # go deeper before trying the next neighbour
    return order

print(dfs(metro, "Bay"))
```

Output:

```
['Bay', 'Fort', 'Mall', 'Park', 'Zoo', 'Dock', 'Hill']
```

Compare it with BFS, which gave `Bay, Fort, Park, Mall, Zoo, Dock, Hill`. DFS went Bay, Fort, Mall and then on to Park through Mall, instead of going back to Bay's second neighbour. It is still O(V + E) time. The space is O(V) for the visited set plus the recursion depth, which can be V for a graph shaped like a long line. Python's recursion limit is about 1,000, so for big graphs use the stack version below.

The `visited=None` default is deliberate. A default of `visited=set()` would be created once and shared by every call of `dfs`, so a second search would start with old stations already marked.

### DFS with a stack

You can replace the call stack with your own list used as a stack (Topic 5). Pop a vertex from the top; if it is already visited, skip it; otherwise visit it and push its unvisited neighbours. Push them in reverse order so the first neighbour is popped first, and the order matches the recursive version.

![Iterative DFS with a stack, one row per pop. Took Bay: stack Park, Fort. Took Fort: Park, Mall. Took Mall: Park, Dock, Park. Took Park: Park, Dock, Zoo. Took Zoo: Park, Dock, Dock. Took Dock: Park, Dock, Hill. Took Hill: Park, Dock. Then Dock and Park are popped again and skipped because they were already visited.](images/dfs-stack.svg)

```python
def dfs_stack(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()                        # the top: last in, first out
        if node in visited:
            print(f"skip {node:<4}  stack: {stack}")
            continue
        visited.add(node)
        order.append(node)
        for nxt in reversed(graph[node]):
            if nxt not in visited:
                stack.append(nxt)
        print(f"took {node:<4}  stack: {stack}")
    return order

print(dfs_stack(metro, "Bay"))
```

Output:

```
took Bay   stack: ['Park', 'Fort']
took Fort  stack: ['Park', 'Mall']
took Mall  stack: ['Park', 'Dock', 'Park']
took Park  stack: ['Park', 'Dock', 'Zoo']
took Zoo   stack: ['Park', 'Dock', 'Dock']
took Dock  stack: ['Park', 'Dock', 'Hill']
took Hill  stack: ['Park', 'Dock']
skip Dock  stack: ['Park']
skip Park  stack: []
['Bay', 'Fort', 'Mall', 'Park', 'Zoo', 'Dock', 'Hill']
```

A station can sit on the stack twice (Park and Dock do), because here a vertex is marked visited when it is **popped**, not when it is pushed. The stack can grow to O(E) entries, which is still fine. The only difference from BFS is the container: swap the queue for a stack and breadth-first becomes depth-first.

---

## 8. Connected Components

A party has guests who know each other in separate groups. How many separate groups are there? In graph terms: how many **connected components**? The method is a loop around a search. Go through every person. If a person has not been seen yet, they start a new group: run a DFS or BFS from them and mark everyone it reaches. The number of searches you start is the number of groups.

![Six guests at a party form three friend groups. Asha, Ben and Chen all know each other through friendships. Dev and Eva know each other. Gus knows nobody. A search starts at the first unseen person of each group, Asha, Dev and Gus, so three searches means three groups.](images/components.svg)

```python
def friend_groups(people, pairs):
    graph = {p: [] for p in people}               # everyone, even people with no friends
    for a, b in pairs:
        graph[a].append(b)
        graph[b].append(a)
    seen = set()
    groups = []
    for person in people:
        if person in seen:
            continue
        seen.add(person)                          # a new group starts here
        stack = [person]
        group = []
        while stack:
            cur = stack.pop()
            group.append(cur)
            for f in graph[cur]:
                if f not in seen:
                    seen.add(f)
                    stack.append(f)
        groups.append(sorted(group))
    return groups

people = ["Asha", "Ben", "Chen", "Dev", "Eva", "Gus"]
groups = friend_groups(people, friendships)
print(len(groups), "groups:", groups)
```

Output:

```
3 groups: [['Asha', 'Ben', 'Chen'], ['Dev', 'Eva'], ['Gus']]
```

Every person and every friendship is handled once over the whole loop, not once per group, so the total is still O(V + E) time and O(V) space. Gus has no friends but is still a group of one, which is why the graph starts with every person. Topic 15 solves the same problem with union-find, which also handles friendships that arrive one at a time.

---

## 9. Number of Islands

A satellite photo of the sea is a grid: `"1"` is land and `"0"` is water. An island is a group of land cells joined up, down, left or right. "How many islands are there?" is one of the most asked graph questions, and there is no graph in sight. The trick is to **see the grid as a graph**: every land cell is a vertex, and it has an edge to each of its up to 4 land neighbours. Then counting islands is counting connected components.

![On the left, a 4 by 5 grid of land and water. Island A covers four cells in the top left, island B three cells on the right, and island C one cell in the bottom left. On the right, one land cell is a vertex with up to four neighbours: up, down, left and right; diagonal cells are not neighbours.](images/islands.svg)

```python
def count_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    sizes = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or (r, c) in seen:
                continue
            seen.add((r, c))                      # a new island starts here
            stack = [(r, c)]
            size = 0
            while stack:
                cr, cc = stack.pop()
                size += 1
                for nr, nc in ((cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1" and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            sizes.append(size)
    return len(sizes), sizes

sea = [
    "11000",
    "11010",
    "00011",
    "10000",
]
print(count_islands(sea))
```

Output:

```
(3, [4, 3, 1])
```

The four neighbours are written as a tuple of `(row, column)` offsets, and the bounds check `0 <= nr < rows` keeps the search inside the grid. A grid of R rows and C columns has R x C vertices and at most 4 edges each, so the cost is O(R x C) time and O(R x C) space for the seen set. Many solutions save that space by overwriting land with `"0"` as they go, but that changes the caller's grid; say so in an interview.

---

## 10. Cycle Detection

A loop in a graph is sometimes useful (a circle metro line) and sometimes a bug: a spreadsheet where cell A1 uses B1 and B1 uses A1 can never be computed. To detect a cycle in an **undirected** graph, run DFS and remember the **parent**, the vertex you came from. If you meet a neighbour that is already visited and is not your parent, you have found a second way to reach it, which means a loop.

![Two undirected graphs searched with DFS. Left: the line A, B, C. From B, the visited neighbour A is B's parent, the edge it arrived on, so there is no cycle. Right: Bay, Fort, Mall and Park in a square. DFS goes Bay, Fort, Mall, Park; from Park it sees Bay, which is visited and is not Park's parent, so there is a cycle.](images/cycle-undirected.svg)

```python
def has_cycle_undirected(graph):
    visited = set()
    for start in graph:
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, None)]                   # (vertex, the vertex we came from)
        while stack:
            node, parent = stack.pop()
            for nxt in graph[node]:
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append((nxt, node))
                elif nxt != parent:
                    return True                   # seen before, and not the way back
    return False

line = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
print(has_cycle_undirected(metro))
print(has_cycle_undirected(line))
```

Output:

```
True
False
```

The parent check matters because in an undirected graph every edge appears in both lists. From B you see A again, but that is just the edge you arrived on, not a loop. Time O(V + E), space O(V).

### Cycles in directed graphs

In a directed graph the parent trick does not work. Arrows A to C and B to C both reach C, which is no loop. Instead, track the vertices **on the current path**. Give every vertex one of three colours: white (not visited), gray (on the path right now), black (finished, every route from it explored). Reaching a gray vertex means you followed arrows back into your own path: a cycle.

![Three colours for directed cycle detection. Left: Maths, Physics and Robotics are finished, marked black. Art also points to Robotics, but a finished course is safe, so there is no cycle. Right: Maths points to Physics, Physics to Robotics, and Robotics back to Maths. All three are gray, on the current path, so the arrow back to Maths closes a cycle.](images/cycle-directed.svg)

```python
WHITE, GRAY, BLACK = 0, 1, 2

def has_cycle_directed(graph):
    colour = {node: WHITE for node in graph}

    def visit(node):
        colour[node] = GRAY                       # on the current path
        for nxt in graph[node]:
            if colour[nxt] == GRAY:
                return True                       # an arrow back into the path
            if colour[nxt] == WHITE and visit(nxt):
                return True
        colour[node] = BLACK                      # fully explored, safe
        return False

    return any(colour[n] == WHITE and visit(n) for n in graph)

courses = {"Maths": ["Physics"], "Physics": ["Robotics"], "Robotics": []}
loop = {"Maths": ["Physics"], "Physics": ["Robotics"], "Robotics": ["Maths"]}
print(has_cycle_directed(courses))
print(has_cycle_directed(loop))
```

Output:

```
False
True
```

A black vertex is safe to meet again: everything after it has already been checked, and none of it led back. Time O(V + E), space O(V).

---

## 11. Topological Sort

Getting dressed has rules: pants before shoes, socks before shoes, shirt before tie, tie and belt before jacket. A **topological order** is any order that follows every rule, so every arrow points forward. Course prerequisites, build systems and spreadsheet recalculation all need one.

![Getting dressed as a graph of arrows: socks and pants before shoes, pants and shirt before belt, shirt before tie, belt and tie before jacket. Each item shows its in-degree. Kahn's algorithm starts with pants, socks and shirt, which have in-degree 0, and takes items from the queue one at a time. The final order is pants, socks, shirt, shoes, belt, tie, jacket.](images/kahn.svg)

**Kahn's algorithm** does it with in-degrees. The in-degree of a task is how many tasks must happen before it. A task with in-degree 0 is ready now.

1. Count the in-degree of every task.
2. Put every task with in-degree 0 in a queue.
3. Take a task from the queue and add it to the order. For each task that was waiting on it, subtract 1 from its in-degree. If that reaches 0, it is ready: add it to the queue.
4. If the order has fewer tasks than the graph, the rest are stuck in a cycle and no valid order exists.

```python
def kahn(graph):
    indegree = {node: 0 for node in graph}
    for node in graph:
        for nxt in graph[node]:
            indegree[nxt] += 1
    queue = deque(n for n in graph if indegree[n] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1                    # one requirement done
            if indegree[nxt] == 0:
                queue.append(nxt)                 # all requirements done: ready
    return order if len(order) == len(graph) else []

dressing = {
    "pants":  ["shoes", "belt"],
    "socks":  ["shoes"],
    "shirt":  ["belt", "tie"],
    "shoes":  [],
    "belt":   ["jacket"],
    "tie":    ["jacket"],
    "jacket": [],
}
print(kahn(dressing))
print(kahn(loop))                                 # Maths -> Physics -> Robotics -> Maths
```

Output:

```
['pants', 'socks', 'shirt', 'shoes', 'belt', 'tie', 'jacket']
[]
```

An arrow `a -> b` here means "a comes before b". Many valid orders usually exist; Kahn's algorithm returns one of them. Every task enters the queue once and every arrow is followed once: O(V + E) time, O(V) space. A topological order only exists for a directed graph with no cycles, called a **DAG** (directed acyclic graph). The empty result for `loop` is how the "Course Schedule" interview problem detects an impossible timetable.

---

## 12. Dijkstra's Algorithm

On a road map the roads take different times. BFS would find the route with the fewest roads, but a route with three short roads can beat one long road. **Dijkstra's algorithm** finds the cheapest route when every edge weight is zero or more.

![A town with five places joined by roads labelled with minutes. The fastest route from Home to Work, drawn with arrows, is Home, Park, Shop, Bank, Work: 1 plus 2 plus 1 plus 3 is 7 minutes. The route with the fewest roads, Home, Shop, Work, takes 4 plus 6, which is 10 minutes. Each place shows its best time from Home: 0, 1, 3, 4 and 7.](images/dijkstra-map.svg)

The idea: keep the best known time to every place, starting with 0 for home and infinity for everything else. Use a **min-heap** (Topic 11) of `(time, place)` to always pick the closest place not yet settled. When a place comes off the heap, its time is final, because every other route would have to pass through a place that is already farther away. Then try every road out of it: if going this way is faster than the best known time to the neighbour, update it and push the new time.

```python
import heapq

town = {
    "Home": {"Park": 1, "Shop": 4},
    "Park": {"Home": 1, "Shop": 2, "Bank": 5},
    "Shop": {"Home": 4, "Park": 2, "Bank": 1, "Work": 6},
    "Bank": {"Park": 5, "Shop": 1, "Work": 3},
    "Work": {"Shop": 6, "Bank": 3},
}

def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    parent = {start: None}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)             # the closest place not yet settled
        if d > dist[node]:
            continue                              # an old, worse entry: skip it
        for nxt, minutes in graph[node].items():
            new = d + minutes
            if new < dist[nxt]:                   # a faster way to nxt
                dist[nxt] = new
                parent[nxt] = node
                heapq.heappush(heap, (new, nxt))
    return dist, parent

dist, parent = dijkstra(town, "Home")
print(dist)
path, node = [], "Work"
while node is not None:
    path.append(node)
    node = parent[node]
print(path[::-1], dist["Work"], "minutes")
```

Output:

```
{'Home': 0, 'Park': 1, 'Shop': 3, 'Bank': 4, 'Work': 7}
['Home', 'Park', 'Shop', 'Bank', 'Work'] 7 minutes
```

The direct road from Home to Shop takes 4 minutes, but Home, Park, Shop takes 3. The fastest way to Work uses four roads, while the route with the fewest roads, Home, Shop, Work, takes 10 minutes.

### Dijkstra step by step

The heap can hold an old entry for a place after a better time was found, such as `(4, "Shop")` after Shop improved to 3. Instead of deleting it from the middle of the heap, which is slow, the `d > dist[node]` check skips it when it comes out. This trace prints the best known times after each place is settled:

![Dijkstra from Home, one row per heap pop, with the best known time to each place and the heap after the step. Settle Home 0: Park 1, Shop 4. Settle Park 1: Shop improves to 3, Bank 6. Settle Shop 3: Bank improves to 4, Work 9. Settle Bank 4: Work improves to 7. Old entries Shop 4 and Bank 6 are skipped. Settle Work 7. The old entry Work 9 is skipped and the heap is empty.](images/dijkstra-table.svg)

```python
def dijkstra_trace(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            print(f"skip   {node} {d} (old entry)")
            continue
        for nxt, minutes in graph[node].items():
            if d + minutes < dist[nxt]:
                dist[nxt] = d + minutes
                heapq.heappush(heap, (dist[nxt], nxt))
        table = "  ".join(f"{k}={'-' if v == float('inf') else v}" for k, v in dist.items())
        print(f"settle {node} {d}:  {table}")

dijkstra_trace(town, "Home")
```

Output:

```
settle Home 0:  Home=0  Park=1  Shop=4  Bank=-  Work=-
settle Park 1:  Home=0  Park=1  Shop=3  Bank=6  Work=-
settle Shop 3:  Home=0  Park=1  Shop=3  Bank=4  Work=9
settle Bank 4:  Home=0  Park=1  Shop=3  Bank=4  Work=7
skip   Shop 4 (old entry)
skip   Bank 6 (old entry)
settle Work 7:  Home=0  Park=1  Shop=3  Bank=4  Work=7
skip   Work 9 (old entry)
```

Each edge can push one entry, so the heap holds at most O(E) items and each push or pop is O(log E). That is the same as O(log V), because E is at most V^2 and log(V^2) = 2 log V. Dijkstra's algorithm is **O((V + E) log V)** time and O(V + E) space. It does **not** work with negative weights: a settled time could later be beaten by a road that subtracts time. For those, interviews expect you to name the Bellman-Ford algorithm.

---

## 13. Choosing BFS, DFS or Dijkstra

All three searches visit every vertex they can reach. They differ in the container that decides which vertex comes next: a queue, a stack or a heap. Read the question, then pick the tool from this table.

![A decision chart. If the edges have weights, use Dijkstra with a heap. If not, and the question asks for the fewest steps or for levels, use BFS with a queue. If not, and tasks depend on each other, use topological sort. Otherwise, to check reachability, count groups or find cycles, use DFS with a stack or recursion.](images/choose-search.svg)

| The question asks | Use | Why |
|---|---|---|
| Fewest steps, stops or moves, all edges equal | BFS | it reaches each vertex first by the fewest edges |
| Everyone within k steps, level by level | BFS | the queue keeps the layers in order |
| Can A reach B at all? | BFS or DFS | both visit everything reachable |
| Count groups, islands or regions | DFS or BFS in a loop | one search per new group |
| Find a cycle, or explore every path | DFS | the current path is on the stack |
| Order tasks with dependencies | topological sort (Kahn's BFS or DFS) | arrows must all point forward |
| Cheapest or fastest route, weights 0 or more | Dijkstra | the heap always settles the closest vertex |
| Cheapest route with negative weights | Bellman-Ford | Dijkstra's settled times could be wrong |
| Connect everything at the lowest cost | Kruskal (Topic 15), or Prim's algorithm | a spanning tree, not a single path |

A quick rule: "shortest" with no weights means BFS. "Shortest" with weights means Dijkstra. "All", "any", "count" or "detect" usually means DFS.

---

## 14. Big O of Graph Algorithms

Why is a graph search O(V + E) and not O(V x E)? Count what the search touches. Every vertex enters the queue or stack once and leaves once: that is V steps. When a vertex leaves, the search reads its list of neighbours. Over the whole search, those lists add up to E entries for a directed graph and 2E for an undirected one, because each edge is listed at both ends. V steps plus about E steps is O(V + E).

![The metro's adjacency list. BFS takes each of the 7 stations out of the queue once, and reads each of the 16 neighbour entries once, because the 8 edges appear at both ends. That is 7 plus 16, 23 steps: O(V plus E), not V times E.](images/big-o-ve.svg)

```python
calls = {"vertices": 0, "edge checks": 0}

def bfs_counted(graph, start):
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        calls["vertices"] += 1
        for nxt in graph[node]:
            calls["edge checks"] += 1
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)

bfs_counted(metro, "Bay")
print(calls, "V + 2E =", 7 + 2 * 8)
```

Output:

```
{'vertices': 7, 'edge checks': 16} V + 2E = 23
```

| Algorithm | Time | Space |
|---|---|---|
| Build an adjacency list from an edge list | O(V + E) | O(V + E) |
| BFS, DFS, shortest path by stops | O(V + E) | O(V) |
| Connected components, islands on an R x C grid | O(V + E), O(R x C) | O(V), O(R x C) |
| Cycle detection, undirected or directed | O(V + E) | O(V) |
| Topological sort (Kahn's) | O(V + E) | O(V) |
| Dijkstra with a heap | O((V + E) log V) | O(V + E) |
| Any search on an adjacency matrix | O(V^2) | O(V^2) for the matrix |

The last row explains why lists beat matrices for search: with a matrix, finding the neighbours of a vertex means scanning a whole row of V cells, even when it has only 2 neighbours.

---

## 15. Graphs in Real Software

| Software | Vertices and edges | Algorithm |
|---|---|---|
| Map and ride apps | junctions and roads weighted by travel time | Dijkstra, and faster versions of it such as A* |
| Social networks | people and friendships or follows | BFS for "people you may know" and degrees of separation |
| Web crawlers | pages and links (directed) | BFS from a few start pages, with a visited set of URLs |
| Package managers (`pip`, `npm`) | packages and "depends on" arrows | topological sort to choose the install order, cycle detection for errors |
| Network routing on the internet | routers and cables weighted by delay | shortest path algorithms such as Dijkstra in the OSPF protocol |
| Spreadsheets | cells and "uses the value of" arrows | topological sort to recalculate, cycle detection for circular references |
| Image editors, paint bucket fill | pixels and their 4 neighbours | BFS or DFS flood fill, the islands algorithm |
| Garbage collection in Python | objects and references | a search from the live objects; unreached objects are freed |

The interview lesson is the same in every row: first say what the vertices and edges are. Once the problem is a graph, the algorithm is usually one you already know.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| BFS or DFS without a `visited` set | program never ends, or `RecursionError` | the search walks round a cycle forever | add a set, and check it before adding a neighbour |
| `visited.add(node)` only after `popleft()` in BFS | slow, and wrong distances in some versions | the same vertex is added to the queue many times | mark a vertex when you add it to the queue |
| `queue.pop(0)` on a list | slow: O(V^2) on large graphs | `pop(0)` shifts every item | `collections.deque` and `popleft()` |
| `graph[a].append(b)` only, for friendships | some vertices cannot reach others | an undirected edge must be stored at both ends | also `graph[b].append(a)` |
| `def dfs(node, visited=set()):` | second search finds nothing | the default set is shared by every call | `visited=None`, then create the set inside |
| `graph = defaultdict(list)` and `for v in graph:` with `graph[x]` reads inside | `RuntimeError: dictionary changed size during iteration` | reading a missing key adds it | use `graph.get(x, [])`, or start with every vertex |
| Recursive DFS on a 1,000 x 1,000 grid | `RecursionError: maximum recursion depth exceeded` | one call per cell on a long path | use an explicit stack |
| `grid[r - 1][c]` with no bounds check | wrong answer: `grid[-1]` reads the last row | negative indexes wrap around in Python | check `0 <= r < rows and 0 <= c < cols` first |
| Dijkstra with a negative road weight | wrong answer | a settled distance can still get shorter | use Bellman-Ford |

---

## Summary

```python
from collections import deque, defaultdict
import heapq

graph = defaultdict(list)                      # adjacency list: O(V + E) memory
for a, b in edges:
    graph[a].append(b); graph[b].append(a)     # both ends when undirected

# BFS: queue, mark when added. Fewest edges. O(V + E)
seen, q = {s}, deque([s])
while q:
    u = q.popleft()
    for v in graph[u]:
        if v not in seen: seen.add(v); parent[v] = u; q.append(v)

# DFS: stack or recursion. Reachability, components, cycles. O(V + E)
def dfs(u):
    seen.add(u)
    for v in graph[u]:
        if v not in seen: dfs(v)

# Grid as a graph: 4 neighbours, check 0 <= r < R and 0 <= c < C
# Cycle: undirected -> visited neighbour that is not the parent; directed -> GRAY vertex
# Kahn: queue of in-degree 0, subtract 1 per arrow; short result means a cycle
# Dijkstra: heap of (dist, node), skip old entries. O((V + E) log V), no negative weights
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why does BFS find the route with the fewest stops, while DFS may not?

**2.** A graph has 1,000,000 vertices and each has about 10 neighbours. Should you store it as an adjacency list or an adjacency matrix? Why?

**3.** What is wrong with this BFS?

```python
def bfs(graph, start):
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        queue.extend(graph[node])
    return order
```

**4.** Kahn's algorithm returns 4 tasks for a graph with 6 tasks. What does that tell you?

**5.** Each road on a map has a travel time. Why is BFS not enough to find the fastest route, and what is the time complexity of the right algorithm?

<details>
<summary>Answers</summary>

1. BFS finishes every vertex 1 edge away before any vertex 2 edges away, so the first time it reaches a vertex is by the fewest edges. DFS follows one route deep first and can reach a vertex by a long route before it tries the short one.
2. An adjacency list. It stores about 10 million entries, O(V + E). A matrix needs 10^12 cells, O(V^2), almost all zeros.
3. It has no visited set. In an undirected graph every edge leads back, so vertices are added again and again and the loop never ends. Add `visited`, and only add neighbours that are not in it.
4. The graph has a cycle. The 2 missing tasks are on a cycle, or wait on a task that is, so their in-degree never reaches 0, and no valid order exists.
5. BFS counts edges, not minutes, so it can pick 2 slow roads over 4 fast ones. Dijkstra's algorithm with a heap finds the fastest route in O((V + E) log V) time, as long as no time is negative.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
