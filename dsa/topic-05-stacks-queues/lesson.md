# Topic 5: Stacks and Queues

A stack and a queue are the two simplest ways to line things up, and they appear everywhere in software. A **stack** is a pile: the last thing you put on top is the first thing you take off, like the undo button in an editor or a stack of plates. A **queue** is a line: the first to arrive is the first to be served, like a ticket counter or a printer working through its jobs. This topic shows how to build both in Python, why `list.pop(0)` is a trap and `collections.deque` is the fix, and the classic interview problems they solve: matching brackets, evaluating expressions, browser history, the "next greater" family solved with a monotonic stack, the maximum of a sliding window, and a first look at breadth-first search. You will also see that every function call your program makes lives on a stack.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain last in, first out (LIFO) and first in, first out (FIFO) with real-world examples
- Use a list as a stack with `append()`, `pop()` and `[-1]`
- Explain why `list.pop(0)` is O(n) and use `collections.deque` for a queue
- Use a `deque` at both ends, and with a maximum length
- Write a `Stack` class and a `Queue` class with clear errors when empty
- Check that brackets match, and evaluate an expression in reverse Polish notation
- Build a min stack, browser back and forward buttons, and a queue from two stacks
- Use a monotonic stack for "next greater element" problems
- Use a monotonic deque for the maximum of every sliding window
- Use a queue to explore a network level by level
- Explain how the function call stack relates to recursion

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Stack** | A collection where items are added and removed at the same end, the top | the undo history |
| **LIFO** | Last in, first out: the newest item leaves first | the top plate is taken first |
| **Push** | Add an item to the top of a stack | `stack.append(x)` |
| **Pop** | Remove and return the top item of a stack | `stack.pop()` |
| **Peek** | Look at the top item without removing it | `stack[-1]` |
| **Queue** | A collection where items join at the back and leave from the front | a ticket line |
| **FIFO** | First in, first out: the oldest item leaves first | the first person in line is served first |
| **Enqueue** | Add an item to the back of a queue | `queue.append(x)` |
| **Dequeue** | Remove and return the item at the front of a queue | `queue.popleft()` |
| **`deque`** | A double-ended queue from `collections`, fast to add and remove at both ends | `deque([1, 2, 3])` |
| **Underflow** | Trying to pop from an empty stack or queue | `IndexError: pop from empty list` |
| **Reverse Polish notation** | Writing the operator after its two numbers, so no brackets are needed | `3 4 +` means `3 + 4` |
| **Monotonic stack** | A stack kept in increasing or decreasing order by popping items that break the order | next greater element |
| **Monotonic deque** | A deque kept in order, with old items also leaving from the front | sliding window maximum |
| **Breadth-first search (BFS)** | Exploring a network level by level with a queue | friends, then friends of friends |
| **Depth-first search (DFS)** | Exploring a network by following one path as deep as it goes before trying the next, with a stack | one friend, then their friend, and so on |
| **Call stack** | The stack of function calls that have started but not finished | `main` calls `load` calls `read` |
| **Stack frame** | One entry on the call stack: a call's local variables and where to return | the frame of `load()` |
| **Amortized O(1)** | Usually O(1), with a rare slow step that averages out | moving items between two stacks |

Terms used from earlier topics: Big O, amortized time, call stack and `RecursionError` (Topic 1); sliding window (Topic 4); dictionary and set (Topic 3); classes and `__repr__` (Day 13), `__len__` (Day 14); `try` and `except` (Day 10).

## Recall

1. Why is `list.insert(0, x)` O(n) while `list.append(x)` is O(1) amortized?
2. In a fixed-size sliding window, what two updates happen every time the window moves one step?
3. What does `__repr__` control in a class?

<details>
<summary>Answers</summary>

1. `insert(0, x)` must shift every item one slot to the right to make room at the front. `append()` writes into a spare slot at the end and only rarely copies the list (Topic 1).
2. Add the item that enters on the right and remove the item that leaves on the left (Topic 4).
3. The text Python shows for an object, for example when you print it in a list or type its name in the shell (Day 13).

</details>

---

## 1. What Is a Stack?

