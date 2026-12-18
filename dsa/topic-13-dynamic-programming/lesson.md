# Topic 13: Dynamic Programming

**Dynamic programming** (DP) is a method for solving a problem by splitting it into smaller subproblems of the same kind, solving each distinct subproblem exactly once, storing its result, and combining the stored results into the answer for the full problem. It applies when a problem has **overlapping subproblems** (the same subproblem is needed many times) and **optimal substructure** (the best answer is built from the best answers to subproblems).

DP matters because it turns many exponential-time brute-force searches into polynomial-time table fills. It is behind edit distance in spell checkers and fuzzy search, the longest common subsequence in `git diff`, sequence alignment in bioinformatics, and the Viterbi algorithm in speech recognition. This topic starts from a slow recursive function, makes it fast with memoisation and then with a table, and applies a fixed five-step method to the standard DP problems.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Define overlapping subproblems and optimal substructure, and identify both in a problem
- Convert a slow recursive function into a fast one with a memo dictionary or `functools.lru_cache`
- Fill a DP table bottom-up, and reduce it to a few variables when only the most recent values are read
- Apply the five-step method: state, choice, recurrence, base cases, order
- Solve climbing stairs, house robber, both coin change problems and 0/1 knapsack
- Fill a 2-D table for longest common subsequence and edit distance, and reconstruct the solution from it
- Count paths on a grid and find the longest increasing subsequence in O(n^2)
- Recognise a DP problem from its wording, and state its time and space complexity

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Dynamic programming (DP)** | Solving a problem by combining the answers to smaller subproblems of the same kind, computing each distinct subproblem only once | fewest coins for 6 from the answers for 5, 3 and 2 |
| **Subproblem** | A smaller instance of the same problem | fewest coins for 2 |
| **Overlapping subproblems** | The property that the same subproblem is needed by several larger subproblems | `fib(3)` is needed by both `fib(5)` and `fib(4)` |
| **Optimal substructure** | The property that an optimal answer is composed of optimal answers to subproblems | the fewest coins for 6 is one coin plus the fewest coins for the remainder |
| **State** | The set of parameters that identifies one subproblem | `i`, the number of houses considered so far |
| **Choice** | The decisions available at one state | take this house or skip it |
| **Recurrence** | The formula that computes a state's answer from the answers of smaller states | `dp[i] = dp[i - 1] + dp[i - 2]` |
| **Base case** | A state whose answer is known directly, without the recurrence | `dp[0] = 0` |
| **Memoisation** | Caching each result of a recursive function, keyed by its arguments, so no call is computed twice | `memo[n] = result` |
| **Top-down DP** | Recursion with memoisation: start from the full problem and request smaller states as needed | `@lru_cache` on a recursive function |
| **Bottom-up DP (tabulation)** | Filling a table with loops, from the base cases up to the full problem | `for i in range(2, n + 1):` |
| **DP table** | The list (or list of lists) that stores the answer for every state | `dp = [0] * (n + 1)` |
| **`functools.lru_cache`** | A standard-library decorator that memoises a function | `@lru_cache(maxsize=None)` |
| **Cache hit, cache miss** | A hit is a call answered from the cache; a miss is a call that has to be computed | `CacheInfo(hits=88, misses=91, ...)` |
| **Space optimisation** | Keeping only the last row or last few values of the table, because older entries are never read again | two variables instead of a list |
| **Subsequence** | Elements taken from a sequence in their original order, not necessarily adjacent | `"ace"` is a subsequence of `"abcde"` |
| **Longest common subsequence (LCS)** | The longest subsequence present in two sequences | `"HOSE"` for `"HOUSE"` and `"HORSE"` |
| **Diff** | The list of elements kept, removed and added between two versions of a sequence | `git diff` |
| **Longest increasing subsequence (LIS)** | The longest subsequence whose elements are strictly increasing | `2, 3, 7, 18` |
| **Edit distance** | The minimum number of single-character insertions, deletions and substitutions that turn one string into another | `"horse"` to `"ros"` is 3 |
| **0/1 knapsack** | Selecting items, each either taken whole or left out, to maximise total value within a capacity limit | features that fit in a 7-day sprint |
| **Pseudo-polynomial time** | Running time polynomial in a numeric input value rather than in the input's length | knapsack's O(n x W) |
| **Reconstruction** | Walking back through a filled table to recover the choices that produced the optimal answer | which coins make 6 |

Terms used from earlier: Big O and the call stack (Topic 1), arrays (Topic 2), dictionaries and sets (Topic 3), recursion and the recursion tree (Topic 7), grids as graphs (Topic 12), decorators (Day 17).

## Recall

1. What are the two parts every recursive function needs?
2. Why does a recursive function that goes 10,000 calls deep fail in Python?
3. What is the time complexity of trying every subset of `n` items?

<details>
<summary>Answers</summary>

1. A base case that stops the recursion, and a recursive case that calls the function on a smaller input (Topic 7).
2. Each pending call keeps a frame on the call stack, and CPython's default recursion limit of 1,000 frames raises `RecursionError` (Topic 1).
3. O(2^n), because each item is either in or out, which doubles the number of subsets for every item (Topic 7).

</details>

---

## 1. What Is Dynamic Programming?

Dynamic programming solves a problem by defining it in terms of smaller instances of itself, computing each distinct instance once, and reusing the stored result whenever that instance is needed again. Take coin change: with coins of 1, 3 and 4, the fewest coins that make 6 is one coin plus the smallest of the answers for 5, 3 and 2, because the last coin used is 1, 3 or 4. Each of those is the same problem with a smaller amount, and they in turn depend on many of the same smaller amounts.

![The subproblem graph for the fewest coins that make 6 with coins 1, 3 and 4. The states 6, 5, 4, 3, 2, 1 and 0 are drawn in a row. An arrow from amount n to amount n minus c means that coin c was used last: straight arrows for coin 1, arrows above the row for coin 3 and arrows below it for coin 4. States 3, 2 and 1 are orange because two or three larger states depend on each of them, and 0 is the green base case. Beside the graph, the DP table stores one answer per state: 0, 1, 2, 1, 1, 2, 2, so dp[6] = 2 and each state is computed once.](images/dp-shop-notebook.svg)

DP is not a data structure or a single algorithm. It is a way of organising a computation so that no subproblem is solved twice, and the diagram above is its core: one node per subproblem (state), one edge per dependency, and one table entry per state.

A problem is a good fit for DP when it has two properties:

- **Overlapping subproblems.** The same subproblem is needed by several larger ones. "Fewest coins for 2" is needed when solving 6, 5 and 3.
- **Optimal substructure.** An optimal answer is built from optimal answers to subproblems. The best way to make 6 is one coin plus the best way to make the remainder.

The plain recursive solution below does not store anything. A `Counter` records how many times each amount is computed:

```python
from collections import Counter

asked = Counter()

def fewest(amount, coins=(1, 3, 4)):
    asked[amount] += 1                         # record every call
    if amount == 0:
        return 0
    best = float("inf")
    for coin in coins:
        if coin <= amount:
            best = min(best, fewest(amount - coin, coins) + 1)
    return best

print(fewest(6))
print(sorted(asked.items()))
```

Output:

```
2
[(0, 9), (1, 6), (2, 4), (3, 2), (4, 1), (5, 1), (6, 1)]
```

The answer is 2 coins (3 + 3), but amount 0 was computed 9 times and amount 1 six times: 24 calls for only 7 distinct states. The number of calls grows exponentially with the amount; for 60 it is about 4.7 trillion. DP computes each of the 61 states once and stores the result.

There are two ways to organise that work: **top-down** (recursion with a cache, Section 3) and **bottom-up** (a loop that fills a table, Section 4).

---

## 2. Fibonacci the Slow Way

The Fibonacci sequence starts with 0 and 1, and each later term is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, 21. The definition translates directly into a recursive function. A dictionary counts the calls:

![The recursion tree of fib(5). fib(5) calls fib(4) and fib(3); fib(4) calls fib(3) and fib(2); and so on down to fib(1) and fib(0). Of the 15 calls, 9 are red because the same call was already computed elsewhere in the tree, such as the whole right-hand fib(3) branch.](images/dp-fib-tree.svg)

```python
def fib(n, counter):
    counter["calls"] += 1
    if n < 2:                                  # base cases: fib(0) = 0, fib(1) = 1
        return n
    return fib(n - 1, counter) + fib(n - 2, counter)

for n in (5, 10, 20, 25):
    counter = {"calls": 0}
    print(n, fib(n, counter), counter["calls"])
```

Output:

```
5 5 15
10 55 177
20 6765 21891
25 75025 242785
```

`fib(25)` makes 242,785 calls. Each increase of `n` by one multiplies the call count by about 1.618, the golden ratio. The tree shows the cause: `fib(5)` requests `fib(4)` and `fib(3)`, and `fib(4)` requests `fib(3)` again. Every red node repeats work already done in another branch.

Time: Θ(φ^n) with φ ≈ 1.618, which is usually quoted as the looser upper bound O(2^n). Space: O(n), the maximum depth of the call stack.

---

## 3. Memoisation: Top-Down DP

![The memoised call tree of fib(5). The calls go down one spine: fib(5), fib(4), fib(3), fib(2), fib(1), fib(0). The second requests for fib(3) and fib(2) are green leaves answered from the memo dictionary. Only 9 calls instead of 15. A table shows the memo filling: memo[2] = 1, memo[3] = 2, memo[4] = 3, memo[5] = 5.](images/dp-memo-tree.svg)

**Memoisation** stores each result of a function, keyed by its arguments, and returns the stored result when the same arguments appear again. Applied to `fib`, the function checks a dictionary before computing `fib(n)` and writes the result into it afterwards:

```python
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:                          # not computed yet
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]                             # O(1) dictionary lookup

memo = {}
print(fib_memo(25, memo), len(memo))
print(fib_memo(90))
```

Output:

```
75025 24
2880067194370816120
```

Only 24 values were computed, one for each of `fib(2)` to `fib(25)`, instead of 242,785 calls. Every repeated request is a dictionary lookup.

The function takes `memo=None` and creates the dictionary inside the body. Writing `memo={}` in the signature is a bug: Python evaluates a default value once, when the function is defined, so every call would share the same dictionary (Day 9).

### `functools.lru_cache` does it for you

The standard library provides memoisation as a decorator. `lru_cache(maxsize=None)` keeps every result; `functools.cache` is an equivalent shorter name.

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_cached(n):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)

print(fib_cached(90))
print(fib_cached.cache_info())
```

Output:

```
2880067194370816120
CacheInfo(hits=88, misses=91, maxsize=None, currsize=91)
```

The 91 **misses** are the 91 states `fib(0)` to `fib(90)`, each computed once. The 88 **hits** are repeated requests served from the cache. The cache uses the arguments as dictionary keys, so they must be hashable: pass a tuple or an index, not a list.

Time: O(n), one computation per state. Space: O(n) for the cache plus O(n) for the call stack. Because the function still recurses, `fib_cached(5000)` on an empty cache raises `RecursionError`. Tabulation, in the next section, removes the recursion.

---

## 4. Tabulation: Bottom-Up DP

![A table of 11 cells for fib(0) to fib(10) filled left to right. First only the base cases 0 and 1 are set. At i = 2 the cell reads the two cells before it, 1 + 0, and gets 1. At i = 5 it reads 3 and 2 and gets 5. When done, the table holds 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, and the last cell is fib(10).](images/dp-fib-table.svg)

**Tabulation** (bottom-up DP) fills a table with a loop, starting from the base cases and moving towards the full problem. The fill order guarantees that every entry a cell reads has already been computed, so no recursion is needed.

```python
def fib_table(n):
    if n < 2:
        return n
    dp = [0] * (n + 1)                         # dp[i] will hold fib(i)
    dp[1] = 1                                  # base cases: dp[0] = 0, dp[1] = 1
    for i in range(2, n + 1):                  # smallest state first
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp

print(fib_table(10))
print(fib_table(90)[-1])
```

Output:

```
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
2880067194370816120
```

Each cell reads the two cells before it. There is no recursion and therefore no recursion limit. Time: O(n). Space: O(n) for the table.

### Two variables instead of a table

Cell `i` reads only cells `i - 1` and `i - 2`; nothing older is read again. Keeping only the last two values is therefore enough:

![Two variables move along the Fibonacci numbers. At the start prev is 0 and curr is 1. After step 1 they hold 1 and 1, after step 2 they hold 1 and 2, and after step 5 they hold 5 and 8. Older numbers are dashed because they have been dropped: only two values are kept at any time, so the extra space is O(1).](images/dp-two-vars.svg)

```python
def fib_fast(n):
    prev, curr = 0, 1                          # fib(0), fib(1)
    for _ in range(n):
        prev, curr = curr, prev + curr         # advance one position
    return prev

