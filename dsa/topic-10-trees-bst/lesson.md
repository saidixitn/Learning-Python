# Topic 10: Trees and Binary Search Trees

A **tree** is a hierarchical data structure: nodes connected by edges, with one root at the top and no cycles. Lists, stacks and queues are linear, so each item has at most one successor. A tree lets each item have several children, which makes it the natural representation for hierarchical data such as file systems, HTML documents, nested JSON, organisation charts and decision trees.

This topic defines the parts of a tree, builds binary trees in Python, covers the four standard traversals, and shows the recursive pattern that solves most tree problems. The second half covers the **binary search tree (BST)**, a binary tree ordered so that search, insert and delete take O(h) time, where h is the height: O(log n) when the tree is balanced and O(n) when it is skewed.

**Time:** about 3 hours

## Objectives

By the end of this topic you will be able to:

- Define root, parent, child, leaf, edge, subtree, depth, height and level
- Write a `TreeNode` class and build a binary tree by hand and from a level-order list
- Traverse a tree in preorder, inorder, postorder and level order, and choose the right one for a task
- Solve tree problems recursively: maximum depth, sum, leaf count, mirroring and path sums
- Explain how the height of a tree determines the cost of its operations
- Search, insert and delete in a binary search tree, including the three delete cases
- Validate a binary search tree with lower and upper bounds
- Find the lowest common ancestor of two nodes in a binary search tree
- Serialise a tree to a list and rebuild it
- State the time and space complexity of every tree operation

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Tree** | A set of nodes connected by edges, with one root and no cycles, so there is exactly one path from the root to each node | a company org chart |
| **Node** | One element of the tree: a value plus references to its children | a folder |
| **Edge** | The connection between a parent and a child | "Priya manages Ravi" |
| **Root** | The only node with no parent | the CEO |
| **Parent and child** | A node directly above another is its parent; the node directly below is its child | `Documents` is the parent of `Photos` |
| **Siblings** | Nodes with the same parent | `B` and `C` under `A` |
| **Leaf** | A node with no children | a file, as opposed to a folder |
| **Subtree** | A node together with all of its descendants | one manager's whole team |
| **Depth of a node** | The number of edges on the path from the root to that node | the root has depth 0 |
| **Height of a tree** | The number of nodes on the longest root-to-leaf path (this topic counts nodes) | a tree with only a root has height 1 |
| **Level** | All nodes with the same depth | everyone who reports directly to the CEO |
| **Binary tree** | A tree in which each node has at most two children, called left and right | a decision tree in scikit-learn |
| **Traversal** | Visiting every node exactly once in a defined order | printing every file name |
| **Depth-first search (DFS)** | A traversal that follows one branch to a leaf before backtracking to the next branch | preorder, inorder, postorder |
| **Breadth-first search (BFS)** | A traversal that visits the tree level by level, using a queue | level order |
| **Balanced tree** | A tree in which, at every node, the heights of the left and right subtrees differ by at most 1 | height about log2 n |
| **Self-balancing tree** | A search tree that restructures itself after inserts and deletes to keep its height O(log n) | red-black tree, B-tree |
| **Skewed tree** | A tree in which every node has at most one child, so it has the shape of a linked list | height n |
| **Binary search tree (BST)** | A binary tree in which every value in a node's left subtree is smaller than the node and every value in its right subtree is larger | `8` with `3` on the left and `10` on the right |
| **Inorder successor** | The next larger value in a BST; for a node with a right subtree, the smallest value in that subtree | the successor of 3 is 4 |
| **Inorder predecessor** | The next smaller value in a BST; for a node with a left subtree, the largest value in that subtree | the predecessor of 8 is 7 |
| **Mirror (invert)** | The tree obtained by swapping the left and right child of every node | `[4, 9, 2]` becomes `[4, 2, 9]` |
| **Root-to-leaf path** | A path that starts at the root and ends at a leaf | `5, 4, 11, 2` |
| **Lowest common ancestor (LCA)** | The deepest node that has both given nodes in its subtree | the LCA of 4 and 7 is 6 |
| **Serialise** | Convert a structure into a flat form, such as a list or a string, so it can be stored or sent | `["A", "B", None]` |
| **Deserialise** | Rebuild the structure from its flat form | `build_tree(saved)` |

