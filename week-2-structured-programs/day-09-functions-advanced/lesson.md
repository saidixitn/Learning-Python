# Day 9: Advanced Function Arguments and Comprehensions

Day 8 covered the basics of functions. Today you make functions more flexible. You will accept any number of arguments, require some arguments to be named, and avoid a common bug with default values. You will also pass functions around like any other value, and build lists, dictionaries and sets in one readable line with comprehensions.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Accept any number of arguments with `*args` and `**kwargs`
- Spread a list or dictionary into separate arguments with `*` and `**`
- Make parameters keyword-only or positional-only
- Avoid the mutable default argument bug
- Use the LEGB rule to tell which variable a name refers to
- Use `global` and `nonlocal`, and explain why `global` is best avoided
- Store functions in variables and dictionaries, and pass them to other functions
- Sort and rank data with `sorted()`, `min()` and `max()` and a key function
- Use `map()`, `filter()` and `zip()`
- Write list, dictionary and set comprehensions
- Decide when a plain loop is clearer than a comprehension

## Key Terms

Terms from earlier days used today: lambda expression and key function (Days 5 and 6), packing and unpacking (Day 5), iterable (Day 4), parameter, default value, scope, local and global variable (Day 8).

| Term | Meaning | Example |
|---|---|---|
| **`*args`** | A parameter that collects extra positional arguments into a tuple | `def total(*prices):` |
| **`**kwargs`** | A parameter that collects extra keyword arguments into a dictionary | `def profile(name, **details):` |
| **Argument unpacking** | Using `*` or `**` in a call to spread a sequence or dictionary into separate arguments | `area(*size)`, `area(**settings)` |
| **Keyword-only parameter** | A parameter after `*` or `*args`; it must be passed by name | `to` in `def transfer(amount, *, to):` |
| **Positional-only parameter** | A parameter before `/`; it must be passed by position | `n` in `def square(n, /):` |
| **Mutable default argument** | A list, dictionary or set used as a default value; one copy is shared by every call | `def add(item, cart=[]):` |
| **Identity operator (`is`)** | Tests whether two names refer to the same object | `if cart is None:` |
| **Nested function** | A function defined inside another function | `def inner():` inside `def outer():` |
| **Enclosing scope** | The outer function's variables, as seen from a nested function | `outer()`'s variables, seen from `inner()` |
| **Built-in scope** | The names Python provides automatically | `print`, `len`, `list` |
| **LEGB rule** | The order Python searches for a name: Local, Enclosing, Global, Built-in | |
| **Shadowing** | Hiding an outer name by using the same name in an inner scope | `list = [1, 2]` hides the built-in `list` |
| **`global` statement** | Lets a function reassign a global variable | `global counter` |
| **`nonlocal` statement** | Lets a nested function reassign a variable of the outer function | `nonlocal valid` |
| **First-class function** | A function used like any other value: stored, passed and returned | `operations = {"+": add}` |
| **Higher-order function** | A function that takes or returns another function | `sorted(..., key=...)`, `map()` |
| **Dispatch table** | A dictionary that maps keys to functions, instead of a long `if`/`elif` chain | `operations["+"](2, 3)` |
| **Stable sort** | A sort that keeps items with equal keys in their original order | tied scores keep their order |
| **`map()`** | Applies a function to every item | `map(int, ["1", "2"])` |
| **`filter()`** | Keeps the items for which a function returns a truthy value | `filter(is_valid, emails)` |
| **Lazy evaluation** | Producing values only when they are asked for | a `map` object does no work until you loop over it |
| **`zip()`** | Pairs up items from several iterables by position | `zip(names, scores)` |
| **Comprehension** | A short expression that builds a new collection from an iterable | `[n * 2 for n in nums]` |
| **List comprehension** | A comprehension in square brackets; builds a list | `[p for p in prices if p < 500]` |
| **Dict comprehension** | A comprehension in curly braces with `key: value`; builds a dictionary | `{name: len(name) for name in names}` |
| **Set comprehension** | A comprehension in curly braces without a colon; builds a set | `{email.split("@")[1] for email in emails}` |

## Recall

1. What does a function return if its body has no `return` statement?
2. In `def area(width, height):` and the call `area(4, 5)`, which are the parameters and which are the arguments?
3. What does `sorted(["kiwi", "fig", "banana"], key=len)` return?

<details>
<summary>Answers</summary>

1. `None` (Day 8).
2. `width` and `height` are parameters. `4` and `5` are arguments.
3. `['fig', 'kiwi', 'banana']`. With `key=len`, `sorted()` compares the lengths 4, 3 and 6 instead of the words (Day 5).

</details>

---

