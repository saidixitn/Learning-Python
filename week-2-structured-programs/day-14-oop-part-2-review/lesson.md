# Day 14: Object-Oriented Programming, Part 2, and Week 2 Review

Day 13 showed how to write one class. Real programs have families of related classes. For example, a payment can be made by UPI, by card or in cash. Today you learn:

- **inheritance**: one class reuses another and changes only what is different
- **polymorphism**: one piece of code works with many related classes
- **properties**: attributes with rules
- **special methods**: your objects work with `+`, `==` and `<`
- **dataclasses**: less repeated code for classes that mainly hold data

The libraries in Weeks 3 and 4 use all of these. The second half of the lesson reviews Week 2 and ends with the Week 2 test.

**Time:** about 3 hours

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
| **Inheritance** | A mechanism by which a new class receives all the attributes and methods of an existing class | `class CardPayment(Payment):` |
| **Base class** (parent class, superclass) | The class that another class inherits from | `Payment` |
| **Subclass** (child class) | A class that inherits from another class and can add to or change its behaviour | `CardPayment` |
| **"Is-a" relationship** | The relationship that inheritance models: every instance of the subclass is also an instance of the base class | a card payment is a payment |
| **Method overriding** | Defining a method in a subclass with the same name as a method in the base class, so that the subclass version is used | `fee()` in `CardPayment` |
| **`super()`** | A built-in function that gives access to the base class's methods from inside a subclass | `super().__init__(amount)` |
| **Method resolution order (MRO)** | The order in which Python searches a class and its base classes for an attribute | `CardPayment`, `Payment`, `object` |
| **`object`** | The class at the top of every hierarchy; every class inherits from it, and it supplies the default special methods | default `__repr__` |
| **`issubclass()`** | A built-in function that checks whether one class inherits from another | `issubclass(CardPayment, Payment)` |
| **Polymorphism** | The ability of one piece of code to work with objects of different classes through a shared method name | `payment.total()` on any payment |
| **Duck typing** | Python's approach of caring about what an object can do (its methods) rather than what class it is | any object with `total()` works |
| **`NotImplementedError`** | The exception a base-class method raises to say "every subclass must provide its own version of this method" | `raise NotImplementedError` |
| **Property** | A method that is accessed like an attribute, without parentheses, so that reading or assigning a value can run code | `card.balance` |
| **Getter** | The property method that runs when the attribute is read | `@property def price(self):` |
| **Setter** | The property method that runs when the attribute is assigned; usually used to validate the new value | `@price.setter` |
| **Computed attribute** | A property whose value is calculated from other attributes each time it is read | `price_with_gst` |
| **Operator overloading** | Defining special methods so that operators such as `+` or `<` work with your own objects | `__add__`, `__lt__` |
| **`NotImplemented`** | A special value that a comparison or arithmetic method returns to say "I do not support this other type" | `return NotImplemented` |
| **Dataclass** | A class decorated with `@dataclass`, for which Python generates `__init__`, `__repr__` and `__eq__` automatically from the listed fields | `@dataclass class Order:` |
| **Field** (dataclass) | One attribute declared in a dataclass, written as a name with a type hint | `amount: float` |
| **Type hint** | A note after a name, written with a colon, that states the expected type; Python does not enforce it at runtime (Day 16 covers type hints in full) | `customer: str` |
| **`default_factory`** | A function that a dataclass calls to create a fresh default value for each new instance | `field(default_factory=list)` |
| **`__post_init__`** | A method that a dataclass calls automatically right after its generated `__init__`; used for validation | checking that an amount is positive |
| **Frozen dataclass** | A dataclass whose fields cannot be changed after creation, written `@dataclass(frozen=True)` | a version number |
| **`asdict()`** | A function from the `dataclasses` module that converts a dataclass instance into a dictionary | `asdict(order)` |
| **"Has-a" relationship** | The relationship that composition (Day 13) models: one object contains another | a cart has products |

Terms you already know: **class**, **instance**, **`self`**, **special method**, **`__str__`**, **`__repr__`**, **encapsulation**, **invariant** and **composition** (Day 13). You met **base classes** and **subclasses** on Day 10, where the built-in exceptions form a family. Today you build families of your own.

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

