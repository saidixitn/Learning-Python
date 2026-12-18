# Topic 11: Heaps and Priority Queues

A **priority queue** is a collection in which every item has a priority, and removal always returns the item with the best priority rather than the oldest one. A **binary heap** is the standard way to implement it: a complete binary tree, stored in a plain list, that keeps the smallest (or largest) item at the root. Insertion and removal cost O(log n), and reading the top item costs O(1).

Priority queues appear wherever work must be processed in order of importance or time: task schedulers, timer queues in servers, event-driven simulations, shortest-path algorithms such as Dijkstra's (Topic 12), and top-k queries over large data. This topic covers how a heap is laid out in a list, how push, pop and heapify keep it valid, and how Python's `heapq` module is used for top-k, kth largest, k-way merge, running median, meeting rooms and heap sort. A heap is a binary tree, so it builds on Topic 10.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a priority queue differs from a FIFO queue, and when each is the right choice
- Draw a min-heap as a tree and as a list, and move between them with index arithmetic
- State the heap property and the shape rule of a complete binary tree
- Push with sift-up and pop with sift-down, step by step
- Build a heap from a list in O(n) with heapify, and explain why it is not O(n log n)
- Use `heapq`: `heappush`, `heappop`, `heapify`, `heappushpop`, `heapreplace`, `nlargest` and `nsmallest`
- Build a max-heap with negated values, and break ties with `(priority, counter, item)` tuples
- Solve top k, kth largest, merge k sorted lists, running median and meeting rooms with heaps
- Explain heap sort and state the time and space complexity of every heap operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Priority queue** | An abstract data type whose remove operation returns the item with the best priority, not the oldest | a triage queue ordered by urgency |
| **Heap** | A complete binary tree that satisfies the heap property, usually stored in a list | `[1, 3, 2, 7, 4]` |
| **Min-heap** | A heap in which every parent is less than or equal to its children, so the root is the minimum | `heapq` in Python |
| **Max-heap** | A heap in which every parent is greater than or equal to its children, so the root is the maximum | built with negated values |
| **Heap property** | The ordering rule between each parent and its children that every node must satisfy | parent `<=` child |
| **Complete binary tree** | A binary tree in which every level is full except possibly the last, which is filled from the left | a heap's shape |
| **Peek** | Read the top item without removing it | `heap[0]`, O(1) |
| **Push** | Add an item and restore the heap property | `heapq.heappush(heap, 5)` |
| **Pop** | Remove the top item and restore the heap property | `heapq.heappop(heap)` |
| **Sift up** | Repeatedly swap an item with its parent while it is smaller than the parent | used by push |
| **Sift down** | Repeatedly swap an item with its smaller child while it is larger than that child | used by pop |
| **Heapify** | Turn an unordered list into a heap in place, in O(n) time | `heapq.heapify(nums)` |
| **`heapq`** | Python's standard library module of min-heap functions that work on a plain list | `import heapq` |
| **Tie-breaker** | An extra tuple field that decides the order when priorities are equal | an arrival counter |
| **Top k** | The k largest (or smallest) items of a collection | the 10 products with the most orders |
| **Median** | The middle value of sorted data; with an even count, the average of the two middle values | the median of 1, 3, 5, 15 is 4.0 |
| **Two heaps** | A max-heap for the lower half of the data and a min-heap for the upper half | running median |
| **Heap sort** | A sort that builds a max-heap and repeatedly moves the root to the end of the list | O(n log n), in place |

Terms used from earlier: queue and `deque` (Topic 5); binary tree, balanced tree and level order (Topic 10); tuple comparison (Day 5); `sorted()`, O(n log n) sorting, stable sorts and quickselect (Topic 1, Topic 8); `itertools` (Day 17); class (Day 13).

## Recall

1. A balanced binary tree has one million nodes. About how many levels does it have?
2. Which data structure does a level-order (breadth-first) traversal use?
3. How does Python compare the tuples `(2, "b")` and `(2, "a")`?

<details>
<summary>Answers</summary>

1. About 20, because each level doubles the number of nodes and 2^20 is about one million (Topic 10).
2. A queue, usually a `collections.deque` (Topic 5 and Topic 10).
3. Item by item from the left. The first items are equal, so the second items decide: `"a" < "b"`, so `(2, "a")` is smaller (Day 5).

</details>

---

## 1. What a Priority Queue Is

A FIFO queue (Topic 5) removes items in arrival order. Many systems need a different rule: remove the most important item next, whenever it arrived. A hospital triage desk is a standard example. Each patient is assigned an **urgency** level (1 is the most urgent), the next patient called is always the one with the lowest number, and patients with equal urgency are called in arrival order. Operating-system schedulers, support-ticket systems and job queues follow the same rule.

![The same four patients, stored as (name, urgency) tuples in arrival order: (Asha, 3), (Ben, 1), (Chen, 4), (Dev, 2). A FIFO queue removes them with popleft in arrival order: Asha, Ben, Chen, Dev. A priority queue removes the smallest urgency first: Ben, Dev, Asha, Chen. Lower urgency numbers mean more urgent. Scanning a list for each pop costs O(n); a heap costs O(log n) per push and pop.](images/er-room.svg)

