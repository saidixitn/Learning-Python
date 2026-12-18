# Topic 3: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 3 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Draw the input on paper first: boxes for list items, arrows for the steps.

---

## Level 1: Fundamentals

### Exercise 1: Count words without Counter

Write `word_counts(text)`. It returns a dictionary that maps each word to how many times it appears. Treat upper and lower case as the same word, and store the words in lowercase. Keys must appear in the order each word was first seen. Do not use `Counter`.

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

Lowercase the text first, then `split()` it into words. A plain dictionary already keeps keys in first-added order.
</details>

<details><summary>Hint 2</summary>

`counts[word] += 1` fails the first time a word appears. Use `counts.get(word, 0) + 1`. Each word costs O(1) on average, so the whole function is O(n).
</details>

---

### Exercise 2: Duplicate nearby

A ticket scanner raises an alert when the same ticket number is scanned twice within `k` scans. Write `has_nearby_duplicate(nums, k)`. It returns `True` if two equal values sit at positions `i < j` with `j - i <= k`, and `False` otherwise. It must run in O(n).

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

Keep a dictionary from each value to the **last** index where you saw it. When you see the value again, you only need its most recent position.
</details>

<details><summary>Hint 2</summary>

For each `i, value`: if `value` is in the dictionary and `i - last_seen[value] <= k`, return `True`. Either way, update `last_seen[value] = i` before moving on.
</details>

---

### Exercise 3: Compare two playlists

Write `compare_playlists(first, second)`. It returns a tuple of three sorted lists: the songs in both playlists, the songs only in `first`, and the songs only in `second`. Each song appears at most once in each list, even if a playlist repeats it.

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

Turn both lists into sets first. That also removes the repeated `"Intro"`.
</details>

<details><summary>Hint 2</summary>

Intersection is `&`, difference is `-`. Sort each result with `sorted()`, because a set of strings has no fixed order.
</details>

---

## Level 2: Application

### Exercise 4: Same pattern?

Two words of the same length follow the same pattern if you can replace each letter of the first word to get the second word. The same letter must always become the same letter, and two different letters cannot become the same letter. `"egg"` and `"add"` match: `e` becomes `a` and `g` becomes `d`. Write `is_isomorphic(first, second)`, which returns `True` or `False`, in O(n).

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

Walk both words together with `zip(first, second)`. Keep a dictionary from letters of `first` to letters of `second`. If a letter of `first` was already mapped to a different letter, return `False`.
</details>

<details><summary>Hint 2</summary>

One dictionary is not enough: `"ab"` and `"aa"` would pass, because `a` and `b` both map to `a`. Keep a second dictionary from `second` back to `first` and check it the same way.
</details>

---

### Exercise 5: Top k words

Write `top_k_words(text, k)`. It returns the `k` most common words as a list of `(word, count)` pairs, highest count first. Words with the same count are listed in alphabetical order. Lowercase the text first, then split it on spaces.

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

`Counter` does the counting. `most_common()` breaks ties by first-seen order, not by alphabet, so you need your own sort.
</details>

<details><summary>Hint 2</summary>

Sort the `(word, count)` pairs with a key that puts the biggest count first and then the word: `key=lambda pair: (-pair[1], pair[0])`. Then slice the first `k`. What is the complexity, with `n` words and `u` different words?
</details>

---

### Exercise 6: Ransom note

You want to write a short note by cutting single letters out of a magazine. Write `can_build(note, letters)`. It returns `True` if every letter of `note` (ignoring spaces) can be taken from `letters`, using each letter of `letters` at most once. Otherwise it returns `False`.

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

Count the letters you need and the letters you have. `"hello"` needs two `l`s but `"helo"` has only one.
</details>

<details><summary>Hint 2</summary>

With two `Counter`s, check every letter in the "need" counter against the "have" counter. Remember that a missing letter in a `Counter` counts as 0, so no `KeyError` is possible.
</details>

---

## Level 3: Challenge

### Exercise 7: Longest run with total k

Write `longest_subarray_sum(nums, k)`. It returns the length of the longest subarray (run of neighbouring items) whose total is exactly `k`, or 0 if there is none. Numbers can be negative. It must run in O(n).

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

This is the subarray-sum-equals-k pattern from Section 13, but you want the longest run instead of the number of runs. A run ending at `i` with total `k` starts just after an earlier position whose prefix total was `total - k`.
</details>

<details><summary>Hint 2</summary>

To make the run as long as possible, you want the **earliest** position of each prefix total. Store `first_index[total] = i` only the first time you see that total (`setdefault` does this). Start with `first_index = {0: -1}` for the empty prefix.
</details>

---

### Exercise 8: An LRU cache

A web browser keeps only the most recently used pages in memory. Write a class `LRUCache(capacity)` with three methods:

- `get(key)` returns the value, or `-1` if the key is missing. A found key is marked as just used.
- `put(key, value)` adds or updates a key and marks it as just used. If the cache now holds more than `capacity` keys, it removes the **least recently used** key.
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

A Python dictionary keeps keys in the order they were added. If "just used" always means "moved to the end", then the first key of the dictionary is always the least recently used one, and `next(iter(self.pages))` finds it in O(1) (if your dictionary is called `self.pages`).
</details>

<details><summary>Hint 2</summary>

To move a key to the end, `pop` it and add it again. In `put`, if the key is new and the cache is full, delete the first key before adding. Draw the order of the keys after each line of the test before you code.
</details>

---

## Project: Library Catalogue Hash Map

Build your own hash map with chaining and resizing, then use it as a library catalogue. Create `my-code/catalogue.py`. Do not use a Python `dict` or `set` inside the class.

**Requirements**

- [ ] Copy `toy_hash(key)` from the lesson, and make it return the key itself when the key is an `int`, so bucket positions are the same every run
- [ ] `HashMap(size=8)` keeps a list of buckets; each bucket is a list of `(key, value)` pairs
- [ ] `put(key, value)` adds a new key or updates an existing one; after adding, if the load factor goes over 0.75, the table doubles and every pair is rehashed
- [ ] `get(key, default=None)` returns the value, or `default` if the key is missing
- [ ] `remove(key)` deletes the key and returns `True`, or returns `False` if it was not there
- [ ] `len(catalogue)` and `key in catalogue` work, by writing `__len__` and `__contains__`
- [ ] `load_factor()` and `longest_chain()` report on the table
- [ ] A comment above each method gives its average and worst-case time complexity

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

Write a helper `_bucket(key)` that returns `self.buckets[toy_hash(key) % len(self.buckets)]`. Every other method starts with it. Updating an existing key must not change the count.
</details>

<details><summary>Hint 2</summary>

In `_resize()`, keep a reference to the old buckets, replace `self.buckets` with twice as many empty lists, then walk every old pair and append it to its **new** bucket. Do not call `put()` inside the resize, or the count goes up twice.
</details>

**Extensions**

- Write a second class that uses open addressing with linear probing. Deleting is the hard part: look up "tombstones" and explain in a comment why you cannot simply set the slot back to `None`.
- Time 100,000 `put` calls on your `HashMap` and on a Python `dict`. How many times slower is yours, and why?

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Library Catalogue prints the example output
- [ ] Drew chaining, open addressing and a resize on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 4: Two Pointers and Sliding Window](../topic-04-two-pointers-sliding-window/lesson.md)
