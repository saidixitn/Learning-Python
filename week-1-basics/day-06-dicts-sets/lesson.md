# Day 6: Dictionaries and Sets

A list finds items by **position**: index 0, 1, 2 and so on. Real data is usually found by **name** instead. You look up a contact by the person's name, not as "contact number 47". This lesson covers the dictionary, the data structure that stores values under names, and the set, which stores unique items. Dictionaries are central to AI engineering: almost every API, including the response of an AI model, sends its data in a format that maps directly to Python dictionaries.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Create a dictionary and look up values by key, safely and unsafely
- Add, update and delete key-value pairs
- Explain why keys must be unique and hashable
- Iterate over keys, values and key-value pairs
- Count occurrences with the counting pattern and find the largest count with `max(..., key=...)`
- Read nested data, such as a list of dictionaries or a JSON response from an API
- Use sets to remove duplicates and to compare groups with intersection, union and difference
- Choose between a list, tuple, dictionary and set

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Dictionary** (`dict`) | A mutable collection that stores values under keys | `{"name": "Riya", "age": 24}` |
| **Key-value pair** | One entry in a dictionary: a key and the value stored under it | `"age": 24` |
| **Key** | The name used to find a value; must be unique and hashable | `"age"` |
| **Value** | The data stored under a key; can be any object | `24` |
| **Lookup** | Retrieving a value by its key with square brackets | `contact["name"]` |
| **`KeyError`** | The exception raised when a lookup uses a key that does not exist | `contact["email"]` |
| **Default value** | A fallback value returned when a key is missing | `contact.get("email", "none")` |
| **Hashable** | An object whose value never changes, so Python can compute a fixed number (a **hash**) from it | `"pune"`, `42`, `(1, 2)` |
| **Insertion order** | The order in which pairs were added; dictionaries preserve it | `"name"` stays first |
| **View object** | A live, read-only window onto a dictionary's keys, values or pairs | `prices.items()` |
| **Membership test** | Checking whether an item is present with `in`; on a dict it checks keys | `"chai" in prices` |
| **Counting pattern** | Building a dict of counts with `counts[x] = counts.get(x, 0) + 1` | word frequencies |
| **Key function** | A function passed as `key=` that tells `max()`, `min()` or `sorted()` what to compare | `max(counts, key=counts.get)` |
| **Conditional expression** | An expression that evaluates to one of two values depending on a condition | `"Yes" if paid else "No"` |
| **Nested data structure** | A collection that contains other collections | a list of dicts |
| **JSON** | JavaScript Object Notation: a text format for exchanging data; its objects map to Python dicts | `{"city": "Pune"}` |
| **API** | Application Programming Interface: a way for one program to request data or services from another | a weather service |
| **Parse** | To read text in a format such as JSON and build the matching Python objects | `json.loads(raw)` |
| **Set** | A mutable, unordered collection of unique, hashable items | `{"python", "sql"}` |
| **Set literal** | A set written directly with curly braces and items; `{}` alone is a dict | `{"a", "b"}` |
| **Subscriptable** | Supporting square-bracket access with `[ ]` | lists, dicts; not sets |
| **Unordered** | Having no fixed position for items, so there is no indexing | sets |
| **Intersection** (`&`) | Items present in both sets | `a & b` |
| **Union** (`\|`) | All items present in either set | `a \| b` |
| **Difference** (`-`) | Items in the first set that are not in the second | `a - b` |
| **Lambda expression** | A small, unnamed function written in one line | `lambda pair: pair[1]` |
| **Group-by aggregation** | Combining records that share a category into one total per category | spending per category |

## Recall

Answer these questions from Day 5 before you continue.

1. `nums = [4, 8, 15, 16]`. What are `nums[-1]` and `nums[1:3]`?
2. Why does `b = a` not create a copy of the list `a`?
3. What does `"a,b,c".split(",")` return?

<details>
<summary>Answers</summary>

1. `16` and `[8, 15]`.
2. `b = a` binds a second name to the same list object. Both names refer to one list. Use `a.copy()` to create a new list.
3. `['a', 'b', 'c']`, a list of three strings.

