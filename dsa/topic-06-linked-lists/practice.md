# Topic 6: Practice

## Instructions

- Type the code yourself rather than copying it; writing the reference updates by hand is the point of these exercises.
- Work on each exercise for at least 20 minutes before opening a hint.
- The hints describe the approach; no full solutions are provided. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 6 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Put the `Node` class and the `build` and `show` helpers below (from lesson Sections 2 and 3) at the top of every file. The test calls depend on them.
- Before coding, write a comment with the problem in your own words, two examples (one of them an edge case such as an empty list) and the simplest correct approach, even if it is slow. After coding, add a comment with the time and space complexity.
- Draw the list on paper before coding: a box for each node, an arrow for each `next` reference, and a label for each pointer (`cur`, `prev`, `slow`, `fast`). Redraw it after each reference change. Most linked list bugs are visible in the drawing before they appear in the code.

The helpers: `build(values)` creates a linked list from a Python list and returns its head, and `show(head)` returns the list as text, such as `1 -> 2 -> None`.

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def show(head):
    parts = []
    cur = head
    while cur is not None:
        parts.append(str(cur.value))
        cur = cur.next
    return " -> ".join(parts + ["None"])


print(show(build([1, 2])))
```

Output:

```
1 -> 2 -> None
```

---

## Level 1: Fundamentals

### Exercise 1: Playlist stats

Write three functions that traverse a linked list:

- `to_list(head)` returns the values as a Python list.
- `contains(head, target)` returns `True` if a node holds `target`, otherwise `False`.
- `last_value(head)` returns the value of the last node, or `None` for an empty list.

```python
songs = build(["Intro", "Sunrise", "Monsoon"])
print(to_list(songs))
print(contains(songs, "Monsoon"), contains(songs, "Encore"))
print(last_value(songs), last_value(None))
```

Expected output:

```
['Intro', 'Sunrise', 'Monsoon']
True False
Monsoon None
```

<details><summary>Hint 1</summary>

All three use the same traversal: `cur = head`, then `while cur:` with `cur = cur.next` as the last line of the body. Only the work inside the loop differs.
</details>

<details><summary>Hint 2</summary>

For `last_value`, stop one node earlier: loop `while cur.next:` so that `cur` ends on the last node, not on `None`. Handle the empty list before the loop, because `None.next` raises `AttributeError`.
</details>

---

### Exercise 2: Insert at a position

Write `insert_at(head, index, value)` that inserts a new node so that it ends up at position `index` (0 is the front), and returns the head. `index` is 0 or more. An index equal to the length adds at the end. A larger index raises `IndexError("index out of range")`.

```python
numbers = build([10, 20, 30])
numbers = insert_at(numbers, 0, 5)
numbers = insert_at(numbers, 2, 15)
numbers = insert_at(numbers, 5, 40)
print(show(numbers))
try:
    insert_at(numbers, 9, 99)
except IndexError as err:
    print("IndexError:", err)
