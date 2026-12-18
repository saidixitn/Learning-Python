"""DSA Topic 14 diagrams: greedy algorithms and intervals."""
import math

from site_builder.diagrams import D, diagram

T = "topic-14-*"


class Line:
    """A timeline: maps a time to an x position and draws the axis."""

    def __init__(self, d, x0, unit, t0, t1):
        self.d, self.x0, self.unit, self.t0, self.t1 = d, x0, unit, t0, t1

    def x(self, t):
        return self.x0 + (t - self.t0) * self.unit

    def axis(self, y, step=1, size=12):
        self.d.line((self.x(self.t0), y), (self.x(self.t1), y))
        for t in range(self.t0, self.t1 + 1, step):
            self.d.line((self.x(t), y - 4), (self.x(t), y + 4))
            self.d.text(self.x(t), y + 16, f"`{t}`", size=size)

    def bar(self, s, e, y, h=22, label=None, tone="blue", size=12, dashed=False):
        self.d.box(self.x(s), y, (e - s) * self.unit, h, label, r=3, tone=tone, size=size, dashed=dashed)


@diagram(T, "## 1. What Is a Greedy Algorithm?")
def cashier():
    d = D("gr-cashier", 720, 360, "Greedy change-making for 289. Top: the greedy loop. Read the remaining amount, choose the largest denomination that does not exceed it, commit to that coin permanently, and repeat until the remainder is 0. Middle: the denominations 500, 200, 100, 50, 20, 10, 5, 2 and 1 in descending order, with 200, 50, 20, 10, 5 and 2 highlighted as used (2 used twice). Bottom: the remainder after each choice: 289, 89, 39, 19, 9, 4, 2, 0. Seven coins and notes, and no choice is revisited.")
    d.title("Greedy change-making for `289`")
    d.box(40, 58, 170, 50, "remaining\n`amount`", tone="blue", size=14)
    d.box(270, 58, 200, 50, "choose largest\ncoin `<=` remaining", tone="orange", size=14)
    d.box(530, 58, 150, 50, "commit:\nnever undone", tone="yellow", size=14)
    d.arrow((212, 83), (268, 83))
    d.arrow((472, 83), (528, 83))
    d.arrow((605, 110), (605, 128), (125, 128), (125, 110))
    d.text(365, 142, "repeat until the remainder is `0`", size=12)
    till = [500, 200, 100, 50, 20, 10, 5, 2, 1]
    used = {200: 1, 50: 1, 20: 1, 10: 1, 5: 1, 2: 2}
    d.text(46, 172, "Denominations, largest first", anchor="start", size=13)
    for i, c in enumerate(till):
        x = 46 + i * 70
        d.box(x, 186, 62, 34, f"`{c}`", r=3, tone="yellow" if c in used else "gray", size=14)
        if c in used:
            d.text(x + 31, 232, f"`x{used[c]}`", size=12)
    steps = [289, 89, 39, 19, 9, 4, 2, 0]
    taken = [200, 50, 20, 10, 5, 2, 2]
    x0, bw, gap = 34, 50, 36
    d.text(36, 256, "Remainder after each choice", anchor="start", size=13)
    for k, v in enumerate(steps):
        x = x0 + k * (bw + gap)
        d.box(x, 286, bw, 36, f"`{v}`", r=3, tone="green" if v == 0 else "blue", size=14)
        if k < 7:
            d.arrow((x + bw + 3, 304), (x + bw + gap - 3, 304))
            d.text(x + bw + gap / 2, 276, f"`-{taken[k]}`", size=12)
    d.text(360, 344, "`7` pieces, `O(k + c)` time", size=13)
    return d


def _coin_chain(d, x, y, amount, coins, tone):
    """Draw amount -> coin -> amount ... as a row."""
    cur = amount
    d.box(x, y, 46, 36, f"`{cur}`", r=3, tone="blue", size=14)
    x += 46
    for c in coins:
        d.arrow((x + 2, y + 18), (x + 26, y + 18))
        d.circle(x + 46, y + 18, 18, f"`{c}`", tone=tone, size=13)
        d.arrow((x + 66, y + 18), (x + 88, y + 18))
        cur -= c
        d.box(x + 90, y, 46, 36, f"`{cur}`", r=3, tone="green" if cur == 0 else "blue", size=14)
        x += 136
    return x


