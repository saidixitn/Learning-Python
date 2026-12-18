# Day 23: Statistical Visualisation with Seaborn

Seaborn is a statistical visualisation library built on Matplotlib. You pass it a DataFrame and column names, and a single call groups the rows, computes the statistics (counts, means, confidence intervals, density estimates, regression lines) and draws a labelled chart. On Day 22 you built each chart element by hand; seaborn automates that work for the charts used most often in analysis.

These charts answer statistical questions: how the values of a column are distributed, how groups differ, and which columns are related. In data and machine learning projects they form the first pass over a new dataset, before any model is trained.

**Time:** about 3 to 4 hours

## Objectives

By the end of this lesson you will be able to:

- Install seaborn and set a theme
- Explain long-form data and the `data=`, `x=`, `y=` and `hue=` parameters
- Tell axes-level functions from figure-level functions
- Plot distributions with `histplot()`, `kdeplot()` and `displot()`
- Compare groups with `countplot()`, `barplot()`, `boxplot()` and `violinplot()`
- Read a box plot: median, quartiles, IQR, whiskers and outliers
- Show relationships with `scatterplot()`, `regplot()` and `lineplot()`
- Draw a correlation heatmap and read it correctly
- Draw a pair plot to see many relationships at once
- Put seaborn charts in Matplotlib subplots and save them

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Seaborn** | A statistical visualisation library built on Matplotlib that plots directly from DataFrames | `import seaborn as sns` |
| **Long-form data** | One row per observation and one column per variable; also called **tidy data** | one row per student |
| **Wide-form data** | One variable spread across several columns | one column per month |
| **Semantic mapping** | Assigning a column to a visual property of the marks, such as colour, marker shape or size | `hue="gender"` |
| **Hue** | The parameter that maps a column to colour | `hue="internet_access"` |
| **Theme** | Default styles for background, grid, fonts and colours | `sns.set_theme(style="whitegrid")` |
| **Colour palette** | The list of colours seaborn uses for groups | `palette="colorblind"` |
| **Axes-level function** | Draws on one Matplotlib axes and returns it | `sns.histplot()` |
| **Figure-level function** | Creates its own whole figure, possibly with several axes | `sns.displot()` |
| **Facet** | One of several small charts that show the same plot for different subsets of the data | one histogram per gender |
| **Kernel density estimate (KDE)** | A smooth estimate of a variable's probability density, built by summing a small curve placed on each value | `kde=True` |
| **Density** | A histogram scale on which the bars' total area is 1, so groups of different sizes can be compared | `stat="density"` |
| **Count plot** | A bar chart of how many rows are in each category | `sns.countplot()` |
| **Estimator** | The function that reduces each group to one number; the mean by default | `estimator="median"` |
| **Error bar** | A line on a bar or point that shows the uncertainty or spread of the value | the black line on a bar |
| **Confidence interval** | A range computed from a sample that, at the stated level (95% by default in seaborn), is expected to contain the true value | the error bar on a bar plot |
| **Box plot** | A chart that summarises a distribution by its median, quartiles, whiskers and outliers | `sns.boxplot()` |
| **Interquartile range (IQR)** | Q3 minus Q1: the range of the middle 50% of the values | 71 - 56 = 15 |
| **1.5 x IQR rule** | The standard outlier rule: a value more than 1.5 x IQR below Q1 or above Q3 is an outlier | limits 33.5 and 93.5 |
| **Whisker** | The line from the box to the furthest value that is not an outlier | the lines above and below the box |
| **Violin plot** | A mirrored KDE curve for each category, showing the full shape of the distribution | `sns.violinplot()` |
| **Strip plot** | A chart that draws every individual value as a dot in its category | `sns.stripplot()` |
| **Regression line** | The straight line that best fits the points of a scatter plot (least squares) | `sns.regplot()` |
| **Correlation matrix** | A table of the correlation for every pair of numeric columns | `df.corr()` |
| **Heatmap** | A grid of cells in which colour encodes each value | correlation heatmap |
| **Colormap** | A mapping from numbers to colours | `cmap="coolwarm"` |
| **Pair plot** | A grid of charts showing every pair of several columns | `sns.pairplot()` |
| **`FutureWarning`** | A warning that a feature will change or be removed in a future version | passing `palette` without `hue` |

## Recall

1. On Day 22, what is the difference between a figure and an axes?
2. Why must `fig.savefig()` be called before `plt.show()`?
3. What does `df["city"].value_counts()` return (Day 21)?

<details>
<summary>Answers</summary>

