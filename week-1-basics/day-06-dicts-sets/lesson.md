# Day 6: Dictionaries and Sets

A list finds items by **position**: index 0, 1, 2 and so on. Real data is usually found by **name**. You look up a contact by name, not as "contact number 47". Today you learn the **dictionary**, which stores values under names, and the **set**, which stores unique items. Dictionaries matter a lot in AI work: most APIs, including AI model APIs, send data in a shape that becomes a Python dictionary.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create a dictionary and look up values by key, with `[ ]` and with `get()`
- Add, update and delete key-value pairs
- Explain why keys must be unique and hashable
- Loop over keys, values and key-value pairs
- Count things with the counting pattern and find the largest count
- Read nested data, such as a list of dictionaries or an API response
- Use sets to remove duplicates and to compare groups
- Choose between a list, tuple, dictionary and set

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Dictionary** (`dict`) | A collection that stores values under keys; it can change | `{"name": "Riya", "age": 24}` |
| **Key-value pair** | One entry: a key and the value stored under it | `"age": 24` |
| **Key** | The name used to find a value; must be unique and hashable | `"age"` |
| **Value** | The data stored under a key; can be anything | `24` |
| **Lookup** | Getting a value by its key with square brackets | `contact["name"]` |
| **`KeyError`** | The error when a key does not exist | `contact["email"]` |
| **Default value** | A fallback value given when a key is missing | `contact.get("email", "none")` |
| **Hashable** | A value that never changes, so Python can turn it into a fixed number (a **hash**) | `"pune"`, `42`, `(1, 2)` |
| **Insertion order** | The order pairs were added; dictionaries keep it | `"name"` stays first |
| **View object** | A live, read-only look at a dictionary's keys, values or pairs | `prices.items()` |
| **Membership test** | Checking with `in`; on a dict it checks keys | `"chai" in prices` |
| **Counting pattern** | Building a dict of counts with `counts[x] = counts.get(x, 0) + 1` | word counts |
| **Key function** | A function given as `key=` that tells `max()` or `sorted()` what to compare | `max(counts, key=counts.get)` |
| **Conditional expression** | A one-line choice between two values | `"Yes" if paid else "No"` |
| **Nested data structure** | A collection that holds other collections | a list of dicts |
| **JSON** | A text format for sending data between programs; its objects become Python dicts | `{"city": "Pune"}` |
| **API** | A way for one program to ask another for data or services | a weather service |
| **Parse** | To read text in a format such as JSON and build Python objects from it | `json.loads(raw)` |
| **Set** | A collection of unique items with no order | `{"python", "sql"}` |
| **Set literal** | A set written with curly braces and items; `{}` alone is a dict | `{"a", "b"}` |
| **Subscriptable** | Supports square-bracket access `[ ]` | lists, dicts; not sets |
| **Unordered** | Items have no fixed position, so no indexing | sets |
| **Intersection** (`&`) | Items in both sets | `a & b` |
| **Union** (`\|`) | Items in either set | `a \| b` |
| **Difference** (`-`) | Items in the first set but not the second | `a - b` |
| **Lambda expression** | A short, unnamed one-line function | `lambda pair: pair[1]` |
| **Group-by aggregation** | Adding up records that share a category into one total per category | spending per category |

## Recall

Answer these questions from Day 5 before you continue.

1. `nums = [4, 8, 15, 16]`. What are `nums[-1]` and `nums[1:3]`?
2. Why does `b = a` not make a copy of the list `a`?
3. What does `"a,b,c".split(",")` return?

<details>
<summary>Answers</summary>

1. `16` and `[8, 15]`.
2. `b = a` links a second name to the same list. Use `a.copy()` to make a new list.
3. `['a', 'b', 'c']`, a list of three strings.

</details>

---

## 1. What a Dictionary Is

A **dictionary** (type `dict`) stores data as **key-value pairs**. The **key** is a name. The **value** is the data stored under that name. A printed dictionary works the same way: you look up a word (the key) to find its meaning (the value).

