# Topic 15: Tries and Union-Find

This topic covers two specialised data structures. A **trie** (also called a prefix tree) stores a set of strings one character per level, so all strings with the same prefix share a single path from the root. It answers "which stored strings start with this prefix?" in time proportional to the length of the prefix, regardless of how many strings are stored. Autocomplete in search boxes, spell checkers and IP routing tables are built on tries.

**Union-find**, also called **disjoint set union (DSU)**, maintains a partition of n items into non-overlapping groups. It supports two operations: merge the groups of two items, and report which group an item belongs to. With path compression and union by size, each operation costs O(alpha(n)) amortised time, which is effectively constant. Union-find answers connectivity questions while edges keep arriving, detects cycles in undirected graphs and is the core of Kruskal's minimum spanning tree algorithm.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why a trie answers prefix queries faster than a list or a set of strings
- Build a trie from `TrieNode` objects with a `children` dictionary and an `is_end` flag
- Insert words, search for whole words and test prefixes, and trace each operation by hand
- Collect every word under a prefix for autocomplete, and count the words with a given prefix
- Delete a word from a trie without affecting the words that share its nodes
- State the time and space cost of a trie, and find the longest common prefix of a list of words
- Store groups in a parent array and read it as a forest of trees
- Write `find` with path compression and `union` by size, and explain what each one guarantees
- Count connected components, detect a cycle and find the redundant edge with union-find
- Build a minimum spanning tree with Kruskal's algorithm
- Choose between a trie, a set, union-find and BFS for a given problem

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Trie** | A tree that stores strings one character per level, so strings with a common prefix share a path from the root; pronounced "try" | the word index behind a search box |
| **Prefix** | A sequence of characters at the start of a string | `"ca"` is a prefix of `"cat"` |
| **TrieNode** | One node of a trie: a dictionary of child nodes and an end-of-word flag | `node.children["a"]` |
| **Children** | A dictionary that maps a character to the next node | `{"r": <node>, "t": <node>}` |
| **`is_end`** | A flag that is `True` when a stored word ends at this node | the node reached by `c`, `a`, `t` |
| **Autocomplete** | Returning stored words that start with the text typed so far | `"ca"` returns `"car"`, `"cat"` |
| **Longest common prefix** | The longest prefix shared by every string in a list | `"fl"` for `flower`, `flow`, `flight` |
| **Union-find (DSU)** | A structure that keeps items in disjoint groups, merges two groups and reports an item's group; short for disjoint set union | merging duplicate customer records |
| **Disjoint sets** | Sets with no item in common | `{0, 1}` and `{2}` |
| **Parent array** | A list where `parent[i]` is the item that `i` points to; a root points to itself | `parent = [0, 0, 1]` |
| **Root (representative)** | The item at the top of a group's tree; it identifies the group | `find(2) == 0` |
| **`find`** | Follow parent links from an item up to its root | which group is item 4 in? |
| **`union`** | Merge two groups by making one root the parent of the other | `union(1, 4)` |
| **Path compression** | During `find`, point every item on the path directly at the root | a chain becomes a star |
| **Union by size** | Attach the root of the smaller group under the root of the larger one, which keeps trees shallow | a group of 2 joins a group of 5 |
| **Union by rank** | The same rule as union by size, but comparing an upper bound on each tree's height instead of its size | the shorter tree goes under the taller one |
| **Inverse Ackermann function, alpha(n)** | An extremely slow-growing function, at most 4 for any n that fits in memory; the amortised cost of a union-find operation with both optimisations | "O(alpha(n)) amortised" |
| **Spanning tree** | A subset of a connected graph's edges that connects every vertex without a cycle; it has exactly V - 1 edges | cables that reach every site |
| **Minimum spanning tree (MST)** | The spanning tree with the lowest total edge weight | the cheapest cable network |
| **Kruskal's algorithm** | Builds an MST by taking edges in increasing order of weight and skipping any edge that would create a cycle | sort the cable routes by cost |

Terms used from earlier topics: Big O and amortised time (Topic 1); dictionary and set (Topic 3); recursion (Topic 7); sorting (Topic 8); trees and the root (Topic 10); graphs, edges, cycles and connected components (Topic 12); greedy algorithms (Topic 14).

## Recall

1. What is the cost of `word in my_set` and of `word.startswith(prefix)`?
2. In Topic 12, how did you count the connected components of a graph?
3. In a tree, what is the root, and how many edges does a tree with V nodes have?

<details>
<summary>Answers</summary>

1. `word in my_set` is O(L) on average, where L is the length of the word: Python hashes the word once, then checks one slot. `startswith` is O(length of the prefix) (Topics 1 and 3).
2. Loop over every vertex. Each vertex not yet visited starts a new DFS or BFS, which marks its whole component. The number of searches started is the number of components (Topic 12).
3. The root is the only node without a parent. A tree with V nodes has exactly V - 1 edges (Topic 10).

</details>

---

## 1. Why a Trie

A **prefix query** asks for every stored string that starts with a given prefix. Autocomplete runs one prefix query per keystroke, so its cost directly affects how responsive a search box feels. A list or a set has to examine every stored word to answer it; a trie examines only the characters of the prefix.

