# Day 9: Advanced Function Arguments and Comprehensions

Day 8 covered how to define and call functions. This lesson covers the features that make functions flexible in real code: parameters that accept any number of arguments, parameters that must be passed by name or by position, the rules Python uses to decide which variable a name refers to, and functions used as values. The second half covers comprehensions, the standard way to build lists, dictionaries and sets from existing data, which you will use constantly in data-cleaning and data-preparation code.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Accept any number of arguments with `*args` and `**kwargs`
- Spread a sequence or dictionary into separate arguments with `*` and `**`
- Make parameters keyword-only or positional-only
- Avoid the mutable default argument bug
- Use the LEGB rule to tell which variable a name refers to
- Use `global` and `nonlocal`, and explain why `global` is best avoided
- Store functions in variables and dictionaries, and pass them to other functions
- Sort and rank records with `sorted()`, `min()` and `max()` and a key function
- Use `map()`, `filter()` and `zip()`
- Write list, dictionary and set comprehensions
- Decide when a plain loop is clearer than a comprehension

## Key Terms

Terms from earlier days used today: lambda expression and key function (Days 5 and 6), packing and unpacking (Day 5), iterable (Day 4), parameter, default value, scope, local and global variable (Day 8).

| Term | Meaning | Example |
|---|---|---|
| **`*args`** | A parameter that collects any extra positional arguments into a tuple | `def total(*prices):` |
| **`**kwargs`** | A parameter that collects any extra keyword arguments into a dictionary | `def profile(name, **details):` |
| **Argument unpacking** | Using `*` or `**` in a call to spread an iterable or a dictionary into separate arguments | `area(*size)`, `area(**settings)` |
| **Keyword-only parameter** | A parameter declared after `*` or `*args`; it can be passed only by name | `to` in `def transfer(amount, *, to):` |
| **Positional-only parameter** | A parameter declared before `/`; it can be passed only by position | `n` in `def square(n, /):` |
| **Mutable default argument** | A list, dictionary or set used as a default value; it is created once and shared by every call | `def add(item, cart=[]):` |
| **Identity operator (`is`)** | Tests whether two names refer to the same object | `if cart is None:` |
| **Nested function** | A function defined inside the body of another function | `def inner():` inside `def outer():` |
| **Enclosing scope** | The scope of the outer function, as seen from a nested function | `outer()`'s variables, seen from `inner()` |
| **Built-in scope** | The names Python defines before any code runs | `print`, `len`, `list` |
| **LEGB rule** | The order in which Python searches scopes for a name: Local, Enclosing, Global, Built-in | |
| **Shadowing** | Defining a name in an inner scope that hides the same name in an outer scope | `list = [1, 2]` hides the built-in `list` |
| **`global` statement** | Declares that a name in a function refers to the module-level variable, so the function can reassign it | `global counter` |
| **`nonlocal` statement** | Declares that a name in a nested function refers to a variable of the enclosing function | `nonlocal valid` |
| **First-class function** | A function treated as an ordinary object: assigned, stored, passed and returned | `operations = {"+": add}` |
| **Higher-order function** | A function that takes a function as an argument or returns one | `sorted(..., key=...)`, `map()` |
| **Dispatch table** | A dictionary that maps keys to functions, used instead of a long `if`/`elif` chain | `operations["+"](2, 3)` |
| **Stable sort** | A sort that keeps items with equal keys in their original relative order | tied scores keep their order |
| **`map()`** | Returns an iterator that applies a function to every item of an iterable | `map(int, ["1", "2"])` |
| **`filter()`** | Returns an iterator over the items for which a function returns a truthy value | `filter(is_valid, emails)` |
| **Lazy evaluation** | Computing each value only when it is requested, instead of all at once | a `map` object does no work until you loop over it |
| **`zip()`** | Returns an iterator of tuples that pair items from several iterables by position | `zip(names, scores)` |
| **Comprehension** | An expression that builds a new collection by transforming and optionally filtering an iterable | `[n * 2 for n in nums]` |
| **List comprehension** | A comprehension in square brackets; it builds a list | `[p for p in prices if p < 500]` |
| **Dict comprehension** | A comprehension in curly braces with a `key: value` pair; it builds a dictionary | `{name: len(name) for name in names}` |
| **Set comprehension** | A comprehension in curly braces without a colon; it builds a set | `{email.split("@")[1] for email in emails}` |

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

