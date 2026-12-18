# Day 8: Functions

In Week 1 you wrote programs as one long sequence of statements. That approach works for 30 lines, but not for 3,000. As a program grows, the same logic appears in several places, every change must be repeated in each copy, and the code becomes hard to read and to test. A **function** solves this problem: it packages a block of code under a name, so that you can run it whenever you need it by writing that name. You have been calling functions since Day 1 (`print()`, `len()`, `input()`). Today you will write your own. Every library in this course is built from functions: when you call `pd.read_csv()` in pandas or `model.fit()` in scikit-learn (two libraries you will use in Weeks 3 and 4), you are calling code that someone defined with the same `def` statement you learn today.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain why programs are organised into functions: reuse, the DRY principle, readability and testing
- Define a function with `def` and call it
- Distinguish a parameter from an argument
- Send a result back to the caller with `return`, and explain when a function returns `None`
- Choose correctly between `print()` and `return`
- Pass arguments by position and by keyword, and give parameters default values
- Explain local and global scope, and avoid changing global variables inside functions
- Predict how a function affects a list or dictionary passed to it
- Document a function with a one-line docstring
- Restructure a Week 1 program into small functions with a `main()` function

## Key Terms

These Week 1 terms are used throughout today's lesson: function, function call, argument and keyword argument (Day 1), return value (Day 2), `None` (Day 3), aliasing (Day 5), logic error (Day 7).

| Term | Meaning | Example |
|---|---|---|
| **Function definition** | A statement that creates a function and binds it to a name | `def greet(name): ...` |
| **`def`** | The keyword that starts a function definition | `def total(prices):` |
| **Function body** | The indented block of statements that runs each time the function is called | the lines under `def` |
| **Parameter** | A name in the function definition that receives a value when the function is called | `width` in `def area(width, height):` |
| **Function signature** | The function's name together with its parameter list; it shows how the function must be called | `area(width, height)` |
| **Positional argument** | An argument that is matched to a parameter by its position in the call | `4` and `5` in `area(4, 5)` |
| **`return` statement** | A statement that ends the function and sends a value back to the caller | `return width * height` |
| **Caller** | The code that calls a function and receives its return value | `size = area(4, 5)` |
| **Early return** | A `return` placed before the end of the body, which exits as soon as the result is known | `if total >= 499: return 0` |
| **Default parameter value** | A value that a parameter uses when the caller does not pass an argument for it | `def greet(name="guest"):` |
| **Required parameter** | A parameter without a default value; every call must supply an argument for it | `name` in `def greet(name):` |
| **Scope** | The region of a program in which a name is visible and can be used | a name created inside a function is visible only there |
| **Local variable** | A variable assigned inside a function (parameters included); it exists only while that call runs | `total` inside `cart_total()` |
| **Global variable** | A variable assigned at the top level of a script, outside every function | `balance = 500` |
| **Constant** | A global variable whose value is not meant to change; written in `UPPER_CASE` by convention | `GST_RATE = 0.18` |
| **`UnboundLocalError`** | The exception raised when a function reads a local variable before any value has been assigned to it | `visits += 1` inside a function |
| **Side effect** | Any visible change a function makes other than returning a value, such as printing or modifying an object it received | `cart.append(item)` inside a function |
| **Pure function** | A function whose result depends only on its arguments and which has no side effects | `def square(n): return n * n` |
| **Docstring** | A string literal written as the first statement of a function body, describing what the function does | `"""Return the area of a rectangle."""` |
| **DRY principle** | "Don't Repeat Yourself": each piece of logic should be written in exactly one place | one `price_with_gst()` instead of three copies |
| **Refactoring** | Changing the structure of code without changing what it does | moving repeated lines into a function |
| **`pass`** | A statement that does nothing; used as a placeholder where Python requires a block | `def send_report(): pass` |
| **`main()` function** | A function that holds the top-level flow of a program and is called once, at the end of the script | `main()` |

## Recall

1. In `print("a", "b", sep="-")`, which arguments are positional and which one is a keyword argument? What is printed?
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

1. `"a"` and `"b"` are positional arguments, and `sep="-"` is a keyword argument. It prints `a-b`.
2. `4`. A return value is the value a function gives back to the code that called it (Day 2).
3. `[1, 2, 3]`. `other` and `nums` are two names for the same list object (aliasing, Day 5). Appending through one name changes the list seen through both.