A **priority queue** is defined by three operations:

- **push**: add an item with a priority;
- **pop**: remove and return the item with the best priority;
- **peek**: return that item without removing it.

The code below processes the same four patients with a FIFO queue and with a naive priority queue built on a plain list.

```python
from collections import deque

arrivals = [("Asha", 3), ("Ben", 1), ("Chen", 4), ("Dev", 2)]   # (name, urgency)

line = deque(arrivals)
print("queue order: ", [line.popleft()[0] for _ in range(len(line))])

waiting = list(arrivals)
order = []
while waiting:
    most_urgent = min(waiting, key=lambda patient: patient[1])   # scans the whole list: O(n)
    waiting.remove(most_urgent)                      # another O(n)
    order.append(most_urgent[0])
print("triage order:", order)
```

Output:

```
queue order:  ['Asha', 'Ben', 'Chen', 'Dev']
triage order: ['Ben', 'Dev', 'Asha', 'Chen']
```

The list version produces the correct order, but every pop scans all waiting patients: O(n) per pop and O(n^2) to process `n` patients. Keeping the list sorted moves the cost elsewhere, because each insertion must shift items to keep the order, which is also O(n). A heap performs both push and pop in **O(log n)**, which is why it is the standard implementation.

---

## 2. What Is a Heap?

A **binary heap** is a complete binary tree in which every node satisfies the heap property. In a **min-heap**, the property guarantees that the smallest value is at the root, so it can be read in O(1).

![A min-heap of eight values drawn as a tree. The root 1 is the smallest. Every parent is smaller than or equal to its children: 1 is above 3 and 2, 3 is above 7 and 4, 2 is above 5 and 9, and 7 is above 8. Siblings such as 3 and 2 are in no particular order, so the heap is not sorted.](images/heap-property.svg)

A min-heap follows two rules:

1. **Heap property**: every parent is less than or equal to each of its children. By induction, the root is the minimum of the whole tree.
2. **Shape rule**: the tree is a **complete binary tree**. Every level is full except possibly the last, and the last level is filled from the left with no gaps.

A heap is **not** sorted. The property constrains only parent-child pairs, so siblings and nodes in different subtrees can be in any order. This weaker guarantee is the reason a heap is cheaper to maintain than a sorted list: an update only repairs one root-to-leaf path instead of shifting many items.

The code below prints the heap list level by level, which shows how the list maps onto the tree.

```python
heap = [1, 3, 2, 7, 4, 5, 9, 8]

level, start = 0, 0
while start < len(heap):
    size = 2 ** level                       # level k holds up to 2^k nodes
    print(f"level {level}:", heap[start:start + size])
    start += size
    level += 1
```

Output:

```
level 0: [1]
level 1: [3, 2]
level 2: [7, 4, 5, 9]
level 3: [8]
```

Reading the list in chunks of 1, 2, 4, 8 gives the levels of the tree from left to right. Each parent is less than or equal to its children: `1` is above `3` and `2`, `3` is above `7` and `4`, and so on.

### Complete binary trees

The shape rule keeps the heap balanced. A complete binary tree with `n` nodes has `floor(log2 n) + 1` levels, so every root-to-leaf path has O(log n) nodes. The same rule allows the nodes to be stored in a list with **no gaps** (next section).

![Three tree shapes. The first is complete: levels 0 and 1 are full and the last level fills from the left. The second has a gap in the middle of its last level, so it is not complete. The third has a missing node on level 1 while level 2 has nodes, so it is not complete. Only the first shape can be a heap.](images/complete-or-not.svg)

A heap stays complete because new items are always placed in the next free position on the bottom level, and removal always takes the last position.

---

## 3. A Heap Stored in a List

A heap does not need `TreeNode` objects. Because the tree is complete, the nodes can be numbered in level order (0, 1, 2, 3, ...) and node `i` stored at index `i` of a plain list. Parent and child links are not stored; they are computed from the index.

![The heap 1, 3, 2, 7, 4, 5, 9, 8 drawn as a tree with index numbers, and the same values in a list. Node 3 is at index 1. Its children 7 and 4 are at indexes 3 and 4, which are 2 times 1 plus 1 and 2 times 1 plus 2. Its parent 1 is at index 0, which is 1 minus 1, divided by 2.](images/heap-array.svg)

| From index `i` | Index |
|---|---|
| left child | `2 * i + 1` |
| right child | `2 * i + 2` |
| parent | `(i - 1) // 2` |

```python
heap = [1, 3, 2, 7, 4, 5, 9, 8]

def children(i):
    return [heap[child] for child in (2 * i + 1, 2 * i + 2) if child < len(heap)]

def parent(i):
    return heap[(i - 1) // 2] if i > 0 else None

for i in range(4):
    print(f"index {i}: value {heap[i]}, children {children(i)}, parent {parent(i)}")
```

Output:

```
index 0: value 1, children [3, 2], parent None
index 1: value 3, children [7, 4], parent 1
index 2: value 2, children [5, 9], parent 1
index 3: value 7, children [8], parent 3
```

Index arithmetic is O(1), and the list spends no memory on links, which also makes it cache-friendly. To check the heap property, compare every node with its parent:

```python
def is_min_heap(heap):
    return all(heap[(i - 1) // 2] <= heap[i] for i in range(1, len(heap)))

print(is_min_heap([1, 3, 2, 7, 4, 5, 9, 8]))
print(is_min_heap([1, 3, 2, 0]))            # 0 sits below 3
```

Output:

```
True
False
```

In a list of `n` items, the nodes from index `n // 2` to the end are all leaves. Heapify (Section 6) relies on this fact.

---

## 4. Push: Add and Sift Up

![Pushing 1 into the heap 2, 4, 3, 7, 9, 5, 8. The tree shows 1 appended at index 7, under 7. In the list frames, 1 swaps with its parent 7, then with 4, then with 2, and becomes the root. The result is 1, 2, 3, 4, 9, 5, 8, 7.](images/sift-up.svg)

**Push** inserts a value at the next free position, which keeps the tree complete, and then moves it up until the heap property holds again.

To **push** a value:

1. Append it to the end of the list. This is the next free position on the bottom level, so the tree stays complete.
2. **Sift up**: while the new value is smaller than its parent, swap them. Stop when the parent is less than or equal to it, or when it reaches the root.

```python
def push(heap, value):
    heap.append(value)                      # 1. next free spot
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] <= heap[i]:         # parent is smaller or equal: done
            break
        heap[i], heap[parent] = heap[parent], heap[i]   # 2. swap up one level
        print(f"  swap {heap[parent]} up to index {parent}: {heap}")
        i = parent

numbers = [2, 4, 3, 7, 9, 5, 8]
print("start:", numbers)
push(numbers, 1)
print("after push(1):", numbers)
```

Output:

```
start: [2, 4, 3, 7, 9, 5, 8]
  swap 1 up to index 3: [2, 4, 3, 1, 9, 5, 8, 7]
  swap 1 up to index 1: [2, 1, 3, 4, 9, 5, 8, 7]
  swap 1 up to index 0: [1, 2, 3, 4, 9, 5, 8, 7]
after push(1): [1, 2, 3, 4, 9, 5, 8, 7]
```

`1` starts at index 7, below `7`. It swaps with `7`, then `4`, then `2`, and becomes the new root. Each swap moves the value up one level, and the tree has O(log n) levels, so push is **O(log n)** time and O(1) extra space.

---

## 5. Pop: Remove the Smallest and Sift Down

![Popping from the heap 1, 2, 3, 4, 9, 5, 8, 7. The root 1 is removed and returned. The last item, 7, moves to the root. 7 swaps with its smaller child 2, then with its smaller child 4, and stops because it has no children. The heap is 2, 4, 3, 7, 9, 5, 8.](images/sift-down.svg)

**Pop** removes and returns the minimum, which is always at index 0, and then repairs the heap by moving a replacement value down from the root.

To **pop**:

1. Save `heap[0]` to return later.
2. Move the **last** item into the root and shrink the list by one. The tree stays complete, but the new root is usually larger than its children.
3. **Sift down**: while the item is larger than its smaller child, swap it with that child. Swapping with the **smaller** child guarantees that the new parent is less than or equal to both children.

```python
def sift_down(heap, i, size):
    while True:
        left, right, smallest = 2 * i + 1, 2 * i + 2, i
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:                   # both children are bigger or equal: done
            return
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest

def pop(heap):
    smallest = heap[0]
    last = heap.pop()                       # remove the last item: O(1)
    if heap:
        heap[0] = last                      # it takes the root's place
        sift_down(heap, 0, len(heap))       # and sinks to where it belongs
    return smallest

print(pop(numbers), numbers)
print([pop(numbers) for _ in range(len(numbers))])
```

Output:

```
1 [2, 4, 3, 7, 9, 5, 8]
[2, 3, 4, 5, 7, 8, 9]
```

After `1` is popped, the last item `7` moves to the root. It swaps with the smaller child `2`, then with `4`, and stops at a leaf. Repeated pops return the values in sorted order. Pop is **O(log n)** time and O(1) extra space. `sift_down` takes `size` as a parameter so that heap sort (Section 15) can apply it to the front part of a list.

---

## 6. Heapify: Build a Heap in O(n)

![Heapify on 9, 5, 7, 1, 3, 8, 2 in four frames. The leaves are already heaps. sift_down at index 2 moves 7 below 2. sift_down at index 1 moves 5 below 1. sift_down at index 0 moves 9 down two levels. The result is the heap 1, 3, 2, 5, 9, 8, 7.](images/heapify-steps.svg)

**Heapify** rearranges an unordered list into a valid heap, in place. Pushing the items one by one would cost n pushes at O(log n) each, O(n log n) in total. Heapify works bottom-up instead, repairing small subtrees first, and finishes in O(n).

The steps:

1. Skip the leaves (the second half of the list). A single node is already a valid heap.
2. Iterate backwards from the last parent, index `n // 2 - 1`, to the root, and call `sift_down` on each node.

When the loop reaches a node, both of its subtrees are already heaps, so one sift-down makes the whole subtree under it a heap.

```python
def heapify(items):
    size = len(items)
    for i in range(size // 2 - 1, -1, -1):  # last parent down to the root
        sift_down(items, i, size)
        print(f"  after sift_down({i}): {items}")

data = [9, 5, 7, 1, 3, 8, 2]
heapify(data)
print(data, is_min_heap(data))
```

