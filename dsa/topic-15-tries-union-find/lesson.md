# Topic 15: Tries and Union-Find

Type "ca" into the search box of a shopping app and it instantly suggests "cable", "camera" and "car charger". It does not scan every product name each time you press a key. It walks down a tree of letters called a **trie**, where all the words that start with "ca" sit under the same branch. The second structure in this topic solves a different everyday problem. At a party, guests who meet join each other's friend groups, and two groups merge when any two of their members meet. "Are these two people in the same group now?" is answered almost instantly by **union-find**, also called disjoint set union. Networks of connected computers, pixels of the same colour and cheapest cable layouts all use it. Both structures are short to write, appear often in interviews, and turn slow searches into nearly constant-time answers.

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

A phone keyboard suggests words while you type. After every key it must answer one question: **which words start with these letters?** Look at the two simple ways to answer it.

![On the left, a phone search box with car typed, suggesting car, card and care. On the right, two ways to find the words starting with car. A list checks all 8 words, one by one, every time a key is pressed. A trie walks just three letters, c, a, r, and every word below that node is an answer; the branches for cat and for dog and dot are never touched.](images/why-trie.svg)

A **list** of words has to be scanned from start to end, checking `startswith` on every word. With 100,000 words in the dictionary, that is 100,000 checks after every key press.

A **set** is great for "is this exact word here?", but useless for prefixes. Its words are stored by hash, and the hash of `"car"` has nothing to do with the hash of `"ca"`. To find every word starting with `"ca"`, you would still check all of them.

```python
words = ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]
prefix = "car"

checks = 0
matches = []
for w in words:                       # the list way: look at every word
    checks += 1
    if w.startswith(prefix):
        matches.append(w)
print(matches, "after", checks, "checks")

word_set = set(words)
print("car" in word_set, "ca" in word_set)   # exact words only
```

Output:

```
['car', 'card', 'care', 'careful', 'cart'] after 8 checks
True False
```

A **trie** stores the words letter by letter in a tree. Every word starting with `c` hangs below one `c` node; every word starting with `ca` hangs below one `a` node under it. To find the words starting with `"car"`, walk 3 steps down: `c`, `a`, `r`. Everything below that node is an answer. The cost of reaching it depends only on the length of the prefix, not on how many words are stored.

---

## 2. The Trie Node

Every node in a trie has just two fields:

![One TrieNode, the node for the prefix ca. Its children dictionary has two entries: the letter r points to the node for car, and the letter t points to the node for cat. Its is_end flag is False because ca is not a stored word. The car and cat nodes have is_end set to True, shown by a green ring.](images/trie-node.svg)

- `children`: a dictionary from a letter to the next node. A node for `"ca"` might have the children `"r"` and `"t"`.
- `is_end`: `True` if a whole word ends at this node. Without it you could not tell the word `"car"` from the prefix `"car"` of `"cart"`.

The root node stands for the empty prefix. It holds no letter itself. The letters live on the links between a node and its children, like the labels on the branches of a tree.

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

Some solutions use a list of 26 slots instead of a dictionary, one for each letter from `a` to `z`. A dictionary is simpler in Python, works for any character, and only stores the letters that are actually used.

---

## 3. Inserting Words

To insert a word, start at the root and take one letter at a time. If the current node already has a child for that letter, follow it: the prefix is shared with a word inserted before. If not, create a new node. After the last letter, set `is_end = True` on the node you stopped at.

![Three frames of inserting into an empty trie. Insert car: three new nodes c, a, r, and r gets a green ring because a word ends there. Insert cat: c and a are reused, one new node t. Insert cart: c, a and r are reused, one new node t below r. New nodes are orange.](images/trie-insert.svg)

```python
def insert(root, word):
    node = root
    created = 0
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()      # a new branch
            created += 1
        node = node.children[ch]                # step down
    node.is_end = True                          # a word ends here
    return created

root = TrieNode()
for w in ["car", "cat", "cart"]:
    print(w, "-> new nodes:", insert(root, w))
```

Output:

```
car -> new nodes: 3
cat -> new nodes: 1
cart -> new nodes: 1
```

`"car"` builds three new nodes. `"cat"` reuses `c` and `a`, and only adds `t`. `"cart"` reuses all of `c`, `a`, `r` and adds one node for `t`. A small recursive function prints the tree, with `*` marking where a word ends:

```python
def show(node, depth=0):
    for ch, child in node.children.items():
        print("  " * depth + ch + (" *" if child.is_end else ""))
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

Inserting a word of length L is **O(L) time**: one step per letter, and each dictionary lookup is O(1) on average. It is O(L) extra space in the worst case, when no prefix is shared.

---

## 4. Searching for Words and Prefixes

Both questions start with the same walk: follow the letters down from the root. If a letter has no child, stop: nothing stored starts that way. A helper `find` returns the node at the end of the walk, or `None`.

![Three walks in the trie of car, cat and cart. search car: the walk reaches r, which has a green ring, so the answer is True. search ca: the walk reaches a, but no word ends there, so the answer is False, although starts_with ca is True. search cap: a has no child p, so the walk fails and both answers are False.](images/trie-search.svg)

- `search(word)` is true only if the walk succeeds **and** the last node has `is_end` set.
- `starts_with(prefix)` is true if the walk succeeds at all.

```python
def find(root, text):
    node = root
    for ch in text:
        node = node.children.get(ch)        # None if there is no such branch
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

`search(root, "ca")` is `False` even though the walk succeeds: the node after `c`, `a` is not the end of a stored word. `"cap"` fails at the third letter, because the `a` node has no `p` child. Both operations are **O(L) time and O(1) space**, where L is the length of the text searched, however many words the trie holds.

---

## 5. Autocomplete

A search box shows full words, not just "yes, something starts with this". To get them, walk down to the prefix node, then run a depth-first search (Topic 12) below it. Carry the letters of the path as you go, and every time you reach a node with `is_end`, record the word. Visiting children in alphabetical order gives the suggestions in alphabetical order. A `limit` stops the search early, because a phone only shows three suggestions.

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
        for ch in sorted(node.children):
            collect(node.children[ch], path + ch)

    if start is not None:
        collect(start, prefix)
    return results

shop = TrieNode()
for w in ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]:
    insert(shop, w)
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

The cost is O(P) to walk the prefix of length P, plus the size of the branch below it. Words that do not start with the prefix are never touched: the `dog` and `dot` branch is skipped completely when you type `car`. Real keyboards also store a popularity score in each word's end node and show the highest scores first, often using a heap (Topic 11).

### Counting words with a prefix

"How many products start with `ca`?" could be answered by collecting them and taking `len()`, but that visits the whole branch. Faster: give every node a `count` of how many words pass through it, and add 1 to each node on the way down during insert. Then the answer is the `count` of the prefix node: O(P) time.

![The same trie with a count on every node: how many words pass through it. The c node and the a node below it have count 6, so 6 words start with ca. The r node has 5, the e node 2, and the d node of dog and dot has 2. Answering count_prefix is a walk to the node and one read.](images/prefix-count.svg)

```python
class CountingNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0                          # words that pass through this node

def insert_counted(root, word):
    node = root
    for ch in word:
        node = node.children.setdefault(ch, CountingNode())
        node.count += 1                         # one more word goes this way
    node.is_end = True

def count_prefix(root, prefix):
    node = find(root, prefix)                   # find works on any node with .children
    return node.count if node else 0

counts = CountingNode()
for w in ["car", "card", "care", "careful", "cart", "cat", "dog", "dot"]:
    insert_counted(counts, w)
print(count_prefix(counts, "ca"), count_prefix(counts, "care"), count_prefix(counts, "d"), count_prefix(counts, "z"))
```

Output:

```
6 2 2 0
```

`setdefault(ch, CountingNode())` returns the existing child if there is one, and otherwise stores and returns the new node. This version assumes each word is inserted once; inserting the same word twice would count it twice.

---

## 6. Deleting a Word

Deleting is the reverse of inserting, with one rule: **never remove a node that another word still uses**. Walk down to the last letter and clear its `is_end`. Then, on the way back up, remove a node only if it has no children and no word ends at it. Recursion makes the "on the way back up" part easy: each call tells its parent whether its node can go.

![Three frames of a trie with car, cart and cat. Before: 6 nodes, with green rings at r, the t of cart and the t of cat. Delete car: the r node only loses its ring, because cart still needs it; still 6 nodes. Delete cart: its t node is removed, and then r, which now has no children and no ring; 4 nodes are left.](images/trie-delete.svg)