1. A figure is the whole image or window. An axes is one plotting area inside it, with its own x-axis, y-axis and title.
2. Closing the window opened by `plt.show()` discards the figure, so a later `savefig()` saves a blank image.
3. A Series with one entry per unique city, holding the number of rows for that city, sorted from most to least frequent.

</details>

---

## 1. What Seaborn Adds to Matplotlib

Seaborn is a high-level interface to Matplotlib: each function produces a complete statistical chart from a DataFrame. On Day 22, colouring a scatter plot by group took a loop over `groupby()`, one `scatter()` call and label per group, and a `legend()` call. In seaborn the same chart is one call:

```python
sns.scatterplot(data=students, x="study_hours_per_week", y="final_score", hue="internet_access")
```

Seaborn adds three things to Matplotlib:

1. **DataFrame input.** You pass the DataFrame as `data=` and refer to columns by name.
2. **Built-in statistics.** It groups rows and computes counts, means, confidence intervals, density curves and regression lines.
3. **Sensible defaults.** Themes, colour palettes, axis labels and legends are set automatically.

Seaborn does not replace Matplotlib. It draws on Matplotlib figures and axes, so `ax.set_title()`, `fig.tight_layout()` and `fig.savefig()` work on its charts as before.

### Installing seaborn

Activate your virtual environment, then install:

```
pip install seaborn==0.13.2
```

pip also installs Matplotlib, pandas and NumPy if they are missing. Add `seaborn==0.13.2` to your `requirements.txt`.

The standard import alias is `sns`:

```python
import seaborn as sns

print(sns.__version__)
```

Output:

```
0.13.2
```

---

## 2. Long-Form Data and the Basic Call

**Long-form data**, also called **tidy data**, is a table layout with one row per observation and one column per variable. Seaborn expects this layout. `student_performance.csv` already follows it: one row per student, one column per measured property.

| student_id | gender | study_hours_per_week | final_score |
|---|---|---|---|
| S001 | Female | 15.1 | 70 |
| S002 | Male | 11.0 | 61 |

**Wide-form data** spreads one variable across several columns, for example a sales table with one column per month (`jan`, `feb`, `mar`). Most seaborn features require long-form data; `df.melt()` converts a wide-form table to long form.

Every seaborn plotting function follows the same pattern (`function_name` stands for any function, such as `histplot`):

```python
sns.function_name(data=dataframe, x="column", y="column", hue="column", ax=ax)
```

| Parameter | Meaning |
|---|---|
| `data=` | the DataFrame |
| `x=`, `y=` | the column names for the two axes |
| `hue=` | a column whose values decide the colour |
| `ax=` | the Matplotlib axes to draw on; if left out, the current axes is used |

**Semantic mapping** is the assignment of a column to a visual property of the plotted marks. `hue=` maps a column to colour, `style=` to marker shape and `size=` to marker size. Seaborn chooses the colours or shapes and builds the legend.

### The first chart

Create `my-code/seaborn_first.py`:

```python
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
students = pd.read_csv(DATA_DIR / "student_performance.csv")

sns.set_theme(style="whitegrid")

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.histplot(data=students, x="final_score", bins=20, kde=True, ax=ax)
ax.set_title("Distribution of final scores")
print(type(ax))
plt.show()
```

Output:

```
<class 'matplotlib.axes._axes.Axes'>
```

![Seaborn histogram of final scores with a smooth density curve on top](images/01-histplot-kde.png)

How it works:

- The data path is built from `__file__`, as on Day 22. All later examples use this `students` DataFrame.
- `sns.set_theme(style="whitegrid")` sets the look of every chart created after it.
- `sns.histplot()` draws the histogram on the axes passed as `ax=`. The x-axis label `final_score` comes from the column name.
- `kde=True` adds the smooth curve, explained in Section 4.
- `ax` is an ordinary Matplotlib axes, so `ax.set_title()` works.

---

## 3. Themes, Contexts and Palettes

A **theme** is a set of default styles for the background, grid lines, fonts and colours. `sns.set_theme()` applies to every chart created after it, so put it near the top of a script.

```python
sns.set_theme(style="whitegrid", context="notebook", palette="colorblind")
```

| Parameter | Options | Effect |
|---|---|---|
| `style` | `"white"`, `"dark"`, `"whitegrid"`, `"darkgrid"`, `"ticks"` | background colour and grid lines |
| `context` | `"paper"`, `"notebook"`, `"talk"`, `"poster"` | the scale of fonts and lines, from smallest to largest |
| `palette` | `"deep"` (default), `"colorblind"`, `"muted"`, `"pastel"`, `"Set2"` and others | the colours used for groups |

