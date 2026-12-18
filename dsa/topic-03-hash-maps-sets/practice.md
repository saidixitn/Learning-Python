# Topic 3: Practice

## Instructions

- Type every line yourself rather than copying and pasting.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 3 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with the problem restated in your own words, two examples (one of them an edge case such as an empty list), and the simplest correct but slow approach. After coding, add a comment with the time and space complexity.
- Sketch the input on paper first: the list or string as cells, the dictionary or set as a table, and how both change at each step.

---

## Level 1: Fundamentals

### Exercise 1: Count words without Counter

Write `word_counts(text)`. It returns a dictionary that maps each word to the number of times it occurs. Words are case-insensitive and are stored in lowercase. Keys must appear in the order in which each word was first seen. Do not use `Counter`.

```python
print(word_counts("the cat and The dog and THE bird"))
print(word_counts(""))
```

Expected output:

```
{'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
{}
```

<details><summary>Hint 1</summary>

Lowercase the text, then `split()` it into words. A plain dictionary already preserves insertion order.
</details>

<details><summary>Hint 2</summary>

`counts[word] += 1` raises `KeyError` the first time a word appears. Use `counts.get(word, 0) + 1`. Each update is O(1) on average, so the function is O(n) for `n` words.
</details>

---

### Exercise 2: Duplicate nearby

A ticket scanner raises an alert when the same ticket number is scanned twice within `k` scans. Write `has_nearby_duplicate(nums, k)`. It returns `True` if two equal values occur at positions `i < j` with `j - i <= k`, and `False` otherwise. It must run in O(n).

```python
print(has_nearby_duplicate([4, 1, 7, 4], 3))
print(has_nearby_duplicate([4, 1, 7, 4], 2))
print(has_nearby_duplicate([5, 9, 5, 2, 9], 2))
print(has_nearby_duplicate([], 1))
```

Expected output:

```
True
False
True
False
```

<details><summary>Hint 1</summary>

Keep a dictionary from each value to the **last** index at which it occurred. When the value occurs again, only its most recent position matters.
</details>

<details><summary>Hint 2</summary>

For each `i, value`: if `value` is in the dictionary and `i - last_seen[value] <= k`, return `True`. In either case, set `last_seen[value] = i` before moving on.
</details>

---

### Exercise 3: Compare two playlists

Write `compare_playlists(first, second)`. It returns a tuple of three sorted lists: the songs in both playlists, the songs only in `first`, and the songs only in `second`. Each song appears at most once in each list, even if a playlist contains it more than once.

```python
mine = ["Monsoon", "Intro", "City Lights", "Sunrise", "Intro"]
yours = ["Sunrise", "Outro", "Monsoon"]
both, only_mine, only_yours = compare_playlists(mine, yours)
print(both)
print(only_mine)
print(only_yours)
```

Expected output:

```
['Monsoon', 'Sunrise']
['City Lights', 'Intro']
['Outro']
```

<details><summary>Hint 1</summary>

Convert both lists to sets first. This also removes the repeated `"Intro"`.
</details>

<details><summary>Hint 2</summary>

Intersection is `&` and difference is `-`. Pass each result to `sorted()`, because the iteration order of a set of strings is not fixed.
</details>

---

## Level 2: Application

### Exercise 4: Same pattern?

Two strings of the same length are isomorphic if the characters of the first can be replaced to produce the second, where each character always maps to the same character and no two different characters map to the same character. `"egg"` and `"add"` are isomorphic: `e` maps to `a` and `g` maps to `d`. Write `is_isomorphic(first, second)`, which returns `True` or `False`, in O(n).

```python
print(is_isomorphic("egg", "add"), is_isomorphic("foo", "bar"))
print(is_isomorphic("paper", "title"), is_isomorphic("ab", "aa"))
```

Expected output:

```
True False
True False
```

<details><summary>Hint 1</summary>

Iterate over both strings together with `zip(first, second)`. Keep a dictionary from characters of `first` to characters of `second`. If a character of `first` is already mapped to a different character, return `False`.
</details>

