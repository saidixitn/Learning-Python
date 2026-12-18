# Topic 5: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `DSA topic 5 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Each file defines the function and then prints the test calls shown in the exercise.
- Treat every exercise as an interview question. Before coding, write in a comment: the problem in your own words, two examples including an edge case, and the brute-force idea. After coding, write the time and space complexity in a comment.
- Draw the input on paper first. Boxes for list items, arrows for the steps.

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

Pushing puts the first character at the bottom and the last character on top. Popping returns them top first, which is the reverse order.
</details>

<details><summary>Hint 2</summary>

Collect the popped characters in a list and join them once at the end with `"".join(...)`. Adding to a string with `+=` in a loop can be O(n^2) (Topic 1).
</details>

---

### Exercise 2: Pass the parcel

Children sit in a circle and pass a parcel. The first child in the list holds the parcel and counts as 1, the next child counts as 2, and so on round the circle. The child who reaches count `k` leaves the circle, and counting starts again at 1 from the next child. Write `last_player(names, k)` that returns a tuple: the list of names in the order they leave, and the name of the last child left. Use a `deque`.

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

The front of the deque is the child holding the parcel. Passing the parcel means taking the front child and putting them at the back: `q.append(q.popleft())`.
</details>

<details><summary>Hint 2</summary>

Pass the parcel `k - 1` times, then the child at the front leaves for good. Repeat while more than one child is left. What is the time complexity in terms of `n` and `k`?
</details>

---

### Exercise 3: Remove matching neighbours

A word game removes any two equal letters that sit next to each other. Removing a pair can bring two new equal letters together, and they are removed too. Write `remove_pairs(text)` that returns what is left.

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

Keep a stack of the letters kept so far. The top of the stack is the letter just before the new one.
</details>

<details><summary>Hint 2</summary>

If the new letter equals the top of the stack, pop the top and do not push the new letter. Otherwise push it. The stack, joined, is the answer.
</details>

---

## Level 2: Application

### Exercise 4: Simplify a file path

A file browser lets users type paths such as `/home//user/./docs/../photos/`. In a path, `.` means "this folder", `..` means "go up one folder", and repeated slashes count as one. Write `simplify_path(path)` that returns the shortest equivalent path, starting with `/` and with no slash at the end.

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

Split the path on `"/"`. Skip empty parts and `"."`. Every other name is a folder you walk into: push it onto a stack.
</details>

<details><summary>Hint 2</summary>

`".."` pops the last folder, but only if the stack is not empty: you cannot go above the root. At the end, join the stack with `"/"` and put one `"/"` in front.
</details>

---

### Exercise 5: Stock price span

The **span** of a share price on a day is the number of days in a row, ending today, on which the price was less than or equal to today's price. Write `stock_span(prices)` that returns the span of every day in O(n) time.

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

This is "previous greater element", a monotonic stack problem. The span is the distance from today back to the last day with a **higher** price. Keep a stack of day indexes.
</details>

<details><summary>Hint 2</summary>

For each day, pop every index whose price is less than or equal to today's. If the stack is now empty, no earlier day was higher, so the span is `i + 1`. Otherwise it is `i - stack[-1]`. Then push today.
</details>

---

### Exercise 6: Requests in the last window

A server counts how many requests arrived recently. Write a class `RecentRequests` with a `window` (default 3000 milliseconds) and a method `ping(t)` that records a request at time `t` and returns how many requests happened in the range `[t - window, t]`. Each `t` is larger than the one before.

```python
rr = RecentRequests()
print([rr.ping(t) for t in (1, 100, 3001, 3002, 6500)])
rr = RecentRequests(10)
print([rr.ping(t) for t in (5, 6, 15, 16, 17, 40)])
```

Expected output:

```
[1, 2, 3, 3, 1]
[1, 2, 3, 3, 3, 1]
```

<details><summary>Hint 1</summary>

Store the times in a `deque`. New times join at the back. Old times are always at the front, because times only grow.
</details>

<details><summary>Hint 2</summary>

In `ping`, append `t`, then `popleft()` while the front time is less than `t - window`. The length of the deque is the answer. Why is this amortized O(1) per call?
</details>

---

## Level 3: Challenge

### Exercise 7: Decode a repeated string

