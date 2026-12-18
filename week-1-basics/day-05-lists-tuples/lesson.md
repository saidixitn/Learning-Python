# Day 5: Lists and Tuples

Today you learn to store many values in one variable. A **list** holds values in order and can change. A **tuple** holds values in order and cannot change. Most real data, from a shopping cart to a dataset for an AI model, is a collection like this.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create lists and read elements with positive and negative indexes
- Take parts of a list or string with slicing
- Explain mutable and immutable
- Add, remove, count, find and sort elements
- Explain the difference between `sort()` and `sorted()`
- Convert between strings and lists with `split()` and `join()`
- Loop over a list, with and without `enumerate()`, and build a filtered list
- Explain aliasing and make a real copy of a list
- Use nested lists, tuples, and tuple packing and unpacking

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **List** | An ordered collection that can change, written in square brackets | `[87, 45, 92]` |
| **Element** (item) | One value in a list | `45` in `[87, 45, 92]` |
| **Sequence** | An ordered collection where each element has a position | lists, tuples, strings, `range` |
| **Index** | The position number of an element | in `scores[2]`, the index is `2` |
| **Zero-based indexing** | Counting positions from 0, so the first element has index 0 | `scores[0]` is the first element |
| **Negative index** | A position counted from the end; `-1` is the last element | `scores[-1]` |
| **IndexError** | The error when an index does not exist | `scores[10]` on a 4-element list |
| **Slicing** | Taking a part of a sequence with `[start:stop:step]` | `scores[1:3]` |
| **Palindrome** | A word that reads the same forwards and backwards | `"racecar"` |
| **Mutable** | Can be changed after it is created | lists |
| **Immutable** | Cannot be changed after it is created | strings, tuples, integers |
| **Method** | A function that belongs to an object, called with a dot | `cart.append("milk")` |
| **In-place operation** | Changes the original object instead of making a new one | `scores.sort()` |
| **None** | A special value meaning "no value" | the result of `scores.sort()` |
| **ValueError** | The error when a value has the right type but is not acceptable | `cart.remove("pizza")` when absent |
| **enumerate()** | A built-in function that gives each element with its position | `enumerate(playlist, start=1)` |
| **Filter pattern** | Building a new list with only the elements that pass a test | prices under Rs. 1000 |
| **Reference** | A name's link to an object in memory | `b = a` |
| **Aliasing** | Two names linked to the same list | changing `b` also changes `a` |
| **Copy** | A new, separate object with the same contents | `a.copy()` |
| **Nested list** | A list whose elements are lists | `[["Riya", 91], ["Arjun", 78]]` |
| **Tuple** | An ordered collection that cannot change, written in parentheses | `(17.385, 78.486)` |
| **Packing** | Grouping several values into one tuple | `point = 3, 4` |
| **Unpacking** | Giving the elements of a sequence to several names at once | `x, y = point` |
| **Key function** | A function that tells `sorted()` what to sort by | `key=len` |
| **Lambda expression** | A short, unnamed one-line function | `lambda player: player[1]` |
| **Conditional expression** | A one-line choice between two values | `"Pass" if marks >= 40 else "Fail"` |

## Recall

Answer these questions from Day 4 before you continue.

1. What values does `range(1, 4)` produce?
2. In the accumulator pattern, does `total = 0` go inside the loop or before it?
3. What does `break` do?

<details>
<summary>Answers</summary>

1. `1, 2, 3`. The stop value 4 is not included.
2. Before the loop. Inside the loop, it would reset to 0 every time.
3. It leaves the loop at once. No more repeats run.

</details>

---

## 1. What a List Is

So far, each variable has held one value. A playlist may have 200 songs, and 200 variables would be impractical. A **list** stores many values, in order, under one name.

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu", "Blinding Lights"]
```

Write a list in square brackets `[ ]`, with commas between the values. Each value is an **element**. A list is a **sequence**: every element has a fixed position.

Each position has a number called an **index**. Counting starts at `0`, so the first element has index `0`. A **negative index** counts from the end.

```
 index:       0            1              2                3
        +----------+------------+-------------+-----------------+
        | Kesariya |  Believer  | Naatu Naatu | Blinding Lights |
        +----------+------------+-------------+-----------------+
 negative:   -4           -3             -2               -1
