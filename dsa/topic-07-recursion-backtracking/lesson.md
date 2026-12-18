# Topic 7: Recursion and Backtracking

Open a Russian nesting doll and you find a smaller doll inside. Open that one and there is a smaller one again, until you reach a tiny doll that does not open. **Recursion** solves problems the same way: a function solves a big problem by calling itself on a smaller copy of the same problem, until the problem is so small that the answer is obvious. **Backtracking** builds on recursion to search through choices, like finding your way out of a maze: walk down a path, and if it hits a dead end, step back and try the next path. This topic teaches you to write recursive functions with confidence, to draw the call stack and the recursion tree, and to use one backtracking template to solve the classic interview problems: subsets, permutations, combinations, combination sum, N-Queens and word search. Trees (Topic 10), graphs (Topic 12) and dynamic programming (Topic 13) all build on this topic.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Write a recursive function with a correct base case and recursive case
- Draw the call stack of a recursive function, frame by frame
- Draw a recursion tree and explain why naive Fibonacci is slow
- Write recursive solutions for strings, fast power and the Tower of Hanoi
- Explain the recursion depth limit and when to use a loop instead
- Use the choose, explore, un-choose template for backtracking
- Generate all subsets, permutations and combinations of a list
- Solve combination sum, N-Queens and word search with pruning
- Estimate the time and space complexity of a recursive function as branches to the power of depth

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Recursion** | A function solving a problem by calling itself on a smaller version of the same problem | `factorial(n)` calls `factorial(n - 1)` |
| **Base case** | The smallest input, answered directly without another call. It stops the recursion | `if n == 0: return 1` |
| **Recursive case** | The part that calls the function again on a smaller input | `return n * factorial(n - 1)` |
| **Call stack** | The stack of function calls that have started but not finished yet | `f(3)` waiting for `f(2)` |
| **Stack frame** | One entry on the call stack: a call's local variables and where to return to | the frame of `f(2)` with `n = 2` |
| **Recursion depth** | How many frames are on the stack at the deepest point | `countdown(500)` reaches depth 501 |
| **`RecursionError`** | The error Python raises when the depth passes its limit, about 1,000 | a missing base case |
| **Recursion tree** | A drawing of every call as a node, with its own calls as children | the tree of `fib(5)` |
| **Root and leaf** | The root is the first call at the top of a recursion tree; a leaf is a call that makes no further calls | `fib(5)` is the root, `fib(1)` a leaf |
| **Palindrome** | A word that reads the same forwards and backwards | `"racecar"` |
| **Memoisation** | Remembering the answer to each call so it is never computed twice | `@lru_cache` |
| **Divide and conquer** | Splitting a problem into smaller parts, solving each recursively, and combining the answers | fast power, merge sort |
| **Backtracking** | Building a solution one choice at a time and undoing a choice when it leads nowhere | solving a maze |
| **Choose, explore, un-choose** | The three steps of every backtracking loop | `append`, recurse, `pop` |
| **Decision tree** | The tree of all choices a backtracking search can make | take or skip each item |
| **Subset** | Any selection of items where order does not matter, including none of them | `[1, 3]` from `[1, 2, 3]` |
| **Permutation** | An ordering of all the items | `[2, 1, 3]` |
| **Combination** | A selection of exactly k items where order does not matter | 2 players out of 4 |
| **Pruning** | Skipping a branch of the search as soon as it is clear it cannot lead to an answer | stop when the total is too big |
| **Branching factor** | How many recursive calls each call makes | 2 for subsets |

Terms used from earlier: scope (Day 8); nested functions and the `global` and `nonlocal` statements (Day 9); decorators (Day 17); copying a list with `[:]` (Day 5); the call stack and O(n) stack space (Topic 1, Section 12); a stack is last in, first out (Topic 5); reversing a linked list with recursion (Topic 6).

## Recall

1. A stack is "last in, first out". What does that mean?
2. In Topic 1, why does a recursive `factorial(n)` use O(n) space even though it creates no list?
3. Inside a nested function, what does `nonlocal count` let you do?

<details>
<summary>Answers</summary>

1. The item added most recently is the first one removed, like a pile of plates: you put plates on top and take them from the top (Topic 5).
2. Every call that has not finished keeps a frame on the call stack. `factorial(n)` waits for `factorial(n - 1)`, and so on, so n frames are on the stack at once (Topic 1).
3. It lets the nested function change the variable `count` of the enclosing function, instead of creating a new local variable (Day 9).

</details>

---

## 1. Russian Dolls: What Recursion Is

You are given a set of Russian dolls and asked "how many dolls are there?" You cannot see inside. So you open the outer doll and find a smaller doll. Now the question is the same, just smaller: "how many dolls are inside this one?" You keep opening until you reach the smallest doll, which does not open. That one is easy: it is 1 doll. Then you count back out: 1, plus 1, plus 1, plus 1.

![Four Russian dolls of sizes 4, 3, 2 and 1. Opening each doll reveals a smaller copy: count_dolls(4) calls count_dolls(3), then 2, then 1. The smallest doll does not open; it is the base case and returns 1. On the way back out each doll adds 1, returning 2, 3 and finally 4.](images/rec-dolls.svg)

That is recursion. A recursive function:

1. answers the smallest version of the problem directly (the smallest doll), and
2. answers a bigger version by calling itself on a smaller version, then adding its own small piece of work.