</details>

---

## 1. Why Functions Exist

Consider a shop that displays three prices including 18% GST:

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

The program works, but the same calculation is written three times. If the tax rate changes to 12%, you must find and edit three lines. If you miss one, the program prints a wrong price and raises no error: a logic error (Day 7).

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

The output is identical, but the program is now easier to change. Functions give four benefits:

| Benefit | Meaning |
|---|---|
| Reuse | The logic is written once and can be called from anywhere, any number of times |
| DRY principle | Each rule lives in one place, so a change is made in one place |
| Readability | A good name states *what* happens; `price_with_gst(2500)` reads almost like a sentence, and the reader does not need to study *how* |
| Testing | A function can be checked on its own: call it with known inputs and compare the result with the expected value (automated on Day 16) |

The **DRY principle** ("Don't Repeat Yourself") states that each piece of logic should exist in exactly one place. Repeated code is not only longer; it is a source of bugs, because copies drift apart over time.

Real-world example: a payment app checks that an amount is valid (greater than zero and below the daily limit) before sending money, before requesting money and before paying a bill. The check is written once, as a function, and all three screens call it. When the daily limit changes, a developer edits one line.

---

## 2. Defining and Calling a Function

A **function definition** is a statement that creates a function and binds it to a name. Its general form is:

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
| `greet` | the function name; it follows the same rules as variable names (`snake_case`) and is usually a verb |
| `()` | the parameter list, empty in this example |
| `:` | ends the first line; the body follows |
| indented lines | the **function body**, which runs each time the function is called |

### Defining is not running

When Python executes a `def` statement, it creates a function object and binds the name to it. The body does **not** run at that moment. It runs only when the function is called.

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

- Python reads the file from top to bottom. At the `def` line, it stores the function but skips its body.
- At `show_message()`, execution jumps into the body, runs it, and then returns to the line after the call.
- PEP 8, Python's style guide, recommends two blank lines before and after a top-level function definition. The examples in this course follow that rule.

Because Python executes from top to bottom, a function must be defined **before** the line that calls it runs:

```python
report()


def report():
    print("Report ready")
```

Output (last line of the error):

```
NameError: name 'report' is not defined
```

### The parentheses perform the call

The name of a function without parentheses refers to the function object; it does not call it:

```python
print(greet)
```

Output:

```
<function greet at 0x000001F4A2B3C4D0>
```

The number starting with `0x` is the object's memory address, written in hexadecimal (base 16, using the digits 0 to 9 and the letters a to f). It will differ on your computer. Writing `greet` alone on a line runs nothing. The parentheses are what make Python execute the body.

### Placeholder functions with `pass`

A function body cannot be empty. When you plan a program, you can write the function names first and fill in the bodies later, using the **`pass`** statement, which does nothing:

```python
def send_report():
    pass  # body to be written later
```

Without `pass`, Python raises `IndentationError: expected an indented block after function definition on line 1`.

---

## 3. Parameters and Arguments

A function becomes useful when it can work with different data on each call. You make that possible with parameters.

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

A **parameter** is the name written in the definition. An **argument** is the value written in the call. When the function is called, Python assigns each argument to its parameter, as if `name = "Riya"` were executed at the start of the body.

| | Parameter | Argument |
|---|---|---|
| Where it appears | in the `def` line | in the function call |
| What it is | a name (a variable) | a value, or an expression that produces a value |
| Example | `name` | `"Riya"` |

A form is a useful comparison: the label "Name" printed on the form is the parameter; what each person writes in that box is the argument.

### Several parameters

Parameters are separated by commas. Arguments can be any expression, because Python evaluates them before the call:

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

The **function signature** is the name together with the parameter list: `split_bill(total, people)`. It tells you how the function must be called. Code editors such as VS Code show the signature when you type the function name.

### The number of arguments must match

Each parameter without a default value is a **required parameter**. A call must supply exactly one argument for each:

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

Both messages name the function and say exactly what is wrong. Read them before changing anything.

---

## 4. Returning Values

