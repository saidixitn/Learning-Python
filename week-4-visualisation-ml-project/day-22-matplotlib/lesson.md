# Day 22: Data Visualisation with Matplotlib

Matplotlib is the standard plotting library for Python. It turns lists, NumPy arrays and DataFrame columns into charts, which you can display in a window or save as image files. Seaborn (Day 23) and the `.plot()` method of pandas are built on top of it, so the objects and methods in this lesson carry over to both.

In data and machine learning work, charts have two main uses: inspecting a dataset before you build a model, and reading a model's behaviour afterwards, for example a training curve that shows when the model stops improving. This lesson covers line charts, bar charts, scatter plots and histograms, several charts in one figure, and saving charts to files.

**Time:** about 3 to 4 hours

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
| **Data visualisation** | The representation of data as charts, so that patterns, outliers and relationships become visible | a chart of sales per month |
| **Matplotlib** | The standard plotting library for Python; seaborn and pandas plotting are built on it | `import matplotlib.pyplot as plt` |
| **`pyplot`** | The Matplotlib module that creates figures and provides plotting functions | `plt.subplots()` |
| **Figure** | The top-level container of a chart: the whole image or window. It holds one or more axes | `fig` |
| **Axes** | One plotting area inside a figure, with its own x-axis, y-axis, title and data | `ax` |
| **x-axis / y-axis** | The two number lines of an axes: horizontal (x) and vertical (y). Not the same as a NumPy axis (Day 18) | `ax.set_xlabel("Epoch")` |
| **Object-oriented interface** | Creating `fig` and `ax` objects and calling methods on them | `ax.plot(x, y)` |
| **Pyplot interface** | Calling `plt` functions that act on the "current" axes | `plt.plot(x, y)` |
| **Line chart** | Points joined by lines, used for values that change over an ordered sequence such as time | loss per epoch |
| **Bar chart** | Rectangles whose lengths represent values for separate categories | orders per weekday |
| **Scatter plot** | One dot per record, placed by two numeric values, used to show a relationship | study hours vs score |
| **Histogram** | Bars that count how many values fall into each range of a numeric column | spread of exam scores |
| **Distribution** | How the values of a variable are spread: where they cluster and how widely they range | most scores lie between 50 and 75 |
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

**Data visualisation** is the representation of data as charts, so that patterns, outliers and relationships become visible. It complements summary statistics, which compress a column into a few numbers and hide detail. Two classes can both have a mean score of 64: in one, every student scores between 60 and 68; in the other, half score 40 and half score 88. The **distribution** (how the values are spread) is completely different, and a histogram shows the difference immediately.

In data and AI projects, charts are used at three stages:

| Stage | Typical question | Typical chart |
|---|---|---|
| Before modelling | What does the data look like? Are there errors or extreme values? | histogram, scatter plot |
| During training | Is the model still improving, or has it started to overfit (memorise its training data instead of learning general patterns)? | line chart of loss per epoch |
| Reporting | Which group performs best? What changed this month? | bar chart, line chart |

**Matplotlib** is the standard plotting library for Python. Most other Python plotting tools, including seaborn (Day 23) and the `.plot()` method of pandas, use it underneath.

### Installing Matplotlib

Activate the virtual environment you created on Day 12, then install Matplotlib with `pip`:

```
pip install matplotlib==3.11.2
```

This lesson also uses pandas (Day 20). If it is not installed yet, run `pip install pandas==3.1.2`. Add both packages, with their versions, to `requirements.txt` (Day 12).

Check the installation:

```python
import matplotlib

print(matplotlib.__version__)
```

Output:

```
3.11.2
```

If you see `ModuleNotFoundError: No module named 'matplotlib'`, the virtual environment is not active. Activate it and install again.

---

## 2. The Figure and the Axes

Every Matplotlib chart is built from two objects, a figure and one or more axes:

![A Matplotlib figure is the whole canvas. The axes inside it is the chart area, with a title, x axis label, y axis label, tick marks and a legend.](images/figure-axes.svg)

- A **Figure** is the top-level container: the whole image, or the whole window on screen. It controls the overall size, the figure title and saving to a file.
- An **Axes** is one plotting area inside the figure, with its own **x-axis** (horizontal), **y-axis** (vertical), title and data. A figure can contain one axes or many. Almost all drawing methods, such as `plot()`, `bar()` and `set_title()`, are methods of an axes.

"Axes" is both singular and plural: one axes, two axes. It is not the same as the x-axis and y-axis, which are the two number lines inside an axes, and it is unrelated to the NumPy `axis` argument of Day 18.

### Your first chart