```python
def open_doll(size):
    if size == 1:
        print("Size 1: the smallest doll. It does not open.")
        return
    print(f"Size {size}: open it")
    open_doll(size - 1)              # the same problem, one doll smaller

open_doll(4)
```

Output:

```
Size 4: open it
Size 3: open it
Size 2: open it
Size 1: the smallest doll. It does not open.
```

A recursive function can also return a value that each level builds on:

```python
def count_dolls(size):
    if size == 1:
        return 1                     # the smallest doll counts as one
    return 1 + count_dolls(size - 1) # this doll plus all the dolls inside

print(count_dolls(4))
```

Output:

```
4
```

You could write both with a loop. Recursion shines when the problem has the same shape inside itself: folders inside folders, comments with replies to replies, a family tree, or the menu of a website with submenus. The structure is recursive, so the code that walks it is naturally recursive too.

---

## 2. Base Case and Recursive Case

Every recursive function has two parts. The **base case** is the input so small that you know the answer without calling again. The **recursive case** calls the function on a smaller input. Three rules keep recursion correct:

![count_up(3) calls count_up(2), which calls count_up(1), which calls count_up(0), the base case, which returns at once. On the way back up, count_up(1) prints 1 first, then count_up(2) prints 2, then count_up(3) prints 3.](images/rec-countdown.svg)

1. There is a base case, and it is checked **first**.
2. Every recursive call moves **closer** to the base case: `n - 1`, half the list, one character shorter.
3. You **trust** the recursive call. When you write `countdown(n - 1)`, assume it works for `n - 1`; only think about what this one call must do.

```python
def countdown(n):
    if n == 0:                       # base case
        print("Liftoff")
        return
    print(n)
    countdown(n - 1)                 # recursive case: a smaller problem

countdown(3)
```

Output:

```
3
2
1
Liftoff
```

Where you put the work matters. Code **before** the recursive call runs on the way down, as the calls start. Code **after** the call runs on the way back up, as the calls finish, in reverse order:

```python
def count_up(n):
    if n == 0:
        return
    count_up(n - 1)                  # go all the way down first
    print(n)                         # then print on the way back up

count_up(3)
```

Output:

```
1
2
3
```

`count_up(3)` cannot print 3 until `count_up(2)` has finished, which cannot print 2 until `count_up(1)` has finished. So 1 is printed first. This "work on the way back" idea is used in reversing a linked list (Topic 6), in merge sort (Topic 8) and in tree traversals (Topic 10).

### The Recursion Depth Limit

Each call that has not finished uses a stack frame, and Python allows only about 1,000 of them by default. Going deeper raises `RecursionError`. This protects your computer from a function with a missing or wrong base case, which would otherwise call itself forever.

```python
import sys

print(sys.getrecursionlimit())

def depth(n):
    if n == 0:
        return 0
    return 1 + depth(n - 1)

print(depth(500))
try:
    depth(5000)
except RecursionError:
    print("RecursionError: too deep")
```

Output (the limit may differ on your system):

```
1000
500
RecursionError: too deep
```

In an interview, mention the limit when the input can be large. A function that recurses once per item of a list with 100,000 items will crash in Python, so write it as a loop instead. `sys.setrecursionlimit()` can raise the limit, but very deep recursion can still crash the interpreter, so treat it as a last resort. Recursion is the right tool when the depth stays small: about log n for halving problems, the height of a tree, or the length of a word.

---

## 3. The Call Stack, Frame by Frame

When a function calls another function, Python pauses the caller and remembers where it was. It does this with the **call stack**: each call pushes a **frame** with its local variables on top of the stack, and each return pops the top frame off and hands the result to the frame below. It is the stack of Topic 5: last in, first out.

![Seven snapshots of the call stack for factorial(4), written f. Frames are pushed one at a time: f(4), then f(3), f(2) and f(1) on top. Then they are popped: f(1) returns 1, f(2) returns 2, f(3) returns 6, leaving f(4), which returns 24. The top frame is the one running.](images/rec-factorial-stack.svg)

Watch `factorial(4)`, which computes `4 x 3 x 2 x 1`. The indentation shows how deep the stack is:

```python
def factorial(n, depth=0):
    pad = "    " * depth
    print(f"{pad}factorial({n}) starts")
    if n == 1:
        print(f"{pad}factorial(1) returns 1")
        return 1
    result = n * factorial(n - 1, depth + 1)   # pause here until the call below returns
    print(f"{pad}factorial({n}) returns {result}")
    return result

answer = factorial(4)
```

Output:

```
factorial(4) starts
    factorial(3) starts
        factorial(2) starts
            factorial(1) starts
            factorial(1) returns 1
        factorial(2) returns 2
    factorial(3) returns 6
factorial(4) returns 24
```

Four frames are pushed on the way down. `factorial(1)` is the base case, so it returns at once. Then each frame wakes up in turn, multiplies, and returns. Time O(n): one call per number. Space O(n): n frames on the stack at the deepest point.

Every frame has its **own** `n`. When `factorial(3)` is running, `factorial(4)` still has `n = 4` saved in its frame, untouched. This is why recursion works at all.

### Summing a List

Recursion works on lists too. The sum of a list is its first item plus the sum of the rest. The base case is the empty list, whose sum is 0.

![total([3, 1, 4]) becomes 3 plus total([1, 4]), which becomes 1 plus total([4]), which becomes 4 plus total([]). total([]) is the base case and returns 0. The answers flow back up: 4, then 5, then 8.](images/rec-sum-list.svg)