</details>

---

## 1. What a Dictionary Is

A **dictionary** (type `dict`) stores data as **key-value pairs**. Each **key** is a name, and each **value** is the data stored under that name. A printed dictionary works the same way: you look up a word (the key) to find its meaning (the value).

![The dictionary contact. Each key points to its value: name to Riya Sharma, phone to 98765-43210, city to Pune and age to 24. You look values up by key, not by position.](images/dict.svg)

You write a dictionary literal with curly braces. Each pair is written as `key: value`, and pairs are separated by commas:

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

The dictionary can be pictured as a two-column table:

| Key | Value |
|---|---|
| `"name"` | `"Riya Sharma"` |
| `"phone"` | `"98765-43210"` |
| `"city"` | `"Pune"` |
| `"age"` | `24` |

How it works:

- `len()` returns the number of key-value pairs, here `4`.
- The comma after the last pair (`24,`) is called a trailing comma. It is optional, but it makes adding a new line later cleaner.
- Since Python 3.7, a dictionary keeps its pairs in **insertion order**: the order in which they were added.

---

## 2. Looking Up Values

Retrieving a value by its key is called a **lookup**. You write the key in square brackets after the dictionary name:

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

The `get()` method looks up a key but does not raise an error when the key is missing. Instead, it returns `None`, or a **default value** that you supply as the second argument:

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

When the key exists, as `"city"` does, `get()` returns the stored value and ignores the default.

Which one to use:

| Situation | Use |
|---|---|
| The key must exist; a missing key means a real bug | `contact["name"]` |
| The key might be missing, and that is acceptable | `contact.get("email", "default")` |

Real data from forms, files and APIs often has missing fields. `get()` with a sensible default prevents many crashes.

---

## 3. Adding, Updating and Deleting

A dictionary is mutable: you can change it after it is created.

![The contact dictionary after the changes: email is a new key that was added, city was updated from Pune to Mumbai, and the phone and age pairs were deleted with pop() and del.](images/dict-changes.svg)

