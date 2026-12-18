# Day 5: Lists and Tuples

This lesson covers Python's two basic sequence types. A **list** is an ordered collection that can be changed after it is created; a **tuple** is an ordered collection that cannot. Most real data arrives as a collection of values, such as the items in an order, a column of sensor readings or the rows of a CSV file, so these two types appear in almost every program you will write.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create lists and read elements with positive and negative indexes
- Extract part of a list or string with slicing
- Explain the difference between mutable and immutable objects
- Add, remove, count, find and sort elements
- Explain the difference between `sort()` and `sorted()`
- Convert between strings and lists with `split()` and `join()`
- Iterate over a list, with and without `enumerate()`, and build a filtered list
- Explain aliasing and make an independent copy of a list
- Use nested lists, tuples, and tuple packing and unpacking

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **List** | A mutable, ordered collection of elements, written in square brackets | `[87, 45, 92]` |
| **Element** (item) | One value stored in a collection | `45` in `[87, 45, 92]` |
| **Sequence** | An ordered collection whose elements are accessed by integer position | lists, tuples, strings, `range` |
| **Index** | The integer position of an element in a sequence | in `marks[2]`, the index is `2` |
| **Zero-based indexing** | Numbering positions from 0, so the first element has index 0 | `marks[0]` is the first element |
| **Negative index** | A position counted from the end; `-1` is the last element | `marks[-1]` |
| **IndexError** | The exception raised when an index is outside the valid range | `marks[10]` on a 4-element list |
| **Slicing** | Extracting a sub-sequence with `[start:stop:step]`; the result is a new object | `marks[1:3]` |
| **Palindrome** | A string that reads the same forwards and backwards | `"racecar"` |
| **Mutable** | Can be modified after creation without creating a new object | lists |
| **Immutable** | Cannot be modified after creation; any "change" produces a new object | strings, tuples, integers |
| **Method** | A function attached to an object, called with dot notation | `cart.append("milk")` |
| **In-place operation** | An operation that modifies the existing object instead of returning a new one | `marks.sort()` |
| **None** | Python's object for "no value"; functions that return nothing return `None` | the result of `marks.sort()` |
| **ValueError** | The exception raised when a value has the right type but an unacceptable content | `cart.remove("pizza")` when absent |
| **enumerate()** | A built-in that yields each element together with a counter | `enumerate(cities, start=1)` |
| **Filter pattern** | Building a new list that contains only the elements that pass a test | prices under Rs. 1000 |
| **Reference** | The link from a name to an object in memory; assignment copies the reference, not the object | `b = a` |
| **Aliasing** | Two or more names referring to the same mutable object | changing `b` also changes `a` |
| **Shallow copy** | A new outer object whose elements are the same objects as in the original | `a.copy()`, `a[:]` |
| **Nested list** | A list whose elements are themselves lists | `[["Riya", 91], ["Arjun", 78]]` |
| **Tuple** | An immutable, ordered collection, usually written in parentheses | `(18.520, 73.857)` |
| **Packing** | Collecting several values into one tuple | `point = 3, 4` |
| **Unpacking** | Assigning the elements of a sequence to several names in one statement | `x, y = point` |
| **Key function** | A function whose result `sorted()` uses as the sort value for each element | `key=len` |
| **Lambda expression** | An anonymous function written as a single expression | `lambda player: player[1]` |
| **Conditional expression** | An expression that evaluates to one of two values depending on a condition | `"Pass" if marks >= 40 else "Fail"` |

## Recall

Answer these questions from Day 4 before you continue.

1. What values does `range(1, 4)` produce?
2. In the accumulator pattern, does `total = 0` go inside the loop or before it?
3. What does `break` do?

<details>
<summary>Answers</summary>

1. `1, 2, 3`. The stop value 4 is not included.
2. Before the loop. Inside the loop it would be reset to 0 on every iteration.
3. It exits the loop immediately. No further iterations run.

</details>

---

## 1. What a List Is

A **list** is a mutable, ordered collection of values stored under one name. Until now each variable has referred to a single value; a list lets one variable hold any number of related values, such as all the cities a company delivers to or all the marks in a class. Programs then process the collection as a whole with loops and built-in functions instead of handling separate variables.

```python
cities = ["Pune", "Mumbai", "Delhi", "Chennai"]
```

A list is written in square brackets `[ ]` with commas between the values. Each value is an **element**. A list is a **sequence**: its elements keep the order in which they were added, and each one is identified by its position, called its **index**. Indexes start at `0`, so the first element has index `0` and the last has index `len(cities) - 1`. A **negative index** counts from the end, with `-1` as the last element.