```python
def total(nums):
    if not nums:                     # base case: an empty list sums to 0
        return 0
    return nums[0] + total(nums[1:]) # first item + the sum of the rest

print(total([3, 1, 4]))
```

Output:

```
8
```

This is correct but slow in a hidden way: `nums[1:]` copies the rest of the list on every call. Copying n - 1, then n - 2 items, and so on, adds up to O(n^2) time and O(n^2) memory. Pass an index instead of slicing, and the cost drops to O(n) time and O(n) stack space:

```python
def total_from(nums, i=0):
    if i == len(nums):               # base case: past the last item
        return 0
    return nums[i] + total_from(nums, i + 1)

print(total_from([3, 1, 4, 1, 5]))
```

Output:

```
14
```

Interviewers notice slices in recursive code. Passing indexes is the habit to build.

---

## 4. Recursion Trees and Repeated Work

Some functions call themselves **more than once**. Then the calls form a tree, called the **recursion tree**. The first call is the **root** at the top of the tree, and a call that makes no further calls (a base case) is a **leaf**. The Fibonacci numbers are the classic example: each number is the sum of the two before it, `0, 1, 1, 2, 3, 5, 8, 13, ...`. Rabbits breeding, plant spirals and many puzzle questions use this sequence.

![The recursion tree of fib(5), written f. f(5) calls f(4) and f(3); every call below 2 is a leaf. f(3) is computed twice and f(2) three times, highlighted. The tree has 15 calls in all, and it roughly doubles with every extra level.](images/rec-fib-tree.svg)

```python
calls = 0

def fib(n):
    global calls
    calls += 1
    if n < 2:                        # base cases: fib(0) = 0 and fib(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)   # two recursive calls

for n in (5, 10, 15, 20):
    calls = 0
    value = fib(n)
    print(f"fib({n}) = {value:>5}   calls: {calls:>6,}")
```

Output:

```
fib(5) =     5   calls:     15
fib(10) =    55   calls:    177
fib(15) =   610   calls:  1,973
fib(20) =  6765   calls: 21,891
```

The code is short and correct, but the number of calls explodes. Each call makes two more calls, so the tree roughly doubles in size with every extra level: the time is about O(2^n). For `fib(50)` it would make tens of billions of calls.

The tree shows why: **the same work is done again and again**. `fib(5)` computes `fib(3)` twice and `fib(2)` three times. The space is only O(n), because the stack holds one path from the root to a leaf at a time, never the whole tree.

### A Preview of Memoisation

The fix is to **remember** each answer the first time you compute it. Then every later call for the same `n` is a quick lookup. This is called **memoisation**. Python gives it to you for free with the `functools.lru_cache` decorator, which stores the results in a dictionary (and drops the least recently used ones when it has a size limit, like the LRU cache of Topic 6).

![fib(5) with memoisation. The calls go straight down the left side: f(5), f(4), f(3), f(2), f(1) and f(0) are each computed once and stored in a memo table. The right-hand calls f(3) and f(2) become instant lookups, shown in green. 9 calls instead of 15; for fib(20), 39 calls instead of 21,891.](images/rec-fib-memo.svg)

```python
from functools import lru_cache

@lru_cache(maxsize=None)            # remember every result
def fib_memo(n):
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)

print(fib_memo(80))
print(fib_memo.cache_info())
```

Output:

```
23416728348467685
CacheInfo(hits=78, misses=81, maxsize=None, currsize=81)
```

Only 81 real computations, one for each `n` from 0 to 80, plus 78 quick lookups. The time drops from O(2^n) to O(n). This idea, recursion plus remembering, is the heart of dynamic programming, and Topic 13 covers it in depth. For now, remember the signal: **if your recursion tree repeats the same calls, memoise it.**

---

## 5. Recursion on Strings

A string is a sequence, so it can be split into "the first character" and "the rest". To reverse a string, reverse the rest and put the first character at the end. To check a **palindrome**, a word that reads the same both ways, compare the outer two characters and then check the inside.

![Checking racecar. The outer letters r and r match, so check aceca. a and a match, so check cec. c and c match, leaving e, one letter, the base case, which is True. For python, p and n differ, so the answer is False at once.](images/rec-palindrome.svg)

```python
def reverse(s):
    if len(s) <= 1:                  # "" and "a" are their own reverse
        return s
    return reverse(s[1:]) + s[0]

def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:                # outer characters differ: stop early
        return False
    return is_palindrome(s[1:-1])    # peel off both ends

print(reverse("stressed"))
print(is_palindrome("racecar"), is_palindrome("rotor"), is_palindrome("python"))
```

Output:

```
desserts
True True False
```

Both versions slice, so they copy the string on every call: O(n^2) time in total. The interview version passes two indexes that move inward, like the two pointers of Topic 4. It is O(n) time and O(n) stack space (a loop would be O(1) space):

```python
def is_pal(s, i=0, j=None):
    if j is None:
        j = len(s) - 1
    if i >= j:                       # pointers met in the middle
        return True
    if s[i] != s[j]:
        return False
    return is_pal(s, i + 1, j - 1)

print(is_pal("level"), is_pal("levels"), is_pal(""))
```

Output:

```
True False True
```

Real-world examples: checking that a mirrored product code reads the same both ways, or that a DNA sequence matches its reverse.

---

## 6. Fast Power by Halving