![Two ways to find the stored words that start with car. Top: a list of 8 words, where startswith is tested on every word, so the cost grows with the number of words. Bottom: a trie, where the search follows three links, c, a and r, from the root; every word in the branch below r is a match, and the branches for cat, dog and dot are never visited.](images/why-trie.svg)

With a **list**, you test `startswith` on every word. For N words and a prefix of length P, that is O(N x P) per query: with 100,000 words, 100,000 tests after every keystroke.

A **set** answers exact membership in O(L) average time, but it cannot answer a prefix query. The hash of `"car"` is unrelated to the hash of `"ca"`, so you would still have to examine every word.

```python
words = ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]
prefix = "car"

checks = 0
matches = []
for word in words:                    # list: test every word
    checks += 1
    if word.startswith(prefix):
        matches.append(word)
print(matches, "after", checks, "checks")

word_set = set(words)
print("car" in word_set, "ca" in word_set)   # exact membership only
```

Output:

```
['car', 'card', 'care', 'careful', 'cart'] after 8 checks
True False
```

A **trie** stores the words character by character in a tree. Every word that starts with `ca` lies below the same path, `c` then `a`. To find the words that start with `"car"`, the search follows three links from the root, `c`, `a`, `r`, and every word in the branch below that node is a match. Locating the branch costs O(P), independent of N.

---

## 2. The Trie Node

A **trie node** represents one prefix. It stores a mapping from each next character to the child node for the longer prefix, and a flag that records whether a stored word ends at this prefix.

![One TrieNode, the node for the prefix ca. Its children dictionary has two entries: the key r refers to the node for car, and the key t refers to the node for cat. Its is_end flag is False because ca is not a stored word. The car and cat nodes have is_end set to True, shown by a green ring.](images/trie-node.svg)

- `children`: a dictionary from a character to the next node. The node for `"ca"` might have the keys `"r"` and `"t"`.
- `is_end`: `True` if a stored word ends here. Without it, the trie could not distinguish the word `"car"` from the first three characters of `"cart"`.

The root represents the empty prefix and holds no character. Characters are the keys on the links between a node and its children, not values stored in the nodes.

```python
class TrieNode:
    def __init__(self):
        self.children = {}            # character -> TrieNode
        self.is_end = False           # does a stored word end here?

root = TrieNode()
print(root.children, root.is_end)
```

Output:

```
{} False
```

Some implementations use a fixed list of 26 slots per node, one for each lowercase letter. That gives direct indexing but allocates all 26 slots in every node. A dictionary stores only the characters that occur and works for any alphabet, including digits and Unicode, so it is the usual choice in Python.

---

## 3. Inserting Words

![Three frames of inserting into an empty trie. Insert car: three new nodes c, a, r, and r gets a green ring because a word ends there. Insert cat: c and a are reused, one new node t. Insert cart: c, a and r are reused, one new node t below r. New nodes are orange.](images/trie-insert.svg)

**Insertion** walks down from the root one character at a time, creating a node only where the path does not exist yet, and sets `is_end` on the last node. Characters that follow an existing link reuse the nodes created by earlier words with the same prefix.

```python
def insert(root, word):
    node = root
    created = 0
    for letter in word:
        if letter not in node.children:
            node.children[letter] = TrieNode()   # create the missing node
            created += 1
        node = node.children[letter]             # move one level down
    node.is_end = True                           # a word ends here
    return created

root = TrieNode()
for word in ["car", "cat", "cart"]:
    print(word, "-> new nodes:", insert(root, word))
```

Output:

```
car -> new nodes: 3
cat -> new nodes: 1
cart -> new nodes: 1
```

`"cat"` reuses `c` and `a` and creates only `t`. `"cart"` reuses `c`, `a` and `r` and creates one `t`. The recursive function below prints the trie with one level of indentation per depth and `*` where a word ends:

```python
def show(node, depth=0):
    for letter, child in node.children.items():
        print("  " * depth + letter + (" *" if child.is_end else ""))
        show(child, depth + 1)

show(root)
```

Output:

```
c
  a
    r *
      t *
    t *
```

Inserting a word of length L takes **O(L) time**: one dictionary lookup per character, each O(1) on average. It allocates at most L new nodes, which happens when the word shares no prefix with any stored word.

---

## 4. Searching for Words and Prefixes

A **word search** and a **prefix test** both start by following the characters of the query from the root. If a character has no matching child, no stored word begins with the query, and both answers are `False`. The helper `find` returns the node at the end of the walk, or `None`.

![Three walks in the trie of car, cat and cart. search car: the walk reaches r, which has a green ring, so the answer is True. search ca: the walk reaches a, but no word ends there, so the answer is False, although starts_with ca is True. search cap: a has no child p, so the walk fails and both answers are False.](images/trie-search.svg)

- `search(word)` is `True` only if the walk succeeds **and** the last node has `is_end` set.
- `starts_with(prefix)` is `True` if the walk succeeds.

```python
def find(root, text):
    node = root
    for letter in text:
        node = node.children.get(letter)   # None if there is no such link
        if node is None:
            return None
    return node

def search(root, word):
    node = find(root, word)
    return node is not None and node.is_end

def starts_with(root, prefix):
    return find(root, prefix) is not None

print(search(root, "car"), search(root, "ca"), search(root, "cap"))
print(starts_with(root, "ca"), starts_with(root, "cap"))
```

