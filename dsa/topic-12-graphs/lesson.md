# Topic 12: Graphs: BFS and DFS

A graph is a set of vertices joined by edges. It is the data structure for any problem where the connections between items matter: road and rail networks, social networks, links between web pages, and dependencies between tasks or packages.

This topic covers how to store a graph in Python and the two basic ways to traverse one. Breadth-first search (BFS) visits vertices in order of their distance from the start. Depth-first search (DFS) follows one path as far as it goes, then backtracks. With these two traversals you can find shortest paths by number of edges, count connected components, detect cycles and order tasks with dependencies. The topic ends with Dijkstra's algorithm, which finds shortest paths when edges have different weights.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Define vertex, edge, directed and weighted graph, degree, path, cycle and connected component, and identify each in a drawing
- Store a graph as an adjacency list, an adjacency matrix or an edge list, and choose between them by memory and query cost
- Build an adjacency list from a list of edges
- Run BFS by hand, writing down the queue and the visited set after every step
- Find the path with the fewest edges between two vertices with BFS, and rebuild it from a parent dictionary
- Write DFS both recursively and with an explicit stack
- Count connected components, including islands on a grid
- Detect a cycle in an undirected and in a directed graph
- Order tasks with dependencies using topological sort (Kahn's algorithm)
- Find the cheapest path in a weighted graph with Dijkstra's algorithm and `heapq`
- Choose between BFS, DFS and Dijkstra, and state their time and space complexity

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Graph** | A set of vertices together with a set of edges, each edge joining two vertices | a metro network |
| **Vertex (node)** | One element of a graph; V denotes the number of vertices | a station |
| **Edge** | A connection between two vertices; E denotes the number of edges | the track between two stations |
| **Neighbour** | A vertex joined to a given vertex by one edge (in a directed graph, a vertex an edge leads to) | the stations one stop away |
| **Undirected graph** | A graph whose edges can be traversed in both directions | friendship: if Asha is Ben's friend, Ben is Asha's |
| **Directed graph** | A graph whose edges go one way, from a source vertex to a target vertex | following an account on a social platform |
| **Weighted graph** | A graph in which each edge carries a number, such as a distance, time or cost | roads labelled with travel minutes |
| **Degree** | The number of edges that touch a vertex | a station where 3 tracks meet has degree 3 |
| **Path** | A sequence of vertices in which each consecutive pair is joined by an edge; its length is the number of edges | Bay, Park, Zoo |
| **Cycle** | A path that returns to its starting vertex without reusing an edge | Bay, Fort, Mall, Park, Bay |
| **Connected component** | A largest set of vertices in which every vertex can reach every other | one cluster of users who are linked through friendships |
| **Adjacency list** | A mapping from each vertex to the collection of its neighbours | `{"Bay": ["Fort", "Park"]}` |
| **Adjacency matrix** | A V x V table where cell `[i][j]` is 1 if there is an edge from `i` to `j`, else 0 | `matrix[0][1] == 1` |
| **Edge list** | A list of the edges as pairs of vertices | `[("Bay", "Fort"), ...]` |
| **BFS** | Breadth-first search: a traversal that visits vertices in order of their distance in edges from the start, using a FIFO queue | fewest metro stops |
| **DFS** | Depth-first search: a traversal that follows one path as far as possible before backtracking, using a stack or recursion | cycle detection |
| **Visited set** | The vertices a traversal has already reached, so that none is processed twice | `seen = {"Bay"}` |
| **Topological order** | An ordering of a directed graph's vertices in which every edge points from an earlier vertex to a later one | load the orders before cleaning them |
| **In-degree** | The number of edges pointing into a vertex | `join` has in-degree 2 |
| **Out-degree** | The number of edges leaving a vertex | `asha` follows 2 accounts: out-degree 2 |
| **Sparse graph** | A graph in which E is much smaller than the V^2 possible pairs | a social network |
| **Kahn's algorithm** | A topological sort that repeatedly removes a vertex of in-degree 0, using a queue | ordering the tasks of a data pipeline |
| **DAG** | Directed acyclic graph: a directed graph with no cycles | course prerequisites, pipeline tasks |
| **Dijkstra's algorithm** | A shortest-path algorithm for graphs with non-negative edge weights that settles vertices in order of distance using a min-heap | fastest route on a road map |

Terms used from earlier topics: Big O (Topic 1); dictionary and set (Topic 3); stack, queue and `deque` (Topic 5); recursion and the call stack (Topic 7); trees (Topic 10); heaps and `heapq` (Topic 11).

## Recall

1. Which end of a `deque` does `popleft()` remove from, and what is its cost?
2. What is the difference between a stack and a queue?
3. What does `heapq.heappop(h)` return when `h` holds `(distance, name)` tuples?

<details>
<summary>Answers</summary>

1. The left end, the front. It is O(1), while `list.pop(0)` is O(n) because every remaining item shifts (Topic 5).
2. A stack is last in, first out (LIFO): `pop()` removes the most recently added item. A queue is first in, first out (FIFO): `popleft()` removes the item that has waited longest (Topic 5).
3. The tuple with the smallest distance. Tuples compare by their first item, then by the second when the first items are equal (Topic 11).

</details>

---

## 1. What Is a Graph

A graph is a set of **vertices** (also called **nodes**) and a set of **edges**, where each edge joins two vertices. The running example in this topic is a small metro network, in which each station is a vertex and each track between two stations is an edge.

![On the left, a metro map with seven stations: Bay, Fort, Park, Mall, Zoo, Dock and Hill, joined by tracks. On the right, the same map as a graph: each station is a circle, called a vertex, and each track is a line, called an edge. The graph keeps only which station connects to which: 7 vertices and 8 edges.](images/metro-graph.svg)

A graph records only which items are connected. It does not store positions or shapes, and that abstraction is what makes graph algorithms reusable: the BFS that counts stops on a metro also finds degrees of separation in a social network and the pages reachable from a URL.

A tree (Topic 10) is a special case of a graph: it is connected, has no cycles, and usually has one vertex chosen as the root. A general graph has no root and may contain cycles. Every graph traversal therefore keeps a **visited set**; without one, a search that enters a cycle never terminates.

The standard representation in Python is an adjacency list stored as a dictionary that maps each vertex to a list of its neighbours:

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

In an undirected graph each edge appears in two lists, once from each end, so the number of edges is the total length of all lists divided by 2. This network has V = 7 vertices and E = 8 edges. The rest of the topic uses this `metro` graph.

### Directed and weighted graphs

In a **directed** graph each edge has a direction: an edge from `u` to `v` does not imply an edge from `v` to `u`. Following accounts on a social platform is directed, while friendship is undirected. In a **weighted** graph each edge carries a number, usually a distance, a time or a cost. Road networks are weighted by travel time, and computer networks by link latency.

![Three kinds of graph. Undirected: asha, ben and chen are friends, and each line works both ways. Directed: arrows show who follows whom; asha follows ben, but ben does not follow asha. Weighted: roads between Home, Park and Shop are labelled with minutes, 1, 2 and 4.](images/graph-kinds.svg)

```python
follows = {                      # directed: an edge from each account to the accounts it follows
    "asha": ["ben", "chen"],
    "ben":  ["chen"],
    "chen": [],
}
print("asha follows ben:", "ben" in follows["asha"])
print("ben follows asha:", "asha" in follows["ben"])

roads = {                        # weighted: travel minutes on each road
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

In a directed graph, store each edge once, under the vertex it leaves. In a weighted graph, use a dictionary of dictionaries, as above, or a list of `(neighbour, weight)` pairs for each vertex.

---

## 2. Degree, Path, Cycle and Component

Four properties describe the structure of a graph. Each of them is computed or tested by an algorithm later in this topic.

![Four small graphs. Degree: vertex C touches three edges, so its degree is 3. Path: A, B, C, D are joined one after another, a path of length 3. Cycle: A, B, C, D and back to A. Components: A, B and C are joined to each other and D and E to each other, with no edge between the groups, so there are 2 components.](images/graph-vocab.svg)

- The **degree** of a vertex is the number of edges that touch it. In a directed graph, the **in-degree** counts edges coming in and the **out-degree** counts edges going out.
- A **path** is a sequence of vertices in which each consecutive pair is joined by an edge. Its **length** is the number of edges, which on the metro is the number of stops travelled.
- A **cycle** is a path that ends at its starting vertex without reusing an edge. The metro contains the cycle Bay, Fort, Mall, Park, Bay.
- A **connected component** is a largest set of vertices in which every vertex can reach every other. A social network usually splits into several components with no edges between them.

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

Three stations have degree 3, and `max` returns the first of them. The degrees of an undirected graph always sum to `2 * E`, because each edge touches two vertices: here `2 + 2 + 3 + 3 + 2 + 3 + 1 = 16 = 2 * 8`. This is a quick consistency check on any adjacency list you build.

---

## 3. Three Ways to Store a Graph

The same graph can be represented as an adjacency list, an adjacency matrix or an edge list. They differ in memory use and in which queries they answer quickly, so the right choice depends on the size of the graph and on the operations the algorithm performs most.

![One graph with vertices A, B, C and D and edges A-B, A-C, B-C and C-D, stored three ways. The adjacency list maps A to B and C, B to A and C, C to A, B and D, and D to C. The adjacency matrix is a 4 by 4 grid with a 1 for each edge, in both directions; the cell for B and D is 0. The edge list holds the four pairs.](images/three-ways.svg)

- An **adjacency list** maps each vertex to its neighbours. It uses O(V + E) memory, and listing the neighbours of a vertex takes O(degree). Traversals read neighbour lists constantly, so this is the default representation.
- An **adjacency matrix** is a V x V table in which cell `[i][j]` is 1 when there is an edge from `i` to `j`. It answers "is there an edge between `i` and `j`?" in O(1), but it always uses O(V^2) memory, however few edges exist, and listing a vertex's neighbours means scanning a whole row in O(V).
- An **edge list** is a list of pairs. Files, database tables and coding problems often supply graphs in this form, and Kruskal's algorithm sorts one by weight (Topic 15).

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
| Best for | BFS, DFS and most algorithms | small or dense graphs | sorting edges by weight |

Most graphs in practice are **sparse**: E is much closer to V than to V^2. A social network with 1 million users would need a matrix of 10^12 cells, almost all zeros, while an adjacency list stores only the friendships that exist.

---

## 4. Building a Graph from an Edge List

Graph data usually arrives as an edge list: rows of a CSV file, pairs returned by an API, or `[[0, 1], [1, 2]]` in a coding problem. The first step of most graph code is to convert it to an adjacency list. `collections.defaultdict(list)` creates an empty list the first time a key is accessed, so the loop does not need to check whether a vertex already exists.

![Building an undirected adjacency list from an edge list of four friendship pairs. The first pair, Asha and Ben, adds two entries: Ben to Asha's list and Asha to Ben's list. After all four pairs, Asha has Ben and Chen, Ben has Asha and Chen, Chen has Ben and Asha, Dev has Eva and Eva has Dev. Gus has no edges, so Gus is missing unless every vertex is added first. Time and space are O(V + E).](images/build-graph.svg)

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
print(friends["Gus"])            # a user with no friendships
```

Output:

```
{'Asha': ['Ben', 'Chen'], 'Ben': ['Asha', 'Chen'], 'Chen': ['Ben', 'Asha'], 'Dev': ['Eva'], 'Eva': ['Dev']}
[]
```

Each edge is processed once, so building the graph takes O(V + E) time and space.

Two details cause bugs:

- A vertex with no edges never appears in the result. If the input says there are `n` vertices, start with `graph = {i: [] for i in range(n)}` so that isolated vertices are kept.
- Reading `friends["Gus"]` above inserted `"Gus"` into the `defaultdict`. Reading a missing key while looping over the keys therefore changes the dictionary during iteration and raises `RuntimeError`.

---

## 5. Breadth-First Search

Breadth-first search (BFS) is a traversal that visits vertices in increasing order of their distance from the start vertex, measured in edges: first the start, then every vertex one edge away, then every vertex two edges away, and so on. It is the standard algorithm for shortest paths in unweighted graphs, for processing a graph level by level, and for crawling outward from a set of starting points.

![BFS on the metro from Bay, one row per step. Take Bay: the queue becomes Fort, Park. Take Fort: Park, Mall. Take Park: Mall, Zoo. Take Mall: Zoo, Dock. Take Zoo: Dock. Take Dock: Hill. Take Hill: empty. The visited set grows as stations are added to the queue. The map shows the visit order 1 to 7.](images/bfs-frames.svg)

BFS keeps a **queue** (Topic 5) of vertices that have been discovered but not yet processed. A FIFO queue guarantees that vertices are processed in the order they were discovered, which is the order of their distance.

1. Remove the vertex at the front of the queue.
2. Add each of its neighbours that has not been seen yet to the back of the queue.
3. Mark a vertex as visited **when it is added to the queue**, not when it is removed. This guarantees that each vertex enters the queue at most once.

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
                visited.add(neighbour)            # mark when added, not when removed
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

When Park is processed, Mall is already in the queue because Fort discovered it, so Park adds only Zoo. Each vertex enters and leaves the queue once, and each neighbour list is read once. BFS therefore takes **O(V + E) time** and **O(V) space** for the queue and the visited set.

### Distance layers

Because BFS processes every vertex at distance `d` before any vertex at distance `d + 1`, the first time it reaches a vertex is along a path with the fewest edges. Replacing the visited set with a dictionary of distances gives the number of edges from the start to every reachable vertex.

![The metro redrawn by BFS layer from Bay. Layer 0 is Bay. Layer 1 is Fort and Park. Layer 2 is Mall and Zoo. Layer 3 is Dock. Layer 4 is Hill. The layer number is the distance from Bay in edges. In this graph every edge joins two adjacent layers, and BFS finishes one layer before it starts the next.](images/bfs-layers.svg)

```python
def bfs_distances(graph, start):
    dist = {start: 0}                             # also serves as the visited set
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

Social platforms compute degrees of separation the same way: layer 1 holds a user's direct connections and layer 2 holds connections of connections, the usual source of "people you may know" suggestions.

---

## 6. Shortest Path with BFS

In an unweighted graph the shortest path between two vertices is the one with the fewest edges, and BFS finds it. To recover the path itself and not only its length, record a **parent** for each vertex: the vertex from which BFS first reached it. After the search, follow the parents from the goal back to the start and reverse the result.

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
        return None                               # goal is not reachable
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

Other 4-stop routes exist, such as Bay, Park, Zoo, Dock, Hill. BFS returns the one it finds first, which depends on the order of the neighbour lists. Time is O(V + E) and space is O(V).

BFS minimises the number of **edges**, not the total weight. If tracks take different times, the route with the fewest stops may not be the fastest. Weighted shortest paths need Dijkstra's algorithm (Section 12).

---

## 7. Depth-First Search

Depth-first search (DFS) is a traversal that follows one path as far as it can go, then backtracks to the most recent vertex that still has an unvisited neighbour and continues from there. DFS underlies reachability checks, connected components, cycle detection and topological sorting, and it is the natural way to explore every path or configuration, as in backtracking (Topic 7).

![Recursive DFS from Bay goes Bay, Fort, Mall, Park, Zoo, Dock, Hill: one long path before it backs up. Solid arrows are the calls DFS made; dashed lines lead to stations that were already visited. At the deepest point seven calls are waiting on the call stack, from dfs Bay at the bottom to dfs Hill on top.](images/dfs-order.svg)

Recursion (Topic 7) implements DFS directly, because the call stack records the path back to the start. Visit a vertex, then call DFS on each neighbour that has not been visited.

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

BFS produced `Bay, Fort, Park, Mall, Zoo, Dock, Hill`. DFS went from Bay to Fort to Mall and reached Park through Mall, before returning to Bay's second neighbour.

DFS also takes O(V + E) time. Space is O(V) for the visited set plus the recursion depth, which can reach V on a long path. Python's default recursion limit is 1,000 frames (`sys.getrecursionlimit()`), so recursive DFS on a large graph can raise `RecursionError`; use the iterative version below in that case.

The parameters default to `None` rather than `set()` because a default value is evaluated once, when the function is defined. A `set()` default would be shared by every call, so a second search would start with the stations from the first one already marked.

### DFS with a stack

An explicit list used as a stack (Topic 5) can replace the call stack, which removes the recursion limit. The trace shows the stack after every pop on the metro graph.

![Iterative DFS with a stack, one row per pop. Took Bay: stack Park, Fort. Took Fort: Park, Mall. Took Mall: Park, Dock, Park. Took Park: Park, Dock, Zoo. Took Zoo: Park, Dock, Dock. Took Dock: Park, Dock, Hill. Took Hill: Park, Dock. Then Dock and Park are popped again and skipped because they were already visited.](images/dfs-stack.svg)

1. Pop a vertex from the top of the stack.
2. If it is already visited, skip it.
3. Otherwise, visit it and push its unvisited neighbours.

Push the neighbours in reverse order so that the first neighbour is popped first and the visit order matches the recursive version.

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

Here a vertex is marked visited when it is **popped**, not when it is pushed, so the same vertex can be on the stack more than once, as Park and Dock are. The stack can hold up to O(E) entries; the duplicates are skipped when popped.

Compared with BFS, the only structural difference is the container: a stack instead of a queue.

---

## 8. Connected Components

A connected component is a largest set of vertices in which every vertex can reach every other. Counting components answers questions such as how many separate clusters a social network contains, or which machines on a network can reach each other.

![A friendship graph of six users with three connected components. Asha, Ben and Chen are joined by friendship edges. Dev and Eva are joined by one edge. Gus has no edges. The outer loop starts a new search at the first unvisited user of each component, Asha, Dev and Gus, so three searches means three components.](images/components.svg)

The method is a loop over every vertex. A vertex that has not been visited yet starts a new component, and a DFS or BFS from it marks every vertex in that component. The number of searches started is the number of components.

```python
def friend_groups(people, pairs):
    graph = {person: [] for person in people}     # every user, including those with no friendships
    for first, second in pairs:
        graph[first].append(second)
        graph[second].append(first)
    seen = set()
    groups = []
    for person in people:
        if person in seen:
            continue
        seen.add(person)                          # a new component starts here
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

Each vertex and each edge is processed once across all the searches together, not once per component, so the total cost is O(V + E) time and O(V) space. Gus has no friendships but still forms a component of size one, which is why the graph is initialised with every user. Topic 15 solves the same problem with union-find.

---

## 9. Number of Islands

A grid can be treated as an **implicit graph**: each cell is a vertex, and edges join it to its up to four horizontal and vertical neighbours. No adjacency list is built; neighbours are computed from the row and column when needed. Images, game boards and map tiles are all handled this way, and the flood fill tool in an image editor is this algorithm.

![On the left, a 4 by 5 grid of land and water. Island A covers four cells in the top left, island B three cells on the right, and island C one cell in the bottom left. On the right, one land cell is a vertex with up to four neighbours: up, down, left and right; diagonal cells are not neighbours.](images/islands.svg)

In the islands problem, `"1"` is land and `"0"` is water, and an island is a set of land cells connected horizontally or vertically. Counting islands is counting the connected components of land cells.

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

The bounds check `0 <= next_row < rows` must come before the grid lookup, because a negative index does not fail in Python: `grid[-1]` silently reads the last row. A grid of R rows and C columns has R x C vertices, each with at most 4 edges, so the cost is O(R x C) time and O(R x C) space for the `seen` set.

Some solutions save that space by overwriting visited land with `"0"`. That modifies the caller's grid, so use it only when the input may be changed.

---

## 10. Cycle Detection

A cycle is a path that returns to its starting vertex without reusing an edge. Some cycles are expected, such as a circular metro line, but in dependency data a cycle is an error: if spreadsheet cell A1 depends on B1 and B1 depends on A1, neither can be computed, and a package manager cannot install two packages that each require the other first.

![Two undirected graphs searched with DFS. Left: the line A, B, C. From B, the visited neighbour A is B's parent, the edge it arrived on, so there is no cycle. Right: Bay, Fort, Mall and Park in a square. DFS goes Bay, Fort, Mall, Park; from Park it sees Bay, which is visited and is not Park's parent, so there is a cycle.](images/cycle-undirected.svg)

To detect a cycle in an **undirected** graph, run DFS and record each vertex's **parent**, the vertex it was reached from. If the search meets a neighbour that is already visited and is not the current vertex's parent, that neighbour can be reached by two different routes, which means the graph contains a cycle.

```python
def has_cycle_undirected(graph):
    visited = set()
    for start in graph:
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, None)]                   # (vertex, the vertex it was reached from)
        while stack:
            node, parent = stack.pop()
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append((neighbour, node))
                elif neighbour != parent:
                    return True                   # visited, and not the edge back to the parent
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

The parent check is needed because every undirected edge is stored at both ends. From B the search sees A again, but that is the edge it arrived on, not a cycle. Time is O(V + E) and space is O(V).

### Cycles in directed graphs

The parent check does not work for directed graphs. Edges A to C and B to C both reach C, yet there is no cycle. Instead, track which vertices are **on the current DFS path** by giving each vertex one of three states, conventionally called colours:

![Three colours for directed cycle detection. Left: Maths, Physics and Robotics are finished, marked black. Art also points to Robotics, but a finished course is safe, so there is no cycle. Right: Maths points to Physics, Physics to Robotics, and Robotics back to Maths. All three are gray, on the current path, so the arrow back to Maths closes a cycle.](images/cycle-directed.svg)

- **White**: not visited yet.
- **Gray**: on the current path; its DFS call has started but not finished.
- **Black**: finished; every vertex reachable from it has been checked.

An edge into a gray vertex leads back into the current path, so it closes a cycle. An edge into a black vertex is safe, because everything beyond it has already been explored.

```python
WHITE, GRAY, BLACK = 0, 1, 2

def has_cycle_directed(graph):
    colour = {node: WHITE for node in graph}

    def visit(node):
        colour[node] = GRAY                       # on the current path
        for neighbour in graph[node]:
            if colour[neighbour] == GRAY:
                return True                       # an edge back into the current path
            if colour[neighbour] == WHITE and visit(neighbour):
                return True
        colour[node] = BLACK                      # fully explored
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

Time is O(V + E) and space is O(V).

---

## 11. Topological Sort

A topological order of a directed graph is an ordering of its vertices in which every edge `u -> v` has `u` before `v`. It exists only for a directed acyclic graph (DAG). Topological sorting schedules work that has dependencies: build systems compile a module after the modules it imports, package managers install dependencies first, and workflow schedulers such as Apache Airflow run each pipeline task only after the tasks it depends on.

![A data pipeline as a directed acyclic graph. Arrows: orders to clean, clean to convert, rates to convert, convert to join, users to join, join to report. Each task shows its in-degree. Kahn's algorithm starts with orders, rates and users, which have in-degree 0, takes tasks from the front of the queue one at a time, and adds a task to the back when its in-degree drops to 0. The final order is orders, rates, users, clean, convert, join, report.](images/kahn.svg)

The diagram models a small data pipeline. Orders must be loaded and cleaned, then converted to rupees using the day's exchange rates, then joined with user records, and only then can the report be built. Each arrow means "must run before".

**Kahn's algorithm** uses in-degrees. The in-degree of a task is the number of tasks that must finish before it, so a task with in-degree 0 is ready to run.

1. Compute the in-degree of every vertex.
2. Put every vertex with in-degree 0 in a queue.
3. Remove a vertex from the queue and append it to the order. For each edge leaving it, subtract 1 from the target's in-degree; if that reaches 0, add the target to the queue.
4. If the order contains fewer vertices than the graph, the remaining vertices lie on or behind a cycle, and no topological order exists.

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
            indegree[neighbour] -= 1              # one dependency satisfied
            if indegree[neighbour] == 0:
                queue.append(neighbour)           # all dependencies satisfied: ready
    return order if len(order) == len(graph) else []

pipeline = {
    "orders":  ["clean"],                         # load the raw orders
    "rates":   ["convert"],                       # load the day's exchange rates
    "users":   ["join"],                          # load the user records
    "clean":   ["convert"],
    "convert": ["join"],
    "join":    ["report"],
    "report":  [],
}
print(topological_order(pipeline))
print(topological_order(loop))                    # Maths -> Physics -> Robotics -> Maths
```

Output:

```
['orders', 'rates', 'users', 'clean', 'convert', 'join', 'report']
[]
```

A DAG usually has many valid topological orders; Kahn's algorithm returns one of them, determined by the order in which ready vertices enter the queue. Every vertex enters the queue once and every edge is followed once, so the algorithm takes O(V + E) time and O(V) space. The empty result for `loop` reports that the graph has a cycle. A DFS-based alternative appends each vertex when it turns black and reverses the result.

---

## 12. Dijkstra's Algorithm

Dijkstra's algorithm computes the shortest path from one start vertex to every other vertex in a weighted graph whose edge weights are all zero or positive. BFS minimises the number of edges, but when edges have different weights a path with more edges can be cheaper. Route planning in map applications and shortest-path routing in computer networks are built on Dijkstra's algorithm or its variants.

![A town with five places joined by roads labelled with minutes. The fastest route from Home to Work, drawn with arrows, is Home, Park, Shop, Bank, Work: 1 plus 2 plus 1 plus 3 is 7 minutes. The route with the fewest roads, Home, Shop, Work, takes 4 plus 6, which is 10 minutes. Each place shows its best time from Home: 0, 1, 3, 4 and 7.](images/dijkstra-map.svg)

The algorithm keeps the best known distance to every vertex and a **min-heap** (Topic 11) of `(distance, vertex)` entries:

1. Set the distance of the start to 0 and of every other vertex to infinity.
2. Pop the entry with the smallest distance. That vertex is now **settled**: its distance is final, because any other path to it would have to leave the settled region through a vertex that is at least as far away, and non-negative weights cannot make that path shorter.
3. **Relax** every edge out of the settled vertex: if going through it gives a neighbour a smaller distance, update the distance, record the parent and push the new entry on the heap.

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
        time_so_far, node = heapq.heappop(heap)   # the closest vertex not yet settled
        if time_so_far > dist[node]:
            continue                              # a stale entry: skip it
        for neighbour, minutes in graph[node].items():
            new_time = time_so_far + minutes
            if new_time < dist[neighbour]:        # a shorter path to the neighbour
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

The direct road from Home to Shop takes 4 minutes, but Home, Park, Shop takes 3. The fastest route to Work uses four roads and takes 7 minutes, while the route with the fewest roads, Home, Shop, Work, takes 10.

### Dijkstra step by step

`heapq` has no operation to lower the priority of an entry already in the heap, and removing an entry from the middle costs O(n). The implementation therefore pushes a new entry whenever a distance improves and leaves the old one in place, for example `(4, "Shop")` after Shop improves to 3. When a stale entry is popped, the check `time_so_far > dist[node]` skips it. This technique is called lazy deletion. The trace below prints the best known distances after each vertex is settled:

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

Each edge relaxation pushes at most one entry, so the heap holds O(E) entries and each push or pop costs O(log E). Because E is at most V^2, log E is at most 2 log V, so O(log E) = O(log V). Dijkstra's algorithm with a binary heap therefore runs in **O((V + E) log V)** time and O(V + E) space.

It does **not** work with negative edge weights: a settled distance could later be undercut by a path through a negative edge. For graphs with negative weights, use the Bellman-Ford algorithm, which runs in O(V x E).

---

## 13. Choosing BFS, DFS or Dijkstra

All three algorithms reach every vertex reachable from the start. They differ in the container that decides which vertex is processed next: a queue (BFS), a stack (DFS) or a min-heap (Dijkstra). Identify what the question asks for, then choose from this table.

![A decision chart. If the edges have weights, use Dijkstra with a heap. If not, and the question asks for the fewest steps or for levels, use BFS with a queue. If not, and tasks depend on each other, use topological sort. Otherwise, to check reachability, count groups or find cycles, use DFS with a stack or recursion.](images/choose-search.svg)

| The question asks | Use | Why |
|---|---|---|
| Fewest steps, stops or moves, all edges equal | BFS | it reaches each vertex first by the fewest edges |
| Everything within k steps, level by level | BFS | the queue keeps the layers in order |
| Can A reach B at all? | BFS or DFS | both visit everything reachable |
| Count groups, islands or regions | DFS or BFS in a loop | one search per new component |
| Find a cycle, or explore every path | DFS | the current path is on the stack |
| Order tasks with dependencies | topological sort (Kahn's or DFS-based) | every edge must point forward |
| Cheapest or fastest route, weights 0 or more | Dijkstra | the heap always settles the closest vertex |
| Cheapest route with negative weights | Bellman-Ford | Dijkstra's settled distances could be wrong |
| Connect every vertex at the lowest total cost | Kruskal (Topic 15) or Prim's algorithm | a minimum spanning tree, not a single path |

A working rule: "shortest" without weights means BFS, and "shortest" with weights means Dijkstra. Questions phrased as "all", "any", "count" or "detect" usually call for DFS.

---

## 14. Big O of Graph Algorithms

A traversal costs O(V + E), not O(V x E), because the work is counted once per vertex and once per adjacency-list entry across the whole search, not once per vertex for every edge.

![The metro's adjacency list. BFS takes each of the 7 stations out of the queue once, and reads each of the 16 neighbour entries once, because the 8 edges appear at both ends. That is 7 plus 16, 23 steps: O(V plus E), not V times E.](images/big-o-ve.svg)

- Every vertex is added to the queue once and removed once: O(V) operations.
- When a vertex leaves, the search reads its neighbour list. Over the whole search those lists contain E entries in a directed graph, or 2E in an undirected graph, where each edge is listed at both ends.

The total is O(V + E). The counter below confirms it on the metro graph:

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
| BFS, DFS, shortest path by number of edges | O(V + E) | O(V) |
| Connected components; islands on an R x C grid | O(V + E); O(R x C) | O(V); O(R x C) |
| Cycle detection, undirected or directed | O(V + E) | O(V) |
| Topological sort (Kahn's) | O(V + E) | O(V) |
| Dijkstra with a binary heap | O((V + E) log V) | O(V + E) |
| BFS or DFS on an adjacency matrix | O(V^2) | O(V^2) for the matrix |

The last row is why adjacency lists are preferred for traversal. With a matrix, finding a vertex's neighbours means scanning a full row of V cells even when the vertex has only two neighbours.

---

## 15. Graphs in Real Software

| Software | Vertices and edges | Algorithm |
|---|---|---|
| Map and ride apps | junctions and roads weighted by travel time | Dijkstra, and faster variants such as A* |
| Social networks | people and friendships or follows | BFS for "people you may know" and degrees of separation |
| Web crawlers | pages and links (directed) | BFS from a set of seed pages, with a visited set of URLs |
| Package managers (`pip`, `npm`) | packages and "depends on" edges | topological sort for the install order, cycle detection for errors |
| Internet routing | routers and links weighted by cost | shortest-path algorithms such as Dijkstra in the OSPF protocol |
| Spreadsheets | cells and "uses the value of" edges | topological sort to recalculate, cycle detection for circular references |
| Image editors (flood fill) | pixels and their 4 neighbours | BFS or DFS flood fill, the islands algorithm |
| Garbage collectors | objects and references | a traversal from the objects in use; unreachable objects are freed |

In every row the first step is the same: decide what the vertices and the edges are. Once a problem is modelled as a graph, the algorithm is usually one covered in this topic.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| BFS or DFS without a `visited` set | program never ends, or `RecursionError` | the search goes round a cycle indefinitely | keep a set, and check it before adding a neighbour |
| `visited.add(node)` only after `popleft()` in BFS | slow, and sometimes wrong distances | the same vertex is added to the queue many times | mark a vertex when it is added to the queue |
| `queue.pop(0)` on a list | slow: O(V^2) on large graphs | `pop(0)` shifts every remaining item | `collections.deque` and `popleft()` |
| `graph[a].append(b)` only, for friendships | some vertices cannot reach others | an undirected edge must be stored at both ends | also `graph[b].append(a)` |
| `def dfs(node, visited=set()):` | a second search finds nothing | the default set is created once and shared by every call | `visited=None`, then create the set inside |
| `graph = defaultdict(list)` and `for v in graph:` with `graph[x]` reads inside | `RuntimeError: dictionary changed size during iteration` | reading a missing key inserts it | use `graph.get(x, [])`, or initialise every vertex |
| Recursive DFS on a 1,000 x 1,000 grid | `RecursionError: maximum recursion depth exceeded` | one stack frame per cell on a long path | use an explicit stack |
| `grid[r - 1][c]` with no bounds check | wrong answer: `grid[-1]` reads the last row | negative indexes wrap around in Python | check `0 <= r < rows and 0 <= c < cols` first |
| Dijkstra with a negative edge weight | wrong answer | a settled distance can still decrease | use Bellman-Ford |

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

# BFS: a queue; mark a vertex when it is added. Fewest edges. O(V + E)
seen = {start}
queue = deque([start])
while queue:
    node = queue.popleft()
    for neighbour in graph[node]:
        if neighbour not in seen:
            seen.add(neighbour)
            queue.append(neighbour)

# DFS: a stack or recursion. Reachability, components, cycles. O(V + E)
def dfs(node, visited):
    visited.add(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(neighbour, visited)

# Grid as a graph: 4 neighbours, check 0 <= row < rows and 0 <= col < cols
# Cycle: undirected -> a visited neighbour that is not the parent; directed -> an edge to a GRAY vertex
# Kahn: queue of in-degree 0, subtract 1 per edge; a short result means a cycle
# Dijkstra: heap of (distance, vertex), skip stale entries. O((V + E) log V), no negative weights
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why does BFS find the path with the fewest edges, while DFS may not?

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

1. BFS processes every vertex at distance 1 before any vertex at distance 2, so it first reaches each vertex along a path with the fewest edges. DFS follows one path as deep as possible first, so it can reach a vertex by a long path before it tries a short one.
2. An adjacency list. It stores about 10 million entries, O(V + E). A matrix needs 10^12 cells, O(V^2), almost all of them zero.
3. It has no visited set. In an undirected graph every edge leads back to a vertex already seen, so vertices are added again and again and the loop never ends. Add a `visited` set and only enqueue neighbours that are not in it.
4. The graph has a cycle. The 2 missing tasks are on a cycle or depend on a task that is, so their in-degree never reaches 0 and no topological order exists.
5. BFS minimises the number of edges, not the total travel time, so it can choose 2 slow roads over 4 fast ones. Dijkstra's algorithm with a heap finds the fastest route in O((V + E) log V) time, provided no weight is negative.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
