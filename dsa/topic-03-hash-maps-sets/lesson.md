# Topic 3: Hash Maps and Sets

A hash map stores key-value pairs and finds, inserts or deletes a key in O(1) time on average. Python's `dict` is a hash map, and `set` is a hash map that stores keys only. Replacing a repeated list search with a hash lookup is the most common way to turn an O(n^2) solution into an O(n) one. This topic first explains how a hash map works internally: hash functions, buckets, collisions and resizing. It then covers six problem patterns built on dictionaries and sets: two sum, frequency counting, grouping by a key, longest consecutive sequence, prefix sums with a map, and memoisation.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a hash function and the `%` operator turn a key into a bucket index
- Draw how collisions are resolved by chaining and by open addressing
- Explain load factor and resizing, and why dictionary operations are O(1) on average and O(n) in the worst case
- Explain why dictionary keys and set items must be hashable, and fix an unhashable key
- State the cost of common dictionary and set operations
- Use union, intersection, difference and symmetric difference on sets
- Count with `Counter` and group with `defaultdict`
- Solve two sum, first unique character, group anagrams, longest consecutive sequence and subarray sum equals k in O(n)
- Speed up a recursive function with a memo dictionary

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Hash map** | A data structure that stores key-value pairs in an array of buckets and computes each key's position from the key; lookup is O(1) on average | a Python `dict` |
| **Set** | An unordered collection of unique, hashable items, stored as a hash map without values | `{"tea", "coffee"}` |
| **Key** | The value used to look up an entry; each key appears at most once in a map | `"Dune"` |
| **Hash function** | A function that maps a key to an integer, always the same integer for equal keys | `hash(42)` is `42` |
| **Hash value** | The integer a hash function returns for a key | `2141736` |
| **Bucket** | One slot of the underlying array where entries can be stored | bucket 4 of 8 |
| **Bucket index** | The hash value reduced to a valid slot number | `hash_value % 8` |
| **Collision** | Two different keys mapping to the same bucket index | `"Dune"` and `"Ulysses"` both in bucket 0 |
| **Chaining** | Resolving collisions by storing a list of entries in each bucket | bucket 0 holds two pairs |
| **Open addressing** | Resolving collisions by storing each entry in its own slot and searching other slots when the computed one is taken | try slot 1, then slot 2 |
| **Probe** | One inspection of a slot while searching for a free slot or for a key | slot 7 is taken, so probe slot 0 |
| **Load factor** | The number of stored entries divided by the number of buckets | 6 entries / 8 buckets = 0.75 |
| **Resize (rehash)** | Allocating a larger array and reinserting every key at its new bucket index | 8 buckets become 16 |
| **Hashable** | Having a hash value that never changes during the object's lifetime, with equal objects having equal hashes | `str`, `int`, `tuple` of hashables |
| **`Counter`** | A `dict` subclass from `collections` that maps each item to its count | `Counter("aab")` |
| **`defaultdict`** | A `dict` subclass that creates a default value the first time a missing key is accessed | `defaultdict(list)` |
| **Union, intersection, difference** | Items in either set, in both sets, in the first set only | `a \| b`, `a & b`, `a - b` |
| **Symmetric difference** | Items in exactly one of the two sets | `a ^ b` |
| **Space-for-time trade-off** | Using extra memory to reduce running time | a `seen` dict turns O(n^2) into O(n) |
| **Complement** | The value that, combined with the current one, reaches the target | `target - x` |
| **Memoisation** | Storing the results of function calls, keyed by their arguments, so repeated calls return the stored result | a cache of `fib(n)` |

Terms used from earlier: dictionary, set, `get()` and the counting pattern (Day 6); tuple (Day 5); `Counter` (Day 12); recursion and memoization with `@functools.cache` (Day 17); brute-force solution (Day 28); Big O, amortized time and average case (Topic 1); prefix sums (Topic 2).

## Recall

1. What is the time complexity of `x in my_list`, and of `x in my_set`?
2. What does `stock.get("kiwi", 0)` return when `"kiwi"` is not a key of `stock`?
3. With a prefix sum array `prefix`, how do you get the total of `nums[left]` to `nums[right]`, both included?

<details>
<summary>Answers</summary>

1. O(n) for a list, which compares items one at a time, and O(1) on average for a set (Topic 1).
2. `0`, the default. The dictionary is not changed (Day 6).
3. `prefix[right + 1] - prefix[left]` (Topic 2).

</details>

---

## 1. What a Hash Map Is

A **hash map** is a data structure that stores key-value pairs in an array of **buckets** and computes the bucket for each key from the key itself. Because the position is computed rather than searched for, finding, inserting or deleting a key takes the same small number of steps whether the map holds ten keys or ten million: O(1) on average. A coat check relies on the same principle: the ticket number identifies the hook, so nobody searches the rack.

