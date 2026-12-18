# Topic 6: Linked Lists

A **linked list** is a sequence stored as separate node objects, where each node holds one value and a reference to the next node. A Python `list` stores references to its items in one contiguous block of memory, so it can reach any position by arithmetic. A linked list cannot: it reaches a position only by following references from the first node. In exchange, inserting or removing at a position you already hold costs O(1), with no items shifted.

This topic covers building and traversing a linked list, inserting and deleting nodes, and the standard problems built on reference manipulation: reversing a list, finding the middle, detecting a cycle, merging two sorted lists and removing the n-th node from the end. It ends with doubly linked lists and the LRU cache, the design behind `collections.OrderedDict` and many production caches.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Write a `Node` class and build, print and measure a linked list
- Explain when a linked list outperforms a Python list, and what it costs
- Insert a node at the head, at the tail and after a given node, updating references in the correct order
- Delete a node, and use a dummy head node to remove special cases
- Reverse a linked list iteratively and recursively
- Use fast and slow pointers to find the middle and to detect a cycle
- Merge two sorted linked lists and remove the n-th node from the end
- Build a doubly linked list and explain how an LRU cache uses one
- State the time and space complexity of every linked list operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Node** | An object that holds one value and a reference to the next node | `Node("Sunrise")` |
| **Linked list** | A sequence of nodes in which each node refers to the next one; the last refers to `None` | `1 -> 2 -> 3 -> None` |
| **Head** | The first node. A reference to the head is enough to reach every node | `head = Node(1)` |
| **Tail** | The last node. Its `next` is `None` | `tail.next is None` |
| **`next`** | The attribute that holds a reference to the following node, or `None` | `node.next` |
| **Reference** | A name or attribute bound to an object. Assigning a reference does not copy the object | `cur = head` |
| **Traversal** | Visiting every node in order, from the head to the end | `while cur: cur = cur.next` |
| **Singly linked list** | A linked list whose nodes refer only forward, through `next` | `node.next` only |
| **Doubly linked list** | A linked list whose nodes refer both forward (`next`) and backward (`prev`) | `node.prev`, `node.next` |
| **Dummy node** | An extra node placed before the real head, so the first real node is not a special case | `dummy = Node(None, head)` |
| **Fast and slow pointers** | Two references that advance through the list at different rates, usually two nodes and one node per step | finding the middle |
| **Cycle** | A list in which following `next` from some node eventually returns to that node, so `None` is never reached | the last node refers to the third |
| **Stability** | The property that items with equal keys keep their original relative order | merging `a` before `b` on ties |
| **Floyd's algorithm** | Cycle detection with a slow pointer (1 step) and a fast pointer (2 steps), also called tortoise and hare | `has_cycle(head)` |
| **Sentinel** | A dummy node that marks an end of the list; doubly linked lists often use one at each end | sentinel head and tail |
| **Cache** | A bounded store of recent results, kept so they need not be fetched or computed again | recently rendered web pages |
| **LRU cache** | A cache that evicts the Least Recently Used entry when it is full | `functools.lru_cache` |
| **`OrderedDict`** | A dictionary from `collections` that tracks insertion order and can move a key to the end in O(1) | `pages.move_to_end(key)` |

Terms used from earlier: class, `__init__`, `self` and `__repr__` (Day 13); aliasing, when two names refer to the same list (Day 5); `is` for identity (Day 9); Big O, O(1) and O(n) (Topic 1); `list.insert(0, item)` costs O(n) (Topic 1); two pointers (Topic 4); `deque` (Topic 5).

## Recall

1. What is the time complexity of `my_list.insert(0, item)` on a list of n items, and why?
2. After `scores = [1, 2]`, `same_list = scores` and `same_list.append(3)`, what is `scores`?
3. What is the difference between `first == second` and `first is second`?

<details>
<summary>Answers</summary>

1. O(n). Every item already in the list shifts one position to the right to make room at index 0 (Topic 1).
2. `[1, 2, 3]`. `scores` and `same_list` are two references to the same list object; nothing was copied (Day 5).
3. `==` tests whether the two objects have equal values. `is` tests whether both names refer to the same object in memory (Day 9).

</details>

---

## 1. What a Linked List Is

A linked list is a sequence of **nodes**, where each node stores a value and a reference to the next node. The order of the sequence comes only from these references, not from where the nodes sit in memory. You keep a reference to the first node, the **head**, and reach every other node by following `next` references. The last node's `next` is `None`, which marks the end.

![Memory layout compared. Top: a Python list stores references to Intro, Sunrise, Monsoon and Outro in one contiguous block, so item i is at the start address plus i times 8 bytes and indexing is O(1). Bottom: a linked list stores the same values in four nodes at scattered addresses, 0x7a0, 0x210, 0x5c8 and 0x340. Each node holds a value and a next field with the address of the following node; head refers to the first node and the last next is None.](images/ll-treasure-hunt.svg)

A Python list keeps its item references side by side, so the address of item `i` is computed directly and `my_list[i]` is O(1). A linked list has no such arithmetic: reaching position `i` means following `i` references. What it gains is that inserting or removing a node changes only the references of its neighbours. No other node moves, so the cost does not depend on the length of the list.