Terms used from earlier: class and `__init__` (Day 13); the call stack (Day 10, Topic 1); recursion (Topic 7); queue and `collections.deque` (Topic 5); node and link (Topic 6); halving the search space (Topic 9); JSON and `json.dumps` (Day 11).

## Recall

1. Every recursive function needs two parts. What are they?
2. Why is `deque.popleft()` better than `list.pop(0)` for a queue?
3. Binary search on a sorted list of one million items takes at most about how many steps?

<details>
<summary>Answers</summary>

1. A base case that stops the recursion, and a recursive case that calls the function on a smaller problem (Topic 7).
2. `popleft()` is O(1). `pop(0)` shifts every remaining item one place to the left, which is O(n) (Topic 5).
3. About 20, because each step halves the remaining items and 2^20 is about one million (Topic 9).

</details>

---

## 1. What Is a Tree?

A **tree** is a collection of nodes connected by edges, with one designated node, the **root**, at the top. Every node except the root has exactly one parent, and there are no cycles, so there is exactly one path from the root to any node.

![A company org chart drawn as a tree. Meera the CEO is the root at the top. Priya in Engineering and Karan in Sales report to her. Ravi, Sara and Tom report to Priya; Uma and Vik report to Karan. The five people at the bottom have nobody reporting to them, so they are leaves.](images/org-chart.svg)

An org chart is a literal example: every employee except the CEO has one manager, and nobody manages their own manager. Most questions about a tree are one of two walks. Following edges upward answers "who is above this node" (Ravi's chain of managers). Following edges downward from a node answers "what is in this subtree" (everyone in Priya's team).

A general tree, where a node can have any number of children, can be stored as a dictionary that maps each node to the list of its children:

```python
org = {
    "Meera (CEO)": ["Priya (Eng)", "Karan (Sales)"],
    "Priya (Eng)": ["Ravi", "Sara", "Tom"],
    "Karan (Sales)": ["Uma", "Vik"],
}

def team(manager, depth=0):
    print("  " * depth + manager)
    for report in org.get(manager, []):     # not in the dict: no reports, so a leaf
        team(report, depth + 1)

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

The function prints one node and then calls itself on each child. This works because a tree is recursive by definition: each child is the root of a smaller tree, so a function that handles one node and delegates the subtrees handles the whole structure. The walk visits each of the n nodes once, so it runs in O(n) time.

### Folder trees

A file system is another tree. The drive or `/` is the root, directories are internal nodes, and files are leaves. A path such as `C:/Users/asha/Photos/beach.jpg` lists the nodes on the unique path from the root to one leaf.

![A folder tree. The drive C: is the root. It holds Users and Windows. Users holds asha, which holds Photos and notes.txt. Photos holds beach.jpg and cat.png, and Windows holds system.dll. The path C:/Users/asha/Photos/beach.jpg is highlighted from the root down to the leaf.](images/folder-tree.svg)

Computing the total size of a directory follows the same recursive pattern: the size of a directory is the sum of the sizes of its children, and each child directory computes its own size the same way. Tools such as `du` and `os.walk` traverse the file system in exactly this way.

---

## 2. Tree Vocabulary

The terms below are used throughout this topic and in the later topics on heaps, graphs and tries. They are shown on one binary tree with seven nodes.

![A binary tree with root A, children B and C, and leaves D, E, F and G. Depth labels on the left show depth 0 for A, 1 for B and C, and 2 for the leaves. A dashed outline marks the subtree of B, which is B, D and E. C is labelled the parent of F and G. A bracket on the right shows the height is 3. The tree has 7 nodes and 6 edges.](images/tree-vocab.svg)

- The **root** is `A`, the only node without a parent.
- An **edge** connects a parent and a child, such as `A` to `B`. A tree with `n` nodes always has `n - 1` edges, because every node except the root has exactly one edge to its parent.
- `A` is the **parent** of `B` and `C`. `B` and `C` are its **children**, and they are **siblings**.
- A **leaf** has no children: `D`, `E`, `F` and `G`. The other nodes are **internal nodes**.
- The **subtree** rooted at `B` consists of `B` and all its descendants: `B`, `D` and `E`.
- The **depth** of a node is the number of edges from the root to it: `A` has depth 0, `B` depth 1, `D` depth 2.
- A **level** is the set of nodes with the same depth. Level 2 is `D`, `E`, `F`, `G`.
- The **height** of the tree is the number of nodes on the longest root-to-leaf path. Here it is 3.

Some textbooks measure height in edges, which gives 2 for this tree. This topic counts nodes, because that is the value the standard `max_depth` function returns and the convention used on most practice sites. Either way, the cost of walking from the root to a leaf is proportional to the height, which is why height appears in almost every complexity bound below.

---

## 3. Binary Trees and the TreeNode Class

A **binary tree** is a tree in which each node has at most two children, called `left` and `right`. In Python each node is an object with three attributes: its value and two references to child nodes. A missing child is represented by `None`.

![Each TreeNode drawn as three cells: a left link, the value and a right link. Root points to A. A's links point to B and C. B's links point to D and E. C's left link is None and its right link points to F. D, E and F have None in both links.](images/treenode-links.svg)

This is the linked-list node from Topic 6 with two references instead of one. Binary trees matter because the two-way branch is what allows ordered structures such as BSTs and heaps to discard half of the remaining data at each step.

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

The variable `root` refers to the root node, and through it to the whole tree. Every other node is reached by following `left` and `right` references. A tree has no index, so unlike a list you cannot access "node 5" in O(1); reaching a node costs one step per level on its path.

### Building a tree from a list

Writing nested `TreeNode(...)` calls is impractical for larger trees. Practice sites such as LeetCode describe a binary tree as a list in **level order**: the root, then each level from left to right, with `None` for a missing child. The function below builds the tree from that format. It keeps a queue of nodes whose children have not been assigned yet, and gives each one the next two values in the list.

![The level-order list A, B, C, D, E, None, F becomes a tree. A takes the next two values, B and C, as its children. B takes D and E. C takes None and F, so C has no left child and F as its right child.](images/build-from-list.svg)

```python
from collections import deque

