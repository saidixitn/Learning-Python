# Day 13: Object-Oriented Programming, Part 1

**Object-oriented programming (OOP)** is a way of structuring a program around objects: units that combine data with the functions that operate on that data. In Python you define the structure of such objects with a **class**.

Up to now your programs have kept data in variables, lists and dictionaries, and behaviour in separate functions. That works for short scripts, but as a program grows, any line can put invalid data into a dictionary, and the functions that maintain it end up scattered across files. A class keeps the data and its rules in one place.

You have used objects since Day 1: every string, list and dictionary is an object with its own methods. Today you define your own classes. The libraries in Weeks 3 and 4 are built the same way. A pandas `DataFrame` is an instance of a class, and `model.fit(X, y)` in scikit-learn is a method call on a model object.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what a class and an object are, and how they relate to each other
- Define a class with an `__init__` method and create objects from it
- Explain what `self` refers to and why every instance method receives it
- Store data in instance attributes, and share values between objects with class attributes
- Write methods that read and change an object's state, and reject invalid input
- Control how an object is displayed with `__str__` and `__repr__`
- Protect an object's data with encapsulation and the leading-underscore convention
- Build a program in which several objects work together

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Object-oriented programming (OOP)** | A way of structuring a program around objects, each combining data with the methods that operate on it | a `MetroCard` class with a `recharge()` method |
| **Object** | A value in memory with a type, an identity and data; in Python, every value is an object | `"Pune"`, `[1, 2]`, `card` |
| **Class** | A type defined by the programmer; it specifies the attributes and methods its instances have | `class MetroCard:` |
| **Class body** | The indented block under the `class` line, which contains the class's attributes and methods | the methods of `MetroCard` |
| **CapWords** (PascalCase) | The PEP 8 naming style for classes: each word starts with a capital letter, with no underscores | `MetroCard`, `BankAccount` |
| **Instance** | An object created from a particular class | `card` is an instance of `MetroCard` |
| **Instantiation** | Creating an instance by calling the class | `MetroCard("Riya", 200)` |
| **Initialiser (`__init__`)** | The special method Python calls automatically after it creates a new instance, to set the instance's starting attributes | `def __init__(self, owner):` |
| **`self`** | The first parameter of every instance method; it refers to the instance the method was called on | `self.balance` |
| **Instance attribute** | A name stored in one instance's namespace; each instance has its own value | `self.balance = 200` |
| **Class attribute** | A name defined directly in the class body; it belongs to the class and is shared by all its instances | `MINIMUM_FARE = 10` |
| **Constant** | A value the program reads but never changes; by PEP 8 convention its name is written in UPPER_CASE | `NETWORK = "City Metro"` |
| **Instance method** | A function defined in a class body that receives the instance as its first argument; called with dot notation | `card.recharge(500)` |
| **Bound method** | The object you get when you look up a method on an instance: the function with the instance already attached as `self` | `card.recharge` (without parentheses) |
| **State** | The current values of all of an object's attributes | owner `"Riya"`, balance `225` |
| **Special method (dunder method)** | A method whose name begins and ends with two underscores; Python calls it automatically in specific situations | `__init__`, `__str__` |
| **`__str__`** | The special method that returns readable text for end users of the program; used by `print()`, `str()` and f-strings | `Metro card of Riya (balance Rs. 200)` |
| **`__repr__`** | The special method that returns unambiguous text for developers; used by `repr()`, `!r` and when the object is inside a list or dict | `MetroCard(owner='Riya', balance=200)` |
| **`isinstance()`** | A built-in function that checks whether an object is an instance of a given class | `isinstance(card, MetroCard)` |
| **Identity** | Whether two names refer to the same object in memory; tested with the `is` operator | `card_a is card_b` |
| **Encapsulation** | Keeping an object's data together with the rules that protect it, so that other code changes the data only through the object's methods | the balance changes only through `recharge()` and `tap()` |
| **Non-public attribute** | An attribute whose name begins with one underscore; by convention it is internal to the class and not used by outside code | `self._balance` |
| **Invariant** | A rule about an object's state that must always hold true | "the balance is never negative" |
| **Composition** | Building an object from other objects that it stores as attributes; a "has-a" relationship | a `Cart` has `CartLine` objects |

Terms you already know and will use today: **method** and **dot notation** (Day 2), **attribute** and **`repr`** (Day 7), and the **`is`** operator (Day 9). Functions, parameters, default values and scope come from Days 8 and 9, and `raise` and `try`/`except` from Day 10.

