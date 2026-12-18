# Day 5: Lists and Tuples

This lesson covers how to store many values in a single variable. You will learn the list, Python's most widely used data structure, and the tuple, its unchangeable counterpart. You will access items by index, extract parts with slicing, add, remove and sort items, iterate over lists, and learn why copying a list needs care. Almost all real data, from a shopping cart to a dataset used to train an AI model, is a collection of values, so this lesson is essential.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create lists and access their elements with positive and negative indexes
- Extract parts of a list or string with slicing
- Explain the difference between mutable and immutable objects
- Add, remove, count, find and sort elements with list methods
- Explain the difference between an in-place method (`sort()`) and a function that returns a new list (`sorted()`)
- Convert between strings and lists with `split()` and `join()`
- Iterate over a list, with and without `enumerate()`, and build a filtered list
- Explain aliasing and make a real copy of a list
- Work with nested lists, tuples, and tuple packing and unpacking

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **List** | An ordered, mutable collection of values, written in square brackets | `[87, 45, 92]` |
| **Element** (item) | One value stored in a list | `45` in `[87, 45, 92]` |
| **Sequence** | An ordered collection whose elements can be accessed by position | lists, tuples, strings, `range` |
| **Index** | The position number of an element in a sequence | in `scores[2]`, the index is `2` |
| **Zero-based indexing** | Counting positions from 0, so the first element has index 0 | `scores[0]` is the first element |
| **Negative index** | An index counted from the end; `-1` is the last element | `scores[-1]` |
| **IndexError** | The exception raised when an index is outside the valid range | `scores[10]` on a 4-element list |
| **Slicing** | Extracting a part of a sequence with `[start:stop:step]` | `scores[1:3]` |
| **Palindrome** | A word that reads the same forwards and backwards | `"racecar"` |
| **Mutable** | Can be changed after it is created | lists |
| **Immutable** | Cannot be changed after it is created | strings, tuples, integers |
| **Method** | A function that belongs to an object, called with a dot | `cart.append("milk")` |
| **In-place operation** | An operation that changes the original object instead of creating a new one | `scores.sort()` |
| **None** | A special value that means "no value"; returned by functions that return nothing useful | the result of `scores.sort()` |
| **ValueError** | The exception raised when a value is the right type but not acceptable | `cart.remove("pizza")` when absent |
| **enumerate()** | A built-in function that gives each element together with its position | `enumerate(playlist, start=1)` |
| **Filter pattern** | Building a new list that contains only the elements that meet a condition | prices under Rs. 1000 |
| **Reference** | A name's link to an object in memory; several names can refer to the same object | `b = a` |
| **Aliasing** | Two or more names referring to the same mutable object | changing `b` also changes `a` |
| **Copy** | A new, separate object with the same contents | `a.copy()` |
| **Nested list** | A list whose elements are themselves lists | `[["Riya", 91], ["Arjun", 78]]` |
| **Tuple** | An ordered, immutable collection of values, written in parentheses | `(17.385, 78.486)` |
| **Packing** | Grouping several values into one tuple | `point = 3, 4` |
| **Unpacking** | Assigning the elements of a sequence to several names at once | `x, y = point` |
| **Key function** | A function that tells `sorted()` or `sort()` what value to sort by | `key=len` |
| **Lambda expression** | A short, unnamed function written in one expression | `lambda player: player[1]` |
| **Conditional expression** | A one-line expression that chooses between two values | `"Pass" if marks >= 40 else "Fail"` |

## Recall

Answer these questions from Day 4 before you continue.

1. What values does `range(1, 4)` produce?
2. In the accumulator pattern, should `total = 0` be placed inside the loop or before it?
3. What does the `break` statement do?

<details>
<summary>Answers</summary>

1. `1, 2, 3`. The stop value 4 is exclusive.
2. Before the loop. Inside the loop, it would be reset to 0 on every iteration.
3. It exits the loop immediately. No further iterations run.

