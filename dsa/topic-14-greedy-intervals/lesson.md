# Topic 14: Greedy Algorithms and Intervals

A **greedy algorithm** builds a solution one step at a time and, at each step, commits to the option that is best by a fixed local rule. It never revisits a choice once made. Greedy solutions are usually a sort followed by a single pass, so they run in O(n log n) or O(n), but they are correct only for problems with the right structure. This topic covers how to recognise that structure, how to prove a greedy rule correct, and how to find a counterexample when it is not. Most of the problems involve **intervals**, pairs of `(start, end)` values such as meetings, bookings, shifts and time windows.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Define a greedy algorithm, the greedy-choice property and optimal substructure, and disprove a greedy rule with a counterexample
- Test whether two intervals overlap with a single expression
- Merge overlapping intervals and insert a new interval into a sorted, non-overlapping list
- Select the largest set of non-overlapping intervals, and justify sorting by end time
- Compute the minimum number of meeting rooms with a sweep line or a heap of end times
- Solve fewest removals, fewest arrows, jump game, gas station, assign cookies and task scheduler
- Explain why greedy is correct for fractional knapsack and incorrect for 0/1 knapsack
- Prove a greedy choice with an exchange argument, and decide between greedy and dynamic programming

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Greedy algorithm** | An algorithm that commits at each step to the locally best option by a fixed rule and never undoes a choice | change-making: take the largest coin not exceeding the remaining amount |
| **Greedy choice** | The rule that selects the next step | "the interval with the earliest end" |
| **Greedy-choice property** | Some optimal solution contains the greedy choice, so committing to it never rules out the optimum | the earliest-ending meeting belongs to some maximum schedule |
| **Optimal substructure** | After a choice is made, the rest of an optimal solution is an optimal solution of the remaining subproblem | the meetings after the first chosen one form a maximum schedule of what is left |
| **Local optimum vs global optimum** | The best option for the current step, compared with the best solution for the whole input | coin 4 first is locally best for 6, but 3 + 3 is the global optimum |
| **Counterexample** | A single input on which an algorithm returns a wrong answer | coins 1, 3, 4 and amount 6 |
| **Interval** | A pair `(start, end)` with `start < end` | a meeting `(9, 11)` |
| **Overlap** | Two intervals share a non-empty range | `(9, 11)` and `(10, 12)` share `(10, 11)` |
| **Half-open interval** | An interval that includes its start but not its end, so adjacent intervals do not overlap | `[9, 10)` and `[10, 11)` |
| **Merge** | Replacing a group of overlapping intervals by the single interval that covers them | `(9, 11)` and `(10, 12)` become `(9, 12)` |
| **Sweep line** | A technique that processes start and end events in time order while maintaining a running state | the number of rooms in use at each moment |
| **Event** | A single time point at which something starts or ends | `(10, +1)`: a meeting starts at 10 |
| **Activity selection** | Choosing the maximum number of pairwise non-overlapping intervals | the most meetings in one room |
| **Farthest reach** | The largest index reachable from any index processed so far | jump game |
| **Cooldown** | The minimum number of slots that must pass before a task of the same type can run again | cooldown 2: `A _ _ A` |
| **Fractional knapsack** | A knapsack variant in which any fraction of an item may be taken | 2 kg taken from a 4 kg item |
| **Exchange argument** | A proof that replaces part of an arbitrary optimal solution with the greedy choice without making it worse | swapping in the earliest-ending meeting |
| **Canonical coin system** | A set of denominations for which taking the largest coin first always gives the fewest coins | 1, 2, 5, 10, 20, 50 |

Terms used from earlier: Big O (Topic 1), two pointers (Topic 4), sorting with a `key` (Topic 8), heaps and `heapq` (Topic 11), Dijkstra (Topic 12), coin change and 0/1 knapsack with DP (Topic 13).

## Recall

1. What does `sorted(pairs, key=lambda pair: pair[1])` do?
2. What does `heapq.heappop(heap)` return, and how long does it take?
3. In Topic 13, what is the fewest number of coins for amount 6 with coins 1, 3 and 4, and which coins are they?

<details>
<summary>Answers</summary>

1. It returns a new list of the pairs sorted by their second item, in O(n log n) time (Topic 8).
2. It removes and returns the smallest item in the heap, in O(log n) time (Topic 11).
3. Two coins: 3 + 3 (Topic 13).

</details>

---

## 1. What Is a Greedy Algorithm?

A greedy algorithm solves an optimisation problem by making a sequence of choices, where each choice is the best available option by a fixed local rule and is never reconsidered. It does not explore alternatives or look ahead.

![Greedy change-making for 289. Top: the greedy loop. Read the remaining amount, choose the largest denomination that does not exceed it, commit to that coin permanently, and repeat until the remainder is 0. Middle: the denominations 500, 200, 100, 50, 20, 10, 5, 2 and 1 in descending order, with 200, 50, 20, 10, 5 and 2 highlighted as used (2 used twice). Bottom: the remainder after each choice: 289, 89, 39, 19, 9, 4, 2, 0. Seven coins and notes, and no choice is revisited.](images/gr-cashier.svg)

Every greedy algorithm has the same three parts:

1. A **greedy choice**: a rule that selects the next step, such as "the largest coin that fits" or "the meeting that ends first".
2. **Commitment**: the choice is added to the solution permanently.
3. **Reduction**: the remaining problem is a smaller instance of the same problem, and the rule is applied again until it is solved.

The standard first example is change-making: pay an amount using the fewest coins and notes. The greedy rule is to take the largest denomination that does not exceed the amount still owed. For 289 rupees with Indian denominations, that gives 200, 50, 20, 10, 5, 2 and 2.

```python
def give_change(amount, coins=(500, 200, 100, 50, 20, 10, 5, 2, 1)):
    given = []
    for coin in coins:                         # largest denomination first
        while amount >= coin:
            amount -= coin
            given.append(coin)
    return given

print(give_change(289))
print(len(give_change(289)), len(give_change(999)))
```

Output:

```
[200, 50, 20, 10, 5, 2, 2]
7 9
```

Time: O(k + c), where `k` is the number of denominations and `c` the number of coins returned. Space: O(c) for the result. The DP solution from Topic 13 needs O(amount x k) time, so when greedy is correct it is much faster.

