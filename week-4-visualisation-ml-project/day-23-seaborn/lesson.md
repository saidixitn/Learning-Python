# Day 23: Statistical Visualisation with Seaborn

Yesterday you built every chart piece by piece: you grouped the data yourself, looped over the groups, chose colours and added the legend. Seaborn is a library built on top of Matplotlib that does this work for you. You give it a DataFrame and the names of the columns, and it groups, aggregates, colours and labels the chart in one function call. It is designed for **statistical** questions: how a variable is distributed, how groups differ, and how strongly two variables are related. This lesson covers distribution plots, categorical plots, relational plots, the correlation heatmap and the pair plot. These are the charts you will produce at the start of almost every machine learning project, to understand the data before you train a model on it.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Install seaborn and set a theme for all charts
- Explain long-form data and the `data=`, `x=`, `y=` and `hue=` parameters
- Distinguish axes-level functions from figure-level functions
- Plot distributions with `histplot()`, `kdeplot()` and `displot()`
- Compare groups with `countplot()`, `barplot()`, `boxplot()` and `violinplot()`
- Read a box plot: median, quartiles, interquartile range, whiskers and outliers
- Show relationships with `scatterplot()`, `regplot()` and `lineplot()`
- Calculate a correlation matrix, draw it as a heatmap and interpret it correctly
- Draw a pair plot to inspect many relationships at once
- Combine seaborn charts with Matplotlib subplots and save them

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Seaborn** | A statistical visualisation library built on Matplotlib that plots directly from DataFrames | `import seaborn as sns` |
| **Long-form data** | A table with one row per observation and one column per variable; also called **tidy data** | one row per student |
| **Wide-form data** | A table where one variable is spread across several columns | one column per month |
| **Semantic mapping** | Linking a column to a visual property such as colour, marker style or size | `hue="gender"` |
| **Hue** | The parameter that maps a column to colour | `hue="internet_access"` |
| **Theme** | A set of default styles for background, grid, fonts and colours | `sns.set_theme(style="whitegrid")` |
| **Colour palette** | The list of colours seaborn uses for groups | `palette="colorblind"` |
| **Axes-level function** | A seaborn function that draws on one Matplotlib axes and returns it | `sns.histplot()` |
| **Figure-level function** | A seaborn function that creates its own whole figure, possibly with several axes | `sns.displot()` |
| **Facet** | One of several small charts that show the same plot for different subsets of the data | one histogram per gender |
| **Kernel density estimate (KDE)** | A smooth curve that estimates the shape of a distribution | `kde=True` |
| **Density** | A y-axis scale for a histogram in which the total area of the bars is 1, so groups of different sizes can be compared | `stat="density"` |
| **Count plot** | A bar chart of how many rows fall into each category | `sns.countplot()` |
| **Estimator** | The function that summarises each group into one number, the mean by default | `estimator="median"` |
| **Error bar** | A line on a bar or point that shows the uncertainty of the estimate | the black line on a bar |
| **Confidence interval** | A range that is likely to contain the true value of an estimate; seaborn shows 95% by default | the error bar on a bar plot |
| **Box plot** | A chart that summarises a distribution with its median, quartiles and outliers | `sns.boxplot()` |
| **Interquartile range (IQR)** | The distance from Q1 to Q3; the range of the middle 50% of the values | 71 - 56 = 15 |
| **1.5 x IQR rule** | The standard outlier rule: a value more than 1.5 x IQR below Q1 or above Q3 is an outlier | limits 33.5 and 93.5 |
| **Whisker** | The line from the box to the furthest value that is not an outlier | the lines above and below the box |
| **Violin plot** | A box plot combined with a KDE curve, showing the full shape of the distribution | `sns.violinplot()` |
| **Strip plot** | A chart that draws every individual value as a dot within each category | `sns.stripplot()` |
| **Regression line** | The straight line that best fits the points of a scatter plot | `sns.regplot()` |
| **Correlation matrix** | A table of the correlation coefficient for every pair of numeric columns | `df.corr()` |
| **Heatmap** | A grid of coloured cells in which the colour represents the value | correlation heatmap |
| **Colormap** | A mapping from numbers to colours | `cmap="coolwarm"` |
| **Pair plot** | A grid of charts showing every pairwise relationship between several columns | `sns.pairplot()` |
| **`FutureWarning`** | A warning that a feature you use will change or be removed in a future version | passing `palette` without `hue` |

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

