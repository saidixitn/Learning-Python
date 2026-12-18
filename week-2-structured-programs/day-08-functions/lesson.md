# Day 8: Functions

In Week 1 you wrote programs as one long list of statements. That works for short programs. As a program grows, the same code appears in several places, and every change must be made in each copy.

A **function** solves this. It gives a block of code a name, so you can run it whenever you need it by writing that name. You have used functions since Day 1: `print()`, `len()` and `input()`. Today you will write your own.

**Time:** about 3 hours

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
| **Function definition** | Code that creates a function and gives it a name | `def greet(name): ...` |
| **`def`** | The keyword that starts a function definition | `def total(prices):` |
| **Function body** | The indented lines that run each time the function is called | the lines under `def` |
| **Parameter** | A name in the `def` line that receives a value when the function is called | `width` in `def area(width, height):` |
| **Function signature** | The function's name and its parameters; it shows how to call the function | `area(width, height)` |
| **Positional argument** | An argument matched to a parameter by its position | `4` and `5` in `area(4, 5)` |
| **`return` statement** | Ends the function and sends a value back | `return width * height` |
| **Caller** | The code that calls a function and receives its result | `size = area(4, 5)` |
| **Early return** | A `return` before the end of the body, used as soon as the answer is known | `if total >= 499: return 0` |
| **Default parameter value** | The value a parameter uses when the caller passes nothing for it | `def greet(name="guest"):` |
| **Required parameter** | A parameter with no default; every call must give it a value | `name` in `def greet(name):` |
| **Scope** | The part of a program where a name can be used | a name created inside a function is visible only there |
| **Local variable** | A variable created inside a function (parameters too); it exists only during that call | `total` inside `cart_total()` |
| **Global variable** | A variable created at the top level of a file, outside every function | `balance = 500` |
| **Constant** | A global variable that should not change; written in `UPPER_CASE` | `GST_RATE = 0.18` |
| **`UnboundLocalError`** | The error when a function reads a local variable before giving it a value | `visits += 1` inside a function |
| **Side effect** | A change a function makes other than returning a value, such as printing or changing a list it received | `cart.append(item)` inside a function |
| **Pure function** | A function whose result depends only on its arguments and which changes nothing else | `def square(n): return n * n` |
| **Docstring** | A string on the first line of a function body that says what the function does | `"""Return the area of a rectangle."""` |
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

A shop shows three prices, each with 18% GST added:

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

The same calculation is written three times. If the tax rate changes, you must edit three lines. If you miss one, the program prints a wrong price with no error.

With a function, the calculation is written once:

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

The output is the same, but the program is easier to change. Functions give four benefits:

| Benefit | Meaning |
|---|---|
| Reuse | Write the logic once and call it as often as you like |
| DRY principle | Each rule lives in one place, so a change is made in one place |
| Readability | A good name says *what* happens: `price_with_gst(2500)` reads like a sentence |
| Testing | You can check a function on its own: call it with known inputs and compare the result (Day 16) |

**DRY** stands for "Don't Repeat Yourself". Repeated code causes bugs, because the copies slowly become different.

---

## 2. Defining and Calling a Function

A function definition has this form:

![A function takes input, does work and gives output. Calling area(3, 4) sends 3 and 4 into the function, which returns 3 times 4, which is 12.](images/function.svg)

```
def function_name(parameters):
    statements
```

A first example:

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

The `def` line stores the function. The body does **not** run yet. It runs only when you call the function.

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

- Python reads the file from top to bottom. At the `def` line, it stores the function and skips its body.
- At `show_message()`, Python runs the body, then continues with the next line.
- Python's style guide (PEP 8) puts two blank lines before and after a function. This course follows that rule.

Because Python runs from top to bottom, you must define a function **before** you call it:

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

A function name without parentheses does not run the function. It only refers to it:

```python
print(greet)
```

Output:

```
<function greet at 0x000001F4A2B3C4D0>
```

The `0x...` number is where the function is stored in memory. It will be different on your computer. To run the function, you need the parentheses: `greet()`.

### Placeholder functions with `pass`

A function body cannot be empty. If you want to write the function names first and fill in the bodies later, use **`pass`**, which does nothing:

```python
def send_report():
    pass  # body to be written later
```

Without `pass`, Python raises `IndentationError: expected an indented block after function definition on line 1`.

---

## 3. Parameters and Arguments

Parameters let a function work with different data on each call.

![The parameter name sits in the def line of greet, the argument "Riya" sits in the call, and Python copies the argument into the parameter as if name = "Riya" ran first.](images/params-args.svg)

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

A **parameter** is the name in the definition. An **argument** is the value in the call. When you call `greet("Riya")`, Python runs `name = "Riya"` first, then the body.

| | Parameter | Argument |
|---|---|---|
| Where it appears | in the `def` line | in the function call |
| What it is | a name (a variable) | a value |
| Example | `name` | `"Riya"` |

Think of a form: the label "Name" is the parameter, and what each person writes in the box is the argument.

### Several parameters

Separate parameters with commas. An argument can be any expression; Python works out its value before the call:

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