How do you compute `2^10`? Multiplying 2 by itself ten times takes 10 steps, and `x^1000000` would take a million. There is a much faster way. Notice that `2^10 = 2^5 x 2^5`. You only need `2^5` once, then you square it. And `2^5 = 2^2 x 2^2 x 2`. Each step **halves** the power, so the number of steps is about `log2(n)`. This is **divide and conquer**: split the problem in half, solve the half once, combine.

![power(2, 10) calls power(2, 5), which calls power(2, 2), then power(2, 1), then power(2, 0), the base case, which returns 1. On the way back: 1 times 1 times 2 is 2, 2 times 2 is 4, 4 times 4 times 2 is 32, and 32 times 32 is 1024. Five calls instead of ten multiplications.](images/rec-power.svg)

```python
def power(x, n):
    if n == 0:
        return 1                     # anything to the power 0 is 1
    half = power(x, n // 2)          # solve the half-size problem ONCE
    if n % 2 == 0:
        return half * half
    return half * half * x           # odd power: one extra x

print(power(2, 10), power(3, 5), power(7, 0))

def count_calls(n):
    return 0 if n == 0 else 1 + count_calls(n // 2)

print(count_calls(10), count_calls(1_000_000))
```

Output:

```
1024 243 1
4 20
```

Time O(log n), space O(log n) for the stack. A million becomes 20 steps. The common mistake is writing `power(x, n // 2) * power(x, n // 2)`: two calls instead of one, which brings back all the repeated work and makes it O(n) again.

Python's built-in `pow(x, n, mod)` uses this method. Secure websites rely on it: the encryption behind HTTPS raises huge numbers to huge powers, which is only possible because each step halves the power.

```python
print(pow(3, 200, 1000))             # the last 3 digits of 3^200, computed by halving
```

Output:

```
1
```

---

## 7. The Tower of Hanoi

Three pegs, A, B and C. Peg A holds a tower of disks, the biggest at the bottom. Move the whole tower to peg C. You may move one disk at a time, and you may never put a bigger disk on a smaller one.

![Four snapshots of the Tower of Hanoi with 3 disks. Start: all three disks on peg A. After moves 1 to 3: the two small disks are on peg B, out of the way. After move 4: the biggest disk is on peg C. After moves 5 to 7: the two small disks are back on top of it on peg C.](images/rec-hanoi.svg)

It looks hard, but the recursive idea is short. To move `n` disks from A to C:

1. Move the top `n - 1` disks from A to B, out of the way (a smaller version of the same puzzle).
2. Move the biggest disk from A to C.
3. Move the `n - 1` disks from B onto it at C (the same smaller puzzle again).

Trust the recursion for steps 1 and 3. The base case is 0 disks: do nothing.

```python
def hanoi(n, source, target, spare, moves):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves)    # 1. small disks out of the way
    moves.append((n, source, target))             # 2. the biggest disk
    hanoi(n - 1, spare, target, source, moves)    # 3. small disks back on top

moves = []
hanoi(3, "A", "C", "B", moves)
for disk, a, b in moves:
    print(f"disk {disk}: {a} -> {b}")
print(len(moves), "moves")
```

Output:

```
disk 1: A -> C
disk 2: A -> B
disk 1: C -> B
disk 3: A -> C
disk 1: B -> A
disk 2: B -> C
disk 1: A -> C
7 moves
```

Each call makes two calls on `n - 1` disks, so the number of moves doubles plus one with each disk: `2^n - 1`. For 3 disks that is 7; for 20 disks it is over a million; for 64 disks it would take longer than the age of the universe at one move per second. Time O(2^n), space O(n) for the stack. Hanoi is the textbook example of a problem that recursion makes easy to describe and impossible to speed up.

---

## 8. Backtracking: Try, Step Back, Try Again

You are in a maze. At each junction you pick a path and walk. If you reach a dead end, you walk **back** to the last junction and try a path you have not tried yet. If every path from that junction fails, you walk back further. Eventually you find the exit, or you know there is none. This is **backtracking**: build a solution one choice at a time, and undo the last choice as soon as it leads nowhere.

![A 4 by 4 maze with walls. Starting at S in the top-left corner, the search first goes right along the top row and down into a dead end at row 1, column 3, shown in red. It steps back to S, goes down the left side, then right along the bottom to the exit E, shown in green.](images/rec-maze.svg)

Recursion does the "walking back" for you. When a call returns `False`, you are back in the caller's frame, at the previous junction, with its loop ready to try the next direction.

```python
maze = ["S...",
        ".##.",
        "..##",
        "#..E"]

def solve(maze):
    rows, cols = len(maze), len(maze[0])
    path, visited = [], set()

    def explore(r, c):
        if not (0 <= r < rows and 0 <= c < cols):
            return False                     # off the map
        if maze[r][c] == "#" or (r, c) in visited:
            return False                     # a wall, or a cell already tried
        visited.add((r, c))
        path.append((r, c))                  # choose: step into this cell
        if maze[r][c] == "E":
            return True                      # the exit
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):   # right, down, left, up
            if explore(r + dr, c + dc):      # explore
                return True
        path.pop()                           # un-choose: a dead end, step back
        print("dead end at", (r, c), "- step back")
        return False

    explore(0, 0)
    return path

print(solve(maze))
```

Output:

```
dead end at (1, 3) - step back
dead end at (0, 3) - step back
dead end at (0, 2) - step back
dead end at (0, 1) - step back
[(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (3, 3)]
```

The search first runs along the top row, because "right" is tried first. It reaches a dead end at `(1, 3)` and steps back four times, all the way to the start. Then it tries "down" and finds the exit. The `path` list always holds exactly the route from the start to the current cell, because every `append` is matched by a `pop` when that cell fails.

