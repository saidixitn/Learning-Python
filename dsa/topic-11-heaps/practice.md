# Topic 11: Practice

## Instructions

- Type every line yourself rather than copying and pasting.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 11 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with the problem in your own words, two examples (one of them an edge case) and the simplest correct approach, even if it is slow. After coding, add the time and space complexity in a comment.
- Draw the heap on paper first, both as a tree and as a list. Write the index under every node and redraw the list after each swap.

---

## Level 1: Fundamentals

### Exercise 1: Max-heap check and heap height

Write `is_max_heap(items)`. It takes a list of numbers and returns `True` when every parent is greater than or equal to its children, using index arithmetic. An empty list counts as a heap.

Then write `heap_levels(n)`. It takes an integer `n >= 1` and returns the number of levels in a heap of `n` items.

```python
print(is_max_heap([9, 5, 8, 1, 3]), is_max_heap([9, 5, 8, 6, 3]), is_max_heap([]))
print([heap_levels(n) for n in (1, 7, 8, 1_000_000)])
```

Expected output:

```
True False True
[1, 3, 4, 20]
```

<details><summary>Hint 1</summary>

Every item except the root has exactly one parent, at `(i - 1) // 2`. Check each child against its parent, starting from index 1. `all()` with a generator expression stops at the first failure.
</details>

<details><summary>Hint 2</summary>

Level `k` holds up to `2^k` items, so the number of levels equals the number of binary digits of `n`. Use `n.bit_length()`, or a loop that doubles a counter until it exceeds `n`.
</details>

---

### Exercise 2: The k cheapest products

Write `k_cheapest(prices, k)`. It returns a list of the `k` lowest prices, smallest first. Use `heapq.heapify` and `heapq.heappop`, not `sorted()` or `nsmallest`. Do not change the caller's list. If `k` is bigger than the list, return every price.

```python
prices = [499, 120, 75, 980, 60, 310]
print(k_cheapest(prices, 3))
print(prices)
print(k_cheapest(prices, 10))
print(k_cheapest([], 2))
```

Expected output:

```
[60, 75, 120]
[499, 120, 75, 980, 60, 310]
[60, 75, 120, 310, 499, 980]
[]
```

<details><summary>Hint 1</summary>

`heapify` changes the list in place, so heapify a copy: `list(prices)`. Then pop `k` times.
</details>

<details><summary>Hint 2</summary>

Pop `min(k, len(heap))` times so that you never pop from an empty heap. The cost is O(n) for heapify plus O(k log n) for the pops. For which values of `k` is that cheaper than sorting the whole list?
</details>

---

### Exercise 3: Last stone

You are given a list of stone weights (integers). In each turn, take the two heaviest stones. If they weigh the same, remove both. Otherwise, remove the lighter one and reduce the heavier one to the difference. Write `last_stone(stones)` that returns the weight of the last remaining stone, or `0` if none remains.

```python
print(last_stone([2, 7, 4, 1, 8, 1]))
print(last_stone([1]))
print(last_stone([3, 3]))
print(last_stone([10, 4]))
```

Expected output:

```
1
1
0
6
```

<details><summary>Hint 1</summary>

Each turn needs the **heaviest** stones, so the structure is a max-heap. Store every weight negated in a `heapq` heap.
</details>

<details><summary>Hint 2</summary>

Loop while the heap has at least two stones: pop twice (negate the values back), and push the difference, negated, if it is not zero. Each turn removes at least one stone, so there are at most n turns of O(log n) each.
</details>

---

## Level 2: Application

### Exercise 4: Top k words

Write `top_k_words(words, k)`. It takes a list of words and returns a list of the `k` most frequent words, most frequent first. Words with the same count are ordered alphabetically. If there are fewer than `k` distinct words, return all of them.

```python
words = "the cat and the dog and the bird".split()
print(top_k_words(words, 2))
print(top_k_words(words, 3))
print(top_k_words(["b", "a", "c"], 5))
```

Expected output:

```
['the', 'and']
['the', 'and', 'bird']
['a', 'b', 'c']
```

<details><summary>Hint 1</summary>

Count the words with `collections.Counter` (Topic 3). You then need the k best `(count, word)` pairs, where best means a larger count, then an alphabetically smaller word.
</details>

