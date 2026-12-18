# Topic 13: Dynamic Programming

**Dynamic programming**, or DP, means: break a big problem into smaller ones, solve each small one once, write the answer down, and build the big answer from the small ones. A shopkeeper who knows that 6 rupees needs two coins does not work it out again for the next customer. This topic starts with a slow Fibonacci function and makes it fast. Then it gives a 5-step recipe and uses it on the classic DP problems. Every DP solution is a table of small answers, filled in the right order.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain overlapping subproblems and optimal substructure in plain words
- Turn a slow recursive function into a fast one with a memo dictionary or `functools.lru_cache`
- Fill a DP table bottom-up, and shrink it to a few variables when only the last values are needed
- Use the 5-step recipe: state, choice, recurrence, base cases, order
- Solve climbing stairs, house robber, both coin change problems and 0/1 knapsack
- Fill a 2-D table for longest common subsequence and edit distance, and read the answer back out of it
- Count paths on a grid and find the longest increasing subsequence in O(n^2)
- Recognise a DP problem from its wording, and state its time and space complexity

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Dynamic programming (DP)** | Solving a problem by combining the answers to smaller versions of it, solving each smaller version only once | fewest coins for 6 from the answers for 5, 3 and 2 |
| **Subproblem** | A smaller version of the same problem | fewest coins for 2 rupees |
| **Overlapping subproblems** | The same subproblem is needed many times | `fib(3)` is needed by `fib(5)` and by `fib(4)` |
| **Optimal substructure** | The best answer to the big problem is built from the best answers to smaller problems | the fewest coins for 6 is one coin plus the fewest coins for what is left |
| **State** | The few values that describe one subproblem | `i`, the number of houses looked at so far |
| **Choice** | The options you have at one state | take this house or skip it |
| **Recurrence** | The formula that gives the answer for a state from the answers of smaller states | `dp[i] = dp[i - 1] + dp[i - 2]` |
| **Base case** | A state small enough to answer directly, with no formula | `dp[0] = 0` |
| **Memoisation** | Saving each answer of a recursive function in a dictionary so it is never computed twice | `memo[n] = result` |
| **Top-down DP** | Recursion plus memoisation: start from the big problem and ask for smaller ones | `@lru_cache` on a recursive function |
| **Bottom-up DP (tabulation)** | Filling a table with loops, from the smallest states up to the big one | `for i in range(2, n + 1):` |
| **DP table** | The list (or list of lists) that holds the answer for every state | `dp = [0] * (n + 1)` |
| **`functools.lru_cache`** | A decorator from the standard library that memoises a function for you | `@lru_cache(maxsize=None)` |
| **Cache hit, cache miss** | A hit is a call answered from the saved answers; a miss is one that must be computed | `CacheInfo(hits=88, misses=91, ...)` |
| **Space optimisation** | Keeping only the last row or last few values of the table, because older ones are never read again | two variables instead of a list |
| **Subsequence** | Items taken from a sequence in their original order, not necessarily next to each other | `"ace"` is a subsequence of `"abcde"` |
| **Longest common subsequence (LCS)** | The longest subsequence that two sequences share | `"HOSE"` for `"HOUSE"` and `"HORSE"` |
| **Diff** | A list of the items kept, removed and added between two versions | `git diff` |
| **Longest increasing subsequence (LIS)** | The longest subsequence whose items get strictly bigger | `2, 3, 7, 18` |
| **Edit distance** | The fewest single-letter inserts, deletes and replaces that turn one word into another | `"horse"` to `"ros"` is 3 |
| **0/1 knapsack** | Choosing items, each taken whole or not at all, to get the most value within a weight limit | packing a backpack for a trip |
| **Reconstruction** | Walking back through a filled table to find which choices gave the best answer | which coins make 6 |

Terms used from earlier: Big O and the call stack (Topic 1), arrays (Topic 2), dictionaries and sets (Topic 3), recursion and the recursion tree (Topic 7), grids as graphs (Topic 12), decorators (Day 17).

## Recall

1. What are the two parts every recursive function needs?
2. Why does a recursive function that goes 10,000 calls deep fail in Python?
3. What is the time complexity of trying every subset of `n` items?

<details>
<summary>Answers</summary>

1. A base case that stops the recursion, and a recursive case that calls the function on a smaller input (Topic 7).
2. Each waiting call keeps a frame on the call stack, and Python stops at about 1,000 frames with `RecursionError` (Topic 1).
3. O(2^n), because each item is either in or out, which doubles the count for every item (Topic 7).

</details>

---

## 1. What Is Dynamic Programming?

A customer needs 6 rupees of change. The shop has coins of 1, 3 and 4 rupees, and the shopkeeper wants to give as few coins as possible. If she gives a 1 first, she still owes 5. If she gives a 3, she owes 3. If she gives a 4, she owes 2. So "fewest coins for 6" is one coin plus the best of "fewest coins for 5", "for 3" and "for 2". These are the same question with smaller amounts. If she writes each answer in a notebook, she never works out any amount twice.

![A shopkeeper owes 6 rupees in coins of 1, 3 and 4. Giving a 1 leaves 5, giving a 3 leaves 3 and giving a 4 leaves 2. Each smaller amount is looked up in a notebook that lists the fewest coins for 0 to 6: 0, 1, 2, 1, 1, 2 and 2. So 6 needs 2 coins, and no amount is worked out twice.](images/dp-shop-notebook.svg)

