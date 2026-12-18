# Day 13: Object-Oriented Programming, Part 1

Until now, your programs have kept data in variables, lists and dictionaries, and kept behaviour in separate functions. As a program grows, the data and the functions that work on it drift apart, and nothing stops one part of the program from putting the data into an invalid state. This lesson introduces **object-oriented programming**: grouping data together with the behaviour that belongs to it, in a single unit called a class. You have used objects since Day 1; every string, list and dictionary is an object with its own methods. Today you learn to design your own types. This matters directly for AI engineering: a pandas `DataFrame`, a scikit-learn `LinearRegression` model and a FastAPI application are all objects created from classes, and a call such as `model.fit(X, y)` is simply a method call on an object. Once you understand classes, the documentation and error messages of these libraries become much easier to read.

**Time:** about 3 hours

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
| **Object-oriented programming (OOP)** | A way of organising code around objects, each of which combines data and the behaviour that works on that data | a `MetroCard` class with a `recharge()` method |
| **Object** | One concrete thing in memory that has a type, data and behaviour; in Python, every value is an object | `"Pune"`, `[1, 2]`, `card` |
| **Class** | A blueprint that defines what data its objects hold and what they can do | `class MetroCard:` |
| **Class body** | The indented block under the `class` line, which contains the class's attributes and methods | the methods of `MetroCard` |
| **CapWords** (PascalCase) | The PEP 8 naming style for classes: each word starts with a capital letter, with no underscores | `MetroCard`, `BankAccount` |
| **Instance** | An object created from a particular class | `card` is an instance of `MetroCard` |
| **Instantiation** | Creating an instance by calling the class as if it were a function | `MetroCard("Riya", 200)` |
| **Initialiser (`__init__`)** | The special method Python calls automatically right after a new instance is created, to give it its starting attributes | `def __init__(self, owner):` |
| **`self`** | The first parameter of every instance method; it refers to the instance the method was called on | `self.balance` |
| **Instance attribute** | A variable stored on one particular instance; each instance has its own copy | `self.balance = 200` |
| **Class attribute** | A variable defined directly in the class body; it is shared by all instances of the class | `MINIMUM_FARE = 10` |
| **Constant** | A value the program reads but never changes; by PEP 8 convention its name is written in UPPER_CASE | `NETWORK = "City Metro"` |
| **Instance method** | A function defined inside a class that works on one instance; called with dot notation | `card.recharge(500)` |
| **Bound method** | A method that has been looked up on an instance and is already attached to it, ready to be called | `card.recharge` (without parentheses) |
| **State** | The current values of all of an object's attributes | owner `"Riya"`, balance `225` |
| **Special method (dunder method)** | A method whose name begins and ends with two underscores; Python calls it automatically in specific situations | `__init__`, `__str__` |
| **`__str__`** | The special method that returns readable text for end users; used by `print()`, `str()` and f-strings | `Metro card of Riya (balance Rs. 200)` |
| **`__repr__`** | The special method that returns unambiguous text for developers; used by `repr()`, `!r` and when the object is inside a list or dict | `MetroCard(owner='Riya', balance=200)` |
| **`isinstance()`** | A built-in function that checks whether an object is an instance of a given class | `isinstance(card, MetroCard)` |
| **Identity** | Whether two names refer to the very same object in memory; tested with the `is` operator | `card_a is card_b` |
| **Encapsulation** | Keeping an object's data together with the rules that protect it, so that other code changes the data only through the object's methods | the balance changes only through `recharge()` and `tap()` |
| **Non-public attribute** | An attribute whose name begins with one underscore, meaning "internal: do not use it from outside the class" | `self._balance` |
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

Consider a metro smart card. It has an owner and a balance. You can recharge it, and the balance falls each time you tap it at a gate. With the tools from Weeks 1 and 2, you would store the card in a dictionary and write functions that receive it:

![A class is a blueprint. The BankAccount class describes owner, balance and deposit. Three objects made from it each hold their own data: Asha with 5000, Ravi with 1200 and Meera with 800.](images/class-objects.svg)

