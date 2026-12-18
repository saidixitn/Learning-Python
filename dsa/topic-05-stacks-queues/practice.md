# Topic 5: Practice

## Instructions

- Type every line yourself rather than copying it; writing the code is how the patterns become familiar.
- Work on each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 5 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Before coding, write a comment with: the problem in your own words, two examples (one of them an edge case such as an empty list), and the simplest slow idea. After coding, add a comment with the time and space complexity.
- Sketch the input on paper first, with one box per item and the stack or queue drawn beside it, and trace the first few steps by hand.

---

## Level 1: Fundamentals

### Exercise 1: Reverse with a stack

Write `reverse_with_stack(text)` that reverses a string by pushing every character onto a stack and then popping them all. Do not use slicing or `reversed()`.

```python
print(reverse_with_stack("stack"))
print(reverse_with_stack("Hello, world"))
print(repr(reverse_with_stack("")))
```

Expected output:

```
kcats
dlrow ,olleH
''
```

<details><summary>Hint 1</summary>

After all pushes, the first character is at the bottom and the last character is on top. Popping returns them from the top down, which is the reverse order.
</details>

<details><summary>Hint 2</summary>

Collect the popped characters in a list and join them once at the end with `"".join(...)`. Building a string with `+=` in a loop can be O(n^2), because strings are immutable and each step may copy the whole string (Topic 1).
</details>

---

### Exercise 2: Circular elimination with a deque

This is the Josephus problem, a classic exercise in rotating a queue. The players in `names` are arranged in a circle. Counting starts at 1 with the first player and continues round the circle; the player counted `k` is eliminated, and counting restarts at 1 with the next player. Write `last_player(names, k)` that returns a tuple: the list of names in the order they are eliminated, and the name of the last remaining player. `names` has at least one name and `k >= 1`. Use a `deque`.

```python
print(last_player(["Asha", "Ben", "Chen", "Dev", "Eva"], 3))
print(last_player(["Asha", "Ben"], 1))
print(last_player(["Solo"], 4))
```

Expected output:

```
(['Chen', 'Asha', 'Eva', 'Ben'], 'Dev')
(['Asha'], 'Ben')
([], 'Solo')
```

<details><summary>Hint 1</summary>

Let the front of the deque be the player currently counted. Moving the count to the next player means taking the front player and putting them at the back: `circle.append(circle.popleft())`. `circle.rotate(-1)` does the same.
</details>

<details><summary>Hint 2</summary>

Rotate `k - 1` times, then remove the player at the front for good. Repeat while more than one player remains. What is the time complexity in terms of `n` and `k`?
</details>

---

### Exercise 3: Remove matching neighbours

Repeatedly remove any two equal adjacent characters from a string. Removing a pair can make two new equal characters adjacent, and they are removed as well. Write `remove_pairs(text)` that returns the string that remains when no adjacent pair is left. For `"abbaca"`: remove `bb` to get `"aaca"`, then remove `aa` to get `"ca"`.

```python
print(remove_pairs("abbaca"))
print(repr(remove_pairs("aabbcc")))
print(remove_pairs("abc"))
print(remove_pairs("mississippi"))
```

Expected output:

```
ca
''
abc
m
```

<details><summary>Hint 1</summary>

Keep a stack of the characters kept so far. The top of the stack is the character immediately before the new one.
</details>

<details><summary>Hint 2</summary>

If the new character equals the top of the stack, pop the top and do not push the new character. Otherwise push it. The stack, joined into a string, is the answer.
</details>

---

## Level 2: Application

### Exercise 4: Simplify a file path

Unix file systems accept paths such as `/home//user/./docs/../photos/`. In a path, `.` refers to the current directory, `..` to the parent directory, and repeated slashes are treated as one. Write `simplify_path(path)` that returns the canonical path: the shortest absolute path to the same directory. The result starts with `/` and has no trailing `/`, except for the root directory, which is `/`. Going up from the root stays at the root.