DP works when a problem has two properties:

- **Overlapping subproblems.** The same smaller question comes up again and again. "Fewest coins for 2" is needed for 6, 5, 3 and more.
- **Optimal substructure.** The best answer is made of the best answers to smaller questions. The best way to pay 6 is one coin plus the best way to pay what is left.

Here is the plain recursive version. A counter records how many times each amount is worked out:

```python
from collections import Counter

asked = Counter()

def fewest(amount, coins=(1, 3, 4)):
    asked[amount] += 1                         # record every question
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

The answer is 2 coins (3 + 3). But amount 0 was worked out 9 times and amount 1 six times. For a target of 60 the repeats run into the trillions. DP removes them: each amount is solved once and saved.

DP is not a data structure. It is a way of organising work so that each subproblem is solved once. There are two ways to organise it: top-down and bottom-up.

---

## 2. Fibonacci the Slow Way

The Fibonacci numbers start 0, 1, and each next number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, 21. The rule is easy to write as a recursive function. A small dictionary counts the calls:

![The recursion tree of fib(5). fib(5) calls fib(4) and fib(3); fib(4) calls fib(3) and fib(2); and so on down to fib(1) and fib(0). Of the 15 calls, 9 are red because the same call was already worked out earlier in the tree, such as the whole right-hand fib(3) branch.](images/dp-fib-tree.svg)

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

`fib(25)` takes almost a quarter of a million calls. Each step up in `n` multiplies the calls by about 1.6. The tree shows why: `fib(5)` asks for `fib(4)` and `fib(3)`, but `fib(4)` also asks for `fib(3)`. Every red box is work already done somewhere else.

Time: about O(2^n), because the tree roughly doubles at each level. Space: O(n), the depth of the call stack.

---

## 3. Memoisation: Top-Down DP

The fix is a notebook. Before computing `fib(n)`, look it up. After computing it, write it down. A dictionary is the notebook. This is called **memoisation**:

![The memoised call tree of fib(5). The calls go down one spine: fib(5), fib(4), fib(3), fib(2), fib(1), fib(0). The second requests for fib(3) and fib(2) are green leaves answered from the memo dictionary. Only 9 calls instead of 15. A table shows the memo filling: memo[2] = 1, memo[3] = 2, memo[4] = 3, memo[5] = 5.](images/dp-memo-tree.svg)

```python
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:                          # not worked out yet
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

Only 24 values were computed, one for each of `fib(2)` to `fib(25)`, instead of 242,785 calls. Each later request is a dictionary lookup.

Notice `memo=None` and then `memo = {}` inside. Do not write `memo={}` in the definition: Python creates that dictionary once, when the function is defined, and every call shares it (Day 9).

### `functools.lru_cache` does it for you

Python's standard library has a decorator that adds the memo dictionary for you. `lru_cache(maxsize=None)` keeps every answer. `functools.cache` is a shorter name for the same thing.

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

The 91 **misses** are the 91 states `fib(0)` to `fib(90)`, each computed once. The 88 **hits** are repeated requests answered from the cache. The arguments must be hashable, so you cannot pass a list. Pass a tuple or an index instead.

Time: O(n), one computation per state. Space: O(n) for the memo plus O(n) for the call stack. Because it still recurses, `fib_cached(5000)` on an empty cache fails with `RecursionError`. The next section avoids recursion.

---

## 4. Tabulation: Bottom-Up DP

Top-down starts at `fib(n)` and asks for smaller values. **Bottom-up** starts at the smallest states, the base cases, and fills a table upward with a loop. When you reach `n`, every value it needs is already there.

![A table of 11 cells for fib(0) to fib(10) filled left to right. First only the base cases 0 and 1 are set. At i = 2 the cell reads the two cells before it, 1 + 0, and gets 1. At i = 5 it reads 3 and 2 and gets 5. When done, the table holds 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, and the last cell is fib(10).](images/dp-fib-table.svg)

```python
def fib_table(n):
    if n < 2:
        return n
    dp = [0] * (n + 1)                         # dp[i] will hold fib(i)
    dp[1] = 1                                  # base cases: dp[0] = 0, dp[1] = 1
    for i in range(2, n + 1):                  # small to big: left to right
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

Each cell reads the two cells just before it. There is no recursion, so there is no `RecursionError`. Time: O(n). Space: O(n) for the table.

### Two variables instead of a table

Cell `i` only reads cells `i - 1` and `i - 2`. Older cells are never read again. So keep just the last two values and slide them forward:

![Two variables slide along the Fibonacci numbers. At the start prev is 0 and curr is 1. After step 1 they hold 1 and 1, after step 2 they hold 1 and 2, and after step 5 they hold 5 and 8. Older numbers are dashed because they are forgotten: only two values are ever kept, so the space is O(1).](images/dp-two-vars.svg)

```python
def fib_fast(n):
    prev, curr = 0, 1                          # fib(0), fib(1)
    for _ in range(n):
        prev, curr = curr, prev + curr         # slide one step right
    return prev

