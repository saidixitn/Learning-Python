# Topic 15: Tries and Union-Find

Type "ca" into a shop's search box and it suggests "cable", "camera" and "car charger" at once. It does not scan every product name. It walks down a tree of letters called a **trie**, where all words that start with "ca" share one branch.

The second structure, **union-find**, keeps track of groups that merge. At a party, when two guests meet, their friend groups join. Union-find answers "are these two people in the same group?" almost instantly. Both structures are short to write and turn slow searches into very fast ones.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Explain why a trie answers prefix questions faster than a list or a set of words
- Build a trie from `TrieNode` objects with a `children` dictionary and an `is_end` flag
- Insert, search for whole words and check prefixes, and draw each step
- Collect every word under a prefix for autocomplete, and count words with a prefix
- Delete a word from a trie without breaking other words
- State the space cost of a trie and find the longest common prefix of a list of words
- Store groups as a parent array and draw it as a forest of small trees
- Write `find` with path compression and `union` by size, and explain why both matter
- Count connected groups, detect a cycle and find the redundant connection with union-find
- Build a minimum spanning tree with Kruskal's algorithm
- Choose between a trie, a set, union-find and BFS for a given problem

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Trie** | A tree that stores words letter by letter, so words with the same start share a branch; say "try" | the words behind a search box |
| **Prefix** | The first letters of a word | `"ca"` is a prefix of `"cat"` |
| **TrieNode** | One node of a trie: a dictionary of children and a flag | `node.children["a"]` |
| **Children** | A dictionary from a letter to the next node | `{"r": <node>, "t": <node>}` |
| **`is_end`** | A flag that is `True` when a whole word ends at this node | the node after `c`, `a`, `t` |
| **Autocomplete** | Suggesting whole words that start with what was typed | `"ca"` suggests `"car"`, `"cat"` |
| **Longest common prefix** | The longest start shared by every word in a list | `"fl"` for `flower`, `flow`, `flight` |
| **Union-find** | A structure that keeps items in groups and can merge two groups or name an item's group; also called **disjoint set union (DSU)** | friend groups at a party |
| **Disjoint sets** | Groups that share no items | `{Asha, Ben}` and `{Dev}` |
| **Parent array** | A list where `parent[i]` is the item that `i` points to; a root points to itself | `parent = [0, 0, 1]` |
| **Root (leader)** | The item at the top of a group's tree; it names the group | `find(2) == 0` |
| **`find`** | Follow parents up to the root | which group is Ben in? |
| **`union`** | Join two groups by pointing one root at the other | Asha meets Dev |
| **Path compression** | During `find`, point every item on the path straight at the root | a chain becomes a star |
| **Union by size** | Always attach the smaller group under the bigger one, to keep trees short | a group of 2 joins a group of 5 |
| **Union by rank** | Like union by size, but compares an estimate of each tree's height instead of its size | the shorter tree goes under the taller one |
| **Inverse Ackermann function, a(n)** | A function that grows so slowly it is at most 4 for any realistic n; the cost of one union-find operation with both fixes | "amortized O(a(n))" |
| **Spanning tree** | A set of edges that connects every vertex with no cycle; it has V - 1 edges | cables reaching every office |
| **Minimum spanning tree (MST)** | The spanning tree with the lowest total edge weight | the cheapest cable network |
| **Kruskal's algorithm** | Build an MST by taking the cheapest edges first and skipping any that would make a cycle | sort cables by cost |

Terms used from earlier topics: Big O and amortized time (Topic 1); dictionary and set (Topic 3); recursion (Topic 7); sorting (Topic 8); trees and the root (Topic 10); graphs, edges, cycles and connected components (Topic 12).

## Recall

1. What is the cost of `word in my_set` and of `word.startswith(prefix)`?
2. In Topic 12, how did you count the connected components of a graph?
3. In a tree, what is the root, and how many edges does a tree with V nodes have?