`*args` is a parameter, written with one `*` before its name, that collects any extra positional arguments into a tuple. It lets a single function accept a variable number of values, as `print()` and `max()` do. Typical uses are a total over any number of prices, a logging function that takes several messages, and a wrapper that forwards its arguments to another function.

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

Inside the function, `prices` is an ordinary tuple. When the call passes no arguments, the tuple is empty and `sum(())` returns `0`. The conventional name is `*args`, but a descriptive name such as `*prices` makes the function's signature easier to read.

Regular parameters can come before the `*` parameter. Python fills them first, in order, and collects the remaining positional arguments into the tuple:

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

`**kwargs` is a parameter, written with `**` before its name, that collects any extra keyword arguments into a dictionary. Each argument name becomes a key, and each argument value becomes the value for that key. Use it when a function must accept options that are not known in advance, such as optional search filters or extra fields for a record.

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

When the call passes no extra keywords, `details` is an empty dictionary. The conventional name is `**kwargs`, short for "keyword arguments"; as with `*args`, a descriptive name is better when one fits.

A common use is building a URL query string from optional filters. The function below accepts any combination of filters and appends each one to a search URL:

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

When a function definition mixes parameter kinds, Python requires them in this order:

| Position | Kind | Example |
|---|---|---|
| 1 | regular parameters (required first, then those with defaults) | `query`, `page=1` |
| 2 | `*args` | `*tags` |
| 3 | keyword-only parameters (section 4) | `sort="rating"` |
| 4 | `**kwargs`, always last | `**filters` |

Wrong way: any parameter after `**kwargs` is a `SyntaxError`.

```python
def broken(**kwargs, *args):
    pass
```

Output (last line of the error):

```
SyntaxError: arguments cannot follow var-keyword argument
```

### When to use `*args` and `**kwargs`

Both have a cost. The signature no longer documents what the function accepts, and a misspelled keyword such as `max_prise=2000` is accepted silently instead of raising `TypeError`. Use them only when the set of values is genuinely open-ended, as in a logging function or a wrapper that passes arguments through. When the options are known, declare them as named parameters.

---

## 3. Unpacking Arguments in a Call

Argument unpacking is the use of `*` or `**` in a function call to spread a collection into separate arguments. `*` expands an iterable into positional arguments, and `**` expands a dictionary into keyword arguments, using its keys as parameter names. It is useful when the arguments already exist as a tuple, a row of data or a configuration dictionary.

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

- `rectangle_area(*size)` is equivalent to `rectangle_area(4, 5)`.
- `rectangle_area(**settings)` is equivalent to `rectangle_area(width=3, height=7)`. Every key must match a parameter name.
- `print(*scores)` passes three separate values. `print(scores)` would pass one list and print it with its brackets.

The same symbols therefore have two opposite meanings, depending on where they appear:

| Where `*` appears | What it does | Example |
|---|---|---|
| in a definition | **collects** arguments into a tuple or dictionary | `def total(*prices):` |
| in a call | **spreads** a sequence or dictionary into arguments | `total(*cart_prices)` |

### Merging dictionaries

Inside a dictionary literal, `**` copies every key-value pair from another dictionary. Listing several dictionaries this way merges them. When a key appears in more than one, the value from the later dictionary wins:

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

This is the standard way to apply a user's settings on top of default settings. The same pattern appears again on Day 27.

---

## 4. Keyword-Only and Positional-Only Parameters

A function definition can control how each argument may be passed. Two markers in the parameter list do this: a bare `*` makes every parameter after it keyword-only, and `/` makes every parameter before it positional-only. Both make calls easier to read and let a function's author change it later without breaking callers.

![The parameter list def function(positional_only, /, normal, *, keyword_only): has three zones. Parameters before / can only be passed by position, parameters between / and * can be passed either way, and parameters after * must be passed by name. So square(4) gives 16 but square(n=4) raises TypeError, and transfer(500, to="Riya") works but transfer(500, "Riya") raises TypeError.](images/param-zones.svg)

### Keyword-only parameters

A keyword-only parameter can be passed only by name. It is declared after a bare `*` or after `*args`. Use it for options and flags: in the call `transfer(500, "Riya", "rent share")`, a reader cannot tell what the second and third values mean, while `transfer(500, to="Riya", note="rent share")` explains itself.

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