```

Expected output:

```
5 -> 10 -> 15 -> 20 -> 30 -> 40 -> None
IndexError: index out of range
```

<details><summary>Hint 1</summary>

To insert at position `index`, you need a reference to the node at position `index - 1`. Position 0 has no preceding node unless you add one: a dummy node.
</details>

<details><summary>Hint 2</summary>

Start `cur` on the dummy and advance it `index` times. If `cur` becomes `None` during those moves, the index is out of range. Then link the new node in the order from lesson Section 5: set the new node's `next` first, then `cur.next`.
</details>

---

### Exercise 3: Remove duplicates from a sorted list

A sorted linked list may contain repeated values. Write `dedupe_sorted(head)` that removes the repeats in place, keeping one node of each value, and returns the head. Use O(1) extra space: no set.

```python
print(show(dedupe_sorted(build([1, 1, 2, 3, 3, 3, 4]))))
print(show(dedupe_sorted(build([7, 7, 7]))))
print(show(dedupe_sorted(None)))
```

Expected output:

```
1 -> 2 -> 3 -> 4 -> None
7 -> None
None
```

<details><summary>Hint 1</summary>

Because the list is sorted, equal values are adjacent. Compare each node with the node immediately after it.
</details>

<details><summary>Hint 2</summary>

When `cur.next` holds the same value as `cur`, skip it with `cur.next = cur.next.next` and do **not** advance `cur`: the new `cur.next` may be another duplicate. Advance `cur` only when the values differ.
</details>

---

## Level 2: Application

### Exercise 4: Palindrome linked list

Write `is_palindrome(head)` that returns `True` if the values read the same forwards and backwards, otherwise `False`. An empty list counts as a palindrome. Copying the values into a Python list uses O(n) space; your final version must use O(1) extra space.

```python
print(is_palindrome(build(["r", "a", "c", "e", "c", "a", "r"])))
print(is_palindrome(build([1, 2, 2, 1])))
print(is_palindrome(build([1, 2, 3])))
print(is_palindrome(None))
```

Expected output:

```
True
True
False
True
```

<details><summary>Hint 1</summary>

Combine three techniques from the lesson: find the middle with fast and slow pointers, reverse the second half, then traverse both halves together, comparing values.
</details>

<details><summary>Hint 2</summary>

Compare while the reversed second half still has nodes. With an odd length, the middle node ends up in the second half and is compared with itself, which does not affect the result. A well-behaved function reverses the second half back afterwards, so the caller's list is unchanged.
</details>

---

### Exercise 5: Add two big numbers

A number is stored as a linked list of digits, **in reverse order**: 342 is `2 -> 4 -> 3`. Write `add_numbers(first, second)` that adds two such numbers and returns the sum as a new linked list in the same format. Each list has at least one node. Do not convert the lists to Python integers.

```python
print(show(add_numbers(build([2, 4, 3]), build([5, 6, 4]))))
print(show(add_numbers(build([9, 9, 9]), build([1]))))
print(show(add_numbers(build([0]), build([0]))))
```

Expected output:

```
7 -> 0 -> 8 -> None
0 -> 0 -> 0 -> 1 -> None
0 -> None
```

<details><summary>Hint 1</summary>

This is column addition, starting from the ones digit. Because the digits are stored in reverse, the ones digits are the heads. Keep a `carry` of 0 or 1 between columns; `divmod(total, 10)` returns the new carry and the digit.
</details>

<details><summary>Hint 2</summary>

Build the result with a dummy node and a `tail` pointer. Continue while `first` or `second` has nodes left or `carry` is not zero, and treat an exhausted list as digit 0. The second test requires the final carry to produce a new node.
</details>

---

### Exercise 6: Urgent first

A support system stores ticket priorities in a linked list. Write `partition(head, limit)` that returns a list where every node with a value less than `limit` comes before every node with a value of `limit` or more. Inside each group, keep the original order. Rearrange the existing nodes; do not create new ones.

```python
print(show(partition(build([1, 4, 3, 2, 5, 2]), 3)))
print(show(partition(build([5, 6, 7]), 3)))
print(show(partition(build([2, 1]), 2)))
```

Expected output:

```
1 -> 2 -> 2 -> 4 -> 3 -> 5 -> None
5 -> 6 -> 7 -> None
1 -> 2 -> None
```

<details><summary>Hint 1</summary>

Build two separate lists during one traversal: one for values below `limit` and one for the rest. Two dummy nodes, each with its own tail pointer, avoid special cases for the first node of each list.
</details>

<details><summary>Hint 2</summary>

At the end, connect the tail of the first list to the first real node of the second list, then set the second list's tail `next` to `None`. Without that last step, the node's old `next` reference can create a cycle.
</details>

---

## Level 3: Challenge

### Exercise 7: Reverse in groups of k

Write `reverse_k_group(head, k)` that reverses the nodes `k` at a time and returns the new head. `k` is 1 or more. If fewer than `k` nodes are left at the end, leave them as they are. Use O(1) extra space.

```python
print(show(reverse_k_group(build([1, 2, 3, 4, 5]), 2)))
print(show(reverse_k_group(build([1, 2, 3, 4, 5]), 3)))
print(show(reverse_k_group(build([1, 2, 3]), 1)))
```

Expected output:

```
2 -> 1 -> 4 -> 3 -> 5 -> None
3 -> 2 -> 1 -> 4 -> 5 -> None
1 -> 2 -> 3 -> None
```

<details><summary>Hint 1</summary>

Keep a pointer `before` on the node immediately in front of the next group, starting with a dummy. First check that `k` nodes exist after `before`; if not, the function is finished. Then reverse exactly `k` nodes with the three-pointer loop from lesson Section 8.
</details>

<details><summary>Hint 2</summary>

Start the reversal with `prev` set to the node **after** the group, not `None`. The old first node of the group then refers to the rest of the list without extra work. Afterwards, set `before.next` to the new first node (`prev`); the old first node becomes the next `before`.
</details>

---

### Exercise 8: Where two lists join

Two linked lists may share their tail: from some node onwards, both lists consist of the same node objects. Write `get_intersection(first, second)` that returns the first shared node, or `None` if they never join. Compare nodes with `is`, not values. Aim for O(m + n) time, where m and n are the two lengths, and O(1) space.

```python
shared = build([8, 4, 5])
line_one = Node(4, Node(1, shared))
line_two = Node(5, Node(6, Node(1, shared)))
print(get_intersection(line_one, line_two).value)
print(get_intersection(build([1, 2]), build([1, 2])))
print(get_intersection(line_one, shared).value)
```

Expected output:

```
8
None
8
```

<details><summary>Hint 1</summary>

A straightforward version stores every node of `first` in a set, then traverses `second` until it finds a node in the set: O(m + n) time but O(m) space. Write that first. Note that the second test has equal values but no shared nodes.
</details>

<details><summary>Hint 2</summary>

For O(1) space, advance two pointers, one from each head. When a pointer reaches the end, move it to the head of the **other** list. Both pointers then cover the same total distance, m + n, so they reach the shared node at the same step, or reach `None` together if the lists do not join.
</details>

---

## Project: Music Queue

Build the play queue of a music application: previous and next navigation, a "play next" insertion and a "recently played" list. The project combines the doubly linked list from lesson Section 13 with the LRU technique from Section 14. Create `my-code/music_queue.py`.

**Requirements**

- [ ] A class `MusicQueue` stores the songs in a doubly linked list with sentinel head and tail nodes (lesson Section 13). Song titles are unique strings.
- [ ] A dict maps each title to its node, so `remove(title)` is O(1)
- [ ] `add(title)` adds a song at the end in O(1). The first song added becomes the current song.
- [ ] `play_next(title)` inserts a song right after the current song in O(1)
- [ ] `next()` and `prev()` move the current song and return its title, or return `None` and stay put when there is no song in that direction
- [ ] `remove(title)` removes a song. If it was the current song, the song after it becomes current (or the one before it, if it was the last)
- [ ] `show()` returns the queue as text, titles joined by ` -> `, with the current song in square brackets
- [ ] `recently_played()` returns the last 3 different songs that became current (through `add`, `next()` or `prev()`), newest first, using an `OrderedDict` as an LRU (lesson Section 14)
- [ ] A comment at the top states the time complexity of every method

Example script and output:

```python
player = MusicQueue()
for title in ["Intro", "Sunrise", "Monsoon", "Outro"]:
    player.add(title)
