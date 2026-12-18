# Topic 3: Hash Maps and Sets

If one data structure could win you the most interviews, it is the hash map. In Python it is the dictionary, and its partner is the set. Both find, add and remove an item in O(1) time on average, which turns many O(n^2) brute-force answers into O(n) ones. This topic opens the box: how a key becomes a number, how that number picks a bucket, what happens when two keys want the same bucket, and why the table grows as it fills. Then it teaches the six hash map patterns that appear again and again in interviews: two sum, frequency counting, grouping by a key, longest consecutive sequence, prefix sums with a map, and caching. Every pattern is worked through step by step.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain how a hash function and the `%` operator turn a key into a bucket index
- Draw how collisions are handled by chaining and by open addressing
- Explain load factor, resizing, and why dictionary operations are O(1) on average
- Explain why dictionary keys and set items must be hashable, and fix an unhashable key
- State the cost of common dictionary and set operations
- Use union, intersection and difference on sets
- Count with `Counter` and group with `defaultdict`
- Solve two sum, first unique character, group anagrams, longest consecutive sequence and subarray sum equals k in O(n)
- Speed up a slow recursive function with a memo dictionary

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Hash map** | A structure that stores key-value pairs and finds a value from its key in O(1) on average | a Python `dict` |
| **Set** | A collection of unique items with O(1) average membership tests | `{"tea", "coffee"}` |
| **Key** | The value you look things up by; it must be unique in the map | `"Dune"` |
| **Hash function** | A function that turns a key into a whole number, always the same number for the same key | `hash(42)` is `42` |
| **Hash value** | The number a hash function returns | `2141736` |
| **Bucket** | One slot of the table that a key can be stored in | bucket 4 of 8 |
| **Bucket index** | The hash value reduced to a slot number | `hash_value % 8` |
| **Collision** | Two different keys landing in the same bucket | `"Dune"` and `"Ulysses"` both in bucket 0 |
| **Chaining** | Handling collisions by keeping a small list in each bucket | bucket 0 holds two pairs |
| **Open addressing** | Handling collisions by moving on to another free slot | try bucket 1, then 2 |
| **Probe** | One try at a slot while looking for a free one or for a key | slot 7 is taken, so probe slot 0 |
| **Load factor** | Items stored divided by the number of buckets | 6 items / 8 buckets = 0.75 |
| **Resize (rehash)** | Making a bigger table and putting every key into its new bucket | 8 buckets become 16 |
| **Hashable** | Has a hash value that never changes, so it can be a key | strings, numbers, tuples |
| **`Counter`** | A dictionary that counts things, from `collections` | `Counter("aab")` |
| **`defaultdict`** | A dictionary that creates a default value for a missing key | `defaultdict(list)` |
| **Union, intersection, difference** | Items in either set, in both sets, in the first set only | `a \| b`, `a & b`, `a - b` |
| **Symmetric difference** | Items in exactly one of the two sets | `a ^ b` |
| **Space-for-time trade-off** | Using extra memory to make an algorithm faster | a `seen` dict turns O(n^2) into O(n) |
| **Complement** | The value that pairs with the current one to reach a target | `target - x` |
| **Memoisation** | Saving the results of function calls in a dictionary to reuse them | a cache of `fib(n)` |

Terms used from earlier: dictionary, set, `get()` and the counting pattern (Day 6); tuple (Day 5); `Counter` (Day 12); recursion and memoization with `@functools.cache` (Day 17); brute-force solution (Day 28); Big O, amortized time and average case (Topic 1); prefix sums (Topic 2).

## Recall

1. What is the time complexity of `x in my_list`, and of `x in my_set`?
2. What does `stock.get("kiwi", 0)` return when `"kiwi"` is not a key of `stock`?
3. With a prefix sum array `prefix`, how do you get the total of `a[l]` to `a[r]`, both included?

<details>
<summary>Answers</summary>

1. O(n) for a list, which checks items one by one, and O(1) on average for a set (Topic 1).
2. `0`, the default, and the dictionary is not changed (Day 6).
3. `prefix[r + 1] - prefix[l]` (Topic 2).

</details>

---

## 1. A Library Catalogue and a Coat Check

