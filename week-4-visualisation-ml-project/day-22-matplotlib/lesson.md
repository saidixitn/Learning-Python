# Day 22: Data Visualisation with Matplotlib

A table of 400 numbers hides most of what it contains. A chart of the same numbers shows the shape of the data, the trend, the unusual values and the relationships in a few seconds. This lesson covers Matplotlib, the standard plotting library in Python. You will learn how a chart is built from a figure and axes, how to draw line charts, bar charts, scatter plots and histograms, how to combine several charts in one figure, and how to save charts as image files. Every other Python plotting tool you will meet, including seaborn tomorrow and the charts inside pandas, is built on Matplotlib, so the concepts in this lesson apply everywhere. In AI engineering you will use these charts to inspect datasets before training a model and to read training curves afterwards.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Install Matplotlib in a virtual environment and import it with the standard alias
- Explain the difference between a figure and an axes, and use the object-oriented interface
- Draw line charts, vertical and horizontal bar charts, scatter plots and histograms
- Add titles, axis labels, legends, grids, reference lines and annotations
- Load a CSV file with a path that works from any folder, and plot its columns
- Arrange several charts in one figure with `plt.subplots()`
- Save a chart as a PNG file with a chosen resolution
- Choose the right chart type for a question

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Data visualisation** | Representing data as a picture so that patterns are easier to see | a chart of sales per month |
| **Matplotlib** | The core plotting library for Python | `import matplotlib.pyplot as plt` |
| **`pyplot`** | The Matplotlib module that creates figures and provides plotting functions | `plt.subplots()` |
| **Figure** | The whole image or window; it contains one or more axes | `fig` |
| **Axes** | One plotting area inside a figure, with its own x-axis, y-axis, title and data | `ax` |
| **x-axis / y-axis** | The two number lines of an axes: horizontal (x) and vertical (y). Not the same as a NumPy axis (Day 18) | `ax.set_xlabel("Epoch")` |
| **Object-oriented interface** | Creating `fig` and `ax` objects and calling methods on them | `ax.plot(x, y)` |
| **Pyplot interface** | Calling `plt` functions that act on the "current" axes | `plt.plot(x, y)` |
| **Line chart** | Points joined by lines, used for values that change over an ordered sequence such as time | loss per epoch |
| **Bar chart** | Rectangles whose lengths represent values for separate categories | orders per weekday |
| **Scatter plot** | One dot per record, placed by two numeric values, used to show a relationship | study hours vs score |
| **Histogram** | Bars that count how many values fall into each range of a numeric column | spread of exam scores |
| **Distribution** | How the values of a variable are spread: where they cluster, how wide they range | most scores lie between 50 and 75 |
| **Bin** | One range of values in a histogram | scores from 60 to 65 |
| **Marker** | The symbol drawn at each data point | `marker="o"` |
| **Legend** | The box that explains which colour or style belongs to which series | `ax.legend()` |
| **Tick** | A small mark on an axis, with its **tick label** (the number or text beside it) | `ax.set_xticks(epochs)` |
| **Annotation** | Text placed on a chart, often with an arrow, to point out a feature | `ax.annotate(...)` |
| **Training loss** | A number, recorded after each pass over the training data, that measures how wrong a model's predictions are; lower is better | `0.92` after epoch 1 |
| **Validation loss** | The same measure computed on data the model did not train on | rises when a model overfits |
| **Alpha** | Transparency of a drawn element, from `0` (invisible) to `1` (solid) | `alpha=0.6` |
| **Subplot** | One axes in a grid of axes inside a single figure | `plt.subplots(2, 2)` |
| **Dashboard** | Several related charts arranged in one figure so that a reader can answer several questions at once | a 2 by 2 class overview |
| **DPI** | Dots per inch; the resolution of a saved image | `dpi=150` |
| **Backend** | The part of Matplotlib that renders the chart to a window or a file | the default window backend |
| **`__file__`** | A variable Python sets to the path of the script that is running | `Path(__file__)` |

## Recall

1. On Day 21, what does `df.groupby("city")["price"].mean()` return?
2. What is the difference between `df.loc[...]` and `df.iloc[...]` (Day 20)?
3. What does `path.parent` return for a `pathlib.Path` object (Day 11)?

<details>
<summary>Answers</summary>

1. A pandas Series whose index is the unique cities and whose values are the mean price for each city.
2. `loc` selects by labels (index labels and column names). `iloc` selects by integer position.
3. The folder that contains the path. For `Path("data/sales.csv")`, `parent` is `Path("data")`.

</details>

---

## 1. Why Visualise Data

Summary numbers such as the mean are useful, but they hide detail. Two classes can both have a mean score of 64: in one, every student scores between 60 and 68; in the other, half the class scores 40 and half scores 88. The mean is identical. The **distribution**, meaning how the values are spread, is completely different, and a chart shows the difference immediately.

