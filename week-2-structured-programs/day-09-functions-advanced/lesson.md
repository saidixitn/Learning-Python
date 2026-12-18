# Day 9: Advanced Function Arguments and Comprehensions

Day 8 covered the core of functions: parameters, return values and scope. This lesson covers the features that make functions flexible and expressive. You will write functions that accept any number of arguments, force callers to name important options, and avoid a well-known bug involving default values. You will learn the complete rule Python uses to find a name, treat functions as values that can be stored and passed around, and build lists, dictionaries and sets in a single readable line with comprehensions. These features appear constantly in professional code. Machine learning code, for example, passes model settings as dictionaries with `**`, sorts results with key functions, and cleans text data with list comprehensions.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Accept any number of positional arguments with `*args` and any number of keyword arguments with `**kwargs`
- Unpack a sequence or a dictionary into separate arguments with `*` and `**` in a call
- Make parameters keyword-only or positional-only, and explain when each is useful
- Recognise and avoid the mutable default argument bug
- Apply the LEGB rule to predict which variable a name refers to
- Use `global` and `nonlocal`, and explain why professional code avoids `global`
- Store functions in variables and dictionaries, and pass them to other functions
- Sort and rank data with `sorted()`, `min()` and `max()` and a key function
- Use `map()`, `filter()` and `zip()`
- Write list, dictionary and set comprehensions, with and without conditions
- Decide when a plain loop is clearer than a comprehension

## Key Terms

Terms from earlier days used today: lambda expression and key function (Days 5 and 6), packing and unpacking (Day 5), iterable (Day 4), filter pattern (Day 5), parameter, default parameter value, scope, local variable and global variable (Day 8).

| Term | Meaning | Example |
|---|---|---|
| **`*args`** | A parameter that collects any number of extra positional arguments into a tuple | `def total(*prices):` |
| **`**kwargs`** | A parameter that collects any number of extra keyword arguments into a dictionary | `def profile(name, **details):` |
| **Argument unpacking** | Using `*` or `**` in a call to spread a sequence or a dictionary into separate arguments | `area(*size)`, `area(**settings)` |
| **Keyword-only parameter** | A parameter placed after `*` or `*args`; it can be passed only by keyword | `to` in `def transfer(amount, *, to):` |
| **Positional-only parameter** | A parameter placed before `/`; it can be passed only by position | `n` in `def square(n, /):` |
| **Mutable default argument** | A list, dictionary or set used as a default value; it is created once and shared by every call | `def add(item, cart=[]):` |
| **Identity operator (`is`)** | An operator that tests whether two names refer to the same object | `if cart is None:` |
| **Nested function** | A function defined inside another function | `def inner():` inside `def outer():` |
| **Enclosing scope** | The scope of an outer function, as seen from a function nested inside it | `outer()`'s variables, seen from `inner()` |
| **Built-in scope** | The scope that holds the names Python provides automatically | `print`, `len`, `list` |
| **LEGB rule** | The order in which Python searches for a name: Local, Enclosing, Global, Built-in | |
| **Shadowing** | Hiding a name from an outer scope by assigning the same name in an inner scope | `list = [1, 2]` hides the built-in `list` |
| **`global` statement** | A statement that makes a name inside a function refer to the global variable | `global counter` |
| **`nonlocal` statement** | A statement that makes a name inside a nested function refer to the enclosing function's variable | `nonlocal valid` |
| **First-class function** | A function treated as an ordinary object: stored in variables and collections, passed and returned | `operations = {"+": add}` |
| **Higher-order function** | A function that takes another function as an argument or returns one | `sorted(..., key=...)`, `map()` |
| **Dispatch table** | A dictionary that maps keys to functions, used instead of a long `if`/`elif` chain | `operations["+"](2, 3)` |
| **Stable sort** | A sort that keeps items with equal keys in their original order | ties in a leaderboard keep their order |
| **`map()`** | A built-in function that applies a function to every item of an iterable | `map(int, ["1", "2"])` |
| **`filter()`** | A built-in function that keeps only the items for which a function returns a truthy value | `filter(is_valid, emails)` |
| **Lazy evaluation** | Producing values only when they are requested, instead of all at once | a `map` object computes nothing until it is iterated |
| **`zip()`** | A built-in function that pairs up items from several iterables by position | `zip(names, scores)` |
| **Comprehension** | A compact expression that builds a new collection from an iterable | `[n * 2 for n in nums]` |
| **List comprehension** | A comprehension in square brackets that builds a list | `[p for p in prices if p < 500]` |
| **Dict comprehension** | A comprehension in curly braces with `key: value` that builds a dictionary | `{name: len(name) for name in names}` |
| **Set comprehension** | A comprehension in curly braces without a colon that builds a set | `{email.split("@")[1] for email in emails}` |

