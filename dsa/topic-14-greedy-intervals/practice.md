# Topic 14: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 14 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the brute-force idea. After coding, write the time and space complexity in a comment.
- For every greedy exercise, also write the greedy choice in one sentence, and try to break it with a small input before you code it.
- Draw intervals on paper first: one bar per interval on a timeline.

---

## Level 1: Fundamentals

### Exercise 1: Can one person attend every meeting?

Write `can_attend_all(meetings)`. It takes a list of `(start, end)` pairs in any order and returns `True` if no two meetings overlap, otherwise `False`. A meeting that ends at 5 and one that starts at 5 do not overlap.

```python
print(can_attend_all([(0, 30), (5, 10), (15, 20)]))
print(can_attend_all([(7, 10), (2, 4)]))
print(can_attend_all([(1, 5), (5, 8)]))
print(can_attend_all([]))
```

Expected output:

```
False
True
True
True
```

<details><summary>Hint 1</summary>

Comparing every pair is O(n^2). After sorting by start time, any clash must be between two neighbours in the sorted list.
</details>

<details><summary>Hint 2</summary>

Loop from the second meeting and compare its start with the previous meeting's end. Use `>=` so touching meetings are allowed.
</details>

---

### Exercise 2: The lemonade stand

A lemonade costs 5. Customers queue, and each pays with one 5, 10 or 20 note. You start with no money and must give exact change to each customer, in order. Write `lemonade(bills)`. It takes the list of notes in queue order and returns `True` if you can give everyone correct change, otherwise `False`.

```python
print(lemonade([5, 5, 5, 10, 20]))
print(lemonade([5, 5, 10, 10, 20]))
print(lemonade([10]))
print(lemonade([5, 5, 5, 5, 20, 20]))
```

Expected output:

```
True
False
False
False
```

<details><summary>Hint 1</summary>

You only need to count how many 5s and 10s you hold. A 20 is never given as change, so you do not need to count those.
</details>

<details><summary>Hint 2</summary>

For a 20 you owe 15: either a 10 and a 5, or three 5s. Greedy choice: give the 10 first when you have one, because 5s are more useful later (they can change a 10, and a 10 cannot).
</details>

---

### Exercise 3: My free time today

Write `free_slots(busy, day_start, day_end)`. `busy` is a list of `(start, end)` meeting times. They may overlap, come in any order, and go past the day's start or end. Return the free gaps between `day_start` and `day_end` as a list of `(start, end)` pairs, in time order.

```python
print(free_slots([(13, 15), (9, 10), (12, 13), (16, 17), (14, 15)], 9, 18))
print(free_slots([], 9, 17))
print(free_slots([(8, 12), (11, 19)], 9, 17))
```

Expected output:

```
[(10, 12), (15, 16), (17, 18)]
[(9, 17)]
[]
```

<details><summary>Hint 1</summary>

First merge the busy times (lesson Section 4). Then the free slots are the gaps between merged blocks, plus a gap at the start of the day and one at the end if they exist.
</details>

<details><summary>Hint 2</summary>

Keep a variable `free_from`, the time you are free from. For each merged block, if the block starts after `free_from`, the slot `(free_from, block start)` is free. Then move `free_from` to the block's end. Cut each block to fit inside the day, and add the last slot from `free_from` to `day_end` if it is not empty.
</details>

---

## Level 2: Application

### Exercise 4: When are we both free?

Two people share their free times. Each list holds `(start, end)` pairs, sorted, with no overlaps inside the list. Write `both_free(first, second)` that returns every slot when both people are free, as `(start, end)` pairs in time order. Slots that only touch at one moment do not count.

```python
print(both_free([(0, 2), (5, 10), (13, 23), (24, 25)], [(1, 5), (8, 12), (15, 24), (25, 26)]))
print(both_free([(1, 3), (5, 9)], []))
print(both_free([(9, 17)], [(10, 11), (12, 13), (16, 18)]))
```

Expected output:

```
[(1, 2), (8, 10), (15, 23)]
[]
[(10, 11), (12, 13), (16, 17)]
```

<details><summary>Hint 1</summary>