## 1. Any Number of Positional Arguments: `*args`

`print()` accepts any number of values: `print(a)`, `print(a, b)`, `print(a, b, c)`. You can write functions like this with a `*` before a parameter name.

![*prices packs the arguments into a tuple: total(120, 80) gives (120, 80), total(499) gives (499,) and total() gives an empty tuple. sum() then returns 200, 499 and 0.](images/star-args.svg)

```python
def total(*prices):
    print(prices)
    return sum(prices)


print(total(120, 80))
print(total(499))
print(total())
```

Output:

```
(120, 80)
200
(499,)
499
()
0
```

The `*` collects all the arguments into a tuple named `prices`. With no arguments, the tuple is empty and `sum(())` is `0`. The usual name is `*args`, but a clear name like `*prices` is better.

Regular parameters can come first. They are filled first, and `*` collects the rest:

```python
def log(level, *messages):
    for message in messages:
        print(f"[{level}] {message}")


log("INFO", "Server started", "Listening on port 8000")
log("ERROR", "Database not reachable")
```

Output:

```
[INFO] Server started
[INFO] Listening on port 8000
[ERROR] Database not reachable
```

---

## 2. Any Number of Keyword Arguments: `**kwargs`

A `**` before a parameter name collects all extra **keyword** arguments into a dictionary:

![Calling create_profile("Riya", city="Pune", role="Data Analyst", years=2): "Riya" goes to name, and the three keyword arguments are packed into the dict details with keys city, role and years.](images/kwargs-dict.svg)

```python
def create_profile(name, **details):
    print(f"Name: {name}")
    for key, value in details.items():
        print(f"  {key}: {value}")
    print(type(details))


create_profile("Riya", city="Pune", role="Data Analyst", years=2)
create_profile("Arjun")
```

Output:

```
Name: Riya
  city: Pune
  role: Data Analyst
  years: 2
<class 'dict'>
Name: Arjun
<class 'dict'>
```

Each keyword becomes a key in the dictionary. The usual name is `**kwargs` ("keyword arguments").

Example: a shop's search takes any mix of optional filters and adds them to the web address.

```python
def search_url(query, **filters):
    parts = [f"q={query}"]
    for key, value in filters.items():
        parts.append(f"{key}={value}")
    return "https://shop.example.com/search?" + "&".join(parts)


print(search_url("headphones"))
print(search_url("headphones", max_price=2000, sort="rating"))
```

Output:

```
https://shop.example.com/search?q=headphones
https://shop.example.com/search?q=headphones&max_price=2000&sort=rating
```

### The order of parameter kinds

When a function mixes parameter kinds, they must come in this order:

| Position | Kind | Example |
|---|---|---|
| 1 | regular parameters (required first, then those with defaults) | `query`, `page=1` |
| 2 | `*args` | `*tags` |
| 3 | keyword-only parameters (section 4) | `sort="rating"` |
| 4 | `**kwargs`, always last | `**filters` |

Wrong: putting `**kwargs` before anything else is a `SyntaxError`.

```python
def broken(**kwargs, *args):
    pass
```

Output (last line of the error):

```
SyntaxError: arguments cannot follow var-keyword argument
```

### When to use `*args` and `**kwargs`

Use them only when the number of values is truly open. The function's first line no longer shows what it accepts, and a typo such as `max_prise=2000` gives no error. When you know the options, list them as normal parameters.

---

## 3. Unpacking Arguments in a Call

`*` and `**` also work the other way round. In a **call**, `*` spreads a sequence into separate arguments, and `**` spreads a dictionary into keyword arguments.

![Argument unpacking in a call. With size = (4, 5), rectangle_area(*size) spreads the tuple so width = 4 and height = 5, and the result is 20: the same call as rectangle_area(4, 5). With settings = {"width": 3, "height": 7}, rectangle_area(**settings) matches each key to the parameter of the same name, so width = 3 and height = 7, and the result is 21.](images/unpack-call.svg)

```python
def rectangle_area(width, height):
    return width * height


size = (4, 5)
print(rectangle_area(*size))

settings = {"width": 3, "height": 7}
print(rectangle_area(**settings))

scores = [72, 95, 64]
print(*scores)
print(*scores, sep=" | ")
```

Output:

```
20
21
72 95 64
72 | 95 | 64
```

- `rectangle_area(*size)` is the same as `rectangle_area(4, 5)`.
- `rectangle_area(**settings)` is the same as `rectangle_area(width=3, height=7)`. The keys must match the parameter names.
- `print(*scores)` passes three separate values. `print(scores)` would print the list with its brackets.