```python
def delete(node, word, i=0):
    """Remove word below node. Returns True if node is now useless and its parent can drop it."""
    if i == len(word):
        if not node.is_end:
            return False                        # the word was never stored
        node.is_end = False
        return not node.children
    child = node.children.get(word[i])
    if child is None:
        return False                            # the word was never stored
    if delete(child, word, i + 1):
        del node.children[word[i]]              # prune the empty branch
        return not node.children and not node.is_end
    return False

def count_nodes(node):
    return 1 + sum(count_nodes(c) for c in node.children.values())

t = TrieNode()
for w in ["car", "cart", "cat"]:
    insert(t, w)
print("nodes:", count_nodes(t))
delete(t, "car")
print("after deleting car:", count_nodes(t), search(t, "car"), search(t, "cart"))
delete(t, "cart")
print("after deleting cart:", count_nodes(t), search(t, "cat"))
```

Output:

```
nodes: 6
after deleting car: 6 False True
after deleting cart: 4 True
```

Print the tree to see what is left:

```python
show(t)
```

Output:

```
c
  a
    t *
```

Deleting `"car"` only cleared a flag, because `"cart"` still needed the `r` node: 6 nodes stayed. Deleting `"cart"` removed `t`, and then `r`, which was no longer the end of a word and had no children: 4 nodes remain (the root, `c`, `a`, `t`). Deletion is O(L) time and O(L) space for the recursion.

---

## 7. The Space Cost of a Trie

A trie saves space when words share prefixes, because the shared part is stored once. In the worst case, when no two words share even a first letter, the trie needs one node per character: **O(N x L)** nodes for N words of average length L, which is the same count as storing the words themselves.

![On the left, the five words inter, internal, internet, interview and interval written out in full: 38 letters. On the right, their trie: the shared start i, n, t, e, r is stored once, then it splits into the endings. The trie has only 16 nodes.](images/trie-space.svg)

```python
words = ["inter", "internal", "internet", "interview", "interval"]
tree = TrieNode()
for w in words:
    insert(tree, w)
print("letters in the words:", sum(len(w) for w in words))
print("trie nodes, not counting the root:", count_nodes(tree) - 1)
```

Output:

```
letters in the words: 38
trie nodes, not counting the root: 16
```

Fewer nodes than letters, but do not stop there. Each node is a Python object holding its own dictionary, which costs around a hundred bytes or more, while one letter in a string costs one byte. A trie of a few thousand words is fine. For millions of words, real systems use compressed tries, where a chain of single children like `i`, `n`, `t`, `e`, `r` becomes one node labelled `"inter"`. In an interview, say: "time O(L) per operation, space O(total characters) in the worst case".

---

## 8. Longest Common Prefix and Wildcard Search

The **longest common prefix** of a list of words is the longest start that all of them share. Build a trie of the words, then walk down from the root while the path is not forked: the node has exactly one child and no word ends there. The letters on that walk are the answer.

![The trie of flower, flow and flight. Walking from the root, f has one child and l has one child, but below l the path forks into o and i, so the walk stops there. The longest common prefix is fl.](images/lcp.svg)

```python
def longest_common_prefix(words):
    root = TrieNode()
    for w in words:
        insert(root, w)
    node = root
    prefix = ""
    while len(node.children) == 1 and not node.is_end:
        ch = next(iter(node.children))          # the only child
        prefix += ch
        node = node.children[ch]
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

The `not node.is_end` check stops the walk at `"car"` in the last test: a word ends there, so the prefix cannot be any longer. The cost is O(N x L) to build the trie. Interviewers also accept the simple answer without a trie: compare the words letter by letter. The trie becomes the better tool when you ask many prefix questions about the same words.

### Wildcard search

A word game lets players search with `.` for "any letter": `.ad` matches `bad`, `dad` and `mad`. A set cannot do this without trying all 26 letters for every dot. A trie can: on a normal letter, follow that one child; on a dot, try **every** child. This is DFS with branching only at the dots.

![Matching the pattern dot a d in the trie of bad, bed, dad, mad and pad. The dot can be any letter, so the search may try every child of the root. It tries b first, then the fixed letters a and d, and reaches the end of bad: True. Because any() stops at the first match, the d, m and p branches are never tried.](images/wildcard.svg)

```python
def match(node, pattern, i=0):
    if i == len(pattern):
        return node.is_end
    ch = pattern[i]
    if ch == ".":
        return any(match(child, pattern, i + 1) for child in node.children.values())
    child = node.children.get(ch)
    return child is not None and match(child, pattern, i + 1)