Use two pointers (Topic 4), one in each list. The shared part of two intervals is `(max of starts, min of ends)`; keep it only if the start is less than the end.
</details>

<details><summary>Hint 2</summary>

After comparing `first[i]` and `second[j]`, move the pointer of the interval that **ends first**: it cannot share time with anything later in the other list. The whole thing is O(len(first) + len(second)).
</details>

---

### Exercise 5: Platforms at a railway station

A station knows every train's arrival and departure time, written as numbers like `940` for 9:40. A train needs a platform from the minute it arrives to the minute it leaves, **both included**, so a train arriving at 1000 cannot use the platform of a train leaving at 1000. Write `platforms(arrive, depart)` that returns the fewest platforms needed. `arrive[i]` and `depart[i]` belong to the same train.

```python
print(platforms([900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]))
print(platforms([900, 1000], [1000, 1100]))
print(platforms([], []))
```

Expected output:

```
3
2
0
```

<details><summary>Hint 1</summary>

This is minimum meeting rooms with a sweep line (lesson Section 7). The only change is what happens when an arrival and a departure share the same minute.
</details>

<details><summary>Hint 2</summary>

In the lesson, ends sort **before** starts at the same time. Here a departing train still holds its platform during that minute, so arrivals must sort **first**. Encode arrivals as `(time, 0)` and departures as `(time, 1)`.
</details>

---

### Exercise 6: Split a playlist into parts

A playlist is written as a string, one letter per song, where the same letter means the same artist. Split it into as many parts as possible so that each letter appears in **one part only**. Write `partition_labels(text)` that returns the sizes of the parts, in order.

```python
print(partition_labels("ababcbacadefegdehijhklij"))
print(partition_labels("eccbbbbdec"))
print(partition_labels("abc"))
```

Expected output:

```
[9, 7, 8]
[10]
[1, 1, 1]
```

<details><summary>Hint 1</summary>

Each letter is really an interval: from its first position to its last position. Build a dictionary of the last position of every letter in one pass.
</details>

<details><summary>Hint 2</summary>

Walk the string, keeping `end`, the farthest last position of any letter in the current part (like the farthest reach in jump game). When the index `i` equals `end`, the part can close here: record its size and start a new part at `i + 1`.
</details>

---

## Level 3: Challenge

### Exercise 7: Fewest fuel stops on a road trip

A car must drive `target` km. It starts with `fuel` litres and uses 1 litre per km. Stations are `(distance from start, litres available)` pairs, sorted by distance. When the car stops at a station, it takes all of that station's fuel. Reaching a station or the target with exactly 0 litres left is fine. Write `min_refuel_stops(target, fuel, stations)` that returns the fewest stops needed, or -1 if the trip is impossible.

```python
print(min_refuel_stops(100, 10, [(10, 60), (20, 30), (30, 30), (60, 40)]))
print(min_refuel_stops(1, 1, []))
print(min_refuel_stops(100, 1, [(10, 100)]))
print(min_refuel_stops(100, 50, [(25, 25), (50, 50)]))
```

Expected output:

```
2
0
-1
1
```

<details><summary>Hint 1</summary>

Drive as far as you can. Only when you run out, decide **afterwards** which station you passed that you should have stopped at. Pick the one with the most fuel. That choice is never worse.
</details>

<details><summary>Hint 2</summary>

Keep a max-heap (store negative numbers in `heapq`) of the fuel at every station you can reach with your current fuel. While the fuel is less than `target`: push all newly reachable stations, then pop the biggest and add it. If the heap is empty, return -1. Time: O(n log n).
</details>

---

### Exercise 8: The busiest meeting room

An office has `room_count` rooms numbered 0 to `room_count - 1`. `meetings` is a list of `(start, end)` pairs in any order. Handle meetings in order of start time. Each meeting takes the **lowest-numbered free room**. If no room is free, the meeting waits for the room that frees up first (lowest number on a tie). It keeps its original length, so it ends later. Write `busiest_room(room_count, meetings)` that returns a tuple: the room that hosted the most meetings (lowest number on a tie), and the list of meeting counts per room.

