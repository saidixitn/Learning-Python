# Day 2: Numbers, Text and User Input

This lesson covers the basic data types in Python, arithmetic with numbers, rounding and formatting, working with text through string methods, reading input from the user with `input()`, and converting values from one type to another. Almost every program takes some input, performs calculations on it and displays a result. This lesson gives you all three parts.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Name the four basic data types and check the type of any value with `type()`
- Use all seven arithmetic operators, including floor division and modulo
- Predict the order in which Python evaluates an expression (operator precedence)
- Update a variable with augmented assignment (`+=`, `-=`, `*=`)
- Round numbers and format them for display with format specifiers
- Clean and inspect text with string methods and the `in` operator
- Read input from the user and convert it to the correct type

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Object** | A piece of data stored in memory, together with its type | `42`, `"Riya"` |
| **Data type** | The kind of value an object is; it decides what you can do with the value | `int`, `str` |
| **Integer** (`int`) | A whole number, positive, negative or zero | `42`, `-7` |
| **Float** (`float`) | A number with a decimal point (a floating-point number) | `99.5`, `3.0` |
| **String** (`str`) | A sequence of characters (text), written in quotes | `"Pune"`, `"42"` |
| **Boolean** (`bool`) | A type with exactly two values, `True` and `False` | `is_paid = True` |
| **`type()`** | A built-in function that returns the type of a value | `type(42)` gives `<class 'int'>` |
| **Operator** | A symbol that performs an operation on values | `+`, `*`, `//` |
| **Operand** | A value that an operator acts on | in `7 + 3`, `7` and `3` |
| **Arithmetic operator** | An operator that performs a mathematical calculation | `+ - * / // % **` |
| **Floor division** (`//`) | Division that rounds the result down to the nearest whole number | `7 // 2` is `3` |
| **Modulo** (`%`) | The operator that gives the remainder of a division | `7 % 2` is `1` |
| **Exponentiation** (`**`) | Raising a number to a power | `2 ** 3` is `8` |
| **Operator precedence** | The rules that decide which operator is evaluated first | `*` before `+` |
| **Augmented assignment** | An operator that updates a variable using its current value | `score += 5` |
| **Floating-point precision** | The small rounding error that occurs because computers store decimals in binary | `0.1 + 0.2` |
| **`round()`** | A built-in function that rounds a number to a given number of decimal places | `round(3.14159, 2)` |
| **Format specifier** | Instructions after `:` inside an f-string's braces that control how a value is displayed | `{price:.2f}` |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` |
| **`len()`** | A built-in function that returns the number of items in a value; for a string, the number of characters | `len("chai")` is `4` |
| **Method** | A function that belongs to an object and is called on that object | `name.upper()` |
| **Dot notation** | The syntax `object.method()` used to call a method | `email.strip()` |
| **Immutable** | Cannot be changed after it is created; strings are immutable | `name.upper()` returns a new string |
| **Return value** | The value a function or method gives back when it finishes | `len("abc")` returns `3` |
| **Method chaining** | Calling several methods one after another in one expression | `email.strip().lower()` |
| **Membership operator** (`in`) | An operator that checks whether one value is contained in another | `"@" in email` |
| **`input()`** | A built-in function that pauses the program, reads a line typed by the user and returns it as a string | `input("Name: ")` |
| **Prompt** | The text that `input()` displays to tell the user what to type | `"What is your name? "` |
| **Type conversion** (casting) | Creating a value of one type from a value of another type | `int("24")` gives `24` |
| **Truncate** | Cut off the decimal part of a number without rounding | `int(9.99)` is `9` |
| **Exception** | An error that occurs while the program is running and stops it | `ValueError` |
| **`ValueError`** | The exception raised when a value has the right type but an invalid content | `int("hello")` |
| **`TypeError`** | The exception raised when an operation is used with a type it does not support | `"Age: " + 24` |

---

## Recall

Answer these questions from Day 1 before you continue.

1. What does the `=` sign do in Python?
2. Why does `print("Hi {name}")` print `{name}` instead of the name? How do you fix it?
3. What does `print("-" * 5)` display?

