# Day 11: File Input and Output (Text, CSV, JSON)

**File input and output** (file I/O) is reading data from files on disk and writing data to them. Until now, every value your programs created was lost when the program ended. Files are how a program keeps data between runs, receives data from other systems and hands results to them.

This lesson covers the three formats you will meet in almost every data project: plain text, CSV for tables and JSON for structured records. It also explains how Python resolves a file path, because a wrong path is the most frequent cause of file errors.

**Time:** about 4 hours

## Objectives

By the end of this lesson you will be able to:

- Build file paths with `pathlib` that work from any folder
- Open files with `open()` in the right mode and close them safely with `with`
- Read a text file all at once or line by line, and write or append text
- Explain what a character encoding is and why you always pass `encoding="utf-8"`
- Read and write CSV files with the `csv` module
- Save Python data to a JSON file and load it back
- Handle missing and damaged files with the load-or-default pattern
- Choose the right file format for a task

## Key Terms

Terms from earlier days used today: escape sequence such as `\n` (Day 1), truthy and falsy (Day 3), group-by (Day 6), `repr` (Day 7), constant and docstring (Day 8), list comprehension (Day 9), `try` and `except` (Day 10).

| Term | Meaning | Example |
|---|---|---|
| **Persistence** | Keeping data beyond the lifetime of the process that created it, usually in a file or database | a task list saved to `todo.txt` |
| **Path** | A string of folder names, ending in a file or folder name, that identifies a location in the file system | `sample-files/orders.csv` |
| **Absolute path** | A path that starts at the root of the file system (a drive on Windows, `/` on macOS and Linux) | `C:\Users\Arjun\notes.txt` |
| **Relative path** | A path that is resolved starting from the current working directory | `notes.txt` |
| **Current working directory** | The folder a process treats as its starting point for relative paths; for a script run from a terminal, the folder the terminal is in | `Path.cwd()` |
| **`pathlib`** | The standard-library module for building and inspecting paths | `from pathlib import Path` |
| **`Path` object** | An object that represents a path and provides attributes and methods for working with it | `Path("data") / "orders.csv"` |
| **`__file__`** | A module-level variable that holds the path of the file the code is running from | `Path(__file__).parent` |
| **File object** | The object `open()` returns; its methods read from or write to the underlying file | `file` in `with open(p, encoding="utf-8") as file:` |
| **File mode** | A string passed to `open()` that selects reading, writing, appending or exclusive creation | `"r"`, `"w"`, `"a"`, `"x"` |
| **Truncate** | To cut a file to zero length, removing all its content; mode `"w"` does this on open | opening `todo.txt` with `"w"` |
| **Buffer** | An area of memory where written data is collected before it is transferred to the file | flushed when the file is closed |
| **`with` statement** | A statement that acquires a resource, runs a block, and releases the resource when the block ends, even if an exception occurred | `with open(p, encoding="utf-8") as file:` |
| **Context manager** | An object that defines what happens on entry to and exit from a `with` block | a file object |
| **Raw string** | A string literal prefixed with `r`, in which a backslash is an ordinary character | `r"C:\new\data.csv"` |
| **Character encoding** | A set of rules that converts characters to bytes (values from 0 to 255) and bytes back to characters | UTF-8, cp1252 |
| **UTF-8** | The standard character encoding; it represents every Unicode character in one to four bytes | `encoding="utf-8"` |
| **CSV** | Comma-Separated Values: a plain-text table with one record per line and fields separated by a delimiter | `name,city` |
| **Header row** | The first row of a CSV file, holding the column names | `order_id,customer,item` |
| **`csv.DictReader`** | A reader that returns each CSV row as a dictionary keyed by the column names | `row["price"]` |
| **`csv.DictWriter`** | A writer that writes dictionaries as CSV rows in a fixed column order | `writer.writerow(record)` |
| **Serialisation** | Converting an object in memory into a format (text or bytes) that can be stored or transmitted | `json.dump(data, file)` |
| **Deserialisation** | Rebuilding an object in memory from its serialised form | `json.load(file)` |
| **JSON Lines** | A format with one JSON object per line; used for large datasets and logs | `training.jsonl` |
| **Load-or-default pattern** | Loading saved data, and falling back to a default value when the file is missing or invalid | return `[]` on `FileNotFoundError` |

## Recall

1. What does a function return if it has no `return` statement?
2. What list does `[n * n for n in range(10) if n % 2 == 0]` produce?
3. In a `try` statement with `except`, `else` and `finally`, when does the `finally` block run?

<details>
<summary>Answers</summary>

1. `None` (Day 8).
2. `[0, 4, 16, 36, 64]`. It squares only the even numbers from 0 to 9 (Day 9).
3. Always: whether the `try` block worked, raised an exception that was handled, or raised one that was not (Day 10).

</details>

---

## 1. Why Programs Need Files

While a program runs, its objects live in **memory** (RAM). Memory is volatile: when the process ends, the operating system reclaims it and every value is lost.

![Memory and disk. While the program runs, its objects are held in memory (RAM), which is fast but volatile: it is released when the process ends. Files such as todo.txt, orders.csv and tasks.json are stored on disk, which is slower but persistent: they remain after the process ends and after a restart. The program writes data to a file to store it and reads the file to load it again.](images/memory-vs-disk.svg)

A **file** is a named sequence of bytes stored on disk. It remains after the program ends and after the computer restarts. Keeping data beyond the lifetime of the process that created it is called **persistence**.

| Storage | Speed | Survives the program ending | Typical content |
|---|---|---|---|
| Memory (variables) | very fast | No | the list you are working with now |
| Disk (files) | slower | Yes | settings, records, datasets, trained models |

In practice, files are the boundary between programs: a data pipeline reads raw exports as CSV, an application stores its settings as JSON, a server writes its log as text, and a machine learning project saves a trained model so it can be loaded later without retraining.

Every file operation follows the same three steps:

1. **Open** the file, stating whether you will read or write.
2. **Read** from it or **write** to it.
3. **Close** it, so that all written data reaches the disk and the operating system releases the file.

---

## 2. Paths: Telling Python Where a File Is

A **path** identifies the location of a file or folder in the file system: a sequence of folder names, separated by `\` on Windows and `/` on macOS and Linux, ending in the name of the target. Every file operation starts with a path, so getting it right is the first step in any file-handling code. On Windows, the full path of the orders file in this lesson is:

![A folder tree from C:\Users\Arjun\Documents down through Learning-Python and day-11-files to sample-files\orders.csv and the my-code folder. An absolute path, such as C:\Users\...\orders.csv, starts at the drive. A relative path, such as sample-files/orders.csv, is resolved from the current working directory. Building paths from Path(__file__).parent is the recommended approach.](images/paths-tree.svg)

```
C:\Users\Arjun\Documents\Learning-Python\week-2-structured-programs\day-11-files\sample-files\orders.csv
```

### Absolute and relative paths

- An **absolute path** starts at the root of the file system: a drive such as `C:\` on Windows, or `/` on macOS and Linux. It identifies exactly one location, regardless of where the program runs from.
- A **relative path**, such as `orders.csv`, has no root. Python resolves it against the **current working directory** (CWD): the folder the process treats as its starting point. For a script started from a terminal, that is the folder the terminal is in.

Because the CWD depends on how the program is started, the same script can find a file when run from one folder and raise `FileNotFoundError` when run from another. This is the most common file error.

To see the current working directory, read the terminal prompt or run `pwd`. In VS Code, both the integrated terminal and the **Run Python File** button start in the folder you opened (usually `Learning-Python`), not in the folder that contains your script.

| Terminal is in | You run | `open("orders.csv")` looks for |
|---|---|---|
| `...\day-11-files\my-code` | `python report.py` | `...\day-11-files\my-code\orders.csv` |
| `...\Learning-Python` | `python week-2-structured-programs\day-11-files\my-code\report.py` | `...\Learning-Python\orders.csv` |

On macOS and Linux the rule is the same, with forward slashes (`/`) and `python3` instead of `python`.

### The `pathlib` module and `Path` objects

**`pathlib`** is the standard-library module for working with paths. It represents a path as a `Path` object instead of a plain string, so joining, splitting and checking paths are method calls rather than string manipulation, and the same code works on every operating system. The first line below imports it (Day 12 covers imports).

```python
from pathlib import Path

report = Path("reports") / "2026" / "december.csv"

print(report)
print(report.name)
print(report.stem)
print(report.suffix)
print(report.parent)
```

Output (on Windows):

```
reports\2026\december.csv
december.csv
december
.csv
reports\2026
```

On macOS and Linux, the first and last lines use forward slashes: `reports/2026/december.csv` and `reports/2026`.

How it works:

- `Path("reports")` creates a **`Path` object**.
- The `/` operator joins path components. `pathlib` inserts the correct separator for the operating system.
- `name` is the final component, `stem` is the name without its extension, `suffix` is the extension, and `parent` is the containing folder.

Two other members are used constantly:

| Code | Returns |
|---|---|
| `Path.cwd()` | the current working directory, as a full path |
| `path.exists()` | `True` if a file or folder exists at that path |

```python
from pathlib import Path

print(Path.cwd())
```

Output (your path will differ):

```
C:\Users\Arjun\Documents\Learning-Python\week-2-structured-programs\day-11-files\my-code
```

On macOS, absolute paths start at `/` instead of a drive letter, for example `/Users/arjun/Documents/...`.

### The reliable pattern: paths relative to the script

**`__file__`** is a variable that Python sets in every module to the path of the file the code was loaded from. The script's location does not depend on the terminal, so paths built from `__file__` resolve to the same place however the program is started. This is the standard way for a script to locate data files that ship alongside it. `__file__` is defined only when code runs from a saved `.py` file, so save each example in `my-code/` and run it from there.

Save this as `my-code/paths_demo.py` and run it:

```python
from pathlib import Path

HERE = Path(__file__).parent        # the my-code folder
DAY_DIR = HERE.parent               # the day-11-files folder
SAMPLES = DAY_DIR / "sample-files"  # the sample-files folder

print(HERE.name)
print(DAY_DIR.name)
print(SAMPLES.exists())
print((SAMPLES / "orders.csv").exists())
print((SAMPLES / "missing.csv").exists())
```

Output:

```
my-code
day-11-files
True
True
False
```

`HERE`, `DAY_DIR` and `SAMPLES` are written in capitals because they are constants (Day 8): assigned once and never reassigned.

The remaining examples read input data from `SAMPLES` and write new files to `HERE` (`my-code/`).

### Backslashes in Windows paths

In an ordinary string literal, a backslash starts an **escape sequence** (Day 1), such as `\n` (newline) or `\t` (tab). A Windows path written as an ordinary string can therefore contain escape sequences by accident.

Wrong way:

```python
path = "C:\new\data.csv"
print(path)
```

Output (Python also prints a `SyntaxWarning` about `\d` first, not shown here):

```
C:
ew\data.csv
```

Python interpreted the `\n` in `\new` as a newline character, so the string no longer contains the intended path. It also warns that `\d` is not a valid escape sequence.

Right ways:

```python
from pathlib import Path

