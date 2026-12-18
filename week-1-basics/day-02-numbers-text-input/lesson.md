# Day 2: Numbers, Text and User Input

Most programs follow the same shape: read input, process it, and produce output. This lesson covers the pieces needed for that: the basic data types, arithmetic, string methods, reading keyboard input with `input()`, and converting values from one type to another.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Name the four basic data types and check a value's type with `type()`
- Use the seven arithmetic operators, including `//` and `%`
- Predict the order in which Python evaluates an expression
- Update a variable with `+=`, `-=` and `*=`
- Round numbers and format them for display in f-strings
- Clean and search text with string methods and the `in` operator
- Read keyboard input and convert it to the type you need

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Object** | A value stored in memory. Every value in Python is an object, and every object has a type | `42`, `"Riya"` |
| **Data type** | The category of an object. It determines which operations and methods the object supports | `int`, `str` |
| **Integer** (`int`) | A whole number: positive, negative or zero, with no size limit | `42`, `-7` |
| **Float** (`float`) | A number with a fractional part, stored in binary floating-point format | `99.5`, `3.0` |
| **String** (`str`) | An immutable sequence of characters, written in quotes | `"Pune"`, `"42"` |
| **Boolean** (`bool`) | A type with exactly two values, `True` and `False` | `is_paid = True` |
| **`type()`** | A built-in function that returns the type of an object | `type(42)` returns `<class 'int'>` |
| **Operator** | A symbol that performs an operation on one or more values | `+`, `*`, `//` |
| **Operand** | A value that an operator acts on | in `7 + 3`, `7` and `3` |
| **Arithmetic operator** | An operator that performs a numeric calculation | `+ - * / // % **` |
| **Floor division** (`//`) | Division whose result is rounded down to the nearest whole number | `7 // 2` is `3` |
| **Modulo** (`%`) | The remainder left after floor division | `7 % 2` is `1` |
| **Exponentiation** (`**`) | Raising a number to a power | `2 ** 3` is `8` |
| **Operator precedence** | The rules that decide which operator in an expression is evaluated first | `*` before `+` |
| **Augmented assignment** | An operator that updates a variable using its current value | `stock -= 2` |
| **Floating-point error** | A small difference between a decimal number and the nearest value a float can store | `0.1 + 0.2` |
| **`round()`** | A built-in function that rounds a number to a given number of decimal places | `round(3.14159, 2)` |
| **Format specifier** | Instructions after `:` inside an f-string's braces that control how a value is displayed | `{price:.2f}` |
| **Concatenation** | Joining strings end to end with `+` | `first + " " + last` |
| **`len()`** | A built-in function that returns the number of items in an object; for a string, its characters | `len("411001")` is `6` |
| **Method** | A function attached to an object and called through it | `name.upper()` |
| **Dot notation** | The syntax `object.method()` used to call a method | `email.strip()` |
| **Immutable** | Cannot be changed after creation. Operations on an immutable object return a new object | strings, numbers |
| **Return value** | The value a function or method sends back to the code that called it | `len("abc")` returns `3` |
| **Method chaining** | Calling a method on the result of another method in one expression | `email.strip().lower()` |
| **Membership operator** (`in`) | An operator that tests whether a value occurs inside another value | `"@" in email` |
| **`input()`** | A built-in function that reads one line from the keyboard and returns it as a string | `input("Name: ")` |
| **Prompt** | The text `input()` displays before it waits for input | `"Quantity: "` |
| **Type conversion** (casting) | Creating a value of one type from a value of another type | `int("24")` returns `24` |
| **Truncate** | Remove the fractional part of a number without rounding | `int(9.99)` is `9` |
| **Exception** | An error raised while a program runs. Unless handled, it stops the program | `ValueError` |
| **`ValueError`** | Raised when a value has the right type but unsuitable content | `int("hello")` |
| **`TypeError`** | Raised when an operation is applied to a type that does not support it | `"Age: " + 24` |

---

## Recall

Answer these Day 1 questions before you start.