Output:

```
True False False
True False
```

`search(root, "ca")` returns `False` because the walk succeeds but no stored word ends at that node. `"cap"` fails at the third character. Both operations take **O(L) time and O(1) extra space** for a query of length L, independent of the number of words in the trie.

---

## 5. Autocomplete

![The trie of car, card, care, careful, cart, cat, dog and dot, drawn from left to right. Typing car walks the yellow path c, a, r. A depth-first search below r collects every green-ringed word in alphabetical order: car, card, care, careful, cart. The branches for cat and for dog and dot are never visited.](images/autocomplete.svg)

**Autocomplete** returns the stored words that start with a prefix. It has two phases: walk down to the prefix node in O(P), then run a depth-first search (Topic 12) over the branch below it, building the word along the path and recording it at every node where `is_end` is set. Visiting children in sorted order returns the words in alphabetical order, and a `limit` stops the search once enough suggestions are found, since a search box displays only a few.

```python
def autocomplete(root, prefix, limit=None):
    start = find(root, prefix)
    results = []

    def collect(node, path):
        if limit is not None and len(results) == limit:
            return                              # enough suggestions: stop
        if node.is_end:
            results.append(path)
        for letter in sorted(node.children):
            collect(node.children[letter], path + letter)

    if start is not None:
        collect(start, prefix)
    return results

catalogue = TrieNode()
for word in ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]:
    insert(catalogue, word)
print(autocomplete(catalogue, "car"))
print(autocomplete(catalogue, "car", limit=3))
print(autocomplete(catalogue, "do"))
print(autocomplete(catalogue, "x"))
```

Output:

```
['car', 'card', 'care', 'careful', 'cart']
['car', 'card', 'care']
['dog', 'dot']
[]
```

The cost is O(P) to reach the prefix node, plus O(K) for the K nodes in the branch below it, plus the length of each result string as it is built. Words outside that branch are never visited. Production autocomplete systems also store a popularity score with each word and return the highest-scoring matches first, often selected with a heap (Topic 11).

### Counting words with a prefix

Counting the words with a prefix by collecting them and calling `len()` visits the entire branch. A faster design stores a **pass-through count** in every node: the number of stored words whose path goes through it. Insertion increments the count on each node of the path, and the query becomes a walk to the prefix node followed by one read, in O(P) time.

![The same trie with a count on every node: how many words pass through it. The c node and the a node below it have count 6, so 6 words start with ca. The r node has 5, the e node 2, and the d node of dog and dot has 2. Answering count_prefix is a walk to the node and one read.](images/prefix-count.svg)

```python
class CountingNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0                          # words whose path passes through this node

def insert_counted(root, word):
    node = root
    for letter in word:
        node = node.children.setdefault(letter, CountingNode())
        node.count += 1                         # one more word uses this node
    node.is_end = True

def count_prefix(root, prefix):
    node = find(root, prefix)                   # find works on any node with .children
    return node.count if node is not None else 0

counts = CountingNode()
for word in ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]:
    insert_counted(counts, word)
print(count_prefix(counts, "ca"), count_prefix(counts, "care"), count_prefix(counts, "d"), count_prefix(counts, "z"))
```

Output:

```
6 2 2 0
```

`setdefault(letter, CountingNode())` returns the existing child if there is one; otherwise it stores the new node and returns it. This version assumes each word is inserted only once: inserting a duplicate would increment the counts a second time.

---

## 6. Deleting a Word

![Three frames of a trie with car, cart and cat. Before: 6 nodes, with green rings at r, the t of cart and the t of cat. Delete car: the r node only loses its ring, because cart still needs it; still 6 nodes. Delete cart: its t node is removed, and then r, which now has no children and no ring; 4 nodes are left.](images/trie-delete.svg)

**Deletion** removes a word without breaking any other word, which means a node may be removed only if no other stored word uses it. The algorithm walks down to the word's last node and clears its `is_end` flag. Then, on the way back up, it removes a node only if that node has no children and no word ends there. Recursion provides the "way back up": each call returns to its parent whether its node can be removed.

```python
def delete(node, word, index=0):
    """Remove word below node. Return True if node is now unused and its parent can drop it."""
    if index == len(word):
        if not node.is_end:
            return False                        # the word was never stored
        node.is_end = False
        return not node.children
    child = node.children.get(word[index])
    if child is None:
        return False                            # the word was never stored
    if delete(child, word, index + 1):
        del node.children[word[index]]          # remove the unused branch
        return not node.children and not node.is_end
    return False

def count_nodes(node):
    return 1 + sum(count_nodes(child) for child in node.children.values())

trie = TrieNode()
for word in ["car", "cart", "cat"]:
    insert(trie, word)
print("nodes:", count_nodes(trie))
delete(trie, "car")
print("after deleting car:", count_nodes(trie), search(trie, "car"), search(trie, "cart"))
delete(trie, "cart")
print("after deleting cart:", count_nodes(trie), search(trie, "cat"))
```

Output:

```
nodes: 6
after deleting car: 6 False True
after deleting cart: 4 True
```

Printing the trie shows what remains:

```python
show(trie)
```

Output:

```
c
  a
    t *
```