The functions so far print their result. Most useful functions **compute** a value and give it back to the caller instead. The **`return` statement** does this.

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

- `rectangle_area(4, 5)` is an expression. Its value is whatever the function returns, here `20`.
- The **caller** (the line containing the call) receives that value and decides what to do with it: store it, print it or use it in a calculation.
- A call can appear anywhere a value can appear: in an assignment, in an f-string, in arithmetic, or as an argument to another function.

### `return` ends the function immediately

As soon as a `return` statement executes, the function stops. Any lines after it in the body are skipped. This allows an **early return**: exit as soon as the answer is known.

Real-world example: a food delivery app's fee rules. Orders of Rs. 499 or more are delivered free. Otherwise the fee is Rs. 30 for the first 3 km and Rs. 8 for each further kilometre.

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
| `delivery_fee(650, 10)` | true: returns at once | not evaluated | `0` |
| `delivery_fee(200, 2)` | false | true: returns | `30` |
| `delivery_fee(200, 7)` | false | false | `30 + 4 * 8 = 62` |

Early returns keep code flat: each rule is one `if` followed by its result, without a deep ladder of `elif` and `else`. Both styles are correct; choose the one that reads more clearly.

### Returning several values

A function can return only one object, but that object can be a tuple. `return a, b` packs the values into a tuple (packing, Day 5), and the caller can unpack them:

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

Every function call produces a value. If the body finishes without reaching a `return` statement, or if `return` is written with no value, the function returns `None`:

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

`print("Hello")` inside the function displays text, but the function itself returns nothing useful, so `result` is `None`.

---

## 5. `print()` Versus `return`

Confusing these two is the most common mistake beginners make with functions. Compare two versions of the same function:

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

`add_and_print` displayed `5`, but the program cannot use that number. Trying to calculate with it fails:

```python
total = add_and_print(2, 3) + 10
```

Output (the printed value, then the last line of the error):

```
5
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

`NoneType` is the type of `None`. The error says that `None + 10` is not a valid operation.

| `print()` | `return` |
|---|---|
| Displays text on the screen for a person to read | Sends a value back to the caller for the program to use |
| The program cannot use the displayed text afterwards | The caller can store the value, calculate with it or pass it on |
| The function continues after printing | The function ends immediately |

The rule: **functions that calculate should return their result.** Printing belongs in a small number of functions whose job is display. A function that returns can be used to print, to save to a file, to send over an API or to test. A function that only prints can do nothing but print.

Real-world example: a ride-hailing app calculates the fare once. The same value is shown on the screen, written on the emailed receipt, and added to the driver's earnings report. That is only possible because the fare function returns the number instead of printing it.

---

## 6. Positional and Keyword Arguments

A **positional argument** is matched to a parameter by its position: the first argument goes to the first parameter, and so on.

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

Swapping two positional arguments changes the meaning, and Python raises no error. This is a logic error that is easy to make when a function has several parameters of the same type.

A **keyword argument** (Day 1, `sep="-"`) names the parameter it is meant for, so the order no longer matters:

```python
book_ticket(passenger="Riya", destination="Delhi", source="Pune")
book_ticket("Arjun", destination="Chennai", source="Mumbai")
```

Output:

```
Riya: Pune to Delhi
Arjun: Mumbai to Chennai
```

The second call mixes both kinds: one positional argument, then keyword arguments. Three rules apply.

**Rule 1: positional arguments must come before keyword arguments.**

```python
book_ticket(passenger="Riya", "Pune", "Delhi")
```

Output (last line of the error):

```
SyntaxError: positional argument follows keyword argument
```

**Rule 2: each parameter receives exactly one value.**

```python
book_ticket("Riya", "Pune", passenger="Arjun")
```

Output (last line of the error):

```
TypeError: book_ticket() got multiple values for argument 'passenger'
```

`"Riya"` was already assigned to `passenger` by position, so the keyword argument tries to assign it a second time.

**Rule 3: the keyword must match a parameter name.**

```python
book_ticket("Riya", "Pune", to="Delhi")
```

Output (last line of the error):

```
TypeError: book_ticket() got an unexpected keyword argument 'to'
```

When to use keyword arguments: whenever the meaning of a value is not obvious from its position. `resize(800, 600)` leaves the reader guessing; `resize(width=800, height=600)` does not. Data science libraries rely on this heavily. On Day 25 you will write calls such as `train_test_split(X, y, test_size=0.2, random_state=42)`, where every option is passed by keyword.

---

## 7. Default Parameter Values

A parameter can have a **default parameter value**, written with `=` in the definition. If the caller does not pass an argument for it, the default is used.

![book_ticket("Riya", "Delhi") fills passenger and destination from the call. seat_class and meal are not passed, so their defaults "Sleeper" and False are used, giving Riya to Delhi, Sleeper, no meal.](images/default-values.svg)

Real-world example: a train booking form where most passengers choose a sleeper berth and no meal.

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

- `passenger` and `destination` are required parameters. `seat_class` and `meal` are optional, because they have defaults.
- `"with meal" if meal else "no meal"` is a conditional expression (Day 3): it picks the first string when `meal` is `True` and the second when it is `False`.
- The third call skips `seat_class` and sets only `meal`. This is possible only with a keyword argument; by position, `True` would have been assigned to `seat_class`.

You have already used default values: `print()` has the parameters `sep=" "` and `end="\n"`, which is why it normally separates values with a space and ends with a newline.

### Defaults must come after required parameters

```python
def book_ticket(seat_class="Sleeper", passenger):
    pass