print(Path("C:/Users/Arjun/data.csv"))     # forward slashes work on Windows too
print(Path(r"C:\Users\Arjun\data.csv"))    # raw string
```

Output (on Windows):

```
C:\Users\Arjun\data.csv
C:\Users\Arjun\data.csv
```

A **raw string** is a string literal prefixed with `r`, in which a backslash is an ordinary character. In most code you should avoid hard-coded absolute paths altogether: they break as soon as the project moves to another folder or another computer. Build paths from `__file__` instead.

---

## 3. Opening a File: `open()`, Modes and the `with` Statement

The built-in function `open()` asks the operating system for access to a file and returns a **file object**: an object whose methods, such as `read()` and `write()`, transfer data between your program and the file. The path you pass is resolved as described in section 2, so a relative path depends on the current working directory.

![How with open(path, mode) as file: runs. open() returns a file object, and as file binds it to the name file. The indented block then runs, for example file.write(...). If the block finishes normally, file.close() is called and execution continues after the block. If the block raises an exception, file.close() is called first and the exception then propagates to the caller. The file is closed on every path out of the block.](images/with-open.svg)

![The same line, open("orders.csv"), looks in different places depending on the folder the terminal is in. With the terminal in ...\day-11-files\my-code it looks for ...\day-11-files\my-code\orders.csv. With the terminal in ...\Learning-Python it looks for ...\Learning-Python\orders.csv. Path(__file__).parent is always the folder of the script itself, wherever the terminal is.](images/cwd-relative.svg)

```
open(path, mode, encoding="utf-8")
```

The **file mode** is a short string that tells `open()` how the file will be used:

| Mode | Name | If the file exists | If the file does not exist |
|---|---|---|---|
| `"r"` | read (the default) | reads it | raises `FileNotFoundError` |
| `"w"` | write | **truncates** it (deletes all content) and writes from the start | creates it |
| `"a"` | append | keeps the content and writes at the end | creates it |
| `"x"` | exclusive create | raises `FileExistsError` | creates it |

Mode `"w"` truncates the file the moment it is opened, before anything is written, and gives no warning. Use it only when you intend to replace the entire content. Mode `"x"` is the safe alternative when an existing file must never be overwritten, for example an export named after today's date.

### The `with` statement

The **`with` statement** acquires a resource, runs an indented block, and then releases the resource when the block ends, whether the block finished normally or raised an exception. For files, acquiring means opening and releasing means closing. It is the standard way to work with files in Python, because the file is closed on every path out of the block without an explicit `close()` call.

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, "w", encoding="utf-8") as file:
    file.write("Buy vegetables\n")
    file.write("Pay electricity bill\n")
    file.write("Revise Day 10\n")

print("File written")
print(file.closed)
```

Output:

```
File written
True
```

`todo.txt` is created in `my-code`, next to the script, because the path is built from `HERE`. It appears in the VS Code Explorer.

How it works:

- `open()` returns a file object, and `as file` binds it to the name `file` for the duration of the block.
- When the block ends, the file is closed. If an exception is raised inside the block, the file is closed first and the exception then continues to propagate. `file.closed` confirms that the file is closed after the block.
- `write()` writes exactly the string it is given. It does **not** add a newline, so each line must end with `\n`.

An object that can be used in a `with` statement is called a **context manager**. File objects are the most common example; database connections and network sessions follow the same pattern.

Closing matters because writes are **buffered**: Python collects written data in a memory buffer and transfers it to the operating system when the buffer fills up and when the file is closed. A file that is never closed, for example because the program crashed, can be left incomplete. Always open files with `with`.

---

## 4. Reading Text Files

A text file is a sequence of characters in which each line ends with a newline character, `\n`. Python offers two ways to read it: the whole content as one string, or one line at a time. The choice depends on the file size and on whether you need the lines separately.

![todo.txt holds three lines, each ending in the newline character \n. file.read() returns one string: 'Buy vegetables\nPay electricity bill\nRevise Day 10\n'. A for loop over the file gives one line at a time instead, each still ending in \n, and line.strip() removes it, giving 'Buy vegetables', 'Pay electricity bill' and 'Revise Day 10'.](images/read-ways.svg)

### Reading the whole file with `read()`

These examples read the `todo.txt` file written in section 3.

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)
print(repr(content))
print(len(content))
```

Output:

```
Buy vegetables
Pay electricity bill
Revise Day 10

'Buy vegetables\nPay electricity bill\nRevise Day 10\n'
50
```

How it works:

- `read()` returns the remaining content of the file as one string.
- `repr()` (Day 7) makes the `\n` at the end of each line visible.
- The blank line after `Revise Day 10` appears because the text already ends with `\n` and `print()` adds another.
- `content` remains available after the `with` block. Closing the file does not affect objects already read from it.

`read()` loads the entire file into memory, which is appropriate for small files such as configuration or short notes. For large files, such as a multi-gigabyte server log, read line by line.

### Reading line by line

A file object is **iterable**: a `for` loop over it yields one line per iteration.

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, encoding="utf-8") as file:
    for line in file:
        print(repr(line))
```

Output:

```
'Buy vegetables\n'
'Pay electricity bill\n'
'Revise Day 10\n'
```

No mode is given, so `open()` uses the default, `"r"`. Each line keeps its trailing `\n`. The string method `strip()` removes whitespace, including newlines, from both ends:

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        task = line.strip()
        print(f"{number}. {task}")
```

Output:

```
1. Buy vegetables
2. Pay electricity bill
3. Revise Day 10
```

Only the current line is held in memory, so this loop handles a file of any size. This is the standard pattern for processing logs and large exports.

### Reading lines into a list

When you need all lines at once, for example to sort them or count them, a list comprehension (Day 9) collects them and can skip blank lines in the same step:

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, encoding="utf-8") as file:
    tasks = [line.strip() for line in file if line.strip()]

print(tasks)
print(f"{len(tasks)} tasks")
```

Output:

```
['Buy vegetables', 'Pay electricity bill', 'Revise Day 10']
3 tasks
```

A blank line becomes `""` after `strip()`. An empty string is falsy (Day 3), so the condition `if line.strip()` excludes it.

The method `readlines()` also returns a list of lines, but each line keeps its `\n`.

---

## 5. Writing and Appending

Writing has two variants. Mode `"w"` replaces the content of a file, and mode `"a"` (append) keeps the existing content and adds new data at the end.

![todo.txt holds three lines. Writing Call the bank in mode "a" (append) keeps them and adds the new line at the end. Writing it in mode "w" (write) first truncates the file, so the old lines are removed and only Call the bank remains.](images/file-modes.svg)