```

A list can hold any type of value:

```python
scores = [87, 45, 92, 60]
profile = ["Riya", 24, True, 5.9]   # mixed types work, but are uncommon
empty = []                          # an empty list, ready to fill
```

---

## 2. Indexing

To read one element, write the list name and the index in square brackets.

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

`len()` gives the number of elements. The last valid index is always `len(playlist) - 1`.

An index that does not exist causes an **IndexError**:

```python
print(playlist[10])
```

```
IndexError: list index out of range
```

### Changing an element

Assign to an index to replace the element there:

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

Indexing works the same way on a string:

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

But you cannot change a character inside a string:

```python
name[0] = "J"
```

```
TypeError: 'str' object does not support item assignment
```

Lists are **mutable**: they can change. Strings, numbers and tuples are **immutable**: they cannot. This is why string methods like `upper()` return a new string instead of changing the old one.

---

## 3. Slicing

![The list numbers holds 10, 20, 30, 40, 50 and 60 at indexes 0 to 5. numbers[1:4] takes indexes 1, 2 and 3: [20, 30, 40]. numbers[:3] gives [10, 20, 30]. numbers[3:] gives [40, 50, 60]. numbers[-2:] gives [50, 60]. numbers[::2] takes every second element: [10, 30, 50].](images/slicing.svg)

**Slicing** takes a part of a sequence and returns it as a new list (or string). The form is `sequence[start:stop:step]`. As with `range()`, the stop position is not included.

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])     # index 1 up to, but not including, index 4
print(numbers[:3])      # from the start
print(numbers[3:])      # to the end
print(numbers[-2:])     # the last two elements
print(numbers[::2])     # every second element
print(numbers[::-1])    # the whole list reversed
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

| Part | Default when left out |
|---|---|
| `start` | the beginning |
| `stop` | the end |
| `step` | `1` |

A slice never causes an `IndexError`. It just stops at the end: `numbers[2:100]` gives `[30, 40, 50, 60]`.

For example, a search page shows the top three results with `results[:3]`.

Slicing works on strings too:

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

A word that reads the same both ways is a **palindrome**. Comparing a string with its reverse tests for one.

---

## 4. Adding and Removing Elements

A **method** is a function that belongs to an object. You call it with a dot: `cart.append("eggs")`. List methods change the list itself.

![The cart list step by step: append adds eggs at the end, insert(0, "coffee") adds coffee at the front, extend adds jam and rice, remove("bread") takes out bread and pop() takes out the last item, rice.](images/list-methods.svg)

```python
cart = ["milk", "bread"]

cart.append("eggs")             # add one element to the end
print(cart)
cart.insert(0, "coffee")        # add an element at index 0
print(cart)
cart.extend(["jam", "rice"])    # add every element of another list
print(cart)

cart.remove("bread")            # remove the first "bread"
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

| Method | Effect | Everyday example |
|---|---|---|
| `append(x)` | adds `x` to the end | add a product to a cart |
| `insert(i, x)` | adds `x` at index `i` | pin a chat to the top |
| `extend(other)` | adds every element of `other` to the end | merge two shopping lists |
| `remove(x)` | removes the first element equal to `x` | remove "bread" from a cart |
| `pop()` | removes the last element and returns it | undo the last action |
| `pop(i)` | removes the element at index `i` and returns it | serve the first customer in a queue |
| `clear()` | removes every element | empty a cart after checkout |

`remove()` finds an element by its **value**. `pop()` uses an **index** and gives the removed element back.

Removing a value that is not in the list causes a **ValueError**:

```python
cart.remove("pizza")
```

```
ValueError: list.remove(x): x not in list
```

Check first with `if "pizza" in cart:`.

---

## 5. Inspecting a List

These built-in functions work on a list of numbers:

```python
scores = [72, 95, 58, 88, 95]

print(len(scores))                  # number of elements
print(sum(scores))                  # total
print(max(scores))                  # largest
print(min(scores))                  # smallest
print(sum(scores) / len(scores))    # average
```

Output:

```
5
408
95
58
81.6
```

These answer questions about what is inside:

```python
print(95 in scores)          # is 95 in the list?
print(scores.count(95))      # how many times does 95 appear?
print(scores.index(88))      # at which index is the first 88?
```