<details>
<summary>Answers</summary>

1. It is the assignment operator. It binds the name on the left to the value on the right. It does not mean "is equal to".
2. The `f` prefix is missing, so the braces are treated as ordinary text. Fix: `print(f"Hi {name}")`.
3. `-----`. String repetition repeats the string five times.

</details>

---

## 1. Data Types

Every value in Python is an **object**: a piece of data stored in memory, together with its type. Every object has a **data type**. The type decides what the value represents and which operations are allowed on it. A price, a name and a yes/no answer are different kinds of data, so Python stores them as different types.

![The four basic data types: int for whole numbers like 42, float for decimals like 3.14, str for text like Riya, and bool for True or False.](images/data-types.svg)

| Type | Full name | Examples | Typical use |
|---|---|---|---|
| `int` | integer | `42`, `-7`, `0` | likes on a post, runs in a cricket match |
| `float` | floating-point number | `3.14`, `149.50` | prices, temperatures, distances |
| `str` | string | `"Riya"`, `"42"` | names, messages, email addresses |
| `bool` | Boolean | `True`, `False` | whether a user is logged in or an order is paid |

The built-in function `type()` returns the type of any value:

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

The last line matters. `"42"` is written in quotes, so it is a string: the character `4` followed by the character `2`. The integer `42` is a number you can calculate with. They look similar on screen, but they are different types and behave differently.

```python
print("42" * 3)
print(42 * 3)
```

Output:

```
424242
126
```

With a string, `*` performs repetition. With an integer, `*` performs multiplication. The same operator does different work depending on the type of its operands.

---

## 2. Arithmetic Operators

An **operator** is a symbol that performs an operation. The values it acts on are called **operands**. In `7 + 3`, the operator is `+` and the operands are `7` and `3`.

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

Two rules to remember:

- `/` always returns a `float`, even when the division is exact. `6 / 2` is `3.0`, not `3`.
- `//` rounds the result **down** to the nearest whole number. For negative numbers, "down" means towards negative infinity, so `-7 // 2` is `-4`, not `-3`.

### Real-world example: floor division and modulo