</details>

---

## 1. What a List Is

Until now, each variable has held a single value. A music playlist may contain 200 songs, and creating 200 separate variables would be impractical. A **list** solves this: it stores many values, in order, under one name.

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu", "Blinding Lights"]
```

A list is written in square brackets `[ ]`, with its values separated by commas. Each value is called an **element** (or item). A list is a **sequence**: an ordered collection in which every element has a fixed position.

Each position has a number called an **index**. Python uses **zero-based indexing**: the first element has index `0`, the second has index `1`, and so on. Elements can also be reached with a **negative index**, counted from the end.

```
 index:       0            1              2                3
        +----------+------------+-------------+-----------------+
        | Kesariya |  Believer  | Naatu Naatu | Blinding Lights |
        +----------+------------+-------------+-----------------+
 negative:   -4           -3             -2               -1
```

Lists can hold any type of value:

```python
scores = [87, 45, 92, 60]
profile = ["Riya", 24, True, 5.9]   # mixed types are allowed, but uncommon in practice
empty = []                          # an empty list, ready to be filled
```

Lists are used everywhere: items in a shopping cart, messages in a chat, rows in a spreadsheet, and the data passed to machine learning models.

---

## 2. Indexing

To read one element, write the list name followed by the index in square brackets.

![The list playlist holds Kesariya, Believer, Naatu Naatu and Blinding Lights. Indexes count from 0 on the left, so the last index is 3. Negative indexes count from -1 on the right. playlist[2] and playlist[-2] are the same element, Naatu Naatu.](images/list-index.svg)

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu", "Blinding Lights"]

print(playlist[0])
print(playlist[2])
print(playlist[-1])
print(playlist[-2])
print(len(playlist))
```

Output:

```
Kesariya
Naatu Naatu
Blinding Lights
Naatu Naatu
4
```

Think of the index as "the number of steps from the start". The first element is zero steps away, so its index is `0`. The built-in function `len()` returns the number of elements, so the last valid index is always `len(playlist) - 1`.

If you use an index that does not exist, Python raises an **IndexError**:

```python
print(playlist[10])
```

```
IndexError: list index out of range
```

### Changing an element

Assigning to an index replaces the element at that position:

![Before: playlist holds Kesariya, Believer, Naatu Naatu and Blinding Lights. playlist[1] = "Thunder" replaces the element at index 1. After: Kesariya, Thunder, Naatu Naatu, Blinding Lights. It is the same list with one element changed.](images/list-change.svg)

```python
playlist[1] = "Thunder"
print(playlist)
```

Output:

```
['Kesariya', 'Thunder', 'Naatu Naatu', 'Blinding Lights']
```

### Strings are sequences too

A string is also a sequence, so indexing works the same way:

```python
name = "PYTHON"
print(name[0])
print(name[-1])
```

Output:

```
P
N
```

However, you cannot change a character inside a string:

```python
name[0] = "J"
```

```
TypeError: 'str' object does not support item assignment
```

This is the difference between mutable and immutable objects. An object is **mutable** if it can be changed after it is created; lists are mutable. An object is **immutable** if it cannot be changed; strings, integers, floats and tuples are immutable. String methods such as `upper()` never change the original string. They return a new one.

---

## 3. Slicing

![The list numbers holds 10, 20, 30, 40, 50 and 60 at indexes 0 to 5. numbers[1:4] takes indexes 1, 2 and 3: [20, 30, 40]. numbers[:3] gives [10, 20, 30]. numbers[3:] gives [40, 50, 60]. numbers[-2:] gives [50, 60]. numbers[::2] takes every second element: [10, 30, 50].](images/slicing.svg)

