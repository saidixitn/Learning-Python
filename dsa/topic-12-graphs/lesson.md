# Topic 12: Graphs: BFS and DFS

A metro map is a graph: stations are points, and tracks are lines between them. Many real problems are about connected things: roads, flights, web pages, tasks that depend on each other. This topic shows how to store a graph in Python and how to walk through it. Breadth-first search (BFS) spreads out one step at a time. Depth-first search (DFS) follows one route as far as it goes, then backs up. You will use them to find the fewest stops, count islands, find loops and order tasks. Then Dijkstra's algorithm finds the fastest route when roads take different times.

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
| **Adjacency matrix** | A V x V grid where cell `[i][j]` is 1 if there is an edge from `i` to `j` | `matrix[0][1] == 1` |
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

A metro map does not show the real shape of the city. It keeps only **which station connects to which**. That is a graph. The stations are the **vertices** (also called **nodes**). The tracks are the **edges**.

![On the left, a metro map with seven stations: Bay, Fort, Park, Mall, Zoo, Dock and Hill, joined by tracks. On the right, the same map as a graph: each station is a circle, called a vertex, and each track is a line, called an edge. The graph keeps only which station connects to which: 7 vertices and 8 edges.](images/metro-graph.svg)

A tree (Topic 10) is a special graph. It has a root, every other node has one parent, and there are no loops. A general graph has no root, and it can have loops. So graph code always needs a **visited set**. Without one, a search would go round a loop forever.

The usual way to store a graph in Python is a dictionary. Each vertex maps to the list of its neighbours:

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
tracks = sum(len(neighbours) for neighbours in metro.values()) // 2
print(tracks, "tracks")
```

Output:

```
7 stations
One stop from Park: ['Bay', 'Mall', 'Zoo']
8 tracks
```

Each track appears twice, once from each end. So the number of tracks is the total length of all lists divided by 2. This metro has V = 7 vertices and E = 8 edges. The topic uses this `metro` graph throughout.

### Directed and weighted graphs

Some connections work only one way. On a social app, you can follow a singer who does not follow you back. That is a **directed** graph: each edge is an arrow. Some edges also cost more than others. One road takes 2 minutes, another takes 10. That is a **weighted** graph: each edge carries a number.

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

In a directed graph, store each edge once, under the vertex the arrow leaves. In a weighted graph, use a dictionary of dictionaries, or a list of `(neighbour, weight)` pairs.

---

## 2. Degree, Path, Cycle and Component

Four more words come up often. Each one has a simple picture.

![Four small graphs. Degree: vertex C touches three edges, so its degree is 3. Path: A, B, C, D are joined one after another, a path of length 3. Cycle: A, B, C, D and back to A. Components: A, B and C are joined to each other and D and E to each other, with no edge between the groups, so there are 2 components.](images/graph-vocab.svg)

- The **degree** of a vertex is the number of edges touching it. In a directed graph, the **in-degree** counts arrows coming in and the **out-degree** counts arrows going out.
- A **path** is a list of vertices where each one is joined to the next. Its **length** is the number of edges: the number of stops you ride.
- A **cycle** is a path that ends where it started without reusing an edge. The metro has the loop Bay, Fort, Mall, Park, Bay.
- A **connected component** is a group of vertices that can all reach each other. A friend network may split into several separate groups.

```python
degree = {station: len(neighbours) for station, neighbours in metro.items()}
print(degree)
print("Busiest station:", max(degree, key=degree.get))

def is_path(graph, stops):
    return all(second in graph[first] for first, second in zip(stops, stops[1:]))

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

Three stations have degree 3; `max` returns the first one. A useful check: the degrees always add up to `2 * E`, because each edge touches two vertices. Here `2 + 2 + 3 + 3 + 2 + 3 + 1 = 16 = 2 * 8`.

---

## 3. Three Ways to Store a Graph

You can write the same graph down in three ways. Each one is fast at a different question.

