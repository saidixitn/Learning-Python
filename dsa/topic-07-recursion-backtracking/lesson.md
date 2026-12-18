# Topic 7: Recursion and Backtracking

**Recursion** is a technique in which a function solves a problem by calling itself on a smaller instance of the same problem, until it reaches an instance small enough to answer directly. **Backtracking** is a search technique built on recursion: it constructs a solution one choice at a time and undoes the most recent choice as soon as it cannot lead to a valid solution. This topic covers how to write recursive functions, how to trace them with the call stack and the recursion tree, and one backtracking template that solves subsets, permutations, combinations, combination sum, N-Queens and word search. Trees (Topic 10), graphs (Topic 12) and dynamic programming (Topic 13) all depend on it.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Write a recursive function with a correct base case and recursive case
- Trace the call stack of a recursive function, frame by frame
- Draw a recursion tree and explain why naive Fibonacci takes exponential time
- Write recursive solutions for strings, fast power and the Tower of Hanoi
- Explain the recursion depth limit and when to use a loop instead
- Apply the choose, explore, un-choose template for backtracking
- Generate all subsets, permutations and combinations of a list
- Solve combination sum, N-Queens and word search with pruning
- Estimate the time of a recursive function from its branching factor and depth, and its space from its depth

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Recursion** | A function solving a problem by calling itself on a smaller instance of the same problem | `factorial(n)` calls `factorial(n - 1)` |
| **Base case** | An input small enough to answer directly, without a further call. It ends the recursion | `if n == 0: return 1` |
| **Recursive case** | The branch that calls the function again on a smaller input and combines the result | `return n * factorial(n - 1)` |
| **Call stack** | The stack of function calls that have started but not yet returned | `f(3)` waiting for `f(2)` |
| **Stack frame** | One entry on the call stack: a call's local variables and the point to return to | the frame of `f(2)` with `n = 2` |
| **Recursion depth** | The largest number of frames of the function on the stack at one time | `countdown(500)` reaches depth 501 |
| **`RecursionError`** | The exception Python raises when the depth exceeds its limit, 1,000 by default | a missing base case |
| **Recursion tree** | A tree with one node per call, whose children are the calls that call makes | the tree of `fib(5)` |
| **Root and leaf** | The root is the first call; a leaf is a call that makes no further calls | `fib(5)` is the root, `fib(1)` a leaf |
| **Palindrome** | A string that reads the same forwards and backwards | `"racecar"` |
| **Memoisation** | Storing the result of each call so that a repeated call with the same arguments is a lookup | `@lru_cache` |
| **Divide and conquer** | Splitting a problem into smaller subproblems, solving each recursively, and combining the results | fast power, merge sort |
| **Backtracking** | A depth-first search over choices that undoes a choice when it cannot lead to a solution | N-Queens |
| **Choose, explore, un-choose** | The three steps inside every backtracking loop | `append`, recurse, `pop` |
| **Decision tree** | The tree of every sequence of choices a backtracking search can make | take or skip each item |
| **Subset** | Any selection of items where order does not matter, including the empty selection | `[1, 3]` from `[1, 2, 3]` |
| **Permutation** | An ordering of all the items | `[2, 1, 3]` |
| **Combination** | A selection of exactly k items where order does not matter | 2 reviewers out of 4 |
| **Pruning** | Abandoning a branch of the search as soon as it is known that it cannot produce a solution | stop when the total exceeds the target |
| **Branching factor** | The number of recursive calls each call makes | 2 for subsets |

Terms used from earlier: scope (Day 8); nested functions and the `global` and `nonlocal` statements (Day 9); decorators (Day 17); copying a list with `[:]` (Day 5); the call stack and O(n) stack space (Topic 1, Section 12); a stack is last in, first out (Topic 5); reversing a linked list with recursion (Topic 6).

## Recall

1. A stack is "last in, first out". What does that mean?
2. In Topic 1, why does a recursive `factorial(n)` use O(n) space even though it creates no list?
3. Inside a nested function, what does `nonlocal count` let you do?

<details>
<summary>Answers</summary>

1. The item added most recently is the first one removed. `push` and `pop` both work at the same end, the top (Topic 5).
2. Every call that has not returned keeps a frame on the call stack. `factorial(n)` waits for `factorial(n - 1)`, which waits for `factorial(n - 2)`, and so on, so n frames are on the stack at the deepest point (Topic 1).
3. It lets the nested function rebind the variable `count` of the enclosing function, instead of creating a new local variable (Day 9).

</details>

---

## 1. What Recursion Is

A function is **recursive** when it calls itself. Each call works on a smaller instance of the same problem, and the smallest instances are answered directly. A set of Russian dolls has this shape: each doll contains a smaller doll of the same kind, down to one that contains nothing.

![Nested calls of folder_size on a folder tree. The call for project contains a call for data and a call for src, and the call for src contains a call for utils. data and utils have no subfolders, so they are base cases and return 370 and 9. src returns 12 + 9 = 21, and project returns 6 + 370 + 21 = 397.](images/rec-dolls.svg)