![Two ways to find Hamlet. Top: in a list of (title, shelf) pairs, Python compares Hamlet with Dune, Emma and Ulysses before it matches on the fourth comparison, which is O(n). Bottom: in a hash map, Hamlet goes through hash and remainder by 8 to bucket 7 of 8, where one key comparison finds Shelf 8, which is O(1) on average.](images/coat-check.svg)

In Python, `dict` is a hash map and `set` is a hash map that stores keys without values. A library catalogue that maps each title to its shelf is a typical use:

```python
catalogue = {"Dune": "Shelf 12", "Emma": "Shelf 3", "Ulysses": "Shelf 27"}
print(catalogue["Emma"])
print("Dune" in catalogue, "Hamlet" in catalogue)
catalogue["Hamlet"] = "Shelf 8"
print(len(catalogue))

on_loan = {"Dune", "Emma"}             # a set: keys only
print("Emma" in on_loan)
```

Output:

```
Shelf 3
True False
4
True
```

Storing the same data as a list of `(title, shelf)` pairs would make every lookup a linear scan: Python compares the target with each title in turn, which is O(n). A hash map avoids the scan because the key determines where the entry is stored.

---

## 2. What Hashing Is

A **hash function** maps a key to an integer called its **hash value**. The hash map uses that integer to decide where the key is stored, so the same key must always produce the same integer.

![Three keys, Dune, Emma and Ulysses, go into the toy_hash function, which combines every character. It returns three integers: 2141736, 2163804 and 78645046960. The same key always gives the same integer.](images/hash-function.svg)

A hash function used by a hash map has two requirements:

- **Deterministic.** Equal keys must produce equal hash values. Otherwise a stored key could not be found again.
- **Well distributed.** Different keys should usually produce different values, so that keys spread evenly over the buckets.

The function below is a simple string hash. It folds each character's code point into a running total, multiplying by 31 at each step so that the order of characters affects the result. Python's built-in `hash()` uses a stronger algorithm, but the principle is the same.

```python
def toy_hash(key):
    total = 0
    for char in key:
        total = total * 31 + ord(char)   # combine each character into the total
    return total

for title in ["Dune", "Emma", "Ulysses"]:
    print(title, toy_hash(title))
print(toy_hash("Dune") == toy_hash("Dune"))
```

Output:

```
Dune 2141736
Emma 2163804
Ulysses 78645046960
True
```

Hashing a key of length `k` costs O(k), because every character is read. For the short keys used in practice, such as names, IDs and small tuples, this cost is treated as constant, which is why dictionary operations are quoted as O(1). CPython also caches the hash of each string object after the first computation.

Python's built-in `hash()` returns small integers unchanged, and equal tuples always have equal hashes:

```python
print(hash(42), hash(True), hash((1, 2)) == hash((1, 2)))
```

Output:

```
42 1 True
```

`hash("Dune")` returns a different value each time the interpreter starts. This is hash randomisation, a defence against attackers who send many keys chosen to collide. Within one run the value never changes, which is all a dictionary requires.

### From Hash to Bucket Index

Hash values can be very large, but the bucket array is small. The remainder operator maps any integer into the range `0` to `size - 1`: `hash_value % 8` is always between 0 and 7. That remainder is the **bucket index**.

![Each hash value is reduced with remainder by 8 to a bucket index from 0 to 7. Dune and Ulysses both give 0, Emma gives 4 and Hamlet gives 7. Two keys in bucket 0 is a collision.](images/bucket-index.svg)

```python
def bucket_index(key, size):
    return toy_hash(key) % size

for title in ["Dune", "Emma", "Ulysses", "Hamlet"]:
    print(f"{title:<8} bucket {bucket_index(title, 8)}")
```

Output:

```
Dune     bucket 0
Emma     bucket 4
Ulysses  bucket 0
Hamlet   bucket 7
```

Computing the index costs one hash and one `%`, which is O(1). Reading the bucket is also O(1), because the buckets are stored in an array and accessed by index, like `my_list[i]`. Note that `"Dune"` and `"Ulysses"` both map to bucket 0.

---

## 3. Collisions and Chaining

A **collision** occurs when two different keys produce the same bucket index. Since there are far more possible keys than buckets, collisions are unavoidable, and every hash map needs a strategy to resolve them.

![A table of 8 buckets using chaining. Bucket 0 holds a chain of two pairs, Dune 12 then Ulysses 27. Bucket 3 holds Jaws, bucket 4 holds Emma, and bucket 7 holds Hamlet then Kim. To get Ulysses, hash to bucket 0, compare with Dune, which does not match, then with Ulysses, which does, and return 27.](images/chaining.svg)

**Chaining** stores a list of `(key, value)` pairs in each bucket. A lookup computes the bucket index, then compares the target with each key in that bucket's list. When keys are well distributed, each list holds one or two pairs, so the comparison step is still O(1) on average.

