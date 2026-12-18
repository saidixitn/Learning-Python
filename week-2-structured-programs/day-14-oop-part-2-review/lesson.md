# Day 14: Object-Oriented Programming, Part 2, and Week 2 Review

Day 13 covered how to define a single class. Real programs usually contain families of related classes: a shop, for example, accepts payments by UPI, by card and in cash, and each kind shares most of its behaviour with the others. This lesson covers the tools Python provides for such families and for classes in general:

- **Inheritance**: a class reuses another class and defines only what is different.
- **Polymorphism**: one piece of code works with objects of many related classes.
- **Properties**: attributes whose reads and writes run code, for example validation.
- **Special methods**: methods that make your objects work with `+`, `==`, `<`, `len()` and `in`.
- **Dataclasses**: classes for which Python generates the repetitive methods.

Every library in Weeks 3 and 4 is built on these features, from the model classes in scikit-learn to the `DataFrame` in pandas. The second half of the lesson reviews Week 2 and ends with the Week 2 test.

**Time:** about 4 hours

## Objectives

By the end of this lesson you will be able to:

- Create a subclass that inherits from a base class and overrides some of its methods
- Use `super()` to extend, rather than replace, the parent's behaviour
- Write code that works with many related classes through polymorphism and duck typing
- Use `@property` to create read-only attributes, validated attributes and computed attributes
- Implement special methods so that objects support `+`, `==`, `<`, `len()` and `in`
- Define dataclasses with defaults, `default_factory`, validation, ordering and immutability
- Choose between inheritance and composition
- Combine every topic of Week 2 in one program and pass the Week 2 test

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Inheritance** | A mechanism by which a class receives all the attributes and methods of an existing class | `class CardPayment(Payment):` |
| **Base class** (parent class, superclass) | The class that another class inherits from | `Payment` |
| **Subclass** (child class) | A class that inherits from another class and adds to or changes its behaviour | `CardPayment` |
| **"Is-a" relationship** | The relationship that inheritance models: every instance of the subclass is also an instance of the base class | a card payment is a payment |
| **Method overriding** | Defining a method in a subclass with the same name as a method in the base class, so that the subclass version is used for its instances | `fee()` in `CardPayment` |
| **`super()`** | A built-in function that, inside a method, returns an object through which the base class's methods are called on the current instance | `super().__init__(amount)` |
| **Method resolution order (MRO)** | The fixed order in which Python searches a class and its base classes for an attribute | `CardPayment`, `Payment`, `object` |
| **`object`** | The class at the root of every class hierarchy; it supplies the default special methods | default `__repr__` |
| **`issubclass()`** | A built-in function that checks whether one class inherits, directly or indirectly, from another | `issubclass(CardPayment, Payment)` |
| **Polymorphism** | The ability of the same code to work with objects of different classes because they provide methods with the same name | `payment.total()` on any payment |
| **Duck typing** | Python's convention of relying on the methods an object provides rather than on its class | any object with `total()` works |
| **`NotImplementedError`** | The exception a base-class method raises to state that every subclass must provide its own version of the method | `raise NotImplementedError` |
| **Property** | A method that is accessed like an attribute, without parentheses, so that reading or assigning the attribute runs code | `card.balance` |
| **Getter** | The property method that runs when the attribute is read | `@property def price(self):` |
| **Setter** | The property method that runs when the attribute is assigned; usually it validates the new value | `@price.setter` |
| **Computed attribute** | A read-only property whose value is calculated from other attributes each time it is read | `price_with_gst` |
| **Operator overloading** | Defining special methods so that operators such as `+` or `<` work with instances of your own class | `__add__`, `__lt__` |
| **`NotImplemented`** | A special value that an arithmetic or comparison method returns to signal that it does not support the other operand's type | `return NotImplemented` |
| **Dataclass** | A class decorated with `@dataclass`, for which Python generates `__init__`, `__repr__` and `__eq__` from the declared fields | `@dataclass class Order:` |
| **Field** (dataclass) | One attribute declared in a dataclass body as a name with a type hint | `amount: float` |
| **Type hint** | An annotation after a name, written with a colon, that states the expected type; Python does not enforce it at runtime (Day 16 covers type hints in full) | `customer: str` |
| **`default_factory`** | A function that a dataclass calls to create a new default value for each instance | `field(default_factory=list)` |
| **`__post_init__`** | A method that a dataclass calls automatically at the end of its generated `__init__`; the place for validation | checking that an amount is positive |
| **Frozen dataclass** | A dataclass whose fields cannot be reassigned after creation, declared with `@dataclass(frozen=True)` | a version number |
| **`asdict()`** | A function in the `dataclasses` module that converts a dataclass instance into a dictionary | `asdict(order)` |
| **"Has-a" relationship** | The relationship that composition (Day 13) models: one object holds another as an attribute | a cart has cart lines |

Terms from earlier lessons: **class**, **instance**, **`self`**, **special method**, **`__str__`**, **`__repr__`**, **encapsulation**, **invariant** and **composition** (Day 13). **Base classes** and **subclasses** first appeared on Day 10, where the built-in exceptions form a hierarchy. This lesson shows how to design hierarchies of your own.

## Recall

1. Inside a method, what does `self` refer to?
2. Why must a list attribute be created inside `__init__` rather than in the class body?
3. You print a list of your own objects. Which special method controls how each object is shown: `__str__` or `__repr__`?

<details>
<summary>Answers</summary>

1. The instance the method was called on. In `card.tap(40)`, `self` is `card`.
2. A list in the class body is a class attribute, shared by every instance, so a change made through one object appears in all of them. A list created in `__init__` belongs to one instance.
3. `__repr__`. Containers always display their elements with `__repr__`.

</details>

---

## 1. Week 2 on One Page