Think of a pile of plates in a canteen. Clean plates go on **top**. When you need a plate, you take it from the **top**. The plate at the bottom was put there first and will be taken last. This rule is called **last in, first out**, or **LIFO**.

![Two stacks. On the left, a pile of plates: a plate is pushed onto the top and popped from the top. On the right, an undo history with type Hello at the bottom, then make bold, then insert image on top; pressing undo pops insert image first.](images/plates-undo.svg)

The undo button in a text editor works the same way. Every change you make is pushed onto an undo stack. Pressing undo pops the most recent change and reverses it. Press it again and you get the change before that. You never undo a change from the middle of the history.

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

A stack has only three main operations, and all of them are O(1): **push** puts an item on top, **pop** removes the top item, and **peek** looks at the top item without removing it. You cannot reach into the middle. That limit is the point: it makes the stack simple, fast and hard to misuse.

---

## 2. A Stack in Python: append and pop

A Python list is already a good stack, as long as you only work at its **end**. The end of the list is the top of the stack.

![Six snapshots of a list used as a stack. Push red, push blue and push green each add on top. Peek reads green without removing it. Pop removes green, then the next pop removes blue, leaving only red. Only the top ever changes.](images/push-pop-frames.svg)

| Stack operation | Python | Cost |
|---|---|---|
| push | `stack.append(x)` | O(1) amortized |
| pop | `stack.pop()` | O(1) |
| peek | `stack[-1]` | O(1) |
| is it empty? | `not stack` | O(1) |
| size | `len(stack)` | O(1) |

```python
plates = []
for colour in ("red", "blue", "green"):
    plates.append(colour)                      # push
    print("push", colour, plates)
print("top:", plates[-1])                      # peek
while plates:                                  # stop when the stack is empty
    print("pop", plates.pop(), plates)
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

Popping or peeking at an empty stack is an error called **underflow**. Always check `if stack:` first, or catch the error:

```python
try:
    plates.pop()
except IndexError as err:
    print("IndexError:", err)
```

Output:

```
IndexError: pop from empty list
```

---

## 3. What Is a Queue?

At a railway ticket counter, people join the line at the **back** and are served from the **front**. The first person to arrive is the first to leave. This rule is called **first in, first out**, or **FIFO**. Nobody jumps the line.

![A ticket line. Person 1 is at the front, next to the counter, and is served first. Persons 2 to 5 wait behind, and a new person 6 joins at the back. Below, a print queue: report.pdf is next to the printer and prints first, then photo.png, then ticket.pdf.](images/ticket-line.svg)

A printer works the same way. When three people press Print, the jobs wait in a print queue and come out in the order they were sent. Adding at the back is called **enqueue**, and removing from the front is called **dequeue**.

A list can act as a queue if you add with `append()` and remove with `pop(0)`:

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

The answers are correct, but this code hides a slow step. The next section shows why, and what to use instead.

---

## 4. Why list.pop(0) Is Slow

A list stores its items side by side in memory, starting at slot 0. When you remove slot 0, the list cannot leave a hole at the front, so it moves every other item one slot to the left. With `n` items that is `n - 1` moves. One `pop(0)` is O(n), so emptying a queue of `n` items this way is O(n^2). `insert(0, x)` has the same problem in the other direction.

![A list holds A to F. list.pop(0) removes A, and then B, C, D, E and F must each move one slot to the left: 5 moves, O(n). A deque's popleft() removes A and only moves its front marker to B: no items move, O(1).](images/pop0-shift.svg)

It is like a ticket line where, every time the first person is served, everybody else has to take one step forward. Fine for five people, slow for five thousand.

```python
import time
from collections import deque

n = 8_000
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

Output (your times will differ, but the gap will be large):

```
list.pop(0):       64.2 ms
deque.popleft():    0.4 ms
```

Double `n` and the list time roughly quadruples, while the deque time only doubles.

### deque: fast at both ends

`collections.deque`, pronounced "deck", is a **double-ended queue**. It stores items in small blocks linked together, so adding or removing at **either** end is O(1) and never shifts anything. Use it whenever you need a queue.