The difference from dynamic programming is in how many options are examined. DP evaluates every choice at each step and keeps the best; greedy evaluates one choice per step and relies on it being safe. A greedy algorithm is correct only when the problem has two properties:

- **Greedy-choice property**: there is an optimal solution that contains the greedy choice.
- **Optimal substructure**: once the choice is made, combining it with an optimal solution of the remaining subproblem gives an optimal solution of the whole problem.

When both hold, greedy is simpler and faster than DP. When the greedy-choice property fails, greedy returns a wrong answer without any error.

---

## 2. When Greedy Works and When It Fails

Largest-coin-first is correct only for **canonical** coin systems. Real currencies are designed to be canonical, but an arbitrary set of denominations need not be. With coins 1, 3 and 4 and an amount of 6, greedy takes 4 and then 1 + 1, which is three coins. The optimum is 3 + 3, two coins.

![Coins 1, 3 and 4, amount 6, solved two ways. Greedy takes 4, leaving 2, then 1 and 1: three coins, in red. DP compares every first coin and finds 3 then 3: two coins, in green. Below, with only coins 3 and 4, greedy takes 4 and cannot pay the remaining 2, while 3 + 3 is valid.](images/gr-coin-fail.svg)

```python
def greedy_coins(coins, amount):
    given = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            amount -= coin
            given.append(coin)
    return given if amount == 0 else None      # None: greedy could not finish

def dp_coins(coins, amount):                   # fewest coins, from Topic 13
    fewest = [0] + [float("inf")] * amount     # fewest[total]: fewest coins that make total
    last_coin = [0] * (amount + 1)             # the coin added last to make total
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and fewest[total - coin] + 1 < fewest[total]:
                fewest[total] = fewest[total - coin] + 1
                last_coin[total] = coin
    if fewest[amount] == float("inf"):
        return None
    used = []
    while amount > 0:
        used.append(last_coin[amount])
        amount -= last_coin[amount]
    return sorted(used, reverse=True)

print(greedy_coins([1, 3, 4], 6), dp_coins([1, 3, 4], 6))
print(greedy_coins([3, 4], 6), dp_coins([3, 4], 6))
```

Output:

```
[4, 1, 1] [3, 3]
None [3, 3]
```

In the second case greedy takes 4, is left with 2, and has no coin that fits, even though 3 + 3 is a valid answer.

A single counterexample is enough to show that a greedy rule is wrong. The quickest way to find one is to compare the greedy result with an exact method (DP or brute force) on many small inputs:

```python
def first_failure(coins, limit=100):
    for amount in range(1, limit + 1):
        greedy, best = greedy_coins(coins, amount), dp_coins(coins, amount)
        if greedy is None or len(greedy) != len(best):
            return amount, greedy, best
    return None

print(first_failure([1, 2, 5, 10, 20, 50]))
print(first_failure([1, 5, 10, 25]))
print(first_failure([1, 3, 4]))
print(first_failure([1, 10, 25]))
```

Output:

```
None
None
(6, [4, 1, 1], [3, 3])
(30, [25, 1, 1, 1, 1, 1], [10, 10, 10])
```

The two real currency systems never fail. The set 1, 10, 25 (no 5) fails at 30, where greedy uses six coins and DP uses three. Before implementing a greedy idea, try to break it with small inputs. If no counterexample appears, look for a proof (Section 14).

---

## 3. Intervals: Start, End and Overlap

An **interval** is a pair `(start, end)` with `start < end`: a meeting from 9 to 11, a hotel stay from the 3rd to the 7th, or the time window in which a sensor was offline. Almost every interval algorithm depends on one test: whether two intervals overlap.

![Four pairs of meetings on a timeline from 8 to 15. (9, 11) and (10, 12) overlap from 10 to 11, shaded yellow. (9, 13) contains (10, 11). (9, 10) and (10, 11) are adjacent at 10, which is not an overlap for half-open intervals. (9, 10) and (14, 15) are disjoint. The rule: a starts before b ends and b starts before a ends.](images/gr-overlap.svg)

Two intervals `a` and `b` overlap when `a` starts before `b` ends **and** `b` starts before `a` ends.

This topic treats intervals as half-open, `[start, end)`. A meeting from 9 to 10 and one from 10 to 11 are adjacent, not overlapping, so one room can hold both. If a problem counts touching endpoints as an overlap (closed intervals), use `<=` instead of `<`.

```python
def overlaps(a, b):
    return a[0] < b[1] and b[0] < a[1]

print(overlaps((9, 11), (10, 12)))             # partial overlap
print(overlaps((9, 13), (10, 11)))             # one inside the other
print(overlaps((9, 10), (10, 11)))             # adjacent at 10
print(overlaps((9, 10), (14, 15)))             # disjoint
print(overlaps((14, 15), (9, 10)))             # argument order does not matter
```

Output:

```
True
True
False
False
False
```

When two intervals overlap, their intersection runs from the later start to the earlier end:

```python
def shared(a, b):
    start, end = max(a[0], b[0]), min(a[1], b[1])
    return (start, end) if start < end else None

print(shared((9, 11), (10, 12)), shared((9, 13), (10, 11)), shared((9, 10), (14, 15)))
```

Output:

```
(10, 11) (10, 11) None
```

Time: O(1) for both functions. Most interval algorithms in this topic follow the same pattern: sort the intervals, then make one pass that applies this test.

---

## 4. Merge Overlapping Intervals

Merging replaces every group of overlapping intervals with the single interval that covers the group. A calendar application uses it to turn a day's meetings, stored in any order and possibly overlapping, into a list of busy blocks. For example, `(9, 10)`, `(9, 12)`, `(13, 15)`, `(14, 16)` and `(16, 17)` become two blocks: 9 to 12 and 13 to 17.

![Merging busy times on a timeline from 9 to 17. The intervals sorted by start are (9, 10), (9, 12), (13, 15), (14, 16) and (16, 17). Frame by frame: (9, 10) starts a block; (9, 12) stretches it to 9 to 12; (13, 15) starts a new block; (14, 16) stretches it to 16; (16, 17) touches it and stretches it to 17. The result is two blocks, 9 to 12 and 13 to 17.](images/gr-merge.svg)

