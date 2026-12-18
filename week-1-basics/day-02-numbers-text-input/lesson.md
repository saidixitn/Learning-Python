# Day 2: Numbers, Text and User Input

Most programs do three things: take some input, do a calculation, and show a result. Today you will learn all three. You will work with numbers and text, read what the user types with `input()`, and turn one type of value into another.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Name the four basic data types and check a value's type with `type()`
- Use the seven maths operators, including `//` and `%`
- Predict which part of a calculation Python does first
- Update a variable with `+=`, `-=` and `*=`
- Round numbers and show them neatly in f-strings
- Clean and search text with string methods and `in`
- Read what the user types and turn it into the right type

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Object** | Any piece of data in Python; each one has a type | `42`, `"Riya"` |
| **Data type** | The kind of value; it decides what you can do with it | `int`, `str` |
| **Integer** (`int`) | A whole number, positive, negative or zero | `42`, `-7` |
| **Float** (`float`) | A number with a decimal point | `99.5`, `3.0` |
| **String** (`str`) | Text, written inside quotes | `"Pune"`, `"42"` |
| **Boolean** (`bool`) | A type with only two values: `True` and `False` | `is_paid = True` |
| **`type()`** | A built-in function that tells you a value's type | `type(42)` gives `<class 'int'>` |
| **Operator** | A symbol that does something with values | `+`, `*`, `//` |
| **Operand** | A value an operator works on | in `7 + 3`, `7` and `3` |
| **Arithmetic operator** | An operator that does maths | `+ - * / // % **` |
| **Floor division** (`//`) | Division that rounds the result down to a whole number | `7 // 2` is `3` |
| **Modulo** (`%`) | Gives the remainder after division | `7 % 2` is `1` |
| **Exponentiation** (`**`) | Raising a number to a power | `2 ** 3` is `8` |
| **Operator precedence** | The rules for which operator runs first | `*` before `+` |
| **Augmented assignment** | A short way to update a variable using its current value | `score += 5` |
| **Floating-point precision** | A tiny error in decimals, because computers store numbers in binary | `0.1 + 0.2` |
| **`round()`** | A built-in function that rounds a number | `round(3.14159, 2)` |
| **Format specifier** | Instructions after `:` inside `{ }` that control how a value looks | `{price:.2f}` |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` |
| **`len()`** | A built-in function that counts items; for text, it counts characters | `len("chai")` is `4` |
| **Method** | A function that belongs to a value and is called on it | `name.upper()` |
| **Dot notation** | Writing `value.method()` to call a method | `email.strip()` |
| **Immutable** | Cannot be changed once created; strings are immutable | `name.upper()` returns a new string |
| **Return value** | The value a function or method gives back | `len("abc")` returns `3` |
| **Method chaining** | Calling several methods one after another | `email.strip().lower()` |
| **Membership operator** (`in`) | Checks whether one value is inside another | `"@" in email` |
| **`input()`** | A built-in function that waits for the user to type a line and gives it back as a string | `input("Name: ")` |
| **Prompt** | The text `input()` shows to tell the user what to type | `"What is your name? "` |
| **Type conversion** (casting) | Making a value of one type from a value of another type | `int("24")` gives `24` |
| **Truncate** | Cut off the decimal part, without rounding | `int(9.99)` is `9` |
| **Exception** | An error that happens while the program runs and stops it | `ValueError` |
| **`ValueError`** | The error when a value has the right type but wrong content | `int("hello")` |
| **`TypeError`** | The error when an operation does not work with a type | `"Age: " + 24` |

---

## Recall

Answer these Day 1 questions before you start.

1. What does the `=` sign do in Python?
2. Why does `print("Hi {name}")` print `{name}` instead of the name? How do you fix it?
3. What does `print("-" * 5)` display?

<details>
<summary>Answers</summary>

1. It stores the value on the right under the name on the left. It does not mean "is equal to".
2. The `f` is missing, so the braces are just ordinary text. Fix: `print(f"Hi {name}")`.
3. `-----`. The text is repeated five times.

</details>

---

## 1. Data Types

Every value in Python is an **object**, and every object has a **data type**. The type decides what you can do with the value. A price, a name and a yes/no answer are different kinds of data, so they have different types.

![The four basic data types: int for whole numbers like 42, float for decimals like 3.14, str for text like Riya, and bool for True or False.](images/data-types.svg)

| Type | Full name | Examples | Typical use |
|---|---|---|---|
| `int` | integer | `42`, `-7`, `0` | likes on a post, runs in a cricket match |
| `float` | floating-point number | `3.14`, `149.50` | prices, temperatures, distances |
| `str` | string | `"Riya"`, `"42"` | names, messages, email addresses |
| `bool` | Boolean | `True`, `False` | whether a user is logged in or an order is paid |

The built-in function `type()` tells you the type of a value:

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

Look at the last line. `"42"` is in quotes, so it is text: the character `4` and the character `2`. The integer `42` is a number you can do maths with. They look alike but behave differently.

```python
print("42" * 3)
print(42 * 3)
```

Output:

```
424242
126
```

With text, `*` repeats. With a number, `*` multiplies. The same operator does different work for different types.

---

## 2. Arithmetic Operators

An **operator** is a symbol like `+`. The values it works on are **operands**. In `7 + 3`, the operator is `+` and the operands are `7` and `3`.

Python has seven **arithmetic operators** (maths operators):

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | addition | `7 + 3` | `10` |
| `-` | subtraction | `7 - 3` | `4` |
| `*` | multiplication | `7 * 3` | `21` |
| `/` | division | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | modulo (remainder) | `7 % 2` | `1` |
| `**` | exponentiation (power) | `2 ** 3` | `8` |

Two things to remember:

- `/` always gives a `float`, even when the answer is whole. `6 / 2` is `3.0`, not `3`.
- `//` rounds **down**. For negative numbers this means away from zero, so `-7 // 2` is `-4`, not `-3`.