## Recall

1. What does a function return if it finishes without reaching a `return` statement?
2. In `def greet(name):` followed by the call `greet("Asha")`, which part is the parameter and which part is the argument?
3. A function receives an amount of `-500` where only positive amounts make sense. Which built-in exception should it raise, and how?

<details>
<summary>Answers</summary>

1. `None`. Every function returns a value; when there is no `return` statement, that value is `None`.
2. `name` is the parameter: the name written in the function definition. `"Asha"` is the argument: the value passed in the call.
3. `ValueError`, because the type (a number) is correct but the value is not acceptable: `raise ValueError("Amount must be positive")`.

</details>

---

## 1. Why Classes Exist

A **class** is a type that you define yourself. It specifies the data (attributes) and the behaviour (methods) that its objects have. An object created from a class is called an **instance** of that class. Python's built-in types work the same way: `str`, `list` and `dict` are classes, and every string, list and dictionary is an instance of one of them.

![Every value is an instance of a class, and type() returns that class. "Pune" is an instance of str, which provides upper() and split(). [1, 2] is an instance of list, which provides append() and sort(). {"owner": "Riya"} is an instance of dict, which provides get() and items(). card is an instance of MetroCard, a class you define, which provides recharge() and tap(). Each instance holds its own data; the methods are defined once, on the class.](images/class-objects.svg)

![Left: a dictionary card = {"owner": "Riya", "balance": 200} with separate functions recharge(card, amount) and tap(card, fare). Nothing stops card["balance"] = -5000, and the typo card["balnce"] = 300 silently adds a new key. Right: a MetroCard object keeps owner and balance together with its methods recharge() and tap(), and the methods can refuse invalid changes.](images/dict-vs-object.svg)

To see what a class adds, consider a program that tracks metro smart cards. Each card has an owner and a balance; it can be recharged, and each tap at a station gate deducts the fare. With the tools from Week 1, you would store each card in a dictionary and write functions that take it as an argument:

```python
card = {"owner": "Riya", "balance": 200}


def recharge(card, amount):
    card["balance"] += amount


def tap(card, fare):
    card["balance"] -= fare


recharge(card, 100)
tap(card, 40)
print(card)

card["balance"] = -5000     # nothing prevents an impossible balance
card["balnce"] = 300        # a typing mistake silently creates a new key
print(card)
```

Output:

```
{'owner': 'Riya', 'balance': 260}
{'owner': 'Riya', 'balance': -5000, 'balnce': 300}
```

The program runs, but the design has four weaknesses:

| Weakness | Consequence |
|---|---|
| The data and the functions are separate | Nothing links `tap()` to this kind of dictionary. In a large project the functions end up spread across modules. |
| There are no rules | Any line can set the balance to `-5000`. |
| Keys are plain strings | A misspelt key creates new data instead of raising an error. |
| Every function needs the data passed in | `recharge(card, 100)`, `tap(card, 40)`: the same first argument in every call. |

A `MetroCard` class addresses these problems. The class defines, in one place, which attributes a card has and which methods can change them, so each card object carries its data and its behaviour together. The methods can check every change and refuse invalid ones, and a method call such as `card.tap(40)` supplies the card automatically. Attribute names are also defined once in the class, which makes a misspelt name easier to spot; Python itself does not block `card.balnce = 300`, but code that changes data only through methods never writes such a line.

### You have been using objects all along

In Python, every value is an object, and every object is an instance of some class. The built-in function `type()` (Day 2) returns that class:

```python
print(type("Pune"))
print(type([1, 2]))
print(type({"a": 1}))
print("pune".upper())
```

Output:

```
<class 'str'>
<class 'list'>
<class 'dict'>
PUNE
```

The string `"pune"` holds data (its characters), and its class `str` provides the behaviour (methods such as `upper()`). A class you define follows the same pattern: the class holds the methods, written once, and each instance holds its own data, such as the owner and balance of one card.

---

## 2. Defining a Class and Creating Objects

A class is defined with the `class` statement, followed by the class name and an indented body. The smallest valid class has an empty body:

```python
class MetroCard:
    pass


card_a = MetroCard()
card_b = MetroCard()

print(type(card_a))
print(isinstance(card_a, MetroCard))
print(card_a is card_b)
```

Output:

```
<class '__main__.MetroCard'>
True
False
```

How it works:

- `class MetroCard:` starts the definition. The indented block below it is the **class body**. `pass` is a statement that does nothing; it is needed because a block cannot be empty.
- Class names use **CapWords** (also called PascalCase): each word starts with a capital letter, with no underscores. This PEP 8 convention lets a reader tell `MetroCard` (a class) from `metro_card` (a variable) at a glance.
- `MetroCard()` calls the class, which creates and returns a new instance. Creating an instance is called **instantiation**.
- `__main__.MetroCard` is the class's full name: the class `MetroCard` defined in the module `__main__`, which is the name Python gives the file you run directly (Day 12).
- **`isinstance()`** checks whether an object is an instance of a class. `isinstance(card_a, MetroCard)` is `True` because `card_a` was made from `MetroCard`.
- `card_a is card_b` is `False`. The `is` operator (Day 9) tests **identity**: whether two names refer to the same object. Each call to `MetroCard()` creates a separate object.

`==` compares values and `is` compares identity. For a class you define, `==` behaves like `is` until the class defines how its values are compared (Day 14).

---

## 3. `__init__` and `self`: Giving Each Object Its Data

The **initialiser** is a method named `__init__` that Python calls automatically right after it creates a new instance. Its job is to give the instance its starting attributes, so that every object is complete from the moment it exists. For a metro card, that means an owner and a balance:

![Two calls to the MetroCard class create two separate instances. MetroCard("Riya", 200) creates riya_card with the attributes owner = "Riya" and balance = 200. MetroCard("Arjun", 50) creates arjun_card with owner = "Arjun" and balance = 50. The __init__ method is stored once, on the class; each instance stores its own attributes, and type() of either instance is MetroCard.](images/metro-card.svg)

![What MetroCard("Riya", 200) does, in four steps. 1: Python creates a new, empty MetroCard object. 2: it runs __init__ with self set to that object, owner set to "Riya" and balance set to 200. 3: self.owner = owner and self.balance = balance store the values on the object. 4: Python returns the object and the name riya_card refers to it. The parameters owner and balance disappear when __init__ ends; the attributes self.owner and self.balance stay on the object.](images/init-steps.svg)

```python
class MetroCard:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


riya_card = MetroCard("Riya", 200)
arjun_card = MetroCard("Arjun", 50)

print(riya_card.owner, riya_card.balance)
print(arjun_card.owner, arjun_card.balance)
```

Output:

```
Riya 200
Arjun 50
```

`__init__` is a **special method** (also called a **dunder method**, short for "double underscore"): a method whose name begins and ends with two underscores and which Python calls at a specific moment. You do not call `__init__` yourself; Python calls it during instantiation.

What happens when Python runs `MetroCard("Riya", 200)`:

1. Python creates a new, empty `MetroCard` object.
2. Python calls `__init__`, passing the new object as `self`, `"Riya"` as `owner` and `200` as `balance`.
3. `self.owner = owner` stores `"Riya"` on the object as an **instance attribute** named `owner`. The same happens for `balance`.
4. Python returns the finished object, and the name `riya_card` refers to it.

### What `self` is

**`self`** is the first parameter of every instance method. It refers to the instance the method is working on. When `__init__` runs for Riya's card, `self` is Riya's card; when it runs for Arjun's card, `self` is Arjun's card. This is how one method definition serves any number of objects.

`self` is not a keyword but an ordinary parameter name. The name is a universal convention in Python code, and linters flag methods that use a different one.

### Two different `owner` names

Inside `__init__`, two similar names appear side by side, and they are easy to confuse:

| Name | What it is | Where it lives | How long it lasts |
|---|---|---|---|
| `owner` | a parameter, a local variable of `__init__` (Day 8: scope) | inside the `__init__` call | until `__init__` returns |
| `self.owner` | an instance attribute | on the object | as long as the object exists |

If you write `owner = owner` instead of `self.owner = owner`, the value is assigned to the local variable and discarded when `__init__` returns. The object never gets an `owner` attribute, and reading `card.owner` later raises `AttributeError`.

### Default values and extra attributes

Parameters of `__init__` can have default values, as in any function (Day 8). `__init__` can also create attributes that do not come from parameters:

```python
class MetroCard:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.trips = 0          # every new card starts with zero trips


card = MetroCard("Meera")
print(vars(card))

card.balance = 500
print(card.balance)
```

Output:

```
{'owner': 'Meera', 'balance': 0, 'trips': 0}
500
```

The built-in function `vars()` returns an object's instance attributes as a dictionary. It is useful for debugging because it shows the object's **state**: the current values of all its attributes.