| Where `*` appears | What it does | Example |
|---|---|---|
| in a definition | **collects** arguments into a tuple or dictionary | `def total(*prices):` |
| in a call | **spreads** a sequence or dictionary into arguments | `total(*cart_prices)` |

### Merging dictionaries

`**` inside a dictionary literal merges dictionaries. When a key is in both, the later value wins:

```python
defaults = {"theme": "light", "language": "en", "notifications": True}
user_choices = {"theme": "dark"}

config = {**defaults, **user_choices}
print(config)
```

Output:

```
{'theme': 'dark', 'language': 'en', 'notifications': True}
```

Apps use this to combine default settings with a user's choices. You will use it again on Day 27.

---

## 4. Keyword-Only and Positional-Only Parameters

![The parameter list def function(positional_only, /, normal, *, keyword_only): has three zones. Parameters before / can only be passed by position, parameters between / and * can be passed either way, and parameters after * must be passed by name. So square(4) gives 16 but square(n=4) raises TypeError, and transfer(500, to="Riya") works but transfer(500, "Riya") raises TypeError.](images/param-zones.svg)

### Keyword-only parameters

In the call `transfer(500, "Riya", True)`, a reader cannot tell what `True` means. A bare `*` in the parameter list fixes this. Every parameter after it must be passed by name:

```python
def transfer(amount, *, to, note=""):
    message = f"Sent Rs. {amount} to {to}"
    if note:
        message += f" ({note})"
    return message


print(transfer(500, to="Riya"))
print(transfer(1200, to="Arjun", note="rent share"))
print(transfer(500, "Riya"))  # wrong: to must be named
```

Output:

```
Sent Rs. 500 to Riya
Sent Rs. 1200 to Arjun (rent share)
TypeError: transfer() takes 1 positional argument but 2 were given
```

Here the `*` collects nothing. It only marks where the keyword-only parameters start. `to` has no default, so every call must pass it.

Python uses this too. In `sorted()`, `key` is keyword-only, so you must write `sorted(names, key=len)`, not `sorted(names, len)`.

### Positional-only parameters

The opposite marker is `/`. Parameters **before** it cannot be passed by name.

```python
def square(n, /):
    return n * n


print(square(4))
print(square(n=4))  # wrong: n cannot be named
```

Output:

```
16
TypeError: square() got some positional-only arguments passed as keyword arguments: 'n'
```

You will rarely write `/`, but you will see it in Python's documentation, for example `len(obj, /)`.

The full layout of a parameter list:

```
def function(positional_only, /, normal, *, keyword_only):
```

---

## 5. The Mutable Default Argument Bug

This is one of the most common bugs in Python code.

![With def add_to_cart(item, cart=[]), Python makes one default list when the def line runs. add_to_cart("rice"), add_to_cart("dal") and add_to_cart("ghee") all append to that same list, which grows to ['rice', 'dal', 'ghee']. The fix uses cart=None and creates cart = [] inside the body, so add_to_cart("rice") gives ['rice'] and add_to_cart("dal") gives ['dal'].](images/mutable-default.svg)

Wrong way:

```python
def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart


print(add_to_cart("rice"))
print(add_to_cart("dal"))
print(add_to_cart("ghee"))
```

Output:

```
['rice']
['rice', 'dal']
['rice', 'dal', 'ghee']
```

Each call should start with an empty cart, but the items pile up. The cause: **a default value is created once, when the `def` line runs, not on every call.** Every call shares that one list.

Python keeps a function's defaults in `__defaults__`. Print it to see the shared list:

```python
print(add_to_cart.__defaults__)
```

Output:

```
(['rice', 'dal', 'ghee'],)
```

Right way: use `None` as the default and create the list inside the body.

```python
def add_to_cart(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print(add_to_cart("rice"))
print(add_to_cart("dal"))
```

Output:

```
['rice']
['dal']
```

Now each call gets a new list. `is` is the **identity operator**: it checks whether two names refer to the same object. Always test for `None` with `is None`.

Rule: never use a list, dictionary or set as a default value. Use `None`, and create the list inside the function.

---

## 6. Scope in Depth: The LEGB Rule

![The LEGB rule. Python looks for a name in four nested scopes, from the inside out: Local, then Enclosing, then Global, then Built-in.](images/legb.svg)

### Nested functions and the enclosing scope

A **nested function** is defined inside another function. It can read the outer function's variables:

```python
def make_report(amounts):
    currency = "Rs."

    def format_amount(amount):
        return f"{currency} {amount:,}"

    for amount in amounts:
        print(format_amount(amount))


make_report([1200, 45000, 980])
```

Output:

```
Rs. 1,200
Rs. 45,000
Rs. 980
```

`currency` is neither local nor global. It is in the **enclosing scope**: the outer function's scope.