### Append mode

Mode `"a"` positions every write at the end of the file:

```python
from pathlib import Path

HERE = Path(__file__).parent
todo_path = HERE / "todo.txt"

with open(todo_path, "a", encoding="utf-8") as file:
    file.write("Call the bank\n")

with open(todo_path, encoding="utf-8") as file:
    print(file.read())
```

Output:

```
Buy vegetables
Pay electricity bill
Revise Day 10
Call the bank

```

With `"w"` instead of `"a"`, the file would now contain only `Call the bank`. Use `"a"` for application logs, audit trails and any record that grows over time.

### Writing with `print(..., file=...)`

The `file` argument of `print()` redirects its output from the screen to a file object. `print()` keeps its usual behaviour: it converts arguments to strings, separates them with spaces and ends with a newline.

```python
from pathlib import Path

HERE = Path(__file__).parent
log_path = HERE / "study_log.txt"
hours = 3

with open(log_path, "w", encoding="utf-8") as file:
    print("Day 11 study log", file=file)
    print("Topic:", "files", file=file)
    print(f"Hours: {hours}", file=file)

print(log_path.read_text(encoding="utf-8"))
```

Output:

```
Day 11 study log
Topic: files
Hours: 3

```

Use `write()` when you need exact control over every character, and `print(..., file=file)` when you want formatted lines with minimal code.

### Shortcuts on `Path` objects

`Path` objects provide methods that open, read or write, and close a file in a single call. They are convenient for small files where the whole content is handled as one string.

```python
from pathlib import Path

HERE = Path(__file__).parent
note_path = HERE / "note.txt"

note_path.write_text("Meeting at 4 pm\nBring the report\n", encoding="utf-8")
text = note_path.read_text(encoding="utf-8")

print(text.splitlines())
```

Output:

```
['Meeting at 4 pm', 'Bring the report']
```

| Method | Same as |
|---|---|
| `path.read_text(encoding="utf-8")` | open in `"r"`, `read()`, close |
| `path.write_text(text, encoding="utf-8")` | open in `"w"` (truncates), `write(text)`, close |

`splitlines()` splits a string into a list of lines and removes the line endings. `Path` has no `append_text()` method; to append, use `open()` with mode `"a"`.

---

## 6. Character Encoding

A disk stores **bytes**, values from 0 to 255, not characters. A **character encoding** is a set of rules that converts characters to bytes when text is written (encoding) and bytes back to characters when it is read (decoding). Reading a file with a different encoding from the one it was written with produces wrong characters or an exception, so the encoding is part of the information needed to read any text file.

![Encoding turns characters into bytes. The string Price: ₹250 has 11 characters. price_tag.encode("utf-8") gives 13 bytes, because the rupee sign becomes three bytes, \xe2\x82\xb9. Reading UTF-8 bytes back with encoding="utf-8" gives Chai ₹20, but reading them with encoding="cp1252" gives the garbled text Chai â‚¹20.](images/encoding-bytes.svg)

**UTF-8** is the standard encoding for files, the web and APIs. It can represent every Unicode character, which covers all modern writing systems. ASCII characters, such as English letters and digits, take one byte each; other characters take two to four bytes.

```python
price_tag = "Price: \u20b9250"
print(price_tag)
print(len(price_tag))

data = price_tag.encode("utf-8")
print(data)
print(len(data))
print(data.decode("utf-8"))
```

Output:

```
Price: ₹250
11
b'Price: \xe2\x82\xb9250'
13
Price: ₹250
```

How it works:

- `\u20b9` is the escape sequence for the Unicode character U+20B9, the rupee sign. It lets you include the character without typing it directly.
- The string has 11 characters but 13 bytes, because UTF-8 encodes the rupee sign in three bytes.
- `encode()` converts a string (`str`) to a `bytes` object, displayed with a `b` prefix. `decode()` converts `bytes` back to `str`.

### Why you must always pass `encoding="utf-8"`

Without the `encoding` argument, `open()` uses the platform's preferred encoding, which depends on the operating system and its settings. On macOS and Linux it is UTF-8. On most Windows computers running Python 3.14 or older, it is cp1252, a legacy single-byte encoding with fewer than 256 characters. Python 3.15 makes UTF-8 the default on every platform, but older versions remain common in production. You can check the default on your computer:

```python
import locale

print(locale.getpreferredencoding())
```

Output (on a typical Windows computer with Python 3.14 or older):

```
cp1252
```

When a file is written in one encoding and read in another, the bytes are decoded into the wrong characters:

```python
from pathlib import Path

HERE = Path(__file__).parent
price_path = HERE / "prices.txt"

with open(price_path, "w", encoding="utf-8") as file:
    file.write("Chai \u20b920\n")

with open(price_path, encoding="cp1252") as file:
    print(file.read())

with open(price_path, encoding="utf-8") as file:
    print(file.read())
```

Output:

```
Chai â‚¹20

Chai ₹20

```

Decoding the three UTF-8 bytes of the rupee sign as cp1252 yields three unrelated characters, `â‚¹`. This kind of corruption is silent: no exception is raised, and the wrong text can propagate into reports and databases. Writing the rupee sign with cp1252 fails outright, because cp1252 has no byte for it:

```
UnicodeEncodeError: 'charmap' codec can't encode character '\u20b9' in position 5: character maps to <undefined>
```

The rule: **always pass `encoding="utf-8"`** when you open a text file. The code then reads and writes the same bytes on every computer, which matters as soon as a file moves between a Windows laptop, a Linux server and a colleague's Mac.

---

## 7. CSV Files

![csv.DictReader uses the header row order_id, customer, item, category, quantity, price as keys. The row for order 1002 becomes a dict such as 'customer': 'Arjun' and 'item': 'Notebook, A4'. Every value is a string.](images/csv-dictreader.svg)