print([fib_fast(i) for i in range(11)])
print(fib_fast(300))
```

Output:

```
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
222232244629420445529739893461909967206666939096499764990979600
```

Time: O(n). Space: **O(1)**. The same reduction applies to any recurrence that looks back a fixed number of steps, or only one row up in a 2-D table.

| Version | Time | Extra space | Notes |
|---|---|---|---|
| Plain recursion | Θ(φ^n), about O(1.62^n) | O(n) stack | repeats work |
| Memo dict or `lru_cache` | O(n) | O(n) memo + O(n) stack | closest to the recursive definition |
| Bottom-up table | O(n) | O(n) | no recursion limit |
| Two variables | O(n) | O(1) | only when older values are never read |

---

## 5. A Five-Step Method for DP Problems

Every problem in this topic is solved by answering the same five questions, in order, before writing code. Write the answers as comments; they become the specification of the solution.

![The five steps of a DP solution, with climbing stairs as the example. 1 State: dp[i] is the number of ways to reach stair i. 2 Choice: the last move was 1 step or 2 steps. 3 Recurrence: dp[i] = dp[i-1] + dp[i-2]. 4 Base cases: dp[0] = 1 and dp[1] = 1. 5 Order: i from 2 up to n, and the answer is dp[n].](images/dp-recipe.svg)

1. **State.** What does `dp[i]` (or `dp[i][j]`) mean, in one sentence? Example: "`dp[i]` is the number of ways to reach stair `i`."
2. **Choice.** What decisions are possible at one state? Example: "The last move was 1 step or 2 steps."
3. **Recurrence.** How is a state's answer computed from smaller states? Example: `dp[i] = dp[i - 1] + dp[i - 2]`.
4. **Base cases.** Which states have a known answer? Example: `dp[0] = 1`, `dp[1] = 1`.
5. **Order.** In what order must the table be filled so that every cell it reads is ready? Example: `i` from 2 up to `n`. Also state which cell holds the final answer, such as `dp[n]`.

If you cannot state step 1 in one precise sentence, the rest will not work. Most incorrect DP solutions come from a vague or incomplete state definition.

### Example: Climbing Stairs

A staircase has `n` steps, and each move climbs 1 or 2 steps. Count the distinct sequences of moves that reach step `n`. For `n = 3` there are 3: 1+1+1, 1+2 and 2+1.

![A staircase of stairs 0 to 6. The number of ways to stand on each stair is written above it: 1, 1, 2, 3, 5, 8 and 13. Stair 6 is highlighted: its 13 ways are the 8 ways to reach stair 5 followed by a 1-step, plus the 5 ways to reach stair 4 followed by a 2-step.](images/dp-stairs.svg)

- **State:** `dp[i]` is the number of ways to reach step `i`.
- **Choice:** the last move was a 1-step from `i - 1` or a 2-step from `i - 2`.
- **Recurrence:** `dp[i] = dp[i - 1] + dp[i - 2]`.
- **Base cases:** `dp[0] = 1` (the empty sequence of moves) and `dp[1] = 1`.
- **Order:** `i` from 2 up to `n`. The answer is `dp[n]`.

```python
def climb_stairs(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    if n >= 1:
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]          # arrived from one step below, or two
    return dp[n]

print([climb_stairs(n) for n in range(1, 9)])
print(climb_stairs(45))
```

Output:

```
[1, 2, 3, 5, 8, 13, 21, 34]
1836311903
```

This is the Fibonacci sequence shifted by one position, so two variables are again enough. Time: O(n). Space: O(n), or O(1) with two variables. If a 3-step move were also allowed, the recurrence would gain a third term: `dp[i - 1] + dp[i - 2] + dp[i - 3]`.

---

## 6. House Robber

Given a list of non-negative amounts, choose a subset with no two adjacent elements so that the sum is as large as possible. The problem is widely known as "house robber" (houses in a row, neighbours connected to the same alarm), and the same structure appears whenever adjacent choices conflict, such as booking non-consecutive time slots.

![The amounts 2, 7, 9, 3 and 1 in a row, at indexes 0 to 4. Indexes 0, 2 and 4 are green: choosing them gives 12, the best total with no two adjacent elements. Below, the dp row reads 2, 7, 11, 11, 12. The cell for index 2 is the larger of skipping it, 7, and taking it, 2 + 9 = 11.](images/dp-house-robber.svg)

For `[2, 7, 9, 3, 1]` the best sum is 2 + 9 + 1 = 12.

- **State:** `dp[i]` is the largest sum available from elements 0 to `i`.
- **Choice:** skip element `i`, or take it.
- **Recurrence:** skipping gives `dp[i - 1]`. Taking gives `money[i] + dp[i - 2]`, because element `i - 1` must then be skipped. So `dp[i] = max(dp[i - 1], dp[i - 2] + money[i])`.
- **Base cases:** `dp[0] = money[0]` and `dp[1] = max(money[0], money[1])`.
- **Order:** left to right. The answer is the last cell.

```python
def house_robber(money):
    if not money:
        return 0
    if len(money) == 1:
        return money[0]
    dp = [0] * len(money)
    dp[0] = money[0]
    dp[1] = max(money[0], money[1])
    for i in range(2, len(money)):
        skip = dp[i - 1]
        take = dp[i - 2] + money[i]
        dp[i] = max(skip, take)
    print("dp =", dp)
    return dp[-1]

print(house_robber([2, 7, 9, 3, 1]))
print(house_robber([5, 1, 1, 5]))
```

Output:

```
dp = [2, 7, 11, 11, 12]
12
dp = [5, 5, 6, 10]
10
```

The second input shows why "take every other element" is not a valid strategy. Elements 0 and 3 give 5 + 5 = 10, which beats both alternating patterns (5 + 1 and 1 + 5). The table evaluates both choices at every position.

Each cell reads only the two cells before it, so two variables are enough:

```python
def house_robber_small(money):
    two_back, one_back = 0, 0                  # best sums up to two positions ago and one position ago
    for amount in money:
        two_back, one_back = one_back, max(one_back, two_back + amount)
    return one_back

print(house_robber_small([2, 7, 9, 3, 1]), house_robber_small([5, 1, 1, 5]), house_robber_small([]))
```

Output:

```
12 10 0
```

Time: O(n). Space: O(1). Initialising both variables to 0 also removes the special cases for an empty list and a single element.

---

## 7. Coin Change: Fewest Coins

Given coin denominations and a target amount, return the fewest coins whose values sum exactly to the amount, or -1 if no combination works. Each denomination can be used any number of times. This is the problem from Section 1, now solved with a table.

![The fewest-coins table for coins 1, 3 and 4 and amounts 0 to 6, filled step by step. At the start dp[0] is 0 and every other cell is infinity. Amount 1 uses coin 1: 1 coin. Amount 3 uses coin 3 from dp[0]: 1 coin. Amount 5 uses coin 1 or 4: 2 coins. Amount 6 uses coin 3 from dp[3]: 2 coins. The final table is 0, 1, 2, 1, 1, 2, 2.](images/dp-coin-table.svg)

- **State:** `dp[total]` is the fewest coins that make `total`.
- **Choice:** which coin is used last.
- **Recurrence:** `dp[total] = min(dp[total - coin] + 1)` over every `coin <= total`.
- **Base case:** `dp[0] = 0`. Every other cell starts at infinity, meaning "not reachable yet".
- **Order:** `total` from 1 up to the amount.

```python
def coin_change(coins, amount):
    infinity = float("inf")
    dp = [0] + [infinity] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and dp[total - coin] + 1 < dp[total]:
                dp[total] = dp[total - coin] + 1
    answer = dp[amount] if dp[amount] != infinity else -1
    return dp, answer