@diagram(T, "## 2. When Greedy Works and When It Fails")
def coin_fail():
    d = D("gr-coin-fail", 720, 350, "Coins 1, 3 and 4, amount 6, solved two ways. Greedy takes 4, leaving 2, then 1 and 1: three coins, in red. DP compares every first coin and finds 3 then 3: two coins, in green. Below, with only coins 3 and 4, greedy takes 4 and cannot pay the remaining 2, while 3 + 3 is valid.")
    d.title("Coins `1`, `3`, `4`, amount `6`")
    d.text(40, 72, "Greedy: largest coin first", anchor="start", size=14)
    _coin_chain(d, 40, 88, 6, [4, 1, 1], "red")
    d.box(540, 88, 150, 36, "`3` coins", tone="red", size=14)
    d.text(40, 160, "DP: compare every choice", anchor="start", size=14)
    _coin_chain(d, 40, 176, 6, [3, 3], "green")
    d.box(540, 176, 150, 36, "`2` coins", tone="green", size=14)
    d.text(40, 248, "Coins `3`, `4` only:", anchor="start", size=14)
    d.box(40, 264, 46, 36, "`6`", r=3, tone="blue", size=14)
    d.arrow((88, 282), (112, 282))
    d.circle(132, 282, 18, "`4`", tone="red", size=13)
    d.arrow((152, 282), (174, 282))
    d.box(176, 264, 46, 36, "`2`", r=3, tone="red", size=14)
    d.text(240, 282, "stuck: no coin fits", anchor="start", size=13)
    d.box(540, 264, 150, 36, "DP: `3 + 3`", tone="green", size=14)
    d.text(360, 332, "One counterexample proves a greedy idea wrong", size=13)
    return d


@diagram(T, "## 3. Intervals: Start, End and Overlap")
def overlap_cases():
    d = D("gr-overlap", 720, 360, "Four pairs of meetings on a timeline from 8 to 15. (9, 11) and (10, 12) overlap from 10 to 11, shaded yellow. (9, 13) contains (10, 11). (9, 10) and (10, 11) are adjacent at 10, which is not an overlap for half-open intervals. (9, 10) and (14, 15) are disjoint. The rule: a starts before b ends and b starts before a ends.")
    d.title("Do two intervals overlap?")
    tl = Line(d, 170, 54, 8, 15)
    cases = [((9, 11), (10, 12), (10, 11), "overlap", "green"),
             ((9, 13), (10, 11), (10, 11), "inside", "green"),
             ((9, 10), (10, 11), None, "adjacent", "gray"),
             ((9, 10), (14, 15), None, "disjoint", "gray")]
    for r, (a, b, sh, verdict, tone) in enumerate(cases):
        y = 60 + r * 58
        tl.bar(*a, y, 20, None, "blue")
        tl.bar(*b, y + 24, 20, None, "purple")
        if sh:
            tl.bar(*sh, y, 20, None, "yellow")
            tl.bar(*sh, y + 24, 20, None, "yellow")
        d.text(tl.x(8) - 12, y + 10, f"`a = {a}`", anchor="end", size=12)
        d.text(tl.x(8) - 12, y + 34, f"`b = {b}`", anchor="end", size=12)
        d.box(560, y + 4, 130, 34, verdict, tone=tone, size=13)
    tl.axis(298)
    d.text(360, 340, "Overlap (yellow) when `a_start < b_end` and `b_start < a_end`", size=13)
    return d


@diagram(T, "## 4. Merge Overlapping Intervals")
def merge_frames():
    d = D("gr-merge", 720, 404, "Merging busy times on a timeline from 9 to 17. The intervals sorted by start are (9, 10), (9, 12), (13, 15), (14, 16) and (16, 17). Frame by frame: (9, 10) starts a block; (9, 12) stretches it to 9 to 12; (13, 15) starts a new block; (14, 16) stretches it to 16; (16, 17) touches it and stretches it to 17. The result is two blocks, 9 to 12 and 13 to 17.")
    d.title("Sort by start, then stretch or start a block")
    tl = Line(d, 150, 54, 9, 17)
    steps = [(9, 10), (9, 12), (13, 15), (14, 16), (16, 17)]
    after = [[(9, 10)], [(9, 12)], [(9, 12), (13, 15)], [(9, 12), (13, 16)], [(9, 12), (13, 17)]]
    notes = ["new block", "stretch", "new block", "stretch", "touch: stretch"]
    for k, (s, e) in enumerate(steps):
        y = 62 + k * 56
        d.text(tl.x(9) - 14, y + 11, f"`({s}, {e})`", anchor="end", size=13)
        tl.bar(s, e, y, 22, None, "yellow")
        for bs, be in after[k]:
            tl.bar(bs, be, y + 26, 18, None, "green" if k == 4 else "blue")
        d.text(tl.x(17) + 12, y + 22, notes[k], anchor="start", size=12)
    tl.axis(346)
    d.box(170, 378, 22, 16, None, r=2, tone="yellow")
    d.text(200, 386, "next interval", anchor="start", size=12)
    d.box(380, 378, 22, 16, None, r=2, tone="blue")
    d.text(410, 386, "blocks so far", anchor="start", size=12)
    return d