Deleting `"car"` only cleared a flag, because `"cart"` still uses the `r` node. Deleting `"cart"` removed its `t` node, then `r`, which no longer ended a word and had no children. Four nodes remain: the root, `c`, `a` and `t`. Deletion takes O(L) time and O(L) space for the recursion stack.

---

## 7. The Space Cost of a Trie

The **space cost** of a trie is measured in nodes. Each node corresponds to one distinct prefix of the stored words, so the number of nodes is at most the total number of characters C across all words. Shared prefixes are stored once, so the real count is often much lower.

![On the left, the five words inter, internal, internet, interview and interval written out in full: 38 letters. On the right, their trie: the shared start i, n, t, e, r is stored once, then it splits into the endings. The trie has only 16 nodes.](images/trie-space.svg)

```python
words = ["inter", "internal", "internet", "interview", "interval"]
tree = TrieNode()
for word in words:
    insert(tree, word)
print("letters in the words:", sum(len(word) for word in words))
print("trie nodes, not counting the root:", count_nodes(tree) - 1)
```

Output:

```
letters in the words: 38
trie nodes, not counting the root: 16
```

The worst case is O(C) nodes, reached when no two words share a first character; for N words of average length L, C = N x L. The memory per node depends on how children are stored. With a dictionary, each node holds only the children it uses, so total space is O(C). With a fixed array of one slot per character of an alphabet of size A (A = 26 for lowercase letters), every node reserves A slots, so total space is O(C x A) in the worst case.

The constant factor matters in Python. Each node is an object with its own dictionary, roughly a hundred bytes or more, while a character in a string costs about one byte. A trie of a few thousand words is not a problem. For millions of words, production systems use compressed tries (radix trees), in which a chain of single-child nodes such as `i`, `n`, `t`, `e`, `r` is stored as one node labelled `"inter"`.

---

## 8. Longest Common Prefix and Wildcard Search

The **longest common prefix** of a list of strings is the longest prefix that every string shares. With the strings in a trie, it is the path from the root that continues while the current node has exactly one child and no word ends there.

![The trie of flower, flow and flight. Walking from the root, f has one child and l has one child, but below l the path forks into o and i, so the walk stops there. The longest common prefix is fl.](images/lcp.svg)

```python
def longest_common_prefix(words):
    root = TrieNode()
    for word in words:
        insert(root, word)
    node = root
    prefix = ""
    while len(node.children) == 1 and not node.is_end:
        letter = next(iter(node.children))      # the only child
        prefix += letter
        node = node.children[letter]
    return prefix

print(repr(longest_common_prefix(["flower", "flow", "flight"])))
print(repr(longest_common_prefix(["interview", "internet", "interval"])))
print(repr(longest_common_prefix(["dog", "car"])))
print(repr(longest_common_prefix(["cart", "car"])))
```

Output:

```
'fl'
'inter'
''
'car'
```

In the last case the `not node.is_end` condition stops the walk at `"car"`: a stored word ends there, so the common prefix cannot be longer. Building the trie costs O(C) for C characters in total. For a single query, comparing the strings character by character has the same complexity and uses no extra structure; the trie is worth building when many prefix queries run against the same set of strings.

### Wildcard search

A **wildcard search** matches a pattern in which `.` stands for any single character: `.ad` matches `bad`, `dad` and `mad`. In a trie, a literal character follows one child, and a `.` tries **every** child. The result is a depth-first search that branches only at the wildcard positions. Word games, crossword solvers and pattern filters in search tools use this technique.

![Matching the pattern dot a d in the trie of bad, bed, dad, mad and pad. The dot can be any letter, so the search may try every child of the root. It tries b first, then the fixed letters a and d, and reaches the end of bad: True. Because any() stops at the first match, the d, m and p branches are never tried.](images/wildcard.svg)

```python
def match(node, pattern, index=0):
    if index == len(pattern):
        return node.is_end
    letter = pattern[index]
    if letter == ".":
        return any(match(child, pattern, index + 1) for child in node.children.values())
    child = node.children.get(letter)
    return child is not None and match(child, pattern, index + 1)

dictionary = TrieNode()
for word in ["bad", "dad", "mad", "pad", "bed"]:
    insert(dictionary, word)
for pattern in [".ad", "b.d", "b..", "...", "c..", "ba"]:
    print(pattern, match(dictionary, pattern))
```

Output:

```
.ad True
b.d True
b.. True
... True
c.. False
ba False
```

A pattern without wildcards costs O(L). Each `.` can multiply the number of paths explored by up to A, the alphabet size, so the worst case for d wildcards is O(A^d x L), and never more than the number of nodes in the trie. `any()` stops at the first branch that matches, so a successful search often explores far less.

---

## 9. Union-Find: Groups That Merge

![Four frames of a union-find over the items 0 to 5. Start: each item is the root of its own set, and the parent list is 0, 1, 2, 3, 4, 5. union(0, 1): item 0 now points to 1, so parent of 0 becomes 1. union(2, 3): parent of 2 becomes 3. union(1, 3): the root of 1, which is 1, is linked under the root of 3, which is 3, so parent of 1 becomes 3. Item 3 is now the root of a set of four items, and only one entry of the list changes in each union.](images/uf-forest.svg)

**Union-find** maintains a collection of disjoint sets over the items `0` to `n - 1` and supports two operations: `find(item)` returns the representative (root) of the item's set, and `union(first, second)` merges the two sets that contain the items. A typical use is record deduplication: when two customer records share an email address or phone number, they are merged into one customer, and at any point you can ask whether two records belong to the same customer.