The algorithm sorts by start time. After sorting, an interval can only overlap the **last** block built so far, so each interval needs one comparison. If it starts at or before the end of the last block, extend that block; otherwise, start a new block.

```python
def merge(intervals):
    merged = []
    for start, end in sorted(intervals):       # sort by start
        if merged and start <= merged[-1][1]:  # overlaps or touches the last block
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])        # a list, so its end can change
        print(f"({start}, {end}) -> {merged}")
    return merged

busy = [(13, 15), (9, 10), (16, 17), (9, 12), (14, 16)]
result = merge(busy)
```

Output:

```
(9, 10) -> [[9, 10]]
(9, 12) -> [[9, 12]]
(13, 15) -> [[9, 12], [13, 15]]
(14, 16) -> [[9, 12], [13, 16]]
(16, 17) -> [[9, 12], [13, 17]]
```

Two details matter:

- `max(merged[-1][1], end)`: when one interval lies inside another, such as `(1, 10)` followed by `(2, 3)`, the block's end must not shrink.
- Blocks are lists rather than tuples, because their end is updated in place.

The comparison uses `<=`, so blocks that only touch are joined. That is the right behaviour for a calendar: 13 to 16 and 16 to 17 form one continuous busy period.

Time: O(n log n) for the sort plus O(n) for the pass. Space: O(n) for the sorted copy and the result.

---

## 5. Insert an Interval

Inserting an interval adds a new interval to a list of intervals that is already sorted and non-overlapping, merging where necessary so the result keeps both properties. Because the input is sorted, no new sort is needed; one pass in three phases is enough:

![Inserting the meeting (4, 8) into the sorted blocks (1, 2), (3, 5), (6, 7), (8, 10) and (12, 16). Phase 1 keeps (1, 2) because it ends before 4. Phase 2 absorbs (3, 5), (6, 7) and (8, 10) because each starts by 8, stretching the new block to (3, 10). Phase 3 copies (12, 16). The result is (1, 2), (3, 10), (12, 16).](images/gr-insert.svg)

1. Copy every block that **ends before** the new interval starts.
2. **Absorb** every block that starts at or before the new interval's end, extending the new interval to cover it.
3. Append the extended interval, then copy the remaining blocks.

```python
def insert_interval(blocks, new):
    result = []
    i = 0
    start, end = new
    while i < len(blocks) and blocks[i][1] < start:    # phase 1: entirely before
        result.append(blocks[i])
        i += 1
    while i < len(blocks) and blocks[i][0] <= end:     # phase 2: overlaps, absorb it
        start = min(start, blocks[i][0])
        end = max(end, blocks[i][1])
        i += 1
    result.append((start, end))
    result.extend(blocks[i:])                          # phase 3: entirely after
    return result

calendar = [(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)]
print(insert_interval(calendar, (4, 8)))
print(insert_interval(calendar, (17, 19)))
print(insert_interval(calendar, (0, 1)))
print(insert_interval([], (5, 7)))
```

Output:

```
[(1, 2), (3, 10), (12, 16)]
[(1, 2), (3, 5), (6, 7), (8, 10), (12, 16), (17, 19)]
[(0, 2), (3, 5), (6, 7), (8, 10), (12, 16)]
[(5, 7)]
```

The new interval `(4, 8)` overlaps `(3, 5)`, `(6, 7)` and `(8, 10)`, so all four become `(3, 10)`. In the third call, `(0, 1)` touches `(1, 2)`, and the two are joined.

Time: O(n), one pass with no sort. Space: O(n) for the new list. Appending the interval and calling `merge` also works, but costs O(n log n) because it discards the fact that the input is already sorted.

---

## 6. Activity Selection: Most Meetings in One Room

![Eleven meeting requests drawn on a timeline from 0 to 16, sorted by end time. The greedy choice takes the meeting that ends first, (1, 4), then the next that starts after 4, (5, 7), then (8, 11), then (12, 16). Those four are green; the others are gray because they clash with a chosen meeting.](images/gr-activity.svg)

**Activity selection** is the problem of choosing the largest set of pairwise non-overlapping intervals. The usual setting is one meeting room and a list of booking requests: accept as many as possible without any two clashing.

The greedy choice is to **take the interval that ends first**, then the next interval that starts at or after its end, and so on. Ending first leaves the room free as early as possible, which leaves the most time for the remaining requests.

```python
def max_meetings(meetings):
    chosen = []
    free_at = float("-inf")                    # when the room becomes free
    for start, end in sorted(meetings, key=lambda meeting: meeting[1]):   # sort by END
        if start >= free_at:                   # fits after the last chosen meeting
            chosen.append((start, end))
            free_at = end
    return chosen

requests = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
best = max_meetings(requests)
print(len(best), best)
```

Output:

```
4 [(1, 4), (5, 7), (8, 11), (12, 16)]
```

Of the 11 requests, at most 4 can be accepted. Time: O(n log n) for the sort plus O(n) for the pass. Space: O(n) for the sorted copy.

### Why sort by end time?

Three sort keys look reasonable: earliest start, shortest duration and earliest end. Only earliest end is always correct. The code below tries all three. Because the first two keys do not process intervals in time order, it checks each candidate against **every** chosen interval using `overlaps` from Section 3:

![Three greedy sort keys on small examples. Earliest start on (0, 10), (1, 3), (4, 6), (7, 9) takes the long (0, 10) meeting and gets 1, with the three short meetings blocked in red. Shortest first on (1, 5), (4, 7), (6, 10) takes (4, 7) and blocks both others. Earliest end gets 3 and 2 meetings, the best answers.](images/gr-sort-rules.svg)

```python
def pick_by(meetings, rule):
    chosen = []
    for meeting in sorted(meetings, key=rule):
        if all(not overlaps(meeting, other) for other in chosen):
            chosen.append(meeting)
    return chosen

long_first = [(0, 10), (1, 3), (4, 6), (7, 9)]
short_trap = [(1, 5), (4, 7), (6, 10)]
rules = [
    ("earliest start", lambda meeting: meeting[0]),
    ("shortest", lambda meeting: meeting[1] - meeting[0]),
    ("earliest end", lambda meeting: meeting[1]),
]
for name, rule in rules:
    print(f"{name:<15}", pick_by(long_first, rule), pick_by(short_trap, rule))
```

Output:

```
earliest start  [(0, 10)] [(1, 5), (6, 10)]
shortest        [(1, 3), (4, 6), (7, 9)] [(4, 7)]
earliest end    [(1, 3), (4, 6), (7, 9)] [(1, 5), (6, 10)]
```

Earliest start selects the long `(0, 10)` interval, which blocks three short ones. Shortest first selects `(4, 7)`, which overlaps both of the others. Earliest end is optimal on both inputs. Section 14 proves that it is optimal on every input.

---

## 7. Minimum Meeting Rooms

The minimum number of rooms needed to hold every meeting equals the maximum number of meetings in progress at the same moment. Unlike activity selection, no meeting may be dropped; the question is how much capacity the schedule requires.

![Six meetings from 9 to 13 drawn as bars, and a sweep line moving left to right. Below, the number of rooms in use in each hour: 2 from 9 to 10, 3 from 10 to 11, 2 from 11 to 12 and 2 from 12 to 13. The peak of 3, between 10 and 11, is the number of rooms needed.](images/gr-rooms-sweep.svg)

A **sweep line** computes this maximum. Convert each meeting into two events: a start, which adds 1 to the number of rooms in use, and an end, which subtracts 1. Sort the events by time and keep a running total; its peak is the answer.

```python
def min_rooms(meetings):
    events = [(start, +1) for start, end in meetings] + [(end, -1) for start, end in meetings]
    events.sort()                              # at the same time, -1 sorts before +1
    in_use = most = 0
    for time, change in events:
        in_use += change
        most = max(most, in_use)
        print(f"time {time:>2}: {'start' if change > 0 else 'end  '} -> {in_use} in use")
    return most

day = [(9, 11), (9, 10), (10, 12), (10, 11), (11, 13), (12, 13)]
print("rooms needed:", min_rooms(day))
```

Output:

```
time  9: start -> 1 in use
time  9: start -> 2 in use
time 10: end   -> 1 in use
time 10: start -> 2 in use
time 10: start -> 3 in use
time 11: end   -> 2 in use
time 11: end   -> 1 in use
time 11: start -> 2 in use
time 12: end   -> 1 in use
time 12: start -> 2 in use
time 13: end   -> 1 in use
time 13: end   -> 0 in use
rooms needed: 3
```

Tuples compare element by element, so at equal times `(10, -1)` sorts before `(10, +1)`. A meeting ending at 10 therefore releases its room before a meeting starting at 10 claims one, which matches the half-open convention. Between 10 and 11 three meetings run at once, so 3 rooms are needed.

Time: O(n log n) for the sort. Space: O(n) for the events.

### A heap of end times

The sweep line returns **how many** rooms are needed but not **which** room each meeting uses. A min-heap of end times (Topic 11) produces an actual assignment. Process meetings in order of start time; the heap holds the occupied rooms, keyed by when each becomes free. If the room at the top of the heap is free by the time the current meeting starts, reuse it; otherwise, open a new room.

![Meetings assigned to rooms, drawn as three lanes. Room 1 holds (9, 10), (10, 11) and (11, 13). Room 2 holds (9, 11) and (12, 13). Room 3 holds (10, 12). On the right, the heap just before (10, 12) arrives holds rooms free at 11, 11: its top frees at 11, later than 10, so every room is busy and room 3 is opened.](images/gr-rooms-heap.svg)

```python
import heapq

def assign_rooms(meetings):
    busy = []                                  # heap of (free_at, room number)
    rooms = 0
    for start, end in sorted(meetings):
        if busy and busy[0][0] <= start:       # the earliest-free room is free now
            _, room = heapq.heappop(busy)
        else:
            rooms += 1                         # every room is busy: open a new one
            room = rooms
        heapq.heappush(busy, (end, room))
        print(f"({start}, {end}) -> room {room}")
    return rooms

print("rooms needed:", assign_rooms(day))
```

Output:

```
(9, 10) -> room 1
(9, 11) -> room 2
(10, 11) -> room 1
(10, 12) -> room 3
(11, 13) -> room 1
(12, 13) -> room 2
rooms needed: 3
```

Time: O(n log n): the sort, plus one push and at most one pop per meeting. Space: O(n) for the heap in the worst case, when all meetings overlap. A booking system needs this version, because it produces the plan as well as the count.

---

## 8. Fewest Removals and Fewest Arrows

Both problems reduce to activity selection: sort by end time and make one pass.

![Top: intervals (1, 2), (2, 3), (3, 4) and (1, 3). Activity selection keeps three of them, so only (1, 3), in red, is removed. Bottom: closed intervals [1, 6], [2, 8], [7, 12] and [10, 16], sorted by end. The first arrow (a point) is placed at 6, the end of the first interval, and covers the first two intervals. The second arrow at 12 covers the other two. Two arrows.](images/gr-arrows.svg)

**Fewest removals.** Given a set of intervals, find the minimum number to remove so that the rest do not overlap, for example the fewest conference talks to cancel. Removing the fewest is equivalent to keeping the most, which is activity selection, so the answer is `n - (maximum number kept)`.

```python
def min_removals(intervals):
    kept, free_at = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda interval: interval[1]):
        if start >= free_at:
            kept += 1
            free_at = end
    return len(intervals) - kept

print(min_removals([(1, 2), (2, 3), (3, 4), (1, 3)]))
print(min_removals([(1, 2), (1, 2), (1, 2)]))
print(min_removals([(1, 2), (2, 3)]))
```

Output:

```
1
2
0
```

**Fewest arrows.** Given closed intervals `[start, end]`, find the minimum number of points such that every interval contains at least one of them. This is known as interval stabbing; the common problem statement describes balloons spread along an x-axis and arrows fired vertically, where an arrow at `x` bursts every balloon whose range contains `x`. The same computation answers questions such as the fewest times a batch job must run so that every request's time window includes a run.

The greedy choice: sort by end and place the first point at the **end** of the first interval. That is the rightmost position that still covers it, so it covers as many later intervals as possible. Skip every interval that contains this point, and place the next point at the end of the first interval that does not.