On Day 22, colouring a scatter plot by group took a `for` loop over `groupby()`, one `scatter()` call per group, a label for each group and a call to `legend()`. In seaborn the same chart is one call:

```python
sns.scatterplot(data=students, x="study_hours_per_week", y="final_score", hue="internet_access")
```

**Seaborn** is a statistical visualisation library built on Matplotlib. It adds three things:

1. **It reads DataFrames directly.** You pass the DataFrame as `data=` and refer to columns by name.
2. **It does the statistics.** It groups rows, calculates means, counts, confidence intervals, density curves and regression lines.
3. **It has better defaults.** Themes, colour palettes, axis labels and legends are set automatically.

Seaborn does not replace Matplotlib. Every seaborn chart is drawn on Matplotlib figures and axes, so everything you learned yesterday, such as `ax.set_title()`, `fig.tight_layout()` and `fig.savefig()`, still applies.

### Installing seaborn

Activate your virtual environment, then install:

```
pip install seaborn==0.13.2
```

Seaborn depends on Matplotlib, pandas and NumPy, so pip installs them too if they are missing. Add `seaborn==0.13.2` to your `requirements.txt`.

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

Seaborn expects **long-form data**, also called **tidy data**: one row per observation, and one column per variable. `student_performance.csv` is already in this form: each row is one student, and each column is one measured property.

| student_id | gender | study_hours_per_week | final_score |
|---|---|---|---|
| S001 | Female | 15.1 | 70 |
| S002 | Male | 11.0 | 61 |

The opposite is **wide-form data**, where one variable is spread across several columns, for example a sales table with one column per month (`jan`, `feb`, `mar`). Seaborn can draw some wide-form tables, but most of its features need long-form data. pandas can convert wide-form to long-form with `df.melt()`.

Every seaborn plotting function follows the same pattern:

```python
sns.function_name(data=dataframe, x="column", y="column", hue="column", ax=ax)
```

| Parameter | Meaning |
|---|---|
| `data=` | the DataFrame |
| `x=`, `y=` | the column names for the two axes |
| `hue=` | a column whose values decide the colour of each element |
| `ax=` | the Matplotlib axes to draw on; if omitted, the current axes is used |

Linking a column to a visual property is called **semantic mapping**. Colour is controlled with **hue**; seaborn also offers `style=` (marker shape) and `size=` (marker size).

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

- The data path is built from `__file__`, exactly as on Day 22. All later examples assume `students` has been loaded this way.
- `sns.set_theme(style="whitegrid")` changes the default look of every chart created afterwards.
- `sns.histplot()` draws the histogram on the axes passed as `ax=`. The x-axis label `final_score` comes from the column name automatically.
- `kde=True` adds the smooth curve, explained in Section 4.
- The axes is an ordinary Matplotlib axes, so `ax.set_title()` works on it.

---

## 3. Themes, Contexts and Palettes

A **theme** is a set of default styles for the background, grid lines, fonts and colours. `sns.set_theme()` applies a theme to every chart created after the call, so it belongs near the top of a script.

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

- `"whitegrid"` suits most analysis charts, because the grid lines help the reader estimate values.
- `"white"` or `"ticks"` suit charts in printed reports.
- Use `context="talk"` for slides, so that text is readable from a distance.
- A **colour palette** is the list of colours used for groups. About one man in twelve has some form of colour blindness. The `"colorblind"` palette keeps groups distinguishable for most of them, which makes it a sensible default for any chart others will read.

To return to Matplotlib's own defaults, call `sns.reset_defaults()`.

---

## 4. Distribution Plots

A distribution plot answers the question: how are the values of one variable spread?

### Kernel density estimate

A histogram depends on the number of bins, as you saw on Day 22. A **kernel density estimate (KDE)** is a smooth curve that estimates the shape of the distribution without bins. Seaborn places a small, smooth bump on every data point and adds all the bumps together. Where many points lie close together, the bumps pile up and the curve is high.

