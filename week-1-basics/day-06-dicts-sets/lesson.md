# Day 6: Dictionaries and Sets

A list retrieves items by position. Most real data is retrieved by an identifier instead: a customer by email address, a product by SKU, a setting by its name. This lesson covers the two built-in types designed for that kind of access. A **dictionary** maps keys to values, and a **set** stores unique items and answers "is this item present?" quickly.

Dictionaries are central to data and AI work. JSON responses from web APIs, including the APIs of AI models, are parsed into dictionaries; configuration files are read into dictionaries; and counting and grouping are usually done with them. Sets are the standard tool for removing duplicates and comparing groups of items.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create a dictionary and look up values by key, with `[ ]` and with `get()`
- Add, update and delete key-value pairs
- Explain why keys must be unique and hashable
- Loop over keys, values and key-value pairs
- Count items with the counting pattern and find the largest count
- Read nested data, such as a list of dictionaries or an API response
- Use sets to remove duplicates and to compare groups
- Choose between a list, tuple, dictionary and set

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Dictionary** (`dict`) | A mutable mapping from unique, hashable keys to values | `{"name": "Riya", "age": 24}` |
| **Mapping** | A type that associates each key with a value and retrieves values by key | `dict` |
| **Key-value pair** | One entry in a dictionary: a key and the value associated with it | `"age": 24` |
| **Key** | The identifier used to retrieve a value; unique within the dictionary and hashable | `"age"` |
| **Value** | The object stored under a key; any type is allowed | `24` |
| **Lookup** | Retrieving a value by its key with square brackets | `contact["name"]` |
| **`KeyError`** | The exception raised when a key is not in the dictionary | `contact["email"]` |
| **Default value** | The value `get()` returns when the key is missing | `contact.get("email", "none")` |
| **Hash** | An integer computed from an object, used to locate keys and set items quickly | `hash("pune")` |
| **Hashable** | Having a hash that cannot change during the object's lifetime; immutable built-in types are hashable | `"pune"`, `42`, `(1, 2)` |
| **Insertion order** | The order in which pairs were added; dictionaries preserve it | `"name"` stays first |
| **View object** | A live, read-only object that reflects a dictionary's keys, values or pairs | `prices.items()` |
| **Membership test** | An `in` check; on a dictionary it tests the keys | `"chai" in prices` |
| **Counting pattern** | Building a dictionary of counts with `counts[x] = counts.get(x, 0) + 1` | word frequencies |
| **Key function** | A function passed as `key=` that gives `max()` or `sorted()` the value to compare | `max(counts, key=counts.get)` |
| **Conditional expression** | An expression that evaluates to one of two values depending on a condition | `"Yes" if paid else "No"` |
| **Nested data structure** | A collection whose elements are themselves collections | a list of dicts |
| **JSON** | A text format for exchanging data between programs; JSON objects become Python dicts | `{"city": "Pune"}` |
| **API** | An interface through which one program requests data or services from another | a weather service |
| **Parse** | To read text in a defined format and build the corresponding Python objects | `json.loads(raw)` |
| **Set** | A mutable, unordered collection of unique, hashable items | `{"python", "sql"}` |
| **Set literal** | A set written as items in curly braces; `{}` alone is an empty dict | `{"a", "b"}` |
| **Subscriptable** | Supporting square-bracket access with `[ ]` | lists, dicts; not sets |
| **Unordered** | Having no positions, so indexing and slicing are not supported | sets |
| **Intersection** (`&`) | The items present in both sets | `a & b` |
| **Union** (`\|`) | The items present in either set | `a \| b` |
| **Difference** (`-`) | The items in the first set that are not in the second | `a - b` |
| **Lambda expression** | An expression that creates a small unnamed function | `lambda pair: pair[1]` |
| **Group-by aggregation** | Combining records that share a category into one result per category | spending per category |

## Recall

Answer these questions from Day 5 before you continue.

1. `nums = [4, 8, 15, 16]`. What are `nums[-1]` and `nums[1:3]`?
2. Why does `b = a` not make a copy of the list `a`?
3. What does `"a,b,c".split(",")` return?

<details>
<summary>Answers</summary>