print(player.show())
player.next()
player.next()
print(player.show())
player.play_next("City Lights")
print(player.show())
player.remove("Sunrise")
print(player.prev())
print(player.show())
player.next()
player.next()
print(player.show())
print(player.next(), player.next())
print(player.recently_played())
```

```
[Intro] -> Sunrise -> Monsoon -> Outro
Intro -> Sunrise -> [Monsoon] -> Outro
Intro -> Sunrise -> [Monsoon] -> City Lights -> Outro
Intro
[Intro] -> Monsoon -> City Lights -> Outro
Intro -> Monsoon -> [City Lights] -> Outro
Outro None
['Outro', 'City Lights', 'Monsoon']
```

<details><summary>Hint 1</summary>

Write one private helper `_insert_after(node, title)` that links a new node after `node` and records it in the dict. `add` calls it with `self.tail.prev`; `play_next` calls it with the current node. Four references change; draw them first.
</details>

<details><summary>Hint 2</summary>

Write a second helper `_play(node)` that sets the current node and records the title in the history: assign it in the `OrderedDict`, call `move_to_end`, and `popitem(last=False)` when there are more than 3. `recently_played()` returns the keys in reverse order.
</details>

**Extensions**

- Add `move_up(title)` that swaps a song with the one before it by changing references only, never values.
- Add `shuffle()` that puts the songs in a random order in O(n) using `random.shuffle` on a list of nodes, then relinks them.
- Add `__len__` and `__iter__` so that `len(player)` is O(1) and `for title in player:` works.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Every pointer change drawn on paper before coding Exercises 4, 6 and 7
- [ ] Music Queue prints the example output exactly
- [ ] Reversed a linked list on paper, frame by frame, without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 7: Recursion and Backtracking](../topic-07-recursion-backtracking/lesson.md)