```python
contact = {
    "name": "Riya Sharma",
    "phone": "98765-43210",
    "city": "Pune",
    "age": 24,
}

contact["email"] = "riya@mail.com"   # key does not exist: adds a new pair
contact["city"] = "Mumbai"           # key exists: updates the value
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

How it works:

| Code | Effect |
|---|---|
| `d[key] = value` | adds the pair if the key is new; replaces the value if the key exists |
| `del d[key]` | the `del` statement removes the pair; raises `KeyError` if the key is missing |
| `d.pop(key)` | removes the pair and **returns** the removed value |
| `d.update(other_dict)` | adds or updates several pairs at once |

The `update()` method merges another dictionary into this one:

```python
contact.update({"city": "Delhi", "job": "AI Engineer"})
print(contact)
```

Output:

```
{'name': 'Riya Sharma', 'city': 'Delhi', 'email': 'riya@mail.com', 'job': 'AI Engineer'}
```

`"city"` already existed, so its value was updated. `"job"` was new, so it was added at the end.

### Rules for keys

**Keys must be unique.** If the same key appears twice, the later value replaces the earlier one:

```python
print({"a": 1, "a": 2})
```

Output:

```
{'a': 2}
```

**Keys must be hashable.** A **hashable** object is one whose value can never change. Python converts each key into a fixed number called a hash and uses that number to jump directly to the stored value. This is why a dictionary lookup is fast, even with millions of keys. If a key could change after it was stored, its hash would no longer match and the value could never be found again.

- Hashable (allowed as keys): `str`, `int`, `float`, `bool`, and tuples that contain only hashable items.
- Not hashable (not allowed as keys): `list`, `dict`, `set`, because they are mutable.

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

Python 3.14 and newer word this message slightly differently (`cannot use 'list' as a dict key (unhashable type: 'list')`), but it always contains `unhashable type: 'list'`.

**Values have no restrictions.** A value can be any object, including a list or another dictionary: `"skills": ["python", "sql"]`.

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

A **membership test** with `in` on a dictionary checks the **keys**, not the values. `20` is a value, not a key, so `20 in prices` is `False`. To search the values, test against `prices.values()`.

### View objects: `keys()`, `values()` and `items()`

These three methods return **view objects**: live, read-only windows onto the dictionary. If the dictionary changes, the view reflects the change.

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

`items()` produces each pair as a tuple `(key, value)`.

### Three ways to iterate over a dictionary

**1. Over the keys** (the default when you loop over a dict directly):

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

**3. Over the key-value pairs.** This is the most common form:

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

Each pair is a tuple, and `for item, price in ...` unpacks it into two variables. This is the same tuple unpacking you learned on Day 5.

View objects work with built-in functions such as `sum()` and `list()`:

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

A frequent task is counting how many times each item appears. The dictionary maps each item to its count.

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

How `counts[word] = counts.get(word, 0) + 1` works:

| Step | `word` | `counts.get(word, 0)` | Stored value |
|---|---|---|---|
| 1 | `chai` | `0` (not in dict yet) | `counts["chai"] = 1` |
| 2 | `coffee` | `0` | `counts["coffee"] = 1` |
| 3 | `chai` | `1` | `counts["chai"] = 2` |
| 4 | `tea` | `0` | `counts["tea"] = 1` |
| 5 | `chai` | `2` | `counts["chai"] = 3` |
| 6 | `coffee` | `1` | `counts["coffee"] = 2` |

The default value `0` handles the first occurrence of each word, so no separate `if` check is needed.

Real-world use: video platforms count views per video, social networks count hashtags to find trends, and in natural language processing (NLP) a text is often represented by the counts of its words. This representation is called a bag of words.

### Finding the most frequent item with a key function

```python
top = max(counts, key=counts.get)
print(f"Most popular: {top} ({counts[top]} times)")
```

Output:

```
Most popular: chai (3 times)
```

How it works:

- `max(counts)` alone iterates over the keys and compares them alphabetically. It would return `tea`.
- The `key=` argument takes a **key function** (you met one on Day 5). Python calls this function on each item and compares the results instead of the items themselves.
- `counts.get` is written **without** parentheses. You are passing the method itself, not calling it. `max()` calls `counts.get("chai")`, `counts.get("coffee")` and `counts.get("tea")`, gets `3`, `2` and `1`, and returns the key with the largest result.

---

## 6. Nested Data Structures

A **nested data structure** is a collection that contains other collections. The most common form in real data is a **list of dictionaries**: one dictionary per record.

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

How it works:

- The loop variable `order` refers to one dictionary on each iteration.
- `"Delivered" if order["delivered"] else "On the way"` is a conditional expression (Day 3): it evaluates to the first value when the condition is true and to the second value otherwise.
- Inside the f-string, the keys use single quotes (`order['id']`) because the f-string itself uses double quotes. Before Python 3.12, reusing the same quote type inside an f-string was a `SyntaxError`. Newer versions allow it, but alternating quote types remains the clearer and more portable style.

### Dictionaries inside dictionaries: reading an API response

An **API** (Application Programming Interface) is a way for one program to request data from another. A weather app requests the forecast from a weather service; your Python code will request answers from an AI model. The service replies with structured data.

![The response dictionary holds model, content and usage. content is a list whose item [0] is a dictionary with type and text. usage is a dictionary with input_tokens 12 and output_tokens 8. response["content"][0]["text"] goes step by step: ["content"] gives the list, [0] gives the first dictionary, and ["text"] gives the string Hello. How can I help you today?](images/api-response-path.svg)

This is a simplified version of the response an AI model API returns:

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

Read a chained lookup from left to right. Each step returns an object, and the next step is applied to that object:

| Expression | Result |
|---|---|
| `response["content"]` | a list containing one dict |
| `response["content"][0]` | the first dict in that list |
| `response["content"][0]["text"]` | the string stored under `"text"` |

On Day 15 you will request data from real APIs and read the responses in exactly this way.

### JSON

![raw is one string of JSON text. json.loads(raw) parses it into a Python dictionary: city is Pune, temp_c is 29.5, is_raining is False and alerts is None. The JSON false became the Python False and null became None. data["temp_c"] gives 29.5.](images/json-loads.svg)

**JSON** (JavaScript Object Notation) is a text format for exchanging data between programs. Almost every web API sends and receives JSON. Its structure maps directly to Python types:

| JSON | Python |
|---|---|
| object `{"key": value}` | `dict` |
| array `[1, 2, 3]` | `list` |
| string `"text"` | `str` |
| number `42`, `29.5` | `int`, `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