```python
print(simplify_path("/home//user/./docs/../photos/"))
print(simplify_path("/../"))
print(simplify_path("/a/b/c/../../d"))
```

Expected output:

```
/home/user/photos
/
/a/d
```

<details><summary>Hint 1</summary>

Split the path on `"/"`. Skip empty parts and `"."`. Every other part is a directory name: push it onto a stack.
</details>

<details><summary>Hint 2</summary>

`".."` pops the last directory, but only if the stack is not empty, since nothing is above the root. At the end, join the stack with `"/"` and prefix one `"/"`.
</details>

---

### Exercise 5: Stock price span

The **span** of a share price on a given day is the number of consecutive days, ending with that day, on which the price was less than or equal to that day's price. Write `stock_span(prices)` that returns the span of every day in O(n) time.

```python
print(stock_span([100, 80, 60, 70, 60, 75, 85]))
print(stock_span([10, 20, 30]))
print(stock_span([30, 20, 10]))
```

Expected output:

```
[1, 1, 1, 2, 1, 4, 6]
[1, 2, 3]
[1, 1, 1]
```

<details><summary>Hint 1</summary>

This is the "previous greater element" problem, solved with a monotonic stack. The span is the distance from today back to the most recent day with a **higher** price. Keep a stack of day indexes.
</details>

<details><summary>Hint 2</summary>

For each day, pop every index whose price is less than or equal to today's. If the stack is now empty, no earlier day was higher, so the span is `i + 1`. Otherwise it is `i - stack[-1]`. Then push today.
</details>

---

### Exercise 6: Requests in the last window

Rate limiters and monitoring dashboards count the requests received in a recent time window. Write a class `RecentRequests`. Its constructor takes `window`, in milliseconds, with a default of 3000. Its method `ping(timestamp)` records a request at that time and returns how many requests arrived from `timestamp - window` to `timestamp`, both ends included. Each timestamp is larger than the one before.

```python
counter = RecentRequests()
print([counter.ping(time_ms) for time_ms in (1, 100, 3001, 3002, 6500)])
counter = RecentRequests(10)
print([counter.ping(time_ms) for time_ms in (5, 6, 15, 16, 17, 40)])
```

Expected output:

```
[1, 2, 3, 3, 1]
[1, 2, 3, 3, 3, 1]
```

<details><summary>Hint 1</summary>

Store the timestamps in a `deque`. New timestamps are appended at the back. Because timestamps only increase, the oldest are always at the front.
</details>

<details><summary>Hint 2</summary>

In `ping`, append `timestamp`, then `popleft()` while the front time is less than `timestamp - window`. The length of the deque is the answer. Why is this amortized O(1) per call?
</details>

---

## Level 3: Challenge

### Exercise 7: Decode a repeated string

An encoding writes `k[text]` to mean `text` repeated `k` times, and brackets can be nested. Write `decode_string(encoded)` that returns the decoded string. Repeat counts can have more than one digit. Assume the input is always valid and contains only lowercase letters, digits and square brackets.

```python
print(decode_string("3[a]2[bc]"))
print(decode_string("3[a2[c]]"))
print(decode_string("2[abc]3[cd]ef"))
print(decode_string("10[x]"))
```

Expected output:

```
aaabcbc
accaccacc
abcabccdcdcdef
xxxxxxxxxx
```

<details><summary>Hint 1</summary>

Track two values while reading: the text built so far at the current nesting level, and the repeat count being read. Build multi-digit numbers with `number = number * 10 + int(char)`.
</details>

<details><summary>Hint 2</summary>

At `[`, push a pair (the text so far, the count) onto a stack and start a new text and count. At `]`, pop the pair: the new current text is the saved text plus the current text repeated the saved number of times. Letters are appended to the current text.
</details>

---

### Exercise 8: Largest rectangle in a bar chart

A histogram has bars of width 1 placed side by side. Write `largest_rectangle(heights)` that returns the area of the largest rectangle that fits entirely within the bars. For `[2, 1, 5, 6, 2, 3]` the answer is 10: height 5 across the two bars of heights 5 and 6. Aim for O(n) time.