A list can hold values of any type, including a mix of types:

```python
marks = [87, 45, 92, 60]
profile = ["Riya", 24, "Pune", True]   # mixed types are allowed, but uncommon
pending_orders = []                    # an empty list, to be filled later
```

In practice a list usually holds values of one type that mean the same thing, such as a list of prices or a list of email addresses. A record made of different fields is better stored as a tuple (Section 11) or a dictionary (Day 6).

---

## 2. Indexing

Indexing reads one element from a sequence: write the sequence, then the index in square brackets.

![The list cities holds Pune, Mumbai, Delhi and Chennai. Positive indexes 0 to 3 count from the left, so the last index is 3. Negative indexes -4 to -1 count from the right. cities[2] and cities[-2] refer to the same element, Delhi.](images/list-index.svg)

```python
cities = ["Pune", "Mumbai", "Delhi", "Chennai"]

print(cities[0])
print(cities[2])
print(cities[-1])
print(cities[-2])
print(len(cities))
```

Output:

```
Pune
Delhi
Chennai
Delhi
4
```

`len()` returns the number of elements. Because indexing starts at 0, the last valid index is always `len(cities) - 1`; `cities[-1]` is the shorter way to read the last element.

An index outside that range raises an **IndexError**:

```python
print(cities[10])
```

```
IndexError: list index out of range
```

### Changing an element

Assigning to an index replaces the element at that position. The list object stays the same; only the reference stored at that position changes.

![Before: cities holds Pune, Mumbai, Delhi and Chennai. cities[1] = "Nagpur" replaces the element at index 1. After: Pune, Nagpur, Delhi, Chennai. It is the same list object with one element replaced.](images/list-change.svg)

```python
cities[1] = "Nagpur"
print(cities)
```

Output:

```
['Pune', 'Nagpur', 'Delhi', 'Chennai']
```

### Strings are sequences too

A string is a sequence of characters, so indexing works the same way:

```python
code = "PYTHON"
print(code[0])
print(code[-1])
```

Output:

```
P
N
```

A string, however, cannot be modified:

```python
code[0] = "J"
```

```
TypeError: 'str' object does not support item assignment
```

This is the difference between **mutable** and **immutable** objects. Lists are mutable: their contents can change after creation. Strings, numbers and tuples are immutable: once created they never change, and any operation that seems to change them creates a new object. That is why string methods such as `upper()` return a new string instead of modifying the original.

---

## 3. Slicing

![The list numbers holds 10, 20, 30, 40, 50 and 60 at indexes 0 to 5. numbers[1:4] takes indexes 1, 2 and 3: [20, 30, 40]. numbers[:3] gives [10, 20, 30]. numbers[3:] gives [40, 50, 60]. numbers[-2:] gives [50, 60]. numbers[::2] takes every second element: [10, 30, 50].](images/slicing.svg)

**Slicing** extracts part of a sequence and returns it as a new object of the same type. The syntax is `sequence[start:stop:step]`. As with `range()`, the element at `stop` is not included.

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

| Part | Default when omitted |
|---|---|
| `start` | the beginning of the sequence |
| `stop` | the end of the sequence |
| `step` | `1` |

A slice never raises an `IndexError`; it stops at the end of the sequence, so `numbers[2:100]` gives `[30, 40, 50, 60]`. Slices are common in real code: `results[:10]` takes the first page of search results, and `readings[-24:]` takes the last 24 hourly sensor readings.

Slicing also works on strings:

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

A string that is equal to its own reverse is a **palindrome**, so comparing a string with `word[::-1]` is a one-line palindrome test.

---

## 4. Adding and Removing Elements

A **method** is a function attached to an object and called with dot notation, as in `cart.append("eggs")`. The methods below modify the list **in place**: they change the existing list object rather than returning a new one.

![The cart list step by step: append adds eggs at the end, insert(0, "coffee") adds coffee at the front, extend adds jam and rice, remove("bread") removes bread and pop() removes and returns the last element, rice.](images/list-methods.svg)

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

| Method | Effect | Typical use |
|---|---|---|
| `append(x)` | adds `x` to the end | record a new reading or log line |
| `insert(i, x)` | adds `x` at index `i`, shifting later elements right | put a priority item first |
| `extend(other)` | adds every element of `other` to the end | merge results from two sources |
| `remove(x)` | removes the first element equal to `x` | delete a product from a cart |
| `pop()` | removes the last element and returns it | take the most recent item from a stack |
| `pop(i)` | removes the element at index `i` and returns it | take the next job from the front of a queue |
| `clear()` | removes every element | reset a cart after checkout |