![The dictionary contact. Each key points to its value: name to Riya Sharma, phone to 98765-43210, city to Pune and age to 24. You look values up by key, not by position.](images/dict.svg)

Write a dictionary with curly braces. Write each pair as `key: value`, with commas between pairs:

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

You can picture it as a two-column table:

| Key | Value |
|---|---|
| `"name"` | `"Riya Sharma"` |
| `"phone"` | `"98765-43210"` |
| `"city"` | `"Pune"` |
| `"age"` | `24` |

- `len()` gives the number of pairs, here `4`.
- The comma after the last pair (`24,`) is optional. It makes adding a line later easier.
- A dictionary keeps its pairs in the order they were added (**insertion order**).

---

## 2. Looking Up Values

Getting a value by its key is a **lookup**. Write the key in square brackets:

```python
print(contact["name"])
print(contact["age"])
```

Output:

```
Riya Sharma
24
```

If the key does not exist, Python raises a **`KeyError`** and the program stops:

```python
print(contact["email"])
```

Output (last line of the error):

```
KeyError: 'email'
```

### Safe lookup with `get()`

`get()` does not raise an error for a missing key. It returns `None`, or a **default value** you give as the second argument:

![Looking up a key that contact does not have. contact["email"] crashes with a KeyError. contact.get("email") gives None. contact.get("email", "not added yet") gives the default, not added yet. contact.get("city", "unknown") finds the key and gives Pune, ignoring the default.](images/get-default.svg)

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

When the key exists, like `"city"`, `get()` returns the stored value and ignores the default.

| Situation | Use |
|---|---|
| The key must exist; a missing key is a bug | `contact["name"]` |
| The key might be missing, and that is fine | `contact.get("email", "default")` |

Data from forms, files and APIs often has missing fields. `get()` with a sensible default avoids many crashes.

---

## 3. Adding, Updating and Deleting

A dictionary can change after it is created.

![The contact dictionary after the changes: email is a new key that was added, city was updated from Pune to Mumbai, and the phone and age pairs were deleted with pop() and del.](images/dict-changes.svg)