The KDE in the first chart shows the same shape as the bars: one main peak near 65, with values spread from about 35 to 90. Treat a KDE as a smoothed view, not as exact data: near the edges it can extend slightly beyond the real minimum and maximum.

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

The two groups have very different sizes: 346 students with access and 57 without. Plain counts would make the smaller group look tiny and impossible to compare. Two parameters fix this:

- `stat="density"` scales the bars so that the total area of a histogram is 1. The y-axis then shows a **density** instead of a count, and the shapes can be compared directly.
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

Reading the chart: the curve for students without internet access is shifted to the left, by roughly 6 points. Section 5 measures this difference exactly.

### Axes-level and figure-level functions

Seaborn functions come in two kinds:

| | Axes-level function | Figure-level function |
|---|---|---|
| Examples | `histplot`, `kdeplot`, `boxplot`, `scatterplot`, `heatmap` | `displot`, `catplot`, `relplot`, `pairplot`, `lmplot` |
| Draws on | one existing axes (`ax=`) | a new figure that it creates itself |
| Returns | a Matplotlib `Axes` | a seaborn grid object (`FacetGrid` or `PairGrid`) |
| Can split into several charts | no | yes, with `col=` and `row=` |
| Size set with | `plt.subplots(figsize=...)` | `height=` and `aspect=` (width = height x aspect) |

A figure-level function can split the data into **facets**: several small charts that show the same plot for different subsets of the data. This layout is also called small multiples.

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

`col="gender"` creates one column of charts per gender. Both facets share the same axes ranges, so they can be compared directly. The two distributions look very similar.

Because a figure-level function creates its own figure, it does not accept `ax=`. The object it returns is a grid, not an axes, so Matplotlib axes methods such as `set_xlabel()` do not exist on it. Use the grid's own methods instead: `g.set_axis_labels("Final score", "Students")`, `g.set_titles("{col_name}")` and `g.savefig(path)`.

Rule of thumb: use an axes-level function when you are building your own layout with `plt.subplots()`. Use a figure-level function when you want seaborn to split the data into facets for you.

---

## 5. Categorical Plots: Comparing Groups

Categorical plots put a category on one axis and a number on the other.

### Count plot

A **count plot** is a bar chart of how many rows fall into each category. It counts for you; you do not call `value_counts()` first.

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

`order=` fixes the order of the categories. Without it, seaborn uses the order in which it first meets the values in the data.

### Bar plot: an estimate with an error bar

`sns.barplot()` does not count rows. It calculates one summary number per category with an **estimator**, which is the mean by default, and draws an **error bar** on each bar.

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

The bar heights are the two means from the printed output. The black line on each bar shows a 95% **confidence interval**: a range that is likely to contain the true average for that group. The data contains only a sample of students. If a different sample of students had been measured, the means would be slightly different. The confidence interval shows how much the estimate could reasonably vary.

How to read it: the two intervals overlap almost completely. The difference of 0.86 points between the two means is too small, compared with the uncertainty, to conclude that gender affects the score in this data.

Useful options:

| Option | Effect |
|---|---|
| `estimator="median"` | uses the median instead of the mean |
| `errorbar=("ci", 95)` | the default: a 95% confidence interval |
| `errorbar="sd"` | shows one standard deviation, the typical spread of individual values |
| `errorbar=None` | no error bar |

Seaborn calculates the confidence interval by bootstrapping: it resamples the data many times at random and measures how much the mean varies. Because of this randomness, the exact length of the error bars can differ slightly between runs.

### Box plot

A **box plot** summarises a whole distribution in five numbers. It is the standard chart for comparing the spread of a numeric variable across groups.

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
- The quartiles (Day 20) divide the sorted values into four equal parts. **Q1** (25%) is the lower edge of the box, **Q3** (75%) is the upper edge.
- The **interquartile range (IQR)** is Q3 - Q1, the height of the box. It contains the middle 50% of the students. For the `No` group, IQR = 66 - 51 = 15.
- The **whiskers** extend from the box to the furthest values that are within 1.5 x IQR of the box.
- Values beyond the whiskers are drawn as individual points. They are outliers (Day 19): values far from most of the others.