1. `16` and `[8, 15]`.
2. `b = a` binds a second name to the same list object. Use `a.copy()` to create a new list.
3. `['a', 'b', 'c']`, a list of three strings.

</details>

---

## 1. What a Dictionary Is

A **dictionary** (type `dict`) is a mutable **mapping**: it associates each **key** with a **value** and retrieves values by key rather than by position. Keys are unique within a dictionary; values can be any object. Each key and its value together form a **key-value pair**.

![The dictionary contact maps four keys to their values: name to Riya Sharma, phone to 98765-43210, city to Pune and age to 24. Keys are unique, values can be of any type, and values are retrieved by key, not by position.](images/dict.svg)

A dictionary literal is written in curly braces, with each pair as `key: value` and commas between pairs:

```python
contact = {
    "name": "Riya Sharma",
    "phone": "98765-43210",
    "city": "Pune",
    "age": 24,
}

print(contact)
print(type(contact))
print(len(contact))
```

Output:

```
{'name': 'Riya Sharma', 'phone': '98765-43210', 'city': 'Pune', 'age': 24}
<class 'dict'>
4
```

The same data as a table:

| Key | Value |
|---|---|
| `"name"` | `"Riya Sharma"` |
| `"phone"` | `"98765-43210"` |
| `"city"` | `"Pune"` |
| `"age"` | `24` |

- `len()` returns the number of pairs, here `4`.
- The comma after the last pair (`24,`) is optional. Including it keeps the diff to one line when a pair is added later.
- Since Python 3.7, a dictionary preserves **insertion order**: pairs are kept in the order they were added.

---

## 2. Looking Up Values

A **lookup** retrieves the value for a key. Write the key in square brackets after the dictionary:

```python
print(contact["name"])
print(contact["age"])
```

Output:

```
Riya Sharma
24
```

If the key is not in the dictionary, Python raises a **`KeyError`** and the program stops unless the exception is handled:

```python
print(contact["email"])
```

Output (last line of the error):

```
KeyError: 'email'
```

### Safe lookup with `get()`

The `get()` method does not raise an exception for a missing key. It returns `None`, or the **default value** passed as the second argument:

![Four lookups of keys in contact. contact["email"] raises a KeyError because email is not a key. contact.get("email") returns None. contact.get("email", "not added yet") returns the default, not added yet. contact.get("city", "unknown") finds the key and returns Pune; the default is not used.](images/get-default.svg)

```python
print(contact.get("email"))
print(contact.get("email", "not added yet"))
print(contact.get("city", "unknown"))
```

Output:

```
None
not added yet
Pune
```

When the key exists, as `"city"` does, `get()` returns the stored value and the default is not used.

| Situation | Use |
|---|---|
| The key must exist; a missing key indicates a bug | `contact["name"]` |
| The key is optional, and a missing key is a normal case | `contact.get("email", "default")` |

Records from forms, CSV files and APIs often have optional fields. Using `get()` with an explicit default for those fields, and `[ ]` for required ones, makes the code state which fields it depends on.

---

## 3. Adding, Updating and Deleting

Dictionaries are mutable: pairs can be added, changed and removed after the dictionary is created. Assigning to a key adds the pair if the key is new and replaces the value if the key already exists.

![The contact dictionary after the changes: email is a new key that was added, city was updated from Pune to Mumbai, and the phone and age pairs were deleted with pop() and del.](images/dict-changes.svg)

```python
contact = {
    "name": "Riya Sharma",
    "phone": "98765-43210",
    "city": "Pune",
    "age": 24,
}

contact["email"] = "riya@mail.com"   # new key: adds a pair
contact["city"] = "Mumbai"           # existing key: replaces the value
del contact["age"]                   # removes a pair
phone = contact.pop("phone")         # removes a pair and returns its value

print(contact)
print(phone)
```

Output:

```
{'name': 'Riya Sharma', 'city': 'Mumbai', 'email': 'riya@mail.com'}
98765-43210
```

| Code | Effect |
|---|---|
| `d[key] = value` | adds the pair if the key is new; replaces the value if it exists |
| `del d[key]` | removes the pair; raises `KeyError` if the key is missing |
| `d.pop(key)` | removes the pair and **returns** its value |
| `d.update(other_dict)` | adds or updates several pairs at once |