Output:

```
  after sift_down(2): [9, 5, 2, 1, 3, 8, 7]
  after sift_down(1): [9, 1, 2, 5, 3, 8, 7]
  after sift_down(0): [1, 3, 2, 5, 9, 8, 7]
[1, 3, 2, 5, 9, 8, 7] True
```

`7` sinks below `2`. Then `5` sinks below `1`. Then `9` sinks two levels, past `1` and `3`.

### Why heapify is O(n)

A quick estimate gives O(n log n): n/2 calls, each of which can take O(log n) swaps. That bound is not tight. A node can only sink as far as its height, and most nodes are near the bottom. Half the nodes are leaves and do no work, a quarter sink at most 1 level, an eighth at most 2 levels, and only the root can sink the full height. The sum of `(n / 2^(h+1)) * h` over all heights `h` is less than `n`.

![A complete tree of 15 nodes, level by level. The 8 leaves on the bottom do no work. The 4 nodes above them sink at most 1 level, the 2 above those at most 2 levels, and the root at most 3. The total is at most 3 plus 4 plus 4 plus 0, which is 11 swaps, fewer than 15.](images/heapify-cost.svg)

```python
n = 1_000_000
max_swaps = sum((n // 2 ** (k + 1)) * k for k in range(1, 21))   # nodes at height k sink k levels
print(f"{max_swaps:,}", max_swaps < n)
```

Output:

```
999,894 True
```

Even in the worst case, a million items need fewer than a million swaps. Heapify is therefore **O(n)** time and O(1) extra space.

---

## 7. Python's heapq Module

The `heapq` module in the standard library implements these operations as functions that work on a plain list. It is implemented in C and is the version to use in real code; hand-written `push` and `pop` are for understanding. `heapq` is always a **min-heap**: `heap[0]` is the smallest item.

![The heap 2, 3, 5 and the new value 1. heappushpop pushes first, so 1 is the smallest and comes straight back out; the heap stays 2, 3, 5. heapreplace pops first, so it returns 2 and then adds 1; the heap becomes 1, 3, 5.](images/pushpop-replace.svg)

| Function | What it does | Time |
|---|---|---|
| `heapq.heapify(items)` | turn a list into a heap, in place | O(n) |
| `heapq.heappush(heap, item)` | add `item` | O(log n) |
| `heapq.heappop(heap)` | remove and return the smallest | O(log n) |
| `heap[0]` | peek at the smallest | O(1) |
| `heapq.heappushpop(heap, item)` | push `item`, then pop the smallest, in one step | O(log n) |
| `heapq.heapreplace(heap, item)` | pop the smallest, then push `item`, in one step | O(log n) |
| `heapq.nlargest(k, data)` | the k biggest items, biggest first | O(n log k) |
| `heapq.nsmallest(k, data)` | the k smallest items, smallest first | O(n log k) |

```python
import heapq

tasks = [5, 1, 8, 3, 9, 2]
heapq.heapify(tasks)
print(tasks, tasks[0])

heapq.heappush(tasks, 0)
print(heapq.heappop(tasks), heapq.heappop(tasks))
print(heapq.heappushpop(tasks, 4))          # 4 goes in, the smallest (2) comes out
print(heapq.heapreplace(tasks, 7))          # the smallest (3) comes out, 7 goes in
print(sorted(tasks))

scores = [72, 95, 61, 88, 79, 99, 54]
print(heapq.nlargest(3, scores), heapq.nsmallest(2, scores))

players = [("Asha", 820), ("Ben", 905), ("Chen", 640)]
print(heapq.nlargest(2, players, key=lambda player: player[1]))
```

Output:

```
[1, 3, 2, 5, 9, 8] 1
0 1
2
3
[4, 5, 7, 8, 9]
[99, 95, 88] [54, 61]
[('Ben', 905), ('Asha', 820)]
```

The two combined functions differ in order. `heappushpop` pushes first, so if the new item is the smallest, it is returned immediately and the heap is unchanged. `heapreplace` pops first, so it always returns an item that was already in the heap. Both perform a single sift, which makes them faster than a separate push and pop.

Modify a heap list only through `heapq` functions. Calling `append`, `remove` or item assignment directly breaks the heap property, and later calls to `heappop` return wrong results. If the list has been changed directly, call `heapq.heapify` to restore it.

---

## 8. Max-Heaps with Negated Values

`heapq` provides only a min-heap. The standard way to get a **max-heap** is to store every value **negated**: the largest value becomes the most negative one, so it is at the root. Negate it again when reading or popping.

![Prices 30, 10, 50 and 20 are negated to -30, -10, -50 and -20. heapify makes the min-heap -50, -20, -30, -10, with -50 at the root. Negating the root again gives 50, the largest price.](images/negate.svg)

```python
prices = [30, 10, 50, 20]
max_heap = [-price for price in prices]
heapq.heapify(max_heap)
print(max_heap, -max_heap[0])               # peek at the biggest

heapq.heappush(max_heap, -70)
print([-heapq.heappop(max_heap) for _ in range(3)])
```

Output:

```
[-50, -20, -30, -10] 50
[70, 50, 30]
```