def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    waiting = deque([root])                 # nodes whose children are not assigned yet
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

This builds the same tree as the nested calls, in O(n) time and O(n) space. The rest of the topic uses `build_tree` to create test trees.

---

## 4. Depth-First Traversals

A **traversal** visits every node of a tree exactly once. A **depth-first** traversal follows one branch down to a leaf before backtracking and exploring the next branch. The three depth-first orders visit the nodes along the same path; they differ only in **when the current node is recorded** relative to its two subtrees.

![The same tree three times with the visit order written beside each node. Preorder visits A, B, D, E, C, F. Inorder visits D, B, E, A, C, F. Postorder visits D, E, B, F, C, A.](images/dfs-orders.svg)

| Order | Rule | Visits for our tree |
|---|---|---|
| Preorder | node, then left, then right | A B D E C F |
| Inorder | left, then node, then right | D B E A C F |
| Postorder | left, then right, then node | D E B F C A |

The prefix gives the position of the node: **pre** means before its subtrees, **in** means between them, **post** means after them.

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

Each traversal visits every node once, so it takes **O(n) time**. The recursion depth equals the height of the tree, so the call stack uses **O(h) space**: O(log n) for a balanced tree and O(n) for a skewed one. The output list adds O(n).

Each order has typical uses:

- **Preorder** processes a parent before its children. Use it to copy or serialise a tree, or to print a directory listing with indentation.
- **Inorder** visits a binary search tree in sorted order (Section 10).
- **Postorder** processes the children before the parent. Use it when a node's result depends on its children's results: computing a directory's total size, deleting a directory after its contents, or evaluating an expression tree such as `(2 + 3) * 4`.

### The Euler tour

The three orders can be derived from a single walk, called an **Euler tour**: trace a path around the outside of the tree, starting on the left of the root and ending on its right. The path passes each node three times. Recording a node on the first pass (its left side) gives preorder, on the second pass (below it) gives inorder, and on the third pass (its right side) gives postorder.

![A dashed line traces an Euler tour around the outside of the tree, starting at the left of A and ending at its right. Each node is passed three times. A blue dot on its left side marks the preorder visit, a yellow dot below marks the inorder visit, and a green dot on its right marks the postorder visit.](images/euler-walk.svg)

Preorder can also be written without recursion, using an explicit stack (Topic 5). The right child is pushed before the left child so that the left child is popped, and visited, first:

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

The iterative version has the same O(n) time and O(h) space, but the stack lives on the heap rather than the call stack. That matters for deep trees: CPython's default recursion limit is 1,000 frames, so a recursive traversal of a skewed tree with a few thousand nodes raises `RecursionError`.

---

## 5. Breadth-First Traversal: Level by Level