The module you use is `matplotlib.pyplot`, imported as `plt`. This alias is a universal convention in documentation and in production code.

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

1. `plt.subplots()` creates a figure with one axes inside it and returns both. Tuple unpacking (Day 5) names them `fig` and `ax`.
2. `ax.plot(x, y)` draws a line through the points `(1, 0.92)`, `(2, 0.61)` and so on. The first list gives the x positions, the second the y positions. Both must have the same length.
3. `plt.show()` opens a window with the figure. The script waits here until you close the window. Without `plt.show()`, a script displays nothing.

The data is a **training loss**. A machine learning model is a program that learns a pattern from example data and uses it to make predictions. Training loss measures how wrong those predictions are, and it is recorded after each **epoch**, one full pass over the training data. Lower is better. You will train your own models on Days 25 and 26.

### Two interfaces: object-oriented and pyplot

Matplotlib has two programming interfaces that produce the same charts.

```python
# Object-oriented interface: create objects, call their methods
fig, ax = plt.subplots()
ax.plot(epochs, train_loss)
ax.set_title("Training loss")

# Pyplot interface: call plt functions that act on the current axes
plt.plot(epochs, train_loss)
plt.title("Training loss")
```

In the **object-oriented interface** you create `fig` and `ax` and call methods on them. In the **pyplot interface** you call `plt` functions, and Matplotlib keeps track of a hidden "current" axes.

The pyplot style is shorter for a single quick chart. The object-oriented style is clearer when a figure has several axes, because every line states which axes it changes. The Matplotlib documentation recommends it for scripts, and this course uses it. You will still meet `plt.plot()` in tutorials and notebooks, so you need to be able to read both.

The method names differ between the two. With pyplot you write `plt.title()`, `plt.xlabel()` and `plt.ylabel()`; on an axes you write `ax.set_title()`, `ax.set_xlabel()` and `ax.set_ylabel()`. Using a pyplot name on an axes raises an error (see Common Errors).

---

## 3. Line Charts

A **line chart** is a sequence of data points connected by straight lines in order of their x values. Use it when the x values have a natural order, usually time: temperature per hour, sales per month, loss per epoch.

The chart in Section 2 has no title and no labels, so a reader cannot tell what it shows. A chart should be readable without its author present: it needs a title, labelled axes and, when it shows more than one series, a legend. The next example plots training loss and validation loss together. **Validation loss** is the same measure computed on data the model did not train on, so it indicates how well the model performs on new data.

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

Reading the chart: training loss falls at every epoch. Validation loss stops improving after epoch 6 and then rises, which means the model has started to memorise the training data instead of learning general patterns. This is called overfitting, and a loss curve like this is the standard way to detect it. Day 26 covers it in detail.

### Reference lines and annotations

A reference line marks a fixed value, such as a target or the best epoch. An **annotation** is text placed on the chart, optionally with an arrow, that points at a specific feature:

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
- `ax.annotate(text, xy=..., xytext=..., arrowprops=...)` places `text` at `xytext` and draws an arrow to the point `xy`. Both positions use the chart's data values.
- `ax.set_ylim(0, 1)` fixes the y-axis range. `ax.set_xlim()` does the same for the x-axis.

### Colours

The `color` argument accepts a colour name (`"steelblue"`, `"grey"`), a hex code (`"#1f77b4"`), or a one-letter code (`"r"` for red). The default colour cycle is designed so that adjacent series are distinguishable. Set colours explicitly only when they carry meaning, for example grey for a baseline and blue for the main result.

---

## 4. Bar Charts

A **bar chart** represents a value for each of several separate categories as the length of a bar. In the example below, a cloud kitchen (a kitchen that only prepares delivery orders) counts its orders per weekday to plan staff shifts.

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

- `ax.bar(categories, heights)` draws one bar per category. It returns the bars, stored here in `bars`.
- `ax.bar_label(bars)` writes each bar's value above it, so the reader does not have to guess it from the axis.
- `ax.set_ylim(0, 350)` leaves room above the tallest bar for its label.

Reading the chart: Saturday and Sunday have about 70 percent more orders than the Monday to Thursday average, and Friday is also well above it. The kitchen needs more staff from Friday to Sunday.

**A rule for bar charts:** the value axis must start at zero, because the length of a bar encodes its value. If the axis starts at 150, a bar of 300 looks more than seven times longer than a bar of 170 (150 units against 20), which misrepresents the data. Line charts do not need to start at zero, because the reader compares positions, not lengths.

### Horizontal bar charts