The root `-50` represents the largest price, `50`. After `-70` is pushed, the pops return `-70`, `-50` and `-30`, which negate to the prices in descending order. The costs are unchanged: O(log n) for push and pop, O(1) to peek.

Python 3.14 adds `heapq.heappush_max`, `heapq.heappop_max` and `heapq.heapify_max`, which provide a max-heap directly. Negation works in every Python version and is what most existing code uses. It applies only to numbers; for other keys, store a numeric priority in a tuple (next section).

---

## 9. Ties and Tuples: (priority, counter, item)

`heapq` orders items with `<`. To attach a priority to an item, push a **tuple** with the priority first. Python compares tuples element by element from the left, so the priority decides the order.

![How Python compares the tuples 1, 1, Ben and 1, 3, Dev. The first items, the urgencies, are equal. The second items, the arrival counters, differ: 1 is less than 3, so Ben comes first. The names are never compared.](images/tuple-compare.svg)

When two priorities are equal, Python compares the second element. If that is a name, ties are broken alphabetically, which is rarely the intended rule. If the elements do not support `<`, as with dictionaries or most custom objects, Python raises `TypeError`.

The standard fix is a **counter** between the priority and the item: `(priority, counter, item)`. The counter increases by one on every push, so no two counters are equal. The item is never compared, and items with equal priority are popped in insertion order (FIFO).

```python
import itertools

waiting_room = []
arrival = itertools.count()                 # 0, 1, 2, ...

def arrive(name, urgency):
    heapq.heappush(waiting_room, (urgency, next(arrival), name))

for name, urgency in [("Asha", 3), ("Ben", 1), ("Chen", 3), ("Dev", 1), ("Eva", 2)]:
    arrive(name, urgency)

while waiting_room:
    urgency, order, name = heapq.heappop(waiting_room)
    print(urgency, order, name)
```

Output:

```
1 1 Ben
1 3 Dev
2 4 Eva
3 0 Asha
3 2 Chen
```

Ben and Dev both have urgency 1. Ben was pushed first (counter 1 against 3), so Ben is popped first.

The wrong way: without a counter, a tie between two items that cannot be compared raises an error.

```python
no_counter = []
heapq.heappush(no_counter, (1, {"name": "Ben"}))
try:
    heapq.heappush(no_counter, (1, {"name": "Dev"}))
except TypeError as err:
    print("TypeError:", err)
```

Output:

```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

---

## 10. Top K Largest with a Size-K Min-Heap

A **top-k query** returns the k largest (or smallest) items of a collection, for example the 10 products with the most orders or the 100 slowest API requests in a log. Sorting everything costs O(n log n). A **min-heap of size k** that holds only the k largest items seen so far does the same job in O(n log k).

![Finding the 3 largest daily order counts from the stream 120, 45, 300, 87, 260, 15, 410, 99 with a min-heap of size 3. The first three are pushed. 87 beats 45 and replaces it. 260 beats 87 and replaces it. 15 is skipped. 410 beats 120 and replaces it. 99 is skipped. The heap ends with 260, 300 and 410; its root is always the smallest of the current top 3.](images/top-k-stream.svg)

The root of the heap is always the smallest of the current top k. Each new item is compared with that root only. If it is larger, it replaces the root; otherwise it is discarded.

```python
def top_k(nums, k):
    heap = []                               # the k largest so far; heap[0] is the smallest of them
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heapreplace(heap, num)    # drop the smallest of the top k, add num
    return sorted(heap, reverse=True)

orders = [120, 45, 300, 87, 260, 15, 410, 99]  # orders per product today
print(top_k(orders, 3))
print(heapq.nlargest(3, orders))
```

Output:

```
[410, 300, 260]
[410, 300, 260]
```

A **min**-heap is used for the **largest** items because the decision at each step is whether the new item beats the smallest of the current top k. A min-heap answers that in O(1) with `heap[0]`.

**Complexity**: each of the `n` items costs at most one push or replace on a heap of size `k`, which is O(log k). The total is **O(n log k)** time and **O(k)** space. For the top 10 of a million items, `log2 k` is about 3 while `log2 n` is about 20. The method also works on a **stream** that does not fit in memory, because only `k` items are held at any time. `heapq.nlargest` uses the same approach.

---

## 11. Kth Largest Element

The **kth largest** element is the element that would be at position k if the data were sorted in descending order. It is the **smallest** of the top k, so after the top-k loop from Section 10 it is `heap[0]`.

![A min-heap of size 3 holding the three largest scores so far, 60, 70 and 90. Its root, 60, is the 3rd largest. The new score 80 is greater than the root, so heapreplace removes 60 and inserts 80, and 80 sinks below its smaller child 70. The heap becomes 70, 80, 90, and the new root 70 is the 3rd largest. A score below the root, such as 20, is discarded after one O(1) comparison.](images/podium.svg)

The same structure answers the question repeatedly while data keeps arriving, for example the third-highest exam score so far as results are entered. Keep a min-heap of the top 3 scores; after each insertion, its root is the answer. The diagram shows the last step of the code below.

```python
class KthLargest:
    def __init__(self, k, scores):
        self.k = k
        self.heap = []
        for score in scores:
            self.add(score)

    def add(self, score):                   # O(log k)
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, score)
        elif score > self.heap[0]:
            heapq.heapreplace(self.heap, score)
        return self.heap[0]                 # the kth largest so far