At the start of Week 2 you wrote scripts that run from top to bottom. Now you can split a program into functions, modules and classes, handle bad input, save data in files, and manage a project with a virtual environment and Git.

---

## 2. Inheritance: Reusing and Specialising a Class

An online shop accepts several kinds of payment. Every payment has an amount, a fee and a total, and prints a receipt. Only the fee is different. A separate full class for each kind would repeat the same code, and a bug fixed in one copy would stay in the others.

![Inheritance. SavingsAccount and CurrentAccount are both kinds of Account. They inherit deposit and withdraw from Account and add their own features: interest for savings, an overdraft limit for current.](images/inheritance.svg)

![How cash.total() is found. cash is a CashOnDelivery object. Python looks for total in CashOnDelivery, does not find it, and goes up to Payment, where it finds total(), which runs self.amount + self.fee(). self is still cash, so the search for fee starts again at CashOnDelivery and finds its fee(), which returns 40. The total is 1200 + 40 = 1240. The search order is CashOnDelivery, then Payment, then object.](images/method-lookup.svg)

**Inheritance** solves this. You write the shared code once, in a **base class**. Then you create **subclasses** that get everything from it and change only what is different.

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

- `class CashOnDelivery(Payment):` makes `CashOnDelivery` a subclass of `Payment`. The base class goes in brackets after the name. You did this on Day 10: `class InsufficientFundsError(Exception):` is a subclass of `Exception`.
- `CashOnDelivery` defines only `fee()`. It gets `__init__`, `total()` and `receipt()` from `Payment`. So `CashOnDelivery(1200)` runs the check in `Payment.__init__`.
- Writing `fee()` again in the subclass is called **method overriding**. For cash-on-delivery objects, the subclass version is used.
- `type(self).__name__` is the name of the object's own class, so the receipt shows `CashOnDelivery`.
- `isinstance(cash, Payment)` is `True`. Inheritance means **"is-a"**: a cash-on-delivery payment *is a* payment, so you can use it anywhere a payment is expected. `issubclass()` does the same check on classes.

### Key point: `self` is always the real object

Look at `total()` in the base class. It calls `self.fee()`. When `cash.total()` runs, `self` is the `CashOnDelivery` object. So Python finds `fee()` in `CashOnDelivery` first. Code in the base class uses the subclass's methods. `Payment` sets out the steps (total = amount + fee), and each subclass fills in only the step that differs.

### How Python finds a method

Python looks in the object, then its class, then the base class, and so on upwards. This order is called the **method resolution order (MRO)**. Every class stores it:

```python
print(CashOnDelivery.__mro__)
```

Output:

```
(<class '__main__.CashOnDelivery'>, <class '__main__.Payment'>, <class 'object'>)
```

The last entry is **`object`**, the class at the top of every family. Every class inherits from `object`, even when you do not write it. The default `__repr__` from Day 13 (`<__main__.MetroCard object at 0x...>`) comes from `object`. So does the default `__eq__`, which checks identity (Section 6).

---

## 3. Extending the Parent with `super()`

Some payments need extra data. A UPI payment needs a UPI ID, and a card payment needs the last four digits of the card. So the subclass needs its own `__init__`. But a subclass `__init__` replaces the parent's one, so the amount is never checked or stored. The fix is **`super()`**. It calls the base class's method, so the subclass can **add to** it instead of replacing it.

![Inside UPIPayment.__init__, super().__init__(amount) calls Payment.__init__, which checks and stores self.amount. The child then adds self.upi_id, so UPIPayment(850, "riya@okbank") has amount 850 from the parent and upi_id from the child.](images/super-init.svg)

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

- `super().__init__(amount)` calls `Payment.__init__` for this object. The parent's check runs and `self.amount` is created. Then the subclass adds its own attributes.
- Call `super().__init__(...)` **first** in the subclass's `__init__`, so the parent's attributes exist before your code uses them.
- `CardPayment.receipt()` calls `super().receipt()` to get the parent's text, then adds to it: "do what the parent does, plus this".
- Do not pass `self` to `super().__init__()`. Python passes it for you.

If you forget `super().__init__(amount)`, the object has no `amount`. The error appears later: `AttributeError: 'UPIPayment' object has no attribute 'amount'`.