`update()` merges another dictionary into this one:

```python
contact.update({"city": "Delhi", "job": "AI Engineer"})
print(contact)
```

Output:

```
{'name': 'Riya Sharma', 'city': 'Delhi', 'email': 'riya@mail.com', 'job': 'AI Engineer'}
```

`"city"` already existed, so its value was replaced and it kept its position. `"job"` was new, so it was added at the end.

### Rules for keys

**Keys are unique.** If the same key appears twice in a literal, the later value replaces the earlier one:

```python
print({"a": 1, "a": 2})
```

Output:

```
{'a': 2}
```

**Keys must be hashable.** Python computes a **hash**, an integer derived from the key, and uses it to locate the pair directly instead of scanning every entry. This is why a lookup takes about the same time in a dictionary of ten keys or ten million. The method only works if a key's hash never changes, so a key must be **hashable**: its hash must stay the same for the lifetime of the object. In practice, immutable built-in types are hashable and mutable ones are not.

- Valid keys: `str`, `int`, `float`, `bool`, `None`, and tuples whose elements are all hashable.
- Invalid keys: `list`, `dict`, `set`, because they are mutable.

```python
location = {(17.38, 78.48): "Hyderabad"}   # a tuple key is allowed
print(location[(17.38, 78.48)])

bad = {[1, 2]: "x"}                        # a list key is not allowed
```

Output (the error is shown by its last line):

```
Hyderabad
TypeError: unhashable type: 'list'
```

Python 3.14 and later word this message slightly differently, but it still contains `unhashable type: 'list'`.

**Values have no restrictions.** A value can be a list or another dictionary, for example `"skills": ["python", "sql"]`.

---

## 4. Membership Tests and Iteration

A **membership test** with `in` checks whether a key is present. On a dictionary it checks the keys only, and it uses the hash, so it is fast regardless of the dictionary's size.

![The dictionary prices maps chai to 20, samosa to 15 and vada pav to 25. "chai" in prices is True because chai is a key. 20 in prices is False because 20 is a value, not a key. 20 in prices.values() is True because it searches the values.](images/dict-in-keys.svg)

```python
prices = {"chai": 20, "samosa": 15, "vada pav": 25}

print("chai" in prices)
print(20 in prices)
print(20 in prices.values())
print(len(prices))
```

Output:

```
True
False
True
3
```

`20` is a value, not a key, so `20 in prices` is `False`. To search the values, test against `prices.values()`. That search checks each value in turn, so it is slower than a key lookup on large dictionaries.

### View objects: `keys()`, `values()` and `items()`

These three methods return **view objects**: live, read-only objects that reflect the dictionary's current contents. If the dictionary changes, an existing view shows the change.

![The dictionary prices with keys chai, samosa and vada pav and values 20, 15 and 25. prices.keys() gives the keys, prices.values() gives the values 20, 15 and 25, and prices.items() gives each pair as a tuple: (chai, 20), (samosa, 15) and (vada pav, 25).](images/dict-views.svg)

```python
print(prices.keys())
print(prices.values())
print(prices.items())
```

Output:

```
dict_keys(['chai', 'samosa', 'vada pav'])
dict_values([20, 15, 25])
dict_items([('chai', 20), ('samosa', 15), ('vada pav', 25)])
```

`items()` yields each pair as a tuple `(key, value)`.

### Three ways to loop over a dictionary

**1. Over the keys.** Iterating over a dictionary directly yields its keys:

```python
for item in prices:
    print(item)
```

Output:

```
chai
samosa
vada pav
```

**2. Over the values:**

```python
for price in prices.values():
    print(price)
```

Output:

```
20
15
25
```

**3. Over the key-value pairs.** This is the most common form, because the loop body usually needs both:

```python
for item, price in prices.items():
    print(f"{item:<10} Rs. {price}")
```

Output:

```
chai       Rs. 20
samosa     Rs. 15
vada pav   Rs. 25
```

Each pair is a tuple, and `for item, price in ...` unpacks it into two variables, as on Day 5.

Views are iterable, so they work with functions such as `sum()` and `list()`:

```python
print(sum(prices.values()))
print(list(prices.keys()))
```