The same histogram in three styles:

![The same histogram drawn with the white, whitegrid and darkgrid styles](images/02-themes.png)

Guidance:

- `"whitegrid"` suits most analysis charts, because grid lines help the reader estimate values.
- `"white"` or `"ticks"` suit printed reports.
- `context="talk"` suits slides, because the text is larger.
- A **colour palette** is the list of colours assigned to groups. Roughly 1 in 12 men and 1 in 200 women have some form of colour vision deficiency. The `"colorblind"` palette uses colours that stay distinguishable for them, which makes it a sensible default for charts that other people will read.

To return to Matplotlib's own defaults, call `sns.reset_defaults()`.

---

## 4. Distribution Plots

A distribution plot shows how the values of one variable are spread: where they cluster, how wide the range is, and whether the shape is symmetric or skewed.

### Kernel density estimate

A **kernel density estimate (KDE)** is a smooth curve that estimates the probability density of a variable. Seaborn places a small bell-shaped curve, the kernel, on every data point and sums them, so the curve is high where many values lie close together. A histogram depends on the choice of bins (Day 22); a KDE has no bins, but it depends on the bandwidth, the width of each kernel, which `bw_adjust=` scales.

The KDE in the first chart has the same shape as the bars: one peak near 65, with values from about 35 to 90. Because it is an estimate, the curve can extend slightly beyond the real minimum and maximum.

### Comparing groups of different sizes

To compare the score distribution of students with and without internet access, use `hue`:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.histplot(
    data=students,
    x="final_score",
    hue="internet_access",
    stat="density",
    common_norm=False,
    element="step",
    ax=ax,
)
ax.set_title("Final score by internet access")
plt.show()
```

Output:

![Two step histograms: the No group is centred lower than the Yes group](images/03-hist-hue.png)

The groups have very different sizes: 346 students with access and 57 without. With raw counts, the smaller group's bars would be too short to compare shapes. Three parameters address this:

- `stat="density"` scales the bars so that each histogram's total area is 1. The y-axis shows a **density** instead of a count, so the shapes can be compared.
- `common_norm=False` scales each group separately. With the default `True`, both groups together would have an area of 1, and the small group would still look small.
- `element="step"` draws outlines instead of filled bars, so overlapping groups stay readable.

The same comparison as KDE curves:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.kdeplot(data=students, x="final_score", hue="internet_access", common_norm=False, fill=True, ax=ax)
ax.set_title("Final score by internet access (KDE)")
plt.show()
```

Output:

![Two filled density curves; the No curve is shifted to the left of the Yes curve, which peaks near 65](images/04-kde-hue.png)

Reading the chart: the curve for students without internet access sits about 6 points to the left. Section 5 measures this difference.

### Axes-level and figure-level functions

Seaborn functions come in two kinds. An **axes-level function** draws on one Matplotlib axes and returns it. A **figure-level function** creates its own figure, which can contain several axes, and returns a seaborn grid object.

| | Axes-level function | Figure-level function |
|---|---|---|
| Examples | `histplot`, `kdeplot`, `boxplot`, `scatterplot`, `heatmap` | `displot`, `catplot`, `relplot`, `pairplot`, `lmplot` |
| Draws on | one existing axes (`ax=`) | a new figure that it creates itself |
| Returns | a Matplotlib `Axes` | a seaborn grid object (`FacetGrid` or `PairGrid`) |
| Can split into several charts | no | yes, with `col=` and `row=` |
| Size set with | `plt.subplots(figsize=...)` | `height=` and `aspect=` (width = height x aspect) |

A figure-level function can split the data into **facets**: small charts that show the same plot for different subsets of the data.

```python
g = sns.displot(data=students, x="final_score", col="gender", bins=20, height=3.5, aspect=1.2)
print(type(g))
plt.show()
```

Output:

```
<class 'seaborn.axisgrid.FacetGrid'>
```

![Two histograms side by side, one for Female and one for Male students, with similar shapes](images/05-displot-col.png)

`col="gender"` creates one chart per gender. Both facets share the same axis ranges, so their shapes can be compared directly; here the two distributions are very similar.

A figure-level function creates its own figure, so it does not accept `ax=`. It returns a grid, not an axes, so axes methods such as `set_xlabel()` do not exist on it. Use the grid's own methods: `g.set_axis_labels("Final score", "Students")`, `g.set_titles("{col_name}")` and `g.savefig(path)`.

In practice, use an axes-level function when you build your own layout with `plt.subplots()`, and a figure-level function when you want seaborn to split the data into facets.

---

## 5. Categorical Plots: Comparing Groups