![A deque holding A, B, C, D. On the left end, appendleft adds and popleft removes; on the right end, append adds and pop removes; all four are O(1). Below, a deque with maxlen 3: adding City Lights on the right pushes the oldest song, Intro, off the left end.](images/deque-ends.svg)

```python
from collections import deque

d = deque(["B", "C"])
d.append("D")                        # add on the right
d.appendleft("A")                    # add on the left
print(d)
print(d.popleft(), d.pop())          # remove from the left, then the right
print(d)
print(d[0], d[-1], len(d))           # peek at both ends
```

Output:

```
deque(['A', 'B', 'C', 'D'])
A D
deque(['B', 'C'])
B C 2
```

A deque with `maxlen` keeps only the newest items. When it is full, adding on the right silently drops the oldest item on the left. This is perfect for "recently played" lists and the last few log lines.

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

One warning: reading or changing an item in the **middle** of a deque, such as `d[5000]`, is O(n). A deque is fast at the ends only. If you need fast access by index, use a list.

---

## 5. Building a Stack Class and a Queue Class

In an interview you may be asked to write a stack or a queue as a class. Wrapping the list or deque in a class gives the operations clear names and lets you raise a helpful error when someone pops from an empty structure. The underscore in `_items` tells other programmers "use the methods, not this list".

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

Every method is O(1) (`push` is O(1) amortized, like `append()`). The space is O(n) for `n` stored items.

---

## 6. Valid Brackets

A code editor colours a closing bracket red when it does not match. How does it know? Read the text left to right. Push every **opening** bracket onto a stack. When a **closing** bracket arrives, it must match the opening bracket on top of the stack, because the most recently opened bracket must close first. At the end, the stack must be empty, or some bracket was never closed.

![Checking {[()]} one character at a time. The three opening brackets are pushed. Then ) pops its match (, ] pops [, and } pops {. The stack is empty at the end, so the text is valid. In (] the ] meets ( on top: the wrong kind, so it is not valid.](images/bracket-frames.svg)

```python
def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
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

Time O(n), one pass. Space O(n) in the worst case, when every character is an opening bracket. The three ways to fail are the three test cases: the wrong kind of closing bracket, a closing bracket with nothing open, and brackets left open at the end. JSON and HTML checkers use the same idea, with tags instead of brackets.

---

## 7. Evaluate Reverse Polish Notation

In **reverse Polish notation** (RPN), the operator comes **after** its two numbers: `3 4 +` means `3 + 4`. It needs no brackets: `(3 + 4) * 2` becomes `3 4 + 2 *`. Old engineering calculators used it, and Python itself runs your code this way: the interpreter pushes values onto a stack and each operator pops two values and pushes the result.

![Evaluating 3 4 + 2 * with a stack. 3 is pushed, then 4. The plus pops 4 and 3 and pushes 7. 2 is pushed. The times sign pops 2 and 7 and pushes 14, the answer.](images/rpn-frames.svg)

The rule is short. A number is pushed. An operator pops two numbers, combines them and pushes the answer. At the end, one number is left: the result.

```python
def eval_rpn(tokens):
    stack = []
    for tok in tokens:
        if tok in ("+", "-", "*", "/"):
            b = stack.pop()          # the top is the RIGHT-hand number
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))     # divide, then cut toward zero
        else:
            stack.append(int(tok))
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

Watch the order: the **first** pop is the right-hand number. `"7 2 -"` must give `7 - 2 = 5`, not `2 - 7`. Time O(n), space O(n). Interviewers like the follow-up "what if the input is invalid?": an operator with fewer than two numbers on the stack, or more than one number left at the end.

---

## 8. Min Stack

A trading app lets you explore price changes and undo them, and it must always show the lowest price in the current history. Build a stack that answers `get_min()` in O(1), not by scanning everything.

![A min stack after pushing 5, 3, 7, 2 and 8. Each entry stores the value and the smallest value so far: 5 with 5, 3 with 3, 7 with 3, 2 with 2, 8 with 2. After two pops remove 8 and 2, the top entry is 7 with minimum 3, so get_min() returns 3 at once.](images/min-stack.svg)

The trick is to store, next to every item, **the smallest value at the moment it was pushed**. When you pop, the smallest value of the items below is already saved with them, so nothing needs recomputing.