**CSV** (Comma-Separated Values) is a plain-text format for tabular data. Each line is one record (row), and a **delimiter**, usually a comma, separates the **fields** (values) within it. The first line is normally a **header row** that names the columns. A field that contains the delimiter is enclosed in double quotes.

CSV is the most common exchange format for tabular data: spreadsheets, databases and reporting tools all export it, and most datasets you download are CSV files. The sample file `sample-files/orders.csv` contains:

```
order_id,customer,item,category,quantity,price
1001,Riya,Paneer Tikka,food,2,180
1002,Arjun,"Notebook, A4",stationery,5,45
1003,Meera,Masala Dosa,food,3,90
1004,Kabir,USB Cable,electronics,1,250
1005,Riya,Gel Pen,stationery,10,12
1006,Arjun,Veg Biryani,food,1,220
1007,Meera,Earphones,electronics,1,799
1008,Kabir,Filter Coffee,food,4,35
```

On Day 20, pandas loads a file like this into a table with one function call. The `csv` module covered here is what you use in plain Python, and it explains what pandas does for you.

### Why `split(",")` is not enough

In order 1002, the item `Notebook, A4` contains a comma, so it is enclosed in double quotes. Splitting each line on commas ignores the quoting and breaks that field in two:

```python
from pathlib import Path

SAMPLES = Path(__file__).parent.parent / "sample-files"

with open(SAMPLES / "orders.csv", encoding="utf-8") as file:
    lines = file.readlines()

print(lines[1].strip().split(","))
print(lines[2].strip().split(","))
```

Output:

```
['1001', 'Riya', 'Paneer Tikka', 'food', '2', '180']
['1002', 'Arjun', '"Notebook', ' A4"', 'stationery', '5', '45']
```

The second row now has seven fields instead of six, and every later column is shifted. The standard-library `csv` module implements the quoting rules, so it parses such rows correctly. Use it for any CSV data.

### Reading rows as lists with `csv.reader`

```python
import csv
from pathlib import Path

SAMPLES = Path(__file__).parent.parent / "sample-files"

with open(SAMPLES / "orders.csv", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print(header)
    for row in reader:
        print(row)
```

Output:

```
['order_id', 'customer', 'item', 'category', 'quantity', 'price']
['1001', 'Riya', 'Paneer Tikka', 'food', '2', '180']
['1002', 'Arjun', 'Notebook, A4', 'stationery', '5', '45']
['1003', 'Meera', 'Masala Dosa', 'food', '3', '90']
['1004', 'Kabir', 'USB Cable', 'electronics', '1', '250']
['1005', 'Riya', 'Gel Pen', 'stationery', '10', '12']
['1006', 'Arjun', 'Veg Biryani', 'food', '1', '220']
['1007', 'Meera', 'Earphones', 'electronics', '1', '799']
['1008', 'Kabir', 'Filter Coffee', 'food', '4', '35']
```

How it works:

- `csv.reader(file)` returns a reader object that yields each row as a list of strings. `Notebook, A4` is now a single field.
- `next(reader)` returns the next row. Called once before the loop, it consumes the header, so the loop receives only data rows. Day 17 covers `next()` in detail.
- `newline=""` disables Python's own line-ending translation so that the `csv` module can handle line endings itself. Pass it whenever you open a CSV file, for reading or writing. The end of this section shows what goes wrong without it.

### Reading rows as dictionaries with `csv.DictReader`

Accessing fields by position, such as `row[5]`, is fragile: the code silently reads the wrong column if the file gains or reorders a column. **`csv.DictReader`** uses the header row as keys and yields each row as a dictionary, so fields are accessed by name:

```python
import csv
from pathlib import Path

SAMPLES = Path(__file__).parent.parent / "sample-files"

with open(SAMPLES / "orders.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    orders = list(reader)

print(len(orders))
print(orders[1])
print(orders[1]["item"])
print(type(orders[1]["price"]))
```

Output:

```
8
{'order_id': '1002', 'customer': 'Arjun', 'item': 'Notebook, A4', 'category': 'stationery', 'quantity': '5', 'price': '45'}
Notebook, A4
<class 'str'>
```

The result is a list of dictionaries, the same structure as on Day 6. Note the last line: **every value read from a CSV file is a string**, including numbers, because CSV is plain text and stores no type information. Convert numeric fields with `int()` or `float()` before calculating with them.

The following example calculates revenue per category with the group-by pattern from Day 6:

```python
import csv
from pathlib import Path

SAMPLES = Path(__file__).parent.parent / "sample-files"

revenue = {}

with open(SAMPLES / "orders.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        amount = int(row["quantity"]) * int(row["price"])
        category = row["category"]
        revenue[category] = revenue.get(category, 0) + amount

for category, total in revenue.items():
    print(f"{category:<12} Rs. {total:>5}")
```

Output:

```
food         Rs.   990
stationery   Rs.   345
electronics  Rs.  1049
```

### Writing rows with `csv.writer`

```python
import csv
from pathlib import Path

HERE = Path(__file__).parent

rows = [
    ["name", "city", "score"],
    ["Riya", "Pune", 91],
    ["Arjun", "Hyderabad", 78],
    ["Meera", "Chennai, Tamil Nadu", 85],
]

with open(HERE / "scores.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print((HERE / "scores.csv").read_text(encoding="utf-8"))
```

Output:

```
name,city,score
Riya,Pune,91
Arjun,Hyderabad,78
Meera,"Chennai, Tamil Nadu",85

```

`writerows()` writes a list of rows and `writerow()` writes a single row. The writer converts numbers to text and quotes any field that contains a comma, so the file can be read back correctly.

### Writing dictionaries with `csv.DictWriter`

When the data is a list of dictionaries, use **`csv.DictWriter`**. The `fieldnames` argument defines the columns and their order:

```python
import csv
from pathlib import Path

HERE = Path(__file__).parent

students = [
    {"name": "Riya", "marks": 91, "result": "pass"},
    {"name": "Arjun", "marks": 34, "result": "fail"},
]

with open(HERE / "results.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks", "result"])
    writer.writeheader()
    writer.writerows(students)

print((HERE / "results.csv").read_text(encoding="utf-8"))
```

