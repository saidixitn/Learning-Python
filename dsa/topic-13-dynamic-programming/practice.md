# Topic 13: Practice

## Instructions

- Type every line yourself rather than copying and pasting.
- Work on each exercise for at least 20 minutes before opening a hint.
- The hints point you in the right direction; full solutions are not provided. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 13 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with the problem restated in your own words, two examples including an edge case, and the brute-force approach.
- For every DP exercise, also write the five steps from lesson Section 5 as a comment: state, choice, recurrence, base cases, order.
- Sketch the table on paper first and fill in the first few cells by hand.
- After coding, state the time and space complexity in a comment.

---

## Level 1: Fundamentals

### Exercise 1: Stairs with three step sizes

Each move climbs 1, 2 or 3 stairs. Write two functions that take an integer `n` (1 or more) and return the number of distinct move sequences that reach stair `n`:

- `climb3(n)`: bottom-up, with a table.
- `climb3_memo(n)`: top-down, with `@lru_cache`.

```python
print([climb3(n) for n in range(1, 8)])
print(climb3(30), climb3_memo(30))
```

Expected output:

```
[1, 2, 4, 7, 13, 24, 44]
53798080 53798080
```

<details><summary>Hint 1</summary>

The last move was 1, 2 or 3 stairs, so the number of ways to reach stair `i` is the sum of the ways to reach `i - 1`, `i - 2` and `i - 3`.
</details>

<details><summary>Hint 2</summary>

`dp[0] = 1` (the empty sequence of moves). For small `i`, a stair below 0 contributes 0 ways: guard with `if i >= 2` and `if i >= 3`. In the memo version, return 0 for negative `n` and 1 for `n == 0`.
</details>

---

### Exercise 2: Best streak of the month

A shop records the daily change in its profit. Write `best_streak(changes)`. It takes a non-empty list of integers (some may be negative) and returns the largest sum of any run of **consecutive** days; a run contains at least one day. This is the maximum subarray problem. Use O(n) time and O(1) extra space.

```python
print(best_streak([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(best_streak([-3, -1, -2]))
print(best_streak([5]))
print(best_streak([3, -1, 3, -10, 4]))
```

Expected output:

```
6
-1
5
5
```

<details><summary>Hint 1</summary>

State: the best sum of a run that **ends on day `i`**. Choice: day `i` either starts a new run or extends the best run that ended on day `i - 1`.
</details>

<details><summary>Hint 2</summary>

Keep two variables: the best run ending at the current day, and the best run seen so far. Initialise both to `changes[0]`, not to 0, or an all-negative list gives the wrong answer. This algorithm is known as Kadane's algorithm.
</details>

---

### Exercise 3: The full change table

A vending machine needs a precomputed lookup table for giving change. Write `fewest_coins_table(coins, max_amount)`. It takes a list of positive coin values and an integer `max_amount` (0 or more). It returns a list of length `max_amount + 1`, where position `total` holds the fewest coins that make `total`, or -1 if `total` cannot be made. Each coin can be used any number of times.

```python
print(fewest_coins_table([2, 5], 11))
print(fewest_coins_table([1, 7, 10], 15))
print(fewest_coins_table([3], 0))
```

Expected output:

```
[0, -1, 1, -1, 2, 1, 3, 2, 4, 3, 2, 4]
[0, 1, 2, 3, 4, 5, 6, 1, 2, 3, 1, 2, 3, 4, 2, 3]
[0]
```

<details><summary>Hint 1</summary>

This is the coin change table from lesson Section 7. Fill it with infinity, set position 0 to 0, and fill amounts from 1 upward.
</details>

<details><summary>Hint 2</summary>

Convert infinity to -1 only at the end, in one pass over the finished table. If you convert it while filling, `-1 + 1 = 0` will be read as a valid answer.
</details>

---

## Level 2: Application

### Exercise 4: Decode a secret message

A message was encoded by replacing each letter with a number: `A` is `1`, `B` is `2`, up to `Z` is `26`. Write `decode_ways(digits)`. It takes a non-empty string of digits and returns the number of ways it can be decoded back into letters. `"12"` decodes to `AB` (1, 2) or `L` (12), so the answer is 2. A `0` cannot be decoded on its own, and `"06"` is not a valid code.

```python
for digits in ["12", "226", "06", "11106", "2101", "1111111111"]:
    print(digits, decode_ways(digits))
```