@diagram(T, "## 5. Insert an Interval")
def insert_phases():
    d = D("gr-insert", 720, 330, "Inserting the meeting (4, 8) into the sorted blocks (1, 2), (3, 5), (6, 7), (8, 10) and (12, 16). Phase 1 keeps (1, 2) because it ends before 4. Phase 2 absorbs (3, 5), (6, 7) and (8, 10) because each starts by 8, stretching the new block to (3, 10). Phase 3 copies (12, 16). The result is (1, 2), (3, 10), (12, 16).")
    d.title("Insert `(4, 8)`: keep, absorb, keep")
    tl = Line(d, 130, 32, 0, 17)
    blocks = [(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)]
    d.text(118, 76, "Blocks", anchor="end", size=13)
    for s, e in blocks:
        tl.bar(s, e, 64, 24, None, "blue")
    d.text(118, 112, "New", anchor="end", size=13)
    tl.bar(4, 8, 100, 24, "`(4, 8)`", "yellow")
    d.text(118, 160, "Phases", anchor="end", size=13)
    tones = ["green", "orange", "orange", "orange", "green"]
    for (s, e), tone in zip(blocks, tones):
        tl.bar(s, e, 148, 24, None, tone)
    d.text(tl.x(1.5), 188, "1: keep", size=12)
    d.text(tl.x(6.5), 188, "2: absorb", size=12)
    d.text(tl.x(14), 188, "3: keep", size=12)
    d.text(118, 228, "Result", anchor="end", size=13)
    for s, e in [(1, 2), (3, 10), (12, 16)]:
        tl.bar(s, e, 216, 24, f"`({s}, {e})`" if e - s > 2 else None, "green")
    tl.axis(272, step=2)
    d.text(360, 314, "Already sorted, so one pass: `O(n)`", size=13)
    return d


@diagram(T, "## 6. Activity Selection: Most Meetings in One Room")
def activity():
    d = D("gr-activity", 720, 400, "Eleven meeting requests drawn on a timeline from 0 to 16, sorted by end time. The greedy choice takes the meeting that ends first, (1, 4), then the next that starts after 4, (5, 7), then (8, 11), then (12, 16). Those four are green; the others are gray because they clash with a chosen meeting.")
    d.title("Take the meeting that ends first")
    tl = Line(d, 130, 28, 0, 16)
    reqs = sorted([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)], key=lambda m: m[1])
    chosen = {(1, 4), (5, 7), (8, 11), (12, 16)}
    for k, (s, e) in enumerate(reqs):
        y = 56 + k * 26
        d.text(tl.x(0) - 12, y + 10, f"`({s}, {e})`", anchor="end", size=12)
        tl.bar(s, e, y, 20, None, "green" if (s, e) in chosen else "gray")
    for t in (4, 7, 11):
        d.line((tl.x(t), 56), (tl.x(t), 344), dashed=True)
    tl.axis(350, step=2)
    d.text(tl.x(16) + 14, 100, "room free", anchor="start", size=12)
    d.text(tl.x(16) + 14, 118, "at the", anchor="start", size=12)
    d.text(tl.x(16) + 14, 136, "dashed lines", anchor="start", size=12)
    d.text(360, 386, "`4` meetings: `(1, 4)`, `(5, 7)`, `(8, 11)`, `(12, 16)`", size=13)
    return d