```python
contact = {
    "name": "Riya Sharma",
    "phone": "98765-43210",
    "city": "Pune",
    "age": 24,
}

contact["email"] = "riya@mail.com"   # new key: adds a pair
contact["city"] = "Mumbai"           # existing key: updates the value
del contact["age"]                   # deletes a pair
phone = contact.pop("phone")         # deletes a pair and returns its value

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
| `del d[key]` | removes the pair; `KeyError` if the key is missing |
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

`"city"` already existed, so it was updated. `"job"` was new, so it was added at the end.

### Rules for keys

**Keys must be unique.** If a key appears twice, the later value wins:

```python
print({"a": 1, "a": 2})
```

Output:

```
{'a': 2}
```

**Keys must be hashable.** A hashable value never changes. Python turns each key into a fixed number (a hash) and uses it to jump straight to the value. This is why lookups are fast, even with millions of keys. If a key could change, its number would no longer match and the value would be lost.

- Allowed as keys: `str`, `int`, `float`, `bool`, and tuples that hold only these.
- Not allowed: `list`, `dict`, `set`, because they can change.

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

Newer Python versions (3.14 and later) word this error a little differently, but it always includes `unhashable type: 'list'`.

**Values can be anything**, including a list or another dictionary: `"skills": ["python", "sql"]`.

---

## 4. Membership Tests and Iteration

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

`in` on a dictionary checks the **keys**, not the values. `20` is a value, so `20 in prices` is `False`. To search the values, use `prices.values()`.

### View objects: `keys()`, `values()` and `items()`

These three methods return **view objects**: live, read-only looks at the dictionary. If the dictionary changes, the view shows the change.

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

`items()` gives each pair as a tuple `(key, value)`.

### Three ways to loop over a dictionary

**1. Over the keys** (what you get when you loop over a dict directly):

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

**3. Over the key-value pairs.** This is the most common:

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

Each pair is a tuple, and `for item, price in ...` unpacks it, as on Day 5.

Views work with functions like `sum()` and `list()`:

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

A common task is counting how many times each item appears. The dictionary maps each item to its count.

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

How `counts[word] = counts.get(word, 0) + 1` works, step by step:

| Step | `word` | `counts.get(word, 0)` | Stored value |
|---|---|---|---|
| 1 | `chai` | `0` (not in dict yet) | `counts["chai"] = 1` |
| 2 | `coffee` | `0` | `counts["coffee"] = 1` |
| 3 | `chai` | `1` | `counts["chai"] = 2` |
| 4 | `tea` | `0` | `counts["tea"] = 1` |
| 5 | `chai` | `2` | `counts["chai"] = 3` |
| 6 | `coffee` | `1` | `counts["coffee"] = 2` |

The default `0` handles the first time a word appears, so no extra `if` is needed.

Video sites count views per video in the same way. In language AI, a text is often described by its word counts. This is called a "bag of words".

### Finding the most frequent item with a key function

```python
top = max(counts, key=counts.get)
print(f"Most popular: {top} ({counts[top]} times)")
```

Output:

```
Most popular: chai (3 times)
```

- `max(counts)` alone compares the keys alphabetically and would return `tea`.
- `key=` takes a **key function** (Day 5). Python calls it on each key and compares the results instead.
- `counts.get` has **no** parentheses. You pass the method itself, so `max()` can call it: `counts.get("chai")` gives `3`, `counts.get("coffee")` gives `2`, `counts.get("tea")` gives `1`. The key with the largest result wins.

---

## 6. Nested Data Structures

A **nested data structure** is a collection that holds other collections. The most common one is a **list of dictionaries**: one dictionary per record.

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

- Each time round the loop, `order` is one dictionary.
- `"Delivered" if order["delivered"] else "On the way"` is a conditional expression (Day 3).
- Inside the f-string, the keys use single quotes (`order['id']`) because the f-string uses double quotes. Mixing quote types like this is clear and works in every Python version that has f-strings.

### Dictionaries inside dictionaries: reading an API response

An **API** is a way for one program to ask another for data. A weather app asks a weather service for the forecast. Your Python code will ask an AI model for answers. The reply comes back as structured data.

![The response dictionary holds model, content and usage. content is a list whose item [0] is a dictionary with type and text. usage is a dictionary with input_tokens 12 and output_tokens 8. response["content"][0]["text"] goes step by step: ["content"] gives the list, [0] gives the first dictionary, and ["text"] gives the string Hello. How can I help you today?](images/api-response-path.svg)

Here is a simplified reply from an AI model API:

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

Read a chain of lookups left to right. Each step gives an object, and the next step works on that object:

| Expression | Result |
|---|---|
| `response["content"]` | a list holding one dict |
| `response["content"][0]` | the first dict in that list |
| `response["content"][0]["text"]` | the string stored under `"text"` |

On Day 15 you will read replies from real APIs in exactly this way.

### JSON

![raw is one string of JSON text. json.loads(raw) parses it into a Python dictionary: city is Pune, temp_c is 29.5, is_raining is False and alerts is None. The JSON false became the Python False and null became None. data["temp_c"] gives 29.5.](images/json-loads.svg)

**JSON** is a text format for sending data between programs. Almost every web API uses it. It maps directly to Python types:

| JSON | Python |
|---|---|
| object `{"key": value}` | `dict` |
| array `[1, 2, 3]` | `list` |
| string `"text"` | `str` |
| number `42`, `29.5` | `int`, `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

JSON arrives as text. Python's `json` module turns it into dictionaries and lists. A module is ready-made code that you load with `import` (Day 12 covers this). For now, notice that the result is an ordinary dictionary:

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

`json.loads()` ("load string") **parses** the text: it reads the JSON and builds the matching Python objects. If you can use dictionaries and lists, you can use data from almost any API.

