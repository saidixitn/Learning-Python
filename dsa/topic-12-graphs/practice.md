# Topic 12: Practice

## Instructions

- Type the code yourself rather than pasting it; writing it out is what builds fluency.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 12 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment that restates the problem, gives two examples (one of them an edge case) and outlines the simplest approach that would work. After coding, add a comment with the time and space complexity.
- Sketch each input on paper first: vertices as circles, edges as lines or arrows, and the contents of the queue or stack after every step.

---

## Level 1: Fundamentals

### Exercise 1: Build the graph

Write `build_graph(n, edges)`. It takes the number of vertices `n` and a list of `[first, second]` pairs. It returns an adjacency list (a dictionary) for an undirected graph with vertices `0` to `n - 1`. Every vertex must appear, including vertices with no edges. Neighbours keep the order of the edge list.

Then write `degrees(graph)`. It returns a dictionary from each vertex to its degree.

```python
graph = build_graph(5, [[0, 1], [0, 2], [1, 2], [3, 4]])
print(graph)
print(degrees(graph))
print(build_graph(3, []))
```

Expected output:

```
{0: [1, 2], 1: [0, 2], 2: [0, 1], 3: [4], 4: [3]}
{0: 2, 1: 2, 2: 2, 3: 1, 4: 1}
{0: [], 1: [], 2: []}
```

<details><summary>Hint 1</summary>

Start with a dictionary comprehension that gives every vertex an empty list, then loop over the edges once. An undirected edge must be stored at both ends.
</details>

<details><summary>Hint 2</summary>

The degree is the length of the neighbour list. As a check, the degrees must sum to twice the number of edges.
</details>

---

### Exercise 2: Flights by layer

Write `bfs_levels(graph, start)`. It takes an adjacency list of airports and a start airport. It returns a list of layers (each layer is a list): the start, then every airport one flight away, then every airport two flights away, and so on. Inside a layer, keep the order in which BFS found the airports.

```python
flights = {
    "DEL": ["BOM", "BLR"],
    "BOM": ["DEL", "GOA", "BLR"],
    "BLR": ["DEL", "BOM", "MAA"],
    "GOA": ["BOM"],
    "MAA": ["BLR", "CCU"],
    "CCU": ["MAA"],
}
print(bfs_levels(flights, "DEL"))
print(bfs_levels(flights, "CCU"))
print(bfs_levels({"X": []}, "X"))
```

Expected output:

```
[['DEL'], ['BOM', 'BLR'], ['GOA', 'MAA'], ['CCU']]
[['CCU'], ['MAA'], ['BLR'], ['DEL', 'BOM'], ['GOA']]
[['X']]
```

<details><summary>Hint 1</summary>

Instead of a queue, you can keep the current layer as a list. Build the next layer from the unvisited neighbours of every airport in the current one, then replace the current layer with it. Stop when the next layer is empty.
</details>

<details><summary>Hint 2</summary>

Mark an airport as visited when you add it to the next layer, not when you process it. Otherwise BOM and BLR could both add the same airport to the next layer.
</details>

---

### Exercise 3: One-way streets

A town's one-way streets are stored as a directed graph. Write `can_reach(graph, start, goal)`. It returns `True` if there is a route from `start` to `goal`, and `False` otherwise. Use DFS with an explicit stack. A place can always reach itself.

```python
streets = {"A": ["B"], "B": ["C"], "C": ["A", "D"], "D": [], "E": ["A"]}
print(can_reach(streets, "A", "D"))
print(can_reach(streets, "D", "A"))
print(can_reach(streets, "E", "C"))
print(can_reach(streets, "B", "B"))
```

Expected output:

```
True
False
True
True
```

<details><summary>Hint 1</summary>

A, B and C form a cycle, so without a visited set the search never terminates. Add a place to the visited set when you push it.
</details>

<details><summary>Hint 2</summary>

Return `True` as soon as you pop `goal`. If the stack empties first, `goal` is unreachable. What is the worst-case cost in terms of V and E?
</details>

---

## Level 2: Application

### Exercise 4: Knight moves