<details>
<summary>Answers</summary>

1. `word in my_set` is O(L) on average, where L is the length of the word: Python hashes the word once, then jumps to its slot. `startswith` is O(length of the prefix) (Topics 1 and 3).
2. Loop over every vertex. Each vertex not yet seen starts a new DFS or BFS, which marks its whole group. The number of searches started is the number of components (Topic 12).
3. The root is the one node with no parent, at the top. A tree with V nodes has exactly V - 1 edges (Topic 10).

</details>

---

## 1. Why a Trie

A phone keyboard suggests words while you type. After every key it must answer one question: **which words start with these letters?**

![On the left, a phone search box with car typed, suggesting car, card and care. On the right, two ways to find the words starting with car. A list checks all 8 words, one by one, every time a key is pressed. A trie walks just three letters, c, a, r, and every word below that node is an answer; the branches for cat and for dog and dot are never touched.](images/why-trie.svg)

A **list** must be scanned from start to end, checking `startswith` on every word. With 100,000 words, that is 100,000 checks after every key press.

A **set** answers "is this exact word here?" quickly, but it cannot help with prefixes. The hash of `"car"` has nothing to do with the hash of `"ca"`, so you would still check every word.

```python
words = ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]
prefix = "car"

checks = 0
matches = []
for word in words:                    # the list way: look at every word
    checks += 1
    if word.startswith(prefix):
        matches.append(word)
print(matches, "after", checks, "checks")

word_set = set(words)
print("car" in word_set, "ca" in word_set)   # exact words only
```

Output:

```
['car', 'card', 'care', 'careful', 'cart'] after 8 checks
True False
```

A **trie** stores words letter by letter in a tree. Every word starting with `ca` hangs below one shared path, `c` then `a`. To find the words starting with `"car"`, walk 3 steps down: `c`, `a`, `r`. Everything below that node is an answer. The cost depends only on the length of the prefix, not on how many words are stored.

---

## 2. The Trie Node

Every node in a trie has two fields:

![One TrieNode, the node for the prefix ca. Its children dictionary has two entries: the letter r points to the node for car, and the letter t points to the node for cat. Its is_end flag is False because ca is not a stored word. The car and cat nodes have is_end set to True, shown by a green ring.](images/trie-node.svg)

- `children`: a dictionary from a letter to the next node. The node for `"ca"` might have the children `"r"` and `"t"`.
- `is_end`: `True` if a whole word ends here. Without it you could not tell the word `"car"` from the start of `"cart"`.

The root node stands for the empty prefix and holds no letter. The letters sit on the links between a node and its children.

```python
class TrieNode:
    def __init__(self):
        self.children = {}            # letter -> TrieNode
        self.is_end = False           # does a word end here?

root = TrieNode()
print(root.children, root.is_end)
```

Output:

```
{} False
```

Some solutions use a list of 26 slots, one per letter. A dictionary is simpler, works for any character, and only stores the letters actually used.

---

## 3. Inserting Words

Start at the root and take one letter at a time. If the node already has a child for that letter, follow it: an earlier word shares this prefix. If not, create a new node. After the last letter, set `is_end = True`.

![Three frames of inserting into an empty trie. Insert car: three new nodes c, a, r, and r gets a green ring because a word ends there. Insert cat: c and a are reused, one new node t. Insert cart: c, a and r are reused, one new node t below r. New nodes are orange.](images/trie-insert.svg)