`remove()` locates an element by its **value**; `pop()` locates it by its **index** and returns the removed element so you can use it.

Removing a value that is not in the list raises a **ValueError**:

```python
cart.remove("pizza")
```

```
ValueError: list.remove(x): x not in list
```

When the value may be missing, test for it first with `if "pizza" in cart:`.

---

## 5. Inspecting a List

Several built-in functions summarise a list of numbers. They are the first step of most data analysis: count the values, then look at the total, the extremes and the average.

```python
marks = [72, 95, 58, 88, 95]

print(len(marks))                 # number of elements
print(sum(marks))                 # total
print(max(marks))                 # largest
print(min(marks))                 # smallest
print(sum(marks) / len(marks))    # average
```

Output:

```
5
408
95
58
81.6
```

The `in` operator and two list methods answer questions about the contents:

```python
print(95 in marks)          # is 95 in the list?
print(marks.count(95))      # how many times does 95 appear?
print(marks.index(88))      # index of the first 88
```

Output:

```
True
2
3
```

Like `remove()`, `index()` raises a `ValueError` when the value is not present.

---

## 6. Sorting: In-Place versus a New List

Python provides two ways to sort, and the difference between them is a frequent source of bugs.

![Left: marks.sort() reorders the marks list itself, from [72, 95, 58, 88, 95] to [58, 72, 88, 95, 95], and returns None. Right: sorted(names) builds a new list, sorted_names, holding arjun, meera and zara, while names stays zara, arjun, meera.](images/sort-vs-sorted.svg)

The list method `sort()` sorts the list **in place**: it reorders the existing list object.

```python
marks = [72, 95, 58, 88, 95]

marks.sort()
print(marks)

marks.sort(reverse=True)    # largest first
print(marks)
```

Output:

```
[58, 72, 88, 95, 95]
[95, 95, 88, 72, 58]
```

The built-in function `sorted()` returns a new sorted list and leaves the original unchanged:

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
| Modifies the original? | yes | no |
| Returns | `None` | a new list |
| Works on | lists only | any iterable, including strings and tuples |

**None** is Python's object for "no value". A method that modifies an object in place, such as `sort()`, returns `None` to make clear that it did not create a new object. Assigning its result is therefore a mistake:

```python
names = ["zara", "arjun", "meera"]
result = names.sort()
print(result)
```

Output:

```
None
```

Wrong: `marks = marks.sort()`. This sorts the list and then rebinds `marks` to `None`, so the data is lost. Right: `marks.sort()` on its own, or `marks = sorted(marks)`. Use `sorted()` when the original order must be kept, for example when the list is also used elsewhere in the program.

---

## 7. Strings and Lists: `split()` and `join()`

`split()` converts a string into a list of strings. Without an argument it splits on whitespace; with an argument it splits on that separator. This is how a line of text, such as a row from a CSV file, is broken into fields.

![Top: "milk,eggs,bread".split(",") splits the string at each comma into a list of three strings: milk, eggs and bread. Bottom: ", ".join(tags) combines the list python, ai, coding into one string, "python, ai, coding". join() is called on the separator string.](images/split-join.svg)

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

`join()` performs the reverse operation. It is a method of the separator string and takes the list of strings to combine:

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

`join()` accepts only strings. A list that contains numbers raises a `TypeError`; convert each number with `str()` first.

---

## 8. Iterating Over a List

A `for` loop visits each element of a list in order. This is the standard way to process every record in a collection.

```python
cities = ["Pune", "Mumbai", "Delhi"]

for city in cities:
    print(f"Shipping to {city}")
```

Output:

```
Shipping to Pune
Shipping to Mumbai
Shipping to Delhi
```

### Getting the position with `enumerate()`

When the loop needs both the element and its position, use **`enumerate()`**. On each iteration it produces a pair: a counter and the element. The `start` argument sets the first counter value; the default is `0`.

![enumerate(cities, start=1) pairs each city with a counter that starts at 1: 1 with Pune, 2 with Mumbai, 3 with Delhi. The loop unpacks each pair into position and city and prints 1. Pune, 2. Mumbai and 3. Delhi.](images/enumerate-pairs.svg)

```python
for position, city in enumerate(cities, start=1):
    print(f"{position}. {city}")
```

Output:

```
1. Pune
2. Mumbai
3. Delhi
```

The loop header has two names, `position` and `city`, because each pair is unpacked into them. Unpacking is covered in Section 11. Prefer `enumerate()` to writing `range(len(cities))` and indexing: it is shorter and avoids off-by-one errors.

### The filter pattern