A chess knight moves in an L shape: 2 squares one way and 1 square the other, so it has up to 8 moves. Write `knight_moves(start, goal, size=8)`. Squares are `(row, column)` tuples, starting at `(0, 0)`, on a `size` x `size` board. Return the fewest moves the knight needs to get from `start` to `goal`, or `-1` if it cannot get there. The graph is implicit: each square is a vertex and each legal move is an edge.

```python
print(knight_moves((0, 0), (0, 0)))
print(knight_moves((0, 0), (1, 2)))
print(knight_moves((0, 0), (7, 7)))
print(knight_moves((0, 0), (1, 1)))
print(knight_moves((0, 0), (1, 1), size=3))
```

Expected output:

```
0
1
6
4
-1
```

<details><summary>Hint 1</summary>

"Fewest moves" with every move costing the same is an unweighted shortest path, so use BFS. Store `(square, moves so far)` in the queue, and write the 8 moves as a tuple of `(row change, column change)` pairs.
</details>

<details><summary>Hint 2</summary>

Generate the neighbours as you go and skip any square outside the board. On a 3 x 3 board, no legal knight move enters or leaves the centre square.
</details>

---

### Exercise 5: Island report

A map is a list of strings where `#` is land and `.` is water. Land cells joined up, down, left or right form one island. Write `island_stats(grid)`. It returns a tuple `(number of islands, size of the largest island)`, where size is the number of cells. Do not change the grid.

```python
sea_map = [
    "##..#",
    "#...#",
    "..###",
    "#....",
    "##.#.",
]
print(island_stats(sea_map))
print(island_stats(["....", "...."]))
print(island_stats(["#.#", ".#.", "#.#"]))
```

Expected output:

```
(4, 5)
(0, 0)
(5, 1)
```

<details><summary>Hint 1</summary>

Loop over every cell. Land that is not in your `seen` set starts a new island: count it, then flood it with DFS or BFS and count its cells as you go.
</details>

<details><summary>Hint 2</summary>

The last map has 5 islands of size 1: diagonal cells are not neighbours. `max(sizes, default=0)` avoids an error when there is no land at all.
</details>

---

### Exercise 6: Course order

There are `n` courses numbered `0` to `n - 1`. A pair `[course, before]` in `prerequisites` means you must take `before` before `course`. Write `course_order(n, prerequisites)`. It returns one valid order as a list, using Kahn's algorithm, or an empty list if no order exists.

To match the expected output: start the queue with the ready courses in increasing order, and store each arrow `before -> course` in the order the pairs are given.

```python
print(course_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
print(course_order(3, [[0, 1], [1, 2], [2, 0]]))
print(course_order(3, []))
print(course_order(5, [[0, 4], [4, 3], [1, 3], [2, 1]]))
```

Expected output:

```
[0, 1, 2, 3]
[]
[0, 1, 2]
[3, 4, 1, 0, 2]
```

<details><summary>Hint 1</summary>

Check the direction: the edge goes from `before` to `course`, so each pair increases the in-degree of `course` by 1.
</details>

<details><summary>Hint 2</summary>

If fewer than `n` courses come out of the queue, the remaining courses depend on each other in a cycle. The second test checks this case.
</details>

---

## Level 3: Challenge

### Exercise 7: Rotting fruit

This is the multi-source BFS problem usually called Rotting Oranges. A crate is a grid (a list of lists): `0` is empty, `1` is a fresh orange and `2` is a rotten orange. Every minute, each rotten orange makes the fresh oranges next to it (up, down, left, right) rotten. Write `rotting_minutes(grid)`. It returns the number of minutes until no fresh orange is left, or `-1` if some orange can never rot. Do not change the caller's grid.

```python
print(rotting_minutes([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))
print(rotting_minutes([[2, 1, 1], [0, 1, 1], [1, 0, 1]]))
print(rotting_minutes([[0, 2]]))
print(rotting_minutes([[2, 1, 0, 2, 1]]))
```

Expected output:

```
4
-1
0
1
```

<details><summary>Hint 1</summary>

Use BFS with **multiple sources**: put every rotten orange in the queue at the start, each with time 0. Each BFS layer is one minute.
</details>

<details><summary>Hint 2</summary>