```python
class MinStack:
    def __init__(self):
        self._items = []                         # (value, smallest so far)

    def push(self, x):
        smallest = min(x, self._items[-1][1]) if self._items else x
        self._items.append((x, smallest))

    def pop(self):
        return self._items.pop()[0]

    def top(self):
        return self._items[-1][0]

    def get_min(self):
        return self._items[-1][1]

prices = MinStack()
for p in (5, 3, 7, 2, 8):
    prices.push(p)
    print("push", p, "min", prices.get_min())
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

Every operation is O(1). The extra space is O(n), one saved minimum per item. Keeping a separate variable `self.min` does **not** work: after popping the minimum, you would not know the next smallest without a scan.

---

## 9. Browser Back and Forward With Two Stacks

A web browser has a Back button and a Forward button. Both are stacks. When you visit a new page, the current page is pushed onto the **back** stack. Pressing Back pushes the current page onto the **forward** stack and pops the back stack. Pressing Forward does the opposite. Visiting a brand-new page clears the forward stack, because that future no longer exists.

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
        self.forward_stack.clear()           # a new visit wipes the forward history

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

b = Browser("home")
for url in ("news", "sport", "scores"):
    b.visit(url)
print(b.back(), b.back())
print(b.forward())
b.visit("weather")
print(b.forward())
print(b.back_stack, b.current, b.forward_stack)
```

Output:

```
sport news
sport
weather
['home', 'news', 'sport'] weather []
```

Every button press is O(1). The same two-stack design gives undo and redo in any editor: undo moves an action from the undo stack to the redo stack, redo moves it back, and a new action clears the redo stack.

---

## 10. A Queue Made From Two Stacks

A classic interview question: build a queue using only stacks. One stack cannot do it, because it returns the newest item. But pouring one stack into another **reverses** the order, and reversing a LIFO order gives FIFO.

![A queue built from two stacks. New items A, B and C are pushed onto the inbox, with C on top. When the outbox is empty, the inbox is poured into it, which reverses the order: now A is on top of the outbox and leaves first, just like a queue.](images/two-stack-queue.svg)

Use an **inbox** stack for new items and an **outbox** stack for leaving items. Enqueue pushes onto the inbox. Dequeue pops from the outbox. Only when the outbox is empty, pour the whole inbox into it.

```python
class TwoStackQueue:
    def __init__(self):
        self.inbox = []                  # new items are pushed here
        self.outbox = []                 # items leave from here

    def enqueue(self, x):
        self.inbox.append(x)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:            # pour: the oldest item ends on top
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()

q = TwoStackQueue()
for order in ("A", "B", "C"):
    q.enqueue(order)
print(q.dequeue())
q.enqueue("D")
print(q.inbox, q.outbox)
print(q.dequeue(), q.dequeue(), q.dequeue())
```

Output:

```
A
['D'] ['C', 'B']
B C D
```

One `dequeue()` may pour `n` items, which is O(n). But every item is poured **at most once** in its life: it is pushed onto the inbox once, moved once, and popped from the outbox once. So `n` operations cost O(n) in total, and each one is **amortized O(1)**, the same idea as `list.append()` in Topic 1.

---

## 11. Monotonic Stack: Next Greater Element

People stand in a line, all facing right. Each person wants to know: who is the first person to my right who is taller than me? Checking everyone to the right for every person is O(n^2).

![Six people of heights 2, 1, 5, 3, 4 and 6 stand in a line facing right. An arrow goes from each person to the first taller person on their right: 2 and 1 both see 5, 5 sees 6, 3 sees 4, and 4 sees 6. The person of height 6 sees nobody taller, so the answer is -1.](images/people-line.svg)

A **monotonic stack** answers it in one pass. Walk left to right and keep a stack of people who are **still waiting** for a taller person. Their heights on the stack never go up from bottom to top (that is what "monotonic" means: always moving in one direction). When a new person arrives, everyone on the stack who is shorter has found their answer: pop them all and record the new person. Then push the new person, who now waits too.

