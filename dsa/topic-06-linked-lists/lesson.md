# Topic 6: Linked Lists

A Python list keeps its items side by side in one block of memory. A **linked list** does the opposite: every item lives in its own small object, called a node, and each node holds an arrow to the next one. Think of a treasure hunt where each clue tells you where the next clue is hidden, or a music playlist where each song knows which song plays after it. This topic teaches you to build a linked list from scratch, to walk it, insert and delete nodes, and to solve the classic interview problems: reversing a list, finding the middle, detecting a loop, merging two sorted lists and removing the n-th node from the end. You will finish with doubly linked lists and the LRU cache, a favourite interview design question that browsers and databases use every day.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Write a `Node` class and build, print and measure a linked list
- Explain when a linked list beats a Python list, and what it costs
- Insert a node at the head, at the tail and in the middle, in the right order
- Delete a node, and use a dummy head node to remove special cases
- Reverse a linked list with a loop and with recursion
- Use fast and slow pointers to find the middle and to detect a cycle
- Merge two sorted linked lists and remove the n-th node from the end
- Build a doubly linked list and explain how an LRU cache uses one
- State the time and space complexity of every linked list operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Node** | A small object that holds one value and a link to the next node | `Node("Sunrise")` |
| **Linked list** | A chain of nodes, where each node points to the next one | `1 -> 2 -> 3 -> None` |
| **Head** | The first node of the list. Holding the head gives you the whole list | `head = Node(1)` |
| **Tail** | The last node of the list. Its `next` is `None` | the last song in a playlist |
| **`next`** | The attribute that holds a reference to the following node | `node.next` |
| **Reference** | A name or attribute that points to an object, without copying it | `cur = head` |
| **Traversal** | Visiting every node from the head to the end, one by one | printing a playlist |
| **Singly linked list** | Each node points only forward, to the next node | a treasure hunt |
| **Doubly linked list** | Each node points both forward (`next`) and backward (`prev`) | browser back and forward |
| **Dummy node** | An extra node placed before the real head so that the head is never a special case | `dummy = Node(None, head)` |
| **Fast and slow pointers** | Two references that move through the list at different speeds | finding the middle |
| **Cycle** | A loop: following `next` from some node brings you back to it, so the list never ends | the last node points to the third |
| **Stability** | When two items have equal values, they keep their original order | merging `a` before `b` on ties |
| **Floyd's algorithm** | Cycle detection with a slow pointer (1 step) and a fast pointer (2 steps), also called tortoise and hare | `has_cycle(head)` |
| **Sentinel** | Another name for a dummy node, often used at both ends of a doubly linked list | dummy head and tail |
| **Cache** | A small, fast store of recent results kept close at hand so they need not be fetched or computed again | a browser keeping recent pages |
| **LRU cache** | A fixed-size store that throws out the Least Recently Used item when it is full | a browser's page cache |
| **`OrderedDict`** | A dictionary from `collections` that can move a key to the end in O(1) | `od.move_to_end(key)` |

Terms used from earlier: class, `__init__`, `self` and `__repr__` (Day 13); aliasing, when two names refer to the same list (Day 5); `is` for identity (Day 9); Big O, O(1) and O(n) (Topic 1); `list.insert(0, x)` costs O(n) (Topic 1); two pointers (Topic 4); `deque` (Topic 5).

## Recall

1. What is the time complexity of `my_list.insert(0, x)` on a list of n items, and why?
2. After `a = [1, 2]` and `b = a` and `b.append(3)`, what is `a`?
3. What is the difference between `x == y` and `x is y`?

<details>
<summary>Answers</summary>

1. O(n). Every item already in the list must shift one slot to the right to make room at the front (Topic 1).
2. `[1, 2, 3]`. `a` and `b` are two names for the same list object; nothing was copied (Day 5).
3. `==` asks "do they have equal values?" and `is` asks "are they the very same object in memory?" (Day 9).

</details>

---

## 1. A Chain of Clues

