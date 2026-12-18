# Topic 10: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 10 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write in a comment: the problem in your own words, two examples including an edge case, and a simple slow idea. After coding, write the time and space complexity in a comment.
- Sketch each test tree on paper before coding, and write next to every node the value its recursive call should return. Most tree bugs show up as a wrong value at a leaf or at an empty child.
- Every exercise needs the `TreeNode` class and `build_tree()` from lesson Section 3, and Exercise 8 also needs `level_order()` from Section 5. Type them once into `my-code/trees.py` and start each file with `from trees import TreeNode, build_tree`, so every exercise uses the same tested helpers.

---

## Level 1: Fundamentals

### Exercise 1: Count and find the biggest

Write two functions. Both take the root of a binary tree.

- `count_nodes(root)` returns the number of nodes (0 for an empty tree).
- `tree_max(root)` returns the largest value, or `None` for an empty tree.

The tree is a general binary tree, not a BST, so the largest value can be in any position and every node must be examined.

```python
tree = build_tree([7, 3, 9, None, 12, 1])
print(count_nodes(tree), tree_max(tree))
print(count_nodes(build_tree([-5])), tree_max(build_tree([-5])))
print(count_nodes(None), tree_max(None))
```

Expected output:

```
5 12
1 -5
0 None
```

<details><summary>Hint 1</summary>

Use the three-part structure from lesson Section 6: the answer for `None`, the two recursive calls, then the combine step. For counting, combine with `1 + left + right`.
</details>

<details><summary>Hint 2</summary>

For `tree_max`, a child can answer `None` when it is empty, and `max()` cannot compare `None` with a number. Start with `best = node.val` and only compare with a child's answer when it is not `None`.
</details>

---

### Exercise 2: Are two trees the same?

Write `is_same_tree(first, second)`. It takes two tree roots and returns `True` when the trees have exactly the same shape and the same value in every position, otherwise `False`.

```python
tree_a = build_tree([1, 2, 3])
tree_b = build_tree([1, 2, 3])
tree_c = build_tree([1, None, 2])
tree_d = build_tree([1, 2])
print(is_same_tree(tree_a, tree_b), is_same_tree(tree_a, tree_c),
      is_same_tree(tree_c, tree_d), is_same_tree(None, None))
```

Expected output:

```
True False False True
```

<details><summary>Hint 1</summary>

There are three base cases: both empty (same), exactly one empty (different), or the two values differ (different). Write them first.
</details>

<details><summary>Hint 2</summary>

If the two roots match, the trees are the same only if the two left subtrees are the same **and** the two right subtrees are the same. That is two recursive calls joined with `and`.
</details>

---

### Exercise 3: Prices in a BST

An online shop keeps its product prices in a BST so that it can list them in order and answer range queries. Write three functions:

- `build_bst(values)` takes a list of numbers, inserts them one by one into an empty BST (skipping duplicates) and returns the root.
- `sorted_values(root)` returns a list of the values in increasing order.
- `height(root)` returns the number of nodes on the longest root-to-leaf path (0 for an empty tree).

```python
shop = build_bst([50, 30, 70, 20, 40, 60, 80])
print(sorted_values(shop), height(shop))
line = build_bst([10, 20, 30, 40])
print(sorted_values(line), height(line))
print(sorted_values(build_bst([5, 3, 5, 3])))
```

Expected output:

```
[20, 30, 40, 50, 60, 70, 80] 3
[10, 20, 30, 40] 4
[3, 5]
```

<details><summary>Hint 1</summary>

`insert(node, val)` returns the root of the subtree after inserting. When `node` is `None`, it returns a new `TreeNode`. Remember to store the result: `root = insert(root, value)`.
</details>

<details><summary>Hint 2</summary>

Which traversal of a BST produces sorted order? Pass one list down and `append` to it, so the whole traversal stays O(n). Before running the second test, work out why that tree is as tall as it has nodes.
</details>

---

## Level 2: Application

### Exercise 4: Right side view

The **right side view** of a binary tree is the list of the rightmost node on each level, from the root level down. Write `right_side_view(root)` that returns these values from top to bottom. A left child belongs in the view when no other node is to its right on that level. An empty tree gives `[]`.