You will rarely write a linked list in application code, because `list` and `collections.deque` cover most needs. The structure matters for two reasons. It is the basis of several standard library and system components (`deque`, `OrderedDict`, LRU caches, operating system schedulers), and linked list problems are the standard test of whether you can update references precisely without losing part of a data structure.

---

## 2. The Node Class

A node is an instance of a small class with two attributes: `value`, the data it stores, and `next`, a reference to the following node or `None`. You should be able to write this class from memory.

![One node drawn large: a value field holding the string Sunrise and a next field whose arrow refers to the next node. Below, three nodes Sunrise, Monsoon and Outro linked in a chain, with head referring to the first node and the last next referring to None.](images/ll-node-chain.svg)

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node        # the next node, or None at the end

    def __repr__(self):
        return f"Node({self.value!r})"

third = Node("Outro")
second = Node("Monsoon", third)
first = Node("Sunrise", second)
head = first

print(head)
print(head.next)
print(head.next.next.value)
print(head.next.next.next)
```

Output:

```
Node('Sunrise')
Node('Monsoon')
Outro
None
```

Read `head.next.next.value` from left to right: start at the head, follow one reference, follow another, then read the value. Each `.next` is one step along the list.

Two details:

- `next` is also the name of a built-in function. As an attribute (`self.next`) it does not shadow anything, and it is the conventional name. The constructor parameter is called `next_node` so that it does not hide the built-in inside `__init__`.
- The nodes were created from the back. `third` had to exist before `second` could refer to it.

---

## 3. Walking Through a List

Almost every linked list operation starts with a **traversal**: visiting the nodes in order from the head. Keep a reference called `cur` (current), starting at the head. Read `cur.value`, then advance with `cur = cur.next`, and stop when `cur` is `None`. A traversal of n nodes takes O(n) time.

![Traversal frame by frame. The reference cur starts on Intro and the count is 1, then moves to Sunrise with count 2, Monsoon with count 3 and Outro with count 4. In the last frame cur is None, so the loop stops and the length is 4.](images/ll-traverse.svg)

The three helpers below are used throughout the topic. `build` creates a linked list from a Python list, building from the back as in Section 2. `show` returns the list as text. `length` counts the nodes.

```python
def build(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)     # new node in front of the rest
    return head

def show(head):
    parts = []
    cur = head
    while cur is not None:
        parts.append(str(cur.value))
        cur = cur.next               # advance one node
    return " -> ".join(parts + ["None"])

def length(head):
    count = 0
    cur = head
    while cur:
        count += 1
        cur = cur.next
    return count

playlist = build(["Intro", "Sunrise", "Monsoon", "Outro"])
print(show(playlist))
print(length(playlist))
print(show(None))
```

Output:

```
Intro -> Sunrise -> Monsoon -> Outro -> None
4
None
```

All three functions run in O(n) time. `length` uses O(1) extra space: one counter and one reference. A Python list stores its length, so `len()` is O(1); a linked list must traverse every node unless you maintain a counter yourself.

The most common traversal bug is a missing `cur = cur.next`. `cur` then never changes and the loop never ends. A reliable habit is to write `cur = cur.next` as the last line of the loop body as soon as you type `while cur:`, then fill in the work above it.

---

## 4. Why Linked Lists Exist

Inserting at the front of a Python list costs O(n), because every existing item reference shifts one position to the right. A linked list inserts at the front by creating one node whose `next` is the old head. That is a constant number of operations, whatever the length.

![Inserting Intro at the front. In a Python list, Sunrise, Monsoon and Outro each shift one position right before Intro fits at index 0: O(n) moves. In a linked list, a new Intro node refers to the old head Sunrise and becomes the new head: one new reference, O(1).](images/ll-insert-shift.svg)

The benchmark below inserts n items at the front of each structure:

```python
import time

for n in (10_000, 20_000):
    start = time.perf_counter()
    numbers = []
    for i in range(n):
        numbers.insert(0, i)         # shifts every item each time: O(n)
    list_seconds = time.perf_counter() - start

    start = time.perf_counter()
    front = None
    for i in range(n):
        front = Node(i, front)       # one new node, one reference: O(1)
    linked_seconds = time.perf_counter() - start
    print(f"n={n:>6}  list.insert(0, i): {list_seconds * 1000:6.1f} ms   linked list: {linked_seconds * 1000:5.1f} ms")