## Recall

1. What does a function return if its body has no `return` statement?
2. In `def area(width, height):` and the call `area(4, 5)`, which are the parameters and which are the arguments?
3. What does `sorted(["kiwi", "fig", "banana"], key=len)` return?

<details>
<summary>Answers</summary>

1. `None` (Day 8).
2. `width` and `height` are parameters. `4` and `5` are arguments.
3. `['fig', 'kiwi', 'banana']`. The key function `len` makes `sorted()` compare the lengths 4, 3 and 6 instead of the words (Day 5).

</details>

---

## 1. Any Number of Positional Arguments: `*args`

Some functions need to accept any number of values. `print()` is one: `print(a)`, `print(a, b)` and `print(a, b, c)` all work. You can write such functions with a parameter prefixed by `*`.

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

How it works:

- The `*` before `prices` tells Python to collect **all remaining positional arguments** into a tuple and bind that tuple to `prices`. This is packing (Day 5) performed by the function call.
- With no arguments, `prices` is an empty tuple, and `sum(())` is `0`.
- The conventional name is **`*args`** ("arguments"). A descriptive name such as `*prices` is clearer when the values have a specific meaning. Only the `*` is required.

A `*args` parameter can follow regular parameters. The regular parameters are filled first, and the rest are collected:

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

A parameter prefixed by `**` collects all extra **keyword** arguments into a dictionary:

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

Each keyword becomes a key (a string) and each value becomes the value stored under it. The conventional name is **`**kwargs`** ("keyword arguments").

Real-world example: a shopping site's search accepts any combination of optional filters and turns them into the query part of a web address.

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

On Day 15, the `requests` library builds addresses like this for you from a dictionary of parameters.

### The order of parameter kinds

When a function uses several kinds of parameters, they must appear in this order:

| Position | Kind | Example |
|---|---|---|
| 1 | regular parameters (required first, then those with defaults) | `query`, `page=1` |
| 2 | `*args` | `*tags` |
| 3 | keyword-only parameters (section 4) | `sort="rating"` |
| 4 | `**kwargs`, always last | `**filters` |

Placing `**kwargs` anywhere but last is a `SyntaxError`:

```python
def broken(**kwargs, *args):
    pass
```

Output (last line of the error):

```
SyntaxError: arguments cannot follow var-keyword argument
```

### When to use `*args` and `**kwargs`

They are the right tool when the number of values is genuinely open-ended, or when a function passes options on to another function without needing to know them. They have a cost: the signature no longer shows which arguments are accepted, and a misspelled keyword such as `max_prise=2000` is silently accepted. When the set of options is known, explicit parameters are better.

---

## 3. Unpacking Arguments in a Call

The `*` and `**` symbols also work in the opposite direction. In a **call**, `*` spreads a sequence into separate positional arguments, and `**` spreads a dictionary into separate keyword arguments. This is **argument unpacking**.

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

How it works:

- `rectangle_area(*size)` is the same call as `rectangle_area(4, 5)`.
- `rectangle_area(**settings)` is the same call as `rectangle_area(width=3, height=7)`. The dictionary keys must match the parameter names.
- `print(*scores)` passes three separate arguments, so `print()` separates them with spaces. `print(scores)` would print the list with its brackets.

| Where `*` appears | What it does | Example |
|---|---|---|
| in a definition | **collects** arguments into a tuple or dictionary | `def total(*prices):` |
| in a call | **spreads** a sequence or dictionary into arguments | `total(*cart_prices)` |