Imagine a treasure hunt in a park. You are given the first clue. It says "the next clue is by the bench". At the bench you find the second clue, which says "the next clue is in the oak tree". You keep following clues until one says "you found the treasure". The clues are not lined up in a row. They are scattered all over the park. The only thing that gives them an order is that each clue knows where the next one is.

![A treasure hunt in a park. The first clue is at the gate and says the next is at the bench. The bench clue points to the oak tree, which points to the fountain where the treasure is. The clues are scattered, not in a row. Below, the same hunt drawn as a linked list: gate, bench, oak tree, fountain, then None, with head on the first node.](images/ll-treasure-hunt.svg)

A linked list works exactly like this. Each **node** is one clue: it holds a value (the message) and a reference to the next node (where to go next). You only need to remember the first node, the **head**, to reach everything else. The last node points to nothing, which Python writes as `None`.

A music playlist is the same idea. Each song knows which song plays after it. To play the whole playlist you start at the first song and follow the "next" links until there are none left. To add a song after "Monsoon", you do not move any other song; you just change who points to whom.

This is the big difference from a Python list. A Python list stores its items in numbered slots, side by side, so it can jump straight to slot 3. A linked list has no numbered slots. It has a head and a chain of arrows.

---

## 2. The Node Class

A node is a tiny class with two attributes: `value`, the data it stores, and `next`, a reference to the following node or `None`. Interviewers expect you to write this class from memory in under a minute.

![One node drawn large: a value cell holding the string Bench and a next cell whose arrow points to the next node. Below, three nodes Bench, Oak tree and Treasure linked in a chain, with head on the first node and the last next pointing to None.](images/ll-node-chain.svg)

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next             # the next node, or None at the end

    def __repr__(self):
        return f"Node({self.value!r})"

clue3 = Node("Treasure")
clue2 = Node("Oak tree", clue3)
clue1 = Node("Bench", clue2)
head = clue1

print(head)
print(head.next)
print(head.next.next.value)
print(head.next.next.next)
```

Output:

```
Node('Bench')
Node('Oak tree')
Treasure
None
```

Read `head.next.next.value` from left to right: start at the head, follow one arrow, follow another arrow, then read the value. Each `.next` is one hop along the chain.

Two details to notice:

- `next` is also the name of a built-in Python function. Using it as an attribute name is fine and is what every interview platform does. As a parameter name it hides the built-in only inside `__init__`, where we never need it.
- The nodes were created from the back. `clue3` had to exist before `clue2` could point to it.

---

## 3. Walking Through a List

To do anything with a linked list, you walk it. Start a reference called `cur` (short for current) at the head. Do something with `cur.value`, then move with `cur = cur.next`. Stop when `cur` becomes `None`. This walk is called a **traversal** and it costs O(n) time for n nodes.

![Traversal frame by frame. The current pointer cur starts on Intro and the count is 1, then moves to Sunrise with count 2, Monsoon with count 3 and Outro with count 4. In the last frame cur is None, so the loop stops and the length is 4.](images/ll-traverse.svg)

First, a helper that builds a linked list from a normal Python list, so we do not have to link nodes by hand. It builds from the back, like Section 2, putting each new node in front of the ones already built:

```python
def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)         # new node in front of the rest
    return head

def show(head):
    parts = []
    cur = head
    while cur is not None:
        parts.append(str(cur.value))
        cur = cur.next               # one hop forward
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

`build` is O(n) time. `show` and `length` are O(n) time. `length` uses O(1) extra space: one counter and one reference, whatever the length.

Notice that `length` must walk the whole chain. A Python list stores its length, so `len()` is O(1). A bare linked list does not, unless you keep a counter yourself.

The most common traversal bug is forgetting `cur = cur.next`. Then `cur` never changes and the loop runs forever. Make it a habit: as soon as you type `while cur:`, write `cur = cur.next` as the last line of the loop body, then fill in the work above it.

---

## 4. Why Linked Lists Exist

Inserting at the front of a Python list is slow. To put a new song in slot 0, every song already in the list must move one slot to the right. With a million songs that is a million moves, every time. A linked list does the same job by creating one node and pointing it at the old head: one step, whatever the length.