```python
def insert(root, word):
    node = root
    created = 0
    for letter in word:
        if letter not in node.children:
            node.children[letter] = TrieNode()   # a new branch
            created += 1
        node = node.children[letter]             # step down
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

`"cat"` reuses `c` and `a` and adds only `t`. `"cart"` reuses `c`, `a`, `r` and adds one `t`. This small recursive function prints the tree, with `*` where a word ends:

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

Inserting a word of length L takes **O(L) time**: one step per letter, and each dictionary lookup is O(1) on average. It needs O(L) extra space in the worst case, when no prefix is shared.

---

## 4. Searching for Words and Prefixes

Both questions start with the same walk down from the root. If a letter has no child, stop: nothing stored starts that way. The helper `find` returns the node at the end of the walk, or `None`.

![Three walks in the trie of car, cat and cart. search car: the walk reaches r, which has a green ring, so the answer is True. search ca: the walk reaches a, but no word ends there, so the answer is False, although starts_with ca is True. search cap: a has no child p, so the walk fails and both answers are False.](images/trie-search.svg)

- `search(word)` is true only if the walk succeeds **and** the last node has `is_end` set.
- `starts_with(prefix)` is true if the walk succeeds at all.

```python
def find(root, text):
    node = root
    for letter in text:
        node = node.children.get(letter)   # None if there is no such branch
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

`search(root, "ca")` is `False`: the walk succeeds, but no stored word ends at that node. `"cap"` fails at the third letter. Both operations take **O(L) time and O(1) space**, where L is the length of the text, however many words the trie holds.

---

## 5. Autocomplete

A search box shows full words. To get them, walk down to the prefix node, then run a depth-first search (Topic 12) below it. Build up the letters of the path as you go, and record the word at every node with `is_end`. Visiting children in sorted order gives the words in alphabetical order. A `limit` stops early, because a phone shows only a few suggestions.

![The trie of car, card, care, careful, cart, cat, dog and dot, drawn from left to right. Typing car walks the yellow path c, a, r. A depth-first search below r collects every green-ringed word in alphabetical order: car, card, care, careful, cart. The branches for cat and for dog and dot are never visited.](images/autocomplete.svg)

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

shop = TrieNode()
for word in ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]:
    insert(shop, word)
print(autocomplete(shop, "car"))
print(autocomplete(shop, "car", limit=3))
print(autocomplete(shop, "do"))
print(autocomplete(shop, "x"))
```

Output:

```
['car', 'card', 'care', 'careful', 'cart']
['car', 'card', 'care']
['dog', 'dot']
[]
```

The cost is O(P) to walk a prefix of length P, plus the size of the branch below it. Other words are never touched. Real keyboards also store a popularity score at each word's end and show the most popular first, often with a heap (Topic 11).

### Counting words with a prefix

To count the words that start with `ca`, you could collect them and take `len()`, but that visits the whole branch. Faster: give every node a `count` of the words that pass through it, and add 1 to each node on the path during insert. The answer is then the `count` of the prefix node, in O(P) time.

![The same trie with a count on every node: how many words pass through it. The c node and the a node below it have count 6, so 6 words start with ca. The r node has 5, the e node 2, and the d node of dog and dot has 2. Answering count_prefix is a walk to the node and one read.](images/prefix-count.svg)

```python
class CountingNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0                          # words that pass through this node

def insert_counted(root, word):
    node = root
    for letter in word:
        node = node.children.setdefault(letter, CountingNode())
        node.count += 1                         # one more word goes this way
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

`setdefault(letter, CountingNode())` returns the existing child if there is one; otherwise it stores the new node and returns it. This version assumes each word is inserted only once.

---

## 6. Deleting a Word

Deleting has one rule: **never remove a node that another word still uses**. Walk down to the last letter and clear its `is_end`. Then, on the way back up, remove a node only if it has no children and no word ends there. Recursion handles "on the way back up": each call tells its parent whether its node can go.

![Three frames of a trie with car, cart and cat. Before: 6 nodes, with green rings at r, the t of cart and the t of cat. Delete car: the r node only loses its ring, because cart still needs it; still 6 nodes. Delete cart: its t node is removed, and then r, which now has no children and no ring; 4 nodes are left.](images/trie-delete.svg)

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
        del node.children[word[index]]          # remove the empty branch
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

Print the tree to see what is left:

```python
show(trie)
```