@diagram(T, "### Why sort by end time?")
def sort_rules():
    d = D("gr-sort-rules", 720, 370, "Three greedy sort keys on small examples. Earliest start on (0, 10), (1, 3), (4, 6), (7, 9) takes the long (0, 10) meeting and gets 1, with the three short meetings blocked in red. Shortest first on (1, 5), (4, 7), (6, 10) takes (4, 7) and blocks both others. Earliest end gets 3 and 2 meetings, the best answers.")
    d.title("Three sort keys compared")
    tl = Line(d, 230, 40, 0, 10)
    rows = [("Earliest start", [(0, 10), (1, 3), (4, 6), (7, 9)], {(0, 10)}, "`1`", "red"),
            ("Earliest end", [(0, 10), (1, 3), (4, 6), (7, 9)], {(1, 3), (4, 6), (7, 9)}, "`3`", "green"),
            ("Shortest first", [(1, 5), (4, 7), (6, 10)], {(4, 7)}, "`1`", "red"),
            ("Earliest end", [(1, 5), (4, 7), (6, 10)], {(1, 5), (6, 10)}, "`2`", "green")]
    for r, (name, ms, chosen, count, tone) in enumerate(rows):
        y = 56 + r * 62
        d.text(30, y + 20, name, anchor="start", size=13)
        lanes = [[]]
        for m in ms:
            lane = next((ln for ln in lanes if all(m[0] >= o[1] or m[1] <= o[0] for o in ln)), None)
            if lane is None:
                lane = []
                lanes.append(lane)
            lane.append(m)
        for li, ln in enumerate(lanes):
            for s, e in ln:
                good = (s, e) in chosen
                if tone == "red":
                    t = "yellow" if good else "red"
                else:
                    t = "green" if good else "gray"
                tl.bar(s, e, y + li * 22, 18, None, t)
        d.box(660, y + 4, 40, 30, count, tone=tone, size=14)
    tl.axis(300, step=2)
    d.box(130, 340, 22, 16, None, r=2, tone="yellow")
    d.text(160, 348, "greedy pick", anchor="start", size=12)
    d.box(300, 340, 22, 16, None, r=2, tone="red")
    d.text(330, 348, "blocked by it", anchor="start", size=12)
    d.box(500, 340, 22, 16, None, r=2, tone="green")
    d.text(530, 348, "best answer", anchor="start", size=12)
    return d


@diagram(T, "## 7. Minimum Meeting Rooms")
def rooms_sweep():
    d = D("gr-rooms-sweep", 720, 380, "Six meetings from 9 to 13 drawn as bars, and a sweep line moving left to right. Below, the number of rooms in use in each hour: 2 from 9 to 10, 3 from 10 to 11, 2 from 11 to 12 and 2 from 12 to 13. The peak of 3, between 10 and 11, is the number of rooms needed.")
    d.title("Sweep left to right, count rooms in use")
    tl = Line(d, 170, 110, 9, 13)
    day = [(9, 10), (9, 11), (10, 11), (10, 12), (11, 13), (12, 13)]
    for k, (s, e) in enumerate(day):
        y = 58 + k * 30
        d.text(tl.x(9) - 14, y + 11, f"`({s}, {e})`", anchor="end", size=12)
        busy_peak = s < 11 and e > 10
        tl.bar(s, e, y, 22, None, "yellow" if busy_peak else "blue")
    sweep = tl.x(10.5)
    d.line((sweep, 56), (sweep, 248), dashed=True)
    d.text(sweep, 252 + 4, "sweep", size=12)
    counts = [2, 3, 2, 2]
    d.text(tl.x(9) - 14, 296, "in use", anchor="end", size=13)
    for h, c in enumerate(counts):
        d.box(tl.x(9 + h), 278, tl.unit, 36, f"`{c}`", r=0, tone="yellow" if c == 3 else "green", size=14)
    tl.axis(328)
    d.text(360, 366, "Peak = `3` rooms. Ends sort before starts at the same time", size=13)
    return d


@diagram(T, "### A heap of end times")
def rooms_heap():
    d = D("gr-rooms-heap", 720, 360, "Meetings assigned to rooms, drawn as three lanes. Room 1 holds (9, 10), (10, 11) and (11, 13). Room 2 holds (9, 11) and (12, 13). Room 3 holds (10, 12). On the right, the heap just before (10, 12) arrives holds rooms free at 11, 11: its top frees at 11, later than 10, so every room is busy and room 3 is opened.")
    d.title("Reuse the room that frees up first")
    tl = Line(d, 120, 88, 9, 13)
    lanes = {1: [(9, 10), (10, 11), (11, 13)], 2: [(9, 11), (12, 13)], 3: [(10, 12)]}
    for room, ms in lanes.items():
        y = 64 + (room - 1) * 56
        d.text(tl.x(9) - 14, y + 18, f"Room {room}", anchor="end", size=13)
        d.box(tl.x(9), y - 4, 4 * tl.unit, 44, None, r=0, tone="gray")
        for s, e in ms:
            tl.bar(s, e, y + 2, 32, f"`{s}-{e}`", "yellow" if (s, e) == (10, 12) else "blue", size=12)
    tl.axis(242)
    d.text(600, 64, "Heap before `10-12`", size=13)
    d.box(540, 82, 120, 34, "`(11, room 1)`", tone="orange", size=12)
    d.line((580, 118), (560, 140))
    d.box(510, 140, 120, 34, "`(11, room 2)`", tone="purple", size=12)
    d.text(600, 198, "top `11` > `10`:", size=13)
    d.text(600, 218, "all busy, open room `3`", size=13)
    d.text(360, 300, "Top of the heap = the room that frees up earliest", size=13)
    d.text(360, 326, "One push and at most one pop per meeting: `O(n log n)`", size=13)
    return d