### Merging dictionaries

`**` can also be used inside a dictionary literal to merge dictionaries. When a key appears in both, the later value wins:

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

Real-world example: an app stores its default settings and the user's choices separately, and merges them when it starts. Machine learning code uses the same idea: a model's settings can be kept in a dictionary and passed with `**`, as in `Model(**params)`. You will use the merge pattern again on Day 27.

---

## 4. Keyword-Only and Positional-Only Parameters

![The parameter list def function(positional_only, /, normal, *, keyword_only): has three zones. Parameters before / can only be passed by position, parameters between / and * can be passed either way, and parameters after * must be passed by name. So square(4) gives 16 but square(n=4) raises TypeError, and transfer(500, to="Riya") works but transfer(500, "Riya") raises TypeError.](images/param-zones.svg)

### Keyword-only parameters

Consider the call `transfer(500, "Riya", True)`. A reader cannot tell what `True` means without opening the function definition. You can require that some arguments be passed by name. A bare `*` in the parameter list makes every parameter after it a **keyword-only parameter**:

```python
def transfer(amount, *, to, note=""):
    message = f"Sent Rs. {amount} to {to}"
    if note:
        message += f" ({note})"
    return message


print(transfer(500, to="Riya"))
print(transfer(1200, to="Arjun", note="rent share"))
print(transfer(500, "Riya"))
```

Output:

```
Sent Rs. 500 to Riya
Sent Rs. 1200 to Arjun (rent share)
TypeError: transfer() takes 1 positional argument but 2 were given
```

How it works:

- The `*` does not collect anything. It only marks the boundary: parameters after it must be named in the call.
- `to` has no default, so it is a required keyword-only parameter. Leaving it out raises `TypeError: transfer() missing 1 required keyword-only argument: 'to'`.
- Every call is now self-explanatory: `to="Riya"` cannot be confused with anything else.

Python's own functions use this. The `key` and `reverse` parameters of `sorted()` are keyword-only, which is why `sorted(names, len)` fails with `TypeError: sorted expected 1 argument, got 2` and you must write `sorted(names, key=len)`.

### Positional-only parameters

The opposite marker is `/`. Parameters **before** it are **positional-only parameters**: they cannot be passed by keyword.

```python
def square(n, /):
    return n * n


print(square(4))
print(square(n=4))
```

Output:

```
16
TypeError: square() got some positional-only arguments passed as keyword arguments: 'n'
```

Positional-only parameters are used when the parameter name has no meaning for the caller, so the author remains free to rename it later. You will see `/` in the documentation of many built-in functions, for example `len(obj, /)`. You will rarely need to write it yourself, but you must be able to read it.

The complete layout of a parameter list:

```
def function(positional_only, /, normal, *, keyword_only):
```

---

## 5. The Mutable Default Argument Bug

This bug is a well-known Python interview question, and it has caused real production failures.

![With def add_to_cart(item, cart=[]), Python makes one default list when the def line runs. add_to_cart("rice"), add_to_cart("dal") and add_to_cart("ghee") all append to that same list, which grows to ['rice', 'dal', 'ghee']. The fix uses cart=None and creates cart = [] inside the body, so add_to_cart("rice") gives ['rice'] and add_to_cart("dal") gives ['dal'].](images/mutable-default.svg)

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

Each call was meant to start a new, empty cart. Instead, the items accumulate.

The cause: **a default value is evaluated once, when the `def` statement runs, not each time the function is called.** Python creates one list object at definition time and stores it with the function. Every call that does not pass `cart` receives that same list, and `append()` mutates it. A list, dictionary or set used as a default in this way is called a **mutable default argument**.

Python keeps a function's default values in a tuple stored on the function, in the attribute `__defaults__`. You can print it to see the shared list:

```python
print(add_to_cart.__defaults__)
```

Output:

```
(['rice', 'dal', 'ghee'],)
```

The standard fix uses `None` as the default and creates a new list inside the body:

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

`cart = []` now runs on every call that omits `cart`, so each call gets its own list.