**Data visualisation** means representing data as a picture so that patterns are easier to see. In AI and data work it is used at three stages:

| Stage | Typical question | Typical chart |
|---|---|---|
| Before modelling | What does the data look like? Are there errors or extreme values? | histogram, scatter plot |
| During training | Is the model still improving, or has it started to overfit (memorise its training data instead of learning general patterns)? | line chart of loss per epoch |
| Reporting | Which group performs best? What changed this month? | bar chart, line chart |

**Matplotlib** is the core plotting library for Python. It was first released in 2003 and almost every other plotting tool in the Python data ecosystem, including seaborn (Day 23) and the `.plot()` method of pandas, uses it underneath.

### Installing Matplotlib

Matplotlib is a third-party package, so it must be installed. Activate the virtual environment you created on Day 12, then install the package with `pip`:

```
pip install matplotlib==3.11.2
```

This lesson also loads a CSV file, so pandas (Day 20) must be installed in the same environment. If you have not installed it yet, run `pip install pandas==3.1.2`. Then add both packages, with their versions, to your `requirements.txt` file, as you learned on Day 12.

Check the installation:

```python
import matplotlib

print(matplotlib.__version__)
```

Output:

```
3.11.2
```

If you see `ModuleNotFoundError: No module named 'matplotlib'`, the virtual environment is not active, or the package was installed into a different environment. Activate the environment and install again.

---

## 2. The Figure and the Axes

Every Matplotlib chart has two main objects:

![A Matplotlib figure is the whole canvas. The axes inside it is the chart area, with a title, x axis label, y axis label, tick marks and a legend.](images/figure-axes.svg)

- A **Figure** is the whole image, or the whole window on screen. Think of it as a blank sheet of paper.
- An **Axes** is one plotting area on that sheet. It has its own **x-axis** (horizontal) and **y-axis** (vertical), its own title and its own data. A figure can contain one axes or many.

The word "Axes" is singular and plural at the same time: one axes, two axes. It is different from the **x-axis** and **y-axis**, which are the two number lines inside an axes. (This chart meaning of "axis" is also different from the NumPy `axis` argument of Day 18.)

```
+---------------- Figure ----------------+
|                                        |
|   +------------ Axes -------------+    |
|   |  Title                        |    |
|   |                               |    |
|   |   y-axis    (data is drawn    |    |
|   |   with      here)             |    |
|   |   ticks                       |    |
|   |                               |    |
|   +---------- x-axis -------------+    |
|                                        |
+----------------------------------------+
```

### Your first chart

The module you use is `matplotlib.pyplot`, always imported with the alias `plt`. This alias is a convention that every tutorial, book and codebase follows.

Create `my-code/first_chart.py`:

```python
import matplotlib.pyplot as plt

epochs = [1, 2, 3, 4, 5, 6, 7, 8]
train_loss = [0.92, 0.61, 0.45, 0.36, 0.30, 0.26, 0.23, 0.21]

fig, ax = plt.subplots()
ax.plot(epochs, train_loss)

print(type(fig))
print(type(ax))
plt.show()
```

Output:

```
<class 'matplotlib.figure.Figure'>
<class 'matplotlib.axes._axes.Axes'>
```

A window opens with the chart:

![A plain line chart of training loss falling from 0.92 to 0.21 over 8 epochs](images/01-first-line-chart.png)

How it works:

1. `plt.subplots()` creates a figure and one axes inside it, and returns both as a tuple. Tuple unpacking (Day 5) binds them to the names `fig` and `ax`.
2. `ax.plot(x, y)` draws a line through the points `(1, 0.92)`, `(2, 0.61)` and so on. The first argument gives the x positions and the second gives the y positions. Both must have the same length.
3. `plt.show()` opens a window and displays the figure. The script pauses at this line until you close the window. In a script, without `plt.show()`, nothing is displayed.

The data is a **training loss**: a number that measures how wrong a machine learning model's predictions are, recorded after each pass over the training data (each pass is called an epoch). Lower is better. A machine learning model is a program that learns a pattern from example data, such as "more study hours usually means a higher score", and then uses it to make predictions. You will train your own models on Days 25 and 26.

### Two interfaces: object-oriented and pyplot

Matplotlib offers two styles of writing the same chart.

```python
# Object-oriented interface: create objects, call their methods
fig, ax = plt.subplots()
ax.plot(epochs, train_loss)
ax.set_title("Training loss")

# Pyplot interface: call plt functions that act on the current axes
plt.plot(epochs, train_loss)
plt.title("Training loss")
```

In the **object-oriented interface** you create the `fig` and `ax` objects and call methods on them. In the **pyplot interface** you call functions on `plt`, and Matplotlib keeps track of a hidden "current" axes for you.