```python
class ChainedMap:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]   # one list per bucket

    def _bucket(self, key):
        return self.buckets[toy_hash(key) % len(self.buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (stored_key, _) in enumerate(bucket):
            if stored_key == key:
                bucket[i] = (key, value)           # existing key: replace the value
                return
        bucket.append((key, value))

    def get(self, key):
        for stored_key, stored_value in self._bucket(key):
            if stored_key == key:
                return stored_value
        raise KeyError(key)

shelves = ChainedMap(8)
for title, shelf in [("Dune", 12), ("Emma", 3), ("Ulysses", 27), ("Hamlet", 8), ("Kim", 15), ("Jaws", 4)]:
    shelves.put(title, shelf)
for i, bucket in enumerate(shelves.buckets):
    if bucket:
        print(i, bucket)
print(shelves.get("Ulysses"))
```

Output:

```
0 [('Dune', 12), ('Ulysses', 27)]
3 [('Jaws', 4)]
4 [('Emma', 3)]
7 [('Hamlet', 8), ('Kim', 15)]
27
```

The hash only identifies the bucket to search. `get()` then confirms the match with `==`, because two different keys can share a bucket. This is why a hashable type must define equality consistently with its hash.

**Worst case.** If every key maps to the same bucket, one chain holds all `n` pairs and each lookup is a linear scan, O(n). A good hash function makes this extremely unlikely for ordinary data, so dictionary operations are described as O(1) on average and O(n) in the worst case.

### Open Addressing