![Inserting Intro at the front. In a Python list, Sunrise, Monsoon and Outro each shift one slot right before Intro fits in slot 0: O(n) moves. In a linked list, a new Intro node simply points at the old head Sunrise and becomes the new head: one new arrow, O(1).](images/ll-insert-shift.svg)

```python
import time

for n in (10_000, 20_000):
    start = time.perf_counter()
    arr = []
    for i in range(n):
        arr.insert(0, i)             # shifts every item each time: O(n)
    t_list = time.perf_counter() - start

    start = time.perf_counter()
    front = None
    for i in range(n):
        front = Node(i, front)       # one new node, one arrow: O(1)
    t_linked = time.perf_counter() - start
    print(f"n={n:>6}  list.insert(0, x): {t_list * 1000:6.1f} ms   linked list: {t_linked * 1000:5.1f} ms")
```

Output (your times will differ; look at how each column grows when n doubles):

```
n= 10000  list.insert(0, x):   11.8 ms   linked list:   2.1 ms
n= 20000  list.insert(0, x):   44.9 ms   linked list:   4.3 ms
```

Doubling n made the list version about four times slower, which is O(n^2) in total, and the linked version about twice as slow, which is O(n) in total, or O(1) per insert.

The same is true in the middle. If you already hold a reference to a node, you can insert after it or remove the node after it in O(1), by changing one or two arrows. A Python list would shift every item after that position.

Real-world examples: a music app that lets you drag songs around a long queue, a text editor that inserts characters in the middle of a huge document, and an operating system that keeps a list of waiting tasks.

### The Cost: No Jumping to an Index

A linked list gives up one thing in exchange: you cannot jump to position `i`. A Python list computes the address of slot `i` in one step. A linked list has no slots, so to reach the fourth node you must start at the head and follow three arrows. Reading item `i` costs O(i), which is O(n) in the worst case.

![Reading item 3. A Python list jumps straight to slot 3, Outro, in one step. A linked list must start at the head and follow three arrows, Intro to Sunrise to Monsoon to Outro, so reading item i costs O(i), O(n) in the worst case.](images/ll-no-index.svg)

```python
def get(head, index):
    cur = head
    for _ in range(index):
        if cur is None:
            break
        cur = cur.next               # walk, one hop per position
    if cur is None:
        raise IndexError("linked list index out of range")
    return cur.value

print(get(playlist, 0))
print(get(playlist, 3))
try:
    get(playlist, 9)
except IndexError as e:
    print("IndexError:", e)
```

Output:

```
Intro
Outro
IndexError: linked list index out of range
```

Each node also costs more memory than a list slot, because it stores a reference to the next node as well as the value. So a linked list is the right choice when you insert and delete a lot at known places, and the wrong choice when you read by position a lot. In everyday Python code you will rarely write one: `list` and `collections.deque` cover most needs. In interviews, linked lists are popular because they test whether you can move references carefully without losing part of the chain.

---

## 5. Inserting a Node

There are three places to insert: at the head, at the tail, and after a node you already hold. Each one is a few lines, and each one has a cost you should be able to state.

![Two inserts. At the head, a new node 0 points at the old first node 1 and becomes the head, in O(1). At the tail, cur walks from 1 to 2 to 3, the last node, and then 3 points to the new node 4, in O(n). Keeping a tail reference makes the tail insert O(1) too.](images/ll-insert-ends.svg)