A categorical plot places the values of a categorical column on one axis and shows a row count or a numeric column for each category on the other. These are the charts used to compare groups, for example customers by region or orders by payment method.

### Count plot

A **count plot** is a bar chart of the number of rows in each category. Seaborn does the counting, so no `value_counts()` call is needed first.

```python
print(students["internet_access"].value_counts())

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.countplot(data=students, x="internet_access", order=["Yes", "No"], ax=ax)
ax.set_title("Students by internet access")
plt.show()
```

Output:

```
internet_access
Yes    346
No      57
Name: count, dtype: int64
```

![Count plot with two bars: 346 students with internet access and 57 without](images/06-countplot.png)

`order=` sets the order of the categories. Without it, seaborn uses the order in which the values first appear in the data.

### Bar plot: an estimate with an error bar

`sns.barplot()` does not count rows. It reduces each category to one number with an **estimator**, the mean by default, and draws an **error bar** that shows the uncertainty of that number.

```python
print(students.groupby("gender")["final_score"].mean().round(2))

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.barplot(data=students, x="gender", y="final_score", ax=ax)
ax.set_title("Average final score by gender (95% confidence interval)")
plt.show()
```

Output:

```
gender
Female    64.28
Male      63.42
Name: final_score, dtype: float64
```

![Two bars of almost equal height, about 64, with overlapping black error bars](images/07-barplot.png)

The bar heights are the two printed means. The black line on each bar is a 95% **confidence interval**: a range constructed so that, across repeated samples, 95% of such ranges contain the true mean. The data is a sample of students, and a different sample would give slightly different means; the interval shows how much the estimate could vary.

Interpretation: the two intervals overlap almost completely. The 0.86-point difference is small relative to the uncertainty, so this data gives no evidence that gender is related to the final score.

Useful options:

| Option | Effect |
|---|---|
| `estimator="median"` | uses the median instead of the mean |
| `errorbar=("ci", 95)` | the default: a 95% confidence interval |
| `errorbar="sd"` | shows one standard deviation, the typical spread of single values |
| `errorbar=None` | no error bar |

Seaborn computes the interval by **bootstrapping**: it resamples the data with replacement many times and recomputes the mean each time. Because the resampling is random, the error bars can differ slightly between runs; pass `seed=0` to make them reproducible.

### Box plot

A **box plot** summarises a distribution with five values: the lower whisker end, Q1, the median, Q3 and the upper whisker end, plus any outliers as separate points. It is the standard chart for comparing the spread of a numeric column across groups.

```python
summary = students.groupby("internet_access")["final_score"].describe()
print(summary[["min", "25%", "50%", "75%", "max"]])

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.boxplot(data=students, x="internet_access", y="final_score", order=["Yes", "No"], ax=ax)
ax.set_title("Final score by internet access")
plt.show()
```

Output:

```
                  min   25%   50%    75%   max
internet_access                               
No               33.0  51.0  59.0  66.00  79.0
Yes              34.0  57.0  65.0  71.75  91.0
```

![Two box plots; the box for No is lower than the box for Yes, and one low point is drawn separately](images/08-boxplot.png)

How to read a box plot, using the `No` group:

```
        |  79      <- upper whisker: the highest value that is not an outlier
        |
     +-----+  66   <- Q3: 75% of values are below this
     |     |
     |-----|  59   <- median (Q2): the middle value
     |     |
     +-----+  51   <- Q1: 25% of values are below this
        |
        |  33      <- lower whisker: the lowest value that is not an outlier
        o          <- outlier (if any): a single value drawn as a point
```

- The median (Day 19) is the middle value when the values are sorted. Half the students score below it.
- The quartiles (Day 20) split the sorted values into four equal parts. **Q1** (25%) is the bottom of the box and **Q3** (75%) is the top.
- The **interquartile range (IQR)** is Q3 - Q1, the height of the box. It holds the middle 50% of the students. For the `No` group, IQR = 66 - 51 = 15.
- The **whiskers** reach from the box to the furthest values within 1.5 x IQR of the box.
- Values beyond the whiskers are drawn as single points. They are outliers (Day 19): values far from most of the others.

The **1.5 x IQR rule** is the standard way to find outliers: a value more than 1.5 x IQR below Q1 or above Q3 is an outlier. You can calculate it yourself:

```python
q1 = students["final_score"].quantile(0.25)
q3 = students["final_score"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print(f"Q1 = {q1}, Q3 = {q3}, IQR = {iqr}")
print(f"Outlier limits: below {lower} or above {upper}")

outliers = students[(students["final_score"] < lower) | (students["final_score"] > upper)]
print(outliers[["student_id", "final_score"]])
```

