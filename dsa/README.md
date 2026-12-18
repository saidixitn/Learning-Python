# Data Structures and Algorithms for Interviews

This track teaches the data structures and algorithms that coding interviews ask about, in Python, with many diagrams. Each topic has a lesson and a practice page. Each lesson defines the data structure or technique, shows how it works with diagrams and traced examples, states its time and space complexity, and ends with the common interview patterns. Every code example runs in your browser.

Start after Week 2, when you know functions, lists, dictionaries and classes. Day 28 previews four patterns; this track covers them and many more.

## How to use this track

- Do the topics in order. Later topics use earlier ones: a heap is drawn as a tree, and graph search uses a queue and a stack.
- Plan about 3 hours per topic: 90 minutes for the lesson and 90 for practice.
- Draw each structure on paper before you code it. In interviews you are usually expected to sketch the structure while you explain your approach.
- Say the time and space complexity of each solution aloud. Interviews almost always ask for it.
- Save your code in a `my-code` folder inside each topic folder, for example `dsa/topic-01-big-o/my-code/ex1.py`. To create it in VS Code, right-click the topic folder and select **New Folder**.
- The practice gives hints, not solutions. For a code review, send your code to Claude with `DSA topic 3 review`.

## Topics

| Topic | Title | Where it is used | Patterns you will learn |
|---|---|---|---|
| [1](topic-01-big-o/lesson.md) | Big O and Complexity | estimating whether code will scale to large inputs | counting steps, constraints |
| [2](topic-02-arrays-strings/lesson.md) | Arrays and Strings | time series, text processing | prefix sums, in-place edits |
| [3](topic-03-hash-maps-sets/lesson.md) | Hash Maps and Sets | caches, indexes, counting events | lookup, counting, grouping |
| [4](topic-04-two-pointers-sliding-window/lesson.md) | Two Pointers and Sliding Window | moving averages, rate limits over a time window | opposite ends, fast and slow, windows |
| [5](topic-05-stacks-queues/lesson.md) | Stacks and Queues | undo history, parsing expressions, task queues | matching brackets, monotonic stack |
| [6](topic-06-linked-lists/lesson.md) | Linked Lists | LRU caches, browser history | reversal, cycle detection |
| [7](topic-07-recursion-backtracking/lesson.md) | Recursion and Backtracking | folder traversal, constraint search | subsets, permutations |
| [8](topic-08-sorting/lesson.md) | Sorting Algorithms | ranking results, preparing data for binary search | merge sort, quick sort, custom keys |
| [9](topic-09-binary-search/lesson.md) | Binary Search | lookups in sorted data, finding a threshold | search on answer, boundaries |
| [10](topic-10-trees-bst/lesson.md) | Trees and Binary Search Trees | file systems, HTML documents, ordered indexes | traversals, BST search |
| [11](topic-11-heaps/lesson.md) | Heaps and Priority Queues | task schedulers, top-k queries | top k, merge k lists |
| [12](topic-12-graphs/lesson.md) | Graphs: BFS and DFS | route planning, dependency resolution, social networks | shortest path, islands, ordering |
| [13](topic-13-dynamic-programming/lesson.md) | Dynamic Programming | minimum-cost and counting problems, edit distance | memoisation, tables |
| [14](topic-14-greedy-intervals/lesson.md) | Greedy Algorithms and Intervals | meeting-room booking, scheduling | merge intervals, scheduling |
| [15](topic-15-tries-union-find/lesson.md) | Tries and Union-Find | autocomplete, grouping connected records | prefix search, connected groups |

## What each diagram colour means

The colours mean the same in every diagram:

| Colour | Meaning |
|---|---|
| Blue | code, names and inputs |
| Green | results, output, the correct answer |
| Yellow | the one thing to look at right now, such as the current item |
| Red | errors, wrong answers, removed items |
| Purple | structure: nodes, types, classes |
| Orange | a step or an action |
| Gray | plain containers |

Start with [Topic 1: Big O and Complexity](topic-01-big-o/lesson.md).
