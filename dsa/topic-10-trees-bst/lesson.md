# Topic 10: Trees and Binary Search Trees

Lists, stacks and queues keep items in a line. Many things in real life are not a line: a company has a boss, managers under the boss and staff under each manager; a computer has folders inside folders. These shapes are **trees**, and they are the most common data structure in coding interviews after arrays and hash maps. This topic teaches you the words used to describe a tree, how to build one in Python, the four ways to visit every node, and how to solve tree problems with short recursive functions. You will then learn the **binary search tree**, which keeps its values in sorted order so you can search, insert and delete in O(log n) time when the tree stays balanced. Every section draws the tree first, because interviewers expect you to sketch one before you code.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Name the parts of a tree: root, parent, child, leaf, edge, subtree, depth, height and level
- Write a `TreeNode` class and build a binary tree by hand and from a list
- Visit every node in preorder, inorder, postorder and level order, and say when to use each
- Solve tree problems with recursion: maximum depth, sum, counting leaves, mirroring and path sums
- Explain why a balanced tree is fast and a skewed tree is slow
- Search, insert and delete in a binary search tree, including the three delete cases
- Check whether a tree is a valid binary search tree using min and max bounds
- Find the lowest common ancestor of two nodes in a binary search tree
- Save a tree as a list and build it back again
- State the time and space complexity of every tree operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Tree** | Nodes joined by edges, with one top node and no loops | a company org chart |
| **Node** | One item in the tree, holding a value and links to its children | a folder |
| **Edge** | The link between a parent and a child | "Priya manages Ravi" |
| **Root** | The single node at the top, with no parent | the CEO |
| **Parent and child** | A node directly above another is its parent; the one below is its child | `Documents` is the parent of `Photos` |
| **Siblings** | Nodes that share the same parent | `B` and `C` under `A` |
| **Leaf** | A node with no children | a file, not a folder |
| **Subtree** | A node together with everything below it | one manager's whole team |
| **Depth of a node** | The number of edges from the root down to that node | the root has depth 0 |
| **Height of a tree** | The number of nodes on the longest path from the root to a leaf (this track counts nodes) | a tree with only a root has height 1 |
| **Level** | All nodes with the same depth | everyone who reports directly to the CEO |
| **Binary tree** | A tree where each node has at most two children, called left and right | a yes-or-no question tree |
| **Traversal** | Visiting every node exactly once in a fixed order | printing every file name |
| **Depth-first search (DFS)** | A traversal that goes all the way down one branch before trying the next | preorder, inorder, postorder |
| **Breadth-first search (BFS)** | A traversal that visits the tree level by level, using a queue | level order |
| **Balanced tree** | A tree where, at every node, the left and right heights differ by at most 1 | height about log2 n |
| **Self-balancing tree** | A BST that reshapes itself after inserts and deletes so its height stays near log2 n | red-black tree, B-tree |
| **Skewed tree** | A tree where every node has only one child, so it looks like a linked list | height n |
| **Binary search tree (BST)** | A binary tree where everything in a node's left subtree is smaller and everything in its right subtree is bigger | a sorted phone book as a tree |
| **Inorder successor** | The next bigger value in a BST: the smallest value in the right subtree | the successor of 3 is 4 |
| **Inorder predecessor** | The next smaller value in a BST: the largest value in the left subtree | the predecessor of 8 is 7 |
| **Mirror (invert)** | Swap the left and right child of every node | the org chart seen in a mirror |
| **Root-to-leaf path** | A path that starts at the root and ends at a leaf | `5, 4, 11, 2` |
| **Lowest common ancestor (LCA)** | The deepest node that has both given nodes in its subtree | the closest shared manager |
| **Serialise** | Turn a structure into a flat form, such as a list or text, so it can be saved or sent | `["A", "B", None]` |
| **Deserialise** | Build the structure back from its flat form | `build_tree(saved)` |

Terms used from earlier: class and `__init__` (Day 13); the call stack (Day 10, Topic 1); recursion (Topic 7); queue and `collections.deque` (Topic 5); node and link (Topic 6); halving the search space (Topic 9); JSON and `json.dumps` (Day 6, Day 11).

## Recall

1. Every recursive function needs two parts. What are they?
2. Why is `deque.popleft()` better than `list.pop(0)` for a queue?
3. Binary search on a sorted list of one million items takes at most about how many steps?

<details>
<summary>Answers</summary>

1. A base case that stops the recursion, and a recursive case that calls the function on a smaller problem (Topic 7).
2. `popleft()` is O(1). `pop(0)` shifts every remaining item one place to the left, which is O(n) (Topic 5).
3. About 20, because each step halves the items that are left and 2^20 is about one million (Topic 9).

</details>

---

## 1. What Is a Tree?

Picture a company org chart. The CEO sits at the top. Two managers report to the CEO. Each manager has a few people in their team. Every person except the CEO has exactly one boss, and nobody is their own boss's boss. That shape, one top item that branches downward with no loops, is a **tree**.