### The four scopes

To find a name, Python searches four scopes in this order and uses the first match. This is the **LEGB rule**.

| Letter | Scope | Contains |
|---|---|---|
| L | Local | names assigned in the current function, including parameters |
| E | Enclosing | names in the functions that contain the current one |
| G | Global | names assigned at the top level of the file |
| B | Built-in | names Python provides: `print`, `len`, `max`, `list` and so on |

If no scope has the name, Python raises `NameError`.

```python
place = "global"


def outer():
    place = "enclosing"

    def inner():
        place = "local"
        print(place)

    inner()
    print(place)


outer()
print(place)
print(len)
```

Output:

```
local
enclosing
global
<built-in function len>
```

Each `print(place)` finds the nearest `place`, searching outward.

### Shadowing built-in names

Reusing a name hides the same name in outer scopes. This is **shadowing**. Hiding a built-in function causes confusing errors.

Wrong way:

```python
list = ["rice", "dal"]
letters = list("abc")
```

Output (last line of the error):

```
TypeError: 'list' object is not callable
```

The name `list` now refers to your list, which hides the built-in `list()` function. Right way: delete the bad name and use a clear one instead.

```python
del list  # remove the bad name so the built-in works again

groceries = ["rice", "dal"]
letters = list("abc")
print(letters)
```

Output:

```
['a', 'b', 'c']
```

Never use these built-in names for your own variables: `list`, `dict`, `set`, `str`, `int`, `sum`, `min`, `max`, `len`, `input`, `type`, `id`. Use names such as `items`, `prices` or `total_amount`.

### The `global` statement

A function can reassign a global variable if it first declares it with **`global`**:

```python
counter = 0


def increment():
    global counter
    counter += 1


increment()
increment()
print(counter)
```

Output:

```
2
```

This works, but avoid it. When any function can change a variable, a wrong value is hard to trace, and the functions are hard to test. Instead, pass the value in and return the new value (Day 8).

### The `nonlocal` statement

**`nonlocal`** lets a nested function reassign a variable of the outer function:

```python
def count_valid(emails):
    valid = 0

    def check(email):
        nonlocal valid
        if "@" in email:
            valid += 1

    for email in emails:
        check(email)
    return valid


print(count_valid(["riya@example.com", "invalid", "arjun@work.in"]))
```

Output:

```
2
```

Without `nonlocal`, `valid += 1` would raise `UnboundLocalError`, as on Day 8. `nonlocal` is safer than `global`, because the variable stays inside one function.

---

## 7. Functions Are Objects

A function is an object, like a number or a list. You can store it in a variable or dictionary, and pass it to another function. This is what **first-class function** means.

![Functions are objects. The names add and operation both refer to the same function object, which returns a + b. The name subtract refers to a second function object, which returns a - b. The dictionary operations maps the key "+" to the add function and "-" to the subtract function. So operation(10, 4) gives 14 and operations["-"](10, 4) gives 6.](images/func-objects.svg)

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


operation = add
print(operation(10, 4))
print(operation.__name__)

operations = {"+": add, "-": subtract}
print(operations["-"](10, 4))
```

Output:

```
14
add
6
```

- `operation = add` gives the same function a second name. There are no parentheses, so nothing is called.
- Every function stores its name in `__name__`, so `operation.__name__` is `'add'`.
- `operations["-"]` gets the function stored under `"-"`, and `(10, 4)` calls it.

A dictionary that maps keys to functions is a **dispatch table**. It replaces a long `if`/`elif` chain: to add an operation, add one entry. Your Day 10 calculator can use this.

### Passing functions to functions

A **higher-order function** takes or returns a function. You have already used some: `sorted()`, `max()` and `min()` take a key function.

```python
def apply_to_all(func, values):
    results = []
    for value in values:
        results.append(func(value))
    return results


print(apply_to_all(abs, [-3, 5, -1]))
print(apply_to_all(str.upper, ["pune", "delhi"]))
```

Output:

```
[3, 5, 1]
['PUNE', 'DELHI']
```

`abs` removes a minus sign. `str.upper("pune")` is the same as `"pune".upper()`. Both are passed without parentheses, so `apply_to_all()` gets the function itself and calls it for each value.

---

## 8. Lambda Expressions

A lambda expression (Days 5 and 6) creates a small function without a name, in one line:

![The lambda expression lambda product: product[1] has the keyword lambda, the parameter product and the expression product[1], whose value is returned automatically. It works like def price_of(product): return product[1].](images/lambda-anatomy.svg)

```
lambda parameters: expression
```

These two functions do the same thing:

```python
def price_of(product):
    return product[1]


