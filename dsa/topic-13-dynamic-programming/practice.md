# Topic 13: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 13 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the slow brute-force idea.
- For every DP exercise, also write the 5 recipe steps in a comment: state, choice, recurrence, base cases, order.
- Draw the table on paper first and fill in the first few cells by hand.
- After coding, write the time and space complexity in a comment.

---

## Level 1: Fundamentals

### Exercise 1: Stairs with three step sizes

You can climb 1, 2 or 3 stairs at a time. Write two functions that take a whole number `n` (1 or more) and return the number of ways to reach stair `n`:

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

The last move was a 1, a 2 or a 3. So the ways to reach stair `i` are the ways to reach `i - 1`, `i - 2` and `i - 3`, added together.
</details>

<details><summary>Hint 2</summary>

`dp[0] = 1` (one way to stand at the bottom). For small `i`, a stair below 0 contributes 0 ways: guard with `if i >= 2` and `if i >= 3`. In the memo version, return 0 for negative `n` and 1 for `n == 0`.
</details>

---

### Exercise 2: Best streak of the month

A shop records how much its profit went up or down each day. Write `best_streak(changes)`. It takes a non-empty list of integers (some may be negative) and returns the largest total of any run of **consecutive** days. A run has at least one day. Use O(n) time and O(1) extra space.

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

State: the best total of a run that **ends today**. Choice: either today starts a new run, or today joins the run that ended yesterday.
</details>

<details><summary>Hint 2</summary>

Keep two variables: the best run ending today, and the best run seen anywhere so far. Start both at `changes[0]`, not at 0, or an all-negative list gives the wrong answer.
</details>

---

### Exercise 3: The full change table

A vending machine needs a lookup table. Write `fewest_coins_table(coins, max_amount)`. It takes a list of positive coin values and a whole number `max_amount` (0 or more). It returns a list of length `max_amount + 1`, where position `total` holds the fewest coins that make `total`, or -1 if `total` cannot be made. Each coin can be used any number of times.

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

Turn infinity into -1 only at the very end, in one pass over the finished table. If you turn it into -1 while filling, `-1 + 1 = 0` will look like a real answer.
</details>

---

## Level 2: Application

### Exercise 4: Decode a secret message

A message of letters was turned into numbers: `A` is `1`, `B` is `2`, up to `Z` is `26`. Write `decode_ways(digits)`. It takes a non-empty string of digits and returns how many ways it can be turned back into letters. `"12"` can be `AB` (1, 2) or `L` (12), so the answer is 2. A `0` cannot stand alone, and `"06"` is not a valid code.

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

State: `dp[i]` is the number of ways to decode the first `i` digits. The last letter used either one digit or two digits, just like a 1-step or 2-step on stairs.
</details>

<details><summary>Hint 2</summary>

Add `dp[i - 1]` only when the last digit is not `"0"`. Add `dp[i - 2]` only when the last two digits form a number from 10 to 26. Set `dp[0] = 1`.
</details>

---

### Exercise 5: Cheapest route across town

A courier crosses a town drawn as a grid. Each cell holds the toll for entering it. The courier can only move right or down. Write `cheapest_route(grid)`. It takes a non-empty list of rows of non-negative integers. It returns a tuple: the smallest total toll from the top-left cell to the bottom-right cell (both tolls included), and the list of `(row, col)` cells on that route. Each sample has only one cheapest route.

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

This is grid paths (lesson Section 12) with `min` instead of `+`: the cost to reach a cell is its toll plus the cheaper of the cell above and the cell to the left. The top row and left column have only one way in.
</details>

<details><summary>Hint 2</summary>

For the route, start at the bottom-right cell and step back to whichever neighbour (up or left) has the smaller total, until you reach `(0, 0)`. Reverse the list at the end.
</details>

---

### Exercise 6: Split a hashtag into words

A social app wants to turn the hashtag `#applepenapple` into words. Write two functions. Each takes a string `text` and a list of allowed `words`. A word can be used many times.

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

State: `dp[i]` is `True` if the first `i` letters can be split. Choice: where the last word starts. If `dp[j]` is `True` and `text[j:i]` is a word, then `dp[i]` is `True`.
</details>

<details><summary>Hint 2</summary>

Turn `words` into a set first so each lookup is fast. For `count_splits`, use numbers instead of `True`/`False` and add `dp[j]` for every valid `j`. What is the time complexity, counting the cost of slicing?
</details>

---

## Level 3: Challenge

### Exercise 7: Share the shopping fairly

Two flatmates split a bag of groceries. Each item has a price (a positive whole number), and each item goes to exactly one person. Write two functions that take the list `prices`:

- `can_split_evenly(prices)` returns `True` if both people can pay exactly the same total, otherwise `False`.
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

This is 0/1 knapsack in disguise. Each item is taken by the first person or not. Ask: which totals can the first person reach? If half of the full total is reachable, the split is even.
</details>

<details><summary>Hint 2</summary>

Keep a 1-D list `reach` of `True`/`False` for totals from 0 to `total // 2`. For each price, loop the totals from high to low so the same item is not used twice. The smallest difference is `total - 2 * best`, where `best` is the largest reachable total that is not more than half.
</details>

---

### Exercise 8: Longest palindrome hidden in a word

A palindrome reads the same forwards and backwards, like `racecar`. Write `longest_palindrome_subseq(text)`. It takes a string (possibly empty) and returns the length of the longest **subsequence** of `text` that is a palindrome. The letters do not have to be next to each other: in `"character"` the letters `c, a, r, a, c` form `"carac"`, length 5.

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

State: `dp[i][j]` is the answer for `text[i:j + 1]`, both ends included. If the two end letters match, they wrap the best answer for the inside: `dp[i + 1][j - 1] + 2`. If not, drop one end: the larger of `dp[i + 1][j]` and `dp[i][j - 1]`.
</details>

<details><summary>Hint 2</summary>

`dp[i][j]` needs `dp[i + 1][...]`, a row **below** it. So loop `i` from the last index down to 0, and `j` from `i + 1` up to the end. Every single letter is a palindrome: `dp[i][i] = 1`. To check your answers: the result is also the LCS of `text` and `text[::-1]`.
</details>

---

## Project: Spell Checker

Build a small spell checker, like the one in a phone keyboard. Create `my-code/spell_checker.py`.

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

For two rows, start with `prev = list(range(len(b) + 1))`, the row for an empty `a`. For each letter of `a`, build `curr` starting with `[i]`, fill it from `prev` and from the cell to its left in `curr`, then set `prev = curr`.
</details>

<details><summary>Hint 2</summary>

Every edit changes the length by at most one, so the distance is at least `abs(len(a) - len(b))`. That is why the length filter can never throw away a good suggestion. Sort a list of `(distance, word)` tuples to get "distance first, then alphabetical" for free.
</details>

**Extensions**

- `beleive` and `recieve` tie because a swapped pair of letters costs 2. Add a fourth move, "swap two neighbouring letters", so `teh` to `the` costs 1 (this is the Damerau-Levenshtein distance).
- Rank ties by how common a word is: count words in a long text file (Day 11) and prefer the more frequent one.
- Stop filling a row early when every value in it is already bigger than `limit`.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] The 5 recipe steps written in a comment for every DP exercise
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Spell checker prints the example output above
- [ ] Filled the knapsack and LCS tables from the lesson on paper without looking
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 14: Greedy Algorithms and Intervals](../topic-14-greedy-intervals/lesson.md)