![A company org chart drawn as a tree. Meera the CEO is the root at the top. Priya in Engineering and Karan in Sales report to her. Ravi, Sara and Tom report to Priya; Uma and Vik report to Karan. The five people at the bottom have nobody reporting to them, so they are leaves.](images/org-chart.svg)

The links always point from a boss down to the people they manage. To find who Ravi reports to, you follow the link up. To list everyone in Priya's team, you start at Priya and follow every link down. Almost every tree question is one of these two walks.

```python
org = {
    "Meera (CEO)": ["Priya (Eng)", "Karan (Sales)"],
    "Priya (Eng)": ["Ravi", "Sara", "Tom"],
    "Karan (Sales)": ["Uma", "Vik"],
}

def team(boss, depth=0):
    print("  " * depth + boss)
    for person in org.get(boss, []):        # nobody listed: this person is a leaf
        team(person, depth + 1)

team("Meera (CEO)")
```

Output:

```
Meera (CEO)
  Priya (Eng)
    Ravi
    Sara
    Tom
  Karan (Sales)
    Uma
    Vik
```

The function prints a person, then calls itself on each of their reports. A tree is made of smaller trees, so recursive code fits it naturally.

### Folder trees

Your computer stores files the same way. The drive is the root. Each folder can hold files and more folders. A file is a leaf: it holds nothing. The path `C:/Users/asha/Photos/beach.jpg` is the list of nodes you pass through, from the root down to the leaf.

![A folder tree. The drive C: is the root. It holds Users and Windows. Users holds asha, which holds Photos and notes.txt. Photos holds beach.jpg and cat.png, and Windows holds system.dll. The path C:/Users/asha/Photos/beach.jpg is highlighted from the root down to the leaf.](images/folder-tree.svg)

To count the files in a folder, ask each child to count its own files and add the answers. The question "how many files are in this folder?" is the same question for every folder, only smaller. That is why tree code is almost always recursive.

---

## 2. Tree Vocabulary

Interviewers use these words without explaining them, so learn them on one picture. Here is a small tree with seven nodes.

![A binary tree with root A, children B and C, and leaves D, E, F and G. Depth labels on the left show depth 0 for A, 1 for B and C, and 2 for the leaves. A dashed outline marks the subtree of B, which is B, D and E. C is labelled the parent of F and G. A bracket on the right shows the height is 3. The tree has 7 nodes and 6 edges.](images/tree-vocab.svg)

- The **root** is the top node, `A`. It has no parent.
- An **edge** is one link, such as `A` to `B`. A tree with `n` nodes always has `n - 1` edges.
- `A` is the **parent** of `B` and `C`. `B` and `C` are its **children**, and they are **siblings**.
- A **leaf** has no children: `D`, `E`, `F` and `G`.
- The **subtree** of `B` is `B` with everything below it: `B`, `D` and `E`.
- The **depth** of a node counts the edges from the root to it. `A` has depth 0, `B` has depth 1, `D` has depth 2.
- A **level** is every node with the same depth. Level 2 is `D`, `E`, `F`, `G`.
- The **height** of the tree is the number of nodes on the longest root-to-leaf path. Here it is 3.

Some books count height in edges instead of nodes, which gives 2 for this tree. Both are fine. Say which one you mean in an interview. This track counts nodes, because that is what the usual `max_depth` function returns.

---

## 3. Binary Trees and the TreeNode Class

A **binary tree** is a tree where each node has at most two children, called `left` and `right`. Most interview tree questions use binary trees. Each node is a small object with three fields: its value and two links. A missing child is `None`.

![Each TreeNode drawn as three cells: a left link, the value and a right link. Root points to A. A's links point to B and C. B's links point to D and E. C's left link is None and its right link points to F. D, E and F have None in both links.](images/treenode-links.svg)

This is just like a linked list node from Topic 6, but with two `next` links instead of one.

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val!r})"

#         A
#       /   \
#      B     C
#     / \     \
#    D   E     F
root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E")),
                TreeNode("C", None, TreeNode("F")))

print(root.val, root.left.val, root.right.val)
print(root.left.left, root.right.left)
print(root.right.right.val)
```

Output:

```
A B C
TreeNode('D') None
F
```

The variable `root` is the whole tree. You reach every other node by following `left` and `right` links from it. There is no index: you cannot jump to "node 5" in O(1) like in a list.

### Building a tree from a list

Typing nested `TreeNode(...)` calls gets tiring. Interview sites write a tree as a list in **level order**: the root, then the next level from left to right, and so on, with `None` for a missing child. This function builds the tree from such a list using a queue. It takes the nodes in order and gives each one its next two values as children.

![The level-order list A, B, C, D, E, None, F becomes a tree. A takes the next two values, B and C, as its children. B takes D and E. C takes None and F, so C has no left child and F as its right child.](images/build-from-list.svg)

```python
from collections import deque

def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    waiting = deque([root])                 # nodes still waiting for their children
    i = 1
    while waiting and i < len(values):
        node = waiting.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            waiting.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            waiting.append(node.right)
        i += 1
    return root