```python
def next_greater(nums):
    answer = [-1] * len(nums)            # -1 means nobody taller
    stack = []                           # indexes still waiting
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            answer[stack.pop()] = x      # x is the first bigger number for them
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

Watch the stack change. It stores indexes, but here we print the heights so they are easier to read:

![The monotonic stack for 2, 1, 5, 3, 4, 6, one row per number. The stack keeps heights that go down from bottom to top. 2 and 1 are pushed. 5 pops 1 and 2, which get the answer 5. 3 is pushed. 4 pops 3. 6 pops 4 and 5. 6 is never popped, so its answer is -1.](images/next-greater-frames.svg)

```python
stack = []
for i, x in enumerate(heights):
    popped = []
    while stack and heights[stack[-1]] < x:
        popped.append(heights[stack.pop()])
    stack.append(i)
    print(f"see {x}: pop {popped}, stack {[heights[j] for j in stack]}")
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

Each index is pushed once and popped at most once, so the total work is O(n) even with the `while` inside the `for`. Space O(n) for the stack. Whenever a problem says "the next bigger", "the next smaller", "the previous bigger" or "how many days until", think monotonic stack.

### Daily temperatures

A weather app shows, for each day, how many days you must wait for a warmer day. This is next greater element, but the answer is the **distance** between the two indexes, not the value.

![Eight daily temperatures: 23, 24, 25, 21, 19, 22, 26 and 23. Arrows jump from each day to its next warmer day: day 2 at 25 waits 4 days for 26, day 3 at 21 waits 2 days for 22, and most other days wait 1. The last two days have no warmer day, so they wait 0.](images/warmer-days.svg)

```python
def days_until_warmer(temps):
    wait = [0] * len(temps)              # 0 means no warmer day ahead
    stack = []                           # days still waiting
    for day, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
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

Day 2 is 25 degrees, and the first warmer day is day 6 at 26 degrees, so day 2 waits 4 days. Time O(n), space O(n). The same stack also solves "stock span" (how many days in a row the price was lower or equal) and the largest rectangle in a bar chart.

---

## 12. Sliding Window Maximum With a Monotonic Deque

Topic 4 kept a running **sum** of a sliding window. A running **maximum** is harder: when the biggest item leaves the window, what is the new biggest? Rescanning the window costs O(k) per step.

![The window maximum of 1, 3, -1, -3, 5, 3, 6, 7 with a window of 3. Each row shows the window and the deque, whose values go down from front to back. The front of the deque is always the window maximum: 3, 3, 5, 5, 6 and 7.](images/window-max-frames.svg)

A **monotonic deque** fixes this. It holds indexes whose values go **down** from front to back, so the front is always the maximum of the window. For each new item:

1. **Pop from the back** every item smaller than or equal to the new one. They are older and smaller, so they can never be the maximum again.
2. **Push** the new index on the back.
3. **Pop from the front** if that index has slid out of the window.
4. The **front** is the window's maximum.

A share price chart that shows "the highest price of the last 3 days" works exactly like this.

```python
def window_max(nums, k):
    dq = deque()                         # indexes, values decreasing front to back
    result = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()                     # smaller and older: never the max again
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()                 # the front has left the window
        if i >= k - 1:
            result.append(nums[dq[0]])   # the front is the maximum
    return result