```

Output (your times will differ; compare how each column grows when n doubles):

```
n= 10000  list.insert(0, i):   11.8 ms   linked list:   2.1 ms
n= 20000  list.insert(0, i):   44.9 ms   linked list:   4.3 ms
```

Doubling n makes the list version about four times slower, because n inserts at O(n) each total O(n^2). The linked version becomes about twice as slow: O(n) in total, O(1) per insert.

The same holds in the middle of the list. If you already hold a reference to a node, inserting after it or removing the node after it takes O(1): you change one or two references. A Python list would shift every item after that position.

### The Cost: No Jumping to an Index

A linked list does not support random access. To reach the node at position `i` you start at the head and follow `i` references, so reading position `i` costs O(i), which is O(n) in the worst case.

![Reading item 3. A Python list computes the address of index 3, Outro, in one step. A linked list starts at the head and follows three references, Intro to Sunrise to Monsoon to Outro, so reading item i costs O(i), O(n) in the worst case.](images/ll-no-index.svg)

```python
def get(head, index):
    cur = head
    for _ in range(index):
        if cur is None:
            break
        cur = cur.next               # one step per position
    if cur is None:
        raise IndexError("linked list index out of range")
    return cur.value

print(get(playlist, 0))
print(get(playlist, 3))
try:
    get(playlist, 9)
except IndexError as err:
    print("IndexError:", err)
```

Output:

```
Intro
Outro
IndexError: linked list index out of range
```

Each node also uses more memory than a list slot. A list slot is one reference; a node is a full Python object that stores the value reference, the `next` reference and object overhead. Nodes are also scattered in memory, which makes traversal slower in practice than iterating over a list. The trade-off is therefore specific: a linked list suits frequent inserts and deletes at positions you already hold, and a Python list suits reads by position and iteration.

---

## 5. Inserting a Node

There are three insertion points: at the head, at the tail, and after a node you already hold a reference to.

![Two inserts. At the head, a new node 0 refers to the old first node 1 and becomes the head, in O(1). At the tail, cur walks from 1 to 2 to 3, the last node, and then 3 refers to the new node 4, in O(n). Keeping a tail reference makes the tail insert O(1) too.](images/ll-insert-ends.svg)

```python
def insert_head(head, value):
    return Node(value, head)         # O(1): the new node refers to the old head

def insert_tail(head, value):
    new = Node(value)
    if head is None:                 # empty list: the new node is the head
        return new
    cur = head
    while cur.next:                  # O(n): walk to the last node
        cur = cur.next
    cur.next = new
    return head

def insert_after(node, value):
    node.next = Node(value, node.next)   # O(1)

songs = build(["Sunrise", "Monsoon"])
songs = insert_head(songs, "Intro")
songs = insert_tail(songs, "Outro")
print(show(songs))
```

Output:

```
Intro -> Sunrise -> Monsoon -> Outro -> None
```

`insert_head` and `insert_tail` return the head, because the head can change. If you call `insert_head(songs, "Intro")` without assigning the result to `songs`, the new node is discarded and `songs` still refers to the "Sunrise" node.

Inserting at the tail traverses the whole list, so it is O(n). Maintaining a second reference, `tail`, to the last node makes appending O(1).

### Inserting in the Middle

To insert a new node after node `cur`, two references change, and their order matters. First set the new node's `next` to the rest of the list, then set `cur.next` to the new node. In the opposite order, `cur.next` is overwritten while it is still the only reference to the rest of the list, and those nodes become unreachable.

![Inserting X after A, in three frames. Before: cur is on A and the new node X is not yet linked. Step 1, new.next = cur.next: X refers to B, and A still refers to B, so nothing is lost. Step 2, cur.next = new: A refers to X, giving A, X, B, C, None.](images/ll-insert-middle.svg)

```python
monsoon = songs.next.next
insert_after(monsoon, "City Lights")
print(show(songs))
```

Output:

```
Intro -> Sunrise -> Monsoon -> City Lights -> Outro -> None
```

`insert_after` performs both steps in one line: `Node(value, node.next)` creates the new node already referring to the rest of the list, then `node.next = ...` links it in. The wrong way, with the steps reversed:

```python
broken = build(["A", "B", "C"])
new = Node("X")
broken.next = new                    # wrong: the reference to B is gone
new.next = broken.next               # this is new itself, not B
print(new.next is new)
```

Output:

```
True
```

The new node now refers to itself, and "B" and "C" are unreachable. Traversing this list would never terminate. The correct order is to link the new node first, then the existing node.

---

## 6. Deleting a Node

To delete a node from a singly linked list, make the node **before** it skip over it: `cur.next = cur.next.next`. Once no reference to the removed node remains, Python's garbage collector frees it. Because the update happens on the preceding node, the search loop looks one node ahead through `cur.next`.

![Deleting Monsoon. First cur stops on Sunrise, the node before the target. Then cur.next = cur.next.next makes Sunrise refer directly to Outro, skipping Monsoon. No reference to Monsoon remains, so Python frees it.](images/ll-delete.svg)

```python
def delete_value(head, target):
    if head is None:
        return None
    if head.value == target:         # deleting the head: the second node becomes the head
        return head.next
    cur = head
    while cur.next and cur.next.value != target:
        cur = cur.next               # stop on the node BEFORE the target
    if cur.next:
        cur.next = cur.next.next     # skip over the target
    return head