![Left: a dictionary card = {"owner": "Riya", "balance": 200} with separate functions recharge(card, amount) and tap(card, fare). Nothing stops card["balance"] = -5000, and the typo card["balnce"] = 300 silently adds a new key. Right: a MetroCard object keeps owner and balance together with its methods recharge() and tap(), and the methods can refuse invalid changes.](images/dict-vs-object.svg)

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

The program works, but it has four weaknesses that grow with the size of the program:

| Weakness | Consequence |
|---|---|
| The data and the functions are separate | Nothing in the code says that `tap()` belongs to this dictionary. In a large project the functions end up scattered across files. |
| There are no rules | Any line anywhere can set the balance to `-5000`. |
| Keys are plain strings | A misspelt key creates new data instead of raising an error. |
| Every function needs the data passed in | `recharge(card, 100)`, `tap(card, 40)`: the same argument is repeated in every call. |

**Object-oriented programming (OOP)** addresses all four. You define a **class**, which describes the data a metro card holds and the operations it supports. Each real card is then an **object** created from that class. The data and the operations travel together, and the class can refuse invalid changes.

### You have been using objects all along

In Python, every value is an object, and every object is created from a class. The built-in function `type()` (Day 2) tells you which one:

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

The word `class` in the output is meant literally: `str`, `list` and `dict` are classes, and each value is an **instance** of one of them. The string object `"pune"` holds data (its characters) and behaviour (methods such as `upper()`). Today you write classes of your own that work the same way.

A useful picture: a class is the design of a metro card, written once by the transport authority. Each card issued at a station is an object built from that design. All cards share the same design, but each has its own owner and its own balance.

---

## 2. Defining a Class and Creating Objects

The smallest possible class:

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

- `class MetroCard:` starts a class definition. The indented block below it is the **class body**. `pass` is a statement that does nothing; it is used here because a block cannot be empty.
- Class names use **CapWords** (also called PascalCase): each word starts with a capital letter and there are no underscores. This is the PEP 8 convention mentioned on Day 1. It lets a reader tell `MetroCard` (a class) apart from `metro_card` (a variable) at a glance.
- `MetroCard()` calls the class. Calling a class creates a new instance of it. This is called **instantiation**.
- `__main__.MetroCard` means "the class `MetroCard` defined in the module `__main__`". `__main__` is the name Python gives to the file you run directly (Day 12).
- **`isinstance()`** is a built-in function that checks whether an object is an instance of a given class. `isinstance(card_a, MetroCard)` returns `True` because `card_a` was created from `MetroCard`.
- `card_a is card_b` is `False`. The `is` operator (Day 9) tests **identity**: whether two names refer to the same object. Each call to `MetroCard()` creates a separate object, just as two cards issued at a station are two separate cards.

Keep the difference between `==` and `is` in mind: `==` asks "do these have equal values?", while `is` asks "are these the same object?". For objects of your own classes, `==` behaves like `is` until you teach the class how to compare values, which Day 14 shows.

---

## 3. `__init__` and `self`: Giving Each Object Its Data

An empty card is not useful. Each card needs an owner and a balance from the moment it is created. You provide them with the **initialiser**, a method named `__init__`:

![The MetroCard class builds two objects: MetroCard("Riya", 200) gives riya_card with owner Riya and balance 200, and MetroCard("Arjun", 50) gives arjun_card with owner Arjun and balance 50. Inside __init__, self is the object being built.](images/metro-card.svg)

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

`__init__` is a **special method** (also called a **dunder method**, short for "double underscore"): a method whose name begins and ends with two underscores. You never call `__init__` yourself. Python calls it automatically at the right moment.

Here is exactly what happens when Python evaluates `MetroCard("Riya", 200)`:

1. Python creates a new, empty `MetroCard` object.
2. Python calls `__init__`, passing the new object as `self`, `"Riya"` as `owner` and `200` as `balance`.
3. `self.owner = owner` creates an **instance attribute** named `owner` on that object and binds it to `"Riya"`. The same happens for `balance`.
4. Python returns the finished object, and the assignment binds it to the name `riya_card`.