![One graph with vertices A, B, C and D and edges A-B, A-C, B-C and C-D, stored three ways. The adjacency list maps A to B and C, B to A and C, C to A, B and D, and D to C. The adjacency matrix is a 4 by 4 grid with a 1 for each edge, in both directions; the cell for B and D is 0. The edge list is just the four pairs.](images/three-ways.svg)

- An **adjacency list** maps each vertex to its neighbours. It uses O(V + E) memory. Listing the neighbours of a vertex takes O(degree). This is the usual choice.
- An **adjacency matrix** is a V x V grid of 0s and 1s. Cell `[i][j]` is 1 when there is an edge from `i` to `j`. It answers "is there an edge between these two?" in O(1). But it always uses O(V^2) memory, even when there are few edges.
- An **edge list** is a plain list of pairs. Problems and files often give graphs this way. Kruskal's algorithm sorts one (Topic 15).

```python
names = ["A", "B", "C", "D"]
edge_list = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]

adj_list = {name: [] for name in names}
for first, second in edge_list:
    adj_list[first].append(second)
    adj_list[second].append(first)

index = {name: i for i, name in enumerate(names)}
matrix = [[0] * len(names) for _ in names]
for first, second in edge_list:
    matrix[index[first]][index[second]] = 1
    matrix[index[second]][index[first]] = 1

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

Most real graphs are **sparse**: each vertex has a few neighbours out of millions. A matrix for 1 million people would need a trillion cells. An adjacency list stores only the friendships.

---

## 4. Building a Graph from an Edge List

Problems usually give you a list of edges, such as `[[0, 1], [1, 2]]`, not an adjacency list. So the first step is to build one. `collections.defaultdict(list)` makes this short: a missing key starts as an empty list.

![Building an adjacency list from four friendship pairs. The first pair, Asha and Ben, adds two entries: Ben to Asha's list and Asha to Ben's list. After all four pairs, Asha has Ben and Chen, Ben has Asha and Chen, Chen has Ben and Asha, Dev has Eva and Eva has Dev. Gus has no friendships, so Gus never appears unless every person is added first.](images/build-graph.svg)

```python
from collections import defaultdict

def build_graph(pairs, directed=False):
    graph = defaultdict(list)
    for first, second in pairs:
        graph[first].append(second)
        if not directed:
            graph[second].append(first)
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

This takes O(V + E) time and space: each edge is handled once.

Watch for two things:

- A vertex with no edges never appears. If the problem says there are `n` vertices, start with `graph = {i: [] for i in range(n)}`.
- Reading `friends["Gus"]` above also added `"Gus"` to the `defaultdict`. This can cause errors inside a loop over the keys.

---

## 5. Breadth-First Search

Drop a stone in a pond. The ripple reaches everything 1 metre away, then 2 metres, then 3. **Breadth-first search** explores a graph the same way: first the start, then every vertex 1 edge away, then every vertex 2 edges away, and so on.

![BFS on the metro from Bay, one row per step. Take Bay: the queue becomes Fort, Park. Take Fort: Park, Mall. Take Park: Mall, Zoo. Take Mall: Zoo, Dock. Take Zoo: Dock. Take Dock: Hill. Take Hill: empty. The visited set grows as stations are added to the queue. The map shows the visit order 1 to 7.](images/bfs-frames.svg)

BFS uses a **queue** (Topic 5): first in, first out.

1. Take the vertex at the front of the queue.
2. Add each neighbour you have not seen yet to the back.
3. Mark a vertex as visited **when you add it to the queue**, not when you take it out. Then no vertex is added twice.

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        station = queue.popleft()                 # O(1) from the front
        order.append(station)
        for neighbour in graph[station]:
            if neighbour not in visited:
                visited.add(neighbour)            # mark when added, not when taken
                queue.append(neighbour)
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

