# Topic 11: Heaps and Priority Queues

In a hospital emergency room, patients are not seen in the order they arrive. A person with a heart attack goes before a person with a sprained ankle, even if the ankle arrived first. A structure that always hands you the most important item next is called a **priority queue**, and the usual way to build one is a **heap**. This topic shows what a heap is, how it is stored in a plain Python list, and how adding and removing items keeps it in shape in O(log n) time. You will then use Python's `heapq` module to solve the heap problems interviewers ask most: the top k items, the kth largest, merging sorted lists, the running median, and meeting rooms. A heap is drawn as a tree, so this topic builds directly on Topic 10.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a priority queue differs from a normal queue, with a real-world example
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
| **Priority queue** | A collection where you always take out the item with the highest priority next, not the oldest | an emergency room waiting list |
| **Heap** | A complete binary tree that keeps the smallest (or largest) item at the root | `[1, 3, 2, 7, 4]` |
| **Min-heap** | A heap where every parent is smaller than or equal to its children, so the root is the smallest | `heapq` in Python |
| **Max-heap** | A heap where every parent is bigger than or equal to its children, so the root is the largest | built with negated values |
| **Heap property** | The parent-child order rule that every node in a heap must follow | parent `<=` child |
| **Complete binary tree** | A binary tree where every level is full except maybe the last, which fills from the left | a heap's shape |
| **Peek** | Look at the top item without removing it | `heap[0]`, O(1) |
| **Push** | Add an item and restore the heap property | `heapq.heappush(h, 5)` |
| **Pop** | Remove the top item and restore the heap property | `heapq.heappop(h)` |
| **Sift up** | Swap a new item with its parent while it is smaller, moving it up the tree | used by push |
| **Sift down** | Swap an item with its smaller child while it is bigger, moving it down the tree | used by pop |
| **Heapify** | Turn an unordered list into a heap in place, in O(n) time | `heapq.heapify(nums)` |
| **`heapq`** | Python's standard library module of min-heap functions that work on a plain list | `import heapq` |
| **Tie-breaker** | An extra value in a tuple that decides the order when priorities are equal | an arrival counter |
| **Top k** | The k largest (or smallest) items of a collection | the 10 most played songs |
| **Median** | The middle value of sorted data; with an even count, the average of the two middle values | the median of 1, 3, 5, 15 is 4.0 |
| **Two heaps** | A max-heap for the smaller half of the data and a min-heap for the bigger half | running median |
| **Heap sort** | A sort that builds a heap and then removes the top item repeatedly | O(n log n), in place |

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

## 1. The Emergency Room Problem

A normal queue is fair in time: first come, first served. That is right for a ticket line, but wrong for an emergency room. There, a nurse gives each patient an **urgency** number when they arrive (1 is most urgent), and the doctor always sees the most urgent patient next. Among equally urgent patients, the one who came first goes first.

![Four patients and a doctor. In a normal queue they are seen in arrival order: Asha with urgency 3, Ben with 1, Chen with 4, Dev with 2. In a priority queue the most urgent is seen first: Ben, then Dev, then Asha, then Chen. Urgency 1 is the most urgent.](images/er-room.svg)

A **priority queue** supports three operations:

- **push**: add an item with a priority;
- **pop**: remove the item with the best priority;
- **peek**: look at that item without removing it.

```python
from collections import deque

arrivals = [("Asha", 3), ("Ben", 1), ("Chen", 4), ("Dev", 2)]   # (name, urgency)

line = deque(arrivals)
print("queue order: ", [line.popleft()[0] for _ in range(len(line))])

waiting = list(arrivals)
order = []
while waiting:
    most_urgent = min(waiting, key=lambda p: p[1])   # scans the whole list: O(n)
    waiting.remove(most_urgent)                      # another O(n)
    order.append(most_urgent[0])
print("triage order:", order)
```

Output:

```
queue order:  ['Asha', 'Ben', 'Chen', 'Dev']
triage order: ['Ben', 'Dev', 'Asha', 'Chen']
```