Expected output:

```
12 2
226 3
06 0
11106 2
2101 1
1111111111 89
```

<details><summary>Hint 1</summary>

State: `dp[i]` is the number of ways to decode the first `i` digits. The last letter used either one digit or two digits, which gives the same recurrence shape as climbing stairs with 1-steps and 2-steps.
</details>

<details><summary>Hint 2</summary>

Add `dp[i - 1]` only when the last digit is not `"0"`. Add `dp[i - 2]` only when the last two digits form a number from 10 to 26. Set `dp[0] = 1`.
</details>

---

### Exercise 5: Cheapest route across town

A delivery route crosses a town modelled as a grid. Each cell holds the toll for entering it, and every move goes one cell right or one cell down. Write `cheapest_route(grid)`. It takes a non-empty list of rows of non-negative integers. It returns a tuple: the smallest total toll from the top-left cell to the bottom-right cell (both tolls included), and the list of `(row, col)` cells on that route. Each sample has only one cheapest route.

```python
city = [[1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]]
print(cheapest_route(city))
print(cheapest_route([[5, 1, 9, 2]]))
print(cheapest_route([[1, 2], [5, 1], [2, 8]]))
```

Expected output:

```
(7, [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)])
(17, [(0, 0), (0, 1), (0, 2), (0, 3)])
(12, [(0, 0), (0, 1), (1, 1), (2, 1)])
```

<details><summary>Hint 1</summary>

This is grid paths (lesson Section 12) with `min` instead of `+`: the cost to reach a cell is its toll plus the cheaper of the cell above and the cell to the left. Cells in the top row and left column have only one possible predecessor.
</details>

<details><summary>Hint 2</summary>

To reconstruct the route, start at the bottom-right cell and step back to whichever neighbour (up or left) has the smaller total, until you reach `(0, 0)`. Reverse the list at the end.
</details>

---

### Exercise 6: Split a hashtag into words

A social app needs to segment a hashtag such as `#applepenapple` into dictionary words. Write two functions. Each takes a string `text` and a list of allowed `words`; a word may be used any number of times.

- `can_split(text, words)` returns `True` if `text` can be cut into pieces that are all in `words`, otherwise `False`.
- `count_splits(text, words)` returns how many different ways `text` can be cut like that.

```python
print(can_split("applepenapple", ["apple", "pen"]))
print(can_split("catsandog", ["cats", "dog", "sand", "and", "cat"]))
print(count_splits("catsanddog", ["cats", "dog", "sand", "and", "cat"]))
print(count_splits("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"]))
```

Expected output:

```
True
False
2
3
```

<details><summary>Hint 1</summary>

State: `dp[i]` is `True` if the first `i` characters can be segmented. Choice: the index where the last word starts. If `dp[j]` is `True` and `text[j:i]` is a word, then `dp[i]` is `True`.
</details>

<details><summary>Hint 2</summary>

Convert `words` to a set first so each lookup is O(1) on average. For `count_splits`, store counts instead of `True`/`False` and add `dp[j]` for every valid `j`. What is the time complexity once you include the cost of slicing?
</details>

---

## Level 3: Challenge

### Exercise 7: Share the shopping fairly

A list of item prices (positive integers) must be divided between two invoices, with each item on exactly one invoice. This is the partition problem. Write two functions that take the list `prices`:

- `can_split_evenly(prices)` returns `True` if the two invoices can have exactly the same total, otherwise `False`.
- `smallest_difference(prices)` returns the smallest possible difference between the two totals.

```python
for prices in ([1, 5, 11, 5], [1, 2, 3, 5], [3, 1, 4, 2, 2], [2, 7, 4, 1, 8, 1], [10]):
    print(can_split_evenly(prices), smallest_difference(prices))
```

Expected output:

```
True 0
False 1
True 0
False 1
False 10
```

<details><summary>Hint 1</summary>

This is a 0/1 knapsack problem: each item is either on the first invoice or not. Ask which totals the first invoice can reach. If half of the overall total is reachable, an even split exists.
</details>

<details><summary>Hint 2</summary>

Keep a 1-D list `reach` of `True`/`False` for totals from 0 to `total // 2`. For each price, loop over the totals from high to low so the same item is not used twice. The smallest difference is `total - 2 * best`, where `best` is the largest reachable total that does not exceed half.
</details>

---