print([fib_fast(i) for i in range(11)])
print(fib_fast(300))
```

Output:

```
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
222232244629420445529739893461909967206666939096499764990979600
```

Time: O(n). Space: **O(1)**. This works in many DP problems: when the recurrence only looks one or two steps back, or one row up, keep just those values.

| Version | Time | Extra space | Notes |
|---|---|---|---|
| Plain recursion | O(2^n) | O(n) stack | repeats work |
| Memo dict or `lru_cache` | O(n) | O(n) memo + O(n) stack | easiest to write from a recursive idea |
| Bottom-up table | O(n) | O(n) | no recursion limit |
| Two variables | O(n) | O(1) | only when old values are not needed |

---

## 5. The 5-Step DP Recipe

Every DP problem in this topic is solved with the same five questions. Answer them in order, in comments, before writing any code.

![The five steps of the DP recipe, with climbing stairs as the example. 1 State: dp[i] is the number of ways to reach stair i. 2 Choice: the last move was 1 step or 2 steps. 3 Recurrence: dp[i] = dp[i-1] + dp[i-2]. 4 Base cases: dp[0] = 1 and dp[1] = 1. 5 Order: i from 2 up to n, and the answer is dp[n].](images/dp-recipe.svg)

1. **State.** What does `dp[i]` (or `dp[i][j]`) mean, in one sentence? Example: "`dp[i]` is the number of ways to reach stair `i`."
2. **Choice.** At one state, what are the options? Example: "The last move was 1 step or 2 steps."
3. **Recurrence.** How is the answer built from smaller states? Example: `dp[i] = dp[i - 1] + dp[i - 2]`.
4. **Base cases.** Which states can be answered directly? Example: `dp[0] = 1`, `dp[1] = 1`.
5. **Order.** In which order do you fill the table so every cell it reads is ready? Example: `i` from 2 up to `n`. Also say which cell holds the answer, such as `dp[n]`.

If you cannot say step 1 in one clear sentence, stop and think again. Most wrong DP solutions come from an unclear state.

### Example: Climbing Stairs

A staircase has `n` steps. You can climb 1 or 2 steps at a time. How many different ways are there to reach the top? For 3 steps there are 3 ways: 1+1+1, 1+2 and 2+1.

![A staircase of stairs 0 to 6. The number of ways to stand on each stair is written above it: 1, 1, 2, 3, 5, 8 and 13. Stair 6 is highlighted: its 13 ways are the 8 ways to reach stair 5 followed by a 1-step, plus the 5 ways to reach stair 4 followed by a 2-step.](images/dp-stairs.svg)

- **State:** `dp[i]` is the number of ways to stand on step `i`.
- **Choice:** the last move was a 1-step from `i - 1` or a 2-step from `i - 2`.
- **Recurrence:** `dp[i] = dp[i - 1] + dp[i - 2]`.
- **Base cases:** `dp[0] = 1` (one way to stand at the bottom: do nothing) and `dp[1] = 1`.
- **Order:** `i` from 2 up to `n`. The answer is `dp[n]`.

```python
def climb_stairs(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    if n >= 1:
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]          # came from one step below, or two
    return dp[n]

print([climb_stairs(n) for n in range(1, 9)])
print(climb_stairs(45))
```

Output:

```
[1, 2, 3, 5, 8, 13, 21, 34]
1836311903
```

This is the Fibonacci sequence shifted by one, so two variables are enough here too. Time: O(n). Space: O(n), or O(1) with two variables. If you could also climb 3 steps, the recurrence gets a third term: `dp[i - 1] + dp[i - 2] + dp[i - 3]`.

---

## 6. House Robber

This classic problem is called "house robber". Here is a friendlier version. You are collecting donations along a street. Each house has promised some money. Two houses next to each other share a door bell, so you can never collect from both neighbours. What is the most you can collect?

![A street of five houses holding 2, 7, 9, 3 and 1. Houses 0, 2 and 4 are green: taking them gives 12, the best total with no two neighbours. Below, the dp row reads 2, 7, 11, 11, 12. The cell for house 2 is the larger of skipping it, 7, and taking it, 2 + 9 = 11.](images/dp-house-robber.svg)

For houses `[2, 7, 9, 3, 1]` the best is 2 + 9 + 1 = 12.

- **State:** `dp[i]` is the most money from houses 0 to `i`.
- **Choice:** skip house `i`, or take it.
- **Recurrence:** skipping gives `dp[i - 1]`. Taking gives `money[i] + dp[i - 2]`, because house `i - 1` must be skipped. So `dp[i] = max(dp[i - 1], dp[i - 2] + money[i])`.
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

The second street shows why "take every other house" is wrong. Houses 0 and 3 give 5 + 5 = 10, which beats 5 + 1. The table checks both choices at every house.

Each cell reads only the two cells before it, so two variables are enough:

```python
def house_robber_small(money):
    two_back, one_back = 0, 0                  # best totals up to two houses ago and one house ago
    for amount in money:
        two_back, one_back = one_back, max(one_back, two_back + amount)
    return one_back