---

## 7. Sets

A **set** is a collection of **unique** items. It has two key features:

![tags is written with five items: python, ai, python, coding and ai. The second python and the second ai are duplicates and are dropped, so the set holds three items, python, ai and coding, and len(tags) is 3.](images/set-unique.svg)

- **No duplicates.** Adding an item that is already there does nothing.
- **No order.** Items have no position, so there is no indexing or slicing.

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

The duplicates were dropped. If you print a set of strings directly, the order can change from run to run. `sorted()` gives a list in a fixed order, which is better for display.

Because a set has no order, indexing fails:

```python
print(tags[0])
```

Output (last line of the error):

```
TypeError: 'set' object is not subscriptable
```

**Subscriptable** means "supports `[ ]` access". Lists, tuples, strings and dictionaries are subscriptable. Sets are not.

### Set literal versus empty set

A **set literal** uses curly braces with items and no colons: `{"python", "sql"}`. But empty braces `{}` make an empty **dictionary**. To make an empty set, use `set()`:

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

`set()` on a list gives a set of its unique items:

```python
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = set(emails)
print(len(unique))
```

Output:

```
2
```

This is a short way to solve Day 5, Exercise 5, but the original order is lost.

### Adding items and testing membership

```python
seen = set()
seen.add("riya")
seen.add("arjun")
seen.add("riya")        # already there, so nothing changes

print(len(seen))
print("riya" in seen)
```

Output:

```
2
True
```

Set items, like dictionary keys, must be hashable. This makes `in` on a set very fast, even with millions of items. `in` on a list checks items one by one, which is much slower for big lists.

To remove an item, use `remove(item)` (`KeyError` if missing) or `discard(item)` (does nothing if missing).

### Set operations

Sets support the same operations as in maths, often drawn as overlapping circles (Venn diagrams).

![Two overlapping sets from the skill-gap example. my_skills holds python, sql, excel and git. job_needs holds python, sql, docker and fastapi. The shaded overlap, python and sql, is my_skills & job_needs. docker and fastapi, only in job_needs, are job_needs - my_skills. Both circles together are the union my_skills | job_needs.](images/sets-venn.svg)

| Operation | Operator | Method | Result |
|---|---|---|---|
| **Intersection** | `a & b` | `a.intersection(b)` | items in both `a` and `b` |
| **Union** | `a \| b` | `a.union(b)` | items in `a`, in `b`, or in both |
| **Difference** | `a - b` | `a.difference(b)` | items in `a` but not in `b` |

Example: compare your skills with a job's requirements.

```python
my_skills = {"python", "sql", "excel", "git"}
job_needs = {"python", "sql", "docker", "fastapi"}

print(sorted(my_skills & job_needs))   # skills you have that the job needs
print(sorted(job_needs - my_skills))   # skills the job needs that you lack
print(sorted(my_skills | job_needs))   # every skill in either set
```

Output:

```
['python', 'sql']
['docker', 'fastapi']
['docker', 'excel', 'fastapi', 'git', 'python', 'sql']
```

Order matters for difference: `my_skills - job_needs` gives `{'excel', 'git'}`, the skills you have that the job does not ask for.

---

## 8. Choosing a Data Structure

![Four containers side by side. A list is an ordered series that can change. A tuple is a fixed record that cannot change. A dictionary looks values up by name. A set keeps unique items only.](images/choose-structure.svg)

| | List `[ ]` | Tuple `( )` | Dict `{k: v}` | Set `{ }` |
|---|---|---|---|---|
| Access items by | index | index | key | `in` test only |
| Can change | Yes | No | Yes | Yes |
| Duplicates allowed | Yes | Yes | No (keys); Yes (values) | No |
| Ordered | Yes | Yes | Yes (insertion order) | No |
| Typical use | playlist, cart items | GPS coordinates, fixed records | contact, user profile, JSON | unique visitors, tags |