The pyplot interface is shorter for a single quick chart. The object-oriented interface is clearer as soon as a figure has more than one axes, because every line says exactly which axes it changes. The official Matplotlib documentation recommends it, and this course uses it throughout. You will still see `plt.plot()` in other people's code, so recognise both.

Note the naming difference. In the pyplot interface the functions are `plt.title()`, `plt.xlabel()` and `plt.ylabel()`. On an axes object the methods are `ax.set_title()`, `ax.set_xlabel()` and `ax.set_ylabel()`. Mixing the two is one of the most common Matplotlib errors.

---

## 3. Line Charts

A **line chart** joins points in order. It is the right choice when the x values have a natural order, usually time: temperature per hour, sales per month, loss per epoch.

The chart in Section 2 has no title and no labels, so a reader cannot tell what it shows. A chart is complete only when a reader understands it without your explanation. The next example plots training loss and validation loss together. **Validation loss** is the loss measured on data the model did not train on; it shows how well the model works on new data.

```python
import matplotlib.pyplot as plt

epochs = list(range(1, 11))
train_loss = [0.92, 0.61, 0.45, 0.36, 0.30, 0.26, 0.23, 0.21, 0.19, 0.17]
val_loss = [0.95, 0.68, 0.54, 0.47, 0.44, 0.43, 0.43, 0.45, 0.48, 0.52]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(epochs, train_loss, marker="o", label="Training loss")
ax.plot(epochs, val_loss, marker="s", linestyle="--", label="Validation loss")
ax.set_title("Model loss per epoch")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.set_xticks(epochs)
ax.grid(alpha=0.3)
ax.legend()
plt.show()
```

Output:

![Two lines: training loss keeps falling, validation loss falls and then rises after epoch 7](images/02-loss-curves.png)

How it works:

| Code | Effect |
|---|---|
| `figsize=(8, 4.5)` | sets the figure size in inches (width, height) |
| `ax.plot(...)` called twice | draws two lines on the same axes; Matplotlib gives each a different colour automatically |
| `marker="o"`, `marker="s"` | draws a **marker** at each data point: a circle and a square |
| `linestyle="--"` | draws a dashed line; other options are `"-"` (solid, default), `":"` (dotted) and `"-."` |
| `label="..."` | the name of the series, used by the legend |
| `ax.set_xticks(epochs)` | places a **tick** at every epoch, so the **tick labels** are 1 to 10 instead of 2, 4, 6, 8, 10 |
| `ax.grid(alpha=0.3)` | adds faint grid lines; **alpha** sets transparency from `0` to `1` |
| `ax.legend()` | draws the **legend**, the box that names each line |

Reading the chart: training loss falls at every epoch, but validation loss stops improving after epoch 6 and then rises. The model has started to memorise the training data instead of learning general patterns. This is called overfitting, and this exact chart is how engineers detect it. Day 26 covers it in detail.

### Reference lines and annotations

You can draw a reference line across the axes and add an **annotation**, a piece of text with an optional arrow that points at a feature:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(epochs, train_loss, marker="o", label="Training loss")
ax.plot(epochs, val_loss, marker="s", linestyle="--", label="Validation loss")
ax.axvline(6, color="grey", linestyle=":", label="Best epoch")
ax.annotate(
    "Validation loss starts rising",
    xy=(7, 0.43),
    xytext=(7.5, 0.65),
    arrowprops={"arrowstyle": "->"},
)
ax.set_title("Model loss per epoch")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.set_xticks(epochs)
ax.set_ylim(0, 1)
ax.grid(alpha=0.3)
ax.legend()
plt.show()
```

Output:

![The loss chart with a dotted vertical line at epoch 6 and an arrow pointing at epoch 7](images/03-loss-annotated.png)

- `ax.axvline(x)` draws a vertical line at position `x`. `ax.axhline(y)` draws a horizontal line.
- `ax.annotate(text, xy=..., xytext=..., arrowprops=...)` places `text` at `xytext` and draws an arrow to the point `xy`. Both positions use the data's own coordinates.
- `ax.set_ylim(0, 1)` fixes the y-axis range. `ax.set_xlim()` does the same for the x-axis.

### Colours

The `color` keyword argument accepts a colour name (`"steelblue"`, `"grey"`, `"darkorange"`), a hex code (`"#1f77b4"`), or a single-letter code (`"r"` for red). Matplotlib's default colour sequence is designed to be distinguishable, so you only need to set colours when the colour carries meaning, for example grey for a baseline and blue for the main result.

---

## 4. Bar Charts

A **bar chart** compares values across separate categories. The categories have no natural numeric order between them, or the order is only for display. Real-world example: a cloud kitchen counts its orders per weekday to plan staff shifts.

```python
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
orders = [182, 165, 171, 190, 246, 312, 298]

fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.bar(days, orders, color="steelblue")
ax.bar_label(bars)
ax.set_title("Orders per weekday, cloud kitchen in Pune")
ax.set_xlabel("Day of week")
ax.set_ylabel("Orders")
ax.set_ylim(0, 350)
plt.show()
```

Output:

![Bar chart of orders per weekday, with Saturday highest at 312](images/04-bar-orders.png)

How it works:

- `ax.bar(categories, heights)` draws one bar per category. It returns a container of bar objects, stored here in `bars`.
- `ax.bar_label(bars)` writes each bar's value above it, so the reader does not have to estimate it from the axis.
- `ax.set_ylim(0, 350)` leaves room above the tallest bar for its label.

The chart answers the business question at once: Saturday and Sunday orders are about 70 percent higher than the Monday to Thursday average, and Friday is already well above it. The kitchen needs more staff from Friday to Sunday.

**A rule for bar charts:** the value axis must start at zero. A bar's length represents its value. If the axis starts at 150, a bar of 300 looks more than seven times longer than a bar of 170 (150 units drawn against 20), which misleads the reader. Line charts do not need to start at zero, because the reader compares positions, not lengths.

### Horizontal bar charts

When category names are long, a horizontal bar chart is easier to read, because the labels sit on the left without overlapping. The following figures are illustrative: the share of 200 data job postings that mention each skill.

```python
skills = ["Python", "SQL", "Statistics", "Machine learning", "Cloud", "Deep learning", "LLM APIs"]
share = [82, 64, 41, 38, 29, 24, 21]

fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(skills, share, color="darkorange")
ax.bar_label(bars, fmt="%d%%", padding=3)
ax.invert_yaxis()
ax.set_title("Skills mentioned in data job postings")
ax.set_xlabel("Share of postings (%)")
ax.set_xlim(0, 100)
fig.tight_layout()
plt.show()
```

Output:

![Horizontal bar chart of skills, with Python at the top at 82 percent](images/05-barh-skills.png)

- `ax.barh(categories, widths)` draws horizontal bars.
- `fmt="%d%%"` formats each label as a whole number followed by a percent sign. In this older formatting syntax, `%d` means "integer" and `%%` means a literal `%`. `padding=3` adds a small gap between the bar and its label.
- `ax.invert_yaxis()` puts the first category at the top. By default, `barh` draws the first item at the bottom.
- `fig.tight_layout()` adjusts the spacing so that long tick labels such as "Machine learning" are not cut off at the edge of the figure. Call it after everything else has been added and before showing or saving.

Sort the data before plotting a bar chart, from largest to smallest. A sorted chart can be read in one glance; an unsorted one forces the reader to compare every pair of bars.

---

## 5. Plotting a Dataset: Scatter Plots

So far the data has been typed into lists. Real charts come from files. This course stores its datasets in the `datasets/` folder at the root of the repository. Today you use `student_performance.csv`: 403 rows describing students, their study habits and their final exam score. The columns are described in `datasets/README.md`.

### A path that works from any folder

A relative path such as `"../../../datasets/student_performance.csv"` is resolved from the **current working directory**: the folder your terminal is in when you run the script, not the folder the script is saved in. If you run the script from a different folder, the path breaks with a `FileNotFoundError`.

The reliable solution is to build the path from the location of the script itself. Python sets the variable **`__file__`** to the path of the script that is running.

```python
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
students = pd.read_csv(DATA_DIR / "student_performance.csv")

print(students.shape)
print(students.columns.tolist())
print(students[["student_id", "study_hours_per_week", "final_score"]].head(3))
```

Output:

```
(403, 8)
['student_id', 'gender', 'study_hours_per_week', 'attendance_pct', 'previous_score', 'sleep_hours', 'internet_access', 'final_score']
  student_id  study_hours_per_week  final_score
0       S001                  15.1           70
1       S002                  11.0           61
2       S003                  13.1           76
```

How the path is built, for a script saved as `my-code/scatter.py`:

| Expression | Refers to |
|---|---|
| `Path(__file__).resolve()` | the full, absolute path of `scatter.py` |
| `.parents[0]` | `my-code` |
| `.parents[1]` | `day-22-matplotlib` |
| `.parents[2]` | `week-4-visualisation-ml-project` |
| `.parents[3]` | `Learning-Python`, the repository root |
| `... / "datasets"` | the `datasets` folder in the repository root |

`.resolve()` converts the path to an absolute path first, so `.parents` can walk upwards reliably. The `/` operator joins path parts, as you learned on Day 11. Names written in capital letters, such as `DATA_DIR`, are constants by convention: values that the script sets once and never changes.

All remaining examples in this lesson assume that `students` has been loaded this way.

### Scatter plots

A **scatter plot** draws one dot per record. Each dot is placed by two numeric values: one on the x-axis and one on the y-axis. It is the standard chart for the question "when one value increases, what happens to the other?"

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(students["study_hours_per_week"], students["final_score"], alpha=0.6)
ax.set_title("Study hours and final score")
ax.set_xlabel("Study hours per week")
ax.set_ylabel("Final score")
plt.show()
```