print(house_robber_small([2, 7, 9, 3, 1]), house_robber_small([5, 1, 1, 5]), house_robber_small([]))
```

Output:

```
12 10 0
```

Time: O(n). Space: O(1). Starting both variables at 0 also removes the special cases for empty and one-house streets.

---

## 7. Coin Change: Fewest Coins

Back to the shop. Given coin values and an amount, return the fewest coins that make the amount exactly, or -1 if it cannot be done. You have an unlimited supply of each coin.

![The fewest-coins table for coins 1, 3 and 4 and amounts 0 to 6, filled step by step. At the start dp[0] is 0 and every other cell is infinity. Amount 1 uses coin 1: 1 coin. Amount 3 uses coin 3 from dp[0]: 1 coin. Amount 5 uses coin 1 or 4: 2 coins. Amount 6 uses coin 3 from dp[3]: 2 coins. The final table is 0, 1, 2, 1, 1, 2, 2.](images/dp-coin-table.svg)

- **State:** `dp[total]` is the fewest coins that make `total`.
- **Choice:** which coin is given last.
- **Recurrence:** `dp[total] = min(dp[total - coin] + 1)` over every `coin <= total`.
- **Base case:** `dp[0] = 0`. Every other cell starts at infinity, meaning "not possible yet".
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

The table says: 1 needs 1 coin, 2 needs 2, 3 needs 1, 4 needs 1, 5 needs 2 (4 + 1), 6 needs 2 (3 + 3). With only 5s and 10s you cannot make 3, so that cell stays infinity and the function returns -1.

Time: O(amount x number of coins), because each cell tries every coin. Space: O(amount).

### One cell up close

How was `dp[6] = 2` decided? For each coin, look up the amount that would be left and add one coin. Keep the smallest. To also know **which** coins to give, store the last coin used for each amount, then walk back from the amount. This is called **reconstruction**.

![How dp[6] is decided. Giving coin 1 leaves 5, which needs 2 coins, so 3 in total. Giving coin 3 leaves 3, which needs 1 coin, so 2 in total. Giving coin 4 leaves 2, which needs 2 coins, so 3 in total. The smallest is 2, so dp[6] = 2, using coin 3; walking back gives 3 + 3.](images/dp-coin-cell.svg)

```python
def coin_change_with_coins(coins, amount):
    infinity = float("inf")
    dp = [0] + [infinity] * amount
    last = [0] * (amount + 1)                  # the coin given last for each amount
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
    print(f"give {coin}, then {left} is left: {table[left]} + 1 = {table[left] + 1} coins")
print(coin_change_with_coins([1, 3, 4], 6))
print(coin_change_with_coins([1, 5, 10, 25], 63))
```

Output:

```
give 1, then 5 is left: 2 + 1 = 3 coins
give 3, then 3 is left: 1 + 1 = 2 coins
give 4, then 2 is left: 2 + 1 = 3 coins
[3, 3]
[1, 1, 1, 10, 25, 25]
```

The walk back lists the coins from the last one given to the first, so 63 comes out as three 1s, a 10 and two 25s. A cashier who always grabs the biggest coin would give 4 + 1 + 1 for 6: three coins. DP finds 3 + 3. Topic 14 explains when grabbing the biggest coin is safe.

---

## 8. Coin Change: Counting the Ways

A different question with the same coins: **how many different ways** can you pay the amount? Order does not matter: 1 + 2 + 2 and 2 + 1 + 2 are the same way. A bus fare of 5 with coins 1, 2 and 5 can be paid in 4 ways: 5, 2+2+1, 2+1+1+1 and 1+1+1+1+1.

![The ways table for coins 1, 2 and 5 and amounts 0 to 5. At the start only ways[0] = 1. After coin 1 every amount has 1 way. After coin 2 the row is 1, 1, 2, 2, 3, 3. After coin 5 the last cell becomes 4. Changed cells are yellow. The four ways to pay 5 are listed: 5, 2+2+1, 2+1+1+1 and 1+1+1+1+1.](images/dp-coin-ways.svg)

- **State:** `ways[total]` is the number of ways to make `total` using the coins seen so far.
- **Choice:** use the current coin one more time, or not.
- **Recurrence:** for each coin, `ways[total] += ways[total - coin]`.
- **Base case:** `ways[0] = 1`, the empty way.
- **Order:** coins in the **outer** loop, amounts in the inner loop.

```python
def count_ways(coins, amount):
    ways = [1] + [0] * amount
    for coin in coins:                         # one coin type at a time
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

Each output line is one pass. With only 1s there is one way to make every amount. Adding 2s gives more ways to make 2 and up. Adding the 5 coin gives one more way to make 5.

The loop order matters. With amounts outside and coins inside, every order of the same coins is counted separately, so 1 + 2 + 2 and 2 + 2 + 1 both count:

```python
def count_orders(coins, amount):
    ways = [1] + [0] * amount
    for total in range(1, amount + 1):         # amounts outside: counts orders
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

9 answers a different question: how many sequences of coins add up to 5. That is right for "how many ways to climb 5 stairs with steps of 1, 2 or 5", but wrong for paying a fare. Time for both: O(amount x number of coins). Space: O(amount).

---

## 9. 0/1 Knapsack

You are packing a backpack for a hike. It can carry at most 7 kg. Each item has a weight and a usefulness score. You either pack an item or leave it: you cannot take half a tent. Which items give the highest total score? This is the **0/1 knapsack** problem: 0 means leave it, 1 means take it.

![Packing a backpack with a 7 kg limit. The items are a map, 1 kg and score 1; a jacket, 3 kg and score 4; a stove, 4 kg and score 5; and a tent, 5 kg and score 7. Three choices are compared: the tent alone, 5 kg and score 7; the tent and map, 6 kg and score 8; the jacket and stove, 7 kg and score 9, the best. The jacket and stove are drawn inside the backpack.](images/dp-backpack.svg)

| Item | Weight (kg) | Score |
|---|---|---|
| map | 1 | 1 |
| jacket | 3 | 4 |
| stove | 4 | 5 |
| tent | 5 | 7 |

Trying every subset of items is O(2^n). The tent alone scores 7. The tent and the map score 8. The jacket and the stove weigh exactly 7 kg and score 9, the best.

- **State:** `dp[i][limit]` is the best score using only the first `i` items with a weight limit of `limit`.
- **Choice:** leave item `i`, or take it if it fits.
- **Recurrence:** leaving gives `dp[i - 1][limit]`. Taking gives `score + dp[i - 1][limit - weight]`. Keep the larger.
- **Base cases:** row 0 (no items) and column 0 (no capacity) are all 0.
- **Order:** rows top to bottom, each row left to right. The answer is the bottom-right cell.

```python
items = [("map", 1, 1), ("jacket", 3, 4), ("stove", 4, 5), ("tent", 5, 7)]