Count the fresh oranges before you start and subtract 1 each time one rots. A count above 0 at the end means the answer is `-1`. Copy the grid with `[row[:] for row in grid]` before you change cells.
</details>

---

### Exercise 8: Network delay

A network has `n` computers numbered `1` to `n`. Each item `[sender, receiver, ms]` in `links` means a message from `sender` reaches `receiver` after `ms` milliseconds (one way only). A message starts at computer `start`. Write `network_delay(links, n, start)`. It returns the number of milliseconds until every computer has the message, or `-1` if some computer never gets it.

```python
print(network_delay([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2))
print(network_delay([[1, 2, 1]], 2, 1))
print(network_delay([[1, 2, 1]], 2, 2))
print(network_delay([[1, 2, 9], [1, 3, 2], [3, 2, 3], [2, 4, 1]], 4, 1))
```

Expected output:

```
2
1
-1
6
```

<details><summary>Hint 1</summary>

The edges have non-negative weights, so use Dijkstra's algorithm. The answer is the largest of the shortest times, because the last computer to receive the message determines when every computer has it.
</details>

<details><summary>Hint 2</summary>

In the last test the direct link from 1 to 2 takes 9, but the route 1, 3, 2 takes 5. Accept a computer's time only when it first comes off the heap, and skip later stale entries. State the complexity in terms of V and E.
</details>

---

## Project: Metro Journey Planner

Build a journey planner for a small metro network. Create `my-code/metro_planner.py`.

```python
LINES = {
    "Red":   (["Bay", "Fort", "Mall", "Dock", "Hill"], 3),   # stations in order, minutes per stop
    "Blue":  (["Bay", "Park", "Zoo", "Dock"], 2),
    "Green": (["Park", "Mall"], 4),
}
```

**Requirements**

- [ ] `build(lines)` returns a weighted, undirected adjacency list `{station: {neighbour: minutes}}`. Each pair of stations next to each other on a line is one track. If two lines share a track, keep the smaller time. Add the tracks line by line in the order given. This order makes BFS choose the same route as the example report when two routes tie.
- [ ] `fewest_stops(graph, start, goal)` returns the route with the fewest stops as a list, using BFS and a parent dictionary, or `None` if there is no route
- [ ] `fastest(graph, start, goal)` returns `(route, minutes)` using Dijkstra's algorithm and `heapq`
- [ ] `within(graph, station, max_stops)` returns the sorted list of stations at most `max_stops` stops from `station`, not counting `station` itself
- [ ] A report prints the station and track counts, both routes for at least two journeys, and the stations within 2 stops of one station
- [ ] A comment at the end of the file states the time and space complexity of each function with V and E

Example report:

```
Metro: 7 stations, 8 tracks
Fewest stops Bay -> Hill: Bay > Fort > Mall > Dock > Hill (4 stops)
Fastest      Bay -> Hill: Bay > Park > Zoo > Dock > Hill (9 min)
Fewest stops Fort -> Zoo: Fort > Bay > Park > Zoo (3 stops)
Fastest      Fort -> Zoo: Fort > Bay > Park > Zoo (7 min)
Within 2 stops of Mall: Bay, Dock, Fort, Hill, Park, Zoo
```

<details><summary>Hint 1</summary>

`zip(stations, stations[1:])` gives every pair of stations next to each other on a line. Use `setdefault(station, {})` so that a station seen for the first time gets an empty dictionary.
</details>

<details><summary>Hint 2</summary>

For `within`, run BFS with a distance dictionary, and do not expand a station whose distance is already `max_stops`. For `fastest`, you can stop as soon as `goal` comes off the heap, because its time is final at that point.
</details>

**Extensions**

- Add an interchange penalty: switching from one line to another costs 5 extra minutes. Hint: make each vertex a `(station, line)` pair.
- Read the lines from a CSV file with the `csv` module (Day 11) instead of a dictionary.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Metro Journey Planner prints both routes for at least two journeys
- [ ] Traced BFS and Dijkstra by hand on the metro and town maps from the lesson, writing the queue or heap after every step
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 13: Dynamic Programming](../topic-13-dynamic-programming/lesson.md)