**Slicing** extracts a part of a sequence and returns it as a new list (or a new string). The syntax is `sequence[start:stop:step]`. As with `range()`, the stop position is exclusive.

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])     # index 1 up to, but not including, index 4
print(numbers[:3])      # from the start
print(numbers[3:])      # to the end
print(numbers[-2:])     # the last two elements
print(numbers[::2])     # every second element
print(numbers[::-1])    # the whole list in reverse order
```

Output:

```
[20, 30, 40]
[10, 20, 30]
[40, 50, 60]
[50, 60]
[10, 30, 50]
[60, 50, 40, 30, 20, 10]
```

| Part | Default when omitted |
|---|---|
| `start` | the beginning of the sequence |
| `stop` | the end of the sequence |
| `step` | `1` |

Unlike indexing, slicing never raises an `IndexError`. A slice that goes past the end simply stops at the end: `numbers[2:100]` returns `[30, 40, 50, 60]`.

**Real-world use:** a search page that shows the top three results uses `results[:3]`. A chat app that shows the five most recent messages uses `messages[-5:]`.

Slicing works on strings as well:

```python
word = "racecar"
print(word[::-1])
print(word == word[::-1])
```

Output:

```
racecar
True
```

A word that reads the same forwards and backwards is called a **palindrome**. Comparing a string with its reversed slice is a direct way to test for one.

---

## 4. Adding and Removing Elements

A **method** is a function that belongs to an object. You call it with a dot after the object: `cart.append("eggs")`. Lists have methods for adding and removing elements. Because lists are mutable, these methods change the list itself.

![The cart list step by step: append adds eggs at the end, insert(0, "coffee") adds coffee at the front, extend adds jam and rice, remove("bread") takes out bread and pop() takes out the last item, rice.](images/list-methods.svg)

```python
cart = ["milk", "bread"]

cart.append("eggs")             # add one element to the end
print(cart)
cart.insert(0, "coffee")        # add an element at index 0
print(cart)
cart.extend(["jam", "rice"])    # add every element of another list
print(cart)

cart.remove("bread")            # remove the first element equal to "bread"
print(cart)
last_item = cart.pop()          # remove and return the last element
print(last_item)
first_item = cart.pop(0)        # remove and return the element at index 0
print(first_item)
print(cart)
```

Output:

```
['milk', 'bread', 'eggs']
['coffee', 'milk', 'bread', 'eggs']
['coffee', 'milk', 'bread', 'eggs', 'jam', 'rice']
['coffee', 'milk', 'eggs', 'jam', 'rice']
rice
coffee
['milk', 'eggs', 'jam']
```

| Method | Effect | Real-world example |
|---|---|---|
| `append(x)` | adds `x` to the end | add a product to a cart |
| `insert(i, x)` | adds `x` at index `i`, shifting later elements right | pin a chat to the top of a list |
| `extend(other)` | adds every element of `other` to the end | merge two shopping lists |
| `remove(x)` | removes the first element equal to `x` | remove "bread" from a cart |
| `pop()` | removes the last element and returns it | undo the most recent action |
| `pop(i)` | removes the element at index `i` and returns it | serve the first customer in a queue |
| `clear()` | removes every element | empty a cart after checkout |

Note the difference between `remove()` and `pop()`: `remove()` finds an element by its **value**, while `pop()` works by **index** and gives the removed element back as its return value.

If you try to remove a value that is not in the list, Python raises a **ValueError**: the argument has an acceptable type, but its value is not acceptable here.

```python
cart.remove("pizza")
```

```
ValueError: list.remove(x): x not in list
```

Check first with the membership operator: `if "pizza" in cart:`.

---

## 5. Inspecting a List

Several built-in functions work directly on a list of numbers:

```python
scores = [72, 95, 58, 88, 95]

