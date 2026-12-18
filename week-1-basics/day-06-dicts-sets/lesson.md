# Day 6 — Dictionaries & Sets 📇

> Lists find things by **position** (0, 1, 2…). But you don't find a friend in your contacts as "contact number 47" — you find them by **name**.
> Today you learn **dictionaries**, the most important data structure for AI work and APIs.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** dictionaries, keys and values, `.get()`, looping with `.items()`, nested data (JSON!), counting, sets  **🛠️ You'll build:** a contact book app

---

## 🔁 Warm-up (Days 1–5)

1. `nums = [4, 8, 15, 16]` — what's `nums[-1]` and `nums[1:3]`?
2. What's wrong with `b = a` if you want a copy of a list?
3. What does `"a,b,c".split(",")` give?

<details><summary>👀 Answers</summary>

1. `16` and `[8, 15]`
2. It's the same list with two names. Use `a.copy()`.
3. `['a', 'b', 'c']`
</details>

---

## 🧠 The Big Idea: Look Things Up by Name

A **dictionary** (`dict`) stores **key → value** pairs, like a real dictionary: word → meaning.

```python
contact = {
    "name": "Riya Sharma",
    "phone": "98765-43210",
    "city": "Pune",
    "age": 24,
}
```

```
      KEY          VALUE
  ┌─────────┬───────────────┐
  │ "name"  │ "Riya Sharma" │
  │ "phone" │ "98765-43210" │
  │ "city"  │ "Pune"        │
  │ "age"   │ 24            │
  └─────────┴───────────────┘
```

🌍 **Why this matters so much:** almost every API on the internet — weather, payments, and **every AI model's response** — sends data that looks *exactly* like a Python dictionary. It's called **JSON**. Master dicts → you can read the internet's data.

---

## 1. Getting Values

```python
print(contact["name"])     # Riya Sharma
print(contact["age"])      # 24
print(contact["email"])    # 💥 KeyError: 'email'
```

### The safe way: `.get()`

```python
print(contact.get("email"))                   # None  (no crash)
print(contact.get("email", "not added yet"))  # not added yet
```

> 🧠 Use `dict["key"]` when the key **must** be there. Use `.get("key", default)` when it **might not** be there. Real data is messy — `.get()` will save you many crashes.

---

## 2. Adding, Changing, Removing

```python
contact["email"] = "riya@mail.com"   # key doesn't exist → ADD it
contact["city"] = "Mumbai"           # key exists → CHANGE it
del contact["age"]                   # remove a key
phone = contact.pop("phone")         # remove AND get the value back

print(contact)
# {'name': 'Riya Sharma', 'city': 'Mumbai', 'email': 'riya@mail.com'}
```

```python
contact.update({"city": "Delhi", "job": "AI Engineer"})   # change/add many at once
```

### Rules for keys

| Rule | Example |
|---|---|
| Keys are **unique** — the same key twice keeps only the last value | `{"a": 1, "a": 2}` → `{'a': 2}` |
| Keys are usually **strings** (can also be numbers or tuples) | `"name"`, `101`, `(17, 78)` |
| Keys can't be lists | `{[1, 2]: "x"}` → `TypeError` |
| Values can be **anything** — even lists and other dicts | `"skills": ["python", "sql"]` |

---

## 3. Checking & Looping

```python
prices = {"chai": 20, "samosa": 15, "vada pav": 25}

print("chai" in prices)       # True   ← checks KEYS, not values
print(20 in prices)           # False
print(len(prices))            # 3
```

### Three ways to loop

```python
for item in prices:                    # 1. keys
    print(item)

for price in prices.values():          # 2. values
    print(price)

for item, price in prices.items():     # 3. both ⭐ (use this most)
    print(f"{item:<10} ₹{price}")
```

```
chai       ₹20
samosa     ₹15
vada pav   ₹25
```

```python
print(sum(prices.values()))   # 60  ← total of all prices
print(list(prices.keys()))    # ['chai', 'samosa', 'vada pav']
```

---

## 4. The Counting Pattern 🔢 (super common!)

**Question:** how many times does each word appear?

```python
text = "chai coffee chai tea chai coffee"
counts = {}

for word in text.split():
    counts[word] = counts.get(word, 0) + 1

print(counts)   # {'chai': 3, 'coffee': 2, 'tea': 1}
```

**How `counts.get(word, 0) + 1` works:**
- first time we see "chai" → not in dict → `.get` gives `0` → store `1`
- next time → `.get` gives `1` → store `2`
- …and so on

🌍 This is how YouTube counts views per video, how Twitter finds trending hashtags, and how AI turns text into word counts (a real technique in Natural Language Processing!).

### Who's the winner?

```python
top = max(counts, key=counts.get)
print(f"Most popular: {top} ({counts[top]} times)")   # Most popular: chai (3 times)
```

---

## 5. Nested Data: Lists of Dicts 🪆 (this is JSON!)

Real-world data is usually a **list of dictionaries**: one dict per item.

```python
orders = [
    {"id": 101, "food": "Biryani", "price": 320, "delivered": True},
    {"id": 102, "food": "Pizza",   "price": 450, "delivered": False},
    {"id": 103, "food": "Dosa",    "price": 120, "delivered": True},
]

total = 0
for order in orders:
    status = "✅" if order["delivered"] else "🛵 on the way"
    print(f"#{order['id']} {order['food']:<8} ₹{order['price']}  {status}")
    total += order["price"]

print(f"Total spent: ₹{total}")
```

```
#101 Biryani  ₹320  ✅
#102 Pizza    ₹450  🛵 on the way
#103 Dosa     ₹120  ✅
Total spent: ₹890
```

> ⚠️ Notice `order['id']` uses **single quotes** inside the f-string, because the f-string itself uses double quotes. Mixing them up = `SyntaxError` on older Python versions.