table, answer = coin_change([1, 3, 4], 6)
print(table)
print(answer)
print(coin_change([5, 10], 3)[1])
```

Output:

```
[0, 1, 2, 1, 1, 2, 2]
2
-1
```

The table reads: 1 needs 1 coin, 2 needs 2, 3 needs 1, 4 needs 1, 5 needs 2 (4 + 1) and 6 needs 2 (3 + 3). With only 5s and 10s the amount 3 is unreachable, so its cell stays at infinity and the function returns -1.

Time: O(amount x k) for `k` denominations, because each of the `amount` cells tries every coin. Space: O(amount).

### One cell up close

`dp[6] = 2` is the minimum over three candidates: for each coin, the answer for the remaining amount plus one. To recover **which** coins were used, store the last coin chosen for each amount and follow those entries back from the target. This step is called **reconstruction**.

![How dp[6] is decided. Using coin 1 leaves 5, which needs 2 coins, so 3 in total. Using coin 3 leaves 3, which needs 1 coin, so 2 in total. Using coin 4 leaves 2, which needs 2 coins, so 3 in total. The smallest is 2, so dp[6] = 2 with coin 3 last; walking back gives 3 + 3.](images/dp-coin-cell.svg)

```python
def coin_change_with_coins(coins, amount):
    infinity = float("inf")
    dp = [0] + [infinity] * amount
    last = [0] * (amount + 1)                  # the coin used last for each amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and dp[total - coin] + 1 < dp[total]:
                dp[total] = dp[total - coin] + 1
                last[total] = coin
    if dp[amount] == infinity:
        return None
    used = []
    while amount > 0:                          # walk back through the table
        used.append(last[amount])
        amount -= last[amount]
    return used

for coin in (1, 3, 4):
    left = 6 - coin
    print(f"use {coin}, then {left} is left: {table[left]} + 1 = {table[left] + 1} coins")
print(coin_change_with_coins([1, 3, 4], 6))
print(coin_change_with_coins([1, 5, 10, 25], 63))
```

Output:

```
use 1, then 5 is left: 2 + 1 = 3 coins
use 3, then 3 is left: 1 + 1 = 2 coins
use 4, then 2 is left: 2 + 1 = 3 coins
[3, 3]
[1, 1, 1, 10, 25, 25]
```

The walk back lists the coins from the last one chosen to the first, so 63 comes out as three 1s, a 10 and two 25s. A greedy strategy that always takes the largest coin that fits would give 4 + 1 + 1 for 6, which is three coins; DP finds 3 + 3. Topic 14 explains for which coin systems the greedy choice is guaranteed to be optimal.

---

## 8. Coin Change: Counting the Ways

A related question uses the same denominations: **how many distinct combinations** of coins make the amount? Order does not matter, so 1 + 2 + 2 and 2 + 1 + 2 are the same combination. With coins 1, 2 and 5, the amount 5 has 4 combinations: 5, 2+2+1, 2+1+1+1 and 1+1+1+1+1.

![The ways table for coins 1, 2 and 5 and amounts 0 to 5. At the start only ways[0] = 1. After coin 1 every amount has 1 way. After coin 2 the row is 1, 1, 2, 2, 3, 3. After coin 5 the last cell becomes 4. Changed cells are yellow. The four ways to make 5 are listed: 5, 2+2+1, 2+1+1+1 and 1+1+1+1+1.](images/dp-coin-ways.svg)

- **State:** `ways[total]` is the number of combinations that make `total` using the coins processed so far.
- **Choice:** use the current coin one more time, or not.
- **Recurrence:** for each coin, `ways[total] += ways[total - coin]`.
- **Base case:** `ways[0] = 1`, the empty combination.
- **Order:** coins in the **outer** loop, amounts in the inner loop.

```python
def count_ways(coins, amount):
    ways = [1] + [0] * amount
    for coin in coins:                         # one denomination at a time
        for total in range(coin, amount + 1):
            ways[total] += ways[total - coin]
        print(f"after coin {coin}: {ways}")
    return ways[amount]

print(count_ways([1, 2, 5], 5))
```

Output:

```
after coin 1: [1, 1, 1, 1, 1, 1]
after coin 2: [1, 1, 2, 2, 3, 3]
after coin 5: [1, 1, 2, 2, 3, 4]
4
```

Each output line is one pass over the amounts. With only 1s there is one combination for every amount. Adding the 2 coin creates more combinations from 2 upwards, and adding the 5 coin creates one more combination for 5.

The loop order determines what is counted. With amounts in the outer loop and coins in the inner loop, every ordering of the same coins is counted separately, so 1 + 2 + 2 and 2 + 2 + 1 are two results:

```python
def count_orders(coins, amount):
    ways = [1] + [0] * amount
    for total in range(1, amount + 1):         # amounts outside: counts orderings
        for coin in coins:
            if coin <= total:
                ways[total] += ways[total - coin]
    return ways[amount]

print(count_orders([1, 2, 5], 5))
```

Output:

```
9
```

The result 9 counts sequences of coins that sum to 5. That is the correct answer for "how many ways to climb 5 stairs with moves of 1, 2 or 5", but not for counting combinations of coins. Time for both: O(amount x k). Space: O(amount).

---

## 9. 0/1 Knapsack

The **0/1 knapsack** problem: given items that each have a weight and a value, and a capacity limit, choose a subset of items whose total weight does not exceed the capacity and whose total value is as large as possible. Each item is either taken whole (1) or left out (0). The example in this section plans a sprint with 7 developer-days of capacity, where each feature has an estimated effort in days (its weight) and a business value in points.

![A 0/1 knapsack instance with a capacity of 7 days. The items are export, 1 day and value 1; search, 3 days and value 4; alerts, 4 days and value 5; and billing, 5 days and value 7. Each item has a take bit, 0 or 1. Four candidate subsets are compared: billing alone, 5 days and value 7; billing and export, 6 days and value 8; search and billing, 8 days, red because it exceeds the capacity; search and alerts, 7 days and value 9, green, the best. The best choice is the bit vector 0 1 1 0.](images/dp-backpack.svg)

The same structure appears in budget allocation, in choosing which tasks fit in a fixed time box, and in selecting cargo within a load limit. The name comes from packing a knapsack without exceeding the weight it can carry.

| Feature | Effort (days) | Value |
|---|---|---|
| export | 1 | 1 |
| search | 3 | 4 |
| alerts | 4 | 5 |
| billing | 5 | 7 |

Trying every subset is O(2^n). Billing alone has value 7, billing and export have 8, and search with alerts uses exactly 7 days for a value of 9, which is the optimum.

- **State:** `dp[i][limit]` is the best value using only the first `i` items with capacity `limit`.
- **Choice:** leave item `i`, or take it if it fits.
- **Recurrence:** leaving gives `dp[i - 1][limit]`. Taking gives `value + dp[i - 1][limit - weight]`. Keep the larger.
- **Base cases:** row 0 (no items) and column 0 (no capacity) are all 0.
- **Order:** rows top to bottom, each row left to right. The answer is the bottom-right cell.

```python
items = [("export", 1, 1), ("search", 3, 4), ("alerts", 4, 5), ("billing", 5, 7)]

