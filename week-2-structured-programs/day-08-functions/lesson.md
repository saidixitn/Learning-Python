# Day 8: Functions

A **function** is a named block of code that runs when it is called. It can accept input values, called arguments, and it can return a result to the code that called it. You have used built-in functions since Day 1, such as `print()`, `len()` and `input()`; this lesson shows how to define your own.

The Week 1 programs were single sequences of statements. As a program grows, that style leads to duplicated code: the same calculation appears in several places, and every change must be repeated in each copy. Functions solve this, and they are the basic unit of organisation in real Python code. A data-cleaning script is usually a set of functions such as `load_orders()`, `clean_prices()` and `summarise()`; a web API maps each URL to a function; a machine learning project wraps each training step in one.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Explain why programs are split into functions
- Define a function with `def` and call it
- Tell a parameter from an argument
- Send a result back with `return`, and know when a function returns `None`
- Choose between `print()` and `return`
- Pass arguments by position and by keyword, and give parameters default values
- Explain local and global variables
- Predict what a function does to a list or dictionary you pass to it
- Write a one-line docstring
- Split a program into small functions with a `main()` function

## Key Terms

These Week 1 terms appear today: function, function call, argument and keyword argument (Day 1), return value (Day 2), `None` (Day 3), aliasing (Day 5), logic error (Day 7).

| Term | Meaning | Example |
|---|---|---|
| **Function definition** | A `def` statement; it creates a function object and binds it to a name | `def greet(name): ...` |
| **`def`** | The keyword that starts a function definition | `def total(prices):` |
| **Function body** | The indented lines that run each time the function is called | the lines under `def` |
| **Parameter** | A name in the `def` line that is bound to an argument when the function is called | `width` in `def area(width, height):` |
| **Function signature** | The function's name and its parameters; it shows how to call the function | `area(width, height)` |
| **Positional argument** | An argument matched to a parameter by its position | `4` and `5` in `area(4, 5)` |
| **`return` statement** | Ends the function call and sends a value back to the caller | `return width * height` |
| **Caller** | The code that calls a function and receives its result | `size = area(4, 5)` |
| **Early return** | A `return` before the end of the body, used as soon as the answer is known | `if total >= 499: return 0` |
| **Default parameter value** | The value a parameter uses when the caller passes nothing for it | `def greet(name="guest"):` |
| **Required parameter** | A parameter with no default; every call must give it a value | `name` in `def greet(name):` |
| **Namespace** | A mapping from names to objects; a file has a global namespace and each function call gets its own local one | the global namespace of `shop.py` |
| **Scope** | The region of a program in which a name is visible | a name created inside a function is visible only there |
| **Local variable** | A variable created inside a function (parameters too); it exists only during that call | `total` inside `cart_total()` |
| **Global variable** | A variable created at the top level of a file, outside every function | `balance = 500` |
| **Constant** | A global variable that should not change; written in `UPPER_CASE` | `GST_RATE = 0.18` |
| **`UnboundLocalError`** | The error when a function reads a local variable before giving it a value | `visits += 1` inside a function |
| **Side effect** | A change a function makes other than returning a value, such as printing or changing a list it received | `cart.append(item)` inside a function |
| **Pure function** | A function whose result depends only on its arguments and which has no side effects | `def square(n): return n * n` |
| **Docstring** | A string literal as the first statement of a function body; Python stores it in the function's `__doc__` attribute | `"""Return the area of a rectangle."""` |
| **DRY principle** | "Don't Repeat Yourself": write each piece of logic in one place only | one `price_with_gst()` instead of three copies |
| **Refactoring** | Changing how code is organised without changing what it does | moving repeated lines into a function |
| **`pass`** | A statement that does nothing; a placeholder for a body you will write later | `def send_report(): pass` |
| **`main()` function** | A function that holds the main steps of a program; it is called once, at the end of the file | `main()` |

## Recall

1. In `print("a", "b", sep="-")`, which arguments are positional and which is a keyword argument? What is printed?
2. What does `len("data")` return? What is a return value?
3. What does this code print?

```python
nums = [1, 2]
other = nums
other.append(3)
print(nums)
```

<details>
<summary>Answers</summary>

1. `"a"` and `"b"` are positional. `sep="-"` is a keyword argument. It prints `a-b`.
2. `4`. A return value is the value a function gives back to the code that called it (Day 2).
3. `[1, 2, 3]`. `other` and `nums` are two names for the same list (aliasing, Day 5).

</details>

---