### What `self` is

**`self`** is the first parameter of every method defined in a class, and it refers to the specific instance being worked on. When `__init__` runs for Riya's card, `self` is Riya's card; when it runs for Arjun's card, `self` is Arjun's card. That is how one piece of code can set up any number of different objects.

`self` is not a keyword. It is a parameter name like any other, but every Python developer uses the name `self`, and you should too.

### Two different `owner` names

Inside `__init__`, two similar names exist side by side, and confusing them is one of the most common beginner mistakes:

| Name | What it is | Where it lives | How long it lasts |
|---|---|---|---|
| `owner` | a parameter, a local variable of `__init__` (Day 8: scope) | inside the `__init__` call | until `__init__` returns |
| `self.owner` | an instance attribute | on the object | as long as the object exists |

If you write `owner = owner` instead of `self.owner = owner`, the value is assigned to the local variable and is lost when `__init__` ends. The object never receives an `owner` attribute, and you see an `AttributeError` later, when you try to read it.

### Default values and attributes that are not parameters

`__init__` accepts default values like any function (Day 8). It can also create attributes that are not parameters at all:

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

The built-in function `vars()` returns an object's instance attributes as a dictionary. Internally, an ordinary object stores its attributes in a dictionary, which is why the output looks exactly like the dictionaries of Day 6. `vars()` is useful when debugging: it shows the complete **state** of an object, meaning the current values of all its attributes.

`card.balance = 500` shows that attributes can be read and assigned from outside the object with dot notation. Section 7 explains why you usually should not change them this way.

---

## 4. Methods: Giving Objects Behaviour

An **instance method** is a function defined inside a class. It receives the instance as its first parameter, `self`, so it can read and change that instance's attributes.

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

- Each method is indented inside the class body, and each one lists `self` as its first parameter.
- `card.recharge(200)` calls the method on `card`. Python passes `card` as `self` and `200` as `amount`.
- Inside a method, every attribute is accessed through `self`: `self.balance`, `self.trips`. Writing just `balance` would refer to a local variable that does not exist.
- A method can call another method of the same object through `self`: `tap()` calls `self.can_pay(fare)`.
- The rejected tap raised a `ValueError` **before** changing anything, so the balance and trip count are unchanged. A payment app behaves the same way: a declined UPI payment must not deduct money. The rule to remember is: **validate first, then change the state**.

### What Python does with `self`

A method call on an instance is a shorter way of writing a call on the class, with the instance passed as the first argument:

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

Both lines do exactly the same thing. In `card.recharge(50)`, Python sees that `recharge` is defined in the class of `card`, and passes `card` as `self` automatically. This is why a method defined with one parameter after `self` is called with one argument.

### Two kinds of methods

| Kind | What it does | Returns | Examples |
|---|---|---|---|
| Command | changes the object's state | usually `None` | `recharge()`, `tap()` |
| Query | reports on the state without changing it | a value | `can_pay()`, `summary()` |

Keeping these two kinds separate makes code easier to reason about: you know that calling `summary()` can never change the balance.

### Forgetting the parentheses

```python
print(card.summary)
```

Output (the hexadecimal address will differ on your computer):

```
<bound method MetroCard.summary of <__main__.MetroCard object at 0x000001F2A3B4C5D0>>
```

`card.summary` without parentheses does not call the method. It gives you a **bound method**: the method already attached to `card`, waiting to be called. If you see `<bound method ...>` in your output, you forgot the `()`.

---

## 5. Class Attributes: Data Shared by All Instances

Some values are the same for every card: the name of the metro network or the minimum fare. Storing a copy on every object would waste memory and invite inconsistency. A **class attribute** is defined directly in the class body, outside any method, and is shared by all instances.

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