songs = delete_value(songs, "Monsoon")
print(show(songs))
songs = delete_value(songs, "Intro")
print(show(songs))
songs = delete_value(songs, "Encore")       # not in the list: nothing changes
print(show(songs))
```

Output:

```
Intro -> Sunrise -> City Lights -> Outro -> None
Sunrise -> City Lights -> Outro -> None
Sunrise -> City Lights -> Outro -> None
```

Finding the target is O(n). The unlinking itself, once you stand on the preceding node, is O(1). Extra space is O(1).

---

## 7. The Dummy Head Trick

`delete_value` needs a separate branch for the head, because the head has no preceding node. Special cases like this are a frequent source of bugs. A **dummy node** removes them: it is an extra node placed in front of the real head, so every real node, including the first, has a predecessor and one rule handles all of them. When the work is done, the real list starts at `dummy.next`.

![A dummy node sits in front of the list 7, 7, 3, 7, 5. Because even the first 7 has a node before it, one rule deletes every 7 with no special case for the head. Afterwards the dummy refers to 3, then 5, and the function returns dummy.next.](images/ll-dummy.svg)

```python
def delete_all(head, target):
    dummy = Node(None, head)         # an extra node in front of the head
    cur = dummy
    while cur.next:
        if cur.next.value == target:
            cur.next = cur.next.next     # skip it, and stay put to check the new next
        else:
            cur = cur.next
    return dummy.next                # the real head, which may have changed

print(show(delete_all(build([7, 7, 3, 7, 5, 7]), 7)))
print(show(delete_all(build([7, 7]), 7)))
print(show(delete_all(build([1, 2]), 7)))
```

Output:

```
3 -> 5 -> None
None
1 -> 2 -> None
```

Time O(n), extra space O(1): one additional node, whatever the length.

Use a dummy node whenever the head might change: deleting, merging two lists, or building a new list node by node.

Note the `else`. After a node is skipped, `cur` stays where it is, because the new `cur.next` may also hold the target. Advancing on every iteration would miss two consecutive 7s.

---

## 8. Reversing a Linked List

Reversing a singly linked list in place means changing every node's `next` to refer to its predecessor, so the old tail becomes the new head. The iterative method traverses the list once with three references. `prev` is the head of the part already reversed, `cur` is the node being processed, and `next_node` saves the rest of the list before `cur.next` is overwritten.

![Reversing 1, 2, 3, 4 frame by frame. At the start prev is None and cur is on 1. After step 1, node 1 refers to None, prev is on 1 and cur on 2. After step 2, 2 refers to 1. After step 3, 3 refers to 2. After step 4, 4 refers to 3, prev is on 4, the new head, and cur is None.](images/ll-reverse.svg)

```python
def reverse(head):
    prev = None
    cur = head
    while cur:
        next_node = cur.next         # 1. save the rest of the list
        cur.next = prev              # 2. point this node backwards
        prev = cur                   # 3. the reversed part grows by one
        cur = next_node              # 4. move on to the rest
    return prev                      # prev is the new head

print(show(reverse(build([1, 2, 3, 4]))))
print(show(reverse(build([42]))))
print(show(reverse(None)))
```

Output:

```
4 -> 3 -> 2 -> 1 -> None
42 -> None
None
```

Time O(n), one pass. Extra space O(1): three references. The new head is `prev`, not `cur`; when the loop ends, `cur` is `None`.

To see the frames from the diagram as text, print both parts after every step:

```python
def reverse_traced(head):
    prev, cur = None, head
    step = 0
    while cur:
        next_node = cur.next
        cur.next = prev
        prev, cur = cur, next_node
        step += 1
        print(f"step {step}: reversed = {show(prev):<24} rest = {show(cur)}")
    return prev

result = reverse_traced(build([1, 2, 3, 4]))
```

Output:

```
step 1: reversed = 1 -> None                rest = 2 -> 3 -> 4 -> None
step 2: reversed = 2 -> 1 -> None           rest = 3 -> 4 -> None
step 3: reversed = 3 -> 2 -> 1 -> None      rest = 4 -> None
step 4: reversed = 4 -> 3 -> 2 -> 1 -> None rest = None
```

### Reversing with Recursion

The recursive version reverses everything after the head first, then fixes one reference. When the recursive call returns, the node after the head is the tail of the reversed remainder, so it must now refer back to the head, and the head must refer to `None`.

![Recursive reversal unwinding. reverse_rec(4) is the base case and returns node 4, the new head. Back in reverse_rec(3), node 4 is made to refer to 3. Back in reverse_rec(2), 3 refers to 2. Back in reverse_rec(1), 2 refers to 1 and 1 refers to None, so the list reads 4, 3, 2, 1.](images/ll-reverse-rec.svg)

```python
def reverse_rec(head):
    if head is None or head.next is None:
        return head                  # empty or one node: already reversed
    new_head = reverse_rec(head.next)    # reverse the rest
    head.next.next = head            # the node after head now refers back to it
    head.next = None                 # head is now the last node
    return new_head