def knapsack(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]   # one new list per row
    for i in range(1, n + 1):
        name, weight, score = items[i - 1]
        for limit in range(capacity + 1):
            dp[i][limit] = dp[i - 1][limit]                # leave the item
            if weight <= limit:
                take = score + dp[i - 1][limit - weight]   # or take it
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

Print the table to see how it grows. Each row adds one item. A cell either copies the cell above it (leave the item), or adds the score to a cell in the row above, `weight` columns to the left (take the item).

![The knapsack table with one row per item and one column per weight limit from 0 to 7 kg. The stove row at 7 kg is highlighted: leaving the stove gives 5, the cell above; taking it gives 5 plus the jacket row at 3 kg, which is 4, so 9. The bottom-right cell, 9, is the answer.](images/dp-knap-table.svg)

```python
print("kg      ", *range(8), sep="  ")
print("none    ", *dp[0], sep="  ")
for (name, weight, score), row in zip(items, dp[1:]):
    print(f"{name:<8}", *row, sep="  ")
```

Output:

```
kg        0  1  2  3  4  5  6  7
none      0  0  0  0  0  0  0  0
map       0  1  1  1  1  1  1  1
jacket    0  1  1  4  5  5  5  5
stove     0  1  1  4  5  6  6  9
tent      0  1  1  4  5  7  8  9
```

The bottom-right cell is 9. To find which items were packed, walk back up from it. If a cell differs from the cell above, that row's item was taken, so move up and left by its weight. If it is the same, the item was left, so move straight up.

```python
def packed(items, dp):
    limit = len(dp[0]) - 1
    chosen = []
    for i in range(len(items), 0, -1):
        if dp[i][limit] != dp[i - 1][limit]:   # changed, so item i was taken
            name, weight, score = items[i - 1]
            chosen.append(name)
            limit -= weight
    return chosen[::-1]

print(packed(items, dp))
```

Output:

```
['jacket', 'stove']
```

Time: O(n x capacity). Space: O(n x capacity). Each row only reads the row above, so one row is enough if you loop `limit` from **high to low**. Looping low to high would let one item be packed twice. Note that the cost grows with the number `capacity` itself, so a capacity of a billion is too big for this table.

---

## 10. Longest Common Subsequence

When you save a new version of a document, a **diff** tool shows what changed: lines kept, removed and added. It is built on the **longest common subsequence** (LCS): the longest list of items that appear in both versions in the same order. Everything in the LCS was kept. Everything else was removed or added.

![The LCS table for HOUSE down the side and HORSE across the top. The walk back from the bottom-right cell, 4, is marked: diagonal steps on matching letters E, S, O and H are green; at U against R it moves left and then up, yellow. On the right the diff reads: H kept, O kept, U removed, R added, S kept, E kept.](images/dp-lcs-grid.svg)

Compare the words `HOUSE` and `HORSE`. Their LCS is `HOSE`, length 4: the `U` was removed and the `R` was added.

- **State:** `dp[i][j]` is the LCS length of the first `i` letters of `first` and the first `j` letters of `second`.
- **Choice:** if the two last letters match, use them both. If not, drop the last letter of one word or the other.
- **Recurrence:** if `first[i - 1] == second[j - 1]`, then `dp[i][j] = dp[i - 1][j - 1] + 1` (diagonal step). Otherwise `dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])` (up or left).
- **Base cases:** row 0 and column 0 are 0, because an empty word shares nothing.
- **Order:** row by row, left to right.

```python
def lcs_table(first, second):
    dp = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1                 # letters match: diagonal + 1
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

The bottom-right cell is the answer, 4. To get the letters, walk back from the bottom-right. A match means "this letter is in the LCS, go diagonally up-left". Otherwise, move towards the bigger neighbour. The walk back also gives the diff:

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
old_list = ["buy milk", "call mum", "pay rent", "gym"]
new_list = ["buy milk", "pay rent", "book dentist", "gym"]
print("\n".join(diff(old_list, new_list)))
```

Output:

```
  H
  O
- U
+ R
  S
  E
  buy milk
- call mum
  pay rent
+ book dentist
  gym
```

The same code works on lists of lines, which is what `git diff` does at a much larger scale. Time: O(m x n) for sequences of lengths `m` and `n`. Space: O(m x n). For the length alone, keeping two rows uses O(min(m, n)).

---

## 11. Edit Distance

A spell checker sees you typed `"recieve"`. Which word did you mean? It counts how many small edits separate your word from each dictionary word. The **edit distance** (also called Levenshtein distance) is the fewest single-letter **inserts**, **deletes** and **replaces** that turn one word into another. `"horse"` becomes `"ros"` in 3 edits: replace `h` with `r` (`rorse`), delete `r` (`rose`), delete `e` (`ros`).