@diagram(T, "## 8. Fewest Removals and Fewest Arrows")
def arrows():
    d = D("gr-arrows", 720, 400, "Top: intervals (1, 2), (2, 3), (3, 4) and (1, 3). Activity selection keeps three of them, so only (1, 3), in red, is removed. Bottom: closed intervals [1, 6], [2, 8], [7, 12] and [10, 16], sorted by end. The first arrow (a point) is placed at 6, the end of the first interval, and covers the first two intervals. The second arrow at 12 covers the other two. Two arrows.")
    d.title("Keep the most; place each arrow at an end")
    t1 = Line(d, 200, 60, 0, 5)
    d.text(40, 66, "Fewest removals", anchor="start", size=14)
    talks = [((1, 2), 0, "green"), ((2, 3), 0, "green"), ((3, 4), 0, "green"), ((1, 3), 1, "red")]
    for (s, e), lane, tone in talks:
        t1.bar(s, e, 80 + lane * 26, 20, f"`({s}, {e})`", tone, size=11)
    t1.axis(140)
    d.text(t1.x(5) + 20, 94, "keep `3`", anchor="start", size=13)
    d.text(t1.x(5) + 20, 118, "remove `4 - 3 = 1`", anchor="start", size=13)
    d.text(40, 186, "Fewest arrows", anchor="start", size=14)
    t2 = Line(d, 80, 36, 0, 17)
    intervals = [((1, 6), 0, "blue"), ((2, 8), 1, "blue"), ((7, 12), 0, "purple"), ((10, 16), 1, "purple")]
    for (s, e), lane, tone in intervals:
        y = 210 + lane * 50
        d.box(t2.x(s), y, (e - s) * t2.unit, 30, f"`[{s}, {e}]`", r=3, tone=tone, size=12)
    for x in (6, 12):
        d.arrow((t2.x(x), 340), (t2.x(x), 196))
        d.text(t2.x(x), 350, f"arrow at `x = {x}`", size=12)
    t2.axis(372, step=2)
    return d


@diagram(T, "## 9. Jump Game")
def jump():
    d = D("gr-jump", 720, 360, "Two input lists with their index above each cell. For nums = [2, 3, 1, 1, 4] the farthest reach after each index is 2, 4, 4, 4, 8, so the last index, 4, is reachable: True, in green. For nums = [3, 2, 1, 0, 4] the farthest reach is 3, 3, 3, 3, and index 4 lies beyond it, so it is red and the result is False.")
    d.title("Track the farthest reachable index")
    x0, cw = 200, 70
    rows = [([2, 3, 1, 1, 4], "`True`"), ([3, 2, 1, 0, 4], "`False`")]
    for r, (stones, ans) in enumerate(rows):
        y = 70 + r * 140
        far = 0
        fars = []
        stuck = None
        for i, j in enumerate(stones):
            if i > far and stuck is None:
                stuck = i
            far = max(far, i + j) if stuck is None else far
            fars.append(far)
        d.text(x0 - 14, y - 10, "index `i`", anchor="end", size=12)
        d.text(x0 - 14, y + 20, "`nums[i]`", anchor="end", size=13)
        d.text(x0 - 14, y + 66, "`farthest`", anchor="end", size=13)
        for i, j in enumerate(stones):
            x = x0 + i * cw
            tone = "red" if stuck is not None and i >= stuck else ("green" if i == len(stones) - 1 else "blue")
            d.box(x, y, cw, 40, f"`{j}`", r=0, tone=tone, size=15)
            d.text(x + cw / 2, y - 10, f"`{i}`", size=11)
            if stuck is None or i < stuck:
                d.box(x + 12, y + 50, cw - 24, 30, f"`{fars[i]}`", r=3, tone="yellow" if i == 0 else "gray", size=13)
        d.box(x0 + 5 * cw + 30, y + 4, 90, 34, ans, tone="green" if ans == "`True`" else "red", size=14)
    d.text(360, 336, "`i > farthest`: index `i` is unreachable", size=13)
    return d