<details><summary>Hint 2</summary>

Turn each pair into `(-count, word)`. Now the best pair is the smallest tuple, so `heapq.nsmallest(k, pairs)`, or a heap popped k times, gives the answer in the right order. Why does negating the count also make the tie-break alphabetical?
</details>

---

### Exercise 5: Nearest taxis

A ride-hailing service knows the position `(x, y)` of every taxi, and the customer is at `(0, 0)`. Write `k_closest(points, k)`. It takes a list of `(x, y)` tuples and returns a list of the `k` closest points, closest first. When two taxis are at the same distance, the smaller tuple comes first.

```python
taxis = [(1, 3), (-2, 2), (5, -1), (0, 1), (3, 3)]
print(k_closest(taxis, 2))
print(k_closest(taxis, 3))
print(k_closest([(2, 0), (0, 2), (-2, 0)], 2))
```

Expected output:

```
[(0, 1), (-2, 2)]
[(0, 1), (-2, 2), (1, 3)]
[(-2, 0), (0, 2)]
```

<details><summary>Hint 1</summary>

The square root is unnecessary. A smaller `x*x + y*y` means a smaller distance, and integer arithmetic avoids rounding errors.
</details>

<details><summary>Hint 2</summary>

`heapq.nsmallest(k, points, key=...)` accepts a key function, like `sorted()`. The key can return a tuple: the squared distance, then the point itself for ties. As an extension, keep a max-heap of size k with negated distances and explain why it is O(n log k).
</details>

---

### Exercise 6: Sort a nearly sorted list

Every item in `nums` is at most `k` positions away from its position in sorted order. Event streams often look like this: almost in time order, with a few events arriving slightly late. Write `sort_nearly(nums, k)` that returns a new sorted list in O(n log k) time.

```python
print(sort_nearly([3, 1, 2, 6, 4, 5, 9, 7, 8], 2))
print(sort_nearly([10, 9, 8, 7, 4, 70, 60, 50], 4))
print(sort_nearly([1], 3))
```

Expected output:

```
[1, 2, 3, 4, 5, 6, 7, 8, 9]
[4, 7, 8, 9, 10, 50, 60, 70]
[1]
```

<details><summary>Hint 1</summary>

The smallest item of the whole list must be in the first `k + 1` positions. Put those in a min-heap; its root is the first item of the answer.
</details>

<details><summary>Hint 2</summary>

Then move through the rest of the list: for each remaining item, push it and pop the smallest in one step with `heapq.heappushpop`. At the end, pop the items left in the heap. The heap never holds more than `k + 1` items. Slicing `nums[:k + 1]` is safe even when the list is shorter.
</details>

---

## Level 3: Challenge

### Exercise 7: Single-CPU task order

A computer has one CPU. Task `i` is `(enqueue_time, processing_time)`. When the CPU is idle, it starts the available task (one whose enqueue time has been reached) with the **shortest** processing time; ties go to the smaller index. If no task is available, the CPU waits until the next task arrives. A started task runs to completion. Write `cpu_order(tasks)` that returns the task indexes in the order they run.

```python
print(cpu_order([(1, 2), (2, 4), (3, 2), (4, 1)]))
print(cpu_order([(7, 10), (7, 12), (7, 5), (7, 4), (7, 2)]))
print(cpu_order([(5, 2), (1, 3)]))
```

Expected output:

```
[0, 2, 3, 1]
[4, 3, 2, 0, 1]
[1, 0]
```

<details><summary>Hint 1</summary>

Sort the task indexes by enqueue time, so that tasks can be added to the heap in arrival order with a single pointer. The heap holds `(processing_time, index)` for the tasks that are currently available, so ties go to the smaller index through tuple comparison.
</details>

<details><summary>Hint 2</summary>

Keep a `time` variable. In each round: if the heap is empty and the next task has not arrived, advance `time` to its enqueue time. Push every task with `enqueue_time <= time`. Pop one task, add its processing time to `time`, and record its index. Sorting is O(n log n), and each task is pushed and popped once.
</details>

---

### Exercise 8: Name the meeting rooms

Lesson Section 14 counted the rooms. This exercise also records which room each meeting uses. Rooms are numbered from 0. Write `assign_rooms(meetings)`. It takes a list of `(start, end)` tuples, processes them by start time (equal starts keep their input order) and assigns each one the **lowest-numbered free room**. A room is free if its last meeting ended at or before the new start. Return a tuple: the list of `(start, end, room)` and the number of rooms used.

