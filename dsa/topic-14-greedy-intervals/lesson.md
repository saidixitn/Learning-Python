# Topic 14: Greedy Algorithms and Intervals

A **greedy algorithm** makes the choice that looks best right now and never changes it later. A cashier giving change works this way: take the biggest note that fits, then the next, until nothing is left. Greedy code is short and fast, usually one sort and one loop. But it gives the right answer only for some problems. This topic shows where greedy works, where it fails, and how to tell the difference. Most problems here are about **intervals**: meetings, bookings and shifts that have a start and an end.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain what makes an algorithm greedy, and show with a counterexample when greedy fails
- Test whether two intervals overlap with one line of code
- Merge overlapping intervals and insert a new interval into a sorted list
- Pick the most non-overlapping meetings, and explain why sorting by end time is the right choice
- Find the fewest meeting rooms with a sweep line or a heap of end times
- Solve fewest removals, fewest arrows, jump game, gas station, assign cookies and task scheduler
- Tell fractional knapsack (greedy works) apart from 0/1 knapsack (greedy fails)
- Give the exchange argument for a greedy choice, and decide between greedy and DP

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Greedy algorithm** | An algorithm that makes the best-looking choice at each step and never undoes it | always hand over the biggest coin that fits |
| **Greedy choice** | The rule a greedy algorithm uses to pick the next step | "the meeting that ends first" |
| **Local best vs overall best** | The best choice for this step, compared with the best answer for the whole problem | a 4 coin first is locally best, but 3 + 3 is the overall best for 6 |
| **Counterexample** | One input on which an idea gives the wrong answer | coins 1, 3, 4 and amount 6 |
| **Interval** | A range with a start and an end | a meeting `(9, 11)` |
| **Overlap** | Two intervals share some time | `(9, 11)` and `(10, 12)` |
| **Half-open interval** | Includes the start but not the end, so touching intervals do not overlap | `[9, 10)` and `[10, 11)` |
| **Merge** | Joining overlapping intervals into one | `(9, 11)` and `(10, 12)` become `(9, 12)` |
| **Sweep line** | Moving along time from left to right and handling each start or end event in order | counting rooms in use at each moment |
| **Event** | A single moment where something starts or ends | `(10, +1)` means a meeting starts at 10 |
| **Activity selection** | Choosing the most intervals with no two overlapping | the most meetings in one room |
| **Farthest reach** | The furthest position you can get to from everything seen so far | jump game |
| **Cooldown** | A gap that must pass before the same kind of task can run again | a printer that rests between colour jobs |
| **Fractional knapsack** | A knapsack where you may take part of an item | scooping 2 kg out of a 4 kg sack of rice |
| **Exchange argument** | A proof that swaps a part of any best answer for the greedy choice without making it worse | swapping in the meeting that ends first |
| **Canonical coin system** | A set of coins where grabbing the biggest coin always gives the fewest coins | 1, 2, 5, 10, 20, 50 |

Terms used from earlier: Big O (Topic 1), two pointers (Topic 4), sorting with a `key` (Topic 8), heaps and `heapq` (Topic 11), Dijkstra (Topic 12), coin change and 0/1 knapsack with DP (Topic 13).

## Recall

1. What does `sorted(pairs, key=lambda pair: pair[1])` do?
2. What does `heapq.heappop(heap)` return, and how long does it take?
3. In Topic 13, what is the fewest number of coins for amount 6 with coins 1, 3 and 4, and which coins are they?

<details>
<summary>Answers</summary>

1. It returns a new list of the pairs sorted by their second item, in O(n log n) time (Topic 8).
2. The smallest item in the heap, which it removes. It takes O(log n) time (Topic 11).
3. Two coins: 3 + 3 (Topic 13).

</details>

---

## 1. What Is a Greedy Algorithm?

A cashier owes a customer 289 rupees. The cashier takes the biggest note that is not more than what is still owed (200), then the biggest that fits the 89 left (50), then 20, 10, 5, 2 and 2. That is seven pieces of money, with no planning ahead.