<details><summary>Hint 2</summary>

One dictionary is not sufficient: `"ab"` and `"aa"` would pass, because `a` and `b` would both map to `a`. Keep a second dictionary from `second` back to `first` and check it in the same way.
</details>

---

### Exercise 5: Top k words

Write `top_k_words(text, k)`. It returns the `k` most frequent words as a list of `(word, count)` pairs, highest count first. Words with equal counts are ordered alphabetically. Lowercase the text first, then split it on spaces.

```python
review = "good food good price bad service good food fast service"
print(top_k_words(review, 3))
print(top_k_words("b a b a c", 2))
```

Expected output:

```
[('good', 3), ('food', 2), ('service', 2)]
[('a', 2), ('b', 2)]
```

<details><summary>Hint 1</summary>

`Counter` handles the counting. `most_common()` breaks ties by first-seen order, not alphabetically, so a custom sort is needed.
</details>

<details><summary>Hint 2</summary>

Sort the `(word, count)` pairs with a key that orders by descending count and then by word: `key=lambda pair: (-pair[1], pair[0])`. Then take the first `k`. What is the complexity for `n` words of which `u` are distinct?
</details>

---

### Exercise 6: Ransom note

Given the text of a note and a pool of available letters, decide whether the note can be assembled from the pool. Write `can_build(note, letters)`. It returns `True` if every character of `note` other than spaces can be taken from `letters`, using each character of `letters` at most once, and `False` otherwise.

```python
print(can_build("hi mom", "mhoimx"))
print(can_build("hello", "helo"))
print(can_build("", "abc"))
```

Expected output:

```
True
False
True
```

<details><summary>Hint 1</summary>

Count the letters required and the letters available. `"hello"` requires two `l`s, but `"helo"` provides only one.
</details>

<details><summary>Hint 2</summary>

With two `Counter`s, compare every count in the "required" counter with the corresponding count in the "available" counter. A missing key in a `Counter` returns 0, so no `KeyError` can occur.
</details>

---

## Level 3: Challenge

### Exercise 7: Longest run with total k

Write `longest_subarray_sum(nums, k)`. It returns the length of the longest subarray (contiguous run of items) whose sum is exactly `k`, or 0 if there is none. Numbers can be negative. It must run in O(n).

```python
print(longest_subarray_sum([1, -1, 5, -2, 3], 3))
print(longest_subarray_sum([-2, -1, 2, 1], 1))
print(longest_subarray_sum([1, 2, 3], 7))
```

Expected output:

```
4
2
0
```

<details><summary>Hint 1</summary>

This is the subarray-sum-equals-k pattern from Section 13, but it asks for the longest subarray rather than the number of subarrays. A subarray ending at index `i` with sum `k` starts immediately after an earlier position whose prefix sum was `total - k`.
</details>

<details><summary>Hint 2</summary>

To maximise the length, record the **earliest** index of each prefix sum. Store `first_index[total] = i` only the first time that sum occurs (`setdefault` does this). Start with `first_index = {0: -1}` for the empty prefix.
</details>

---

### Exercise 8: An LRU cache

A least recently used (LRU) cache holds a fixed number of entries and, when full, evicts the entry that was accessed longest ago. Browsers, databases and web servers use this policy to keep frequently accessed data in memory. Write a class `LRUCache(capacity)` with three methods:

- `get(key)` returns the value, or `-1` if the key is missing. A key that is found becomes the most recently used.
- `put(key, value)` inserts or updates a key and makes it the most recently used. If the cache then holds more than `capacity` keys, it removes the **least recently used** key.
- `keys()` returns a list of the keys, from least to most recently used.

`get` and `put` must be O(1) on average.

```python
cache = LRUCache(2)
cache.put("home", "<html>home</html>")
cache.put("cart", "<html>cart</html>")
print(cache.get("home"))
cache.put("pay", "<html>pay</html>")
print(cache.get("cart"))
print(cache.keys())
cache.put("home", "<html>home v2</html>")
cache.put("help", "<html>help</html>")
print(cache.keys(), cache.get("home"))
```