Output:

```
60
['chai', 'samosa', 'vada pav']
```

---

## 5. The Counting Pattern

Counting how often each item occurs is one of the most frequent tasks in data work: orders per product, errors per log level, words per document. The standard approach is a dictionary that maps each item to its count.

![The text chai coffee chai tea chai coffee is split into six words. Each word goes through counts[word] = counts.get(word, 0) + 1, which fills a dictionary: chai 3, coffee 2, tea 1.](images/count-words.svg)

```python
text = "chai coffee chai tea chai coffee"
counts = {}

for word in text.split():
    counts[word] = counts.get(word, 0) + 1

print(counts)
```

Output:

```
{'chai': 3, 'coffee': 2, 'tea': 1}
```

How `counts[word] = counts.get(word, 0) + 1` evaluates on each iteration:

| Step | `word` | `counts.get(word, 0)` | Stored value |
|---|---|---|---|
| 1 | `chai` | `0` (not in dict yet) | `counts["chai"] = 1` |
| 2 | `coffee` | `0` | `counts["coffee"] = 1` |
| 3 | `chai` | `1` | `counts["chai"] = 2` |
| 4 | `tea` | `0` | `counts["tea"] = 1` |
| 5 | `chai` | `2` | `counts["chai"] = 3` |
| 6 | `coffee` | `1` | `counts["coffee"] = 2` |

The default `0` covers the first occurrence of each word, so no separate `if` check is needed. In natural language processing, a document represented by its word counts is called a "bag of words", and it is built with exactly this pattern.

### Finding the most frequent item with a key function

```python
top = max(counts, key=counts.get)
print(f"Most frequent: {top} ({counts[top]} times)")
```

Output:

```
Most frequent: chai (3 times)
```

- `max(counts)` on its own compares the keys alphabetically and would return `tea`.
- `key=` takes a **key function** (Day 5). `max()` calls it on each key and compares the results instead of the keys.
- `counts.get` is written **without** parentheses. It passes the method itself, which `max()` then calls once per key: `counts.get("chai")` returns `3`, `counts.get("coffee")` returns `2`, `counts.get("tea")` returns `1`. The key with the largest result is returned.

---

## 6. Nested Data Structures

A **nested data structure** is a collection whose elements are themselves collections. The most common form is a **list of dictionaries**, with one dictionary per record. It is the in-memory equivalent of a table, where each dictionary is a row and its keys are the column names.

![The list orders holds three dictionaries for orders 101 Biryani 320, 102 Pizza 450 and 103 Dosa 120. orders[1]["price"] first picks the dictionary at index 1, then the value for the key price, which is 450.](images/list-of-dicts.svg)

```python
orders = [
    {"id": 101, "food": "Biryani", "price": 320, "delivered": True},
    {"id": 102, "food": "Pizza", "price": 450, "delivered": False},
    {"id": 103, "food": "Dosa", "price": 120, "delivered": True},
]

total = 0
for order in orders:
    status = "Delivered" if order["delivered"] else "On the way"
    print(f"#{order['id']} {order['food']:<8} Rs. {order['price']}  {status}")
    total += order["price"]

print(f"Total spent: Rs. {total}")
```

Output:

```
#101 Biryani  Rs. 320  Delivered
#102 Pizza    Rs. 450  On the way
#103 Dosa     Rs. 120  Delivered
Total spent: Rs. 890
```

- On each iteration, `order` refers to one dictionary.
- `"Delivered" if order["delivered"] else "On the way"` is a conditional expression (Day 3).
- Inside the f-string, the keys use single quotes (`order['id']`) because the f-string itself is delimited by double quotes. This works in every Python version that supports f-strings.

### Dictionaries inside dictionaries: reading an API response

An **API** (application programming interface) is a defined way for one program to request data or services from another. A weather app requests a forecast from a weather service; your code will later send prompts to an AI model's API. The reply usually arrives as nested data: dictionaries containing lists and further dictionaries.

![The response dictionary holds model, content and usage. content is a list whose item [0] is a dictionary with type and text. usage is a dictionary with input_tokens 12 and output_tokens 8. response["content"][0]["text"] goes step by step: ["content"] gives the list, [0] gives the first dictionary, and ["text"] gives the string Hello. How can I help you today?](images/api-response-path.svg)

