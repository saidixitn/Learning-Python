# Day 11: File Input and Output (Text, CSV, JSON)

Every program you have written so far forgets everything when it stops. The contact book from Day 8 loses its contacts, and the calculator history from Day 10 disappears when you close the terminal. This lesson teaches you to store data in files and to read it back, so that your programs remember. You will work with the three file formats that appear in almost every data and AI project: plain text, CSV (tables, such as datasets) and JSON (structured records, such as settings and API responses). You will also learn how Python finds files on disk, which is the cause of the most common beginner error in this topic.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Build file paths with `pathlib` that work no matter which folder you run the script from
- Open files with `open()` in the correct mode and close them safely with the `with` statement
- Read a text file all at once or line by line, and write or append text
- Explain what a character encoding is and why you should always pass `encoding="utf-8"`
- Read and write CSV files with `csv.reader`, `csv.DictReader`, `csv.writer` and `csv.DictWriter`
- Save Python data to a JSON file and load it back with `json.dump()` and `json.load()`
- Handle missing and damaged files with the load-or-default pattern
- Choose the right file format for a task

## Key Terms

Terms from earlier days used today: escape sequence (Day 1), truthy and falsy (Day 3), parse and group-by aggregation (Day 6), `repr` (Day 7), constant and docstring (Day 8), list comprehension (Day 9), exception handling and `finally` (Day 10).

| Term | Meaning | Example |
|---|---|---|
| **Memory** | The fast, temporary storage (RAM) in which a running program keeps its variables; it is cleared when the program ends | the list `tasks` while the program runs |
| **File** | A named collection of data stored on a disk | `orders.csv` |
| **Persistence** | Keeping data after a program ends by storing it outside memory, usually in a file or database | a to-do list saved to `todo.txt` |
| **Path** | The location of a file or folder, written as folder names separated by slashes | `sample-files/orders.csv` |
| **Absolute path** | A path that starts at the root of a drive and identifies exactly one location | `C:\Users\Arjun\notes.txt` |
| **Relative path** | A path that Python interprets starting from the current working directory | `notes.txt` |
| **Current working directory** | The folder the terminal is in when you run a program; relative paths start from here | `Path.cwd()` |
| **`pathlib`** | The standard module for working with file system paths as objects | `from pathlib import Path` |
| **`Path` object** | An object that represents a file system path and provides attributes and methods for it | `Path("data") / "orders.csv"` |
| **`__file__`** | A special variable that holds the path of the script that is currently running | `Path(__file__).parent` |
| **File object** | The object returned by `open()`, used to read from or write to a file | `file` in `with open(p) as file:` |
| **File mode** | A short string that tells `open()` whether to read, write, append or create | `"r"`, `"w"`, `"a"`, `"x"` |
| **Truncate** | To empty a file completely; mode `"w"` truncates an existing file before writing | opening `todo.txt` with `"w"` |
| **`with` statement** | A statement that opens a resource, runs a block, and always closes the resource when the block ends | `with open(p) as file:` |
| **Context manager** | An object that can be used in a `with` statement because it knows how to set itself up and clean itself up | a file object |
| **Escape sequence** | A backslash followed by a character, which together stand for one special character | `\n`, `\t`, `\\` |
| **Newline character** | The escape sequence `\n`, which marks the end of a line of text | `"Line 1\nLine 2"` |
| **Raw string** | A string literal prefixed with `r`, in which a backslash is an ordinary character | `r"C:\new\data.csv"` |
| **Bytes** | A sequence of small numbers (0 to 255); the form in which all data is actually stored on disk | `b'\xe2\x82\xb9'` |
| **Character encoding** | The rules that convert text characters into bytes and back | UTF-8, cp1252 |
| **UTF-8** | The standard character encoding that can represent every character of every language | `encoding="utf-8"` |
| **CSV** | Comma-Separated Values: a plain-text format for tables, with one row per line | `name,city` |
| **Header row** | The first row of a CSV file, which contains the column names | `order_id,customer,item` |
| **Delimiter** | The character that separates fields in a row | `,` in a CSV file |
| **Field** | One value in a CSV row | `Riya` |
| **`csv.DictReader`** | A reader that returns each CSV row as a dictionary keyed by the header names | `row["price"]` |
| **`csv.DictWriter`** | A writer that writes dictionaries as CSV rows, in a fixed column order | `writer.writerow(record)` |
| **Serialisation** | Converting a Python object into text or bytes so it can be stored or sent | `json.dump(data, file)` |
| **Deserialisation** | Rebuilding a Python object from stored text or bytes | `json.load(file)` |
| **JSON Lines** | A format with one complete JSON object per line, common for AI datasets and logs | `training.jsonl` |
| **Load-or-default pattern** | Trying to load saved data and falling back to a default value if the file is missing or damaged | return `[]` on `FileNotFoundError` |