Output:

```
Q1 = 56.0, Q3 = 71.0, IQR = 15.0
Outlier limits: below 33.5 or above 93.5
    student_id  final_score
396       S397           33
```

`quantile(0.25)` returns the value that 25% of the data is below. Across all students, one score (33) is below the lower limit.

The box plot works out limits for each group separately. The `Yes` group (Q1 = 57, Q3 = 71.75) has its lowest score, 34, drawn as an outlier. The `No` group's limits are 28.5 and 88.5, so its score of 33 is inside them and the whisker reaches it. An outlier is not always an error: a score of 33 is possible. On Day 24 you will decide whether an outlier is a mistake to fix or a real value to keep.

Reading the box plot: the median without internet access (59) is 6 points lower than with it (65), and the whole box is lower. Unlike the gender bar plot, this is a clear difference.

### Violin plot and strip plot

A box plot does not show the shape of a distribution or the number of values behind it. A **violin plot** draws a mirrored KDE curve around a centre line, so its width shows where values are common. A **strip plot** draws every individual value as a dot. Drawn together, they show both the shape and the sample size:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.violinplot(
    data=students, x="internet_access", y="final_score", order=["Yes", "No"],
    inner="quart", color="lightsteelblue", ax=ax,
)
sns.stripplot(
    data=students, x="internet_access", y="final_score", order=["Yes", "No"],
    color="black", size=2.5, alpha=0.4, ax=ax,
)
ax.set_title("Final score by internet access, every student shown")
plt.show()
```

Output:

![Two violins with individual students drawn as small dots; the No violin contains far fewer dots](images/09-violin-strip.png)

- `inner="quart"` draws dashed lines at the three quartiles inside each violin.
- Two seaborn calls with the same `ax=` draw on the same axes, one on top of the other.
- The strip plot shows what the box plot hides: the `No` group has far fewer students. Conclusions about small groups are less certain, which is why a small group has a wider confidence interval.

---

## 6. Relational Plots: How Two Numbers Relate

### Scatter plot with semantic mapping

![Semantic mapping assigns columns to visual properties. study_hours_per_week is mapped to x, the horizontal position; final_score to y, the vertical position; internet_access to both hue and style, so each group gets its own colour and marker shape. Seaborn builds the legend from the mapped column.](images/semantic-mapping.svg)

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.scatterplot(
    data=students,
    x="study_hours_per_week",
    y="final_score",
    hue="internet_access",
    style="internet_access",
    alpha=0.7,
    ax=ax,
)
ax.set_title("Study hours and final score")
plt.show()
```

Output:

![Scatter plot with two colours and two marker shapes for internet access](images/10-scatter-hue.png)

This is the chart from Day 22, Section 5, without the loop, per-group labels or `legend()` call. `style=` gives each group its own marker shape, so the groups remain distinguishable when the chart is printed in black and white.

### Regression line

A **regression line** is the straight line that best fits the points, in the sense that it minimises the sum of squared vertical distances from the points to the line. `sns.regplot()` draws the scatter plot and the fitted line together:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.regplot(
    data=students,
    x="previous_score",
    y="final_score",
    scatter_kws={"alpha": 0.4},
    line_kws={"color": "darkred"},
    ax=ax,
)
ax.set_title("Previous score and final score, with regression line")
plt.show()
```

Output:

![Scatter plot of previous score against final score with an upward red line and a shaded band](images/11-regplot.png)

- The line slopes upwards: students with higher previous scores tend to have higher final scores.
- The shaded band is the 95% confidence interval for the line. It is wider at the ends, where there are fewer points.
- `scatter_kws` and `line_kws` are dictionaries of options that seaborn passes to Matplotlib for the points and the line.

This line is a simple predictive model: given a `previous_score`, it returns an estimated `final_score`. On Day 25 you will fit the same kind of model with scikit-learn.

### Line plot with aggregation

When many rows share an x value, `sns.lineplot()` aggregates them: it draws the mean y value for each x value, with a 95% confidence band. `sleep_hours` has one decimal place, so round it to whole hours first to form groups:

```python
students["sleep_rounded"] = students["sleep_hours"].round()
print(students.groupby("sleep_rounded")["final_score"].agg(["count", "mean"]).round(1))

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.lineplot(data=students, x="sleep_rounded", y="final_score", marker="o", ax=ax)
ax.set_title("Average final score by hours of sleep")
ax.set_xlabel("Sleep per night (hours, rounded)")
ax.set_ylabel("Final score")
plt.show()
```

Output:

```
               count  mean