A simplified reply from an AI model API:

```python
response = {
    "model": "example-model",
    "content": [{"type": "text", "text": "Hello. How can I help you today?"}],
    "usage": {"input_tokens": 12, "output_tokens": 8},
}

print(response["content"][0]["text"])
print(response["usage"]["output_tokens"])
```

Output:

```
Hello. How can I help you today?
8
```

A chain of lookups is evaluated from left to right. Each step produces an object, and the next subscript is applied to that object:

| Expression | Result |
|---|---|
| `response["content"]` | a list holding one dict |
| `response["content"][0]` | the first dict in that list |
| `response["content"][0]["text"]` | the string stored under `"text"` |

On Day 15 you will read responses from real APIs in the same way.

### JSON

![raw is one string of JSON text. json.loads(raw) parses it into a Python dictionary: city is Pune, temp_c is 29.5, is_raining is False and alerts is None. The JSON false became the Python False and null became None. data["temp_c"] gives 29.5.](images/json-loads.svg)

**JSON** (JavaScript Object Notation) is a text format for exchanging structured data between programs. Most web APIs send and receive JSON, and many configuration files use it. Its types map directly onto Python types:

| JSON | Python |
|---|---|
| object `{"key": value}` | `dict` |
| array `[1, 2, 3]` | `list` |
| string `"text"` | `str` |
| number `42`, `29.5` | `int`, `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

JSON arrives as a string. The standard-library `json` module converts that string into dictionaries and lists. A module is a file of Python code loaded with `import`; Day 12 covers modules in detail. Here, note only that the result is an ordinary dictionary:

```python
import json

raw = '{"city": "Pune", "temp_c": 29.5, "is_raining": false, "alerts": null}'
data = json.loads(raw)

print(data)
print(type(data))
print(data["temp_c"])
```

Output:

```
{'city': 'Pune', 'temp_c': 29.5, 'is_raining': False, 'alerts': None}
<class 'dict'>
29.5
```

`json.loads()` ("load string") **parses** the text: it reads the JSON and builds the corresponding Python objects. Once the data is parsed, everything in this lesson applies to it, which is why dictionaries and lists are enough to work with most API data.

---

## 7. Sets

A **set** is a mutable, unordered collection of unique, hashable items. Two properties define it:

![tags is written with five items: python, ai, python, coding and ai. The second python and the second ai are duplicates and are dropped, so the set holds three items, python, ai and coding, and len(tags) is 3.](images/set-unique.svg)

- **No duplicates.** Adding an item that is already present has no effect.
- **No order.** Items have no positions, so indexing and slicing are not supported.

Sets are used to remove duplicates (unique customers, distinct tags), to test membership quickly, and to compare groups of items.

```python
tags = {"python", "ai", "python", "coding", "ai"}

print(len(tags))
print(sorted(tags))
```

Output:

```
3
['ai', 'coding', 'python']
```

The duplicates were discarded. When a set of strings is printed directly, the order can differ between runs, so use `sorted()` to get a list in a fixed order for display.

Because a set has no positions, indexing raises an exception:

```python
print(tags[0])
```

Output (last line of the error):

```
TypeError: 'set' object is not subscriptable
```

**Subscriptable** means the object supports access with `[ ]`. Lists, tuples, strings and dictionaries are subscriptable; sets are not.

### Set literal versus empty set

A **set literal** is a comma-separated list of items in curly braces, with no colons: `{"python", "sql"}`. Empty braces `{}`, however, create an empty **dictionary**. Create an empty set with `set()`:

```python
print(type({}))
print(type(set()))
```

Output:

```
<class 'dict'>
<class 'set'>
```

### Removing duplicates from a list

Passing a list to `set()` returns a set of its unique items:

```python
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = set(emails)
print(len(unique))
```

Output:

```
2
```

This solves Day 5, Exercise 5 in one line, but the original order of the items is lost.

### Adding items and testing membership

```python
seen = set()
seen.add("riya")
seen.add("arjun")
seen.add("riya")        # already present, so the set is unchanged