Output:

```
True
2
3
```

`index()` causes a `ValueError` if the value is missing, just like `remove()`.

---

## 6. Sorting: In-Place versus a New List

Python has two ways to sort.

![Left: scores.sort() reorders the scores list itself, from [72, 95, 58, 88, 95] to [58, 72, 88, 95, 95], and returns None. Right: sorted(names) builds a new list, sorted_names, holding arjun, meera and zara, while names stays zara, arjun, meera.](images/sort-vs-sorted.svg)

The method `sort()` sorts the list **in place**: it changes the original list.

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

The function `sorted()` returns a new sorted list and leaves the original alone:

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
| Gives back | `None` | a new list |
| Works on | lists only | any sequence, including strings and tuples |

**None** means "no value". `sort()` changes the list and gives back `None`. This causes a common mistake:

```python
names = ["zara", "arjun", "meera"]
result = names.sort()
print(result)
```

Output:

```
None
```

Wrong: `scores = scores.sort()`. This sorts the list, then replaces it with `None`. Right: `scores.sort()` or `scores = sorted(scores)`.

---

## 7. Strings and Lists: `split()` and `join()`

`split()` breaks a string into a list of strings. With no argument, it splits at spaces. With an argument, it splits at that text.

![Top: "milk,eggs,bread".split(",") breaks the text at each comma into a list of three strings: milk, eggs and bread. Bottom: ", ".join(tags) glues the list python, ai, coding into one string, "python, ai, coding". join() is called on the separator.](images/split-join.svg)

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

`join()` does the reverse. Call it on the separator, and pass the list:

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

`join()` accepts only strings. Convert numbers with `str()` first, or you get a `TypeError`.

---

## 8. Iterating Over a List

A `for` loop goes through each element in turn:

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

When you need each element **and** its position, use **`enumerate()`**. Each time round, it gives a counter and the element. `start` sets the first counter value (default `0`).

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

The loop has two names, `position` and `song`. This is unpacking, explained in Section 11.

### The filter pattern

The **filter pattern** builds a new list with only the elements that pass a test. Start with an empty list, then `append()` inside the loop.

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

A "Price: under Rs. 1000" filter on a shopping website does the same thing.

---

## 9. Aliasing and Copying

This behaviour causes many bugs, so read it slowly.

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

`a` changed, even though the code only appended to `b`. A variable holds a **reference**: a link to an object in memory. `b = a` does not make a new list. It links `b` to the **same** list as `a`. This is called **aliasing**. A change through either name shows in both.

Think of a shared online document: two people with the same link edit one document, not two.

The `is` operator checks whether two names point to the same object:

```python
print(a is b)
```

Output:

```
True
```

To get a separate list, make a **copy**:

```python
a = [1, 2, 3]
c = a.copy()        # a[:] also makes a copy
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

On Day 1, after `b = a` and `a = 99`, `b` kept its old value. That was reassignment: `a` got a new value. Here nothing is reassigned. The one shared list is changed, which is possible because lists are mutable.

---

## 10. Nested Lists

A **nested list** is a list of lists. It is a natural way to store a table: the outer list holds the rows, and each inner list holds one row.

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

Read `students[1][0]` left to right: `students[1]` gives `['Arjun', 78]`, then `[0]` picks `'Arjun'`.

Spreadsheets, CSV files and most AI datasets have this shape. On Day 20 you will load such tables with the pandas library.

---

## 11. Tuples

A **tuple** is an ordered collection that cannot change. Write it with parentheses `( )`. Indexing, slicing, `len()` and loops work on tuples. But you cannot change, add or remove elements.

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
| the collection will change (cart, playlist) | the values form one fixed record (coordinates, a date, a colour) |
| you need to add, remove or sort elements | you want to protect the data from changes |

A tuple with one element needs a comma: `(5,)` is a tuple, but `(5)` is just the number `5`.

### Packing and unpacking

**Packing** groups several values into one tuple. The parentheses are optional:

```python
point = 3, 4          # packing: point is the tuple (3, 4)
```

**Unpacking** is the reverse: it gives each element to its own name.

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

The number of names must match the number of elements. If not, you get a `ValueError`, such as `too many values to unpack (expected 2)`.

### Swapping two variables

On Day 1 (Exercise 7), swapping two values needed a third variable. Unpacking does it in one line:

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

Python first packs the right side into the tuple `(2, 1)`. Then it unpacks that tuple into `a` and `b`.

---

## 12. Combined Example: IPL Leaderboard

This example ranks batters by runs. It uses a list of tuples, sorting, `enumerate()` and unpacking.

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

Three ideas here are short previews. You only need to know what each does for now.

- **Key function.** By default, `sorted()` sorts tuples by their first element, the name. `key` tells it what to sort by instead. For example, `sorted(words, key=len)` sorts words by length.
- **Lambda expression.** `lambda player: player[1]` is a short, unnamed function. It takes `player` and returns `player[1]`, the runs. Functions come on Day 8 and lambdas on Day 9.
- **Conditional expression.** `"*" if rank == 1 else " "` (Day 3) gives `"*"` when the condition is `True`, and `" "` otherwise.

Each item from `enumerate()` looks like `(1, ("Gill", 890))`. The parentheses in `(name, score)` unpack the inner tuple. In the f-string, `{name:<6}` left-aligns the name in 6 spaces, and `{score:>4}` right-aligns the score in 4 spaces.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `my_list[len(my_list)]` | `IndexError: list index out of range` | the last valid index is `len(my_list) - 1` | use `my_list[-1]` |
| `scores = scores.sort()` | no error, but `scores` becomes `None` | `sort()` changes the list and returns `None` | `scores.sort()` or `scores = sorted(scores)` |
| `b = a` to copy a list | no error, but changes to `b` also change `a` | both names point to the same list | `b = a.copy()` |
| `cart.remove("pizza")` when absent | `ValueError: list.remove(x): x not in list` | the value is not in the list | check with `if "pizza" in cart:` first |
| `cart.append("a", "b")` | `TypeError: list.append() takes exactly one argument (2 given)` | `append()` adds one element | `cart.extend(["a", "b"])` |
| `", ".join([1, 2])` | `TypeError: sequence item 0: expected str instance, int found` | `join()` accepts only strings | convert the numbers to strings first |
| `point[0] = 5` where `point` is a tuple | `TypeError: 'tuple' object does not support item assignment` | tuples cannot change | use a list, or make a new tuple |
| `x, y = (1, 2, 3)` | `ValueError: too many values to unpack (expected 2)` | the number of names does not match | use one name per element |
| removing elements from a list while looping over it | no error, but some elements are skipped | the list shifts while the loop moves on | loop over a copy, or build a new list with the filter pattern |

---

## Summary

```python
items = ["a", "b", "c"]          # create a list
items[0]   items[-1]             # first element, last element
items[1:3]  items[:3]  items[::-1]   # slices (stop is not included)
len(items)  sum(nums)  max(nums)  min(nums)
"a" in items                     # membership test: True or False

items.append(x)                  # add to the end
items.insert(i, x)               # add at index i
items.extend(other_list)         # add every element of another list
items.remove(x)                  # remove by value
items.pop()   items.pop(i)       # remove by index and return the element
items.clear()                    # remove everything
items.count(x)   items.index(x)  # count, find position

items.sort()                     # sort in place, returns None
items.sort(reverse=True)         # sort in place, largest first
sorted(items)                    # return a new sorted list
sorted(items, key=len)           # sort by a key function

"a b c".split()                  # string to list
", ".join(items)                 # list of strings to string

for item in items:               # loop over elements
for i, item in enumerate(items, start=1):   # elements with positions

copy_of_items = items.copy()     # separate copy (not b = a)
table[1][0]                      # nested list: row 1, column 0

point = (3, 4)                   # tuple (cannot change)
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

1. `[10, 15]` and `25`. The slice takes index 1 and 2 and stops before 3. Index `-1` is the last element.
2. `[1, 2, 3]`. `b = a` does not copy the list. Both names point to the same list.
3. `sort()` changes the original list and returns `None`. `sorted()` returns a new sorted list and leaves the original alone.
4. `['I', 'love', 'chai']`. With no argument, `split()` splits at spaces.
5. `point` is a tuple, and tuples cannot change. Python raises `TypeError: 'tuple' object does not support item assignment`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
