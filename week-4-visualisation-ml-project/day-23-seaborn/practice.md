# Day 23: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 23 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py` from inside your activated virtual environment.
- Every exercise uses `student_performance.csv`. Load it with the path pattern from Day 22: `Path(__file__).resolve().parents[3] / "datasets" / "student_performance.csv"`.
- Call `sns.set_theme(style="whitegrid")` at the top of every script.
- The printed output must match exactly. For the chart, compare chart type, labels and the visible pattern with the description.

---

## Level 1: Fundamentals

### Exercise 1: Study hours distribution

Draw a histogram of `study_hours_per_week` with 20 bins and a KDE curve. Give it a title and an x-axis label with the unit. Print the mean and the median with one decimal place.

Expected output:

```
Mean study hours: 12.0
Median study hours: 11.3
```

The histogram has its peak between about 7 and 13 hours, and a long tail to the right that reaches 35 hours.

Question to answer in a comment: the mean is larger than the median. What feature of the chart causes this?

<details><summary>Hint</summary>

The mean is pulled towards extreme values; the median is not. Look at which side of the peak the long tail is on.
</details>

---

### Exercise 2: Internet access per gender

Draw a count plot with `gender` on the x-axis and the bars split by `internet_access` using `hue`. Print a table of the same counts with `pd.crosstab()`.

Expected output:

```
internet_access  No  Yes
gender                  
Female           22  187
Male             35  159
```

The chart has two pairs of bars. In each pair, the `Yes` bar is much taller than the `No` bar.

<details><summary>Hint</summary>

`pd.crosstab(rows, columns)` takes two Series and counts every combination of their values. Look it up in the pandas documentation if you have not used it before.
</details>

---

### Exercise 3: Attendance by gender

Draw a box plot of `attendance_pct` for each gender. Then print the median and the IQR of attendance for each gender, rounded to two decimal places.

Expected output:

```
Median attendance:
gender
Female    79.20
Male      78.25
Name: attendance_pct, dtype: float64
IQR of attendance:
gender
Female    13.20
Male      11.05
Name: attendance_pct, dtype: float64
```

The two boxes are at almost the same height. The female box is slightly taller.

<details><summary>Hint</summary>

Group by `gender` and select `attendance_pct`. A grouped column has `.median()` and `.quantile(q)` methods. The IQR is the 0.75 quantile minus the 0.25 quantile.
</details>

---

## Level 2: Application

### Exercise 4: Attendance and final score, two views

Create a figure with one row and two axes:

- left: a scatter plot of `attendance_pct` against `final_score`, coloured by `gender`
- right: a regression plot of the same two columns

Give each axes a title and labels with `ax.set(...)`. Print the correlation coefficient between the two columns.

Expected output:

```
Correlation between attendance and final score: 0.42
```

The regression line slopes upwards, and the points are widely spread around it.

<details><summary>Hint</summary>

A Series has a `.corr(other_series)` method that returns a single number. Pass `ax=axes[0]` and `ax=axes[1]` to the two seaborn calls.
</details>

---

### Exercise 5: The strongest correlation

Draw an annotated correlation heatmap of the five numeric columns, with a colour scale fixed from -1 to 1. Then find, **using code**, the three pairs of different columns with the strongest correlation (largest absolute value). Each pair must appear only once.

Expected output:

```
previous_score        final_score       0.63
study_hours_per_week  attendance_pct    0.58
                      final_score       0.56
dtype: float64
```

<details><summary>Hint 1</summary>

The matrix contains every pair twice (above and below the diagonal) and every column paired with itself (the diagonal). Keep only the cells above the diagonal.
</details>

<details><summary>Hint 2</summary>

`np.triu(np.ones(corr.shape, dtype=bool), k=1)` creates a True/False grid that is True only above the diagonal. `corr.where(mask)` keeps those cells and sets all others to `NaN`. `.stack()` then turns the matrix into a Series of pairs and drops the `NaN` cells.
</details>

<details><summary>Hint 3</summary>

Sort by absolute value with `.abs().sort_values(ascending=False)`, then take the first three entries and round them.
</details>

---

### Exercise 6: Study-hour bands

Create a new column `study_band` that places each student in a band of weekly study hours: `0-5`, `5-10`, `10-15`, `15-20` and `20+`. Print the number of students and the mean final score per band. Draw a bar plot of the mean final score per band, with error bars.

Expected output:

```
            count  mean
study_band             
0-5            33  53.0
5-10          133  60.1
10-15         136  64.4
15-20          60  69.5
20+            41  74.8
```

The bars rise from left to right. The error bars on the first and last bands are wider than on the middle bands.