When Park is taken, Mall is already in the queue (Fort found it), so Park only adds Zoo. Each station enters and leaves the queue once. Each neighbour list is read once. So BFS takes **O(V + E) time** and **O(V) space**.

### Distance layers

BFS finishes everything 1 step away before anything 2 steps away. So it always reaches a vertex first by the fewest edges. Store a distance for each vertex instead of a plain visited set, and BFS gives the number of stops to every station.

![The metro redrawn by BFS layer from Bay. Layer 0 is Bay. Layer 1 is Fort and Park. Layer 2 is Mall and Zoo. Layer 3 is Dock. Layer 4 is Hill. Every edge joins neighbouring layers, so each layer is the number of stops from Bay, like ripples spreading from a stone dropped in a pond.](images/bfs-layers.svg)

```python
def bfs_distances(graph, start):
    dist = {start: 0}                             # also works as the visited set
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return dist

stops = bfs_distances(metro, "Bay")
print(stops)
layers = defaultdict(list)
for station, count in stops.items():
    layers[count].append(station)
for count in sorted(layers):
    print(count, "stops:", layers[count])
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

A social app uses the same idea for "people you may know": friends are layer 1, friends of friends are layer 2.

---

## 6. Shortest Path with BFS

What is the route from Bay to Hill with the **fewest stops**? In an unweighted graph, BFS answers this. Add a **parent** dictionary: when BFS first reaches a station, record which station it came from. At the end, follow the parents back from the goal to the start, then reverse the list.

![BFS from Bay records a parent for each station: Fort and Park came from Bay, Mall from Fort, Zoo from Park, Dock from Mall and Hill from Dock. To rebuild the route, start at Hill and follow the parents back: Hill, Dock, Mall, Fort, Bay, then None. Reversed, the route is Bay, Fort, Mall, Dock, Hill: 4 stops.](images/shortest-path.svg)

```python
def fewest_stops(graph, start, goal):
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            break                                 # BFS reached it first by the fewest edges
        for neighbour in graph[node]:
            if neighbour not in parent:
                parent[neighbour] = node
                queue.append(neighbour)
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

Other 4-stop routes exist, such as Bay, Park, Zoo, Dock, Hill. BFS returns the one it finds first, which depends on the order of the neighbour lists. Time O(V + E), space O(V).

BFS counts **edges**, not minutes. If tracks take different times, the fewest stops may not be the fastest trip. For that, use Dijkstra's algorithm (Section 12).

---

## 7. Depth-First Search

Picture exploring a maze. Keep walking forward. At a dead end, walk back to the last junction and try the next way. That is **depth-first search**: it goes as deep as it can along one path before it tries another.

![Recursive DFS from Bay goes Bay, Fort, Mall, Park, Zoo, Dock, Hill: one long path before it backs up. Solid arrows are the calls DFS made; dashed lines lead to stations that were already visited. At the deepest point seven calls are waiting on the call stack, from dfs Bay at the bottom to dfs Hill on top.](images/dfs-order.svg)

Recursion (Topic 7) fits DFS well, because the call stack remembers the way back. Visit a vertex, then call DFS on each neighbour you have not seen.

```python
def dfs(graph, node, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited, order)  # go deeper before trying the next neighbour
    return order

print(dfs(metro, "Bay"))
```

Output:

```
['Bay', 'Fort', 'Mall', 'Park', 'Zoo', 'Dock', 'Hill']
```

BFS gave `Bay, Fort, Park, Mall, Zoo, Dock, Hill`. DFS went Bay, Fort, Mall, and then reached Park through Mall. It did not go back to Bay's second neighbour first.

DFS is also O(V + E) time. Space is O(V) for the visited set plus the recursion depth, which can reach V. Python's default recursion limit is 1,000 calls, so use the stack version below for big graphs.

Why `visited=None` and not `visited=set()`? A default value is created only once. A `set()` default would be shared by every call, so a second search would start with old stations already marked.

### DFS with a stack