game = TrieNode()
for w in ["bad", "dad", "mad", "pad", "bed"]:
    insert(game, w)
for p in [".ad", "b.d", "b..", "...", "c..", "ba"]:
    print(p, match(game, p))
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

A pattern without dots costs O(L). Each dot can multiply the work by the number of children, so the worst case is O(26^d x L) for d dots. `any()` stops at the first branch that matches. This is the "Design Add and Search Words" interview question.

---

## 9. Union-Find: Groups That Merge

Now the second structure. At a party, every guest starts in a group of their own. When two guests meet, their two groups merge into one. At any moment the host wants to know: are Asha and Dev in the same group?

![Four frames of the party. Start: six guests, each the root of their own group, and the parent list is 0 to 5. Asha meets Ben: Asha points to Ben, parent of 0 becomes 1. Chen meets Dev: parent of 2 becomes 3. Ben meets Dev: Ben's root, Ben, points to Dev's root, Dev, so parent of 1 becomes 3. Dev is now the root of a group of four.](images/uf-forest.svg)

**Union-find** stores each group as a small tree. Every item has a **parent**. The item at the top of a tree is its **root**, and it points to itself. The root is the group's name tag: two items are in the same group exactly when they have the same root. All of it fits in one list, the **parent array**: `parent[i]` is the parent of item `i`.

- `find(x)`: follow parents up from `x` until you reach the root.
- `union(a, b)`: find both roots, and if they differ, point one root at the other. The two trees are now one.

```python
guests = ["Asha", "Ben", "Chen", "Dev", "Eva", "Gus"]
parent = list(range(len(guests)))         # everyone is their own root

def find_simple(x):
    while parent[x] != x:
        x = parent[x]
    return x

def union_simple(a, b):
    parent[find_simple(a)] = find_simple(b)

union_simple(0, 1)                         # Asha meets Ben
union_simple(2, 3)                         # Chen meets Dev
union_simple(1, 3)                         # Ben meets Dev: two groups merge
print(parent)
print([guests[find_simple(i)] for i in range(len(guests))])
print("Asha and Chen together?", find_simple(0) == find_simple(2))
print("Asha and Eva together?", find_simple(0) == find_simple(4))
```

Output:

```
[1, 3, 3, 3, 4, 5]
['Dev', 'Dev', 'Dev', 'Dev', 'Eva', 'Gus']
Asha and Chen together? True
Asha and Eva together? False
```

Read the parent array as a forest of trees: Asha points to Ben, Ben points to Dev, Chen points to Dev, and Dev points to itself, so Dev is the root of a group of four. Eva and Gus are roots of groups of one. Notice that `union` never moves people one by one: merging two groups of any size changes just **one** entry of the list.

This simple version has a weakness. Unions can build a long chain, and then `find` walks the whole chain, O(n) per call. The next two sections fix it with two small changes.

---

## 10. Find with Path Compression

The first fix is **path compression**. When `find` walks up a long path to the root, it already knows the answer for every item on that path. So, on the way, point each of them **straight at the root**. The next `find` for any of them takes one step.

![Before: a chain where 5 points to 4, 4 to 3, down to 0, the root; find of 5 walks 5 steps up. After find of 5 with path compression, every item on the path points straight at 0, so the chain becomes a star and the parent list changes from 0, 0, 1, 2, 3, 4 to all zeros.](images/path-compression.svg)

```python
def find(parent, x):
    root = x
    while parent[root] != root:             # pass 1: walk up to the root
        root = parent[root]
    while parent[x] != root:                # pass 2: point everyone on the path at it
        nxt = parent[x]
        parent[x] = root
        x = nxt
    return root

chain = [0, 0, 1, 2, 3, 4]                  # 5 -> 4 -> 3 -> 2 -> 1 -> 0
print("before:", chain)
print("find(5) =", find(chain, 5))
print("after: ", chain)
```

Output:

```
before: [0, 0, 1, 2, 3, 4]
find(5) = 0
after:  [0, 0, 0, 0, 0, 0]
```