The **1.5 x IQR rule** is the standard way to flag outliers: a value more than 1.5 x IQR below Q1 or above Q3 is an outlier. You can calculate it yourself:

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

`quantile(0.25)` returns the value below which 25% of the data lies. Across all students, one student, with a score of 33, falls below the lower limit.

The box plot calculates the limits separately for each group, so it can flag different values. In the chart, the `Yes` group has its own limits (Q1 = 57, Q3 = 71.75), and its lowest score, 34, is drawn as an outlier point. In the `No` group the limits are 28.5 and 88.5, so the score of 33 is inside them and the lower whisker reaches down to it. An outlier is not automatically an error. A score of 33 is possible. On Day 24 you will learn how to decide whether an outlier is a mistake to fix or a real value to keep.

Reading the box plot: the median for students without internet access (59) is 6 points lower than for students with it (65), and the whole box is lower. Compared with the gender bar plot, this is a clear difference.

### Violin plot and strip plot

A box plot hides the shape of the distribution inside the box. A **violin plot** draws a KDE curve on both sides of a centre line, so the width shows where values are concentrated. A **strip plot** draws every individual value as a dot. Drawing a strip plot on top of a violin plot shows both the shape and the amount of data behind it:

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
- The strip plot shows something the box plot hides: the `No` group contains far fewer students. Conclusions about small groups are less certain, which is why the confidence interval of a small group is wider than that of a large one.

---

## 6. Relational Plots: How Two Numbers Relate

### Scatter plot with semantic mapping

![Semantic mapping links columns to visual properties. study_hours_per_week goes to x, the horizontal position. final_score goes to y, the vertical position. internet_access goes to hue and style, so each group gets its own colour and marker shape, and seaborn adds the legend.](images/semantic-mapping.svg)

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

Compare this with Day 22, Section 5: the same chart without a loop, a manual label or a `legend()` call. `style=` also gives each group a different marker shape, so the chart stays readable when printed in black and white.

### Regression line

A **regression line** is the straight line that best fits the points of a scatter plot. `sns.regplot()` draws the scatter plot and the line together:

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
- The shaded band around the line is the 95% confidence interval for the line. It is wider at the ends, where there are fewer points.
- `scatter_kws` and `line_kws` are dictionaries of keyword arguments that seaborn passes to Matplotlib for the points and for the line.

This line is a simple machine learning model: it predicts `final_score` from `previous_score`. On Day 25 you will fit the same kind of line with scikit-learn and use it to make predictions.

### Line plot with aggregation

When many rows share the same x value, `sns.lineplot()` calculates the mean y value for each x value and draws a confidence band around it. The `sleep_hours` column has one decimal place, so first round it to whole hours to create groups:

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

Reading the chart: the average score is highest around 7 hours of sleep and falls for students who sleep 9 or 10 hours. The confidence band is very wide at 4, 5 and 10 hours, because those points are based on only 1, 6 and 2 students. A responsible conclusion uses only the part of the line that rests on enough data: scores are highest at 7 hours and lower at 9 hours. The 7 students with a missing `sleep_hours` value are left out automatically.

---

## 7. Correlation and the Heatmap

### The correlation coefficient