@diagram(T, "### Fewest jumps")
def jump_layers():
    d = D("gr-jump-layers", 720, 300, "Fewest jumps for nums = [2, 3, 1, 1, 4], with indices grouped into breadth-first search layers. Layer 0 is index 0. One jump reaches indices 1 and 2, layer 1. A second jump, from index 1, reaches indices 3 and 4, layer 2. The last index is in layer 2, so the answer is 2 jumps.")
    d.title("Reachable indices in BFS layers")
    x0, cw = 140, 90
    stones = [2, 3, 1, 1, 4]
    layer = [0, 1, 1, 2, 2]
    tones = ["yellow", "blue", "blue", "green", "green"]
    for i, j in enumerate(stones):
        x = x0 + i * cw
        d.box(x, 120, cw, 46, f"`{j}`", r=0, tone=tones[i], size=16)
        d.text(x + cw / 2, 182, f"`{i}`", size=12)
    d.hbracket(x0 + 4, x0 + cw - 4, 196, "layer 0", size=12)
    d.hbracket(x0 + cw + 4, x0 + 3 * cw - 4, 196, "layer 1", size=12)
    d.hbracket(x0 + 3 * cw + 4, x0 + 5 * cw - 4, 196, "layer 2", size=12)
    c = [x0 + i * cw + cw / 2 for i in range(5)]
    d.arrow((c[0], 116), (c[0], 84), (c[1] - 6, 84), (c[1] - 6, 116))
    d.arrow((c[1] + 6, 116), (c[1] + 6, 70), (c[4], 70), (c[4], 116))
    d.text((c[0] + c[1]) / 2, 74, "jump 1", size=12)
    d.text((c[2] + c[4]) / 2, 60, "jump 2", size=12)
    d.text(360, 270, "End reached in layer `2`: `2` jumps, `O(n)`", size=14)
    return d


@diagram(T, "## 10. Gas Station")
def gas():
    d = D("gr-gas", 720, 360, "Five stations on a circular route. Each is labelled with the gas it supplies and the cost of the leg to the next station: station 0 supplies 1 and costs 3, station 1 supplies 2 and costs 4, station 2 supplies 3 and costs 5, station 3 supplies 4 and costs 1, station 4 supplies 5 and costs 2. Starting at station 3, highlighted, the tank after each leg is 3, 6, 4, 2 and 0, never negative.")
    d.title("Circular route: which start completes it?")
    gas_l, cost = [1, 2, 3, 4, 5], [3, 4, 5, 1, 2]
    cx, cy, R = 200, 200, 110
    d.circle(cx, cy, R, None, tone="gray")
    d.circle(cx, cy, R - 34, None)
    pts = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    for i, (x, y) in enumerate(pts):
        d.circle(round(x, 1), round(y, 1), 22, f"`{i}`", tone="yellow" if i == 3 else "blue", size=14)
    labels = [(240, 90, "start"), (336, 166, "start"), (296, 296, "start"), (104, 296, "end"), (64, 166, "end")]
    for i, (x, y, anc) in enumerate(labels):
        d.text(x, y, f"`+{gas_l[i]}` `-{cost[i]}`", anchor=anc, size=12)
    d.text(40, 342, "`+gas` `-cost` to the next station", anchor="start", size=12)
    d.text(540, 70, "Start at station `3`", size=14)
    run = [(3, 3), (4, 6), (0, 4), (1, 2), (2, 0)]
    for k, (st, tank) in enumerate(run):
        y = 92 + k * 42
        d.text(440, y + 15, f"after `{st}`", anchor="start", size=13)
        w = max(tank * 22, 4)
        d.box(560, y + 2, w, 26, None, r=2, tone="green" if tank > 0 else "yellow")
        d.text(560 + w + 10, y + 15, f"`{tank}`", anchor="start", size=13)
    d.text(540, 318, "Tank never negative", size=14)
    return d


@diagram(T, "## 11. Assign Cookies: Matching Two Sorted Lists")
def cookies():
    d = D("gr-cookies", 720, 320, "Jobs needing 2, 5, 9, 9, 10 and 15 GB of memory, sorted in one row, and machines with 1, 3, 6, 8 and 20 GB, sorted in another. Lines match the 2 GB job with the 3 GB machine, the 5 GB job with the 6 GB machine, and a 9 GB job with the 20 GB machine. Machines 1 and 8 are too small for the next job in line and are red. Three jobs are placed.")
    d.title("Smallest machine that is large enough")
    kids = [2, 5, 9, 9, 10, 15]
    cookies_l = [1, 3, 6, 8, 20]
    pairs = {0: 1, 1: 2, 2: 4}
    kx = [150 + i * 90 for i in range(6)]
    cx = [195 + i * 90 for i in range(5)]
    d.text(110, 90, "job `GB`", anchor="end", size=13)
    d.text(110, 220, "machine `GB`", anchor="end", size=13)
    for k, c in pairs.items():
        d.line((kx[k], 108), (cx[c], 202))
    for i, a in enumerate(kids):
        d.circle(kx[i], 90, 20, f"`{a}`", tone="green" if i in pairs else "purple", size=14)
    for i, c in enumerate(cookies_l):
        used = i in pairs.values()
        d.circle(cx[i], 220, 20, f"`{c}`", tone="green" if used else "red", size=14)
    d.arrow((150, 268), (640, 268))
    d.text(395, 290, "two pointers move left to right through both sorted lists", size=12)
    d.text(650, 156, "`3` placed", size=14)
    return d