`card.balance = 500` shows that code outside the class can read and assign attributes directly with a dot. Section 7 explains why well-designed classes discourage this.

---

## 4. Methods: Giving Objects Behaviour

An **instance method** is a function defined in a class body. Python passes the instance as its first argument, `self`, so the method can read and change that instance's attributes. Methods are where a class puts its rules: each one can check its input before it changes the object.

![The state of card after each call. card = MetroCard("Riya", 100) starts with balance 100 and trips 0. card.recharge(200) makes the balance 300. card.tap(45) makes it 255 with 1 trip. card.tap(30) makes it 225 with 2 trips. card.tap(500) raises ValueError before changing anything, so the card still has 225 and 2 trips, and summary() returns Riya: Rs. 225 after 2 trip(s).](images/method-state.svg)

![In card.recharge(50), the object before the dot, card, becomes the parameter self, and 50 becomes amount in def recharge(self, amount):. Python fills in self for you, so the call is the same as MetroCard.recharge(card, 50).](images/self-binding.svg)

```python
class MetroCard:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.trips = 0

    def recharge(self, amount):
        if amount <= 0:
            raise ValueError(f"Recharge amount must be positive, got {amount}")
        self.balance += amount

    def can_pay(self, fare):
        return self.balance >= fare

    def tap(self, fare):
        if not self.can_pay(fare):
            raise ValueError(f"Insufficient balance: Rs. {self.balance}, fare Rs. {fare}")
        self.balance -= fare
        self.trips += 1

    def summary(self):
        return f"{self.owner}: Rs. {self.balance} after {self.trips} trip(s)"


card = MetroCard("Riya", 100)
card.recharge(200)
card.tap(45)
card.tap(30)
print(card.summary())

try:
    card.tap(500)
except ValueError as error:
    print(f"Tap rejected. {error}")

print(card.summary())
```

Output:

```
Riya: Rs. 225 after 2 trip(s)
Tap rejected. Insufficient balance: Rs. 225, fare Rs. 500
Riya: Rs. 225 after 2 trip(s)
```

How it works:

- Each method is indented inside the class, and each one has `self` as its first parameter.
- `card.recharge(200)` calls the method on `card`. Python passes `card` as `self` and `200` as `amount`.
- Inside a method, every attribute is reached through `self`: `self.balance`, `self.trips`. A bare name such as `balance` refers to a local variable, which does not exist here.
- A method can call another method of the same object through `self`: `tap()` calls `self.can_pay(fare)`.
- The rejected tap raised `ValueError` **before** changing anything, so the balance and trip count are unchanged. A declined payment must not deduct money. The general rule is **check first, then change**: a method that fails should leave the object as it was.

### What Python does with `self`

A method call on an instance is shorthand for calling the function stored on the class, with the instance as the first argument:

```python
MetroCard.recharge(card, 50)     # the long form
print(card.balance)

card.recharge(50)                # the usual form; Python fills in self
print(card.balance)
```

Output:

```
275
325
```

Both calls do the same thing. In `card.recharge(50)`, Python supplies `card` as `self`, which is why a method with one parameter after `self` is called with one argument.

### Two kinds of methods

| Kind | What it does | Returns | Examples |
|---|---|---|---|
| Command | changes the object's state | usually `None` | `recharge()`, `tap()` |
| Query | reports on the state without changing it | a value | `can_pay()`, `summary()` |

Keeping the two kinds separate makes code easier to reason about: calling `summary()` to log or display a card can never change its balance.

### Forgetting the parentheses

```python
print(card.summary)
```

Output (the hexadecimal address will differ on your computer):

```
<bound method MetroCard.summary of <__main__.MetroCard object at 0x000001F2A3B4C5D0>>
```

`card.summary` without parentheses does not call the method. It evaluates to a **bound method**: the function with `card` already attached as `self`, not yet called. `<bound method ...>` in your output means a pair of parentheses is missing.

---

## 5. Class Attributes: Data Shared by All Instances

A **class attribute** is a name assigned directly in the class body, outside any method. It is stored once, on the class, and every instance can read it. Class attributes suit values that are the same for every instance, such as a network name or a minimum fare, and values that describe the class as a whole, such as a count of cards issued.

![The MetroCard class holds NETWORK = "City Metro" and cards_issued, shared by every card. card_a and card_b each hold their own owner and card_number. card_a.NETWORK is not on the card, so Python finds it in the class.](images/class-vs-instance.svg)