print(len(seen))
print("riya" in seen)
```

Output:

```
2
True
```

Set items, like dictionary keys, are located by their hash. As a result, `in` on a set takes about the same time whatever the set's size, whereas `in` on a list compares the items one by one. For a list of a million email addresses, that difference is significant. A set named `seen` that records already-processed items is a common pattern in data cleaning.

To remove an item, use `remove(item)`, which raises `KeyError` if the item is missing, or `discard(item)`, which does nothing if it is missing.

### Set operations

Sets support the operations of mathematical set theory. They are often drawn as overlapping circles (Venn diagrams).

![Two overlapping sets from the skill-gap example. my_skills holds python, sql, excel and git. job_needs holds python, sql, docker and fastapi. The shaded overlap, python and sql, is my_skills & job_needs. docker and fastapi, only in job_needs, are job_needs - my_skills. Both circles together are the union my_skills | job_needs.](images/sets-venn.svg)

| Operation | Operator | Method | Result |
|---|---|---|---|
| **Intersection** | `a & b` | `a.intersection(b)` | items in both `a` and `b` |
| **Union** | `a \| b` | `a.union(b)` | items in `a`, in `b`, or in both |
| **Difference** | `a - b` | `a.difference(b)` | items in `a` but not in `b` |

Example: comparing a candidate's skills with a job's requirements.

```python
my_skills = {"python", "sql", "excel", "git"}
job_needs = {"python", "sql", "docker", "fastapi"}

print(sorted(my_skills & job_needs))   # required skills the candidate has
print(sorted(job_needs - my_skills))   # required skills the candidate lacks
print(sorted(my_skills | job_needs))   # every skill in either set
```

Output:

```
['python', 'sql']
['docker', 'fastapi']
['docker', 'excel', 'fastapi', 'git', 'python', 'sql']
```

Difference is not symmetric: `my_skills - job_needs` gives `{'excel', 'git'}`, the candidate's skills that the job does not require.

---

## 8. Choosing a Data Structure

Each built-in collection type is designed for a different access pattern. The choice depends on four properties: whether order is kept, whether the contents can change, whether duplicates are allowed, and how items are accessed.

![A comparison grid of list, tuple, dict and set. Ordered: list yes, tuple yes, dict yes by insertion order, set no. Mutable: list yes, tuple no, dict yes, set yes. Duplicates: list yes, tuple yes, dict no for keys, set no. Access: list and tuple by index, dict by key, set by an in test only.](images/choose-structure.svg)

| | List `[ ]` | Tuple `( )` | Dict `{k: v}` | Set `{ }` |
|---|---|---|---|---|
| Access items by | index | index | key | `in` test only |
| Mutable | Yes | No | Yes | Yes |
| Duplicates allowed | Yes | Yes | No (keys); Yes (values) | No |
| Ordered | Yes | Yes | Yes (insertion order) | No |
| Typical use | cart items, a series of readings | GPS coordinates, fixed records | user profile, JSON record, counts | unique visitors, tags |

As a rule: use a list for an ordered sequence, a tuple for a fixed record, a dictionary when values are identified by a key, and a set when only uniqueness or membership matters.

---

## 9. Combined Example: An Expense Analyzer

This program totals expenses per category, the core calculation in any budgeting report.

![The five expenses: Zomato food 450, Uber travel 230, Swiggy food 380, Netflix media 199 and Metro travel 60. Each amount is added to the total for its category: food 450 + 380 = 830, travel 230 + 60 = 290 and media 199. by_category ends as food 830, travel 290 and media 199.](images/group-by-category.svg)

```python
expenses = [
    {"item": "Zomato", "category": "food", "amount": 450},
    {"item": "Uber", "category": "travel", "amount": 230},
    {"item": "Swiggy", "category": "food", "amount": 380},
    {"item": "Netflix", "category": "media", "amount": 199},
    {"item": "Metro", "category": "travel", "amount": 60},
]

by_category = {}
for expense in expenses:
    category = expense["category"]
    by_category[category] = by_category.get(category, 0) + expense["amount"]