![Linear probing in a table of 8 slots. Kim hashes to slot 7, which Hamlet holds, so it tries slot 0, Dune, and slot 1, Ulysses, wrapping round the end, and lands in free slot 2 on the fourth try. A table below lists each key's wanted slot and the slot it got: only Ulysses and Kim moved.](images/probing.svg)

**Open addressing** stores every entry directly in the array, one per slot. If the computed slot is occupied, the map **probes** further slots in a fixed order until it finds a free one; with linear probing that order is the next slot, then the one after, wrapping from the last slot back to slot 0. A lookup follows the same probe sequence until it finds the key or reaches an empty slot.

```python
def probe_insert(table, key):
    i = toy_hash(key) % len(table)
    steps = 0
    while table[i] is not None:          # slot taken: probe the next one
        i = (i + 1) % len(table)         # wrap around at the end
        steps += 1
    table[i] = key
    return i, steps

table = [None] * 8
for title in ["Dune", "Emma", "Ulysses", "Hamlet", "Kim", "Jaws"]:
    print(title, probe_insert(table, title))
print(table)
```

Output:

```
Dune (0, 0)
Emma (4, 0)
Ulysses (1, 1)
Hamlet (7, 0)
Kim (2, 3)
Jaws (3, 0)
['Dune', 'Ulysses', 'Kim', 'Jaws', 'Emma', None, None, 'Hamlet']
```

`"Kim"` hashed to slot 7, which `"Hamlet"` already held. Slots 0 and 1 were also occupied, so it was placed in slot 2 after 3 extra probes. Probe sequences grow longer as the table fills, which is why open-addressing tables are kept well below full. CPython's `dict` uses open addressing with a pseudo-random probe sequence rather than linear probing.

---

## 4. Load Factor and Resizing

The **load factor** is the number of stored entries divided by the number of buckets. At a load factor of 0.25 most buckets are empty and collisions are rare; close to 1.0, almost every insert or lookup collides. A hash map therefore **resizes** when the load factor passes a threshold: it allocates an array about twice as large and **rehashes** every key into it. Every key must be reinserted because its index depends on the array size: `hash % 16` generally differs from `hash % 8`.

![Resizing a table of 8 buckets holding 6 keys, a load factor of 0.75, into 16 buckets. Every key is rehashed: Dune moves from 0 to 8, Ulysses stays in 0, Jaws stays in 3, Emma moves from 4 to 12, Hamlet stays in 7 and Kim moves from 7 to 15. The two collisions split apart and the load drops to 0.375.](images/resize.svg)

CPython's `dict` resizes when it is about two-thirds full. The simulation below uses a threshold of 0.75 and counts how many keys are moved during 100 inserts:

```python
buckets, items, moved = 8, 0, 0
for _ in range(100):
    items += 1
    if items / buckets > 0.75:          # over the threshold: double and rehash
        buckets *= 2
        moved += items
        print(f"after item {items:>3}: grow to {buckets:>3} buckets, rehash {items} keys")
print(moved, "keys moved for 100 inserts")
```

Output:

```
after item   7: grow to  16 buckets, rehash 7 keys
after item  13: grow to  32 buckets, rehash 13 keys
after item  25: grow to  64 buckets, rehash 25 keys
after item  49: grow to 128 buckets, rehash 49 keys
after item  97: grow to 256 buckets, rehash 97 keys
191 keys moved for 100 inserts
```

A single resize costs O(n), but because the capacity doubles each time, resizes become rarer as the map grows. Over `n` inserts fewer than `2n` keys are moved in total, so each insert costs **O(1) amortized**, the same argument as for `list.append()` in Topic 1.

Resizing also separates keys that collided. Keys that shared a bucket in a table of 8 often map to different buckets in a table of 16:

```python
for title in ["Dune", "Ulysses", "Hamlet", "Kim"]:
    print(f"{title:<8} {bucket_index(title, 8)} -> {bucket_index(title, 16)}")
```

Output:

```
Dune     0 -> 8
Ulysses  0 -> 0
Hamlet   7 -> 7
Kim      7 -> 15
```

---

## 5. Why Keys Must Be Hashable

An object is **hashable** if its hash value never changes during its lifetime and equal objects have equal hashes. Dictionaries and sets require this because a key's position is fixed when it is inserted. If a key could change after insertion, its hash would change, later lookups would search a different bucket, and the stored entry could no longer be found.

![The key Dune is stored in bucket 0. If the key could change to Duna, its hash would point to bucket 4, which is empty, so the entry could not be found. Python prevents this by rejecting mutable keys such as lists with TypeError: unhashable type list, and accepting immutable keys such as str, int and tuple.](images/lost-key.svg)

For the built-in types, hashable means immutable: `int`, `float`, `str`, `bytes`, `frozenset`, and tuples whose items are all hashable. Mutable containers, `list`, `dict` and `set`, are unhashable and cannot be dictionary keys or set items.

```python
seats = {}
seats[(2, 5)] = "Asha"                # a tuple key: row 2, seat 5
print(seats[(2, 5)])
try:
    seats[[2, 5]] = "Arjun"           # a list key
except TypeError:
    print("TypeError: a list cannot be a key")
print(tuple(sorted("listen")))        # a list converted to a hashable key
```

Output:

```
Asha
TypeError: a list cannot be a key
('e', 'i', 'l', 'n', 's', 't')
```

Python's own error message reads `TypeError: unhashable type: 'list'`. When a key needs to hold several values, convert it to a tuple. Grid coordinates `(row, col)` and sorted letters are the most common tuple keys.

The toy hash shows what would go wrong. If the key `"Dune"` could be changed to `"Duna"` after insertion, its bucket would change from 0 to 4, and a lookup would search the wrong bucket:

```python
print(bucket_index("Dune", 8), bucket_index("Duna", 8))
```

Output:

```
0 4
```

---

## 6. Dictionary Operations and Their Cost

Every dictionary operation on a single key performs the same three steps: hash the key, locate its bucket, and compare keys there. Each step is O(1) on average, so lookup, insertion and deletion are all O(1) on average.

![Two lookups in stock. For mango: hash, go to bucket 2, which holds apple and mango, compare keys, find mango and return 12. For kiwi: hash, go to bucket 0, which is empty, so d[kiwi] raises KeyError while get returns the default 0. Every step is O(1) on average.](images/lookup-steps.svg)

```python
stock = {"apple": 40, "mango": 12}
print(stock.get("kiwi", 0))           # missing key: return the default
stock.setdefault("kiwi", 0)           # insert the key only if it is missing
stock["kiwi"] += 5
print(stock.pop("apple"), stock)
for fruit, quantity in stock.items(): # O(n): visits every pair
    print(fruit, quantity)
```

Output:

```
0
40 {'mango': 12, 'kiwi': 5}
mango 12
kiwi 5
```

| Operation | Average | Worst case |
|---|---|---|
| `d[k]`, `d.get(k)`, `k in d` | O(1) | O(n) |
| `d[k] = v`, `d.setdefault(k, v)` | O(1) amortized | O(n) |
| `del d[k]`, `d.pop(k)` | O(1) | O(n) |
| `len(d)` | O(1) | O(1) |
| Loop over `d`, `d.keys()`, `d.values()`, `d.items()` | O(n) | O(n) |
| `d.copy()`, `dict(d)` | O(n) | O(n) |
| `v in d.values()` | **O(n)**: values are not hashed | O(n) |

Two properties are worth remembering. Since Python 3.7, a dictionary preserves insertion order: iteration returns keys in the order they were first added. And only keys are hashed, so searching by value is a linear scan.

---

## 7. Sets and Set Algebra

A **set** is an unordered collection of unique, hashable items, implemented as a hash map without values. `add()`, `discard()` and `in` are O(1) on average. Sets serve two main purposes in practice: removing duplicates and comparing collections, for example finding customers present in two data sources or IDs that appear in one export but not another.

![Left: two club membership sets drawn as overlapping circles. Chess only has Asha and Ben, both clubs have Chen and Dev, drama only has Eva. Right: four small diagrams with the result shaded. Union a or b is everyone. Intersection a and b is Chen and Dev. Difference a minus b is Asha and Ben. Symmetric difference is Asha, Ben and Eva.](images/venn.svg)

The four set operations below compare the membership lists of two clubs. The **symmetric difference** is the set of members who belong to exactly one club.

```python
chess = {"Asha", "Ben", "Chen", "Dev"}
drama = {"Chen", "Dev", "Eva"}
print(sorted(chess | drama))         # union: in either club
print(sorted(chess & drama))         # intersection: in both clubs
print(sorted(chess - drama))         # difference: chess only
print(sorted(chess ^ drama))         # symmetric difference: exactly one club
```

Output:

```
['Asha', 'Ben', 'Chen', 'Dev', 'Eva']
['Chen', 'Dev']
['Asha', 'Ben']
['Asha', 'Ben', 'Eva']
```

Each result is passed to `sorted()` because the iteration order of a set of strings depends on the string hashes, which change between runs.

| Operation | Meaning | Average cost |
|---|---|---|
| `a \| b` | union | O(len(a) + len(b)) |
| `a & b` | intersection | O(min(len(a), len(b))) |
| `a - b` | difference | O(len(a)) |
| `a <= b` | is `a` a subset of `b`? | O(len(a)) |

To remove duplicates while keeping first-seen order, use `dict.fromkeys()`, since dictionaries preserve insertion order and sets do not:

```python
visits = ["home", "cart", "home", "pay", "cart"]
print(list(dict.fromkeys(visits)))   # unique pages, in first-seen order
print(len(set(visits)))
```

Output:

```
['home', 'cart', 'pay']
3
```

---

## 8. Counter and defaultdict

The `collections` module provides two `dict` subclasses for the most frequent dictionary patterns: counting occurrences and grouping values under a key.

![Six survey answers, tea, coffee, tea, juice, tea, coffee, go into Counter, which builds a count for each drink: tea 3, coffee 2, juice 1, drawn as bars. most_common(2) returns tea 3 and coffee 2, and a missing key such as water counts as 0.](images/counter-tally.svg)

A **`Counter`** maps each item of an iterable to the number of times it occurs. Accessing a missing item returns 0 instead of raising `KeyError`, and two counters compare equal when they hold the same counts.

```python
from collections import Counter, defaultdict

votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"]
counts = Counter(votes)
print(counts.most_common(2))
print(counts["water"])                # missing: 0, no KeyError
print(Counter("listen") == Counter("silent"))
```

Output:

```
[('tea', 3), ('coffee', 2)]
0
True
```

A **`defaultdict`** calls a factory function to create a value the first time a missing key is accessed. `defaultdict(list)` creates an empty list for each new key, so items can be appended without first checking whether the key exists:

```python
by_letter = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    by_letter[word[0]].append(word)
print(dict(by_letter))
```

Output:

```
{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

Building a `Counter` from `n` items takes O(n) time and O(u) space, where `u` is the number of distinct items. `most_common()` with no argument sorts all counts, O(u log u); `most_common(k)` uses a heap and costs O(u log k).

---

## 9. Pattern: Two Sum

![Two sum on prices 8, 3, 11, 5, 7 with target 12, one row per step. Each step computes need equals 12 minus x and checks the seen dictionary. Steps 0 to 3 find nothing and add x with its index to seen. At step 4, x is 7, need is 5, and 5 is in seen at index 3, so the answer is [3, 4].](images/two-sum.svg)

**Problem.** Given a list of numbers and a target, return the indexes of two different items whose sum equals the target, or `[]` if no such pair exists. A practical form: given a list of item prices and a voucher of exactly 12, find two items that use the full amount.

**Brute force.** Check every pair of indexes: O(n^2) time, O(1) space.

**Hash map approach.** For each number `x`, the partner it needs is its **complement**, `target - x`. Scan the list once and keep a dictionary that maps each value already seen to its index. If the complement is in the dictionary, the pair is found; otherwise record `x` and continue.

```python
def two_sum(nums, target):
    seen = {}                        # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:             # O(1) lookup replaces the inner loop
            return [seen[need], i]
        seen[x] = i
    return []

prices = [8, 3, 11, 5, 7]
print(two_sum(prices, 12))
print(two_sum(prices, 100))
print(two_sum([6, 2], 12))
```

Output:

```
[3, 4]
[]
[]
```

**Complexity.** O(n) time and O(n) extra space for the dictionary. This is a standard **space-for-time trade-off**: O(n) additional memory removes the O(n) inner loop.

The lookup happens before `x` is recorded. In the last call, `6` needs another `6`; because the current `6` is not yet in `seen` when it is checked, an item can never be paired with itself.

---

## 10. Pattern: Frequency Counting

Many problems reduce to counting occurrences and then answering a question about the counts. **First unique character:** return the index of the first character that occurs exactly once in a string, or -1 if there is none.

![First unique character in swiss. Pass 1 counts the letters: s 3, w 1, i 1. Pass 2 walks the string again from the left: s has count 3, so skip it; w has count 1, so return its index, 1.](images/first-unique.svg)

The solution makes two passes. The first pass counts every character. The second walks the string in its original order and returns the first index whose character has a count of 1.

```python
def first_unique(text):
    counts = Counter(text)           # pass 1: O(n)
    for i, char in enumerate(text):  # pass 2: O(n)
        if counts[char] == 1:
            return i
    return -1

print(first_unique("swiss"), first_unique("level"), first_unique("aabb"))
```

Output:

```
1 2 -1
```

**Complexity.** O(n) time. The counter holds one entry per distinct character, so its space is O(min(n, a)) for an alphabet of size `a`. For lowercase English letters `a` is 26, which makes the space O(1).

The same count-then-query structure solves several common problems: checking whether two strings are anagrams, finding the majority element, checking whether one string's letters can be supplied by another, and finding the k most frequent words (Topic 11 uses a heap for the final step).

---

## 11. Pattern: Grouping by a Key

![Grouping anagrams. Each word, eat, tea, tan, ate, nat and bat, is turned into a key by sorting its letters: aet, aet, ant, aet, ant and abt. Words with the same key go into the same list: aet holds eat, tea and ate; ant holds tan and nat; abt holds bat.](images/group-anagrams.svg)

**Group anagrams:** given a list of words, put words made of the same letters into the same group. The general technique, grouping records by a computed key, is used for grouping orders by customer, log lines by error code, or transactions by date.

The approach is to define a **key function** that returns the same value for every member of a group and different values for different groups. For anagrams, the sorted letters form such a key: `"eat"`, `"tea"` and `"ate"` all become `"aet"`. A `defaultdict(list)` then collects the words under their keys.

```python
def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)    # same letters, same key
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