<details><summary>Hint 1</summary>

`pd.cut(series, bins=[...], labels=[...])` assigns each value to a range. Five labels need six bin edges. The last edge must be at least the largest value in the column.
</details>

<details><summary>Hint 2</summary>

`pd.cut()` returns an ordered categorical column, so `groupby()` and `sns.barplot()` both keep the bands in the order of your labels, not in alphabetical order.
</details>

Question to answer in a comment: why are the error bars wider for the first and last bands?

---

## Level 3: Challenge

### Exercise 7: Facets and small groups

Use the figure-level function `sns.catplot()` with `kind="box"` to draw box plots of `final_score` by `internet_access`, with one facet per `gender` (`col=`). Set the axis labels and the facet titles with the grid's own methods. Save the figure with `g.savefig()`. Print a table of the median final score for every combination of gender and internet access.

Expected output:

```
internet_access    No   Yes
gender                     
Female           52.5  66.0
Male             64.0  64.0
```

Question to answer in a comment: the table suggests that internet access matters a great deal for female students and not at all for male students. Using your output from Exercise 2, explain why this conclusion is not reliable.

<details><summary>Hint 1</summary>

`df.pivot_table(index=..., columns=..., values=..., aggfunc="median")` produces the table (Day 21).
</details>

<details><summary>Hint 2</summary>

A grid has `set_axis_labels(x_label, y_label)` and `set_titles("{col_name}")`. Count how many students are in the smallest group.
</details>

---

### Exercise 8: Outlier hunt

Use the 1.5 x IQR rule to find outliers in `study_hours_per_week`. Print the limits, the number of outliers and the outlier rows sorted by study hours. Draw a box plot of the column and check the separate points against your count. Two students both study 35.0 hours, so their points are drawn on top of each other and you see 9 points for 10 outliers.

Expected output:

```
Lower limit: -3.45
Upper limit: 26.15
Outliers: 10
    student_id  study_hours_per_week  final_score
132       S133                  26.4           77
228       S229                  27.5           75
26        S027                  28.3           73
23        S024                  29.2           85
93        S094                  30.5           91
246       S247                  31.1           80
159       S160                  31.6           67
16        S017                  32.7           87
28        S029                  35.0           90
331       S332                  35.0           80
```

Question to answer in a comment: are these 10 values errors that should be removed? Give one reason for and one against.

<details><summary>Hint 1</summary>

Combine two boolean conditions with `|` (or), wrapping each condition in parentheses.
</details>

<details><summary>Hint 2</summary>

Format the limits with `:.2f`. The lower limit is negative. Can a student study a negative number of hours? What does that tell you about outliers on the low side?
</details>

---

## Project: What Drives Final Scores

Create `my-code/score_drivers.py`. It produces a short visual report that answers the question: "Which factors are related to a student's final score?"

**Requirements**

- [ ] A theme set once at the top of the script, using the `"colorblind"` palette
- [ ] Figure 1: a 2 by 2 grid with a distribution plot of `final_score`, a box plot by `internet_access`, a regression plot against `previous_score`, and a line plot by rounded `sleep_hours`
- [ ] Figure 2: an annotated correlation heatmap of the numeric columns
- [ ] Figure 3: a pair plot of four chosen columns, coloured by one category
- [ ] All three figures saved in `my-code/images/` at 150 DPI, with no overlapping text
- [ ] A printed summary that lists every numeric column's correlation with `final_score`, sorted from strongest to weakest
- [ ] A file `my-code/score_drivers_findings.md` with at least four findings, each one sentence long, each supported by a number from your output. At least one finding must be a caution, for example about a small group or about correlation and causation

**Sample run**

```
Correlation with final_score:
previous_score          0.63
study_hours_per_week    0.56
attendance_pct          0.42
sleep_hours            -0.11
Name: final_score, dtype: float64
Saved: images/score_overview.png
Saved: images/score_heatmap.png
Saved: images/score_pairplot.png
```

**Extensions**

- Use `sns.lmplot()` with `hue="internet_access"` to draw a separate regression line per group. Do the two lines have the same slope?
- Rewrite Figure 1 using only figure-level functions, and note which version was easier to control.
- Replace `sns.heatmap()` with a version that shows only the lower triangle, using the `mask=` parameter.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] All "question to answer in a comment" tasks answered in your code
- [ ] Score drivers project completed, with its findings file
- [ ] Self-check score of 4/5 or higher
- [ ] `seaborn` added to `requirements.txt` with its version
- [ ] Code committed and pushed to GitHub

Next: [Day 24: Exploratory Data Analysis Project](../day-24-eda-project/lesson.md)