JSON arrives as text. Python's built-in `json` module converts it into dictionaries and lists. A module is a file of ready-made Python code that you load with an `import` statement before using it. Modules and `import` are covered on Day 12; for now, note how the result is an ordinary dictionary:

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

`json.loads()` ("load string") **parses** the text: it reads the JSON and builds the matching Python objects. Once you can work with dictionaries and lists, you can work with data from almost any API.

---

## 7. Sets

A **set** is a mutable collection of **unique** items. It has two defining properties:

![tags is written with five items: python, ai, python, coding and ai. The second python and the second ai are duplicates and are dropped, so the set holds three items, python, ai and coding, and len(tags) is 3.](images/set-unique.svg)

- **No duplicates.** Adding an item that is already present has no effect.
- **Unordered.** Items have no fixed position, so there is no indexing and no slicing.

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

The duplicates were removed when the set was created. If you print a set of strings directly, the order of its items can differ from one run to the next. `sorted()` returns a list in a predictable order, which is useful for display.

Because a set is unordered, indexing raises an error:

```python
print(tags[0])
```

Output (last line of the error):

```
TypeError: 'set' object is not subscriptable
```

**Subscriptable** means "supports square-bracket access". Lists, tuples, strings and dictionaries are subscriptable; sets are not.

### Set literal versus empty set

A **set literal** uses curly braces with items and no colons: `{"python", "sql"}`. Empty curly braces, however, create an empty **dictionary**, not an empty set. To create an empty set, call `set()`:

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

Passing a list to `set()` creates a set of its unique items:

```python
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = set(emails)
print(len(unique))
```

Output:

```
2
```

This is the short way to solve Day 5, Exercise 5. The trade-off is that the original order is lost.

### Adding items and testing membership

```python
seen = set()
seen.add("riya")
seen.add("arjun")
seen.add("riya")        # already present, so nothing changes

print(len(seen))
print("riya" in seen)
```

Output:

```
2
True
```

Set items, like dictionary keys, must be hashable. Python stores them by hash, so a membership test on a set is very fast, even with millions of items. A membership test on a list must check items one by one, which is much slower for large lists.

To remove an item, use `remove(item)`, which raises a `KeyError` if the item is missing, or `discard(item)`, which does nothing if the item is missing.

### Set operations

Sets support the operations from mathematics, often drawn as overlapping circles (Venn diagrams).

![Two overlapping sets from the skill-gap example. my_skills holds python, sql, excel and git. job_needs holds python, sql, docker and fastapi. The shaded overlap, python and sql, is my_skills & job_needs. docker and fastapi, only in job_needs, are job_needs - my_skills. Both circles together are the union my_skills | job_needs.](images/sets-venn.svg)

| Operation | Operator | Method | Result |
|---|---|---|---|
| **Intersection** | `a & b` | `a.intersection(b)` | items in both `a` and `b` |
| **Union** | `a \| b` | `a.union(b)` | items in `a`, in `b`, or in both |
| **Difference** | `a - b` | `a.difference(b)` | items in `a` that are not in `b` |

Real-world example: a skill-gap checker that compares your skills with a job's requirements.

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

Job platforms use this exact logic to show messages such as "You have 4 of 8 required skills". Note that difference is not symmetric: `my_skills - job_needs` gives `{'excel', 'git'}`, the skills you have that the job does not ask for.