`is` is the **identity operator**: `a is b` is `True` when both names refer to the same object. There is only one `None` object in a Python program, so `cart is None` is the correct test. PEP 8 recommends `is None` rather than `== None`.

Real-world example: a web server function written as `def get_messages(user, messages=[])` would leak one user's messages into the next user's response, because every request shares the same list. Use `None` as the default for any parameter that would otherwise default to a list, dictionary or set.

---

## 6. Scope in Depth: The LEGB Rule

![The LEGB rule. Python looks for a name in four nested scopes, from the inside out: Local, then Enclosing, then Global, then Built-in.](images/legb.svg)

### Nested functions and the enclosing scope

A **nested function** is a function defined inside another function. It can read the variables of the outer function:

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

`currency` is not local to `format_amount()`, and it is not global. It belongs to the **enclosing scope**: the scope of the outer function.

### The four scopes

When Python meets a name, it searches four scopes, in this order, and uses the first match it finds. This is the **LEGB rule**.

| Letter | Scope | Contains |
|---|---|---|
| L | Local | names assigned in the current function, including parameters |
| E | Enclosing | names in the functions that contain the current one |
| G | Global | names assigned at the top level of the file |
| B | Built-in | names Python provides automatically: `print`, `len`, `max`, `list` and so on |

If none of the four contains the name, Python raises `NameError`. The **built-in scope** is the reason you can call `len()` without defining it.

```python
x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()
    print(x)


outer()
print(x)
print(len)
```

Output:

```
local
enclosing
global
<built-in function len>
```

Each `print(x)` finds the nearest `x` by searching outward from where it is written.

### Shadowing built-in names

Assigning a name in an inner scope hides the same name in the outer scopes. This is **shadowing**. Shadowing a built-in function is a frequent source of confusing errors:

```python
list = ["rice", "dal"]
letters = list("abc")
```

Output (last line of the error):

```
TypeError: 'list' object is not callable
```

The global name `list` now refers to a list object, which hides the built-in `list()` function in the built-in scope. Deleting the global name makes the built-in visible again:

```python
del list
print(list("abc"))
```

Output:

```
['a', 'b', 'c']
```

Never use these built-in names for your own variables: `list`, `dict`, `set`, `str`, `int`, `sum`, `min`, `max`, `len`, `input`, `type`, `id`. Use descriptive names such as `items`, `prices` or `total_amount`.

### The `global` statement

A function can reassign a global variable if it first declares the name with the **`global` statement**:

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

This works, but professional code avoids it. Any function can then change the variable at any time, so when its value is wrong, every function in the file is a suspect. Such functions are also hard to test, because their result depends on what ran before them. Use the Day 8 approach instead (pass the value in, return the new value) or, from Day 13, store the state in an object.

### The `nonlocal` statement

The **`nonlocal` statement** does the same for the enclosing scope: it allows a nested function to reassign a variable of the outer function.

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

Without `nonlocal`, `valid += 1` would raise `UnboundLocalError`, for the same reason as on Day 8. `nonlocal` is less risky than `global`, because the variable is visible only inside one function. On Day 17 you will meet nested functions again, when you write closures and decorators.

---

## 7. Functions Are Objects

In Python, a function is an object, like a number or a list. It can be assigned to a variable, stored in a collection, passed to another function and returned from one. Functions with these abilities are called **first-class functions**.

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

How it works:

- `operation = add` binds a second name to the same function object. There are no parentheses, so nothing is called.
- Every function stores its original name in the attribute `__name__`, so `operation.__name__` is `'add'`.
- `operations["-"]` looks up the function stored under the key `"-"`, and `(10, 4)` calls it.

A dictionary that maps keys to functions is called a **dispatch table**. It replaces a long `if`/`elif` chain: adding an operation means adding one dictionary entry. Real-world example: a chatbot maps commands such as `/help` and `/reset` to the functions that handle them. Your Day 10 project, a calculator, can use this pattern.

### Passing functions to functions

A **higher-order function** takes a function as an argument or returns one. You have used several already: `sorted()`, `max()` and `min()` accept a key function.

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