Here `visited` is never undone: a cell that failed once will fail again, so remembering it saves time. In the problems that follow, the "used" marks **are** undone, because the same item may be needed again on a different path.

### The Backtracking Template

Almost every backtracking problem fits one template. The state is the partial solution you are building. At each call you either record a complete solution, or loop over the possible next choices.

![The backtracking template as a flow chart. Call backtrack(state). If the state is complete, record a copy and return. If not, for each choice: 1, choose by appending it; 2, explore by calling backtrack again; 3, un-choose by popping it; then move on to the next choice.](images/rec-template.svg)

```python
def backtrack(state):
    if is_complete(state):
        record(state)                # save a COPY of the solution
        return
    for choice in choices(state):
        if not is_valid(choice, state):
            continue                 # prune: skip choices that cannot work
        make(choice, state)          # 1. choose
        backtrack(state)             # 2. explore
        undo(choice, state)          # 3. un-choose
```

To solve a new problem, answer four questions: what is the state, when is it complete, what are the choices at each step, and which choices are invalid. The next four sections answer them for subsets, permutations, combinations and combination sum.

---

## 9. Subsets

You are ordering a pizza and can add any of three toppings: cheese, olives and basil. How many different pizzas are possible? For each topping you make one yes-or-no decision: take it or skip it. Three decisions with two options each give `2 x 2 x 2 = 8` pizzas, including the plain one with no toppings. Each pizza is a **subset** of the toppings.

![The decision tree for subsets of cheese, olives and basil, written C, O and B. At each level the left branch takes the item and the right branch skips it. The 8 leaves are the 8 subsets: COB, CO, CB, C, OB, O, B and the empty set.](images/rec-subsets.svg)

The **decision tree**, the tree of every choice the search can make, has one level per item. At level `i`, the left branch takes item `i` and the right branch skips it. Every leaf, after all decisions, is one subset.

```python
def subsets(items):
    result, current = [], []

    def explore(i):
        if i == len(items):              # decided for every item
            result.append(current[:])    # record a COPY
            return
        current.append(items[i])         # choice 1: take items[i]
        explore(i + 1)
        current.pop()                    # undo the choice
        explore(i + 1)                   # choice 2: skip items[i]

    explore(0)
    return result

for pizza in subsets(["cheese", "olives", "basil"]):
    print(pizza)
print(len(subsets(list(range(10)))))
```

Output:

```
['cheese', 'olives', 'basil']
['cheese', 'olives']
['cheese', 'basil']
['cheese']
['olives', 'basil']
['olives']
['basil']
[]
1024
```

Why `current[:]` and not `current`? There is only **one** `current` list, and it keeps changing as the search goes on. Appending `current` itself would store eight references to the same list, which is empty at the end. `current[:]` saves a snapshot (Day 5).

Time O(n x 2^n): there are 2^n subsets and copying each takes up to n steps. Space O(n) for the stack and `current`, plus the output. Ten items give 1,024 subsets; twenty give over a million. That is why problems that ask for "all subsets" have small inputs, `n <= 20` (Topic 1, Section 14).

Real-world examples: every possible set of features to switch on in a test, every group of items that fits a budget, every set of friends to invite.

---

## 10. Permutations

Three friends, A, B and C, line up for a photo. How many different orders are possible? Anyone can stand first (3 choices), then anyone of the two left (2 choices), then the last one (1 choice): `3 x 2 x 1 = 6`. Each order is a **permutation**. With `n` people there are `n!` (n factorial) orders.

![The decision tree for ordering A, B and C. The first level chooses who stands first: A, B or C. The second level chooses from the two people left, and the third level takes the last one. The 6 leaves are ABC, ACB, BAC, BCA, CAB and CBA.](images/rec-perms.svg)

In the decision tree, level 1 chooses who stands first, level 2 chooses who stands second from the people not yet used, and so on. A `used` list marks who is already in the line, and the mark is undone when you step back.

```python
def permutations(items):
    result, current = [], []
    used = [False] * len(items)

    def explore():
        if len(current) == len(items):   # everyone is placed
            result.append(current[:])
            return
        for i, item in enumerate(items):
            if used[i]:
                continue                 # already in the line
            used[i] = True
            current.append(item)         # choose
            explore()                    # explore
            current.pop()                # un-choose
            used[i] = False

    explore()
    return result

for order in permutations(["A", "B", "C"]):
    print("".join(order))
print(len(permutations(list(range(6)))))
```

Output:

```
ABC
ACB
BAC
BCA
CAB
CBA
720
```

Time O(n x n!): n! orders, each copied in O(n). Space O(n). `n!` grows even faster than `2^n`: 10 items have 3,628,800 orders. Interview inputs for permutations are tiny, `n <= 10`.

Python's `itertools.permutations` produces the same orders. In an interview, write the backtracking version first, then mention the library.

Real-world examples: the orders in which a delivery driver could visit four shops, the possible seatings at a dinner table, and brute-force checking of every route in small route-planning problems.

---

## 11. Combinations

A coach must pick a team of 2 players from Asha, Ben, Chen and Dev. Order does not matter: "Asha and Ben" is the same team as "Ben and Asha". These selections are **combinations**. To avoid counting a team twice, only ever pick players that come **after** the last one picked. A `start` index enforces this.