letters = build_tree(["A", "B", "C", "D", "E", None, "F"])
print(letters.left.right, letters.right.right)
```

Output:

```
TreeNode('E') TreeNode('F')
```

This builds the same tree as before. Building is O(n) time and O(n) space. We will use `build_tree` for the rest of the topic.

---

## 4. Depth-First Traversals

A **traversal** visits every node once. **Depth-first** traversals go all the way down the left side first, then come back up and try the right side. There are three of them, and they differ only in **when you record the node itself**.

![The same tree three times with the visit order written beside each node. Preorder visits A, B, D, E, C, F. Inorder visits D, B, E, A, C, F. Postorder visits D, E, B, F, C, A.](images/dfs-orders.svg)

| Order | Rule | Visits for our tree |
|---|---|---|
| Preorder | node, then left, then right | A B D E C F |
| Inorder | left, then node, then right | D B E A C F |
| Postorder | left, then right, then node | D E B F C A |

The names tell you where the node goes: **pre** means before its children, **in** means in the middle, **post** means after.

```python
def preorder(node, out):
    if node is None:                        # base case: an empty tree has nothing to visit
        return out
    out.append(node.val)                    # node first
    preorder(node.left, out)
    preorder(node.right, out)
    return out

def inorder(node, out):
    if node is None:
        return out
    inorder(node.left, out)
    out.append(node.val)                    # node in the middle
    inorder(node.right, out)
    return out

def postorder(node, out):
    if node is None:
        return out
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.val)                    # node last
    return out

print("pre: ", preorder(letters, []))
print("in:  ", inorder(letters, []))
print("post:", postorder(letters, []))
```

Output:

```
pre:  ['A', 'B', 'D', 'E', 'C', 'F']
in:   ['D', 'B', 'E', 'A', 'C', 'F']
post: ['D', 'E', 'B', 'F', 'C', 'A']
```

Each traversal visits every node once: **O(n) time**. The recursion goes as deep as the tree is tall, so the space is **O(h)**, where `h` is the height. That is O(log n) for a balanced tree and O(n) for a skewed one.

When to use each one:

- **Preorder**: copy a tree, or save it to a file, because the parent comes before its children. Printing a folder tree with indentation is preorder.
- **Inorder**: read a binary search tree in sorted order (Section 10).
- **Postorder**: when a node needs answers from its children first. Deleting a folder must delete its contents before the folder itself. Working out a folder's total size adds up the children first.

### Walking around the tree

A quick trick for whiteboards: draw a line that walks around the outside of the tree, starting at the root on its left side and keeping the tree on your right hand. You pass each node three times. Write it down when you pass its **left side** for preorder, its **bottom** for inorder, and its **right side** for postorder.

![A dashed line walks around the outside of the tree, starting at the left of A and ending at its right. Each node is passed three times. A blue dot on its left side marks the preorder moment, a yellow dot below marks the inorder moment, and a green dot on its right marks the postorder moment.](images/euler-walk.svg)

You can also write preorder without recursion, using a stack from Topic 5. Push the right child before the left child, so the left one is popped first:

```python
def preorder_iterative(root):
    if root is None:
        return []
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:
            stack.append(node.right)        # pushed first, popped later
        if node.left:
            stack.append(node.left)
    return out

print(preorder_iterative(letters))
```

Output:

```
['A', 'B', 'D', 'E', 'C', 'F']
```

Interviewers sometimes ask for the iterative version because very deep trees can hit Python's recursion limit of about 1,000 calls.

---

## 5. Breadth-First Traversal: Level by Level

![Level order with a queue. The tree A, B, C, D, E, F is drawn on the left. On the right, each round starts with the queue holding exactly one level: first A, then B and C, then D, E and F. Each round empties those nodes into a level list and adds their children to the back of the queue.](images/bfs-queue.svg)

**Breadth-first search (BFS)**, also called **level order**, visits the root, then every node on level 1, then every node on level 2, and so on. It is how you would read an org chart aloud: first the CEO, then everyone who reports to the CEO, then the next layer.

BFS uses a **queue**, first in first out (Topic 5). Put the root in. Then repeat: take a node from the front, record it, and add its children to the back. The children of level 1 join the queue behind every other node of level 1, so the levels come out in order.

To group the nodes by level, note how many nodes are in the queue at the start of each round. Exactly that many belong to the current level.

```python
def level_order(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):         # only the nodes on this level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels

print(level_order(letters))
```

Output:

```
[['A'], ['B', 'C'], ['D', 'E', 'F']]
```

Time is **O(n)**, because each node enters and leaves the queue once. Space is **O(w)**, where `w` is the widest level. In a full tree the bottom level holds about half the nodes, so the space is O(n) in the worst case.

BFS answers "level" questions directly: the right side view of a tree (the last node of each level), the average of each level, or the minimum depth (the first level that contains a leaf). Topic 12 uses the same queue idea to find shortest paths in graphs.

---

## 6. Recursion on Trees

Most tree questions are solved by a short recursive function. Each call handles one node and trusts its two children to handle their own subtrees. The answers then flow up from the leaves to the root.

![max_depth on the tree 4, 9, 2, 3, 7, 1. Each node shows in green the number its call returns. The empty right child of 9 returns 0. The leaves 3, 7 and 1 return 1. Nodes 9 and 2 return 2, and the root 4 returns 1 plus the bigger of 2 and 2, which is 3.](images/depth-returns.svg)

Almost every tree problem has the same three-line shape:

1. **Base case**: what is the answer for an empty tree (`None`)?
2. **Ask the children**: call the function on `node.left` and `node.right`.
3. **Combine**: build this node's answer from the two child answers and `node.val`.

Trust the recursion. You do not need to trace the whole tree in your head. Only ask: "if my children already gave me the right answers, how do I combine them?"

Maximum depth is the classic example. An empty tree has depth 0. Any other tree is 1 (this node) plus the deeper of its two subtrees. Think of a manager asking each of their two team leads "how many layers are under you?" and adding one for themselves.

```python
def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))