```

Output (last line of the error):

```
SyntaxError: parameter without a default follows parameter with a default
```

Python matches positional arguments from left to right. With this definition, it could not tell whether the first argument of `book_ticket("Riya")` was meant for `seat_class` or for `passenger`, so the definition is rejected.

Use only immutable values as defaults: numbers, strings, `True`, `False` and `None`. A list used as a default value causes a well-known bug, which Day 9 explains.

Real-world note: library functions often have dozens of parameters with defaults, so that simple calls stay short. `pd.read_csv("orders.csv")` relies on the defaults of about fifty optional parameters. You override only the few you need, by keyword: `pd.read_csv("orders.csv", sep=";")`.

---

## 8. Scope: Local and Global Variables

![Global scope holds rate equal to 8. Inside it, the local scope of calc holds total. Code inside calc can read rate, but code outside cannot see total.](images/scope.svg)

![Two variables with the same name. The global scope holds balance = 500. Inside show_balance(), the line balance = 0 creates a separate local variable, so the function prints Inside: 0 while the global balance is untouched and the last line prints Outside: 500.](images/shadow-local.svg)

![Three moments of cart_total([120, 80, 40]). Before the call, the names prices and total do not exist. During the call, a fresh local scope holds prices = [120, 80, 40] and total = 240. After the call returns, the local names are gone: the result 240 came out through return, and print(total) outside raises NameError.](images/local-lifetime.svg)

**Scope** is the region of a program in which a name can be used. Every function creates its own scope.

### Local variables

A **local variable** is a variable assigned inside a function. Parameters are local variables too. Each call creates a fresh set of local variables, and they are discarded when the call ends.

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

`total` existed only while `cart_total()` was running. Outside the function, the name does not exist. The only way to get the result out is the return value.

This isolation is useful: two functions can both use a variable called `total`, and they will never interfere with each other.

### Global variables and constants

A **global variable** is assigned at the top level of the file, outside every function. A function can **read** a global variable:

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

`GST_RATE` is a **constant**: a global variable whose value is not meant to change while the program runs. Python does not enforce this. The `UPPER_CASE` name is a convention that tells other programmers not to reassign it. Reading constants inside functions is normal and good practice: the rate is defined in one place, near the top of the file.

### Assignment inside a function creates a local variable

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

The assignment `balance = 0` inside the function created a **new local variable** that happens to have the same name. The global `balance` was not changed.

Python decides whether a name is local by looking at the whole function body before running it: if the name is assigned **anywhere** in the function, it is local **everywhere** in that function. This produces a confusing error:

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

`visits += 1` means `visits = visits + 1`. Because `visits` is assigned in the function, it is local. To compute `visits + 1`, Python must first read the local `visits`, which has no value yet. This is an **`UnboundLocalError`**.

The correct fix is not to reach for the global variable but to pass the value in and return the new value:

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

Python does have a `global` statement that allows a function to reassign a global variable. Day 9 covers it, together with the reasons professional code avoids it.

| | Local variable | Global variable |
|---|---|---|
| Created by | assignment inside a function, including parameters | assignment at the top level of the file |
| Visible in | that function only | the whole file |
| Exists until | the function call ends | the program ends |

The guiding rule is **data in through parameters, results out through `return`**.

---

## 9. Mutable Arguments and Side Effects

When you pass a list or a dictionary to a function, the parameter refers to the **same object** as the caller's variable. This is aliasing (Day 5) across a function call. Changes made through the parameter are visible to the caller.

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

Modifying an object received as an argument is a **side effect**: a visible change other than the return value. Printing is also a side effect. Side effects are sometimes the purpose of a function, as here. They cause bugs when they are hidden:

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

The caller expected a new list of discounted prices, but the original prices were overwritten. The safer version builds and returns a new list:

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

This version is a **pure function**: its result depends only on its arguments, and it changes nothing outside itself. Pure functions are the easiest to test and to reason about, because calling them twice with the same arguments always gives the same result. pandas follows the same idea: most of its operations return a new object instead of changing the original (Day 20).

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

`cart = []` rebinds the local name `cart` to a new, empty list. The caller's `items` still refers to the original list. Only changes made to the shared object itself (`append()`, `remove()`, `cart[0] = ...`) are visible to the caller. Changing an object in place like this is called mutation.

---

## 10. Docstrings

A **docstring** is a string literal written as the first statement of a function body. It describes what the function does.

Real-world example: the monthly instalment (EMI) of a loan, as shown by banking apps.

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

Conventions for a one-line docstring (from PEP 257, Python's docstring guide):

- Use triple double quotes, `"""..."""`, even for one line.
- Place it immediately below the `def` line.
- Describe what the function does as a command: "Return the monthly instalment", not "Returns" or "This function returns".
- End with a period.

Python stores the docstring on the function object, in the attribute `__doc__`. Editors display it when you hover over a function call, and calling `help(emi)` displays it together with the function's signature. Longer docstrings that describe each parameter are covered on Day 16.

| Comment | Docstring |
|---|---|
| Starts with `#` | A string literal in triple quotes |
| Explains *why* a line of code is written as it is | Explains *what* the function does and how to use it |
| Written for people who maintain the code | Written for people who call the function |
| Discarded by Python | Stored on the function and shown by tools |