```python
def min_arrows(intervals):
    arrows, last_shot = [], float("-inf")
    for start, end in sorted(intervals, key=lambda interval: interval[1]):
        if start > last_shot:                  # the last point does not cover this interval
            last_shot = end
            arrows.append(end)
    return arrows

print(min_arrows([(10, 16), (2, 8), (1, 6), (7, 12)]))
print(min_arrows([(1, 2), (3, 4), (5, 6), (7, 8)]))
print(min_arrows([(1, 2), (2, 3), (3, 4), (4, 5)]))
```

Output:

```
[6, 12]
[2, 4, 6, 8]
[2, 4]
```

The comparison is `>` here and `>=` in `min_removals`. The intervals in this problem are closed, so `(1, 2)` and `(2, 3)` share the point 2 and one arrow covers both. Read each problem's definition of overlap before choosing the operator. Time for both: O(n log n). Space: O(n) for the sorted copy.

---

## 9. Jump Game

![Two input lists with their index above each cell. For nums = [2, 3, 1, 1, 4] the farthest reach after each index is 2, 4, 4, 4, 8, so the last index, 4, is reachable: True, in green. For nums = [3, 2, 1, 0, 4] the farthest reach is 3, 3, 3, 3, and index 4 lies beyond it, so it is red and the result is False.](images/gr-jump.svg)

**Jump game** is the following problem: given a list `nums` of non-negative integers, where `nums[i]` is the maximum jump length from index `i`, decide whether the last index is reachable from index 0. It is a reachability question on an implicit graph, and the greedy solution answers it in one pass without building that graph.

For `[2, 3, 1, 1, 4]` the answer is yes: jump from index 0 to index 1, then 3 positions to the end. For `[3, 2, 1, 0, 4]` the answer is no: every path reaches index 3, where `nums[3]` is 0.

The greedy idea: scan left to right and maintain the **farthest reach**, the largest index reachable from any index seen so far. If the current index is beyond the farthest reach, it is unreachable, and so is everything after it.

```python
def can_reach_end(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:                       # index i cannot be reached
            return False
        farthest = max(farthest, i + jump)
    return True

print(can_reach_end([2, 3, 1, 1, 4]), can_reach_end([3, 2, 1, 0, 4]), can_reach_end([0]))
```

Output:

```
True False True
```

Time: O(n). Space: O(1). A DP that marks every reachable index takes O(n^2) in the worst case.

### Fewest jumps

The follow-up asks for the **minimum number of jumps** to reach the last index. This is breadth-first search (Topic 12) on the same implicit graph, done without a queue. The indices reachable in exactly one jump form layer 1; the farthest reach from layer 1 marks the end of layer 2, and so on. Each time the scan passes the end of the current layer, one more jump is needed.

![Fewest jumps for nums = [2, 3, 1, 1, 4], with indices grouped into breadth-first search layers. Layer 0 is index 0. One jump reaches indices 1 and 2, layer 1. A second jump, from index 1, reaches indices 3 and 4, layer 2. The last index is in layer 2, so the answer is 2 jumps.](images/gr-jump-layers.svg)

```python
def fewest_jumps(nums):
    jumps, layer_end, farthest = 0, 0, 0
    for i in range(len(nums) - 1):             # no jump is needed from the last index
        farthest = max(farthest, i + nums[i])
        if i == layer_end:                     # end of this layer: one more jump
            jumps += 1
            layer_end = farthest
    return jumps

print(fewest_jumps([2, 3, 1, 1, 4]), fewest_jumps([2, 3, 0, 1, 4]), fewest_jumps([1, 1, 1, 1]))
```

Output:

```
2 2 3
```

Time: O(n). Space: O(1). The function assumes the last index is reachable, so check with `can_reach_end` first.

---

## 10. Gas Station

The gas station problem: `n` stations lie on a circular route. Station `i` supplies `gas[i]` litres, and driving from station `i` to station `i + 1` (wrapping round to 0) uses `cost[i]` litres. The tank starts empty. Return the index of the station from which a vehicle can complete one full circuit, or -1 if no such station exists. Trying every start costs O(n^2); two facts reduce it to one pass.

![Five stations on a circular route. Each is labelled with the gas it supplies and the cost of the leg to the next station: station 0 supplies 1 and costs 3, station 1 supplies 2 and costs 4, station 2 supplies 3 and costs 5, station 3 supplies 4 and costs 1, station 4 supplies 5 and costs 2. Starting at station 3, highlighted, the tank after each leg is 3, 6, 4, 2 and 0, never negative.](images/gr-gas.svg)

1. If the total gas is less than the total cost, no start works. Otherwise a valid start exists, and this problem guarantees it is unique.
2. If a run that starts at station `s` first has a negative tank after leaving station `i`, then **no station from `s` to `i`** can be a valid start. Each of them would arrive at `i` with no more fuel than this run had. So the next candidate is `i + 1`, with an empty tank.

```python
def start_station(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank, start = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        print(f"station {i}: tank {tank}")
        if tank < 0:                           # no start from `start` to i works
            start, tank = i + 1, 0
    return start

print("start at", start_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))
print("start at", start_station([2, 3, 4], [3, 4, 3]))
```

Output:

```
station 0: tank -2
station 1: tank -2
station 2: tank -2
station 3: tank 3
station 4: tank 6
start at 3
start at -1
```

Starting at station 3, the tank after each leg is 3, 6, 4, 2 and 0. It never becomes negative, so the circuit is completed. Time: O(n). Space: O(1).

---

## 11. Assign Cookies: Matching Two Sorted Lists

This problem matches items from one list to requirements from another. Each requirement can be satisfied by one item whose size is at least the requirement, and each item is used at most once; the goal is to maximise the number of satisfied requirements. It is published as "Assign Cookies" (children with minimum cookie sizes), and the same structure appears when placing jobs on machines by memory or orders on vehicles by capacity. The examples below use jobs that need a minimum amount of memory in GB and machines that each run one job.

![Jobs needing 2, 5, 9, 9, 10 and 15 GB of memory, sorted in one row, and machines with 1, 3, 6, 8 and 20 GB, sorted in another. Lines match the 2 GB job with the 3 GB machine, the 5 GB job with the 6 GB machine, and a 9 GB job with the 20 GB machine. Machines 1 and 8 are too small for the next job in line and are red. Three jobs are placed.](images/gr-cookies.svg)

The greedy choice: give the **smallest machine that is large enough** to the **job with the smallest requirement**. Using a large machine for a small job could leave a larger job with nothing that fits. Sort both lists and walk them with two pointers (Topic 4).