The **filter pattern** builds a new list containing only the elements that pass a test. Create an empty list before the loop, then `append()` each element that passes.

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

The original list is not modified. The same pattern implements a price filter on a shopping site, selects failed transactions from a log, or removes invalid sensor readings before analysis. On Day 9 you will write it in one line with a list comprehension.

---

## 9. Aliasing and Copying

In Python a variable does not contain an object; it holds a **reference** to an object stored in memory. Assignment copies the reference, not the object. With mutable objects such as lists, this has consequences that cause many real bugs.

![Names refer to objects. Left: after b = a, the names a and b refer to the same list object, so b.append(4) modifies that one object, a also shows [1, 2, 3, 4], and a is b is True. Right: c = a.copy() creates a second list object, so c.append(5) modifies only that object: a stays [1, 2, 3], c is [1, 2, 3, 5], and a is c is False.](images/aliasing.svg)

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

The code appended to `b`, yet `a` changed. The statement `b = a` did not create a new list; it made `b` refer to the same list object as `a`. Two names that refer to one mutable object are **aliases**, and this situation is called **aliasing**. A modification made through either name is visible through both, because there is only one object.

The `is` operator tests whether two names refer to the same object:

```python
print(a is b)
```

Output:

```
True
```

To get an independent list, make a **copy**:

```python
a = [1, 2, 3]
c = a.copy()        # a[:] and list(a) also make a copy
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

`copy()` makes a **shallow copy**: a new list object whose elements are the same objects as in the original. For a list of numbers or strings this is all you need, because those elements are immutable. For a list of lists, see the note at the end of Section 10.

Compare this with Day 1, where `b = a` followed by `a = 99` left `b` unchanged. That was reassignment: `a` was rebound to a new object, and `b` still referred to the old one. Here nothing is reassigned; the single shared list is modified in place, which is only possible because lists are mutable.

---

## 10. Nested Lists

A **nested list** is a list whose elements are lists. It is the simplest way to represent a table: the outer list holds the rows, and each inner list holds the values of one row.

![students is a list of three rows: Riya 91, Arjun 78 and Sana 85. students[1] selects the row at index 1, the list ['Arjun', 78]. students[1][0] then selects index 0 of that row, 'Arjun'.](images/nested-list.svg)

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

`students[1][0]` is evaluated from left to right: `students[1]` returns the row `['Arjun', 78]`, and `[0]` then selects `'Arjun'` from that row.

Spreadsheets, CSV files and most machine learning datasets have this row-and-column shape. From Day 20 you will work with such tables through the pandas library, which stores them far more efficiently.

Because `copy()` is shallow, copying a nested list copies only the outer list. The inner lists are still shared:

```python
backup = students.copy()
backup[0][1] = 0
print(students[0])
```

Output:

```
['Riya', 0]
```

Modifying a row through `backup` also modified `students`, because both outer lists refer to the same row objects. When the inner lists must be independent too, use `copy.deepcopy()` from the standard library `copy` module.

---

## 11. Tuples

A **tuple** is an immutable, ordered collection, usually written in parentheses `( )`. Indexing, slicing, `len()`, `in` and `for` loops work exactly as with lists, but elements cannot be replaced, added or removed after the tuple is created.

![The name location refers to one immutable tuple object holding 18.52 at index 0 and 73.857 at index 1. Reading location[0] returns 18.52. The assignment location[0] = 20 raises TypeError: 'tuple' object does not support item assignment, and the tuple is unchanged.](images/tuple-locked.svg)

```python
location = (18.520, 73.857)      # latitude and longitude of Pune
rgb = (255, 87, 51)              # a colour as red, green and blue values

print(location[0])
location[0] = 20
```

Output:

```
18.52
TypeError: 'tuple' object does not support item assignment
```

Python prints `18.52` because a float is displayed without trailing zeros.

### When to use a tuple

| Use a list `[ ]` when | Use a tuple `( )` when |
|---|---|
| the collection grows or shrinks (a cart, a queue of jobs) | the values form one fixed record (coordinates, a date, an RGB colour) |
| you need to add, remove or sort elements | the data must not be changed by other parts of the program |

Tuples are also what functions use to return several values at once (Day 8). A tuple with one element needs a trailing comma: `(5,)` is a tuple, but `(5)` is the integer `5` in parentheses.

### Packing and unpacking

**Packing** collects several values into one tuple. The parentheses are optional:

```python
point = 3, 4          # packing: point is the tuple (3, 4)
```

**Unpacking** is the reverse: it assigns each element of a sequence to its own name in a single statement.

```python
lat, lon = (18.520, 73.857)
print(lat)
print(lon)