board = KthLargest(3, [40, 70, 55])
for new_score in [60, 90, 20, 80]:
    print(new_score, "->", board.add(new_score))
```

Output:

```
60 -> 55
90 -> 60
20 -> 60
80 -> 70
```

Each `add` is O(log k), and the class uses O(k) memory regardless of how many scores arrive. For a fixed list, `heapq.nlargest(k, nums)[-1]` gives the same answer. Quickselect (Topic 8) is O(n) on average for a fixed list, but it needs the whole list in memory and is harder to implement correctly.

---

## 12. Merge K Sorted Lists

A **k-way merge** combines `k` sorted lists into one sorted list. A typical case is merging the log files of `k` servers, each already sorted by timestamp, or merging sorted chunks in an external sort. The next item of the result is always the smallest of the `k` current **front** items, and a min-heap holds exactly those fronts.

![Merging three sorted lists, 1 4 9, 2 3 10 and 5 6, partway through. 1 and 2 are already in the output. The heap holds one front item from each list as a tuple of value, list number and position: 3 from list 1, 4 from list 0 and 5 from list 2. The root 3 is the next value to output.](images/merge-k.svg)

1. Push the first item of every list, as `(value, list number, position)`.
2. Pop the smallest. Add it to the result. Push the next item from the **same** list.
3. Repeat until the heap is empty.

The list number also acts as a tie-breaker, so equal values never cause later tuple fields to be compared.

```python
def merge_k(lists):
    heap = [(sorted_list[0], i, 0) for i, sorted_list in enumerate(lists) if sorted_list]
    heapq.heapify(heap)
    merged = []
    while heap:
        value, i, j = heapq.heappop(heap)   # i: list number, j: position in that list
        merged.append(value)
        if j + 1 < len(lists[i]):           # that list has more: push its next item
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return merged

logs = [[1, 4, 9], [2, 3, 10], [5, 6], []]
print(merge_k(logs))
print(list(heapq.merge(*logs)))             # the built-in version
```

Output:

```
[1, 2, 3, 4, 5, 6, 9, 10]
[1, 2, 3, 4, 5, 6, 9, 10]
```

With `N` items in total, each item is pushed and popped once on a heap of at most `k` items: **O(N log k)** time and **O(k)** extra space, plus the output. Concatenating the lists and sorting would be O(N log N). `heapq.merge` is the standard-library version; it returns a lazy iterator, so it can merge inputs that are too large to hold in memory.

---

## 13. Running Median with Two Heaps

A **running median** is the median of all values received so far, updated after each new value. A delivery service, for example, may report the median delivery time of the day after every order. Re-sorting after every value costs O(n log n) per update; two heaps reduce that to O(log n) per value and O(1) per query.

![The numbers 5, 15, 1, 3 and 8 split into two heaps. The lower half 5, 3, 1 is a max-heap with 5 on top. The upper half 8, 15 is a min-heap with 8 on top. The two tops are the values closest to the middle. The lower half has one extra item, so the median is its top, 5.](images/two-heaps.svg)

The values are split into two halves:

- `low`: the **lower** half, in a **max-heap** (negated), so its top is the largest of the lower values;
- `high`: the **upper** half, in a **min-heap**, so its top is the smallest of the upper values.

The two tops are the values closest to the middle. If `low` has one extra item, its top is the median. If the halves have the same size, the median is the average of the two tops.

```python
class RunningMedian:
    def __init__(self):
        self.low = []                       # max-heap (negated): the smaller half
        self.high = []                      # min-heap: the bigger half

    def add(self, num):
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))      # biggest small number moves up
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))  # keep low equal or one bigger

    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2

times = RunningMedian()
for minutes in [5, 15, 1, 3, 8]:
    times.add(minutes)
    print(minutes, times.median())
```

Output:

```
5 5
15 10.0
1 5
3 4.0
8 5
```

### Keeping the halves balanced

Two invariants hold after every `add`: every value in `low` is less than or equal to every value in `high`, and `low` has the same number of items as `high` or one more. Each new value first goes into `low`, and then the largest value of `low` moves to `high`, which preserves the ordering invariant. If `high` is now larger than `low`, its smallest value moves back to `low`, which restores the size invariant.

![Adding 5, 15, 1, 3 and 8 one at a time. After 5: low holds 5, median 5. After 15: low 5, high 15, median 10. After 1: low 1 and 5, high 15, median 5. After 3: low 1 and 3, high 5 and 15, median 4. After 8: low 1, 3 and 5, high 8 and 15, median 5. The tops of both halves are always the values next to the middle.](images/median-steps.svg)

Each `add` performs a constant number of pushes and pops: **O(log n)**. `median` only reads the two tops: **O(1)**. The space is O(n), because every value is kept.

---

## 14. Meeting Rooms: A Heap of End Times

Given a day of meetings as `(start, end)` times, the task is to find the minimum number of rooms such that no two overlapping meetings share a room. This is an interval-scheduling problem, and the same structure assigns servers to jobs or vehicles to trips. Sort the meetings by start time and keep a **min-heap of end times**, one entry per room in use. The root is the end time of the room that becomes free first.

![Five meetings on a timeline from 9 to 13 placed in rooms. Room 1 holds 9 to 10, then 10 to 11, then 11 to 13. Room 2 holds 9 to 11. Room 3 holds 10 to 12. At 10:15 all three rooms are busy, and the heap of end times is 11, 11, 12, so three rooms are needed.](images/meeting-rooms.svg)

For each meeting, in start order:

- If the room that frees up first is free by the time this meeting starts (`ends[0] <= start`), reuse it: replace its end time with this meeting's end.
- Otherwise every room is busy, so open a new room: push this meeting's end time.

The size of the heap at the end is the number of rooms needed.

```python
def min_rooms(meetings):
    ends = []                               # min-heap: one end time per room
    for start, end in sorted(meetings):     # by start time
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)    # reuse the room that frees up first
        else:
            heapq.heappush(ends, end)       # all busy: open a new room
        print(f"  {start}-{end}: end times {sorted(ends)}")
    return len(ends)