![The decision tree for teams of 2 from Asha, Ben, Chen and Dev, written A, B, C and D. After picking a player, only later players can be added: A pairs with B, C or D; B with C or D; C with D; D has nobody after it, a dead end. The 6 teams are AB, AC, AD, BC, BD and CD.](images/rec-combos.svg)

```python
def combinations(items, k):
    result, current = [], []

    def explore(start):
        if len(current) == k:            # the team is full
            result.append(current[:])
            return
        for i in range(start, len(items)):
            current.append(items[i])     # choose
            explore(i + 1)               # only players after i
            current.pop()                # un-choose

    explore(0)
    return result

for team in combinations(["Asha", "Ben", "Chen", "Dev"], 2):
    print(" + ".join(team))
```

Output:

```
Asha + Ben
Asha + Chen
Asha + Dev
Ben + Chen
Ben + Dev
Chen + Dev
```

There are `C(n, k) = n! / (k! (n - k)!)` combinations: here `C(4, 2) = 6`. Time O(k x C(n, k)), space O(k). The only difference from permutations is the `start` index instead of a `used` list. That one change turns "orders" into "selections".

### Combination Sum

A shop sells snacks priced 2, 3 and 5 coins. You have exactly 7 coins and want to spend all of them. You may buy the same snack more than once. Which baskets work? This is **combination sum**, one of the most asked backtracking problems.

![The search tree for spending exactly 7 with prices 2, 3 and 5. Each node shows the money left. Starting from 7, buying 2 leaves 5, 3 leaves 4, 5 leaves 2. Branches that reach 0 are answers, shown in green: 2, 2, 3 and 2, 5. Branches that go below 0, or reach 1 where every price is too big, are dead ends, shown in red.](images/rec-combo-sum.svg)

The state is the basket so far and the money **remaining**. The base cases: remaining is 0, so record the basket; remaining is below 0, so this branch overshot and is a dead end. To allow repeats, the recursive call passes `i`, not `i + 1`: the same snack may be chosen again, but never an earlier one, so no basket is found twice in a different order.

```python
def combination_sum(prices, target):
    result, basket = [], []

    def explore(start, remaining):
        if remaining == 0:
            result.append(basket[:])     # spent exactly the target
            return
        if remaining < 0:
            return                       # overshot: dead end
        for i in range(start, len(prices)):
            basket.append(prices[i])
            explore(i, remaining - prices[i])   # i again: repeats allowed
            basket.pop()

    explore(0, target)
    return result

print(combination_sum([2, 3, 5], 7))
print(combination_sum([2, 3, 5], 8))
```

Output:

```
[[2, 2, 3], [2, 5]]
[[2, 2, 2, 2], [2, 3, 3], [3, 5]]
```

Real-world examples: making change with coins, splitting a bill into fixed-price items, choosing workouts that add up to exactly 60 minutes.

---

## 12. Pruning: Cut Dead Branches Early

A backtracking search can be huge. **Pruning** means stopping a branch as soon as you know it cannot lead to an answer, instead of walking it to the end. In the combination sum above, the search still calls `explore` with a negative `remaining` and only then notices. If the prices are **sorted**, you can do better: as soon as one price is bigger than the money left, every later price is bigger too, so `break` out of the loop.

![How many positions are looked at for 8 queens. Trying any column in every row means 16,777,216 boards, a full-length red bar. Using each column once means 40,320, and backtracking that skips attacked squares makes only 2,057 calls; both bars are tiny slivers on the same scale. Below, a 4 by 4 board with a queen in the corner and the squares it attacks marked red, which are skipped without being tried.](images/rec-pruning.svg)

```python
def count_calls(prices, target, prune):
    prices = sorted(prices)
    calls = 0

    def explore(start, remaining):
        nonlocal calls
        calls += 1
        if remaining <= 0:
            return
        for i in range(start, len(prices)):
            if prune and prices[i] > remaining:
                break                    # too big, and so is every later price
            explore(i, remaining - prices[i])

    explore(0, target)
    return calls

for target in (7, 20, 40):
    print(f"target {target}: {count_calls([2, 3, 5], target, False):>4} calls without pruning, "
          f"{count_calls([2, 3, 5], target, True):>4} with")
```

Output:

```
target 7:   20 calls without pruning,   10 with
target 20:  131 calls without pruning,   91 with
target 40:  655 calls without pruning,  521 with
```

Pruning does not change the worst-case Big O, but in practice it can cut the search by huge factors. The best prunes come from the rules of the problem:

| Problem | Prune when |
|---|---|
| Combination sum | the next price is bigger than the money left (sorted input) |
| N-Queens | the square is attacked by a queen already placed |
| Word search | the letter in the cell does not match the next letter of the word |
| Sudoku | the digit already appears in the row, column or box |
| Subsets with a budget | the total so far is already over the budget |

In an interview, first get a correct backtracking solution, then say "we can prune here because..." That sentence shows you understand the search, not just the code.

---

## 13. N-Queens

Place `n` queens on an `n x n` chessboard so that no two attack each other. A queen attacks along its row, its column and both diagonals. For a 4 x 4 board there are two solutions; for the normal 8 x 8 board there are 92.

![Eight snapshots of solving 4 queens. 1: a queen in row 0, column 0. 2: row 1, column 2. 3: every square in row 2 is attacked, so step back. 4: row 1 moves to column 3 and row 2 takes column 1. 5: every square in row 3 is attacked, so step back all the way to row 0. 6: row 0 moves to column 1. 7: row 1 takes column 3 and row 2 column 0. 8: row 3 takes column 2, and the board is solved.](images/rec-queens.svg)