---

## 11. Designing Good Functions

Writing a function that works is the first step. Writing one that is easy to use, read and change is the professional standard.

| Guideline | Example |
|---|---|
| One function, one job | `calculate_total()` computes; `print_receipt()` displays |
| Name functions with a verb describing the job | `calculate_total`, `format_contact`, `send_reminder` |
| Name functions that return `True`/`False` as questions | `is_valid_phone(number)`, `has_discount(order)` |
| Return results; print only in display functions | `return total`, not `print(total)` |
| Keep `input()` out of calculation functions | the same function then works with data from a file or an API |
| Pass data in through parameters | avoid reading or changing global variables, constants excepted |
| Keep functions short | if a function no longer fits on one screen, split it |

### The `main()` function

A program built from functions usually has a **`main()` function** that contains the top-level flow: read the data, call the other functions in order, display the results. The script then ends with a single call, `main()`. The reader can see the whole program's structure by reading `main()` alone. On Day 12 you will add one more line around that call, `if __name__ == "__main__":`, which matters once your files import each other.

---

## 12. Combined Example: Electricity Bill Calculator

Electricity boards charge by slabs: the price per unit rises as consumption rises. This example uses the following simplified tariff:

| Units consumed | Rate per unit |
|---|---|
| first 100 units | Rs. 3.00 |
| next 200 units (101 to 300) | Rs. 5.00 |
| above 300 units | Rs. 7.50 |

An electricity duty of 5% is added to the energy charge, plus a fixed charge of Rs. 50.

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