| Day | Topic | Core idea |
|---|---|---|
| 8 | Functions | `def` gives a block of code a name. Parameters receive arguments, and default values make some of them optional; `return` sends a value back. Variables created inside a function are local to it. A function should do one job and have a docstring. |
| 9 | Advanced arguments and comprehensions | `*args` and `**kwargs` accept any number of arguments, and keyword-only parameters make calls clear. A mutable default is shared by every call. Names are found by the LEGB rule. Comprehensions build lists, dicts and sets in one expression; `lambda` with `key=` customises sorting. |
| 10 | Exceptions | `try`/`except`/`else`/`finally` handles errors you can anticipate. `raise` reports invalid input. Custom exceptions name the problems of your own program. Catch specific exceptions only. |
| 11 | Files | `pathlib.Path` builds file paths. `with open(..., encoding="utf-8")` closes the file automatically. The `csv` and `json` modules read and write structured data. |
| 12 | Modules, virtual environments and Git | `import` reuses code across files. The main guard, `if __name__ == "__main__":`, separates script code from importable code. A virtual environment isolates a project's packages, `requirements.txt` pins their versions, `.env` keeps secrets out of the code, and Git records the history of every change. |
| 13 | Object-oriented programming, Part 1 | A class bundles data (attributes) with behaviour (methods). `__init__` sets up each instance, and `self` is that instance. Validate before changing state. |
| 14 | Object-oriented programming, Part 2 | Inheritance reuses and specialises a class. Polymorphism lets one loop handle many types. Properties attach rules to attributes, special methods connect objects to operators, and dataclasses remove repetitive code. |

At the start of Week 2, programs were single scripts that ran from top to bottom. By the end of it, a program can be split into functions, modules and classes; it can reject invalid input with exceptions, persist data in files, and live in a project with its own virtual environment and Git history. That is the structure of most production Python code.

---

## 2. Inheritance: Reusing and Specialising a Class

In object-oriented programming, **inheritance** is a mechanism by which a class, the **subclass**, receives all the attributes and methods of another class, the **base class**. The subclass then adds new methods or replaces existing ones. It is used when several classes share most of their code: the shared code is written once in the base class, and each subclass contains only what is different.

![The Payment class hierarchy. Payment, the base class, defines __init__(amount), fee() returning 0, total() and receipt(). Three subclasses inherit from it. CashOnDelivery overrides only fee(), returning 40. UPIPayment extends __init__ with super() to add upi_id. CardPayment extends __init__ to add last_four, overrides fee() to charge 2 percent, and extends receipt(). Everything a subclass does not define comes from Payment.](images/inheritance.svg)

![How cash.total() is found. cash is a CashOnDelivery object. Python looks for total in CashOnDelivery, does not find it, and goes up to Payment, where it finds total(), which runs self.amount + self.fee(). self is still cash, so the search for fee starts again at CashOnDelivery and finds its fee(), which returns 40. The total is 1200 + 40 = 1240. The search order is CashOnDelivery, then Payment, then object.](images/method-lookup.svg)

Consider an online shop that accepts several kinds of payment. Every payment has an amount, a fee and a total, and produces a receipt; only the fee rule differs. Writing a complete class for each kind would duplicate the validation, the total and the receipt, and a bug fixed in one copy would remain in the others.

```python
class Payment:
    def __init__(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.amount = amount

    def fee(self):
        return 0

    def total(self):
        return self.amount + self.fee()

    def receipt(self):
        kind = type(self).__name__
        return f"{kind:<15} Rs. {self.amount:>8,.2f} + fee Rs. {self.fee():>6,.2f} = Rs. {self.total():>8,.2f}"


class CashOnDelivery(Payment):
    HANDLING_FEE = 40

    def fee(self):
        return self.HANDLING_FEE


online = Payment(1200)
cash = CashOnDelivery(1200)
print(online.receipt())
print(cash.receipt())
print(isinstance(cash, CashOnDelivery), isinstance(cash, Payment))
print(issubclass(CashOnDelivery, Payment))
```

Output:

```
Payment         Rs. 1,200.00 + fee Rs.   0.00 = Rs. 1,200.00
CashOnDelivery  Rs. 1,200.00 + fee Rs.  40.00 = Rs. 1,240.00
True True
True
```

How it works:

- `class CashOnDelivery(Payment):` declares `CashOnDelivery` as a subclass of `Payment`; the base class goes in parentheses after the class name. Day 10 used the same syntax: `class InsufficientFundsError(Exception):` is a subclass of `Exception`.
- `CashOnDelivery` defines only `fee()`. It inherits `__init__`, `total()` and `receipt()` from `Payment`, so `CashOnDelivery(1200)` runs the validation in `Payment.__init__`.
- Defining a method in a subclass with the same name as one in the base class is called **method overriding**. For `CashOnDelivery` instances, the subclass's `fee()` is used.
- `type(self).__name__` is the name of the instance's own class, which is why the second receipt shows `CashOnDelivery`.
- `isinstance(cash, Payment)` is `True`. Inheritance models an **"is-a"** relationship: a cash-on-delivery payment is a payment, so it can be used anywhere a `Payment` is expected. `issubclass()` performs the same check on classes.

### Key point: `self` is always the actual instance

`total()` is defined in the base class and calls `self.fee()`. When `cash.total()` runs, `self` is the `CashOnDelivery` instance, so the lookup for `fee` starts in `CashOnDelivery` and finds the overriding version. Code in a base class therefore calls the subclass's methods. This is a common design: the base class defines the algorithm (total = amount + fee), and each subclass supplies only the step that differs.

### How Python finds a method

When you access an attribute such as `cash.total`, Python searches the instance first, then its class, then that class's base class, and so on up the hierarchy. The order of classes searched is the **method resolution order (MRO)**, and every class stores it in `__mro__`:

```python
print(CashOnDelivery.__mro__)
```

Output:

```
(<class '__main__.CashOnDelivery'>, <class '__main__.Payment'>, <class 'object'>)
```

The last entry is **`object`**, the root of every class hierarchy. Every class inherits from `object` even when the class statement does not name it. The default `__repr__` seen on Day 13 (`<__main__.MetroCard object at 0x...>`) is defined in `object`, and so is the default `__eq__`, which compares identity (Section 6).

---

## 3. Extending the Parent with `super()`