`CardPayment` stores only the last four digits on purpose. Real payment systems must not store full card numbers. Deciding what a class should **not** store is part of good design.

---

## 4. Polymorphism: One Interface, Many Forms

Every payment class has the same methods. So one loop can handle all of them without knowing which kind each one is:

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

This is **polymorphism** ("many forms"). The same call, `payment.receipt()`, does the right thing for each object, because each object has its own version of the method. The loop has no `if` to check the type. If the shop adds a new kind of payment later, you write one new subclass, and this loop works with it as it is.

### Duck typing

Python does not need the objects to share a base class. It only needs each object to have the methods being called. An object that is not a `Payment` still works in the loop if it has `receipt()` and `total()`:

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

This is called **duck typing**, from the saying "if it walks like a duck and quacks like a duck, it is a duck". Python asks "can this object do what I need?", not "what class is it?". This is why a `for` loop works on lists, strings, dictionaries and files alike.

scikit-learn (Days 25 and 26) works this way. Every model has `fit()` and `predict()` methods. You can swap one model for another by changing one line, and the rest of your code stays the same.

### Requiring subclasses to provide a method

Sometimes a base class has no sensible default. A base class for notifications cannot know how to send a message; only its subclasses can. So the base method raises **`NotImplementedError`**:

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

If a new subclass forgets `send()`, the first call raises `NotImplementedError: Subclasses must implement send()`, which names the problem clearly.

---

## 5. Properties: Attributes with Rules

On Day 13, the metro card stored its balance in `_balance` and gave it out through a method, `current_balance()`. That works, but it is long to type. A **property** is a method that you use like an attribute, without parentheses. You write `card.balance`, and the class stays in control.

![What the price property does for a Product called case. case.price = 349 runs the setter, which checks the value and stores self._price = 349. case.price = -10 runs the setter, which raises ValueError and stores nothing. Reading case.price runs the getter, which returns self._price, 349. Reading case.price_with_gst runs a getter that computes 411.82 each time.](images/property-gate.svg)

A line starting with `@` above a function is a decorator: it changes the function below it. Day 17 explains decorators. For now, read `@property` as "make this method act like an attribute".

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

`card.balance` runs the `balance()` method and returns its value. The property has no setter, so assigning to it raises `AttributeError`. Now the balance is easy to read but changes only through `recharge()`.

### A checked attribute and a computed attribute

A property has a **getter** (runs when you read it) and can also have a **setter** (runs when you assign to it). The setter is the right place to check the new value.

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

- `@property` above `price()` makes the getter. `@price.setter` above a second method with the same name makes the setter.
- The value is stored in `self._price`, with an underscore. The property and the stored attribute need **different names**. If the setter wrote `self.price = value`, it would call itself again and again until Python stopped with `RecursionError`.
- In `__init__`, `self.price = price` goes through the setter, so you can never create a product with a negative price.
- `price_with_gst` is a **computed attribute**: a property with only a getter, worked out each time you read it. So it is never out of date.

In Python, start with plain attributes. Turn one into a property only when it needs a rule. The caller writes `case.price` either way, so no other code has to change. That is why Python code rarely has `get_price()` and `set_price()` methods.

---

## 6. Special Methods: Making Objects Work with Operators

On Day 13 you wrote `__init__`, `__str__` and `__repr__`. Python has a special method for almost every operator and built-in function. Writing them is called **operator overloading**: you give an operator a meaning for your own class.

![Python turns operators into special method calls. song_a + song_b becomes song_a.__add__(song_b), which returns Duration(8, 15), printed as 8:15. Duration(3, 30) == Duration(0, 210) becomes a call to __eq__, which returns True. len(focus) becomes focus.__len__(), which returns 3. "Deep Work" in focus becomes focus.__contains__("Deep Work"), which returns True.](images/operator-translate.svg)

First, the problem. By default, `==` compares identity, not values:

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

Both are three and a half minutes, but they are two separate objects, and the default `__eq__` only checks identity. A full version:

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