print(len(scores))                  # number of elements
print(sum(scores))                  # total of all elements
print(max(scores))                  # largest element
print(min(scores))                  # smallest element
print(sum(scores) / len(scores))    # the average
```

Output:

```
5
408
95
58
81.6
```

Two list methods and the membership operator answer questions about the contents:

```python
print(95 in scores)          # is 95 present?
print(scores.count(95))      # how many times does 95 appear?
print(scores.index(88))      # at which index is the first 88?
```

Output:

```
True
2
3
```

`index()` raises a `ValueError` if the value is not present, just like `remove()`.

---

## 6. Sorting: In-Place versus a New List

Python offers two ways to sort, and the difference between them is important.

![Left: scores.sort() reorders the scores list itself, from [72, 95, 58, 88, 95] to [58, 72, 88, 95, 95], and returns None. Right: sorted(names) builds a new list, sorted_names, holding arjun, meera and zara, while names stays zara, arjun, meera.](images/sort-vs-sorted.svg)

The **method** `sort()` sorts the list **in place**. An **in-place operation** changes the original object rather than creating a new one.

```python
scores = [72, 95, 58, 88, 95]

scores.sort()
print(scores)

scores.sort(reverse=True)    # largest first
print(scores)
```

Output:

```
[58, 72, 88, 95, 95]
[95, 95, 88, 72, 58]
```

The **built-in function** `sorted()` returns a new sorted list and leaves the original unchanged:

```python
names = ["zara", "arjun", "meera"]
sorted_names = sorted(names)
print(sorted_names)
print(names)
```

Output:

```
['arjun', 'meera', 'zara']
['zara', 'arjun', 'meera']
```

| | `my_list.sort()` | `sorted(my_list)` |
|---|---|---|
| Kind | list method | built-in function |
| Changes the original? | yes | no |
| Return value | `None` | a new list |
| Works on | lists only | any iterable, including strings and tuples |

**None** is a special value that means "no value". `sort()` does its work by changing the list, so it returns `None`. This leads to a common mistake:

```python
names = ["zara", "arjun", "meera"]
result = names.sort()
print(result)
```

Output:

```
None
```

Never write `scores = scores.sort()`. It sorts the list and then replaces it with `None`. Write either `scores.sort()` or `scores = sorted(scores)`.

---

## 7. Strings and Lists: `split()` and `join()`

Converting between strings and lists is a very frequent task, especially when processing text.

![Top: "milk,eggs,bread".split(",") breaks the text at each comma into a list of three strings: milk, eggs and bread. Bottom: ", ".join(tags) glues the list python, ai, coding into one string, "python, ai, coding". join() is called on the separator.](images/split-join.svg)

The string method `split()` breaks a string into a list of strings. With no argument, it splits on whitespace. With an argument, it splits on that separator.

```python
sentence = "learn python every day"
words = sentence.split()
print(words)
print(len(words))

print("milk,eggs,bread".split(","))
```

Output:

```
['learn', 'python', 'every', 'day']
4
['milk', 'eggs', 'bread']
```

The string method `join()` does the reverse. It is called on the separator string, and its argument is the list to combine:

```python
tags = ["python", "ai", "coding"]
print(" #".join(tags))
print(", ".join(tags))
```

Output:

```
python #ai #coding
python, ai, coding
```

`join()` accepts only strings. If the list contains numbers, convert each one with `str()` first, or Python raises a `TypeError`.

---

## 8. Iterating Over a List

A list is an iterable, so a `for` loop can process each element in turn:

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu"]

for song in playlist:
    print(f"Now playing: {song}")
```

Output:

```
Now playing: Kesariya
Now playing: Believer
Now playing: Naatu Naatu
```

### Getting the position with `enumerate()`

When you need each element **and** its position, use the built-in function **`enumerate()`**. On each iteration it provides two values: a counter and the element. The `start` keyword argument sets the first counter value; the default is `0`.

![enumerate(playlist, start=1) pairs each song with a counter that starts at 1: 1 with Kesariya, 2 with Believer, 3 with Naatu Naatu. The loop unpacks each pair into position and song and prints 1. Kesariya, 2. Believer and 3. Naatu Naatu.](images/enumerate-pairs.svg)

```python
for position, song in enumerate(playlist, start=1):
    print(f"{position}. {song}")
```

Output:

```
1. Kesariya
2. Believer
3. Naatu Naatu
```

The loop header has two loop variables, `position` and `song`. This uses tuple unpacking, which is explained in Section 11.

### The filter pattern

The **filter pattern** builds a new list that contains only the elements that meet a condition. It follows the same shape as the accumulator pattern from Day 4: start with an empty list, then `append()` inside the loop.

![The filter pattern. Each price is checked with price < 1000. 499, 199 and 799 pass and are appended to under_1000. 1299 and 2499 fail and are left out. print(under_1000) shows [499, 199, 799].](images/filter-pattern.svg)

```python
prices = [499, 1299, 199, 2499, 799]
under_1000 = []

for price in prices:
    if price < 1000:
        under_1000.append(price)

print(under_1000)
```

Output:

```
[499, 199, 799]
```

**Real-world use:** when you select "Price: under Rs. 1000" on a shopping website, the server performs this same operation on its product list.

---

## 9. Aliasing and Copying

This section explains a behaviour that causes real bugs in professional code. Read it carefully.

![Left: after b = a, both names point to the same list, so b.append(4) changes it and a shows [1, 2, 3, 4]. Right: c = a.copy() makes a separate list, so c.append(5) changes only c: a stays [1, 2, 3] and c is [1, 2, 3, 5].](images/aliasing.svg)

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```

Output:

```
[1, 2, 3, 4]
```

The list `a` changed, even though the code only appended to `b`. The reason is that a variable does not contain an object. It holds a **reference**: a link to an object stored in memory. The assignment `b = a` does not create a new list. It makes `b` refer to the **same** list object as `a`. When two names refer to the same mutable object, this is called **aliasing**. A change made through either name is visible through both.

A useful comparison is a shared online document: two people with the same link are editing one document, not two.

The `is` operator confirms whether two names refer to the same object:

```python
print(a is b)
```

Output:

```
True
```

To create a separate, independent list, make a **copy**:

```python
a = [1, 2, 3]
c = a.copy()        # a[:] also creates a copy
c.append(5)
print(a)
print(c)
print(a is c)
```

Output:

```
[1, 2, 3]
[1, 2, 3, 5]
False
```

On Day 1, you saw that after `b = a` and `a = 99`, `b` kept its old value. That was reassignment: `a` was bound to a new object, and `b` still referred to the old one. Here, nothing is reassigned. The single shared list is **modified** in place, which is only possible because lists are mutable.

---

## 10. Nested Lists

A **nested list** is a list whose elements are themselves lists. It is the natural way to represent a table: the outer list holds the rows, and each inner list holds the values of one row.

![students is a list of three rows: Riya 91, Arjun 78 and Sana 85. students[1] picks the row at index 1, the list ['Arjun', 78]. students[1][0] then picks column 0 of that row, 'Arjun'.](images/nested-list.svg)

```python
# Each row: [name, marks]
students = [
    ["Riya", 91],
    ["Arjun", 78],
    ["Sana", 85],
]

print(students[1])        # the row at index 1
print(students[1][0])     # row 1, column 0

for row in students:
    print(f"{row[0]} scored {row[1]}")
```

Output:

```
['Arjun', 78]
Arjun
Riya scored 91
Arjun scored 78
Sana scored 85
```

`students[1][0]` is evaluated from left to right: `students[1]` gives the list `['Arjun', 78]`, and `[0]` then selects `'Arjun'` from it.

**Real-world use:** a spreadsheet, a CSV file and most AI datasets have this shape: a list of rows, where each row is a list of values. On Day 20 you will load such tables with the pandas library.

---

## 11. Tuples

A **tuple** is an ordered, **immutable** collection of values. It is written with parentheses `( )` instead of square brackets. Tuples support indexing, slicing, `len()` and iteration, but once a tuple is created, its elements cannot be changed, added or removed.

![The tuple location holds 17.385 and 78.486. Reading location[0] works and gives 17.385. Changing it with location[0] = 20 fails with a TypeError, because a tuple cannot change.](images/tuple-locked.svg)

```python
location = (17.385, 78.486)      # latitude and longitude of Hyderabad
rgb = (255, 87, 51)              # a colour as red, green and blue values