One slow `find` of 5 steps turned the chain into a star: every item now points directly at 0. Think of a company where a new employee asks "who is the CEO?" and the question is passed up five managers. Once the answer comes back, everyone on that chain writes the CEO's name down and never has to ask again. A shorter recursive version is common in interview answers: `if parent[x] != x: parent[x] = find(parent, parent[x])`, then `return parent[x]`. It does the same thing, but uses the call stack for the path.

---

## 11. Union by Size

The second fix decides **which root goes under which**. Always attach the root of the **smaller** group under the root of the bigger one, and keep a `size` list to know which is bigger. A tree can then only get one level deeper when its group at least doubles in size, so no tree is ever deeper than log2(n). Union by **rank** is the same idea using an estimate of the height instead of the size; either is accepted in an interview.

![Two groups: item 0 alone, size 1, and root 2 with children 3 and 4, size 3. Right: the small root 0 goes under the big root 2, and the tree stays 1 level deep. Wrong: the big root 2 goes under 0, and items 3 and 4 are now 2 steps from the root. Repeated, the wrong way builds long chains.](images/union-size.svg)

Putting both fixes together gives the union-find class that interviewers expect:

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n                       # every item starts alone

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:         # path compression
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                      # already in the same group
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra                   # make ra the bigger group
        self.parent[rb] = ra                  # small group goes under big group
        self.size[ra] += self.size[rb]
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

In the last union, item 1's group (root 0, size 2) is smaller than item 4's group (root 2, size 3), so root 0 goes under root 2. Item 1 is then two steps from the root, 1 to 0 to 2. The `find(1)` in the second print compressed that path, which is why the last print shows 1 pointing straight at 2. Here is why the size rule matters. Join 1,000 items one after another, first with the simple union from Section 9, then with the class, and measure the longest path to a root:

```python
def depth(parent, x):
    steps = 0
    while parent[x] != x:
        x = parent[x]
        steps += 1
    return steps

parent = list(range(1000))
for i in range(999):
    union_simple(i, i + 1)                    # the simple version from Section 9
smart = UnionFind(1000)
for i in range(999):
    smart.union(i, i + 1)
print("simple:", depth(parent, 0), " by size:", max(depth(smart.parent, x) for x in range(1000)))
```

Output:

```
simple: 999  by size: 1
```

The simple version built a chain 999 steps long, so its next `find(0)` would cost 999 steps. With union by size, each new item joined the big group's root directly.

---

## 12. Counting Connected Groups

An office has 7 computers. Cables are plugged in one at a time. After each cable, the network team wants to know how many separate networks there are. BFS from Topic 12 could answer this, but it would rerun over the whole graph after every new cable. Union-find answers it as the cables arrive: start with `n` groups, and every successful union takes 1 away. A union that returns `False` means the cable joined two computers that were already connected.

![Seven office computers, numbered 0 to 6, are joined by cables one at a time. Cables 1 and 2 join 0, 1 and 2. Cables 3, 4 and 5 join 3, 4, 5 and 6. The groups count goes 7, 6, 5, 4, 3, 2. Cable 6, from 2 to 0, joins two computers that are already connected, so the count stays at 2 and the cable closes a loop.](images/uf-count.svg)

```python
cables = [(0, 1), (1, 2), (3, 4), (5, 6), (4, 5), (2, 0)]
net = UnionFind(7)
for a, b in cables:
    joined = net.union(a, b)
    print(f"cable {a}-{b}: {'joined' if joined else 'already connected'}, {net.groups} groups")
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

Total cost for E cables and n computers: O(n + E x a(n)), where a(n) is the tiny function explained in Section 15. In practice, linear. This is the "Number of Provinces" and "Number of Connected Components" interview question, and the method of choice when edges keep arriving, such as friendships forming on a social app.

---

## 13. Cycles and the Redundant Connection

The `already connected` cable in Section 12 is worth a second look. Computers 0, 1 and 2 were already joined through 0-1 and 1-2, and then cable 2-0 arrived. That last cable closed a loop. This is the union-find way to **detect a cycle in an undirected graph**: process the edges one by one, and if both ends of an edge already have the same root, that edge makes a cycle.

![The edges 1-2, 2-3, 3-4, 1-4 and 1-5, processed in order. After 1-2 the group is 1 and 2; after 2-3 it is 1, 2, 3; after 3-4 it is 1 to 4. For edge 1-4, find 1 and find 4 give the same root, so 1-4 is the redundant connection that closes the loop. Edge 1-5 is never needed for the answer.](images/redundant.svg)

The interview question "Redundant Connection" gives a network that was a tree, plus one extra edge, and asks for the edge that can be removed to make it a tree again. It is the first edge whose ends are already connected.

```python
def redundant_connection(edges):
    n = max(max(e) for e in edges)
    uf = UnionFind(n + 1)                     # vertices are numbered from 1
    for a, b in edges:
        if not uf.union(a, b):
            return [a, b]                     # both ends already in one group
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