Recursion is the natural way to process data that contains smaller copies of its own structure. A folder contains files and other folders; a JSON document contains objects that contain objects; a comment thread contains replies that have replies. The size of a folder, for example, is the size of its own files plus the size of each subfolder, and each subfolder is measured in exactly the same way:

```python
project = {
    "name": "project",
    "files": {"README.md": 4, "setup.py": 2},                      # sizes in KB
    "folders": [
        {"name": "data", "files": {"sales.csv": 250, "users.csv": 120}, "folders": []},
        {"name": "src", "files": {"main.py": 12},
         "folders": [{"name": "utils", "files": {"io.py": 6, "dates.py": 3}, "folders": []}]},
    ],
}

def folder_size(folder):
    """Total size in KB of a folder's files, including every subfolder."""
    size = sum(folder["files"].values())         # this folder's own files
    for subfolder in folder["folders"]:
        size += folder_size(subfolder)           # the same problem on a smaller folder
    return size

print(folder_size(project))
```

Output:

```
397
```

A folder with no subfolders is the **base case**: the loop runs zero times and the function returns the size of its own files. Every other call is a **recursive case**: it delegates each subfolder to another call of `folder_size` and adds the results. The calls nest in the same way the folders do, and the function works for any depth of nesting without knowing that depth in advance. A loop alone cannot do that without an explicit stack.

---

## 2. Base Case and Recursive Case

Every recursive function has two parts. The **base case** is an input small enough to answer without calling again. The **recursive case** calls the function on a smaller input and uses the result. Three rules keep a recursive function correct:

![count_up(3) calls count_up(2), which calls count_up(1), which calls count_up(0), the base case, which returns at once. On the way back up, count_up(1) prints 1 first, then count_up(2) prints 2, then count_up(3) prints 3.](images/rec-countdown.svg)

1. There is a base case, and it is checked **first**.
2. Every recursive call moves **closer** to the base case: `n - 1`, half the list, one character shorter.
3. You **assume the recursive call is correct**. When you write `countdown(n - 1)`, take it as given that it handles `n - 1` correctly, and reason only about what the current call must add. This is the same reasoning as a proof by induction.

```python
def countdown(n):
    if n == 0:                       # base case
        print("done")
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
done
```

The position of the work relative to the recursive call determines the order of the output. Code **before** the call runs on the way down, as the calls start. Code **after** the call runs on the way back up, as the calls return, and therefore in reverse order:

```python
def count_up(n):
    if n == 0:
        return
    count_up(n - 1)                  # recurse to the base case first
    print(n)                         # then print as each call returns

count_up(3)
```

Output:

```
1
2
3
```

`count_up(3)` cannot print 3 until `count_up(2)` has returned, so 1 is printed first. Doing the work after the recursive calls return is the basis of merge sort (Topic 8) and post-order tree traversal (Topic 10).

### The Recursion Depth Limit

Each call that has not returned occupies a stack frame, and CPython allows 1,000 frames by default. Exceeding the limit raises `RecursionError`. The limit exists so that a function with a missing base case fails quickly instead of exhausting memory.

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

A function that recurses once per element of a 100,000-element list will therefore fail; write it as a loop. `sys.setrecursionlimit()` raises the limit, but very deep recursion can still crash the interpreter, so production code should not depend on it. Recursion is appropriate when the depth stays small: about log n for halving problems, the height of a balanced tree, or the length of a word.

---

## 3. The Call Stack, Frame by Frame

When a function calls another function, Python suspends the caller and records where it stopped. The **call stack** holds these records: each call pushes a **frame** containing its local variables and its return point, and each `return` pops the top frame and passes the result to the frame below. The order is last in, first out, exactly as for the stack in Topic 5.

![Seven snapshots of the call stack for factorial(4), written f. Frames are pushed one at a time: f(4), then f(3), f(2) and f(1) on top. Then they are popped: f(1) returns 1, f(2) returns 2, f(3) returns 6, leaving f(4), which returns 24. The top frame is the one running.](images/rec-factorial-stack.svg)

The trace below follows `factorial(4)`, which computes `4 x 3 x 2 x 1`. The indentation shows the depth of the stack:

```python
def factorial(n, depth=0):
    pad = "    " * depth
    print(f"{pad}factorial({n}) starts")
    if n == 1:
        print(f"{pad}factorial(1) returns 1")
        return 1
    result = n * factorial(n - 1, depth + 1)   # suspended here until the call below returns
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

Four frames are pushed on the way down. `factorial(1)` is the base case and returns immediately. Each suspended frame then resumes in turn, multiplies, and returns. Time is O(n), one call per number; space is O(n), because n frames are on the stack at the deepest point.

Each frame has its **own** local variables. While `factorial(3)` runs, the frame of `factorial(4)` still holds `n = 4`.

### Summing a List

Recursion applies to sequences as well. The sum of a list is its first element plus the sum of the remaining elements, and the base case is the empty list, whose sum is 0.

![total([3, 1, 4]) becomes 3 plus total([1, 4]), which becomes 1 plus total([4]), which becomes 4 plus total([]). total([]) is the base case and returns 0. The answers flow back up: 4, then 5, then 8.](images/rec-sum-list.svg)

```python
def total(nums):
    if not nums:                     # base case: an empty list sums to 0
        return 0
    return nums[0] + total(nums[1:]) # first element + the sum of the rest