Output:

```
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

**Complexity.** For `n` words of length at most `k`, sorting each word costs O(k log k), so the total is O(n k log k) time and O(n k) space. A key built from letter counts avoids the sort: a tuple of 26 counts takes O(k) to build, giving O(n k) in total.

```python
def count_key(word):
    counts = [0] * 26
    for char in word:
        counts[ord(char) - ord("a")] += 1
    return tuple(counts)                 # a list is unhashable; a tuple is hashable

print(count_key("tea") == count_key("ate"), count_key("tea") == count_key("tan"))
```

Output:

```
True False
```

---

## 12. Pattern: Longest Consecutive Sequence

![The login days 100, 4, 200, 1, 3, 2, 101 drawn on a number line. Days in the set are blue and missing days are dashed. Only 1, 100 and 200 start a streak, because the day before each is missing. Counting up from each start gives streaks of 4, 2 and 1, so the answer is 4.](images/streaks.svg)

**Problem.** Given an unsorted list of integers, return the length of the longest run of consecutive values, in O(n) time. For example, an app stores the day numbers on which a user logged in, in no particular order, and reports the user's longest streak of consecutive days.

Sorting first would work but costs O(n log n). A set gives an O(n) solution:

1. Put every number in a set, so that each membership test is O(1) on average.
2. A number starts a run only if the number before it is not in the set.
3. From each start, count upwards while the next number is in the set.

```python
def longest_streak(days):
    day_set = set(days)
    best = 0
    for day in day_set:
        if day - 1 not in day_set:        # day starts a streak
            length = 1
            while day + length in day_set:
                length += 1
            best = max(best, length)
    return best