![Left, the bug: songs = [] is written in the Playlist class, so there is one list on the class. gym.add("Power Run") and study.add("Calm Piano") both append to it through self.songs, and both playlists show ['Power Run', 'Calm Piano']. Right, the fix: self.songs = [] in __init__ gives each object its own list, so gym.songs is ['Power Run'] and study.songs is ['Calm Piano'].](images/playlist-bug.svg)

```python
class MetroCard:
    NETWORK = "City Metro"      # class attributes: shared by every card
    MINIMUM_FARE = 10
    cards_issued = 0

    def __init__(self, owner, balance=0):
        self.owner = owner      # instance attributes: one copy per card
        self.balance = balance
        MetroCard.cards_issued += 1
        self.card_number = MetroCard.cards_issued


card_a = MetroCard("Riya")
card_b = MetroCard("Arjun")

print(card_a.NETWORK, "|", card_b.NETWORK)
print(card_a.card_number, card_b.card_number)
print(MetroCard.cards_issued)
```

Output:

```
City Metro | City Metro
1 2
2
```

`NETWORK` and `MINIMUM_FARE` are written in UPPER_CASE because they are **constants** (Day 8): values the program reads but never changes. `cards_issued` changes, so its name is lowercase.

### How Python finds an attribute

Each instance and each class has its own **namespace**, a mapping from attribute names to values. When you read `card_a.NETWORK`, Python searches in this order:

1. The instance's namespace (`vars(card_a)`). `NETWORK` is not there.
2. The class's namespace. `NETWORK` is there, so Python uses it.

Assignment does not follow this search; it always writes to the namespace of the object before the dot. This explains two common surprises.

**Assigning through an instance does not change the class attribute.** It creates a new attribute on that one instance, which hides the class attribute from then on:

```python
card_a.NETWORK = "Airport Line"
print(card_a.NETWORK, "|", card_b.NETWORK, "|", MetroCard.NETWORK)
```

Output:

```
Airport Line | City Metro | City Metro
```

This is why `__init__` updates the counter through the class name: `MetroCard.cards_issued += 1`. With `self.cards_issued += 1`, Python would read the shared value, add 1, and store the result on that one card, leaving the class counter at 0.

**A list or dictionary in the class body is shared by every instance.** This is a frequent source of bugs. The code below shows the wrong way:

```python
class Playlist:
    songs = []                  # BUG: one list, shared by every playlist

    def __init__(self, name):
        self.name = name

    def add(self, song):
        self.songs.append(song)


gym = Playlist("Gym")
study = Playlist("Study")
gym.add("Power Run")
study.add("Calm Piano")
print(gym.songs)
print(study.songs)
```

Output:

```
['Power Run', 'Calm Piano']
['Power Run', 'Calm Piano']
```

`self.songs.append(song)` is not an assignment. It looks up `songs`, finds the single list on the class, and mutates it in place. Both playlists therefore refer to one list, the same aliasing you saw on Day 5.

The right way is to create the list inside `__init__`, so each instance gets its own:

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []         # a new, separate list for each playlist

    def add(self, song):
        self.songs.append(song)


gym = Playlist("Gym")
study = Playlist("Study")
gym.add("Power Run")
study.add("Calm Piano")
print(gym.songs)
print(study.songs)
```

Output:

```
['Power Run']
['Calm Piano']
```

Rule: use class attributes for constants and for values that belong to the whole class. Create anything that belongs to one instance, especially a mutable object such as a list or a dictionary, in `__init__`.

---

## 6. Displaying Objects: `__str__` and `__repr__`

By default, printing an instance of your own class shows little useful information:

```python
card = MetroCard("Riya", 200)
print(card)
```

Output (the address will differ):

```
<__main__.MetroCard object at 0x000001F2A3B4C5D0>
```

The output contains only the class name and a memory address. Two special methods control the text instead:

- **`__str__`** returns readable text for the end users of the program. `print()`, `str()` and f-strings use it.
- **`__repr__`** returns an unambiguous description for developers, ideally the code that would recreate the object. `repr()`, `!r` (Day 7) and containers such as lists use it.

```python
class MetroCard:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return f"Metro card of {self.owner} (balance Rs. {self.balance})"

    def __repr__(self):
        return f"MetroCard(owner={self.owner!r}, balance={self.balance!r})"


card = MetroCard("Riya", 200)
print(card)
print(f"Your card: {card}")
print(repr(card))
print(f"DEBUG: {card!r}")