Output:

```
c
  a
    t *
```

Deleting `"car"` only cleared a flag, because `"cart"` still needed the `r` node. Deleting `"cart"` removed `t`, then `r`, which no longer ended a word and had no children. Four nodes remain: the root, `c`, `a`, `t`. Deletion takes O(L) time and O(L) space for the recursion.

---

## 7. The Space Cost of a Trie

A trie saves space when words share prefixes, because the shared part is stored once. In the worst case no two words share a first letter, and the trie needs one node per letter: **O(N x L)** nodes for N words of average length L.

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

There are fewer nodes than letters, but each node is a Python object with its own dictionary. That costs around a hundred bytes or more, while one letter in a string costs about one byte. A trie of a few thousand words is fine. For millions of words, real systems use compressed tries, where a chain of single children like `i`, `n`, `t`, `e`, `r` becomes one node labelled `"inter"`.

In short: O(L) time per operation, and O(total letters) space in the worst case.

---

## 8. Longest Common Prefix and Wildcard Search

The **longest common prefix** of a list of words is the longest start they all share. Build a trie of the words, then walk down from the root while the node has exactly one child and no word ends there. The letters on that walk are the answer.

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

In the last test the `not node.is_end` check stops the walk at `"car"`: a word ends there, so the prefix cannot be longer. Building the trie costs O(N x L). Comparing the words letter by letter works just as well for one question. The trie pays off when you ask many prefix questions about the same words.

### Wildcard search

A word game lets players search with `.` for "any letter": `.ad` matches `bad`, `dad` and `mad`. A trie handles this well. On a normal letter, follow that one child. On a dot, try **every** child. This is a DFS that branches only at the dots.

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

game = TrieNode()
for word in ["bad", "dad", "mad", "pad", "bed"]:
    insert(game, word)
for pattern in [".ad", "b.d", "b..", "...", "c..", "ba"]:
    print(pattern, match(game, pattern))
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

A pattern without dots costs O(L). Each dot can multiply the work by the number of children, so the worst case is O(26^d x L) for d dots. `any()` stops at the first branch that matches.

---

## 9. Union-Find: Groups That Merge

Now the second structure. At a party, every guest starts in a group of their own. When two guests meet, their groups merge. At any moment the host wants to know: are Asha and Dev in the same group?

![Four frames of the party. Start: six guests, each the root of their own group, and the parent list is 0 to 5. Asha meets Ben: Asha points to Ben, parent of 0 becomes 1. Chen meets Dev: parent of 2 becomes 3. Ben meets Dev: Ben's root, Ben, points to Dev's root, Dev, so parent of 1 becomes 3. Dev is now the root of a group of four.](images/uf-forest.svg)

**Union-find** stores each group as a small tree. Every item has a **parent**. The item at the top is the **root**, and it points to itself. The root names the group: two items are in the same group when they have the same root. All of it fits in one list, the **parent array**: `parent[i]` is the parent of item `i`.

- `find(item)`: follow parents up from `item` until you reach the root.
- `union(first, second)`: find both roots. If they differ, point one root at the other, and the two trees become one.

```python
guests = ["Asha", "Ben", "Chen", "Dev", "Eva", "Gus"]
parent = list(range(len(guests)))         # everyone is their own root

def find_simple(parent, item):
    while parent[item] != item:
        item = parent[item]
    return item

def union_simple(parent, first, second):
    parent[find_simple(parent, first)] = find_simple(parent, second)

union_simple(parent, 0, 1)                # Asha meets Ben
union_simple(parent, 2, 3)                # Chen meets Dev
union_simple(parent, 1, 3)                # Ben meets Dev: two groups merge
print(parent)
print([guests[find_simple(parent, i)] for i in range(len(guests))])
print("Asha and Chen together?", find_simple(parent, 0) == find_simple(parent, 2))
print("Asha and Eva together?", find_simple(parent, 0) == find_simple(parent, 4))
```