name, age, city = ["Riya", 24, "Pune"]     # unpacking also works with lists
print(name, age, city)
```

Output:

```
18.52
73.857
Riya 24 Pune
```

The number of names must equal the number of elements. Otherwise Python raises a `ValueError`, such as `too many values to unpack (expected 2)`.

### Swapping two variables

Swapping two values usually needs a temporary third variable (Day 1, Exercise 7). Packing and unpacking do it in one statement:

![Swapping with a, b = b, a. Before: a is 1 and b is 2. Step 1: Python evaluates the right side b, a and packs the values into the tuple (2, 1). Step 2: it unpacks that tuple, so a gets 2 and b gets 1. print(a, b) shows 2 1.](images/swap-unpack.svg)

```python
a, b = 1, 2
a, b = b, a
print(a, b)
```

Output:

```
2 1
```

Python evaluates the whole right side first and packs it into the tuple `(2, 1)`. Only then does it unpack that tuple into `a` and `b`, so neither value is overwritten before it is read.

---

## 12. Combined Example: IPL Leaderboard

This example ranks batters by runs scored. It combines a list of tuples, sorting with a key, `enumerate()` and unpacking.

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

Three constructs here are previews of later lessons. For now it is enough to know what each one does.

- **Key function.** By default, `sorted()` compares tuples by their first element, here the name. The `key` argument supplies a function whose result is used as the sort value instead. For example, `sorted(words, key=len)` sorts strings by length.
- **Lambda expression.** `lambda player: player[1]` is an anonymous function that takes one tuple and returns its second element, the runs. Functions are covered on Day 8 and lambdas on Day 9.
- **Conditional expression.** `"*" if rank == 1 else " "` (Day 3) evaluates to `"*"` when the condition is true and to `" "` otherwise.

Each item produced by `enumerate()` has the form `(1, ("Gill", 890))`. The parentheses in `(name, score)` unpack the inner tuple in the loop header. In the f-string, `{name:<6}` left-aligns the name in a field 6 characters wide, and `{score:>4}` right-aligns the score in 4 characters, so the columns line up.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `my_list[len(my_list)]` | `IndexError: list index out of range` | the last valid index is `len(my_list) - 1` | use `my_list[-1]` |
| `marks = marks.sort()` | no error, but `marks` becomes `None` | `sort()` modifies the list in place and returns `None` | `marks.sort()` or `marks = sorted(marks)` |
| `b = a` to copy a list | no error, but changes made through `b` also appear in `a` | both names refer to the same list object | `b = a.copy()` |
| `cart.remove("pizza")` when absent | `ValueError: list.remove(x): x not in list` | the value is not in the list | test with `if "pizza" in cart:` first |
| `cart.append("a", "b")` | `TypeError: list.append() takes exactly one argument (2 given)` | `append()` adds exactly one element | `cart.extend(["a", "b"])` |
| `", ".join([1, 2])` | `TypeError: sequence item 0: expected str instance, int found` | `join()` accepts only strings | convert the numbers with `str()` first |
| `point[0] = 5` where `point` is a tuple | `TypeError: 'tuple' object does not support item assignment` | tuples are immutable | use a list, or create a new tuple |
| `x, y = (1, 2, 3)` | `ValueError: too many values to unpack (expected 2)` | the number of names does not match the number of elements | use one name per element |
| removing elements from a list while looping over it | no error, but some elements are skipped | the remaining elements shift left while the loop's position moves on | build a new list with the filter pattern, or loop over a copy |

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
items.count(x)   items.index(x)  # count occurrences, find position

items.sort()                     # sort in place, returns None
items.sort(reverse=True)         # sort in place, largest first
sorted(items)                    # return a new sorted list
sorted(items, key=len)           # sort by a key function

"a b c".split()                  # string to list
", ".join(items)                 # list of strings to string

for item in items:               # loop over elements
for i, item in enumerate(items, start=1):   # elements with positions

copy_of_items = items.copy()     # shallow copy (not b = a)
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

1. `[10, 15]` and `25`. The slice takes indexes 1 and 2 and stops before 3. Index `-1` is the last element.
2. `[1, 2, 3]`. `b = a` does not copy the list; both names refer to the same list object, so the change is visible through `a`.
3. `sort()` modifies the original list in place and returns `None`. `sorted()` returns a new sorted list and leaves the original unchanged.
4. `['I', 'love', 'chai']`. Without an argument, `split()` splits on whitespace.
5. `point` is a tuple, and tuples are immutable. Python raises `TypeError: 'tuple' object does not support item assignment`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