Output:

![Scatter plot: final score tends to rise as weekly study hours rise](images/06-scatter.png)

`ax.scatter(x, y)` accepts any sequence, including pandas Series. Each Series supplies one value per row. `alpha=0.6` makes the dots partly transparent, so places where many dots overlap appear darker. With hundreds of points this reveals where the data is dense.

Reading the chart: the cloud of points slopes upwards. Students who study more hours tend to score higher, but the spread is wide. Some students who study 6 hours score above 75, and some who study 13 hours score near 40. Study hours are related to the score, but they do not decide it alone. On Day 23 you will measure the strength of this relationship with a single number.

### Colouring points by group

To compare groups on one scatter plot, draw each group separately with its own label. Iterating over `groupby()` yields pairs: the group name and a DataFrame that contains only that group's rows.

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
for access, group in students.groupby("internet_access"):
    print(access, len(group))
    ax.scatter(
        group["study_hours_per_week"],
        group["final_score"],
        alpha=0.6,
        label=f"Internet: {access}",
    )
ax.set_title("Study hours and final score, by internet access")
ax.set_xlabel("Study hours per week")
ax.set_ylabel("Final score")
ax.legend()
plt.show()
```

Output:

```
No 57
Yes 346
```

![Scatter plot with two colours: students without internet access are a minority and tend to sit lower](images/07-scatter-groups.png)

The loop runs twice: once with `access = "No"` and a 57-row DataFrame, and once with `access = "Yes"` and a 346-row DataFrame. Each call to `ax.scatter()` uses the next default colour, and the legend uses each `label`.

---

## 6. Histograms

A **histogram** shows the distribution of one numeric column. It divides the range of values into equal intervals called **bins**, counts how many values fall into each bin, and draws one bar per bin.

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(students["final_score"], bins=20, color="seagreen", edgecolor="white")
mean_score = students["final_score"].mean()
ax.axvline(mean_score, color="black", linestyle="--", label=f"Mean = {mean_score:.1f}")
ax.set_title("Distribution of final scores")
ax.set_xlabel("Final score")
ax.set_ylabel("Number of students")
ax.legend()
plt.show()
```

Output:

![Histogram of final scores, centred around 64 with most values between 45 and 80](images/08-hist.png)

How to read a histogram:

- **Centre:** where the tallest bars are. Here, around 60 to 70.
- **Spread:** how wide the bars range. Here, from about 33 to 91.
- **Shape:** whether the bars are roughly symmetric or have a long tail on one side. Here the shape is roughly symmetric.
- **Unusual values:** isolated bars far from the rest. Here there are a few very low scores near 33 to 40.

A histogram and a bar chart look similar but answer different questions. A bar chart compares separate categories, and the bars have gaps. A histogram shows one numeric variable, its bars touch, and the x-axis is a continuous number line.

### What `hist()` calculates

`ax.hist()` returns the counts and the bin edges it used. Calling it with 5 bins makes the calculation easy to see:

```python
counts, edges, patches = ax.hist(students["final_score"], bins=5)
print(counts)
print(edges)
```

Output:

```
[ 10.  93. 153. 122.  25.]
[33.  44.6 56.2 67.8 79.4 91. ]
```

The lowest score is 33 and the highest is 91. Matplotlib divides this range into 5 equal bins of width 11.6. Ten students scored from 33 up to 44.6, 93 students from 44.6 up to 56.2, and so on. The three return values are NumPy arrays (Days 18 and 19) and a container of the drawn bars (`patches`).

### Choosing the number of bins

The number of bins changes the picture. Too few bins hide the shape; too many bins turn the chart into noise.

![The same final scores with 5, 20 and 80 bins side by side](images/09-bins-compare.png)

With 5 bins the chart is too coarse to show detail. With 80 bins, many bins hold only one or two students and the chart looks broken. A useful starting point is between 10 and 30 bins for a few hundred rows. Try two or three values and keep the one that shows the shape most clearly.

### Missing values

The `sleep_hours` column has 7 empty cells, which pandas reads as `NaN` (Day 21). `ax.hist()` and `ax.scatter()` skip `NaN` values without an error. That is convenient, but it means a chart can silently use fewer rows than the dataset has. Always check `df.isna().sum()` before plotting. On Day 24 you will decide how to handle these values properly.