1. `energy_charge()` is a pure function with early returns, one per slab. For 410 units it returns `300 + 1000 + 110 * 7.5 = 2125.0`.
2. `bill_amount()` calls `energy_charge()` and returns three values as a tuple. Functions calling other functions is normal: each one stays small.
3. `print_bill()` is the only function that prints. It unpacks the tuple returned by `bill_amount()`. The format specifier `:>8.2f` right-aligns each amount in a width of 8 characters with two decimal places (Days 2 and 5), so the amounts line up in a column.
4. `main()` holds the program flow and is called once, on the last line.
5. The two constants sit at the top of the file. If the duty rate changes, one line changes.

Each function can be checked in isolation. For example, `energy_charge(100)` must return `300.0` and `energy_charge(101)` must return `305.0`. On Day 16 you will turn checks like these into automated tests.

Restructuring code like this, without changing its output, is called **refactoring**. Your project today is to refactor the Week 1 contact book in the same way.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `report()` above `def report():` | `NameError: name 'report' is not defined` | the function is called before the `def` statement has run | define functions at the top, call them below |
| `def greet():` followed by an unindented line | `IndentationError: expected an indented block after function definition on line 1` | the body is missing or not indented | indent the body by 4 spaces, or write `pass` |
| `split_bill(1500)` | `TypeError: split_bill() missing 1 required positional argument: 'people'` | too few arguments | pass one argument per required parameter |
| `split_bill(1500, 4, 2)` | `TypeError: split_bill() takes 2 positional arguments but 3 were given` | too many arguments | check the function signature |
| `book_ticket(passenger="Riya", "Pune", "Delhi")` | `SyntaxError: positional argument follows keyword argument` | a positional argument written after a keyword argument | put positional arguments first |
| `book_ticket("Riya", "Pune", passenger="Arjun")` | `TypeError: book_ticket() got multiple values for argument 'passenger'` | the same parameter received a value by position and by keyword | pass each parameter once |
| `def f(a=1, b):` | `SyntaxError: parameter without a default follows parameter with a default` | a required parameter placed after one with a default | put required parameters first |
| `add_and_print(2, 3) + 10` | `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` | the function prints instead of returning, so it returns `None` | use `return` in calculation functions |
| `print(total)` after the function ends | `NameError: name 'total' is not defined` | `total` was a local variable | return the value and store it in the caller |
| `visits += 1` inside a function | `UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value` | assignment makes `visits` local, but it has no value yet | pass the value in as a parameter and return the new value |
| `greet` without parentheses | no error, but nothing runs | the name refers to the function; it does not call it | `greet()` |
| a statement placed after `return` | no error, but the statement never runs | `return` ends the function immediately | move the statement above the `return` |

---

## Summary

```python
GST_RATE = 0.18                        # constant: UPPER_CASE, defined once


def price_with_gst(price):             # definition: name and one parameter
    """Return the price including GST."""   # one-line docstring
    return price + price * GST_RATE    # return sends the value to the caller


total = price_with_gst(1000)           # call with a positional argument


def book(passenger, seat="Sleeper"):   # required parameter, then a default
    pass                               # placeholder body


book("Riya")                           # the default "Sleeper" is used
book("Riya", seat="AC 3-tier")         # keyword argument overrides the default


def min_max(values):
    return min(values), max(values)    # several values returned as a tuple


low, high = min_max([3, 9, 1])         # unpacking the returned tuple

# A function with no return statement returns None.
# Names assigned inside a function are local to that function.
# Pass data in through parameters; send results out with return.
# Lists and dicts passed as arguments can be changed by the function.


def main():                            # top-level flow of the program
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

**2.** In the following code, name the parameter and the argument.

```python
def tax(amount):
    return amount * 0.18


tax(500)
```

**3.** Why does Python reject `def order(size="M", item):`?

**4.** What does this code print?

```python
x = 10


def change():
    x = 99


change()
print(x)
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

1. `None`. The body calculates `n * 2` but does not return it, so the function returns `None`. The fix is `return n * 2`.
2. `amount` is the parameter (the name in the definition). `500` is the argument (the value in the call).
3. A parameter without a default cannot follow a parameter with a default. Python matches positional arguments from left to right, so it could not tell which parameter a single argument was meant for. Write `def order(item, size="M"):`.
4. `10`. The assignment inside `change()` creates a new local variable `x`. The global `x` is unchanged.
5. `[1, 2, 3, 4]`. The parameter `items` refers to the same list as `nums`, so `append()` changes the caller's list. This is a side effect.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