```python
print(busiest_room(2, [(0, 10), (1, 5), (2, 7), (3, 4)]))
print(busiest_room(3, [(1, 20), (2, 10), (3, 5), (4, 9), (6, 8)]))
print(busiest_room(1, [(5, 6), (1, 3)]))
```

Expected output:

```
(0, [2, 2])
(1, [1, 2, 2])
(0, [2])
```

<details><summary>Hint 1</summary>

Use two heaps: one of free room numbers, and one of `(end time, room number)` for busy rooms. Before each meeting, move every busy room whose end time is at or before the meeting's start back into the free heap.
</details>

<details><summary>Hint 2</summary>

If the free heap is empty, pop the busy room that frees up first. The meeting starts when that room is free, so its new end is `free time + (end - start)`. Push the room back with the new end time. Count each meeting against its room.
</details>

---

## Project: Office Room Booker

Build the core of a meeting-room booking tool for one office day. Create `my-code/room_booker.py`.

**Requirements**

- [ ] `to_minutes("09:30")` returns `570`, and `to_clock(570)` returns `"09:30"`. All the logic works in minutes.
- [ ] `rooms_needed(bookings)` uses a sweep line and returns the fewest rooms for a list of `(name, start, end)` bookings with `"HH:MM"` times. A booking ending at 10:00 frees its room for one starting at 10:00.
- [ ] `assign_rooms(bookings)` handles bookings by start time and gives each the **lowest-numbered free room**, opening room `k + 1` when rooms 1 to `k` are all busy. It returns a dictionary from room number to the bookings in that room, in time order.
- [ ] `common_free(calendars, day_start, day_end, length)` takes a dictionary of people's busy times and returns every slot of at least `length` minutes when **everyone** is free.
- [ ] A report prints the rooms needed, each room's schedule, and the free slots for 45 and 90 minutes in a working day from `"09:00"` to `"17:00"`.
- [ ] A comment gives the time complexity of each function.

Use this data:

```python
bookings = [
    ("Standup", "09:00", "09:15"),
    ("Design review", "09:00", "10:30"),
    ("Hiring sync", "09:15", "10:00"),
    ("1:1 Asha", "10:00", "10:30"),
    ("Sprint planning", "10:15", "11:45"),
    ("Lunch talk", "12:00", "13:00"),
    ("Client call", "12:30", "13:30"),
    ("Retro", "13:00", "14:00"),
]
calendars = {
    "Asha": [("09:00", "10:30"), ("12:00", "13:00")],
    "Ben": [("09:30", "11:00"), ("14:00", "15:00")],
    "Chen": [("11:30", "12:15"), ("16:00", "17:00")],
}
```

Example report:

```
Rooms needed: 3
Room 1: 09:00-09:15 Standup, 09:15-10:00 Hiring sync, 10:00-10:30 1:1 Asha, 12:00-13:00 Lunch talk, 13:00-14:00 Retro
Room 2: 09:00-10:30 Design review, 12:30-13:30 Client call
Room 3: 10:15-11:45 Sprint planning
Everyone free for 45+ min: 13:00-14:00, 15:00-16:00
Everyone free for 90+ min: none
```

<details><summary>Hint 1</summary>

Sort bookings by `(start, end)` in minutes. Keep a heap of free room numbers and a heap of `(end, room)` for busy rooms, like Exercise 8 without the waiting. When no room is free, the new room number is the number of rooms opened so far plus one.
</details>

<details><summary>Hint 2</summary>

For `common_free`, put everybody's busy times into one list, merge it (lesson Section 4), then walk the gaps like Exercise 3, keeping only gaps of at least `length` minutes. The 11:00 to 11:30 gap is free for everyone but too short for 45 minutes.
</details>

**Extensions**

- Add `book(plan, name, start, end)` that adds one new booking to an existing plan in O(rooms) time without re-planning the whole day.
- Rooms have sizes, and each booking has a number of people. Give each booking the smallest free room that fits. Is greedy still correct? Find a small counterexample or explain why.
- Print the day as a text timeline, one line per room, with one character per 15 minutes.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] The greedy choice written in one sentence for every exercise
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Room booker prints the example report above
- [ ] Explained the exchange argument for "earliest end first" aloud without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 15: Tries and Union-Find](../topic-15-tries-union-find/lesson.md)