print(total([3, 1, 4]))
```

Output:

```
8
```

This is correct but inefficient: `nums[1:]` copies the rest of the list on every call. Copying n - 1 elements, then n - 2, and so on totals about n^2 / 2 element copies, so the function takes O(n^2) time and, because every frame keeps its slice alive until it returns, O(n^2) memory. Passing an index instead of a slice reduces this to O(n) time and O(n) stack space:

```python
def total_from(nums, i=0):
    if i == len(nums):               # base case: past the last element
        return 0
    return nums[i] + total_from(nums, i + 1)

print(total_from([3, 1, 4, 1, 5]))
```

Output:

```
14
```

In recursive code, pass an index rather than a slice.

---

## 4. Recursion Trees and Repeated Work

When a function calls itself **more than once**, its calls form a tree, the **recursion tree**. The first call is the **root**, and a call that makes no further calls (a base case) is a **leaf**. The standard example is the Fibonacci sequence, in which each number is the sum of the two before it: `0, 1, 1, 2, 3, 5, 8, 13, ...`.

![The recursion tree of fib(5), written f. f(5) calls f(4) and f(3); every call below 2 is a leaf. f(3) is computed twice and f(2) three times, highlighted. The tree has 15 calls in all, and it roughly doubles with every extra level.](images/rec-fib-tree.svg)

```python
def fib(n):
    if n < 2:                        # base cases: fib(0) = 0 and fib(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)   # two recursive calls

def count_fib_calls(n):
    """How many calls fib(n) makes, counting itself."""
    if n < 2:
        return 1
    return 1 + count_fib_calls(n - 1) + count_fib_calls(n - 2)

for n in (5, 10, 15, 20):
    print(f"fib({n}) = {fib(n):>5}   calls: {count_fib_calls(n):>6,}")
```

Output:

```
fib(5) =     5   calls:     15
fib(10) =    55   calls:    177
fib(15) =   610   calls:  1,973
fib(20) =  6765   calls: 21,891
```

The code is short and correct, but the number of calls grows exponentially. It is exactly `2 x fib(n + 1) - 1`, which grows by a factor of about 1.6 for each increase of n by one. The usual upper bound is O(2^n), since each call makes at most two calls and the depth is n. `fib(50)` would make about 40 billion calls.

The cause is **repeated work**: `fib(5)` computes `fib(3)` twice and `fib(2)` three times, and the repetition multiplies as n grows. The space is only O(n), because the stack holds a single path from the root to a leaf at any moment.

### A Preview of Memoisation

The remedy is **memoisation**: storing the result of each call the first time it is computed, so that every later call with the same argument is a dictionary lookup. The `functools.lru_cache` decorator adds this to any function whose arguments are hashable.

![fib(5) with memoisation. The calls go straight down the left side: f(5), f(4), f(3), f(2), f(1) and f(0) are each computed once and stored in a memo table. The right-hand calls f(3) and f(2) become instant lookups, shown in green. 9 calls instead of 15; for fib(20), 39 calls instead of 21,891.](images/rec-fib-memo.svg)

```python
from functools import lru_cache

@lru_cache(maxsize=None)            # cache every result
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

There are 81 computations, one for each `n` from 0 to 80, and 78 cache hits. Time drops from exponential to O(n), and space is O(n) for the cache and the stack. Recursion combined with memoisation is the core of dynamic programming (Topic 13). The working rule: **if the recursion tree repeats the same calls, memoise.**

---

## 5. Recursion on Strings

A string is a sequence, so it can be split into its first character and the rest. To reverse a string, reverse the rest and append the first character. To test whether a string is a **palindrome**, one that reads the same in both directions, compare the outer two characters and then test the substring between them.

![Checking racecar. The outer letters r and r match, so check aceca. a and a match, so check cec. c and c match, leaving e, one letter, the base case, which is True. For python, p and n differ, so the answer is False at once.](images/rec-palindrome.svg)

```python
def reverse(text):
    if len(text) <= 1:               # "" and "a" are their own reverse
        return text
    return reverse(text[1:]) + text[0]

def is_palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:          # outer characters differ: stop early
        return False
    return is_palindrome(text[1:-1]) # remove both ends

print(reverse("stressed"))
print(is_palindrome("racecar"), is_palindrome("rotor"), is_palindrome("python"))
```

Output:

```
desserts
True True False
```

Both functions slice, which copies the string on every call, so each takes O(n^2) time in total. The version below passes two indexes that move inward, as with the two pointers of Topic 4. It runs in O(n) time with O(n) stack space; an equivalent loop would use O(1) space.

```python
def is_palindrome_fast(text, i=0, j=None):
    if j is None:
        j = len(text) - 1
    if i >= j:                       # the indexes have met in the middle
        return True
    if text[i] != text[j]:
        return False
    return is_palindrome_fast(text, i + 1, j - 1)

print(is_palindrome_fast("level"), is_palindrome_fast("levels"), is_palindrome_fast(""))
```