---

## 7. Several Charts in One Figure: Subplots

A **subplot** is one axes in a grid of axes inside a single figure. You create the grid by passing the number of rows and columns to `plt.subplots()`.

### A row of charts

The bin comparison above was made with one row of three axes:

```python
fig, axes = plt.subplots(1, 3, figsize=(10, 3.5), sharey=True)
for ax, bins in zip(axes, [5, 20, 80]):
    ax.hist(students["final_score"], bins=bins, color="seagreen", edgecolor="white")
    ax.set_title(f"bins={bins}")
    ax.set_xlabel("Final score")
axes[0].set_ylabel("Number of students")
fig.suptitle("The same data with three bin counts")
fig.tight_layout()
print(type(axes), axes.shape)
plt.show()
```

Output:

```
<class 'numpy.ndarray'> (3,)
```

How it works:

- With more than one axes, `plt.subplots()` returns a NumPy array of axes objects instead of a single axes. Here the array has shape `(3,)`, so `axes[0]`, `axes[1]` and `axes[2]` are the three axes.
- `zip(axes, [5, 20, 80])` pairs each axes with one bin count, so a single loop draws all three charts.
- `sharey=True` makes all three axes use the same y-axis range. Without it, each axes would scale its own y-axis, and the charts could not be compared fairly.
- `fig.suptitle()` sets a title for the whole figure, above the individual axes titles.

### A grid of charts: a dashboard

With two rows and two columns, the array is two-dimensional, with shape `(2, 2)`. You select one axes with a row index and a column index, as you would in a NumPy array: `axes[0, 0]` is the top-left axes and `axes[1, 1]` is the bottom-right.

![plt.subplots(2, 2) returns a figure and a 2 by 2 array of axes, axes.shape (2, 2). A row index and a column index pick one axes: axes[0, 0] top left holds the final score histogram, axes[0, 1] top right the study hours scatter plot, axes[1, 0] bottom left the attendance scatter plot, and axes[1, 1] bottom right the bar chart of average final score by internet access.](images/subplots-grid.svg)

```python
mean_by_access = students.groupby("internet_access")["final_score"].mean()
print(mean_by_access.round(1))

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
print(axes.shape)

axes[0, 0].hist(students["final_score"], bins=20, color="seagreen", edgecolor="white")
axes[0, 0].set_title("Final score distribution")
axes[0, 0].set_xlabel("Final score")

axes[0, 1].scatter(students["study_hours_per_week"], students["final_score"], alpha=0.5)
axes[0, 1].set_title("Study hours vs final score")
axes[0, 1].set_xlabel("Study hours per week")

axes[1, 0].scatter(students["attendance_pct"], students["final_score"], alpha=0.5, color="purple")
axes[1, 0].set_title("Attendance vs final score")
axes[1, 0].set_xlabel("Attendance (%)")

bars = axes[1, 1].bar(mean_by_access.index, mean_by_access.values, color=["grey", "steelblue"])
axes[1, 1].bar_label(bars, fmt="%.1f")
axes[1, 1].set_title("Average final score by internet access")
axes[1, 1].set_ylim(0, 80)

fig.suptitle("Student performance overview", fontsize=14)
fig.tight_layout()
plt.show()
```

Output:

```
internet_access
No     58.6
Yes    64.7
Name: final_score, dtype: float64
(2, 2)
```

![A 2 by 2 dashboard: score histogram, two scatter plots and a bar chart of average score by internet access](images/10-dashboard.png)

How it works:

- `mean_by_access` is a Series (Day 21). Its index (`"No"`, `"Yes"`) becomes the bar categories and its values become the bar heights.
- `color=["grey", "steelblue"]` passes one colour per bar.
- `fmt="%.1f"` writes each label with one decimal place.
- `fig.tight_layout()` prevents the titles of the lower axes from overlapping the x-axis labels of the upper axes.

A figure like this is a small **dashboard**: several related charts arranged so that a reader can answer several questions at once. Real-world example: an online learning platform shows a teacher exactly this kind of overview for each class.

---

## 8. Saving Figures

Charts in a report, a README file or a presentation are image files. `fig.savefig()` writes the figure to a file. The file format is taken from the extension. To save the dashboard from Section 7, replace its final `plt.show()` line with the code below (the reason is explained under "Call `savefig()` before `show()`").

```python
from pathlib import Path

IMAGES_DIR = Path(__file__).resolve().parent / "images"
IMAGES_DIR.mkdir(exist_ok=True)

fig.savefig(IMAGES_DIR / "dashboard.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print(f"Saved: {IMAGES_DIR / 'dashboard.png'}")
```

Output (the start of the path depends on where the repository is on your computer):