## 1. Why Functions Exist

The following script prints three prices, each with 18% GST added:

![Left, without a function: the GST rule is copied three times, as laptop + laptop * 0.18, phone + phone * 0.18 and earbuds + earbuds * 0.18, so a new rate means editing three lines. Right, with a function: the rule is written once in def price_with_gst(price): return price + price * 0.18, and the calls price_with_gst(50000), price_with_gst(18000) and price_with_gst(2500) give Rs. 59000.00, Rs. 21240.00 and Rs. 2950.00, so a new rate means editing one line.](images/dry-gst.svg)

```python
laptop = 50000
laptop_total = laptop + laptop * 0.18
print(f"Laptop: Rs. {laptop_total:.2f}")

phone = 18000
phone_total = phone + phone * 0.18
print(f"Phone: Rs. {phone_total:.2f}")

earbuds = 2500
earbuds_total = earbuds + earbuds * 0.18
print(f"Earbuds: Rs. {earbuds_total:.2f}")
```

Output:

```
Laptop: Rs. 59000.00
Phone: Rs. 21240.00
Earbuds: Rs. 2950.00
```

The same calculation is written three times. If the tax rate changes, three lines must be edited, and if one is missed, the program prints a wrong price without raising any error.

With a function, the calculation is defined once and called three times:

```python
def price_with_gst(price):
    return price + price * 0.18


print(f"Laptop: Rs. {price_with_gst(50000):.2f}")
print(f"Phone: Rs. {price_with_gst(18000):.2f}")
print(f"Earbuds: Rs. {price_with_gst(2500):.2f}")
```

Output:

```
Laptop: Rs. 59000.00
Phone: Rs. 21240.00
Earbuds: Rs. 2950.00
```

The output is identical, but the GST rule now exists in exactly one place. This illustrates the four main reasons for writing functions:

| Benefit | Meaning |
|---|---|
| Reuse | Write the logic once and call it as often as you like |
| DRY principle | Each rule lives in one place, so a change is made in one place |
| Readability | A descriptive name states *what* happens: `price_with_gst(2500)` needs no comment |
| Testing | A function can be checked in isolation: call it with known inputs and compare the result (Day 16) |

**DRY** stands for "Don't Repeat Yourself". Duplicated code is a common source of bugs: when a rule changes, one copy is updated and another is not.

---

## 2. Defining and Calling a Function

A **function definition** is a `def` statement. When Python executes it, it creates a function object and binds that object to the function's name. The body is stored, not run. The general form is:

![What def and a call each do. Left: executing def greet(): creates a function object and binds the name greet to it in the global namespace; the body is stored but not run. Right: the call greet() looks up the name greet, runs the body, which prints Hello. Welcome to Week 2., and then execution continues on the line after the call.](images/function.svg)

```
def function_name(parameters):
    statements
```

An example with no parameters:

```python
def greet():
    print("Hello. Welcome to Week 2.")


greet()
greet()
```

Output:

```
Hello. Welcome to Week 2.
Hello. Welcome to Week 2.
```

The parts of the definition:

| Part | Meaning |
|---|---|
| `def` | the keyword that starts a function definition |
| `greet` | the function name; use `snake_case`, and usually a verb |
| `()` | the parameter list, empty here |
| `:` | ends the first line |
| indented lines | the **function body**, which runs each time the function is called |

### Defining is not running

Executing a `def` statement creates the function but does **not** run its body. The body runs each time the function is called.

```python
print("1. Program starts")


def show_message():
    print("3. Inside the function")


print("2. Function defined, not yet called")
show_message()
print("4. Back in the main program")
```

Output:

```
1. Program starts
2. Function defined, not yet called
3. Inside the function
4. Back in the main program
```

How it works:

- Python executes the file from top to bottom. At the `def` statement it creates the function object and binds the name `show_message`, without running the body.
- At the call `show_message()`, Python runs the body, then returns to the line after the call.
- Python's style guide (PEP 8) puts two blank lines before and after a function. This course follows that rule.

Because the name is bound only when the `def` statement executes, a function must be defined **before** the line that calls it runs:

```python
report()


def report():
    print("Report ready")
```

Output (last line of the error):

```
NameError: name 'report' is not defined
```

### The parentheses make the call

A function name without parentheses is an expression whose value is the function object itself. It does not call the function:

```python
print(greet)
```

Output:

```
<function greet at 0x000001F4A2B3C4D0>
```