def tree_sum(node):
    if node is None:
        return 0
    return node.val + tree_sum(node.left) + tree_sum(node.right)

def count_leaves(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1                            # a leaf counts itself
    return count_leaves(node.left) + count_leaves(node.right)

#         4
#       /   \
#      9     2
#     /     / \
#    3     7   1
nums = build_tree([4, 9, 2, 3, None, 7, 1])
print(max_depth(nums), tree_sum(nums), count_leaves(nums))
print(max_depth(letters), max_depth(None))
```

Output:

```
3 26 3
3 0
```

Each function visits every node once: **O(n) time, O(h) space** for the call stack. Notice that these are all postorder: a node waits for both children's answers before it computes its own.

### Mirror a tree

To **mirror** (or **invert**) a tree, swap the left and right child of every node. The left side becomes the right side, like holding the org chart up to a mirror. This is a famous interview question because the answer is only a few lines.

![Mirroring the tree. Before: 4 has left subtree 9 with child 3, and right subtree 2 with children 7 and 1. After: the subtrees swap sides at every node, so 2 with children 1 and 7 is on the left and 9 with child 3 is on the right.](images/mirror.svg)

```python
def mirror(node):
    if node is None:
        return None
    node.left, node.right = mirror(node.right), mirror(node.left)
    return node

print(level_order(nums))
mirror(nums)
print(level_order(nums))
mirror(nums)                                # mirror again to get the original back
```

Output:

```
[[4], [9, 2], [3, 7, 1]]
[[4], [2, 9], [1, 7, 3]]
```

The right-hand side of the swap is worked out first, so both children are mirrored before they are stored. Time O(n), space O(h).

---

## 7. Balanced and Skewed Trees

The height of a tree decides how fast it is. Most tree operations walk one path from the root down, so they cost O(h).

![The values 1 to 7 in two shapes. Inserted as 4, 2, 6, 1, 3, 5, 7 they form a balanced tree of height 3. Inserted as 1 to 7 in order, each node becomes the right child of the last, a skewed chain of height 7. A million nodes would need about 20 levels balanced, but a million levels skewed.](images/balanced-skewed.svg)

A **balanced** tree spreads its nodes out. Each level holds twice as many nodes as the one above, so 15 nodes fit in 4 levels and a million nodes fit in about 20. A **skewed** tree gives every node only one child. It is really a linked list, and its height equals the number of nodes.

```python
balanced = build_tree(list(range(1, 16)))   # 15 nodes, every level full

chain = TreeNode(1)                         # 15 nodes, each one the right child of the last
tail = chain
for v in range(2, 16):
    tail.right = TreeNode(v)
    tail = tail.right

print("balanced height:", max_depth(balanced))
print("skewed height:  ", max_depth(chain))
```

Output:

```
balanced height: 4
skewed height:   15
```

Same 15 values, but finding the bottom node takes 4 steps in one tree and 15 in the other. With a million nodes it is 20 steps against a million.

### Checking if a tree is balanced

A tree is **balanced** if, at every node, the heights of the left and right subtrees differ by at most 1. Checking the heights separately at every node would repeat work and cost O(n^2). The fast way computes the height and the check in the same postorder pass, and returns `-1` as a signal meaning "already unbalanced, stop".

```python
def height_or_fail(node):
    if node is None:
        return 0
    left = height_or_fail(node.left)
    if left == -1:
        return -1
    right = height_or_fail(node.right)
    if right == -1 or abs(left - right) > 1:
        return -1
    return 1 + max(left, right)

def is_balanced(root):
    return height_or_fail(root) != -1

print(is_balanced(balanced), is_balanced(chain), is_balanced(nums))
```

Output:

```
True False True
```

One pass, so O(n) time and O(h) space.

---

## 8. The Binary Search Tree Property

A **binary search tree (BST)** is a binary tree that keeps its values in sorted order. It does this with one rule that must hold at every node.

![A binary search tree with root 8. Everything in the left subtree, 3, 1, 6, 4 and 7, is smaller than 8 and drawn in blue. Everything in the right subtree, 10, 14 and 13, is bigger than 8 and drawn in green. The same rule holds again at every node.](images/bst-property.svg)

The rule, at every node:

- every value in the **left** subtree is **smaller** than the node, and
- every value in the **right** subtree is **bigger** than the node.

The rule is about the **whole** subtree, not only the direct children. In the tree below, everything left of 8 is smaller than 8, including 7, which is two levels down.

This rule turns a tree into a sorted structure. It works like the binary search from Topic 9: at each node, one comparison tells you which half to throw away. Think of a librarian sorting returned books: "earlier in the alphabet than this shelf? Go left. Later? Go right."

```python
#            8
#          /   \
#         3     10
#        / \      \
#       1   6      14
#          / \    /
#         4   7  13
bst = build_tree([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])

def smallest(node):
    while node.left:                        # keep going left
        node = node.left
    return node.val

def largest(node):
    while node.right:                       # keep going right
        node = node.right
    return node.val

print(smallest(bst), largest(bst))
print(inorder(bst, []))
```

Output:

```
1 14
[1, 3, 4, 6, 7, 8, 10, 13, 14]
```

The smallest value is the leftmost node and the largest is the rightmost. Each costs O(h). The inorder traversal of a BST comes out sorted; Section 10 explains why.

BSTs normally do not store duplicates. If you need them, keep a count in each node, or send equal values consistently to one side.

---

## 9. Searching and Inserting in a BST

Searching a BST is binary search on a tree. Each comparison sends you left or right, and the whole subtree on the other side is never looked at.

![Searching the BST for 6. At 8, 6 is smaller, so go left. At 3, 6 is bigger, so go right. The next node is 6: found in 3 steps. The other subtrees are never looked at.](images/bst-search.svg)

To **search** for a value, start at the root and compare:

- equal: found it;
- smaller: go left;
- bigger: go right;
- you fell off the tree (`None`): the value is not there.

You only ever walk down one path, so the cost is O(h): O(log n) when the tree is balanced.

```python
def search(node, target):
    steps = 0
    while node:
        steps += 1
        if target == node.val:
            return True, steps
        node = node.left if target < node.val else node.right
    return False, steps

print(search(bst, 6))
print(search(bst, 13))
print(search(bst, 5))
```

Output:

```
(True, 3)
(True, 4)
(False, 4)
```

Searching for 6 compares with 8 (go left), 3 (go right), then 6 (found). Searching for 5 ends at 4, whose right child is empty, so 5 is not in the tree. The loop version uses O(1) extra space.

### Inserting a value

![Inserting 5 into the BST. 5 is smaller than 8, go left. 5 is bigger than 3, go right. 5 is smaller than 6, go left. 5 is bigger than 4, and 4 has no right child, so 5 becomes the new right child of 4. No other node moves.](images/bst-insert.svg)

**Insert** walks the same path as search. When it falls off the tree, that empty spot is exactly where the new value belongs. A new value always becomes a **leaf**. The existing nodes never move.

```python
def insert(node, val):
    if node is None:
        return TreeNode(val)                # the empty spot: put the new leaf here
    if val < node.val:
        node.left = insert(node.left, val)
    elif val > node.val:
        node.right = insert(node.right, val)
    return node                             # equal values are ignored: no duplicates

insert(bst, 5)
print(search(bst, 5))
print(level_order(bst))
```

Output:

```
(True, 5)
[[8], [3, 10], [1, 6, 14], [4, 7, 13], [5]]
```

5 is smaller than 8, bigger than 3, smaller than 6 and bigger than 4, so it becomes the right child of 4. Time O(h), space O(h) for the recursion.

The order of inserts decides the shape. Inserting values in sorted order gives a skewed tree:

```python
def build_bst(values):
    root = None
    for v in values:
        root = insert(root, v)
    return root

print(max_depth(build_bst([4, 2, 6, 1, 3, 5, 7])))
print(max_depth(build_bst([1, 2, 3, 4, 5, 6, 7])))
```

Output:

```
3
7
```

Same seven values, height 3 or height 7. Real databases use **self-balancing trees**, such as red-black trees and B-trees, that rearrange their nodes after each insert or delete to keep the height near log n. You will not be asked to code those in an interview, but you should know they exist and why.

---

## 10. Inorder of a BST Is Sorted

Inorder visits the left subtree, then the node, then the right subtree. In a BST that means "everything smaller, then me, then everything bigger", at every node. So **inorder traversal of a BST visits the values in sorted order**.

![The BST drawn so that each node sits above its place in sorted order. Dashed lines drop from every node to a row below, which reads 1, 3, 4, 5, 6, 7, 8, 10, 13, 14 from left to right: the inorder traversal, in sorted order.](images/inorder-sorted.svg)

If you shine a light from above, each node drops a shadow on a line below the tree. In a BST the shadows land in sorted order from left to right, and inorder reads them in exactly that order.

```python
print(inorder(bst, []))
```

Output:

```
[1, 3, 4, 5, 6, 7, 8, 10, 13, 14]
```

This fact solves many interview questions. "Find the kth smallest value" becomes "do an inorder walk and stop at the kth node". This version uses a stack instead of recursion, so it can stop early without visiting the rest of the tree:

```python
def kth_smallest(root, k):
    stack, node = [], root
    while stack or node:
        while node:                         # go as far left as possible
            stack.append(node)
            node = node.left
        node = stack.pop()                  # the next value in sorted order
        k -= 1
        if k == 0:
            return node.val
        node = node.right

print(kth_smallest(bst, 1), kth_smallest(bst, 3), kth_smallest(bst, 10))
```

Output:

```
1 4 14
```

Time O(h + k): it walks down to the smallest value, then takes k steps. Space O(h) for the stack.

---

## 11. Deleting from a BST

Deleting is the hardest BST operation, because the tree must stay a valid BST afterwards. First find the node, the same way as search. What happens next depends on how many children the node has.

![The two easy delete cases. Case 1: 7 is a leaf under 6, so it is simply removed and 6 keeps only its left child 4. Case 2: 14 has one child, 13, so 13 moves up and becomes the right child of 10.](images/bst-delete-simple.svg)

There are three cases:

1. **The node is a leaf.** Just remove it: its parent's link becomes `None`.
2. **The node has one child.** Replace the node with that child. The whole subtree moves up one level, and it is still in the right place.
3. **The node has two children.** You cannot simply remove it, because two subtrees would need one parent link.

Think of a manager leaving a company. If they have no team, their desk is cleared. If they have one team lead, that lead takes over. If they have two teams, someone has to step into the exact position, as explained below.

```python
def delete(node, val):
    if node is None:
        return None                         # not found: nothing to do
    if val < node.val:
        node.left = delete(node.left, val)
    elif val > node.val:
        node.right = delete(node.right, val)
    else:
        if node.left is None:               # case 1 and case 2: zero or one child
            return node.right
        if node.right is None:
            return node.left
        successor = node.right              # case 3: smallest value on the right
        while successor.left:
            successor = successor.left
        node.val = successor.val            # copy it up...
        node.right = delete(node.right, successor.val)   # ...then delete the copy
    return node

tree = build_bst([8, 3, 10, 1, 6, 14, 4, 7, 13])
delete(tree, 7)                             # case 1: a leaf
delete(tree, 14)                            # case 2: one child, 13
print(level_order(tree))
```

Output:

```
[[8], [3, 10], [1, 6, 13], [4]]
```

Cases 1 and 2 share code: if the left child is missing, return the right child, which is `None` for a leaf. The parent's call stores whatever comes back, so the link is updated on the way back up.

### Two children: use the successor

For case 3, find the **inorder successor**: the smallest value in the node's right subtree. Go right once, then left as far as you can. The successor is bigger than everything on the left and smaller than everything else on the right, so it can sit in the deleted node's place without breaking the rule. Copy its value into the node, then delete the successor from the right subtree. The successor has no left child, so that second delete is always case 1 or case 2.

![Deleting 3, which has two children, in three frames. Frame 1: find the successor by going right once to 6, then left to 4. Frame 2: copy 4 into the node that held 3. Frame 3: delete the old 4, a leaf. The tree now reads 1, 4, 6, 8, 10, 13 in order.](images/bst-delete-two.svg)

```python
delete(tree, 3)                             # case 3: two children, successor is 4
print(level_order(tree))
print(inorder(tree, []))
```

Output:

```
[[8], [4, 10], [1, 6, 13]]
[1, 4, 6, 8, 10, 13]
```

The inorder list is still sorted, which proves the tree is still a valid BST. Deleting costs O(h) time: one walk down to find the node and one more to find the successor. You could use the **inorder predecessor** instead (the largest value on the left); both are correct.

---

## 12. Validating a BST

"Is this binary tree a valid BST?" is one of the most asked tree questions. The tempting answer checks only that each left child is smaller and each right child is bigger. That is **wrong**. In the tree below every parent-child pair looks fine, but 6 sits in the right subtree of 10, where every value must be bigger than 10.

![The trap tree 10, 5, 15, 6, 20 with the allowed range written beside each node. The root allows anything. 5 must be under 10. 15 must be above 10. 6 is the left child of 15, so it must be between 10 and 15, but 6 is less than 10, so it is shown in red and the tree is not a valid BST. 20 must be above 15.](images/validate-bounds.svg)

The fix is to pass down the **range** each node must fall into. The root can be anything. Going left, the parent's value becomes the new upper bound. Going right, it becomes the new lower bound. A node outside its range breaks the rule.

```python
def is_valid_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return (is_valid_bst(node.left, low, node.val) and
            is_valid_bst(node.right, node.val, high))

trap = build_tree([10, 5, 15, None, None, 6, 20])

def only_checks_children(node):             # the wrong idea, for comparison
    if node is None:
        return True
    if node.left and node.left.val >= node.val:
        return False
    if node.right and node.right.val <= node.val:
        return False
    return only_checks_children(node.left) and only_checks_children(node.right)

print(only_checks_children(trap), is_valid_bst(trap))
print(is_valid_bst(bst), is_valid_bst(nums))
```

Output:

```
True False
True False
```

The wrong check says `True` for the trap; the range check catches it. Time O(n), space O(h). Another correct way: do an inorder traversal and check that each value is bigger than the one before it.

---

## 13. Lowest Common Ancestor in a BST

The **lowest common ancestor (LCA)** of two nodes is the deepest node that has both of them below it (a node counts as below itself). In an org chart it is the closest manager that both people report to, directly or indirectly. If two engineers disagree, their LCA is the person who decides.

![Finding the lowest common ancestor of 4 and 7 in the BST. At 8, both are smaller, so go left. At 3, both are bigger, so go right. At 6, 4 is smaller and 7 is bigger, so they split here: 6 is the lowest common ancestor.](images/lca-bst.svg)

In a general binary tree you need a full search. In a BST the sorted rule makes it simple. Start at the root:

- both values smaller than the node: the LCA is on the left, go left;
- both values bigger: go right;
- otherwise the two values **split** here, one on each side (or one of them is this node). This node is the LCA.

```python
def lca_bst(node, p, q):
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val                 # the split point
    return None

print(lca_bst(bst, 4, 7))
print(lca_bst(bst, 4, 13))
print(lca_bst(bst, 5, 6))
```

Output:

```
6
8
6
```

For 4 and 7, both are smaller than 8 (go left), both bigger than 3 (go right), and at 6 they split. For 5 and 6, the path stops at 6 itself, because a node is its own ancestor. Time O(h), space O(1).

---

## 14. Path Sum

A **root-to-leaf path** starts at the root and ends at a leaf. "Is there a root-to-leaf path whose values add up to a target?" is a classic. Picture a game where each choice adds points and you finish at a leaf: can a player end with exactly 22 points?

![Path sum with target 22. The remaining amount is passed down: 22 minus 5 leaves 17, minus 4 leaves 13, minus 11 leaves 2, and minus 2 leaves 0 at a leaf, so the green path 5, 4, 11, 2 adds up to 22.](images/path-sum.svg)

Pass the **remaining** amount down the tree. At each node, subtract its value. At a leaf, check whether exactly zero is left.

```python
#            5
#          /   \
#         4     8
#        /     / \
#      11    13   4
#      / \         \
#     7   2         1
game = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])