### Dicts inside dicts

```python
# 🤖 What a real AI API response looks like (simplified)
response = {
    "model": "claude-sonnet",
    "content": [{"type": "text", "text": "Hello! How can I help?"}],
    "usage": {"input_tokens": 12, "output_tokens": 8},
}

print(response["content"][0]["text"])        # Hello! How can I help?
print(response["usage"]["output_tokens"])    # 8
```

**Read it step by step:** `response["content"]` → a list → `[0]` → the first dict → `["text"]` → the string.
You just read an AI API response. In Month 3 you'll do this for real. 🔥

---

## 6. Sets: Unique Items Only 🎯

A **set** is like a bag that **never holds duplicates** and has **no order**.

```python
tags = {"python", "ai", "python", "coding", "ai"}
print(tags)          # {'python', 'ai', 'coding'}  (order may differ!)
print(len(tags))     # 3
```

### Remove duplicates from a list in one line

```python
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = set(emails)
print(len(unique))   # 2
```
(Remember Day 5, exercise 5? This is the shortcut — but it **loses the order**.)

### Adding & checking

```python
seen = set()          # ⚠️ empty set = set(), NOT {} (that's an empty dict!)
seen.add("riya")
seen.add("arjun")
seen.add("riya")      # ignored, already there
print("riya" in seen) # True — and super fast, even with millions of items
```

### Set math (Venn diagrams! ⭕⭕)

```python
my_skills = {"python", "sql", "excel", "git"}
job_needs = {"python", "sql", "docker", "fastapi"}

print(my_skills & job_needs)   # {'python', 'sql'}           ← have AND need (intersection)
print(job_needs - my_skills)   # {'docker', 'fastapi'}       ← need but DON'T have
print(my_skills | job_needs)   # all 6 skills together       ← union
```

🌍 You just built a mini **job-skill gap checker**. LinkedIn does this with "You have 4 of 8 skills".

---

## 7. Which One Do I Use? 🤔

| | List `[ ]` | Tuple `( )` | Dict `{k: v}` | Set `{ }` |
|---|---|---|---|---|
| Find items by | position | position | **key** | — (only "is it in?") |
| Can change? | ✅ | ❌ | ✅ | ✅ |
| Duplicates? | ✅ | ✅ | keys ❌ | ❌ |
| Ordered? | ✅ | ✅ | ✅ | ❌ |
| Real world | playlist, cart | GPS location | contact, user profile, JSON | unique visitors, tags |

---

## 8. Putting It All Together: Expense Analyzer 💸

```python
expenses = [
    {"item": "Zomato", "category": "food", "amount": 450},
    {"item": "Uber", "category": "travel", "amount": 230},
    {"item": "Swiggy", "category": "food", "amount": 380},
    {"item": "Netflix", "category": "fun", "amount": 199},
    {"item": "Metro", "category": "travel", "amount": 60},
]

by_category = {}
for e in expenses:
    cat = e["category"]
    by_category[cat] = by_category.get(cat, 0) + e["amount"]

total = sum(by_category.values())
print("📊 Spending by category")
for cat, amt in sorted(by_category.items(), key=lambda pair: pair[1], reverse=True):
    bar = "█" * (amt // 50)
    print(f"{cat:<7} ₹{amt:>4}  {bar}  {amt / total:.0%}")
```

```
📊 Spending by category
food    ₹ 830  ████████████████  63%
travel  ₹ 290  █████  22%
fun     ₹ 199  ███  15%
```

That's a real **group-by** — the same thing pandas does on Day 21, just by hand. 💪

---

## ⚠️ Common Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| `d["missing"]` | `KeyError` | `d.get("missing", default)` or check `if "missing" in d` |
| `empty = {}` expecting a set | it's a **dict** | `empty = set()` |
| `if 20 in prices` to check values | `in` checks **keys** | `20 in prices.values()` |
| `for k, v in d:` | `ValueError` | `for k, v in d.items():` |
| Expecting a set to keep order | order is random | use a list if order matters |
| Using a list as a dict key | `TypeError` | use a tuple instead |
| Changing a dict's size while looping over it | `RuntimeError` | loop over `list(d)` instead |

---

## 📌 Cheat Sheet

```python
d = {"k": "v"}
d["k"]                     # get (KeyError if missing)
d.get("k", default)        # safe get
d["new"] = x               # add / change
del d["k"]   d.pop("k")    # remove
d.update({...})            # add/change many
"k" in d                   # check KEY
d.keys() d.values() d.items()
for k, v in d.items():
counts[x] = counts.get(x, 0) + 1     # counting pattern
data["a"][0]["b"]          # dig into nested data

s = set()   s = {1, 2}
s.add(x)   s.remove(x)   x in s
a & b   a | b   a - b      # both, all, only-in-a
set(my_list)               # remove duplicates
```

---

## ✅ Quiz

**1.** What does this print?
```python
d = {"a": 1, "b": 2}
d["c"] = 3
d["a"] = 10
print(d)
```

**2.** What's the difference between `d["x"]` and `d.get("x")` when `"x"` isn't there?

**3.** What's `len({"apple", "mango", "apple"})`?

**4.** How do you get `"Hi!"` out of this?
```python
data = {"messages": [{"text": "Hi!"}, {"text": "Bye"}]}
```

**5.** `{}` — is it an empty set or an empty dict?

<details>
<summary>👀 Answers</summary>

1. `{'a': 10, 'b': 2, 'c': 3}`
2. `d["x"]` crashes with `KeyError`. `d.get("x")` returns `None`.
3. `2` — sets drop duplicates
4. `data["messages"][0]["text"]`
5. An empty **dict**. An empty set is `set()`.

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