Output:

```
name,marks,result
Riya,91,pass
Arjun,34,fail

```

`writeheader()` writes the header row from `fieldnames`. If a dictionary contains a key that is not in `fieldnames`, `DictWriter` raises `ValueError`, which protects you from writing columns you did not intend.

### What happens without `newline=""`

The `csv` writer ends each row with `\r\n`, as the CSV standard specifies. On Windows, a file opened without `newline=""` additionally translates every `\n` into `\r\n`. The two combine, so each row ends with `\r\r\n`:

```
b'a,b\r\r\n1,2\r\r\n'
```

Spreadsheet programs then display an empty row after every data row, and no error is raised. Always pass `newline=""` for CSV files.

---

## 8. JSON Files

![json.dump() turns the Python dict for Riya Sharma into JSON text, where False becomes false and None becomes null. json.load() reads the text back into the same dict.](images/json-roundtrip.svg)

**JSON** (JavaScript Object Notation) is a text format for structured data built from objects (key-value pairs), arrays, strings, numbers, Booleans and `null`. On Day 6 you used `json.loads()` to parse JSON text into a dictionary. JSON is also the standard format for configuration files, saved application state and the responses of web APIs (Day 15).

Unlike CSV, JSON preserves structure and basic types: nested dictionaries and lists are kept, numbers load back as numbers, and `true` loads back as `True`.

Converting an object in memory into text or bytes so that it can be stored or transmitted is called **serialisation**. Rebuilding the object from that representation is called **deserialisation**. The `json` module does both.

### Saving with `json.dump()`

```python
import json
from pathlib import Path

HERE = Path(__file__).parent

profile = {
    "name": "Riya Sharma",
    "age": 24,
    "skills": ["python", "sql"],
    "is_premium": False,
    "manager": None,
}

with open(HERE / "profile.json", "w", encoding="utf-8") as file:
    json.dump(profile, file, indent=2)

print((HERE / "profile.json").read_text(encoding="utf-8"))
```

Output:

```
{
  "name": "Riya Sharma",
  "age": 24,
  "skills": [
    "python",
    "sql"
  ],
  "is_premium": false,
  "manager": null
}
```

How it works:

- `json.dump(obj, file)` serialises the object to JSON text and writes it to the file object.
- `indent=2` formats the output over several lines with two-space indentation, which makes the file readable and produces clearer diffs in version control. Without it, the whole object is written on one line.
- Python's `False` and `None` are written as JSON's `false` and `null` (Day 6).

### Loading with `json.load()`

```python
import json
from pathlib import Path

HERE = Path(__file__).parent

with open(HERE / "profile.json", encoding="utf-8") as file:
    profile = json.load(file)

print(type(profile))
print(profile["skills"])
print(profile["is_premium"], profile["manager"])
```

Output:

```
<class 'dict'>
['python', 'sql']
False None
```

`json.load()` returns an ordinary dictionary with the list, the Boolean and `None` restored. CSV, by contrast, returns every value as a string.

### Four functions, one rule

| Function | Works with | Direction |
|---|---|---|
| `json.dump(obj, file)` | a file object | Python object to file |
| `json.load(file)` | a file object | file to Python object |
| `json.dumps(obj)` | a string | Python object to string |
| `json.loads(text)` | a string | string to Python object |

The functions whose names end in **s** work with **s**trings; the others work with file objects. Use `dumps()` and `loads()` when the JSON travels as text, for example in the body of an HTTP request or a database column.

```python
import json

settings = {"theme": "dark", "font_size": 14}

text = json.dumps(settings)
print(text)
print(type(text))

back = json.loads(text)
print(back == settings)
```

Output:

```
{"theme": "dark", "font_size": 14}
<class 'str'>
True
```

### What JSON changes

JSON has fewer types than Python, so a round trip through JSON does not always return the original object:

```python
import json

data = {"location": (18.52, 73.86), 2026: "year"}

text = json.dumps(data)
print(text)
print(json.loads(text))
```

Output:

```
{"location": [18.52, 73.86], "2026": "year"}
{'location': [18.52, 73.86], '2026': 'year'}
```

- A tuple comes back as a **list**.
- JSON keys must be strings, so the key `2026` comes back as the **string** `"2026"`.
- A set cannot be serialised at all: `json.dumps()` raises `TypeError: Object of type set is not JSON serializable`. Convert it to a list first, for example with `sorted()`.

By default, non-ASCII characters such as the rupee sign are written as escape sequences (`\u20b9`). Pass `ensure_ascii=False` to write them as the characters themselves. Both forms load back to the same string.

### JSON Lines: one record per line

**JSON Lines** (`.jsonl`) is a format with one complete JSON object per line. It is widely used for machine learning datasets, such as prompt-response pairs for fine-tuning a language model, and for structured application logs. Because each line is independent, a large file can be processed one record at a time, and a new record can be appended without rewriting the file.

```python
import json
from pathlib import Path

HERE = Path(__file__).parent

conversations = [
    {"prompt": "What is a list?", "response": "An ordered, mutable collection."},
    {"prompt": "What is a tuple?", "response": "An ordered, immutable collection."},
]

with open(HERE / "training.jsonl", "w", encoding="utf-8") as file:
    for record in conversations:
        file.write(json.dumps(record) + "\n")

with open(HERE / "training.jsonl", encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)
        print(record["prompt"], "->", record["response"])
```

Output:

```
What is a list? -> An ordered, mutable collection.
What is a tuple? -> An ordered, immutable collection.
```

Each record is serialised with `json.dumps()` and written followed by a newline. When reading, each line is parsed with `json.loads()`.

---

## 9. Handling File Errors: The Load-or-Default Pattern