Output:

```
[1, 3, 3, 3, 4, 5]
['Dev', 'Dev', 'Dev', 'Dev', 'Eva', 'Gus']
Asha and Chen together? True
Asha and Eva together? False
```

Read the parent array as arrows: Asha points to Ben, Ben to Dev, Chen to Dev, and Dev to itself. So Dev is the root of a group of four. Eva and Gus are each a group of one. Merging two groups of any size changes just **one** entry of the list.

This simple version has a weakness. Unions can build a long chain, and then `find` walks the whole chain: O(n) per call. The next two sections fix this.

---

## 10. Find with Path Compression

The first fix is **path compression**. When `find` walks up to the root, it learns the root for every item on the path. So it points each of them **straight at the root**. The next `find` for any of them takes one step.

![Before: a chain where 5 points to 4, 4 to 3, down to 0, the root; find of 5 walks 5 steps up. After find of 5 with path compression, every item on the path points straight at 0, so the chain becomes a star and the parent list changes from 0, 0, 1, 2, 3, 4 to all zeros.](images/path-compression.svg)

```python
def find_root(parent, item):
    root = item
    while parent[root] != root:             # pass 1: walk up to the root
        root = parent[root]
    while parent[item] != root:             # pass 2: point everyone on the path at it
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

One `find` of 5 steps turned the chain into a star: every item now points straight at 0. A shorter recursive version also exists: `if parent[item] != item: parent[item] = find_root(parent, parent[item])`, then `return parent[item]`. It does the same work but can hit Python's recursion limit on a very long chain.

---

## 11. Union by Size

The second fix decides **which root goes under which**. Always attach the root of the **smaller** group under the root of the bigger one, and keep a `size` list to know which is bigger. A tree only gets one level deeper when its group at least doubles, so no tree is ever deeper than log2(n). Union by **rank** is the same idea, using an estimate of the height instead of the size.

![Two groups: item 0 alone, size 1, and root 2 with children 3 and 4, size 3. Right: the small root 0 goes under the big root 2, and the tree stays 1 level deep. Wrong: the big root 2 goes under 0, and items 3 and 4 are now 2 steps from the root. Repeated, the wrong way builds long chains.](images/union-size.svg)

Both fixes together give the full union-find class:

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n                       # every item starts alone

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
            return False                      # already in the same group
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a   # make root_a the bigger group
        self.parent[root_b] = root_a          # small group goes under big group
        self.size[root_a] += self.size[root_b]
        self.groups -= 1
        return True

uf = UnionFind(6)
uf.union(0, 1)
uf.union(2, 3)
uf.union(2, 4)
uf.union(1, 4)                                # a group of 2 meets a group of 3
print(uf.parent, "groups:", uf.groups)
print("size of item 1's group:", uf.size[uf.find(1)])
print(uf.parent)
```

Output:

```
[2, 0, 2, 2, 2, 5] groups: 2
size of item 1's group: 5
[2, 2, 2, 2, 2, 5]
```

In the last union, item 1's group (root 0, size 2) is smaller than item 4's group (root 2, size 3), so root 0 goes under root 2. Item 1 is then two steps from the root. The `find(1)` in the second print compressed that path, so the last print shows 1 pointing straight at 2.

To see why the size rule matters, join 1,000 items one after another, first with `union_simple` from Section 9, then with the class. Then measure the longest path to a root:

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

The simple version built a chain 999 steps long, so its next `find(0)` would take 999 steps. With union by size, each new item joined the big group's root directly.

---

## 12. Counting Connected Groups

An office has 7 computers. Cables are plugged in one at a time. After each cable, the team wants to know how many separate networks there are. BFS from Topic 12 would have to rerun over the whole graph after every cable. Union-find keeps a running count instead: start with `n` groups, and every successful union subtracts 1. A union that returns `False` means the two computers were already connected.