![Turning horse into ros in three edits. Replace h with r gives rorse. Delete the second letter r gives rose. Delete e gives ros. Each frame shows the word with the changed letter highlighted: yellow for a replace, red for a delete.](images/dp-edit-steps.svg)

- **State:** `dp[i][j]` is the edit distance between the first `i` letters of `source` and the first `j` letters of `target`.
- **Choice:** if the last letters match, no edit is needed. Otherwise replace, delete or insert.
- **Recurrence:** if `source[i - 1] == target[j - 1]`, then `dp[i][j] = dp[i - 1][j - 1]`. Otherwise `dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])`, for replace, delete and insert.
- **Base cases:** `dp[i][0] = i` (delete all `i` letters) and `dp[0][j] = j` (insert all `j` letters).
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
                dp[i][j] = dp[i - 1][j - 1]                    # same letter: free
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

Now the spell checker. Compute the distance to every word in a small dictionary and suggest the closest ones:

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

`"receive"` and `"recipe"` tie at 2, because swapping two letters (`ie` to `ei`) counts as two replaces. Real spell checkers count a swap as one edit, so `"receive"` would win with 1. They also prefer common words. Time: O(m x n) per pair of words. Space: O(m x n), or O(n) with two rows.

---

## 12. Grid Paths

A delivery robot in a warehouse starts at the top-left corner of a grid and must reach the bottom-right corner. It can only move **right** or **down**. How many different routes are there?

![A 3 by 4 warehouse grid. A robot starts at the top-left and may move only right or down. Each cell shows the number of routes to it: the top row and left column are all 1, then 2, 3, 4 in the middle row and 3, 6, 10 in the bottom row. The bottom-right cell, 10, is the sum of the cell above it, 4, and the cell to its left, 6.](images/dp-robot-grid.svg)

- **State:** `dp[row][col]` is the number of routes from the start to that cell.
- **Choice:** the robot arrived from above or from the left.
- **Recurrence:** `dp[row][col] = dp[row - 1][col] + dp[row][col - 1]`.
- **Base cases:** every cell in the top row and the left column has exactly 1 route (a straight line).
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

A 3 by 4 grid has 10 routes. Time: O(rows x cols). Space: O(rows x cols), or O(cols) with one row updated in place.

### Blocked aisles

Now some cells are blocked by pallets. A blocked cell has 0 routes. The top row and left column are no longer all 1s: once a pallet blocks an edge, every cell after it on that edge is unreachable.

![The same 3 by 4 grid with a pallet blocking the middle-row, second-column cell. The pallet cell has 0 routes. The counts become 1, 1, 1, 1 on the top row, 1, pallet, 1, 2 in the middle row and 1, 1, 2, 4 on the bottom row. The pallet cuts the routes from 10 to 4.](images/dp-blocked-grid.svg)

```python
def paths_with_blocks(grid):
    rows, cols = len(grid), len(grid[0])
    dp = [[0] * cols for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1:                     # a pallet: no routes here
                continue
            if row == 0 and col == 0:
                dp[row][col] = 1
                continue
            from_above = dp[row - 1][col] if row > 0 else 0
            from_left = dp[row][col - 1] if col > 0 else 0
            dp[row][col] = from_above + from_left
    return dp

warehouse = [[0, 0, 0, 0],
             [0, 1, 0, 0],
             [0, 0, 0, 0]]
for row in paths_with_blocks(warehouse):
    print(row)
```

Output:

```
[1, 1, 1, 1]
[1, 0, 1, 2]
[1, 1, 2, 4]
```

One pallet cuts the routes from 10 to 4. This is the same kind of grid as in Topic 12, but here you count routes instead of searching for one. Counting every route with BFS or DFS would take exponential time. The table is O(rows x cols).

---

## 13. Longest Increasing Subsequence

A runner writes down the length of their longest run each week, in kilometres. Which weeks, kept in order but not necessarily next to each other, show runs that keep getting longer? In numbers: find the length of the **longest strictly increasing subsequence** (LIS) of a list. For `[10, 9, 2, 5, 3, 7, 101, 18]` one answer is `2, 3, 7, 18`, length 4.

![The list 10, 9, 2, 5, 3, 7, 101, 18 with its dp values below: 1, 1, 1, 2, 2, 3, 4, 4. dp[i] is the longest increasing run that ends at item i. Arrows link 2, 5, 7 and 101, an increasing subsequence of length 4. For item 7 the function looks back at the smaller earlier items 2, 5 and 3 and takes 1 plus the best, 2, to get 3.](images/dp-lis.svg)

- **State:** `dp[i]` is the length of the longest increasing subsequence that **ends at index `i`**.
- **Choice:** which earlier item `j` comes just before `i`. It must be smaller.
- **Recurrence:** `dp[i] = 1 + max(dp[j])` over all `j < i` with `nums[j] < nums[i]`, or 1 if there is none.
- **Base case:** every `dp[i]` starts at 1 (the item alone).
- **Order:** `i` left to right. The answer is `max(dp)`, not `dp[-1]`, because the best subsequence can end anywhere.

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

The function found `2, 5, 7, 101`, another valid answer of length 4. There can be several longest subsequences.

Time: O(n^2), because each item looks at every item before it. Space: O(n). A faster O(n log n) method exists. It keeps a sorted list of "smallest possible last item for each length" and uses binary search (Topic 9) with `bisect`.