day = [(9, 11), (9, 10), (10, 12), (10, 11), (11, 13)]
print("rooms:", min_rooms(day))
```

Output:

```
  9-10: end times [10]
  9-11: end times [10, 11]
  10-11: end times [11, 11]
  10-12: end times [11, 11, 12]
  11-13: end times [11, 12, 13]
rooms: 3
```

From 10:00 to 11:00 three meetings overlap (`9-11`, `10-11` and `10-12`), so three rooms are needed. Sorting costs O(n log n) and each meeting performs one O(log n) heap operation: **O(n log n)** time and **O(n)** space in total. Topic 14 covers more interval problems.

---

## 15. Heap Sort

![Heap sort on 4, 10, 3, 5, 1. First the list becomes the max-heap 10, 5, 3, 4, 1. Then the root swaps with the last item of the heap part and the heap shrinks by one, four times. The sorted part grows from the right: 10, then 5 10, then 4 5 10, then 3 4 5 10, and finally the list is 1, 3, 4, 5, 10.](images/heap-sort.svg)

**Heap sort** is an in-place comparison sort that builds a max-heap from the list and then repeatedly moves the maximum to the end of the unsorted part.

The steps:

1. Build a **max**-heap from the list (heapify, O(n)). The largest value is now at index 0.
2. Swap the root with the last item of the heap part. The largest value is now in its final position.
3. Shrink the heap part by one and sift the new root down.
4. Repeat until the heap part has one item.

The sorted part grows from the back of the list.

```python
def sift_down_max(items, i, size):          # like sift_down, but the bigger child rises
    while True:
        left, right, largest = 2 * i + 1, 2 * i + 2, i
        if left < size and items[left] > items[largest]:
            largest = left
        if right < size and items[right] > items[largest]:
            largest = right
        if largest == i:
            return
        items[i], items[largest] = items[largest], items[i]
        i = largest