Each set is stored as a tree. Every item has a **parent**; the item at the top is the **root**, and it is its own parent. Two items are in the same set exactly when they have the same root. The whole forest fits in one list, the **parent array**, where `parent[i]` is the parent of item `i`.

- `find(item)`: follow parent links from `item` until reaching an item that is its own parent.
- `union(first, second)`: find both roots. If they differ, make one root the parent of the other, which merges the two trees.

```python
# Six customer records, numbered 0 to 5. Each pair below shares an email
# address or a phone number, so the two records belong to the same customer.
matches = [(0, 1), (2, 3), (1, 3)]
parent = list(range(6))                   # every record starts as its own root

def find_simple(parent, item):
    while parent[item] != item:
        item = parent[item]
    return item

def union_simple(parent, first, second):
    parent[find_simple(parent, first)] = find_simple(parent, second)

for first, second in matches:
    union_simple(parent, first, second)
print(parent)
print([find_simple(parent, i) for i in range(6)])
print("records 0 and 2 same customer?", find_simple(parent, 0) == find_simple(parent, 2))
print("records 0 and 4 same customer?", find_simple(parent, 0) == find_simple(parent, 4))
```

Output:

```
[1, 3, 3, 3, 4, 5]
[3, 3, 3, 3, 4, 5]
records 0 and 2 same customer? True
records 0 and 4 same customer? False
```

Read the parent array as links: 0 points to 1, 1 to 3, 2 to 3, and 3 to itself. Item 3 is therefore the root of a set of four records, and records 4 and 5 are each a set of one. Merging two sets of any size changes exactly **one** entry of the list.

This basic version has a weakness: a sequence of unions can build a long chain, and `find` then walks the whole chain, O(n) per call in the worst case. The next two sections add the two optimisations that remove this cost.

---

## 10. Find with Path Compression

![Before: a chain where 5 points to 4, 4 to 3, down to 0, the root; find of 5 walks 5 steps up. After find of 5 with path compression, every item on the path points straight at 0, so the chain becomes a star and the parent list changes from 0, 0, 1, 2, 3, 4 to all zeros.](images/path-compression.svg)

**Path compression** is an optimisation of `find`: after locating the root, it sets the parent of every item on the path it walked directly to that root. The current call does the same amount of work, but every later `find` on those items takes one step.

```python
def find_root(parent, item):
    root = item
    while parent[root] != root:             # pass 1: walk up to the root
        root = parent[root]
    while parent[item] != root:             # pass 2: point every item on the path at it
        next_item = parent[item]
        parent[item] = root
        item = next_item
    return root

chain = [0, 0, 1, 2, 3, 4]                  # 5 -> 4 -> 3 -> 2 -> 1 -> 0
print("before:", chain)
print("find_root(5) =", find_root(chain, 5))
print("after: ", chain)
```

Output:

```
before: [0, 0, 1, 2, 3, 4]
find_root(5) = 0
after:  [0, 0, 0, 0, 0, 0]
```

One `find` of five steps turned the chain into a star in which every item points directly at 0. A shorter recursive version is common in references: `if parent[item] != item: parent[item] = find_root(parent, parent[item])`, then `return parent[item]`. It performs the same work, but on a long chain it can exceed Python's recursion limit, so the two-pass loop is safer.

Path compression on its own gives O(log n) amortised time per operation.

---

## 11. Union by Size

![Two groups: item 0 alone, size 1, and root 2 with children 3 and 4, size 3. Right: the small root 0 goes under the big root 2, and the tree stays 1 level deep. Wrong: the big root 2 goes under 0, and items 3 and 4 are now 2 steps from the root. Repeated, the wrong way builds long chains.](images/union-size.svg)

**Union by size** decides which root becomes the parent in a union: the root of the **smaller** set is attached under the root of the larger set, and a `size` list, valid at roots, records how many items each set contains. An item's depth increases by one only when its set is merged into a set at least as large, so its set at least doubles each time. As a result, no tree is ever deeper than log2(n), and `find` is O(log n) in the worst case even without path compression. **Union by rank** applies the same rule using an upper bound on tree height instead of size and gives the same guarantee.

Combining both optimisations gives the standard union-find class:

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n                       # every item starts in its own set

    def find(self, item):
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:      # path compression
            next_item = self.parent[item]
            self.parent[item] = root
            item = next_item
        return root

    def union(self, first, second):
        root_a, root_b = self.find(first), self.find(second)
        if root_a == root_b:
            return False                      # already in the same set
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a   # make root_a the root of the larger set
        self.parent[root_b] = root_a          # smaller set goes under the larger one
        self.size[root_a] += self.size[root_b]
        self.groups -= 1
        return True