You can replace the call stack with your own list used as a stack (Topic 5):

![Iterative DFS with a stack, one row per pop. Took Bay: stack Park, Fort. Took Fort: Park, Mall. Took Mall: Park, Dock, Park. Took Park: Park, Dock, Zoo. Took Zoo: Park, Dock, Dock. Took Dock: Park, Dock, Hill. Took Hill: Park, Dock. Then Dock and Park are popped again and skipped because they were already visited.](images/dfs-stack.svg)

1. Pop a vertex from the top.
2. If it is already visited, skip it.
3. Otherwise, visit it and push its unvisited neighbours.

Push the neighbours in reverse order. Then the first neighbour is popped first, and the order matches the recursive version.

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
        for neighbour in reversed(graph[node]):
            if neighbour not in visited:
                stack.append(neighbour)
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

Here a vertex is marked visited when it is **popped**, not when it is pushed. So a station can be on the stack twice, like Park and Dock. The stack can grow to O(E) entries, which is fine.

Compare this with BFS. The only real difference is the container: a stack instead of a queue.

---

## 8. Connected Components

A party has guests who know each other in separate groups. How many groups are there? In graph terms: how many **connected components**?

![Six guests at a party form three friend groups. Asha, Ben and Chen all know each other through friendships. Dev and Eva know each other. Gus knows nobody. A search starts at the first unseen person of each group, Asha, Dev and Gus, so three searches means three groups.](images/components.svg)

Go through every person. If a person has not been seen yet, they start a new group. Run a DFS or BFS from them and mark everyone it reaches. The number of searches you start is the number of groups.

```python
def friend_groups(people, pairs):
    graph = {person: [] for person in people}     # everyone, even people with no friends
    for first, second in pairs:
        graph[first].append(second)
        graph[second].append(first)
    seen = set()
    groups = []
    for person in people:
        if person in seen:
            continue
        seen.add(person)                          # a new group starts here
        stack = [person]
        group = []
        while stack:
            current = stack.pop()
            group.append(current)
            for friend in graph[current]:
                if friend not in seen:
                    seen.add(friend)
                    stack.append(friend)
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

Each person and each friendship is handled once in total, not once per group. So this is still O(V + E) time and O(V) space. Gus has no friends but is still a group of one. That is why the graph starts with every person. Topic 15 solves the same problem with union-find.

---

## 9. Number of Islands

A map of the sea is a grid: `"1"` is land and `"0"` is water. An island is a group of land cells joined up, down, left or right. How many islands are there?

![On the left, a 4 by 5 grid of land and water. Island A covers four cells in the top left, island B three cells on the right, and island C one cell in the bottom left. On the right, one land cell is a vertex with up to four neighbours: up, down, left and right; diagonal cells are not neighbours.](images/islands.svg)

There is no graph given, but you can **see the grid as a graph**. Each land cell is a vertex. It has an edge to each of its up to 4 land neighbours. Counting islands is then counting connected components.

```python
def count_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    sizes = []
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "1" or (row, col) in seen:
                continue
            seen.add((row, col))                  # a new island starts here
            stack = [(row, col)]
            size = 0
            while stack:
                cell_row, cell_col = stack.pop()
                size += 1
                neighbours = ((cell_row - 1, cell_col), (cell_row + 1, cell_col),
                              (cell_row, cell_col - 1), (cell_row, cell_col + 1))
                for next_row, next_col in neighbours:
                    inside = 0 <= next_row < rows and 0 <= next_col < cols
                    if inside and grid[next_row][next_col] == "1" and (next_row, next_col) not in seen:
                        seen.add((next_row, next_col))
                        stack.append((next_row, next_col))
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

The check `0 <= next_row < rows` keeps the search inside the grid. A grid of R rows and C columns has R x C vertices, each with at most 4 edges. So the cost is O(R x C) time, and O(R x C) space for the `seen` set.