```python
def insert_head(head, value):
    return Node(value, head)         # O(1): the new node points at the old head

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

Both functions return the head, because the head can change. Inserting at the head always makes a new head. If you write `insert_head(songs, "Intro")` without `songs = ...`, the new node is created and then lost, and `songs` still points at "Sunrise".

Inserting at the tail walks the whole list, so it is O(n). Real linked lists, such as the one inside `collections.deque`, keep a second reference called `tail` so they can add at the end in O(1) too.

### Inserting in the Middle

To insert a new node after node `cur`, two arrows must change, and the order matters. First point the new node at the rest of the list, then point `cur` at the new node. If you do it the other way round, the only reference to the rest of the list is overwritten and that part of the chain is lost.

![Inserting X after A, in three frames. Before: cur is on A and the new node X floats unlinked. Step 1, new.next = cur.next: X points at B, and A still points at B too, so nothing is lost. Step 2, cur.next = new: A points at X, giving A, X, B, C, None.](images/ll-insert-middle.svg)

```python
monsoon = songs.next.next
insert_after(monsoon, "City Lights")
print(show(songs))
```

Output:

```
Intro -> Sunrise -> Monsoon -> City Lights -> Outro -> None
```

`insert_after` does both steps in one line: `Node(value, node.next)` builds the new node already pointing at the rest, then `node.next = ...` links it in. Here is what goes wrong with the steps in the wrong order:

```python
broken = build(["A", "B", "C"])
new = Node("X")
broken.next = new                    # wrong: the arrow to B is gone
new.next = broken.next               # this is new itself, not B
print(new.next is new)
```

Output:

```
True
```

The node now points to itself and "B" and "C" are lost. Printing this list would loop forever. In an interview, say the order out loud: "new node first, then the old node".

---

## 6. Deleting a Node

To delete a node you do not destroy it. You make the node **before** it skip over it: `cur.next = cur.next.next`. Once nothing points to the removed node, Python frees its memory automatically. Because you need the node before the target, the loop looks one step ahead with `cur.next`.

![Deleting Monsoon. First stand cur on Sunrise, the node before the target. Then cur.next = cur.next.next makes Sunrise's arrow jump over Monsoon straight to Outro. Nothing points to Monsoon any more, so Python frees it.](images/ll-delete.svg)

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

Finding the target is O(n). The deletion itself, once you stand on the node before it, is O(1). Space is O(1).

Real-world example: removing a song from a long queue. Nothing else moves; the song before it simply starts pointing at the song after it.

---

## 7. The Dummy Head Trick

Look again at `delete_value`. It needs a special case when the target is the head, because the head has no node before it. Special cases cause bugs. The fix is a **dummy node**: a fake node placed in front of the real head. Now every real node, including the first, has a node before it, so one rule handles them all. At the end, the real list starts at `dummy.next`.

![A dummy node sits in front of the list 7, 7, 3, 7, 5. Because even the first 7 has a node before it, one rule deletes every 7 with no special case for the head. Afterwards the dummy points to 3, then 5, and the function returns dummy.next.](images/ll-dummy.svg)

```python
def delete_all(head, target):
    dummy = Node(None, head)         # a fake node in front of the head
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

Time O(n), space O(1): one extra node, whatever the length.

Use a dummy node whenever the head might change: deleting, merging two lists, partitioning a list, or building a new list node by node. It is one line of setup and it removes a whole family of `if head is None` bugs. Interviewers notice it.

Notice also the `else`: after skipping a node, `cur` stays where it is, because the new `cur.next` could also be a 7. Moving forward every time would miss two 7s in a row.

---

## 8. Reversing a Linked List

Reversing a linked list is the most asked linked list question. The idea: walk the list once and turn every arrow around. You need three references. `prev` is the part already reversed, `cur` is the node you are working on, and `nxt` saves the rest of the list before you break the arrow that leads to it.

![Reversing 1, 2, 3, 4 frame by frame. At the start prev is None and cur is on 1. After step 1, node 1 points left to None, prev is on 1 and cur on 2. After step 2, 2 points to 1. After step 3, 3 points to 2. After step 4, 4 points to 3, prev is on 4, the new head, and cur is None.](images/ll-reverse.svg)

```python
def reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next               # 1. save the rest of the list
        cur.next = prev              # 2. turn this node's arrow around
        prev = cur                   # 3. the reversed part grows by one
        cur = nxt                    # 4. move on to the rest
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

Time O(n), one pass. Space O(1), three references. The new head is `prev`, not `cur`: when the loop ends, `cur` is `None`.

To see the frames from the picture as text, print both halves after every step:

```python
def reverse_traced(head):
    prev, cur = None, head
    step = 0
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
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

Real-world example: an "undo history" stored oldest first that you want to replay newest first, without building a second copy.