def has_path_sum(node, remaining):
    if node is None:
        return False
    remaining -= node.val
    if node.left is None and node.right is None:
        return remaining == 0               # only check at a leaf
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)

print(has_path_sum(game, 22), has_path_sum(game, 18), has_path_sum(game, 9))
```

Output:

```
True True False
```

22 is `5 + 4 + 11 + 2` and 18 is `5 + 8 + 4 + 1`. 9 is `5 + 4`, but 4 is not a leaf, so that path does not count. Time O(n), space O(h).

To list every matching path, keep the current path in a list. Add the node on the way down and remove it on the way back up. This is the backtracking pattern from Topic 7.

```python
def all_path_sums(root, target):
    found, path = [], []

    def walk(node, remaining):
        if node is None:
            return
        path.append(node.val)
        remaining -= node.val
        if node.left is None and node.right is None and remaining == 0:
            found.append(path[:])           # save a copy of the current path
        walk(node.left, remaining)
        walk(node.right, remaining)
        path.pop()                          # undo before going back up

    walk(root, target)
    return found

print(all_path_sums(game, 22))
print(all_path_sums(game, 26))
```

Output:

```
[[5, 4, 11, 2]]
[[5, 8, 13]]
```

---

## 15. Serialising a Tree as a List

Objects in memory disappear when a program stops. To save a tree to a file, or send it to another computer, you **serialise** it: turn it into a flat list or string. To **deserialise** is to build the tree back. This is exactly the list format that `build_tree` reads.

![Saving the tree A, B, C, D, E, F as the level-order list A, B, C, D, E, None, F, where None marks the missing left child of C. build_tree reads the list and builds the same tree back.](images/serialise.svg)

Walk the tree in level order. Write each node's value, and write `None` for every missing child so the shape is kept. At the end, drop the `None` values at the tail, because they carry no information.

```python
def serialise(root):
    out = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)             # missing children are queued as None
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out