The hexadecimal `0x...` number is the object's memory address, which differs between runs and machines. The parentheses are what make a call: `greet()`. Referring to a function without calling it has real uses; Day 9 passes functions as arguments, for example as the `key` of `sorted()`.

### Placeholder functions with `pass`

A function body must contain at least one statement. **`pass`** is a statement that does nothing, so it serves as a placeholder when you outline a program's functions before writing their bodies:

```python
def send_report():
    pass  # body to be written later
```

Without `pass`, Python raises `IndentationError: expected an indented block after function definition on line 1`.

---

## 3. Parameters and Arguments

A **parameter** is a name listed in the function definition. An **argument** is the value supplied for that parameter in a call. Parameters let one function operate on different data each time it is called.

![The parameter name appears in the def line of greet; the argument "Riya" appears in the call greet("Riya"). When the call starts, Python binds the parameter to the argument in the new local scope, as if name = "Riya" had run first.](images/params-args.svg)

```python
def greet(name):
    print(f"Hello, {name}. Welcome to Week 2.")


greet("Riya")
greet("Arjun")
```

Output:

```
Hello, Riya. Welcome to Week 2.
Hello, Arjun. Welcome to Week 2.
```

When `greet("Riya")` is called, Python creates a new local scope for that call, binds the parameter `name` to the argument `"Riya"`, as if `name = "Riya"` had run at the start of the body, and then executes the body.

| | Parameter | Argument |
|---|---|---|
| Where it appears | in the `def` line | in the function call |
| What it is | a name (a variable) | a value |
| Example | `name` | `"Riya"` |

### Several parameters

Parameters are separated by commas. An argument can be any expression; Python evaluates it before the call, so `999 + 1` arrives as `1000`:

```python
def split_bill(total, people):
    share = total / people
    print(f"Each person pays Rs. {share:.2f}")


split_bill(1500, 4)
split_bill(999 + 1, 3)
```

Output:

```
Each person pays Rs. 375.00
Each person pays Rs. 333.33
```

The **function signature** is the name and its parameters: `split_bill(total, people)`. It tells the caller what to pass. Editors such as VS Code display it as you type a call.

### The number of arguments must match

A parameter without a default value is **required**: every call must supply exactly one argument for it.

```python
split_bill(1500)
```

Output (last line of the error):

```
TypeError: split_bill() missing 1 required positional argument: 'people'
```

```python
split_bill(1500, 4, 2)
```

Output (last line of the error):

```
TypeError: split_bill() takes 2 positional arguments but 3 were given
```

Both messages name the function and the exact problem. Read the last line of a traceback before changing any code.

---

## 4. Returning Values

The **`return` statement** ends a function call and sends a value back to the caller. Most functions in real code compute a value and return it rather than printing it, because a returned value can be stored, used in further calculations or passed to another function.

![The path through delivery_fee(order_total, distance_km). First check: order_total >= 499. If yes, return 0, as for delivery_fee(650, 10). If no, second check: distance_km <= 3. If yes, return 30, as for delivery_fee(200, 2). If no, return 30 + (distance_km - 3) * 8, which gives 62 for delivery_fee(200, 7). Each return ends the function at once.](images/early-return.svg)

![What happens in room = rectangle_area(4, 5). 1: execution moves into the function body, with width bound to 4 and height bound to 5. 2: return width * height sends 20 back to the line that made the call, and the call is replaced by its value, so the line becomes room = 20. Then print(room) prints 20.](images/call-return.svg)

```python
def rectangle_area(width, height):
    return width * height


room = rectangle_area(4, 5)
print(room)
print(rectangle_area(3, 3) + rectangle_area(2, 1))
```

Output:

```
20
11
```

How it works:

- A call is an expression. `rectangle_area(4, 5)` evaluates to the value the function returns, here `20`.
- The **caller**, the code that made the call, can store that value, print it or use it in a larger expression.

### `return` ends the function at once

When `return` executes, the function ends immediately and the remaining lines of the body are skipped. This allows an **early return**: the function exits as soon as the result is known.

Example: a delivery fee rule. Orders of Rs. 499 or more are delivered free. Otherwise the fee is Rs. 30 for the first 3 km and Rs. 8 for each additional kilometre.

```python
def delivery_fee(order_total, distance_km):
    if order_total >= 499:
        return 0
    if distance_km <= 3:
        return 30
    return 30 + (distance_km - 3) * 8


print(delivery_fee(650, 10))
print(delivery_fee(200, 2))
print(delivery_fee(200, 7))
```

Output:

```
0
30
62
```