The bare `*` collects no arguments. It only marks where the keyword-only parameters begin. Because `to` has no default value, every call must supply it.

The standard library uses the same design. The `key` and `reverse` parameters of `sorted()` are keyword-only, so you must write `sorted(names, key=len)`; `sorted(names, len)` is an error.

### Positional-only parameters

A positional-only parameter cannot be passed by name. It is declared before a `/` in the parameter list. Library authors use it so that parameter names are not part of the function's public interface and can be renamed later.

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

You will rarely need `/` in your own code, but it appears throughout Python's documentation, for example in the signature `len(obj, /)`.

The full layout of a parameter list:

```
def function(positional_only, /, normal, *, keyword_only):
```

---

## 5. The Mutable Default Argument Bug

A mutable default argument is a list, dictionary or set used as a parameter's default value. Python evaluates a default value once, when the `def` statement runs, and every call that omits the argument reuses that same object. If the function changes the object, the change carries over into later calls. This is a well-known source of bugs, and linters such as Ruff and Pylint warn about it.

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

Each call was meant to start with an empty cart, but the items accumulate, because all three calls append to the single list created when `def` ran. Python stores a function's default values in its `__defaults__` attribute, where the shared list is visible:

```python
print(add_to_cart.__defaults__)
```

Output:

```
(['rice', 'dal', 'ghee'],)
```

Right way: use `None` as the default and create a new list inside the body.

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

Each call that omits `cart` now gets its own list. The test uses `is`, the identity operator, which checks whether two names refer to the same object. There is only one `None` object, so `is None` is the correct and conventional test for it.

Rule: do not use a list, dictionary or set as a default value. Use `None`, and create the object inside the function.

---

## 6. Scope in Depth: The LEGB Rule

Scope is the region of a program in which a name can be used. When code refers to a name, Python searches up to four scopes in a fixed order (Local, Enclosing, Global, Built-in) and uses the first match. This order explains which variable a name refers to, and why some assignments inside functions behave unexpectedly.

![The LEGB rule. Python looks for a name in four nested scopes, from the inside out: Local, then Enclosing, then Global, then Built-in.](images/legb.svg)

### Nested functions and the enclosing scope

A nested function is a function defined inside the body of another function. It can read the variables of the function that contains it, which makes it useful for a small helper that only one function needs:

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

`currency` is neither local to `format_amount()` nor global. It belongs to the enclosing scope, which is the scope of the outer function `make_report()`.

### The four scopes

To resolve a name, Python searches these scopes in order and stops at the first one that contains it. This order is the LEGB rule:

| Letter | Scope | Contains |
|---|---|---|
| L | Local | names assigned in the current function, including its parameters |
| E | Enclosing | names in the functions that contain the current one |
| G | Global | names assigned at the top level of the module (the `.py` file) |
| B | Built-in | names Python defines: `print`, `len`, `max`, `list` and so on |

If no scope contains the name, Python raises `NameError`.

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

Each `print(place)` uses the nearest `place`, searching outward from the scope where the name is used. `len` is found only in the built-in scope.

### Shadowing built-in names

Shadowing is defining a name in an inner scope that hides the same name in an outer scope. Shadowing a built-in function is a common cause of confusing errors, because the built-in stops working for the rest of that scope.

Wrong way:

```python
list = ["rice", "dal"]
letters = list("abc")
```

Output (last line of the error):

```
TypeError: 'list' object is not callable
```

The name `list` now refers to a list object, so `list("abc")` tries to call that list and fails. Right way: remove the name with `del` and use a descriptive name instead.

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

Do not use these built-in names for your own variables: `list`, `dict`, `set`, `str`, `int`, `sum`, `min`, `max`, `len`, `input`, `type`, `id`. Use names that describe the data, such as `items`, `prices` or `total_amount`.

### The `global` statement

The `global` statement declares that a name inside a function refers to the module-level variable, so the function can reassign it:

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

This works, but avoid it in real code. When any function can change a module-level variable, it is hard to trace where a wrong value came from, and the functions cannot be tested in isolation. The standard alternative is to pass the value in as an argument and return the new value (Day 8).

### The `nonlocal` statement

The `nonlocal` statement declares that a name inside a nested function refers to a variable of the enclosing function, so the nested function can reassign it:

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