- `divmod(a, b)` returns the pair `(a // b, a % b)`. So `divmod(225, 60)` is `(3, 45)`: 3 minutes and 45 seconds.
- Python turns `song_a + song_b` into `song_a.__add__(song_b)`, which returns a **new** `Duration`. Like `3 + 4`, adding should not change either value.
- `==` calls `__eq__`. If the other object is not a `Duration`, the method returns the special value **`NotImplemented`** ("I cannot compare with this"). Python then gives `False` instead of an error.
- `sorted()`, `min()` and `max()` compare items with `<`, so `__lt__` makes a list of durations sortable.

### Container behaviour: `len()` and `in`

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

`len(focus)` calls `focus.__len__()`, and `"Deep Work" in focus` calls `focus.__contains__("Deep Work")`. Your class now works like a built-in list or dictionary.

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

This table explains much of the data libraries. In NumPy, `prices * 1.18` multiplies every item because arrays define `__mul__`. In pandas, `df["price"]` picks a column because a `DataFrame` defines `__getitem__`.

Remember: when a class defines `__eq__`, its objects become **unhashable**. You can no longer put them in a set or use them as dictionary keys (Day 6). Trying gives a `TypeError` that says `unhashable type: 'Duration'`. Frozen dataclasses, in the next section, solve this.

---

## 7. Dataclasses: Less Code for Classes That Hold Data

Many classes mainly hold data: an order, a transaction, a setting, a row of a table. For these, `__init__`, `__repr__` and `__eq__` are repetitive: you write every attribute name three times. A **dataclass** writes these methods for you.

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

- `@dataclass` above the class makes Python write `__init__`, `__repr__` and `__eq__` from the **fields**: the names in the class body with a **type hint**, such as `customer: str`.
- A type hint says what type a value should be. Python does not check it when the program runs. It documents your intent and helps your editor find mistakes (Day 16). `list[str]` means "a list of strings".
- The generated `__init__` takes the fields in the order they are listed. Fields with a default must come after fields without one, as with function parameters.
- `items: list[str] = []` is not allowed, for the same reason as the shared `Playlist` list on Day 13. **`field(default_factory=list)`** makes a new empty list for each order.
- **`__post_init__`** runs right after the generated `__init__`. Put your checks there.
- Dataclasses are normal classes. They can have methods (`mark_delivered()`), properties and subclasses.
- **`asdict()`** turns an object into a dictionary, ready for the `json` module (Day 11).

### Saving and loading dataclasses as JSON

`asdict()` turns an object into a dictionary. `**` (Day 9) turns a dictionary back into keyword arguments. Together they turn objects into JSON and back:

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

`Order(**data)` passes each key of the dictionary as a keyword argument: `Order(order_id=48213, customer="Kavya", ...)`. `__post_init__` runs again, so data loaded from a file is checked too. You will use this in today's project.

### Ordering and immutability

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

- Comparing versions as strings gives the wrong answer. `"1.10.0" < "1.2.5"` is `True`, because strings are compared one character at a time, and `"1"` comes before `"2"`. Versions must be compared as numbers.
- `order=True` writes `__lt__`, `__le__`, `__gt__` and `__ge__`. Objects are compared field by field, in order, like tuples. So `Version(1, 10)` is correctly greater than `Version(1, 2, 5)`.
- `frozen=True` makes a **frozen dataclass**: its fields cannot change after creation. Assigning to a field raises `FrozenInstanceError`, a kind of `AttributeError`, so `except AttributeError` catches it.
- Frozen dataclasses are hashable, so you can put them in sets and use them as dictionary keys. `Version(1, 2)` and `Version(1, 2, 0)` are equal, so the set has one item.

### Regular class or dataclass?

| Use | When | Examples |
|---|---|---|
| a dataclass | the class mainly stores data, and the default `__init__`, `__repr__` and `__eq__` are what you want | an order, an expense, a setting, a record from a CSV file |
| a regular class | the class is mainly about behaviour, and the data must change only through methods | a bank account, a game, a database connection |

Pydantic, which you use on Day 27, looks like a dataclass but also **checks** the type hints when the program runs. For example, it rejects `"abc"` where an `int` is expected.

---

## 8. Composition or Inheritance?

Both inheritance and composition (Day 13) let you reuse code. Picking the wrong one is a common design mistake.