Some solutions save that space by overwriting land with `"0"` as they go. That changes the caller's grid, so only do it when that is allowed.

---

## 10. Cycle Detection

A loop in a graph can be fine (a circle metro line) or a bug. For example, if spreadsheet cell A1 uses B1 and B1 uses A1, neither can be computed.

![Two undirected graphs searched with DFS. Left: the line A, B, C. From B, the visited neighbour A is B's parent, the edge it arrived on, so there is no cycle. Right: Bay, Fort, Mall and Park in a square. DFS goes Bay, Fort, Mall, Park; from Park it sees Bay, which is visited and is not Park's parent, so there is a cycle.](images/cycle-undirected.svg)

To find a cycle in an **undirected** graph, run DFS and remember each vertex's **parent**: the vertex you came from. If you meet a neighbour that is already visited and is not your parent, you found a second way to reach it. That means a loop.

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
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append((neighbour, node))
                elif neighbour != parent:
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

Why the parent check? In an undirected graph, every edge is in both lists. From B you see A again, but that is just the edge you came along, not a loop. Time O(V + E), space O(V).

### Cycles in directed graphs

The parent check does not work with arrows. Arrows A to C and B to C both reach C, but that is not a loop. Instead, track the vertices **on the current path**. Give every vertex one of three colours:

![Three colours for directed cycle detection. Left: Maths, Physics and Robotics are finished, marked black. Art also points to Robotics, but a finished course is safe, so there is no cycle. Right: Maths points to Physics, Physics to Robotics, and Robotics back to Maths. All three are gray, on the current path, so the arrow back to Maths closes a cycle.](images/cycle-directed.svg)

- **White**: not visited yet.
- **Gray**: on the current path.
- **Black**: finished; every route from it was checked.

Reaching a gray vertex means you followed arrows back into your own path. That is a cycle.