Output:

```
True False True
```

---

## 6. Fast Power by Halving

Computing `base^n` by repeated multiplication takes n - 1 multiplications, which is impractical when n is in the millions. **Divide and conquer** reduces this: split the problem into a smaller one, solve it once, and combine. Since `2^10 = 2^5 x 2^5` and `2^5 = 2^2 x 2^2 x 2`, each step halves the exponent, so the number of steps is about `log2(n)`.

![power(2, 10) calls power(2, 5), which calls power(2, 2), then power(2, 1), then power(2, 0), the base case, which returns 1. On the way back: 1 times 1 times 2 is 2, 2 times 2 is 4, 4 times 4 times 2 is 32, and 32 times 32 is 1024. Five calls instead of ten multiplications.](images/rec-power.svg)

```python
def power(base, n):
    if n == 0:
        return 1                     # any number to the power 0 is 1
    half = power(base, n // 2)       # solve the half-size problem once
    if n % 2 == 0:
        return half * half
    return half * half * base        # odd exponent: one extra factor

print(power(2, 10), power(3, 5), power(7, 0))

def count_calls(n):
    """How many times power() halves n before reaching the base case."""
    return 0 if n == 0 else 1 + count_calls(n // 2)

print(count_calls(10), count_calls(1_000_000))
```

Output:

```
1024 243 1
4 20
```

The function makes `floor(log2 n) + 2` calls, so it performs O(log n) multiplications and uses O(log n) stack space. An exponent of one million needs only 20 halvings. A common mistake is to write `power(base, n // 2) * power(base, n // 2)`: two calls instead of one, which reintroduces the repeated work and makes the function O(n) again.

Python's built-in `pow(base, n, mod)` uses this method and reduces modulo `mod` at each step. Public-key cryptography such as RSA, used in HTTPS, depends on exactly this operation on very large numbers.

```python
print(pow(3, 200, 1000))             # the last 3 digits of 3^200, computed by halving
```

Output:

```
1
```

---

## 7. The Tower of Hanoi

The Tower of Hanoi is a puzzle with three pegs, A, B and C. Peg A holds n disks of decreasing size, the largest at the bottom. The goal is to move the whole tower to peg C, moving one disk at a time and never placing a larger disk on a smaller one. It is the standard example of a problem whose recursive solution is far shorter than any iterative description.

![Four snapshots of the Tower of Hanoi with 3 disks. Start: all three disks on peg A. After moves 1 to 3: the two small disks are on peg B, out of the way. After move 4: the biggest disk is on peg C. After moves 5 to 7: the two small disks are back on top of it on peg C.](images/rec-hanoi.svg)

To move `n` disks from A to C:

1. Move the top `n - 1` disks from A to B, using C as the spare peg. This is a smaller instance of the same problem.
2. Move the largest disk from A to C.
3. Move the `n - 1` disks from B to C, using A as the spare peg. This is the same smaller instance again.

Steps 1 and 3 are recursive calls whose correctness you assume. The base case is 0 disks, which requires no moves.

```python
def hanoi(n, source, target, spare, moves):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves)    # 1. smaller disks to the spare peg
    moves.append((n, source, target))             # 2. the largest disk
    hanoi(n - 1, spare, target, source, moves)    # 3. smaller disks onto the target

moves = []
hanoi(3, "A", "C", "B", moves)
for disk, from_peg, to_peg in moves:
    print(f"disk {disk}: {from_peg} -> {to_peg}")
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

The number of moves satisfies `M(n) = 2 x M(n - 1) + 1` with `M(0) = 0`, which gives `2^n - 1`: 7 for 3 disks, more than a million for 20. Time is O(2^n) and space is O(n) for the stack. It can be proved that no solution uses fewer moves, so the exponential time is inherent to the problem, not to the method.

---

## 8. Backtracking: Try, Step Back, Try Again

A **backtracking** algorithm builds a solution incrementally, one choice at a time, and abandons a partial solution as soon as it cannot be completed. Abandoning means undoing the most recent choice and trying the next alternative at that point. Formally, it is a depth-first search of the **decision tree**: each node is a partial solution, each edge is one choice, and each leaf is either a complete solution or a dead end.

![A 4 by 4 maze with walls. Starting at S in the top-left corner, the search first goes right along the top row and down into a dead end at row 1, column 3, shown in red. It steps back to S, goes down the left side, then right along the bottom to the exit E, shown in green.](images/rec-maze.svg)

Backtracking is used whenever a problem asks for all solutions, or any valid solution, among a combinatorial number of candidates: scheduling, puzzle solvers, constraint satisfaction, and generating test cases. Recursion supplies the undo mechanism. When a call returns `False`, control is back in the caller's frame, at the previous decision point, and its loop continues with the next alternative.

The example finds a path through a grid from `S` to `E`, where `#` marks a blocked cell and moves go one cell up, down, left or right:

```python
maze = ["S...",
        ".##.",
        "..##",
        "#..E"]

def solve(maze):
    rows, cols = len(maze), len(maze[0])
    path, visited = [], set()

    def explore(row, col):
        if not (0 <= row < rows and 0 <= col < cols):
            return False                     # outside the grid
        if maze[row][col] == "#" or (row, col) in visited:
            return False                     # blocked, or already tried
        visited.add((row, col))
        path.append((row, col))              # choose: step into this cell
        if maze[row][col] == "E":
            return True                      # reached the target
        for row_step, col_step in ((0, 1), (1, 0), (0, -1), (-1, 0)):   # right, down, left, up
            if explore(row + row_step, col + col_step):                 # explore
                return True
        path.pop()                           # un-choose: dead end, step back
        print("dead end at", (row, col), "- step back")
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

Because "right" is tried first, the search runs along the top row, reaches a dead end at `(1, 3)` and steps back four times, to the start. It then tries "down" and reaches the target. The `path` list always holds exactly the route from the start to the current cell, because every `append` is matched by a `pop` when that cell fails.

Here `visited` is never undone, because a cell that has failed once will fail again from any route. In the problems that follow, the "used" marks **are** undone, because the same item may be needed again on a different branch.

### The Backtracking Template

Almost every backtracking problem fits one template. The state is the partial solution being built. Each call either records a complete solution or loops over the possible next choices.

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

To apply it to a new problem, define four things: the state, the condition for a complete solution, the choices available at each step, and the rule that makes a choice invalid. Sections 9 to 11 define them for subsets, permutations, combinations and combination sum.

---

## 9. Subsets

A **subset** of a collection is any selection of its elements, in any number from none to all, where order does not matter. A set of n elements has `2^n` subsets, because each element is independently either included or excluded. Generating subsets is required for feature selection in machine learning (trying every combination of input columns on a small model), for testing every combination of configuration flags, and as the brute-force baseline for many optimisation problems.

![The decision tree for subsets of the features age, income and city, written A, I and C. At each level the left branch takes the item and the right branch skips it. The 8 leaves are the 8 subsets: AIC, AI, AC, A, IC, I, C and the empty set.](images/rec-subsets.svg)

The decision tree has one level per element. At level `i`, the left branch includes element `i` and the right branch excludes it. Each leaf, reached after a decision for every element, is one subset.

```python
def subsets(items):
    result, current = [], []

    def explore(i):
        if i == len(items):              # a decision has been made for every item
            result.append(current[:])    # record a COPY
            return
        current.append(items[i])         # choice 1: include items[i]
        explore(i + 1)
        current.pop()                    # undo the choice
        explore(i + 1)                   # choice 2: exclude items[i]

    explore(0)
    return result

for features in subsets(["age", "income", "city"]):
    print(features)
print(len(subsets(list(range(10)))))
```

Output:

```
['age', 'income', 'city']
['age', 'income']
['age', 'city']
['age']
['income', 'city']
['income']
['city']
[]
1024
```

The code records `current[:]` rather than `current` because there is only **one** `current` list, and it keeps changing. Appending `current` itself would store eight references to the same list object, which is empty when the search ends. `current[:]` stores a copy (Day 5).

Time is O(n x 2^n): there are `2^n` leaves, and copying each subset takes up to n steps. The decision tree has `2^(n+1) - 1` nodes in total, which is also O(2^n). Space is O(n) for the stack and `current`, excluding the output, which itself holds O(n x 2^n) elements. Ten elements give 1,024 subsets and twenty give over a million, which is why problems that ask for all subsets limit the input to about `n <= 20` (Topic 1, Section 14).

---

## 10. Permutations

A **permutation** is an ordering of all the elements of a collection. n distinct elements have `n!` (n factorial) permutations: n choices for the first position, n - 1 for the second, and so on down to 1. Permutations appear wherever order matters and every order must be considered, for example the brute-force solution to finding the shortest route through a few delivery stops, or generating every ordering of test steps.

![The decision tree for ordering A, B and C. The first level chooses the first item: A, B or C. The second level chooses from the two items left, and the third level takes the last one. The 6 leaves are ABC, ACB, BAC, BCA, CAB and CBA.](images/rec-perms.svg)

In the decision tree, level 1 chooses the first element, level 2 chooses the second from the elements not yet used, and so on. A `used` list records which elements are already placed; the mark is cleared when the search steps back.

```python
def permutations(items):
    result, current = [], []
    used = [False] * len(items)

    def explore():
        if len(current) == len(items):   # every item is placed
            result.append(current[:])
            return
        for i, item in enumerate(items):
            if used[i]:
                continue                 # already placed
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

Time is O(n x n!): there are `n!` leaves, each copied in O(n), and the internal nodes of the tree number fewer than `2 x n!`. Space is O(n), excluding the output. `n!` grows faster than `2^n`: 10 elements have 3,628,800 permutations, so permutation problems limit the input to about `n <= 10`.

The standard library function `itertools.permutations` produces the same orderings. In an interview, write the backtracking version first and then mention the library.

---

## 11. Combinations

A **combination** is a selection of exactly k elements from n, where order does not matter: choosing Asha and Ben as the two reviewers of a pull request is the same selection as choosing Ben and Asha. To generate each selection once, only ever add elements that come **after** the last element added. A `start` index enforces this.