![Two ways to reuse code. Is-a, inheritance: a CardPayment is a Payment, written class CardPayment(Payment):. Has-a, composition: a Car has an Engine, stored as self.engine = Engine(). Writing class Car(Engine) is wrong, because a car is not a kind of engine.](images/is-a-has-a.svg)

| Question | If yes | Example |
|---|---|---|
| Is every B a kind of A? ("is-a") | inheritance: `class B(A)` | a card payment **is a** payment |
| Does B contain or use an A? ("has-a") | composition: store an A as an attribute of B | a cart **has** products; a car **has** an engine |

Common mistakes:

- **Inheriting only to reuse a method.** `class Car(Engine)` gives the car every method of an engine, which makes no sense. A car has an engine: `self.engine = Engine()`.
- **Long chains of subclasses.** `Payment -> OnlinePayment -> CardPayment -> CreditCardPayment -> PremiumCreditCardPayment` is hard to follow: you must open five classes to understand one. Keep it to one or two levels.
- **Inheriting from `list` or `dict`** to add a few methods. These types have many methods that skip your rules. Store a list as an attribute instead, as the `Cart` did on Day 13.

When unsure, use composition. It keeps classes small and separate.

---

## 9. Week 2 in One Program

Read this program slowly. For each marked line, name the day it comes from before you read the comment. Save it as `my-code/reading_log.py` and run it.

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

- The program has three layers: data (`Book`), logic (`ReadingLog`) and the script at the bottom. The script runs only when you run the file directly, so another file can `import` the classes without running it.
- `_load()` treats a missing file as an empty log, so the first run works. `Book(**record)` rebuilds each book from its dictionary and checks it in `__post_init__`.
- `reloaded` is a new object, built only from the JSON file. Its report shows that saving and loading worked.
- `read()` raises an exception instead of printing a message. The class reports the problem, and the calling code decides what to do. So the class can be reused in a menu program, a web API or a test.

Nothing in this program is new. It is all Week 2.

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

This test covers all of Week 2. Write your answers down before you open the answers. Pass mark: 8 out of 10.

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
def describe(*args, **kwargs):
    print(len(args), sorted(kwargs))


describe("tea", "coffee", size="large", sugar=False)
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
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def introduce(self):
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Puppy(Dog):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age


print(Puppy("Bruno", 1).introduce())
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

1. `1000 None`. Assigning to the parameter `price` changes only the local name inside the function, not `total`. The function has no `return`, so it returns `None`.
2. `2 ['size', 'sugar']`. Positional arguments go into the tuple `args`, and keyword arguments into the dictionary `kwargs`. `sorted()` on a dictionary returns its keys in order.
3. `{'data': 4, 'model': 5}` and then `ai`. The comprehension keeps only words longer than 2 characters. `sorted()` keeps equal items in their original order, so `"ai"` stays before `"ml"`.
4. `valid`, then `checked`, then `42`. The `else` block runs because there was no exception. `finally` always runs, even while the function is returning. The returned value is printed last.
5. Mode `"w"` erases the content as soon as the file opens. Mode `"a"` (append) adds to the end instead. `with` closes the file when the block ends, even if an exception happens.
6. With `python pricing.py`, `__name__` is `"__main__"`, so the block runs. When imported, `__name__` is `"pricing"`, so the block does not run.
7. Any two of: `.env`, because it holds secrets such as API keys; `.venv/`, because it is large, works only on your computer, and can be rebuilt from `requirements.txt`; `__pycache__/`, because Python recreates these files by itself.
8. `0.07 0.06`. `asha.rate = 0.07` created an attribute on `asha` that hides the class attribute. `ben` has no own `rate`, so it reads the class attribute, which is now `0.06`.
9. `Bruno says Woof`. `Puppy` gets `introduce()` from `Animal` and `speak()` from `Dog`. Inside `introduce()`, Python looks for `self.speak()` starting from the object's own class, `Puppy`, and the first match is `Dog.speak`.
10. `False Task(title='Write tests', tags=[], done=False)`. `default_factory=list` gave each task its own list, so only `first` has the tag. The generated `__eq__` compares all fields, and the `tags` differ.

</details>

With 8 or more correct answers, you have completed the Week 2 lessons. Continue with [practice.md](practice.md).

With fewer than 8, go back to the lesson for each question you missed and redo that section first.