def knapsack(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]   # one new list per row
    for i in range(1, n + 1):
        name, weight, value = items[i - 1]
        for limit in range(capacity + 1):
            dp[i][limit] = dp[i - 1][limit]                # leave the item
            if weight <= limit:
                take = value + dp[i - 1][limit - weight]   # or take it
                dp[i][limit] = max(dp[i][limit], take)
    return dp

dp = knapsack(items, 7)
print(dp[-1][-1])
```

Output:

```
9
```

### Filling the knapsack table

Printing the table shows how it is built. Each row adds one item. A cell either copies the cell directly above it (leave the item) or adds the item's value to a cell in the row above, `weight` columns to the left (take the item).

![The knapsack table with one row per item and one column per capacity from 0 to 7 days. The alerts row at 7 days is highlighted: leaving alerts gives 5, the cell above; taking it gives 5 plus the search row at 3 days, which is 4, so 9. The bottom-right cell, 9, is the answer.](images/dp-knap-table.svg)

```python
print("days    ", *range(8), sep="  ")
print("none    ", *dp[0], sep="  ")
for (name, weight, value), row in zip(items, dp[1:]):
    print(f"{name:<8}", *row, sep="  ")
```

Output:

```
days      0  1  2  3  4  5  6  7
none      0  0  0  0  0  0  0  0
export    0  1  1  1  1  1  1  1
search    0  1  1  4  5  5  5  5
alerts    0  1  1  4  5  6  6  9
billing   0  1  1  4  5  7  8  9
```

The bottom-right cell is 9. To find the chosen items, walk back up from it. If a cell differs from the cell above, that row's item was taken, so move up and left by its weight. If it is equal, the item was left out, so move straight up.

```python
def chosen_items(items, dp):
    limit = len(dp[0]) - 1
    chosen = []
    for i in range(len(items), 0, -1):
        if dp[i][limit] != dp[i - 1][limit]:   # changed, so item i was taken
            name, weight, value = items[i - 1]
            chosen.append(name)
            limit -= weight
    return chosen[::-1]

print(chosen_items(items, dp))
```

Output:

```
['search', 'alerts']
```

Time: O(n x W) for `n` items and capacity `W`. Space: O(n x W). Each row reads only the row above, so a single 1-D row suffices if `limit` runs from **high to low**; running it low to high would let one item be taken twice. The running time depends on the numeric value of `W`, not on the number of digits needed to write it, which makes the algorithm **pseudo-polynomial**: a capacity of a billion makes the table impractically large.

---

## 10. Longest Common Subsequence

The **longest common subsequence** (LCS) of two sequences is the longest sequence of elements that appears in both, in the same order but not necessarily adjacent. Diff tools are built on it: elements in the LCS are reported as kept, and everything else as removed from the old version or added in the new one.

![The LCS table for HOUSE down the side and HORSE across the top. The walk back from the bottom-right cell, 4, is marked: diagonal steps on matching letters E, S, O and H are green; at U against R it moves left and then up, yellow. On the right the diff reads: H kept, O kept, U removed, R added, S kept, E kept.](images/dp-lcs-grid.svg)

For `HOUSE` and `HORSE` the LCS is `HOSE`, of length 4: the `U` was removed and the `R` was added.

- **State:** `dp[i][j]` is the LCS length of the first `i` elements of `first` and the first `j` elements of `second`.
- **Choice:** if the two last elements match, use them both. If not, drop the last element of one sequence or the other.
- **Recurrence:** if `first[i - 1] == second[j - 1]`, then `dp[i][j] = dp[i - 1][j - 1] + 1` (diagonal step). Otherwise `dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])` (up or left).
- **Base cases:** row 0 and column 0 are 0, because an empty sequence has nothing in common with anything.
- **Order:** row by row, left to right.

```python
def lcs_table(first, second):
    dp = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1                 # match: diagonal + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])      # best of up and left
    return dp

old_word, new_word = "HOUSE", "HORSE"
grid = lcs_table(old_word, new_word)
print("   ", *new_word)
for letter, row in zip(" " + old_word, grid):
    print(letter, *row)
```

Output:

```
    H O R S E
  0 0 0 0 0 0
H 0 1 1 1 1 1
O 0 1 2 2 2 2
U 0 1 2 2 2 2
S 0 1 2 2 3 3
E 0 1 2 2 3 4
```

The bottom-right cell holds the LCS length, 4. To recover the elements, walk back from the bottom-right: a match means "this element is in the LCS, move diagonally up-left", and a mismatch means "move towards the larger neighbour". The same walk produces the diff:

```python
def diff(old, new):
    dp = lcs_table(old, new)
    i, j = len(old), len(new)
    lines = []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and old[i - 1] == new[j - 1]:
            lines.append(f"  {old[i - 1]}")    # kept
            i -= 1
            j -= 1
        elif j > 0 and (i == 0 or dp[i][j - 1] >= dp[i - 1][j]):
            lines.append(f"+ {new[j - 1]}")    # added in the new version
            j -= 1
        else:
            lines.append(f"- {old[i - 1]}")    # removed from the old version
            i -= 1
    return lines[::-1]

print("\n".join(diff("HOUSE", "HORSE")))
old_requirements = ["numpy==1.26", "pandas==2.1", "requests==2.31", "pytest==8.0"]
new_requirements = ["numpy==1.26", "requests==2.31", "scikit-learn==1.4", "pytest==8.0"]
print("\n".join(diff(old_requirements, new_requirements)))
```

Output:

```
  H
  O
- U
+ R
  S
  E
  numpy==1.26
- pandas==2.1
  requests==2.31
+ scikit-learn==1.4
  pytest==8.0