uf = UnionFind(6)
uf.union(0, 1)
uf.union(2, 3)
uf.union(2, 4)
uf.union(1, 4)                                # a set of 2 meets a set of 3
print(uf.parent, "groups:", uf.groups)
print("size of item 1's set:", uf.size[uf.find(1)])
print(uf.parent)
```

Output:

```
[2, 0, 2, 2, 2, 5] groups: 2
size of item 1's set: 5
[2, 2, 2, 2, 2, 5]
```

In the last union, the set containing item 1 (root 0, size 2) is smaller than the set containing item 4 (root 2, size 3), so root 0 goes under root 2. Item 1 is then two links from the root. The call `find(1)` in the second print compresses that path, so the last print shows item 1 pointing directly at 2.

The effect of the size rule shows clearly in a worst-case sequence. The code below joins 1,000 items one after another, first with `union_simple` from Section 9, then with the class, and measures the longest path to a root:

```python
def depth(parent, item):
    steps = 0
    while parent[item] != item:
        item = parent[item]
        steps += 1
    return steps

simple_parent = list(range(1000))
for i in range(999):
    union_simple(simple_parent, i, i + 1)
by_size = UnionFind(1000)
for i in range(999):
    by_size.union(i, i + 1)
print("simple:", depth(simple_parent, 0), " by size:", max(depth(by_size.parent, item) for item in range(1000)))
```

Output:

```
simple: 999  by size: 1
```

The basic version built a chain of 999 links, so its next `find(0)` would take 999 steps. With union by size, each new single item was attached directly under the root of the large set.

---

## 12. Counting Connected Groups

The number of **connected components** of a graph can be maintained incrementally with union-find. Start with n components, one per vertex; every `union` that returns `True` merges two components and reduces the count by one, and a `union` that returns `False` means the two vertices were already connected. BFS from Topic 12 would have to traverse the graph again after each new edge, whereas union-find updates the count in nearly constant time per edge.

![Seven computers, numbered 0 to 6, connected by cables that arrive one at a time. Cables 1 and 2 join 0, 1 and 2. Cables 3, 4 and 5 join 3, 4, 5 and 6. The number of groups goes 7, 6, 5, 4, 3, 2. Cable 6, from 2 to 0, connects two computers that are already in the same group, so the count stays at 2 and the cable closes a cycle.](images/uf-count.svg)

The example below tracks how many separate networks exist in an office of seven computers as cables are connected:

```python
cables = [(0, 1), (1, 2), (3, 4), (5, 6), (4, 5), (2, 0)]
net = UnionFind(7)
for first, second in cables:
    joined = net.union(first, second)
    status = "joined" if joined else "already connected"
    print(f"cable {first}-{second}: {status}, {net.groups} groups")
```

Output:

```
cable 0-1: joined, 6 groups
cable 1-2: joined, 5 groups
cable 3-4: joined, 4 groups
cable 5-6: joined, 3 groups
cable 4-5: joined, 2 groups
cable 2-0: already connected, 2 groups
```

For n vertices and E edges the total cost is O(n + E x alpha(n)), where alpha(n) is the inverse Ackermann function described in Section 15; in practice this is linear. Union-find is the right choice when edges arrive over time and connectivity is queried in between, for example as accounts are linked in a social network or as devices join a network.

---

## 13. Cycles and the Redundant Connection

An edge closes a **cycle** in an undirected graph exactly when its two endpoints are already connected. Union-find detects this as it processes the edges in order: if both endpoints of an edge already have the same root, `union` returns `False`, and that edge creates a cycle. In Section 12, cable 2-0 is such an edge, because 0, 1 and 2 were already connected through 0-1 and 1-2.

![The edges 1-2, 2-3, 3-4, 1-4 and 1-5, processed in order. After 1-2 the group is 1 and 2; after 2-3 it is 1, 2, 3; after 3-4 it is 1 to 4. For edge 1-4, find 1 and find 4 give the same root, so 1-4 is the redundant connection that closes the loop. Edge 1-5 is never needed for the answer.](images/redundant.svg)

The standard problem "Redundant Connection" gives a graph that was a tree before one extra edge was added, and asks for an edge whose removal turns it back into a tree. Processing the edges in order, the answer is the first edge whose endpoints are already connected.

```python
def redundant_connection(edges):
    largest = max(max(edge) for edge in edges)
    uf = UnionFind(largest + 1)               # vertices are numbered from 1
    for first, second in edges:
        if not uf.union(first, second):
            return [first, second]            # both endpoints already in one set
    return []

print(redundant_connection([[1, 2], [1, 3], [2, 3]]))
print(redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]))
print(redundant_connection([[1, 2], [2, 3]]))
```

Output:

```
[2, 3]
[1, 4]
[]
```

Time O(E x alpha(V)), space O(V). DFS from Topic 12 can also detect a cycle, but union-find processes the edges in their given order, so it identifies **which** edge closed the cycle. This method applies to undirected graphs only; for directed graphs, use the three-colour DFS from Topic 12.

---

## 14. Kruskal's Minimum Spanning Tree

A **minimum spanning tree (MST)** of a connected, weighted, undirected graph is a set of V - 1 edges that connects every vertex without a cycle and has the lowest possible total weight. MSTs are used to design networks at minimum cost: laying cable, pipes or roads so that every site is reachable, directly or through others.

![Five sites, HQ, Lab, Shop, Depot and Cafe, with seven possible cable routes and their costs. Kruskal's algorithm takes the cheapest first: HQ-Shop 1, Lab-Shop 2, Shop-Cafe 3. It skips HQ-Lab 4, because HQ and Lab are already connected through Shop. It takes Lab-Depot 5, and with 4 cables for 5 sites it stops. Total cost 11; the routes costing 6 and 8 are never used.](images/kruskal.svg)

**Kruskal's algorithm** is a greedy algorithm (Topic 14):

1. Sort all edges by weight, lowest first.
2. Process the edges in that order. If the two endpoints are already connected, skip the edge, because it would create a cycle. Otherwise, add it to the tree and `union` its endpoints.
3. Stop when the tree has V - 1 edges.

Union-find performs the "already connected?" test in step 2. The example connects five company sites with cable at the lowest total cost:

```python
sites = ["HQ", "Lab", "Shop", "Depot", "Cafe"]
routes = [(4, "HQ", "Lab"), (1, "HQ", "Shop"), (2, "Lab", "Shop"), (5, "Lab", "Depot"),
          (8, "Shop", "Depot"), (3, "Shop", "Cafe"), (6, "Depot", "Cafe")]