The built-in function **`super()`**, called inside a method, gives access to the base class's version of a method for the current instance. It is used when a subclass needs to extend a method rather than replace it.

![Inside UPIPayment.__init__, super().__init__(amount) calls Payment.__init__, which checks and stores self.amount. The child then adds self.upi_id, so UPIPayment(850, "riya@okbank") has amount 850 from the parent and upi_id from the child.](images/super-init.svg)

The typical case is `__init__`. A UPI payment needs a UPI ID and a card payment needs the last four digits of the card, so each subclass defines its own `__init__`. An overriding `__init__` replaces the base class's one completely, so without further action the amount would never be validated or stored. Calling `super().__init__(amount)` runs the base class's initialisation first, and the subclass then adds its own attributes.

```python
class UPIPayment(Payment):
    def __init__(self, amount, upi_id):
        super().__init__(amount)                 # the parent validates and stores the amount
        if "@" not in upi_id:
            raise ValueError(f"Invalid UPI ID: {upi_id!r}")
        self.upi_id = upi_id


class CardPayment(Payment):
    FEE_RATE = 0.02

    def __init__(self, amount, last_four):
        super().__init__(amount)
        self.last_four = last_four               # store only the last four digits, never the full number

    def fee(self):
        return round(self.amount * self.FEE_RATE, 2)

    def receipt(self):
        return super().receipt() + f" (card ending {self.last_four})"


upi = UPIPayment(850, "riya@okbank")
card = CardPayment(2400, "4821")
print(upi.receipt())
print(card.receipt())

try:
    UPIPayment(500, "riya.okbank")
except ValueError as error:
    print(f"Rejected: {error}")
```

Output:

```
UPIPayment      Rs.   850.00 + fee Rs.   0.00 = Rs.   850.00
CardPayment     Rs. 2,400.00 + fee Rs.  48.00 = Rs. 2,448.00 (card ending 4821)
Rejected: Invalid UPI ID: 'riya.okbank'
```

How it works:

- `super().__init__(amount)` calls `Payment.__init__` on the current instance. The base class validates the amount and creates `self.amount`; the subclass then adds `upi_id` or `last_four`.
- Call `super().__init__(...)` as the **first** statement of the subclass's `__init__`, so the base class's attributes exist before the subclass code uses them.
- `CardPayment.receipt()` calls `super().receipt()` to get the base class's text and appends the card details. This is the general pattern for extending a method: run the base version, then add to its result.
- Do not pass `self` to `super().__init__()`. `super()` is already bound to the current instance, so Python supplies `self`.

If `super().__init__(amount)` is omitted, the instance has no `amount` attribute, and the error appears only later, when a method reads it: `AttributeError: 'UPIPayment' object has no attribute 'amount'`.

`CardPayment` deliberately stores only the last four digits. Payment-industry rules forbid storing full card numbers in ordinary application data, and deciding what a class must **not** store is part of its design.

---

## 4. Polymorphism: One Interface, Many Forms

In object-oriented programming, **polymorphism** is the ability of the same code to operate on objects of different classes, because those classes provide methods with the same names. The calling code depends only on the shared interface (here, `receipt()` and `total()`), not on the concrete class. All the payment classes provide these methods, so one loop processes every kind of payment without checking which kind it is:

![The same call, payment.receipt(), runs a different version for each class: UPIPayment adds a fee of Rs. 0, CardPayment adds 2 percent, and CashOnDelivery adds Rs. 40.](images/polymorphism.svg)

```python
payments = [
    UPIPayment(850, "riya@okbank"),
    CardPayment(2400, "4821"),
    CashOnDelivery(560),
]

for payment in payments:
    print(payment.receipt())

collected = sum([payment.total() for payment in payments])
print(f"Collected today: Rs. {collected:,.2f}")
```

Output:

```
UPIPayment      Rs.   850.00 + fee Rs.   0.00 = Rs.   850.00
CardPayment     Rs. 2,400.00 + fee Rs.  48.00 = Rs. 2,448.00 (card ending 4821)
CashOnDelivery  Rs.   560.00 + fee Rs.  40.00 = Rs.   600.00
Collected today: Rs. 3,898.00
```

The call `payment.receipt()` runs a different method for each object, selected by the object's class at runtime. The loop contains no `if` statements that test the type. When the shop adds a new kind of payment, the change is one new subclass; this loop, and every other function written against the `Payment` interface, works with it unchanged.

### Duck typing

Python does not require the objects to share a base class. A call such as `payment.receipt()` succeeds for any object that has a `receipt()` method, so an object that is not a `Payment` still works in the loop if it provides `receipt()` and `total()`:

```python
class GiftVoucher:
    def __init__(self, code, value):
        self.code = code
        self.value = value

    def total(self):
        return self.value

    def receipt(self):
        return f"{'GiftVoucher':<15} code {self.code}, value Rs. {self.value:,.2f}"


payments.append(GiftVoucher("DIWALI500", 500))
for payment in payments[2:]:
    print(payment.receipt())
```

Output:

```
CashOnDelivery  Rs.   560.00 + fee Rs.  40.00 = Rs.   600.00
GiftVoucher     code DIWALI500, value Rs. 500.00
```

This convention is called **duck typing**: code relies on the methods an object provides, not on its class. (The name comes from the phrase "if it walks like a duck and quacks like a duck, it is a duck".) Built-in Python works the same way. A `for` loop accepts lists, strings, dictionaries and open files because each of them supports iteration, not because they share a base class.

scikit-learn (Days 25 and 26) is designed around this idea. Every model class provides `fit()` and `predict()`, so replacing one model with another is a one-line change, and the training and evaluation code stays the same.

### Requiring subclasses to provide a method

Sometimes a base class has no sensible default for a method. A base class for notifications cannot know how to deliver a message; only its subclasses (email, SMS) can. In that case the base method raises **`NotImplementedError`**, which documents that every subclass must override it:

```python
class Notifier:
    def send(self, message):
        raise NotImplementedError("Subclasses must implement send()")


class EmailNotifier(Notifier):
    def __init__(self, address):
        self.address = address

    def send(self, message):
        return f"Email to {self.address}: {message}"


class SMSNotifier(Notifier):
    MAX_LENGTH = 24

    def __init__(self, phone):
        self.phone = phone

    def send(self, message):
        return f"SMS to {self.phone}: {message[:self.MAX_LENGTH]}"


notifiers = [EmailNotifier("riya@example.com"), SMSNotifier("98765-43210")]
for notifier in notifiers:
    print(notifier.send("Your order #48213 is out for delivery"))
```

Output:

```
Email to riya@example.com: Your order #48213 is out for delivery
SMS to 98765-43210: Your order #48213 is out
```

If a new subclass does not define `send()`, the first call raises `NotImplementedError: Subclasses must implement send()`, which states exactly what is missing. (The standard library's `abc` module offers a stricter version of this pattern, abstract base classes, which refuse to create an instance of a subclass that is missing the method.)

---

## 5. Properties: Attributes with Rules

A **property** is a method that is accessed like an attribute, without parentheses. Reading the attribute runs one method (the getter), and assigning to it can run another (the setter). Properties let a class validate or compute a value while callers keep the plain `object.attribute` syntax.

![What the price property does for a Product called case. case.price = 349 runs the setter, which checks the value and stores self._price = 349. case.price = -10 runs the setter, which raises ValueError and stores nothing. Reading case.price runs the getter, which returns self._price, 349. Reading case.price_with_gst runs a getter that computes 411.82 each time.](images/property-gate.svg)

On Day 13, `MetroCard` kept its balance in `_balance` and exposed it through a method, `current_balance()`. That protects the data, but it makes callers write a method call for what is conceptually an attribute. With a property, callers write `card.balance`, and the class still controls how the value is read and changed.

Properties are created with `@property`. A line starting with `@` directly above a `def` is a **decorator**: it passes the function to another function, which returns a modified version. Day 17 covers decorators in detail; here it is enough to know that `@property` turns the method below it into a getter.

### A read-only attribute

```python
class MetroCard:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def recharge(self, amount):
        if amount <= 0:
            raise ValueError("Recharge amount must be positive")
        self._balance += amount


card = MetroCard("Riya", 200)
card.recharge(100)
print(card.balance)

try:
    card.balance = 5000
except AttributeError as error:
    print(f"Rejected: {error}")
```

Output:

```
300
Rejected: property 'balance' of 'MetroCard' object has no setter
```

`card.balance` calls the `balance()` method and evaluates to its return value. The property defines no setter, so assigning to it raises `AttributeError`. The balance is now readable as an attribute but can change only through `recharge()`, which enforces the rule.

### A checked attribute and a computed attribute

Every property has a **getter**, which runs when the attribute is read. It can also have a **setter**, which runs when the attribute is assigned. The setter is the natural place to validate the new value, because every assignment, including the one in `__init__`, passes through it.

```python
class Product:
    GST_RATE = 0.18

    def __init__(self, name, price):
        self.name = name
        self.price = price                  # this assignment runs the setter below

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError(f"Price cannot be negative, got {value}")
        self._price = value

    @property
    def price_with_gst(self):
        return round(self._price * (1 + self.GST_RATE), 2)


case = Product("Phone case", 299)
print(case.price, case.price_with_gst)

case.price = 349
print(case.price, case.price_with_gst)

for bad_price in (-10, -1):
    try:
        case.price = bad_price
    except ValueError as error:
        print(f"Rejected: {error}")
print(case.price)
```

Output:

```
299 352.82
349 411.82
Rejected: Price cannot be negative, got -10
Rejected: Price cannot be negative, got -1
349
```

How it works:

- `@property` above `price()` defines the getter. `@price.setter` above a second method with the same name defines the setter.
- The value itself is stored in `self._price`. The property and the stored attribute must have **different names**: if the setter assigned `self.price = value`, the assignment would call the setter again, recursively, until Python raised `RecursionError`.
- In `__init__`, `self.price = price` goes through the setter, so a `Product` with a negative price cannot be created.
- `price_with_gst` is a **computed attribute**: a property with only a getter, recalculated on every read, so it always reflects the current price.

The usual practice in Python is to start with plain attributes and convert one to a property only when it needs a rule. Callers write `case.price` in both cases, so the change does not affect any other code. This is why idiomatic Python rarely contains `get_price()` and `set_price()` methods.

---

## 6. Special Methods: Making Objects Work with Operators

A **special method** (also called a dunder method, for the double underscores) is a method that Python calls implicitly to implement an operator or a built-in function. `a + b` is executed as `a.__add__(b)`, and `len(a)` as `a.__len__()`. Defining these methods in your own class is called **operator overloading**: it gives operators a meaning for your objects. Day 13 used three special methods: `__init__`, `__str__` and `__repr__`.

![Python turns operators into special method calls. song_a + song_b becomes song_a.__add__(song_b), which returns Duration(8, 15), printed as 8:15. Duration(3, 30) == Duration(0, 210) becomes a call to __eq__, which returns True. len(focus) becomes focus.__len__(), which returns 3. "Deep Work" in focus becomes focus.__contains__("Deep Work"), which returns True.](images/operator-translate.svg)

Without special methods, a class supports very little. The default `==`, inherited from `object`, compares identity rather than values:

```python
class Duration:
    def __init__(self, minutes=0, seconds=0):
        self.total_seconds = minutes * 60 + seconds


print(Duration(3, 30) == Duration(3, 30))
```

Output:

```
False
```

Both objects represent three and a half minutes, but they are two separate objects, and the default `__eq__` returns `True` only for the same object. The full version below defines arithmetic, equality, ordering and display:

```python
class Duration:
    def __init__(self, minutes=0, seconds=0):
        self.total_seconds = minutes * 60 + seconds

    def __repr__(self):
        minutes, seconds = divmod(self.total_seconds, 60)
        return f"Duration({minutes}, {seconds})"

    def __str__(self):
        minutes, seconds = divmod(self.total_seconds, 60)
        return f"{minutes}:{seconds:02d}"

    def __add__(self, other):
        return Duration(seconds=self.total_seconds + other.total_seconds)

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self.total_seconds == other.total_seconds

    def __lt__(self, other):
        return self.total_seconds < other.total_seconds


song_a = Duration(3, 45)
song_b = Duration(4, 30)
print(song_a + song_b)
print(Duration(3, 30) == Duration(0, 210))
print(song_a < song_b)

songs = [Duration(4, 10), Duration(2, 55), Duration(3, 45)]
print(sorted(songs))
print(max(songs))
```

Output:

```
8:15
True
True
[Duration(2, 55), Duration(3, 45), Duration(4, 10)]
4:10
```

How it works:

- `divmod(a, b)` returns the pair `(a // b, a % b)`, so `divmod(225, 60)` is `(3, 45)`: 3 minutes and 45 seconds.
- Python executes `song_a + song_b` as `song_a.__add__(song_b)`, which returns a **new** `Duration`. As with `3 + 4`, addition must not modify either operand.
- `==` calls `__eq__`. If the other operand is not a `Duration`, the method returns the special value **`NotImplemented`** to signal that it does not support that type. Python then tries the other operand's `__eq__` and, if that also declines, falls back to an identity comparison, so `Duration(3, 0) == 180` gives `False` instead of raising an error.
- `sorted()`, `min()` and `max()` compare elements with `<`, so defining `__lt__` makes a list of durations sortable.

### Container behaviour: `len()` and `in`

Classes that hold a collection can support the same built-in operations as lists and dictionaries:

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = {}                      # title -> Duration

    def add(self, title, duration):
        self.tracks[title] = duration

    def __len__(self):
        return len(self.tracks)

    def __contains__(self, title):
        return title in self.tracks

    def total_time(self):
        total = Duration()
        for duration in self.tracks.values():
            total = total + duration
        return total


focus = Playlist("Focus")
focus.add("Morning Rain", Duration(3, 45))
focus.add("Deep Work", Duration(5, 20))
focus.add("Slow Tide", Duration(4, 10))

print(len(focus))
print("Deep Work" in focus, "Loud Song" in focus)
print(f"Total: {focus.total_time()}")
```

Output:

```
3
True False
Total: 13:15
```

`len(focus)` calls `focus.__len__()`, and `"Deep Work" in focus` calls `focus.__contains__("Deep Work")`. Code that uses a `Playlist` can therefore treat it like a built-in container without knowing that the tracks are stored in a dictionary.

### Common special methods

| You write | Python calls |
|---|---|
| `a + b`, `a - b`, `a * b` | `a.__add__(b)`, `a.__sub__(b)`, `a.__mul__(b)` |
| `a @ b` | `a.__matmul__(b)` (matrix multiplication in NumPy, Day 19) |
| `a == b`, `a < b`, `a <= b` | `a.__eq__(b)`, `a.__lt__(b)`, `a.__le__(b)` |
| `len(a)` | `a.__len__()` |
| `x in a` | `a.__contains__(x)` |
| `a[key]` | `a.__getitem__(key)` |
| `for x in a` | `a.__iter__()` (Day 17) |
| `str(a)`, `print(a)` | `a.__str__()` |
| `repr(a)` | `a.__repr__()` |

This table explains much of the syntax of the data libraries. In NumPy, `prices * 1.18` multiplies every element because arrays define `__mul__`. In pandas, `df["price"]` selects a column because `DataFrame` defines `__getitem__`.

One consequence to remember: a class that defines `__eq__` without also defining `__hash__` becomes **unhashable**. Its instances can no longer be stored in a set or used as dictionary keys (Day 6), and trying raises a `TypeError` that mentions `unhashable type: 'Duration'`. Frozen dataclasses, covered in the next section, provide both methods.

---

## 7. Dataclasses: Less Code for Classes That Hold Data

A **dataclass** is a class decorated with `@dataclass` from the standard-library `dataclasses` module. You declare the fields with type hints, and Python generates `__init__`, `__repr__` and `__eq__` from them. Dataclasses are intended for classes whose main job is to hold data, such as an order, a transaction, a configuration or one row of a CSV file, where writing these methods by hand means repeating every attribute name three times.

![The @dataclass Order lists five fields: order_id: int, customer: str, amount: float, items: list[str] = field(default_factory=list) and status: str = "placed". From them Python writes __init__, which takes the fields in order; __repr__, which shows Order(order_id=48213, ...); and __eq__, which says two orders are equal when all fields are equal. __post_init__ runs right after __init__ and holds the validation.](images/dataclass-writes.svg)

```python
from dataclasses import dataclass, field, asdict


@dataclass
class Order:
    order_id: int
    customer: str
    amount: float
    items: list[str] = field(default_factory=list)
    status: str = "placed"

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError(f"Order amount must be positive, got {self.amount}")

    def mark_delivered(self):
        self.status = "delivered"


order = Order(48213, "Kavya", 640.0, ["Paneer roll", "Lassi"])
print(order)
print(order.customer, order.status)

same = Order(48213, "Kavya", 640.0, ["Paneer roll", "Lassi"])
print(order == same)

order.mark_delivered()
print(asdict(order))

try:
    Order(48214, "Dev", 0)
except ValueError as error:
    print(f"Rejected: {error}")
```

Output:

```
Order(order_id=48213, customer='Kavya', amount=640.0, items=['Paneer roll', 'Lassi'], status='placed')
Kavya placed
True
{'order_id': 48213, 'customer': 'Kavya', 'amount': 640.0, 'items': ['Paneer roll', 'Lassi'], 'status': 'delivered'}
Rejected: Order amount must be positive, got 0
```

How it works:

- `@dataclass` generates `__init__`, `__repr__` and `__eq__` from the **fields**: the names in the class body that have a **type hint**, such as `customer: str`.
- A type hint states the expected type of a value. Python does not check it at runtime; it documents intent and lets editors and type checkers find mistakes (Day 16). `list[str]` means "a list of strings".
- The generated `__init__` takes the fields in the order they are declared. Fields with a default must come after fields without one, as with function parameters.
- `items: list[str] = []` is rejected, because a single list would be shared by every instance, the same problem as the class-level `Playlist` list on Day 13. **`field(default_factory=list)`** calls `list()` to create a new empty list for each order.
- **`__post_init__`** runs at the end of the generated `__init__`. Validation goes there.
- A dataclass is an ordinary class in every other respect. It can have methods (`mark_delivered()`), properties and subclasses.
- **`asdict()`** converts an instance into a dictionary, which the `json` module (Day 11) can serialise.

### Saving and loading dataclasses as JSON

`asdict()` converts an instance into a dictionary, and `**` (Day 9) unpacks a dictionary into keyword arguments. Together they convert objects to JSON and back:

```python
import json

text = json.dumps(asdict(order))
print(text)

restored = Order(**json.loads(text))
print(restored == order)
```

Output:

```
{"order_id": 48213, "customer": "Kavya", "amount": 640.0, "items": ["Paneer roll", "Lassi"], "status": "delivered"}
True
```

`Order(**data)` passes each key of the dictionary as a keyword argument: `Order(order_id=48213, customer="Kavya", ...)`. Because `__post_init__` runs again, data loaded from a file is validated in the same way as data created in code. Today's project uses this pattern for storage.

### Ordering and immutability

Two decorator options cover common needs: `order=True` generates the comparison methods, and `frozen=True` makes instances immutable (their fields cannot be reassigned). Version numbers need both:

```python
@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


print("1.10.0" < "1.2.5")
print(Version(1, 10) < Version(1, 2, 5))

releases = [Version(2, 0), Version(1, 10), Version(1, 2, 5)]
print([str(version) for version in sorted(releases)])
print(len({Version(1, 2), Version(1, 2, 0)}))

try:
    releases[0].major = 3
except AttributeError as error:
    print(f"Rejected: {error}")
```

Output:

```
True
False
['1.2.5', '1.10.0', '2.0.0']
1
Rejected: cannot assign to field 'major'
```

How it works:

- Comparing versions as strings gives the wrong result. `"1.10.0" < "1.2.5"` is `True`, because strings are compared character by character and `"1"` sorts before `"2"`. Version numbers must be compared as numbers.
- `order=True` generates `__lt__`, `__le__`, `__gt__` and `__ge__`. Instances are compared field by field, in declaration order, in the same way as tuples, so `Version(1, 10)` is correctly greater than `Version(1, 2, 5)`.
- `frozen=True` creates a **frozen dataclass**: its fields cannot be reassigned after creation. An assignment raises `FrozenInstanceError`, a subclass of `AttributeError`, which is why `except AttributeError` catches it.
- Frozen dataclasses are hashable, so their instances can be stored in sets and used as dictionary keys. `Version(1, 2)` and `Version(1, 2, 0)` are equal, so the set contains one element.

### Regular class or dataclass?

| Use | When | Examples |
|---|---|---|
| a dataclass | the class mainly stores data, and the default `__init__`, `__repr__` and `__eq__` are what you want | an order, an expense, a setting, a record from a CSV file |
| a regular class | the class is mainly about behaviour, and the data must change only through methods | a bank account, a game, a database connection |

Pydantic, used on Day 27, defines models with the same field syntax as a dataclass but also **validates** the type hints at runtime. For example, it rejects `"abc"` for a field declared as `int`.

---

## 8. Composition or Inheritance?

Inheritance and composition (Day 13) are the two ways to reuse code between classes. Inheritance makes one class a specialised version of another; composition makes one object hold another as an attribute and delegate work to it. Choosing the wrong one is a common design error, and the deciding question is how the two concepts relate.

![Two ways to reuse code. Is-a, inheritance: a CardPayment is a Payment, written class CardPayment(Payment):. Has-a, composition: a Cart object holds CartLine objects in self.lines, and each CartLine holds a Product in self.product. Writing class Cart(Product) is wrong, because a cart is not a kind of product.](images/is-a-has-a.svg)

| Question | If yes | Example |
|---|---|---|
| Is every B a kind of A? ("is-a") | inheritance: `class B(A)` | a card payment **is a** payment |
| Does B contain or use an A? ("has-a") | composition: store an A as an attribute of B | a cart **has** cart lines; an order **has** a payment |

Common mistakes:

- **Inheriting only to reuse a method.** `class Cart(Product)` would give a cart a `price` and every other product attribute, which is meaningless. A cart holds products through its lines: `self.lines.append(CartLine(product, quantity))`.
- **Deep hierarchies.** `Payment -> OnlinePayment -> CardPayment -> CreditCardPayment -> PremiumCreditCardPayment` is hard to follow, because understanding one class requires reading five. Keep hierarchies to one or two levels.
- **Inheriting from `list` or `dict`** to add a few methods. These types have dozens of methods (`append`, `extend`, `insert`, `__setitem__` and more) that bypass your validation. Store a list as an attribute instead, as `Cart` did on Day 13.

When the relationship is unclear, prefer composition. It keeps classes small and independent, and the held object can be replaced without changing the class hierarchy.

---

## 9. Week 2 in One Program

The program below combines every topic of Week 2 in about 80 lines, structured the way small production tools usually are. Before reading each comment, identify which day the marked line comes from. Save it as `my-code/reading_log.py` and run it.

![The three layers of the reading log program. The script under if __name__ == "__main__": calls log.add(), log.read() and log.save(). ReadingLog, the logic layer, holds a list of Book objects, the data layer. save() writes the books to reading_log.json with asdict() and json.dump(), and _load() reads them back with json.load() and Book(**record). read() raises BookNotFoundError for an unknown title, and the script catches it.](images/reading-log-layers.svg)

```python
"""Reading log: all of Week 2 in one program."""
import json                                                # Day 12: standard library
from dataclasses import dataclass, asdict
from pathlib import Path

DATA_FILE = Path(__file__).parent / "reading_log.json"     # Day 11: pathlib


class BookNotFoundError(Exception):                        # Day 10: custom exception
    """Raised when a title is not in the reading log."""


@dataclass
class Book:                                                # Day 14: dataclass
    title: str
    pages: int
    pages_read: int = 0

    def __post_init__(self):                               # Day 14: validation
        if self.pages <= 0:
            raise ValueError(f"Pages must be positive, got {self.pages}")

    @property
    def percent(self):                                     # Day 14: computed attribute
        return round(self.pages_read / self.pages * 100)


class ReadingLog:                                          # Day 13: class
    def __init__(self, path=DATA_FILE):                    # Day 8: default value
        self.path = path
        self.books = self._load()

    def _load(self):
        try:                                               # Day 10: try/except
            with open(self.path, encoding="utf-8") as file:     # Day 11: with/open
                return [Book(**record) for record in json.load(file)]   # Day 9
        except FileNotFoundError:
            return []

    def save(self):
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump([asdict(book) for book in self.books], file, indent=2)

    def add(self, title, pages):
        self.books.append(Book(title, pages))

    def read(self, title, pages):                          # Day 8: function with return
        for book in self.books:
            if book.title.lower() == title.lower():
                book.pages_read = min(book.pages, book.pages_read + pages)
                return book
        raise BookNotFoundError(f"No book titled {title!r}")

    def report(self, *, finished_only=False):              # Day 9: keyword-only argument
        ranked = sorted(self.books, key=lambda book: book.percent, reverse=True)
        for book in ranked:
            if finished_only and book.percent < 100:
                continue
            print(f"{book.title:<18} {book.pages_read:>3}/{book.pages:<3} {book.percent:>3}%")


if __name__ == "__main__":                                 # Day 12: script entry point
    log = ReadingLog()
    log.add("The Silent River", 312)
    log.add("Code and Coffee", 198)
    log.read("code and coffee", 198)
    log.read("The Silent River", 120)
    try:
        log.read("Unknown Book", 10)
    except BookNotFoundError as error:
        print(f"Error: {error}")
    log.save()

    reloaded = ReadingLog()                                # a new object, loaded from the file
    reloaded.report()
    print("Finished:")
    reloaded.report(finished_only=True)
```

Output on the first run (the program saves `reading_log.json` next to itself; delete that file to start again):

```
Error: No book titled 'Unknown Book'
Code and Coffee    198/198 100%
The Silent River   120/312  38%
Finished:
Code and Coffee    198/198 100%
```

How it works:

- The program has three layers: data (`Book`), logic (`ReadingLog`) and the script at the bottom. The script runs only when the file is executed directly, so another module can `import` the classes without side effects.
- `_load()` treats a missing file as an empty log, so the first run works. `Book(**record)` rebuilds each book from its dictionary and validates it in `__post_init__`.
- `reloaded` is a new object built only from the JSON file. Its report confirms that saving and loading preserve the data.
- `read()` raises an exception instead of printing a message. The class reports the problem and the calling code decides how to handle it, so the same class can be reused in a menu program, a web API or a test.

Every construct in this program was introduced during Week 2.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| a subclass `__init__` without `super().__init__(amount)` | `AttributeError: 'UPIPayment' object has no attribute 'amount'` | the parent's `__init__` never ran, so its attributes were never created | call `super().__init__(amount)` first |
| `super.__init__(amount)` | `TypeError: descriptor '__init__' requires a 'super' object but received a 'int'` | `super` was not called; the parentheses are missing | `super().__init__(amount)` |
| `super().__init__(self, amount)` | `TypeError: Payment.__init__() takes 2 positional arguments but 3 were given` | `self` was passed twice: once by you, once automatically | `super().__init__(amount)` |
| `card.balance = 5000` on a read-only property | `AttributeError: property 'balance' of 'MetroCard' object has no setter` | the property has a getter but no setter | change the value through a method, or add a setter if assignment should be allowed |
| `card.balance()` | `TypeError: 'int' object is not callable` | a property is accessed without parentheses; `card.balance` is already the value | `card.balance` |
| `self.price = value` inside the `price` setter | `RecursionError: maximum recursion depth exceeded` | the setter assigns to itself, which calls the setter again without end | store the value in `self._price` |
| `items: list[str] = []` in a dataclass | `ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory` | a mutable default would be shared by all instances | `items: list[str] = field(default_factory=list)` |
| a field without a default after `items = field(...)` | `TypeError: non-default argument 'status' follows default argument` (newer Python versions add the field name: `'items'`) | fields with defaults must come after fields without defaults | move the field, or give it a default |
| `Order(1, "Kavya", 640.0)` when `@dataclass` is missing | `TypeError: Order() takes no arguments` | without the decorator, no `__init__` is generated | add `@dataclass` above the class |
| assigning to a field of a frozen dataclass | `dataclasses.FrozenInstanceError: cannot assign to field 'major'` | frozen instances cannot be changed | create a new instance with the new values |
| `sorted(products)` for a class without `__lt__` | `TypeError: '<' not supported between instances of 'Product' and 'Product'` | Python does not know how to order these objects | define `__lt__`, use `@dataclass(order=True)`, or pass `key=` |
| `{Duration(3, 0)}` for a class that defines `__eq__` | `TypeError: unhashable type: 'Duration'` (Python 3.14 words it as `cannot use 'Duration' as a set element (unhashable type: 'Duration')`) | defining `__eq__` removes the default hash | use `@dataclass(frozen=True)`, or do not store the objects in sets |

---

## Summary

```python
# Inheritance and super()
class Payment:
    def __init__(self, amount):
        self.amount = amount
    def fee(self):
        return 0
    def total(self):
        return self.amount + self.fee()      # uses the subclass's fee() if overridden

class CardPayment(Payment):                  # CardPayment is a Payment
    def __init__(self, amount, last_four):
        super().__init__(amount)             # extend the parent, do not replace it
        self.last_four = last_four
    def fee(self):                           # method overriding
        return round(self.amount * 0.02, 2)

for payment in [Payment(100), CardPayment(200, "4821")]:   # polymorphism
    print(payment.total())
isinstance(payment, Payment)                 # True for any payment subclass
issubclass(CardPayment, Payment)             # True
CardPayment.__mro__                          # method resolution order

# Properties
class Product:
    def __init__(self, price):
        self.price = price                   # goes through the setter
    @property
    def price(self):                         # getter: product.price
        return self._price
    @price.setter
    def price(self, value):                  # setter: product.price = 10
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value
    @property
    def price_with_gst(self):                # computed, read-only
        return round(self._price * 1.18, 2)

# Special methods: __add__ (+), __eq__ (==), __lt__ (<, sorted), __len__ (len), __contains__ (in)

# Dataclasses
from dataclasses import dataclass, field, asdict

@dataclass(order=True)                       # frozen=True makes it immutable and hashable
class Expense:
    amount: float
    category: str
    tags: list[str] = field(default_factory=list)   # never a bare [] default
    def __post_init__(self):                 # validation after the generated __init__
        if self.amount <= 0:
            raise ValueError("Amount must be positive")

data = asdict(Expense(250.0, "food"))        # object -> dict (ready for json.dump)
expense = Expense(**data)                    # dict -> object

# Design: "is-a" -> inheritance; "has-a" -> composition. Prefer composition when unsure.
```

---

## Self-Check: Week 2 Test

This test covers all of Week 2. Write down your answers before opening the answer key. Pass mark: 8 out of 10.

**1.** (Day 8) What does this code print?

```python
def apply_discount(price, percent):
    price = price * (1 - percent / 100)


total = 1000
result = apply_discount(total, 10)
print(total, result)
```

**2.** (Day 9) What does this code print?

```python
def load_files(*args, **kwargs):
    print(len(args), sorted(kwargs))


load_files("orders.csv", "returns.csv", skip_header=True, delimiter=";")
```

**3.** (Day 9) What does this code print?

```python
words = ["data", "ai", "model", "ml"]
print({word: len(word) for word in words if len(word) > 2})
print(sorted(words, key=len)[0])
```

**4.** (Day 10) What does this code print, and in what order?

```python
def to_int(text):
    try:
        number = int(text)
    except ValueError:
        print("invalid")
        return None
    else:
        print("valid")
        return number
    finally:
        print("checked")


print(to_int("42"))
```

**5.** (Day 11) A program opens an existing file with `open("notes.txt", "w", encoding="utf-8")`. What happens to the file's current content? Which mode adds to the end instead? Why is the file usually opened inside a `with` statement?

**6.** (Day 12) A file `pricing.py` ends with a block under `if __name__ == "__main__":`. What happens to that block when you run `python pricing.py`, and what happens when another file runs `import pricing`?

**7.** (Day 12) Name two things that must be listed in the `.gitignore` file of a Python project, and give the reason for each.

**8.** (Day 13) What does this code print?

```python
class Account:
    rate = 0.05

    def __init__(self, owner):
        self.owner = owner


asha = Account("Asha")
ben = Account("Ben")
asha.rate = 0.07
Account.rate = 0.06
print(asha.rate, ben.rate)
```

**9.** (Day 14) What does this code print?

```python
class Report:
    def __init__(self, title):
        self.title = title

    def extension(self):
        return "txt"

    def filename(self):
        return f"{self.title}.{self.extension()}"


class CSVReport(Report):
    def extension(self):
        return "csv"


class MonthlyCSVReport(CSVReport):
    def __init__(self, title, month):
        super().__init__(f"{title}-{month}")
        self.month = month


print(MonthlyCSVReport("sales", "2026-12").filename())
```

**10.** (Day 14) What does this code print?

```python
from dataclasses import dataclass, field


@dataclass
class Task:
    title: str
    tags: list[str] = field(default_factory=list)
    done: bool = False


first = Task("Write tests")
second = Task("Write tests")
first.tags.append("urgent")
print(first == second, second)
```

<details>
<summary>Answers</summary>

1. `1000 None`. Assigning to the parameter `price` rebinds a local name inside the function and does not affect `total`. The function has no `return` statement, so it returns `None`.
2. `2 ['delimiter', 'skip_header']`. Positional arguments are collected in the tuple `args`, and keyword arguments in the dictionary `kwargs`. `sorted()` on a dictionary returns its keys in sorted order.
3. `{'data': 4, 'model': 5}` and then `ai`. The comprehension keeps only words longer than 2 characters. `sorted()` is stable: elements with equal keys keep their original order, so `"ai"` stays before `"ml"`.
4. `valid`, then `checked`, then `42`. The `else` block runs because no exception occurred. `finally` always runs, even when the function is returning, and the returned value is printed last by the caller.
5. Mode `"w"` truncates the file, erasing its content as soon as it is opened. Mode `"a"` (append) writes at the end instead. `with` closes the file when the block ends, even if an exception is raised inside it.
6. With `python pricing.py`, the module's `__name__` is `"__main__"`, so the block runs. When the module is imported, `__name__` is `"pricing"`, so the block does not run.
7. Any two of: `.env`, because it holds secrets such as API keys; `.venv/`, because it is large, specific to one machine, and can be rebuilt from `requirements.txt`; `__pycache__/`, because it contains bytecode that Python regenerates automatically.
8. `0.07 0.06`. `asha.rate = 0.07` creates an instance attribute on `asha` that shadows the class attribute. `ben` has no instance attribute `rate`, so the lookup reaches the class attribute, which is now `0.06`.
9. `sales-2026-12.csv`. `MonthlyCSVReport.__init__` passes the combined title to `Report.__init__` through `super()`. `filename()` is inherited from `Report`, and inside it `self.extension()` is looked up starting from the instance's own class, `MonthlyCSVReport`; the first match in the MRO is `CSVReport.extension`.
10. `False Task(title='Write tests', tags=[], done=False)`. `default_factory=list` gives each task its own list, so only `first` has the tag. The generated `__eq__` compares all fields, and the `tags` fields differ.

</details>

With 8 or more correct answers, the Week 2 lessons are complete. Continue with [practice.md](practice.md).

With fewer than 8, return to the lesson for each question you missed and work through that section again before continuing.