Without `nonlocal`, the assignment `valid += 1` would make `valid` local to `check()` and raise `UnboundLocalError`, as on Day 8. `nonlocal` is less risky than `global`, because the variable it changes is confined to one call of the outer function.

---

## 7. Functions Are Objects

In Python, a function is an object, in the same way as a number, a string or a list. It can be assigned to another name, stored in a list or dictionary, passed as an argument and returned from another function. A language with this property is said to have first-class functions. It is the basis of key functions for sorting, callbacks, decorators (Day 17) and the route handlers in web frameworks such as FastAPI (Day 27).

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

- `operation = add` binds a second name to the same function object. There are no parentheses, so the function is not called.
- Every function stores its name in the `__name__` attribute, so `operation.__name__` is `'add'`.
- `operations["-"]` looks up the function stored under the key `"-"`, and `(10, 4)` calls it.

A dictionary that maps keys to functions is a dispatch table. It replaces a long `if`/`elif` chain: supporting a new operation means adding one entry rather than another branch. The calculator project on Day 10 uses this pattern.

### Passing functions to functions

A higher-order function is a function that takes another function as an argument or returns one. `sorted()`, `max()` and `min()` are higher-order functions, because they accept a key function. Writing one yourself shows how they work:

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

`abs` returns the absolute value of a number, and `str.upper("pune")` is equivalent to `"pune".upper()`. Both are passed without parentheses, so `apply_to_all()` receives the function object itself and calls it once for each value.

---

## 8. Lambda Expressions

A lambda expression creates a small anonymous function: a function with no name, whose body is a single expression. It was introduced on Days 5 and 6 as a way to write key functions inline.

![The lambda expression lambda product: product[1] has the keyword lambda, the parameter product and the expression product[1], whose value is returned automatically. It works like def price_of(product): return product[1].](images/lambda-anatomy.svg)

The syntax is:

```
lambda parameters: expression
```

The two functions below are equivalent:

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

The body of a lambda is one expression, and its value is returned automatically. A lambda cannot contain `return`, assignments, loops or `if` statements; a conditional expression such as `a if test else b` is allowed, because it is an expression.

Do not assign a lambda to a name, as `price_of_lambda` does above. PEP 8, Python's official style guide, recommends `def` instead, which also gives the function a proper name in error messages. Use a lambda only for a short function passed directly to another function:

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

A key function is a function that `sorted()`, `min()` and `max()` call on each item to get the value to compare. It is needed whenever items cannot be compared directly, or should be compared by one field, such as records sorted by score, date or price. Python cannot order a list of dictionaries without one:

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

With a key function, `sorted()` calls it on every item and compares the returned values instead of the items:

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

Riya and Meera both scored 88. Riya stays ahead of Meera because Riya came first in the original list. Python's sort is stable: items with equal keys keep their original relative order, so the result is predictable.

### Sorting by several criteria

To sort by score, highest first, and then by name, A to Z, return a tuple from the key function. Python compares tuples element by element, so the name is compared only when the scores are equal:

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

Negating the score puts higher scores first, while the names still sort A to Z. Negation works only for numeric keys.

### Finding the best item with `max()` and `min()`

`max()` and `min()` accept the same `key` argument. They return the whole item, not the key value:

```python
top = max(players, key=lambda player: player["score"])
print(top["name"])
```

Output:

```
Arjun
```

As on Day 5, `sorted(items)` returns a new list, while `items.sort()` sorts the list in place and returns `None`. Both accept `key` and `reverse`.

---

## 10. `map()`, `filter()` and `zip()`

`map()`, `filter()` and `zip()` are built-in functions that take iterables and produce new values from them, one item at a time. Comprehensions (sections 11 and 12) cover most of the same work, but these functions are common in existing code and in data-processing scripts, so you need to be able to read them.

![map turns the texts "120", "80" and "45" into the numbers 120, 80 and 45; filter keeps only the emails that contain @; zip pairs names with scores into tuples like ("Riya", 88).](images/map-filter-zip.svg)

### `map()`

`map(function, iterable)` returns an iterator that applies `function` to every item of `iterable`:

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