### Real-world example: floor division and modulo

![17 slices shared by 5 friends. The slices make three full rounds of 5, so 17 // 5 is 3, and 2 slices are left over, so 17 % 5 is 2. Together, 17 equals 5 times 3 plus 2.](images/floor-mod.svg)

**Floor division** (`//`) and **modulo** (`%`) work well together. They split an amount into whole parts and a remainder. For example, a film's running time:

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

`135 // 60` is `2` (two full hours). `135 % 60` is `15` (the minutes left over).

The same idea works for sharing things:

```python
slices = 17
friends = 5
print(f"Each person gets {slices // friends}, with {slices % friends} left over")
```

Output:

```
Each person gets 3, with 2 left over
```

Modulo also tells you if a number is even: `number % 2` is `0` for even numbers and `1` for odd numbers. You will use this on Day 3.

### Operator precedence

When a calculation has several operators, Python follows **operator precedence**: a fixed order for which part runs first. It is the same order you learned in school maths (BODMAS).

![Operator order from first to last: parentheses, then **, then * / // %, then + and -. So 2 + 3 * 4 works out 3 * 4 first to get 2 + 12, which is 14.](images/precedence.svg)

| Priority | Operators |
|---|---|
| 1 (highest) | `( )` parentheses |
| 2 | `**` |
| 3 | `*`, `/`, `//`, `%` |
| 4 (lowest) | `+`, `-` |

Operators with the same priority run from left to right.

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

In the first line, `3 * 4` runs first, then `2` is added. In the second line, the parentheses make the addition run first. In the third line, both operators have the same priority, so Python goes left to right: `(10 - 4) - 3`.

If a calculation is hard to read, add parentheses. They make the order clear to everyone.

### Augmented assignment

On Day 1 you wrote `followers = followers + 1`. Python has a shorter way to write this, called **augmented assignment**.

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

| Short form | Same as |
|---|---|
| `score += 5` | `score = score + 5` |
| `score -= 2` | `score = score - 2` |
| `score *= 2` | `score = score * 2` |
| `score /= 2` | `score = score / 2` |

This is the usual way to update counters and totals.

---

## 3. Rounding and Formatting Numbers

### Floating-point precision

Try this line:

```python
print(0.1 + 0.2)
```

Output:

```
0.30000000000000004
```

This is not a bug. Computers store numbers in binary (only 0s and 1s), and some decimals, like `0.1`, cannot be stored exactly. The tiny difference is called a **floating-point precision** error. Every programming language has it. So always round decimals before you show them, especially money.

### `round()`

**`round()`** takes a number and how many decimal places to keep:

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

Without the second value, `round()` gives the nearest whole number.

One surprise: when a number is exactly halfway, `round()` goes to the nearest **even** number. So `round(2.5)` is `2`, but `round(3.5)` is `4`.

### Format specifiers

`round()` changes the value. Often you only want to change how it **looks**. For that, use a **format specifier**: instructions after a colon `:` inside the braces of an f-string.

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

How to read `:,.2f`:

| Part | Meaning |
|---|---|
| `:` | starts the format instructions |
| `,` | put commas between thousands |
| `.2` | show 2 digits after the decimal point |
| `f` | show the value as a decimal number |

`f"{price:.2f}"` is the usual way to show money in Python.

---

## 4. Working with Strings

### Concatenation and repetition

![Concatenation: "Virat" plus a space plus "Kohli" gives "Virat Kohli". Repetition: "Go " times 3 gives "Go Go Go " with three copies side by side.](images/str-plus-times.svg)

**Concatenation** joins strings with `+`. **Repetition** repeats a string with `*`. You met both on Day 1.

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

**`len()`** counts the characters in a string. Spaces and symbols count too.

```python
password = "chai123"
print(len(password))
```

Output:

```
7
```

A website rule like "password must have at least 8 characters" uses a length check like this.

### Methods and dot notation

A **method** is a function that belongs to a value. You call it with **dot notation**: the value, a dot, the method name, and parentheses.

```
value.method_name()
```

Strings have many methods. The square brackets below are only there so you can see the spaces at the start and end.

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
| `.strip()` | a copy with spaces (and tabs and line breaks) removed from both ends |
| `.title()` | a copy with the first letter of each word in capitals |
| `.replace(old, new)` | a copy with every `old` replaced by `new` |
| `.count(text)` | the number of times `text` appears |
| `.startswith(text)` | `True` if the string begins with `text` |
| `.endswith(text)` | `True` if the string ends with `text` |

Notice the single quotes in `'Python'`. The f-string uses double quotes, so we use single quotes inside it. Otherwise Python would think the string ended early.

### Strings are immutable

Strings are **immutable**: once created, they cannot be changed. A method like `.upper()` does not change the original. It makes a new string and gives it back. That is its **return value**.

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

The second line makes `"RIYA"`, but does not store it, so it is lost. To keep it, assign it: `name = name.upper()`.

### Method chaining

Each string method gives back a new string. So you can call another method on it straight away. This is **method chaining**. Python runs the chain from left to right.

### Real-world example: cleaning user input

People often type extra spaces or random capital letters. Apps clean this up before saving, so the same email is always stored the same way.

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

`email.strip()` gives `"Riya.Sharma@Gmail.COM"`. Then `.lower()` runs on that and gives `"riya.sharma@gmail.com"`.

### The membership operator `in`

The **membership operator** `in` checks if one string is inside another. It gives `True` or `False`. `not in` gives the opposite.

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

The second result is `False` because capital letters matter: `"python"` and `"Python"` are different. To ignore capitals, make the text lowercase first: `"python" in post.lower()`.

---

## 5. Reading Input with `input()`

**`input()`** shows a message, waits for the user to type something and press Enter, and then gives back what they typed.

```python
name = input("What is your name? ")
print(f"Nice to meet you, {name}.")
```

Sample run (the user typed `Arjun`):

```
What is your name? Arjun
Nice to meet you, Arjun.
```

The text inside the parentheses is the **prompt**. End it with a space so the user's typing does not touch the question.

### `input()` always returns a string

This causes many beginner errors. Whatever the user types, even digits, `input()` gives back a `str`.

![You type 24, but input() returns the text "24", a str. Adding 1 to that text fails with a TypeError. Converting it first with int("24") gives the number 24, and 24 + 1 gives 25.](images/input-text.svg)

The wrong way:

```python
age = input("Your age? ")   # the user types 24
print(age + 1)
```

Result:

```
TypeError: can only concatenate str (not "int") to str
```

`age` holds the text `"24"`, not the number `24`. `+` cannot join text and a number, so Python stops with a **`TypeError`**.

The right way is to turn the input into a number first:

```python
age = int(input("Your age? "))   # the user types 24
print(f"Next year you will be {age + 1}")
```

Sample run:

```
Your age? 24
Next year you will be 25
```

Read `int(input(...))` from the inside out. First `input()` gives the text `"24"`. Then `int()` turns it into the number `24`.

---

## 6. Type Conversion

![The four conversion functions from the lesson table: int("42") gives the integer 42, float("99.5") gives the float 99.5, str(42) gives the string "42", and bool(0) gives False.](images/type-conversion.svg)

**Type conversion** (also called **casting**) means making a value of one type from a value of another. There is a built-in function for each basic type:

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

`int()` does not round. It **truncates**: it just cuts off the decimal part. Use `round()` when you want the nearest whole number.

### `ValueError`

If the text is not a number, the conversion fails with a **`ValueError`**. The type is fine (it is a string), but what it says is not a number.

![Three conversions. int("hello") fails with a ValueError because hello is not a number. int("12.5") also fails, because int() does not accept a decimal point. float("12.5") works and gives 12.5.](images/valueerror-cases.svg)

```python
print(int("hello"))
```

Result:

```
ValueError: invalid literal for int() with base 10: 'hello'
```

`int()` also fails on text with a decimal point, such as `int("12.5")`. Use `float()` for values that may have decimals, such as prices.

An error that happens while a program runs is called an **exception**. `ValueError` and `TypeError` are exceptions. On Day 10 you will learn how to handle them so the program keeps going.

---

## 7. Combined Example: Fuel Cost Calculator

This program asks for two values, works out the petrol needed for a trip, and shows the result neatly.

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

1. Each `input()` gives a string. `float()` turns it into a number, because distance and mileage can have decimals.
2. `distance / mileage` gives the litres needed: `7.777...`.
3. `:.2f` shows two decimal places, and `:,.2f` also adds commas to the cost.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `input("Age? ") + 1` | `TypeError: can only concatenate str (not "int") to str` | `input()` returns a string | convert first: `int(input("Age? ")) + 1` |
| `"Age: " + 24` | `TypeError: can only concatenate str (not "int") to str` | `+` cannot join a string and an integer | use an f-string: `f"Age: {age}"` |
| `int("12.5")` | `ValueError: invalid literal for int() with base 10: '12.5'` | `int()` cannot read a decimal point | use `float("12.5")` |
| `int("hello")` | `ValueError: invalid literal for int() with base 10: 'hello'` | the text is not a number | check what the user typed |
| `10 / 0` | `ZeroDivisionError: division by zero` | you cannot divide by zero | make sure you never divide by `0` |
| `name.upper()` on its own line | no error, but `name` is unchanged | the new string was not stored | `name = name.upper()` |
| `7 / 2` expected to give `3` | no error, but the result is `3.5` | `/` always returns a float | use `//` for floor division |
| `int(9.99)` expected to give `10` | no error, but the result is `9` | `int()` cuts off the decimals | use `round(9.99)` |

---

## Summary

```python
type(value)                 # int, float, str or bool
+  -  *  /  //  %  **       # arithmetic operators; / always returns a float
(2 + 3) * 4                 # parentheses control precedence
total += 5                  # augmented assignment
round(value, 2)             # round to 2 decimal places
f"{value:.2f}"              # show 2 decimal places
f"{value:,.2f}"             # 1,234.50
len(text)                   # number of characters
text.upper()  text.lower()  text.strip()  text.title()
text.replace(old, new)  text.count(sub)  text.startswith(sub)  text.endswith(sub)
text = text.strip().lower() # method chaining; store the result
"word" in text              # membership test, returns True or False
input("Prompt: ")           # always returns a str
int(value)  float(value)  str(value)   # type conversion
```

---

## Self-Check

Answer each question before you open the answers.

**1.** What is the result of `17 % 5`?

**2.** What type of value does `input()` give back, whatever the user types?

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

1. `2`. 17 divided by 5 is 3, with 2 left over. `%` gives what is left over.
2. `str`. Turn it into a number with `int()` or `float()` before doing maths.
3. `555 15`. With text, `*` repeats. With a number, it multiplies.
4. `f"{3.14159:.2f}"`. `.2f` shows two decimal places.
5. The methods give back a new string, but it is never stored, so `city` is unchanged. Fix: `city = city.strip().title()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
