# Data Structures and Algorithms for Interviews

This track teaches the data structures and algorithms that coding interviews test, in Python, with a picture for almost every idea. Each topic has a lesson and a practice page, like the days of the main course. Every lesson starts from a real-world example, draws the structure step by step, and ends with the interview patterns that use it. Every code example runs in your browser.

Take this track after Week 2 of the Python course, when you know functions, lists, dictionaries and classes. Day 28 is a short preview of four patterns; this track covers them and many more in depth.

## How to use this track

- Work through the topics in order. Later topics use earlier ones: a heap is drawn as a tree, and graph search uses a queue and a stack.
- Plan about 3 hours per topic: 90 minutes for the lesson, 90 minutes for practice.
- Draw each structure on paper before you code it. Interviewers expect you to sketch boxes and arrows on a whiteboard.
- Say the time and space complexity of every solution aloud. This is asked in almost every interview.
- Save your code in a `my-code` folder inside each topic folder, for example `dsa/topic-01-big-o/my-code/ex1.py`. Create the folder the first time (in VS Code, right-click the topic folder and select **New Folder**).
- Only hints are given, never full solutions. For a code review, send your code to Claude with `DSA topic 3 review`.

## Topics

| Topic | Title | Real-world example | Patterns you will learn |
|---|---|---|---|
| [1](topic-01-big-o/lesson.md) | Big O and Complexity | finding a name in a phone book | counting steps, constraints |
| [2](topic-02-arrays-strings/lesson.md) | Arrays and Strings | seats in a cinema row | prefix sums, in-place edits |
| [3](topic-03-hash-maps-sets/lesson.md) | Hash Maps and Sets | a library catalogue | lookup, counting, grouping |
| [4](topic-04-two-pointers-sliding-window/lesson.md) | Two Pointers and Sliding Window | a train carriage window view | opposite ends, fast and slow, windows |
| [5](topic-05-stacks-queues/lesson.md) | Stacks and Queues | the undo button, a ticket line | matching brackets, monotonic stack |
| [6](topic-06-linked-lists/lesson.md) | Linked Lists | a music playlist | reversal, cycle detection |
| [7](topic-07-recursion-backtracking/lesson.md) | Recursion and Backtracking | Russian nesting dolls, a maze | subsets, permutations |
| [8](topic-08-sorting/lesson.md) | Sorting Algorithms | sorting a hand of cards | merge sort, quick sort, custom keys |
| [9](topic-09-binary-search/lesson.md) | Binary Search | guessing a number | search on answer, boundaries |
| [10](topic-10-trees-bst/lesson.md) | Trees and Binary Search Trees | a company org chart | traversals, BST search |
| [11](topic-11-heaps/lesson.md) | Heaps and Priority Queues | a hospital emergency room | top k, merge k lists |
| [12](topic-12-graphs/lesson.md) | Graphs: BFS and DFS | a city map, a friend network | shortest path, islands, ordering |
| [13](topic-13-dynamic-programming/lesson.md) | Dynamic Programming | making change with coins | memoisation, tables |
| [14](topic-14-greedy-intervals/lesson.md) | Greedy Algorithms and Intervals | booking meeting rooms | merge intervals, scheduling |
| [15](topic-15-tries-union-find/lesson.md) | Tries and Union-Find | search box autocomplete | prefix search, connected groups |

## What each diagram colour means

The colours mean the same thing in every picture:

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