Names such as `NETWORK` and `MINIMUM_FARE` are written in UPPER_CASE because, by PEP 8 convention, that marks a **constant** (Day 8): a value that the program reads but never changes. `cards_issued` changes, so it uses lowercase.

### How Python finds an attribute

When you write `card_a.NETWORK`, Python searches in a fixed order:

1. The instance's own attributes (`vars(card_a)`). `NETWORK` is not there.
2. The class's attributes. `NETWORK` is found there, so its value is used.

This lookup order explains two behaviours that surprise beginners.

**Assigning through an instance does not change the class attribute.** It creates a new instance attribute that hides the class attribute for that one object:

```python
card_a.NETWORK = "Airport Line"
print(card_a.NETWORK, "|", card_b.NETWORK, "|", MetroCard.NETWORK)
```

Output:

```
Airport Line | City Metro | City Metro
```

This is why `__init__` updates the counter with `MetroCard.cards_issued += 1`, using the class name. If it used `self.cards_issued += 1`, Python would read the shared value, add 1, and then store the result as a new instance attribute on that one card. The class counter would stay at 0 forever.

**A mutable class attribute is shared by every instance.** This is one of the most frequent bugs in beginner code:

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

`self.songs.append(song)` does not assign anything; it reads `self.songs`, finds the single list on the class, and changes that list in place. Both playlists therefore share one list. This is the aliasing behaviour from Day 5, now at the level of a class.

The fix is to create the list inside `__init__`, so each instance gets its own:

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

Rule: use class attributes for constants and for values that genuinely belong to the whole class, such as a counter of issued cards. Anything that belongs to one object, especially a list or a dictionary, is created in `__init__`.

---

## 6. Displaying Objects: `__str__` and `__repr__`

Printing an object of your own class gives an unhelpful result by default:

```python
card = MetroCard("Riya", 200)
print(card)
```

Output (the address will differ):

```
<__main__.MetroCard object at 0x000001F2A3B4C5D0>
```

This default text shows only the class name and the memory address. You control how an object is displayed by defining two special methods:

- **`__str__`** returns readable text for the people who use the program. `print()`, `str()` and f-strings use it.
- **`__repr__`** returns unambiguous text for developers. Ideally it looks like the code that would recreate the object. `repr()`, the `!r` conversion flag (Day 7) and containers such as lists use it.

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

Notice the last line of output: printing a list shows each element's `__repr__`, not its `__str__`. Inside `__repr__`, `{self.owner!r}` puts quotes around the string, so the output reads `owner='Riya'`, exactly as you would type it.

Two rules:

- Both methods must **return** a string. They must not print it. If `__str__` returns a number, Python raises `TypeError: __str__ returned non-string (type int)`.
- If a class defines only `__repr__`, Python uses it for `str()` and `print()` as well. So if you write only one of the two, write `__repr__`.

Real-world note: when a production system logs an error, it often logs the `repr` of the objects involved. A good `__repr__` turns a log line such as `<Order object at 0x7f...>` into `Order(order_id=48213, status='failed')`, which can save hours of investigation. The neat table you see when you display a pandas `DataFrame` in Week 3 is produced by its `__repr__`.

---

## 7. Encapsulation: Protecting an Object's Data

Methods such as `recharge()` and `tap()` enforce rules, but the version in Section 4 still allows any code to bypass them with `card.balance = -5000`. **Encapsulation** means keeping an object's data together with the rules that protect it, so that other code changes the data only through the object's methods.

![Encapsulation. card keeps its balance in _balance, and outside code changes it only through methods. card.tap(40) passes the checks and takes the balance from 100 to 60. card.recharge(-50) is rejected by the check in recharge(), so nothing changes. card.current_balance() reads the balance and returns 60.](images/encapsulation.svg)

Python has no truly private attributes. Instead it relies on a convention: an attribute whose name begins with **one underscore** is a **non-public attribute**. It means "this is internal to the class; code outside the class should not read or change it directly". Python does not enforce the rule, but every Python developer, code reviewer and editor recognises it.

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

