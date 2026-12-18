# Topic 15: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 15 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the simplest slow idea. After coding, write the time and space complexity in a comment.
- Draw the input on paper first: a tree of letters for a trie, and the parent list as arrows for union-find.

---

## Level 1: Fundamentals

### Exercise 1: A Trie class

Write a class `Trie` with three methods:

- `insert(word)` stores a word and returns nothing.
- `search(word)` returns `True` only if `word` was stored as a whole word.
- `starts_with(prefix)` returns `True` if any stored word starts with `prefix`.

Use a `TrieNode` class with `children` and `is_end`, as in the lesson.

```python
t = Trie()
for w in ["apple", "app", "apply", "bat"]:
    t.insert(w)
print(t.search("app"), t.search("appl"), t.search("bat"), t.search("ba"))
print(t.starts_with("appl"), t.starts_with("b"), t.starts_with("c"))
print(t.search(""), t.starts_with(""))
```

Expected output:

```
True False True False
True True False
False True
```

<details><summary>Hint 1</summary>

`search` and `starts_with` share the same walk down the letters. Write one private helper, such as `_find(text)`, that returns the last node or `None`, and use it in both.
</details>

<details><summary>Hint 2</summary>

The empty string walks zero letters and stops at the root. Every word starts with `""`, but no word ends at the root, so the two answers differ.
</details>

---

### Exercise 2: How big is the trie?

Write `trie_size(words)`. It takes a list of strings and returns how many nodes a trie of those words would have, not counting the root. In a comment, compare the result with the total number of letters in the words.

```python
print(trie_size(["tea", "ten", "to"]))
print(trie_size(["a", "b", "c"]))
print(trie_size(["same", "same"]))
print(trie_size([]))
```

Expected output:

```
5
3
4
0
```

<details><summary>Hint 1</summary>

Count a node only at the moment you create it during insert. Letters that follow an existing branch add nothing.
</details>

<details><summary>Hint 2</summary>

A repeated word walks an existing path and creates no nodes, so `["same", "same"]` gives 4. An empty list gives 0.
</details>

---

### Exercise 3: A UnionFind class

Write a class `UnionFind(n)` for the items `0` to `n - 1`. It has a `parent` list, a `size` list and a `groups` counter that starts at `n`.

- `find(item)` returns the root of `item`'s group and uses path compression.
- `union(first, second)` uses union by size. It returns `True` if two groups were joined, or `False` if the two items were already in the same group.

```python
uf = UnionFind(5)
print(uf.union(0, 1), uf.union(1, 2), uf.union(0, 2))
print(uf.find(2) == uf.find(0), uf.find(3) == uf.find(0))
print(uf.groups, uf.size[uf.find(1)])
```

Expected output:

```
True True False
True False
3 3
```

<details><summary>Hint 1</summary>

Only roots have a correct `size`. After a union, add the smaller size to the bigger root's size, and subtract 1 from `groups`.
</details>

<details><summary>Hint 2</summary>

Compare roots, never raw parents: two items in one group can have different parents. Test your `find` on a hand-made chain such as `[0, 0, 1, 2]` and print `parent` before and after.
</details>

---

## Level 2: Application

### Exercise 4: Search box suggestions

A shop's search box shows suggestions after every letter the customer types. Write `suggest(products, typed)`. It takes a list of product names and the text the customer types, and returns a list of `(prefix, suggestions)` pairs, one for each letter of `typed`:

- `prefix` is the text typed so far: `"m"`, then `"mo"`, and so on.
- `suggestions` is a list of up to 3 product names that start with `prefix`, in alphabetical order. It is empty if no product matches.

```python
products = ["mobile", "mouse", "moneypot", "monitor", "mousepad"]
for typed, words in suggest(products, "mouse"):
    print(typed, words)
for typed, words in suggest(["havana"], "hat"):
    print(typed, words)
```

Expected output:

```
m ['mobile', 'moneypot', 'monitor']
mo ['mobile', 'moneypot', 'monitor']
mou ['mouse', 'mousepad']
mous ['mouse', 'mousepad']
mouse ['mouse', 'mousepad']
h ['havana']
ha ['havana']
hat []
```

<details><summary>Hint 1</summary>

Do not restart from the root for every letter. Keep the current node, and move one child down each time a letter is typed. Once it becomes `None`, every later answer is empty.
</details>

<details><summary>Hint 2</summary>

Below the current node, run a DFS that visits children in `sorted()` order and stops as soon as it has 3 words. What is the cost per letter typed?
</details>

---

### Exercise 5: Count the friend circles

There are `n` people, numbered `0` to `n - 1`. The input is an `n` by `n` list of lists: `matrix[i][j]` is `1` when person `i` and person `j` are friends, and `0` otherwise. `matrix[i][i]` is always `1`. A friend circle is a group of people linked directly or through others.

Write `count_groups(matrix)` that returns the number of friend circles. Use your `UnionFind` from Exercise 3.

```python
print(count_groups([[1, 1, 0], [1, 1, 0], [0, 0, 1]]))
print(count_groups([[1, 0, 0], [0, 1, 0], [0, 0, 1]]))
print(count_groups([[1, 1, 1], [1, 1, 1], [1, 1, 1]]))
print(count_groups([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]))
```

Expected output:

```
2
3
1
2
```

<details><summary>Hint 1</summary>

The matrix is symmetric, so you only need the cells above the diagonal: `j` from `i + 1` to `n - 1`.
</details>

<details><summary>Hint 2</summary>