sleep_rounded             
4.0                1  61.0
5.0                6  64.0
6.0               94  63.9
7.0              145  65.7
8.0              132  62.9
9.0               16  56.2
10.0               2  50.0
```

![Line rising to a peak at 7 hours of sleep and falling after it, with a wide band at the ends](images/12-lineplot-sleep.png)

Reading the chart: the average score is highest around 7 hours of sleep and lower at 9 or 10 hours. The band is very wide at 4, 5 and 10 hours, because only 1, 6 and 2 students are in those groups; draw conclusions only from the part of the line backed by enough data. The 7 students with a missing `sleep_hours` value are excluded automatically.

---

## 7. Correlation and the Heatmap

### The correlation coefficient

The **Pearson correlation coefficient** (r), introduced on Day 19, is a number from -1 to 1 that measures how closely two numeric columns follow a straight-line relationship.

| Value of r | Meaning | Scatter plot looks like |
|---|---|---|
| close to 1 | strong positive relationship: when one rises, the other rises | points close to an upward line |
| close to 0 | no straight-line relationship | a shapeless cloud |
| close to -1 | strong negative relationship: when one rises, the other falls | points close to a downward line |

A common guide to strength, ignoring the sign: below 0.1 is negligible, 0.1 to 0.3 is weak, 0.3 to 0.5 is moderate, and above 0.5 is strong. These are conventions, not fixed thresholds; what counts as strong depends on the field.

### The correlation matrix

A **correlation matrix** is a table of the correlation between every pair of numeric columns. pandas computes it with `corr()`. Select the numeric columns first, because correlation is not defined for text columns:

```python
numeric_cols = ["study_hours_per_week", "attendance_pct", "previous_score", "sleep_hours", "final_score"]
corr = students[numeric_cols].corr()

print(corr["final_score"].drop("final_score").sort_values(ascending=False).round(2))
```

Output:

```
previous_score          0.63
study_hours_per_week    0.56
attendance_pct          0.42
sleep_hours            -0.11
Name: final_score, dtype: float64
```

`corr` is a 5 by 5 DataFrame. `corr["final_score"]` is the correlation of every column with the final score. `drop("final_score")` removes the column's correlation with itself, which is always 1.

### Drawing the matrix as a heatmap

A **heatmap** is a grid of cells in which colour encodes each cell's value. It is the standard way to display a correlation matrix:

```python
fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, square=True, ax=ax)
ax.set_title("Correlation between numeric columns")
fig.tight_layout()
plt.show()
```

Output:

![Correlation heatmap; red cells show positive correlations, blue cells negative ones](images/13-heatmap.png)

| Parameter | Effect |
|---|---|
| `annot=True` | writes the value in each cell |
| `fmt=".2f"` | formats the values with two decimal places |
| `cmap="coolwarm"` | the **colormap**: a mapping from numbers to colours. `"coolwarm"` is blue for negative, white near zero and red for positive |
| `vmin=-1, vmax=1` | fixes the colour scale to the full range of r, so 0 is always the neutral colour |
| `square=True` | makes the cells square |

The diagonal is always 1.00, and the two triangles are mirror images: (A, B) equals (B, A). Read only one triangle.

### Interpreting correlations correctly

1. **The strongest links with the final score** are the previous score (0.63), study hours (0.56) and attendance (0.42). These are the first input columns to try in a model that predicts the final score.
2. **Correlations between inputs matter too.** Study hours and attendance correlate at 0.58: students who study more also attend more. When two inputs move together, it is hard to separate their effects.
3. **Correlation is not causation.** A correlation shows that two values move together, not that one causes the other. A third variable can drive both: motivated students may both study more and attend more, so neither habit alone explains the score. A variable of this kind is called a confounder; Day 24 shows how to check for one.
4. **Correlation only measures straight-line patterns.** Sleep and score correlate at only -0.11, yet the line plot in Section 6 showed a clear pattern: scores rise up to 7 hours of sleep and then fall. A rise followed by a fall largely cancels out in r, so always check the chart as well as the coefficient.

---

## 8. Pair Plot

A **pair plot** is a grid of charts with one cell for every pair of the selected columns: scatter plots off the diagonal and each column's distribution on the diagonal. It shows many relationships at once, which is why it is often one of the first charts drawn for a new dataset.

```python
g = sns.pairplot(
    data=students,
    vars=["study_hours_per_week", "attendance_pct", "previous_score", "final_score"],
    hue="internet_access",
    height=2,
    plot_kws={"alpha": 0.5, "s": 15},
)
print(type(g))
g.figure.suptitle("Pairwise relationships", y=1.02)
plt.show()
```

Output:

```
<class 'seaborn.axisgrid.PairGrid'>
```

![A 4 by 4 grid of scatter plots, with density curves on the diagonal](images/14-pairplot.png)

How to read it:

- Each cell off the diagonal is a scatter plot: the column named below it is x, the column named to its left is y.
- Each diagonal cell shows one column's distribution. With `hue`, it shows one KDE curve per group.
- The cells above the diagonal show the same pairs as the cells below it, with the axes swapped.
- `vars=` picks the columns. 4 columns give 16 cells; 10 columns would give 100, too many to read.
- `height=2` makes each cell 2 inches. `plot_kws` passes options to the scatter plots; `s` is the marker size.
- `pairplot()` is figure-level and returns a `PairGrid`. `g.figure` is its Matplotlib figure, and `y=1.02` puts the title just above the grid.

Compare the bottom row with the correlation matrix: the clearer the upward pattern, the higher the correlation. `previous_score` and `study_hours_per_week` show almost no pattern, which matches their correlation of 0.01.

---

## 9. Combining Seaborn with Matplotlib, and Saving

Axes-level functions accept `ax=`, so they can be placed in any Matplotlib subplot grid and mixed with Matplotlib calls:

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

sns.boxplot(data=students, x="gender", y="final_score", hue="gender", legend=False, ax=axes[0])
axes[0].set(title="Final score by gender", xlabel="", ylabel="Final score")

sns.regplot(data=students, x="attendance_pct", y="final_score", scatter_kws={"alpha": 0.4}, ax=axes[1])
axes[1].set(title="Attendance and final score", xlabel="Attendance (%)", ylabel="Final score")

fig.suptitle("Two views of the student data")
fig.tight_layout()
plt.show()
```