The second version gives the right order, but every pick scans every waiting patient. With `n` patients that is O(n) per pop and O(n^2) in total. Keeping the list sorted does not help much either: each new arrival must be inserted in the right place, which shifts items and costs O(n). A heap does both push and pop in **O(log n)**.

---

## 2. What Is a Heap?

A **heap** is a binary tree that keeps the most important item at the top. In a **min-heap** that is the smallest value, so the heap can always hand it out in O(1).

![A min-heap of eight values drawn as a tree. The root 1 is the smallest. Every parent is smaller than or equal to its children: 1 is above 3 and 2, 3 is above 7 and 4, 2 is above 5 and 9, and 7 is above 8. Siblings such as 3 and 2 are in no particular order, so the heap is not sorted.](images/heap-property.svg)

A min-heap follows two rules:

1. **Heap property**: every parent is smaller than or equal to each of its children. So the smallest value is always at the root.
2. **Shape rule**: the tree is a **complete binary tree**. Every level is full, except perhaps the last, and the last level fills from the left with no gaps.

That is all. A heap is **not** sorted. Siblings can be in any order, and a small value can sit deep on one side while a bigger value sits high on the other side. The heap only promises one thing: the root is the smallest. That weaker promise is why it is cheaper to keep than a sorted list.

A real-world picture: a company where every manager is more senior than the people they manage. The most senior person is at the top, but two people on the same level can be in any order.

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

Reading the list in chunks of 1, 2, 4, 8 gives the levels of the tree, from left to right. `1` is smaller than its children `3` and `2`; `3` is smaller than `7` and `4`; and so on.

### Complete binary trees

The shape rule keeps the heap balanced. A complete binary tree with `n` nodes always has about `log2 n` levels, so a path from the root to a leaf is short. It also means the nodes can be packed into a list with **no gaps**, which is the next section.

![Three tree shapes. The first is complete: levels 0 and 1 are full and the last level fills from the left. The second has a gap in the middle of its last level, so it is not complete. The third has a missing node on level 1 while level 2 has nodes, so it is not complete. Only the first shape can be a heap.](images/complete-or-not.svg)

A tree with a hole in its last level, or with a missing node in a middle level, is not complete. A heap never allows that: new items always go into the next free spot on the bottom level, from the left.

---

## 3. A Heap Stored in a List

A heap does not need `TreeNode` objects. Because the tree is complete, you can number the nodes in level order, 0, 1, 2, 3 and so on, and store node number `i` at index `i` of a plain list. The links are not stored at all. They are worked out with arithmetic.

![The heap 1, 3, 2, 7, 4, 5, 9, 8 drawn as a tree with index numbers, and the same values in a list. Node 3 is at index 1. Its children 7 and 4 are at indexes 3 and 4, which are 2 times 1 plus 1 and 2 times 1 plus 2. Its parent 1 is at index 0, which is 1 minus 1, divided by 2.](images/heap-array.svg)

| From index `i` | Index |
|---|---|
| left child | `2 * i + 1` |
| right child | `2 * i + 2` |
| parent | `(i - 1) // 2` |

It is like seats in a cinema numbered row by row: if you know the numbering rule, you can work out who sits behind whom without drawing lines.