When category names are long, use a horizontal bar chart: the labels sit on the left and do not overlap. The figures below are illustrative, not survey data: the share of 200 data job postings that mention each skill.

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
- `fmt="%d%%"` writes each label as a whole number with a percent sign. In this older format style, `%d` means "integer" and `%%` means a plain `%`. `padding=3` adds a small gap between bar and label.
- `ax.invert_yaxis()` puts the first category at the top. By default, `barh` draws the first item at the bottom.
- `fig.tight_layout()` adjusts the spacing so long labels such as "Machine learning" are not cut off. Call it after everything else is added, before showing or saving.

Sort the categories by value, largest first, unless they have a natural order. A sorted chart lets the reader rank the categories without comparing bars one by one.

---

## 5. Plotting a Dataset: Scatter Plots

The examples so far used lists typed into the script. In practice, data is loaded from files. This course keeps its datasets in the `datasets/` folder at the root of the repository. Today you use `student_performance.csv`: 403 rows describing students, their study habits and their final exam score. `datasets/README.md` describes the columns.

### A path that works from any folder

A relative path such as `"../../../datasets/student_performance.csv"` starts from the **current working directory**: the folder your terminal is in, not the folder the script is in. Run the script from another folder and you get a `FileNotFoundError`.

The fix is to build the path from the script's own location. Python sets the variable **`__file__`** to the path of the running script.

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

`.resolve()` makes the path absolute first, so `.parents` can walk upwards reliably. The `/` operator joins path parts (Day 11). Names in capital letters, such as `DATA_DIR`, are constants by convention: set once, never changed.

The rest of this lesson assumes `students` has been loaded this way.

### Scatter plots

A **scatter plot** draws one dot per record, positioned by two numeric values: one on the x-axis and one on the y-axis. It shows whether two variables are related, in which direction, and how tightly the points follow a trend.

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

`ax.scatter(x, y)` accepts any sequence, including pandas Series. `alpha=0.6` makes the dots partly transparent, so areas where many dots overlap look darker.

Reading the chart: the cloud of points slopes upwards, so students who study more tend to score higher. The spread is wide, however: some students who study 6 hours score above 75, and some who study 13 hours score near 40. Study hours are related to the score but do not determine it on their own. On Day 23 you will measure the strength of this relationship with a single number, the correlation coefficient.

### Colouring points by group

To compare groups on one scatter plot, draw each group with a separate call and its own label. Iterating over `groupby()` yields pairs: the group name and a DataFrame that contains only that group's rows.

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

The loop runs twice: once with `access = "No"` and 57 rows, once with `access = "Yes"` and 346 rows. Each `ax.scatter()` call uses the next default colour, and the legend shows each `label`.

---

## 6. Histograms

A **histogram** shows the distribution of one numeric column. It divides the range of values into equal intervals called **bins**, counts the values that fall into each bin, and draws one bar per bin.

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
- **Unusual values:** bars far from the rest. Here there are a few very low scores, from 33 to 40.

A histogram resembles a bar chart but answers a different question. A bar chart compares separate categories, and its bars have gaps between them. A histogram describes one numeric column, its bars touch, and its x-axis is a continuous number line.

### What `hist()` calculates

`ax.hist()` returns the counts and the bin edges it used. With 5 bins the result is small enough to check by hand:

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

The lowest score is 33 and the highest is 91. Matplotlib splits this range into 5 equal bins of width 11.6. Ten students scored from 33 up to 44.6, 93 from 44.6 up to 56.2, and so on. `counts` and `edges` are NumPy arrays (Days 18 and 19); `patches` holds the drawn bars.

### Choosing the number of bins

The number of bins changes what the chart shows. Too few bins hide the shape of the distribution; too many split the data so finely that random variation dominates.

![The same final scores with 5, 20 and 80 bins side by side](images/09-bins-compare.png)

With 5 bins the chart shows too little detail. With 80 bins, many bins hold only one or two students and the overall shape is lost. For a few hundred rows, start with 10 to 30 bins, compare two or three values, and keep the one that shows the shape most clearly.

### Missing values

The `sleep_hours` column has 7 empty cells, which pandas reads as `NaN` (Day 21). `ax.hist()` and `ax.scatter()` skip `NaN` values without an error or warning, so a chart can silently use fewer rows than the dataset has. Check `df.isna().sum()` before plotting. On Day 24 you will decide how to handle these values.

---

## 7. Several Charts in One Figure: Subplots

A **subplot** is one axes in a grid of axes inside a single figure. Subplots let a reader compare related charts side by side. Pass the number of rows and columns to `plt.subplots()` to create the grid.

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