Trying every way to put 8 queens on 64 squares is billions of boards. Backtracking makes it fast with two ideas. First, put exactly **one queen per row**: row by row, the only choice is the column. Second, **prune**: before placing a queen, check whether its square is attacked, and skip it if so. Three sets make that check O(1):

- `cols`: columns that already have a queen
- `diag1`: the value `row - col` is the same along every down-right diagonal
- `diag2`: the value `row + col` is the same along every down-left diagonal

```python
def solve_queens(n):
    solutions, queens = [], []           # queens[r] = the column of the queen in row r
    cols, diag1, diag2 = set(), set(), set()

    def place(r):
        if r == n:                       # a queen in every row: a solution
            solutions.append(queens[:])
            return
        for c in range(n):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue                 # attacked: prune
            queens.append(c); cols.add(c); diag1.add(r - c); diag2.add(r + c)      # choose
            place(r + 1)                                                            # explore
            queens.pop(); cols.remove(c); diag1.remove(r - c); diag2.remove(r + c) # un-choose

    place(0)
    return solutions

def draw(queens):
    for c in queens:
        print(" ".join("Q" if i == c else "." for i in range(len(queens))))

four = solve_queens(4)
print(four)
draw(four[0])
print(len(solve_queens(8)), "solutions for 8 queens")
```

Output:

```
[[1, 3, 0, 2], [2, 0, 3, 1]]
. Q . .
. . . Q
Q . . .
. . Q .
92 solutions for 8 queens
```

For 8 queens, the backtracking search makes only 2,057 calls, against 16,777,216 boards if you tried 8 columns in every row without checking. The time is at most O(n!), because each row has fewer free columns than the row before, and the space is O(n).

Real-world examples: scheduling exams so that no student has two at the same time, assigning radio frequencies so that nearby towers do not clash, and Sudoku solvers all use the same "place, check, step back" search.

---

## 14. Word Search in a Grid

In a word game you look for a word in a grid of letters, moving one cell up, down, left or right each step and never using the same cell twice in one word. Is the word in the grid?

![A 3 by 4 letter grid: CATS, ORAP, DEMS. The path for CORE goes from C down to O, right to R, and down to E, shown in green with arrows. A second copy of the grid shows the search in progress: C, O and R are marked with a hash so they cannot be reused, and E is being checked.](images/rec-word-search.svg)

Start from every cell. From a matching cell, explore the four neighbours for the next letter. Mark the cell as used before exploring (choose), and unmark it afterwards (un-choose), so that a different path can still use it. Prune as soon as a cell's letter does not match.

```python
def exists(board, word):
    rows, cols = len(board), len(board[0])

    def explore(r, c, i):
        if i == len(word):
            return True                          # every letter matched
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False                         # off the grid or wrong letter: prune
        saved = board[r][c]
        board[r][c] = "#"                        # choose: mark the cell as used
        found = (explore(r + 1, c, i + 1) or explore(r - 1, c, i + 1) or
                 explore(r, c + 1, i + 1) or explore(r, c - 1, i + 1))
        board[r][c] = saved                      # un-choose: unmark it
        return found

    return any(explore(r, c, 0) for r in range(rows) for c in range(cols))

grid = [list("CATS"),
        list("ORAP"),
        list("DEMS")]
print(exists(grid, "CORE"), exists(grid, "TAPS"), exists(grid, "CATAT"))
print(grid[0])
```

Output:

```
True True False
['C', 'A', 'T', 'S']
```

"CORE" goes down from C to O, right to R, down to E. "TAPS" goes T, A below it, P to the right, then S. "CATAT" would need the T cell twice, which the `#` mark prevents. The last line shows that every cell was restored after the search.

Time: from each of the `R x C` start cells, the first step has 4 directions and every later step at most 3 (it cannot go back the way it came), so O(R x C x 3^L) for a word of length L. Space O(L) for the stack. Marking cells in the board itself, instead of keeping a `visited` set, saves memory and is what interviewers expect.

---

## 15. Big O of Recursion

For any recursive function, draw the recursion tree and ask two questions: how many calls does each call make (the **branching factor**, b), and how deep does it go (the **depth**, d)? The number of calls is about `b^d`. Multiply by the work done inside one call to get the time. The space is the depth, because only one path of the tree is on the stack at a time.

![A recursion tree with 2 branches per call and depth 3. Level 0 has 1 call, level 1 has 2, level 2 has 4 and level 3 has 8: about 2 to the power d calls in total. One path from the root to a leaf is highlighted; only that path is on the stack at once, so the space is d frames. A side box lists examples: fib is 2 to the n, subsets 2 to the n, permutations n factorial, fast power log n.](images/rec-complexity.svg)

| Function | Branches | Depth | Time | Space |
|---|---|---|---|---|
| `countdown(n)`, `factorial(n)` | 1 | n | O(n) | O(n) |
| `total(nums[1:])` with slicing | 1 | n | O(n^2), the copies | O(n^2) |
| `power(x, n)` by halving | 1 | log n | O(log n) | O(log n) |
| `fib(n)` without memoisation | 2 | n | O(2^n) | O(n) |
| `fib(n)` with `lru_cache` | 2, but repeats are lookups | n | O(n) | O(n) |
| Tower of Hanoi | 2 | n | O(2^n) | O(n) |
| Subsets | 2 | n | O(n x 2^n) | O(n) |
| Permutations | n, then n - 1, ... | n | O(n x n!) | O(n) |
| Combinations of k | up to n | k | O(k x C(n, k)) | O(k) |
| N-Queens | up to n | n | O(n!) | O(n) |
| Word search | 4, then 3 | L | O(R x C x 3^L) | O(L) |