```python
plan, room_count = assign_rooms([(9, 11), (9, 10), (10, 12), (10, 11), (11, 13)])
for meeting in plan:
    print(meeting)
print("rooms:", room_count)
print(assign_rooms([]))
```

Expected output:

```
(9, 11, 0)
(9, 10, 1)
(10, 12, 1)
(10, 11, 2)
(11, 13, 0)
rooms: 3
([], 0)
```

<details><summary>Hint 1</summary>

Use two heaps: `busy` holds `(end_time, room)` for rooms in use, and `free` holds the numbers of rooms that are empty. `sorted(meetings, key=lambda meeting: meeting[0])` keeps equal starts in input order, because Python's sort is stable.
</details>

<details><summary>Hint 2</summary>

Before placing a meeting, move every room whose end time is `<= start` from `busy` to `free`. Then take the smallest number from `free`, or open a new room numbered `rooms_so_far` if `free` is empty. Push `(end, room)` onto `busy`.
</details>

---

## Project: Emergency Room Simulator

Implement the triage queue from lesson Section 1 as a discrete-event simulation. Create `my-code/er_simulator.py`.

**Requirements**

- [ ] `EmergencyRoom` keeps a heap of `(urgency, arrival_counter, arrival_minute, name)`; urgency 1 is the most urgent
- [ ] `arrive(minute, name, urgency)` adds a patient in O(log n)
- [ ] `treat(minute)` removes the most urgent patient (earliest arrival on ties) and returns `(name, urgency, wait)`, or `None` if nobody is waiting
- [ ] `waiting()` returns how many patients are waiting, in O(1)
- [ ] `run(events)` processes a list of events in order and prints one line per `"treat"` event
- [ ] At the end, `run` prints the number treated and the average wait for each urgency level
- [ ] A comment states the time complexity of every method

Example run:

```python
events = [
    (0, "arrive", "Asha", 3), (1, "arrive", "Ben", 1), (2, "treat"),
    (3, "arrive", "Chen", 2), (4, "arrive", "Dev", 1), (5, "treat"),
    (6, "treat"), (7, "arrive", "Eva", 3), (8, "treat"), (9, "treat"), (10, "treat"),
]
run(events)
```

Expected output:

```
minute  2: treat Ben (urgency 1), waited 1 min, 1 still waiting
minute  5: treat Dev (urgency 1), waited 1 min, 2 still waiting
minute  6: treat Chen (urgency 2), waited 3 min, 1 still waiting
minute  8: treat Asha (urgency 3), waited 8 min, 1 still waiting
minute  9: treat Eva (urgency 3), waited 2 min, 0 still waiting
minute 10: nobody waiting
urgency 1: 2 treated, average wait 1.0 min
urgency 2: 1 treated, average wait 3.0 min
urgency 3: 2 treated, average wait 5.0 min
```

<details><summary>Hint 1</summary>

Use `itertools.count()` for the arrival counter, as in lesson Section 9. Store the arrival minute in the tuple as well, so that `treat` can compute `wait = minute - arrival_minute`.
</details>

<details><summary>Hint 2</summary>

Keep a `collections.defaultdict(list)` that maps each urgency to its list of waits. Print the statistics with `for urgency in sorted(waits):` and an f-string such as `{average:.1f}`. Use `{minute:>2}` to align the minutes.
</details>

**Extensions**

- Add `upgrade(name, new_urgency)` for a patient whose condition worsens. Record the old entry as removed in a set and push a new one; skip removed entries when popping. This technique is called **lazy deletion**, and it is the usual way to change priorities with `heapq`.
- Add two doctors: each `"treat"` event names a doctor, and the report shows how many patients each doctor treated.
- Generate 10,000 random events with the `random` module and time `run` with `time.perf_counter()`. Compare it with a version that uses `min()` on a plain list.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Emergency Room Simulator prints the full example output
- [ ] Push with sift-up and pop with sift-down (lesson Sections 4 and 5) drawn on paper, as a tree and as a list
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 12: Graphs: BFS and DFS](../topic-12-graphs/lesson.md)