```python
heap = [1, 3, 2, 7, 4, 5, 9, 8]

def children(i):
    return [heap[c] for c in (2 * i + 1, 2 * i + 2) if c < len(heap)]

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

Index arithmetic is O(1), and the list wastes no memory on links. You can check the heap property by comparing every node with its parent:

```python
def is_min_heap(h):
    return all(h[(i - 1) // 2] <= h[i] for i in range(1, len(h)))

print(is_min_heap([1, 3, 2, 7, 4, 5, 9, 8]))
print(is_min_heap([1, 3, 2, 0]))            # 0 sits below 3
```

Output:

```
True
False
```

In a list of `n` items, the nodes from index `n // 2` to the end are all leaves. Heapify (Section 6) uses that fact.

---

## 4. Push: Add and Sift Up

Pushing adds a new value at the bottom of the tree and lets it climb until it is in the right place. The tree stays complete the whole time.

![Pushing 1 into the heap 2, 4, 3, 7, 9, 5, 8. The tree shows 1 appended at index 7, under 7. In the list frames, 1 swaps with its parent 7, then with 4, then with 2, and becomes the root. The result is 1, 2, 3, 4, 9, 5, 8, 7.](images/sift-up.svg)

To **push** a value:

1. Append it to the end of the list. This keeps the tree complete: the new node goes into the next free spot on the bottom level.
2. **Sift up**: while the new value is smaller than its parent, swap them. Stop when the parent is smaller or equal, or the value reaches the root.

Think of a new employee who is more senior than their manager. They swap places, and keep swapping upward until their manager is more senior than them.

```python
def push(heap, val):
    heap.append(val)                        # 1. next free spot
    i = len(heap) - 1
    while i > 0:
        p = (i - 1) // 2
        if heap[p] <= heap[i]:              # parent is smaller or equal: done
            break
        heap[i], heap[p] = heap[p], heap[i] # 2. swap up one level
        print(f"  swap {heap[p]} up to index {p}: {heap}")
        i = p

h = [2, 4, 3, 7, 9, 5, 8]
print("start:", h)
push(h, 1)
print("after push(1):", h)
```

Output:

```
start: [2, 4, 3, 7, 9, 5, 8]
  swap 1 up to index 3: [2, 4, 3, 1, 9, 5, 8, 7]
  swap 1 up to index 1: [2, 1, 3, 4, 9, 5, 8, 7]
  swap 1 up to index 0: [1, 2, 3, 4, 9, 5, 8, 7]
after push(1): [1, 2, 3, 4, 9, 5, 8, 7]
```

`1` starts at index 7, below `7`. It swaps with `7`, then `4`, then `2`, and becomes the new root. Each swap moves one level up, and there are about `log2 n` levels, so push is **O(log n)** time and O(1) extra space.

---

## 5. Pop: Remove the Smallest and Sift Down

The smallest value is always at index 0. Popping removes it and then repairs the heap by letting a big value sink back down.

![Popping from the heap 1, 2, 3, 4, 9, 5, 8, 7. The root 1 is removed and returned. The last item, 7, moves to the root. 7 swaps with its smaller child 2, then with its smaller child 4, and stops because it has no children. The heap is 2, 4, 3, 7, 9, 5, 8.](images/sift-down.svg)

To **pop**:

1. Save `heap[0]` to return later.
2. Move the **last** item into the root and shrink the list by one. The tree stays complete, but the root is now probably too big.
3. **Sift down**: while the item is bigger than its smaller child, swap it with that child. Always pick the **smaller** child, so the new parent is smaller than both children.

In the emergency room, the doctor takes the most urgent patient. The list is then reorganised so the next most urgent is at the front.

```python
def sift_down(heap, i, n):
    while True:
        left, right, small = 2 * i + 1, 2 * i + 2, i
        if left < n and heap[left] < heap[small]:
            small = left
        if right < n and heap[right] < heap[small]:
            small = right
        if small == i:                      # both children are bigger or equal: done
            return
        heap[i], heap[small] = heap[small], heap[i]
        i = small

def pop(heap):
    smallest = heap[0]
    last = heap.pop()                       # remove the last item: O(1)
    if heap:
        heap[0] = last                      # it takes the root's place...
        sift_down(heap, 0, len(heap))       # ...and sinks to where it belongs
    return smallest

print(pop(h), h)
print([pop(h) for _ in range(len(h))])
```

Output:

```
1 [2, 4, 3, 7, 9, 5, 8]
[2, 3, 4, 5, 7, 8, 9]
```

After popping `1`, the last item `7` goes to the root, swaps with the smaller child `2`, then with `4`, and stops. The heap is back to how it was before the push. Popping again and again returns the values in sorted order. Pop is **O(log n)** time and O(1) extra space. `sift_down` takes the size `n` as a parameter so that heap sort (Section 15) can reuse it.

---

## 6. Heapify: Build a Heap in O(n)

To turn an unordered list into a heap, you could push the items one by one: n pushes at O(log n) each, so O(n log n). **Heapify** is faster. It works bottom-up, in place, and fixes small subtrees first.

![Heapify on 9, 5, 7, 1, 3, 8, 2 in four frames. The leaves are already heaps. sift_down at index 2 moves 7 below 2. sift_down at index 1 moves 5 below 1. sift_down at index 0 moves 9 down two levels. The result is the heap 1, 3, 2, 5, 9, 8, 7.](images/heapify-steps.svg)

The steps:

1. Skip the leaves (the second half of the list). A single node is already a valid heap.
2. Go backwards from the last parent, index `n // 2 - 1`, to the root, and call `sift_down` on each one.

When you reach a node, both of its subtrees are already heaps, so one sift-down fixes the whole subtree under it.

```python
def heapify(items):
    n = len(items)
    for i in range(n // 2 - 1, -1, -1):     # last parent down to the root
        sift_down(items, i, n)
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

It looks like O(n log n): n/2 calls to a function that can take log n steps. But most nodes are near the bottom, and nodes near the bottom can only sink a short way. Half the nodes are leaves and do no work. A quarter can sink at most 1 level, an eighth at most 2 levels, and only the root can sink the full height. Added up, the total work is less than `n` swaps.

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

Even counting the worst case at every level, a million items need fewer than a million swaps. So heapify is **O(n)** time and O(1) extra space. Interviewers like this question, because the answer is surprising.

---

## 7. Python's heapq Module

You will rarely write `push` and `pop` yourself. Python's `heapq` module does the same work on a plain list, written in C so it is fast. It is always a **min-heap**: `heap[0]` is the smallest item.

![The heap 2, 3, 5 and the new value 1. heappushpop pushes first, so 1 is the smallest and comes straight back out; the heap stays 2, 3, 5. heapreplace pops first, so it returns 2 and then adds 1; the heap becomes 1, 3, 5.](images/pushpop-replace.svg)

| Function | What it does | Time |
|---|---|---|
| `heapq.heapify(lst)` | turn a list into a heap, in place | O(n) |
| `heapq.heappush(h, x)` | add `x` | O(log n) |
| `heapq.heappop(h)` | remove and return the smallest | O(log n) |
| `h[0]` | peek at the smallest | O(1) |
| `heapq.heappushpop(h, x)` | push `x`, then pop the smallest, in one sift | O(log n) |
| `heapq.heapreplace(h, x)` | pop the smallest, then push `x`, in one sift | O(log n) |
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
print(heapq.nlargest(2, players, key=lambda p: p[1]))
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

Notice the difference between the two combined functions. `heappushpop` pushes first, so if the new item is the smallest it comes straight back out. `heapreplace` pops first, so it always returns an old item, even if the new one is smaller.

Only use `heapq` functions on a heap list. If you change the list yourself, for example with `append` or `remove`, the heap property breaks and `heappop` returns wrong answers. Call `heapq.heapify` again to repair it.

---

## 8. Max-Heaps with Negated Values

`heapq` only gives you a min-heap. To get a **max-heap**, store every value **negated**. The biggest value becomes the most negative, so it rises to the root. Negate again when you take it out.

![Prices 30, 10, 50 and 20 are negated to -30, -10, -50 and -20. heapify makes the min-heap -50, -20, -30, -10, with -50 at the root. Negating the root again gives 50, the biggest price.](images/negate.svg)

Picture a price board where the most expensive item must always be on top. Flip every price to negative, and "the smallest" now means "the most expensive".

```python
prices = [30, 10, 50, 20]
max_heap = [-p for p in prices]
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

The heap holds `-50` at the root, which stands for the biggest price, `50`. After pushing `-70`, the pops come out as `-70`, `-50`, `-30`, and negating them gives the prices from the biggest down. Every operation keeps its min-heap cost: O(log n) for push and pop, O(1) to peek.

Python 3.14 adds `heapq.heappush_max`, `heapq.heappop_max` and `heapq.heapify_max`, which do this for you. Negation works in every version of Python and is what most interviewers expect, so learn it first.

---

## 9. Ties and Tuples: (priority, counter, item)

`heapq` compares items with `<`. To store a priority with each item, push a **tuple**. Python compares tuples one position at a time, so the first item, the priority, decides the order.

![How Python compares the tuples 1, 1, Ben and 1, 3, Dev. The first items, the urgencies, are equal. The second items, the arrival counters, differ: 1 is less than 3, so Ben comes first. The names are never compared.](images/tuple-compare.svg)

When two priorities are equal, Python moves on to the second item. If that is a name, ties are broken alphabetically, which is usually not what you want. If it is something that cannot be compared, such as a dictionary, Python raises an error. The fix is a **counter** in the middle: `(priority, counter, item)`. The counter goes up by one for each push, so it is never equal, the item itself is never compared, and equal priorities come out in arrival order.

```python
import itertools

er = []
arrival = itertools.count()                 # 0, 1, 2, ...

def arrive(name, urgency):
    heapq.heappush(er, (urgency, next(arrival), name))

for name, urgency in [("Asha", 3), ("Ben", 1), ("Chen", 3), ("Dev", 1), ("Eva", 2)]:
    arrive(name, urgency)

while er:
    urgency, order, name = heapq.heappop(er)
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

Ben and Dev are both urgency 1. Ben arrived first (counter 1 against 3), so Ben is seen first. Without the counter, a tie between two items that cannot be compared fails:

```python
bad = []
heapq.heappush(bad, (1, {"name": "Ben"}))
try:
    heapq.heappush(bad, (1, {"name": "Dev"}))
except TypeError as err:
    print("TypeError:", err)
```

Output:

```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

---

## 10. Top K Largest with a Size-K Min-Heap

"Find the k largest items" is the most common heap question. Sorting everything costs O(n log n). A better idea keeps only the k best items seen so far in a **min-heap of size k**.

![Finding the top 3 song play counts from the stream 120, 45, 300, 87, 260, 15, 410, 99 with a min-heap of size 3. The first three are pushed. 87 beats 45 and replaces it. 260 beats 87 and replaces it. 15 is skipped. 410 beats 120 and replaces it. 99 is skipped. The heap ends with 260, 300 and 410; its root is always the weakest of the top 3.](images/top-k-stream.svg)

Think of a talent show with only k places in the final. The weakest finalist always sits by the door (the heap root). When a new act arrives, it only has to beat that one person. If it does, the weakest finalist leaves and the new act takes a seat. If it does not, it goes home and nothing changes.

```python
def top_k(nums, k):
    heap = []                               # the k best so far; heap[0] is the weakest of them
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)      # the weakest finalist leaves
    return sorted(heap, reverse=True)

plays = [120, 45, 300, 87, 260, 15, 410, 99]   # plays per song today
print(top_k(plays, 3))
print(heapq.nlargest(3, plays))
```

Output:

```
[410, 300, 260]
[410, 300, 260]
```

Why a **min**-heap for the **largest** items? Because the question at every step is "is this new item better than the worst of my top k?", and a min-heap answers that in O(1) with `heap[0]`.

**Complexity**: each of the `n` items costs at most one push or replace on a heap of size `k`, which is O(log k). Total **O(n log k)** time and **O(k)** space. When `k` is small, such as the top 10 songs out of a million plays, `log k` is about 3 instead of `log n` about 20. It also works on a **stream** that is too big to keep in memory: you only ever hold `k` items. `heapq.nlargest` uses the same idea.

---

## 11. Kth Largest Element

The kth largest item is the **smallest** of the top k. So after the top-k loop, the answer is simply `heap[0]`.

![A three-place podium holds the top 3 scores: 90 in first place, 70 in second and 60 in third. The min-heap of the podium is 60, 70, 90, and its root 60 is the 3rd largest score. A new score of 80 beats 60, so 60 leaves and the podium becomes 70, 80, 90, with 70 as the new 3rd largest.](images/podium.svg)

This also works when numbers keep arriving. Think of a game leaderboard that shows the score you need to reach the podium, the third-highest score so far. Keep a min-heap of the top 3 scores. Its root is the bronze medal score.

```python
class KthLargest:
    def __init__(self, k, scores):
        self.k = k
        self.heap = []
        for s in scores:
            self.add(s)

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

Each `add` is O(log k), and the class uses O(k) memory however many scores arrive. For a one-time list, you can also use `heapq.nlargest(k, nums)[-1]`. (Quickselect from Topic 8 finds the kth largest in O(n) average time, but the heap answer is simpler to write correctly in an interview.)

---

## 12. Merge K Sorted Lists

You have `k` sorted lists, such as the log files of `k` servers, each sorted by time. Merge them into one sorted list. The next item of the result must be the smallest of the `k` current **front** items. A min-heap holds exactly those `k` fronts.

![Merging three sorted lists, 1 4 9, 2 3 10 and 5 6, partway through. 1 and 2 are already in the output. The heap holds one front item from each list as a tuple of value, list number and position: 3 from list 1, 4 from list 0 and 5 from list 2. The root 3 is the next value to output.](images/merge-k.svg)

1. Push the first item of every list, as `(value, list number, position)`.
2. Pop the smallest. Add it to the result. Push the next item from the **same** list.
3. Repeat until the heap is empty.

The list number in the tuple is also a tie-breaker, so equal values never compare anything else.

```python
def merge_k(lists):
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):           # that list has more: push its next item
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out

logs = [[1, 4, 9], [2, 3, 10], [5, 6], []]
print(merge_k(logs))
print(list(heapq.merge(*logs)))             # the built-in version
```

Output:

```
[1, 2, 3, 4, 5, 6, 9, 10]
[1, 2, 3, 4, 5, 6, 9, 10]
```

With `N` items in total, every item is pushed and popped once on a heap of at most `k` items: **O(N log k)** time and **O(k)** extra space, plus the output. Joining all lists and sorting would be O(N log N). `heapq.merge` is the built-in version and returns an iterator.

---

## 13. Running Median with Two Heaps

The **median** is the middle value of sorted data. A delivery app might show "median delivery time today" and update it after every order. Sorting after every new number is O(n log n) each time. Two heaps do it in O(log n) per number.

![The numbers 5, 15, 1, 3 and 8 split into two heaps. The smaller half 5, 3, 1 is a max-heap with 5 on top. The bigger half 8, 15 is a min-heap with 8 on top. The two tops face each other at the middle. The smaller half has one extra item, so the median is its top, 5.](images/two-heaps.svg)

Split the numbers into two halves:

- `low`: the **smaller** half, in a **max-heap** (negated), so its top is the biggest of the small numbers;
- `high`: the **bigger** half, in a **min-heap**, so its top is the smallest of the big numbers.

The two tops sit right next to the middle. If `low` has one extra item, its top is the median. If the halves are the same size, the median is the average of the two tops.

```python
class RunningMedian:
    def __init__(self):
        self.low = []                       # max-heap (negated): the smaller half
        self.high = []                      # min-heap: the bigger half

    def add(self, x):
        heapq.heappush(self.low, -x)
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

Every new number first goes into `low`. Then the biggest number of `low` moves to `high`. This makes sure every number in `low` is smaller than or equal to every number in `high`. Finally, if `high` has become bigger, its smallest number moves back to `low`. After each `add`, `low` has the same number of items as `high`, or one more.

![Adding 5, 15, 1, 3 and 8 one at a time. After 5: low holds 5, median 5. After 15: low 5, high 15, median 10. After 1: low 1 and 5, high 15, median 5. After 3: low 1 and 3, high 5 and 15, median 4. After 8: low 1, 3 and 5, high 8 and 15, median 5. The tops of both halves always sit next to the middle line.](images/median-steps.svg)

Each `add` does a few pushes and pops: **O(log n)**. `median` only peeks at the tops: **O(1)**. The space is O(n), because every number is kept.

---

## 14. Meeting Rooms: A Heap of End Times

Given a day of meetings as `(start, end)` times, how many rooms do you need so that no two meetings share a room at the same time? This is the classic scheduling question. Sort the meetings by start time. Keep a **min-heap of end times**, one for each room in use. Its root is the room that becomes free first.

![Five meetings on a timeline from 9 to 13 placed in rooms. Room 1 holds 9 to 10, then 10 to 11, then 11 to 13. Room 2 holds 9 to 11. Room 3 holds 10 to 12. At 10:15 all three rooms are busy, and the heap of end times is 11, 11, 12, so three rooms are needed.](images/meeting-rooms.svg)

For each meeting, in start order:

- If the earliest-ending room is free by the time this meeting starts (`ends[0] <= start`), reuse it: replace its end time with this meeting's end.
- Otherwise every room is busy, so open a new room: push this meeting's end time.

The heap size at the end is the number of rooms.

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

At 10:00 three meetings overlap (`9-11`, `10-11` and `10-12`), so three rooms is the answer. Sorting costs O(n log n) and each meeting does one heap operation, O(log n): **O(n log n)** total, **O(n)** space. The same idea assigns taxis to trips, servers to jobs or checkout lanes to shoppers. Topic 14 covers more interval problems.

---

## 15. Heap Sort

![Heap sort on 4, 10, 3, 5, 1. First the list becomes the max-heap 10, 5, 3, 4, 1. Then the root swaps with the last item of the heap part and the heap shrinks by one, four times. The sorted part grows from the right: 10, then 5 10, then 4 5 10, then 3 4 5 10, and finally the list is 1, 3, 4, 5, 10.](images/heap-sort.svg)

**Heap sort** uses a heap to sort a list in place. A max-heap always knows the biggest value, so you can take the biggest out again and again and put each one at the back of the list.

The steps:

1. Build a **max**-heap from the list (heapify, O(n)). The biggest value is now at index 0.
2. Swap the root with the last item of the heap part. The biggest value is now in its final place at the end.
3. Shrink the heap part by one and sift the new root down.
4. Repeat until the heap part is empty.

The list fills up with sorted values from the back, like a podium filled from first place down.

```python
def sift_down_max(a, i, n):                 # the same as sift_down, but bigger rises
    while True:
        left, right, big = 2 * i + 1, 2 * i + 2, i
        if left < n and a[left] > a[big]:
            big = left
        if right < n and a[right] > a[big]:
            big = right
        if big == i:
            return
        a[i], a[big] = a[big], a[i]
        i = big

def heap_sort(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):     # 1. build a max-heap
        sift_down_max(a, i, n)
    print("max-heap:", a)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]         # 2. biggest goes to the end
        sift_down_max(a, 0, end)            # 3. fix the shrunken heap
        print("  ", a[:end], "| sorted:", a[end:])
    return a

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

Heap sort is **O(n log n)** in every case and uses **O(1)** extra space. It is not **stable** (Topic 8): equal items can change their order. In practice Python's `sorted()` is faster and stable, so heap sort is mostly an interview topic. Know how it works and its complexity.

---

## 16. Big O of Heap Operations

| Operation | Time | Space |
|---|---|---|
| Peek at the top, `h[0]` | O(1) | O(1) |
| Push, `heappush` | O(log n) | O(1) |
| Pop, `heappop` | O(log n) | O(1) |
| `heappushpop`, `heapreplace` | O(log n) | O(1) |
| Build from a list, `heapify` | O(n) | O(1), in place |
| Search for any value, `x in h` | O(n) | O(1) |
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

A heap is never the fastest at one operation, but it is never slow at any of them. When an interviewer says "repeatedly take the smallest" or "the top k", think of a heap.

### Heaps in real software

| Where | What the heap holds | Why a heap |
|---|---|---|
| Operating system schedulers | programs waiting for the processor, by priority | always run the most important task next |
| Maps and route planners | places to visit, by distance so far | Dijkstra's shortest path pops the closest place next (Topic 12) |
| Event simulations and games | future events, by time | process the next event in time order |
| Social media "trending" | the top k posts by score | a size-k heap over millions of posts |
| Hospital and support desks | patients or tickets, by urgency, then arrival | the emergency room from Section 1 |
| Timers in servers and browsers | timeouts, by the time they fire | the next timer to fire is always at the root |
| File compression (Huffman coding) | letter groups, by how often they appear | repeatedly join the two rarest groups |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `heapq.heappop(nums)` on a plain list | wrong answer: not the smallest | the list was never made into a heap | call `heapq.heapify(nums)` first |
| `heap[-1]` to get the biggest | wrong answer | a min-heap only knows its smallest; the last item is just some leaf | use a max-heap with negated values, or `max(heap)` in O(n) |
| `heapq.heappush(h, (1, {"name": "Ben"}))` twice | `TypeError: '<' not supported between instances of 'dict' and 'dict'` | equal priorities make Python compare the items | push `(priority, next(counter), item)` |
| `max_heap = [-x for x in nums]` and then `heapq.heappop(max_heap)` | the answer is negative | forgot to negate back | `-heapq.heappop(max_heap)` |
| `heapq.heappop([])` | `IndexError: index out of range` | popping from an empty heap | check `if heap:` first |
| `heap.remove(x)` or `heap.append(x)` | later pops return wrong answers | the heap property is broken | use `heappush`, or `heapify` again after changing the list |
| `sorted(nums)[-k:]` for the top k of a huge stream | slow and uses O(n) memory | sorts everything to keep only k | a size-k min-heap, O(n log k) time and O(k) space |
| top k largest with a max-heap of every item | O(n log n) time and O(n) memory | keeps every item, not only the k best | a min-heap of size k, compared with `heap[0]` |

---

## Summary

```python
import heapq                                    # always a MIN-heap on a plain list

heapq.heapify(lst)                              # O(n), in place
heapq.heappush(h, x); heapq.heappop(h)          # O(log n)
h[0]                                            # peek at the smallest, O(1)
heapq.heappushpop(h, x); heapq.heapreplace(h, x)
heapq.nlargest(k, data, key=f); heapq.nsmallest(k, data)   # O(n log k)

# Stored as a list: children 2i+1 and 2i+2, parent (i-1)//2. Leaves from n//2.
# Push: append, sift up. Pop: last item to the root, sift down to the smaller child.
# Max-heap: push -x, read -h[0]. Ties: (priority, next(counter), item).
# Top k largest: min-heap of size k; replace heap[0] when x > heap[0]. kth largest = heap[0].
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

**5.** Two patients have the same urgency. What do you put in the heap so that the first to arrive is seen first and the program never compares two patient records?

<details>
<summary>Answers</summary>

1. `5` is at index 1, so its children are at indexes 3 and 4: `9` and `6`. `6` is at index 4, so its parent is at index `(4 - 1) // 2 = 1`: `5`.
2. Append: `[2, 5, 3, 9, 6, 1]`. `1` is at index 5, parent index 2 (`3`): swap to `[2, 5, 1, 9, 6, 3]`. Parent index 0 (`2`): swap to `[1, 5, 2, 9, 6, 3]`. It is the root, so stop.
3. The heap holds the k best items so far, and its root is the weakest of them. Each new item only needs to beat that root, which you can read in O(1). Every item costs at most one O(log k) operation, so the total is O(n log k) time and O(k) space.
4. Most nodes are near the bottom and can only sink a few levels. Half are leaves and do nothing, a quarter sink at most one level, and so on. The sum of all the sinking is less than n.
5. A tuple `(urgency, counter, patient)`, where the counter goes up by one for each arrival, for example from `itertools.count()`. Equal urgencies are decided by the counter, which is never equal, so the patient records are never compared.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