```python
def match_jobs(needs, machines):
    needs, machines = sorted(needs), sorted(machines)
    job = 0
    pairs = []
    for size in machines:                      # smallest machine first
        if job < len(needs) and size >= needs[job]:
            pairs.append((needs[job], size))
            job += 1                           # this job is placed; move to the next
    return pairs

matches = match_jobs([1, 2, 3], [1, 1])
print(len(matches), matches)
matches = match_jobs([5, 10, 2, 9, 15, 9], [6, 1, 20, 3, 8])
print(len(matches), matches)
```

Output:

```
1 [(1, 1)]
3 [(2, 3), (5, 6), (9, 20)]
```

In the second call, the 1 GB machine is too small for any job, and the 8 GB machine is too small for the 9 GB job that is next in line. Time: O(n log n + m log m) for the two sorts, then O(n + m) for the pass. Space: O(n + m) for the sorted copies.

---

## 12. Task Scheduler with Cooldown

A CPU runs one task per time slot. Each task has a type, written as a letter, and after a task runs, the same type must wait `cooldown` slots before it can run again. The CPU may be idle. The problem asks for the minimum number of slots needed to run every task.

![Tasks A A A B B B with a cooldown of 2. The schedule is three frames of 3 slots: A B idle, A B idle, A B. That is 8 slots, matching the formula (3 minus 1) times 3 plus 2. A second row for six A tasks and six others shows A B C, A D E, A F G, then A with two idles, twice, then A: 16 slots.](images/gr-tasks.svg)

The most frequent type determines the shape of the schedule. If `A` occurs 3 times and the cooldown is 2, consecutive `A`s must be at least 3 slots apart: `A _ _ A _ _ A`. That gives `(3 - 1)` complete frames of `cooldown + 1` slots, plus one final slot for each type tied for the highest count. Other tasks fill the gaps. If there are more tasks than gaps, no idle slot is needed and the answer is the number of tasks.

```python
from collections import Counter

def least_slots(tasks, cooldown):
    counts = Counter(tasks)
    most = max(counts.values())
    tied = sum(1 for count in counts.values() if count == most)
    return max(len(tasks), (most - 1) * (cooldown + 1) + tied)

print(least_slots("AAABBB", 2))
print(least_slots("AAABBBCCDD", 2))
print(least_slots("AAAAAABCDEFG", 2))
print(least_slots("AAABBB", 0))
```

Output:

```
8
10
16
6
```

To produce an actual schedule, simulate it with a heap (Topic 11). In each frame of `cooldown + 1` slots, run the types with the most remaining copies, then return them to the heap with one fewer.

```python
def schedule(tasks, cooldown):
    heap = [(-count, task) for task, count in Counter(tasks).items()]   # most copies first
    heapq.heapify(heap)
    order = []
    while heap:
        waiting = []
        for _ in range(cooldown + 1):          # one frame
            if heap:
                negative_count, task = heapq.heappop(heap)
                order.append(task)
                if negative_count + 1 < 0:     # copies of this task remain
                    waiting.append((negative_count + 1, task))
            elif waiting:
                order.append("_")              # idle: no task is allowed to run
        for item in waiting:
            heapq.heappush(heap, item)
    return " ".join(order)

print(schedule("AAABBB", 2))
print(schedule("AAAAAABCDEFG", 2))
```

Output:

```
A B _ A B _ A B
A B C A D E A F G A _ _ A _ _ A
```

Both schedules match the formula: 8 and 16 slots. Time: O(t) for the formula, where `t` is the number of tasks. The simulation is O(t log k) for `k` task types, plus the idle slots.

---

## 13. Fractional Knapsack vs 0/1 Knapsack

The **fractional knapsack** problem gives a capacity and a set of items, each with a weight and a value, and allows any fraction of an item to be taken. The goal is to maximise total value. Sorting by **value per unit of weight** and taking items in that order, splitting the last one if necessary, is always optimal. It applies to divisible quantities: goods sold by weight, a budget spread across activities, bandwidth shared across streams.

![Left: fractional knapsack with capacity 6 kg, filled in order of value per kilogram: 1 kg of saffron worth 10, 3 kg of pepper worth 9 and 2 kg of a 4 kg cumin item worth 4, total 23. Right: 0/1 knapsack with capacity 7 kg and whole items. Greedy by ratio takes the tent and the map, for a value of 8, leaving 1 kg unused, in red. DP takes the jacket and the stove, for a value of 9 with no unused capacity.](images/gr-fractional.svg)

The example uses spices sold by weight, with a 6 kg capacity. Each item is `(name, total weight in kg, total value)`, with value in hundreds of rupees.

```python
def fractional_knapsack(items, capacity):
    total = 0.0
    for name, weight, value in sorted(items, key=lambda item: item[2] / item[1], reverse=True):
        if capacity == 0:
            break
        take = min(weight, capacity)           # all of it, or what still fits
        total += value * take / weight
        capacity -= take
        print(f"take {take} kg of {name} ({value / weight:.1f} per kg)")
    return total

spices = [("salt", 5, 2), ("cumin", 4, 8), ("saffron", 1, 10), ("pepper", 3, 9)]
print(fractional_knapsack(spices, 6))
```

Output:

```
take 1 kg of saffron (10.0 per kg)
take 3 kg of pepper (3.0 per kg)
take 2 kg of cumin (2.0 per kg)
23.0
```

Time: O(n log n) for the sort. Space: O(n).

The **0/1 knapsack** problem is identical except that each item is taken whole or not at all. Applying the same rule to the hiking items from Topic 13 gives a wrong answer:

```python
def greedy_whole(items, capacity):
    chosen, score = [], 0
    for name, weight, value in sorted(items, key=lambda item: item[2] / item[1], reverse=True):
        if weight <= capacity:
            chosen.append(name)
            capacity -= weight
            score += value
    return chosen, score

def knapsack_best(items, capacity):            # the 1-D DP from Topic 13
    best = [0] * (capacity + 1)
    for _, weight, value in items:
        for room in range(capacity, weight - 1, -1):
            best[room] = max(best[room], value + best[room - weight])
    return best[capacity]

trip = [("map", 1, 1), ("jacket", 3, 4), ("stove", 4, 5), ("tent", 5, 7)]
print(greedy_whole(trip, 7), knapsack_best(trip, 7))
print(fractional_knapsack(trip, 7))
```