![A cashier's till with notes and coins of 500, 200, 100, 50, 20, 10, 5, 2 and 1. To give 289 she takes the biggest that fits each time: 200 leaves 89, 50 leaves 39, 20 leaves 19, 10 leaves 9, 5 leaves 4, 2 leaves 2, and 2 leaves 0. Seven pieces, and no choice is ever undone.](images/gr-cashier.svg)

Every greedy algorithm has this shape:

1. Pick a **greedy choice**: a simple rule for the best next step.
2. Make that choice, and **never undo it**.
3. Repeat on what is left until the problem is solved.

```python
def give_change(amount, coins=(500, 200, 100, 50, 20, 10, 5, 2, 1)):
    given = []
    for coin in coins:                         # biggest first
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

Time: O(k + c), where `k` is the number of coin types and `c` the number of coins handed over. Space: O(c) for the result. The DP table in Topic 13 needs O(amount x k) time, so greedy is much faster when it is correct.

DP tries **every** choice at each step and keeps the best. Greedy tries **one** choice per step and trusts it. When that trust is justified, greedy is simpler and faster. When it is not, greedy gives the wrong answer.

---

## 2. When Greedy Works and When It Fails

Real money is designed so that grabbing the biggest coin is always best. Such a coin set is called **canonical**. Change the coins and the rule breaks. With coins 1, 3 and 4 and an amount of 6, greedy takes a 4, then 1 + 1: three coins. The best answer is 3 + 3: two coins.

![Coins 1, 3 and 4, amount 6, solved two ways. Greedy grabs 4, leaving 2, then 1 and 1: three coins, shown in red. DP compares every first coin and finds 3 then 3: two coins, in green. Below, with only coins 3 and 4, greedy grabs 4 and is stuck at 2, while 3 + 3 works.](images/gr-coin-fail.svg)

```python
def greedy_coins(coins, amount):
    given = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            amount -= coin
            given.append(coin)
    return given if amount == 0 else None      # None: greedy got stuck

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

In the second line, greedy takes a 4, is left with 2, and cannot finish at all.

One counterexample is enough to prove a greedy idea wrong. A quick way to find one is to compare greedy with DP for many small amounts:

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

The real coin sets (the first two) never fail. A set with no 5 fails at 30: greedy gives six coins, DP gives three. **Before you code a greedy idea, spend a minute trying to break it with a small input.** If you cannot, look for a reason it is correct (Section 14).

---

## 3. Intervals: Start, End and Overlap

An **interval** is a pair `(start, end)`: a meeting from 9 to 11, or a hotel stay from the 3rd to the 7th. Most interval problems start with one test: **do these two overlap?**

![Four pairs of meetings on a timeline from 8 to 15. (9, 11) and (10, 12) overlap from 10 to 11, shaded yellow. (9, 13) contains (10, 11). (9, 10) and (10, 11) only touch at 10, which is not an overlap. (9, 10) and (14, 15) are far apart. The rule: a starts before b ends and b starts before a ends.](images/gr-overlap.svg)

`a` and `b` overlap when `a` starts before `b` ends **and** `b` starts before `a` ends.

Here intervals are half-open: a meeting from 9 to 10 and one from 10 to 11 only touch, so one room can host both. If touching counts as overlap in your problem, use `<=` instead of `<`.

```python
def overlaps(a, b):
    return a[0] < b[1] and b[0] < a[1]

print(overlaps((9, 11), (10, 12)))             # partly overlap
print(overlaps((9, 13), (10, 11)))             # one inside the other
print(overlaps((9, 10), (10, 11)))             # only touch at 10
print(overlaps((9, 10), (14, 15)))             # far apart
print(overlaps((14, 15), (9, 10)))             # order does not matter
```

Output:

```
True
True
False
False
False
```

When two intervals overlap, the shared part runs from the later start to the earlier end:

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

Time: O(1) for both. Most interval algorithms in this topic are "sort the intervals, then walk through them once, using this test".

---

## 4. Merge Overlapping Intervals

A calendar app shows your busy times for the day. The meetings are stored in any order, and some overlap. The app wants a clean list of busy blocks. For example, `(9, 10)`, `(9, 12)`, `(13, 15)`, `(14, 16)` and `(16, 17)` become two blocks: 9 to 12 and 13 to 17.

![Merging busy times on a timeline from 9 to 17. The intervals sorted by start are (9, 10), (9, 12), (13, 15), (14, 16) and (16, 17). Frame by frame: (9, 10) starts a block; (9, 12) stretches it to 9 to 12; (13, 15) starts a new block; (14, 16) stretches it to 16; (16, 17) touches it and stretches it to 17. The result is two blocks, 9 to 12 and 13 to 17.](images/gr-merge.svg)

The idea: **sort by start time**. Then you only need to compare each interval with the **last** block. If it starts before (or exactly when) the last block ends, stretch the block. Otherwise start a new block.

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

- `max(merged[-1][1], end)`: when one interval sits inside another, such as `(1, 10)` then `(2, 3)`, the end must not shrink.
- Blocks are lists, not tuples, because a tuple cannot be changed.

Here `<=` joins blocks that only touch, which is what a calendar wants: 13 to 16 and 16 to 17 are one busy afternoon.

Time: O(n log n) for the sort, then O(n) for the loop. Space: O(n) for the result.

---

## 5. Insert an Interval

Your calendar is already a sorted list of busy blocks that do not overlap. A new meeting is booked. Because the list is sorted, you do not need to sort again. Walk through it in three phases:

![Inserting the meeting (4, 8) into the sorted blocks (1, 2), (3, 5), (6, 7), (8, 10) and (12, 16). Phase 1 keeps (1, 2) because it ends before 4. Phase 2 absorbs (3, 5), (6, 7) and (8, 10) because each starts by 8, stretching the new block to (3, 10). Phase 3 copies (12, 16). The result is (1, 2), (3, 10), (12, 16).](images/gr-insert.svg)

1. Copy every block that **ends before** the new one starts.
2. **Absorb** every block that starts before (or when) the new one ends: stretch the new block to cover it.
3. Add the stretched new block, then copy everything left.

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

The new meeting `(4, 8)` overlaps `(3, 5)`, `(6, 7)` and `(8, 10)`, so all four become `(3, 10)`. In the third example, `(0, 1)` touches `(1, 2)`, so they are joined.

Time: O(n), one pass with no sort. Space: O(n) for the new list. Adding the interval and calling `merge` also works, but costs O(n log n) because it ignores that the list is already sorted.

---

## 6. Activity Selection: Most Meetings in One Room

An office has one meeting room and a list of requested bookings. Which bookings should be accepted so that the **most meetings** happen, with no two overlapping?

![Eleven meeting requests drawn on a timeline from 0 to 16, sorted by end time. The greedy choice takes the meeting that ends first, (1, 4), then the next that starts after 4, (5, 7), then (8, 11), then (12, 16). Those four are green; the others are gray because they clash with a chosen meeting.](images/gr-activity.svg)

The greedy choice: **pick the meeting that ends first**. It frees the room as early as possible, which leaves the most time for the rest. Then pick the next meeting that starts after it ends, and repeat.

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

Out of 11 requests, at most 4 can happen. Time: O(n log n) for the sort plus O(n) for the loop. Space: O(n) for the sorted copy.

### Why sort by end time?

Three rules sound reasonable: earliest start, shortest meeting, and earliest end. Only one is always right. This code tries all three. The first two rules do not visit meetings in time order, so it checks each meeting against **every** chosen meeting with `overlaps` from Section 3:

![Three greedy rules on small examples. Earliest start on (0, 10), (1, 3), (4, 6), (7, 9) takes the long (0, 10) meeting and gets 1, with the three short meetings blocked in red. Shortest first on (1, 5), (4, 7), (6, 10) takes (4, 7) and blocks both others. Earliest end gets 3 and 2 meetings, the best answers.](images/gr-sort-rules.svg)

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

"Earliest start" takes the long `(0, 10)` meeting and blocks three short ones. "Shortest" takes `(4, 7)`, which clashes with both others. "Earliest end" gets the best answer both times. Section 14 shows why it is always right.

---

## 7. Minimum Meeting Rooms

Now every meeting must happen. How many rooms does the office need? The answer is the largest number of meetings running **at the same moment**.

![Six meetings from 9 to 13 drawn as bars, and a sweep line moving left to right. Below, the number of rooms in use in each hour: 2 from 9 to 10, 3 from 10 to 11, 2 from 11 to 12 and 2 from 12 to 13. The peak of 3, between 10 and 11, is the number of rooms needed.](images/gr-rooms-sweep.svg)

A **sweep line** finds it. Picture a vertical line moving across the day from left to right. Each start takes a room (+1). Each end frees a room (-1). Sort all these events by time and keep a running count. The highest count is the answer.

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

Sorting puts `-1` before `+1` at the same time. So a meeting ending at 10 frees its room before a meeting starting at 10 takes one. Between 10 and 11, three meetings run at once, so 3 rooms are needed.

Time: O(n log n) for the sort. Space: O(n) for the events.

### A heap of end times

The sweep line says **how many** rooms, but not **which** room each meeting gets. A min-heap of end times (Topic 11) gives both. Go through meetings by start time. The heap holds the rooms in use, ordered by when they become free. If the room that frees up first is free when this meeting starts, reuse it. Otherwise open a new room.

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

Time: O(n log n): the sort, plus one push and at most one pop per meeting. Space: O(n) for the heap when all meetings overlap. A real booking system needs this version, because it gives the actual plan.

---

## 8. Fewest Removals and Fewest Arrows

These two problems are activity selection in a different form.

![Top: talks (1, 2), (2, 3), (3, 4) and (1, 3). Keeping the most non-overlapping talks keeps three, so only (1, 3), in red, is cancelled. Bottom: four balloons covering 1 to 6, 2 to 8, 7 to 12 and 10 to 16. Sorted by end, the first arrow is shot at 6, the end of the first balloon, bursting the first two. The next arrow at 12 bursts the other two. Two arrows.](images/gr-arrows.svg)

**Fewest removals.** A conference has talks that clash. What is the fewest talks to cancel so that none overlap? Cancelling the fewest is the same as **keeping the most**, which is activity selection. So the answer is `n - (most you can keep)`.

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

**Fewest arrows.** Balloons are taped along a wall. Each covers positions from `start` to `end`. An arrow shot straight up at position `x` bursts every balloon whose range includes `x`, ends included. What is the fewest arrows that burst them all?

The greedy choice: sort by end. Shoot the first arrow at the **end** of the first balloon. That is as far right as it can go while still hitting it, so it hits as many other balloons as possible. Skip every balloon that arrow hits. Shoot the next arrow at the end of the first balloon it missed.

```python
def min_arrows(balloons):
    arrows, last_shot = [], float("-inf")
    for start, end in sorted(balloons, key=lambda balloon: balloon[1]):
        if start > last_shot:                  # the last arrow missed this balloon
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

Note `>` here but `>=` in `min_removals`. A balloon ending at 2 and one starting at 2 can share an arrow at 2, so here touching counts as overlap. Read each problem's wording carefully. Time for both: O(n log n). Space: O(n) for the sorted copy.

---

## 9. Jump Game

Stepping stones cross a river. Each stone has a number: from that stone, you can jump forward up to that many stones. Starting on the first stone, can you reach the last one?

![Two rows of stepping stones. For 2, 3, 1, 1, 4 the farthest reach after each stone is 2, 4, 4, 4, 8, so the last stone, index 4, is reachable: green. For 3, 2, 1, 0, 4 the farthest reach is 3, 3, 3, 3, and stone 4 lies beyond it, so it is red and cannot be reached.](images/gr-jump.svg)

`[2, 3, 1, 1, 4]`: jump from stone 0 to stone 1, then 3 stones to the end. Yes. `[3, 2, 1, 0, 4]`: every route lands on stone 3, which has 0, so you are stuck. No.

The greedy idea: walk left to right and keep the **farthest reach**, the furthest stone you could get to from any stone so far. If the current stone is beyond the farthest reach, you could never have got there.

```python
def can_cross(stones):
    farthest = 0
    for i, jump in enumerate(stones):
        if i > farthest:                       # this stone cannot be reached
            return False
        farthest = max(farthest, i + jump)
    return True

print(can_cross([2, 3, 1, 1, 4]), can_cross([3, 2, 1, 0, 4]), can_cross([0]))
```

Output:

```
True False True
```

Time: O(n). Space: O(1). A DP that marks every reachable stone would take O(n^2).

### Fewest jumps

The follow-up: what is the **fewest** jumps to reach the end? Think of it as breadth-first search (Topic 12) in layers. The stones you can reach with 1 jump are layer 1. The farthest reach from layer 1 is the end of layer 2, and so on. Each time you walk past the end of the current layer, you need one more jump.

![Fewest jumps on stones 2, 3, 1, 1, 4, grouped into layers like breadth-first search. Layer 0 is stone 0. One jump reaches stones 1 and 2, layer 1. A second jump from stone 1 reaches stones 3 and 4, layer 2. The last stone is in layer 2, so 2 jumps.](images/gr-jump-layers.svg)

```python
def fewest_jumps(stones):
    jumps, layer_end, farthest = 0, 0, 0
    for i in range(len(stones) - 1):           # no jump needed from the last stone
        farthest = max(farthest, i + stones[i])
        if i == layer_end:                     # end of this layer: jump again
            jumps += 1
            layer_end = farthest
    return jumps

print(fewest_jumps([2, 3, 1, 1, 4]), fewest_jumps([2, 3, 0, 1, 4]), fewest_jumps([1, 1, 1, 1]))
```

Output:

```
2 2 3
```

Time: O(n). Space: O(1). This assumes the end can be reached, so check with `can_cross` first.

---

## 10. Gas Station

A delivery van drives around a ring road with petrol stations. At station `i` it can fill up `gas[i]` litres. Driving from station `i` to the next one uses `cost[i]` litres. The tank starts empty. From which station can it start and drive the whole circle once? If none, return -1.

![Five petrol stations on a ring road. Each shows gas to fill and cost to the next station: station 0 gives 1 and costs 3, station 1 gives 2 and costs 4, station 2 gives 3 and costs 5, station 3 gives 4 and costs 1, station 4 gives 5 and costs 2. Starting at station 3, highlighted, the tank after each leg is 3, 6, 4, 2 and 0, never below zero.](images/gr-gas.svg)

Two facts make this one pass:

1. If the total gas is less than the total cost, no start works. Otherwise a start exists (this problem says there is exactly one).
2. If you start at station `s` and the tank goes below zero after station `i`, then **no station from `s` to `i`** can be the start. Each of them would reach `i` with no more petrol than you had. So move the start to `i + 1` and empty the tank.

```python
def start_station(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank, start = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        print(f"station {i}: tank {tank}")
        if tank < 0:                           # stuck: no start up to i works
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

Starting at station 3, the tank after each leg is 3, 6, 4, 2 and 0. It never goes below zero, so the van gets all the way round. Time: O(n). Space: O(1). Trying every start would be O(n^2).

---

## 11. Assign Cookies: Matching Two Sorted Lists

A parent has cookies of different sizes and children with different appetites. A child is happy if their cookie is at least as big as their appetite. Each child gets at most one cookie. How many children can be made happy? The same shape appears in real tasks, such as matching orders to vans by capacity.

![Children with appetites 2, 5, 9, 9, 10 and 15 sorted in one row, and cookies of size 1, 3, 6, 8 and 20 sorted in another. Lines match appetite 2 with cookie 3, appetite 5 with cookie 6, and appetite 9 with cookie 20. Cookies 1 and 8 are too small for the next child and are red. Three children are happy.](images/gr-cookies.svg)

The greedy choice: give the **smallest cookie that is big enough** to the **least hungry child**. Giving a big cookie to a child with a small appetite could leave a hungrier child with nothing. Sort both lists, then walk them with two pointers (Topic 4).

```python
def assign_cookies(appetites, cookies):
    appetites, cookies = sorted(appetites), sorted(cookies)
    child = 0
    pairs = []
    for size in cookies:                       # smallest cookie first
        if child < len(appetites) and size >= appetites[child]:
            pairs.append((appetites[child], size))
            child += 1                         # this child is happy; next child
    return pairs

matches = assign_cookies([1, 2, 3], [1, 1])
print(len(matches), matches)
matches = assign_cookies([5, 10, 2, 9, 15, 9], [6, 1, 20, 3, 8])
print(len(matches), matches)
```

Output:

```
1 [(1, 1)]
3 [(2, 3), (5, 6), (9, 20)]
```

In the second example, the cookie of size 1 is too small for anyone, and 8 is too small for a 9. Time: O(n log n + m log m) for the two sorts, then O(n + m). Space: O(n + m) for the sorted copies.

---

## 12. Task Scheduler with Cooldown

A CPU runs tasks, one per time slot. Each task has a type, written as a letter. After a task runs, the same type must wait `cooldown` slots before it runs again. The CPU can sit idle. What is the fewest slots needed to finish everything?

![Tasks A A A B B B with a cooldown of 2. The schedule is three frames of 3 slots: A B idle, A B idle, A B. That is 8 slots, matching the formula (3 minus 1) times 3 plus 2. A second row for six A tasks and six others shows A B C, A D E, A F G, then A with two idles, twice, then A: 16 slots.](images/gr-tasks.svg)

The key idea: the **most frequent** task decides the shape. If `A` appears 3 times and the cooldown is 2, the A's must be at least 3 slots apart: `A _ _ A _ _ A`. That makes `(3 - 1)` full frames of `cooldown + 1` slots. Then add one final slot for each task type tied for most frequent. Other tasks fill the gaps. If there are more tasks than gaps, no idle time is needed, and the answer is just the number of tasks.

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

To see an actual schedule, simulate it with a heap (Topic 11). In each frame of `cooldown + 1` slots, run the task types with the most copies left, then put them back with one fewer.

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
                if negative_count + 1 < 0:     # copies of this task are left
                    waiting.append((negative_count + 1, task))
            elif waiting:
                order.append("_")              # idle: nothing is allowed to run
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

Both schedules have the lengths the formula gave: 8 and 16 slots. Time: O(t) for the formula, where `t` is the number of tasks. The simulation is O(t log k) for `k` task types, plus the idle slots.

---

## 13. Fractional Knapsack vs 0/1 Knapsack

At a spice market you fill a bag that holds 6 kg. Spices are sold loose, so you can scoop any amount. Each sack has a total weight and a total value. To get the most value, scoop the spice with the **highest value per kilogram** first, then the next, until the bag is full. With loose goods this greedy rule is always right. This is the **fractional knapsack**.

![Left: a 6 kg spice bag filled greedily by value per kilogram: 1 kg saffron worth 10, 3 kg pepper worth 9 and 2 kg of a 4 kg cumin sack worth 4, total 23. Right: the 7 kg backpack with whole items. Greedy by ratio takes the tent and the map, scoring 8 and leaving 1 kg of wasted space in red. DP takes the jacket and stove, scoring 9 with no space wasted.](images/gr-fractional.svg)

```python
def fractional_knapsack(sacks, capacity):
    total = 0.0
    for name, weight, value in sorted(sacks, key=lambda sack: sack[2] / sack[1], reverse=True):
        if capacity == 0:
            break
        take = min(weight, capacity)           # all of it, or what still fits
        total += value * take / weight
        capacity -= take
        print(f"take {take} kg of {name} ({value / weight:.1f} per kg)")
    return total

sacks = [("salt", 5, 2), ("cumin", 4, 8), ("saffron", 1, 10), ("pepper", 3, 9)]
print(fractional_knapsack(sacks, 6))
```

Output:

```
take 1 kg of saffron (10.0 per kg)
take 3 kg of pepper (3.0 per kg)
take 2 kg of cumin (2.0 per kg)
23.0
```

Time: O(n log n) for the sort. Space: O(n).

Now use the same rule on the hiking backpack from Topic 13, where items must be taken **whole**:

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

Greedy packs the tent first (best value per kg). Then the jacket and stove no longer fit, so it gets 8. The DP finds jacket + stove for 9. If you could cut the jacket, greedy would get 9.67. The difference: with whole items, a good-looking choice can leave **wasted space** that nothing else fills. With loose goods, no space is ever wasted.

| | Fractional knapsack | 0/1 knapsack |
|---|---|---|
| Can take part of an item? | yes | no |
| Greedy by value per kg | always correct | can be wrong |
| Correct method | greedy, O(n log n) | DP, O(n x W) |
| Real-world example | buying loose rice, filling a fuel budget | packing a backpack, choosing projects |

---

## 14. Greedy or DP?

Both solve "make a series of choices to get the best answer". The question is whether one simple rule can safely make each choice.

![A tree of choices for paying 6 with coins 1, 3 and 4. From 6 the first coin can leave 5, 3 or 2. Greedy follows only the coin-4 branch: 6, 2, 1, 0, three coins, in red. DP looks at every branch and finds 6, 3, 0 through the coin-3 branch, two coins, in green. The coin-1 branch is gray.](images/gr-choice-tree.svg)

| Look at | Greedy | Dynamic programming |
|---|---|---|
| Choices per step | one, chosen by a rule | all of them, compared |
| Goes back on a choice? | never | effectively, by comparing every option |
| Typical shape | sort, then one loop | a table of subproblems |
| Typical time | O(n) or O(n log n) | O(n^2), O(n x W), O(m x n) |
| Proof needed | yes: an exchange argument | the recurrence is the proof |
| Coin change, real coins | works | works, but slower |
| Coin change, any coins | fails | works |
| Intervals, scheduling | usually works | rarely needed |
| Knapsack | only the fractional kind | the 0/1 kind |

A good routine: suggest the greedy idea and try to break it with two or three small inputs. If you can break it, switch to DP. If you cannot, explain why it works.

### The exchange argument

How do you know "pick the meeting that ends first" is always right? The **exchange argument** shows it in plain steps:

![The exchange argument for activity selection. Top row: any best schedule with meetings B1, B2 and B3. Middle row: the greedy first meeting G1 ends no later than B1. Bottom row: swapping B1 for G1 gives G1, B2, B3: still no clash and still three meetings, so a best schedule can always start with the greedy choice.](images/gr-exchange.svg)

1. Take any best schedule: one with the most meetings possible.
2. Look at its first meeting. The greedy first meeting ends at the same time or **earlier**, because greedy picked the earliest end of all.
3. Swap the best schedule's first meeting for the greedy one. Nothing breaks: the greedy meeting ends no later, so it cannot clash with the second meeting. The count is the same, so the schedule is still a best one.
4. Now both agree on the first meeting. Repeat the same swap for the second meeting, the third, and so on.

At the end, the greedy schedule **is** a best schedule. The same steps fail for "shortest first": swapping in the shortest meeting can create a clash, as `short_trap` showed in Section 6.

You can also test a greedy idea against brute force on many small random inputs:

```python
import random
from itertools import combinations

def brute_max_meetings(meetings):
    for size in range(len(meetings), 0, -1):            # biggest group first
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

No mismatch in 100 random tests is not a proof. But one mismatch is a disproof, and it takes seconds to find.

---

## 15. Big O of Greedy Algorithms

Most greedy solutions cost the same: a sort, then one pass. The sort usually takes the most time.

| Problem | Main work | Time | Extra space |
|---|---|---|---|
| Give change, canonical coins | one pass over coin types | O(k + coins given) | O(1) besides the answer |
| Merge intervals | sort by start + one pass | O(n log n) | O(n) |
| Insert an interval (already sorted) | one pass | O(n) | O(n) |
| Most meetings, fewest removals, fewest arrows | sort by end + one pass | O(n log n) | O(n) for the sorted copy |
| Minimum meeting rooms | sort events, or sort + heap | O(n log n) | O(n) |
| Jump game, fewest jumps | one pass, farthest reach | O(n) | O(1) |
| Gas station | one pass | O(n) | O(1) |
| Assign cookies | two sorts + two pointers | O(n log n + m log m) | O(n + m) |
| Task scheduler (formula) | count with `Counter` | O(t) | O(k) task types |
| Fractional knapsack | sort by value per kg | O(n log n) | O(n) |

If the input is already sorted, the sort is not needed, and many of these become O(n).

---

## 16. Greedy in Real Software

![A calendar app finds a free slot for two people between 9 and 17. Asha is busy 9 to 10, 11 to 12 and 14 to 15. Ben is busy 9:30 to 11, 13 to 14 and 16 to 17, drawn in half hours. Merging both lists gives busy blocks 9 to 12, 13 to 15 and 16 to 17. The gaps, 12 to 13 and 15 to 16, are green: free for both.](images/gr-calendar.svg)

| Where | Problem | Greedy idea |
|---|---|---|
| Calendar apps | show busy blocks, find a free slot for everyone | merge intervals, then look at the gaps |
| Room and desk booking | how many rooms, and which room each meeting gets | sweep line, heap of end times |
| CPU scheduling in an operating system | which program runs next | shortest job first, round robin with time slices |
| File compression (zip, PNG, JPEG) | short codes for common symbols | Huffman coding: always join the two rarest symbols |
| Maps and network routing | shortest route | Dijkstra: always settle the closest unvisited place (Topic 12) |
| Laying cables or roads | connect every town with the least cable | Kruskal (Topic 15) and Prim: always add the cheapest safe link |
| Delivery routes | an order for many stops | nearest stop next: fast, good, but not always the best |
| Shops and ATMs | notes and coins for change | biggest note first, safe because real currency is canonical |

The delivery row is a warning. "Nearest stop next" is fast, but it can give a route that is clearly too long. Companies use it as a quick first plan and then improve it. Always be clear whether your greedy answer is **always** the best, or only a good, fast guess.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `sorted(meetings)` for the most meetings | too few meetings chosen | sorting by start lets a long early meeting block many short ones | `sorted(meetings, key=lambda meeting: meeting[1])` |
| `merged[-1][1] = end` on a list of tuples | `TypeError: 'tuple' object does not support item assignment` | tuples cannot change | store blocks as lists: `merged.append([start, end])` |
| `merged[-1][1] = end` in merge | a block shrinks when one interval is inside another | `(1, 10)` then `(2, 3)` sets the end to 3 | `merged[-1][1] = max(merged[-1][1], end)` |
| merging without sorting first | overlapping blocks left unmerged | the loop only compares with the last block | `for start, end in sorted(intervals):` |
| `<` where the problem counts touching as overlap | off by one: one arrow or room too many | `(1, 2)` and `(2, 3)` share the point 2 | read the wording, then choose `<` or `<=` |
| events sorted with `+1` before `-1` at the same time | one room too many | a room is taken before the meeting ending then frees it | use `(time, -1)` for ends so they sort first |
| greedy coin change on any coin set | wrong count, or `None` when an answer exists | the coin set is not canonical | test against DP, or use DP (Topic 13) |
| gas station without the total check | returns a start even when the trip is impossible | the one-pass loop only finds a candidate | `if sum(gas) < sum(cost): return -1` first |
| `value // weight` in fractional knapsack | wrong order of items | `//` rounds the ratio down, so 1.4 and 1.3 both become 1 | use `/` for the ratio |

---

## Summary

```python
# Greedy: one simple rule picks each step, and no step is undone. Fast, but check it.
# Break it: compare with brute force or DP on small inputs. One counterexample means it is wrong.
# Prove it: exchange argument. Swap the greedy choice into any best answer; it gets no worse.

def overlaps(a, b):                            # use <= if touching counts
    return a[0] < b[1] and b[0] < a[1]

# Shared part of two intervals: (max of starts, min of ends), only if start < end.
# Merge: sort by START, compare each interval with the last block only.
# Most meetings: sort by END, take each meeting that starts after the last one ends.
#   Fewest removals = n - most meetings. Fewest arrows: same idea, touching counts.
# Meeting rooms: the peak of a running count over sorted (time, +1 or -1) events,
#   or a heap of end times to say which room each meeting gets.
# Jump game: track the farthest reach; you are stuck if i > farthest.
# Gas station: no start if sum(gas) < sum(cost); if the tank drops below 0 at i, start at i + 1.
# Task cooldown: max(len(tasks), (most - 1) * (cooldown + 1) + tied)
# Value per kg: right for fractional knapsack, wrong for 0/1 knapsack (use DP).
# Cost: usually a sort, O(n log n), plus one pass, O(n).
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Coins are 1, 6 and 10. Does grabbing the biggest coin always give the fewest coins? Give a counterexample if not.

**2.** Why does activity selection sort meetings by **end** time and not by start time? Give a small input where sorting by start time gives the wrong answer.

**3.** What does this return, and why?

```python
print(merge([(1, 10), (2, 3), (4, 5)]))
```

**4.** Meetings `(1, 5)`, `(2, 6)`, `(5, 8)`, `(6, 9)`, `(8, 10)`. How many rooms are needed? Use the sweep line.

**5.** Why is greedy by value per kilogram correct for fractional knapsack but not for 0/1 knapsack?

<details>
<summary>Answers</summary>

1. No. For 12, greedy gives 10 + 1 + 1 (three coins), but 6 + 6 is two coins.
2. The meeting that ends first frees the room as early as possible, so it never blocks more later meetings than another choice would. Sorting by start fails on `[(0, 10), (1, 3), (4, 6), (7, 9)]`: it takes `(0, 10)` and gets 1 meeting instead of 3.
3. It returns `[[1, 10]]`, after printing one trace line per interval. After sorting, `(2, 3)` and `(4, 5)` both start before 10, and `max` keeps the end at 10, so everything is one block.
4. 2 rooms. At most two meetings run at the same moment: `(1, 5)` and `(2, 6)`, then `(2, 6)` and `(5, 8)`, then `(5, 8)` and `(6, 9)`, then `(6, 9)` and `(8, 10)`. The ends at 5, 6 and 8 free a room before the meeting starting at the same time takes one.
5. With loose goods you can always fill the bag completely with the best-value spice left, so no space is wasted. With whole items, taking the best-ratio item can leave a gap that no remaining item fits, as with the tent in Section 13.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