![Level order with a queue. The tree A, B, C, D, E, F is drawn on the left. On the right, each round starts with the queue holding exactly one level: first A, then B and C, then D, E and F. Each round empties those nodes into a level list and adds their children to the back of the queue.](images/bfs-queue.svg)

**Breadth-first search (BFS)**, also called **level-order traversal**, visits the root, then every node at depth 1, then every node at depth 2, and so on, left to right within each level.

BFS uses a first-in, first-out **queue** (Topic 5). Start with the root in the queue. Then repeatedly remove a node from the front, record it, and append its children to the back. Because children are appended behind every remaining node of the current level, the levels come out in order.

To group the output by level, read the queue length at the start of each round. Exactly that many nodes belong to the current level; everything appended during the round belongs to the next one.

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

Time is **O(n)**, because each node enters and leaves the queue once. Extra space is **O(w)**, where `w` is the maximum number of nodes on one level. In a complete binary tree the last level holds about n / 2 nodes, so the worst case is O(n).

BFS is the natural choice for any question about levels: the rightmost node on each level, the average value per level, or the minimum depth of a leaf. Topic 12 applies the same queue-based algorithm to graphs, where it finds shortest paths in unweighted graphs.

---

## 6. Recursion on Trees

Most tree problems are solved by a recursive function that computes the answer for one node from the answers for its two subtrees. The results are computed at the leaves first and combined on the way back up to the root.

![max_depth on the tree 4, 9, 2, 3, 7, 1. Each node shows in green the number its call returns. The empty right child of 9 returns 0. The leaves 3, 7 and 1 return 1. Nodes 9 and 2 return 2, and the root 4 returns 1 plus the bigger of 2 and 2, which is 3.](images/depth-returns.svg)

These functions almost always have three parts:

1. **Base case**: the answer for an empty tree (`None`).
2. **Recursive calls**: call the function on `node.left` and `node.right`.
3. **Combine**: compute this node's answer from the two subtree answers and `node.val`.

When writing such a function, reason about a single node. Assume the recursive calls return correct answers for the subtrees and decide only how to combine them; the base case and the recursion take care of the rest.

Maximum depth (the height) is the standard first example. An empty tree has depth 0. Any other tree has depth 1, for the current node, plus the larger of its two subtree depths.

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

Each function visits every node once: **O(n) time and O(h) space** for the call stack. All three are postorder computations, because a node needs both subtree results before it can compute its own.

### Mirror a tree

The **mirror** (or **inversion**) of a binary tree is the tree obtained by swapping the left and right child of every node.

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
mirror(nums)                                # mirror again to restore the original
```

Output:

```
[[4], [9, 2], [3, 7, 1]]
[[4], [2, 9], [1, 7, 3]]
```

Python evaluates the whole right-hand side of the assignment before assigning, so both subtrees are mirrored before they are stored in their new positions. The function modifies the tree in place: O(n) time, O(h) space.

---

## 7. Balanced and Skewed Trees

The height of a tree determines the cost of every operation that follows a single root-to-leaf path, which includes search, insert and delete in a BST. Those operations cost O(h), so the shape of the tree matters as much as the number of nodes.

![The values 1 to 7 in two shapes. Inserted as 4, 2, 6, 1, 3, 5, 7 they form a balanced tree of height 3. Inserted as 1 to 7 in order, each node becomes the right child of the last, a skewed chain of height 7. A million nodes would need about 20 levels balanced, but a million levels skewed.](images/balanced-skewed.svg)

In a **balanced** tree each level can hold twice as many nodes as the level above, so a tree of height h holds up to 2^h - 1 nodes. Fifteen nodes fit in 4 levels, and a million fit in about 20, so h is about log2 n. In a **skewed** tree every node has at most one child. It is a linked list in practice, and its height equals the number of nodes.

```python
balanced = build_tree(list(range(1, 16)))   # 15 nodes, every level full

chain = TreeNode(1)                         # 15 nodes, each one the right child of the last
tail = chain
for value in range(2, 16):
    tail.right = TreeNode(value)
    tail = tail.right