prices = [1, 3, -1, -3, 5, 3, 6, 7]
print(window_max(prices, 3))
```

Output:

```
[3, 3, 5, 5, 6, 7]
```

Every index enters the deque once and leaves once, from the back or the front, so the time is O(n), not O(n x k). The deque holds at most `k` indexes: O(k) space. This is the reason the deque is worth learning: it is a queue and a stack at the same time.

---

## 13. Breadth-First Search Preview With a Queue

A social app wants to show how far each person is from you: friends are 1 step away, friends of friends are 2 steps, and so on. Explore the network **level by level**: first everyone 1 step away, then everyone 2 steps away. A queue gives exactly that order, because people found earlier are explored earlier. This is **breadth-first search** (BFS), and Topic 12 covers it fully.

![A friend network explored from Asha with a queue. Ben and Chen are 1 step away, Dev and Eva 2 steps, and Farah 3 steps. The queue column shows the order: Asha; then Ben, Chen; then Chen, Dev; then Dev, Eva; then Eva, Farah; then Farah; then empty.](images/bfs-levels.svg)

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
        person = queue.popleft()                   # oldest discovery first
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

Each person enters the queue once and each friendship is looked at twice, once from each side, so BFS is O(people + friendships). The `distance` dictionary doubles as the "seen" set, which stops the search from going round in circles. Swap the queue for a stack and you get **depth-first search** (DFS), which dives down one path as deep as it goes before trying the next.

---

## 14. The Function Call Stack

Every time a function is called, Python pushes a **stack frame** onto the **call stack**: the function's local variables and the place to return to. When the function returns, its frame is popped. So the last function to start is always the first to finish: LIFO.

![The call stack over time. make_tea starts, then calls boil_water, which calls fill_kettle, so three frames are stacked with fill_kettle on top. fill_kettle finishes first and its frame is popped, then boil_water, then make_tea: the last call to start is the first to finish.](images/call-frames.svg)

```python
def make_tea(depth=0):
    print("  " * depth + "start make_tea")
    boil_water(depth + 1)
    print("  " * depth + "end make_tea")

def boil_water(depth):
    print("  " * depth + "start boil_water")
    fill_kettle(depth + 1)
    print("  " * depth + "end boil_water")

def fill_kettle(depth):
    print("  " * depth + "start fill_kettle")
    print("  " * depth + "end fill_kettle")

make_tea()
```

Output:

```
start make_tea
  start boil_water
    start fill_kettle
    end fill_kettle
  end boil_water
end make_tea
```

Recursion uses the same stack: each recursive call is one more frame, which is why deep recursion raises `RecursionError` after about 1,000 calls (Topic 1). Any recursive function can be rewritten with your **own** stack in a loop, which has no such limit. Here is the sum of a nested list, first recursive and then with an explicit stack:

```python
def total_recursive(items):
    total = 0
    for x in items:
        total += total_recursive(x) if isinstance(x, list) else x
    return total

def total_with_stack(items):
    total = 0
    stack = [items]                      # lists still to open
    while stack:
        current = stack.pop()
        for x in current:
            if isinstance(x, list):
                stack.append(x)          # open it later
            else:
                total += x
    return total