logins = [100, 4, 200, 1, 3, 2, 101]
print(longest_streak(logins))
print(longest_streak([]))
```

Output:

```
4
0
```

**Why the nested loop is O(n).** The inner `while` loop runs only from the first number of each run, and every number belongs to exactly one run. Across the whole function, the inner loop therefore advances at most `n` times in total, not `n` times per outer iteration. The function is O(n) time and O(n) space.

---

## 13. Pattern: Subarray Sum Equals K

![Counting subarrays that total 7 in 3, 4, 7, 2, -3, 1, 4, 2. Under each item: the running total, the earlier total needed, total minus 7, and the count so far. The need is found at items 1, 2, 5 and 7, giving count 4. The four runs are 3 4, then 7, then 7 2 -3 1, then 1 4 2.](images/subarray-k.svg)

**Problem.** Count the subarrays (contiguous runs of items) whose sum is exactly `k`. The numbers may be negative. For example, given a shop's daily profit and loss figures, count the runs of consecutive days whose net result is exactly 7.

**Brute force.** Try every start index and extend the end while keeping a running sum: O(n^2) time.

**Prefix sums with a map.** The sum of a subarray equals the difference between two prefix sums (Topic 2). A subarray ending at the current index therefore sums to `k` exactly when some earlier prefix sum equals `total - k`, where `total` is the current prefix sum. Scan once, maintain `total`, and keep a dictionary that counts how many times each prefix sum has occurred. At each step, add the count stored for `total - k`.

```python
def count_subarrays(nums, k):
    seen = {0: 1}                     # prefix sum -> number of times seen
    total = count = 0
    for number in nums:
        total += number
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count