![The decision tree for choosing 2 of Asha, Ben, Chen and Dev, written A, B, C and D. After a person is chosen, only people later in the list can be added: A pairs with B, C or D; B with C or D; C with D; D has nobody after it, a dead end. The 6 pairs are AB, AC, AD, BC, BD and CD.](images/rec-combos.svg)

```python
def combinations(items, k):
    result, current = [], []

    def explore(start):
        if len(current) == k:            # the selection is complete
            result.append(current[:])
            return
        for i in range(start, len(items)):
            current.append(items[i])     # choose
            explore(i + 1)               # only items after i
            current.pop()                # un-choose

    explore(0)
    return result

for pair in combinations(["Asha", "Ben", "Chen", "Dev"], 2):
    print(" + ".join(pair))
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

There are `C(n, k) = n! / (k! (n - k)!)` combinations; here `C(4, 2) = 6`. Time is O(k x C(n, k)) to build and copy them, and space is O(k), excluding the output. The only difference from permutations is the `start` index in place of the `used` list, which turns orderings into selections.

### Combination Sum

The **combination sum** problem asks for every combination of values from a list, each value usable any number of times, that adds up exactly to a target. The best-known instance is making change: with coins of 2, 3 and 5 rupees, list every way to pay exactly 7.

![The search tree for making exactly 7 from coin values 2, 3 and 5. Each node shows the amount remaining. Starting from 7, taking 2 leaves 5, 3 leaves 4, 5 leaves 2. Branches that reach 0 are answers, shown in green: 2, 2, 3 and 2, 5. Branches that go below 0, or reach 1 where every coin is too big, are dead ends, shown in red.](images/rec-combo-sum.svg)

The state is the list of coins chosen so far and the amount **remaining**. There are two base cases: a remaining amount of 0 means the selection is a solution, and a negative remaining amount means the branch overshot. To allow repeats, the recursive call passes `i` rather than `i + 1`: the same coin may be chosen again, but never an earlier one, so no selection is generated twice in a different order.

```python
def combination_sum(coins, target):
    result, chosen = [], []

    def explore(start, remaining):
        if remaining == 0:
            result.append(chosen[:])     # exactly the target
            return
        if remaining < 0:
            return                       # overshot: dead end
        for i in range(start, len(coins)):
            chosen.append(coins[i])
            explore(i, remaining - coins[i])    # i again: repeats allowed
            chosen.pop()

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

The depth of the search is at most `target / smallest coin`, and each call loops over at most `c` coins, so the number of calls is bounded by `c^(target / smallest coin)`: exponential in the target. Section 12 shows how to cut the tree down in practice.

---

## 12. Pruning: Cut Dead Branches Early

In a backtracking search, **pruning** means abandoning a branch as soon as it is known that the branch cannot produce a solution, instead of following it to its leaves. It is what makes backtracking practical. In the combination sum above, the search still calls `explore` with a negative `remaining` and only then detects the overshoot. If the coins are **sorted**, the search can stop earlier: once one coin exceeds the remaining amount, every later coin does too, so the loop can `break`.

![How many positions are looked at for 8 queens. Trying any column in every row means 16,777,216 boards, a full-length red bar. Using each column once means 40,320, and backtracking that skips attacked squares makes only 2,057 calls; both bars are tiny slivers on the same scale. Below, a 4 by 4 board with a queen in the corner and the squares it attacks marked red, which are skipped without being tried.](images/rec-pruning.svg)

```python
def count_calls(coins, target, prune):
    coins = sorted(coins)
    calls = 0

    def explore(start, remaining):
        nonlocal calls
        calls += 1
        if remaining <= 0:
            return
        for i in range(start, len(coins)):
            if prune and coins[i] > remaining:
                break                    # too large, and so is every later coin
            explore(i, remaining - coins[i])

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

Pruning usually does not change the worst-case Big O, but it can reduce the actual number of calls by orders of magnitude. The most effective prunes come from the constraints of the problem:

| Problem | Prune when |
|---|---|
| Combination sum | the next value exceeds the remaining amount (sorted input) |
| N-Queens | the square is attacked by a queen already placed |
| Word search | the letter in the cell does not match the next letter of the word |
| Sudoku | the digit already appears in the row, column or box |
| Subsets with a budget | the total so far already exceeds the budget |

Write a correct backtracking solution first, then add prunes, and be able to explain why each prune cannot discard a valid solution.

---

## 13. N-Queens

The N-Queens problem is to place `n` queens on an `n x n` chessboard so that no two attack each other. A queen attacks along its row, its column and both diagonals. A 4 x 4 board has two solutions and the standard 8 x 8 board has 92. It is the standard example of a constraint satisfaction problem, the same class as timetabling and Sudoku.

![Eight snapshots of solving 4 queens. 1: a queen in row 0, column 0. 2: row 1, column 2. 3: every square in row 2 is attacked, so step back. 4: row 1 moves to column 3 and row 2 takes column 1. 5: every square in row 3 is attacked, so step back all the way to row 0. 6: row 0 moves to column 1. 7: row 1 takes column 3 and row 2 column 0. 8: row 3 takes column 2, and the board is solved.](images/rec-queens.svg)

There are over four billion ways to place 8 queens on 64 squares. Two decisions reduce the search to a few thousand calls. First, place exactly **one queen per row**, so the only choice in each row is the column. Second, **prune** any square that is already attacked. Three sets make that check O(1):

- `cols`: the columns that already contain a queen
- `diag1`: the values of `row - col`, which are constant along each down-right diagonal
- `diag2`: the values of `row + col`, which are constant along each down-left diagonal

```python
def solve_queens(n):
    solutions, queens = [], []           # queens[row] = the column of the queen in that row
    cols, diag1, diag2 = set(), set(), set()

    def place(row):
        if row == n:                     # a queen in every row: a solution
            solutions.append(queens[:])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue                 # attacked: prune
            # choose
            queens.append(col)
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            # explore
            place(row + 1)
            # un-choose
            queens.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    place(0)
    return solutions