![Seven office computers, numbered 0 to 6, are joined by cables one at a time. Cables 1 and 2 join 0, 1 and 2. Cables 3, 4 and 5 join 3, 4, 5 and 6. The groups count goes 7, 6, 5, 4, 3, 2. Cable 6, from 2 to 0, joins two computers that are already connected, so the count stays at 2 and the cable closes a loop.](images/uf-count.svg)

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

For E cables and n computers the total cost is O(n + E x a(n)), where a(n) is the very slow function from Section 15. In practice this is linear. Union-find is the best choice when links keep arriving, such as friendships forming on a social app.

---

## 13. Cycles and the Redundant Connection

Look again at the last cable in Section 12. Computers 0, 1 and 2 were already joined through 0-1 and 1-2, so cable 2-0 closed a loop. This is how union-find **detects a cycle in an undirected graph**: process the edges one by one. If both ends of an edge already have the same root, that edge makes a cycle.

![The edges 1-2, 2-3, 3-4, 1-4 and 1-5, processed in order. After 1-2 the group is 1 and 2; after 2-3 it is 1, 2, 3; after 3-4 it is 1 to 4. For edge 1-4, find 1 and find 4 give the same root, so 1-4 is the redundant connection that closes the loop. Edge 1-5 is never needed for the answer.](images/redundant.svg)

A common problem, "Redundant Connection", gives a network that was a tree plus one extra edge. Find the edge you can remove to make it a tree again. It is the first edge whose ends are already connected.

```python
def redundant_connection(edges):
    largest = max(max(edge) for edge in edges)
    uf = UnionFind(largest + 1)               # vertices are numbered from 1
    for first, second in edges:
        if not uf.union(first, second):
            return [first, second]            # both ends already in one group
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

Time O(E x a(V)), space O(V). DFS from Topic 12 can also find a cycle, but union-find works while reading the edges in order, so it also tells you **which** edge closed the loop. This works for undirected graphs only. For directed graphs, use the three-colour DFS from Topic 12.

---

## 14. Kruskal's Minimum Spanning Tree

A company wants to connect five offices with network cable. Each possible route has a cost. Every office must be connected, directly or through others, for the lowest total cost. That is a **minimum spanning tree**: V - 1 edges, no cycle, smallest total weight.

![Five offices, HQ, Lab, Shop, Depot and Cafe, with seven possible cable routes and their costs. Kruskal's algorithm takes the cheapest first: HQ-Shop 1, Lab-Shop 2, Shop-Cafe 3. It skips HQ-Lab 4, because HQ and Lab are already connected through Shop. It takes Lab-Depot 5, and with 4 cables for 5 offices it stops. Total cost 11; routes costing 6 and 8 are never needed.](images/kruskal.svg)

**Kruskal's algorithm** is greedy (Topic 14):

1. Sort all possible cables by cost, cheapest first.
2. Take each cable in that order. If its two offices are already connected, skip it, because it would only make a loop. Otherwise, lay it and `union` the two offices.
3. Stop when V - 1 cables are laid.

Union-find does the "already connected?" check in step 2.

```python
offices = ["HQ", "Lab", "Shop", "Depot", "Cafe"]
routes = [(4, "HQ", "Lab"), (1, "HQ", "Shop"), (2, "Lab", "Shop"), (5, "Lab", "Depot"),
          (8, "Shop", "Depot"), (3, "Shop", "Cafe"), (6, "Depot", "Cafe")]

def kruskal(names, edges):
    index_of = {name: i for i, name in enumerate(names)}
    uf = UnionFind(len(names))
    chosen, total = [], 0
    for cost, first, second in sorted(edges):    # cheapest first
        if uf.union(index_of[first], index_of[second]):
            chosen.append((first, second, cost))
            total += cost
            print(f"take {first}-{second} ({cost})")
            if len(chosen) == len(names) - 1:
                break                            # V - 1 edges: everyone is connected
        else:
            print(f"skip {first}-{second} ({cost}): would make a loop")
    return chosen, total