`map()` returns a `map` object, not a list. It is an iterator: an object that produces its values one at a time, on request. Computing values only when they are requested is called lazy evaluation, and it lets a program process large files without holding all the data in memory. An iterator can be consumed only once, which is why the second `list(prices)` is empty. Day 17 covers iterators in detail.

### `filter()`

`filter(function, iterable)` returns an iterator over the items for which `function` returns a truthy value:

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

`zip()` takes several iterables and returns an iterator of tuples that pair their items by position:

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

`zip()` is also lazy, and it stops at the end of the shortest iterable. Passing the pairs to `dict()` builds a dictionary, a common way to combine two parallel lists such as column names and values.

In current Python code, comprehensions are usually preferred to `map()` and `filter()` with a lambda, because they read more directly. `map()` with a named function, as in `map(int, price_texts)`, remains idiomatic.

---

## 11. List Comprehensions

A comprehension is an expression that builds a new collection by transforming, and optionally filtering, the items of an iterable. The list comprehension, written in square brackets, is the most common form. It replaces the pattern of creating an empty list and appending to it in a loop, and it appears throughout data-cleaning and data-preparation code.

![The list comprehension [round(price * 1.18) for price in prices] has three parts: the expression that goes into the new list, the name for each item, and the list the items come from. It turns [120, 80, 450, 999, 35] into [142, 94, 531, 1179, 41].](images/list-comp.svg)

The same result built with a loop and with a comprehension:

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

Read it as: for each `price` in `prices`, compute `round(price * 1.18)`, and collect the results in a new list. The general form is:

```
[expression for item in iterable]
```

### Filtering with `if`

An `if` clause after the `for` keeps only the items that pass a test:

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

A conditional expression (Day 3) placed before the `for` chooses a value for every item, so no item is dropped:

```python
labels = ["budget" if price < 200 else "premium" for price in prices]
print(labels)
```

Output:

```
['budget', 'budget', 'premium', 'premium', 'budget']
```

The position of `if` determines what it does:

| Form | Position of `if` | Effect | `else` |
|---|---|---|---|
| `[n for n in nums if test]` | after the `for` | **filters**: drops items | not allowed |
| `[a if test else b for n in nums]` | before the `for` | **chooses** a value for every item | required |

Adding `else` to a filtering `if`, as in `[n for n in nums if n > 0 else 0]`, raises `SyntaxError: invalid syntax`.

### Example: cleaning raw input

Data from forms, spreadsheets and files often contains stray spaces, inconsistent capitalisation and empty entries. A comprehension can normalise and filter it in one step:

```python
raw_names = ["  riya sharma ", "ARJUN MEHTA", "", "meera iyer  ", "   "]
clean_names = [name.strip().title() for name in raw_names if name.strip()]
print(clean_names)
```

Output:

```
['Riya Sharma', 'Arjun Mehta', 'Meera Iyer']
```

`strip()` turns a string of only spaces into `""`. An empty string is falsy, so the condition `if name.strip()` drops it.

### Two `for` clauses

A comprehension can contain more than one `for` clause. The clauses run in the same order as the equivalent nested loops, outer loop first:

```python
orders = [["dosa", "coffee"], ["biryani"], ["idli", "vada", "coffee"]]
items = [item for order in orders for item in order]
print(items)
```

Output:

```
['dosa', 'coffee', 'biryani', 'idli', 'vada', 'coffee']
```

This flattens a list of lists into a single list.

### When to use a loop instead

Comprehensions are for building a collection. Use an ordinary loop when:

- the comprehension no longer fits comfortably on one line
- each item needs several statements, or a `try` statement (Day 10)
- you only need a side effect, such as printing, and no new list. `[print(name) for name in names]` builds a list of `None` values that is then discarded.

Readability decides: if a comprehension is hard to read, write the loop.

---

## 12. Dictionary and Set Comprehensions

Comprehensions can also build dictionaries and sets. Both use curly braces: a `key: value` pair before the `for` produces a dictionary, and a single expression produces a set.

![Reading the dict comprehension {item: price * 0.9 for item, price in menu.items()}. item is the key, price * 0.9 is the value, and for item, price in menu.items() takes each pair from menu. It turns chai 20, samosa 15, thali 180 and lassi 60 into chai 18.0, samosa 13.5, thali 162.0 and lassi 54.0.](images/dict-comp.svg)

### Dictionary comprehensions

A dict comprehension builds a dictionary from an iterable. Its general form is:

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