def draw(queens):
    for queen_col in queens:
        print(" ".join("Q" if col == queen_col else "." for col in range(len(queens))))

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

For 8 queens the search makes 2,057 calls, compared with 16,777,216 boards (`8^8`) for trying every column in every row without checking. Time is O(n!) as an upper bound, because row k has at most n - k free columns once the k queens above it are placed; space is O(n) for the stack and the three sets.

---

## 14. Word Search in a Grid

The word search problem asks whether a word can be traced in a grid of letters by moving one cell up, down, left or right at each step, without using the same cell twice. It is a backtracking search on a grid graph, and the same pattern applies to flood fill, finding connected regions in an image, and path finding on maps.

![A 3 by 4 letter grid: CATS, ORAP, DEMS. The path for CORE goes from C down to O, right to R, and down to E, shown in green with arrows. A second copy of the grid shows the search in progress: C, O and R are marked with a hash so they cannot be reused, and E is being checked.](images/rec-word-search.svg)

Start a search from every cell. From a matching cell, search the four neighbours for the next letter. Mark the cell as used before exploring (choose) and restore it afterwards (un-choose), so that a different path can still use it. Prune as soon as a cell's letter does not match.

```python
def exists(board, word):
    rows, cols = len(board), len(board[0])

    def explore(row, col, i):                    # i = index of the next letter to match
        if i == len(word):
            return True                          # every letter matched
        if not (0 <= row < rows and 0 <= col < cols) or board[row][col] != word[i]:
            return False                         # outside the grid or wrong letter: prune
        saved = board[row][col]
        board[row][col] = "#"                    # choose: mark the cell as used
        found = (explore(row + 1, col, i + 1) or explore(row - 1, col, i + 1) or
                 explore(row, col + 1, i + 1) or explore(row, col - 1, i + 1))
        board[row][col] = saved                  # un-choose: restore it
        return found

    return any(explore(row, col, 0) for row in range(rows) for col in range(cols))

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

"CORE" runs down from C to O, right to R, and down to E. "TAPS" runs from T down to A, right to P, and up to S. "CATAT" would need the T cell twice, which the `#` mark prevents. The last line confirms that every cell was restored after the search.

From each of the `R x C` start cells, the first step has 4 directions and every later step at most 3, because it cannot return to the cell it came from. Time is therefore O(R x C x 3^L) for a word of length L, and space is O(L) for the stack. Marking cells in the board itself, instead of keeping a `visited` set, avoids the extra memory.

---

## 15. Big O of Recursion

To estimate the cost of a recursive function, draw its recursion tree and determine two quantities: the number of calls each call makes, the **branching factor** b, and the maximum depth d. The tree has at most about `b^d` nodes. Multiply by the work done inside one call to get the time. The space is proportional to the depth, because only one root-to-leaf path is on the stack at a time.

![A recursion tree with 2 branches per call and depth 3. Level 0 has 1 call, level 1 has 2, level 2 has 4 and level 3 has 8: about 2 to the power d calls in total. One path from the root to a leaf is highlighted; only that path is on the stack at once, so the space is d frames. A side box lists examples: fib is 2 to the n, subsets 2 to the n, permutations n factorial, fast power log n.](images/rec-complexity.svg)

| Function | Branches | Depth | Time | Space |
|---|---|---|---|---|
| `countdown(n)`, `factorial(n)` | 1 | n | O(n) | O(n) |
| `total(nums[1:])` with slicing | 1 | n | O(n^2), the copies | O(n^2) |
| `power(base, n)` by halving | 1 | log n | O(log n) | O(log n) |
| `fib(n)` without memoisation | 2 | n | O(2^n) | O(n) |
| `fib(n)` with `lru_cache` | 2, but repeats are lookups | n | O(n) | O(n) |
| Tower of Hanoi | 2 | n | O(2^n) | O(n) |
| Subsets | 2 | n | O(n x 2^n) | O(n) |
| Permutations | n, then n - 1, ... | n | O(n x n!) | O(n) |
| Combinations of k | up to n | k | O(k x C(n, k)) | O(k) |
| N-Queens | up to n | n | O(n!) | O(n) |
| Word search | 4, then 3 | L | O(R x C x 3^L) | O(L) |