def heap_sort(items):
    size = len(items)
    for i in range(size // 2 - 1, -1, -1):  # 1. build a max-heap
        sift_down_max(items, i, size)
    print("max-heap:", items)
    for end in range(size - 1, 0, -1):
        items[0], items[end] = items[end], items[0]   # 2. biggest goes to the end
        sift_down_max(items, 0, end)                  # 3. fix the smaller heap
        print("  ", items[:end], "| sorted:", items[end:])
    return items

print(heap_sort([4, 10, 3, 5, 1]))
```

Output:

```
max-heap: [10, 5, 3, 4, 1]
   [5, 4, 3, 1] | sorted: [10]
   [4, 1, 3] | sorted: [5, 10]
   [3, 1] | sorted: [4, 5, 10]
   [1] | sorted: [3, 4, 5, 10]
[1, 3, 4, 5, 10]
```

Heap sort is **O(n log n)** in the best, average and worst case and uses **O(1)** extra space. It is not **stable** (Topic 8): equal items can change their relative order. In Python code, `sorted()` and `list.sort()` are faster in practice and stable, so use them; heap sort matters as the reference example of a worst-case O(n log n) sort with O(1) extra space.

---

## 16. Big O of Heap Operations

| Operation | Time | Space |
|---|---|---|
| Peek at the top, `heap[0]` | O(1) | O(1) |
| Push, `heappush` | O(log n) | O(1) |
| Pop, `heappop` | O(log n) | O(1) |
| `heappushpop`, `heapreplace` | O(log n) | O(1) |
| Build from a list, `heapify` | O(n) | O(1), in place |
| Search for any value, `value in heap` | O(n) | O(1) |
| Top k or kth largest of n items | O(n log k) | O(k) |
| Merge k sorted lists, N items in total | O(N log k) | O(k) |
| Running median, per new number | O(log n) | O(n) in total |
| Meeting rooms for n meetings | O(n log n) | O(n) |
| Heap sort | O(n log n) | O(1) |

Compare the ways to build a priority queue:

| Structure | Push | Pop the smallest | Peek |
|---|---|---|---|
| Unsorted list | O(1) | O(n), must scan | O(n) |
| Sorted list | O(n), must shift | O(1) from the end | O(1) |
| Heap | O(log n) | O(log n) | O(1) |

A heap is not the fastest structure for any single operation, but no operation is slow. When a problem requires repeatedly removing the smallest or largest item while new items keep arriving, or asks for the top k, a heap is usually the right structure. If you also need fast search or removal of arbitrary items, a heap is the wrong choice: both are O(n).

### Heaps in real software

| Where | What the heap holds | Why a heap |
|---|---|---|
| Operating system schedulers | processes waiting for the CPU, by priority | always run the highest-priority task next |
| Maps and route planners | places to visit, by distance so far | Dijkstra's shortest path pops the closest place next (Topic 12) |
| Discrete-event simulations | future events, by timestamp | process events in time order |
| Analytics and monitoring | the top k items by a metric | a size-k heap over millions of records |
| Triage and support queues | patients or tickets, by urgency, then arrival | the triage queue from Section 1 |
| Timers in servers and browsers | timeouts, by the time they fire | the next timer to fire is always at the root |
| File compression (Huffman coding) | symbol groups, by frequency | repeatedly merge the two least frequent groups |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `heapq.heappop(nums)` on a plain list | wrong answer: not the smallest | the list was never made into a heap | call `heapq.heapify(nums)` first |
| `heap[-1]` to get the largest | wrong answer | a min-heap only guarantees the minimum; the last item is an arbitrary leaf | use a max-heap with negated values, or `max(heap)` in O(n) |
| `heapq.heappush(heap, (1, {"name": "Ben"}))` twice | `TypeError: '<' not supported between instances of 'dict' and 'dict'` | equal priorities make Python compare the items | push `(priority, next(counter), item)` |
| `max_heap = [-num for num in nums]` and then `heapq.heappop(max_heap)` | the answer is negative | forgot to negate back | `-heapq.heappop(max_heap)` |
| `heapq.heappop([])` | `IndexError: index out of range` | popping from an empty heap | check `if heap:` first |
| `heap.remove(item)` or `heap.append(item)` | later pops return wrong answers | the heap property is broken | use `heappush`, or `heapify` again after changing the list |
| `sorted(nums)[-k:]` for the top k of a huge stream | slow and uses O(n) memory | sorts everything to keep only k | a size-k min-heap, O(n log k) time and O(k) space |
| top k largest with a max-heap of every item | O(n log n) time and O(n) memory | keeps every item, not only the k best | a min-heap of size k, compared with `heap[0]` |

---

## Summary

```python
import heapq                                    # always a MIN-heap on a plain list

heapq.heapify(items)                            # O(n), in place
heapq.heappush(heap, item)                      # O(log n)
heapq.heappop(heap)                             # O(log n)
heap[0]                                         # peek at the smallest, O(1)
heapq.heappushpop(heap, item)                   # push, then pop
heapq.heapreplace(heap, item)                   # pop, then push
heapq.nlargest(k, data, key=func)               # O(n log k)
heapq.nsmallest(k, data)                        # O(n log k)

# Stored as a list: children 2i+1 and 2i+2, parent (i-1)//2. Leaves from n//2.
# Push: append, sift up. Pop: last item to the root, sift down to the smaller child.
# Max-heap: push -value, read -heap[0]. Ties: (priority, next(counter), item).
# Top k largest: min-heap of size k; replace heap[0] when num > heap[0]. kth largest = heap[0].
# Merge k lists: heap of (value, list_index, position). Running median: max-heap low + min-heap high.
# Meeting rooms: sort by start, min-heap of end times; reuse when ends[0] <= start.
# Heap sort: max-heapify, swap root to the end, sift down. O(n log n), O(1) space, not stable.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** The heap list is `[2, 5, 3, 9, 6]`. What are the children of `5`, and what is the parent of `6`?

**2.** You push `1` into the min-heap `[2, 5, 3, 9, 6]`. Write the list after each swap.

**3.** Why do you use a **min**-heap of size k to find the k **largest** items, and what is the time complexity?

**4.** Why does `heapq.heapify` take O(n) time, not O(n log n)?

**5.** Two patients have the same urgency. What do you push onto the heap so that the first to arrive is popped first and the program never compares two patient records?

<details>
<summary>Answers</summary>

1. `5` is at index 1, so its children are at indexes 3 and 4: `9` and `6`. `6` is at index 4, so its parent is at index `(4 - 1) // 2 = 1`: `5`.
2. Append: `[2, 5, 3, 9, 6, 1]`. `1` is at index 5, parent index 2 (`3`): swap to `[2, 5, 1, 9, 6, 3]`. Parent index 0 (`2`): swap to `[1, 5, 2, 9, 6, 3]`. It is the root, so stop.
3. The heap holds the k largest items so far, and its root is the smallest of them. Each new item only needs to be compared with that root, which is read in O(1). Every item costs at most one O(log k) operation, so the total is O(n log k) time and O(k) space.
4. A node can sink at most as many levels as its height, and most nodes are near the bottom. Half are leaves and do no work, a quarter sink at most one level, an eighth at most two, and so on. The sum of these bounds is less than n.
5. A tuple `(urgency, counter, patient)`, where the counter goes up by one for each arrival, for example from `itertools.count()`. Equal urgencies are decided by the counter, which is never equal, so the patient records are never compared.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
