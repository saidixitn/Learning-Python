# Day 22: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Try each exercise for at least 20 minutes before opening a hint.
- Only hints are given, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 22 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py` from inside your activated virtual environment.
- For exercises that use the dataset, build the path as in Section 5 of the lesson: `Path(__file__).resolve().parents[3] / "datasets" / "student_performance.csv"`.
- Most exercises produce a chart. Check it against the description: chart type, title, axis labels, legend and the expected pattern.

---

## Level 1: Fundamentals

### Exercise 1: Monthly temperature line chart

Use these average monthly temperatures for Delhi (degrees Celsius):

```python
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
temps = [14.3, 17.4, 22.9, 29.1, 33.6, 33.9, 31.0, 30.1, 29.3, 25.9, 20.1, 15.4]
```

Draw a line chart with a circle marker at every point, the title `Average monthly temperature, Delhi`, the x-axis label `Month` and the y-axis label `Temperature (C)`. Before showing the chart, print the hottest and coldest months, found with code.

Expected output:

```
Hottest month: Jun (33.9 C)
Coldest month: Jan (14.3 C)
```

The chart rises from January to a peak in May and June, then falls towards December.

<details><summary>Hint</summary>

`max(temps)` gives the highest value. The list method `index()` gives the position of a value, and the same position in `months` gives the month name.
</details>

---

### Exercise 2: Students per gender

Load `student_performance.csv`. Count the students per gender with `value_counts()`, print the result, and draw a bar chart of the counts with the value written on top of each bar.

Expected output:

```
gender
Female    209
Male      194
Name: count, dtype: int64
```

The chart has two bars labelled `Female` and `Male`, with the numbers 209 and 194 above them, and a y-axis that starts at zero.

<details><summary>Hint</summary>

A Series has `.index` (the categories) and `.values` (the counts). Pass them to `ax.bar()`, keep the returned bars in a variable, and pass that variable to `ax.bar_label()`.
</details>

---

### Exercise 3: Attendance histogram

Draw a histogram of `attendance_pct` with 15 bins and white bar edges. Add a dashed vertical line at the median attendance, labelled in the legend. Print the median, rounded to one decimal place.

Expected output:

```
Median attendance: 78.9%
```

Most bars are between about 65 and 92 percent, with fewer students at the low end. The dashed line sits near the centre of the tallest bars.

<details><summary>Hint</summary>

A Series has a `.median()` method. `ax.axvline()` accepts `linestyle` and `label` keyword arguments.
</details>

---

## Level 2: Application

### Exercise 4: Scatter plot by gender

Draw a scatter plot with `previous_score` on the x-axis and `final_score` on the y-axis. Draw each gender in its own colour, with a legend. Print the number of points in each group.

Expected output:

```
Female: 209 points
Male: 194 points
```

Both colours form the same upward-sloping cloud: students with a higher previous score tend to have a higher final score, and the two groups overlap almost completely.

<details><summary>Hint</summary>

Loop over `students.groupby("gender")`. Each step gives a name and a smaller DataFrame. Call `ax.scatter()` once per group, with `alpha` below 1 so that overlapping points stay visible.
</details>

---

### Exercise 5: Finding the best epoch

A model was trained for 8 epochs. These are its accuracy values (higher is better):

```python
epochs = [1, 2, 3, 4, 5, 6, 7, 8]
train_acc = [0.62, 0.73, 0.80, 0.85, 0.89, 0.92, 0.94, 0.96]
val_acc = [0.61, 0.70, 0.75, 0.78, 0.80, 0.81, 0.80, 0.79]
```

Plot both lines on one axes, with different markers and a legend. Find the epoch with the highest validation accuracy **using code**, print it, and mark it with a vertical dotted line.

Expected output:

```
Best epoch: 6 (validation accuracy 0.81)
```

The training line keeps rising. The validation line rises, flattens and falls slightly after epoch 6, where the dotted line is drawn.

<details><summary>Hint 1</summary>

Find the position of the maximum value in `val_acc`, then use that position to look up the epoch number in `epochs`.
</details>

<details><summary>Hint 2</summary>

Set the y-axis range with `ax.set_ylim()` so that both lines fill the chart, for example from 0.5 to 1.0.
</details>

---

### Exercise 6: Two histograms side by side

Create one figure with one row and two columns. In the left axes, draw a histogram of `final_score` for students with internet access. In the right axes, do the same for students without it. Use the same y-axis range for both, give each axes a title, and give the figure an overall title. Print the number of students and the mean final score (one decimal place) for each group.

Expected output:

```
Yes: 346 students, mean final score 64.7
No: 57 students, mean final score 58.6
```

<details><summary>Hint 1</summary>

Filter rows with a boolean condition, as on Day 20: `students[students["internet_access"] == "Yes"]`.
</details>

<details><summary>Hint 2</summary>

`plt.subplots(1, 2, sharey=True)` returns two axes in a one-dimensional array: `axes[0]` and `axes[1]`.
</details>

Answer in a comment: with a shared y-axis, the right-hand bars are much shorter. Is that because students without internet score lower, or for another reason?

---

## Level 3: Challenge

### Exercise 7: Save a dashboard to a file

Build a 2 by 2 figure, 10 by 7 inches:

- top left: histogram of `final_score`
- top right: scatter plot of `study_hours_per_week` against `final_score`
- bottom left: scatter plot of `sleep_hours` against `final_score`
- bottom right: bar chart of the average `final_score` per gender, with values on the bars

Give every axes a title and axis labels, and the figure an overall title. Save it to `my-code/images/student_dashboard.png` at 150 DPI with `bbox_inches="tight"`. Create the `images` folder from code if it does not exist. The script must not call `plt.show()`.

Print the folder name and file name only, not the full path. Expected output:

```
Saved: images/student_dashboard.png
```

Open the PNG file and check that no title or label overlaps another.

<details><summary>Hint 1</summary>

Build the folder path from `Path(__file__).resolve().parent`, then call `mkdir(exist_ok=True)` on it.
</details>

<details><summary>Hint 2</summary>

`fig.tight_layout()` must be called after every axes has its labels, and before `savefig()`.
</details>

<details><summary>Hint 3</summary>

The bottom-left chart uses fewer points than the others. Find out why with `students["sleep_hours"].isna().sum()`.
</details>

---

### Exercise 8: Fix the chart

The script below contains **four** errors. Two raise an exception; the other two run without an error but produce a wrong result. Fix them one at a time and run the script after each fix.

```python
import matplotlib.pyplot as plt