The space column excludes the output. Exponential and factorial searches are only feasible for small inputs, so a constraint such as `n <= 15`, or a request to "return all possible ...", points to backtracking. A recursion tree that repeats the same calls points to memoisation (Topic 13).

---

## 16. Recursion and Backtracking in Real Software

| Where | What it does | Technique |
|---|---|---|
| File explorers and `os.walk` | list every file in nested folders | recursion on a tree |
| Web browsers | build the page from HTML elements nested inside elements | recursion on a tree |
| Comment threads | display replies to replies, indented | recursion with depth |
| JSON tools | pretty-print or search nested dicts and lists | recursion on nested data |
| Cryptography (HTTPS) | raise very large numbers to very large powers modulo n | fast power by halving |
| Sudoku and puzzle solvers | fill a cell, check the rules, step back on a conflict | backtracking with pruning |
| Timetabling and exam scheduling | assign time slots with no conflicts | backtracking with pruning |
| Regular expression engines | try one way to match a pattern, back up and try another | backtracking |
| Compilers and calculators | parse nested expressions such as `(2 + (3 * 4))` | recursive descent parsing |

Use recursion when the data contains smaller instances of its own structure. Use backtracking when you must **search** a space of choices and can detect early that a partial choice is invalid.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def factorial(n): return n * factorial(n - 1)` | `RecursionError: maximum recursion depth exceeded` | no base case, so the recursion never ends | check the base case first: `if n <= 1: return 1` |
| `return factorial(n)` inside `factorial` | `RecursionError` | the input never gets smaller | pass a smaller input: `factorial(n - 1)` |
| `result.append(current)` | every recorded answer is the same, often `[]` | every entry refers to one shared list that keeps changing | record a copy: `result.append(current[:])` |
| `current.append(item)` with no `current.pop()` | wrong answers; items accumulate | the choice was never undone | every choose needs a matching un-choose |
| `power(base, n // 2) * power(base, n // 2)` | O(n) instead of O(log n) | the same half is computed twice | `half = power(base, n // 2)`, then `half * half` |
| `total(nums[1:])` on a long list | O(n^2) time and memory | each slice copies the rest of the list | pass an index: `total_from(nums, i + 1)` |
| word search without restoring the cell | `False` for words that exist | the cell stays blocked for other paths | restore it: `board[row][col] = saved` |
| deep recursion over 100,000 items | `RecursionError` | CPython's default limit is 1,000 frames | write a loop or use an explicit stack |

---

## Summary

```python
def sum_to(n):
    if n == 0:                    # base case first
        return 0
    return n + sum_to(n - 1)      # a smaller input on every call

# Work before the call runs on the way down; after the call, on the way back up.
# Space = recursion depth (stack frames). CPython's default limit is 1,000.
# Time is at most about branches ** depth x work per call.
# Repeated calls in the recursion tree: memoise with @functools.lru_cache(maxsize=None)
# Halve the problem and solve the half once: O(log n) (fast power).
# Pass indexes, not slices: slices copy.

def backtrack(start, state):      # the backtracking template
    if complete(state):
        result.append(state[:])   # record a COPY
        return
    for i in range(start, len(items)):
        if not valid(items[i]):
            continue              # prune
        state.append(items[i])    # choose
        backtrack(i + 1, state)   # explore: i + 1 for combinations, i if repeats are allowed
        state.pop()               # un-choose

# Subsets: include or exclude each item, 2^n.  Permutations: used[] marks, n!.
# Combinations: start index, C(n, k).  Combination sum: pass i, stop at remaining 0.
# N-Queens: one queen per row, sets for cols, row - col and row + col.
# Grid search: mark the cell, explore 4 neighbours, restore it.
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

**2.** Why does the naive recursive `fib(n)` take exponential time, and how does `@lru_cache` reduce it to O(n)?

**3.** What are the time and space complexity of `power(base, n)` by halving, and what one-line mistake makes it O(n)?

**4.** In the subsets code, what goes wrong if you write `result.append(current)` instead of `result.append(current[:])`?

**5.** In combination sum, why does the recursive call pass `i` instead of `i + 1`, and why does the loop start at `start` instead of 0?

<details>
<summary>Answers</summary>

1. `3 2 1 1 2 3`. The first `print` runs on the way down, the second on the way back up, in reverse order.
2. Each call makes two calls, so the recursion tree grows exponentially with n, and the same values, such as `fib(3)`, are computed many times. `@lru_cache` stores each result, so each `n` from 0 to n is computed once and every repeat is a lookup: O(n) time.
3. O(log n) time and O(log n) space, because each call halves `n`. Writing `power(base, n // 2) * power(base, n // 2)` makes two calls per level, which reintroduces the repeated work and makes it O(n).
4. Every entry of `result` is the same list object as `current`. Later changes to `current` appear in all of them, and at the end they are all empty: `[[], [], [], ...]`.
5. Passing `i` allows the same coin to be chosen again, because repeats are allowed. Starting at `start` means a coin earlier in the list is never chosen, so each combination is built in only one order and none appears twice.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