print("balanced height:", max_depth(balanced))
print("skewed height:  ", max_depth(chain))
```

Output:

```
balanced height: 4
skewed height:   15
```

With the same 15 values, reaching the deepest node takes 4 steps in one tree and 15 in the other. At a million nodes the difference is 20 steps against a million.

### Checking if a tree is balanced

A tree is **height-balanced** if, at every node, the heights of the left and right subtrees differ by at most 1. Calling `max_depth` separately at every node recomputes the same heights repeatedly: O(n log n) on a balanced tree and O(n^2) on a skewed one. The efficient approach computes the height and checks the balance in a single postorder pass, returning `-1` as a sentinel for "a subtree is already unbalanced".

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

Each node is visited once, so the check runs in O(n) time and O(h) space.

---

## 8. The Binary Search Tree Property

A **binary search tree (BST)** is a binary tree that satisfies one ordering rule at every node: all values in the left subtree are smaller than the node's value, and all values in the right subtree are larger.

![A binary search tree with root 8. Everything in the left subtree, 3, 1, 6, 4 and 7, is smaller than 8 and drawn in blue. Everything in the right subtree, 10, 14 and 13, is bigger than 8 and drawn in green. The same rule holds again at every node.](images/bst-property.svg)

The rule applies to the **entire** subtree, not only to the direct children. In the tree above, every value to the left of 8 is smaller than 8, including 7, which is two levels down.

This ordering is what makes a BST useful. At each node a single comparison tells you which subtree can contain the target, so the other subtree is skipped, as in binary search on a sorted list (Topic 9). Unlike a sorted list, a BST also supports inserting and deleting without shifting elements.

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

The minimum is the leftmost node and the maximum is the rightmost node, so each takes O(h) time. The inorder traversal of a BST is sorted; Section 10 explains why.

A BST normally stores each value once. If duplicates are needed, either store a count in each node or consistently send equal values to one side (for example, always to the right).

---

## 9. Searching and Inserting in a BST

Searching a BST applies binary search to a tree: each comparison selects one subtree and discards the other.

![Searching the BST for 6. At 8, 6 is smaller, so go left. At 3, 6 is bigger, so go right. The next node is 6: found in 3 steps. The other subtrees are never looked at.](images/bst-search.svg)

To **search** for a value, start at the root and compare it with the current node:

- equal: the value is found;
- smaller: continue in the left subtree;
- larger: continue in the right subtree;
- the subtree is empty (`None`): the value is not in the tree.

The search follows one path from the root, so it costs O(h) time: O(log n) on a balanced tree, O(n) on a skewed one.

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

Searching for 6 compares with 8 (go left), 3 (go right) and 6 (found). Searching for 5 reaches 4, whose right child is empty, so 5 is not in the tree. Because the loop keeps only the current node, it uses O(1) extra space.

### Inserting a value

![Inserting 5 into the BST. 5 is smaller than 8, go left. 5 is bigger than 3, go right. 5 is smaller than 6, go left. 5 is bigger than 4, and 4 has no right child, so 5 becomes the new right child of 4. No other node moves.](images/bst-insert.svg)

**Insert** follows the same path as search. When the path reaches an empty position, that position is where the new value belongs. A new value always becomes a **leaf**, and no existing node moves.

```python
def insert(node, val):
    if node is None:
        return TreeNode(val)                # the empty position: the new leaf goes here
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

5 is smaller than 8, larger than 3, smaller than 6 and larger than 4, so it becomes the right child of 4. The function returns the root of each subtree, and each caller stores that result in `node.left` or `node.right`; this is how the new leaf gets attached to its parent. Time is O(h), and the recursion uses O(h) stack space (an iterative version uses O(1)).

The insertion order determines the shape of the tree. Inserting values that are already sorted produces a skewed tree:

```python
def build_bst(values):
    root = None
    for value in values:
        root = insert(root, value)
    return root

print(max_depth(build_bst([4, 2, 6, 1, 3, 5, 7])))
print(max_depth(build_bst([1, 2, 3, 4, 5, 6, 7])))
```

Output:

```
3
7
```

The same seven values give height 3 or height 7. Sorted or nearly sorted input is common in practice (timestamps, auto-increment IDs), so a plain BST cannot guarantee O(log n). Production systems use **self-balancing trees** such as red-black trees and B-trees, which restructure nodes after each insert or delete to keep the height O(log n). You will rarely implement one yourself, but you should know why they exist. Python's standard library has no balanced BST; for a sorted collection, use `bisect` on a list (Topic 9) or the third-party `sortedcontainers` package.

---

## 10. Inorder of a BST Is Sorted

Inorder traversal visits the left subtree, then the node, then the right subtree. In a BST that order is "all smaller values, then this value, then all larger values" at every node. Therefore **the inorder traversal of a BST visits its values in ascending order**.