File operations depend on things outside the program's control: a file may not exist yet, may have been moved or deleted, may be locked by another program, or may contain invalid data. Each case raises a specific exception, which you handle with the techniques from Day 10:

| Exception | Typical cause |
|---|---|
| `FileNotFoundError` | the file does not exist, or the path is wrong |
| `FileExistsError` | mode `"x"` and the file already exists |
| `PermissionError` | the file is open in another program (common with Excel on Windows), or you lack access |
| `json.JSONDecodeError` | the file is not valid JSON, for example it was cut off halfway |
| `UnicodeDecodeError` | the file was saved in a different encoding |

The **load-or-default pattern** is the standard way for a program to restore its saved state: attempt to load the data, and if the file does not exist yet or cannot be parsed, fall back to a default value such as an empty list.

```python
import json
from pathlib import Path

HERE = Path(__file__).parent


def load_tasks(path):
    """Return the saved list of tasks, or an empty list if there is none."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Warning: {path.name} is damaged. Starting with an empty list.")
        return []


def save_tasks(path, tasks):
    """Save the list of tasks to the file as JSON."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


tasks_path = HERE / "tasks.json"
tasks = load_tasks(tasks_path)
print(f"Tasks loaded: {len(tasks)}")

tasks.append({"title": "Finish Day 11", "done": False})
save_tasks(tasks_path, tasks)
print(f"Tasks saved: {len(tasks)}")
```

Output of the first run (no `tasks.json` yet):

```
Tasks loaded: 0
Tasks saved: 1
```

Output of the second run:

```
Tasks loaded: 1
Tasks saved: 2
```

How it works:

- First run: the file does not exist, so `open()` raises `FileNotFoundError` and `load_tasks()` returns `[]`. On a first run this is the expected state, not a failure.
- Second run: the file exists, so `json.load()` returns the saved list and the program continues from its previous state.
- If the file contains invalid JSON, `json.load()` raises `json.JSONDecodeError`. The function reports it and returns the default instead of letting the program crash.
- `return` inside a `with` block is safe: the file is still closed before the function returns.

Checking `path.exists()` before opening would handle only the missing-file case. The `try` statement handles both a missing file and an invalid one in one place, and it avoids the gap between checking and opening during which another process could delete the file.

---

## 10. Combined Example: A Sales Report

The following program combines the techniques of this lesson into a small reporting job of the kind that runs daily in many businesses. It reads the orders CSV, converts the numeric fields, calculates totals, writes a JSON summary and a CSV report, and prints the key figures.

![The sales report pipeline. orders.csv is read by read_orders(), which converts quantity and price to int and adds amount. summarise() adds up revenue per category and per customer. The results are written to summary.json and category_report.csv, and the program prints 8 orders, total revenue Rs. 2384 and top customer Meera.](images/sales-pipeline.svg)

```python
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
SAMPLES = HERE.parent / "sample-files"


def read_orders(path):
    """Read the orders CSV and return a list of dicts with numbers converted."""
    orders = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["quantity"] = int(row["quantity"])
            row["price"] = int(row["price"])
            row["amount"] = row["quantity"] * row["price"]
            orders.append(row)
    return orders


def summarise(orders):
    """Return revenue per category and per customer."""
    by_category = {}
    by_customer = {}
    for order in orders:
        category = order["category"]
        customer = order["customer"]
        amount = order["amount"]
        by_category[category] = by_category.get(category, 0) + amount
        by_customer[customer] = by_customer.get(customer, 0) + amount
    return by_category, by_customer


def write_category_report(path, by_category):
    """Write the revenue per category to a CSV file, sorted by category."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "revenue"])
        for category, revenue in sorted(by_category.items()):
            writer.writerow([category, revenue])


orders = read_orders(SAMPLES / "orders.csv")
by_category, by_customer = summarise(orders)
top_customer = max(by_customer, key=by_customer.get)

summary = {
    "total_orders": len(orders),
    "total_revenue": sum(by_category.values()),
    "top_customer": top_customer,
    "revenue_by_category": by_category,
}

with open(HERE / "summary.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)

write_category_report(HERE / "category_report.csv", by_category)

print(f"Orders read     : {summary['total_orders']}")
print(f"Total revenue   : Rs. {summary['total_revenue']}")
print(f"Top customer    : {top_customer} (Rs. {by_customer[top_customer]})")
print("Files written   : summary.json, category_report.csv")
```

Output:

```
Orders read     : 8
Total revenue   : Rs. 2384
Top customer    : Meera (Rs. 1069)
Files written   : summary.json, category_report.csv
```

Contents of `my-code/summary.json`:

```
{
  "total_orders": 8,
  "total_revenue": 2384,
  "top_customer": "Meera",
  "revenue_by_category": {
    "food": 990,
    "stationery": 345,
    "electronics": 1049
  }
}
```

Contents of `my-code/category_report.csv`:

```
category,revenue
electronics,1049
food,990
stationery,345
```

How it works:

1. `read_orders()` converts text to numbers immediately after reading, so the rest of the program can rely on the types.
2. `summarise()` calculates revenue per category and per customer in a single pass over the orders.
3. `max(by_customer, key=by_customer.get)` returns the customer with the highest total (Day 6).
4. Each function has a single responsibility: reading, calculating or writing. Each can be tested and changed independently, and the input file or output format can be replaced without touching the calculation.

This structure, **read, convert, process, write**, is the basis of most data pipelines, often called ETL (extract, transform, load). On Days 20 and 21, pandas performs each step in one or two lines.

---

## 11. Choosing a File Format

| Format | Best for | Keeps types | Example |
|---|---|---|---|
| Plain text (`.txt`) | notes, logs, simple lists | No (everything is text) | `server_log.txt` |
| CSV (`.csv`) | tables where every row has the same columns; datasets | No (every value is a string) | `orders.csv` |
| JSON (`.json`) | nested data, settings, records with different fields | Yes (numbers, Booleans, `null`, lists, dicts) | `profile.json` |
| JSON Lines (`.jsonl`) | large collections of records; AI datasets; logs | Yes | `training.jsonl` |