Output:

![Left: box plots of final score by gender in two colours. Right: attendance against final score with a regression line](images/15-combined.png)

- `ax.set(title=..., xlabel=..., ylabel=...)` sets several labels in one call, like `set_title()`, `set_xlabel()` and `set_ylabel()` together.
- `xlabel=""` removes the label `gender`, because the category names already explain the axis.
- `hue="gender", legend=False` gives each box its own colour with no legend; this is how seaborn 0.13 colours categories. Passing `palette=` without `hue=` still works but raises a `FutureWarning`, a warning that a feature will change or be removed in a future version. Fix such warnings when they appear, before an upgrade turns them into errors.

### Saving seaborn charts

| Function kind | Save with |
|---|---|
| axes-level, with your own `fig` | `fig.savefig(path, dpi=150, bbox_inches="tight")` |
| axes-level, without a `fig` variable | `ax.figure.savefig(path, ...)` |
| figure-level (`displot`, `pairplot`, ...) | `g.savefig(path, dpi=150)` |

The rules from Day 22 still apply: save before `plt.show()`, and close figures in loops with `plt.close(fig)`.

---

## 10. Choosing a Seaborn Plot

| Question | Plot | Function |
|---|---|---|
| How is one numeric column distributed? | histogram, KDE | `histplot`, `kdeplot`, `displot` |
| How is a numeric column distributed in each group? | box plot, violin plot, histogram with `hue` | `boxplot`, `violinplot`, `histplot(hue=...)` |
| How many rows are in each category? | count plot | `countplot` |
| What is the average of a numeric column per group, and how certain is it? | bar plot with error bars | `barplot` |
| How are two numeric columns related? | scatter plot, regression line | `scatterplot`, `regplot` |
| How does the average change along an ordered x value? | line plot | `lineplot` |
| Which numeric columns are related to which? | correlation heatmap | `heatmap(df.corr())` |
| What do all pairwise relationships look like? | pair plot | `pairplot` |
| The same chart for each subset of the data | facets | `displot`, `catplot`, `relplot` with `col=` |

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `sns.histplot(data=students, x="Final_Score")` | `ValueError: Could not interpret value `Final_Score` for `x`. An entry with this name does not appear in `data`.` | the column name is misspelled; names are case-sensitive | check `students.columns` and use the exact name |
| `sns.heatmap(students.corr())` | `ValueError: could not convert string to float: 'S001'` | `corr()` was called on text columns | select numeric columns first, or use `students.corr(numeric_only=True)` |
| `sns.displot(data=students, x="final_score", ax=ax)` | `UserWarning: `displot` is a figure-level function and does not accept the ax= parameter. You may wish to try histplot.` | figure-level functions create their own figure | use the axes-level `sns.histplot(..., ax=ax)` |
| `g = sns.pairplot(...)` then `g.set_title("...")` | `AttributeError: 'PairGrid' object has no attribute 'set_title'` | a grid object is not an axes | `g.figure.suptitle("...")` |
| `g = sns.displot(...)` then `g.set_xlabel("...")` | `AttributeError: 'FacetGrid' object has no attribute 'set_xlabel'. Did you mean: 'set_xlabels'?` | a grid object has its own methods | `g.set_axis_labels("x label", "y label")` |
| `sns.boxplot(data=students, x="gender", y="final_score", palette="Set2")` | `FutureWarning: Passing `palette` without assigning `hue` is deprecated and will be removed in v0.14.0. Assign the `x` variable to `hue` and set `legend=False` for the same effect.` | seaborn 0.13 links colours to `hue` | add `hue="gender", legend=False` |
| `sns.set_theme(style="grid")` | `ValueError: style must be one of white, dark, whitegrid, darkgrid, ticks` | invalid style name | use one of the listed names |
| `sns.countplot(data=students, x="internet_access")` with no `order=` | no error, but the bar order follows the data | seaborn uses the order of first appearance | pass `order=[...]` |