### Reversing with Recursion

Reversing can also be written with recursion. Trust the function to reverse everything after the head. Then fix one arrow: the node after the head must now point back to the head, and the head must point to `None`.

![Recursive reversal unwinding. reverse_rec(4) is the base case and returns node 4, the new head. Back in reverse_rec(3), node 4 is made to point at 3. Back in reverse_rec(2), 3 points at 2. Back in reverse_rec(1), 2 points at 1 and 1 points at None, so the list reads 4, 3, 2, 1.](images/ll-reverse-rec.svg)

```python
def reverse_rec(head):
    if head is None or head.next is None:
        return head                  # empty or one node: already reversed
    new_head = reverse_rec(head.next)    # reverse the rest
    head.next.next = head            # the node after me now points back to me
    head.next = None                 # I am now the last node
    return new_head

print(show(reverse_rec(build([1, 2, 3, 4]))))
```

Output:

```
4 -> 3 -> 2 -> 1 -> None
```

Time O(n). Space O(n), because there is one call frame on the stack for every node. With Python's limit of about 1,000 frames, a list of 5,000 nodes raises `RecursionError`, so the loop version is the better answer. Mention both in an interview and say why you prefer the loop. Topic 7 explains recursion and the call stack in depth.

---

## 9. Fast and Slow Pointers: Finding the Middle

Two runners start together on a track. One runs twice as fast as the other. When the fast runner reaches the finish line, the slow runner is exactly halfway. The same trick finds the middle of a linked list in one pass, without knowing its length: `slow` moves one node per step and `fast` moves two.

![Finding the middle of 1, 2, 3, 4, 5. At the start slow and fast are both on 1. After step 1 slow is on 2 and fast on 3. After step 2 slow is on 3 and fast on 5, whose next is None, so the loop stops and slow is on the middle node 3.](images/ll-middle.svg)

```python
def middle(head):
    slow = fast = head
    while fast and fast.next:        # fast needs two nodes ahead to jump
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

Time O(n), space O(1). With an even number of nodes this returns the second of the two middle nodes. The obvious alternative, counting the length and then walking half way, is also O(n) but takes two passes; interviewers usually want the one-pass version.

The loop condition matters. `fast and fast.next` checks both: `fast.next` is `None` at the end of an odd-length list (fast stops on the last node), and `fast` itself is `None` at the end of an even-length list (fast jumps past the last node). Checking only `fast.next` crashes with `AttributeError` when `fast` is `None`.

---

## 10. Detecting a Cycle

A broken linked list can contain a **cycle**: some node's `next` points back to an earlier node, so the chain never reaches `None`. Walking it with `while cur:` would loop forever. How can you tell, using O(1) memory?

![A list 1, 2, 3, 4, 5, 6 where node 6 points back to node 3, making a loop. A table follows slow and fast: at step 0 both are on 1, then slow 2 and fast 3, slow 3 and fast 5, slow 4 and fast 3, and at step 4 both are on node 5, where they meet.](images/ll-cycle.svg)

Use the two runners again, this time on a circular track. If there is a loop, the fast runner enters it, goes round, and catches up with the slow runner from behind. If there is no loop, the fast runner simply reaches the end. This is **Floyd's cycle detection**, also called the tortoise and the hare.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:             # the same node object: they met
            return True
    return False                     # fast reached the end: no loop

loop = build([1, 2, 3, 4, 5, 6])
last = loop
while last.next:
    last = last.next
last.next = loop.next.next           # node 6 now points back to node 3

print(has_cycle(loop))
print(has_cycle(build([1, 2, 3])))
```

Output:

```
True
False
```

Time O(n): once both are inside the loop, the gap between them shrinks by one node every step, so they meet within one lap. Space O(1). Use `is`, not `==`: you are asking whether they stand on the same node, not whether two nodes hold equal values.

The simpler idea uses a set of nodes already seen. It is also O(n) time, but O(n) space. Give it as your first idea, then improve it:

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

Real-world examples: detecting a redirect loop between web pages, or a chain of "forward this email to" rules that leads back to itself.