How it works:

| Call | First `if` | Second `if` | Result |
|---|---|---|---|
| `delivery_fee(650, 10)` | true: returns at once | not checked | `0` |
| `delivery_fee(200, 2)` | false | true: returns | `30` |
| `delivery_fee(200, 7)` | false | false | `30 + 4 * 8 = 62` |

Each rule is one `if` and one `return`. This structure is common in pricing and validation code, because each rule can be read and changed independently, without following a long `if`/`elif`/`else` chain.

### Returning several values

`return a, b` returns both values packed into a single tuple (Day 5). The caller can unpack the tuple into two variables:

```python
def min_max(scores):
    return min(scores), max(scores)


lowest, highest = min_max([72, 95, 64, 88])
print(f"Lowest: {lowest}, highest: {highest}")
print(min_max([5, 1, 9]))
```

Output:

```
Lowest: 64, highest: 95
(1, 9)
```

### Functions without `return` return `None`

A function that finishes without executing a `return` statement returns `None`. A bare `return` with no value does the same.

```python
def say_hello():
    print("Hello")


result = say_hello()
print(result)
```

Output:

```
Hello
None
```

The function writes `Hello` to the screen, but printing is not returning: the call evaluates to `None`, and that is what `result` holds.

---

## 5. `print()` Versus `return`

`print()` and `return` do different jobs. `print()` writes text to the screen for a person to read; `return` passes a value back to the program. Compare two versions of the same function:

![Left: add_and_print writes 5 to the screen, but the call evaluates to None, so x is None and x + 10 fails. Right: add_and_return returns 5 to the caller, so y holds 5 and y + 10 works.](images/print-vs-return.svg)

```python
def add_and_print(a, b):
    print(a + b)


def add_and_return(a, b):
    return a + b


x = add_and_print(2, 3)
y = add_and_return(2, 3)
print(f"x = {x}, y = {y}")
```

Output:

```
5
x = None, y = 5
```

`add_and_print` displays `5`, but its call evaluates to `None`, so the program cannot use the result. A calculation with it fails:

```python
total = add_and_print(2, 3) + 10
```

Output (the printed value, then the last line of the error):

```
5
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

`NoneType` is the type of `None`. The error means Python was asked to compute `None + 10`, which is not defined.

| `print()` | `return` |
|---|---|
| Shows text on the screen for a person | Gives a value back to the program |
| The program cannot use the text afterwards | The caller can store, calculate with or pass on the value |
| The function keeps running | The function stops |

The guideline: **functions that compute a result return it.** Keep printing in a small number of functions whose job is output. A returned value can be printed, written to a file, sent in an API response or checked by a test; printed text can only be read.

---

## 6. Positional and Keyword Arguments

A **positional argument** is matched to a parameter by its position: the first argument is bound to the first parameter, the second to the second, and so on.

![Positional arguments "Riya", "Pune" and "Delhi" fill passenger, source and destination in order. Keyword arguments name their parameter, so passenger="Riya", destination="Delhi" and source="Pune" reach the right place in any order.](images/positional-keyword.svg)

```python
def book_ticket(passenger, source, destination):
    print(f"{passenger}: {source} to {destination}")


book_ticket("Riya", "Pune", "Delhi")
book_ticket("Riya", "Delhi", "Pune")
```

Output:

```
Riya: Pune to Delhi
Riya: Delhi to Pune
```

Swapping two arguments changes the meaning without raising any error, so this kind of logic error can go unnoticed.

A **keyword argument** names the parameter it is for (as in `sep="-"`, Day 1), so its position does not matter:

```python
book_ticket(passenger="Riya", destination="Delhi", source="Pune")
book_ticket("Arjun", destination="Chennai", source="Mumbai")
```

Output:

```
Riya: Pune to Delhi
Arjun: Mumbai to Chennai
```

The second call mixes both kinds. Three rules govern how arguments are matched to parameters.

**Rule 1: positional arguments come before keyword arguments.**

```python
book_ticket(passenger="Riya", "Pune", "Delhi")
```

Output (last line of the error):

```
SyntaxError: positional argument follows keyword argument
```

**Rule 2: each parameter gets exactly one value.**

```python
book_ticket("Riya", "Pune", passenger="Arjun")
```

Output (last line of the error):

```
TypeError: book_ticket() got multiple values for argument 'passenger'
```

`"Riya"` already went to `passenger` by position, so `passenger="Arjun"` is a second value.

**Rule 3: the keyword must be a parameter name.**

```python
book_ticket("Riya", "Pune", to="Delhi")
```

Output (last line of the error):

```
TypeError: book_ticket() got an unexpected keyword argument 'to'
```

Use keyword arguments when a value's meaning is not obvious from its position. `resize(800, 600)` leaves the reader to guess which number is which; `resize(width=800, height=600)` does not. Library functions you will use later, such as `pd.read_csv()` and `requests.get()`, are almost always called with keyword arguments for their options.

---

## 7. Default Parameter Values

A **default parameter value** is a value written with `=` in the definition. If a call supplies no argument for that parameter, the default is used, which makes the parameter optional.

![book_ticket("Riya", "Delhi") fills passenger and destination from the call. seat_class and meal are not passed, so their defaults "Sleeper" and False are used, giving Riya to Delhi, Sleeper, no meal.](images/default-values.svg)

Example: a train booking in which most passengers choose a sleeper berth and no meal.

```python
def book_ticket(passenger, destination, seat_class="Sleeper", meal=False):
    meal_text = "with meal" if meal else "no meal"
    print(f"{passenger} to {destination}, {seat_class}, {meal_text}")