```python
print(right_side_view(build_tree([1, 2, 3, None, 5, None, 4])))
print(right_side_view(build_tree([1, 2, 3, 4])))
print(right_side_view(None))
```

Expected output:

```
[1, 3, 4]
[1, 3, 4]
[]
```

<details><summary>Hint 1</summary>

This is a level-order question. Use the BFS from lesson Section 5, which handles one whole level in each round of the `while` loop.
</details>

<details><summary>Hint 2</summary>

Inside the `for _ in range(len(queue))` loop, the last node you pop is the rightmost node of that level. In the second test, `4` is a left child, but it is the only node on its level, so it is in the view.
</details>

---

### Exercise 5: Total price in a range

Write `range_sum_bst(root, low, high)`. It takes a BST and two numbers, and returns the sum of every value that is at least `low` and at most `high` (0 if there are none). Do not visit subtrees that cannot contain a value in the range. This pruning is what makes range queries on ordered indexes efficient: a shop can list every product in a price band without examining the whole catalogue.

```python
prices = build_bst([10, 5, 15, 3, 7, 18])
print(range_sum_bst(prices, 7, 15))
print(range_sum_bst(prices, 1, 4))
print(range_sum_bst(prices, 16, 20))
print(range_sum_bst(prices, 100, 200))
```

Expected output:

```
32
3
18
0
```

<details><summary>Hint 1</summary>

If a node's value is less than `low`, every value in its left subtree is smaller still. Skip the left subtree and search only the right one.
</details>

<details><summary>Hint 2</summary>

There are three cases: the value is below the range (search right only), above it (search left only), or inside it (add it and search both sides). Add a counter of visited nodes to measure how many you skip.
</details>

---

### Exercise 6: Diameter of a tree

The **diameter** of a tree is the number of edges on the longest path between any two nodes. The path does not have to pass through the root. Write `diameter(root)`, which returns the diameter as a number, in O(n) time. A single node has diameter 0.

```python
print(diameter(build_tree([1, 2, 3, 4, 5])))
print(diameter(build_tree([1, 2, None, 3, 4, 5, None, None, 6])))
print(diameter(build_tree([1])))
```

Expected output:

```
3
4
0
```

<details><summary>Hint 1</summary>

The longest path that bends at a given node goes down its left side and down its right side. Its length in edges is `height(left) + height(right)`, when height counts nodes.
</details>

<details><summary>Hint 2</summary>

Calling `height` separately at every node is O(n^2). Instead, write one helper that returns the height and, while it runs, updates a `best` variable (use `nonlocal`). This is the same idea as `is_balanced` in lesson Section 7. In the second test the longest path, `5-3-2-4-6`, does not touch the root.
</details>

---

## Level 3: Challenge

### Exercise 7: Lowest common ancestor in any binary tree

The lesson found the LCA in a BST by using the ordering of its values. In a general binary tree there is no ordering to follow, so both subtrees must be searched. Write `lca(root, value_a, value_b)`. It returns the node (not the value) that is the lowest common ancestor of the nodes holding `value_a` and `value_b`. All values in the tree are different, and both values are in the tree. It must run in O(n) time.

```python
tree = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
for value_a, value_b in ((5, 1), (5, 4), (7, 8), (6, 4)):
    print(lca(tree, value_a, value_b).val)
```

Expected output:

```
3
5
3
5
```

<details><summary>Hint 1</summary>

Let each call return the relevant node found in its subtree: the node for `value_a`, the node for `value_b`, their LCA, or `None`. If the current node is `None` or holds one of the two values, return it immediately.
</details>

<details><summary>Hint 2</summary>

Recurse into both children. If both return a node, the two values are in different subtrees, so the current node is the split point. If only one side returns a node, return that node. This also handles the case where one value is an ancestor of the other, as in the second test.
</details>

---

### Exercise 8: Balanced BST from a sorted list

Write `sorted_to_bst(values)`. It takes a sorted list and returns the root of a **balanced** BST holding the same values (`None` for an empty list). When a range has two middle values, use the left one, `mid = (lo + hi) // 2`, so your output matches. The tests use `level_order` from lesson Section 5, and `height` and `sorted_values` from Exercise 3. The third test checks that 1,000 values give a height of only 10.