```
Saved: /home/user/Learning-Python/week-4-visualisation-ml-project/day-22-matplotlib/my-code/images/dashboard.png
```

How it works:

| Part | Meaning |
|---|---|
| `Path(__file__).resolve().parent / "images"` | an `images` folder next to the script |
| `IMAGES_DIR.mkdir(exist_ok=True)` | creates the folder; `exist_ok=True` means "no error if it already exists" (Day 11) |
| `dpi=150` | the resolution in **DPI** (dots per inch). A figure of 10 by 7 inches at 150 DPI is 1500 by 1050 pixels. 100 is fine for screens; use 200 to 300 for print. |
| `bbox_inches="tight"` | trims empty space around the figure and ensures labels near the edge are included |
| `plt.close(fig)` | releases the memory used by the figure |

Common formats:

| Extension | Type | Use for |
|---|---|---|
| `.png` | raster image (pixels) | README files, slides, web pages |
| `.svg` | vector image (shapes that scale without blurring) | web pages, further editing |
| `.pdf` | vector document | printed reports, papers |

### Call `savefig()` before `show()`

When you close the window that `plt.show()` opened, Matplotlib discards the figure. A `savefig()` call after `plt.show()` therefore saves an empty, white image. The correct order is: build the chart, save it, then show it.

### Close figures in loops

Every figure stays in memory until it is closed. If a loop creates 200 charts and never closes them, memory use grows with every iteration, and Matplotlib prints a warning after 20 open figures. Call `plt.close(fig)` after saving each figure in a loop.

### Saving without a window: the backend

The **backend** is the part of Matplotlib that renders the chart, either to a window on screen or to a file. On a server or in an automated job there is no screen, so there is no window to open. In that case, select the file-only backend called `"Agg"` before importing `pyplot`:

```python
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
```

With `"Agg"`, `plt.show()` cannot open a window: it prints `UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown` and continues. `savefig()` works normally. In a file-only script, leave out `plt.show()`. The images in this lesson were generated this way.

---

## 9. Plotting Directly from pandas

pandas Series and DataFrames have a `.plot()` method that calls Matplotlib for you. It is useful for a quick look while you explore data:

```python
ax = students["sleep_hours"].plot(kind="hist", bins=15, title="Sleep hours per night")
ax.set_xlabel("Hours")
print(type(ax))
plt.show()
```

Output:

```
<class 'matplotlib.axes._axes.Axes'>
```

![Histogram of sleep hours per night, centred around 7 hours](images/11-pandas-plot.png)

`.plot()` returns an ordinary Matplotlib axes, so every method from this lesson, such as `set_xlabel()`, still works on it. Other values for `kind` include `"line"`, `"bar"`, `"barh"` and `"scatter"`. Use `.plot()` for quick checks, and the object-oriented interface when you need full control over the final chart.

---

## 10. Choosing the Right Chart

Start from the question, not from the chart type.

![Start from the question. Change over time or an ordered sequence: a line chart with ax.plot(). Compare separate categories: a bar chart with ax.bar(). How one numeric column is spread: a histogram with ax.hist(). Whether two numbers are related: a scatter plot with ax.scatter().](images/choose-chart.svg)

| Question | Chart | Matplotlib method |
|---|---|---|
| How does a value change over time or over an ordered sequence? | line chart | `ax.plot()` |
| How do separate categories compare? | bar chart (horizontal if labels are long) | `ax.bar()`, `ax.barh()` |
| How are the values of one numeric column spread? | histogram | `ax.hist()` |
| Is one numeric value related to another? | scatter plot | `ax.scatter()` |
| How do several of these questions fit together? | subplots | `plt.subplots(rows, cols)` |

Rules that apply to every chart:

1. Every chart has a title and labelled axes, with units where they apply: "Attendance (%)", "Salary (Rs. lakh per year)".
2. A bar chart's value axis starts at zero.
3. Use colour only when it carries meaning, and explain it with a legend.
4. Sort categories in a bar chart by value, unless they have a natural order such as weekdays.
5. Avoid pie charts and 3D charts. People compare lengths and positions accurately, but compare angles, areas and perspective poorly. A sorted bar chart shows the same information more clearly.
6. Write one sentence that states what the chart shows. If you cannot write that sentence, the chart is not finished.

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `import matplotlib.pyplot as plt` | `ModuleNotFoundError: No module named 'matplotlib'` | the package is not installed in the active environment | activate the virtual environment, then `pip install matplotlib==3.11.2` |
| `ax.plot([1, 2, 3, 4, 5], [1, 2, 3, 4])` | `ValueError: x and y must have same first dimension, but have shapes (5,) and (4,)` | the x and y sequences have different lengths | make both sequences the same length |
| `ax.title("Sales")` | `TypeError: 'Text' object is not callable` | on an axes, `title` is an attribute, not a method | `ax.set_title("Sales")` |
| `ax.xlabel("Month")` | `AttributeError: 'Axes' object has no attribute 'xlabel'. Did you mean: 'clabel'?` | `xlabel` is the pyplot function name; the axes method has a `set_` prefix. The suggestion `clabel` is unrelated. | `ax.set_xlabel("Month")` |
| `fig, axes = plt.subplots(2, 2)` then `axes[0].plot(x, y)` | `AttributeError: 'numpy.ndarray' object has no attribute 'plot'` | a 2 by 2 grid is a 2D array; `axes[0]` is a whole row, not one axes | `axes[0, 0].plot(x, y)` |
| `ax.bar(["a", "b"], [1, 2, 3])` | `ValueError: shape mismatch: objects cannot be broadcast to a single shape.  Mismatch is between 'x' with shape (2,) and 'height' with shape (3,).` | different numbers of categories and heights | give one height per category |
| `ax.legend()` with no `label=` arguments | `UserWarning: No artists with labels found to put in legend.  Note that artists whose label start with an underscore are ignored when legend() is called with no argument.` | no series has a label, so the legend would be empty | add `label="..."` to each plotting call |
| `fig.savefig("charts/sales.png")` | `FileNotFoundError: [Errno 2] No such file or directory: 'charts/sales.png'` | the folder `charts` does not exist; `savefig` does not create folders | create it first with `Path("charts").mkdir(exist_ok=True)` |
| `plt.show()` then `fig.savefig(...)` | no error, but the saved image is blank | closing the window discarded the figure | call `savefig()` before `show()` |
| a script with no `plt.show()` | no error, but no window appears | scripts do not display figures automatically | end the script with `plt.show()` |

---

## Summary

```python
import matplotlib.pyplot as plt                  # standard import and alias

fig, ax = plt.subplots(figsize=(8, 4.5))         # one figure, one axes
ax.plot(x, y, marker="o", linestyle="--", label="Series A")   # line chart
ax.bar(categories, values)                       # vertical bar chart
ax.barh(categories, values)                      # horizontal bar chart
ax.scatter(x, y, alpha=0.6)                      # scatter plot
ax.hist(values, bins=20, edgecolor="white")      # histogram

ax.set_title("Title")                            # labels and titles
ax.set_xlabel("X (unit)")
ax.set_ylabel("Y (unit)")
ax.set_xlim(0, 10)  ax.set_ylim(0, 100)          # axis ranges
ax.set_xticks([1, 2, 3])                         # tick positions
ax.legend()  ax.grid(alpha=0.3)                  # legend and grid
ax.axvline(x)  ax.axhline(y)                     # reference lines
ax.annotate("text", xy=(x, y), xytext=(x2, y2), arrowprops={"arrowstyle": "->"})
bars = ax.bar(...); ax.bar_label(bars, fmt="%.1f")   # value labels on bars
ax.invert_yaxis()                                # first barh category on top

fig, axes = plt.subplots(2, 2, figsize=(10, 7))  # grid; axes[row, col]
fig, axes = plt.subplots(1, 3, sharey=True)      # row; axes[i], shared y-axis
fig.suptitle("Figure title")
fig.tight_layout()                               # fix overlapping labels

fig.savefig(path, dpi=150, bbox_inches="tight")  # save BEFORE plt.show()
plt.close(fig)                                   # free memory
plt.show()                                       # open the window

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"   # data path from a my-code script
series.plot(kind="hist", bins=15)                # quick pandas plot, returns an axes
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the difference between a figure and an axes?

**2.** This code raises an error. What is the correct line?

```python
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 6])
ax.ylabel("Score")
```

**3.** Which chart type would you use for each question?
(a) How did monthly revenue change during the year?
(b) Which of six cities has the most delivery partners?
(c) How are the ages of 10,000 customers spread?
(d) Do houses with more floor area sell for higher prices?

**4.** `fig, axes = plt.subplots(2, 3)`. What is `axes.shape`, and how do you select the axes in the second row, third column?

**5.** A script calls `plt.show()` and then `fig.savefig("chart.png")`. The PNG file is created, but it is blank. Why?

<details>
<summary>Answers</summary>

1. A figure is the whole image or window. An axes is one plotting area inside the figure, with its own x-axis, y-axis, title and data. A figure can contain several axes.
2. `ax.set_ylabel("Score")`. Axes methods that set text use the `set_` prefix.
3. (a) line chart, (b) bar chart, sorted by value, (c) histogram, (d) scatter plot.
4. `(2, 3)`. The axes is `axes[1, 2]`, because indexes start at 0.
5. Closing the window opened by `plt.show()` discards the figure, so `savefig()` saves an empty figure. Call `savefig()` before `plt.show()`.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