## Recall

1. What does a function return if it has no `return` statement?
2. What list does `[n * n for n in range(10) if n % 2 == 0]` produce?
3. In a `try` statement with `except`, `else` and `finally`, when does the `finally` block run?

<details>
<summary>Answers</summary>

1. `None` (Day 8).
2. `[0, 4, 16, 36, 64]`. It squares only the even numbers from 0 to 9 (Day 9).
3. Always: whether the `try` block succeeded, raised an exception that was handled, or raised one that was not handled (Day 10).

</details>

---

## 1. Why Programs Need Files

While a program runs, its variables live in **memory** (RAM): fast, temporary storage inside the computer. When the program ends, the operating system frees that memory and every value in it is lost.

![Memory and disk. While the program runs, its variables live in memory (RAM), which is very fast but is wiped when the program ends. Files such as todo.txt, orders.csv and tasks.json live on the disk, which is slower but keeps them after the program ends and after a restart. The program writes data to a file to save it and reads it back later.](images/memory-vs-disk.svg)

A **file** is a named collection of data stored on a disk. Data on disk survives when the program ends and when the computer restarts. Keeping data beyond the life of a program is called **persistence**.

| Storage | Speed | Survives the program ending | Typical content |
|---|---|---|---|
| Memory (variables) | very fast | No | the list you are currently working with |
| Disk (files) | slower | Yes | saved settings, records, datasets, trained models |

Real-world examples of persistence:

- A banking app keeps your transaction history in storage, not in memory.
- A game saves your progress to a file so you can continue tomorrow.
- A machine learning project reads its training data from CSV files and saves the trained model to a file, so it does not have to train again every time.

Every file operation follows the same three steps:

1. **Open** the file, stating whether you want to read or write.
2. **Read** from it or **write** to it.
3. **Close** it, so the operating system finishes writing and releases the file.

---

## 2. Paths: Telling Python Where a File Is

A **path** is the location of a file or folder. On Windows, a path looks like this:

![A folder tree from C:\Users\Arjun\Documents down through Learning-Python and day-11-files to sample-files\orders.csv and the my-code folder. An absolute path starts at the drive; a relative path starts from the current working directory.](images/paths-tree.svg)

```
C:\Users\Arjun\Documents\Learning-Python\week-2-structured-programs\day-11-files\sample-files\orders.csv
```

### Absolute and relative paths