```

The function works on any sequences, including lists of lines, which is what `git diff` compares. Time: O(m x n) for sequences of lengths `m` and `n`. Space: O(m x n) for the full table, or O(min(m, n)) with two rows if only the length is needed.

---

## 11. Edit Distance

The **edit distance** (Levenshtein distance) between two strings is the minimum number of single-character insertions, deletions and substitutions needed to turn one into the other. Spell checkers and fuzzy search use it to rank candidate words by how close they are to the input. For example, `"horse"` becomes `"ros"` in 3 edits: replace `h` with `r` (`rorse`), delete `r` (`rose`), delete `e` (`ros`).

![Turning horse into ros in three edits. Replace h with r gives rorse. Delete the second letter r gives rose. Delete e gives ros. Each frame shows the word with the changed letter highlighted: yellow for a replace, red for a delete.](images/dp-edit-steps.svg)

- **State:** `dp[i][j]` is the edit distance between the first `i` characters of `source` and the first `j` characters of `target`.
- **Choice:** if the last characters match, no edit is needed. Otherwise replace, delete or insert.
- **Recurrence:** if `source[i - 1] == target[j - 1]`, then `dp[i][j] = dp[i - 1][j - 1]`. Otherwise `dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])`, for replace, delete and insert.
- **Base cases:** `dp[i][0] = i` (delete all `i` characters) and `dp[0][j] = j` (insert all `j` characters).
- **Order:** row by row.

```python
def edit_distance(source, target):
    dp = [[0] * (len(target) + 1) for _ in range(len(source) + 1)]
    for i in range(len(source) + 1):
        dp[i][0] = i
    for j in range(len(target) + 1):
        dp[0][j] = j
    for i in range(1, len(source) + 1):
        for j in range(1, len(target) + 1):
            if source[i - 1] == target[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]                    # same character: no cost
            else:
                dp[i][j] = 1 + min(dp[i - 1][j - 1],           # replace
                                   dp[i - 1][j],               # delete
                                   dp[i][j - 1])               # insert
    return dp[-1][-1]

print(edit_distance("horse", "ros"))
print(edit_distance("kitten", "sitting"))
print(edit_distance("", "abc"), edit_distance("same", "same"))
```

Output:

```
3
3
3 0
```

A basic spell checker computes the distance from the typed word to every dictionary word and returns the closest ones:

```python
def suggest(typed, words, limit=2):
    scored = sorted((edit_distance(typed, word), word) for word in words)
    return [(word, distance) for distance, word in scored if distance <= limit]

dictionary = ["receive", "recipe", "deceive", "review", "river"]
print(suggest("recieve", dictionary))
print(suggest("pyton", ["python", "piston", "button", "pylon"]))
```

Output:

```
[('receive', 2), ('recipe', 2)]
[('pylon', 1), ('python', 1), ('piston', 2)]
```

`"receive"` and `"recipe"` tie at distance 2, because transposing two adjacent letters (`ie` to `ei`) costs two substitutions. Production spell checkers use the Damerau-Levenshtein distance, which counts a transposition as one edit, and also weight candidates by word frequency. Time: O(m x n) per pair of words. Space: O(m x n), or O(n) with two rows.

---

## 12. Grid Paths

Given a grid of `rows x cols` cells, count the distinct paths from the top-left cell to the bottom-right cell when every move goes one cell **right** or one cell **down**. The same recurrence, with `min` or `max` in place of `+`, gives minimum-cost and maximum-reward paths through a grid.

![A 3 by 4 grid of cells. Paths start at the top-left cell and may move only right or down; the two allowed moves are shown as arrows beside the grid. Each cell shows the number of paths that reach it: the top row and left column are all 1, then 2, 3, 4 in the middle row and 3, 6, 10 in the bottom row. The bottom-right cell, 10, is the sum of the cell above it, 4, and the cell to its left, 6.](images/dp-robot-grid.svg)

- **State:** `dp[row][col]` is the number of paths from the start to that cell.
- **Choice:** the last move came from above or from the left.
- **Recurrence:** `dp[row][col] = dp[row - 1][col] + dp[row][col - 1]`.
- **Base cases:** every cell in the top row and the left column has exactly 1 path (a straight line).
- **Order:** row by row, left to right.

```python
def unique_paths(rows, cols):
    dp = [[1] * cols for _ in range(rows)]
    for row in range(1, rows):
        for col in range(1, cols):
            dp[row][col] = dp[row - 1][col] + dp[row][col - 1]   # from above + from the left
    return dp

for row in unique_paths(3, 4):
    print(row)