`abs` is a built-in function that returns the absolute value of a number. `str.upper` is the `upper` method accessed through the `str` type: `str.upper("pune")` is the same as `"pune".upper()`. In both calls, the function is passed without parentheses, so `apply_to_all()` receives the function itself and calls it once per value.

---

## 8. Lambda Expressions

A lambda expression (Days 5 and 6) creates a small, unnamed function in a single expression:

![The lambda expression lambda product: product[1] has the keyword lambda, the parameter product and the expression product[1], whose value is returned automatically. It works like def price_of(product): return product[1].](images/lambda-anatomy.svg)

```
lambda parameters: expression
```

These two definitions produce equivalent functions:

```python
def price_of(product):
    return product[1]


price_of_lambda = lambda product: product[1]

print(price_of(("Kettle", 1499)))
print(price_of_lambda(("Kettle", 1499)))
```

Output:

```
1499
1499
```

A lambda has strict limits:

- Its body is a single expression, whose value is returned automatically. Writing `return` inside it is a `SyntaxError`.
- It cannot contain statements: no assignments, loops or `if` statements (a conditional expression is allowed, because it is an expression).

PEP 8 advises against assigning a lambda to a name, as in the second definition above. If a function needs a name, write it with `def`: it gets a proper name in tracebacks and can have a docstring. A lambda's correct use is as a short function passed directly as an argument:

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

Real data is usually a list of dictionaries. Sorting it requires a key function, because Python cannot decide which of two dictionaries comes first:

![sorted(players, key=lambda player: player["score"], reverse=True) compares only the scores 88, 95, 88 and 72, giving Arjun 95, Riya 88, Meera 88, Kabir 72. Riya stays before Meera because equal keys keep their order.](images/sort-key.svg)

```python
players = [
    {"name": "Riya", "score": 88},
    {"name": "Arjun", "score": 95},
    {"name": "Meera", "score": 88},
    {"name": "Kabir", "score": 72},
]

print(sorted(players))
```

Output (last line of the error):