The **function signature** is the name and its parameters: `split_bill(total, people)`. It shows how to call the function. Editors such as VS Code show it when you type the function name.

### The number of arguments must match

A parameter without a default value is **required**. Each call must give exactly one argument for it:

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

Both messages say exactly what is wrong. Read them before changing your code.

---

## 4. Returning Values

So far the functions print their result. Most useful functions **calculate** a value and give it back instead. The **`return` statement** does this.

![The path through delivery_fee(order_total, distance_km). First check: order_total >= 499. If yes, return 0, as for delivery_fee(650, 10). If no, second check: distance_km <= 3. If yes, return 30, as for delivery_fee(200, 2). If no, return 30 + (distance_km - 3) * 8, which gives 62 for delivery_fee(200, 7). Each return ends the function at once.](images/early-return.svg)

![What happens in room = rectangle_area(4, 5). 1: the call jumps into the function body with width = 4 and height = 5. 2: return width * height sends 20 back to the line that made the call, and the call is replaced by its value, so the line becomes room = 20. Then print(room) prints 20.](images/call-return.svg)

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

- The call `rectangle_area(4, 5)` is replaced by the value the function returns, here `20`.
- The **caller** (the line with the call) can store that value, print it or use it in a calculation.

### `return` ends the function at once

When `return` runs, the function stops. Lines after it are skipped. So you can return **early**, as soon as you know the answer.

Example: food delivery fees. Orders of Rs. 499 or more are delivered free. Otherwise the fee is Rs. 30 for the first 3 km and Rs. 8 for each extra kilometre.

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

Each rule is one `if` and one `return`. This is often easier to read than a long `if`/`elif`/`else` chain.

### Returning several values

`return a, b` returns both values together as a tuple (Day 5). The caller can unpack them into two variables:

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

If a function ends without a `return`, it returns `None`:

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

The function prints `Hello`, but it gives nothing back, so `result` is `None`.

---

## 5. `print()` Versus `return`

Beginners often mix these up. Compare two versions of the same function:

![Left: add_and_print shows 5 on the screen but the caller gets None, so x + 10 fails. Right: add_and_return hands 5 back to the caller, so y holds 5 and y + 10 works.](images/print-vs-return.svg)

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

`add_and_print` shows `5`, but the program cannot use that number. A calculation with it fails:

```python
total = add_and_print(2, 3) + 10
```

Output (the printed value, then the last line of the error):

```
5
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

`NoneType` is the type of `None`. The error means `None + 10` is not allowed.

| `print()` | `return` |
|---|---|
| Shows text on the screen for a person | Gives a value back to the program |
| The program cannot use the text afterwards | The caller can store, calculate with or pass on the value |
| The function keeps running | The function stops |

The rule: **functions that calculate should return their result.** Leave printing to a few functions whose job is display. A returned value can be printed, saved to a file or tested. A printed value can only be read.

---

## 6. Positional and Keyword Arguments

A **positional argument** is matched by position: the first argument goes to the first parameter, and so on.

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

Swapping two arguments changes the meaning, and Python gives no error. This logic error is easy to make.

A **keyword argument** names its parameter (as in `sep="-"`, Day 1), so the order does not matter:

```python
book_ticket(passenger="Riya", destination="Delhi", source="Pune")
book_ticket("Arjun", destination="Chennai", source="Mumbai")
```

Output:

```
Riya: Pune to Delhi
Arjun: Mumbai to Chennai
```

The second call mixes both kinds. Three rules apply.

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

Use keyword arguments when a value's meaning is not clear from its position. `resize(800, 600)` makes the reader guess; `resize(width=800, height=600)` does not.

---

## 7. Default Parameter Values

A parameter can have a **default value**, written with `=` in the definition. If the caller passes nothing for it, the default is used.

![book_ticket("Riya", "Delhi") fills passenger and destination from the call. seat_class and meal are not passed, so their defaults "Sleeper" and False are used, giving Riya to Delhi, Sleeper, no meal.](images/default-values.svg)

Example: a train booking where most passengers choose a sleeper berth and no meal.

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
- `"with meal" if meal else "no meal"` picks the first text when `meal` is `True`, otherwise the second (Day 3).
- The third call skips `seat_class` and sets only `meal`. This needs a keyword argument. By position, `True` would go to `seat_class`.

You have used defaults before: `print()` has `sep=" "` and `end="\n"`. That is why it puts a space between values and ends with a new line.

### Defaults must come after required parameters

```python
def book_ticket(seat_class="Sleeper", passenger):
    pass