The table explains the input sizes in interview problems. Exponential and factorial searches only work for small `n`, so when a problem says `n <= 15` or "return all possible...", think backtracking. When the recursion tree repeats the same calls, think memoisation (Topic 13).

---

## 16. Recursion and Backtracking in Real Software

| Where | What it does | Technique |
|---|---|---|
| File explorers and `os.walk` | list every file in folders inside folders | recursion on a tree |
| Web browsers | build the page from HTML tags nested inside tags | recursion on a tree |
| Comment threads | show replies to replies, indented | recursion with depth |
| JSON tools | pretty-print or search nested dicts and lists | recursion on nested data |
| Encryption (HTTPS) | raise huge numbers to huge powers | fast power by halving |
| Sudoku and puzzle solvers | fill a cell, check the rules, step back on a clash | backtracking with pruning |
| Timetables and exam scheduling | assign slots with no clashes | backtracking with pruning |
| Regular expressions | try one way to match a pattern, back up and try another | backtracking |
| Compilers and calculators | read nested expressions such as `(2 + (3 * 4))` | recursion on nested brackets (called recursive descent) |

Recursion is the natural tool whenever data contains smaller copies of itself. Backtracking is the natural tool whenever you must **search** through choices and can tell early that a choice is wrong.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(n): return n * f(n - 1)` | `RecursionError: maximum recursion depth exceeded` | no base case, so it never stops | check the base case first: `if n <= 1: return 1` |
| `return f(n)` inside `f` | `RecursionError` | the input never gets smaller | pass a smaller input: `f(n - 1)`, `f(i + 1)` |
| `result.append(current)` | every saved answer is the same, often `[]` | all answers are one shared list that keeps changing | save a copy: `result.append(current[:])` |
| `current.append(x)` with no `current.pop()` | wrong answers, items pile up | the choice was never undone | every choose needs a matching un-choose |
| `power(x, n // 2) * power(x, n // 2)` | slow: O(n) instead of O(log n) | the same half is computed twice | `half = power(x, n // 2)`, then `half * half` |
| `total(nums[1:])` on a long list | slow, uses a lot of memory | each slice copies the rest of the list | pass an index: `total(nums, i + 1)` |
| word search without unmarking the cell | `False` for words that exist | the cell stays blocked for other paths | restore it: `board[r][c] = saved` |
| a deep recursion over 100,000 items | `RecursionError` | Python's limit is about 1,000 frames | write a loop or use an explicit stack |

---

## Summary

```python
def f(n):
    if n == 0:                    # base case first
        return ...
    return ... f(n - 1) ...       # smaller input every call; trust it

# Work before the call runs on the way down; after the call, on the way back up.
# Space = depth of recursion (stack frames). Python's limit is about 1,000.
# Time is about branches ** depth x work per call.
# Repeated calls in the recursion tree? Memoise: @functools.lru_cache(maxsize=None)
# Halve the problem and solve the half once: O(log n) (fast power).
# Pass indexes, not slices: slices copy.

def backtrack(start, state):      # the backtracking template
    if complete(state):
        result.append(state[:])   # save a COPY
        return
    for i in range(start, len(items)):
        if not valid(items[i]):
            continue              # prune
        state.append(items[i])    # choose
        backtrack(i + 1, state)   # explore: pass i + 1 for combinations, or i if repeats are allowed
        state.pop()               # un-choose

# Subsets: take or skip each item, 2^n.  Permutations: used[] marks, n!.
# Combinations: start index, C(n, k).  Combination sum: pass i, stop at remaining 0.
# N-Queens: one queen per row, sets for cols, r - c and r + c.
# Grid search: mark the cell, explore 4 neighbours, unmark.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this print?

```python
def mystery(n):
    if n == 0:
        return
    print(n, end=" ")
    mystery(n - 1)
    print(n, end=" ")

mystery(3)
```

**2.** Why is the naive recursive `fib(n)` so slow, and how does `@lru_cache` fix it?

**3.** What are the time and space complexity of `power(x, n)` by halving, and what one-line mistake makes it O(n)?

**4.** In the subsets code, what goes wrong if you write `result.append(current)` instead of `result.append(current[:])`?

**5.** In combination sum, why does the recursive call pass `i` instead of `i + 1`, and why does the loop start at `start` instead of 0?

<details>
<summary>Answers</summary>

1. `3 2 1 1 2 3`. The first `print` runs on the way down, the second on the way back up, in reverse order.
2. Each call makes two calls, so the recursion tree has about 2^n nodes, and the same values such as `fib(3)` are computed many times. `@lru_cache` remembers each result, so each `n` is computed only once: O(n) time.
3. O(log n) time and O(log n) space, because each call halves `n`. Writing `power(x, n // 2) * power(x, n // 2)` makes two calls per level, which brings back the repeated work and makes it O(n).
4. Every entry of `result` is the same list object as `current`. Later changes to `current` change all of them, and at the end they are all empty: `[[], [], [], ...]`.
5. Passing `i` lets the same price be chosen again, because repeats are allowed. Starting at `start` means you never pick a price that comes earlier in the list, so each basket is built in only one order and no basket appears twice.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