@diagram(T, "## 12. Task Scheduler with Cooldown")
def tasks():
    d = D("gr-tasks", 720, 330, "Tasks A A A B B B with a cooldown of 2. The schedule is three frames of 3 slots: A B idle, A B idle, A B. That is 8 slots, matching the formula (3 minus 1) times 3 plus 2. A second row for six A tasks and six others shows A B C, A D E, A F G, then A with two idles, twice, then A: 16 slots.")
    d.title("Cooldown `2`: frames of `3` slots")
    rows = [("`AAABBB`", "A B _ A B _ A B".split(), "`(3-1) x 3 + 2 = 8`"),
            ("`AAAAAABCDEFG`", "A B C A D E A F G A _ _ A _ _ A".split(), "`(6-1) x 3 + 1 = 16`")]
    cw = 36
    for r, (name, slots, formula) in enumerate(rows):
        y = 80 + r * 110
        d.text(40, y - 16, name, anchor="start", size=13)
        x0 = 40
        for i, s in enumerate(slots):
            x = x0 + i * cw + (i // 3) * 6
            if s == "_":
                d.box(x, y, cw, 36, None, r=0, dashed=True)
            else:
                d.box(x, y, cw, 36, f"`{s}`", r=0, tone="yellow" if s == "A" else "blue", size=13)
        d.text(40, y + 56, formula, anchor="start", size=13)
    d.box(40, 290, 22, 16, None, r=0, dashed=True)
    d.text(70, 298, "idle slot", anchor="start", size=12)
    d.box(200, 290, 22, 16, None, r=0, tone="yellow")
    d.text(230, 298, "most frequent task sets the frames", anchor="start", size=12)
    return d


@diagram(T, "## 13. Fractional Knapsack vs 0/1 Knapsack")
def fractional():
    d = D("gr-fractional", 720, 380, "Left: fractional knapsack with capacity 6 kg, filled in order of value per kilogram: 1 kg of saffron worth 10, 3 kg of pepper worth 9 and 2 kg of a 4 kg cumin item worth 4, total 23. Right: 0/1 knapsack with capacity 7 kg and whole items. Greedy by ratio takes the tent and the map, for a value of 8, leaving 1 kg unused, in red. DP takes the jacket and the stove, for a value of 9 with no unused capacity.")
    d.title("Divisible items vs whole items")
    d.text(130, 64, "Fractional, `6 kg`", size=14)
    bag = [("saffron `1 kg`", 1, "green"), ("pepper `3 kg`", 3, "green"), ("cumin `2 of 4 kg`", 2, "yellow")]
    y = 300
    for name, kg, tone in bag:
        h = kg * 36
        y -= h
        d.box(50, y, 160, h, name, r=0, tone=tone, size=12)
    d.text(130, 324, "value `10 + 9 + 4 = 23`", size=13)
    d.text(130, 348, "greedy is optimal", size=13)

    def pack(x, title, items, score, tone):
        d.text(x + 70, 64, title, size=14)
        d.box(x, 300 - 7 * 30, 140, 7 * 30, None, r=0)
        yy = 300
        for name, kg, t in items:
            h = kg * 30
            yy -= h
            d.box(x, yy, 140, h, name, r=0, tone=t, size=12, dashed=t == "red")
        d.text(x + 70, 324, f"value `{score}`", size=13)
        d.text(x + 70, 348, "not optimal" if tone == "red" else "optimal", size=13)

    pack(300, "0/1 greedy, `7 kg`", [("tent `5 kg`", 5, "blue"), ("map `1 kg`", 1, "blue"), ("unused", 1, "red")], 8, "red")
    pack(510, "0/1 DP, `7 kg`", [("stove `4 kg`", 4, "green"), ("jacket `3 kg`", 3, "green")], 9, "green")
    return d


@diagram(T, "### The exchange argument")
def exchange():
    d = D("gr-exchange", 720, 340, "The exchange argument for activity selection. Top row: any best schedule with meetings B1, B2 and B3. Middle row: the greedy first meeting G1 ends no later than B1. Bottom row: swapping B1 for G1 gives G1, B2, B3: still no clash and still three meetings, so a best schedule can always start with the greedy choice.")
    d.title("Swap in the greedy choice: nothing gets worse")
    tl = Line(d, 170, 30, 0, 16)
    d.text(150, 80, "Best schedule", anchor="end", size=13)
    for s, e, lab in ((1, 6, "B1"), (7, 10, "B2"), (11, 15, "B3")):
        tl.bar(s, e, 68, 24, f"`{lab}`", "blue", size=12)
    d.text(150, 136, "Greedy first", anchor="end", size=13)
    tl.bar(2, 5, 124, 24, "`G1`", "yellow", size=12)
    d.line((tl.x(5), 120), (tl.x(5), 252), dashed=True)
    d.line((tl.x(6), 64), (tl.x(6), 96), dashed=True)
    d.text(tl.x(5) + 12, 168, "ends no later than `B1`", anchor="start", size=12)
    d.arrow((80, 190), (80, 222))
    d.text(96, 206, "swap `B1` for `G1`", anchor="start", size=12)
    d.text(150, 244, "Still best", anchor="end", size=13)
    for s, e, lab, tone in ((2, 5, "G1", "yellow"), (7, 10, "B2", "green"), (11, 15, "B3", "green")):
        tl.bar(s, e, 232, 24, f"`{lab}`", tone, size=12)
    tl.axis(282, step=2)
    d.text(360, 322, "Repeat for the 2nd, 3rd... meeting: greedy is a best schedule", size=13)
    return d


@diagram(T, "## 14. Greedy or DP?")
def choice_tree():
    d = D("gr-choice-tree", 720, 380, "A tree of choices for paying 6 with coins 1, 3 and 4. From 6 the first coin can leave 5, 3 or 2. Greedy follows only the coin-4 branch: 6, 2, 1, 0, three coins, in red. DP looks at every branch and finds 6, 3, 0 through the coin-3 branch, two coins, in green. The coin-1 branch is gray.")
    d.title("Greedy walks one branch, DP checks them all")
    nodes = {"6": (360, 74), "5": (150, 160), "3": (360, 160), "2": (570, 160),
             "0g": (360, 250), "1": (570, 250), "0r": (570, 334)}
    edges = [("6", "5", "1", "gray"), ("6", "3", "3", "green"), ("6", "2", "4", "red"),
             ("3", "0g", "3", "green"), ("2", "1", "1", "red"), ("1", "0r", "1", "red")]
    for a, b, coin, tone in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        d.line((x1, y1 + 22), (x2, y2 - 22))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        d.circle(mx, my, 14, f"`{coin}`", tone=tone, size=12)
    tones = {"6": "blue", "5": "gray", "3": "green", "2": "red", "0g": "green", "1": "red", "0r": "red"}
    for k, (x, y) in nodes.items():
        d.box(x - 28, y - 20, 56, 40, f"`{k[0]}`", r=4, tone=tones[k], size=14)
    d.text(150, 214, "more choices...", size=12)
    d.box(40, 290, 230, 36, "DP: `3 + 3`, `2` coins", tone="green", size=13)
    d.box(40, 334, 230, 36, "Greedy: `4 + 1 + 1`, `3` coins", tone="red", size=13)
    return d


@diagram(T, "## 16. Greedy in Real Software")
def calendar():
    d = D("gr-calendar", 720, 340, "A calendar app finds a free slot for two people between 9 and 17. Asha is busy 9 to 10, 11 to 12 and 14 to 15. Ben is busy 9:30 to 11, 13 to 14 and 16 to 17, drawn in half hours. Merging both lists gives busy blocks 9 to 12, 13 to 15 and 16 to 17. The gaps, 12 to 13 and 15 to 16, are green: free for both.")
    d.title("Calendar app: a free slot for everyone")
    tl = Line(d, 140, 66, 9, 17)
    asha = [(9, 10), (11, 12), (14, 15)]
    ben = [(9.5, 11), (13, 14), (16, 17)]
    d.text(126, 80, "Asha", anchor="end", size=14)
    for s, e in asha:
        tl.bar(s, e, 68, 26, None, "blue")
    d.text(126, 126, "Ben", anchor="end", size=14)
    for s, e in ben:
        tl.bar(s, e, 114, 26, None, "purple")
    d.text(126, 172, "Merged", anchor="end", size=14)
    for s, e in [(9, 12), (13, 15), (16, 17)]:
        tl.bar(s, e, 160, 26, None, "gray")
    d.text(126, 218, "Free", anchor="end", size=14)
    for s, e in [(12, 13), (15, 16)]:
        tl.bar(s, e, 206, 26, f"`{s}-{e}`", "green", size=12)
    tl.axis(262)
    d.text(360, 318, "Merge intervals (Section 4), then read the gaps", size=14)
    return d