- An **absolute path** starts at the root of a drive (`C:\`) and identifies exactly one location.
- A **relative path**, such as `orders.csv` or `sample-files/orders.csv`, does not start at a drive. Python interprets it starting from the **current working directory**: the folder the terminal is in when you run the program.

This is the source of the most common file error. The same script can find a file when you run it from one folder and fail when you run it from another, because the relative path is interpreted from a different starting point.

To see the current working directory, look at the terminal prompt, or type `pwd` ("print working directory") and press Enter. `pwd` works in the VS Code terminal on Windows (PowerShell) and on macOS. Two facts catch many beginners:

- The VS Code terminal starts in the folder you opened in VS Code, usually `Learning-Python`, not in the folder of the file you are editing.
- The **Run Python File** button (the triangle at the top right of the editor) also runs the script from that opened folder, not from `my-code`.

| Terminal is in | You run | `open("orders.csv")` looks for |
|---|---|---|
| `...\day-11-files\my-code` | `python report.py` | `...\day-11-files\my-code\orders.csv` |
| `...\Learning-Python` | `python week-2-structured-programs\day-11-files\my-code\report.py` | `...\Learning-Python\orders.csv` |

On macOS and Linux the rule is identical. Only the paths look different: they use forward slashes (`.../day-11-files/my-code/orders.csv`), and you type `python3` instead of `python`.

### The `pathlib` module and `Path` objects

Python's standard **`pathlib`** module represents paths as objects instead of plain strings. The first line below is an import statement: it loads the `Path` type from the `pathlib` module, a file of ready-made code that comes with Python. Day 12 explains modules and imports in full.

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

On macOS and Linux, the first and last lines use forward slashes instead: `reports/2026/december.csv` and `reports/2026`.

How it works:

- `Path("reports")` creates a **`Path` object**: an object that represents a path and provides useful attributes and methods.
- The `/` operator joins path parts. `pathlib` inserts the correct separator for the operating system: a backslash on Windows and a forward slash on macOS and Linux. Your code therefore works on every system.
- `name` is the final part, `stem` is the name without its extension, `suffix` is the extension, and `parent` is the containing folder.

Two more methods you will use often:

| Code | Returns |
|---|---|
| `Path.cwd()` | the current working directory, as an absolute `Path` |
| `path.exists()` | `True` if a file or folder exists at that path |

```python
from pathlib import Path

print(Path.cwd())
```

Output (your path will differ):

```
C:\Users\Arjun\Documents\Learning-Python\week-2-structured-programs\day-11-files\my-code
```

On macOS the same folder looks like `/Users/arjun/Documents/Learning-Python/week-2-structured-programs/day-11-files/my-code`. An absolute path on macOS and Linux starts at `/`, the root of the disk, instead of at a drive letter.

### The reliable pattern: paths relative to the script

**`__file__`** is a special variable that Python sets in every script. It holds the path of the script file itself. The script's location never changes, no matter where the terminal is, so building paths from `__file__` always works. `__file__` exists only when Python runs a saved `.py` file; typed at the interactive `>>>` prompt, it raises `NameError`. Save each example in this lesson as a file in `my-code/` and run it.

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

`HERE` and `SAMPLES` are written in capital letters because they are constants (Day 8): names that are assigned once and never changed. This is a naming convention from PEP 8, not a rule that Python enforces.

From now on, every example in this lesson builds its paths from `HERE` or `SAMPLES`. Files that the examples create are saved in `my-code/`, and the provided data files are read from `sample-files/`.

### Backslashes in Windows paths

Inside a normal string, a backslash starts an **escape sequence** (Day 1): a backslash followed by a character, which together stand for one special character. You have already used `\n`, the **newline character**, which marks the end of a line. Other examples are `\t` (a tab) and `\\` (one literal backslash).

This causes a problem when you write a Windows path as a string:

```python
path = "C:\new\data.csv"
print(path)
```

Output with Python 3.12 or 3.13 (the first two lines are a warning; the file path at the start is shortened here). Python 3.14 words the warning differently, but it also points at `\d`:

```
...: SyntaxWarning: invalid escape sequence '\d'
  path = "C:\new\data.csv"
C:
ew\data.csv
```

Python read `\n` in `\new` as a newline, so the path is broken. It also warns that `\d` is not a valid escape sequence. There are three correct ways to write the path:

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

A **raw string** is a string literal prefixed with `r`. Inside it, a backslash is an ordinary character. The third option is to double every backslash (`"C:\\Users\\Arjun"`), which is harder to read. The best option is to avoid writing absolute paths at all and build paths from `__file__`.

---

## 3. Opening a File: `open()`, Modes and the `with` Statement

The built-in function `open()` opens a file and returns a **file object**, which has methods for reading and writing.

![The with statement opens a file, lets you read or write it, then closes it automatically, even if an error happens in the middle.](images/with-open.svg)

![The same line, open("orders.csv"), looks in different places depending on the folder the terminal is in. With the terminal in ...\day-11-files\my-code it looks for ...\day-11-files\my-code\orders.csv. With the terminal in ...\Learning-Python it looks for ...\Learning-Python\orders.csv. Path(__file__).parent is always the folder of the script itself, wherever the terminal is.](images/cwd-relative.svg)

```python
open(path, mode, encoding="utf-8")
```

The **file mode** is a short string that says what you intend to do:

| Mode | Name | If the file exists | If the file does not exist |
|---|---|---|---|
| `"r"` | read (the default) | reads it | raises `FileNotFoundError` |
| `"w"` | write | **truncates** it (deletes all content) and writes from the start | creates it |
| `"a"` | append | keeps the content and writes at the end | creates it |
| `"x"` | exclusive create | raises `FileExistsError` | creates it |

To **truncate** a file means to empty it completely. Mode `"w"` does this without asking, as soon as the file is opened. Use `"w"` only when you intend to replace the whole file.

### The `with` statement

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

Because `todo_path` is built from `HERE`, the file `todo.txt` is created in the `my-code` folder, next to your script, whichever folder the terminal is in. Look for it in the VS Code Explorer. Had you written only `open("todo.txt", "w", encoding="utf-8")`, the file would be created in the current working directory instead.

How it works:

- The **`with` statement** calls `open()`, binds the returned file object to the name `file`, and runs the indented block.
- When the block ends, the `with` statement closes the file automatically. It does this even if an exception is raised inside the block. `file.closed` confirms that the file is closed.
- `write()` writes exactly the string you give it. It does **not** add a newline, so each line ends with `\n`.

An object that can be used in a `with` statement is called a **context manager**: it knows how to set itself up when the block starts and how to clean itself up when the block ends. File objects are the most common context manager. You will meet others later, for example database connections.

Why closing matters: when you write to a file, the data is first collected in memory and written to disk in larger pieces, because this is faster. Closing the file writes any remaining data and releases the file so that other programs can use it. A file that is never closed can be left incomplete. The `with` statement makes forgetting impossible, so always use it.

---

## 4. Reading Text Files

![todo.txt holds three lines, each ending in the newline character \n. file.read() returns one string: 'Buy vegetables\nPay electricity bill\nRevise Day 10\n'. A for loop over the file gives one line at a time instead, each still ending in \n, and line.strip() removes it, giving 'Buy vegetables', 'Pay electricity bill' and 'Revise Day 10'.](images/read-ways.svg)

### Reading the whole file with `read()`

The examples in this section read the `todo.txt` file created in section 3.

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

- `read()` returns the entire file as one string.
- The `repr()` view (Day 7) shows the newline characters. The file is one long string in which `\n` marks the end of each line.
- There is an empty line after `Revise Day 10` in the first output, because the content already ends with `\n` and `print()` adds another newline.
- The variable `content` is still available after the `with` block. Only the file is closed; the string you read stays in memory.

`read()` is convenient for small files. For a large file, such as a 2 GB log file, it would load everything into memory at once. For large files, read line by line.

### Reading line by line

A file object is iterable: a `for` loop over it produces one line per iteration.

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

The mode argument is omitted here, so it defaults to `"r"`. Each line still contains its newline character. If you print it directly, you get a blank line after every line. Remove it with `strip()`, which removes whitespace, including `\n`, from both ends:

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

Reading line by line uses very little memory: Python holds only the current line, so this loop works on a file of any size.

### Reading lines into a list

A list comprehension (Day 9) reads all lines into a list and skips blank lines at the same time:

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

The condition `if line.strip()` relies on truthiness (Day 3): a blank line becomes `""` after stripping, which is falsy, so it is skipped. Real files often contain blank lines, especially at the end.

There is also a `readlines()` method that returns a list of all lines, each still ending in `\n`. The comprehension above is usually more useful because it cleans the lines in the same step.

---

## 5. Writing and Appending

![todo.txt holds three lines. Opening it with mode "a" keeps them and adds Call the bank at the end. Opening it with mode "w" wipes the old lines, leaving only Call the bank.](images/file-modes.svg)

### Append mode

Mode `"a"` adds to the end of a file and keeps the existing content:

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

If you had used `"w"` instead of `"a"`, the file would now contain only `Call the bank`. Append mode is the correct choice for logs, journals and any history that should grow over time.

### Writing with `print(..., file=...)`

`print()` has a `file` keyword argument. With it, `print()` writes to a file instead of the screen, and it adds the newline and the spaces between arguments for you:

```python
from pathlib import Path

HERE = Path(__file__).parent
log_path = HERE / "study_log.txt"

with open(log_path, "w", encoding="utf-8") as file:
    print("Day 11 study log", file=file)
    print("Topic:", "files", file=file)
    print(f"Hours: {3}", file=file)

print(log_path.read_text(encoding="utf-8"))
```

Output:

```
Day 11 study log
Topic: files
Hours: 3

```

Use `write()` when you need exact control over every character. Use `print(..., file=file)` when you want the familiar behaviour of `print()`.

### Shortcuts on `Path` objects

For small files, `Path` objects provide one-line methods that open, read or write, and close the file for you:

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

| Method | Equivalent to |
|---|---|
| `path.read_text(encoding="utf-8")` | open in `"r"`, `read()`, close |
| `path.write_text(text, encoding="utf-8")` | open in `"w"` (truncates), `write(text)`, close |

The string method `splitlines()` splits text into lines and removes the line endings. There is no `append_text()` method; to append, use `open()` with mode `"a"`.

---

## 6. Character Encoding

A disk cannot store letters. It stores **bytes**: numbers from 0 to 255. A **character encoding** is the set of rules that converts each text character into bytes when writing, and converts the bytes back into characters when reading.

![Encoding turns characters into bytes. The string Price: ₹250 has 11 characters. price_tag.encode("utf-8") gives 13 bytes, because the rupee sign becomes three bytes, \xe2\x82\xb9. Reading UTF-8 bytes back with encoding="utf-8" gives Chai ₹20, but reading them with encoding="cp1252" gives the garbled text Chai â‚¹20.](images/encoding-bytes.svg)

**UTF-8** is the standard encoding today. It can represent every character in every language: English letters, Hindi, Tamil, Chinese, mathematical symbols and currency signs. English letters take one byte each; other characters take two to four bytes.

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

- `\u20b9` is an escape sequence for the Indian rupee sign. It lets you write the character without a special keyboard.
- The string has 11 characters, but its UTF-8 form has 13 bytes, because the rupee sign is stored as three bytes: `\xe2\x82\xb9`.
- `encode()` converts a string into a `bytes` object (shown with a `b` prefix). `decode()` converts bytes back into a string.

### Why you must always pass `encoding="utf-8"`

When you call `open()` without an `encoding` argument, Python uses a default encoding that depends on the computer. On macOS and Linux it is UTF-8. On most Windows computers running Python 3.14 or older, it is an older encoding called cp1252, which supports only about 250 characters. Python 3.15 changed the default to UTF-8 on every system, but code is often run on older versions. You can check yours:

```python
import locale

print(locale.getpreferredencoding())
```

Output (on a typical Windows computer with Python 3.14 or older):

```
cp1252
```

If a file is written in one encoding and read in another, the text is corrupted or the program crashes:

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

Reading UTF-8 bytes as cp1252 produced the meaningless characters `â‚¹`. Corrupted text of this kind is called mojibake, and it is common in data that has passed between systems. Writing the rupee sign with cp1252 is worse: it raises an exception, because cp1252 has no byte for that character:

```
UnicodeEncodeError: 'charmap' codec can't encode character '\u20b9' in position 5: character maps to <undefined>
```

The rule is simple: **always pass `encoding="utf-8"`** when you open a text file. Your code then behaves the same on every computer and every Python version.

---

## 7. CSV Files

![csv.DictReader uses the header row order_id, customer, item, category, quantity, price as keys. The row for order 1002 becomes a dict such as 'customer': 'Arjun' and 'item': 'Notebook, A4'. Every value is a string.](images/csv-dictreader.svg)

**CSV** (Comma-Separated Values) is a plain-text format for tables. Each line is one row, and a **delimiter**, usually a comma, separates the **fields** (values) in the row. The first row is normally a **header row** that contains the column names.

Open `sample-files/orders.csv` in VS Code:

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

CSV is the most common format for datasets. Spreadsheet programs open and save it, databases export it, and on Day 20 pandas will load it into a table with one line of code.

### Why `split(",")` is not enough

Look at order 1002. The item name `Notebook, A4` contains a comma, so the CSV format puts the field in double quotes. Splitting the line on commas breaks it:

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

The second row now has seven fields instead of six. Python's standard `csv` module understands the quoting rules and handles this correctly.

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

- `csv.reader(file)` wraps the file object and produces each row as a list of strings. `Notebook, A4` is now one field.
- The built-in function `next()` takes the next item from the reader. Called once before the loop, it takes the header row, so the loop receives only data rows. Day 17 explains `next()` in detail.
- `newline=""` tells `open()` not to change line endings, so the `csv` module can handle them itself. The `csv` documentation specifies it for every CSV file, for reading and for writing. The end of this section shows what goes wrong when you forget it.

### Reading rows as dictionaries with `csv.DictReader`

Accessing fields by position (`row[5]`) is fragile: if someone adds a column, every index shifts. **`csv.DictReader`** uses the header row as keys and returns each row as a dictionary:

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

The result is a list of dictionaries, the same nested data structure you used on Day 6. Note the last line: **every value read from a CSV file is a string**, including numbers. CSV is plain text and does not store types. You must convert numbers yourself with `int()` or `float()`.

Real-world example: revenue per category, using the group-by aggregation from Day 6:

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

`writerows()` writes a list of rows; `writerow()` writes one row. The writer converts numbers to text and adds quotes automatically when a field contains a comma.

### Writing dictionaries with `csv.DictWriter`

When your data is a list of dictionaries, **`csv.DictWriter`** writes it directly. The `fieldnames` argument fixes the column order:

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

`writeheader()` writes the header row from `fieldnames`. If a dictionary contains a key that is not in `fieldnames`, `DictWriter` raises a `ValueError`, which protects you from writing columns by mistake.

### What happens without `newline=""`

The `csv` module ends every row with `\r\n`, the line ending that the CSV standard specifies. On Windows, a file opened in text mode also converts every `\n` it writes into `\r\n`. Without `newline=""`, both happen, and each row ends with `\r\r\n`:

```
b'a,b\r\r\n1,2\r\r\n'
```

Spreadsheet programs show this as an empty row between every data row. No exception is raised, so the mistake is easy to miss. Always pass `newline=""` when you open a file for the `csv` module.

---

## 8. JSON Files

On Day 6 you used `json.loads()` to parse JSON text, that is, to read it and build the matching dictionary. JSON is also the standard format for saving structured data such as settings, user profiles and API responses, because it keeps the structure of nested dictionaries and lists, and it keeps types: numbers stay numbers, and `True` is saved as JSON's `true` and loads back as `True`.

![json.dump() turns the Python dict for Riya Sharma into JSON text, where False becomes false and None becomes null. json.load() reads the text back into the same dict.](images/json-roundtrip.svg)

Converting a Python object into text or bytes so that it can be stored or sent is called **serialisation**. Rebuilding the object from that text is called **deserialisation**.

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

- `json.dump(obj, file)` serialises the object and writes the text to the open file.
- `indent=2` formats the output over several lines with two-space indentation, so a person can read and edit it. Without `indent`, everything is written on one line, which is smaller but hard to read.
- Python's `False` and `None` become JSON's `false` and `null` (see the table on Day 6).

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

The data comes back as an ordinary dictionary, with the list, the Boolean and `None` restored. Compare this with CSV, where every value comes back as a string.

### Four functions, one rule

| Function | Works with | Direction |
|---|---|---|
| `json.dump(obj, file)` | a file object | Python object to file |
| `json.load(file)` | a file object | file to Python object |
| `json.dumps(obj)` | a string | Python object to string |
| `json.loads(text)` | a string | string to Python object |

The rule: the functions ending in **s** work with **s**trings. The others work with files.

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

JSON has fewer types than Python, so some values change during a round trip:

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

- A tuple becomes a JSON array, so it comes back as a **list**.
- JSON object keys must be strings, so the integer key `2026` comes back as the **string** `"2026"`.
- Some types cannot be stored at all. A set raises `TypeError: Object of type set is not JSON serializable`. Convert it to a list first: `sorted(my_set)`.

By default, `json.dump()` and `json.dumps()` write non-ASCII characters as escape sequences, so the rupee sign is saved as `\u20b9`. Pass `ensure_ascii=False` to keep such characters readable in the file. Both forms load back to the same string.

### JSON Lines: one record per line

**JSON Lines** (file extension `.jsonl`) stores one complete JSON object per line. It is widely used in AI engineering: datasets for training and evaluating language models are commonly distributed as JSON Lines, and many services write their logs in this format. Its advantage is that you can process a huge file one line at a time, and you can append a new record without rewriting the file.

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

Each line is written with `json.dumps()` plus a newline, and read back with `json.loads()`.

---

## 9. Handling File Errors: The Load-or-Default Pattern

Files are outside your program's control. A file may not exist yet, may have been deleted, or may be damaged. The exception handling from Day 10 applies directly:

| Exception | Typical cause |
|---|---|
| `FileNotFoundError` | reading a file that does not exist, or a wrong path |
| `FileExistsError` | mode `"x"` and the file already exists |
| `PermissionError` | the file is open in another program (common with Excel on Windows), or you lack access |
| `json.JSONDecodeError` | the file is not valid JSON, for example it was cut off halfway |
| `UnicodeDecodeError` | the file was written in a different encoding |

Most programs that save data follow the **load-or-default pattern**: try to load the saved data, and if there is no saved data yet, start with a sensible default value, such as an empty list.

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
print(f"Loaded {len(tasks)} tasks")

tasks.append({"title": "Finish Day 11", "done": False})
save_tasks(tasks_path, tasks)
print(f"Saved {len(tasks)} tasks")
```

Output of the first run (no `tasks.json` yet):

```
Loaded 0 tasks
Saved 1 tasks
```

Output of the second run:

```
Loaded 1 tasks
Saved 2 tasks
```

How it works:

- On the first run, `open()` raises `FileNotFoundError`, and `load_tasks()` returns `[]`. A missing file is the normal situation the first time a program runs, so it is not treated as an error.
- On the second run, the file exists and `json.load()` returns the saved list. The program continues where it stopped. This is persistence.
- If the file is damaged, for example because the computer lost power while writing it, `json.load()` raises `json.JSONDecodeError`. The program warns the user instead of crashing.
- `return` inside a `with` block is safe: the `with` statement still closes the file.

You could check `path.exists()` before opening instead. The `try` version is preferred because it also covers the case in which the file is deleted between the check and the `open()` call, and because it handles damaged files in the same place.

---

## 10. Combined Example: A Sales Report

This program combines the whole lesson. It reads the orders CSV, converts the numeric fields, calculates totals, writes a JSON summary for other programs and a CSV report for a spreadsheet, and prints the key figures.

![The sales report pipeline. orders.csv is read by read_orders(), which converts quantity and price to int and adds amount. summarise() adds up revenue per category and per customer. The results are written to summary.json and category_report.csv, and the program prints 8 orders, total revenue Rs. 2384 and top customer Meera.](images/sales-pipeline.svg)

```python
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
SAMPLES = HERE.parent / "sample-files"


def read_orders(path):
    """Read the orders CSV and return a list of dicts with numeric fields converted."""
    with open(path, encoding="utf-8", newline="") as file:
        orders = []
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
        by_category[order["category"]] = by_category.get(order["category"], 0) + order["amount"]
        by_customer[order["customer"]] = by_customer.get(order["customer"], 0) + order["amount"]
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

1. `read_orders()` converts the text fields to integers immediately after reading. Converting at the point where data enters the program means the rest of the code can trust the types.
2. `summarise()` performs two group-by aggregations in one pass over the data.
3. `max(by_customer, key=by_customer.get)` finds the customer with the highest total (Day 6).
4. Each function has one job: reading, calculating or writing. You can test and change each one separately.

This shape, **read, convert, process, write**, is the basic structure of most data pipelines. On Days 20 and 21, pandas will perform each of these steps in a line or two.

---

## 11. Choosing a File Format

| Format | Best for | Keeps types | Example |
|---|---|---|---|
| Plain text (`.txt`) | notes, logs, simple lists, one value per line | No (everything is text) | `server_log.txt` |
| CSV (`.csv`) | tables in which every row has the same columns; datasets | No (every value is a string) | `orders.csv` |
| JSON (`.json`) | nested data, settings, records with different fields, API data | Yes (numbers, Booleans, `null`, lists, dicts) | `profile.json` |
| JSON Lines (`.jsonl`) | large collections of records; AI datasets; logs | Yes | `training.jsonl` |

A practical guide: if the data fits naturally in a spreadsheet, use CSV. If it is nested or each record has different fields, use JSON.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `open("data.csv", encoding="utf-8")` | `FileNotFoundError: [Errno 2] No such file or directory: 'data.csv'` | the path is wrong, or it is relative and the terminal is in a different folder | build the path from `Path(__file__).parent`; check it with `path.exists()` |
| `path = "C:\new\data.csv"` | `SyntaxWarning: invalid escape sequence '\d'`, then, on Windows, `OSError: [Errno 22] Invalid argument` when the path is opened | `\n` in the string became a newline character | use forward slashes, a raw string `r"C:\new\data.csv"`, or `pathlib` |
| `open(p, "w")` on a file you meant to extend | no error, but the old content is gone | mode `"w"` truncates the file | use mode `"a"` to append |
| `open("out.txt", "x")` when the file exists | `FileExistsError: [Errno 17] File exists: 'out.txt'` | mode `"x"` only creates new files | choose another name, or use `"w"` if replacing it is intended |
| `file.write(42)` | `TypeError: write() argument must be str, not int` | `write()` accepts only strings | `file.write(f"{42}\n")` or `str(42)` |
| `file.write("b")` after the `with` block | `ValueError: I/O operation on closed file.` | the `with` statement already closed the file | move the line inside the `with` block |
| `open(p, encoding="utf-8")` then `json.dump(data, file)` | `io.UnsupportedOperation: not writable` | the file was opened in the default read mode | `open(p, "w", encoding="utf-8")` |
| writing `"Chai \u20b920"` with `open(p, "w")` on Windows | `UnicodeEncodeError: 'charmap' codec can't encode character '\u20b9' in position 5: character maps to <undefined>` | the default Windows encoding (cp1252) has no rupee sign | always pass `encoding="utf-8"` |
| `row["quantity"] + 1` with a `DictReader` row | `TypeError: can only concatenate str (not "int") to str` | CSV values are always strings | `int(row["quantity"]) + 1` |
| CSV opened for writing without `newline=""` | no error, but an empty row appears between rows on Windows | line endings are converted twice (`\r\r\n`) | `open(p, "w", encoding="utf-8", newline="")` |
| `writer.writerow({"name": "A", "grade": "B"})` with `fieldnames=["name"]` | `ValueError: dict contains fields not in fieldnames: 'grade'` | the dict has a key that is not a column | add the key to `fieldnames`, or remove it from the dict |
| `json.dump(data, "data.json")` | `AttributeError: 'str' object has no attribute 'write'` | `dump()` needs an open file object, not a path | `with open(p, "w", encoding="utf-8") as file: json.dump(data, file)` |
| `json.dumps({"tags": {"python"}})` | `TypeError: Object of type set is not JSON serializable` | JSON has no set type | convert first: `sorted(tags)` |
| `json.loads("{'city': 'Pune'}")` | `json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)` | JSON requires double quotes | write `{"city": "Pune"}`; produce JSON with `json.dumps()`, not by hand |
| `json.load(file)` on an empty file | `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` | the file has no content, often after a crash during writing | handle `json.JSONDecodeError` and fall back to a default value |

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

1. `"orders.csv"` is a relative path, so Python looks for it in the current working directory, which is the folder the terminal is in. From the repository root, that is the wrong folder. Build the path from the script's location: `Path(__file__).parent / "orders.csv"`.
2. `"w"` truncates the file, deleting all its content, and writes from the start. `"a"` keeps the existing content and writes at the end. Both create the file if it does not exist.
3. `22`. The value of `first["quantity"]` is the string `"2"`, and multiplying a string by 2 repeats it. To get `4`, convert it first: `int(first["quantity"]) * 2`.
4. `list`. JSON has no tuple type, so the tuple is stored as a JSON array, which loads back as a list: `[3, 4]`.
5. Without it, Python uses a default encoding that depends on the computer and the Python version: cp1252 on most Windows computers with Python 3.14 or older, and UTF-8 elsewhere. The same code could then corrupt text, or raise `UnicodeEncodeError` or `UnicodeDecodeError` on one computer and work on another. Passing `encoding="utf-8"` makes the behaviour identical everywhere.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