```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

With a key function, `sorted()` compares the values the function returns:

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

Riya and Meera both scored 88. Riya appears first because she appeared first in the original list. Python's sort is a **stable sort**: items with equal keys keep their original relative order.

### Sorting by several criteria

To sort by score from highest to lowest and then by name alphabetically, return a tuple from the key function. Tuples are compared element by element: the second element is compared only when the first elements are equal.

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

Negating the score (`-player["score"]`) makes higher scores sort first while names still sort in ascending order. This technique works only for numbers; you cannot negate a string.

### Finding the best item with `max()` and `min()`

```python
top = max(players, key=lambda player: player["score"])
print(top["name"])
```

Output:

```
Arjun
```

Real-world example: an online store's "Sort by: price, low to high" and "Sort by: rating" options are `sorted()` calls with different key functions over the same list of products.

Reminder from Day 5: `sorted(items)` returns a new list, while `items.sort()` sorts the list in place and returns `None`. Both accept `key` and `reverse`, and in both they are keyword-only.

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

How it works:

- `map()` does not return a list. It returns a `map` object that produces each value only when asked for it. This is **lazy evaluation**: no work is done until the values are needed, which saves memory on large data.
- `list(prices)` asks for all the values. The `map` object can be used only once; after one pass it is exhausted, so the second `list(prices)` is empty. Day 17 explains these one-pass objects, called iterators, in detail.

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

`zip()` is also lazy, and it stops at the end of the shortest iterable. `dict()` can build a dictionary directly from the pairs.

`map()` and `filter()` are common in older code and in other languages. In modern Python, comprehensions, covered next, are usually preferred because they read more naturally. `map()` remains a good choice when you already have a named function, as in `map(int, price_texts)`.

---

## 11. List Comprehensions

A **comprehension** builds a new collection from an iterable in a single expression. The most common kind is the **list comprehension**.

![The list comprehension [round(price * 1.18) for price in prices] has three parts: the expression that goes into the new list, the name for each item, and the list the items come from. It turns [120, 80, 450, 999, 35] into [142, 94, 531, 1179, 41].](images/list-comp.svg)

Compare a loop with the equivalent comprehension:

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

Read the comprehension from the middle outwards: "for each `price` in `prices`, compute `round(price * 1.18)`, and collect the results in a list". The general form is:

```
[expression for item in iterable]
```

### Filtering with `if`

An `if` clause at the end keeps only the items that meet a condition. This is the filter pattern from Day 5 in one line:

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

A conditional expression (Day 3) in the expression part chooses a value for **every** item. Notice the different position:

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
| `[x for x in items if condition]` | after the `for` | **filters**: drops items | not allowed |
| `[a if condition else b for x in items]` | before the `for` | **chooses** a value: keeps every item | required |

Placing `else` after the filtering `if`, as in `[x for x in nums if x > 0 else 0]`, raises `SyntaxError: invalid syntax`.

### Real-world example: cleaning raw input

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

`if name.strip()` relies on truthiness: an empty string, or one containing only spaces, becomes `""` after `strip()`, which is falsy, so it is dropped. Cleaning text in this way is a routine first step before text is passed to an AI model.

### Two `for` clauses

A comprehension can contain more than one `for` clause. They run in the same order as nested loops written out in full:

```python
orders = [["dosa", "coffee"], ["biryani"], ["idli", "vada", "coffee"]]
items = [item for order in orders for item in order]
print(items)
```

Output:

```
['dosa', 'coffee', 'biryani', 'idli', 'vada', 'coffee']
```

This turns a list of lists into one flat list. The equivalent loop is `for order in orders:` with `for item in order:` inside it.

### When to use a loop instead

Comprehensions are for **building a collection**. Use a regular loop when:

- the comprehension would need more than two clauses, or no longer fits comfortably on one line
- you need several statements per item, or a `try` statement (Day 10)
- the purpose is a side effect rather than a new list. `[print(name) for name in names]` builds a useless list of `None` values; write a `for` loop.

Readability is the deciding factor. A comprehension that needs a minute to understand should be a loop.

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

How it works:

- `discounted` transforms every value and keeps the keys.
- `affordable` filters the pairs with an `if` clause.
- `by_price` swaps keys and values. If two items had the same price, the later one would overwrite the earlier one, because keys must be unique.

Combined with `zip()`, a dict comprehension builds a dictionary from two lists:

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

A **set comprehension** uses curly braces without a colon, and produces a set of unique values:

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

Parentheses do not create a tuple comprehension. They create a generator expression, a lazy object (like a `map` object) that is covered on Day 17:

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
| `[x for x in items]` | list |
| `{k: v for k, v in pairs}` | dictionary |
| `{x for x in items}` | set |
| `(x for x in items)` | generator object (Day 17) |

---

## 13. Combined Example: Job Listing Matcher

This program ranks job listings by how well a candidate's skills match. It uses keyword-only parameters, a `None` default, comprehensions, set operations and a key function.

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
    ranked = sorted(candidates, key=lambda job: match_score(job, my_skills), reverse=True)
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

1. `match_score()` uses set intersection (Day 6): the skills in both sets, divided by the number of skills the job asks for.
2. In `find_jobs()`, everything after `*` is keyword-only, so every call states its options by name: `min_salary=650000`, `cities={"Pune"}`.
3. `cities=None` follows the rule from section 5: a set is never used as a default. `cities is None` means "no city filter".
4. The first comprehension filters the jobs. It spans several lines inside its brackets, which Python allows and which keeps a long condition readable.
5. `sorted()` with a key function ranks the candidates. ML Engineer and BI Developer both score 33%; the stable sort keeps ML Engineer first, and `ranked[:top]` keeps only the top three.
6. The last two lines show a dict comprehension (salaries in lakh; 1 lakh is 100,000) and a set comprehension with two `for` clauses (every distinct skill across all jobs).
7. In the f-string, `{score:.0%}` multiplies the fraction by 100 and shows it as a percentage with no decimal places, so `0.6666666666666666` is shown as `67%`.

Job platforms compute match percentages with the same logic, on far more data.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(**kwargs, *args):` | `SyntaxError: arguments cannot follow var-keyword argument` | `**kwargs` must be the last parameter | `def f(*args, **kwargs):` |
| `transfer(500, "Riya")` with `def transfer(amount, *, to):` | `TypeError: transfer() takes 1 positional argument but 2 were given` | `to` is keyword-only | `transfer(500, to="Riya")` |
| `transfer(500)` | `TypeError: transfer() missing 1 required keyword-only argument: 'to'` | a required keyword-only argument is missing | pass `to=...` |
| `square(n=4)` with `def square(n, /):` | `TypeError: square() got some positional-only arguments passed as keyword arguments: 'n'` | `n` is positional-only | `square(4)` |
| `def add(item, cart=[]):` | no error, but items accumulate across calls | the default list is created once and shared | `cart=None`, then `if cart is None: cart = []` |
| `list = [...]`, later `list("abc")` | `TypeError: 'list' object is not callable` | a variable shadows the built-in function | rename the variable, or run `del list` |
| `count += 1` in a nested function | `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value` | assignment makes `count` local to the nested function | declare `nonlocal count`, or return the new value |
| `lambda x: return x * 2` | `SyntaxError: invalid syntax` | a lambda body is an expression, not a statement | `lambda x: x * 2` |
| `sorted(players)` for a list of dicts | `TypeError: '<' not supported between instances of 'dict' and 'dict'` | dictionaries cannot be compared | `sorted(players, key=lambda p: p["score"])` |
| `sorted(names, len)` | `TypeError: sorted expected 1 argument, got 2` | `key` is keyword-only | `sorted(names, key=len)` |
| `print(map(int, texts))` | no error, but prints `<map object at 0x...>` | `map()` is lazy | `list(map(int, texts))` |
| `[x for x in nums if x > 0 else 0]` | `SyntaxError: invalid syntax` | a filtering `if` cannot have `else` | `[x if x > 0 else 0 for x in nums]` |
| `f(**{"a": 1}, a=2)` | `TypeError: __main__.f() got multiple values for keyword argument 'a'` (`__main__` is the name of the file being run) | the same keyword is passed twice | pass each keyword once |