```python
WHITE, GRAY, BLACK = 0, 1, 2

def has_cycle_directed(graph):
    colour = {node: WHITE for node in graph}

    def visit(node):
        colour[node] = GRAY                       # on the current path
        for neighbour in graph[node]:
            if colour[neighbour] == GRAY:
                return True                       # an arrow back into the path
            if colour[neighbour] == WHITE and visit(neighbour):
                return True
        colour[node] = BLACK                      # fully explored, safe
        return False

    return any(colour[node] == WHITE and visit(node) for node in graph)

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

Meeting a black vertex again is safe: everything after it was already checked. Time O(V + E), space O(V).

---

## 11. Topological Sort

Getting dressed has rules: pants and socks before shoes, shirt before tie, tie and belt before jacket. A **topological order** is any order that follows every rule, so every arrow points forward. Course prerequisites and build tools need this too.

![Getting dressed as a graph of arrows: socks and pants before shoes, pants and shirt before belt, shirt before tie, belt and tie before jacket. Each item shows its in-degree. Kahn's algorithm starts with pants, socks and shirt, which have in-degree 0, and takes items from the queue one at a time. The final order is pants, socks, shirt, shoes, belt, tie, jacket.](images/kahn.svg)

**Kahn's algorithm** uses in-degrees. The in-degree of a task is how many tasks must happen before it. A task with in-degree 0 is ready now.

1. Count the in-degree of every task.
2. Put every task with in-degree 0 in a queue.
3. Take a task from the queue and add it to the order. For each task that was waiting on it, subtract 1 from its in-degree. If that reaches 0, add it to the queue.
4. If the order has fewer tasks than the graph, the rest are stuck in a cycle. No valid order exists.

```python
def topological_order(graph):
    indegree = {node: 0 for node in graph}
    for node in graph:
        for neighbour in graph[node]:
            indegree[neighbour] += 1
    queue = deque(node for node in graph if indegree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            indegree[neighbour] -= 1              # one requirement done
            if indegree[neighbour] == 0:
                queue.append(neighbour)           # all requirements done: ready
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
print(topological_order(dressing))
print(topological_order(loop))                    # Maths -> Physics -> Robotics -> Maths
```

Output:

```
['pants', 'socks', 'shirt', 'shoes', 'belt', 'tie', 'jacket']
[]
```

An arrow `a -> b` means "a comes before b". There are usually many valid orders; Kahn's algorithm returns one. Every task enters the queue once and every arrow is followed once: O(V + E) time, O(V) space.

A topological order exists only for a directed graph with no cycles, called a **DAG** (directed acyclic graph). The empty result for `loop` shows there is no valid order.

---

## 12. Dijkstra's Algorithm

On a road map, roads take different times. BFS finds the route with the fewest roads. But three short roads can beat one long road. **Dijkstra's algorithm** finds the cheapest route when every edge weight is zero or more.

![A town with five places joined by roads labelled with minutes. The fastest route from Home to Work, drawn with arrows, is Home, Park, Shop, Bank, Work: 1 plus 2 plus 1 plus 3 is 7 minutes. The route with the fewest roads, Home, Shop, Work, takes 4 plus 6, which is 10 minutes. Each place shows its best time from Home: 0, 1, 3, 4 and 7.](images/dijkstra-map.svg)

How it works:

1. Keep the best known time to every place: 0 for the start, infinity for the rest.
2. Keep a **min-heap** (Topic 11) of `(time, place)`. Pop the closest place not yet settled. Its time is now final: any other route would pass through a place that is already farther away.
3. Try every road out of that place. If it gives a faster time to a neighbour, update the time and push it on the heap.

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
        time_so_far, node = heapq.heappop(heap)   # the closest place not yet settled
        if time_so_far > dist[node]:
            continue                              # an old, worse entry: skip it
        for neighbour, minutes in graph[node].items():
            new_time = time_so_far + minutes
            if new_time < dist[neighbour]:        # a faster way to the neighbour
                dist[neighbour] = new_time
                parent[neighbour] = node
                heapq.heappush(heap, (new_time, neighbour))
    return dist, parent

dist, parent = dijkstra(town, "Home")
print(dist)
path = []
node = "Work"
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

The direct road from Home to Shop takes 4 minutes, but Home, Park, Shop takes 3. The fastest way to Work uses four roads. The route with the fewest roads, Home, Shop, Work, takes 10 minutes.

### Dijkstra step by step

The heap can keep an old entry after a better time is found, such as `(4, "Shop")` after Shop improved to 3. Removing it from the middle of a heap is slow. So the code leaves it there, and the `time_so_far > dist[node]` check skips it when it comes out. This trace prints the best known times after each place is settled:

![Dijkstra from Home, one row per heap pop, with the best known time to each place and the heap after the step. Settle Home 0: Park 1, Shop 4. Settle Park 1: Shop improves to 3, Bank 6. Settle Shop 3: Bank improves to 4, Work 9. Settle Bank 4: Work improves to 7. Old entries Shop 4 and Bank 6 are skipped. Settle Work 7. The old entry Work 9 is skipped and the heap is empty.](images/dijkstra-table.svg)

```python
def dijkstra_trace(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        time_so_far, node = heapq.heappop(heap)
        if time_so_far > dist[node]:
            print(f"skip   {node} {time_so_far} (old entry)")
            continue
        for neighbour, minutes in graph[node].items():
            if time_so_far + minutes < dist[neighbour]:
                dist[neighbour] = time_so_far + minutes
                heapq.heappush(heap, (dist[neighbour], neighbour))
        table = "  ".join(f"{place}={'-' if best == float('inf') else best}" for place, best in dist.items())
        print(f"settle {node} {time_so_far}:  {table}")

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

Each edge can push at most one entry, so the heap holds O(E) items. Each push or pop costs O(log E), which is the same as O(log V) (because E is at most V^2). So Dijkstra's algorithm is **O((V + E) log V)** time and O(V + E) space.

It does **not** work with negative weights: a settled time could later be beaten by a road that subtracts time. For negative weights, use the Bellman-Ford algorithm.

---

## 13. Choosing BFS, DFS or Dijkstra

All three searches visit every vertex they can reach. They differ in what decides the next vertex: a queue, a stack or a heap. Read the question, then pick from this table.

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

Why is a graph search O(V + E) and not O(V x E)? Count the work:

![The metro's adjacency list. BFS takes each of the 7 stations out of the queue once, and reads each of the 16 neighbour entries once, because the 8 edges appear at both ends. That is 7 plus 16, 23 steps: O(V plus E), not V times E.](images/big-o-ve.svg)

- Every vertex enters the queue or stack once and leaves once: V steps.
- When a vertex leaves, the search reads its neighbour list. Over the whole search, those lists hold E entries (directed) or 2E entries (undirected, since each edge is listed at both ends).

V steps plus about E steps is O(V + E).

```python
counts = {"vertices": 0, "edge checks": 0}

def bfs_counted(graph, start):
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        counts["vertices"] += 1
        for neighbour in graph[node]:
            counts["edge checks"] += 1
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)

bfs_counted(metro, "Bay")
print(counts, "V + 2E =", 7 + 2 * 8)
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

The last row is why adjacency lists are usually better for searching. With a matrix, finding a vertex's neighbours means scanning a whole row of V cells, even if it has only 2 neighbours.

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
| Garbage collectors | objects and references | a search from the objects in use; objects it cannot reach are freed |

In every row, the first step is the same: decide what the vertices and edges are. Once the problem is a graph, the algorithm is usually one you already know.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| BFS or DFS without a `visited` set | program never ends, or `RecursionError` | the search goes round a cycle forever | add a set, and check it before adding a neighbour |
| `visited.add(node)` only after `popleft()` in BFS | slow, and sometimes wrong distances | the same vertex is added to the queue many times | mark a vertex when you add it to the queue |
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

edges = [("A", "B"), ("B", "C"), ("C", "A")]
start = "A"

# Adjacency list: O(V + E) memory
graph = defaultdict(list)
for first, second in edges:
    graph[first].append(second)
    graph[second].append(first)                # both ends when undirected

# BFS: a queue; mark a vertex when you add it. Fewest edges. O(V + E)
seen = {start}
queue = deque([start])
while queue:
    node = queue.popleft()
    for neighbour in graph[node]:
        if neighbour not in seen:
            seen.add(neighbour)
            queue.append(neighbour)

# DFS: a stack or recursion. Reachability, groups, cycles. O(V + E)
def dfs(node, visited):
    visited.add(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(neighbour, visited)

# Grid as a graph: 4 neighbours, check 0 <= row < rows and 0 <= col < cols
# Cycle: undirected -> a visited neighbour that is not the parent; directed -> a GRAY vertex
# Kahn: queue of in-degree 0, subtract 1 per arrow; a short result means a cycle
# Dijkstra: heap of (time, node), skip old entries. O((V + E) log V), no negative weights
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

1. BFS finishes every vertex 1 edge away before any vertex 2 edges away, so it first reaches a vertex by the fewest edges. DFS follows one route deep first, so it can reach a vertex by a long route before it tries the short one.
2. An adjacency list. It stores about 10 million entries, O(V + E). A matrix needs 10^12 cells, O(V^2), almost all zeros.
3. It has no visited set. In an undirected graph every edge leads back, so vertices are added again and again and the loop never ends. Add `visited`, and only add neighbours that are not in it.
4. The graph has a cycle. The 2 missing tasks are on a cycle, or wait on a task that is. Their in-degree never reaches 0, so no valid order exists.
5. BFS counts edges, not minutes, so it can pick 2 slow roads over 4 fast ones. Dijkstra's algorithm with a heap finds the fastest route in O((V + E) log V) time, as long as no time is negative.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
