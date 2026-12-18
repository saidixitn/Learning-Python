# Day 5 — Lists & Tuples 📋

> So far, one variable = one value. But your Spotify playlist has 200 songs. You won't make 200 variables!
> Today you learn to store **many values in one variable**.

**⏱️ Time:** ~3 hours  **🎯 You'll learn:** lists, indexing, slicing, adding/removing items, sorting, looping, `enumerate`, tuples, unpacking  **🛠️ You'll build:** a shopping list app

---

## 🔁 Warm-up (Days 1–4)

1. What does `range(1, 4)` give?
2. Where should `total = 0` go — inside or before the loop?
3. What does `break` do?

<details><summary>👀 Answers</summary>

1. `1, 2, 3`
2. Before the loop
3. Stops the loop immediately
</details>

---

## 🧠 The Big Idea: A List Is a Row of Boxes

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu", "Blinding Lights"]
```

Think of a **train** 🚂: one train (the list), many coaches (items), each coach has a **number**.

```
 index:      0            1              2                3
        ┌──────────┬────────────┬──────────────┬─────────────────┐
        │ Kesariya │  Believer  │ Naatu Naatu  │ Blinding Lights │
        └──────────┴────────────┴──────────────┴─────────────────┘
 neg:       -4           -3             -2               -1
```

Lists are **everywhere**: your cart items, your WhatsApp chats, your Instagram feed, the rows of a spreadsheet, and the data you'll feed to AI models.

```python
scores = [87, 45, 92, 60]
mixed = ["Riya", 24, True, 5.9]   # can mix types (but usually you don't)
empty = []                        # an empty list, ready to fill
```

---

## 1. Getting Items: Indexing

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu", "Blinding Lights"]

print(playlist[0])    # Kesariya        ← first item is index 0!
print(playlist[2])    # Naatu Naatu
print(playlist[-1])   # Blinding Lights ← -1 = last item
print(playlist[-2])   # Naatu Naatu     ← second from the end
print(len(playlist))  # 4
```

> 🧠 **Why start at 0?** Think of the index as "how many steps from the start". The first item is 0 steps away.

```python
print(playlist[10])   # 💥 IndexError: list index out of range
```

### Changing an item

```python
playlist[1] = "Thunder"   # replace "Believer"
print(playlist)
# ['Kesariya', 'Thunder', 'Naatu Naatu', 'Blinding Lights']
```

### Strings have indexes too!

```python
name = "PYTHON"
print(name[0])    # P
print(name[-1])   # N
```
(But you **can't** change a string's letters: `name[0] = "J"` → error. Strings are frozen.)

---

## 2. Slicing: Getting a Piece ✂️

`list[start:stop]` → from `start`, stop **before** `stop` (same rule as `range`!)

```python
nums = [10, 20, 30, 40, 50, 60]

print(nums[1:4])    # [20, 30, 40]
print(nums[:3])     # [10, 20, 30]      ← from the start
print(nums[3:])     # [40, 50, 60]      ← to the end
print(nums[-2:])    # [50, 60]          ← last 2
print(nums[::2])    # [10, 30, 50]      ← every 2nd item
print(nums[::-1])   # [60, 50, 40, 30, 20, 10]  ← reversed! 🔄
```

🌍 **Real world:** "Show the **top 3** results" = `results[:3]`. "Last 5 messages" = `messages[-5:]`.

Works on strings too:
```python
word = "racecar"
print(word[::-1])                 # racecar
print(word == word[::-1])         # True → it's a palindrome!
```

---

## 3. Adding & Removing Items

```python
cart = ["milk", "bread"]

cart.append("eggs")          # add to the END   → ['milk', 'bread', 'eggs']
cart.insert(0, "coffee")     # add at index 0   → ['coffee', 'milk', 'bread', 'eggs']
cart.extend(["jam", "rice"]) # add many         → [..., 'jam', 'rice']

cart.remove("bread")         # remove by VALUE (first match)
last = cart.pop()            # remove & return the LAST item → 'rice'
first = cart.pop(0)          # remove & return index 0       → 'coffee'
print(cart)                  # ['milk', 'eggs', 'jam']
```