A compressed message writes `k[text]` to mean `text` repeated `k` times, and brackets can be nested. Write `decode_string(s)` that returns the decoded message. Numbers can have more than one digit.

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

Keep two things as you read: the text built so far at the current level, and the number being read. Build multi-digit numbers with `num = num * 10 + int(ch)`.
</details>

<details><summary>Hint 2</summary>

At `[`, push a pair (the text so far, the number) onto a stack and start a fresh text and number. At `]`, pop the pair: the new current text is the saved text plus the current text repeated the saved number of times. Letters are simply added to the current text.
</details>

---

### Exercise 8: Largest rectangle in a bar chart

A bar chart has bars of width 1. Write `largest_rectangle(heights)` that returns the area of the largest rectangle that fits completely inside the bars. Aim for O(n) time.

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

The brute force tries every pair of left and right edges and takes the shortest bar between them: O(n^2). The fast idea asks, for every bar: how far can a rectangle of **this bar's height** stretch to the left and to the right? It stops at the first shorter bar on each side.
</details>

<details><summary>Hint 2</summary>

Keep a stack of bars with increasing heights, each stored with the index where its rectangle can start. When a shorter bar arrives, pop the taller bars: each popped bar's rectangle ends just before the new bar, so its area is its height times the distance. The new bar can start where the last popped bar started. Add a bar of height 0 at the end so every bar is popped.
</details>

---

## Project: Text Editor With Undo and Redo

Build the core of a text editor whose undo and redo buttons work like a real app's, and which processes commands from a queue. Create `my-code/text_editor.py`.

**Requirements**

- [ ] A class `Editor` with a `text` attribute that starts as `""`
- [ ] `type(s)` adds `s` to the end of the text; `delete(n)` removes the last `n` characters (or all of them if there are fewer)
- [ ] Every `type` and `delete` is pushed onto an undo stack, with enough information to reverse it. A delete must remember the characters it removed.
- [ ] `undo()` reverses the most recent action and pushes it onto a redo stack; `redo()` does it again. Both return `False` when there is nothing to undo or redo.
- [ ] A new `type` or `delete` clears the redo stack
- [ ] An attribute `recent`, a `deque(maxlen=3)`, keeps the last 3 successful commands, such as `"type !"` or `"undo"`
- [ ] `run(editor, commands)` puts the command strings in a `deque` and processes them in FIFO order with `popleft()`. Everything after the first space of a command is its argument, so `"type  world"` types `" world"` with its leading space. For each command it prints one line: the command and the new text, or `nothing to undo` / `nothing to redo` when `undo()` or `redo()` returns `False`.
- [ ] Every editor operation is O(1) apart from the string work itself. Write the complexity above each method.

Example run:

```python
ed = Editor()
run(ed, ["type Hello", "type  world", "delete 5", "type there", "undo", "undo", "redo",
         "type !", "redo", "undo", "undo"])
print("Recent:", list(ed.recent))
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
type !         -> 'Hello !'
redo           nothing to redo
undo           -> 'Hello '
undo           -> 'Hello world'
Recent: ['type !', 'undo', 'undo']
```

<details><summary>Hint 1</summary>

Store each action as a small tuple such as `("type", "Hello")` or `("delete", "world")`. Undoing a type removes that many characters from the end; undoing a delete adds the saved characters back. Redo does the original action again.
</details>

<details><summary>Hint 2</summary>

Use `cmd.partition(" ")` to split a command into its name and its argument at the first space only. Print each line with an f-string such as `f"{cmd:<14} -> {editor.text!r}"`: `<14` pads the command to 14 characters and `!r` shows the quotes.
</details>

**Extensions**

- Add `check_brackets()` that uses the valid-brackets stack from the lesson to report the position of the first unmatched bracket in the text.
- Group fast typing: consecutive `type` commands within one `run` call are undone together, the way real editors undo a whole word at a time.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Time and space complexity written in a comment for every exercise
- [ ] Text editor runs the example and prints the same output
- [ ] Explained why `list.pop(0)` is slow and drew a monotonic stack on paper without notes
- [ ] Self-check score of 4/5 or higher
- [ ] Code committed and pushed to GitHub

Next: [Topic 6: Linked Lists](../topic-06-linked-lists/lesson.md)