cities = ["Pune", "Chennai", "Kolkata", "Jaipur"]
delivery_minutes = [31, 28, 35, 26]
target_minutes = 30

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
axes[0].bar(cities, delivery_minutes)
axes[0, 0].axhline(target_minutes, color="red", linestyle="--")
axes[0, 0].title("Average delivery time by city")
axes[0, 0].set_ylabel("Minutes")
axes[0, 0].legend()
plt.show()
fig.savefig("delivery.png")
```

Expected result: a bar chart in the top-left axes with four bars, a red dashed target line labelled `Target (30 min)` in the legend, a title, a y-axis label, and a saved PNG file that is not blank.

<details><summary>Hint</summary>

Check how to select one axes in a 2D array, the method name for an axes title, what `legend()` needs to find, and the order of `show()` and `savefig()`.
</details>

---

## Project: Class Report Chart

Create `my-code/class_report.py`. It loads `student_performance.csv`, prints a short summary and saves one figure that gives a teacher an overview of the class in under a minute.

**Requirements**

- [ ] The dataset is loaded with a path built from `__file__`
- [ ] A printed summary with the number of students and the average (one decimal place), highest and lowest final score
- [ ] One figure with at least four axes (for example 2 by 2, or 2 by 3)
- [ ] At least one line chart, one bar chart, one scatter plot and one histogram (the line chart can show the mean final score for each whole number of sleep hours)
- [ ] Every axes has a title and labelled axes, with units where they apply
- [ ] Bar values are written on the bars
- [ ] The figure is saved as `images/class_report.png` at 150 DPI, before any call to `plt.show()`
- [ ] A comment above each chart states, in one sentence, what that chart shows

**Sample run**

```
Students analysed   : 403
Average final score : 63.9
Highest final score : 91
Lowest final score  : 33
Saved: images/class_report.png
```

**Extensions**

- In Exercise 6, pass `density=True` to `hist()` so groups of very different sizes can be compared. Look up in the Matplotlib documentation what the y-axis then means.
- Also save the figure as `.svg`, and zoom into both files. Note the difference between a raster and a vector image.
- Write a function `save_chart(fig, name)` that saves a figure to the `images` folder and closes it. Use it for every figure in the project.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Class report chart project completed and the PNG file opened and checked
- [ ] Self-check score of 4/5 or higher
- [ ] `matplotlib` added to `requirements.txt` with its version
- [ ] Code committed and pushed to GitHub

Next: [Day 23: Statistical Visualisation with Seaborn](../day-23-seaborn/lesson.md)