Expected output:

```
<html>home</html>
-1
['home', 'pay']
['home', 'help'] <html>home v2</html>
```

<details><summary>Hint 1</summary>

A Python dictionary preserves insertion order. If every use of a key moves it to the end, the first key in the dictionary is always the least recently used one, and `next(iter(self.pages))` returns it in O(1) (assuming the dictionary is named `self.pages`).
</details>

<details><summary>Hint 2</summary>

To move a key to the end, `pop` it and insert it again. In `put`, if the key is new and the cache is full, delete the first key before inserting. Write down the key order after each line of the test before you start coding.
</details>

---

## Project: Library Catalogue Hash Map

Implement a hash map with chaining and resizing, then use it as a library catalogue that maps titles to shelves. Create `my-code/catalogue.py`. Do not use a Python `dict` or `set` inside the class.

**Requirements**

- [ ] Copy `toy_hash(key)` from the lesson, and make it return the key itself when the key is an `int`, so that bucket positions are the same on every run
- [ ] `HashMap(size=8)` stores a list of buckets; each bucket is a list of `(key, value)` pairs
- [ ] `put(key, value)` inserts a new key or updates an existing one; after an insert, if the load factor exceeds 0.75, the table doubles in size and every pair is rehashed
- [ ] `get(key, default=None)` returns the value, or `default` if the key is missing
- [ ] `remove(key)` deletes the key and returns `True`, or returns `False` if it was not present
- [ ] `len(catalogue)` and `key in catalogue` work, through `__len__` and `__contains__`
- [ ] `load_factor()` and `longest_chain()` report on the state of the table
- [ ] A comment above each method states its average and worst-case time complexity

Example run:

```python
books = [("Dune", "Shelf 12"), ("Emma", "Shelf 3"), ("Ulysses", "Shelf 27"), ("Hamlet", "Shelf 8"),
         ("Kim", "Shelf 15"), ("Jaws", "Shelf 4"), ("Matilda", "Shelf 9"), ("Heidi", "Shelf 1")]
catalogue = HashMap()
for i, (title, shelf) in enumerate(books, 1):
    catalogue.put(title, shelf)
    print(f"{i} books, {len(catalogue.buckets)} buckets, load {catalogue.load_factor():.2f}")
print(catalogue.get("Ulysses"), catalogue.get("Beloved", "not found"))
catalogue.put("Emma", "Shelf 30")
print(catalogue.get("Emma"), len(catalogue))
print("Kim" in catalogue, catalogue.remove("Kim"), "Kim" in catalogue, len(catalogue))
print("longest chain:", catalogue.longest_chain())
```

Expected output:

```
1 books, 8 buckets, load 0.12
2 books, 8 buckets, load 0.25
3 books, 8 buckets, load 0.38
4 books, 8 buckets, load 0.50
5 books, 8 buckets, load 0.62
6 books, 8 buckets, load 0.75
7 books, 16 buckets, load 0.44
8 books, 16 buckets, load 0.50
Shelf 27 not found
Shelf 30 8
True True False 7
longest chain: 2
```

<details><summary>Hint 1</summary>

Write a helper `_bucket(key)` that returns `self.buckets[toy_hash(key) % len(self.buckets)]`. Every other method starts by calling it. Updating an existing key must not change the entry count.
</details>

<details><summary>Hint 2</summary>

In `_resize()`, keep a reference to the old buckets, replace `self.buckets` with twice as many empty lists, then iterate over every old pair and append it to its **new** bucket. Do not call `put()` inside the resize, or the entry count is incremented a second time.
</details>

**Extensions**

- Write a second class that uses open addressing with linear probing. Deletion is the difficult part: read about tombstones and explain in a comment why a deleted slot cannot be set back to `None`.
- Time 100,000 `put` calls on your `HashMap` and on a Python `dict`. How many times slower is your implementation, and why?

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Library Catalogue prints the example output
- [ ] Drew chaining, open addressing and a resize on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 4: Two Pointers and Sliding Window](../topic-04-two-pointers-sliding-window/lesson.md)