| Method | Does | Real world |
|---|---|---|
| `.append(x)` | add to the end | add to cart |
| `.insert(i, x)` | add at position | pin a chat to the top |
| `.remove(x)` | remove by value | remove "bread" from cart |
| `.pop()` | remove last & give it back | undo the last action |
| `.pop(i)` | remove at index & give it back | serve the first person in a queue |
| `.clear()` | empty the list | empty cart |

> ⚠️ `cart.remove("pizza")` when there's no pizza → `ValueError`. Check first: `if "pizza" in cart:`

---

## 4. Useful Tools for Lists 🧰

```python
scores = [72, 95, 58, 88, 95]

print(len(scores))      # 5
print(sum(scores))      # 408
print(max(scores))      # 95
print(min(scores))      # 58
print(sum(scores) / len(scores))   # 81.6  ← average!

print(95 in scores)            # True
print(scores.count(95))        # 2
print(scores.index(88))        # 3  ← position of the first 88
```

### Sorting

```python
scores.sort()                    # changes the list itself
print(scores)                    # [58, 72, 88, 95, 95]

scores.sort(reverse=True)        # biggest first
print(scores)                    # [95, 95, 88, 72, 58]

names = ["zara", "arjun", "meera"]
new = sorted(names)              # makes a NEW sorted list, original unchanged
print(new)                       # ['arjun', 'meera', 'zara']
print(names)                     # ['zara', 'arjun', 'meera']
```

| | `list.sort()` | `sorted(list)` |
|---|---|---|
| Changes original? | ✅ yes | ❌ no |
| Returns | `None` | a new list |

> ⚠️ Trap: `scores = scores.sort()` → now `scores` is `None`! `.sort()` returns nothing.

### Strings ↔ lists (super useful)

```python
sentence = "learn python every day"
words = sentence.split()           # ['learn', 'python', 'every', 'day']
print(len(words))                  # 4 words

tags = ["python", "ai", "coding"]
print(" #".join(tags))             # python #ai #coding
print(", ".join(tags))             # python, ai, coding
```

---

## 5. Looping Over Lists 🔁

```python
playlist = ["Kesariya", "Believer", "Naatu Naatu"]

for song in playlist:
    print(f"🎵 Now playing: {song}")
```

### Need the position too? Use `enumerate()`

```python
for i, song in enumerate(playlist, start=1):
    print(f"{i}. {song}")
```
```
1. Kesariya
2. Believer
3. Naatu Naatu
```

### Build a new list from an old one (filter pattern)

```python
prices = [499, 1299, 199, 2499, 799]
under_1000 = []
for p in prices:
    if p < 1000:
        under_1000.append(p)
print(under_1000)    # [499, 199, 799]
```

🌍 This is exactly what happens when you tap **"Price: under ₹1000"** on Amazon or Flipkart.

---

## 6. ⚠️ The Copy Trap (very important!)

```python
a = [1, 2, 3]
b = a            # NOT a copy! b and a are the SAME list
b.append(4)
print(a)         # [1, 2, 3, 4]  😱 a changed too!
```

`b = a` gives the **same list a second name** — like two people sharing one Google Doc.

To get a real, separate copy:
```python
b = a.copy()     # or b = a[:]
```

> 🧠 On Day 1, numbers didn't behave like this. Lists are different because they can be **changed** (they're "mutable"). Remember this — it causes real bugs in real jobs.

---

## 7. Lists Inside Lists (tables!)

```python
# A tiny spreadsheet: [name, marks]
students = [
    ["Riya", 91],
    ["Arjun", 78],
    ["Sana", 85],
]

print(students[1])      # ['Arjun', 78]
print(students[1][0])   # Arjun   ← row 1, column 0

for row in students:
    print(f"{row[0]} scored {row[1]}")
```

🌍 Every Excel sheet, every CSV file, and every AI dataset is basically this: a list of rows.

---

## 8. Tuples: Lists That Can't Change 🔒