price_of_lambda = lambda product: product[1]  # for comparison only; see below

print(price_of(("Kettle", 1499)))
print(price_of_lambda(("Kettle", 1499)))
```

Output:

```
1499
1499
```

A lambda's body is one expression, and its value is returned automatically. It cannot contain `return`, assignments, loops or `if` statements.

Do not give a lambda a name, as in `price_of_lambda` above (PEP 8 advises against it). If a function needs a name, use `def`. Use a lambda only for a short function passed straight into another function:

```python
products = [("Kettle", 1499), ("Mixer", 3299), ("Toaster", 999)]

print(sorted(products, key=lambda product: product[1]))
print(max(products, key=lambda product: product[1]))
```

Output:

```
[('Toaster', 999), ('Kettle', 1499), ('Mixer', 3299)]
('Mixer', 3299)
```

---

## 9. Sorting and Ranking with Key Functions

Python cannot sort a list of dictionaries by itself. You need a key function:

![sorted(players, key=lambda player: player["score"], reverse=True) compares only the scores 88, 95, 88 and 72, giving Arjun 95, Riya 88, Meera 88, Kabir 72. Riya stays before Meera because equal keys keep their order.](images/sort-key.svg)

```python
players = [
    {"name": "Riya", "score": 88},
    {"name": "Arjun", "score": 95},
    {"name": "Meera", "score": 88},
    {"name": "Kabir", "score": 72},
]

print(sorted(players))  # wrong: no key function
```

Output (last line of the error):

```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

With a key function, `sorted()` compares the values it returns:

```python
by_score = sorted(players, key=lambda player: player["score"], reverse=True)
for player in by_score:
    print(f"{player['name']:<6} {player['score']}")
```

Output:

```
Arjun  95
Riya   88
Meera  88
Kabir  72
```

Riya and Meera both scored 88. Riya stays first because Riya came first in the original list. Python's sort is **stable**: items with equal keys keep their original order.

### Sorting by several criteria

To sort by score (highest first) and then by name (A to Z), return a tuple. Python compares tuples item by item, so the name is used only when the scores are equal.

```python
ranked = sorted(players, key=lambda player: (-player["score"], player["name"]))
for player in ranked:
    print(f"{player['name']:<6} {player['score']}")
```

Output:

```
Arjun  95
Meera  88
Riya   88
Kabir  72
```

The minus sign puts higher scores first, while names still sort A to Z. This trick works only for numbers.

### Finding the best item with `max()` and `min()`

```python
top = max(players, key=lambda player: player["score"])
print(top["name"])
```

Output:

```
Arjun
```

Reminder from Day 5: `sorted(items)` returns a new list, while `items.sort()` sorts in place and returns `None`. Both accept `key` and `reverse`.

---

## 10. `map()`, `filter()` and `zip()`

![map turns the texts "120", "80" and "45" into the numbers 120, 80 and 45; filter keeps only the emails that contain @; zip pairs names with scores into tuples like ("Riya", 88).](images/map-filter-zip.svg)

### `map()`

**`map(function, iterable)`** applies a function to every item:

```python
price_texts = ["120", "80", "45"]
prices = map(int, price_texts)

print(prices)
print(list(prices))
print(list(prices))
```

Output:

```
<map object at 0x000001F4A2B3C4D0>
[120, 80, 45]
[]
```

The address after `at` will be different on your computer.

`map()` returns a `map` object, not a list. It makes each value only when asked. This is **lazy evaluation**, and it saves memory on large data. A `map` object can be used only once, so the second `list(prices)` is empty (Day 17 explains why).

### `filter()`

**`filter(function, iterable)`** keeps the items for which the function returns a truthy value:

```python
emails = ["riya@example.com", "invalid", "arjun@work.in", ""]
valid = list(filter(lambda email: "@" in email, emails))
print(valid)
```

Output:

```
['riya@example.com', 'arjun@work.in']
```

### `zip()`

**`zip()`** pairs up items from several iterables by position. Each pair is a tuple:

```python
names = ["Riya", "Arjun", "Meera"]
scores = [88, 95, 72]

for name, score in zip(names, scores):
    print(f"{name}: {score}")

print(dict(zip(names, scores)))
```

Output:

```
Riya: 88
Arjun: 95
Meera: 72
{'Riya': 88, 'Arjun': 95, 'Meera': 72}
```

`zip()` is also lazy, and it stops at the end of the shortest iterable. `dict()` builds a dictionary from the pairs.

Comprehensions (next section) are usually clearer than `map()` and `filter()`. `map()` is still fine with a named function, as in `map(int, price_texts)`.

---

## 11. List Comprehensions

A **comprehension** builds a new collection from an iterable in one expression. The most common kind is the **list comprehension**.