![The BST drawn so that each node sits above its place in sorted order. Dashed lines drop from every node to a row below, which reads 1, 3, 4, 5, 6, 7, 8, 10, 13, 14 from left to right: the inorder traversal, in sorted order.](images/inorder-sorted.svg)

The diagram shows the same fact geometrically. If each node is drawn above its position in sorted order and projected onto a horizontal line, the BST property places every left subtree to the left of its parent and every right subtree to the right, so the projection reads in sorted order.

```python
print(inorder(bst, []))
```

Output:

```
[1, 3, 4, 5, 6, 7, 8, 10, 13, 14]
```

This property reduces several BST problems to an inorder walk. For example, the kth smallest value is the kth node visited in inorder. The version below uses an explicit stack instead of recursion, so it can stop as soon as it reaches the kth node:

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

Time is O(h + k): O(h) to descend to the minimum, then O(k) further steps. Space is O(h) for the stack.

---

## 11. Deleting from a BST

Deletion is the most involved BST operation, because the tree must still satisfy the BST property afterwards. First locate the node as in search; the next step depends on how many children it has.

![The two simple delete cases. Case 1: 7 is a leaf under 6, so it is removed and 6 keeps only its left child 4. Case 2: 14 has one child, 13, so 13 moves up and becomes the right child of 10.](images/bst-delete-simple.svg)

There are three cases:

1. **The node is a leaf.** Remove it by setting its parent's reference to `None`.
2. **The node has one child.** Replace the node with that child. The child's whole subtree moves up one level, and every value in it still lies on the correct side of every ancestor.
3. **The node has two children.** The node cannot be removed directly, because its parent has only one reference to offer two subtrees. Instead, another value takes its place, as described below.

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

Cases 1 and 2 share code: if the left child is missing, return the right child, which is `None` for a leaf. Each recursive call returns the new root of its subtree, and the caller stores it, so the parent's reference is updated on the way back up.

### Two children: use the successor

For case 3, find the **inorder successor**: the smallest value in the node's right subtree, reached by going right once and then left as far as possible. The successor is larger than every value in the left subtree and smaller than every other value in the right subtree, so it can take the deleted node's position without breaking the BST property. Copy the successor's value into the node, then delete the successor from the right subtree. The successor has no left child, so that second deletion is always case 1 or case 2.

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

The inorder sequence is still sorted, so the tree is still a valid BST. Deletion costs O(h) time: one descent to find the node and, in case 3, a further descent to find the successor, both along a single path. The recursion uses O(h) stack space. Using the **inorder predecessor** (the largest value in the left subtree) instead of the successor is equally correct.

---

## 12. Validating a BST

Checking whether a binary tree is a valid BST is a common interview and testing task. Checking only that each left child is smaller than its parent and each right child is larger is **incorrect**. In the tree below every parent-child pair passes that check, but 6 lies in the right subtree of 10, where every value must be larger than 10.

![The trap tree 10, 5, 15, 6, 20 with the allowed range written beside each node. The root allows anything. 5 must be under 10. 15 must be above 10. 6 is the left child of 15, so it must be between 10 and 15, but 6 is less than 10, so it is shown in red and the tree is not a valid BST. 20 must be above 15.](images/validate-bounds.svg)

The correct approach passes down the open interval `(low, high)` that each node's value must lie in. The root may hold any value. Moving to a left child, the parent's value becomes the new upper bound; moving to a right child, it becomes the new lower bound. A node outside its interval violates the BST property.

```python
def is_valid_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return (is_valid_bst(node.left, low, node.val) and
            is_valid_bst(node.right, node.val, high))

trap = build_tree([10, 5, 15, None, None, 6, 20])

def only_checks_children(node):             # WRONG: only compares parent and child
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

The parent-child check accepts the invalid tree; the interval check rejects it. Time is O(n), space O(h). An equivalent correct method is an inorder traversal that checks each value is strictly larger than the previous one.

---

## 13. Lowest Common Ancestor in a BST

The **lowest common ancestor (LCA)** of two nodes is the deepest node that has both of them in its subtree. A node counts as part of its own subtree, so if one node is an ancestor of the other, the ancestor is the LCA. In a file system, the LCA of two files is the deepest directory that contains both; version control systems use the same idea to find the common ancestor commit of two branches before a merge.

![Finding the lowest common ancestor of 4 and 7 in the BST. At 8, both are smaller, so go left. At 3, both are bigger, so go right. At 6, 4 is smaller and 7 is bigger, so they split here: 6 is the lowest common ancestor.](images/lca-bst.svg)

In a general binary tree finding the LCA requires searching both subtrees (Practice Exercise 7). In a BST the ordering determines the direction at each step. Start at the root:

- both values smaller than the node: the LCA is in the left subtree;
- both values larger: the LCA is in the right subtree;
- otherwise the values **split** at this node, one on each side, or one of them equals the node. This node is the LCA.

```python
def lca_bst(node, first, second):
    while node:
        if first < node.val and second < node.val:
            node = node.left
        elif first > node.val and second > node.val:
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