`discounted` transforms every value, `affordable` keeps only some pairs, and `by_price` swaps keys and values. If two items had the same price, the later one would overwrite the earlier one in `by_price`, because dictionary keys are unique.

Combined with `zip()`, a dict comprehension builds a dictionary from two parallel lists and can filter it at the same time:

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

A set comprehension uses curly braces without a colon and produces a set, so each distinct value appears only once. It is a direct way to collect the distinct values of a field, such as the email domains in a user list:

```python
emails = ["riya@example.com", "arjun@work.in", "meera@example.com", "kabir@work.in"]
domains = {email.split("@")[1] for email in emails}
print(sorted(domains))
```

Output:

```
['example.com', 'work.in']
```

The result is passed to `sorted()` because a set has no defined order.

### There is no tuple comprehension

Parentheses around a comprehension do not create a tuple. They create a generator expression, a lazy iterator similar to a `map` object (Day 17). Pass it to `tuple()` to get a tuple:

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

This program ranks job listings by how well they match a candidate's skills, the kind of filtering and ranking found in search and recommendation features. It combines keyword-only parameters, a `None` default, comprehensions, set operations and a key function.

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

1. `match_score()` uses set intersection (Day 6): the number of shared skills divided by the number of skills the job requires.
2. In `find_jobs()`, the filters after `*` are keyword-only, so every call names them. `cities=None` means "any city", following the pattern from section 5.
3. The first comprehension filters the jobs, and `sorted()` ranks them by match score. Because the sort is stable, ML Engineer stays ahead of BI Developer, which has the same 33% score.
4. The last two lines use a dict comprehension (salary in lakh; 1 lakh is 100,000) and a set comprehension that collects every skill once.
5. The format specification `{score:.0%}` shows a fraction as a whole-number percentage, so `0.6666666666666666` becomes `67%`.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def f(**kwargs, *args):` | `SyntaxError: arguments cannot follow var-keyword argument` | `**kwargs` must be the last parameter | `def f(*args, **kwargs):` |
| `transfer(500, "Riya")` with `def transfer(amount, *, to):` | `TypeError: transfer() takes 1 positional argument but 2 were given` | `to` is keyword-only | `transfer(500, to="Riya")` |
| `transfer(500)` | `TypeError: transfer() missing 1 required keyword-only argument: 'to'` | a required keyword-only argument is missing | pass `to=...` |
| `square(n=4)` with `def square(n, /):` | `TypeError: square() got some positional-only arguments passed as keyword arguments: 'n'` | `n` is positional-only | `square(4)` |
| `def add(item, cart=[]):` | no error, but items accumulate across calls | the default list is created once and shared | `cart=None`, then `if cart is None: cart = []` |
| `list = [...]`, later `list("abc")` | `TypeError: 'list' object is not callable` | a variable shadows the built-in function | rename the variable |
| `count += 1` in a nested function | `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value` | the assignment makes `count` local to the nested function | declare `nonlocal count`, or return the new value |
| `lambda n: return n * 2` | `SyntaxError: invalid syntax` | a lambda body must be an expression, not a statement | `lambda n: n * 2` |
| `sorted(players)` for a list of dicts | `TypeError: '<' not supported between instances of 'dict' and 'dict'` | dictionaries cannot be ordered | `sorted(players, key=lambda player: player["score"])` |
| `sorted(names, len)` | `TypeError: sorted expected 1 argument, got 2` | `key` is keyword-only | `sorted(names, key=len)` |
| `print(map(int, texts))` | no error, but prints `<map object at 0x...>` | `map()` returns a lazy iterator, not a list | `list(map(int, texts))` |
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

1. `(1, 2, 3)`, a tuple. `*args` collects the positional arguments into a tuple.
2. `[1, 2]`. The default list is created once, when `def` runs, and both calls append to that same list.
3. `squares = [n * n for n in range(1, 11) if n % 2 == 0]`. The result is `[4, 16, 36, 64, 100]`.
4. `urgent` comes after `*`, so it is keyword-only and must be passed by name. Write `send("Server down", urgent=True)`.
5. Local, Enclosing, Global, Built-in (LEGB). A variable named `sum` shadows the built-in `sum()` function, so a later `sum(prices)` raises an error such as `TypeError: 'int' object is not callable`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