print(count_subarrays([3, 4, 7, 2, -3, 1, 4, 2], 7))
print(count_subarrays([1, 1, 1], 2))
```

Output:

```
4
2
```

`seen` starts as `{0: 1}` to represent the empty prefix before the first item, whose sum is 0. Without it, subarrays that begin at index 0 would not be counted. The trace below prints the state after each item:

```python
nums, k = [3, 4, 7, 2, -3, 1, 4, 2], 7
seen, total, count = {0: 1}, 0, 0
for number in nums:
    total += number
    found = seen.get(total - k, 0)
    count += found
    seen[total] = seen.get(total, 0) + 1
    print(f"number={number:>2}  total={total:>2}  need {total - k:>2}  found {found}  count={count}")
```

Output:

```
number= 3  total= 3  need -4  found 0  count=0
number= 4  total= 7  need  0  found 1  count=1
number= 7  total=14  need  7  found 1  count=2
number= 2  total=16  need  9  found 0  count=2
number=-3  total=13  need  6  found 0  count=2
number= 1  total=14  need  7  found 1  count=3
number= 4  total=18  need 11  found 0  count=3
number= 2  total=20  need 13  found 1  count=4
```

The four subarrays are `[3, 4]`, `[7]`, `[7, 2, -3, 1]` and `[1, 4, 2]`. **Complexity:** O(n) time and O(n) space. A sliding window (Topic 4) only works when all numbers are non-negative, because a negative number breaks the rule that extending the window increases the sum; the prefix-sum map has no such restriction.

---

## 14. Caching with a Dictionary

![The call tree of fib(5). Without a memo it has 15 calls, and fib(3), fib(2) and fib(1) are computed repeatedly. With a memo, fib(5), fib(4), fib(3), fib(2), fib(1) and fib(0) are each computed once, the second calls to fib(1), fib(2) and fib(3) are memo hits that return immediately, and the six dashed calls below the hits never happen.](images/memo-tree.svg)

**Memoisation** is the technique of storing each result of a function in a dictionary keyed by its arguments, so that a repeated call returns the stored result instead of recomputing it. It applies to pure functions, whose result depends only on their arguments, and pays off when the same arguments recur many times.

The Fibonacci sequence, `fib(n) = fib(n - 1) + fib(n - 2)`, is the standard example. The plain recursive version computes the same values many times. `count_calls(n)` returns the number of calls `fib_slow(n)` makes:

```python
def fib_slow(n):
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)

def count_calls(n):                   # calls made by fib_slow(n)
    return 1 if n < 2 else 1 + count_calls(n - 1) + count_calls(n - 2)

memo = {}
def fib_fast(n):
    if n in memo:                     # already computed: O(1) lookup
        return memo[n]
    result = n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)
    memo[n] = result                  # store the result for later calls
    return result