### Finding Where the Cycle Starts

A common follow-up asks for the node where the loop begins. After slow and fast meet, put one pointer back at the head and leave the other at the meeting point. Move both one step at a time. They meet again exactly at the start of the loop.

![Finding the loop start. The distance from the head to the loop start, node 3, is a equals 2. Slow and fast met at node 5, which is b equals 2 steps into the loop, and 2 more steps round the loop lead back to node 3. Phase 2: p1 starts at the head and p2 at node 5, both move one step: 2 and 6, then 3 and 3. They meet at node 3, the loop start.](images/ll-cycle-start.svg)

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

Why does it work? Let `a` be the number of steps from the head to the loop start, `b` the steps from the loop start to the meeting point, and `c` the length of the loop. When they meet, slow has walked `a + b` steps and fast has walked twice as many. The extra `a + b` steps that fast walked were spent going round the loop, so `a + b` is a whole number of laps. Now stand at the meeting point, which is `b` steps into the loop, and walk `a` more steps. You are then `a + b` steps into the loop, a whole number of laps, which is the loop start again. A pointer that walks `a` steps from the head arrives there at the same moment. In our list `a = 2`, `b = 2` and `c = 4`: they meet at node 5, and two more steps from node 1 and from node 5 both land on node 3.

The `while ... else` is a Python detail: the `else` block runs only when the loop ends normally, without `break`. Here that means fast reached the end, so there is no cycle.

---

## 11. Merging Two Sorted Lists

You have two sorted linked lists and want one sorted list with all the nodes. Think of two queues of passengers, each already sorted by seat number, boarding through one door: at each moment you let in whichever front passenger has the smaller number. Compare the two fronts, attach the smaller node to the result, and move forward in that list. When one list runs out, attach the rest of the other in one step.

![Merging a = 1, 4, 6 with b = 2, 3, 7, 9. A table shows each comparison of the two front values: take 1 from a, then 2 and 3 from b, then 4 and 6 from a; a is then empty, so 7 and 9 from b are attached in one step. The result after the dummy node is 1, 2, 3, 4, 6, 7, 9, with each node labelled by the list it came from.](images/ll-merge.svg)