print(location[0])
location[0] = 20
```

Output:

```
17.385
TypeError: 'tuple' object does not support item assignment
```

### When to use a tuple

| Use a list `[ ]` when | Use a tuple `( )` when |
|---|---|
| the collection will change (cart, playlist) | the values form one fixed record (coordinates, a date, an RGB colour) |
| you need to add, remove or sort elements | you want to protect the data from accidental changes |

A tuple with one element needs a trailing comma: `(5,)` is a tuple, but `(5)` is just the integer `5` in parentheses.

### Packing and unpacking

**Packing** is grouping several values into one tuple. The parentheses are optional:

```python
point = 3, 4          # packing: point is the tuple (3, 4)
```

**Unpacking** is the reverse: assigning the elements of a sequence to several names in one statement.

```python
lat, lon = (17.385, 78.486)
print(lat)
print(lon)

name, age, city = ["Riya", 24, "Pune"]     # unpacking also works with lists
print(name, age, city)
```

Output:

```
17.385
78.486
Riya 24 Pune
```

The number of names on the left must equal the number of elements on the right. Otherwise Python raises a `ValueError`, for example `too many values to unpack (expected 2)`.

### Swapping two variables

In Day 1's practice (Exercise 7), swapping two values required a third, temporary variable. Packing and unpacking let you swap in one statement:

![Swapping with a, b = b, a. Before: a is 1 and b is 2. Step 1: Python works out the right side b, a and packs the values into the tuple (2, 1). Step 2: it unpacks that tuple, so a gets 2 and b gets 1. print(a, b) shows 2 1.](images/swap-unpack.svg)

```python
a, b = 1, 2
a, b = b, a
print(a, b)
```

Output:

```
2 1
```

Python first evaluates the right-hand side, packing the current values into the tuple `(2, 1)`. It then unpacks that tuple into `a` and `b`.

---

## 12. Combined Example: IPL Leaderboard

This example ranks batters by runs scored. It combines a list of tuples, sorting, `enumerate()`, unpacking and format specifiers.

```python
runs = [("Kohli", 741), ("Gill", 890), ("Rohit", 512), ("Pant", 620)]

# Sort by runs (element [1] of each tuple), highest first
leaderboard = sorted(runs, key=lambda player: player[1], reverse=True)

print("ORANGE CAP STANDINGS")
for rank, (name, score) in enumerate(leaderboard, start=1):
    marker = "*" if rank == 1 else " "
    print(f"{marker} {rank}. {name:<6} {score:>4} runs")
```

Output:

```
ORANGE CAP STANDINGS
* 1. Gill    890 runs
  2. Kohli   741 runs
  3. Pant    620 runs
  4. Rohit   512 runs