---

## Summary

```python
def total(*prices):                    # extra positional arguments -> tuple
    return sum(prices)


def profile(name, **details):          # extra keyword arguments -> dict
    return details


def transfer(amount, *, to, note=""):  # parameters after * are keyword-only
    pass


def square(n, /):                      # parameters before / are positional-only
    return n * n


numbers = [3, 9, 1]
print(*numbers)                        # * in a call spreads a sequence
options = {"amount": 500, "to": "Riya"}
transfer(**options)                    # ** in a call spreads a dictionary
config = {**{"theme": "light"}, **{"theme": "dark"}}   # merge; later keys win


def add_to_cart(item, cart=None):      # never use [] or {} as a default
    if cart is None:                   # is: identity test, used with None
        cart = []
    cart.append(item)
    return cart

# LEGB: Local -> Enclosing -> Global -> Built-in
# global name / nonlocal name allow reassignment; avoid global

operations = {"+": lambda a, b: a + b}   # functions are objects: dispatch table
operations["+"](2, 3)

players = [{"name": "Riya", "score": 88}]
sorted(players, key=lambda p: (-p["score"], p["name"]))   # several criteria
max(players, key=lambda p: p["score"])

list(map(int, ["1", "2"]))                    # apply a function to each item
list(filter(lambda s: "@" in s, ["a@b", "x"]))  # keep matching items
dict(zip(["a", "b"], [1, 2]))                 # pair items by position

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

**3.** Rewrite this loop as a single list comprehension, and state the result.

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
2. `[1, 2]`. The default list is created once, when the function is defined, and both calls append to that same list.
3. `squares = [n * n for n in range(1, 11) if n % 2 == 0]`. The result is `[4, 16, 36, 64, 100]`.
4. `urgent` comes after `*`, so it is keyword-only and cannot receive a positional argument. Write `send("Server down", urgent=True)`.
5. Local, Enclosing, Global, Built-in (LEGB). A variable named `sum` shadows the built-in `sum()` function, so a later call such as `sum(prices)` raises `TypeError: 'int' object is not callable` (or a similar message, depending on the variable's type).

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