For 4 and 7, both are smaller than 8 (go left) and larger than 3 (go right), and they split at 6. For 5 and 6, the walk stops at 6 itself, because a node is its own ancestor. Time is O(h) and space O(1).

---

## 14. Path Sum

A **root-to-leaf path** starts at the root and ends at a leaf. A standard problem asks whether some root-to-leaf path has values that add up to a given target, such as 22.

![Path sum with target 22. The remaining amount is passed down: 22 minus 5 leaves 17, minus 4 leaves 13, minus 11 leaves 2, and minus 2 leaves 0 at a leaf, so the green path 5, 4, 11, 2 adds up to 22.](images/path-sum.svg)

Pass the **remaining** amount down the tree as an argument. Each node subtracts its own value, and a leaf checks whether exactly zero remains. The check must happen only at leaves, because the problem asks for paths that end at a leaf.

```python
#            5
#          /   \
#         4     8
#        /     / \
#      11    13   4
#      / \         \
#     7   2         1
paths = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])

def has_path_sum(node, remaining):
    if node is None:
        return False
    remaining -= node.val
    if node.left is None and node.right is None:
        return remaining == 0               # only check at a leaf
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)

print(has_path_sum(paths, 22), has_path_sum(paths, 18), has_path_sum(paths, 9))
```

Output:

```
True True False
```

22 is `5 + 4 + 11 + 2` and 18 is `5 + 8 + 4 + 1`. The prefix `5 + 4` adds up to 9, but 4 is not a leaf, so it does not count. Time is O(n) and space O(h).

To list every matching path, keep the current path in a list: append the node on the way down and remove it on the way back up. This is the backtracking pattern from Topic 7.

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
        path.pop()                          # undo before returning to the parent

    walk(root, target)
    return found

print(all_path_sums(paths, 22))
print(all_path_sums(paths, 26))
```

Output:

```
[[5, 4, 11, 2]]
[[5, 8, 13]]
```

The walk is O(n), plus O(h) to copy each matching path, so O(n · h) in the worst case when many paths match.

---

## 15. Serialising a Tree as a List

![Saving the tree A, B, C, D, E, F as the level-order list A, B, C, D, E, None, F, where None marks the missing left child of C. build_tree reads the list and builds the same tree back.](images/serialise.svg)

**Serialisation** converts an in-memory structure into a flat form, such as a list or a string, that can be written to a file, stored in a database or sent over a network. **Deserialisation** rebuilds the structure from that form. Objects in memory are lost when the program exits, so any tree that must persist or move between processes has to be serialised. This section uses the level-order list format that `build_tree` reads.

Traverse the tree in level order. Write each node's value, and write `None` for every missing child so that the shape can be reconstructed. Trailing `None` values carry no information and are removed at the end.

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
rebuilt = build_tree(saved)
print(serialise(rebuilt) == saved, rebuilt is letters)
```

Output:

```
['A', 'B', 'C', 'D', 'E', None, 'F']
True False
```

The rebuilt tree has the same shape and values but consists of new objects. A list in this format can be written with `json.dumps` (Day 11), which encodes `None` as `null`.

Both directions take O(n) time and O(n) space. A preorder list with a marker such as `"#"` for empty children is an equally common format.

---

## 16. Big O of Tree Operations

Here `n` is the number of nodes, `h` the height and `w` the maximum width of a level. In a balanced tree h is about log2 n; in a skewed tree h = n.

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

Compared with the structures from earlier topics:

| Structure | Search | Insert | Delete | Keeps order? |
|---|---|---|---|---|
| Sorted list | O(log n) | O(n), shifts items | O(n) | yes |
| Hash map (dict) | O(1) average | O(1) average | O(1) average | no |
| Balanced BST | O(log n) | O(log n) | O(log n) | yes |