Output:

```
(['tent', 'map'], 8) 9
take 5 kg of tent (1.4 per kg)
take 2 kg of jacket (1.3 per kg)
9.666666666666666
```

Greedy takes the tent first, as it has the best value per kg. The jacket and stove then no longer fit, so greedy scores 8, while the DP finds jacket + stove for 9. If the jacket could be split, the fractional answer would be 9.67. The reason is unused capacity: with indivisible items, a high-ratio choice can leave space that no remaining item fits. With divisible items, the capacity is always filled completely by the best remaining ratio, so the greedy-choice property holds.

| | Fractional knapsack | 0/1 knapsack |
|---|---|---|
| Can take part of an item? | yes | no |
| Greedy by value per kg | always correct | can be wrong |
| Correct method | greedy, O(n log n) | DP, O(n x W) |
| Real-world example | bulk goods sold by weight, splitting a budget | selecting whole projects or shipments |

---

## 14. Greedy or DP?

Both greedy algorithms and DP solve problems by making a sequence of choices. The difference is whether a single rule can safely make each choice, or whether every option must be compared.

![A tree of choices for paying 6 with coins 1, 3 and 4. From 6 the first coin can leave 5, 3 or 2. Greedy follows only the coin-4 branch: 6, 2, 1, 0, three coins, in red. DP looks at every branch and finds 6, 3, 0 through the coin-3 branch, two coins, in green. The coin-1 branch is gray.](images/gr-choice-tree.svg)

| Look at | Greedy | Dynamic programming |
|---|---|---|
| Choices per step | one, selected by a rule | all of them, compared |
| Revisits a choice? | never | in effect, by comparing every option |
| Typical shape | sort, then one pass | a table of subproblems |
| Typical time | O(n) or O(n log n) | O(n^2), O(n x W), O(m x n) |
| Proof needed | yes: usually an exchange argument | the recurrence is the proof |
| Coin change, canonical coins | correct | correct, but slower |
| Coin change, arbitrary coins | can be wrong | correct |
| Intervals, scheduling | usually correct | rarely needed |
| Knapsack | fractional only | 0/1 |

A practical routine: state the greedy rule, then try to break it with two or three small inputs or a brute-force comparison. If it breaks, use DP. If it does not, prove it.

### The exchange argument

An **exchange argument** proves the greedy-choice property. It takes an arbitrary optimal solution and shows that replacing one of its choices with the greedy choice produces a solution that is still valid and no worse. For activity selection with "earliest end first":

![The exchange argument for activity selection. Top row: any best schedule with meetings B1, B2 and B3. Middle row: the greedy first meeting G1 ends no later than B1. Bottom row: swapping B1 for G1 gives G1, B2, B3: still no clash and still three meetings, so a best schedule can always start with the greedy choice.](images/gr-exchange.svg)

1. Let `OPT` be any optimal schedule, sorted by end time, and let `B1` be its first meeting.
2. Let `G1` be the greedy first meeting. Greedy chose the earliest end overall, so `G1` ends no later than `B1`.
3. Replace `B1` with `G1`. Every other meeting in `OPT` starts at or after `B1` ends, so it also starts at or after `G1` ends: no overlap is created. The count is unchanged, so the new schedule is still optimal.
4. The new schedule agrees with greedy on the first meeting. The meetings after `G1` form an optimal schedule for the remaining requests (optimal substructure), so the same argument applies to the second meeting, the third and so on.

By induction, the greedy schedule has as many meetings as `OPT`, so it is optimal. The same argument fails for "shortest first": substituting the shortest meeting can create an overlap, as `short_trap` showed in Section 6.

A proof is the standard; a randomised comparison against brute force is a quick check that catches wrong rules early:

```python
import random
from itertools import combinations

def brute_max_meetings(meetings):
    for size in range(len(meetings), 0, -1):            # largest group first
        for group in combinations(meetings, size):
            if all(not overlaps(first, second) for first, second in combinations(group, 2)):
                return size
    return 0

random.seed(7)
wrong = 0
for _ in range(100):
    meetings = []
    for _ in range(7):
        start = random.randint(0, 20)
        meetings.append((start, start + random.randint(1, 6)))
    if len(max_meetings(meetings)) != brute_max_meetings(meetings):
        wrong += 1
print("activity selection mismatches:", wrong)

coin_wrong = sum(len(greedy_coins([1, 3, 4], amount)) != len(dp_coins([1, 3, 4], amount))
                 for amount in range(1, 31))
print("greedy coin mismatches for amounts 1 to 30:", coin_wrong)
```

Output:

```
activity selection mismatches: 0
greedy coin mismatches for amounts 1 to 30: 7
```

Zero mismatches in 100 random tests is evidence, not proof. A single mismatch, however, is a disproof, and this kind of test finds one in seconds.

---

## 15. Big O of Greedy Algorithms

Most greedy solutions have the same cost profile: a sort, then one pass. The sort dominates, so the typical bound is O(n log n) time.

| Problem | Main work | Time | Extra space |
|---|---|---|---|
| Change-making, canonical coins | one pass over denominations | O(k + coins returned) | O(1) besides the answer |
| Merge intervals | sort by start + one pass | O(n log n) | O(n) |
| Insert an interval (already sorted) | one pass | O(n) | O(n) |
| Most meetings, fewest removals, fewest arrows | sort by end + one pass | O(n log n) | O(n) for the sorted copy |
| Minimum meeting rooms | sort events, or sort + heap | O(n log n) | O(n) |
| Jump game, fewest jumps | one pass, farthest reach | O(n) | O(1) |
| Gas station | one pass | O(n) | O(1) |
| Assign cookies (match two sorted lists) | two sorts + two pointers | O(n log n + m log m) | O(n + m) |
| Task scheduler (formula) | count with `Counter` | O(t) | O(k) task types |
| Fractional knapsack | sort by value per kg | O(n log n) | O(n) |

If the input arrives already sorted, the sort can be skipped and many of these become O(n).

---

## 16. Greedy in Real Software

Greedy algorithms appear wherever a system must make fast scheduling or allocation decisions, and several well-known algorithms are greedy with a proof of correctness.