```python
def merge(a, b):
    dummy = Node(None)               # the result starts after this fake node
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

Time O(a + b), where a and b are the two lengths: each node is attached once. Space O(1): no new nodes are created, only arrows change. The dummy node saves you from a special case for the first node of the result.

Using `<=` instead of `<` keeps equal values in their original order, with the node from `a` first. This property is called **stability** (you met stable sorting on Day 9), and this function is the merge step of merge sort (Topic 8).

---

## 12. Removing the N-th Node from the End

Remove the 2nd node from the end of `1 -> 2 -> 3 -> 4 -> 5`. The easy way counts the length first, then walks again: two passes. The one-pass way uses a gap. Picture a measuring stick n nodes long. Put its front end n nodes ahead, then slide the whole stick along until the front end reaches the last node. The back end is now just before the node to remove.

![Removing the 2nd node from the end of 1, 2, 3, 4, 5 with a dummy node in front. First fast moves 2 nodes ahead while slow stays on the dummy. Then both move together until fast is on 5, the last node; slow is now on 3. Finally slow.next = slow.next.next makes 3 skip over 4.](images/ll-nth-end.svg)

```python
def remove_nth_from_end(head, n):
    dummy = Node(None, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next             # open a gap of n nodes
    while fast.next:                 # slide both until fast is on the last node
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next       # slow is just before the target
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

Time O(n), one pass. Space O(1). The dummy node handles the case where the node to remove is the head (the second and third calls). Without it, `slow` would have no node before the head to stand on.

The same gap idea answers "find the k-th node from the end". When you hear "from the end" with a singly linked list, think of two pointers with a gap.

---

## 13. Doubly Linked Lists

In a **doubly linked list** each node has two arrows: `next` to the following node and `prev` to the one before. Your browser's back and forward buttons work like this: from any page you can step either way. A music player's "previous track" button is the same.

![A doubly linked list with sentinel nodes head and tail at the ends and Intro, Sunrise and Outro in between. Top arrows are next links pointing right; bottom arrows are prev links pointing left. Removing Sunrise changes two arrows, node.prev.next = node.next and node.next.prev = node.prev, so Intro and Outro now point at each other.](images/ll-doubly.svg)

The extra arrow costs memory, but it buys two things. You can walk backwards. And if you hold a reference to a node, you can remove **that node itself** in O(1), because it knows its neighbours on both sides. In a singly linked list you would need the node before it, which means a walk from the head.

Real implementations put a dummy node at both ends, called **sentinels**. Then every real node always has a real `prev` and a real `next`, and adding or removing never needs an `if`.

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

Every insert in a doubly linked list changes four arrows and every removal changes two. Draw them before you code them, and check both directions afterwards, as `forward()` and `backward()` do here. `collections.deque` is built from blocks linked in both directions, which is why it adds and removes at both ends in O(1).

---

## 14. An LRU Cache

A **cache** keeps a small number of recent results close at hand, so they do not have to be fetched or computed again. Think of a desk with room for three books. The rest live on a shelf across the room. When you need a fourth book on a full desk, you take back the book you have not touched for the longest time. That rule is called **Least Recently Used**, or LRU.

![An LRU cache of size 3 as a doubly linked list, newest on the left and oldest on the right. After putting home, cart and profile the order is profile, cart, home. get home moves home to the front: home, profile, cart. put search on the full cache adds search at the front and drops cart, the oldest. A dict called map finds any key's node in O(1).](images/ll-lru.svg)

"Design an LRU cache with `get` and `put` in O(1)" is one of the most common interview design questions. Neither a dict nor a list can do it alone:

- A **dict** finds any key in O(1), but it does not track how recently each key was used.
- A **doubly linked list** keeps keys in order of use, and can move or remove a node in O(1), but finding a key in it is O(n).

Together they do everything in O(1). The dict maps each key to its node. The list keeps the most recently used node at the front and the least recently used at the back. Each `get` moves the node to the front; each `put` adds at the front and, if the cache is too big, removes the node at the back.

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
        self._add_front(node)        # just used: move it to the front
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
cache.put("search", "<h1>Search</h1>")    # full: "cart" is dropped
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

`get` and `put` are both O(1) time. The space is O(capacity). Each node stores its key as well as its value, so that when the last node is removed, its key can be deleted from the dict too.

### The Short Way: `OrderedDict`

Python's `collections.OrderedDict` is a dict that remembers insertion order and can move a key to the end in O(1). Internally it is a dict plus a doubly linked list, exactly the design above. In real code, and in many interviews once you have explained the design, this is the way to write it:

```python
from collections import OrderedDict

class LRU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()    # oldest first, newest last

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)   # mark as just used
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)    # drop the oldest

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

The decorator `functools.lru_cache` (Day 17 shows decorators; Topic 13 uses it for dynamic programming) uses the same idea to remember the results of a function.

---

## 15. Big O of Linked List Operations

The table compares a Python list with a singly linked list that keeps both `head` and `tail` references. "Given the node" means you already hold a reference to the node, so no search is needed.

![Python list against linked list. Reading item i is O(1) for a list and O(n) for a linked list. Inserting at the front is O(n) for a list and O(1) for a linked list. Inserting after a known node is O(n) against O(1). Adding at the end is O(1) for both when the linked list keeps a tail. Searching is O(n) for both. A linked list uses more memory per item.](images/ll-compare.svg)

| Operation | Python list | Linked list |
|---|---|---|
| Read item `i` | O(1) | O(i), O(n) worst case |
| Search for a value | O(n) | O(n) |
| Insert or delete at the front | O(n) | O(1) |
| Insert at the end | O(1) amortized | O(1) with a tail reference |
| Delete at the end | O(1) | O(n) singly, O(1) doubly |
| Insert after a given node | O(n) | O(1) |
| Delete a given node | O(n) | O(1) doubly; singly needs the node before |
| Length | O(1) | O(n), or O(1) with a counter |
| Extra memory per item | one reference | one reference per arrow, plus the node object |
| Reverse in place | O(n) | O(n), O(1) space |

And the interview patterns from this topic:

| Problem | Pattern | Time | Space |
|---|---|---|---|
| Reverse a list | three pointers `prev`, `cur`, `nxt` | O(n) | O(1) |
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
| Music and video players | the play queue, with previous and next | reorder and remove songs without shifting the rest |
| Web browsers | back and forward history | step both ways from the current page |
| Browser and database caches | an LRU list of recently used pages | drop the least recently used page in O(1) |
| Text editors | pieces of a large document | insert in the middle without copying megabytes |
| Operating systems | lists of waiting tasks and free memory blocks | add and remove at known places in O(1) |
| Python itself | `collections.deque` and `OrderedDict` | O(1) work at both ends, O(1) move to the end |
| Blockchains | each block stores a reference (hash) to the previous block | a chain where changing one link breaks every later one |

The lesson for interviews is the same as in Topic 1: choose the structure by the operations you need. Many inserts and deletes at known places point to a linked list. Many reads by position point to an array.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `while cur:` with no `cur = cur.next` | the program hangs | `cur` never moves, so the loop never ends | end the loop body with `cur = cur.next` |
| `while fast.next:` | `AttributeError: 'NoneType' object has no attribute 'next'` | on an even-length list `fast` itself becomes `None` | `while fast and fast.next:` |
| `cur.next = prev` before saving `cur.next` | the rest of the list is lost | the only reference to the rest was overwritten | save it first: `nxt = cur.next` |
| `reverse(head)` then `print(show(head))` | prints only `1 -> None` | the old head is now the last node | use the returned value: `head = reverse(head)` |
| `insert_head(songs, "Intro")` without `songs =` | the new node disappears | the new head was returned and thrown away | `songs = insert_head(songs, "Intro")` |
| `node.next = new` then `new.next = node.next` | the list loops forever | the steps are in the wrong order, so `new` points to itself | `new.next = node.next` first, then `node.next = new` |
| `if slow == fast:` on nodes with a custom `__eq__` | wrong answer | `==` compares values, two different nodes can be equal | `if slow is fast:` |
| `reverse_rec` on 5,000 nodes | `RecursionError: maximum recursion depth exceeded` | one stack frame per node, the limit is about 1,000 | use the loop version |

---

## Summary

```python
class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

# Walk: O(n)
cur = head
while cur:
    ...                                   # use cur.value
    cur = cur.next

head = Node(x, head)                      # insert at head: O(1)
node.next = Node(x, node.next)            # insert after node: O(1), new arrow first
cur.next = cur.next.next                  # delete the node after cur: O(1)
dummy = Node(None, head); ...; return dummy.next   # when the head may change

prev, cur = None, head                    # reverse: O(n) time, O(1) space
while cur:
    nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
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

**2.** You need to read items by position many times and rarely insert. Should you use a linked list or a Python list? Why?

**3.** In the iterative reversal, why must `nxt = cur.next` come before `cur.next = prev`?

**4.** In Floyd's cycle detection, why must the loop condition be `while fast and fast.next` and not `while fast.next`?

**5.** An LRU cache uses a dict and a doubly linked list. What does each part give you, and why do the nodes store the key as well as the value?

<details>
<summary>Answers</summary>

1. `2`. The list is now `0 -> 1 -> 2 -> 3`. From the head, two hops land on the node holding 2.
2. A Python list. Reading by index is O(1) for a list and O(n) for a linked list. A linked list only wins when you insert and delete a lot at places you already hold.
3. `cur.next = prev` overwrites the only reference to the rest of the list. Saving it in `nxt` first means you can still move forward afterwards.
4. On an even-length list without a cycle, `fast` jumps from the second-to-last node straight onto `None`. Then `fast.next` raises `AttributeError`. Checking `fast` first stops the loop safely.
5. The dict finds a key's node in O(1). The doubly linked list keeps the order of use and lets you move or remove a node in O(1). When the least recently used node is removed from the back, its stored key tells you which dict entry to delete.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