network, total_cost = kruskal(offices, routes)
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

HQ-Lab was skipped because HQ and Lab were already connected through Shop. After Lab-Depot, all five offices are joined by 4 cables, so the last two routes are never looked at. Sorting dominates the cost: **O(E log E)** time and O(V + E) space.

A minimum spanning tree is not the same as Dijkstra's shortest paths (Topic 12). It makes the **total** cost of the network smallest, not the route from one office to another.

---

## 15. Big O of Tries and Union-Find

A trie's cost depends on the length of the word, not on how many words are stored. Union-find's cost depends on how flat its trees are, and the two fixes from Sections 10 and 11 keep them almost flat.

![Eight items joined three ways. With no fixes they can form a chain 7 steps deep. With union by size the tree is at most 3 deep, log2 of 8. With path compression as well, finds flatten the tree until almost every item points straight at the root, so each operation is nearly constant time.](images/uf-heights.svg)

| Operation | Time | Space |
|---|---|---|
| Trie insert, search, starts with (word or prefix of length L) | O(L) | O(L) per insert in the worst case |
| Autocomplete below a prefix of length P | O(P + size of that branch) | O(length of the longest word) for the recursion |
| Count words with a prefix (counts stored in nodes) | O(P) | one extra number per node |
| Build a trie of N words of average length L | O(N x L) | O(N x L) in the worst case |
| Union-find `find` and `union` with both fixes | O(a(n)) amortized, almost O(1) | O(n) for the parent and size lists |
| Union-find with no fixes | O(n) per operation in the worst case | O(n) |
| Count groups or find the redundant edge from E edges | O(n + E x a(n)) | O(n) |
| Kruskal's minimum spanning tree | O(E log E) for the sort | O(V + E) |

What is a(n)? Books write it with the Greek letter alpha. It is the **inverse Ackermann function**, which grows so slowly that it is at most 4 for any n a computer could hold. So with path compression and union by size, each `find` and `union` costs a small constant on average over many operations: "amortized nearly O(1)", as in Topic 1.

### Choosing the right tool

Many problems can be solved with more than one of these structures. Pick the one that matches the question.

![A decision chart. If the question is about the start of words, use a trie. If not, and it only asks whether an exact item is present, use a set. If not, and groups only ever merge, use union-find. Otherwise, when you need the path, the distance or links that can be removed, use BFS or DFS from Topic 12.](images/choose-tool.svg)

| The question asks | Use | Why |
|---|---|---|
| Is this exact word in the collection? | set | O(L) on average, simplest |
| Which words start with these letters? How many? | trie | walk the prefix once, never touch other words |
| Search with wildcards, or many words over one grid | trie | branch only where needed, share common prefixes |
| Are a and b in the same group, as links keep arriving? | union-find | each new link is nearly O(1) |
| How many groups are there after each new link? | union-find | keep a counter, subtract 1 per successful union |
| Which edge closes a loop? Cheapest network linking everything? | union-find, Kruskal | the "already connected" check |
| Fewest steps from a to b, or the actual path? | BFS (Topic 12) | union-find knows groups, not routes |
| Groups in a fixed graph, asked once | BFS or DFS (Topic 12) | equally fast, no extra structure |
| Links can also be removed | BFS or DFS again | union-find cannot split a group |

---

## 16. Tries and Union-Find in Real Software

| Software | What it does | Structure |
|---|---|---|
| Phone keyboards and search boxes | suggest words as you type | a trie with a popularity score per word |
| Spell checkers | find valid words close to a misspelling | a trie, walked while allowing a few changes |
| Internet routers | match an address to the longest known prefix, such as `192.168.` | a binary trie of address bits |
| Phone contacts and call routing | find contacts by the first digits | a trie of digits |
| Social networks | "are these users in the same community?" as friendships form | union-find |
| Image editors, "select by colour" tools | merge neighbouring pixels of a similar colour into regions | union-find over the pixel grid |
| Network design | the cheapest set of cables or pipes that connects every site | Kruskal's algorithm with union-find |
| Compilers and type checkers | merge names that must have the same type | union-find |

