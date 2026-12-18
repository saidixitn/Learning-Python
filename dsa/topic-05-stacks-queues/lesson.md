# Topic 5: Stacks and Queues

A **stack** and a **queue** are abstract data types: they are defined by the operations they allow, not by how the items are stored. A stack adds and removes items at one end, so the most recent item leaves first. A queue adds items at one end and removes them from the other, so the oldest item leaves first. This topic shows how to implement both in Python, why `list.pop(0)` is O(n) while `collections.deque.popleft()` is O(1), and the standard problems they solve: bracket matching, expression evaluation, browser history, "next greater element", sliding window maximum and a first look at breadth-first search.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Define last in, first out (LIFO) and first in, first out (FIFO) and name software that relies on each
- Use a list as a stack with `append()`, `pop()` and `[-1]`
- Explain why `list.pop(0)` is O(n) and use `collections.deque` for a queue
- Use a `deque` at both ends, and with a maximum length
- Write a `Stack` class and a `Queue` class that raise clear errors when empty
- Check that brackets match, and evaluate an expression in reverse Polish notation
- Build a min stack, browser back and forward navigation, and a queue from two stacks
- Use a monotonic stack for "next greater element" problems
- Use a monotonic deque for the maximum of every sliding window
- Use a queue to explore a graph level by level
- Explain how the function call stack relates to recursion

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Abstract data type** | A data type defined by its operations and their behaviour, independent of the storage used to implement it | a stack can be built on a list or a linked list |
| **Stack** | A collection in which items are added and removed at the same end, called the top | an editor's undo history |
| **LIFO** | Last in, first out: the most recently added item is removed first | push 1, 2, 3; pop returns 3 |
| **Push** | Add an item to the top of a stack | `stack.append(item)` |
| **Pop** | Remove and return the top item of a stack | `stack.pop()` |
| **Peek** | Read the top item without removing it | `stack[-1]` |
| **Queue** | A collection in which items are added at the back and removed from the front | a print queue |
| **FIFO** | First in, first out: the item that has waited longest is removed first | enqueue 1, 2, 3; dequeue returns 1 |
| **Enqueue** | Add an item to the back of a queue | `queue.append(item)` |
| **Dequeue** | Remove and return the item at the front of a queue | `queue.popleft()` |
| **`deque`** | A double-ended queue from the `collections` module, with O(1) adds and removes at both ends | `deque([1, 2, 3])` |
| **Underflow** | An attempt to pop or dequeue from an empty stack or queue | `IndexError: pop from empty list` |
| **Reverse Polish notation** | Postfix notation: each operator is written after its operands, so no brackets are needed | `3 4 +` means `3 + 4` |
| **Monotonic stack** | A stack whose values stay in increasing or decreasing order, maintained by popping items that would break the order | next greater element |
| **Monotonic deque** | A deque kept in sorted order whose old items are also removed from the front | sliding window maximum |
| **Breadth-first search (BFS)** | A graph traversal that visits nodes in order of distance from the start, using a queue | contacts, then contacts of contacts |
| **Depth-first search (DFS)** | A graph traversal that follows one path as far as possible before backtracking, using a stack | following one chain of links to its end |
| **Call stack** | The stack of function calls that have started but not yet returned | `main` calls `load_orders` calls `parse_row` |
| **Stack frame** | One entry on the call stack: a call's local variables and its return address | the frame of `load_orders()` |
| **Amortized O(1)** | O(1) per operation on average over any sequence of operations, even if a single operation is occasionally slower | moving items between two stacks |

Terms used from earlier topics: Big O, amortized time, call stack and `RecursionError` (Topic 1); sliding window (Topic 4); dictionary and set (Topic 3); classes and `__repr__` (Day 13), `__len__` (Day 14); `try` and `except` (Day 10).

## Recall

1. Why is `list.insert(0, item)` O(n) while `list.append(item)` is O(1) amortized?
2. In a fixed-size sliding window, what two updates happen every time the window moves one step?
3. What does `__repr__` control in a class?

<details>
<summary>Answers</summary>

1. `insert(0, item)` must shift every item one slot to the right to make room at the front. `append()` writes into a spare slot at the end and only occasionally reallocates and copies the list (Topic 1).
2. Add the item that enters on the right and remove the item that leaves on the left (Topic 4).
3. The text representation of an object, used when it appears inside a printed container or is evaluated in the interactive shell (Day 13).

</details>

---

## 1. What Is a Stack?

A **stack** is a collection with one accessible end, the **top**. Items are added to the top and removed from the top, so the item removed is always the one added most recently. This ordering rule is **last in, first out (LIFO)**.