1. What does the `=` sign do in Python?
2. Why does `print("Hi {name}")` print `{name}` instead of the name? How do you fix it?
3. What does `print("-" * 5)` display?

<details>
<summary>Answers</summary>

1. It assigns: it evaluates the expression on the right and binds the result to the name on the left. It does not test for equality.
2. Without the `f` prefix, the braces are ordinary characters. Fix: `print(f"Hi {name}")`.
3. `-----`. Multiplying a string by an integer repeats it.

</details>

---

## 1. Data Types

Every value in Python is an **object**, and every object has a **data type**. The type determines which operations are allowed: you can divide two prices, but not two names. Python checks types while the program runs, so mixing incompatible types produces an error rather than a wrong answer.

![The four basic data types: int for whole numbers such as 42, float for numbers with a fractional part such as 3.14, str for text such as Riya, and bool for the two values True and False.](images/data-types.svg)

| Type | Full name | Examples | Typical use |
|---|---|---|---|
| `int` | integer | `42`, `-7`, `0` | quantities, counts, IDs, years |
| `float` | floating-point number | `3.14`, `149.50` | prices, measurements, sensor readings |
| `str` | string | `"Riya"`, `"42"` | names, email addresses, lines from a log file |
| `bool` | Boolean | `True`, `False` | flags such as whether an order is paid |

The built-in function `type()` returns the type of a value:

```python
print(type(42))
print(type(99.5))
print(type("hello"))
print(type(True))
print(type("42"))
```

Output:

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'str'>
```

The last line matters. `"42"` is in quotes, so it is a string made of the characters `4` and `2`, not a number. Values read from files, forms and keyboard input usually arrive as strings like this, and must be converted before you calculate with them (Section 6).

```python
print("42" * 3)
print(42 * 3)
```

Output:

```
424242
126
```

The same operator behaves differently depending on the types of its operands. With a string and an integer, `*` repeats the string; with two numbers, it multiplies.

---

## 2. Arithmetic Operators

An **operator** is a symbol that performs an operation, and the values it acts on are its **operands**. In `7 + 3`, the operator is `+` and the operands are `7` and `3`. An operator combined with its operands forms an expression, which Python evaluates to a single value.

Python has seven **arithmetic operators**:

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | addition | `7 + 3` | `10` |
| `-` | subtraction | `7 - 3` | `4` |
| `*` | multiplication | `7 * 3` | `21` |
| `/` | division | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | modulo (remainder) | `7 % 2` | `1` |
| `**` | exponentiation (power) | `2 ** 3` | `8` |

Two rules cause most surprises:

- `/` always returns a `float`, even when the result is whole: `6 / 2` is `3.0`.
- `//` rounds **down**, towards negative infinity. For negative numbers this is away from zero, so `-7 // 2` is `-4`, not `-3`.

### Real-world example: floor division and modulo

Two operators split a quantity into whole units and a remainder. **Floor division** (`//`) gives the number of whole times one number fits into another, and **modulo** (`%`) gives what is left over. Converting a duration in minutes to hours and minutes is a common case:

![135 minutes drawn as a bar split into 60, 60 and 15. Two full blocks of 60 fit, so 135 // 60 is 2. The 15 minutes left over are the remainder, so 135 % 60 is 15. Together, 135 equals 60 times 2 plus 15.](images/floor-mod.svg)

```python
minutes = 135
hours = minutes // 60
remaining_minutes = minutes % 60
print(f"{hours}h {remaining_minutes}m")
```

Output:

```
2h 15m
```

`135 // 60` is `2`, the number of complete hours. `135 % 60` is `15`, the minutes that do not make a full hour. The same pattern appears in packing and batching: how many full boxes an order fills, and how many items are left for a partial box.

```python
items = 17
box_size = 5
print(f"{items // box_size} full boxes, {items % box_size} items left over")
```

Output:

```
3 full boxes, 2 items left over
```

Modulo also tests divisibility. `number % 2` is `0` for even numbers and `1` for odd ones, which you will use on Day 3.

### Operator precedence

When an expression contains several operators, Python applies **operator precedence**: a fixed order that decides which operation is evaluated first. It matches the order used in mathematics (BODMAS).

![Operator order from first to last: parentheses, then **, then * / // %, then + and -. So 2 + 3 * 4 evaluates 3 * 4 first to get 2 + 12, which is 14.](images/precedence.svg)

| Priority | Operators |
|---|---|
| 1 (highest) | `( )` parentheses |
| 2 | `**` |
| 3 | `*`, `/`, `//`, `%` |
| 4 (lowest) | `+`, `-` |

Operators with the same priority are evaluated from left to right (`**` is the exception: it groups right to left).

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(10 - 4 - 3)
```

Output:

```
14
20
3
```

In the first line, `3 * 4` is evaluated first and `2` is then added. In the second, the parentheses force the addition first. In the third, both operators have the same priority, so Python evaluates `(10 - 4) - 3`. When a formula is not obvious at a glance, add parentheses even if they are not required; they make the intended order explicit to anyone reviewing the code.

### Augmented assignment

Updating a variable from its own value, as in `stock = stock - 2`, is so common that Python has a shorter form called **augmented assignment**. The operator `-=` evaluates `stock - 2` and assigns the result back to `stock`.

![stock starts at 10. stock += 5 makes it 15, stock -= 2 makes it 13, and stock *= 2 makes it 26. Each line is short for stock = stock, followed by the operator and the number.](images/augmented-steps.svg)

```python
stock = 10
stock += 5
print(stock)
stock -= 2
print(stock)
stock *= 2
print(stock)
```

Output:

```
15
13
26
```

| Short form | Equivalent to |
|---|---|
| `stock += 5` | `stock = stock + 5` |
| `stock -= 2` | `stock = stock - 2` |
| `stock *= 2` | `stock = stock * 2` |
| `stock /= 2` | `stock = stock / 2` |

Augmented assignment is the standard way to maintain counters and running totals, for example adding each order's value to a daily revenue figure.

---

## 3. Rounding and Formatting Numbers

### Floating-point precision

Floats are stored in binary, and many decimal fractions, including `0.1`, have no exact binary representation. Python stores the nearest value it can, so arithmetic on floats can show a small **floating-point error**:

```python
print(0.1 + 0.2)
```

Output:

```
0.30000000000000004
```

This is not a Python bug; every language that uses standard floating-point numbers behaves the same way. In practice, round values before displaying them. For financial calculations where every paisa must be exact, production code uses the `decimal` module or stores amounts as whole paise in integers.

### `round()`

**`round()`** takes a number and the number of decimal places to keep:

```python
print(10 / 3)
print(round(10 / 3, 2))
print(round(9.99))
```

Output:

```
3.3333333333333335
3.33
10
```

With only one argument, `round()` returns the nearest integer. When a value is exactly halfway between two integers, `round()` chooses the even one, so `round(2.5)` is `2` and `round(3.5)` is `4`. This rule, called banker's rounding, avoids a bias towards larger numbers when many values are rounded.

### Format specifiers

`round()` changes the value itself. Often you want to keep the full value for calculation and change only how it is displayed. A **format specifier** does this: it is a set of instructions placed after a colon `:` inside the braces of an f-string.

![The f-string f"Rs. {amount:,.2f}" with amount 1234567.891. Inside the braces, amount is the value, the colon starts the format specifier, the comma adds thousands separators, .2 keeps 2 decimal places and f selects fixed-point notation. The output is Rs. 1,234,567.89.](images/format-spec.svg)

```python
price = 10 / 3
print(f"{price:.2f}")

amount = 1234567.891
print(f"Rs. {amount:,.2f}")
print(f"{8760:,}")
```

Output:

```
3.33
Rs. 1,234,567.89
8,760
```

How to read `:,.2f`:

| Part | Meaning |
|---|---|
| `:` | starts the format specifier |
| `,` | inserts a comma between each group of thousands |
| `.2` | shows 2 digits after the decimal point |
| `f` | displays the number in fixed-point (plain decimal) notation |

`f"{value:.2f}"` is the usual way to display currency amounts in reports and invoices.

---

## 4. Working with Strings

### Concatenation and repetition

Two operators work on whole strings. **Concatenation** joins strings end to end with `+`, and **repetition** uses `*` with an integer to repeat a string, which is a quick way to draw separator lines in console reports. Both operators were introduced on Day 1.

![Concatenation: "Riya" plus a space plus "Sharma" gives "Riya Sharma". Repetition: "=" times 30 gives a string of 30 equals signs.](images/str-plus-times.svg)

```python
first_name = "Riya"
last_name = "Sharma"
full_name = first_name + " " + last_name
print(full_name)
print("=" * 30)
```

Output:

```
Riya Sharma
==============================
```

### Length with `len()`

**`len()`** returns the number of characters in a string. Spaces, digits and punctuation all count.

```python
pin_code = "411001"
print(len(pin_code))
```

Output:

```
6
```

Length checks are a basic form of input validation. An Indian PIN code must have 6 characters, and a password policy might require at least 8.

### Methods and dot notation

A **method** is a function that belongs to an object and operates on it. You call a method with **dot notation**: the object, a dot, the method name and parentheses.

```
object.method_name()
```

Strings provide many methods for cleaning and inspecting text. In the example below, the square brackets in the output only mark where each string starts and ends, so the leading and trailing spaces are visible.

```python
product = "  Basmati Rice 5kg Bag  "

print(f"[{product.upper()}]")
print(f"[{product.lower()}]")
print(f"[{product.strip()}]")
print(f"[{product.replace('5kg', '10kg')}]")
print(product.count("a"))
```

Output:

```
[  BASMATI RICE 5KG BAG  ]
[  basmati rice 5kg bag  ]
[Basmati Rice 5kg Bag]
[  Basmati Rice 10kg Bag  ]
3
```

| Method | Returns |
|---|---|
| `.upper()` | a copy with all letters in uppercase |
| `.lower()` | a copy with all letters in lowercase |
| `.strip()` | a copy with whitespace (spaces, tabs, line breaks) removed from both ends |
| `.title()` | a copy with the first letter of each word in uppercase |
| `.replace(old, new)` | a copy with every occurrence of `old` replaced by `new` |
| `.count(text)` | the number of times `text` occurs |
| `.startswith(text)` | `True` if the string begins with `text` |
| `.endswith(text)` | `True` if the string ends with `text` |

The f-strings above are written with double quotes, so the strings inside the braces use single quotes (`'5kg'`). Using the same quote character inside would end the f-string early.

### Strings are immutable

Strings are **immutable**: once a string object is created, its characters cannot be changed. Methods such as `.upper()` therefore do not modify the original string. They build a new string and return it as their **return value**, and the original stays as it was.

![Left: name.upper() creates a new string "RIYA", but the result is not assigned, so name still refers to "riya" and print(name) shows riya. Right: name = name.upper() assigns the new string to name, so print(name) shows RIYA.](images/string-immutable.svg)

```python
name = "riya"
name.upper()
print(name)

name = name.upper()
print(name)
```

Output:

```
riya
RIYA
```

The second line creates `"RIYA"`, but nothing refers to it, so it is discarded. To keep the result, assign it, either back to the same name (`name = name.upper()`) or to a new one.

### Method chaining

Because each string method returns a new string, you can call another method directly on that result. This is **method chaining**, and Python evaluates the chain from left to right.

### Real-world example: cleaning user input

Text typed by users often has stray spaces and inconsistent capitalisation. Applications normalise it before storing or comparing it, so that `" Riya.Sharma@Gmail.COM"` and `"riya.sharma@gmail.com"` are recognised as the same account.

![email.strip().lower() runs from left to right. The input "   Riya.Sharma@Gmail.COM  " goes through strip(), which removes the whitespace at both ends, then lower(), which converts every letter to lowercase, giving "riya.sharma@gmail.com".](images/method-chain.svg)

```python
email = "   Riya.Sharma@Gmail.COM  "
clean_email = email.strip().lower()
print(clean_email)
```

Output:

```
riya.sharma@gmail.com
```

`email.strip()` returns `"Riya.Sharma@Gmail.COM"`, and `.lower()` is then called on that result to return `"riya.sharma@gmail.com"`.

### The membership operator `in`

The **membership operator** `in` tests whether one string occurs inside another and returns `True` or `False`. `not in` returns the opposite. A typical use is scanning log lines for a keyword such as `ERROR`.

```python
log_line = "2026-12-18 10:42:07 ERROR Payment gateway timeout"

print("ERROR" in log_line)
print("error" in log_line)
print("WARNING" not in log_line)
print(log_line.startswith("2026"))
print(log_line.endswith("success"))
```

Output:

```
True
False
True
True
False
```

The second result is `False` because string comparison is case-sensitive: `"error"` and `"ERROR"` are different strings. For a case-insensitive check, convert the text first: `"error" in log_line.lower()`.

---

## 5. Reading Input with `input()`

**`input()`** displays a prompt, waits for the user to type a line and press Enter, and returns the typed text. It is the simplest way for a script to receive data while it runs.

```python
name = input("Customer name: ")
print(f"Creating an account for {name}.")
```

Sample run (the user typed `Arjun`):

```
Customer name: Arjun
Creating an account for Arjun.
```

The string passed to `input()` is the **prompt**. End it with a space so the user's typing is separated from it.

### `input()` always returns a string

`input()` returns a `str` regardless of what the user types, including digits. Forgetting this is one of the most common causes of errors in early programs.

![The user types 24, but input() returns the string "24". Adding 1 to that string raises a TypeError. Converting it first with int("24") gives the integer 24, and 24 + 1 gives 25.](images/input-text.svg)

The wrong way:

```python
age = input("Age: ")   # the user types 24
print(age + 1)
```

Result:

```
TypeError: can only concatenate str (not "int") to str
```

`age` refers to the string `"24"`, not the integer `24`. The `+` operator cannot combine a string with an integer, so Python raises a **`TypeError`** and the program stops.

The right way is to convert the input before using it as a number:

```python
age = int(input("Age: "))   # the user types 24
print(f"Age next year: {age + 1}")
```

Sample run:

```
Age: 24
Age next year: 25
```

Read `int(input(...))` from the inside out: `input()` returns the string `"24"`, and `int()` converts it to the integer `24`.

---

## 6. Type Conversion

Creating a value of one type from a value of another type is called **type conversion**, or **casting**. Each basic type has a built-in function of the same name that performs the conversion. In real programs, conversion is usually the first step after reading data from the keyboard, a CSV file or a web form, since all of these produce strings.

![The four conversion functions from the lesson table: int("42") returns the integer 42, float("99.5") returns the float 99.5, str(42) returns the string "42", and bool(0) returns False.](images/type-conversion.svg)

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int()` | integer | `int("42")` | `42` |
| `float()` | float | `float("99.5")` | `99.5` |
| `str()` | string | `str(42)` | `"42"` |
| `bool()` | Boolean | `bool(0)` | `False` |

```python
print(int(9.99))
print(round(9.99))
print(float("3"))
```

Output:

```
9
10
3.0
```

`int()` does not round a float. It **truncates**, discarding the fractional part. Use `round()` when you need the nearest whole number.

### `ValueError`

A conversion fails with a **`ValueError`** when the string does not represent a valid number. The argument has the right type (it is a string), but its content is unsuitable.

![Three conversions. int("hello") raises a ValueError because hello is not a number. int("12.5") also raises a ValueError, because int() does not accept a decimal point in a string. float("12.5") succeeds and returns 12.5.](images/valueerror-cases.svg)

```python
print(int("hello"))
```

Result:

```
ValueError: invalid literal for int() with base 10: 'hello'
```

`int()` also rejects strings that contain a decimal point, such as `int("12.5")`. Use `float()` for values that may have a fractional part, such as prices or measurements.

An error raised while a program is running is called an **exception**. `ValueError` and `TypeError` are both exceptions. On Day 10 you will learn to handle them, so that invalid input produces a clear message instead of stopping the program.

---

## 7. Combined Example: Fuel Cost Calculator

This program reads two values, calculates the petrol needed for a trip and its cost, and prints a formatted summary.

```python
# Fuel cost calculator for a road trip
distance = float(input("Trip distance (km): "))
mileage = float(input("Bike mileage (km per litre): "))
petrol_price = 106.5   # Rs. per litre

litres = distance / mileage
cost = litres * petrol_price

print("-" * 30)
print(f"Petrol needed : {litres:.2f} L")
print(f"Total cost    : Rs. {cost:,.2f}")
print("-" * 30)
```

Sample run:

```
Trip distance (km): 350
Bike mileage (km per litre): 45
------------------------------
Petrol needed : 7.78 L
Total cost    : Rs. 828.33
------------------------------
```

How it works:

1. Each `input()` returns a string. `float()` converts it, because distance and mileage can have a fractional part.
2. `distance / mileage` calculates the litres needed, `7.777...`. The full value is kept for the cost calculation.
3. The format specifiers round only the displayed values: `:.2f` shows two decimal places, and `:,.2f` also adds thousands separators to the cost.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `input("Age: ") + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` returns a string | convert first: `int(input("Age: ")) + 1` |
| `"Age: " + 24` | `TypeError: can only concatenate str (not "int") to str` | `+` cannot combine a string and an integer | use an f-string: `f"Age: {age}"` |
| `int("12.5")` | `ValueError: invalid literal for int() with base 10: '12.5'` | `int()` does not accept a decimal point in a string | use `float("12.5")` |
| `int("hello")` | `ValueError: invalid literal for int() with base 10: 'hello'` | the string is not a number | validate the input before converting (Day 10) |
| `10 / 0` | `ZeroDivisionError: division by zero` | division by zero is undefined | check the divisor before dividing |
| `name.upper()` on its own line | no error, but `name` is unchanged | the returned string was not assigned | `name = name.upper()` |
| `7 / 2` expected to give `3` | no error, but the result is `3.5` | `/` always returns a float | use `//` for floor division |
| `int(9.99)` expected to give `10` | no error, but the result is `9` | `int()` truncates instead of rounding | use `round(9.99)` |

---

## Summary

```python
type(value)                 # int, float, str or bool
+  -  *  /  //  %  **       # arithmetic operators; / always returns a float
(2 + 3) * 4                 # parentheses control precedence
total += 5                  # augmented assignment
round(value, 2)             # round to 2 decimal places
f"{value:.2f}"              # display 2 decimal places
f"{value:,.2f}"             # 1,234.50
len(text)                   # number of characters
text.upper()  text.lower()  text.strip()  text.title()
text.replace(old, new)  text.count(sub)  text.startswith(sub)  text.endswith(sub)
text = text.strip().lower() # method chaining; assign the result
"word" in text              # membership test, returns True or False
input("Prompt: ")           # always returns a str
int(value)  float(value)  str(value)   # type conversion
```

---

## Self-Check

Answer each question before you open the answers.

**1.** What is the result of `17 % 5`?

**2.** What type does `input()` return, whatever the user types?

**3.** What does this code print?

```python
text = "5"
number = 5
print(text * 3, number * 3)
```

**4.** How do you display `3.14159` as `3.14` inside an f-string?

**5.** This code is expected to print `Mumbai`. What is wrong?

```python
city = "  mumbai "
city.strip().title()
print(city)
```

<details>
<summary>Answers</summary>

1. `2`. 5 fits into 17 three times (15), and `%` returns the remainder, 2.
2. `str`. Convert it with `int()` or `float()` before using it in a calculation.
3. `555 15`. With a string, `*` repeats it; with a number, it multiplies.
4. `f"{3.14159:.2f}"`. The specifier `.2f` displays two decimal places.
5. Strings are immutable, so the methods return a new string, and that string is never assigned. `city` still refers to the original. Fix: `city = city.strip().title()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