print(unique_paths(3, 7)[-1][-1], unique_paths(10, 10)[-1][-1])
```

Output:

```
[1, 1, 1, 1]
[1, 2, 3, 4]
[1, 3, 6, 10]
28 48620
```

A 3 by 4 grid has 10 paths. Time: O(rows x cols). Space: O(rows x cols), or O(cols) with a single row updated in place.

### Blocked aisles

If some cells are obstacles, a blocked cell has 0 paths through it. The top row and left column are then no longer all 1s: once an obstacle appears on an edge, every cell after it on that edge is unreachable.

![The same 3 by 4 grid with the cell in the middle row, second column blocked. The blocked cell has 0 paths. The counts become 1, 1, 1, 1 on the top row, 1, blocked, 1, 2 in the middle row and 1, 1, 2, 4 on the bottom row. The obstacle reduces the paths to the bottom-right cell from 10 to 4.](images/dp-blocked-grid.svg)

```python
def paths_with_blocks(grid):
    rows, cols = len(grid), len(grid[0])
    dp = [[0] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1:                     # obstacle: no paths through it
                continue
            if row == 0 and col == 0:
                dp[row][col] = 1
                continue
            from_above = dp[row - 1][col] if row > 0 else 0
            from_left = dp[row][col - 1] if col > 0 else 0
            dp[row][col] = from_above + from_left
    return dp

floor_plan = [[0, 0, 0, 0],
              [0, 1, 0, 0],
              [0, 0, 0, 0]]
for row in paths_with_blocks(floor_plan):
    print(row)
```

Output:

```
[1, 1, 1, 1]
[1, 0, 1, 2]
[1, 1, 2, 4]
```

One obstacle reduces the paths from 10 to 4. This is the same grid model as in Topic 12, but the question is different: counting all paths rather than finding one. Enumerating every path with BFS or DFS takes exponential time, while the table takes O(rows x cols).

---

## 13. Longest Increasing Subsequence

The **longest increasing subsequence** (LIS) of a list is the longest subsequence whose elements are strictly increasing. Elements keep their original order but need not be adjacent. For `[10, 9, 2, 5, 3, 7, 101, 18]` one LIS is `2, 3, 7, 18`, of length 4. The LIS length measures how close a sequence is to sorted, and the problem appears in time-series analysis and in patience-sorting-based diff algorithms.

![The list 10, 9, 2, 5, 3, 7, 101, 18 with its dp values below: 1, 1, 1, 2, 2, 3, 4, 4. dp[i] is the length of the longest increasing subsequence that ends at item i. Arrows link 2, 5, 7 and 101, an increasing subsequence of length 4. For item 7 the function looks back at the smaller earlier items 2, 5 and 3 and takes 1 plus the best, 2, to get 3.](images/dp-lis.svg)

- **State:** `dp[i]` is the length of the longest increasing subsequence that **ends at index `i`**.
- **Choice:** which earlier element `j` comes directly before `i`. It must be smaller.
- **Recurrence:** `dp[i] = 1 + max(dp[j])` over all `j < i` with `nums[j] < nums[i]`, or 1 if there is no such `j`.
- **Base case:** every `dp[i]` starts at 1 (the element alone).
- **Order:** `i` left to right. The answer is `max(dp)`, not `dp[-1]`, because the longest subsequence can end at any index.

```python
def lis(nums):
    if not nums:
        return 0, []
    dp = [1] * len(nums)
    prev = [-1] * len(nums)                    # the index before i in its best subsequence
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j
    end = max(range(len(nums)), key=lambda index: dp[index])
    sequence = []
    while end != -1:                           # reconstruction: follow prev back
        sequence.append(nums[end])
        end = prev[end]
    print("dp =", dp)
    return max(dp), sequence[::-1]

print(lis([10, 9, 2, 5, 3, 7, 101, 18]))
print(lis([5, 4, 3, 2]))
print(lis([1, 2, 3, 4]))
```

Output:

```
dp = [1, 1, 1, 2, 2, 3, 4, 4]
(4, [2, 5, 7, 101])
dp = [1, 1, 1, 1]
(1, [5])
dp = [1, 2, 3, 4]
(4, [1, 2, 3, 4])
```

The function returned `2, 5, 7, 101`, a different subsequence of the same length. An LIS is not unique in general.

Time: O(n^2), because each element compares itself with every element before it. Space: O(n). An O(n log n) method also exists: it maintains, for each length, the smallest possible final element of an increasing subsequence of that length, and updates that sorted list with binary search (`bisect`, Topic 9).

---

## 14. How to Spot a DP Problem

Problem statements rarely mention dynamic programming. These signs indicate that it applies:

![A checklist and a decision. Signs of DP: it asks for a count, minimum, maximum or yes or no; it is a chain of choices; brute force is O(2 to the n); the same arguments repeat; n fits a table. Then: if the problem asks to list every option, use backtracking; if it asks for a count or best value and subproblems repeat, use DP; if one safe choice works at every step, use greedy.](images/dp-spot.svg)

- [ ] It asks for a **count** ("how many ways"), an **optimum** ("minimum cost", "maximum profit", "longest", "fewest") or a **feasibility answer** ("can you reach", "can you make").
- [ ] The solution is a **sequence of decisions** (take or skip, which coin, which move), and earlier decisions restrict later ones.
- [ ] The brute force tries **every combination**, which is O(2^n) or worse.
- [ ] In the brute-force recursion tree, the **same arguments** occur more than once.
- [ ] The state space fits in memory: `n` up to a few thousand for a 1-D table, or two dimensions up to about 1,000 each for a 2-D table.

If the problem asks you to **list every** combination (all subsets, all paths), use backtracking (Topic 7): DP counts or optimises, it does not enumerate. If a single local rule always picks a correct next step, a greedy algorithm (Topic 14) may work and is usually faster.

The third and fourth signs can be measured directly by counting the calls of the brute force and of the memoised version:

```python
def ways_brute(n, counter):
    counter["calls"] += 1
    if n <= 1:
        return 1
    return ways_brute(n - 1, counter) + ways_brute(n - 2, counter)

@lru_cache(maxsize=None)
def ways_memo(n):
    if n <= 1:
        return 1
    return ways_memo(n - 1) + ways_memo(n - 2)

for n in (10, 20, 25):
    counter = {"calls": 0}
    ways_brute(n, counter)
    ways_memo.cache_clear()
    ways_memo(n)
    memo_calls = ways_memo.cache_info().misses     # calls that did real work
    print(f"n={n}: brute force {counter['calls']:,} calls, memo {memo_calls} calls")
```

Output:

```
n=10: brute force 177 calls, memo 11 calls
n=20: brute force 21,891 calls, memo 21 calls
n=25: brute force 242,785 calls, memo 26 calls
```

A reduction of this size confirms overlapping subproblems, and DP is the appropriate technique.

### Top-down or bottom-up?

Both approaches compute the same states and have the same asymptotic time. The choice depends on the problem and on practical constraints:

![Top-down starts at f(5) and requests f(4), then f(3), down to the base case, and the results return up the call chain. Bottom-up starts at the base cases f(0) and f(1) and fills f(2), f(3), f(4), f(5) left to right with a loop. Both compute each state once.](images/dp-two-ways.svg)

| | Top-down (memoisation) | Bottom-up (tabulation) |
|---|---|---|
| How you write it | recursive function + `@lru_cache` | loops that fill a list |
| Order of states | determined by the recursion | chosen by you |
| States computed | only those actually reached | every state in the table |
| Recursion limit | yes: about 1,000 frames by default | no |
| Space optimisation | hard | straightforward: keep the last row or values |
| Speed in Python | slower (function-call overhead) | faster (plain loops) |
| Best for | a correct first version from a recursive definition | the final, optimised version |

A practical workflow is to write the recursive definition top-down with `@lru_cache`, verify it, and then convert it to bottom-up if you need more speed, less memory or deeper inputs. Here is house robber written top-down, for comparison with the bottom-up version in Section 6:

```python
def house_robber_top_down(money):
    @lru_cache(maxsize=None)
    def best(i):                               # best sum from index i to the end
        if i >= len(money):
            return 0
        return max(best(i + 1), money[i] + best(i + 2))   # skip it, or take it and skip the next
    return best(0)

print(house_robber_top_down([2, 7, 9, 3, 1]), house_robber_top_down([5, 1, 1, 5]))
```

Output:

```
12 10
```

---

## 15. Big O of Dynamic Programming

The cost of any DP solution follows from two numbers: how many states there are, and how much work the recurrence does per state.

![Time equals states times work per state. On the left, the LCS table for two 5-letter words has 25 cells, each filled in one step: O(m times n). On the right, longest increasing subsequence: item i looks back at i earlier items, drawn as a triangle of 28 look-backs for 8 items: O(n squared).](images/dp-big-o.svg)

**Time = number of states x work per state. Space = number of states stored** (less if only the last row or last few values are kept).

| Problem | States | Work per state | Time | Space |
|---|---|---|---|---|
| Fibonacci, climbing stairs | n | O(1) | O(n) | O(n), or O(1) |
| House robber | n | O(1) | O(n) | O(n), or O(1) |
| Coin change, both kinds | amount | O(k), one check per coin | O(amount x k) | O(amount) |
| 0/1 knapsack | n x W | O(1) | O(n x W) | O(n x W), or O(W) |
| LCS, edit distance | m x n | O(1) | O(m x n) | O(m x n), or O(n) |
| Grid paths | rows x cols | O(1) | O(rows x cols) | O(rows x cols), or O(cols) |
| Longest increasing subsequence | n | O(n): checks every earlier element | O(n^2) | O(n) |

In the table, `k` is the number of coin denominations and `W` is the knapsack capacity. The formula can be checked by counting the work directly:

```python
def lcs_work(first, second):
    cells = 0
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            cells += 1                         # one O(1) step per cell
    return cells

def lis_work(n):
    return sum(i for i in range(n))            # element i compares with i earlier elements

print(lcs_work("HOUSE", "HORSE"), lcs_work("x" * 1000, "y" * 1000))
print(lis_work(8), lis_work(1000))
```

Output:

```
25 1000000
28 499500
```

Two strings of 1,000 characters need a million cells, which Python fills in well under a second. Two files of 100,000 lines each would need 10 billion cells, which is why production diff tools use algorithms such as Myers' O((m + n) x d), where `d` is the number of differences.

---

## 16. Dynamic Programming in Real Software

| Where | Problem | DP idea |
|---|---|---|
| Spell checkers, "did you mean?" in search | closest dictionary word to a typo | edit distance |
| `git diff`, document comparison | lines kept, removed and added | longest common subsequence |
| Bioinformatics | aligning two DNA or protein sequences | edit distance with scores (Needleman-Wunsch, Smith-Waterman) |
| Routing and networks | shortest paths through many nodes | shortest paths built from shorter paths (Bellman-Ford, Floyd-Warshall) |
| Budgeting and planning | best set of projects within a budget | 0/1 knapsack |
| Text layout (TeX) | breaking a paragraph into evenly filled lines | minimum total cost over line breaks |
| Speech recognition, part-of-speech tagging | most likely sequence of hidden states | Viterbi algorithm, a table over time steps |
| Payments and vending machines | fewest coins or notes for change | coin change |

In each case the optimal answer for the full input is assembled from optimal answers for its parts. When a problem involves two sequences, or a series of decisions under a limit, consider a DP table first.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(n, memo={}):` | wrong answers between separate calls, or memory that is never released | the default dict is created once and shared by every call | `memo=None`, then `memo = {}` inside, or use `@lru_cache` |
| `@lru_cache` on `def f(nums):` called with a list | `TypeError: unhashable type: 'list'` | the cache uses the arguments as dictionary keys | pass a tuple, or pass an index and read the list from the enclosing scope |
| `dp = [[0] * cols] * rows` | changing one cell changes the whole column | every row is the same list object | `[[0] * cols for _ in range(rows)]` |
| `dp = [0] * n` then reading `dp[n]` | `IndexError: list index out of range` | the table needs a cell for state `n` as well as state 0 | `[0] * (n + 1)` |
| `return dp[amount]` in coin change | returns `inf` instead of -1 | an unreachable amount stays at infinity | `return dp[amount] if dp[amount] != float("inf") else -1` |
| amounts outer, coins inner, when counting combinations | answer too large: 9 instead of 4 | every ordering of the same coins is counted | coins in the outer loop |
| 1-D knapsack with `for limit in range(weight, capacity + 1)` | an item is taken twice | the lower cells were already updated for this item | loop `limit` from `capacity` down to `weight` |
| `return dp[-1]` in LIS | answer too small | the longest subsequence can end at any index | `return max(dp)` |
| top-down memo for `n = 10_000` | `RecursionError: maximum recursion depth exceeded` | one stack frame per state | rewrite it bottom-up |

---

## Summary

```python
# DP = solve each subproblem once, store it, build larger answers from smaller ones.
# Requires: overlapping subproblems + optimal substructure.
# Method: 1 state  2 choice  3 recurrence  4 base cases  5 order (and where the answer is)

from functools import lru_cache
@lru_cache(maxsize=None)                     # top-down: recursion + automatic memo
def solve(i): ...

dp = [0] * (n + 1)                           # bottom-up: fill from small to large
dp = [[0] * (m + 1) for _ in range(n + 1)]   # 2-D table: one new list per row

dp[i] = dp[i-1] + dp[i-2]                              # stairs, Fibonacci    O(n)
dp[i] = max(dp[i-1], dp[i-2] + money[i])               # house robber         O(n)
dp[total] = min(dp[total-coin] + 1 for coin in coins if coin <= total)   # fewest coins  O(amount x k)
for coin in coins:                                     # count combinations: coins in the OUTER loop
    for total in range(coin, amount + 1):
        ways[total] += ways[total-coin]                # O(amount x k)
dp[i][limit] = max(dp[i-1][limit], value + dp[i-1][limit-weight])        # 0/1 knapsack  O(n x W)
dp[i][j] = dp[i-1][j-1] + 1 if match else max(up, left)          # LCS        O(m x n)
dp[i][j] = dp[i-1][j-1] if match else 1 + min(diag, up, left)    # edit dist  O(m x n)
dp[row][col] = dp[row-1][col] + dp[row][col-1]         # grid paths           O(rows x cols)
dp[i] = 1 + max((dp[j] for j in range(i) if nums[j] < nums[i]), default=0)   # LIS: answer max(dp), O(n^2)

# Time = states x work per state. Only the last row is read? Keep one row to save space.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Define overlapping subproblems and optimal substructure. Give one example of each from the coin change problem.

**2.** This function should count the combinations of coins that make `amount` (order does not matter). What is wrong with it, and how do you fix it?

```python
def count_ways(coins, amount):
    ways = [1] + [0] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                ways[total] += ways[total - coin]
    return ways[amount]
```

**3.** A plain recursive solution makes about 2^n calls. After adding `@lru_cache` there are `n x m` distinct argument pairs, and each call does O(1) work apart from its recursive calls. What is the new time complexity?

**4.** Write the five steps for this problem: "Given a list of costs where `cost[i]` is the price of stepping on stair `i`, and you may climb 1 or 2 stairs at a time starting from stair 0 or 1, find the cheapest way to get past the last stair."

**5.** When would you choose bottom-up over top-down?

<details>
<summary>Answers</summary>

1. Overlapping subproblems: the same subproblem is needed by several larger ones, such as "fewest coins for 2" being needed by the amounts 3, 5, 6 and more. Optimal substructure: an optimal answer is built from optimal answers to subproblems, such as "fewest coins for 6 = 1 + the fewest coins for 6 minus the last coin".
2. The amounts are in the outer loop, so every ordering of the same coins is counted separately: for coins 1, 2, 5 and amount 5 it returns 9 instead of 4. Put the coins in the outer loop and the amounts in the inner loop.
3. O(n x m): the number of states times the O(1) work per state.
4. State: `dp[i]` is the cheapest cost to stand on stair `i` (before paying for it). Choice: arrive from `i - 1` or `i - 2`. Recurrence: `dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])`. Base cases: `dp[0] = dp[1] = 0`. Order: `i` from 2 to `len(cost)`; the answer is `dp[len(cost)]`.
5. When the recursion could exceed about 1,000 frames, when you want to reduce space by keeping only the last row, or when speed matters, since loops are cheaper than function calls in Python.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