for bad_call in (lambda: card.recharge(-50), lambda: card.tap(5), lambda: MetroCard("Dev", -1)):
    try:
        bad_call()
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

- `__init__` validates the opening balance. An object should be valid from the moment it exists; otherwise every method would have to check whether the object was set up correctly.
- The balance is stored as `self._balance`. Code outside the class reads it through `current_balance()`, a query method.
- Every path that changes `_balance` passes through a method that checks the rules. Together these guarantee an **invariant**: a rule about the object's state that always holds. Here the invariant is "the balance is never negative".
- `self.MINIMUM_FARE` reads the class attribute through the instance, using the lookup order from Section 5.
- The loop runs three `lambda` functions (Day 9). Each `lambda:` has no parameters and wraps one invalid call, so nothing runs until `bad_call()` calls it inside the `try` block. This lets one `try`/`except` block test all three.

When you think about a class, ask: "What must always be true about this object?" Then make sure `__init__` establishes it and every method preserves it. This single habit prevents a large class of bugs.

Day 14 shows a cleaner way to expose a value such as the balance: the `@property` feature lets callers write `card.balance` while still preventing assignment.

A note on double underscores: a name such as `self.__balance` (two leading underscores, no trailing ones) triggers a feature called name mangling, which renames the attribute internally. It exists to prevent name clashes in inheritance, not to provide security. Use a single underscore for internal attributes.

---

## 8. Objects Working Together: Composition

Real programs contain several classes whose objects hold references to one another. Building an object out of other objects is called **composition**, and it models a "has-a" relationship: a cart has lines, and each line has a product.

![A Cart for Kavya holds three CartLine objects. Each CartLine has a quantity and a Product: Basmati rice at 450 times 2, Sunflower oil at 180 times 1, and Tea powder at 120 times 3.](images/composition.svg)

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

- Each class has one clear job. `Product` knows its name and price. `CartLine` knows its quantity and can compute its subtotal. `Cart` manages the lines and the bill.
- `line.product.name` follows a chain of attributes: from the line to its product, and from the product to its name. The last line of output follows the same chain to print one `Product`; because `Product` defines only `__repr__`, `print()` uses it.
- `item_total()` uses a list comprehension (Day 9) to collect every subtotal, and `sum()` adds them.
- `delivery_fee()` uses a conditional expression (Day 3) and two class attributes, so the business rule can be changed in one place.
- The `Cart` stores references to the `Product` objects, not copies (Day 5). If the price of `rice` changes, every cart that holds rice sees the new price on its next calculation. Whether that is what you want is a design decision; real shops usually copy the price into the line at the moment of purchase.

Notice how readable the final part is: `cart.add(rice, 2)` and `cart.print_bill()` read almost like a description of the task. Well-designed classes give your program a vocabulary that matches the problem.

---

## 9. Designing a Class

Before you write a class, describe the problem in a few sentences and read them carefully:

> A library lends books to members. Each book has a title, an author and an ISBN. A member has a name and a member ID, and can borrow at most three books at a time. A book that is already on loan cannot be borrowed again until it is returned.

Then extract the parts:

| Look for | Becomes | From the description |
|---|---|---|
| Nouns that have their own data | classes | `Book`, `Member`, `Library` |
| Facts about each noun | instance attributes | `title`, `author`, `isbn`, `name`, `member_id`, `borrowed_books` |
| Facts shared by all objects of a kind | class attributes | `MAX_BOOKS = 3` |
| Verbs | methods | `borrow()`, `return_book()` |
| Rules ("at most", "cannot") | validation in methods; invariants | raise `ValueError` when the limit is reached |
| "has" relationships | composition | a `Library` has books and members; a `Member` has borrowed books |

A class is worth creating when data and behaviour belong together and the data must follow rules. When there is no state to keep, a plain function is simpler and better. A class that has only `__init__` and one other method is often a function in disguise.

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
5. If the method subtracts first and then raises an exception, the object is left in an invalid state, such as a negative balance. Validating first guarantees that a rejected operation changes nothing, which keeps the object's invariant true.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