![A calendar app finds a free slot for two people between 9 and 17. Asha is busy 9 to 10, 11 to 12 and 14 to 15. Ben is busy 9:30 to 11, 13 to 14 and 16 to 17, drawn in half hours. Merging both lists gives busy blocks 9 to 12, 13 to 15 and 16 to 17. The gaps, 12 to 13 and 15 to 16, are green: free for both.](images/gr-calendar.svg)

| Where | Problem | Greedy idea |
|---|---|---|
| Calendar applications | show busy blocks, find a slot free for everyone | merge intervals, then read the gaps |
| Room and desk booking | how many rooms, and which room each meeting gets | sweep line, heap of end times |
| Operating system schedulers | which process runs next | shortest job first, round robin with time slices |
| File compression (zip, PNG, JPEG) | short codes for common symbols | Huffman coding: repeatedly join the two least frequent symbols |
| Maps and network routing | shortest route | Dijkstra: settle the closest unvisited node next (Topic 12) |
| Network and cable design | connect every site with the least total cable | Kruskal (Topic 15) and Prim: add the cheapest safe edge |
| Delivery routing | an order in which to visit many stops | nearest stop next: fast and usually reasonable, but not optimal |
| Payments and ATMs | notes and coins for an amount | largest denomination first, correct because the currency is canonical |

The delivery row is the exception. Nearest-neighbour routing has no exchange argument and can produce routes far longer than optimal, so it is used as a quick initial plan that other methods then improve. When you present a greedy solution, state whether it is provably optimal or a heuristic that is only usually good.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `sorted(meetings)` for the most meetings | too few meetings chosen | sorting by start lets one long early meeting block many short ones | `sorted(meetings, key=lambda meeting: meeting[1])` |
| `merged[-1][1] = end` on a list of tuples | `TypeError: 'tuple' object does not support item assignment` | tuples are immutable | store blocks as lists: `merged.append([start, end])` |
| `merged[-1][1] = end` in merge | a block shrinks when one interval is inside another | `(1, 10)` then `(2, 3)` sets the end to 3 | `merged[-1][1] = max(merged[-1][1], end)` |
| merging without sorting first | overlapping blocks left unmerged | the loop only compares with the last block | `for start, end in sorted(intervals):` |
| `<` where the problem counts touching as overlap | off by one: one arrow or room too many or too few | `(1, 2)` and `(2, 3)` share the point 2 | check whether intervals are closed or half-open, then choose `<` or `<=` |
| events sorted with `+1` before `-1` at the same time | one room too many | a room is claimed before the meeting ending at that time releases it | use `(time, -1)` for ends so they sort first |
| greedy coin change on an arbitrary coin set | wrong count, or `None` when an answer exists | the coin set is not canonical | test against DP, or use DP (Topic 13) |
| gas station without the total check | returns a start when the circuit is impossible | the one-pass loop only finds a candidate | `if sum(gas) < sum(cost): return -1` first |
| `value // weight` in fractional knapsack | items taken in the wrong order | `//` truncates the ratio, so 1.4 and 1.3 both become 1 | use `/` for the ratio |

---

## Summary

```python
# Greedy: a fixed rule makes each choice, and no choice is undone. Fast, but must be justified.
# Correct when: greedy-choice property + optimal substructure.
# Disprove: compare with brute force or DP on small inputs; one counterexample is enough.
# Prove: exchange argument. Swap the greedy choice into any optimal solution; it gets no worse.

def overlaps(a, b):                            # half-open; use <= for closed intervals
    return a[0] < b[1] and b[0] < a[1]

# Intersection: (max of starts, min of ends), only if start < end.
# Merge: sort by START, compare each interval with the last block only.
# Activity selection: sort by END, take each interval that starts after the last one ends.
#   Fewest removals = n - most kept. Fewest arrows: same idea, closed intervals.
# Meeting rooms: peak of a running count over sorted (time, +1 or -1) events,
#   or a heap of end times to assign each meeting a room.
# Jump game: track the farthest reach; index i is unreachable if i > farthest.
# Gas station: -1 if sum(gas) < sum(cost); if the tank goes negative at i, restart at i + 1.
# Task cooldown: max(len(tasks), (most - 1) * (cooldown + 1) + tied)
# Value per kg: optimal for fractional knapsack, wrong for 0/1 knapsack (use DP).
# Cost: usually a sort, O(n log n), plus one pass, O(n).
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Coins are 1, 6 and 10. Does taking the largest coin first always give the fewest coins? Give a counterexample if not.

**2.** Why does activity selection sort intervals by **end** time rather than start time? Give a small input on which sorting by start time gives the wrong answer.

**3.** What does this return, and why?

```python
print(merge([(1, 10), (2, 3), (4, 5)]))
```

**4.** Meetings `(1, 5)`, `(2, 6)`, `(5, 8)`, `(6, 9)`, `(8, 10)`. How many rooms are needed? Use the sweep line.

**5.** Why is greedy by value per kilogram optimal for fractional knapsack but not for 0/1 knapsack?

<details>
<summary>Answers</summary>

1. No. For 12, greedy gives 10 + 1 + 1 (three coins), but 6 + 6 uses two.
2. The interval that ends first frees the room as early as possible, so it never blocks more later intervals than any other first choice would (the exchange argument in Section 14). Sorting by start fails on `[(0, 10), (1, 3), (4, 6), (7, 9)]`: it takes `(0, 10)` and gets 1 meeting instead of 3.
3. It returns `[[1, 10]]`, after printing one trace line per interval. After sorting, `(2, 3)` and `(4, 5)` both start before 10, and `max` keeps the end at 10, so everything becomes one block.
4. 2 rooms. At most two meetings are in progress at any moment: `(1, 5)` and `(2, 6)`, then `(2, 6)` and `(5, 8)`, then `(5, 8)` and `(6, 9)`, then `(6, 9)` and `(8, 10)`. The ends at 5, 6 and 8 release a room before the meeting starting at the same time claims one.
5. With divisible items, the remaining capacity can always be filled completely with the best remaining ratio, so no capacity is wasted and the greedy-choice property holds. With indivisible items, taking the best-ratio item can leave a gap that no remaining item fits, as with the tent in Section 13.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