---

## 14. How to Spot a DP Problem

DP problems rarely say "use dynamic programming". Look for these signs:

![A checklist and a decision. Signs of DP: it asks for a count, minimum, maximum or yes or no; it is a chain of choices; brute force is O(2 to the n); the same arguments repeat; n fits a table. Then: if the problem asks to list every option, use backtracking; if it asks for a count or best value and subproblems repeat, use DP; if one safe choice works at every step, use greedy.](images/dp-spot.svg)

- [ ] It asks for a **count** ("how many ways"), a **best value** ("minimum cost", "maximum profit", "longest", "fewest") or a **yes or no** ("can you reach", "can you make").
- [ ] You make a **sequence of choices** (take or skip, which coin, which move), and earlier choices change what is possible later.
- [ ] The brute force tries **every combination**, which is O(2^n) or worse.
- [ ] In the brute force recursion tree, the **same arguments** appear more than once.
- [ ] The input sizes fit a table: `n` up to a few thousand for a 1-D table, or two lengths up to about 1,000 each for a 2-D table.

If it asks you to **list every** combination (all subsets, all paths), use backtracking (Topic 7). DP counts or finds the best; it does not list. If one simple rule always picks the right next step, greedy (Topic 14) may work, and it is faster.

You can measure the third and fourth signs. Count the calls of the brute force and of the memoised version:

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

When memoising cuts the work this much, the problem has overlapping subproblems, and DP is the right tool.

### Top-down or bottom-up?

Both give the same answers with the same Big O. Pick the one that is easier for the problem:

![Top-down starts at f(5) and asks for f(4), then f(3), down to the base case, and the answers come back up. Bottom-up starts at the base cases f(0) and f(1) and fills f(2), f(3), f(4), f(5) left to right with a loop. Both compute each state once.](images/dp-two-ways.svg)

| | Top-down (memoisation) | Bottom-up (tabulation) |
|---|---|---|
| How you write it | recursive function + `@lru_cache` | loops that fill a list |
| Order of states | Python works it out for you | you must choose it |
| Solves | only the states actually needed | every state in the table |
| Recursion limit | yes: about 1,000 deep | no |
| Saving space | hard | easy: keep the last row or values |
| Speed in Python | slower (function calls) | faster (plain loops) |
| Best for | a quick correct answer from a recursive idea | the final, optimised version |

A good approach: write the recursive idea top-down with `@lru_cache` first, then convert it to bottom-up if you need more speed or less space. Here is house robber written top-down. Compare it with the bottom-up version in Section 6:

```python
def house_robber_top_down(money):
    @lru_cache(maxsize=None)
    def best(i):                               # best total from house i to the end
        if i >= len(money):
            return 0
        return max(best(i + 1), money[i] + best(i + 2))   # skip it, or take it and jump one
    return best(0)

print(house_robber_top_down([2, 7, 9, 3, 1]), house_robber_top_down([5, 1, 1, 5]))
```

Output:

```
12 10
```

---

## 15. Big O of Dynamic Programming

Every DP solution has the same cost formula:

![Time equals states times work per state. On the left, the LCS table for two 5-letter words has 25 cells, each filled in one step: O(m times n). On the right, longest increasing subsequence: item i looks back at i earlier items, drawn as a triangle of 28 look-backs for 8 items: O(n squared).](images/dp-big-o.svg)

**Time = number of states x work per state. Space = number of states** (less if you keep only the last row).

| Problem | States | Work per state | Time | Space |
|---|---|---|---|---|
| Fibonacci, climbing stairs | n | O(1) | O(n) | O(n), or O(1) |
| House robber | n | O(1) | O(n) | O(n), or O(1) |
| Coin change, both kinds | amount | number of coins, k | O(amount x k) | O(amount) |
| 0/1 knapsack | n x capacity | O(1) | O(n x W) | O(n x W), or O(W) |
| LCS, edit distance | m x n | O(1) | O(m x n) | O(m x n), or O(n) |
| Grid paths | rows x cols | O(1) | O(rows x cols) | O(rows x cols), or O(cols) |
| Longest increasing subsequence | n | O(n): looks at every earlier item | O(n^2) | O(n) |

In the table, `W` is the capacity. You can check the formula by counting the work:

```python
def lcs_work(first, second):
    cells = 0
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            cells += 1                         # one O(1) step per cell
    return cells

def lis_work(n):
    return sum(i for i in range(n))            # item i looks back at i earlier items

print(lcs_work("HOUSE", "HORSE"), lcs_work("x" * 1000, "y" * 1000))
print(lis_work(8), lis_work(1000))
```

Output:

```
25 1000000
28 499500
```

Two words of 1,000 letters need a million cells: well under a second in Python. Two documents of 100,000 lines each would need 10 billion cells. That is why real diff tools use faster methods built on the same idea.

---

## 16. Dynamic Programming in Real Software

| Where | Problem | DP idea |
|---|---|---|
| Spell checkers, "did you mean?" in search | closest dictionary word to a typo | edit distance |
| `git diff`, document version compare | lines kept, removed and added | longest common subsequence |
| DNA and protein research | lining up two genetic sequences | edit distance with scores (sequence alignment) |
| Maps and route planning | shortest routes through many stops | shortest paths built from shorter paths (Bellman-Ford, Floyd-Warshall) |
| Budget and project planning | best set of projects within a budget | 0/1 knapsack |
| Word processors | breaking a paragraph into lines that look even | minimum cost of each line break |
| Speech and handwriting recognition | most likely sequence of words | Viterbi algorithm, a table over time steps |
| Shops and cashiers | fewest coins or notes for change | coin change |