total = sum(by_category.values())
print("Spending by category")
for category, amount in sorted(by_category.items(), key=lambda pair: pair[1], reverse=True):
    bar = "#" * (amount // 50)
    print(f"{category:<7} Rs. {amount:>4}  {bar}  {amount / total:.0%}")
```

Output:

```
Spending by category
food    Rs.  830  ################  63%
travel  Rs.  290  #####  22%
media   Rs.  199  ###  15%
```

How it works:

1. The first loop is the counting pattern, adding each amount instead of `1`. Afterwards, `by_category` is `{'food': 830, 'travel': 290, 'media': 199}`.
2. `sorted(by_category.items(), ...)` sorts the `(category, amount)` pairs.
3. `key=lambda pair: pair[1]` is a **lambda expression**, a small unnamed function (Day 5), that returns the amount, so the pairs are sorted by amount. Day 9 covers lambdas in full.
4. `reverse=True` puts the largest total first.
5. `amount // 50` sets the bar length: one `#` per Rs. 50.
6. `:.0%` formats the fraction as a percentage with no decimal places.

Combining records that share a category into one result per category is called **group-by aggregation**. In pandas (Days 20 and 21) it is a single method call, and having written it by hand here, you will know exactly what that call computes.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `d["missing"]` | `KeyError: 'missing'` | the key is not in the dictionary | `d.get("missing", default)`, or check `if "missing" in d` first |
| `empty = {}` meant as a set | no error, but it is a `dict` | `{}` creates an empty dictionary | `empty = set()` |
| `20 in prices` to search values | no error, but returns `False` | `in` on a dict tests keys only | `20 in prices.values()` |
| `for k, v in d:` | `ValueError: too many values to unpack` | iterating over a dict yields keys only | `for k, v in d.items():` |
| `{[1, 2]: "x"}` | `TypeError: unhashable type: 'list'` | a list is mutable, so it cannot be a key | use a tuple: `{(1, 2): "x"}` |
| `my_set[0]` | `TypeError: 'set' object is not subscriptable` | sets have no positions | convert first: `sorted(my_set)[0]` |
| `del d[k]` inside `for k in d:` | `RuntimeError: dictionary changed size during iteration` | the dict was modified while being iterated | iterate over a copy of the keys: `for k in list(d):` |
| `my_set.remove(5)` when `5` is absent | `KeyError: 5` | `remove()` requires the item to be present | `my_set.discard(5)` |

---

## Summary

```python
d = {"k": "v"}                    # dictionary
d["k"]                            # lookup (KeyError if missing)
d.get("k", default)               # lookup with a default
d["new"] = x                      # add or update a pair
del d["k"]                        # delete a pair
value = d.pop("k")                # delete a pair and return its value
d.update({"a": 1, "b": 2})        # add or update several pairs
"k" in d                          # tests keys
d.keys()  d.values()  d.items()   # view objects
for key, value in d.items():      # iterate over pairs
counts[x] = counts.get(x, 0) + 1  # counting pattern
max(counts, key=counts.get)       # key with the largest value
data["a"][0]["b"]                 # chained lookup in nested data

s = set()                         # empty set ({} is an empty dict)
s = {1, 2, 3}                     # set literal
s.add(x)  s.remove(x)  s.discard(x)
x in s                            # fast membership test
a & b   a | b   a - b             # intersection, union, difference
set(my_list)                      # remove duplicates (order is lost)
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
d = {"a": 1, "b": 2}
d["c"] = 3
d["a"] = 10
print(d)
```

**2.** What is the difference between `d["x"]` and `d.get("x")` when the key `"x"` does not exist?

**3.** What is the value of `len({"apple", "mango", "apple"})`?

**4.** Write the expression that retrieves `"Hi"` from this data:

```python
data = {"messages": [{"text": "Hi"}, {"text": "Bye"}]}
```

**5.** Does `{}` create an empty set or an empty dictionary?

<details>
<summary>Answers</summary>

1. `{'a': 10, 'b': 2, 'c': 3}`. `"c"` is a new key, so it is added at the end. `"a"` already exists, so its value is replaced and it keeps its position.
2. `d["x"]` raises a `KeyError`. `d.get("x")` returns `None`.
3. `2`. A set stores each item once.
4. `data["messages"][0]["text"]`. The first lookup returns the list, the index returns the first dictionary, and the last lookup returns the string.
5. An empty dictionary. Create an empty set with `set()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