```python
print(largest_rectangle([2, 1, 5, 6, 2, 3]))
print(largest_rectangle([2, 4]))
print(largest_rectangle([]))
print(largest_rectangle([3, 3, 3, 3]))
```

Expected output:

```
10
4
0
12
```

<details><summary>Hint 1</summary>

The brute-force solution tries every pair of left and right edges and uses the shortest bar between them: O(n^2). The efficient solution asks, for each bar, how far a rectangle of **that bar's height** extends to the left and right. It stops at the first shorter bar on each side.
</details>

<details><summary>Hint 2</summary>

Keep a stack of bars with increasing heights, each stored with the index where its rectangle can start. When a shorter bar arrives, pop the taller bars: each popped bar's rectangle ends just before the new bar, so its area is its height times that width. The new bar can start where the last popped bar started. Append a bar of height 0 at the end so that every bar is eventually popped.
</details>

---

## Project: Text Editor With Undo and Redo

Build the core of a text editor with undo and redo. The undo and redo history uses two stacks, the commands are processed from a queue, and a bounded deque records recent activity. Create `my-code/text_editor.py`.

**Requirements**

- [ ] A class `Editor` with a `text` attribute that starts as `""`
- [ ] `type_text(new_text)` adds `new_text` to the end of the text; `delete(count)` removes the last `count` characters (or all of them if there are fewer)
- [ ] Every `type_text` and `delete` is pushed onto an undo stack, with enough information to reverse it. A delete must remember the characters it removed.
- [ ] `undo()` reverses the most recent action and pushes it onto a redo stack; `redo()` does it again. Both return `True` when they did something and `False` when there is nothing to undo or redo.
- [ ] A new `type_text` or `delete` clears the redo stack
- [ ] An attribute `recent`, a `deque(maxlen=3)`, keeps the last 3 successful commands, such as `"type all"` or `"undo"`
- [ ] `run(editor, commands)` puts the command strings in a `deque` and processes them in FIFO order with `popleft()`. A command is `type TEXT`, `delete COUNT`, `undo` or `redo`. Everything after the first space is the argument, so `"type  world"` types `" world"` with its leading space. For each command it prints one line: the command and the new text, or `nothing to undo` / `nothing to redo` when `undo()` or `redo()` returns `False`.
- [ ] Every editor operation is O(1) apart from the string work itself. Write the complexity above each method.

Example run:

```python
editor = Editor()
run(editor, ["type Hello", "type  world", "delete 5", "type there", "undo", "undo", "redo",
             "type all", "redo", "undo", "undo"])
print("Recent:", list(editor.recent))
```

Example output:

```
type Hello     -> 'Hello'
type  world    -> 'Hello world'
delete 5       -> 'Hello '
type there     -> 'Hello there'
undo           -> 'Hello '
undo           -> 'Hello world'
redo           -> 'Hello '
type all       -> 'Hello all'
redo           nothing to redo
undo           -> 'Hello '
undo           -> 'Hello world'
Recent: ['type all', 'undo', 'undo']
```

<details><summary>Hint 1</summary>

Store each action as a tuple such as `("type", "Hello")` or `("delete", "world")`. Undoing a type removes that many characters from the end. Undoing a delete appends the saved characters again. Redo repeats the original action.
</details>

<details><summary>Hint 2</summary>

Use `command.partition(" ")` to split a command into its name and its argument at the first space only. Print each line with an f-string such as `f"{command:<14} -> {editor.text!r}"`: `<14` pads the command to 14 characters and `!r` shows the quotes.
</details>

**Extensions**

- Add `check_brackets()` that uses the valid-brackets stack from the lesson to report the position of the first unmatched bracket in the text.
- Group typing: consecutive `type` commands in one `run` call are undone together, the way many editors undo a whole word at a time.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Text editor runs the example and prints the same output
- [ ] Can explain why `list.pop(0)` is O(n) and trace a monotonic stack on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 6: Linked Lists](../topic-06-linked-lists/lesson.md)