![17 slices shared by 5 friends. The slices make three full rounds of 5, so 17 // 5 is 3, and 2 slices are left over, so 17 % 5 is 2. Together, 17 equals 5 times 3 plus 2.](images/floor-mod.svg)

**Floor division** and **modulo** are used together to split a quantity into whole units and a remainder. A film running time is a common case:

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

`135 // 60` is `2` (two full hours). `135 % 60` is `15` (the minutes left after removing those two hours).

The same idea applies to sharing items:

```python
slices = 17
friends = 5
print(f"Each person gets {slices // friends}, with {slices % friends} left over")
```

Output:

```
Each person gets 3, with 2 left over
```

A common use of modulo is checking whether a number is even: `number % 2` is `0` for every even number and `1` for every odd number. You will use this on Day 3.

### Operator precedence

When an expression contains several operators, Python follows **operator precedence**: a fixed order that decides which operation is evaluated first. It matches the order used in school mathematics (BODMAS).

![Operator order from first to last: parentheses, then **, then * / // %, then + and -. So 2 + 3 * 4 works out 3 * 4 first to get 2 + 12, which is 14.](images/precedence.svg)

| Priority | Operators |
|---|---|
| 1 (highest) | `( )` parentheses |
| 2 | `**` |
| 3 | `*`, `/`, `//`, `%` |
| 4 (lowest) | `+`, `-` |

Operators with the same priority are evaluated from left to right.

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

In the first line, `3 * 4` is evaluated first, then `2` is added. In the second line, the parentheses force the addition first. In the third line, both operators have the same priority, so Python works left to right: `(10 - 4) - 3`.

If an expression is hard to read, add parentheses. They remove any doubt for both Python and the reader.

### Augmented assignment

On Day 1 you updated a variable with `followers = followers + 1`. Python has a shorter form called **augmented assignment**. It combines an arithmetic operator with assignment.

![score starts at 10. score += 5 makes it 15, score -= 2 makes it 13, and score *= 2 makes it 26. Each line is short for score = score, then the operator and the number.](images/augmented-steps.svg)

```python
score = 10
score += 5
print(score)
score -= 2
print(score)
score *= 2
print(score)
```

Output:

```
15
13
26
```

| Augmented form | Equivalent to |
|---|---|
| `score += 5` | `score = score + 5` |
| `score -= 2` | `score = score - 2` |
| `score *= 2` | `score = score * 2` |
| `score /= 2` | `score = score / 2` |

Augmented assignment is the standard way to update counters and running totals.

---

## 3. Rounding and Formatting Numbers

### Floating-point precision

Run this line:

```python
print(0.1 + 0.2)
```

Output:

```
0.30000000000000004
```

This is not a bug in Python. Computers store floats in binary (base 2), and many decimal fractions such as `0.1` cannot be represented exactly in binary. The tiny difference is called a **floating-point precision** error. It appears in every programming language. For this reason, you should always round floats before displaying them, especially money.

### `round()`

The built-in function **`round()`** takes a number and the number of decimal places to keep:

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

When you omit the second argument, `round()` returns the nearest integer.

One detail: when a number is exactly halfway, `round()` rounds to the nearest **even** number. `round(2.5)` is `2` and `round(3.5)` is `4`. This method is called "round half to even" and it reduces bias when many values are rounded.

### Format specifiers

`round()` changes the value. Often you only want to change how the value is **displayed**. For that, use a **format specifier**: instructions written after a colon `:` inside the braces of an f-string.

![The f-string f"Rs. {amount:,.2f}" with amount 1234567.891. Inside the braces, amount is the value, the colon starts the format, the comma adds thousands separators, .2 keeps 2 decimal places and f shows a fixed decimal number. The output is Rs. 1,234,567.89.](images/format-spec.svg)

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

How to read the format specifier `:,.2f`:

| Part | Meaning |
|---|---|
| `:` | starts the format specifier |
| `,` | insert a comma as the thousands separator |
| `.2` | show 2 digits after the decimal point |
| `f` | display the value as a fixed-point (decimal) number |

`f"{price:.2f}"` is the most common way to display money in Python.

---

## 4. Working with Strings

### Concatenation and repetition

![Concatenation: "Virat" plus a space plus "Kohli" gives "Virat Kohli". Repetition: "Go " times 3 gives "Go Go Go " with three copies side by side.](images/str-plus-times.svg)

**Concatenation** joins strings end to end with `+`. Repetition repeats a string with `*`. You met both briefly on Day 1.

```python
first_name = "Virat"
last_name = "Kohli"
full_name = first_name + " " + last_name
print(full_name)
print("Go " * 3)
```

Output:

```
Virat Kohli
Go Go Go 
```

### Length with `len()`

The built-in function **`len()`** returns the number of characters in a string. Spaces and symbols count as characters.

```python
password = "chai123"
print(len(password))
```

Output:

```
7
```

Every "password must contain at least 8 characters" rule on a website is implemented with a length check like this.

### Methods and dot notation

A **method** is a function that belongs to an object. You call it with **dot notation**: the object, a dot, the method name, and parentheses.

```
value.method_name()
```

Strings have many methods. The square brackets in the output below are printed only to make the spaces at the start and end visible.

```python
message = "  Hello Python World  "

print(f"[{message.upper()}]")
print(f"[{message.lower()}]")
print(f"[{message.strip()}]")
print(f"[{message.replace('Python', 'AI')}]")
print(message.count("o"))
```

Output:

```
[  HELLO PYTHON WORLD  ]
[  hello python world  ]
[Hello Python World]
[  Hello AI World  ]
3
```

| Method | What it returns |
|---|---|
| `.upper()` | a copy with all letters in uppercase |
| `.lower()` | a copy with all letters in lowercase |
| `.strip()` | a copy with whitespace (spaces, tabs and line breaks) removed from both ends |
| `.title()` | a copy with the first letter of each word in uppercase |
| `.replace(old, new)` | a copy with every `old` replaced by `new` |
| `.count(text)` | the number of times `text` appears |
| `.startswith(text)` | `True` if the string begins with `text` |
| `.endswith(text)` | `True` if the string ends with `text` |

Notice that `'Python'` is written with single quotes inside the f-string. The f-string itself uses double quotes, so a different quote character is used inside to avoid ending the string early.

### Strings are immutable

Strings are **immutable**: once a string is created, it cannot be changed. A method such as `.upper()` does not modify the original string. It creates a new string and gives it back as its **return value**.

![Left: name.upper() makes a new string "RIYA" but it is not saved, so name still holds "riya" and print(name) shows riya. Right: name = name.upper() stores the new string, so name now refers to "RIYA" and print(name) shows RIYA.](images/string-immutable.svg)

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

The second line creates `"RIYA"`, but the result is not stored anywhere, so it is lost. To keep the result, assign it to a variable, as in `name = name.upper()`.

### Method chaining

Because each string method returns a new string, you can call another method on that result straight away. This is called **method chaining**. Python evaluates the chain from left to right.

### Real-world example: cleaning user input

Users often type extra spaces or mixed capital letters. Applications clean such input before saving it, so that the same email address is always stored in the same form.

![email.strip().lower() runs from left to right. The typed text "   Riya.Sharma@Gmail.COM  " goes through strip(), which removes the spaces at both ends, then lower(), which makes every letter lowercase, giving "riya.sharma@gmail.com".](images/method-chain.svg)

```python
email = "   Riya.Sharma@Gmail.COM  "
clean_email = email.strip().lower()
print(clean_email)
```

Output:

```
riya.sharma@gmail.com
```

`email.strip()` returns `"Riya.Sharma@Gmail.COM"`. Then `.lower()` is called on that result and returns `"riya.sharma@gmail.com"`. Sign-up forms on most websites perform this same normalisation.

### The membership operator `in`

The **membership operator** `in` checks whether one string appears inside another. It returns a Boolean. The operator `not in` returns the opposite result.

```python
post = "I love Python and chai"

print("Python" in post)
print("python" in post)
print("Java" not in post)
print(post.startswith("I"))
print(post.endswith("coffee"))
```

Output:

```
True
False
True
True
False
```

The second result is `False` because string comparison is case-sensitive, just as variable names are (Day 1): `"python"` and `"Python"` are different strings. To search without regard to case, convert the text first, for example `"python" in post.lower()`.

---

## 5. Reading Input with `input()`

The built-in function **`input()`** displays a prompt, pauses the program, waits for the user to type a line and press Enter, and then returns what was typed.

```python
name = input("What is your name? ")
print(f"Nice to meet you, {name}.")
```

Sample run (the user typed `Arjun`):

```
What is your name? Arjun
Nice to meet you, Arjun.
```

The text inside the parentheses is the **prompt**. Add a space at the end of the prompt so that the user's typing does not touch the question.

### `input()` always returns a string

This is the most common source of errors for beginners. Whatever the user types, even digits, `input()` returns a `str`.

![You type 24, but input() returns the text "24", a str. Adding 1 to that text fails with a TypeError. Converting it first with int("24") gives the number 24, and 24 + 1 gives 25.](images/input-text.svg)

```python
age = input("Your age? ")   # the user types 24
print(age + 1)
```

Result:

```
TypeError: can only concatenate str (not "int") to str
```

`age` holds the string `"24"`, not the integer `24`. The `+` operator cannot combine a string and an integer, so Python raises a **`TypeError`**: the operation is not supported for these types.

The fix is to convert the input to a number before using it:

```python
age = int(input("Your age? "))   # the user types 24
print(f"Next year you will be {age + 1}")
```

Sample run:

```
Your age? 24
Next year you will be 25
```

Read `int(input(...))` from the inside out. First `input()` returns the text `"24"`. Then `int()` converts that text to the integer `24`.

---

## 6. Type Conversion

![The four conversion functions from the lesson table: int("42") gives the integer 42, float("99.5") gives the float 99.5, str(42) gives the string "42", and bool(0) gives False.](images/type-conversion.svg)

**Type conversion**, also called **casting**, means creating a value of one type from a value of another type. Python provides a built-in function for each basic type:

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

`int()` on a float does not round. It **truncates**: it removes the decimal part. Use `round()` when you want the nearest whole number.

### `ValueError`

If the text cannot be read as a number, the conversion fails with a **`ValueError`**. The type is correct (it is a string), but its content is not a valid number.

![Three conversions. int("hello") fails with a ValueError because hello is not a number. int("12.5") also fails, because int() does not accept a decimal point. float("12.5") works and gives 12.5.](images/valueerror-cases.svg)

```python
print(int("hello"))
```

Result:

```
ValueError: invalid literal for int() with base 10: 'hello'
```

`int()` also rejects text that contains a decimal point, such as `int("12.5")`. Use `float()` for values that may contain decimals, such as prices.

An error that occurs while a program is running is called an **exception**. `ValueError` and `TypeError` are both exceptions. On Day 10 you will learn how to handle exceptions so that the program does not stop.

---

## 7. Combined Example: Fuel Cost Calculator

This program reads two values from the user, calculates the fuel needed for a trip, and displays a formatted result.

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

1. Each `input()` returns a string. `float()` converts it, because a distance or mileage can contain decimals.
2. `distance / mileage` gives the litres needed: `7.777...`.
3. The format specifier `:.2f` displays it with two decimal places, and `:,.2f` adds a thousands separator to the cost.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `input("Age? ") + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` returns a string | convert first: `int(input("Age? ")) + 1` |
| `"Age: " + 24` | `TypeError: can only concatenate str (not "int") to str` | `+` cannot join a string and an integer | use an f-string: `f"Age: {age}"` |
| `int("12.5")` | `ValueError: invalid literal for int() with base 10: '12.5'` | `int()` cannot read a decimal point | use `float("12.5")` |
| `int("hello")` | `ValueError: invalid literal for int() with base 10: 'hello'` | the text is not a number | check what the user typed |
| `10 / 0` | `ZeroDivisionError: division by zero` | division by zero is undefined | make sure the divisor is not `0` |
| `name.upper()` on its own line | no error, but `name` is unchanged | strings are immutable; the new string was discarded | `name = name.upper()` |
| `7 / 2` expected to give `3` | no error, but the result is `3.5` | `/` always returns a float | use `//` for floor division |
| `int(9.99)` expected to give `10` | no error, but the result is `9` | `int()` truncates | use `round(9.99)` |

---

## Summary

```python
type(x)                     # the type of x: int, float, str, bool
+  -  *  /  //  %  **       # arithmetic operators; / always returns a float
(2 + 3) * 4                 # parentheses control precedence
total += 5                  # augmented assignment
round(x, 2)                 # round to 2 decimal places
f"{x:.2f}"                  # display with 2 decimal places
f"{x:,.2f}"                 # 1,234.50
len(text)                   # number of characters
text.upper()  text.lower()  text.strip()  text.title()
text.replace(old, new)  text.count(sub)  text.startswith(sub)  text.endswith(sub)
text = text.strip().lower() # method chaining; store the result
"word" in text              # membership test, returns True or False
input("Prompt: ")           # always returns a str
int(x)  float(x)  str(x)    # type conversion
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the result of `17 % 5`?

**2.** What type of value does `input()` return, regardless of what the user types?

**3.** What does this code print?

```python
x = "5"
y = 5
print(x * 3, y * 3)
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

1. `2`. 17 divided by 5 is 3 with a remainder of 2, and `%` returns the remainder.
2. `str`. You must convert it with `int()` or `float()` before doing arithmetic.
3. `555 15`. With a string operand, `*` repeats the text. With an integer operand, it multiplies.
4. `f"{3.14159:.2f}"`. The format specifier `.2f` shows two decimal places.
5. Strings are immutable, so the methods return a new string, and that return value is never stored. Fix: `city = city.strip().title()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