saved = serialise(letters)
print(saved)
copy = build_tree(saved)
print(serialise(copy) == saved, copy is letters)
```

Output:

```
['A', 'B', 'C', 'D', 'E', None, 'F']
True False
```

The copy has the same shape and values but is a new set of objects. A list like this is easy to save with `json.dumps` (Day 11), where `None` becomes `null`.

Both directions are O(n) time and O(n) space. A preorder list with a marker such as `"#"` for `None` also works and is another common interview answer.

---

## 16. Big O of Tree Operations

Here `n` is the number of nodes and `h` is the height. In a balanced tree `h` is about log2 n. In a skewed tree `h` is n.

| Operation | Time | Balanced | Skewed | Extra space |
|---|---|---|---|---|
| Any traversal (pre, in, post, level) | O(n) | O(n) | O(n) | O(h) recursion, O(w) for BFS |
| Max depth, sum, count, mirror | O(n) | O(n) | O(n) | O(h) |
| Validate a BST | O(n) | O(n) | O(n) | O(h) |
| BST search, min, max | O(h) | O(log n) | O(n) | O(1) with a loop |
| BST insert, delete | O(h) | O(log n) | O(n) | O(h) recursive, O(1) with a loop |
| LCA in a BST | O(h) | O(log n) | O(n) | O(1) |
| kth smallest in a BST | O(h + k) | O(log n + k) | O(n) | O(h) |
| Serialise, deserialise | O(n) | O(n) | O(n) | O(n) |

Compare a BST with the structures you already know:

| Structure | Search | Insert | Delete | Keeps order? |
|---|---|---|---|---|
| Sorted list | O(log n) | O(n), shifts items | O(n) | yes |
| Hash map (dict) | O(1) average | O(1) average | O(1) average | no |
| Balanced BST | O(log n) | O(log n) | O(log n) | yes |

A balanced BST is the only one that is fast at everything **and** keeps the values sorted. That is why it is used for "find all prices between 100 and 200" or "the next booking after 3 pm".

### Trees in real software

| Where | What the tree is | Why a tree |
|---|---|---|
| File systems | folders inside folders | a path is a walk from the root to a leaf |
| Web pages (HTML DOM) | tags inside tags, `<body>` holds `<div>` holds `<p>` | the browser draws the page by walking the tree |
| Database indexes | B-trees: wide, balanced trees with many keys per node | find a row among billions in 3 or 4 disk reads |
| Machine learning | decision trees ask yes-or-no questions at each node | a prediction is one walk from the root to a leaf |
| Compilers and calculators | expression trees, `(2 + 3) * 4` | postorder evaluates children before the operator |
| Company apps | org charts, comment threads, product categories | parent and child links with no loops |
| Autocomplete | tries, trees of letters | Topic 15 |
| Task schedulers | heaps, trees stored in a list | Topic 11 |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `return node.val + total(node.left)` with no `None` check | `AttributeError: 'NoneType' object has no attribute 'val'` | the recursion reached an empty child | start with `if node is None: return 0` |
| `if node.left.val < node.val` in a BST check | wrong answer: accepts invalid trees | only compares parent and child, not the whole subtree | pass `low` and `high` bounds down |
| `insert(root, 5)` on an empty tree, ignoring the result | the tree stays empty | the new root is returned, not stored | `root = insert(root, 5)` |
| `queue.pop(0)` in level order | slow: O(n^2) on wide trees | every `pop(0)` shifts the list | `deque` and `popleft()` |
| `found.append(path)` in path sum | every saved path is empty at the end | it saves the same list object, which is later emptied | `found.append(path[:])` |
| a recursive traversal of a 5,000-node skewed tree | `RecursionError: maximum recursion depth exceeded` | one stack frame per level | use a loop with your own stack or queue |
| `return [node.val] + preorder(node.left) + preorder(node.right)` | slow: O(n^2) on a skewed tree | each `+` copies the lists | pass one `out` list down and `append` |

---

## Summary

```python
class TreeNode:                                  # val, left, right; None = empty
    def __init__(self, val, left=None, right=None): ...