print(show(reverse_rec(build([1, 2, 3, 4]))))
```

Output:

```
4 -> 3 -> 2 -> 1 -> None
```

Time O(n). Space O(n), because each node adds one frame to the call stack. Python's default recursion limit is 1,000 frames, so a list of 5,000 nodes raises `RecursionError`. Prefer the iterative version in real code. Topic 7 covers recursion in depth.

---

## 9. Fast and Slow Pointers: Finding the Middle

The **fast and slow pointer** technique moves two references through the list at different rates. To find the middle node in a single pass without knowing the length, advance `slow` by one node and `fast` by two nodes per step. When `fast` reaches the end, `slow` has covered half the distance and stands on the middle node.

![Finding the middle of 1, 2, 3, 4, 5. At the start slow and fast are both on 1. After step 1 slow is on 2 and fast on 3. After step 2 slow is on 3 and fast on 5, whose next is None, so the loop stops and slow is on the middle node 3.](images/ll-middle.svg)

```python
def middle(head):
    slow = fast = head
    while fast and fast.next:        # fast needs two nodes ahead to advance
        slow = slow.next             # 1 step
        fast = fast.next.next        # 2 steps
    return slow

print(middle(build([1, 2, 3, 4, 5])).value)
print(middle(build([1, 2, 3, 4, 5, 6])).value)
print(middle(build([9])).value)
```

Output:

```
3
4
9
```

Time O(n), extra space O(1). With an even number of nodes, this returns the second of the two middle nodes. Counting the length and then walking halfway is also O(n), but needs two passes.

The loop condition checks both `fast` and `fast.next`. On an odd-length list, `fast` stops on the last node, so `fast.next` is `None`. On an even-length list, `fast` steps past the end, so `fast` itself is `None`. Checking only `fast.next` raises `AttributeError` when `fast` is `None`.

---

## 10. Detecting a Cycle

A **cycle** exists when some node's `next` refers back to an earlier node, so traversal never reaches `None`. A cycle in a linked list is usually a bug, for example a reference updated in the wrong order, and any `while cur:` loop over such a list never terminates. The question is how to detect it using O(1) memory.

![A list 1, 2, 3, 4, 5, 6 where node 6 refers back to node 3, forming a cycle. A table follows slow and fast: at step 0 both are on 1, then slow 2 and fast 3, slow 3 and fast 5, slow 4 and fast 3, and at step 4 both are on node 5, where they meet.](images/ll-cycle.svg)

**Floyd's cycle detection** applies the fast and slow pointers again. If there is no cycle, `fast` reaches `None`. If there is a cycle, both pointers eventually enter it, and because `fast` gains one node on `slow` per step, it closes the gap and lands on the same node as `slow`.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:             # the same node object: they met
            return True
    return False                     # fast reached the end: no cycle

loop = build([1, 2, 3, 4, 5, 6])
last = loop
while last.next:
    last = last.next
last.next = loop.next.next           # node 6 now refers back to node 3

print(has_cycle(loop))
print(has_cycle(build([1, 2, 3])))
```

Output:

```
True
False
```

Time O(n): once both pointers are inside the cycle, the gap between them shrinks by one node per step, so they meet within one lap. Extra space O(1). Compare with `is`, not `==`: the question is whether both references point to the same node object, not whether two nodes hold equal values.

A simpler approach records every node already visited in a set. It is also O(n) time, but uses O(n) space:

```python
def has_cycle_set(head):
    seen = set()
    cur = head
    while cur:
        if cur in seen:              # Node objects are hashable by identity
            return True
        seen.add(cur)
        cur = cur.next
    return False

print(has_cycle_set(loop), has_cycle_set(build([1, 2, 3])))
```

Output:

```
True False
```

### Finding Where the Cycle Starts

A common follow-up asks for the node where the cycle begins. After `slow` and `fast` meet, move one pointer back to the head and leave the other at the meeting point. Advance both one node at a time; they meet again exactly at the start of the cycle.

![Finding the cycle start. The distance from the head to the cycle start, node 3, is a equals 2. Slow and fast met at node 5, which is b equals 2 steps into the cycle, and 2 more steps around the cycle lead back to node 3. Phase 2: p1 starts at the head and p2 at node 5, both move one step: 2 and 6, then 3 and 3. They meet at node 3, the cycle start.](images/ll-cycle-start.svg)

```python
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None                  # the loop ended without break: no cycle
    slow = head                      # phase 2: one pointer back to the head
    while slow is not fast:
        slow = slow.next             # both move 1 step now
        fast = fast.next
    return slow

print(cycle_start(loop).value)
print(cycle_start(build([1, 2])))
```

Output:

```
3
None
```

The proof is short. Let `a` be the number of steps from the head to the cycle start, `b` the steps from the cycle start to the meeting point, and `c` the length of the cycle. At the meeting point, `slow` has taken `a + b` steps and `fast` twice as many. The extra `a + b` steps taken by `fast` were spent going around the cycle, so `a + b` is a whole multiple of `c`. A pointer at the meeting point, `b` steps into the cycle, that walks `a` more steps is `a + b` steps into the cycle, which is the cycle start. A pointer that walks `a` steps from the head arrives there at the same time. In this example `a = 2`, `b = 2` and `c = 4`: two steps from node 1 and two steps from node 5 both land on node 3.