cards = [card, MetroCard("Arjun", 50)]
print(cards)
```

Output:

```
Metro card of Riya (balance Rs. 200)
Your card: Metro card of Riya (balance Rs. 200)
MetroCard(owner='Riya', balance=200)
DEBUG: MetroCard(owner='Riya', balance=200)
[MetroCard(owner='Riya', balance=200), MetroCard(owner='Arjun', balance=50)]
```

| Situation | Method used |
|---|---|
| `print(obj)`, `str(obj)`, `f"{obj}"` | `__str__` |
| `repr(obj)`, `f"{obj!r}"` | `__repr__` |
| the object inside a list, tuple or dict that is printed | `__repr__` |
| the object shown at the interactive `>>>` prompt or in a debugger | `__repr__` |

In the last line, printing a list shows each item's `__repr__`, not its `__str__`. Inside `__repr__`, `{self.owner!r}` adds quotes, so the output reads `owner='Riya'`, exactly as you would type it in code.

Two rules:

- Both methods must **return** a string, not print it. If `__str__` returns a number, Python raises `TypeError: __str__ returned non-string (type int)`.
- If a class has only `__repr__`, Python also uses it for `str()` and `print()`. So if you write only one, write `__repr__`.

A good `__repr__` makes logs and error reports readable: `Order(order_id=48213, status='failed')` instead of `<Order object at 0x7f...>`. The table you see when you display a pandas `DataFrame` in Week 3 is produced by its `__repr__`.

---

## 7. Encapsulation: Protecting an Object's Data

![Encapsulation. card keeps its balance in _balance, and outside code changes it only through methods. card.tap(40) passes the checks and takes the balance from 100 to 60. card.recharge(-50) is rejected by the check in recharge(), so nothing changes. card.current_balance() reads the balance and returns 60.](images/encapsulation.svg)

**Encapsulation** means keeping an object's data together with the rules that protect it, so that other code changes the data only through the object's methods. In Section 4, `recharge()` and `tap()` check their input, but any code can still bypass them with `card.balance = -5000`. Encapsulation closes that gap.

Python has no truly private attributes. It relies on a naming convention instead: an attribute whose name begins with **one underscore** is a **non-public attribute**, meant for use inside the class only. Python does not enforce this, but the convention is followed throughout Python code, and linters and editors warn when outside code uses such a name.

```python
class MetroCard:
    MINIMUM_FARE = 10

    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.owner = owner
        self._balance = balance            # non-public: change only through methods

    def recharge(self, amount):
        if amount <= 0:
            raise ValueError(f"Recharge amount must be positive, got {amount}")
        self._balance += amount

    def tap(self, fare):
        if fare < self.MINIMUM_FARE:
            raise ValueError(f"Fare cannot be below Rs. {self.MINIMUM_FARE}")
        if fare > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= fare

    def current_balance(self):
        return self._balance


card = MetroCard("Riya", 100)
card.tap(40)
print(card.current_balance())

try:
    card.recharge(-50)
except ValueError as error:
    print(f"Rejected: {error}")

try:
    card.tap(5)
except ValueError as error:
    print(f"Rejected: {error}")

try:
    MetroCard("Dev", -1)
except ValueError as error:
    print(f"Rejected: {error}")