At a theatre coat check, you hand over your coat and get ticket 47. The attendant hangs the coat on hook 47. When you come back, they do not search every hook. They read the number and walk straight to hook 47. A library works the same way: the catalogue turns a book title into a shelf number, so you go straight to the right shelf.

![Top: at a coat check, ticket 47 sends the attendant straight to hook 47 out of hooks 45 to 49. Bottom: in a hash map, the key Dune goes through hash and remainder by 8, which points straight to bucket 0 of 8 buckets, where Shelf 12 is stored. No searching in either case.](images/coat-check.svg)

A **hash map** does this for any key. It turns the key into a number, and the number says which **bucket** of a table to use. Finding, adding or removing a key takes the same few steps whether the map holds ten keys or ten million: O(1) on average. A Python dictionary is a hash map, and a set is a hash map that stores keys with no values.

```python
catalogue = {"Dune": "Shelf 12", "Emma": "Shelf 3", "Ulysses": "Shelf 27"}
print(catalogue["Emma"])
print("Dune" in catalogue, "Hamlet" in catalogue)
catalogue["Hamlet"] = "Shelf 8"
print(len(catalogue))

on_loan = {"Dune", "Emma"}             # a set: just the keys
print("Emma" in on_loan)
```

Output:

```
Shelf 3
True False
4
True
```

Compare this with a list of pairs. To find `"Emma"` in a list you check items one by one, which is O(n). With a hash map, the key itself tells you where to look.

---

## 2. What Hashing Is

A **hash function** takes a key and returns a whole number called its **hash value**. Think of it as the catalogue clerk who turns a book title into a shelf number.

![Three keys, Dune, Emma and Ulysses, go into the toy_hash function, which mixes in every character. Out come three whole numbers: 2141736, 2163804 and 78645046960. The same key always gives the same number.](images/hash-function.svg)

A good hash function has two jobs:

- **Same key, same number, every time.** Otherwise you could store a key and never find it again.
- **Different keys, usually different numbers.** So keys spread out over the table.

Here is a small hash function for strings. It walks through the characters and mixes each one into a running total. Python's own `hash()` is cleverer, but works on the same idea.