Time O(E x a(V)), space O(V). Compare with Topic 12: DFS can also find a cycle, but union-find does it while reading the edges in order, which also tells you **which** edge closed it. This works for undirected graphs only. For directed graphs, use the three-colour DFS from Topic 12.

---

## 14. Kruskal's Minimum Spanning Tree

A company wants to connect five offices with network cable. Each possible cable route has a cost. It needs every office connected, directly or through others, for the lowest total cost. That is a **minimum spanning tree**: V - 1 edges, no cycle, smallest total weight.

![Five offices, HQ, Lab, Shop, Depot and Cafe, with seven possible cable routes and their costs. Kruskal's algorithm takes the cheapest first: HQ-Shop 1, Lab-Shop 2, Shop-Cafe 3. It skips HQ-Lab 4, because HQ and Lab are already connected through Shop. It takes Lab-Depot 5, and with 4 cables for 5 offices it stops. Total cost 11; routes costing 6 and 8 are never needed.](images/kruskal.svg)

**Kruskal's algorithm** is greedy (Topic 14):

1. Sort all possible cables by cost, cheapest first.
2. Take each cable in that order. If its two offices are already connected, skip it: it would only make a loop. Otherwise, lay it and `union` the two offices.
3. Stop when V - 1 cables are laid.

Union-find is exactly the tool for the "already connected?" check in step 2.

```python
offices = ["HQ", "Lab", "Shop", "Depot", "Cafe"]
idx = {name: i for i, name in enumerate(offices)}
routes = [(4, "HQ", "Lab"), (1, "HQ", "Shop"), (2, "Lab", "Shop"), (5, "Lab", "Depot"),
          (8, "Shop", "Depot"), (3, "Shop", "Cafe"), (6, "Depot", "Cafe")]

def kruskal(names, edges):
    uf = UnionFind(len(names))
    chosen, total = [], 0
    for cost, a, b in sorted(edges):          # cheapest first
        if uf.union(idx[a], idx[b]):
            chosen.append((a, b, cost))
            total += cost
            print(f"take {a}-{b} ({cost})")
            if len(chosen) == len(names) - 1:
                break                         # V - 1 edges: everyone is connected
        else:
            print(f"skip {a}-{b} ({cost}): would make a loop")
    return chosen, total

tree, cost = kruskal(offices, routes)
print("total cost:", cost)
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

HQ-Lab was skipped because HQ and Lab were already connected through Shop. After Lab-Depot, all five offices are joined with 4 cables, so the two most expensive routes are never even looked at. Sorting dominates the cost: **O(E log E)** time, and O(V + E) space. A minimum spanning tree is different from Dijkstra's shortest paths (Topic 12): it makes the **total** cost of the network smallest, not the route from one office to another.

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

What is a(n)? Books write it with the Greek letter alpha and read it "alpha of n". It is the **inverse Ackermann function**, a function that grows so slowly that it is at most 4 for any n you could ever store in a computer. So with path compression and union by size, every `find` and `union` costs a small constant on average over many operations: "amortized nearly O(1)" in the sense of Topic 1. In an interview, say exactly that: "each operation is amortized O(alpha of n), which is effectively constant".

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
| Image editors, the magic wand tool | merge neighbouring pixels of a similar colour into regions | union-find over the pixel grid |
| Network design | the cheapest set of cables or pipes that connects every site | Kruskal's algorithm with union-find |
| Compilers and type checkers | merge names that must have the same type | union-find |

The pattern to remember: a trie answers questions about **the start of a string**; union-find answers questions about **which group something is in** while groups keep merging.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `return find(root, word) is not None` as a word search | wrong answer: `search("ca")` is `True` | a prefix was treated as a whole word | also check `node.is_end` |
| `node = node.children[ch]` when the letter is missing | `KeyError: 'p'` | the branch does not exist | `node.children.get(ch)` and check for `None` |
| `class TrieNode: children = {}` | every node shares one dictionary, so all words mix together | a class attribute is shared by all objects | create `self.children = {}` inside `__init__` |
| Deleting by removing every node on the word's path | other words disappear: deleting `car` breaks `cart` | some nodes are shared with other words | only remove nodes with no children and no `is_end` |
| `parent[a] = b` as the union | wrong groups | `a` and `b` may not be roots, so a group is split | `parent[find(a)] = find(b)` |
| `if parent[a] == parent[b]:` to test the same group | wrong answer | two items can have different parents and the same root | compare `find(a) == find(b)` |
| `UnionFind(n)` with vertices numbered `1` to `n` | `IndexError: list index out of range` | the list has slots `0` to `n - 1` only | `UnionFind(n + 1)` |
| Recursive `find` on a chain of 10,000 | `RecursionError: maximum recursion depth exceeded` | the first `find` recurses down the whole chain | use the loop version, or union by size so trees stay short |
| Kruskal without sorting the edges | a spanning tree, but not the cheapest | the greedy rule needs the cheapest edge first | `for cost, a, b in sorted(edges):` |

---

## Summary

```python
class TrieNode:
    def __init__(self):
        self.children = {}            # letter -> TrieNode
        self.is_end = False

def insert(root, word):               # O(L)
    node = root
    for ch in word:
        node = node.children.setdefault(ch, TrieNode())
    node.is_end = True

def find(root, text):                 # O(L): walk down, None if a letter is missing
    node = root
    for ch in text:
        node = node.children.get(ch)
        if node is None: return None
    return node
# search: node is not None and node.is_end;  starts_with: node is not None
# autocomplete: find the prefix node, then DFS below it collecting is_end words

class UnionFind:                      # every operation amortized nearly O(1)
    def __init__(self, n):
        self.parent, self.size, self.groups = list(range(n)), [1] * n, n
    def find(self, x):                # path compression
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # halving: a shorter variant
            x = self.parent[x]
        return x
    def union(self, a, b):            # union by size; False if already together
        ra, rb = self.find(a), self.find(b)
        if ra == rb: return False
        if self.size[ra] < self.size[rb]: ra, rb = rb, ra
        self.parent[rb] = ra; self.size[ra] += self.size[rb]; self.groups -= 1
        return True
# cycle / redundant edge: union returns False.  Kruskal: sorted edges + union, stop at V - 1
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A trie holds 1,000,000 words. What is the cost of `starts_with("pro")`, and why does the number of words not matter?

**2.** The words `"car"` and `"cart"` are in a trie. Why does `TrieNode` need an `is_end` flag?

**3.** What is wrong with this union?

```python
def union(parent, a, b):
    parent[a] = b
```

**4.** After many unions without any fixes, one `find` takes 50,000 steps. Which two changes make every operation nearly O(1), and what does each one do?

**5.** You are given a list of road edges with costs and must connect every town for the lowest total cost. Which algorithm do you use, what is its time complexity, and what does union-find do in it?

<details>
<summary>Answers</summary>

1. Three steps, one per letter of the prefix: O(L) for a prefix of length L. The walk only follows the `p`, `r`, `o` branches and never looks at words that start differently.
2. Without it, the node after `c`, `a`, `r` could be a whole word or only part of `"cart"`. `is_end` marks where a stored word really ends, so `search("car")` and `search("ca")` give the right answers.
3. `a` and `b` may not be roots. Pointing `a` at `b` moves only `a` (and anything below it) out of its group and can split a group in two. Find both roots first and link the roots: `parent[find(a)] = find(b)`.
4. Path compression: every item visited by `find` is pointed straight at the root, so later finds are short. Union by size (or rank): the smaller tree goes under the bigger root, so trees stay at most log n deep. Together each operation is amortized O(a(n)), effectively constant.
5. Kruskal's algorithm: sort the edges by cost and take each one unless its two towns are already connected. It is O(E log E) because of the sort. Union-find answers "already connected?" with `find` and joins the towns with `union`, both nearly O(1).

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