```

This example uses three ideas. The first two are new and are covered in full later; for now, understand what each one does here. The third you met on Day 3.

- **Key function.** By default, `sorted()` compares tuples by their first element, which here is the name. The `key` argument accepts a **key function**: a function that `sorted()` calls on each element to get the value to sort by. A simple case is `sorted(words, key=len)`, which sorts strings by length.
- **Lambda expression.** `lambda player: player[1]` is a **lambda expression**: a short, unnamed function written as a single expression. It takes one argument, `player`, and returns `player[1]`, the runs. You will study functions on Day 8 and lambda expressions on Day 9.
- **Conditional expression.** `"*" if rank == 1 else " "` is a conditional expression (Day 3): a one-line expression that evaluates to the first value if the condition is `True`, and to the second value otherwise. It is a compact form of an `if` / `else` statement, used when you only need to choose a value.

Also note `for rank, (name, score) in enumerate(...)`. Each item from `enumerate()` is a pair such as `(1, ("Gill", 890))`, and the parentheses unpack the inner tuple into `name` and `score`. In the f-string, `{name:<6}` left-aligns the name in a width of 6, and `{score:>4}` right-aligns the score in a width of 4.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `my_list[len(my_list)]` | `IndexError: list index out of range` | the last valid index is `len(my_list) - 1` | use `my_list[-1]` |
| `scores = scores.sort()` | no error, but `scores` becomes `None` | `sort()` changes the list in place and returns `None` | `scores.sort()` or `scores = sorted(scores)` |
| `b = a` to copy a list | no error, but changes to `b` also affect `a` | both names refer to the same list (aliasing) | `b = a.copy()` |
| `cart.remove("pizza")` when absent | `ValueError: list.remove(x): x not in list` | the value is not in the list | check with `if "pizza" in cart:` first |
| `cart.append("a", "b")` | `TypeError: list.append() takes exactly one argument (2 given)` | `append()` adds exactly one element | `cart.extend(["a", "b"])` |
| `", ".join([1, 2])` | `TypeError: sequence item 0: expected str instance, int found` | `join()` accepts only strings | convert the numbers to strings first |
| `point[0] = 5` where `point` is a tuple | `TypeError: 'tuple' object does not support item assignment` | tuples are immutable | use a list, or create a new tuple |
| `x, y = (1, 2, 3)` | `ValueError: too many values to unpack (expected 2)` | the number of names does not match the number of elements | use the same number of names as elements |
| removing elements from a list while iterating over it | no error, but some elements are skipped | the list shifts while the loop is still moving forward | iterate over a copy, or build a new list with the filter pattern |

---

## Summary

```python
items = ["a", "b", "c"]          # create a list
items[0]   items[-1]             # first element, last element
items[1:3]  items[:3]  items[::-1]   # slices (stop is exclusive)
len(items)  sum(nums)  max(nums)  min(nums)
"a" in items                     # membership test: True or False

items.append(x)                  # add to the end
items.insert(i, x)               # add at index i
items.extend(other_list)         # add every element of another list
items.remove(x)                  # remove by value
items.pop()   items.pop(i)       # remove by index and return the element
items.clear()                    # remove everything
items.count(x)   items.index(x)  # count occurrences, find position

items.sort()                     # sort in place, returns None
items.sort(reverse=True)         # sort in place, largest first
sorted(items)                    # return a new sorted list
sorted(items, key=len)           # sort by a key function

"a b c".split()                  # string to list
", ".join(items)                 # list of strings to string

for item in items:               # iterate over elements
for i, item in enumerate(items, start=1):   # elements with positions

copy_of_items = items.copy()     # independent copy (not b = a)
table[1][0]                      # nested list: row 1, column 0

point = (3, 4)                   # tuple (immutable)
x, y = point                     # unpacking
a, b = b, a                      # swap
value = "yes" if flag else "no"  # conditional expression
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Given `numbers = [5, 10, 15, 20, 25]`, what are `numbers[1:3]` and `numbers[-1]`?

**2.** What does this code print?

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

**3.** What is the difference between `my_list.sort()` and `sorted(my_list)`?

**4.** What does `"I love chai".split()` return?

**5.** Given `point = (3, 4)`, why does `point[0] = 5` fail?

<details>
<summary>Answers</summary>

1. `[10, 15]` and `25`. The slice includes index 1 and index 2, and stops before index 3. Index `-1` is the last element.
2. `[1, 2, 3]`. `b = a` does not copy the list; both names refer to the same list object, so appending through `b` is visible through `a`.
3. `sort()` is a method that sorts the original list in place and returns `None`. `sorted()` is a built-in function that returns a new sorted list and leaves the original unchanged.
4. `['I', 'love', 'chai']`. With no argument, `split()` splits on whitespace.
5. `point` is a tuple, and tuples are immutable. Python raises `TypeError: 'tuple' object does not support item assignment`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
