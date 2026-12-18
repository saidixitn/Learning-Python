# Topic 12: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 12 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Treat every exercise as an interview question. Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the brute-force idea. After coding, write the time and space complexity in a comment.
- Draw the input on paper first. Circles for vertices, lines or arrows for edges, and the queue or stack after every step.

---

## Level 1: Fundamentals

### Exercise 1: Build the graph

Write `build_graph(n, edges)` that returns an adjacency list for an undirected graph with vertices `0` to `n - 1`. `edges` is a list of `[a, b]` pairs. Every vertex must appear, even with no edges, and neighbours keep the order of the edge list. Then write `degrees(graph)` that returns a dictionary from each vertex to its degree.

```python
g = build_graph(5, [[0, 1], [0, 2], [1, 2], [3, 4]])
print(g)
print(degrees(g))
print(build_graph(3, []))
```

Expected output:

```
{0: [1, 2], 1: [0, 2], 2: [0, 1], 3: [4], 4: [3]}
{0: 2, 1: 2, 2: 2, 3: 1, 4: 1}
{0: [], 1: [], 2: []}
```

<details><summary>Hint 1</summary>

Start with a dictionary comprehension that gives every vertex an empty list. Then loop over the edges once. An undirected edge must be written at both ends.
</details>

<details><summary>Hint 2</summary>

The degree is the length of the neighbour list. Check your answer: the degrees must add up to twice the number of edges.
</details>

---

### Exercise 2: Flights by layer

Write `bfs_levels(graph, start)` that returns a list of layers: the start, then every airport one flight away, then two flights away, and so on. Inside a layer, keep the order in which BFS found the airports.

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

Instead of a queue, you can keep the current layer as a list. Build the next layer from the unvisited neighbours of everything in the current one, then swap. Stop when the next layer is empty.
</details>

<details><summary>Hint 2</summary>

Mark an airport as visited when you add it to the next layer, not when you process it. Otherwise BOM and BLR could both add the same airport to the next layer.
</details>

---

### Exercise 3: One-way streets

A town has one-way streets, stored as a directed graph. Write `can_reach(graph, a, b)` that returns `True` if you can drive from `a` to `b`. Use DFS with an explicit stack. A place can always reach itself.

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

A, B and C form a loop, so without a visited set the search would go round forever. Add a place to the visited set when you push it.
</details>

<details><summary>Hint 2</summary>

Return `True` as soon as you pop `b`. If the stack runs empty first, `b` cannot be reached. What is the cost in the worst case, in terms of V and E?
</details>

---

## Level 2: Application

### Exercise 4: Knight moves

A chess knight moves in an L shape: 2 squares one way and 1 square the other, 8 possible moves in all. Write `knight_moves(start, goal, size=8)` that returns the fewest moves a knight needs on a `size x size` board, with squares written as `(row, column)` from `(0, 0)`. Return `-1` if the goal cannot be reached. There is no graph given: each square is a vertex and each legal move is an edge.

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

"Fewest moves" with every move costing the same means BFS. Store `(square, moves so far)` in the queue, and write the 8 moves as a tuple of `(row change, column change)` pairs.
</details>

<details><summary>Hint 2</summary>

Generate the neighbours as you go, and skip any square outside the board. On a 3 x 3 board, the centre square has no legal knight move into or out of it.
</details>

---

### Exercise 5: Island report

A map is a list of strings where `#` is land and `.` is water. Land cells joined up, down, left or right form one island. Write `island_stats(grid)` that returns a tuple `(number of islands, size of the largest island)`. Do not change the grid.

```python
map1 = [
    "##..#",
    "#...#",
    "..###",
    "#....",
    "##.#.",
]
print(island_stats(map1))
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

Loop over every cell. When you find land that is not in your `seen` set, a new island starts: count it and flood it with DFS or BFS, counting the cells as you go.
</details>

<details><summary>Hint 2</summary>

The last map has 5 islands of size 1: diagonal cells are not neighbours. `max(sizes, default=0)` avoids an error when there is no land at all.
</details>

---

### Exercise 6: Course order

There are `n` courses numbered `0` to `n - 1`. A pair `[a, b]` in `prereqs` means you must take course `b` before course `a`. Write `course_order(n, prereqs)` that returns one valid order using Kahn's algorithm, or an empty list if no order exists. To match the expected output, start the queue with the ready courses in increasing order, and store each arrow `b -> a` in the order the pairs are given.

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

Careful with the direction: the arrow goes from the prerequisite `b` to the course `a`, so `a`'s in-degree goes up by 1.
</details>

<details><summary>Hint 2</summary>

If fewer than `n` courses come out of the queue, the rest are waiting on each other in a cycle. That is the second test.
</details>

---

## Level 3: Challenge

### Exercise 7: Rotting fruit

A crate is a grid: `0` is empty, `1` is a fresh orange and `2` is a rotten orange. Every minute, each rotten orange makes the fresh oranges next to it (up, down, left, right) rotten. Write `rotting_minutes(grid)` that returns the minutes until no fresh orange is left, or `-1` if some orange can never rot. Do not change the caller's grid.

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

This is BFS with **many starting points**. Put every rotten orange in the queue at the start, each with time 0. The layers of the BFS are the minutes.
</details>

<details><summary>Hint 2</summary>

Count the fresh oranges before you start and subtract 1 each time one rots. At the end, a count above 0 means `-1`. Copy the grid with `[row[:] for row in grid]` before you change cells.
</details>

---

### Exercise 8: Network delay

A network has `n` computers numbered `1` to `n`. Each item `[u, v, w]` in `times` means a message from `u` reaches `v` after `w` milliseconds (one way only). A message starts at computer `k`. Write `network_delay(times, n, k)` that returns how long until every computer has the message, or `-1` if some computer never gets it.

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

The edges have weights, so this is Dijkstra's algorithm. The answer is the largest of the shortest times, because the last computer to hear the message decides when everyone has it.
</details>

<details><summary>Hint 2</summary>

In the last test the direct link from 1 to 2 takes 9, but 1 to 3 to 2 takes only 5. Only accept a computer's time when it comes off the heap for the first time; skip later, older entries. Say the complexity with V and E.
</details>

---

## Project: Metro Journey Planner

Build a journey planner for a small metro. Create `my-code/metro_planner.py`.

```python
LINES = {
    "Red":   (["Bay", "Fort", "Mall", "Dock", "Hill"], 3),   # stations in order, minutes per stop
    "Blue":  (["Bay", "Park", "Zoo", "Dock"], 2),
    "Green": (["Park", "Mall"], 4),
}
```

**Requirements**

- [ ] `build(lines)` returns a weighted, undirected adjacency list `{station: {neighbour: minutes}}`. Each pair of stations next to each other on a line is one track. If two lines share a track, keep the smaller time. Add the tracks line by line in the order given, so that your neighbour lists, and therefore the routes BFS picks when two routes tie, match the example report.
- [ ] `fewest_stops(graph, a, b)` returns the route with the fewest stops as a list, using BFS and a parent dictionary, or `None` if there is no route
- [ ] `fastest(graph, a, b)` returns `(route, minutes)` using Dijkstra's algorithm and `heapq`
- [ ] `within(graph, a, k)` returns the sorted list of stations at most `k` stops from `a`, not counting `a`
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

For `within`, run BFS with a distance dictionary and do not expand a station whose distance is already `k`. For `fastest`, you can stop as soon as `b` comes off the heap: its time is final.
</details>

**Extensions**

- Add a change penalty: switching from one line to another costs 5 extra minutes. Hint: make each vertex a `(station, line)` pair.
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