### Exercise 8: Longest palindrome hidden in a word

A palindrome reads the same forwards and backwards, such as `racecar`. Write `longest_palindrome_subseq(text)`. It takes a string (possibly empty) and returns the length of the longest **subsequence** of `text` that is a palindrome. The characters need not be adjacent: in `"character"` the letters `c, a, r, a, c` form `"carac"`, of length 5.

```python
for text in ["bbbab", "cbbd", "character", "racecar", "abc", ""]:
    print(repr(text), longest_palindrome_subseq(text))
```

Expected output:

```
'bbbab' 4
'cbbd' 2
'character' 5
'racecar' 7
'abc' 1
'' 0
```

<details><summary>Hint 1</summary>

State: `dp[i][j]` is the answer for `text[i:j + 1]`, both ends included. If the two end characters match, they extend the best answer for the inner range: `dp[i + 1][j - 1] + 2`. If not, drop one end: the larger of `dp[i + 1][j]` and `dp[i][j - 1]`.
</details>

<details><summary>Hint 2</summary>

`dp[i][j]` reads `dp[i + 1][...]`, a row **below** it, so loop `i` from the last index down to 0, and `j` from `i + 1` up to the end. Every single character is a palindrome: `dp[i][i] = 1`. To check your answers, note that the result equals the LCS of `text` and `text[::-1]`.
</details>

---

## Project: Spell Checker

Build a small spell checker that flags unknown words and suggests corrections ranked by edit distance. Create `my-code/spell_checker.py`.

**Requirements**

- [ ] A dictionary list `WORDS` built from this text with `.split()`: `the quick brown fox jumps over lazy dog python program language learning dynamic table answer problem receive believe because friend their weird tomorrow separate definitely necessary beginning address calendar i my will`
- [ ] `edit_distance(a, b)` filled bottom-up, keeping only **two rows** so it uses O(len(b)) space
- [ ] `suggest(word, words, max_results=3, limit=2)` returns up to `max_results` pairs `(dictionary word, distance)` with distance at most `limit`, sorted by distance and then alphabetically
- [ ] `suggest` skips any dictionary word whose length differs from `word` by more than `limit`, without computing its distance (why is that safe?)
- [ ] `check_sentence(sentence, words)` lowercases each word, strips punctuation with `str.strip(string.punctuation)` and looks it up in a **set**. Known words print nothing. For an unknown word it prints one line: the word, a colon, then its suggestions as `word (distance)` separated by commas, or `no suggestions`
- [ ] A comment states the time complexity of checking one word against the whole dictionary

Example output for three sentences:

```python
check_sentence("Teh quick brwn fox jumsp over the lazzy dog!", WORDS)
check_sentence("I beleive my freind will recieve the adress tomorow.", WORDS)
check_sentence("Seperate the calender, definately.", WORDS)
```

```
teh: the (2)
brwn: brown (1)
jumsp: jumps (2)
lazzy: lazy (1)
beleive: believe (2), receive (2)
freind: friend (2)
recieve: believe (2), receive (2)
adress: address (1)
tomorow: tomorrow (1)
seperate: separate (1)
calender: calendar (1)
definately: definitely (1)
```

<details><summary>Hint 1</summary>

For the two-row version, start with `prev = list(range(len(b) + 1))`, the row for an empty `a`. For each character of `a`, build `curr` starting with `[i]`, fill it from `prev` and from the cell to its left in `curr`, then set `prev = curr`.
</details>

<details><summary>Hint 2</summary>

Every edit changes the length by at most one, so the distance is at least `abs(len(a) - len(b))`. That is why the length filter never discards a valid suggestion. Sorting a list of `(distance, word)` tuples gives "distance first, then alphabetical" order directly.
</details>

**Extensions**

- `beleive` and `recieve` tie because transposing two adjacent letters costs 2. Add a fourth operation, "swap two adjacent characters", so `teh` to `the` costs 1 (this is the Damerau-Levenshtein distance).
- Break ties by word frequency: count the words in a long text file (Day 11) and prefer the more frequent one.
- Stop computing a word's distance early when every value in the current row already exceeds `limit`.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] The five steps written in a comment for every DP exercise
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Spell checker prints the example output above
- [ ] Filled in the knapsack and LCS tables from the lesson on paper without referring to it
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 14: Greedy Algorithms and Intervals](../topic-14-greedy-intervals/lesson.md)