book_ticket("Riya", "Delhi")
book_ticket("Arjun", "Chennai", "AC 3-tier")
book_ticket("Meera", "Kolkata", meal=True)
book_ticket("Kabir", "Jaipur", seat_class="AC 2-tier", meal=True)
```

Output:

```
Riya to Delhi, Sleeper, no meal
Arjun to Chennai, AC 3-tier, no meal
Meera to Kolkata, Sleeper, with meal
Kabir to Jaipur, AC 2-tier, with meal
```

How it works:

- `passenger` and `destination` are required. `seat_class` and `meal` are optional, because they have defaults.
- `"with meal" if meal else "no meal"` is a conditional expression (Day 3): it evaluates to the first string when `meal` is `True`, otherwise to the second.
- The third call skips `seat_class` and sets only `meal`. That requires a keyword argument; passed by position, `True` would be bound to `seat_class`.

Built-in functions use defaults extensively. `print()` has `sep=" "` and `end="\n"`, which is why it separates values with a space and ends with a newline unless told otherwise.

### Defaults must come after required parameters

```python
def book_ticket(seat_class="Sleeper", passenger):
    pass
```

Output (last line of the error):

```
SyntaxError: parameter without a default follows parameter with a default
```

If this were allowed, a call such as `book_ticket("Riya")` would be ambiguous: `"Riya"` could be meant for `seat_class` or for `passenger`. Python therefore rejects the definition.

Use only immutable values as defaults: numbers, strings, `True`, `False` and `None`. A default value is created once, when the `def` statement executes, so a mutable default such as a list is shared by every call. Day 9 shows the bug this causes.

---

## 8. Scope: Local and Global Variables

![Global scope holds rate equal to 8. Inside it, the local scope of calc holds total. Code inside calc can read rate, but code outside cannot see total.](images/scope.svg)

![Two variables with the same name. The global scope holds balance = 500. Inside show_balance(), the line balance = 0 creates a separate local variable, so the function prints Inside: 0 while the global balance is untouched and the last line prints Outside: 500.](images/shadow-local.svg)

![Three moments of cart_total([120, 80, 40]). Before the call, the names prices and total do not exist. During the call, a fresh local scope holds prices = [120, 80, 40] and total = 240. After the call returns, the local names are gone: the result 240 came out through return, and print(total) outside raises NameError.](images/local-lifetime.svg)

**Scope** is the region of a program in which a name is visible. Python keeps names in **namespaces**, which map names to objects. A file has one global namespace, and each function call creates a new local namespace that is discarded when the call returns.

### Local variables

A **local variable** is a name assigned inside a function; parameters are local variables too. Each call gets its own fresh set of local variables, and they cease to exist when the call ends.

```python
def cart_total(prices):
    total = 0
    for price in prices:
        total += price
    return total


print(cart_total([120, 80, 40]))
print(total)
```

Output (the printed value, then the last line of the error):

```
240
NameError: name 'total' is not defined
```

`total` existed only while `cart_total()` was running. The result leaves the function only through `return`.

This isolation is what makes functions safe to combine: two functions can each use a variable called `total` without affecting each other.

### Global variables and constants

A **global variable** is a name assigned at the top level of a file, outside every function. A function can **read** a global variable:

```python
GST_RATE = 0.18


def price_with_gst(price):
    return price + price * GST_RATE