The `while ... else` construct is Python-specific: the `else` block runs only when the loop ends normally, without `break`. Here that means `fast` reached the end, so there is no cycle.

---

## 11. Merging Two Sorted Lists

Merging takes two sorted linked lists and produces one sorted list containing all their nodes. At each step, compare the two front nodes, attach the smaller one to the result, and advance in that list. When one list is exhausted, attach the remainder of the other in a single assignment.

![Merging a = 1, 4, 6 with b = 2, 3, 7, 9. A table shows each comparison of the two front values: take 1 from a, then 2 and 3 from b, then 4 and 6 from a; a is then empty, so 7 and 9 from b are attached in one step. The result after the dummy node is 1, 2, 3, 4, 6, 7, 9, with each node labelled by the list it came from.](images/ll-merge.svg)

```python
def merge(a, b):
    dummy = Node(None)               # the result starts after this extra node
    tail = dummy
    while a and b:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a else b        # one list is empty: attach the other
    return dummy.next

print(show(merge(build([1, 4, 6]), build([2, 3, 7, 9]))))
print(show(merge(None, build([5]))))
print(show(merge(None, None)))
```

Output:

```
1 -> 2 -> 3 -> 4 -> 6 -> 7 -> 9 -> None
5 -> None
None
```

Time O(a + b), where a and b are the two lengths: each node is attached once. Extra space O(1): no new nodes are created, only references change. The dummy node removes the special case for the first node of the result.

Using `<=` rather than `<` keeps equal values in their original order, with the node from `a` first. This property is called **stability**. The same function is the merge step of merge sort on linked lists (Topic 8).

---

## 12. Removing the N-th Node from the End

The task is to remove the n-th node counted from the end, for example the 2nd from the end of `1 -> 2 -> 3 -> 4 -> 5`. The direct approach counts the length, then traverses again to the node before the target: two passes. The one-pass approach uses two pointers separated by a gap of n nodes. Advance `fast` n nodes, then advance both together until `fast` is on the last node. `slow` is then on the node immediately before the one to remove.

![Removing the 2nd node from the end of 1, 2, 3, 4, 5 with a dummy node in front. First fast moves 2 nodes ahead while slow stays on the dummy. Then both move together until fast is on 5, the last node; slow is now on 3. Finally slow.next = slow.next.next makes 3 skip over 4.](images/ll-nth-end.svg)

```python
def remove_nth_from_end(head, n):
    dummy = Node(None, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next             # open a gap of n nodes
    while fast.next:                 # advance both until fast is on the last node
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next       # slow is right before the target
    return dummy.next

print(show(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))
print(show(remove_nth_from_end(build([1, 2, 3]), 3)))
print(show(remove_nth_from_end(build([9]), 1)))
```

Output:

```
1 -> 2 -> 3 -> 5 -> None
2 -> 3 -> None
None
```

Time O(n), one pass. Extra space O(1). The dummy node handles removal of the head (the second and third calls), because `slow` can stop on the dummy, before the head. The same gap technique returns the k-th node from the end.

---

## 13. Doubly Linked Lists

A **doubly linked list** is a linked list in which each node holds two references: `next` to the following node and `prev` to the preceding one. A media player's play queue, with previous and next controls, is a typical use: from any item you can move in either direction.

![A doubly linked list with sentinel nodes head and tail at the ends and Intro, Sunrise and Outro in between. Top arrows are next references pointing right; bottom arrows are prev references pointing left. Removing Sunrise changes two references, node.prev.next = node.next and node.next.prev = node.prev, so Intro and Outro now refer to each other.](images/ll-doubly.svg)

The extra reference costs memory per node and provides two capabilities. You can traverse backwards. And given a reference to a node, you can remove **that node itself** in O(1), because it knows both neighbours. In a singly linked list you need the preceding node, which means a traversal from the head.

Doubly linked lists commonly use a dummy node at each end, called **sentinels**. With sentinels every real node has a `prev` and a `next`, so insertion and removal never need a conditional.

```python
class DNode:
    def __init__(self, value=None):
        self.value = value
        self.prev = None
        self.next = None

class Playlist:
    def __init__(self):
        self.head = DNode()          # sentinel before the first song
        self.tail = DNode()          # sentinel after the last song
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_last(self, value):       # O(1)
        node = DNode(value)
        before = self.tail.prev
        before.next = node
        node.prev = before
        node.next = self.tail
        self.tail.prev = node
        return node

    def remove(self, node):          # O(1): the node knows both neighbours
        node.prev.next = node.next
        node.next.prev = node.prev

    def forward(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.value)
            cur = cur.next
        return out

    def backward(self):
        out, cur = [], self.tail.prev
        while cur is not self.head:
            out.append(cur.value)
            cur = cur.prev
        return out

player = Playlist()
nodes = {}
for song in ["Intro", "Sunrise", "Monsoon", "Outro"]:
    nodes[song] = player.add_last(song)

print(player.forward())
print(player.backward())
player.remove(nodes["Sunrise"])
print(player.forward())
```

Output:

```
['Intro', 'Sunrise', 'Monsoon', 'Outro']
['Outro', 'Monsoon', 'Sunrise', 'Intro']
['Intro', 'Monsoon', 'Outro']
```

Each insertion updates four references and each removal updates two. Draw them before writing the code, and test both directions afterwards, as `forward()` and `backward()` do here. `collections.deque` is implemented as a doubly linked list of fixed-size blocks, which is why it supports O(1) appends and pops at both ends.

---

## 14. An LRU Cache

A **cache** is a bounded store of recently used results, kept so that they need not be fetched or computed again. When the cache is full, an eviction policy decides which entry to discard. **Least Recently Used (LRU)** evicts the entry that has gone longest without being read or written. Web servers, databases, CDNs and `functools.lru_cache` all use this policy.

![An LRU cache of size 3 as a doubly linked list, most recently used on the left and least recently used on the right. After putting home, cart and profile the order is profile, cart, home. get home moves home to the front: home, profile, cart. put search on the full cache adds search at the front and evicts cart, the least recently used. A dict called map finds any key's node in O(1).](images/ll-lru.svg)

The goal is an LRU cache whose `get` and `put` both run in O(1). Neither a dict nor a linked list achieves this alone:

- A **dict** finds any key in O(1), but it does not record how recently each key was used.
- A **doubly linked list** keeps keys in order of use and can move or remove a known node in O(1), but finding a key in it is O(n).

Combined, they give O(1) for every operation. The dict maps each key to its node. The list keeps the most recently used node at the front and the least recently used at the back. Each `get` moves the node to the front. Each `put` adds a node at the front and, if the cache exceeds its capacity, removes the node at the back.

```python
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}                # key -> node
        self.head = DNode()          # most recently used side
        self.tail = DNode()          # least recently used side
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.map:
            return None
        node = self.map[key]
        self._unlink(node)
        self._add_front(node)        # now the most recent: move it to the front
        return node.value[1]

    def put(self, key, value):
        if key in self.map:
            self._unlink(self.map[key])
        node = DNode((key, value))
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.capacity:
            lru = self.tail.prev     # the least recently used node
            self._unlink(lru)
            del self.map[lru.value[0]]

    def order(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.value[0])
            cur = cur.next
        return out

cache = LRUCache(3)
cache.put("home", "<h1>Home</h1>")
cache.put("cart", "<h1>Cart</h1>")
cache.put("profile", "<h1>Profile</h1>")
print(cache.order())
print(cache.get("home"))
print(cache.order())
cache.put("search", "<h1>Search</h1>")    # full: "cart" is evicted
print(cache.order())
print(cache.get("cart"))
```

Output:

```
['profile', 'cart', 'home']
<h1>Home</h1>
['home', 'profile', 'cart']
['search', 'home', 'profile']
None
```

`get` and `put` both run in O(1) time, and the cache uses O(capacity) space. Each node stores its key as well as its value, so that when the back node is evicted, its key identifies the dict entry to delete.

### The Short Way: `OrderedDict`

`collections.OrderedDict` is a dict that tracks order and can move a key to the end in O(1). Internally it combines a dict with a doubly linked list, the same design as above. In production code, write the cache this way:

```python
from collections import OrderedDict

class LRU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()    # least recently used first, most recent last

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)   # mark as most recently used
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)    # evict the least recently used

lru = LRU(2)
lru.put("a", 1)
lru.put("b", 2)
lru.get("a")
lru.put("c", 3)
print(list(lru.data))
```

Output:

```
['a', 'c']
```

The decorator `functools.lru_cache` applies the same policy to cache the return values of a function (Topic 13 uses it).

---

## 15. Big O of Linked List Operations

The table compares a Python list with a singly linked list that maintains both `head` and `tail` references. "Given node" means you already hold a reference to the node, so no search is needed.

![Python list against linked list. Reading item i is O(1) for a list and O(n) for a linked list. Inserting at the front is O(n) for a list and O(1) for a linked list. Inserting after a known node is O(n) against O(1). Adding at the end is O(1) for both when the linked list keeps a tail. Searching is O(n) for both. A linked list uses more memory per item.](images/ll-compare.svg)

| Operation | Python list | Linked list |
|---|---|---|
| Read item `i` | O(1) | O(i), O(n) worst case |
| Search for a value | O(n) | O(n) |
| Insert or delete at the front | O(n) | O(1) |
| Insert at the end | O(1) amortized | O(1) with a tail reference |
| Delete at the end | O(1) | O(n) singly, O(1) doubly |
| Insert after a given node | O(n) | O(1) |
| Delete a given node | O(n) | O(1) doubly; singly needs the preceding node |
| Length | O(1) | O(n), or O(1) with a counter |
| Extra memory per item | one reference | one node object with one or two references |
| Reverse in place | O(n) | O(n), O(1) space |

And the patterns from this topic:

| Problem | Pattern | Time | Space |
|---|---|---|---|
| Reverse a list | three pointers `prev`, `cur`, `next_node` | O(n) | O(1) |
| Find the middle | fast and slow pointers | O(n) | O(1) |
| Detect a cycle | Floyd: slow 1 step, fast 2 steps | O(n) | O(1) |
| Find the start of the cycle | Floyd, then both from head and meeting point | O(n) | O(1) |
| Merge two sorted lists | dummy node and a tail pointer | O(a + b) | O(1) |
| Remove n-th from the end | two pointers with a gap of n | O(n) | O(1) |
| LRU cache | dict plus doubly linked list | O(1) per operation | O(capacity) |

---

## 16. Linked Lists in Real Software

| Where | What is linked | Why a linked structure |
|---|---|---|
| Media players | the play queue, with previous and next | reorder and remove items without shifting the rest |
| Web browsers | back and forward history | step in both directions from the current page |
| Web servers and databases | an LRU list of cached pages or rows | evict the least recently used entry in O(1) |
| Text editors | pieces of a large document | insert in the middle without copying the whole text |
| Operating systems | queues of waiting processes and lists of free memory blocks | add and remove at known positions in O(1) |
| Python itself | `collections.deque` and `OrderedDict` | O(1) operations at both ends, O(1) move to the end |
| Blockchains | each block stores the hash of the previous block | a chain in which changing one block invalidates every later one |

Choose the structure by the operations the program performs most often. Frequent inserts and deletes at known positions favour a linked list. Frequent reads by position and plain iteration favour a Python list.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `while cur:` with no `cur = cur.next` | the program hangs | `cur` never advances, so the loop never ends | end the loop body with `cur = cur.next` |
| `while fast.next:` | `AttributeError: 'NoneType' object has no attribute 'next'` | on an even-length list `fast` itself becomes `None` | `while fast and fast.next:` |
| `cur.next = prev` before saving `cur.next` | the rest of the list is lost | the only reference to the rest was overwritten | save it first: `next_node = cur.next` |
| `reverse(head)` then `print(show(head))` | prints only `1 -> None` | the old head is now the last node | use the returned value: `head = reverse(head)` |
| `insert_head(songs, "Intro")` without `songs =` | the new node is lost | the new head was returned and discarded | `songs = insert_head(songs, "Intro")` |
| `node.next = new` then `new.next = node.next` | traversal never ends | the steps are in the wrong order, so `new` refers to itself | `new.next = node.next` first, then `node.next = new` |
| `if slow == fast:` on nodes with a custom `__eq__` | wrong answer | `==` compares values, and two different nodes can be equal | `if slow is fast:` |
| `reverse_rec` on 5,000 nodes | `RecursionError: maximum recursion depth exceeded` | one stack frame per node, and the default limit is 1,000 | use the iterative version |

---

## Summary

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

# Traverse: O(n)
cur = head
while cur:
    ...                                   # use cur.value
    cur = cur.next

head = Node(value, head)                  # insert at head: O(1)
node.next = Node(value, node.next)        # insert after node: O(1), link the new node first
cur.next = cur.next.next                  # delete the node after cur: O(1)
# When the head may change: dummy = Node(None, head), work, return dummy.next

def reverse(head):                        # O(n) time, O(1) space
    prev, cur = None, head
    while cur:
        next_node = cur.next
        cur.next = prev
        prev, cur = cur, next_node
    return prev

slow = fast = head                        # middle and cycle: fast 2 steps, slow 1 step
while fast and fast.next:
    slow, fast = slow.next, fast.next.next

# Cycle start: after they meet, slow = head, then both 1 step until they meet again.
# Merge two sorted lists: dummy + tail, attach the smaller front, O(a + b).
# n-th from the end: fast goes n ahead, then both move until fast.next is None.
# Doubly linked + sentinels: remove a known node in O(1).
# LRU cache = dict (key -> node) + doubly linked list (order of use), or OrderedDict.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this print?

```python
head = Node(1, Node(2, Node(3)))
head = Node(0, head)
print(head.next.next.value)
```

**2.** A program reads items by position many times and rarely inserts. Should it use a linked list or a Python list? Why?

**3.** In the iterative reversal, why must `next_node = cur.next` come before `cur.next = prev`?

**4.** In Floyd's cycle detection, why must the loop condition be `while fast and fast.next` and not `while fast.next`?

**5.** An LRU cache uses a dict and a doubly linked list. What does each part provide, and why do the nodes store the key as well as the value?

<details>
<summary>Answers</summary>

1. `2`. The list is now `0 -> 1 -> 2 -> 3`. Two steps from the head reach the node holding 2.
2. A Python list. Reading by index is O(1) for a list and O(n) for a linked list. A linked list is the better choice only when the program inserts and deletes frequently at positions it already holds.
3. `cur.next = prev` overwrites the only reference to the rest of the list. Saving it in `next_node` first lets the loop continue afterwards.
4. On an even-length list without a cycle, `fast` moves from the second-to-last node directly to `None`. `fast.next` then raises `AttributeError`. Checking `fast` first ends the loop safely.
5. The dict finds a key's node in O(1). The doubly linked list records the order of use and lets the cache move or remove a node in O(1). When the least recently used node is evicted from the back, its stored key identifies the dict entry to delete.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