nested = [1, [2, 3, [4]], [5], 6]
print(total_recursive(nested), total_with_stack(nested))
```

Output:

```
21 21
```

Both are O(n) time for `n` numbers in total. The recursive version uses call-stack space for the depth of nesting. The loop version keeps the lists it has not opened yet in its own `stack` list, which never holds more than the number of inner lists. Topic 7 builds on this when it teaches recursion and backtracking.

---

## 15. Big O of Stack and Queue Operations

| Operation | list as a stack | list as a queue | `deque` |
|---|---|---|---|
| Add at the end: `append(x)` | O(1) amortized | O(1) amortized | O(1) |
| Remove from the end: `pop()` | O(1) | not used | O(1) |
| Add at the front: `insert(0, x)` / `appendleft(x)` | not used | **O(n)** | O(1) |
| Remove from the front: `pop(0)` / `popleft()` | not used | **O(n)** | O(1) |
| Peek at either end: `[0]`, `[-1]` | O(1) | O(1) | O(1) |
| Read the middle: `[i]` | O(1) | O(1) | **O(n)** |
| Length: `len()` | O(1) | O(1) | O(1) |
| Search: `x in ...` | O(n) | O(n) | O(n) |

And the patterns in this topic:

| Problem | Structure | Time | Space |
|---|---|---|---|
| Valid brackets | stack | O(n) | O(n) |
| Reverse Polish notation | stack | O(n) | O(n) |
| Min stack | stack of pairs | O(1) per operation | O(n) |
| Browser back and forward | two stacks | O(1) per click | O(pages) |
| Queue from two stacks | two stacks | O(1) amortized | O(n) |
| Next greater, daily temperatures | monotonic stack | O(n) | O(n) |
| Sliding window maximum | monotonic deque | O(n) | O(k) |
| Level-by-level search | queue | O(people + links) | O(people) |

---

## 16. Stacks and Queues in Real Software

| Feature | Structure | How it is used |
|---|---|---|
| Undo and redo in an editor | two stacks | undo pops the last action and pushes it onto redo |
| Browser Back and Forward | two stacks | each visit pushes the old page |
| Running any program | call stack | every function call pushes a frame |
| Checking code, JSON or HTML | stack | opening brackets and tags wait for their match |
| Calculators and compilers | stack | expressions are evaluated in reverse Polish (postfix) order |
| Printer and download queues | queue | jobs are handled in the order they arrive |
| Web servers and message brokers | queue | requests wait in line for a free worker |
| Food delivery and taxi apps | queue | orders wait for the next driver |
| "Recently played", last 100 log lines | `deque(maxlen=n)` | old items fall off the front |
| Maps and social networks | queue (BFS) | shortest number of hops between two places or people |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `stack.pop()` on an empty list | `IndexError: pop from empty list` | nothing left to pop: underflow | check `if stack:` first |
| `stack[-1]` on an empty list | `IndexError: list index out of range` | peeking at an empty stack | check `if stack:` first |
| `queue.pop(0)` in a loop | slow: O(n^2) overall | every `pop(0)` shifts all items left | `deque` with `popleft()` |
| `return True` at the end of the bracket check | `"(("` is reported as valid | brackets left open were never checked | `return not stack` |
| `a = stack.pop()` then `b = stack.pop()` for `a - b` | wrong answer: `7 2 -` gives `-5` | the first pop is the right-hand number | pop `b` first, then `a` |
| `int(-7 // 2)` in RPN | `-4` instead of `-3` | `//` rounds down, not toward zero | `int(a / b)` |
| `for x in dq: dq.append(...)` | `RuntimeError: deque mutated during iteration` | changing a deque while looping over it | loop with `while dq:` and `popleft()` |
| `self.min = x` only in a min stack | wrong minimum after popping it | the old minimum is lost | store the minimum with every item |
| `import queue` for a simple queue | slow and complex | `queue.Queue` is made for threads, with locking | `collections.deque` |

---

## Summary

```python
# Stack: LIFO. A list, working only at the end.
stack = []
stack.append(x)       # push      O(1) amortized
stack.pop()           # pop       O(1)
stack[-1]             # peek      O(1)
if stack: ...         # not empty

# Queue: FIFO. Never list.pop(0): it is O(n).
from collections import deque
q = deque()
q.append(x)           # enqueue   O(1)
q.popleft()           # dequeue   O(1)
q.appendleft(x); q.pop()          # the other end, also O(1)
deque(maxlen=3)       # keeps only the newest 3

# Brackets: push openers; a closer must match the top; end with an empty stack.
# RPN: number -> push; operator -> b = pop(), a = pop(), push(a op b).
# Min stack: push (value, min so far).
# Two stacks: back/forward, undo/redo, queue (pour inbox into outbox when empty).
# Monotonic stack: while stack and nums[stack[-1]] < x: answer[stack.pop()] = x
# Monotonic deque: pop smaller from the back, old from the front; front = max.
# BFS: queue + seen set, level by level. DFS: the same with a stack.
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

**4.** In the queue made from two stacks, one `dequeue()` can take O(n) time. Why is it still called O(1) amortized?

**5.** Which structure solves "for each day, how many days until a higher share price?" in O(n), and what does it store?

<details>
<summary>Answers</summary>

1. Only `1`. After the pushes the stack is `[1, 2, 3]`. Pop removes 3. Push 4 gives `[1, 2, 4]`. Two pops remove 4 and 2.
2. Removing from the front of a list with `pop(0)` shifts every other item, so it is O(n). A deque's `popleft()` is O(1) because it never shifts items.
3. `False True`. In `"{[}]"` the `}` arrives while `[` is on top of the stack, so the kinds do not match.
4. Each item is moved from the inbox to the outbox at most once in its life. Over `n` operations the total work is O(n), so the average cost per operation is O(1), even though a single pour can be slow.
5. A monotonic stack of day indexes whose prices go down from bottom to top. When a higher price arrives, every lower day on top is popped and its answer is the difference between the two indexes.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