![The list comprehension [round(price * 1.18) for price in prices] has three parts: the expression that goes into the new list, the name for each item, and the list the items come from. It turns [120, 80, 450, 999, 35] into [142, 94, 531, 1179, 41].](images/list-comp.svg)

A loop and the same result as a comprehension:

```python
prices = [120, 80, 450, 999, 35]

with_gst = []
for price in prices:
    with_gst.append(round(price * 1.18))
print(with_gst)

with_gst = [round(price * 1.18) for price in prices]
print(with_gst)
```

Output:

```
[142, 94, 531, 1179, 41]
[142, 94, 531, 1179, 41]
```

Read it as: "for each `price` in `prices`, compute `round(price * 1.18)`, and collect the results in a list". The general form is:

```
[expression for item in iterable]
```

### Filtering with `if`

An `if` at the end keeps only the items that pass a test:

```python
cheap = [price for price in prices if price < 200]
cheap_with_gst = [round(price * 1.18) for price in prices if price < 200]
print(cheap)
print(cheap_with_gst)
```

Output:

```
[120, 80, 35]
[142, 94, 41]
```

### Choosing a value with `if` and `else`

A conditional expression (Day 3) at the start chooses a value for **every** item. Note the different position:

```python
labels = ["budget" if price < 200 else "premium" for price in prices]
print(labels)
```

Output:

```
['budget', 'budget', 'premium', 'premium', 'budget']
```

| Form | Position of `if` | Effect | `else` |
|---|---|---|---|
| `[n for n in nums if test]` | after the `for` | **filters**: drops items | not allowed |
| `[a if test else b for n in nums]` | before the `for` | **chooses** a value for every item | required |

Writing `else` after a filtering `if`, as in `[n for n in nums if n > 0 else 0]`, raises `SyntaxError: invalid syntax`.

### Example: cleaning raw input

Data from forms and files is messy. A comprehension can clean and filter it in one step:

```python
raw_names = ["  riya sharma ", "ARJUN MEHTA", "", "meera iyer  ", "   "]
clean_names = [name.strip().title() for name in raw_names if name.strip()]
print(clean_names)
```

Output:

```
['Riya Sharma', 'Arjun Mehta', 'Meera Iyer']
```

A string of only spaces becomes `""` after `strip()`. An empty string is falsy, so `if name.strip()` drops it.

### Two `for` clauses

A comprehension can have two `for` clauses. They run in the same order as nested loops:

```python
orders = [["dosa", "coffee"], ["biryani"], ["idli", "vada", "coffee"]]
items = [item for order in orders for item in order]
print(items)
```

Output:

```
['dosa', 'coffee', 'biryani', 'idli', 'vada', 'coffee']
```

This turns a list of lists into one flat list.

### When to use a loop instead

Comprehensions are for **building a collection**. Use a normal loop when:

- the comprehension no longer fits easily on one line
- you need several statements per item, or a `try` statement (Day 10)
- you only want to do something, such as print, and do not need a new list. `[print(name) for name in names]` builds a useless list of `None` values.

If a comprehension is hard to read, write a loop.

---

## 12. Dictionary and Set Comprehensions

![Reading the dict comprehension {item: price * 0.9 for item, price in menu.items()}. item is the key, price * 0.9 is the value, and for item, price in menu.items() takes each pair from menu. It turns chai 20, samosa 15, thali 180 and lassi 60 into chai 18.0, samosa 13.5, thali 162.0 and lassi 54.0.](images/dict-comp.svg)

### Dictionary comprehensions

A **dict comprehension** uses curly braces and a `key: value` pair:

```
{key_expression: value_expression for item in iterable}
```

```python
menu = {"chai": 20, "samosa": 15, "thali": 180, "lassi": 60}

discounted = {item: price * 0.9 for item, price in menu.items()}
affordable = {item: price for item, price in menu.items() if price <= 60}
by_price = {price: item for item, price in menu.items()}

print(discounted)
print(affordable)
print(by_price)
```

Output:

```
{'chai': 18.0, 'samosa': 13.5, 'thali': 162.0, 'lassi': 54.0}
{'chai': 20, 'samosa': 15, 'lassi': 60}
{20: 'chai', 15: 'samosa', 180: 'thali', 60: 'lassi'}
```

`discounted` changes every value. `affordable` keeps only some pairs. `by_price` swaps keys and values; if two items had the same price, the later one would win, because keys are unique.

With `zip()`, a dict comprehension builds a dictionary from two lists:

```python
names = ["Riya", "Arjun", "Meera"]
scores = [88, 95, 72]
passed = {name: score for name, score in zip(names, scores) if score >= 75}
print(passed)
```