A hash map is faster for exact lookups, but it does not keep keys in order. A balanced BST is the only structure in this table that supports fast updates **and** ordered queries, such as "all prices between Rs. 100 and Rs. 200" or "the first booking after 3 pm". This is why database indexes and ordered maps in other languages (Java's `TreeMap`, C++'s `std::map`) are built on balanced trees.

### Trees in real software

| Where | What the tree is | Why a tree |
|---|---|---|
| File systems | directories containing files and directories | a path is the unique route from the root to a node |
| Web pages (HTML DOM) | elements nested in elements: `<body>` contains `<div>` contains `<p>` | the browser lays out and renders the page by traversing the tree |
| JSON and XML documents | objects and arrays nested inside each other | parsers return a tree that code walks recursively |
| Database indexes | B-trees: balanced trees with many keys per node | a row among billions is found in a few page reads |
| Machine learning | decision trees test one feature at each internal node | a prediction is one root-to-leaf path |
| Compilers and interpreters | abstract syntax trees, such as the tree for `(2 + 3) * 4` | postorder evaluates operands before the operator; Python's `ast` module exposes this tree |
| Business applications | org charts, comment threads, product categories | parent-child relationships with no cycles |
| Autocomplete | tries, trees keyed by characters | Topic 15 |
| Task schedulers | heaps, complete binary trees stored in a list | Topic 11 |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `return node.val + total(node.left)` with no `None` check | `AttributeError: 'NoneType' object has no attribute 'val'` | the recursion reached an empty child | start with `if node is None: return 0` |
| `if node.left.val < node.val` in a BST check | wrong answer: accepts invalid trees | compares only parent and child, not the whole subtree | pass `low` and `high` bounds down |
| `insert(root, 5)` on an empty tree, ignoring the result | the tree stays empty | the new root is returned, not stored | `root = insert(root, 5)` |
| `queue.pop(0)` in level order | slow: O(n^2) on wide trees | every `pop(0)` shifts the remaining items | `deque` and `popleft()` |
| `found.append(path)` in path sum | every saved path is empty at the end | it stores a reference to the same list, which is later emptied | `found.append(path[:])` |
| a recursive traversal of a 5,000-node skewed tree | `RecursionError: maximum recursion depth exceeded` | one stack frame per level, above the default limit of 1,000 | use a loop with an explicit stack or queue |
| `return [node.val] + preorder(node.left) + preorder(node.right)` | slow: O(n^2) on a skewed tree | each `+` copies the lists | pass one `out` list down and `append` to it |

---

## Summary

```python
class TreeNode:                                  # val, left, right; None = empty
    def __init__(self, val, left=None, right=None): ...

def solve(node):                                 # the shape of most tree functions
    if node is None:
        return BASE                              # 1. empty tree
    left, right = solve(node.left), solve(node.right)   # 2. recursive calls
    return combine(node.val, left, right)        # 3. combine

# DFS: pre = node, L, R   in = L, node, R   post = L, R, node      O(n) time, O(h) space
# BFS: deque, for _ in range(len(queue)) groups one level           O(n) time, O(w) space
# max_depth = 1 + max(left, right). Balanced: h = log n. Skewed: h = n.
# BST: left subtree < node < right subtree, for the WHOLE subtree.
# Search / insert / delete / LCA: follow one path, O(h).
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

**5.** What are the time and space complexity of `level_order` on a complete binary tree with `n` nodes?

<details>
<summary>Answers</summary>

1. Preorder `1 2 4 3 5 6`. Inorder `4 2 1 5 3 6`. Postorder `4 2 5 6 3 1`. Level order `[[1], [2, 3], [4, 5, 6]]`.
2. Height 5: each value is larger than all previous ones, so each becomes the right child of the previous node and the tree is a chain. Search costs O(n) instead of O(log n).
3. 10. The successor is the smallest value in the right subtree: go right to 10, then left as far as possible; 10 has no left child.
4. It compares each node only with its direct children. A value deeper down can still be on the wrong side of an ancestor, such as 6 in the right subtree of 10. Pass `low` and `high` bounds down instead.
5. O(n) time, because each node is added to and removed from the queue once. O(n) space, because the last level of a complete tree holds about n / 2 nodes, and they are all in the queue at the same time.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