---

## Summary

```python
import seaborn as sns                                   # standard alias
sns.set_theme(style="whitegrid", context="notebook", palette="colorblind")

# Distributions
sns.histplot(data=df, x="col", bins=20, kde=True, ax=ax)
sns.histplot(data=df, x="col", hue="group", stat="density", common_norm=False, element="step", ax=ax)
sns.kdeplot(data=df, x="col", hue="group", common_norm=False, fill=True, ax=ax)
g = sns.displot(data=df, x="col", col="group")          # figure-level, facets

# Categories
sns.countplot(data=df, x="group", order=[...], ax=ax)   # rows per category
sns.barplot(data=df, x="group", y="num", ax=ax)         # mean + 95% CI
sns.boxplot(data=df, x="group", y="num", ax=ax)         # median, quartiles, outliers
sns.violinplot(data=df, x="group", y="num", inner="quart", ax=ax)
sns.stripplot(data=df, x="group", y="num", alpha=0.4, ax=ax)

# Relationships
sns.scatterplot(data=df, x="a", y="b", hue="group", style="group", ax=ax)
sns.regplot(data=df, x="a", y="b", ax=ax)               # scatter + regression line
sns.lineplot(data=df, x="ordered", y="num", marker="o", ax=ax)   # mean per x + CI

# Correlation
corr = df[numeric_cols].corr()                          # correlation matrix
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
g = sns.pairplot(data=df, vars=[...], hue="group")      # all pairs

# Outliers with the 1.5 x IQR rule
values = df["num"]
q1, q3 = values.quantile(0.25), values.quantile(0.75)
iqr = q3 - q1
outliers = df[(values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr)]

ax.set(title="...", xlabel="...", ylabel="...")         # several labels at once
fig.savefig(path, dpi=150, bbox_inches="tight")         # axes-level
g.savefig(path, dpi=150)                                # figure-level
```

---

## Self-Check

Answer each question before opening the answers.

**1.** What is the difference between `sns.countplot(data=df, x="city")` and `sns.barplot(data=df, x="city", y="price")`?

**2.** A box plot for delivery times shows Q1 = 22 minutes and Q3 = 34 minutes. What is the IQR, and above which value is a delivery time drawn as an outlier?

**3.** Why does `sns.displot(..., ax=ax)` not draw on your axes, and what should you use instead?

**4.** The correlation between hours spent on social media and exam score in a survey is -0.45. A news article concludes: "Social media lowers exam scores." What is wrong with this conclusion?

**5.** The correlation between two columns is 0.02, so a colleague says they are unrelated. What should you check before agreeing?

<details>
<summary>Answers</summary>

1. `countplot` counts the rows in each city. `barplot` calculates the mean price in each city and draws a 95% confidence interval on each bar.
2. IQR = 34 - 22 = 12 minutes. The upper limit is 34 + 1.5 x 12 = 52 minutes, so any delivery longer than 52 minutes is drawn as an outlier.
3. `displot` is a figure-level function: it creates its own figure and ignores `ax=` with a warning. Use the axes-level `histplot` (or `kdeplot`) with `ax=ax`.
4. Correlation is not causation. The data shows that the two values move together, not that one causes the other. A third factor, such as free time or sleep, could affect both.
5. Draw a scatter plot or line plot. The correlation coefficient only measures straight-line relationships, so a curved relationship, such as a rise followed by a fall, can have a correlation near zero.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