Start with `n` groups and let `union` subtract 1 each time it joins two of them. The answer is the counter at the end. Write the time complexity in terms of n.
</details>

---

### Exercise 6: Is it a tree?

Write `valid_tree(n, edges)`. The vertices are numbered `0` to `n - 1`, and `edges` is a list of undirected edges `[a, b]`. Return `True` if the edges form one tree: every vertex connected and no cycle. Otherwise return `False`.

```python
print(valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))
print(valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]))
print(valid_tree(4, [[0, 1], [2, 3]]))
print(valid_tree(1, []))
```

Expected output:

```
True
False
False
True
```

<details><summary>Hint 1</summary>

A tree with `n` vertices has exactly `n - 1` edges. If the count is wrong, you can answer at once without looking at the edges.
</details>

<details><summary>Hint 2</summary>

With exactly `n - 1` edges, the graph is a tree if and only if no edge closes a cycle. A `union` that returns `False` means a cycle.
</details>

---

## Level 3: Challenge

### Exercise 7: Replace with the root word

Write `replace_words(roots, sentence)`. `roots` is a list of short root words, and `sentence` is a string of lowercase words separated by single spaces. Replace every word in the sentence by the **shortest** root that it starts with. Words that start with no root stay as they are. Return the new sentence as a string.

```python
print(replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery"))
print(replace_words(["sun", "moon"], "sunflower moonlight sunny stars"))
print(replace_words(["ab", "abc"], "a abc abcd ab"))
```

Expected output:

```
the cat was rat by the bat
sun moon sun stars
a ab ab ab
```

<details><summary>Hint 1</summary>

Put the roots in a trie. For each word of the sentence, walk down its letters and stop at the first node with `is_end`: that is the shortest root.
</details>

<details><summary>Hint 2</summary>

If the walk falls off the trie before any `is_end`, keep the word. In the last test, `"a"` is not a root (only `"ab"` and `"abc"` are). Give the complexity in terms of the total letters in the roots and in the sentence.
</details>

---

### Exercise 8: Cheapest wiring

Houses stand at points `[x, y]` on a grid. Wiring two houses costs the distance along the grid lines between them: `abs(x_a - x_b) + abs(y_a - y_b)`. Write `min_cost_connect(points)` that takes the list of points and returns the lowest total cost to connect every house, directly or through others. Use Kruskal's algorithm.

```python
print(min_cost_connect([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]))
print(min_cost_connect([[3, 12], [-2, 5], [-4, 1]]))
print(min_cost_connect([[0, 0]]))
```

Expected output:

```
20
18
0
```

<details><summary>Hint 1</summary>

Any two houses could be wired, so build every pair as an edge `(cost, i, j)`: that is about n^2 / 2 edges. Sort them, then use union-find to skip pairs that are already connected.
</details>

<details><summary>Hint 2</summary>

Stop as soon as you have used `n - 1` edges. The sort makes this O(n^2 log n). A single house needs no wire, so the answer is 0.
</details>

---

## Project: Contacts and Circles

Build the two halves of a small contacts app: a search box over names, and friend circles that merge. Create `my-code/contacts.py`.

**Requirements**

- [ ] `ContactBook` stores names in lowercase in a trie whose nodes have `children`, `is_end` and `count` (how many names pass through the node)
- [ ] `add(name)` returns `False` for a name that is already stored, so counts stay correct
- [ ] `lookup(prefix, k=3)` returns the first `k` names in alphabetical order, and `count(prefix)` returns how many names start with the prefix in O(length of the prefix)
- [ ] `remove(name)` deletes a name, lowers the counts on its path and prunes branches no other name uses
- [ ] `Circles` is union-find over names: a dictionary gives each new name the next index. `connect(name_a, name_b)` joins two circles and returns `False` if they were already one, `same_circle(name_a, name_b)` returns `True` or `False`, `groups` counts the circles and `largest()` returns the size of the biggest circle
- [ ] A report prints lookups before and after a removal, each connection, two same-circle checks, the number of circles and the largest circle

Example report:

```
Contacts: 8
pr -> ['prakash', 'pranav', 'priya'] | 3 matches
r -> ['rahul', 'riya', 'rohan'] | 3 matches
after removing prakash, pr -> ['pranav', 'priya'] | 2 matches
connect priya-rahul: new link
connect rahul-riya: new link
connect pooja-sameer: new link
connect riya-priya: already in one circle
priya and riya same circle? True
priya and pooja same circle? False
circles: 5 | largest: 3
```

The names are Priya, Pranav, Prakash, Pooja, Rahul, Riya, Rohan and Sameer. Add all 8 to the contact book and to `Circles` before making the connections.

<details><summary>Hint 1</summary>

With counts in the nodes, removing is simpler than the recursive version in the lesson: walk down the name, subtract 1 from each node's count, and as soon as a child's count reaches 0, delete that child and stop: nothing below it is used.
</details>

<details><summary>Hint 2</summary>

For `Circles`, keep `index = {}` and grow `parent` and `size` with `append` when a name is seen for the first time, adding 1 to `groups`. `largest()` is the biggest `size` among the roots.
</details>

**Extensions**

- Store a call count for each contact and make `lookup` return the most-called names first, using `heapq.nlargest` (Topic 11).
- Read the friendships from a CSV file and print every circle as a sorted list of names.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Contacts and Circles prints the full report
- [ ] Drew the trie for `car`, `cat`, `cart` and the union-find forest after each union from the lesson, without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Back to the DSA track overview](../README.md)