![A stack drawn as a column with an open top. It holds type: Hello at the bottom, make bold in the middle and insert image at the top, marked top. Push, pop and peek all act on the top only. Beside it, the push order type: Hello, make bold, insert image comes out in reverse as the pop order insert image, make bold, type: Hello.](images/plates-undo.svg)

LIFO is the right order whenever the most recent unfinished item must be handled first. An editor's undo history is a stack: each edit is pushed, and undo pops and reverses the latest one. The same structure tracks open brackets in a parser, unfinished function calls in the interpreter and pages behind the Back button in a browser.

```python
history = []                         # the undo stack
history.append("type: Hello")
history.append("make bold")
history.append("insert image")
print(history)
print("undo:", history.pop())
print("undo:", history.pop())
print(history)
```

Output:

```
['type: Hello', 'make bold', 'insert image']
undo: insert image
undo: make bold
['type: Hello']
```

A stack supports three core operations, each O(1): **push** adds an item to the top, **pop** removes and returns the top item, and **peek** reads the top item without removing it. Items below the top are not accessed directly.

---

## 2. A Stack in Python: append and pop

A Python list works as a stack provided every operation happens at its **end**: the last element is the top of the stack. Operations at the end of a list never shift other elements, which is why they are O(1).

![Six snapshots of a list used as a stack. Push red, push blue and push green each add on top. Peek reads green without removing it. Pop removes green, then the next pop removes blue, leaving only red. Only the top ever changes.](images/push-pop-frames.svg)

| Stack operation | Python | Cost |
|---|---|---|
| push | `stack.append(item)` | O(1) amortized |
| pop | `stack.pop()` | O(1) |
| peek | `stack[-1]` | O(1) |
| is it empty? | `not stack` | O(1) |
| size | `len(stack)` | O(1) |

```python
stack = []
for colour in ("red", "blue", "green"):
    stack.append(colour)                       # push
    print("push", colour, stack)
print("top:", stack[-1])                       # peek
while stack:                                   # stop when the stack is empty
    print("pop", stack.pop(), stack)
```

Output:

```
push red ['red']
push blue ['red', 'blue']
push green ['red', 'blue', 'green']
top: green
pop green ['red', 'blue']
pop blue ['red']
pop red []
```

Popping or peeking at an empty stack is called **underflow**, and a list reports it with `IndexError`. Check `if stack:` before popping, or catch the exception where an empty stack is a genuine error:

```python
try:
    stack.pop()
except IndexError as err:
    print("IndexError:", err)
```

Output:

```
IndexError: pop from empty list
```

---

## 3. What Is a Queue?

A **queue** is a collection in which items are added at the **back** and removed from the **front**. The item removed is always the one that has waited longest. This ordering rule is **first in, first out (FIFO)**.

![A queue drawn as a row of three print jobs. report.pdf is at the front and photo.png and ticket.pdf follow it; invoice.pdf is being enqueued at the back. Dequeue removes report.pdf from the front. The arrival order report.pdf, photo.png, ticket.pdf equals the departure order.](images/ticket-line.svg)

FIFO is the right order whenever work must be processed in arrival order. Print spoolers, task queues in web servers, message brokers such as RabbitMQ and the request buffers of network devices all use queues. Adding at the back is called **enqueue**; removing from the front is called **dequeue**.

A list can act as a queue by adding with `append()` and removing with `pop(0)`:

```python
jobs = []
jobs.append("report.pdf")            # enqueue at the back
jobs.append("photo.png")
jobs.append("ticket.pdf")
print(jobs)
print("printing", jobs.pop(0))       # dequeue from the front
print("printing", jobs.pop(0))
print(jobs)
```

Output:

```
['report.pdf', 'photo.png', 'ticket.pdf']
printing report.pdf
printing photo.png
['ticket.pdf']
```

The result is correct, but `pop(0)` is O(n). The next section explains why.

---

## 4. Why list.pop(0) Is Slow

A Python list stores references to its items in one contiguous block of memory, indexed from 0. Removing slot 0 cannot leave a gap, so every remaining reference is moved one slot to the left: `n - 1` moves for a list of `n` items. One `pop(0)` is therefore O(n), and emptying a queue of `n` items this way is O(n^2). `insert(0, item)` has the same cost for the same reason.