The pattern to remember: a trie answers questions about **the start of a string**. Union-find answers questions about **which group something is in** while groups keep merging.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `return find(root, word) is not None` as a word search | wrong answer: `search("ca")` is `True` | a prefix was treated as a whole word | also check `node.is_end` |
| `node = node.children[letter]` when the letter is missing | `KeyError: 'p'` | the branch does not exist | `node.children.get(letter)` and check for `None` |
| `class TrieNode: children = {}` | every node shares one dictionary, so all words mix together | a class attribute is shared by all objects | create `self.children = {}` inside `__init__` |
| Deleting by removing every node on the word's path | other words disappear: deleting `car` breaks `cart` | some nodes are shared with other words | only remove nodes with no children and no `is_end` |
| `parent[first] = second` as the union | wrong groups | `first` and `second` may not be roots, so a group is split | `parent[find(first)] = find(second)` |
| `if parent[first] == parent[second]:` to test the same group | wrong answer | two items can have different parents and the same root | compare `find(first) == find(second)` |
| `UnionFind(n)` with vertices numbered `1` to `n` | `IndexError: list index out of range` | the list has slots `0` to `n - 1` only | `UnionFind(n + 1)` |
| Recursive `find` on a chain of 10,000 | `RecursionError: maximum recursion depth exceeded` | the first `find` recurses down the whole chain | use the loop version, or union by size so trees stay short |
| Kruskal without sorting the edges | a spanning tree, but not the cheapest | the greedy rule needs the cheapest edge first | `for cost, first, second in sorted(edges):` |

---

## Summary

```python
class TrieNode:
    def __init__(self):
        self.children = {}                  # letter -> TrieNode
        self.is_end = False


def insert(root, word):                     # O(L)
    node = root
    for letter in word:
        node = node.children.setdefault(letter, TrieNode())
    node.is_end = True


def find(root, text):                       # O(L): walk down, None if a letter is missing
    node = root
    for letter in text:
        node = node.children.get(letter)
        if node is None:
            return None
    return node
# search: node is not None and node.is_end
# starts_with: node is not None
# autocomplete: find the prefix node, then DFS below it collecting is_end words


class UnionFind:                            # each operation amortized nearly O(1)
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

    def union(self, first, second):         # union by size; False if already together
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

**4.** After many unions without any fixes, one `find` takes 50,000 steps. Which two changes make every operation nearly O(1), and what does each one do?

**5.** You are given a list of road edges with costs and must connect every town for the lowest total cost. Which algorithm do you use, what is its time complexity, and what does union-find do in it?

<details>
<summary>Answers</summary>

1. Three steps, one per letter of the prefix: O(L) for a prefix of length L. The walk only follows the `p`, `r`, `o` branches and never looks at words that start differently.
2. Without it, the node after `c`, `a`, `r` could be a whole word or only part of `"cart"`. `is_end` marks where a stored word really ends, so `search("car")` and `search("ca")` give the right answers.
3. `first` and `second` may not be roots. Pointing `first` at `second` moves only `first` (and anything below it) out of its group, which can split a group in two. Find both roots first and link the roots: `parent[find(first)] = find(second)`.
4. Path compression: every item visited by `find` is pointed straight at the root, so later finds are short. Union by size (or rank): the smaller tree goes under the bigger root, so trees stay at most log n deep. Together each operation is amortized O(a(n)), effectively constant.
5. Kruskal's algorithm: sort the edges by cost and take each one unless its two towns are already connected. It is O(E log E) because of the sort. Union-find answers "already connected?" with `find` and joins the towns with `union`, both nearly O(1).

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