print(price_with_gst(1000))
```

Output:

```
1180.0
```

`GST_RATE` is a **constant**: a value that should not change while the program runs. Python does not enforce this; the `UPPER_CASE` name is a convention that tells other programmers not to reassign it. Reading constants inside functions is standard practice. Tax rates, file paths and API addresses are typically defined once, at the top of a file, and used by the functions below.

### Assigning inside a function creates a local variable

```python
balance = 500


def show_balance():
    balance = 0
    print(f"Inside: {balance}")


show_balance()
print(f"Outside: {balance}")
```

Output:

```
Inside: 0
Outside: 500
```

`balance = 0` inside the function creates a **new local variable** with the same name. The global `balance` is not affected.

Python decides which names are local when it compiles the function: a name assigned **anywhere** in the body is local in the **whole** body. This rule produces an error whose cause is not obvious from the message:

```python
visits = 0


def record_visit():
    visits += 1


record_visit()
```

Output (last line of the error):

```
UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value
```

`visits += 1` means `visits = visits + 1`. Because `visits` is assigned in the function, it is local throughout the function, so Python tries to read the local `visits`, which has no value yet.

The correct approach is to pass the value in as an argument and return the new value:

```python
def record_visit(visits):
    return visits + 1


visits = 0
visits = record_visit(visits)
visits = record_visit(visits)
print(visits)
```

Output:

```
2
```

Python also has a `global` statement that lets a function reassign a global variable. Day 9 covers it, and explains why it is best avoided.

| | Local variable | Global variable |
|---|---|---|
| Created by | assignment inside a function, or a parameter | assignment at the top level of the file |
| Visible in | that function only | the whole file |
| Exists until | the function call ends | the program ends |

The general principle: **data goes in through parameters, and results come out through `return`**.

---

## 9. Mutable Arguments and Side Effects

Passing an argument binds the parameter to the **same object** the caller's variable refers to; Python does not copy it. For immutable objects such as numbers and strings this makes no visible difference. For **mutable** objects such as lists and dictionaries, changes made through the parameter are visible to the caller (aliasing, Day 5).

![my_cart in the caller and the parameter cart inside add_item point to the same list, so appending dal and ghee through cart changes my_cart to ['rice', 'dal', 'ghee'].](images/shared-list.svg)

```python
def add_item(cart, item):
    cart.append(item)


my_cart = ["rice"]
add_item(my_cart, "dal")
add_item(my_cart, "ghee")
print(my_cart)
```

Output:

```
['rice', 'dal', 'ghee']
```

A **side effect** is any change a function makes other than returning a value: modifying an object it received, printing, or writing a file. Here the side effect is the purpose of the function, and its name says so. Side effects cause bugs when the caller does not expect them.

The wrong way: this function modifies the caller's list, although its name and return value suggest it produces a new one.

```python
def apply_discount(prices):
    for i in range(len(prices)):
        prices[i] = prices[i] * 0.9
    return prices


original = [100, 200]
discounted = apply_discount(original)
print(discounted)
print(original)
```

Output:

```
[90.0, 180.0]
[90.0, 180.0]
```

The caller expected a new list, but the original prices were overwritten.

The right way: build a new list and return it.

```python
def apply_discount(prices):
    discounted = []
    for price in prices:
        discounted.append(price * 0.9)
    return discounted


original = [100, 200]
discounted = apply_discount(original)
print(discounted)
print(original)
```

Output:

```
[90.0, 180.0]
[100, 200]
```

This is a **pure function**: its result depends only on its arguments, and it has no side effects. The same arguments always produce the same result, which makes pure functions straightforward to test and safe to reuse. Data-processing code is usually written this way: a function receives data and returns a new, transformed version, leaving the input unchanged.

### Reassigning a parameter does not affect the caller

```python
def reset(cart):
    cart = []


items = ["rice"]
reset(items)
print(items)
```

Output:

```
['rice']
```

`cart = []` rebinds the local name `cart` to a new empty list. The caller's `items` still refers to the original list. Only operations that modify the shared object itself, such as `append()`, `remove()` or `cart[0] = ...`, are visible to the caller.

---

## 10. Docstrings

A **docstring** is a string literal placed as the first statement of a function body. It documents what the function does. Python stores it on the function object, so editors, `help()` and documentation tools can display it.

Example: the equated monthly instalment (EMI) of a loan.

```python
def emi(principal, annual_rate, months):
    """Return the monthly instalment for a loan."""
    monthly_rate = annual_rate / 12 / 100
    growth = (1 + monthly_rate) ** months
    return principal * monthly_rate * growth / (growth - 1)