![A list holds A to F. list.pop(0) removes A, and then B, C, D, E and F must each move one slot to the left: 5 moves, O(n). A deque's popleft() removes A and only moves its front marker to B: no items move, O(1).](images/pop0-shift.svg)

```python
import time
from collections import deque

n = 40_000
line = list(range(n))
start = time.perf_counter()
while line:
    line.pop(0)                      # shifts every remaining item
list_ms = (time.perf_counter() - start) * 1000

line = deque(range(n))
start = time.perf_counter()
while line:
    line.popleft()                   # no shifting
deque_ms = (time.perf_counter() - start) * 1000

print(f"list.pop(0):     {list_ms:6.1f} ms")
print(f"deque.popleft(): {deque_ms:6.1f} ms")
```

Output (timings vary by machine; the ratio is what matters):

```
list.pop(0):      192.7 ms
deque.popleft():    2.2 ms
```

Doubling `n` roughly quadruples the list time, as expected for O(n^2) total work, while the deque time only doubles.

### deque: fast at both ends

`collections.deque` (pronounced "deck") is a **double-ended queue**: a sequence that supports O(1) appends and pops at both ends. CPython implements it as a doubly linked list of fixed-size blocks, so removing from the front only advances an internal index and never shifts items. Use it whenever you need a queue.

![A deque holding A, B, C, D. On the left end, appendleft adds and popleft removes; on the right end, append adds and pop removes; all four are O(1). Below, a deque with maxlen 3: adding City Lights on the right pushes the oldest song, Intro, off the left end.](images/deque-ends.svg)

```python
from collections import deque

letters = deque(["B", "C"])
letters.append("D")                  # add on the right
letters.appendleft("A")              # add on the left
print(letters)
print(letters.popleft(), letters.pop())   # remove from the left, then the right
print(letters)
print(letters[0], letters[-1], len(letters))   # peek at both ends
```

Output:

```
deque(['A', 'B', 'C', 'D'])
A D
deque(['B', 'C'])
B C 2
```

A deque created with `maxlen` is bounded: once it is full, appending on the right discards the oldest item on the left. This gives a fixed-size buffer of the most recent items, used for "recently played" lists, the last N log lines and rolling sensor readings.

```python
recent = deque(maxlen=3)
for song in ["Intro", "Sunrise", "Monsoon", "City Lights", "Outro"]:
    recent.append(song)
print(recent)
```

Output:

```
deque(['Monsoon', 'City Lights', 'Outro'], maxlen=3)
```

Indexing into the **middle** of a deque, such as `letters[5000]`, is O(n), because the deque must walk its blocks to reach that position. A deque is fast only at its ends; when you need fast access by index, use a list.

---

## 5. Building a Stack Class and a Queue Class

Wrapping the list or deque in a class exposes only the operations of the abstract data type, under their standard names. It also lets you raise an error with a clear message on underflow. The leading underscore in `_items` is the Python convention for an internal attribute: callers should use the methods, not the underlying container.

![Two classes. The Stack class keeps a list called _items: push calls append, pop calls pop and peek reads the last item. The Queue class keeps a deque: enqueue calls append, dequeue calls popleft and peek reads the first item. Both raise IndexError when empty.](images/class-wrappers.svg)

```python
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def peek(self):
        if not self._items:
            raise IndexError("peek at an empty queue")
        return self._items[0]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({list(self._items)})"


pages = Stack()
for page in ("home", "search", "product"):
    pages.push(page)
print(pages, len(pages), pages.peek())
print(pages.pop())
print(pages)

line = Queue()
for customer in ("Asha", "Ben", "Chen"):
    line.enqueue(customer)
print(line)
print(line.dequeue())
print(line, line.is_empty())
```

Output:

```
Stack(['home', 'search', 'product']) 3 product
product
Stack(['home', 'search'])
Queue(['Asha', 'Ben', 'Chen'])
Asha
Queue(['Ben', 'Chen']) False
```

Every method is O(1), with `push` and `enqueue` O(1) amortized like `append()`. Space is O(n) for `n` stored items.

---

## 6. Valid Brackets

Bracket validation checks that every closing bracket matches the most recently opened bracket that is still unclosed. Because "most recently opened" is a LIFO rule, a stack solves it in one pass. Code editors, linters, JSON parsers and HTML validators all perform this check.

![Checking {[()]} one character at a time. The three opening brackets are pushed. Then ) pops its match (, ] pops [, and } pops {. The stack is empty at the end, so the text is valid. In (] the ] meets ( on top: the wrong kind, so it is not valid.](images/bracket-frames.svg)

The algorithm reads the text left to right. Every opening bracket is pushed. Every closing bracket must match the opening bracket on top of the stack, which is then popped. At the end the stack must be empty; anything left was opened and never closed.

```python
def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False         # nothing open, or the wrong kind
    return not stack                 # anything left was never closed

tests = ["print(x[0])", "{[()]}", "(]", "((", "))", "if (a[1] > b) { go(); }"]
for code in tests:
    print(f"{code!r:28} {is_valid(code)}")
```

Output:

```
'print(x[0])'                True
'{[()]}'                     True
'(]'                         False
'(('                         False
'))'                         False
'if (a[1] > b) { go(); }'    True
```

Time is O(n) for a single pass. Space is O(n) in the worst case, when every character is an opening bracket. The check fails in three ways: a closing bracket of the wrong kind, a closing bracket with nothing open, and brackets still open at the end. HTML validation uses the same algorithm with tags in place of brackets.

---

## 7. Evaluate Reverse Polish Notation

![Evaluating 3 4 + 2 * with a stack. 3 is pushed, then 4. The plus pops 4 and 3 and pushes 7. 2 is pushed. The times sign pops 2 and 7 and pushes 14, the answer.](images/rpn-frames.svg)

**Reverse Polish notation** (RPN), or postfix notation, writes each operator after its two operands: `3 4 +` means `3 + 4`. Because the order of evaluation is fixed by the position of the operators, RPN needs no brackets or precedence rules: `(3 + 4) * 2` becomes `3 4 + 2 *`. Compilers convert expressions to a postfix form, and CPython's bytecode is executed on a stack of values in the same way.

The evaluation rule: an operand is pushed. An operator pops two operands, applies the operation and pushes the result. When the input ends, the single value left on the stack is the result.

```python
def eval_rpn(tokens):
    stack = []
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            right = stack.pop()      # the top is the right-hand operand
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                stack.append(int(left / right))   # divide, then truncate toward zero
        else:
            stack.append(int(token))
    return stack.pop()

print(eval_rpn("3 4 + 2 *".split()))                  # (3 + 4) * 2
print(eval_rpn("5 1 2 + 4 * + 3 -".split()))          # 5 + (1 + 2) * 4 - 3
print(eval_rpn(["4", "13", "5", "/", "+"]))           # 4 + 13 / 5
```

Output:

```
14
14
6
```

Operand order matters: the **first** pop returns the right-hand operand, so `"7 2 -"` gives `7 - 2 = 5`, not `2 - 7`. Time O(n), space O(n). A production evaluator must also reject invalid input: an operator with fewer than two operands on the stack, or more than one value left at the end.

---

## 8. Min Stack

A **min stack** is a stack that also returns its smallest item with `get_min()` in O(1), without scanning the items. It appears wherever a running minimum must survive removals, for example the lowest price within a sequence of nested scopes or transactions.

![A min stack after pushing 5, 3, 7, 2 and 8. Each entry stores the value and the smallest value so far: 5 with 5, 3 with 3, 7 with 3, 2 with 2, 8 with 2. After two pops remove 8 and 2, the top entry is 7 with minimum 3, so get_min() returns 3 at once.](images/min-stack.svg)

The technique is to store, with every item, **the minimum of the stack at the moment it was pushed**. Popping an item exposes the entry below it, which already holds the minimum of everything beneath, so nothing needs recomputing.

```python
class MinStack:
    def __init__(self):
        self._items = []                         # (value, smallest so far)

    def push(self, value):
        smallest = min(value, self._items[-1][1]) if self._items else value
        self._items.append((value, smallest))

    def pop(self):
        return self._items.pop()[0]

    def top(self):
        return self._items[-1][0]

    def get_min(self):
        return self._items[-1][1]

prices = MinStack()
for price in (5, 3, 7, 2, 8):
    prices.push(price)
    print("push", price, "min", prices.get_min())
prices.pop()
prices.pop()
print("after two pops: top", prices.top(), "min", prices.get_min())
```

Output:

```
push 5 min 5
push 3 min 3
push 7 min 3
push 2 min 2
push 8 min 2
after two pops: top 7 min 3
```

Every operation is O(1), at the cost of O(n) extra space for one stored minimum per item. A single attribute `self.min` is not enough: after the minimum is popped, finding the next smallest would require an O(n) scan.

---

## 9. Browser Back and Forward With Two Stacks

Browser navigation history is implemented with two stacks. Visiting a new page pushes the current page onto the **back** stack. Back pushes the current page onto the **forward** stack and pops the back stack; Forward does the reverse. Visiting a new page clears the forward stack, because the pages ahead of you no longer follow from the current one.

![Three moments of a browser's history. After visiting news, sport and scores, the back stack holds home, news and sport, and the current page is scores. After pressing Back twice, the current page is news, back holds home, and forward holds scores and sport. After Forward and then visiting weather, back holds home, news and sport, and the forward stack is cleared.](images/browser-stacks.svg)

```python
class Browser:
    def __init__(self, home):
        self.current = home
        self.back_stack = []
        self.forward_stack = []

    def visit(self, url):
        self.back_stack.append(self.current)
        self.current = url
        self.forward_stack.clear()           # a new visit discards the forward history

    def back(self):
        if self.back_stack:
            self.forward_stack.append(self.current)
            self.current = self.back_stack.pop()
        return self.current

    def forward(self):
        if self.forward_stack:
            self.back_stack.append(self.current)
            self.current = self.forward_stack.pop()
        return self.current

browser = Browser("home")
for url in ("news", "sport", "scores"):
    browser.visit(url)
print(browser.back(), browser.back())
print(browser.forward())
browser.visit("weather")
print(browser.forward())
print(browser.back_stack, browser.current, browser.forward_stack)
```

Output:

```
sport news
sport
weather
['home', 'news', 'sport'] weather []
```

`back()` and `forward()` are O(1). `visit()` is O(1) amortized plus the cost of clearing the forward stack, which is at most the number of pages pushed onto it. Undo and redo in an editor use the same two-stack design.

---

## 10. A Queue Made From Two Stacks

A queue can be implemented using only two stacks. A single stack cannot do it, because it always returns the newest item. Moving every item from one stack to another **reverses** their order, however, and reversing LIFO order produces FIFO order. This construction is a standard interview question and the basis of the classic queue in functional programming languages, where data structures cannot be modified in place.

![A queue built from two stacks. New items A, B and C are pushed onto the inbox, with C on top. When the outbox is empty, the inbox is poured into it, which reverses the order: now A is on top of the outbox and leaves first, just like a queue.](images/two-stack-queue.svg)

Use an **inbox** stack for new items and an **outbox** stack for departing items. Enqueue pushes onto the inbox. Dequeue pops from the outbox; only when the outbox is empty is the whole inbox moved into it.

```python
class TwoStackQueue:
    def __init__(self):
        self.inbox = []                  # new items are pushed here
        self.outbox = []                 # items leave from here

    def enqueue(self, item):
        self.inbox.append(item)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:            # transfer: the oldest item ends on top
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()

orders = TwoStackQueue()
for order in ("A", "B", "C"):
    orders.enqueue(order)
print(orders.dequeue())
orders.enqueue("D")
print(orders.inbox, orders.outbox)
print(orders.dequeue(), orders.dequeue(), orders.dequeue())
```

Output:

```
A
['D'] ['C', 'B']
B C D
```

A single `dequeue()` may transfer `n` items, which is O(n). Each item, however, is pushed onto the inbox once, transferred once and popped from the outbox once. Any sequence of `n` operations therefore costs O(n) in total, so each operation is **amortized O(1)**, by the same argument as `list.append()` in Topic 1.

---

## 11. Monotonic Stack: Next Greater Element

The **next greater element** of an item in a sequence is the first item to its right with a larger value, or -1 if there is none. The direct approach scans to the right of every item, which is O(n^2). Problems of this form appear in time-series work: the next day with a higher price, the next reading above a threshold, the next taller building in a skyline.

![An array 2, 1, 5, 3, 4, 6 with indexes 0 to 5. An arrow goes from each element to the first larger element on its right: 2 and 1 both point to 5, 5 points to 6, 3 points to 4, and 4 points to 6. 6 has no larger element to its right. The answer row below reads 5, 5, 6, 4, 6, -1.](images/people-line.svg)

A **monotonic stack** solves it in one pass. "Monotonic" means the values on the stack only ever decrease (or only ever increase) from bottom to top. Walk the sequence left to right and keep a stack of indexes whose next greater element has not been found yet; their values decrease from bottom to top. When a new value arrives, every index on top with a smaller value has found its answer: pop it and record the new value. Then push the new index, which now waits as well.

```python
def next_greater(nums):
    answer = [-1] * len(nums)            # -1 means no greater element
    stack = []                           # indexes still waiting
    for i, value in enumerate(nums):
        while stack and nums[stack[-1]] < value:
            answer[stack.pop()] = value  # first greater value for that index
        stack.append(i)
    return answer

heights = [2, 1, 5, 3, 4, 6]
print(next_greater(heights))
print(next_greater([4, 3, 2, 1]))
```

Output:

```
[5, 5, 6, 4, 6, -1]
[-1, -1, -1, -1]
```

### Watching the stack

The stack holds indexes; this trace prints the corresponding values so the order is visible:

![The monotonic stack for 2, 1, 5, 3, 4, 6, one row per number. The stack keeps values that decrease from bottom to top. 2 and 1 are pushed. 5 pops 1 and 2, which get the answer 5. 3 is pushed. 4 pops 3. 6 pops 4 and 5. 6 is never popped, so its answer is -1.](images/next-greater-frames.svg)

```python
stack = []
for i, height in enumerate(heights):
    popped = []
    while stack and heights[stack[-1]] < height:
        popped.append(heights[stack.pop()])
    stack.append(i)
    print(f"see {height}: pop {popped}, stack {[heights[j] for j in stack]}")
```

Output:

```
see 2: pop [], stack [2]
see 1: pop [], stack [2, 1]
see 5: pop [1, 2], stack [5]
see 3: pop [], stack [5, 3]
see 4: pop [3], stack [5, 4]
see 6: pop [4, 5], stack [6]
```

Each index is pushed once and popped at most once, so the total work is O(n) even though a `while` loop sits inside the `for` loop. Space is O(n). Phrases such as "next greater", "next smaller", "previous greater" or "how many days until" usually indicate a monotonic stack.

### Daily temperatures

The daily temperatures problem asks, for each day, how many days pass until a warmer day. It is the next greater element problem with one change: the answer is the **distance** between the two indexes rather than the value.

![Eight daily temperatures: 23, 24, 25, 21, 19, 22, 26 and 23. Arrows jump from each day to its next warmer day: day 2 at 25 waits 4 days for 26, day 3 at 21 waits 2 days for 22, and most other days wait 1. The last two days have no warmer day, so they wait 0.](images/warmer-days.svg)

```python
def days_until_warmer(temps):
    wait = [0] * len(temps)              # 0 means no warmer day ahead
    stack = []                           # days still waiting
    for day, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            earlier = stack.pop()
            wait[earlier] = day - earlier
        stack.append(day)
    return wait

week = [23, 24, 25, 21, 19, 22, 26, 23]
print(days_until_warmer(week))
```

Output:

```
[1, 1, 4, 2, 1, 1, 0, 0]
```

Day 2 is 25 degrees. The first warmer day is day 6 at 26 degrees, so the answer for day 2 is 4. Time O(n), space O(n).

---

## 12. Sliding Window Maximum With a Monotonic Deque

The **sliding window maximum** problem asks for the largest value in every window of `k` consecutive items. Topic 4 maintained a running **sum** in O(1) per step, but a maximum cannot be updated the same way: when the largest item leaves the window, the new maximum is unknown, and rescanning the window costs O(k) per step, O(n x k) in total. Rolling maxima are common in monitoring and finance, for example the peak CPU load over the last five minutes.

![The window maximum of 1, 3, -1, -3, 5, 3, 6, 7 with a window of 3. Each row shows the window and the deque, whose values go down from front to back. The front of the deque is always the window maximum: 3, 3, 5, 5, 6 and 7.](images/window-max-frames.svg)

A **monotonic deque** solves this in O(n). It holds indexes whose values decrease from front to back, so the front is always the maximum of the current window. For each new item:

1. **Pop from the back** every index whose value is smaller than or equal to the new value. Those items are older and not larger, so they can never be the maximum of a later window.
2. **Append** the new index at the back.
3. **Pop from the front** if that index has moved out of the window.
4. The value at the **front** is the window's maximum.

```python
def window_max(nums, k):
    candidates = deque()                 # indexes, values decreasing front to back
    result = []
    for i, value in enumerate(nums):
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()             # older and not larger: never the max again
        candidates.append(i)
        if candidates[0] <= i - k:
            candidates.popleft()         # the front has left the window
        if i >= k - 1:
            result.append(nums[candidates[0]])   # the front is the maximum
    return result

prices = [1, 3, -1, -3, 5, 3, 6, 7]
print(window_max(prices, 3))
```

Output:

```
[3, 3, 5, 5, 6, 7]
```

Every index enters the deque once and leaves at most once, so the time is O(n) rather than O(n x k). The deque holds at most `k` indexes, so the extra space is O(k). The deque is used as a stack at its back and as a queue at its front.

---

## 13. Breadth-First Search Preview With a Queue

![A contact network explored from Asha with a queue. Ben and Chen are 1 step away, Dev and Eva 2 steps, and Farah 3 steps. The queue column shows the order: Asha; then Ben, Chen; then Chen, Dev; then Dev, Eva; then Eva, Farah; then Farah; then empty.](images/bfs-levels.svg)

**Breadth-first search (BFS)** is a graph traversal that visits nodes in order of their distance from a starting node: all nodes one edge away, then all nodes two edges away, and so on. A queue produces exactly this order, because nodes discovered earlier are processed earlier. Social networks use it to compute degrees of connection, and routing and recommendation systems use it to find the fewest hops between two points. Topic 12 covers graphs fully.

```python
friends = {
    "Asha": ["Ben", "Chen"],
    "Ben": ["Asha", "Dev"],
    "Chen": ["Asha", "Dev", "Eva"],
    "Dev": ["Ben", "Chen", "Farah"],
    "Eva": ["Chen"],
    "Farah": ["Dev"],
}

def steps_from(start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        person = queue.popleft()                   # earliest discovery first
        for friend in friends[person]:
            if friend not in distance:             # not seen yet
                distance[friend] = distance[person] + 1
                queue.append(friend)
    return distance

print(steps_from("Asha"))
```

Output:

```
{'Asha': 0, 'Ben': 1, 'Chen': 1, 'Dev': 2, 'Eva': 2, 'Farah': 3}
```

Each person enters the queue once and each connection is examined twice, once from each side, so BFS runs in O(V + E) time, where V is the number of people (vertices) and E the number of connections (edges). The `distance` dictionary doubles as the set of visited nodes, so no node is processed twice. Replacing the queue with a stack gives **depth-first search (DFS)**, which follows one path as far as it goes before backtracking.

---

## 14. The Function Call Stack

The **call stack** is the stack the interpreter uses to track function calls that have started but not yet returned. Each call pushes a **stack frame** holding the function's local variables and the point in the caller to return to; each return pops that frame. The most recently called function is always the first to finish, which is LIFO order.

![The call stack over time. main starts and calls load_orders, which calls parse_row, so three frames are stacked with parse_row on top. parse_row returns first and its frame is popped, then load_orders, then main: the last call to start is the first to finish.](images/call-frames.svg)

```python
def main(depth=0):
    print("  " * depth + "start main")
    load_orders(depth + 1)
    print("  " * depth + "end main")

def load_orders(depth):
    print("  " * depth + "start load_orders")
    parse_row(depth + 1)
    print("  " * depth + "end load_orders")

def parse_row(depth):
    print("  " * depth + "start parse_row")
    print("  " * depth + "end parse_row")

main()
```

Output:

```
start main
  start load_orders
    start parse_row
    end parse_row
  end load_orders
end main
```

The call stack is also what a traceback prints when an exception is raised: the chain of frames from the outermost call to the line that failed. Recursion uses the same stack, with one frame per recursive call, which is why CPython raises `RecursionError` once the depth passes its default limit of 1,000 frames (Topic 1). Any recursive function can be rewritten as a loop that manages an explicit stack, which is limited only by available memory. Here is the sum of a nested list, first recursively and then with an explicit stack:

```python
def total_recursive(items):
    total = 0
    for item in items:
        if isinstance(item, list):
            total += total_recursive(item)
        else:
            total += item
    return total

def total_with_stack(items):
    total = 0
    stack = [items]                      # lists still to process
    while stack:
        current = stack.pop()
        for item in current:
            if isinstance(item, list):
                stack.append(item)       # process it later
            else:
                total += item
    return total

nested = [1, [2, 3, [4]], [5], 6]
print(total_recursive(nested), total_with_stack(nested))
```

Output:

```
21 21
```

Both run in O(n) time, where `n` is the total number of numbers and lists. The recursive version uses call-stack space proportional to the nesting depth. The iterative version holds the lists still to be processed in its own `stack` list. Topic 7 covers recursion in depth.

---

## 15. Big O of Stack and Queue Operations

| Operation | list as a stack | list as a queue | `deque` |
|---|---|---|---|
| Add at the end: `append(item)` | O(1) amortized | O(1) amortized | O(1) |
| Remove from the end: `pop()` | O(1) | not used | O(1) |
| Add at the front: `insert(0, item)` / `appendleft(item)` | not used | **O(n)** | O(1) |
| Remove from the front: `pop(0)` / `popleft()` | not used | **O(n)** | O(1) |
| Peek at either end: `[0]`, `[-1]` | O(1) | O(1) | O(1) |
| Read the middle: `[i]` | O(1) | O(1) | **O(n)** |
| Length: `len()` | O(1) | O(1) | O(1) |
| Search: `item in ...` | O(n) | O(n) | O(n) |

The patterns in this topic:

| Problem | Structure | Time | Space |
|---|---|---|---|
| Valid brackets | stack | O(n) | O(n) |
| Reverse Polish notation | stack | O(n) | O(n) |
| Min stack | stack of pairs | O(1) per operation | O(n) |
| Browser back and forward | two stacks | O(1) per Back or Forward | O(pages) |
| Queue from two stacks | two stacks | O(1) amortized | O(n) |
| Next greater, daily temperatures | monotonic stack | O(n) | O(n) |
| Sliding window maximum | monotonic deque | O(n) | O(k) |
| Breadth-first search | queue | O(V + E) | O(V) |

---

## 16. Stacks and Queues in Real Software

| Feature | Structure | How it is used |
|---|---|---|
| Undo and redo in an editor | two stacks | undo pops the last action and pushes it onto the redo stack |
| Browser Back and Forward | two stacks | each visit pushes the previous page |
| Running any program | call stack | every function call pushes a frame |
| Parsing code, JSON or HTML | stack | opening brackets and tags wait for their match |
| Calculators, compilers, bytecode interpreters | stack | expressions are evaluated in postfix order |
| Print spoolers and download managers | queue | jobs are processed in arrival order |
| Web servers and message brokers | queue | requests wait for a free worker |
| Ride-hailing and delivery dispatch | queue | orders wait for the next available driver |
| "Recently played", last 100 log lines | `deque(maxlen=n)` | the oldest item is discarded when full |
| Route planning and social graphs | queue (BFS) | the fewest hops between two nodes |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `stack.pop()` on an empty list | `IndexError: pop from empty list` | underflow: nothing left to pop | check `if stack:` first |
| `stack[-1]` on an empty list | `IndexError: list index out of range` | peeking at an empty stack | check `if stack:` first |
| `queue.pop(0)` in a loop | slow: O(n^2) overall | every `pop(0)` shifts all remaining items | `deque` with `popleft()` |
| `return True` at the end of the bracket check | `"(("` is reported as valid | unclosed brackets are never checked | `return not stack` |
| `left = stack.pop()` then `right = stack.pop()` | wrong answer: `7 2 -` gives `-5` | the first pop returns the right-hand operand | pop `right` first, then `left` |
| `-7 // 2` in RPN | `-4` instead of `-3` | `//` rounds toward negative infinity, not toward zero | `int(left / right)` |
| `for item in queue: queue.append(...)` | `RuntimeError: deque mutated during iteration` | modifying a deque while iterating over it | loop with `while queue:` and `popleft()` |
| a single `self.min` in a min stack | wrong minimum after popping it | the previous minimum is lost | store the minimum with every item |
| `queue.Queue` for a single-threaded queue | unnecessary locking overhead | `queue.Queue` is designed for passing data between threads | `collections.deque` |

---

## Summary

```python
# Stack: LIFO. A list, used only at its end.
stack = []
stack.append(item)    # push      O(1) amortized
stack.pop()           # pop       O(1)
stack[-1]             # peek      O(1)
if stack: ...         # not empty

# Queue: FIFO. Never list.pop(0): it is O(n).
from collections import deque
queue = deque()
queue.append(item)    # enqueue   O(1)
queue.popleft()       # dequeue   O(1)
queue.appendleft(item)   # the other end, also O(1)
queue.pop()
deque(maxlen=3)       # keeps only the newest 3

# Brackets: push openers; a closer must match the top; end with an empty stack.
# RPN: operand -> push; operator -> right = pop(), left = pop(), push(left op right).
# Min stack: push (value, min so far).
# Two stacks: back/forward, undo/redo, queue (transfer inbox to outbox when outbox is empty).
# Monotonic stack: while stack and nums[stack[-1]] < value: answer[stack.pop()] = value
# Monotonic deque: pop smaller from the back, expired from the front; front = max.
# BFS: queue + visited set, level by level. DFS: the same with a stack.
# Every function call is a frame on the call stack.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** You push 1, 2 and 3 onto a stack, pop once, push 4, and pop twice. What is left on the stack?

**2.** Why is `collections.deque` better than a list for a queue? Give the cost of removing from the front for each.

**3.** What does this code print?

```python
print(is_valid("{[}]"), is_valid("([]){}"))
```

**4.** In the queue made from two stacks, one `dequeue()` can take O(n) time. Why is it still amortized O(1)?

**5.** Which structure solves "for each day, how many days until a higher share price?" in O(n), and what does it store?

<details>
<summary>Answers</summary>

1. Only `1`. After the pushes the stack is `[1, 2, 3]`. Pop removes 3. Push 4 gives `[1, 2, 4]`. Two pops remove 4 and 2.
2. `list.pop(0)` shifts every remaining item one slot left, so it is O(n). `deque.popleft()` is O(1) because it never shifts items.
3. `False True`. In `"{[}]"` the `}` arrives while `[` is on top of the stack, so the kinds do not match.
4. Each item is transferred from the inbox to the outbox at most once. Over `n` operations the total work is O(n), so the average cost per operation is O(1), even though a single transfer can be slow.
5. A monotonic stack of day indexes whose prices decrease from bottom to top. When a higher price arrives, every lower day on top is popped, and its answer is the difference between the two indexes.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