Output:

```
{'Riya': 88, 'Arjun': 95}
```

### Set comprehensions

A **set comprehension** uses curly braces without a colon. It gives a set of unique values:

```python
emails = ["riya@example.com", "arjun@work.in", "meera@example.com", "kabir@work.in"]
domains = {email.split("@")[1] for email in emails}
print(sorted(domains))
```

Output:

```
['example.com', 'work.in']
```

### There is no tuple comprehension

Parentheses do not make a tuple. They make a generator expression, a lazy object like a `map` object (Day 17):

```python
doubled = (n * 2 for n in [1, 2, 3])
print(doubled)
print(tuple(doubled))
```

Output:

```
<generator object <genexpr> at 0x000001F4A2B3C4D0>
(2, 4, 6)
```

| Brackets | Result |
|---|---|
| `[n for n in items]` | list |
| `{k: v for k, v in pairs}` | dictionary |
| `{n for n in items}` | set |
| `(n for n in items)` | generator object (Day 17) |

---

## 13. Combined Example: Job Listing Matcher

This program ranks job listings by how well they match a person's skills. It uses keyword-only parameters, a `None` default, comprehensions, set operations and a key function.

```python
jobs = [
    {"title": "Data Analyst", "city": "Pune", "salary": 600000,
     "skills": {"python", "sql", "excel"}},
    {"title": "ML Engineer", "city": "Bengaluru", "salary": 1400000,
     "skills": {"python", "pytorch", "docker"}},
    {"title": "AI Engineer", "city": "Hyderabad", "salary": 1600000,
     "skills": {"python", "fastapi", "llm"}},
    {"title": "Backend Developer", "city": "Pune", "salary": 900000,
     "skills": {"python", "fastapi", "sql"}},
    {"title": "BI Developer", "city": "Chennai", "salary": 700000,
     "skills": {"sql", "excel", "statistics"}},
]


def match_score(job, my_skills):
    """Return the fraction of the job's skills that the candidate has."""
    return len(job["skills"] & my_skills) / len(job["skills"])


def find_jobs(jobs, my_skills, *, min_salary=0, cities=None, top=3):
    """Return the best-matching jobs as (title, city, score) tuples."""
    candidates = [
        job for job in jobs
        if job["salary"] >= min_salary and (cities is None or job["city"] in cities)
    ]
    ranked = sorted(
        candidates, key=lambda job: match_score(job, my_skills), reverse=True
    )
    return [(job["title"], job["city"], match_score(job, my_skills)) for job in ranked[:top]]


my_skills = {"python", "sql", "fastapi"}

for title, city, score in find_jobs(jobs, my_skills, min_salary=650000):
    print(f"{title:<18} {city:<10} {score:.0%}")

print()
print(find_jobs(jobs, my_skills, cities={"Pune"}, top=5))

salary_lakh = {job["title"]: job["salary"] / 100000 for job in jobs}
print(salary_lakh)
print(sorted({skill for job in jobs for skill in job["skills"]}))
```

Output:

```
Backend Developer  Pune       100%
AI Engineer        Hyderabad  67%
ML Engineer        Bengaluru  33%

[('Backend Developer', 'Pune', 1.0), ('Data Analyst', 'Pune', 0.6666666666666666)]
{'Data Analyst': 6.0, 'ML Engineer': 14.0, 'AI Engineer': 16.0, 'Backend Developer': 9.0, 'BI Developer': 7.0}
['docker', 'excel', 'fastapi', 'llm', 'python', 'pytorch', 'sql', 'statistics']
```

How it works:

1. `match_score()` uses set intersection (Day 6): shared skills divided by the job's skills.
2. In `find_jobs()`, the options after `*` are keyword-only, and `cities=None` means "any city" (section 5).
3. The first comprehension filters the jobs. `sorted()` ranks them; the stable sort keeps ML Engineer before BI Developer (both 33%).
4. The last two lines use a dict comprehension (salary in lakh; 1 lakh is 100,000) and a set comprehension (every skill, once).
5. `{score:.0%}` shows a fraction as a percentage, so `0.6666666666666666` becomes `67%`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(**kwargs, *args):` | `SyntaxError: arguments cannot follow var-keyword argument` | `**kwargs` must be the last parameter | `def f(*args, **kwargs):` |
| `transfer(500, "Riya")` with `def transfer(amount, *, to):` | `TypeError: transfer() takes 1 positional argument but 2 were given` | `to` is keyword-only | `transfer(500, to="Riya")` |
| `transfer(500)` | `TypeError: transfer() missing 1 required keyword-only argument: 'to'` | a required keyword-only argument is missing | pass `to=...` |
| `square(n=4)` with `def square(n, /):` | `TypeError: square() got some positional-only arguments passed as keyword arguments: 'n'` | `n` is positional-only | `square(4)` |
| `def add(item, cart=[]):` | no error, but items pile up across calls | the default list is created once and shared | `cart=None`, then `if cart is None: cart = []` |
| `list = [...]`, later `list("abc")` | `TypeError: 'list' object is not callable` | a variable hides the built-in function | rename the variable |
| `count += 1` in a nested function | `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value` | assigning makes `count` local to the nested function | declare `nonlocal count`, or return the new value |
| `lambda n: return n * 2` | `SyntaxError: invalid syntax` | a lambda body is an expression, not a statement | `lambda n: n * 2` |
| `sorted(players)` for a list of dicts | `TypeError: '<' not supported between instances of 'dict' and 'dict'` | dictionaries cannot be compared | `sorted(players, key=lambda player: player["score"])` |
| `sorted(names, len)` | `TypeError: sorted expected 1 argument, got 2` | `key` is keyword-only | `sorted(names, key=len)` |
| `print(map(int, texts))` | no error, but prints `<map object at 0x...>` | `map()` is lazy | `list(map(int, texts))` |
| `[n for n in nums if n > 0 else 0]` | `SyntaxError: invalid syntax` | a filtering `if` cannot have `else` | `[n if n > 0 else 0 for n in nums]` |
| `f(**{"a": 1}, a=2)` | `TypeError: __main__.f() got multiple values for keyword argument 'a'` | the same keyword is passed twice | pass each keyword once |

---

## Summary

```python
def total(*prices):                    # extra positional arguments -> tuple
    return sum(prices)


def profile(name, **details):          # extra keyword arguments -> dict
    return details


def transfer(amount, *, to, note=""):  # parameters after * are keyword-only
    return f"Sent Rs. {amount} to {to}"


def square(n, /):                      # parameters before / are positional-only
    return n * n


numbers = [3, 9, 1]
print(*numbers)                        # * in a call spreads a sequence
options = {"amount": 500, "to": "Riya"}
transfer(**options)                    # ** in a call spreads a dictionary
config = {**{"theme": "light"}, **{"theme": "dark"}}   # merge; later keys win


def add_to_cart(item, cart=None):      # never use [] or {} as a default
    if cart is None:                   # use "is" to test for None
        cart = []
    cart.append(item)
    return cart

# LEGB: Local -> Enclosing -> Global -> Built-in
# global / nonlocal allow reassignment; avoid global

operations = {"+": lambda a, b: a + b}   # dispatch table: functions as values
operations["+"](2, 3)

players = [{"name": "Riya", "score": 88}]
sorted(players, key=lambda player: (-player["score"], player["name"]))
max(players, key=lambda player: player["score"])

list(map(int, ["1", "2"]))                         # apply a function to each item
list(filter(lambda text: "@" in text, ["a@b", "x"]))  # keep matching items
dict(zip(["a", "b"], [1, 2]))                      # pair items by position

nums = [1, 2, 3, 4]
[n * n for n in nums]                  # list comprehension
[n for n in nums if n % 2 == 0]        # with a filter
["even" if n % 2 == 0 else "odd" for n in nums]   # choose a value per item
{n: n * n for n in nums}               # dict comprehension
{n % 2 for n in nums}                  # set comprehension
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does `show(1, 2, 3)` return, and what is its type?

```python
def show(*args):
    return args
```

**2.** What does this code print?

```python
def collect(value, bucket=[]):
    bucket.append(value)
    return bucket


collect(1)
print(collect(2))
```

**3.** Rewrite this loop as one list comprehension, and give the result.

```python
squares = []
for n in range(1, 11):
    if n % 2 == 0:
        squares.append(n * n)
```

**4.** Given `def send(message, *, urgent=False):`, why does `send("Server down", True)` fail, and how should the call be written?

**5.** In what order does Python search the scopes for a name, and what goes wrong if you name a variable `sum`?

<details>
<summary>Answers</summary>

1. `(1, 2, 3)`, a tuple. `*args` packs the positional arguments into a tuple.
2. `[1, 2]`. The default list is created once, and both calls append to that same list.
3. `squares = [n * n for n in range(1, 11) if n % 2 == 0]`. The result is `[4, 16, 36, 64, 100]`.
4. `urgent` comes after `*`, so it must be passed by name. Write `send("Server down", urgent=True)`.
5. Local, Enclosing, Global, Built-in (LEGB). A variable named `sum` hides the built-in `sum()` function, so a later `sum(prices)` raises an error such as `TypeError: 'int' object is not callable`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
