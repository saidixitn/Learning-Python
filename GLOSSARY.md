# Glossary

Every technical term introduced in the course, in alphabetical order. The First taught column links to the lesson where the term is first explained.

| Term | Meaning | Example | First taught |
|---|---|---|---|
| **"Has-a" relationship** | The relationship that composition (Day 13) models: one object contains another | a cart has products | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **"Is-a" relationship** | The relationship that inheritance models: every instance of the subclass is also an instance of the base class | a card payment is a payment | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **`*args`** | A parameter that collects any number of extra positional arguments into a tuple | `def total(*prices):` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **1.5 x IQR rule** | The standard outlier rule: a value more than 1.5 x IQR below Q1 or above Q3 is an outlier | limits 33.5 and 93.5 | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **422 Unprocessable Entity** | The status code FastAPI returns when request data fails validation | a missing field | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **`__file__`** | A special variable that holds the path of the script that is currently running | `Path(__file__).parent` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`__init__.py`** | A file that marks a folder as a regular package; it runs when the package is first imported | `toolkit/__init__.py` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`__name__`** | A special variable that holds a module's name, or `"__main__"` when the file is run directly | `print(__name__)` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`__post_init__`** | A method that a dataclass calls automatically right after its generated `__init__`; used for validation | checking that an amount is positive | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **`__pycache__`** | A folder where Python stores compiled versions of imported modules so that they load faster next time | `__pycache__/pricing.cpython-313.pyc` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`__repr__`** | The special method that returns unambiguous text for developers; used by `repr()`, `!r` and when the object is inside a list or dict | `MetroCard(owner='Riya', balance=200)` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **`__str__`** | The special method that returns readable text for end users; used by `print()`, `str()` and f-strings | `Metro card of Riya (balance Rs. 200)` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Absolute path** | A path that starts at the root of a drive and identifies exactly one location | `C:\Users\Arjun\notes.txt` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Accessor** | A pandas attribute that gives a column extra methods for one kind of data, such as text (`.str`) or dates (`.dt`) | `.str`, `.dt` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Accumulator pattern** | A loop pattern in which a variable is initialised before the loop and updated on each iteration to build a result, such as a running total | `total += price` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Accuracy** | The fraction of predictions that are correct | 36 correct of 38 is `0.947` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Activate** | To switch the current terminal to a virtual environment's `python` and `pip` | `.venv\Scripts\Activate.ps1` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Activation function (ReLU)** | A function applied to a layer's outputs; ReLU replaces negative values with 0 | `np.maximum(outputs, 0)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Aggregation** | Reducing many values to one summary value | `arr.sum()`, `arr.mean()` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Aggregation function** | A function that reduces many values to one | `sum`, `mean`, `count` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Algorithm** | A precise sequence of steps that solves a problem | binary search | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Alias** | An alternative name given to a module or name with `as` | `import pandas as pd` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Aliasing** | Two or more names referring to the same mutable object, so a change made through one name is visible through the other | changing `b` also changes `a` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Alpha** | Transparency of a drawn element, from `0` (invisible) to `1` (solid) | `alpha=0.6` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Analysis question** | A specific question that the data can answer, written before the analysis starts | "Do students with internet access score higher, and by how much?" | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Annotation** | Text placed on a chart, often with an arrow, to point out a feature | `ax.annotate(...)` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **API** | Application Programming Interface: a way for one program to request data or services from another | a weather service | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **API key** | A secret string that identifies your account to an API | stored in `.env` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **API server** | A program that waits for HTTP requests and sends back responses, usually JSON | your prediction service | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Application object** | The `FastAPI` object on which every endpoint is registered | `app = FastAPI()` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **`apply()`** | A pandas method that calls a function on every value (or every row) and collects the results | `orders["rating"].apply(rating_label)` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **argsort** | A NumPy function that returns the indices that would sort an array | `scores.argsort()` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Argument** | A value you pass to a function inside the parentheses | `"Hi"` in `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Argument unpacking** | Using `*` or `**` in a call to spread a sequence or a dictionary into separate arguments | `area(*size)`, `area(**settings)` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Arithmetic operator** | An operator that performs a mathematical calculation | `+ - * / // % **` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Arrange-Act-Assert** | A test structure: prepare the inputs, call the code, check the result | three blocks in one test | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`asdict()`** | A function from the `dataclasses` module that converts a dataclass instance into a dictionary | `asdict(order)` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **ASGI server** | A program that receives network traffic and passes each request to a Python web application | Uvicorn | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **`assert` statement** | A statement that raises `AssertionError` if its condition is false | `assert total >= 0` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`AssertionError`** | The exception raised when an `assert` condition is false | `AssertionError: balance is negative` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Assignment** | Binding a name to a value using `=` | `age = 24` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Attribute** | A name stored on an object and accessed with a dot; it can hold data or a method | `upper` in `"hi".upper()` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Augmented assignment** | An operator that updates a variable using its current value | `score += 5` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Authentication** | Proving to a server who you are, usually with an API key or token | the `Authorization` header | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Auto-reload** | A development mode in which the server restarts automatically when you save a file | `--reload` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Automated test** | Code that runs other code and checks the result, without a person reading the output | `test_add_gst()` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Axes** | One plotting area inside a figure, with its own x-axis, y-axis, title and data | `ax` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Axes-level function** | A seaborn function that draws on one Matplotlib axes and returns it | `sns.histplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Axis** | A numbered dimension of an array; axis 0 runs down the rows, axis 1 runs across the columns | `marks[:, 0]` reads along axis 0 | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **`axis` argument** | Tells an aggregation which axis to collapse; that axis disappears from the result's shape | `sales.sum(axis=0)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Backend** | The part of Matplotlib that renders the chart to a window or a file | the default window backend | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Bar chart** | A chart that represents values for separate categories as bars whose lengths are proportional to the values | orders per weekday | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Bare `except`** | An `except` clause without an exception type; it catches everything, including `Ctrl + C` | `except:` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Base class** | A general class that more specific classes are built from; an `except` for a base class also catches all its subclasses | `Exception` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Base URL** | The common start shared by all endpoints of an API | `https://api.open-meteo.com/v1` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Baseline** | The simplest possible prediction, used as a minimum standard | always predict the average price | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Batch request** | One request that asks for data about many items at once instead of one request per item | three cities in one call | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Bearer token** | A secret sent in the header `Authorization: Bearer <token>`; whoever holds it is trusted | most AI model APIs | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Big O notation** | A way to describe how the time or memory a program needs grows as the input gets bigger, ignoring constant factors | O(n), O(n^2) | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Bin** | One range of values in a histogram | scores from 60 to 65 | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Binning** | Converting a numeric column into ranges (bins) so that it can be treated as categories | study hours into `0-5`, `5-10`, ... | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Bivariate analysis** | Analysing the relationship between two variables | study hours against final score | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Block** | A group of statements that belong together, marked by the same indentation | the lines under `if` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Boolean (`bool`)** | A type with exactly two values, `True` and `False` | `is_paid = True` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Boolean indexing** | Selecting the rows of a DataFrame with a Series of `True`/`False` values | `orders[orders["rating"] == 5]` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Boolean mask** | An array of `True`/`False` values used to select the elements where it is `True` | `arr[arr > 100]` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Bound method** | A method that has been looked up on an instance and is already attached to it, ready to be called | `card.recharge` (without parentheses) | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Box plot** | A chart that summarises a distribution with its median, quartiles and outliers | `sns.boxplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Branch** | One of the possible paths through an `if` statement | the `else` block | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **break** | A statement that exits the loop immediately | stop after finding a match | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Breakpoint** | A marked line where the debugger pauses the program | `breakpoint()` | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Broadcasting** | NumPy's rule for doing arithmetic on arrays of different but compatible shapes. The smaller array is stretched to match, without copying data | `(4, 3)` with `(3,)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Brute-force solution** | A straightforward solution that tries every possibility; correct but often slow | checking every pair with two loops | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Bug** | A mistake in a program that makes it crash or behave incorrectly | a missing `:` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Built-in function** | A function that is always available in Python without an import, such as `print()` or `len()` | `print`, `len` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Built-in scope** | The scope that holds the names Python provides automatically | `print`, `len`, `list` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Bytes** | A sequence of integers from 0 to 255; the form in which all data is stored on disk and sent over a network | `b'\xe2\x82\xb9'` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Cache** | A saved copy of a result, reused instead of repeating the same work | a saved forecast file | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Call stack** | The chain of function calls that are active at a given moment; a traceback prints it | `checkout()` called `order_total()` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Caller** | The code that calls a function and receives its return value | `size = area(4, 5)` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Capstone project** | A final project that combines the skills of a whole course into one piece of work | the Used Car Price Estimator | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **CapWords (PascalCase)** | The PEP 8 naming style for classes: each word starts with a capital letter, with no underscores | `MetroCard`, `BankAccount` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Catch** | To intercept an exception in an `except` clause, so that it does not crash the program | catching a `ValueError` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Categorical feature** | A feature whose values are categories rather than numbers | `city` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Caveat** | A stated limitation that tells the reader how far a finding can be trusted | "only 57 students have no internet access" | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Chained assignment** | Assigning through two indexing steps in a row, such as `df[mask]["col"] = x`; it never updates the original | use `df.loc[mask, "col"] = x` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Chained comparison** | Several comparisons written together, such as a range check | `18 <= age <= 60` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Channel** | One colour component of an image; RGB images have red, green and blue channels | `image[:, :, 0]` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Character encoding** | The rules that convert text characters into bytes and back | UTF-8, cp1252 | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Clarifying question** | A question you ask to remove ambiguity before you start solving a problem | "Can the list be empty?" | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Class** | A definition of a type of object: the data its instances hold and the methods they support. In machine learning (Day 25), one of the categories a model can predict | `class MetroCard:`; `"spam"` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Class attribute** | A variable defined directly in the class body; it is shared by all instances of the class | `MINIMUM_FARE = 10` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Class body** | The indented block under the `class` line, which contains the class's attributes and methods | the methods of `MetroCard` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Class imbalance** | A situation in which one class is much rarer than the other | 5 fraud cases in 100 payments | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Classification** | A supervised task in which the target is a category | predicting spam or not spam | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Classification report** | A table of precision, recall and F1 for every class | `classification_report()` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Clean-up action** | Code that releases a resource, such as a file or a network connection, whatever happens | closing a connection in `finally` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Cleaning log** | A written record of every cleaning step, the reason for it and the number of rows affected | "Removed 3 duplicate rows" | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Client** | The program that sends a request and waits for an answer | your Python script | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Closure** | A nested function that keeps access to variables of its enclosing function after that function has returned | `discount` remembers `percent` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Coefficient** | The learned weight of one feature; for one feature it is the slope of the line | `model.coef_` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Colormap** | A mapping from numbers to colours | `cmap="coolwarm"` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Colour palette** | The list of colours seaborn uses for groups | `palette="colorblind"` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **`ColumnTransformer`** | An object that applies different transformers to different columns | scale numbers, encode text | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Comment** | Text after `#` that Python ignores; written for human readers | `# total includes GST` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Commenting out** | Putting `#` in front of a line of code so that Python skips it | `# print(total)` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Commit** | A saved snapshot of the staged changes, with a message, an author and a date | `git commit -m "Add CSV export"` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Comparison operator** | An operator that compares two values and returns a Boolean | `==`, `!=`, `>`, `<=` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Composition** | Building an object from other objects that it stores as attributes; a "has-a" relationship | a `Cart` has `CartLine` objects | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Compound growth** | Growth in which each period's interest is added to the balance, so later interest is also earned on earlier interest | a monthly SIP | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Comprehension** | A compact expression that builds a new collection from an iterable | `[n * 2 for n in nums]` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Computed attribute** | A property whose value is calculated from other attributes each time it is read | `price_with_gst` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Concatenation** | Joining strings end to end with `+`; in NumPy (Day 19), joining arrays end to end | `"Hi " + name` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Condition** | An expression that Python evaluates as true or false to make a decision | `age >= 18` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Conditional expression** | A one-line expression that selects one of two values based on a condition | `"Adult" if age >= 18 else "Minor"` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Confidence interval** | A range that is likely to contain the true value of an estimate; seaborn shows 95% by default | the error bar on a bar plot | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Confounding variable** | A third variable that influences both variables being compared, and can create or hide a relationship between them | motivation affecting both study hours and score | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Confusion matrix** | A table that counts correct and incorrect predictions for each class | `[[5 1] [2 2]]` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Constant** | A global variable whose value is not meant to change; written in `UPPER_CASE` by convention | `GST_RATE = 0.18` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Constant time, O(1)** | Running time that does not depend on the input size | a dictionary lookup | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Context manager** | An object that can be used in a `with` statement because it knows how to set itself up and clean itself up | a file object | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Contiguous memory** | Storage in which elements sit side by side in one continuous block | how NumPy stores data | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **continue** | A statement that skips the rest of the current iteration and moves to the next | skip invalid items | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Convergence** | The point at which a training algorithm stops improving and settles on its answer | `ConvergenceWarning` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Conversion flag** | A marker after an expression in an f-string that changes how the value is converted to text | `!r` in `{value!r}` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Copy** | A new, separate object with the same contents | `a.copy()` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Copy-on-Write** | The pandas 3 rule that any selection behaves as an independent copy, so changing it never changes the original | changing a filtered subset | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Correlation coefficient** | A number from -1 to 1 that measures how strongly two variables move together | `np.corrcoef(x, y)[0, 1]` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Correlation matrix** | A table of the correlation coefficient for every pair of numeric columns | `df.corr()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Cosine similarity** | A measure from -1 to 1 of how closely two vectors point in the same direction | similar sentences score near 1 | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Count plot** | A bar chart of how many rows fall into each category | `sns.countplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **`Counter`** | A dictionary subclass in the `collections` module that counts hashable items | `Counter("banana")` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Counter pattern** | A loop pattern in which a variable starts at 0 and increases by 1 each time a condition is met | `count += 1` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Counting pattern** | Building a dict of counts with `counts[x] = counts.get(x, 0) + 1` | word frequencies | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Crash** | A program stopping because of an unhandled exception | any traceback | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Creation function** | A NumPy function that builds a new array from a description instead of from a list | `np.zeros(5)` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Cross-tabulation** | A table that counts the rows for every combination of two categorical columns | `pd.crosstab(gender, internet_access)` | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Cross-validation** | Evaluating a model several times on different parts of the training data and averaging the scores | 5-fold cross-validation | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **CSV** | Comma-Separated Values: a plain-text format for tables, with one row per line | `name,city` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`csv.DictReader`** | A reader that returns each CSV row as a dictionary keyed by the header names | `row["price"]` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`csv.DictWriter`** | A writer that writes dictionaries as CSV rows, in a fixed column order | `writer.writerow(record)` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Cumulative sum** | A running total: each element is the sum of all elements up to and including it | `[1, 2, 3]` gives `[1, 3, 6]` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Current working directory** | The folder the terminal is in when you run a program; relative paths start from here | `Path.cwd()` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Custom exception** | An exception class you define for errors specific to your program | `class InsufficientFundsError(Exception):` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Dashboard** | Several related charts arranged in one figure so that a reader can answer several questions at once | a 2 by 2 class overview | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Data cleaning** | Finding and fixing problems in raw data: missing values, duplicates, inconsistent text and wrong types | 24 city spellings reduced to 5 | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Data dictionary** | A table that describes every column of a dataset: name, type and meaning | `price_lakh`: number, listed price in lakh rupees | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Data leakage** | Information from the test set, or from the future, reaching the model during training | fitting a scaler on all the data | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Data pipeline** | A fixed sequence of processing steps that turns raw data into clean, usable data | load, clean, check, save | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Data quality check** | A systematic test of a dataset for missing, duplicated, invalid or inconsistent values | `students.isna().sum()` | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Data type** | The kind of value an object is; it decides what you can do with the value | `int`, `str` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Data visualisation** | Representing data as a picture so that patterns are easier to see | a chart of sales per month | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Dataclass** | A class marked with `@dataclass`. Python writes its `__init__`, `__repr__` and `__eq__` for you from the listed fields | `@dataclass class Order:` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **DataFrame** | A two-dimensional labelled table; each column is a Series | the whole orders table | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **`datetime64`** | The pandas dtype for dates and times | `pd.to_datetime(orders["order_date"])` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Debugger** | A tool that pauses a running program so you can inspect variables and run it line by line | `pdb` | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Debugging** | The process of finding the cause of a bug and fixing it | reading a traceback, then fixing the line it points to | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Decision threshold** | The probability above which a sample is predicted positive; 0.5 by default | `proba >= 0.2` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Decision tree** | A model that predicts by asking a sequence of yes or no questions about the features | `DecisionTreeRegressor()` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Decorator** | A function that takes a function and returns a new function with added behaviour | `@timer` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Decorator factory** | A function that takes arguments and returns a decorator | `@retry(attempts=3)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Deep copy** | A fully independent copy, including all nested objects | `copy.deepcopy(orders)` | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **`def`** | The keyword that starts a function definition | `def total(prices):` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Default parameter value** | A value that a parameter uses when the caller does not pass an argument for it | `def greet(name="guest"):` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Default value** | A fallback value returned when a key is missing | `contact.get("email", "none")` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **`default_factory`** | A function that a dataclass calls to create a fresh default value for each new instance | `field(default_factory=list)` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Delimiter** | The character that separates fields in a row | `,` in a CSV file | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Density** | A y-axis scale for a histogram in which the total area of the bars is 1, so groups of different sizes can be compared | `stat="density"` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Dependency** | A package that your project needs in order to run | pandas in a data project | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Derived column** | A new column calculated from existing columns | `value_per_item` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Deserialisation** | Rebuilding a Python object from stored text or bytes | `json.load(file)` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Dict comprehension** | A comprehension in curly braces with `key: value` that builds a dictionary | `{name: len(name) for name in names}` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Dictionary (`dict`)** | A mutable collection that stores values under keys | `{"name": "Riya", "age": 24}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Difference (`-`)** | Items in the first set that are not in the second | `a - b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Dimension** | One direction along which an array extends; `ndim` gives the number of dimensions | a table has 2 | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Dispatch table** | A dictionary that maps keys to functions, used instead of a long `if`/`elif` chain | `operations["+"](2, 3)` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Distribution** | How the values of a variable are spread: where they cluster, how wide they range | most scores lie between 50 and 75 | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Docstring** | A string literal written as the first statement of a function body, describing what the function does | `"""Return the area of a rectangle."""` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Dot notation** | The syntax `object.name`, which accesses an attribute of an object; `object.method()` calls a method | `email.strip()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Dot product** | The sum of the products of matching elements of two vectors | `np.dot([1, 2], [3, 4])` is `11` (1 x 3 + 2 x 4) | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **DPI** | Dots per inch; the resolution of a saved image | `dpi=150` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **DRY principle** | "Don't Repeat Yourself": each piece of logic should be written in exactly one place | one `price_with_gst()` instead of three copies | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **`.dt` accessor** | A pandas accessor that gives a date column methods for its parts, such as month and weekday | `orders["order_date"].dt.month` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **dtype** | The data type shared by every element of an array | `int64`, `float64`, `bool` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Duck typing** | Python's approach of caring about what an object can do (its methods) rather than what class it is | any object with `total()` works | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **`DummyRegressor`** | A scikit-learn model that ignores the features and predicts a constant, such as the mean | `DummyRegressor()` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Duplicate row** | A row that is identical to another row in every column | the same order exported twice | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **EAFP** | "Easier to Ask Forgiveness than Permission": attempt the operation and handle the exception if it fails | `try: prices[item]` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Early return** | A `return` placed before the end of the body, which exits as soon as the result is known | `if total >= 499: return 0` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Edge case** | An input at the limit of what a function accepts | `0`, an empty list, exactly `100` percent | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Element (item)** | One value stored in a sequence, such as a list | `45` in `[87, 45, 92]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Element-wise operation** | An operation applied separately to each element, or to each matching pair of elements | `a + b` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **`elif`** | Short for "else if"; checks another condition when the previous ones were false | `elif temp >= 30:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`else`** | The branch that runs when no earlier condition was true | `else:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`else` clause** | A block of a `try` statement that runs only if the `try` block raised no exception | `else: print("Saved.")` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Embedding** | A vector of numbers that represents the meaning of a word, sentence or image | 768 floats per sentence | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Encapsulation** | Keeping an object's data together with the rules that protect it, so that other code changes the data only through the object's methods | the balance changes only through `recharge()` and `tap()` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Enclosing scope** | The scope of an outer function, as seen from a function nested inside it | `outer()`'s variables, seen from `inner()` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Endpoint** | One specific URL of an API that performs one job | the forecast endpoint | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Ensemble** | A model that combines the predictions of several models | a random forest | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Entry point** | The file you run to start a program | `main.py` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **enumerate()** | A built-in function that returns each item of an iterable together with its index | `enumerate(playlist, start=1)` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **`.env` file** | A local text file of `NAME=value` lines that holds environment variables such as API keys; never committed | `WEATHER_API_KEY=abc123` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Environment variable** | A named text value set outside the program, by the operating system or the terminal, that the program can read | `os.getenv("API_KEY")` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`EOFError`** | The exception `input()` raises when the input ends, for example after `Ctrl + D` (macOS) or `Ctrl + Z` then `Enter` (Windows) | closing the input of a menu program | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Equality operator (`==`)** | The comparison operator that tests whether two values are equal; a single `=` is assignment, not comparison | `age == 20` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Error (residual)** | The difference between the actual value and the predicted value | `actual - predicted` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Error bar** | A line on a bar or point that shows the uncertainty of the estimate | the black line on a bar | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Error message** | The text after the error type that describes the specific problem | `list index out of range` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Error type** | The name of the exception class, which tells you the category of the problem | `TypeError` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Escape sequence** | A backslash followed by a character, which together stand for one special character | `\n`, `\t`, `\\` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Estimator** | In seaborn, the function that turns each group into one number (the mean by default). In scikit-learn (Day 25), any object that learns from data with `fit()` | `estimator="median"`; `LinearRegression()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **`except` clause** | A block that runs when the `try` block raises an exception of the type it names | `except ValueError:` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exception** | An error that occurs while the program is running; unless the program handles it, the program stops | `ValueError` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Exception chaining** | Raising a new exception inside an `except` clause and linking it to the original cause | `raise ConfigError("...") from error` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exception handler** | The code inside an `except` clause | `print("Enter a number.")` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exception handling** | Detecting an exception while the program runs and responding to it instead of crashing | `try: ... except ValueError: ...` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exception hierarchy** | The tree of exception classes, in which a general class includes more specific ones | `LookupError` includes `KeyError` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exception object** | The object that describes one error, including its message; `as` gives it a name | `except ValueError as error:` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Exclusive stop** | A stop value that is not included in the result, as in slicing and `range()` | `range(5)` ends at 4 | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Execution policy** | A PowerShell security setting that decides whether script files are allowed to run | `RemoteSigned` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Exhausted** | Describes an iterator that has produced all its items; it produces nothing more | a `map` object after one loop | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Exploratory data analysis (EDA)** | Examining a dataset with summaries and charts to understand its structure, quality and patterns before modelling | checking missing values, then plotting each column | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Exponentiation (`**`)** | Raising a number to a power | `2 ** 3` is `8` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Expression** | A piece of code that Python evaluates (works out) to produce a value | `3 + 4` evaluates to `7` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **f-string** | A string prefixed with `f` that can embed expressions inside `{ }` | `f"Hi {name}"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **F1 score** | A single score that balances precision and recall; high only when both are high | `0.571` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Facet** | One of several small charts that show the same plot for different subsets of the data | one histogram per gender | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **False negative (FN)** | A positive sample wrongly predicted as negative | a sick patient missed | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **False positive (FP)** | A negative sample wrongly predicted as positive | a healthy patient flagged as sick | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Falsy** | A value that Python treats as false in a condition | `""`, `0`, `None` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Fancy indexing** | Selecting elements with a list or array of index positions | `arr[[0, 2, 4]]` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **FastAPI** | A Python web framework for building APIs, based on type hints | `app = FastAPI()` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Feature** | An input column the model uses to make a prediction | `area_sqft` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Feature engineering** | Creating new input columns from existing ones so the model can learn a pattern more easily | `car_age` from `model_year` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Feature matrix (`X`)** | A two-dimensional table of features, one row per sample | `houses[["area_sqft"]]` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Feature scaling** | Converting numeric features to a similar range so that no feature dominates because of its unit | area and smoothness on one scale | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Field** | One value in a CSV row; in a dataclass (Day 14), one attribute declared with a name and a type hint | `Riya`; `amount: float` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Field constraint** | A rule on a single field, declared with `Field()` | `Field(gt=0, le=30)` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Figure** | The whole image or window; it contains one or more axes | `fig` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Figure-level function** | A seaborn function that creates its own whole figure, possibly with several axes | `sns.displot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **File** | A named collection of data stored on a disk | `orders.csv` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **File mode** | A short string that tells `open()` whether to read, write, append or create | `"r"`, `"w"`, `"a"`, `"x"` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **File object** | The object returned by `open()`, used to read from or write to a file | `file` in `with open(path, encoding="utf-8") as file:` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Filter pattern** | Building a new list that contains only the elements that meet a condition | prices under Rs. 1000 | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **`filter()`** | A built-in function that keeps only the items for which a function returns a truthy value | `filter(is_valid, emails)` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **`finally` clause** | A block of a `try` statement that always runs, whether or not an exception occurred | `finally: print("Closed.")` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Finding** | A short, specific statement about the data, supported by a number | "Students without internet access score 6 points lower on average." | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **First-class function** | A function treated as an ordinary object: stored in variables and collections, passed and returned | `operations = {"+": add}` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Fitted attribute** | An attribute that exists only after training; its name ends in an underscore | `coef_`, `intercept_` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Fixture** | A function marked `@pytest.fixture` that prepares data or resources for tests | `sample_cart` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Flatten** | Turning a multi-dimensional array into a 1-D array | `grid.ravel()` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Float (`float`)** | A number with a decimal point (a floating-point number) | `99.5`, `3.0` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Floating-point precision** | The small rounding error that occurs because computers store decimals in binary | `0.1 + 0.2` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Floor division (`//`)** | Division that rounds the result down to the nearest whole number | `7 // 2` is `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Fold** | One of the equal parts the data is divided into for cross-validation | 80 of 400 rows | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **for loop** | A loop that runs its body once for each item of an iterable | `for ch in "abc":` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **for-else** | An `else` block after a loop that runs only if the loop ended without `break` | "not found" message | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Format specifier** | Instructions after `:` inside an f-string's braces that control how a value is displayed | `{price:.2f}` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Format width specifier** | A number after `:` in an f-string that sets the minimum width of the output | `{x:3}`, `{x:>9,}` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Frozen dataclass** | A dataclass whose fields cannot be changed after creation, written `@dataclass(frozen=True)` | a version number | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Function** | A named, reusable block of code that performs a task | `print` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Function body** | The indented block of statements that runs each time the function is called | the lines under `def` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Function call** | Running a function by writing its name followed by parentheses | `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Function definition** | A statement that creates a function and binds it to a name | `def greet(name): ...` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Function signature** | The function's name together with its parameter list; it shows how the function must be called | `area(width, height)` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **`functools.wraps`** | A decorator that copies the original function's name and docstring onto the wrapper | `@wraps(function)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **`FutureWarning`** | A warning that a feature you use will change or be removed in a future version | passing `palette` without `hue` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Generalisation** | A model's ability to perform well on data it has not seen | good results on the test set | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Generator expression** | A comprehension in parentheses that produces its values one at a time (a generator) instead of building a whole list | `(n * n for n in nums)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Generator function** | A function that contains `yield`; calling it returns a generator object | `def countdown(n): yield n` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Generator object** | The iterator returned by calling a generator function | `countdown(3)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Getter** | The property method that runs when the attribute is read | `@property def price(self):` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Git** | The most widely used version control system | `git commit` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`.gitignore`** | A file that lists patterns of files and folders that Git should not track | `.venv/`, `.env` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`global` statement** | A statement that makes a name inside a function refer to the global variable | `global counter` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Global variable** | A variable assigned at the top level of a script, outside every function | `balance = 500` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Group-by aggregation** | Combining records that share a category into one total per category | spending per category | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **`groupby()`** | A pandas method that splits rows into groups that share a value, so that each group can be summarised | `orders.groupby("city")` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Guard clause** | A check at the start of a function that raises or returns immediately when the input is invalid | `if amount <= 0: raise ValueError(...)` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Hash map pattern** | Storing items in a dictionary or set so that later lookups are fast (O(1) on average) instead of searching a list | Two Sum with a dict | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Hashable** | Has a fixed hash value, so it can be a dictionary key or a set item. Strings, numbers and tuples of these are hashable; lists are not | `"pune"`, `42`, `(1, 2)` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Header** | A `Name: value` line of extra information attached to a request or response | `Content-Type: application/json` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Header row** | The first row of a CSV file, which contains the column names | `order_id,customer,item` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Health check endpoint** | A simple, fast endpoint that monitoring tools call to confirm a service is running | `GET /health` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Heatmap** | A grid of coloured cells in which the colour represents the value | correlation heatmap | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Higher-order function** | A function that takes another function as an argument or returns one | `sorted(..., key=...)`, `map()` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Histogram** | A chart whose bars show how many values fall into each range (bin) of a numeric column | spread of exam scores | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Homogeneous** | Made of elements that all have the same type | every element is a `float64` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Host** | The name of the server in a URL | `api.open-meteo.com` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **HTTP** | HyperText Transfer Protocol: the set of rules clients and servers use to exchange requests and responses | every web page and API call | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **HTTP method** | The verb of a request, stating what the client wants to do | `GET`, `POST`, `DELETE` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **`HTTPException`** | A FastAPI exception that stops the request and sends an error status code and message | `HTTPException(404, ...)` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **HTTPS** | HTTP over an encrypted connection, so no one in between can read or change the data | `https://...` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Hue** | The parameter that maps a column to colour | `hue="internet_access"` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Hyperparameter** | A setting you choose before training, as opposed to a value the model learns | `max_depth=3` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Identifier** | The name given to a variable, function, class or other object in code | `total_price` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Identity** | Whether two names refer to the very same object in memory; tested with the `is` operator | `card_a is card_b` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Identity operator (`is`)** | An operator that tests whether two names refer to the same object | `if cart is None:` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **`if` statement** | A statement that runs a block only when its condition is true | `if age >= 18:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`iloc`** | The pandas indexer that selects rows and columns by integer position | `orders.iloc[0, 2]` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Immutable** | Cannot be changed after it is created; strings are immutable | `name.upper()` returns a new string | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`import` statement** | A statement that loads a module (running its code once per program) and binds a name to the module or to names inside it | `import math` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Imputation** | Replacing missing or invalid values with estimated ones, such as the mean | fill `-999.0` with the average | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **In-place operation** | An operation that changes the original object instead of creating a new one | `scores.sort()` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Indentation** | Spaces at the start of a line; in Python they define which block a line belongs to | 4 spaces | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Index** | The position number of an element in a sequence; in pandas (Day 20), the row labels of a Series or DataFrame | in `scores[2]`, the index is `2` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **IndexError** | The exception raised when an index is outside the valid range | `scores[10]` on a 4-element list | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Inference** | Using a trained model to make a prediction on new data | `model.predict(row)` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Infinite loop** | A loop whose condition never becomes `False`, so it never ends | `while True:` with no `break` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Inheritance** | A mechanism by which a new class receives all the attributes and methods of an existing class | `class CardPayment(Payment):` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Initialiser (`__init__`)** | The special method Python calls automatically right after a new instance is created, to give it its starting attributes | `def __init__(self, owner):` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Inner join** | A merge that keeps only rows whose key appears in both tables | `how="inner"` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Input validation** | Checking that data meets the program's rules before using it | an age between 0 and 120 | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **`input()`** | A built-in function that pauses the program, reads a line typed by the user and returns it as a string | `input("Name: ")` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Insertion order** | The order in which pairs were added; dictionaries preserve it | `"name"` stays first | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Instance** | An object created from a particular class | `card` is an instance of `MetroCard` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Instance attribute** | A variable stored on one particular instance; each instance has its own copy | `self.balance = 200` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Instance method** | A function defined inside a class that works on one instance; called with dot notation | `card.recharge(500)` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Instantiation** | Creating an instance by calling the class as if it were a function | `MetroCard("Riya", 200)` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Integer (`int`)** | A whole number, positive, negative or zero | `42`, `-7` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Integer overflow** | A result too large for the dtype, which wraps around to a wrong value | `uint8` 250 + 10 gives `4` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Intercept** | The value the line predicts when every feature is zero | `model.intercept_` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Interpreter** | The program that reads Python source code, compiles it to bytecode and executes it | the `python` command | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Interquartile range (IQR)** | The distance from Q1 to Q3; the range of the middle 50% of the values | 71 - 56 = 15 | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Intersection (`&`)** | Items present in both sets | `a & b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Invariant** | A rule about an object's state that must always hold true | "the balance is never negative" | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **`isinstance()`** | A built-in function that checks whether an object is an instance of a given class | `isinstance(card, MetroCard)` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **`isna()`** | A pandas method that returns `True` wherever a value is missing | `orders["rating"].isna()` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **`issubclass()`** | A built-in function that checks whether one class inherits from another | `issubclass(KeyError, LookupError)` is `True` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **`iter()`** | A built-in function that returns an iterator for an iterable | `iter(payments)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Iterable** | An object that can return its items one at a time, such as a list, string or file; a `for` loop works on any iterable | a string, a `range`, a list | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Iterate** | To process the items of an iterable one at a time | iterate over a string | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Iteration** | One single pass through the loop body | the third time the body runs | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Iterator** | An object that produces the items of a sequence one at a time and remembers its position | `iter([1, 2, 3])` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Iterator protocol** | The two methods that make an object an iterator: `__iter__()` and `__next__()` | a `Countdown` class | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **`itertools`** | A standard-library module of fast tools for working with iterators | `itertools.batched` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Join key** | The column whose values are matched in a merge | `restaurant_id` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **JSON** | JavaScript Object Notation: a text format for exchanging data; its objects map to Python dicts | `{"city": "Pune"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **JSON Lines** | A format with one complete JSON object per line, common for AI datasets and logs | `training.jsonl` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Kernel density estimate (KDE)** | A smooth curve that estimates the shape of a distribution | `kde=True` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Key** | The name used to find a value; must be unique and hashable | `"age"` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Key function** | A function that tells `sorted()` or `sort()` what value to sort by | `key=len` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Key-value pair** | One entry in a dictionary: a key and the value stored under it | `"age": 24` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **KeyboardInterrupt** | The exception raised when you press `Ctrl + C` to stop a running program | stopping a stuck loop | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`KeyError`** | The exception raised when a lookup uses a key that does not exist | `contact["email"]` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Keyword** | A word reserved by Python for its own syntax; cannot be used as a name | `if`, `for`, `class` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Keyword argument** | An argument passed with a name | `sep="-"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Keyword-only parameter** | A parameter placed after `*` or `*args`; it can be passed only by keyword | `to` in `def transfer(amount, *, to):` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **`**kwargs`** | A parameter that collects any number of extra keyword arguments into a dictionary | `def profile(name, **details):` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Label** | The name of a row or column, used to select it; in machine learning (Day 25), the correct answer attached to one example | `"city"`, `100001` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **lambda** | The keyword that starts a lambda expression: a short, unnamed function written in one expression | `lambda player: player[1]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Lambda expression** | A short, unnamed function written in one expression, starting with the keyword `lambda` | `lambda player: player[1]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Lazy evaluation** | Producing values only when they are requested, instead of all at once | a `map` object computes nothing until it is iterated | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **LBYL** | "Look Before You Leap": check that an operation can succeed before attempting it | `if item in prices:` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Left join** | A merge that keeps every row of the left table, filling `NaN` where there is no match | `how="left"` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **LEGB rule** | The order in which Python searches for a name: Local, Enclosing, Global, Built-in | inside a function, `len` is found last, in the built-in scope | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Legend** | The box that explains which colour or style belongs to which series | `ax.legend()` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **`len()`** | A built-in function that returns the number of items in a value; for a string, the number of characters | `len("chai")` is `4` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Line chart** | A chart of points joined by lines, used for values that change over an ordered sequence such as time | loss per epoch | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Linear regression** | A regression model that fits a straight-line relationship between features and target | `LinearRegression()` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Linear time, O(n)** | Running time proportional to the input size | one loop over a list | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **List** | An ordered, mutable collection of values, written in square brackets | `[87, 45, 92]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **List comprehension** | A comprehension in square brackets that builds a list | `[p for p in prices if p < 500]` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Literal** | A value written directly in the code | `"Hello"`, `250` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`Literal` type** | A type hint that allows only specific listed values | `Literal["Manual", "Automatic"]` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Load-or-default pattern** | Trying to load saved data and falling back to a default value if the file is missing or damaged | return `[]` on `FileNotFoundError` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`loc`** | The pandas indexer that selects rows and columns by label | `orders_by_id.loc[100004, "city"]` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Local variable** | A variable assigned inside a function (parameters included); it exists only while that call runs | `total` inside `cart_total()` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Localhost** | The name for your own computer on the network; its address is `127.0.0.1` | `http://127.0.0.1:8000` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Logarithmic time, O(log n)** | Running time that grows by one step each time the input doubles | binary search | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Logic error** | A bug that produces a wrong result without raising any exception | an average computed inside the loop | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Logical operator** | An operator that combines or inverts Boolean values: `and`, `or`, `not` | `a and b` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Logistic regression** | A classification model that predicts the probability of each class | `LogisticRegression()` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Long-form data** | A table with one row per observation and one column per variable; also called tidy data | one row per student | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Lookup** | Retrieving a value by its key with square brackets | `contact["name"]` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Loop** | A statement that runs a block of code repeatedly | `for`, `while` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop body** | The indented block that runs on each iteration | the lines under `for ...:` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop condition** | The Boolean expression a `while` loop checks before every iteration | `count <= 3` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Loop variable** | The name that receives the current item on each iteration | `ch` in `for ch in "abc":` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Machine learning (ML)** | Building programs that learn patterns from examples instead of following hand-written rules | a price estimator trained on past sales | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Main guard** | The block `if __name__ == "__main__":`, whose code runs only when the file is run directly, not when it is imported | quick tests at the end of a module | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`main()` function** | A function that holds the top-level flow of a program and is called once, at the end of the script | `main()` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **`map()`** | A built-in function that applies a function to every item of an iterable | `map(int, ["1", "2"])` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Marker** | The symbol drawn at each data point | `marker="o"` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **`match` statement** | A statement that compares one value against a series of patterns | `match day:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Matplotlib** | The standard plotting library for Python; seaborn and pandas plotting are built on it | `import matplotlib.pyplot as plt` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Matrix multiplication** | Combining two matrices so that each result element is the dot product of a row and a column | `A @ B` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Mean absolute error (MAE)** | The average size of the errors, ignoring their sign | `36.0` lakh | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Mean squared error (MSE)** | The average of the squared errors; large errors count much more than small ones | `437.5` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Median** | The middle value when the data is sorted; a few extreme values barely change it | median salary | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Membership operator (`in`)** | An operator that checks whether one value is contained in another | `"@" in email` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Membership test** | Checking whether an item is present with `in`; on a dict it checks keys | `"chai" in prices` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Memoization** | Caching a function's results so that a repeated call with the same arguments returns the saved result | `@functools.cache` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Memory** | The fast, temporary storage (RAM) in which a running program keeps its variables; it is cleared when the program ends | the list `tasks` while the program runs | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Merge (join)** | Combining two DataFrames by matching values in a shared column | orders + restaurant names | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Method** | A function defined in a class and called on an instance of that class with dot notation, such as `name.upper()` | `name.upper()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Method chaining** | Calling several methods one after another in one expression | `email.strip().lower()` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Method overriding** | Defining a method in a subclass with the same name as a method in the base class, so that the subclass version is used | `fee()` in `CardPayment` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Method resolution order (MRO)** | The order in which Python searches a class and its base classes for an attribute | `CardPayment`, `Payment`, `object` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Metric** | A number that measures how good a model's predictions are | MAE, accuracy | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Min-max normalisation** | Rescaling values to the range 0 to 1 | `(x - x.min()) / (x.max() - x.min())` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Minimal reproducible example** | The smallest piece of code that still shows the bug | three lines instead of three hundred | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Model** | The object that holds the learned pattern and produces predictions | `LinearRegression()` after training | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Model artifact** | The saved file of a trained model and the information needed to use it | `car_price_model.joblib` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Model serving** | Making a trained model available to other programs, usually through an API | `POST /predict` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Module** | A Python file whose functions, classes and variables can be used by other code | `math`, `pricing.py` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Modulo (`%`)** | The operator that gives the remainder of a division | `7 % 2` is `1` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Multivariate analysis** | Analysing three or more variables together | score by study band and internet access | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Mutable** | Can be changed after it is created | lists | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Mutable default argument** | A list, dict or set used as a default value. It is created once and shared by every call, so use `None` as the default instead | `def add(item, cart=[]):` (avoid) | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Named aggregation** | Naming each output column of `agg()` as `name=("column", "function")` | `revenue=("order_value", "sum")` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Namespace** | A mapping from names to objects, such as the global names of a module or the local names of a function call; separate namespaces let the same name exist in different modules without conflict | `math.pi` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`NaN`** | "Not a Number": the marker pandas uses for a missing value | an order with no rating | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **ndarray** | NumPy's array type: an N-dimensional grid of elements that all share one data type | `np.array([1, 2, 3])` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Negative class** | The other class, usually coded as 0 | normal payment, healthy | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Negative index** | An index counted from the end; `-1` is the last element | `scores[-1]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Nested data structure** | A collection that contains other collections | a list of dicts | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Nested function** | A function defined inside another function | `def inner():` inside `def outer():` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Nested `if`** | An `if` statement placed inside the block of another `if` statement | an `if` inside an `if` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Nested list** | A list whose elements are themselves lists | `[["Riya", 91], ["Arjun", 78]]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Nested loop** | A loop placed inside the body of another loop | rows and columns of a table | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Newline character** | The escape sequence `\n`, which marks the end of a line of text | `"Line 1\nLine 2"` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`next()`** | A built-in function that returns the next item from an iterator | `next(iterator)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Non-null count** | The number of values in a column that are not missing | `441 non-null` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Non-public attribute** | An attribute whose name begins with one underscore, meaning "internal: do not use it from outside the class" | `self._balance` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **`None`** | A special value that represents "no value" or "nothing yet" | `result = None` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`nonlocal` statement** | A statement that makes a name inside a nested function refer to the enclosing function's variable | `nonlocal valid` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **`NotImplemented`** | A special value that a comparison or arithmetic method returns to say "I do not support this other type" | `return NotImplemented` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **`NotImplementedError`** | The exception a base-class method raises to say "every subclass must provide its own version of this method" | `raise NotImplementedError` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Nullable integer (`Int64`)** | An integer dtype that can hold missing values, shown as `<NA>` | `orders["rating"].astype("Int64")` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **NumPy** | The core Python library for fast numerical computing with arrays | `import numpy as np` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Object** | A value in memory that has a type, an identity and data. In Python, every value is an object, including numbers, functions and modules | `"Pune"`, `[1, 2]`, `card` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Object-oriented interface** | The Matplotlib style of creating `fig` and `ax` objects and calling methods on them, rather than calling `plt` functions | `ax.plot(x, y)` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Object-oriented programming (OOP)** | A way of organising code around objects, each of which combines data and the behaviour that works on that data | a `MetroCard` class with a `recharge()` method | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Off-by-one error** | A bug in which a loop or index goes one step too far or stops one step too early | `range(1, len(x))` that skips index 0 | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **One-hot encoding** | Converting one categorical column into several 0/1 columns, one per category | `city_Pune` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **OpenAPI** | A standard, machine-readable description of an API's endpoints and data | `/openapi.json` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Operand** | A value that an operator acts on | in `7 + 3`, `7` and `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Operator** | A symbol that performs an operation on values | `+`, `*`, `//` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Operator overloading** | Defining special methods so that operators such as `+` or `<` work with your own objects | `__add__`, `__lt__` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Operator precedence** | The rules that decide which operator is evaluated first | `*` before `+` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Outlier** | A value far away from most of the data | one salary of Rs. 85 lakh | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Overfitting** | Fitting the training data, including its noise, so closely that the model performs badly on new data | train R2 1.000, test R2 -0.856 | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Package** | A folder that contains modules and an `__init__.py` file, imported with dotted names | `toolkit.money` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Packing** | Grouping several values into one tuple | `point = 3, 4` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Pair plot** | A grid of charts showing every pairwise relationship between several columns | `sns.pairplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Palindrome** | A word that reads the same forwards and backwards | `"racecar"` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **pandas** | A Python library for loading, cleaning and analysing tabular data | `import pandas as pd` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Parameter** | A name in the function definition that receives a value when the function is called | `width` in `def area(width, height):` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Parametrize** | Running one test function several times with different inputs | `@pytest.mark.parametrize(...)` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Parse** | To read text in a format such as JSON and build the matching Python objects | `json.loads(raw)` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Parsing** | The stage in which Python reads the whole file and checks its grammar before running anything | a `SyntaxError` is found while parsing | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **`pass`** | A statement that does nothing; used as a placeholder where Python requires a block | `def send_report(): pass` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Path** | The location of a file or folder, written as folder names separated by slashes. In a URL (Day 15), the part after the host | `sample-files/orders.csv`, `/v1/forecast` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **`Path` object** | An object that represents a file system path and provides attributes and methods for it | `Path("data") / "orders.csv"` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Path operation function** | The Python function FastAPI calls when a request arrives at an endpoint | `def predict(...)` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Path parameter** | A variable part of the URL path, written in curly braces in the route | `/orders/{order_id}` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **`pathlib`** | The standard module for working with file system paths as objects | `from pathlib import Path` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Pattern** | The value or shape written after `case` that the subject is compared with | `case "sat" \| "sun":` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`pdb`** | The Python debugger, part of the standard library | `(Pdb) p total` | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **PEP 8** | The official style guide for Python code: how to name things, indent and lay out code | `total_price`, not `TotalPrice` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Percent-encoding** | Replacing characters that are not allowed in a URL with `%` and a code | a comma becomes `%2C` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Percentile** | The value below which a given percentage of the data falls | 90th percentile delivery time | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Permutation** | A rearrangement of items into a new order | `rng.permutation(5)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Persistence** | Keeping data after a program ends by storing it outside memory, usually in a file or database | a to-do list saved to `todo.txt` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **pip** | The standard tool that downloads and installs packages from PyPI | `python -m pip install requests` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Pipeline** | A chain of steps where each step's output is the next step's input. In scikit-learn (Day 26), an object that joins preprocessing and a model into one | read, parse, filter, count | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Pivot table** | A summary table with one variable's values as rows, another's as columns, and an aggregate in each cell | cities by payment method | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Pixel** | One point of an image, stored as one number (grayscale) or three numbers (colour) | `image[10, 20]` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Polymorphism** | The ability of one piece of code to work with objects of different classes through a shared method name | `payment.total()` on any payment | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Port** | A numbered channel on a computer; each running server listens on one port | `8000` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Portfolio project** | A public project that demonstrates your skills to employers | a GitHub repository with a README | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Positional argument** | An argument that is matched to a parameter by its position in the call | `4` and `5` in `area(4, 5)` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Positional-only parameter** | A parameter placed before `/`; it can be passed only by position | `n` in `def square(n, /):` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Positive class** | The class you are trying to detect, usually coded as 1 | fraud, disease, spam | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Precision** | Of all the samples predicted positive, the fraction that really are positive | TP / (TP + FP) | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Predicted probability** | The model's estimated chance that a sample belongs to each class | `predict_proba()` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Prediction** | The output a trained model produces for new input | `model.predict(new_houses)` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Print debugging** | Adding temporary `print()` calls to inspect variable values while the program runs | `print(f"DEBUG: {total!r}")` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Problem statement** | One or two sentences that state who needs what, from which inputs, and how success is measured | "Suggest a fair price from 8 car details, within Rs. 80,000 on average" | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Program** | A sequence of instructions that a computer executes in a defined order | a `.py` file | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Project layout** | The standard arrangement of folders and files in a project | `src/`, `tests/`, `README.md` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Project root** | The top folder of a project, from which every command is run | `used-car-price-estimator/` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Prompt** | The text that `input()` displays to tell the user what to type | `"What is your name? "` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Propagation** | The movement of an unhandled exception from the function that raised it up through its callers | a `ValueError` passing from `parse_quantity()` to `checkout()` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Property** | A method that is accessed like an attribute, without parentheses, so that reading or assigning a value can run code | `card.balance` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Pseudo-random** | Produced by a fixed algorithm, so the numbers look random but can be repeated exactly | every `rng` method | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Pure function** | A function whose result depends only on its arguments and which has no side effects | `def square(n): return n * n` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Push** | To upload your local commits to the remote | `git push` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Pydantic** | A library that validates data against classes declared with type hints | `class Order(BaseModel)` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Pydantic model** | A class that inherits from `BaseModel` and describes the shape and types of some data | `IrisFeatures` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **PyPI** | The Python Package Index: the official online repository of third-party packages | pypi.org | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`pyplot`** | The Matplotlib module that creates figures and provides plotting functions | `plt.subplots()` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Pyplot interface** | Calling `plt` functions that act on the "current" axes | `plt.plot(x, y)` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **pytest** | The most widely used Python test framework: it finds tests, runs them and reports the results | `python -m pytest` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`pytest.approx`** | A helper that compares floats with a small tolerance | `0.1 + 0.2 == pytest.approx(0.3)` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`pytest.raises`** | A context manager that passes only if the code inside it raises the given exception | `with pytest.raises(ValueError):` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`python-dotenv`** | A third-party package that loads the variables in a `.env` file into the environment | `load_dotenv()` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Quadratic time, O(n^2)** | Running time proportional to the square of the input size | two nested loops over a list | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Quartile** | One of the three values that split sorted data into four equal parts (25%, 50%, 75%) | the 50% quartile is the median | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Query parameter** | One `name=value` pair in the query string | `latitude=18.52` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Query string** | The part of a URL after `?`, made of `name=value` pairs joined by `&` | `?latitude=18.52&longitude=73.86` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **R2 score** | The share of the variation in the target that the model explains; 1 is perfect, 0 is no better than the average | `model.score(X_test, y_test)` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Raise** | To signal an error with an exception. The program stops unless the exception is handled | `10 / 0` raises `ZeroDivisionError` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **`raise` statement** | A statement that raises an exception deliberately | `raise ValueError("Amount must be positive")` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Random forest** | A model that averages the predictions of many decision trees, each trained on a random sample | `RandomForestRegressor()` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Random number generator** | An object that produces a sequence of pseudo-random numbers | `rng = np.random.default_rng(42)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **`random_state`** | An argument that fixes the random choices, so results are reproducible | `random_state=42` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **range()** | A built-in function that produces a sequence of integers | `range(1, 6)` gives 1 to 5 | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **`RangeIndex`** | The default index: the integers 0, 1, 2 and so on | `RangeIndex(start=0, stop=500, step=1)` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Rate limit** | The maximum number of requests an API accepts from one client in a period of time | 600 requests per minute | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Raw string** | A string literal prefixed with `r`, in which a backslash is an ordinary character | `r"C:\new\data.csv"` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Re-raise** | Raising the same exception again from inside an `except` clause, after partly handling it | `raise` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **`read_csv()`** | A pandas function that reads a CSV file into a DataFrame | `pd.read_csv(path)` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **README** | The front page of a repository: what the project does, how to set it up, how to run it | `README.md` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Reassignment** | Giving an existing variable a new value; the old value is replaced | `followers = 1521` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Recall** | Of all the samples that really are positive, the fraction the model found | TP / (TP + FN) | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Recursion** | A technique in which a function calls itself to solve a smaller instance of the same problem | `fib(n - 1) + fib(n - 2)` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Refactoring** | Changing the structure of code without changing what it does | moving repeated lines into a function | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Reference** | A name's link to an object in memory; several names can refer to the same object | `b = a` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Regression** | In testing, a bug in something that used to work, caused by a later change. In machine learning (Day 25), a task that predicts a number | a fix to GST breaks discounts; predicting a house price | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Regression line** | The straight line that best fits the points of a scatter plot | `sns.regplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Relative path** | A path that Python interprets starting from the current working directory | `notes.txt` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Remote** | A copy of the repository stored on another computer, usually GitHub | `origin` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Repetition** | Creating a new string by multiplying a string by an integer, which repeats it that many times | `"=" * 3` gives `===` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Repository** | A project folder tracked by Git, including its complete history | `Learning-Python` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **`repr`** | The unambiguous representation of an object, as you would type it in code; `!r` in an f-string shows it | `'500'` versus `500` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Reproducibility** | Getting identical results each time the same code runs | fixed seed in a training script | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Reproducing a bug** | Finding the exact input or steps that make the bug happen every time | typing `abc` at a number prompt | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Request** | The message a client sends: a method, a URL, headers and an optional body | "GET the forecast for Pune" | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Request body** | Data sent along with a request, usually as JSON | a new order in a `POST` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Required parameter** | A parameter without a default value; every call must supply an argument for it | `name` in `def greet(name):` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **`requirements.txt`** | A text file that lists a project's dependencies, one per line | `pandas==3.1.2` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Reshape** | Giving an array a new shape with the same elements in the same order | `np.arange(6).reshape(2, 3)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Response** | The message a server sends back: a status code, headers and a body | the forecast as JSON | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Response model** | A Pydantic model that defines and filters what an endpoint returns | `-> Prediction` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Response object** | The object `requests` returns, holding the status code, headers and body | `response = requests.get(...)` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Return annotation** | The type hint for a function's return value, written after `->` | `-> float` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`return` statement** | A statement that ends the function and sends a value back to the caller | `return width * height` | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Return value** | The value a function or method gives back when it finishes | `len("abc")` returns `3` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Root mean squared error (RMSE)** | The square root of MSE, back in the unit of the target | `20.92` lakh | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **`round()`** | A built-in function that rounds a number to a given number of decimal places | `round(3.14159, 2)` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Rubber duck debugging** | Explaining your code aloud, line by line, to find the flaw in your own reasoning | explaining a loop, line by line, to an object on your desk | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Runtime exception** | An exception raised while the program is running, when a specific line executes | `ZeroDivisionError` on `10 / 0` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Sample** | One example (one row) in a dataset | one house | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Scalar** | A single number, as opposed to an array | `2` in `prices * 2` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Scatter plot** | A chart with one dot per record, positioned by two numeric values, used to show the relationship between them | study hours vs score | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **scikit-learn** | The standard Python library for classical machine learning; imported as `sklearn` | `import sklearn` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Scope** | The region of a program in which a name is visible and can be used | a name created inside a function is visible only there | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Script** | A Python file that is run directly as a program, rather than imported as a module | `hello.py` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Seaborn** | A statistical visualisation library built on Matplotlib that plots directly from DataFrames | `import seaborn as sns` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Seed** | The starting value of a random number generator; the same seed always produces the same sequence | `random.seed(42)` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Segment** | A subset of rows that share a property and are compared with other subsets | students who study more than 20 hours | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **`self`** | The first parameter of every instance method; it refers to the instance the method was called on | `self.balance` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Semantic mapping** | Linking a column to a visual property such as colour, marker style or size | `hue="gender"` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Semantic versioning** | A version format `MAJOR.MINOR.PATCH`, where a change in MAJOR signals changes that can break existing code | `2.5.5` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Sentinel value** | A special input that signals the loop to stop | typing `quit` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Sequence** | An ordered collection whose elements can be accessed by position | lists, tuples, strings, `range` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Serialisation** | Converting a Python object into text or bytes so it can be stored or sent | `json.dump(data, file)` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Series** | A one-dimensional labelled array: a sequence of values plus an index | one column of a table | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Server** | The program, usually on another computer, that receives requests and sends answers | the Open-Meteo weather service | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Session** | A `requests` object that reuses one connection and shared settings for many requests | `requests.Session()` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **Set** | A mutable, unordered collection of unique, hashable items | `{"python", "sql"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Set comprehension** | A comprehension in curly braces without a colon that builds a set | `{email.split("@")[1] for email in emails}` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Set literal** | A set written directly with curly braces and items; `{}` alone is a dict | `{"a", "b"}` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Setter** | The property method that runs when the attribute is assigned; usually used to validate the new value | `@price.setter` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Shadowing** | Hiding a name from an outer scope by assigning the same name in an inner scope; avoid it for built-in names | `list = [1, 2]` hides the built-in `list` (avoid) | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Shallow copy** | A new outer container whose items are still shared with the original | `orders.copy()` | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Shape** | A tuple giving the length of the array along each axis | `(4, 3)` means 4 rows, 3 columns | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Short-circuit evaluation** | The behaviour of `and` and `or`, which stop evaluating as soon as the result is known | `len(pin) == 6 and pin[0] != "0"` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Side effect** | Any visible change a function makes other than returning a value, such as printing or modifying an object it received | `cart.append(item)` inside a function | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Sigmoid function** | The function `1 / (1 + e^(-z))`, which maps any number to a value between 0 and 1 | `0` maps to `0.5` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **`SimpleImputer`** | A scikit-learn transformer that fills missing values with a statistic learned from the training data | `SimpleImputer(strategy="median")` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Size** | The total number of elements in an array | shape `(4, 3)` has size `12` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Skewed distribution** | Data with a long tail on one side, so the mean is pulled away from the median | a few very large orders | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Slicing** | Extracting a part of a sequence with `[start:stop:step]` | `scores[1:3]` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Sliding window** | Keeping a running result over a fixed-size range of a sequence and updating it as the range moves | best 3-day total | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **snake_case** | The PEP 8 naming style for variables and functions: lowercase words joined by underscores | `total_price` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Space complexity** | How the extra memory an algorithm uses grows with the input size | a `seen` set is O(n) space | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Special method (dunder method)** | A method whose name begins and ends with two underscores; Python calls it automatically in specific situations | `__init__`, `__str__` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Split-apply-combine** | The three steps of a group-by: split into groups, apply a calculation to each, combine the results | revenue per city | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Stable sort** | A sort that keeps items with equal keys in their original order | ties in a leaderboard keep their order | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
| **Stack** | A collection where the last item added is the first one removed (last in, first out) | matching brackets | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Stacking** | Joining arrays as rows or columns of a larger array | `np.vstack([a, b])` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Staging area** | The set of changes selected for the next commit | `git add report.py` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Standard deviation** | The square root of the variance; the typical distance of values from the mean | `x.std()` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Standard library** | The collection of modules that is installed together with Python | `math`, `json`, `csv`, `random` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Standardisation (z-score)** | Rescaling each column to mean 0 and standard deviation 1 | `(X - X.mean(axis=0)) / X.std(axis=0)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Start / stop / step** | The three arguments of `range()`: first value, end limit (excluded), gap between values | `range(0, 20, 5)` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **State** | The current values of all of an object's attributes | owner `"Riya"`, balance `225` | [Day 13](week-2-structured-programs/day-13-oop-part-1/lesson.md) |
| **Statement** | One complete instruction that Python executes | `print("Hi")` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Static type checker** | A tool that reads type hints and reports mismatches without running the program | mypy | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Status code** | A three-digit number in the response that reports the result | `200` success, `404` not found | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **`StopIteration`** | The exception an iterator raises when it has no more items | the end of a `for` loop | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **`.str` accessor** | A pandas accessor that gives a text column string methods that work on every value at once | `orders["city"].str.strip()` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **`str` dtype** | The pandas 3 data type for text columns | the `city` column | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Stratified split** | A split that keeps the same class proportions in the training and test sets | `stratify=y` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Streaming** | Receiving or processing data piece by piece as it arrives, instead of all at once | an AI reply arriving word by word | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **String (`str`)** | A sequence of characters (text), written in quotes | `"Pune"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Strip plot** | A chart that draws every individual value as a dot within each category | `sns.stripplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Subclass** | A more specific class derived from a base class | `KeyError` is a subclass of `LookupError` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Subject** | The value written after `match` that is compared with each pattern | `day` in `match day:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **Subplot** | One axes in a grid of axes inside a single figure | `plt.subplots(2, 2)` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Subscriptable** | Supporting square-bracket access with `[ ]` | lists, dicts; not sets | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Success metric** | The number you agree in advance to judge the result by | MAE in lakh | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Summary statistics** | Numbers that describe a column: count, mean, spread, minimum, quartiles and maximum | `describe()` | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **`super()`** | A built-in function that gives access to the base class's methods from inside a subclass | `super().__init__(amount)` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **Supervised learning** | Machine learning from examples that include the correct answer | past sales with their prices | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Swagger UI** | An interactive web page, generated from the OpenAPI description, for trying an API | `/docs` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Syntax** | The rules that define how valid code is written in a language | a missing `)` is a syntax mistake | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`SyntaxError`** | An error found while Python reads the code, before any line runs | a missing `)` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Tabular data** | Data arranged in rows (records) and columns (fields), as in a spreadsheet or a database table | an orders table | [Day 20](week-3-professional-practices-data/day-20-pandas-part-1/lesson.md) |
| **Target** | The column the model learns to predict | `price_lakh` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Target variable** | The column you want to explain or later predict | `final_score` | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Target vector (`y`)** | A one-dimensional column of target values, one per sample | `houses["price_lakh"]` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Technical interview** | An interview in which you answer technical questions and write code while explaining your reasoning | a 45-minute live coding round | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Test discovery** | pytest's automatic search for files named `test_*.py` and functions named `test_*` | `collected 3 items` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Test function** | A function whose name starts with `test_` and that contains assertions | `def test_add_gst():` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Test set** | The part of the data held back to check the model on unseen examples | 100 of 500 houses | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Test-driven development (TDD)** | Writing a failing test first, then the code that makes it pass, then improving the code | red, green, refactor | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`TestClient`** | A FastAPI tool that sends requests to your app in memory, without starting a server | `client.get("/")` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Theme** | A set of default styles for background, grid, fonts and colours | `sns.set_theme(style="whitegrid")` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Third-party package** | A package written by someone other than the Python core team, installed separately | pandas, requests | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Tick** | A small mark on an axis; the number or text beside it is the tick label | `ax.set_xticks(epochs)` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Time complexity** | How the running time of an algorithm grows as the input size grows | linear, quadratic | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **`time.perf_counter()`** | A function that returns a high-precision clock reading in seconds, used to measure elapsed time | `end - start` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Timeout** | The maximum number of seconds to wait for a server before giving up | `timeout=10` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **`tmp_path`** | A built-in pytest fixture that gives each test a new, empty temporary folder | `tmp_path / "receipt.json"` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **`to_csv()`** | A method that writes a DataFrame to a CSV file | `orders.to_csv(path, index=False)` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **Traceback** | The report Python prints when an exception stops a program; it shows where the error happened and why | `Traceback (most recent call last): ...` | [Day 7](week-1-basics/day-07-review/lesson.md) |
| **Traditional programming** | Programming in which a person writes the rules and the computer applies them. The opposite of machine learning | `price = area_sqft * 9000`, a rule a person wrote | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Training (fitting)** | The process in which a model learns its pattern from example data | `model.fit(X_train, y_train)` | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Training loss** | A number that measures how wrong a model's predictions are on the training data, recorded after each pass. Lower is better | `0.92` after epoch 1 | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **Training set** | The part of the data the model learns from | 400 of 500 houses | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Training-serving skew** | A difference between how data is prepared in training and in the live service, which causes wrong predictions | the API forgets to compute `car_age` | [Day 29](week-4-visualisation-ml-project/day-29-30-capstone/lesson.md) |
| **Transformer** | A scikit-learn object that learns with `fit()` and changes data with `transform()` | `StandardScaler`, `OneHotEncoder` | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Transpose** | Swapping rows and columns of a 2-D array | `grid.T` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **True negative (TN)** | A negative sample predicted as negative | a healthy patient cleared | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **True positive (TP)** | A positive sample predicted as positive | a sick patient flagged as sick | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Truncate** | To cut something short. `int()` drops the decimal part of a number, and mode `"w"` empties a file before writing | `int(9.99)` is `9` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Truncation** | Removing the decimal part of a number without rounding | `99.9` becomes `99` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Truthy** | A value that Python treats as true in a condition | `"Riya"`, `5` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`try` block** | The indented block under `try:`, containing the code that might raise an exception | `age = int(text)` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **`try` statement** | A compound statement that runs a block of code and handles exceptions raised inside it | `try:` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **Tuple** | An ordered, immutable collection of values, written in parentheses | `(17.385, 78.486)` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Two-pointer technique** | Moving two indexes through a sequence, often from both ends, to avoid a nested loop | palindrome check | [Day 28](week-4-visualisation-ml-project/day-28-interview-practice/lesson.md) |
| **Type coercion** | Converting a value to the declared type when the conversion is safe | `"31"` becomes `31` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Type conversion (casting)** | Creating a value of one type from a value of another type | `int("24")` gives `24` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Type hint** | A note after a name, written with a colon, that states the expected type. Python does not check it when the program runs | `customer: str` | [Day 14](week-2-structured-programs/day-14-oop-part-2-review/lesson.md) |
| **`type()`** | A built-in function that returns the type of a value | `type(42)` gives `<class 'int'>` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`TypeError`** | The exception raised when an operation is used with a type it does not support | `"Age: " + 24` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **`uint8`** | Unsigned 8-bit integer dtype; stores whole numbers from 0 to 255 | pixel values | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **`UnboundLocalError`** | The exception raised when a function reads a local variable before any value has been assigned to it | `visits += 1` inside a function | [Day 8](week-2-structured-programs/day-08-functions/lesson.md) |
| **Underfitting** | A model being too simple to capture the real pattern, so that it performs badly on both training and new data | train R2 0.192 | [Day 26](week-4-visualisation-ml-project/day-26-scikit-learn-part-2/lesson.md) |
| **Union (`\|`)** | All items present in either set | `a \| b` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Union type** | A type hint that allows one of several types, written with `\|` | `int \| None` | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Unit test** | An automated test of one small unit, usually one function | testing `apply_discount` alone | [Day 16](week-3-professional-practices-data/day-16-testing-type-hints/lesson.md) |
| **Univariate analysis** | Analysing one variable at a time | a histogram of `final_score` | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Universal function (ufunc)** | A NumPy function that operates element-wise on arrays | `np.sqrt`, `np.exp` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Unordered** | Having no fixed position for items, so there is no indexing | sets | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Unpacking** | Assigning the elements of a sequence to several names at once | `x, y = point` | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **Unsupervised learning** | Machine learning from examples without answers, to find structure such as groups | grouping customers by behaviour | [Day 25](week-4-visualisation-ml-project/day-25-scikit-learn-part-1/lesson.md) |
| **Upcasting** | Converting all elements to the more general type when types are mixed | `[1, 2.5]` becomes `float64` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **URL** | Uniform Resource Locator: the full address of a resource on the web | `https://api.open-meteo.com/v1/forecast` | [Day 15](week-3-professional-practices-data/day-15-apis/lesson.md) |
| **UTF-8** | The standard character encoding that can represent every character of every language | `encoding="utf-8"` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Uvicorn** | The ASGI server used to run a FastAPI application | `uvicorn main:app` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Validation** | Checking that data has the expected types and values before it is used | `age` must be an integer | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Validation loss** | The same measure as training loss, computed on data the model did not train on | rises when a model overfits | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **`ValidationError`** | The exception Pydantic raises when data does not match a model | `age="twenty"` | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Validity rule** | A condition that every value in a column must meet to be possible | attendance from 0 to 100 | [Day 24](week-4-visualisation-ml-project/day-24-eda-project/lesson.md) |
| **Value** | A piece of data, such as a number or some text; in a dictionary (Day 6), the data stored under a key | `42`, `"Riya"` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **`value_counts()`** | A pandas method that counts how often each distinct value appears, most frequent first | `orders["city"].value_counts()` | [Day 21](week-3-professional-practices-data/day-21-pandas-part-2/lesson.md) |
| **`ValueError`** | The exception raised when a value has the right type but an unsuitable value | `int("hello")` | [Day 2](week-1-basics/day-02-numbers-text-input/lesson.md) |
| **Variable** | A name that refers to an object in memory; assignment binds the name to the object | `age` | [Day 1](week-1-basics/day-01-hello-python/lesson.md) |
| **Variance** | The average squared distance of values from the mean | `x.var()` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **Vectorisation** | Writing an operation on whole arrays instead of looping over elements in Python | `prices * 1.18` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **Version control** | A system that records changes to files over time, so you can review the history and return to any earlier state | Git | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Version pinning** | Fixing the exact version of each dependency with `==`, so every installation is identical | `numpy==2.5.5` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **View** | A new array object that shares the same data as the original array, so changing the view also changes the original | `arr[1:3]` | [Day 18](week-3-professional-practices-data/day-18-numpy-part-1/lesson.md) |
| **View object** | A live, read-only view of a dictionary's keys, values or pairs, which reflects later changes to the dictionary | `prices.items()` | [Day 6](week-1-basics/day-06-dicts-sets/lesson.md) |
| **Violin plot** | A box plot combined with a KDE curve, showing the full shape of the distribution | `sns.violinplot()` | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Virtual environment** | An isolated folder with its own Python executable and its own installed packages, used by one project | `.venv` | [Day 12](week-2-structured-programs/day-12-modules-venv-git/lesson.md) |
| **Web framework** | A library that handles routing, request parsing and responses for a web application, so that you write only the application logic | FastAPI | [Day 27](week-4-visualisation-ml-project/day-27-fastapi-pydantic/lesson.md) |
| **Weights and bias** | The learned numbers of a model layer: the layer computes `X @ W + b` | `W` shape `(3, 2)` | [Day 19](week-3-professional-practices-data/day-19-numpy-part-2/lesson.md) |
| **while loop** | A loop that repeats as long as its condition is `True` | `while count <= 3:` | [Day 4](week-1-basics/day-04-loops/lesson.md) |
| **Whisker** | The line from the box to the furthest value that is not an outlier | the lines above and below the box | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Wide-form data** | A table where one variable is spread across several columns | one column per month | [Day 23](week-4-visualisation-ml-project/day-23-seaborn/lesson.md) |
| **Wildcard (`case _`)** | A pattern that matches any value; used as the final, default case | `case _:` | [Day 3](week-1-basics/day-03-decisions/lesson.md) |
| **`with` statement** | A statement that opens a resource, runs a block, and always closes the resource when the block ends | `with open(path, encoding="utf-8") as file:` | [Day 11](week-2-structured-programs/day-11-files/lesson.md) |
| **Wrapper function** | The new function a decorator returns; it calls the original function | `def wrapper(*args, **kwargs):` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **x-axis / y-axis** | The two number lines of an axes: horizontal (x) and vertical (y). Not the same as a NumPy axis (Day 18) | `ax.set_xlabel("Epoch")` | [Day 22](week-4-visualisation-ml-project/day-22-matplotlib/lesson.md) |
| **`yield`** | A keyword that sends a value out of a generator and pauses it until the next request | `yield start` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **`yield from`** | An expression that yields every item of another iterable in turn | `yield from order` | [Day 17](week-3-professional-practices-data/day-17-generators-decorators/lesson.md) |
| **Zero-based indexing** | Counting positions from 0, so the first element has index 0 | `scores[0]` is the first element | [Day 5](week-1-basics/day-05-lists-tuples/lesson.md) |
| **`ZeroDivisionError`** | The exception raised when a number is divided by zero | `10 / 0` | [Day 10](week-2-structured-programs/day-10-exceptions/lesson.md) |
| **`zip()`** | A built-in function that pairs up items from several iterables by position | `zip(names, scores)` | [Day 9](week-2-structured-programs/day-09-functions-advanced/lesson.md) |