print(fib_slow(20), count_calls(20))
print(fib_fast(20), len(memo))
print(fib_fast(90))
```

Output:

```
6765 21891
6765 21
2880067194370816120
```

`fib_slow(20)` makes 21,891 calls; the number of calls grows exponentially, roughly as 1.618^n, and is usually stated with the simpler upper bound O(2^n). The memoised version computes each value from 0 to n once, so it runs in O(n) time and uses O(n) space for the memo plus O(n) for the recursion depth. `fib_slow(90)` would not finish in a practical amount of time; `fib_fast(90)` returns immediately.

The `@functools.cache` decorator (Day 17) adds the memo dictionary automatically. Topic 13 extends this idea to dynamic programming.

---

## 15. Big O of Dictionary and Set Operations

| Operation | List | Dict | Set |
|---|---|---|---|
| Is `x` present? | O(n) | O(1) average, by key | O(1) average |
| Add | O(1) amortized at the end | O(1) amortized | O(1) amortized |
| Remove a given item | O(n) | O(1) average, by key | O(1) average |
| Look up by position or key | O(1) by index | O(1) average by key | not supported |
| Keep order | yes | insertion order | no |
| Allow duplicates | yes | keys unique | no |
| Items must be hashable | no | keys only | yes |

All "O(1) average" entries for dicts and sets are O(n) in the worst case, when many keys collide.

### Which pattern fits?

| The problem says | Try |
|---|---|
| "two items that add up to", "pair with difference k" | complement lookup in a dict (Section 9) |
| "count", "most frequent", "appears once", "anagram" | `Counter` (Sections 8 and 10) |
| "group", "categorise", "same letters" | a key function and `defaultdict(list)` (Section 11) |
| "longest consecutive", "streak" in unsorted data | a set and start-of-run checks (Section 12) |
| "number of subarrays with sum k", with negatives | prefix sum and a dict of counts (Section 13) |
| "have I seen this before?", "duplicates" | a set |
| the same recursive call happens many times | a memo dict (Section 14) |

---

## 16. Hash Maps in Real Software

| Feature | Hash map idea | Cost |
|---|---|---|
| Logging in: find the user by email | dict from email to user record | O(1) average |
| A shopping cart | dict from product ID to quantity | O(1) average per change |
| Detecting a duplicate upload | set of file content hashes | O(1) average per file |
| Trending hashtags | `Counter` of tags seen in the last hour | O(1) average per tag |
| A key-value cache such as Redis | key to stored page or result | O(1) average per lookup |
| Grouping orders by customer for invoicing | `defaultdict(list)` | O(n) for n orders |
| Mutual friends | set intersection | O(min(a, b)) |
| A database hash index on an ID column | hash index from ID to row | O(1) average per lookup |

When a program is slow because it searches a list repeatedly inside a loop, the usual fix is to build a dict or set from that list once, in O(n), and then perform each lookup in O(1) on average.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `d[[1, 2]] = "x"` | `TypeError: unhashable type: 'list'` | lists are mutable, so they have no fixed hash | use a tuple: `d[(1, 2)] = "x"` |
| `my_set.add({1, 2})` | `TypeError: unhashable type: 'set'` | sets are mutable | use `frozenset({1, 2})` |
| `counts[word] += 1` on a plain dict | `KeyError` for a new word | the key does not exist yet | `counts.get(word, 0) + 1`, or use `Counter` |
| `print({"b", "a"})` in a test | output changes from run to run | string hashes are randomised per run, so set order varies | `print(sorted(my_set))` |
| `if value in d.values():` in a loop | slow: O(n) each time | values are not hashed | keep a second dict or set keyed by value |
| two sum records `x` before checking | pairs an item with itself | `x` is already in `seen` when it is looked up | check `target - x` first, then record `x` |
| `seen = {}` in subarray sum equals k | misses subarrays that start at index 0 | the empty prefix (sum 0) is not counted | start with `seen = {0: 1}` |
| `for k in d: del d[k]` | `RuntimeError: dictionary changed size during iteration` | modifying a dict while iterating over it | iterate over `list(d)` or build a new dict |
| `memo = {}` inside the recursive function | no speed-up | each call creates a new, empty memo | create the memo once, outside the function |

---

## Summary

```python
table = {}; table[key] = value; table.get(key, default); key in table; del table[key]   # O(1) average
seen = set(); seen.add(item); item in seen; seen.discard(item)                          # O(1) average
first | second; first & second; first - second; first ^ second  # either, both, first only, exactly one
Counter(items).most_common(k)                                  # count, then top k
groups = defaultdict(list); groups[key_of(item)].append(item)  # group by a key
# keys must be hashable: str, int, tuple, frozenset. Not list, dict, set.
# index = hash(key) % buckets. Collisions: chaining (lists) or open addressing (probing).
# Load factor = entries / buckets. Over the threshold: resize and rehash. Insert is O(1) amortized.
# Average O(1) per key operation; worst case O(n) when keys collide.
# two sum: need = target - x; check seen, then seen[x] = i
# longest streak: only count up from x when x - 1 is not in the set
# subarray sum k: seen = {0: 1}; count += seen.get(total - k, 0)
# memo: if n in memo: return memo[n]; ...; memo[n] = result
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why can a tuple be a dictionary key but a list cannot? How do you use a list of numbers as a key?

**2.** A hash table has 8 buckets and holds 6 keys. What is its load factor? If the table resizes when the load factor exceeds 0.75, as in the simulation in Section 4, what happens on the next insert?

**3.** What are the time and space complexity of `two_sum` with a dictionary? What was the brute-force complexity?

**4.** In `longest_streak`, why does the code only start counting at a number `x` when `x - 1` is not in the set?

**5.** In `count_subarrays`, why does `seen` start as `{0: 1}` instead of `{}`?

<details>
<summary>Answers</summary>

1. A dictionary locates a key by its hash, so the hash must not change after insertion. A tuple of hashable items is immutable, so its hash is fixed. A list is mutable; if it changed after insertion, its hash would change and the entry could not be found, so Python rejects it. Convert the list first: `lookup[tuple(nums)] = value`.
2. 6 / 8 = 0.75. The next insert raises it to 7 / 8 = 0.875, which exceeds 0.75, so the table grows to 16 buckets and every key is rehashed into its new bucket. That insert costs O(n); averaged over all inserts the cost is O(1) amortized.
3. O(n) time and O(n) space with a dictionary. The brute-force check of every pair is O(n^2) time and O(1) space.
4. So that each run is counted once, starting from its first number. Without the check, counting would start from every number in a run, which makes the function O(n^2) on a single long run.
5. The empty prefix before the first item has sum 0. With `{0: 1}`, a subarray that starts at index 0 and sums to `k` is found when `total - k == 0`. With `{}`, those subarrays are missed.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