```python
def toy_hash(key):
    total = 0
    for ch in key:
        total = total * 31 + ord(ch)     # mix in each character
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

Hashing a key of length `k` costs O(k). For short keys such as names and numbers this is treated as O(1).

Python's built-in `hash()` gives small whole numbers their own value, and equal tuples the same value:

```python
print(hash(42), hash(True), hash((1, 2)) == hash((1, 2)))
```

Output:

```
42 1 True
```

`hash("Dune")` gives a different number each time you start Python. This is on purpose: it stops attackers from choosing keys that all collide. Inside one run, the number never changes, which is all a dictionary needs.

### From Hash to Bucket Index

A hash value can be huge, but the table has only a few buckets. The remainder operator `%` folds any number into the range `0` to `size - 1`: `hash_value % 8` is always between 0 and 7. That remainder is the **bucket index**.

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

Computing the index is one hash and one `%`: O(1). Then reading a bucket is O(1), exactly like `my_list[i]` in Topic 2, because the buckets are an array. But look: `"Dune"` and `"Ulysses"` both landed in bucket 0.

---

## 3. Collisions and Chaining

A **collision** happens when two different keys get the same bucket index. With more possible keys than buckets, collisions cannot be avoided; a hash map must handle them.

![A table of 8 buckets using chaining. Bucket 0 holds a chain of two pairs, Dune 12 then Ulysses 27. Bucket 3 holds Jaws, bucket 4 holds Emma, and bucket 7 holds Hamlet then Kim. To get Ulysses, hash to bucket 0, check Dune, which does not match, then Ulysses, which does: 27.](images/chaining.svg)

The simplest fix is **chaining**: each bucket holds a small list of `(key, value)` pairs. To find a key, go to its bucket and check the few pairs there. If the keys are spread out well, each bucket holds only one or two pairs, so the check is still O(1) on average.

```python
class ChainedMap:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]   # one list per bucket

    def _bucket(self, key):
        return self.buckets[toy_hash(key) % len(self.buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)           # the key exists: update it
                return
        bucket.append((key, value))

    def get(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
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

Notice that `get()` compares keys with `==` after finding the bucket. Two different keys may share a hash value, so the hash only says where to look; the key comparison confirms the match.

**Worst case.** If every key lands in the same bucket, one chain holds all `n` pairs and each lookup is O(n). Good hash functions make this extremely rare, which is why we say "O(1) on average, O(n) in the worst case".

### Open Addressing

The other fix keeps every pair directly in the table, one per slot. If a key's slot is taken, **probe** (try) the next slot, and the next, wrapping round at the end, until a free one turns up. This is **open addressing** with linear probing. Finding a key follows the same path until it finds the key or an empty slot.

![Linear probing in a table of 8 slots. Kim hashes to slot 7, which Hamlet holds, so it tries slot 0, Dune, and slot 1, Ulysses, wrapping round the end, and lands in free slot 2 on the fourth try. A table below lists each key's wanted slot and the slot it got: only Ulysses and Kim moved.](images/probing.svg)

```python
def probe_insert(table, key):
    i = toy_hash(key) % len(table)
    steps = 0
    while table[i] is not None:          # slot taken: try the next one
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

`"Kim"` wanted bucket 7, found it taken by `"Hamlet"`, wrapped round to 0 and 1, which were also taken, and settled in 2 after 3 probes. As the table fills up, probe paths get longer. Python's `dict` uses open addressing with a smarter jumping pattern, and it never lets the table get too full.

---

## 4. Load Factor and Resizing

The **load factor** is the number of items divided by the number of buckets. At 0.25 most buckets are empty and lookups are instant. Near 1.0 almost every lookup hits a collision. So a hash map keeps the load factor low by **resizing**: when it gets too full, it makes a table about twice as big and **rehashes** every key into its new bucket, because `hash % 16` is not the same as `hash % 8`.

![Resizing a table of 8 buckets holding 6 keys, a load factor of 0.75, into 16 buckets. Every key is rehashed: Dune moves from 0 to 8, Ulysses stays in 0, Jaws stays in 3, Emma moves from 4 to 12, Hamlet stays in 7 and Kim moves from 7 to 15. The two collisions split apart and the load drops to 0.375.](images/resize.svg)

Python's dictionary resizes when it is about two-thirds full. The simulation below uses a limit of 0.75:

```python
buckets, items, moved = 8, 0, 0
for _ in range(100):
    items += 1
    if items / buckets > 0.75:          # too full: double and rehash everything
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

One resize costs O(n), but resizes get rarer as the table grows. In total fewer than `2n` keys are moved for `n` inserts, so each insert is **O(1) amortized**, just like `list.append()` in Topic 1.

Resizing also splits up collisions. Keys that shared a bucket in a table of 8 often go to different buckets in a table of 16:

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

Imagine you store a key, and later the key itself changes. Its hash changes too, so the map now looks in a different bucket, while the pair still sits in the old one. The value is lost. To prevent this, Python only accepts **hashable** keys: values whose hash can never change. In practice that means immutable values: numbers, strings, tuples of hashable values, and `frozenset`. Lists, dictionaries and sets can change, so they cannot be keys or set items.

![The key Dune is stored in bucket 0. If the key could change to Duna, its hash would point to bucket 4, which is empty, so the value would be lost. That is why Python refuses changeable keys such as lists with TypeError: unhashable type list, and only allows keys such as str, int and tuple.](images/lost-key.svg)

```python
seats = {}
seats[(2, 5)] = "Asha"                # a tuple key: row 2, seat 5
print(seats[(2, 5)])
try:
    seats[[2, 5]] = "Ben"             # a list key
except TypeError as e:
    print("TypeError:", e)
print(tuple(sorted("listen")))        # a list turned into a hashable key
```

Output:

```
Asha
TypeError: unhashable type: 'list'
('e', 'i', 'l', 'n', 's', 't')
```

When you need a list as a key, convert it to a tuple. Grid positions `(row, col)` and sorted letters are the two most common tuple keys in interviews.

Here is the lost-key problem with the toy hash. If the key `"Dune"` could change into `"Duna"` after being stored, its bucket would change from 0 to 4:

```python
print(bucket_index("Dune", 8), bucket_index("Duna", 8))
```

Output:

```
0 4
```

---

## 6. Dictionary Operations and Their Cost

Every dictionary operation that works on one key follows the same steps: hash the key, find the bucket, compare keys. That is why they are all O(1) on average.

![Two lookups in stock. For mango: hash, go to bucket 2, which holds apple and mango, compare keys, find mango and return 12. For kiwi: hash, go to bucket 0, which is empty, so d[kiwi] raises KeyError while get returns the default 0. Every step is O(1) on average.](images/lookup-steps.svg)

```python
stock = {"apple": 40, "mango": 12}
print(stock.get("kiwi", 0))           # missing key: return the default
stock.setdefault("kiwi", 0)           # add the key only if it is missing
stock["kiwi"] += 5
print(stock.pop("apple"), stock)
for fruit, qty in stock.items():      # O(n): visits every pair
    print(fruit, qty)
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

Two facts to remember. A dictionary keeps keys in the order they were first added. And only keys are hashed, so searching the values is an O(n) scan.

---

## 7. Sets and Set Algebra

A **set** is a hash map with keys only. It stores each item once, and `add()`, `discard()` and `in` are O(1) on average. Sets shine in two jobs: removing duplicates, and comparing groups.

![Left: two clubs drawn as overlapping circles. Chess only has Asha and Ben, both clubs have Chen and Dev, drama only has Eva. Right: four small diagrams with the answer shaded. Union a or b is everyone. Intersection a and b is Chen and Dev. Difference a minus b is Asha and Ben. Symmetric difference is Asha, Ben and Eva.](images/venn.svg)

Picture two school clubs. Who is in either club? Who is in both? Who is only in chess? Who is in exactly one club? That last group is the **symmetric difference**: items in one set or the other, but not both.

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

The sets are printed with `sorted()` because a set of strings has no fixed order: it can print differently each run.

| Operation | Meaning | Cost |
|---|---|---|
| `a \| b` | union | O(len(a) + len(b)) |
| `a & b` | intersection | O(min(len(a), len(b))) |
| `a - b` | difference | O(len(a)) |
| `a <= b` | is `a` a subset of `b`? | O(len(a)) |

To remove duplicates **and** keep the first-seen order, use a dictionary, because dictionaries remember order:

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

Two tools from the `collections` module save you from writing the same dictionary code again and again.

![Six votes, tea, coffee, tea, juice, tea, coffee, go into Counter, which builds a count for each drink: tea 3, coffee 2, juice 1, drawn as bars. most_common(2) returns tea 3 and coffee 2, and a missing key such as water counts as 0.](images/counter-tally.svg)

A **`Counter`** counts things. Give it any sequence and it builds a dictionary from each item to how many times it appears. A missing item counts as 0 instead of raising `KeyError`.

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

A **`defaultdict`** creates a starting value the first time you touch a missing key. `defaultdict(list)` starts each key with an empty list, so you can group items without checking whether the key exists:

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

Building a `Counter` of `n` items is O(n) time and O(k) space, where `k` is the number of different items. `most_common()` ranks the counts, so it costs up to O(k log k).

---

## 9. Pattern: Two Sum

![Two sum on prices 8, 3, 11, 5, 7 with target 12, one row per step. Each step computes need equals 12 minus x and checks the seen dictionary. Steps 0 to 3 find nothing and add x with its index to seen. At step 4, x is 7, need is 5, and 5 is in seen at index 3, so the answer is [3, 4].](images/two-sum.svg)

**Problem.** Given a list of numbers and a target, return the indexes of two different items that add up to the target, or `[]` if there are none. Real-world version: you have a gift card worth exactly 12 and want two items whose prices use it all.

**Brute force.** Check every pair: O(n^2).

**Better idea.** Walk through the list once. For each number `x`, the partner you need is its **complement**, `target - x`. Keep a dictionary of the numbers already seen, mapped to their index. If the complement is in it, you are done. If not, add `x` and move on.

```python
def two_sum(nums, target):
    seen = {}                        # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:             # O(1) lookup instead of a second loop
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

**Complexity.** O(n) time, O(n) space for the dictionary. This is the classic **space-for-time trade-off**: extra memory buys a much faster answer.

Why check before adding? In the last call, `6` needs another `6`. Because `6` is not yet in `seen` when it is checked, it cannot pair with itself.

---

## 10. Pattern: Frequency Counting

Many problems are really "count, then answer a question about the counts". **First unique character:** return the index of the first character that appears exactly once, or -1. Real-world version: find the first product in a list of orders that only one customer bought.

![First unique character in swiss. Pass 1 counts the letters: s 3, w 1, i 1. Pass 2 walks the string again from the left: s has count 3, so skip it; w has count 1, so return its index, 1.](images/first-unique.svg)

Make two passes. Pass 1 counts every character. Pass 2 walks the string again in order and returns the first character whose count is 1.

```python
def first_unique(s):
    counts = Counter(s)              # pass 1: O(n)
    for i, ch in enumerate(s):       # pass 2: O(n)
        if counts[ch] == 1:
            return i
    return -1

print(first_unique("swiss"), first_unique("level"), first_unique("aabb"))
```

Output:

```
1 2 -1
```

**Complexity.** O(n) time. The counter holds at most one entry per different character, so for lowercase letters the space is O(26), which is O(1).

The same count-then-ask shape solves: "is this a valid anagram?", "which item appears more than half the time?", "can this ransom note be built from the letters of a magazine?", and "top k most frequent words" (Topic 11 uses a heap for that last step).

---

## 11. Pattern: Grouping by a Key

![Grouping anagrams. Each word, eat, tea, tan, ate, nat and bat, is turned into a key by sorting its letters: aet, aet, ant, aet, ant and abt. Words with the same key go into the same list: aet holds eat, tea and ate; ant holds tan and nat; abt holds bat.](images/group-anagrams.svg)

**Group anagrams:** given a list of words, put words made of the same letters in the same group. Real-world version: grouping orders by customer, or photos by the day they were taken.

The trick is to compute a **key** that is the same for every word in a group and different between groups. For anagrams, sorting the letters gives such a key: `"eat"`, `"tea"` and `"ate"` all become `"aet"`. Then group with a `defaultdict(list)`.

```python
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)    # same letters, same key
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

Output:

```
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

**Complexity.** For `n` words of length up to `k`, sorting each word costs O(k log k), so the total is O(n k log k) time and O(n k) space. A faster key is a tuple of 26 letter counts, which takes O(k) to build, for O(n k) in total.

```python
def count_key(word):
    counts = [0] * 26
    for ch in word:
        counts[ord(ch) - ord("a")] += 1
    return tuple(counts)                 # a list cannot be a key, a tuple can

print(count_key("tea") == count_key("ate"), count_key("tea") == count_key("tan"))
```

Output:

```
True False
```

---

## 12. Pattern: Longest Consecutive Sequence

![The login days 100, 4, 200, 1, 3, 2, 101 drawn on a number line. Days in the set are blue and missing days are dashed. Only 1, 100 and 200 start a streak, because the day before each is missing. Counting up from each start gives streaks of 4, 2 and 1, so the answer is 4.](images/streaks.svg)

**Problem.** Given unsorted whole numbers, return the length of the longest run of consecutive values, in O(n). Real-world version: a fitness app stores the day numbers on which you exercised, in any order, and shows your longest streak.

Sorting first would work, but sorting is O(n log n). The hash set trick is O(n):

1. Put every number in a set, so "is `x` here?" is O(1).
2. A number `x` **starts** a streak only if `x - 1` is not in the set.
3. From each start, count upwards while `x + 1`, `x + 2`, ... are in the set.

```python
def longest_streak(days):
    day_set = set(days)
    best = 0
    for d in day_set:
        if d - 1 not in day_set:          # d starts a streak
            length = 1
            while d + length in day_set:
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

**Why is it O(n) when there is a loop inside a loop?** The inner `while` only runs from the start of a streak. Every number is counted inside exactly one streak, so across the whole run the inner loop takes at most `n` steps in total. O(n) time, O(n) space.

---

## 13. Pattern: Subarray Sum Equals K

![Counting subarrays that total 7 in 3, 4, 7, 2, -3, 1, 4, 2. Under each item: the running total, the earlier total needed, total minus 7, and the count so far. The need is found at items 1, 2, 5 and 7, giving count 4. The four runs are 3 4, then 7, then 7 2 -3 1, then 1 4 2.](images/subarray-k.svg)

**Problem.** Count the subarrays (runs of items next to each other) whose total is exactly `k`. The numbers may be negative. Real-world version: a shop's daily gains and losses; how many runs of days made exactly 7 thousand?

**Brute force.** Try every start and end, keeping a running total: O(n^2).

**Better idea.** Join two tools. From Topic 2, the total of a run is the difference of two prefix sums. A run ending here totals `k` exactly when some **earlier** prefix sum equals `total - k`. So walk once, keep the running `total`, and keep a dictionary that counts how many times each prefix total has appeared. At each step, add the count of `total - k`.

```python
def count_subarrays(nums, k):
    seen = {0: 1}                     # prefix total -> how many times seen
    total = count = 0
    for x in nums:
        total += x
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

`seen` starts as `{0: 1}` because the empty prefix, before any item, has total 0. Without it, a run that starts at index 0 would be missed. Watch the walk step by step:

```python
nums, k = [3, 4, 7, 2, -3, 1, 4, 2], 7
seen, total, count = {0: 1}, 0, 0
for x in nums:
    total += x
    found = seen.get(total - k, 0)
    count += found
    seen[total] = seen.get(total, 0) + 1
    print(f"x={x:>2}  total={total:>2}  need {total - k:>2}  found {found}  count={count}")
```

Output:

```
x= 3  total= 3  need -4  found 0  count=0
x= 4  total= 7  need  0  found 1  count=1
x= 7  total=14  need  7  found 1  count=2
x= 2  total=16  need  9  found 0  count=2
x=-3  total=13  need  6  found 0  count=2
x= 1  total=14  need  7  found 1  count=3
x= 4  total=18  need 11  found 0  count=3
x= 2  total=20  need 13  found 1  count=4
```

The four runs are `[3, 4]`, `[7]`, `[7, 2, -3, 1]` and `[1, 4, 2]`. **Complexity:** O(n) time, O(n) space. A sliding window (Topic 4) cannot solve this when numbers can be negative; the prefix sum map can.

---

## 14. Caching with a Dictionary

A slow function that is called again and again with the same input can remember its answers in a dictionary. This is called **memoisation**, or caching. A web browser does the same with pages it has already downloaded.

![The call tree of fib(5). Without a memo it has 15 calls, and fib(3), fib(2) and fib(1) are worked out again and again. With a memo, fib(5), fib(4), fib(3), fib(2), fib(1) and fib(0) are each solved once, the second calls to fib(1), fib(2) and fib(3) are instant cache hits, and the six dashed calls below the hits never happen.](images/memo-tree.svg)

The Fibonacci numbers are the classic example. `fib(n) = fib(n - 1) + fib(n - 2)`. The plain recursive version recomputes the same values a huge number of times:

```python
calls = 0
def fib_slow(n):
    global calls
    calls += 1
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)

memo = {}
def fib_fast(n):
    if n in memo:                     # already solved: O(1)
        return memo[n]
    result = n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)
    memo[n] = result                  # remember it for next time
    return result

print(fib_slow(20), calls)
print(fib_fast(20), len(memo))
print(fib_fast(90))
```

Output:

```
6765 21891
6765 21
2880067194370816120
```

The slow version made 21,891 calls for `n = 20` and is O(2^n). The memo version solves each `n` once, so it is O(n) time and O(n) space. `fib_slow(90)` would take longer than a lifetime; `fib_fast(90)` is instant.

Python can add the memo dictionary for you with the `@functools.cache` decorator. Topic 13 builds on this idea for dynamic programming.

---

## 15. Big O of Dictionary and Set Operations

| Operation | List | Dict | Set |
|---|---|---|---|
| Is `x` present? | O(n) | O(1) average, by key | O(1) average |
| Add | O(1) amortized at the end | O(1) amortized | O(1) amortized |
| Remove a given item | O(n) | O(1) average, by key | O(1) average |
| Look up by position or key | O(1) by index | O(1) average by key | not supported |
| Keep order | yes | first-added order | no |
| Allow duplicates | yes | keys unique | no |
| Items must be hashable | no | keys only | yes |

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
| Logging in: find the user by email | dict from email to user record | O(1) |
| A shopping cart | dict from product ID to quantity | O(1) per change |
| Spotting a duplicate upload | set of file hashes | O(1) per file |
| "Trending" hashtags | `Counter` of tags in the last hour | O(1) per tag |
| A web cache, such as Redis | key to stored page or result | O(1) per lookup |
| Grouping orders by customer for an invoice | `defaultdict(list)` | O(n) |
| Mutual friends | set intersection | O(min(a, b)) |
| A database index on an ID column | a hash index from ID to row | O(1) per lookup |

When a program is slow because it keeps searching a list, the usual fix is the same as in an interview: build a dict or a set once, then look things up in O(1).

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `d[[1, 2]] = "x"` | `TypeError: unhashable type: 'list'` | lists can change, so they have no fixed hash | use a tuple: `d[(1, 2)] = "x"` |
| `{1, 2}` added to a set | `TypeError: unhashable type: 'set'` | sets can change | use `frozenset({1, 2})` |
| `counts[word] += 1` on a plain dict | `KeyError` for a new word | the key does not exist yet | `counts.get(word, 0) + 1`, or use `Counter` |
| `print({"b", "a"})` in a test | output changes from run to run | sets of strings have no fixed order | `print(sorted(my_set))` |
| `if value in d.values():` in a loop | slow: O(n) each time | values are not hashed | keep a second dict or set keyed by value |
| two sum adds `x` before checking | pairs an item with itself | `x` is already in `seen` | check `target - x` first, then add `x` |
| `seen = {}` in subarray sum equals k | misses runs that start at index 0 | the empty prefix (total 0) is not counted | start with `seen = {0: 1}` |
| `for k in d: del d[k]` | `RuntimeError: dictionary changed size during iteration` | changing a dict while looping over it | loop over `list(d)` or build a new dict |
| `memo = {}` inside the recursive function | no speed-up | a new empty memo on every call | create the memo once, outside the function |

---

## Summary

```python
d = {}; d[key] = value; d.get(key, default); key in d; del d[key]   # O(1) average
s = set(); s.add(x); x in s; s.discard(x)                           # O(1) average
a | b; a & b; a - b; a ^ b                                          # union, both, a only, exactly one
Counter(items).most_common(k)                                      # count, then top k
groups = defaultdict(list); groups[key_of(x)].append(x)            # group by a key
# keys must be hashable: str, int, tuple, frozenset. Not list, dict, set.
# index = hash(key) % buckets. Collisions: chaining (lists) or open addressing (probe).
# Load factor = items / buckets. Too full: resize and rehash. O(1) amortized.
# two sum: need = target - x; check seen, then seen[x] = i
# longest streak: only count up from x when x - 1 is not in the set
# subarray sum k: seen = {0: 1}; count += seen.get(total - k, 0)
# memo: if n in memo: return memo[n]; ...; memo[n] = result
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why can a tuple be a dictionary key but a list cannot? How do you use a list of numbers as a key?

**2.** A hash table has 8 buckets and holds 6 keys. What is its load factor? If the table resizes when the load factor goes over 0.75, as in the simulation in Section 4, what happens on the next insert?

**3.** What are the time and space complexity of `two_sum` with a dictionary? What was the brute-force complexity?

**4.** In `longest_streak`, why does the code only start counting at a number `x` when `x - 1` is not in the set?

**5.** In `count_subarrays`, why does `seen` start as `{0: 1}` instead of `{}`?

<details>
<summary>Answers</summary>

1. A dictionary finds a key by its hash. A tuple cannot change, so its hash never changes. A list can change, which would change its hash and lose the key, so Python refuses it. Convert it first: `d[tuple(nums)] = value`.
2. 6 / 8 = 0.75. The next insert makes it 7 / 8 = 0.875, which is over 0.75, so the table grows to 16 buckets and every key is rehashed into its new bucket. That one insert costs O(n); spread over all inserts it is O(1) amortized.
3. O(n) time and O(n) space with a dictionary. The brute force over every pair is O(n^2) time and O(1) space.
4. So each streak is counted once, from its first number. Without the check, counting would start from every number in the streak, which makes the whole function O(n^2) on one long streak.
5. The empty prefix before the first item has total 0. With `{0: 1}`, a run that starts at index 0 and totals `k` is found when `total - k == 0`. With `{}`, those runs are missed.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