def kruskal(names, edges):
    index_of = {name: i for i, name in enumerate(names)}
    uf = UnionFind(len(names))
    chosen, total = [], 0
    for cost, first, second in sorted(edges):    # lowest cost first
        if uf.union(index_of[first], index_of[second]):
            chosen.append((first, second, cost))
            total += cost
            print(f"take {first}-{second} ({cost})")
            if len(chosen) == len(names) - 1:
                break                            # V - 1 edges: every site is connected
        else:
            print(f"skip {first}-{second} ({cost}): would make a loop")
    return chosen, total

network, total_cost = kruskal(sites, routes)
print("total cost:", total_cost)
```

Output:

```
take HQ-Shop (1)
take Lab-Shop (2)
take Shop-Cafe (3)
skip HQ-Lab (4): would make a loop
take Lab-Depot (5)
total cost: 11
```

HQ-Lab was skipped because HQ and Lab were already connected through Shop. After Lab-Depot, all five sites are connected by four cables, so the remaining two routes are never examined. Sorting dominates the cost: **O(E log E)** time, which equals O(E log V) because E is at most V^2, and O(V + E) space.

A minimum spanning tree is different from Dijkstra's shortest paths (Topic 12). The MST minimises the **total** weight of the network, not the distance from one vertex to another; the path between two sites in the MST is not necessarily the shortest path between them.

---

## 15. Big O of Tries and Union-Find

The cost of a trie operation depends on the length of the string, not on the number of strings stored. The cost of a union-find operation depends on the depth of its trees, and the two optimisations from Sections 10 and 11 keep the trees almost flat.

![Eight items joined three ways. With no optimisation they can form a chain 7 links deep. With union by size the tree is at most 3 deep, log2 of 8. With path compression as well, each find flattens the path it walks until almost every item points directly at the root, so each operation costs nearly constant amortised time.](images/uf-heights.svg)

| Operation | Time | Space |
|---|---|---|
| Trie insert, search, starts with (string of length L) | O(L) | O(L) new nodes per insert in the worst case |
| Autocomplete below a prefix of length P | O(P + K), K = nodes in the branch below the prefix | O(length of the longest word) for the recursion |
| Count words with a prefix (counts stored in nodes) | O(P) | one extra integer per node |
| Build a trie of N words with C characters in total (C = N x L) | O(C) | O(C) nodes; O(C x A) with a fixed array of A slots per node |
| Union-find `find` and `union` with path compression and union by size | O(alpha(n)) amortised | O(n) for the parent and size lists |
| Union-find with union by size only | O(log n) worst case | O(n) |
| Union-find with no optimisation | O(n) worst case | O(n) |
| Count components or find the redundant edge from E edges | O(n + E x alpha(n)) | O(n) |
| Kruskal's minimum spanning tree | O(E log E) for the sort | O(V + E) |

**alpha(n)**, written α(n) in textbooks, is the **inverse Ackermann function**. It grows so slowly that it is at most 4 for any n that could fit in a computer's memory. With both optimisations, any sequence of m operations on n items takes O(m x alpha(n)) time in total, so each operation is constant time for all practical purposes. "Amortised" means the bound holds on average over the sequence, as in Topic 1: an individual `find` can still take several steps, but it flattens the path it walks, which makes later calls cheaper.

### Choosing the right tool

Several of these problems can be solved with more than one structure. Choose the one whose operations match the question being asked.

![A decision chart. If the question is about the start of words, use a trie. If not, and it only asks whether an exact item is present, use a set. If not, and groups only ever merge, use union-find. Otherwise, when you need the path, the distance or links that can be removed, use BFS or DFS from Topic 12.](images/choose-tool.svg)

| The question asks | Use | Why |
|---|---|---|
| Is this exact string in the collection? | set | O(L) on average, no extra structure |
| Which strings start with these characters? How many? | trie | one walk down the prefix, other strings are never examined |
| Search with wildcards, or many words over one grid | trie | branches only where needed, and shares common prefixes |
| Are a and b in the same group, while links keep arriving? | union-find | each new link costs O(alpha(n)) amortised |
| How many groups are there after each new link? | union-find | keep a counter and subtract 1 per successful union |
| Which edge closes a cycle? Cheapest network linking every vertex? | union-find, Kruskal | the "already connected" test |
| Fewest steps from a to b, or the path itself? | BFS (Topic 12) | union-find records groups, not routes |
| Groups in a fixed graph, computed once | BFS or DFS (Topic 12) | same O(V + E) cost, no extra structure |
| Links can also be removed | BFS or DFS | union-find cannot split a set |

---

## 16. Tries and Union-Find in Real Software

| Software | What it does | Structure |
|---|---|---|
| Search boxes and mobile keyboards | suggest completions as the user types | a trie with a popularity score per word |
| Spell checkers | find valid words within a few edits of a misspelling | a trie, searched while allowing a limited number of edits |
| Internet routers | match a destination address to the longest known prefix, such as `192.168.` | a binary trie over address bits |
| Phone contacts and call routing | find contacts or routes by their leading digits | a trie of digits |
| Social networks | determine whether users are in the same community as connections form | union-find |
| Image processing ("select by colour", connected-component labelling) | merge neighbouring pixels of similar colour into regions | union-find over the pixel grid |
| Network design | the cheapest set of cables or pipes that connects every site | Kruskal's algorithm with union-find |
| Compilers and type checkers (type inference) | merge type variables that must be equal | union-find |

In summary: a trie answers questions about **the prefix of a string**, and union-find answers questions about **which group an item belongs to** while groups keep merging.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `return find(root, word) is not None` as a word search | wrong answer: `search("ca")` is `True` | a prefix is treated as a whole word | also check `node.is_end` |
| `node = node.children[letter]` when the character is missing | `KeyError: 'p'` | the link does not exist | `node.children.get(letter)` and check for `None` |
| `class TrieNode: children = {}` | every node shares one dictionary, so all words mix together | a class attribute is shared by all instances | create `self.children = {}` inside `__init__` |
| Deleting by removing every node on the word's path | other words disappear: deleting `car` breaks `cart` | some nodes are shared with other words | remove only nodes with no children and no `is_end` |
| `parent[first] = second` as the union | wrong groups | `first` and `second` may not be roots, so a set is split | `parent[find(first)] = find(second)` |
| `if parent[first] == parent[second]:` to test the same group | wrong answer | two items can have different parents and the same root | compare `find(first) == find(second)` |
| `UnionFind(n)` with vertices numbered `1` to `n` | `IndexError: list index out of range` | the list has indexes `0` to `n - 1` only | `UnionFind(n + 1)` |
| Recursive `find` on a chain of 10,000 items | `RecursionError: maximum recursion depth exceeded` | the first `find` recurses down the whole chain | use the loop version, or union by size so trees stay shallow |
| Kruskal without sorting the edges | a spanning tree, but not a minimum one | the greedy rule requires the lowest-weight edge first | `for cost, first, second in sorted(edges):` |

---

## Summary

```python
class TrieNode:
    def __init__(self):
        self.children = {}                  # character -> TrieNode
        self.is_end = False