print(f"EMI: Rs. {emi(500000, 9.5, 60):.2f}")
print(emi.__doc__)
```

Output:

```
EMI: Rs. 10500.93
Return the monthly instalment for a loan.
```

How to write a one-line docstring (from PEP 257, Python's docstring guide):

- Use triple double quotes, `"""..."""`, even for one line.
- Put it right below the `def` line.
- Write it as a command: "Return the monthly instalment", not "Returns" or "This function returns".
- End with a full stop.

The docstring is stored in `emi.__doc__`. Editors show it when you hover over a call, and `help(emi)` prints it. Multi-line docstrings are covered on Day 16.

| Comment | Docstring |
|---|---|
| Starts with `#` | A string in triple quotes |
| Explains *why* the code is written this way | Explains *what* the function does and how to use it |
| For people who change the code | For people who call the function |
| Ignored by Python | Stored with the function and shown by tools |

---

## 11. Designing Good Functions

Beyond producing the correct result, a well-designed function has a clear interface and is straightforward to read and change. These guidelines are widely followed in professional code:

| Guideline | Example |
|---|---|
| One function, one job | `calculate_total()` calculates; `print_receipt()` displays |
| Name functions with a verb | `calculate_total`, `format_contact`, `send_reminder` |
| Name functions that return `True`/`False` as questions | `is_valid_phone(number)`, `has_discount(order)` |
| Return results; print only in display functions | `return total`, not `print(total)` |
| Keep `input()` out of calculation functions | the same function then works with data from a file, a database or an API |
| Pass data in through parameters | do not read or change global variables (constants are fine) |
| Keep functions short | if a function does not fit on one screen, split it |

### The `main()` function

A program made of functions usually has a **`main()` function** that holds its top-level steps: obtain the data, call the other functions in order, and display the results. The file ends with a single call, `main()`, so reading `main()` gives an overview of the whole program. Day 12 adds one more line around that call.

---

## 12. Combined Example: Electricity Bill Calculator

Electricity is billed in slabs: the price per unit rises with consumption. This example uses the following tariff:

| Units consumed | Rate per unit |
|---|---|
| first 100 units | Rs. 3.00 |
| next 200 units (101 to 300) | Rs. 5.00 |
| above 300 units | Rs. 7.50 |

A 5% duty is added to the energy charge, plus a fixed charge of Rs. 50.

```python
FIXED_CHARGE = 50
DUTY_RATE = 0.05


def energy_charge(units):
    """Return the energy charge for the units consumed, using slab rates."""
    if units <= 100:
        return units * 3.0
    if units <= 300:
        return 100 * 3.0 + (units - 100) * 5.0
    return 100 * 3.0 + 200 * 5.0 + (units - 300) * 7.5


def bill_amount(units):
    """Return the energy charge, the duty and the total for one bill."""
    energy = energy_charge(units)
    duty = energy * DUTY_RATE
    total = energy + duty + FIXED_CHARGE
    return energy, duty, total


def print_bill(name, units):
    """Print a formatted bill for one customer."""
    energy, duty, total = bill_amount(units)
    print(f"Customer : {name}")
    print(f"Units    : {units}")
    print(f"Energy   : Rs. {energy:>8.2f}")
    print(f"Duty     : Rs. {duty:>8.2f}")
    print(f"Fixed    : Rs. {FIXED_CHARGE:>8.2f}")
    print(f"Total    : Rs. {total:>8.2f}")
    print("-" * 26)


def main():
    """Print a bill for each meter reading."""
    readings = [("Riya", 85), ("Arjun", 240), ("Meera", 410)]
    for name, units in readings:
        print_bill(name, units)


main()
```

Output:

```
Customer : Riya
Units    : 85
Energy   : Rs.   255.00
Duty     : Rs.    12.75
Fixed    : Rs.    50.00
Total    : Rs.   317.75
--------------------------
Customer : Arjun
Units    : 240
Energy   : Rs.  1000.00
Duty     : Rs.    50.00
Fixed    : Rs.    50.00
Total    : Rs.  1100.00
--------------------------
Customer : Meera
Units    : 410
Energy   : Rs.  2125.00
Duty     : Rs.   106.25
Fixed    : Rs.    50.00
Total    : Rs.  2281.25
--------------------------
```

How it works:

1. `energy_charge()` is a pure function with one early return per slab. For 410 units it returns `300 + 1000 + 110 * 7.5 = 2125.0`.
2. `bill_amount()` calls `energy_charge()` and returns three values. Building larger functions out of smaller ones keeps each function short and focused.
3. `print_bill()` is the only function that prints. `:>8.2f` right-aligns each amount in 8 characters with 2 decimal places, so the amounts line up.
4. `main()` holds the program's steps and is called once, on the last line.
5. The two constants are at the top. If the duty rate changes, you edit one line.

Each function can be checked on its own. For example, `energy_charge(100)` must return `300.0` and `energy_charge(101)` must return `305.0`, which tests the slab boundary. Day 16 turns checks like these into automated tests.

Restructuring code like this without changing its behaviour is called **refactoring**. Today's project applies it to the Week 1 contact book.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `report()` above `def report():` | `NameError: name 'report' is not defined` | the function is called before it is defined | define functions first, call them below |
| `def greet():` followed by an unindented line | `IndentationError: expected an indented block after function definition on line 1` | the body is missing or not indented | indent the body by 4 spaces, or write `pass` |
| `split_bill(1500)` | `TypeError: split_bill() missing 1 required positional argument: 'people'` | too few arguments | pass one argument per required parameter |
| `split_bill(1500, 4, 2)` | `TypeError: split_bill() takes 2 positional arguments but 3 were given` | too many arguments | check the function signature |
| `book_ticket(passenger="Riya", "Pune", "Delhi")` | `SyntaxError: positional argument follows keyword argument` | a positional argument after a keyword argument | put positional arguments first |
| `book_ticket("Riya", "Pune", passenger="Arjun")` | `TypeError: book_ticket() got multiple values for argument 'passenger'` | one parameter got a value by position and by keyword | pass each parameter once |
| `def order(size="M", item):` | `SyntaxError: parameter without a default follows parameter with a default` | a required parameter after one with a default | put required parameters first |
| `add_and_print(2, 3) + 10` | `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` | the function prints instead of returning, so it returns `None` | use `return` in calculation functions |
| `print(total)` after the function ends | `NameError: name 'total' is not defined` | `total` was a local variable | return the value and store it in the caller |
| `visits += 1` inside a function | `UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value` | the assignment makes `visits` local, but it has no value yet | pass the value in and return the new value |
| `greet` without parentheses | no error, but nothing runs | the name only refers to the function | `greet()` |
| a line after `return` | no error, but the line never runs | `return` ends the function | move the line above the `return` |

---

## Summary

```python
GST_RATE = 0.18                        # constant: UPPER_CASE, defined once


def price_with_gst(price):             # definition: name and one parameter
    """Return the price including GST."""   # one-line docstring
    return price + price * GST_RATE    # return sends the value back


total = price_with_gst(1000)           # call with a positional argument


def book(passenger, seat="Sleeper"):   # required parameter, then a default
    return f"{passenger}: {seat}"


print(book("Riya"))                    # the default "Sleeper" is used
print(book("Riya", seat="AC 3-tier"))  # keyword argument replaces the default


def min_max(values):
    return min(values), max(values)    # two values returned as a tuple


low, high = min_max([3, 9, 1])         # unpack the returned tuple

# A function with no return statement returns None.
# Names assigned inside a function are local to that function.
# Data goes in through parameters; results come out with return.
# A function can change a list or dict passed to it.


def main():                            # the main steps of the program
    print(price_with_gst(500))


main()
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What does this code print, and why?

```python
def double(n):
    n * 2


print(double(4))
```

**2.** In this code, name the parameter and the argument.

```python
def tax(amount):
    return amount * 0.18


tax(500)
```

**3.** Why does Python reject `def order(size="M", item):`?

**4.** What does this code print?

```python
count = 10


def change():
    count = 99


change()
print(count)
```

**5.** What does this code print?

```python
def add_four(items):
    items.append(4)


nums = [1, 2, 3]
add_four(nums)
print(nums)
```

<details>
<summary>Answers</summary>

1. `None`. The body calculates `n * 2` but does not return it. The fix is `return n * 2`.
2. `amount` is the parameter (the name in the definition). `500` is the argument (the value in the call).
3. A required parameter cannot come after one with a default. Python could not tell which parameter a single argument is for. Write `def order(item, size="M"):`.
4. `10`. `count = 99` inside `change()` creates a new local variable. The global `count` does not change.
5. `[1, 2, 3, 4]`. `items` and `nums` are the same list, so `append()` changes the caller's list. This is a side effect.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