Each one builds the best answer for a big input from the best answers for its smaller parts. When a problem is about two sequences, or about choices over time with a limit, think of a DP table first.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(n, memo={}):` | wrong answers between separate calls, or memory that never frees | the default dict is created once and shared by every call | `memo=None`, then `memo = {}` inside, or use `@lru_cache` |
| `@lru_cache` on `def f(nums):` called with a list | `TypeError: unhashable type: 'list'` | the cache uses the arguments as dictionary keys | pass a tuple, or pass an index and read the list from outside |
| `dp = [[0] * cols] * rows` | changing one cell changes the whole column | every row is the same list object | `[[0] * cols for _ in range(rows)]` |
| `dp = [0] * n` then reading `dp[n]` | `IndexError: list index out of range` | the table needs a cell for state `n` as well as 0 | `[0] * (n + 1)` |
| `return dp[amount]` in coin change | prints `inf` instead of -1 | an amount that cannot be made stays at infinity | `return dp[amount] if dp[amount] != float("inf") else -1` |
| amounts outer, coins inner, when counting ways | answer too big: 9 instead of 4 | every order of the same coins is counted | coins in the outer loop |
| 1-D knapsack with `for limit in range(weight, capacity + 1)` | an item is packed twice | the low cells are already updated for this item | loop `limit` from `capacity` down to `weight` |
| `return dp[-1]` in LIS | answer too small | the longest subsequence can end anywhere | `return max(dp)` |
| top-down memo for `n = 10_000` | `RecursionError: maximum recursion depth exceeded` | one stack frame per state | write it bottom-up |

---

## Summary

```python
# DP = solve each subproblem once, save it, build bigger answers from smaller ones.
# Needs: overlapping subproblems + optimal substructure.
# Recipe: 1 state  2 choice  3 recurrence  4 base cases  5 order (and where the answer is)

from functools import lru_cache
@lru_cache(maxsize=None)                     # top-down: recursion + automatic memo
def solve(i): ...

dp = [0] * (n + 1)                           # bottom-up: fill small to big
dp = [[0] * (m + 1) for _ in range(n + 1)]   # 2-D table: one new list per row

dp[i] = dp[i-1] + dp[i-2]                              # stairs, Fibonacci    O(n)
dp[i] = max(dp[i-1], dp[i-2] + money[i])               # house robber         O(n)
dp[total] = min(dp[total-coin] + 1 for coin in coins if coin <= total)   # fewest coins  O(amount x k)
for coin in coins:                                     # count ways: coins in the OUTER loop
    for total in range(coin, amount + 1):
        ways[total] += ways[total-coin]                # O(amount x k)
dp[i][limit] = max(dp[i-1][limit], score + dp[i-1][limit-weight])        # 0/1 knapsack  O(n x W)
dp[i][j] = dp[i-1][j-1] + 1 if match else max(up, left)          # LCS        O(m x n)
dp[i][j] = dp[i-1][j-1] if match else 1 + min(diag, up, left)    # edit dist  O(m x n)
dp[row][col] = dp[row-1][col] + dp[row][col-1]         # grid paths           O(rows x cols)
dp[i] = 1 + max((dp[j] for j in range(i) if nums[j] < nums[i]), default=0)   # LIS: answer max(dp), O(n^2)

# Time = states x work per state. Only the last row needed? Keep one row: less space.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** In plain words, what are overlapping subproblems and optimal substructure? Give one example of each from the coin change problem.

**2.** This function should count the ways to pay `amount` (order does not matter). What is wrong with it, and how do you fix it?

```python
def count_ways(coins, amount):
    ways = [1] + [0] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                ways[total] += ways[total - coin]
    return ways[amount]
```

**3.** A plain recursive solution makes about 2^n calls. After adding `@lru_cache` there are `n x m` different argument pairs, and each call does O(1) work outside its recursive calls. What is the new time complexity?

**4.** Fill in the 5 recipe steps for: "Given a list of costs where `cost[i]` is the price of stepping on stair `i`, and you may climb 1 or 2 stairs at a time starting from stair 0 or 1, find the cheapest way to get past the last stair."

**5.** When would you choose bottom-up over top-down?

<details>
<summary>Answers</summary>

1. Overlapping subproblems: the same smaller question is asked many times, such as "fewest coins for 2" being needed by amounts 3, 5, 6 and more. Optimal substructure: the best answer is built from best smaller answers, such as "fewest coins for 6 = 1 + the fewest coins for 6 minus the last coin".
2. The amounts are in the outer loop, so it counts every order of the coins separately: for coins 1, 2, 5 and amount 5 it returns 9 instead of 4. Put the coins in the outer loop and the amounts inside.
3. O(n x m): the number of states times the O(1) work per state.
4. State: `dp[i]` is the cheapest cost to stand on stair `i` (before paying for it). Choice: arrive from `i - 1` or `i - 2`. Recurrence: `dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])`. Base cases: `dp[0] = dp[1] = 0`. Order: `i` from 2 to `len(cost)`; the answer is `dp[len(cost)]`.
5. When the recursion could go deeper than about 1,000 calls, when you want to save space by keeping only the last row, or when speed matters, since loops are faster than function calls in Python.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