You met the correlation coefficient (Pearson's r) on Day 19, where NumPy calculated it for one pair of arrays. It is a number from -1 to 1 that measures how strongly two numeric variables move together in a straight-line pattern.

| Value of r | Meaning | Scatter plot looks like |
|---|---|---|
| close to 1 | strong positive relationship: when one rises, the other rises | points close to an upward line |
| close to 0 | no straight-line relationship | a shapeless cloud |
| close to -1 | strong negative relationship: when one rises, the other falls | points close to a downward line |

A common rough guide for the strength, ignoring the sign: below 0.1 is negligible, 0.1 to 0.3 is weak, 0.3 to 0.5 is moderate, and above 0.5 is strong. These boundaries are conventions, not laws.

### The correlation matrix

A **correlation matrix** lists the correlation coefficient for every pair of numeric columns. pandas calculates it with `corr()`. Select the numeric columns first, because text columns cannot be correlated:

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

`corr` is a 5 by 5 DataFrame. `corr["final_score"]` is one column of it: the correlation of every column with the final score. `drop("final_score")` removes the correlation of the column with itself, which is always exactly 1.

### Drawing the matrix as a heatmap

A **heatmap** is a grid of coloured cells, where the colour represents the value. It is the standard way to show a correlation matrix:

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
| `cmap="coolwarm"` | the **colormap**: a mapping from numbers to colours. `"coolwarm"` is a diverging colormap: blue for negative, white near zero, red for positive |
| `vmin=-1, vmax=1` | fixes the colour scale to the full range of r, so that 0 is always the neutral colour |
| `square=True` | makes the cells square |

The diagonal is always 1.00, and the matrix is symmetric: the value for (A, B) equals the value for (B, A). Read only one triangle.

### Interpreting correlations correctly

1. **The strongest relationships with the final score** are the previous score (0.63), study hours (0.56) and attendance (0.42). These would be the first candidate input columns for a model that predicts the final score.
2. **Correlations between inputs matter too.** Study hours and attendance correlate at 0.58. Students who study more also attend more. When two inputs are strongly correlated, it is hard to separate their individual effects.
3. **Correlation is not causation.** A correlation shows that two values move together. It does not show that one causes the other. Students who study more may also be more motivated in general, and motivation may raise both study hours and attendance. Real-world example: ice cream sales and drowning incidents both rise in summer. They are correlated because of a third factor, hot weather, not because one causes the other.
4. **Correlation measures straight-line relationships only.** The correlation between sleep and score is only -0.11, which suggests almost no relationship. Yet the line plot in Section 6 showed a clear pattern: scores rise up to 7 hours of sleep and then fall. A rise followed by a fall cancels out in r. Always look at the chart as well as the number.

---

## 8. Pair Plot

A **pair plot** draws a grid of charts showing every pairwise relationship between several columns. It is a quick way to inspect many relationships at once, and data scientists often run it first on a new dataset.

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

- Each off-diagonal cell is a scatter plot of the column named below it (x) against the column named to its left (y).
- Each diagonal cell shows the distribution of one column. With `hue`, it shows one KDE curve per group.
- The grid is symmetric: the cell above the diagonal shows the same pair as the cell below it, with the axes swapped.
- `vars=` selects the columns. With 4 columns there are 16 cells; with 10 columns there would be 100, which is too many to read. Choose the columns you care about.
- `height=2` sets each cell to 2 inches. `plot_kws` passes options to the scatter plots; `s` is the marker size.
- `pairplot()` is a figure-level function that returns a `PairGrid`. `g.figure` is the underlying Matplotlib figure, and `y=1.02` places the title just above the grid.

Compare the bottom row with the correlation matrix: the clearer the upward pattern, the higher the correlation. `previous_score` and `study_hours_per_week` show almost no pattern with each other, which matches their correlation of 0.01.

---

## 9. Combining Seaborn with Matplotlib, and Saving

Axes-level seaborn functions accept `ax=`, so you can place them in any Matplotlib subplot grid:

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

- `ax.set(title=..., xlabel=..., ylabel=...)` sets several properties in one call. It is equivalent to calling `set_title()`, `set_xlabel()` and `set_ylabel()` separately.
- `xlabel=""` removes the label `gender`, because the category names already explain the axis.
- `hue="gender", legend=False` colours each box differently without adding a legend. In seaborn 0.13, this is the correct way to colour the categories of a categorical plot. Passing `palette=` without `hue=` still works but raises a `FutureWarning`: a warning that a feature you are using will change or be removed in a future version. Fix such warnings when you see them, before the change breaks your code.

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
q1, q3 = s.quantile(0.25), s.quantile(0.75)
iqr = q3 - q1
outliers = df[(s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)]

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
4. Correlation is not causation. The data shows that the two values move together, not that one causes the other. A third factor, such as available free time or sleep, could influence both.
5. Draw a scatter plot or line plot. The correlation coefficient only measures straight-line relationships, so a curved relationship, such as a rise followed by a fall, can have a correlation near zero.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