print(card.current_balance())
```

Output:

```
60
Rejected: Recharge amount must be positive, got -50
Rejected: Fare cannot be below Rs. 10
Rejected: Opening balance cannot be negative
60
```

How it works:

- `__init__` validates the opening balance. An object should be valid from the moment it exists.
- The balance is stored as `self._balance`. Code outside the class reads it with `current_balance()`.
- Every change to `_balance` goes through a method that checks the rules, so the condition "the balance is never negative" always holds. A condition like this is called an **invariant**.
- `self.MINIMUM_FARE` reads the class attribute through the object (the lookup order from Section 5).
- Each bad call is rejected, and the balance stays at 60.

When you design a class, decide what must always be true about its objects. `__init__` establishes those invariants, and every method preserves them.

Day 14 introduces `@property`, a cleaner way to expose a value such as the balance: outside code can read `card.balance`, while assignment is still blocked.

Use one underscore for internal attributes. Two leading underscores (`self.__balance`) trigger name mangling: Python renames the attribute to `_MetroCard__balance`. That mechanism exists to avoid name clashes in subclasses, not for security, and you will rarely need it.

---

## 8. Objects Working Together: Composition

![A Cart for Kavya holds three CartLine objects. Each CartLine has a quantity and a Product: Basmati rice at 450 times 2, Sunflower oil at 180 times 1, and Tea powder at 120 times 3.](images/composition.svg)

**Composition** means building an object from other objects that it stores as attributes. It models a "has-a" relationship: a cart has lines, and each line has a product. Most real programs are structured this way, with several small classes whose objects refer to one another.

This example models a grocery delivery order:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product({self.name!r}, {self.price!r})"


class CartLine:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class Cart:
    FREE_DELIVERY_FROM = 1000
    DELIVERY_FEE = 49

    def __init__(self, customer):
        self.customer = customer
        self.lines = []

    def add(self, product, quantity=1):
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")
        self.lines.append(CartLine(product, quantity))

    def item_total(self):
        return sum([line.subtotal() for line in self.lines])

    def delivery_fee(self):
        return 0 if self.item_total() >= self.FREE_DELIVERY_FROM else self.DELIVERY_FEE

    def print_bill(self):
        print(f"Bill for {self.customer}")
        for line in self.lines:
            print(f"  {line.product.name:<14} x{line.quantity}   Rs. {line.subtotal():>5,}")
        print(f"  {'Delivery':<17}   Rs. {self.delivery_fee():>5,}")
        print(f"  {'Total':<17}   Rs. {self.item_total() + self.delivery_fee():>5,}")


rice = Product("Basmati rice", 450)
oil = Product("Sunflower oil", 180)
tea = Product("Tea powder", 120)

cart = Cart("Kavya")
cart.add(rice, 2)
cart.add(oil)
cart.add(tea, 3)
cart.print_bill()
print(cart.lines[0].product)
```

Output:

```
Bill for Kavya
  Basmati rice   x2   Rs.   900
  Sunflower oil  x1   Rs.   180
  Tea powder     x3   Rs.   360
  Delivery            Rs.     0
  Total               Rs. 1,440
Product('Basmati rice', 450)
```

How it works:

- Each class has one job. `Product` knows its name and price. `CartLine` knows its quantity and works out its subtotal. `Cart` manages the lines and the bill.
- `line.product.name` follows a chain of references: from the line to its product, then to the product's name. `Product` defines only `__repr__`, so the last `print()` uses it.
- `item_total()` collects every subtotal with a list comprehension (Day 9), and `sum()` adds them.
- `delivery_fee()` uses a one-line `if`/`else` (Day 3) and two class attributes, so the delivery rule lives in one place.
- The cart stores references to the same `Product` objects, not copies (Day 5). If the price of `rice` changes, the cart's next total uses the new price.

The calling code at the end reads in terms of the problem itself: `cart.add(rice, 2)`, `cart.print_bill()`. Well-chosen classes give a program a vocabulary that matches its domain.

---

## 9. Designing a Class

Before writing classes, describe the problem in a few sentences:

> A library lends books to members. Each book has a title, an author and an ISBN. A member has a name and a member ID, and can borrow at most three books at a time. A book that is already on loan cannot be borrowed again until it is returned.

Then map the parts of the description to parts of the code:

| Look for | Becomes | From the description |
|---|---|---|
| Nouns that have their own data | classes | `Book`, `Member`, `Library` |
| Facts about each noun | instance attributes | `title`, `author`, `isbn`, `name`, `member_id`, `borrowed_books` |
| Facts shared by all objects of a kind | class attributes | `MAX_BOOKS = 3` |
| Verbs | methods | `borrow()`, `return_book()` |
| Rules ("at most", "cannot") | validation in methods; invariants | raise `ValueError` when the limit is reached |
| "has" relationships | composition | a `Library` has books and members; a `Member` has borrowed books |

Write a class when data and behaviour belong together and the data must follow rules. When there is no state to keep between calls, a plain function is the better choice; a class with only `__init__` and one other method can usually be replaced by a function.

Checklist for every class you write:

- [ ] The name is a noun in CapWords
- [ ] `__init__` creates every instance attribute and validates the input
- [ ] Mutable data (lists, dictionaries) is created in `__init__`, never as a class attribute
- [ ] Methods validate their input before changing any state
- [ ] There is a `__repr__`, and a `__str__` if end users will see the object

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `def recharge(amount):` inside a class, then `card.recharge(100)` | `TypeError: MetroCard.recharge() takes 1 positional argument but 2 were given` | `self` is missing from the method definition, but Python still passes the instance automatically | `def recharge(self, amount):` |
| `owner = owner` inside `__init__`, then `card.owner` | `AttributeError: 'MetroCard' object has no attribute 'owner'` | the value was assigned to a local variable, not to the object | `self.owner = owner` |
| `balance += amount` inside a method | `UnboundLocalError: cannot access local variable 'balance' where it is not associated with a value` | inside a method, attributes must be accessed through `self` | `self.balance += amount` |
| `def __int__(self, owner):` or `def _init_(...)`, then `MetroCard("Riya")` | `TypeError: MetroCard() takes no arguments` | the initialiser name is misspelt, so Python never finds `__init__` | `def __init__(self, owner):` with two underscores on each side |
| `MetroCard()` when `__init__` requires `owner` | `TypeError: MetroCard.__init__() missing 1 required positional argument: 'owner'` | a required argument was not passed when creating the object | `MetroCard("Riya")`, or give the parameter a default value |
| `MetroCard.recharge(500)` | `TypeError: MetroCard.recharge() missing 1 required positional argument: 'amount'` | the method was called on the class, so `500` became `self` | call it on an instance: `card.recharge(500)` |
| `print(card.summary)` | no error, prints `<bound method MetroCard.summary of ...>` | the parentheses are missing, so the method was not called | `print(card.summary())` |
| `return self.balance` inside `__str__` | `TypeError: __str__ returned non-string (type int)` | `__str__` and `__repr__` must return a string | `return f"Balance: {self.balance}"` |
| `return self` at the end of `__init__` | `TypeError: __init__() should return None, not 'MetroCard'` | `__init__` sets up the object; it must not return anything | remove the `return` statement |
| `songs = []` in the class body | no error, but every instance shares the same list | a mutable class attribute is shared by all instances | `self.songs = []` inside `__init__` |
| `self.cards_issued += 1` for a shared counter | no error, but the class counter never changes | assignment through `self` creates an instance attribute | `MetroCard.cards_issued += 1` |
| a method indented at the same level as `class` | `NameError` or `AttributeError` when you call it | the method is outside the class body, so it is a plain function | indent the method by 4 spaces inside the class |

---

## Summary

```python
class MetroCard:                          # class name in CapWords
    MINIMUM_FARE = 10                     # class attribute: shared, constant
    cards_issued = 0                      # class attribute: shared counter

    def __init__(self, owner, balance=0): # initialiser, runs on MetroCard(...)
        if balance < 0:                   # validate before creating state
            raise ValueError("Opening balance cannot be negative")
        self.owner = owner                # instance attribute
        self._balance = balance           # non-public attribute (convention)
        self.history = []                 # mutable data: always in __init__
        MetroCard.cards_issued += 1       # update a class attribute via the class

    def tap(self, fare):                  # command: changes state
        if fare > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= fare

    def current_balance(self):            # query: returns a value
        return self._balance

    def __str__(self):                    # for print(), str(), f"{obj}"
        return f"Card of {self.owner}: Rs. {self._balance}"

    def __repr__(self):                   # for repr(), !r, lists, debugging
        return f"MetroCard({self.owner!r}, {self._balance!r})"


card = MetroCard("Riya", 200)             # instantiation
card.tap(40)                              # same as MetroCard.tap(card, 40)
print(card)                               # uses __str__
print([card])                             # uses __repr__
isinstance(card, MetroCard)               # True
vars(card)                                # instance attributes as a dict
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print?

```python
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1


a = Counter()
b = Counter()
a.increment()
a.increment()
b.increment()
print(a.count, b.count)
```

**2.** A method is defined as `def add(self, x, y):`. How many arguments do you pass when you call it on an instance, and why?

**3.** What does this code print?

```python
class Team:
    members = []

    def __init__(self, name):
        self.name = name

    def join(self, person):
        self.members.append(person)


red = Team("Red")
blue = Team("Blue")
red.join("Asha")
blue.join("Ben")
print(len(red.members))
```

**4.** A class defines `__repr__` but not `__str__`. What does `print(obj)` show?

**5.** Why should a method such as `withdraw()` check the amount before subtracting it, rather than subtracting first and checking afterwards?

<details>
<summary>Answers</summary>

1. `2 1`. Each instance has its own `count` attribute, created in `__init__`.
2. Two. Python passes the instance as `self` automatically, so you pass only `x` and `y`: `obj.add(3, 4)`.
3. `2`. `members` is a mutable class attribute, so both teams share one list. Create `self.members = []` in `__init__` instead.
4. The text returned by `__repr__`. When `__str__` is missing, Python falls back to `__repr__`.
5. If the method subtracts first and then raises an exception, the object is left in a bad state, such as a negative balance. Checking first means a rejected call changes nothing.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