def insert(root, word):                     # O(L)
    node = root
    for letter in word:
        node = node.children.setdefault(letter, TrieNode())
    node.is_end = True


def find(root, text):                       # O(L): walk down, None if a character is missing
    node = root
    for letter in text:
        node = node.children.get(letter)
        if node is None:
            return None
    return node
# search: node is not None and node.is_end
# starts_with: node is not None
# autocomplete: find the prefix node, then DFS below it collecting is_end words


class UnionFind:                            # O(alpha(n)) amortised per operation
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, item):                   # path compression
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:
            next_item = self.parent[item]
            self.parent[item] = root
            item = next_item
        return root

    def union(self, first, second):         # union by size; False if already in one set
        root_a, root_b = self.find(first), self.find(second)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.groups -= 1
        return True
# cycle or redundant edge: union returns False
# Kruskal: sorted edges + union, stop at V - 1 edges
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A trie holds 1,000,000 words. What is the cost of `starts_with("pro")`, and why does the number of words not matter?

**2.** The words `"car"` and `"cart"` are in a trie. Why does `TrieNode` need an `is_end` flag?

**3.** What is wrong with this union?

```python
def union(parent, first, second):
    parent[first] = second
```

**4.** After many unions without any optimisation, one `find` takes 50,000 steps. Which two changes make every operation nearly O(1), and what does each one do?

**5.** You are given a list of road edges with costs and must connect every town at the lowest total cost. Which algorithm do you use, what is its time complexity, and what role does union-find play in it?

<details>
<summary>Answers</summary>

1. Three steps, one per character of the prefix: O(P) for a prefix of length P. The walk follows only the `p`, `r`, `o` links and never examines words that start differently.
2. Without it, the node reached by `c`, `a`, `r` could be either a stored word or only part of `"cart"`. `is_end` marks where a stored word actually ends, so `search("car")` and `search("ca")` return the correct answers.
3. `first` and `second` may not be roots. Pointing `first` at `second` moves only `first` and the items below it out of their set, which can split a set in two. Find both roots first and link the roots: `parent[find(first)] = find(second)`.
4. Path compression: every item visited by `find` is pointed directly at the root, so later calls are short. Union by size (or rank): the smaller tree goes under the larger root, so no tree is deeper than log2(n). Together, each operation is O(alpha(n)) amortised, effectively constant.
5. Kruskal's algorithm: sort the edges by cost and take each one unless its two towns are already connected. It is O(E log E) because of the sort. Union-find answers "already connected?" with `find` and merges the towns with `union`, both in O(alpha(n)) amortised time.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