```

Output (last line of the error):

```
SyntaxError: parameter without a default follows parameter with a default
```

With this definition, Python could not tell whether `book_ticket("Riya")` means `seat_class` or `passenger`. So it rejects the definition.

Use only unchangeable values as defaults: numbers, strings, `True`, `False` and `None`. A list as a default causes a bug, which Day 9 explains.

---

## 8. Scope: Local and Global Variables

![Global scope holds rate equal to 8. Inside it, the local scope of calc holds total. Code inside calc can read rate, but code outside cannot see total.](images/scope.svg)

![Two variables with the same name. The global scope holds balance = 500. Inside show_balance(), the line balance = 0 creates a separate local variable, so the function prints Inside: 0 while the global balance is untouched and the last line prints Outside: 500.](images/shadow-local.svg)

![Three moments of cart_total([120, 80, 40]). Before the call, the names prices and total do not exist. During the call, a fresh local scope holds prices = [120, 80, 40] and total = 240. After the call returns, the local names are gone: the result 240 came out through return, and print(total) outside raises NameError.](images/local-lifetime.svg)

**Scope** is the part of a program where a name can be used. Every function has its own scope.

### Local variables

A **local variable** is created inside a function. Parameters are local too. Each call gets fresh local variables, and they disappear when the call ends.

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

`total` existed only while `cart_total()` was running. The only way to get the result out is `return`.

This is useful: two functions can each have a variable called `total`, and they never affect each other.

### Global variables and constants

A **global variable** is created at the top level of the file, outside every function. A function can **read** it:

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

`GST_RATE` is a **constant**: a value that should not change while the program runs. The `UPPER_CASE` name tells other programmers not to change it. Reading constants inside functions is good practice: the value is set once, at the top of the file.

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

`balance = 0` inside the function creates a **new local variable** with the same name. The global `balance` does not change.

If a name is assigned **anywhere** in a function, Python treats it as local in the **whole** function. This causes a confusing error:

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

`visits += 1` means `visits = visits + 1`. Because `visits` is assigned in the function, it is local. Python tries to read the local `visits`, but it has no value yet.

The fix: pass the value in and return the new value.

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

Python also has a `global` statement that lets a function change a global variable. Day 9 covers it, and why it is best avoided.

| | Local variable | Global variable |
|---|---|---|
| Created by | assignment inside a function, or a parameter | assignment at the top level of the file |
| Visible in | that function only | the whole file |
| Exists until | the function call ends | the program ends |

The rule to remember: **data goes in through parameters, results come out through `return`**.

---

## 9. Mutable Arguments and Side Effects

When you pass a list or a dictionary to a function, the parameter refers to the **same object** as the caller's variable (aliasing, Day 5). Changes made inside the function are visible outside.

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

Changing an object you received is a **side effect**: a change other than the return value. Printing is a side effect too. Here the side effect is the function's purpose. Side effects cause bugs when the caller does not expect them.

The wrong way: this function changes the caller's list without saying so.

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

The caller wanted a new list, but the original prices were overwritten.

The right way: build and return a new list.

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

This is a **pure function**: its result depends only on its arguments, and it changes nothing else. The same arguments always give the same result, so pure functions are easy to test.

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

`cart = []` points the local name `cart` at a new empty list. The caller's `items` still points at the original list. Only changes made to the shared list itself, such as `append()`, `remove()` or `cart[0] = ...`, reach the caller.

---

## 10. Docstrings

A **docstring** is a string on the first line of a function body. It says what the function does.

Example: the monthly instalment (EMI) of a loan.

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

Python stores the docstring in `emi.__doc__`. Editors show it when you hover over a call, and `help(emi)` prints it. Longer docstrings come on Day 16.

| Comment | Docstring |
|---|---|
| Starts with `#` | A string in triple quotes |
| Explains *why* the code is written this way | Explains *what* the function does and how to use it |
| For people who change the code | For people who call the function |
| Ignored by Python | Stored with the function and shown by tools |

---

## 11. Designing Good Functions

A good function works, and it is also easy to use, read and change.

| Guideline | Example |
|---|---|
| One function, one job | `calculate_total()` calculates; `print_receipt()` displays |
| Name functions with a verb | `calculate_total`, `format_contact`, `send_reminder` |
| Name functions that return `True`/`False` as questions | `is_valid_phone(number)`, `has_discount(order)` |
| Return results; print only in display functions | `return total`, not `print(total)` |
| Keep `input()` out of calculation functions | then the function also works with data from a file |
| Pass data in through parameters | do not read or change global variables (constants are fine) |
| Keep functions short | if a function does not fit on one screen, split it |

### The `main()` function

A program made of functions usually has a **`main()` function**. It holds the main steps: get the data, call the other functions in order, show the results. The file ends with one call: `main()`. Reading `main()` shows the whole program at a glance. On Day 12 you will add one more line around that call.

---

## 12. Combined Example: Electricity Bill Calculator

Electricity is charged in slabs: the price per unit rises as you use more. This example uses this simple tariff:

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
2. `bill_amount()` calls `energy_charge()` and returns three values. Functions often call other functions; this keeps each one small.
3. `print_bill()` is the only function that prints. `:>8.2f` right-aligns each amount in 8 characters with 2 decimal places, so the amounts line up.
4. `main()` holds the program's steps and is called once, on the last line.
5. The two constants are at the top. If the duty rate changes, you edit one line.

You can check each function on its own. For example, `energy_charge(100)` must return `300.0` and `energy_charge(101)` must return `305.0`. On Day 16 you will turn checks like these into automated tests.

Reorganising code like this without changing its output is called **refactoring**. Today's project is to refactor the Week 1 contact book in the same way.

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