- With more than one axes, `plt.subplots()` returns a NumPy array of axes. Here its shape is `(3,)`, so the three axes are `axes[0]`, `axes[1]` and `axes[2]`.
- `zip(axes, [5, 20, 80])` pairs each axes with one bin count, so one loop draws all three charts.
- `sharey=True` gives all three axes the same y-axis range, so bar heights can be compared directly across charts.
- `fig.suptitle()` sets a title for the whole figure.

### A grid of charts: a dashboard

With two rows and two columns, the array has shape `(2, 2)`. You pick one axes with a row index and a column index, as in NumPy: `axes[0, 0]` is top left and `axes[1, 1]` is bottom right.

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

- `mean_by_access` is a Series (Day 21). Its index (`"No"`, `"Yes"`) gives the bar categories and its values give the bar heights.
- `color=["grey", "steelblue"]` passes one colour per bar.
- `fmt="%.1f"` writes each label with one decimal place.
- `fig.tight_layout()` stops the lower titles from overlapping the upper x-axis labels.

A figure like this is a small **dashboard**: several related charts arranged so that a reader can answer several questions from one image. An online learning platform, for example, could generate this overview for each class and include it in a weekly report to the teacher.

---

## 8. Saving Figures

Reports, README files and slides need charts as image files. `fig.savefig()` writes the figure to a file, and the file extension determines the format. To save the dashboard from Section 7, replace its final `plt.show()` line with this code (see "Call `savefig()` before `show()`" below for why):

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
| `dpi=150` | the resolution in **DPI** (dots per inch). A 10 by 7 inch figure at 150 DPI is 1500 by 1050 pixels. 100 is fine for screens; use 200 to 300 for print. |
| `bbox_inches="tight"` | trims empty space around the figure and keeps labels near the edge |
| `plt.close(fig)` | releases the memory used by the figure |

Common formats:

| Extension | Type | Use for |
|---|---|---|
| `.png` | raster image (pixels) | README files, slides, web pages |
| `.svg` | vector image (shapes that scale without blurring) | web pages, further editing |
| `.pdf` | vector document | printed reports, papers |

### Call `savefig()` before `show()`

When you close the window that `plt.show()` opened, Matplotlib discards the figure. A `savefig()` call after `plt.show()` then saves a blank white image. The correct order is: build the chart, save it, then show it.

### Close figures in loops

Every figure stays in memory until it is closed. A loop that creates 200 charts without closing them keeps all 200 in memory, and Matplotlib issues a warning once more than 20 figures are open. Call `plt.close(fig)` after saving each figure in a loop, for example when a script generates one chart per city or per product.

### Saving without a window: the backend

The **backend** is the part of Matplotlib that renders the chart, either in a window or to a file. A server, a scheduled job or a CI pipeline usually has no display, so no window can open. In that case, select the file-only backend `"Agg"` before importing `pyplot`:

```python
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
```

With `"Agg"`, `plt.show()` cannot open a window. It prints `UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown` and carries on. `savefig()` works normally, so leave out `plt.show()` in a file-only script. The images in this lesson were made this way.

---

## 9. Plotting Directly from pandas

pandas Series and DataFrames have a `.plot()` method that calls Matplotlib internally. It is convenient for quick checks during exploration:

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

`.plot()` returns a standard Matplotlib axes, so methods such as `set_xlabel()` still work on it. Other values for `kind` include `"line"`, `"bar"`, `"barh"` and `"scatter"`. Use `.plot()` for quick checks, and `fig, ax` when you need full control over the figure.

---

## 10. Choosing the Right Chart

Choose a chart by the question it has to answer, not by its appearance. Each basic chart type is suited to one kind of question:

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
4. Sort bar chart categories by value, unless they have a natural order such as weekdays.
5. Avoid pie charts and 3D charts. People compare lengths and positions well, but angles, areas and depth poorly. A sorted bar chart is clearer.
6. State in one sentence what the chart shows. If you cannot, the chart does not yet answer a clear question.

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
| a script with no `plt.show()` | no error, but no window appears | a script does not display figures unless it calls `plt.show()` | end the script with `plt.show()` |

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
ax.set_xlim(0, 10)                               # x-axis range
ax.set_ylim(0, 100)                              # y-axis range
ax.set_xticks([1, 2, 3])                         # tick positions
ax.legend()                                      # legend
ax.grid(alpha=0.3)                               # faint grid
ax.axvline(x)                                    # vertical reference line
ax.axhline(y)                                    # horizontal reference line
ax.annotate("text", xy=(x, y), xytext=(text_x, text_y), arrowprops={"arrowstyle": "->"})
bars = ax.bar(categories, values)
ax.bar_label(bars, fmt="%.1f")                   # value labels on bars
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