---

## 8. Choosing a Data Structure

![Four containers side by side. A list is an ordered series that can change. A tuple is a fixed record that cannot change. A dictionary looks values up by name. A set keeps unique items only.](images/choose-structure.svg)

| | List `[ ]` | Tuple `( )` | Dict `{k: v}` | Set `{ }` |
|---|---|---|---|---|
| Access items by | index | index | key | membership test only |
| Mutable | Yes | No | Yes | Yes |
| Duplicates allowed | Yes | Yes | No (keys); Yes (values) | No |
| Ordered | Yes | Yes | Yes (insertion order) | No |
| Typical use | playlist, cart items | GPS coordinates, fixed records | contact, user profile, JSON | unique visitors, tags |

A useful rule: use a list for an ordered series of similar items, a dictionary when each value has a name, and a set when only uniqueness and membership matter.

---

## 9. Combined Example: An Expense Analyzer

This program totals expenses per category. Real-world records look like this when exported from a banking or budgeting app.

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

1. The first loop is the counting pattern, except that it adds amounts instead of `1`. After it runs, `by_category` is `{'food': 830, 'travel': 290, 'fun': 199}`.
2. `sorted(by_category.items(), ...)` sorts the `(category, amount)` pairs.
3. `key=lambda pair: pair[1]` is a key function written as a lambda expression (Day 5): a small, unnamed function. It receives one pair and returns `pair[1]`, the amount. The pairs are therefore sorted by amount. Lambda expressions are covered fully on Day 9.
4. `reverse=True` sorts from largest to smallest.
5. `amount // 50` uses floor division to decide the bar length: one `#` per Rs. 50.
6. The format specifier `:.0%` multiplies the fraction by 100 and shows it as a percentage with no decimal places.

Combining records that share a category into one total per category is called **group-by aggregation**. In the pandas lessons (Days 20 and 21), the same operation takes a single line, and you will understand exactly what it does because you have now written it by hand.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `d["missing"]` | `KeyError: 'missing'` | the key does not exist | `d.get("missing", default)`, or check `if "missing" in d` first |
| `empty = {}` intended as a set | no error, but it is a `dict` | `{}` creates an empty dictionary | `empty = set()` |
| `20 in prices` to search values | no error, but returns `False` | `in` checks keys only | `20 in prices.values()` |
| `for k, v in d:` | `ValueError: too many values to unpack (expected 2)` | looping over a dict yields keys only, and Python tries to unpack each key string into two names | `for k, v in d.items():` |
| `{[1, 2]: "x"}` | `TypeError: unhashable type: 'list'` | a list is mutable, so it cannot be a key | use a tuple: `{(1, 2): "x"}` |
| `my_set[0]` | `TypeError: 'set' object is not subscriptable` | sets are unordered | convert first: `sorted(my_set)[0]` |
| `del d[k]` inside `for k in d:` | `RuntimeError: dictionary changed size during iteration` | the dict changed while being iterated | iterate over a copy: `for k in list(d):` |
| `my_set.remove(5)` when `5` is absent | `KeyError: 5` | `remove()` requires the item to exist | `my_set.discard(5)` |

---

## Summary

```python
d = {"k": "v"}                    # dictionary literal
d["k"]                            # lookup (KeyError if missing)
d.get("k", default)               # safe lookup with a default value
d["new"] = x                      # add or update a pair
del d["k"]                        # delete a pair
value = d.pop("k")                # delete a pair and return its value
d.update({"a": 1, "b": 2})        # add or update several pairs
"k" in d                          # membership test on keys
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

1. `{'a': 10, 'b': 2, 'c': 3}`. `"c"` is a new key, so it is added. `"a"` already exists, so its value is updated in place and keeps its position.
2. `d["x"]` raises a `KeyError`. `d.get("x")` returns `None`.
3. `2`. A set stores each item only once.
4. `data["messages"][0]["text"]`. The lookup returns the list, then the first dictionary, then the string.
5. An empty dictionary. An empty set is created with `set()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