def solve(node):                                 # the shape of almost every tree function
    if node is None:
        return BASE                              # 1. empty tree
    left, right = solve(node.left), solve(node.right)   # 2. ask the children
    return combine(node.val, left, right)        # 3. combine

# DFS: pre = node, L, R   in = L, node, R   post = L, R, node      O(n) time, O(h) space
# BFS: deque, for _ in range(len(queue)) groups one level           O(n) time, O(w) space
# max_depth = 1 + max(left, right). Balanced: h = log n. Skewed: h = n.
# BST: left subtree < node < right subtree, for the WHOLE subtree.
# Search / insert / delete / LCA: walk one path, O(h).
# Delete: leaf -> remove; one child -> replace; two children -> copy successor, delete it.
# Inorder of a BST is sorted. Validate with (low, high) bounds.
# Serialise: level order with None, drop trailing None.
```

---

## Self-Check

Answer each question before opening the answers.

**1.** For the tree below, write the preorder, inorder, postorder and level order.

```
      1
     / \
    2   3
   /   / \
  4   5   6
```

**2.** What is the height of a BST built by inserting `10, 20, 30, 40, 50` in that order? What does that mean for search?

**3.** You delete the root `8` from the BST in Section 8 using the successor. Which value replaces it?

**4.** Why does this check give wrong answers for some trees?

```python
def check(node):
    if node is None:
        return True
    if node.left and node.left.val > node.val:
        return False
    if node.right and node.right.val < node.val:
        return False
    return check(node.left) and check(node.right)
```

**5.** What are the time and space complexity of `level_order` on a full binary tree with `n` nodes?

<details>
<summary>Answers</summary>

1. Preorder `1 2 4 3 5 6`. Inorder `4 2 1 5 3 6`. Postorder `4 2 5 6 3 1`. Level order `[[1], [2, 3], [4, 5, 6]]`.
2. Height 5: every value is bigger than the last, so each one becomes the right child of the previous node and the tree is a chain. Search costs O(n) instead of O(log n).
3. 10. The successor is the smallest value in the right subtree: go right to 10, then left as far as possible, and 10 has no left child.
4. It compares each node only with its direct children. A value deeper down can still be on the wrong side of an ancestor, such as 6 in the right subtree of 10. Pass `low` and `high` bounds down instead.
5. O(n) time, because each node is added to and removed from the queue once. O(n) space, because the bottom level of a full tree holds about n / 2 nodes, and they are all in the queue at the same time.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