A simple rule: use a list for an ordered series, a dictionary when each value has a name, and a set when you only care about uniqueness.

---

## 9. Combined Example: An Expense Analyzer

This program adds up expenses per category, like a budgeting app does.

![The five expenses: Zomato food 450, Uber travel 230, Swiggy food 380, Netflix fun 199 and Metro travel 60. Each amount is added to the total for its category: food 450 + 380 = 830, travel 230 + 60 = 290 and fun 199. by_category ends as food 830, travel 290 and fun 199.](images/group-by-category.svg)

```python
expenses = [
    {"item": "Zomato", "category": "food", "amount": 450},
    {"item": "Uber", "category": "travel", "amount": 230},
    {"item": "Swiggy", "category": "food", "amount": 380},
    {"item": "Netflix", "category": "fun", "amount": 199},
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
fun     Rs.  199  ###  15%
```

How it works:

1. The first loop is the counting pattern, but it adds amounts instead of `1`. Afterwards, `by_category` is `{'food': 830, 'travel': 290, 'fun': 199}`.
2. `sorted(by_category.items(), ...)` sorts the `(category, amount)` pairs.
3. `key=lambda pair: pair[1]` is a short function (Day 5) that returns the amount, so the pairs are sorted by amount. Day 9 covers lambdas fully.
4. `reverse=True` puts the largest first.
5. `amount // 50` sets the bar length: one `#` per Rs. 50.
6. `:.0%` shows the fraction as a percentage with no decimals.

Adding up records per category is called **group-by aggregation**. In the pandas lessons (Days 20 and 21) it takes one line, and you will know what it does because you wrote it by hand here.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `d["missing"]` | `KeyError: 'missing'` | the key does not exist | `d.get("missing", default)`, or check `if "missing" in d` first |
| `empty = {}` meant as a set | no error, but it is a `dict` | `{}` makes an empty dictionary | `empty = set()` |
| `20 in prices` to search values | no error, but gives `False` | `in` checks keys only | `20 in prices.values()` |
| `for k, v in d:` | `ValueError: too many values to unpack (expected 2)` | looping over a dict gives keys only | `for k, v in d.items():` |
| `{[1, 2]: "x"}` | `TypeError: unhashable type: 'list'` | a list can change, so it cannot be a key | use a tuple: `{(1, 2): "x"}` |
| `my_set[0]` | `TypeError: 'set' object is not subscriptable` | sets have no order | convert first: `sorted(my_set)[0]` |
| `del d[k]` inside `for k in d:` | `RuntimeError: dictionary changed size during iteration` | the dict changed during the loop | loop over a copy: `for k in list(d):` |
| `my_set.remove(5)` when `5` is absent | `KeyError: 5` | `remove()` needs the item to exist | `my_set.discard(5)` |

---

## Summary

```python
d = {"k": "v"}                    # dictionary
d["k"]                            # lookup (KeyError if missing)
d.get("k", default)               # safe lookup with a default
d["new"] = x                      # add or update a pair
del d["k"]                        # delete a pair
value = d.pop("k")                # delete a pair and return its value
d.update({"a": 1, "b": 2})        # add or update several pairs
"k" in d                          # checks keys
d.keys()  d.values()  d.items()   # view objects
for key, value in d.items():      # loop over pairs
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

**4.** Write the expression that gets `"Hi"` from this data:

```python
data = {"messages": [{"text": "Hi"}, {"text": "Bye"}]}
```

**5.** Does `{}` make an empty set or an empty dictionary?

<details>
<summary>Answers</summary>

1. `{'a': 10, 'b': 2, 'c': 3}`. `"c"` is new, so it is added at the end. `"a"` already exists, so its value changes and it keeps its place.
2. `d["x"]` raises a `KeyError`. `d.get("x")` returns `None`.
3. `2`. A set stores each item once.
4. `data["messages"][0]["text"]`. This gives the list, then the first dictionary, then the string.
5. An empty dictionary. Make an empty set with `set()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