A **tuple** uses round brackets `( )` and **can't be changed** after it's made.

```python
location = (17.385, 78.486)      # latitude, longitude of Hyderabad
rgb = (255, 87, 51)              # a colour

print(location[0])               # 17.385
location[0] = 20                 # 💥 TypeError: 'tuple' object does not support item assignment
```

**When to use a tuple instead of a list?**

| Use a list `[ ]` when… | Use a tuple `( )` when… |
|---|---|
| data will **change** (cart, playlist) | data should **never change** (coordinates, date of birth, RGB) |
| | you want to protect it from accidental edits |

### Unpacking: open the box in one line 🎁

```python
lat, lon = (17.385, 78.486)
print(lat)    # 17.385

name, age, city = ["Riya", 24, "Pune"]   # works with lists too

# The famous Python swap (remember Day 1, exercise 7? 😉)
a, b = 1, 2
a, b = b, a
print(a, b)   # 2 1
```

---

## 9. Putting It All Together: IPL Leaderboard 🏏

```python
runs = [("Kohli", 741), ("Gill", 890), ("Rohit", 512), ("Pant", 620)]

# sort by runs (item [1]), biggest first
leaderboard = sorted(runs, key=lambda player: player[1], reverse=True)

print("🏆 ORANGE CAP RACE")
for rank, (name, score) in enumerate(leaderboard, start=1):
    medal = "🥇" if rank == 1 else "  "
    print(f"{medal} {rank}. {name:<6} {score:>4} runs")
```

```
🏆 ORANGE CAP RACE
🥇 1. Gill    890 runs
   2. Kohli   741 runs
   3. Pant    620 runs
   4. Rohit   512 runs
```

> 👀 Two new things here you'll learn properly later:
> `key=lambda player: player[1]` = "sort by the 2nd item" (Day 9), and `"🥇" if rank == 1 else "  "` = a one-line if/else.
> `{name:<6}` = left-align in 6 spaces, `{score:>4}` = right-align in 4 spaces.

---

## ⚠️ Common Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| `my_list[len(my_list)]` | `IndexError` (last index is `len - 1`) | use `my_list[-1]` |
| `x = x.sort()` | `x` becomes `None` | just `x.sort()` or `x = sorted(x)` |
| `b = a` to copy a list | both change together | `b = a.copy()` |
| `.remove()` an item not in the list | `ValueError` | check with `in` first |
| `cart.append("a", "b")` | `TypeError` (append takes 1) | `cart.extend(["a", "b"])` |
| Removing items while looping over the same list | skips items 🐛 | loop over a copy, or build a new list |

---

## 📌 Cheat Sheet

```python
lst = [a, b, c]
lst[0]   lst[-1]          # first, last
lst[1:3]  lst[:3]  lst[::-1]   # slices
len() sum() max() min()
x in lst                  # True/False
.append(x) .insert(i, x) .extend([..])
.remove(x) .pop() .pop(i) .clear()
.sort()  .sort(reverse=True)   sorted(lst)
.count(x)  .index(x)  .copy()
"a b c".split()     " ".join(lst)
for item in lst:
for i, item in enumerate(lst, start=1):
t = (1, 2)          # tuple, can't change
a, b = b, a         # unpack / swap
```

---

## ✅ Quiz

**1.** `nums = [5, 10, 15, 20, 25]` — what is `nums[1:3]`? And `nums[-1]`?

**2.** What does this print?
```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

**3.** What's the difference between `.sort()` and `sorted()`?

**4.** What does `"I love chai".split()` give?

**5.** Why can't you do `point[0] = 5` when `point = (3, 4)`?

<details>
<summary>👀 Answers</summary>

1. `[10, 15]` and `25`
2. `[1, 2, 3]` — `b` is the same list, not a copy
3. `.sort()` changes the original and returns `None`. `sorted()` returns a new list and keeps the original.
4. `['I', 'love', 'chai']`
5. It's a tuple. Tuples can't be changed.

</details>

**Score 4+?** 🎉 Go to → [practice.md](practice.md)