As a rule of thumb: if the data is a table in which every record has the same fields, use CSV. If it is nested, or records have different fields, use JSON. For very large numbers of records that are processed one at a time, use JSON Lines.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `open("data.csv", encoding="utf-8")` | `FileNotFoundError: [Errno 2] No such file or directory: 'data.csv'` | wrong path, or a relative path with the terminal in another folder | build the path from `Path(__file__).parent`; check it with `path.exists()` |
| `path = "C:\new\data.csv"` | `SyntaxWarning: invalid escape sequence '\d'`, then, on Windows, `OSError: [Errno 22] Invalid argument` when opened | `\n` in the string became a newline | use forward slashes, a raw string `r"C:\new\data.csv"`, or `pathlib` |
| `open(p, "w")` on a file you meant to add to | no error, but the old content is gone | mode `"w"` empties the file | use mode `"a"` to append |
| `open("out.txt", "x")` when the file exists | `FileExistsError: [Errno 17] File exists: 'out.txt'` | mode `"x"` only creates new files | choose another name, or use `"w"` if you mean to replace it |
| `file.write(42)` | `TypeError: write() argument must be str, not int` | `write()` accepts only strings | `file.write(f"{42}\n")` or `str(42)` |
| `file.write("b")` after the `with` block | `ValueError: I/O operation on closed file.` | the `with` block already closed the file | move the line inside the `with` block |
| `open(p, encoding="utf-8")` then `json.dump(data, file)` | `io.UnsupportedOperation: not writable` | the file was opened in read mode | `open(p, "w", encoding="utf-8")` |
| writing `"Chai \u20b920"` with `open(p, "w")` on Windows | `UnicodeEncodeError: 'charmap' codec can't encode character '\u20b9' in position 5: character maps to <undefined>` | the default Windows encoding (cp1252) has no rupee sign | always pass `encoding="utf-8"` |
| `row["quantity"] + 1` with a `DictReader` row | `TypeError: can only concatenate str (not "int") to str` | CSV values are always strings | `int(row["quantity"]) + 1` |
| `writer.writerow({"name": "A", "grade": "B"})` with `fieldnames=["name"]` | `ValueError: dict contains fields not in fieldnames: 'grade'` | the dict has a key that is not a column | add the key to `fieldnames`, or remove it from the dict |
| `json.dump(data, "data.json")` | `AttributeError: 'str' object has no attribute 'write'` | `dump()` needs an open file, not a path | `with open(p, "w", encoding="utf-8") as file: json.dump(data, file)` |
| `json.loads("{'city': 'Pune'}")` | `json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)` | JSON needs double quotes | write `{"city": "Pune"}`; create JSON with `json.dumps()`, not by hand |
| `json.load(file)` on an empty file | `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` | the file is empty, often after a crash while writing | catch `json.JSONDecodeError` and use a default value |

---

## Summary

```python
from pathlib import Path
import csv
import json

HERE = Path(__file__).parent              # folder of the running script
SAMPLES = HERE.parent / "sample-files"    # join paths with /
path.name, path.stem, path.suffix, path.parent, path.exists()
Path.cwd()                                # current working directory

# Text: always use with, always pass encoding
with open(path, "r", encoding="utf-8") as file:   # "r" read, "w" write (truncates),
    text = file.read()                            # "a" append, "x" create new only
with open(path, encoding="utf-8") as file:
    for line in file:                     # line by line; each line ends with "\n"
        line = line.strip()
with open(path, "a", encoding="utf-8") as file:
    file.write("text\n")                  # write() adds no newline
    print("text", file=file)              # print() adds the newline
path.read_text(encoding="utf-8")          # whole file in one call
path.write_text(text, encoding="utf-8")   # truncates, then writes

# CSV: always pass newline=""; every value read is a str
with open(path, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))     # list of dicts keyed by the header
with open(path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(rows)

# JSON: keeps types; tuples become lists, keys become strings
with open(path, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)       # dump/load: files
with open(path, encoding="utf-8") as file:
    data = json.load(file)
json.dumps(data), json.loads(text)        # dumps/loads: strings

# Load-or-default
try:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    data = []
```

---

## Self-Check

Answer each question before opening the answers.

**1.** A script contains `open("orders.csv", encoding="utf-8")`. It works when you run it from its own folder but raises `FileNotFoundError` when you run it from the repository root. Why, and how do you fix it?

**2.** What is the difference between mode `"w"` and mode `"a"`?

**3.** What does this code print, assuming `orders.csv` is the sample file from this lesson?

```python
with open(SAMPLES / "orders.csv", encoding="utf-8", newline="") as file:
    first = next(csv.DictReader(file))
print(first["quantity"] * 2)
```

**4.** You save `{"point": (3, 4)}` with `json.dump()` and load it again with `json.load()`. What is the type of the value under `"point"` after loading?

**5.** Why should you always pass `encoding="utf-8"` to `open()` for text files?

<details>
<summary>Answers</summary>

1. `"orders.csv"` is a relative path, so Python looks in the folder the terminal is in. From the repository root, that is the wrong folder. Build the path from the script's location: `Path(__file__).parent / "orders.csv"`.
2. `"w"` empties the file and writes from the start. `"a"` keeps the content and writes at the end. Both create the file if it does not exist.
3. `22`. `first["quantity"]` is the string `"2"`, and multiplying a string by 2 repeats it. To get `4`, convert it first: `int(first["quantity"]) * 2`.
4. `list`. JSON has no tuple type, so the tuple is saved as a JSON array and loads back as the list `[3, 4]`.
5. Without it, the encoding depends on the computer: cp1252 on most Windows computers with Python 3.14 or older, UTF-8 elsewhere. The same code could then garble text or raise `UnicodeEncodeError` or `UnicodeDecodeError` on one computer and work on another. With `encoding="utf-8"`, it behaves the same everywhere.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