```python
print(level_order(sorted_to_bst([1, 2, 3, 4, 5, 6, 7])))
print(level_order(sorted_to_bst([1, 2, 3, 4, 5, 6])))
big = sorted_to_bst(list(range(1, 1001)))
print(height(big), sorted_values(big) == list(range(1, 1001)))
print(sorted_to_bst([]))
```

Expected output:

```
[[4], [2, 6], [1, 3, 5, 7]]
[[3], [1, 5], [2, 4, 6]]
10 True
None
```

<details><summary>Hint 1</summary>

The middle value must be the root, so that half of the values go left and half go right. The same rule applies recursively to each half: the middle of the left half is the root of the left subtree.
</details>

<details><summary>Hint 2</summary>

Do not slice the list in each call, because every slice is a copy and the copies add up to O(n log n). Pass two indexes, `lo` and `hi`, to a helper, and return `None` when `lo > hi`. Each value becomes one node, so the whole build is O(n).
</details>

---

## Project: Org Chart Tool

Build a tool that stores a company's reporting lines as a tree and answers the questions an HR system typically needs: who is in a team, who someone reports to, and who manages two people. Create `my-code/org_chart.py`. A person can have any number of reports, so this is a general tree, not a binary one. Store it as a dictionary from each name to a list of their reports, plus a dictionary from each name to their manager for upward walks.

**Requirements**

- [ ] `OrgChart(ceo)` creates a chart with one person, the root
- [ ] `add(name, manager)` adds a person under a manager. It raises `ValueError("unknown manager: <manager>")` if the manager is not in the chart, and `ValueError("already in chart: <name>")` if the name is already there
- [ ] `show()` prints everyone, indented two spaces per level, each manager before their team (preorder)
- [ ] `team_size(name)` returns how many people are below a person, directly or indirectly (postorder)
- [ ] `chain(name)` returns the list of names from a person up to the CEO
- [ ] `common_manager(name_a, name_b)` returns the lowest person that both people report to, directly or indirectly. A person counts as reporting to themselves, so `common_manager("Uma", "Vik")` is `"Uma"`
- [ ] `levels()` returns the names grouped by level, using a `deque` (level order)
- [ ] A comment states the time complexity of every method

Example run:

```python
chart = OrgChart("Meera")
for name, manager in [("Priya", "Meera"), ("Karan", "Meera"), ("Ravi", "Priya"), ("Sara", "Priya"),
                      ("Tom", "Priya"), ("Uma", "Karan"), ("Vik", "Uma")]:
    chart.add(name, manager)
chart.show()
print(chart.team_size("Priya"), chart.team_size("Meera"), chart.team_size("Tom"))
print(chart.chain("Vik"))
print(chart.common_manager("Ravi", "Vik"))
print(chart.common_manager("Ravi", "Tom"))
print(chart.common_manager("Uma", "Vik"))
print(chart.levels())
try:
    chart.add("Zoe", "Nobody")
except ValueError as error:
    print("Error:", error)
```

Expected output:

```
Meera
  Priya
    Ravi
    Sara
    Tom
  Karan
    Uma
      Vik
3 7 0
['Vik', 'Uma', 'Karan', 'Meera']
Meera
Priya
Uma
[['Meera'], ['Priya', 'Karan'], ['Ravi', 'Sara', 'Tom', 'Uma'], ['Vik']]
Error: unknown manager: Nobody
```

<details><summary>Hint 1</summary>

`show` and `team_size` recurse over the reports list, like `team()` in lesson Section 1. A person with no reports is a leaf, so `team_size` returns 0 for them.
</details>

<details><summary>Hint 2</summary>

For `common_manager`, put `chain(name_a)` in a set. Then walk `chain(name_b)` from the bottom up; the first name found in the set is the answer. That is O(h) time and space, where `h` is the height of the chart.
</details>

**Extensions**

- Add `remove(name)`: the person's reports move up to that person's manager, which is the general-tree version of deleting a BST node with one child.
- Add `widest_level()`, which returns the level with the most people, and `deepest_person()`.
- Load the chart from a CSV file with the columns `name,manager` (Day 11), and time how long `show()` takes for a 1,000-person company.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Org Chart Tool prints the full example output
- [ ] Drew the three BST delete cases from lesson Section 11 on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 11: Heaps and Priority Queues](../topic-11-heaps/lesson.md)
