# Glossary

Every technical term introduced in the course, in alphabetical order. The Day column links to the lesson where the term is first explained.

| Term | Meaning | Example | First taught |
|---|---|---|---|
| **Accumulator pattern** | Start a variable before the loop and add to it on each iteration | `total += price` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Aliasing** | Two or more names referring to the same mutable object | changing `b` also changes `a` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **API** | Application Programming Interface: a way for one program to request data or services from another | a weather service | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Argument** | A value you pass to a function inside the parentheses | `"Hi"` in `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Arithmetic operator** | An operator that performs a mathematical calculation | `+ - * / // % **` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Assignment** | Binding a name to a value using `=` | `age = 24` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Attribute** | A name attached to an object and accessed with a dot, such as a method | `upper` in `"hi".upper()` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Augmented assignment** | An operator that updates a variable using its current value | `score += 5` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Block** | A group of statements that belong together, marked by the same indentation | the lines under `if` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Boolean (`bool`)** | A type with exactly two values, `True` and `False` | `is_paid = True` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Branch** | One of the possible paths through an `if` statement | the `else` block | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **break** | A statement that exits the loop immediately | stop after finding a match | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Bug** | A mistake in a program that makes it crash or behave incorrectly | a missing `:` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Built-in function** | A function that comes with Python, ready to use | `print`, `len` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Chained comparison** | Several comparisons written together, such as a range check | `18 <= age <= 60` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Comment** | Text after `#` that Python ignores; written for human readers | `# total includes GST` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Comparison operator** | An operator that compares two values and returns a Boolean | `==`, `!=`, `>`, `<=` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Concatenation** | Joining strings end to end with `+` | `"Hi " + name` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Condition** | An expression that Python evaluates as true or false to make a decision | `age >= 18` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Conditional expression** | A one-line expression that selects one of two values based on a condition | `"Adult" if age >= 18 else "Minor"` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **continue** | A statement that skips the rest of the current iteration and moves to the next | skip invalid items | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Conversion flag** | A marker after an expression in an f-string that changes how the value is converted to text | `!r` in `{value!r}` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Copy** | A new, separate object with the same contents | `a.copy()` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Counter pattern** | Start a variable at 0 and add 1 each time a condition is met | `count += 1` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Counting pattern** | Building a dict of counts with `counts[x] = counts.get(x, 0) + 1` | word frequencies | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Crash** | A program stopping because of an unhandled exception | any traceback | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Data type** | The kind of value an object is; it decides what you can do with the value | `int`, `str` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Debugging** | The process of finding the cause of a bug and fixing it |  | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Default value** | A fallback value returned when a key is missing | `contact.get("email", "none")` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Dictionary (`dict`)** | A mutable collection that stores values under keys | `{"name": "Riya", "age": 24}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Difference (`-`)** | Items in the first set that are not in the second | `a - b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Dot notation** | The syntax `object.method()` used to call a method | `email.strip()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Element (item)** | One value stored in a list | `45` in `[87, 45, 92]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **`elif`** | Short for "else if"; checks another condition when the previous ones were false | `elif temp >= 30:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`else`** | The branch that runs when no earlier condition was true | `else:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **enumerate()** | A built-in function that gives each element together with its position | `enumerate(playlist, start=1)` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Error message** | The text after the error type that describes the specific problem | `list index out of range` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Error type** | The name of the exception class, which tells you the category of the problem | `TypeError` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Exception** | An error that occurs while the program is running and stops it | `ValueError` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Exclusive stop** | The stop value is never included in the result | `range(5)` ends at 4 | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Exponentiation (``)** | Raising a number to a power | `2 ** 3` is `8` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Expression** | A piece of code that Python **evaluates** to produce a value | `3 + 4` evaluates to `7` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **f-string** | A string prefixed with `f` that can embed expressions inside `{ }` | `f"Hi {name}"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Falsy** | A value that Python treats as false in a condition | `""`, `0`, `None` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Filter pattern** | Building a new list that contains only the elements that meet a condition | prices under Rs. 1000 | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Float (`float`)** | A number with a decimal point (a floating-point number) | `99.5`, `3.0` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Floating-point precision** | The small rounding error that occurs because computers store decimals in binary | `0.1 + 0.2` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Floor division (`//`)** | Division that rounds the result down to the nearest whole number | `7 // 2` is `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **for loop** | A loop that runs its body once for each item of an iterable | `for ch in "abc":` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **for-else** | An `else` block after a loop that runs only if the loop ended without `break` | "not found" message | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Format specifier** | Instructions after `:` inside an f-string's braces that control how a value is displayed | `{price:.2f}` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Format width specifier** | A number after `:` in an f-string that sets the minimum width of the output | `{x:3}`, `{x:>9,}` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Function** | A named, reusable block of code that performs a task | `print` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Function call** | Running a function by writing its name followed by parentheses | `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Group-by aggregation** | Combining records that share a category into one total per category | spending per category | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Hashable** | An object whose value never changes, so Python can compute a fixed number (a **hash**) from it | `"pune"`, `42`, `(1, 2)` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Identifier** | The name you give to a variable (or function, class, etc.) | `total_price` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`if` statement** | A statement that runs a block only when its condition is true | `if age >= 18:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Immutable** | Cannot be changed after it is created; strings are immutable | `name.upper()` returns a new string | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **In-place operation** | An operation that changes the original object instead of creating a new one | `scores.sort()` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Indentation** | Spaces at the start of a line; in Python they define which block a line belongs to | 4 spaces | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Index** | The position number of an element in a sequence | in `scores[2]`, the index is `2` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **IndexError** | The exception raised when an index is outside the valid range | `scores[10]` on a 4-element list | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Infinite loop** | A loop whose condition never becomes `False`, so it never ends | `while True:` with no `break` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`input()`** | A built-in function that pauses the program, reads a line typed by the user and returns it as a string | `input("Name: ")` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Insertion order** | The order in which pairs were added; dictionaries preserve it | `"name"` stays first | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Integer (`int`)** | A whole number, positive, negative or zero | `42`, `-7` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Interpreter** | The program that reads your Python code and executes it line by line | the `python` command | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Intersection (`&`)** | Items present in both sets | `a & b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Iterable** | Any object that can give its items one at a time | a string, a `range`, a list | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Iterate** | To go through items one at a time | iterate over a string | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Iteration** | One single pass through the loop body | the third time the body runs | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **JSON** | JavaScript Object Notation: a text format for exchanging data; its objects map to Python dicts | `{"city": "Pune"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Key** | The name used to find a value; must be unique and hashable | `"age"` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Key function** | A function that tells `sorted()` or `sort()` what value to sort by | `key=len` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Key-value pair** | One entry in a dictionary: a key and the value stored under it | `"age": 24` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **KeyboardInterrupt** | The exception raised when you press `Ctrl + C` to stop a running program | stopping a stuck loop | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`KeyError`** | The exception raised when a lookup uses a key that does not exist | `contact["email"]` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Keyword** | A word reserved by Python for its own syntax; cannot be used as a name | `if`, `for`, `class` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Keyword argument** | An argument passed with a name | `sep="-"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **lambda** | A short, unnamed function written in one expression | `lambda player: player[1]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Lambda expression** | A small, unnamed function written in one line | `lambda pair: pair[1]` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **`len()`** | A built-in function that returns the number of items in a value; for a string, the number of characters | `len("chai")` is `4` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **List** | An ordered, mutable collection of values, written in square brackets | `[87, 45, 92]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Literal** | A value written directly in the code | `"Hello"`, `250` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Logic error** | A bug that produces a wrong result without raising any exception | an average computed inside the loop | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Logical operator** | An operator that combines or inverts Boolean values: `and`, `or`, `not` | `a and b` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Lookup** | Retrieving a value by its key with square brackets | `contact["name"]` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Loop** | A statement that runs a block of code repeatedly | `for`, `while` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop body** | The indented block that runs on each iteration | the lines under `for ...:` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop condition** | The Boolean expression a `while` loop checks before every iteration | `count <= 3` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop variable** | The name that receives the current item on each iteration | `ch` in `for ch in "abc":` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`match` statement** | A statement that compares one value against a series of patterns | `match day:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Membership operator (`in`)** | An operator that checks whether one value is contained in another | `"@" in email` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Membership test** | Checking whether an item is present with `in`; on a dict it checks keys | `"chai" in prices` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Method** | A function that belongs to an object and is called on that object | `name.upper()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Method chaining** | Calling several methods one after another in one expression | `email.strip().lower()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Minimal reproducible example** | The smallest piece of code that still shows the bug | three lines instead of three hundred | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Modulo (`%`)** | The operator that gives the remainder of a division | `7 % 2` is `1` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Mutable** | Can be changed after it is created | lists | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Negative index** | An index counted from the end; `-1` is the last element | `scores[-1]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Nested `if`** | An `if` statement placed inside the block of another `if` statement | an `if` inside an `if` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Nested data structure** | A collection that contains other collections | a list of dicts | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Nested list** | A list whose elements are themselves lists | `[["Riya", 91], ["Arjun", 78]]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Nested loop** | A loop placed inside the body of another loop | rows and columns of a table | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`None`** | A special value that represents "no value" or "nothing yet" | `result = None` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Operand** | A value that an operator acts on | in `7 + 3`, `7` and `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Operator** | A symbol that performs an operation on values | `+`, `*`, `//` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Operator precedence** | The rules that decide which operator is evaluated first | `*` before `+` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Packing** | Grouping several values into one tuple | `point = 3, 4` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Parse** | To read text in a format such as JSON and build the matching Python objects | `json.loads(raw)` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Parsing** | The stage in which Python reads the whole file and checks its grammar before running anything | a `SyntaxError` is found while parsing | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Pattern** | The value or shape written after `case` that the subject is compared with | `case "sat" \| "sun":` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Print debugging** | Adding temporary `print()` calls to inspect variable values while the program runs | `print(f"DEBUG: {total!r}")` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Program** | A set of instructions that a computer follows in order | a `.py` file | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **range()** | A built-in function that produces a sequence of integers | `range(1, 6)` gives 1 to 5 | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Reference** | A name's link to an object in memory; several names can refer to the same object | `b = a` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **`repr`** | The unambiguous representation of an object, as you would type it in code; `!r` in an f-string shows it | `'500'` versus `500` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Reproducing a bug** | Finding the exact input or steps that make the bug happen every time | typing `abc` at a number prompt | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Return value** | The value a function or method gives back when it finishes | `len("abc")` returns `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`round()`** | A built-in function that rounds a number to a given number of decimal places | `round(3.14159, 2)` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Rubber duck debugging** | Explaining your code aloud, line by line, to find the flaw in your own reasoning |  | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Runtime exception** | An exception raised while the program is running, when a specific line executes | `ZeroDivisionError` on `10 / 0` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Script** | A file containing Python code, usually ending in `.py` | `hello.py` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Sentinel value** | A special input that signals the loop to stop | typing `quit` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Sequence** | An ordered collection whose elements can be accessed by position | lists, tuples, strings, `range` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Set** | A mutable, unordered collection of unique, hashable items | `{"python", "sql"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Set literal** | A set written directly with curly braces and items; `{}` alone is a dict | `{"a", "b"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Slicing** | Extracting a part of a sequence with `[start:stop:step]` | `scores[1:3]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Start / stop / step** | The three arguments of `range()`: first value, end limit (excluded), gap between values | `range(0, 20, 5)` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Statement** | One complete instruction that Python executes | `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **String (`str`)** | A sequence of characters (text), written in quotes | `"Pune"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Subscriptable** | Supporting square-bracket access with `[ ]` | lists, dicts; not sets | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Syntax** | The grammar rules of the language | a missing `)` is a syntax mistake | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`SyntaxError`** | An error found while Python reads the code, before any line runs | a missing `)` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Traceback** | The report Python prints when an exception stops a program; it shows where the error happened and why | `Traceback (most recent call last): ...` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Truthy** | A value that Python treats as true in a condition | `"Riya"`, `5` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Tuple** | An ordered, immutable collection of values, written in parentheses | `(17.385, 78.486)` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Type conversion (casting)** | Creating a value of one type from a value of another type | `int("24")` gives `24` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`type()`** | A built-in function that returns the type of a value | `type(42)` gives `<class 'int'>` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`TypeError`** | The exception raised when an operation is used with a type it does not support | `"Age: " + 24` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Union (`\|`)** | All items present in either set | `a \| b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Unordered** | Having no fixed position for items, so there is no indexing | sets | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Unpacking** | Assigning the elements of a sequence to several names at once | `x, y = point` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Value** | A piece of data | `42`, `"Riya"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`ValueError`** | The exception raised when a value has the right type but an invalid content | `int("hello")` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Variable** | A name that refers to a value stored in memory | `age` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **View object** | A live, read-only window onto a dictionary's keys, values or pairs | `prices.items()` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **while loop** | A loop that repeats as long as its condition is `True` | `while count <= 3:` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Wildcard (`case _`)** | A pattern that matches any value; used as the final, default case | `case _:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Zero-based indexing** | Counting positions from 0, so the first element has index 0 | `scores[0]` is the first element | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
