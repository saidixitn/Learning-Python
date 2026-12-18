# Day 24: Exploratory Data Analysis Project

Exploratory data analysis (EDA) is the work you do on a dataset before you build anything with it. You load the data, check its quality, clean it, look at every column on its own, then look at how the columns relate to each other, and finally write down what you found in plain sentences. Every machine learning project starts with EDA, because a model trained on data you do not understand will learn its errors along with its patterns. Today combines everything from Days 20 to 23 into one repeatable method. The lesson walks through a complete EDA of the student dataset you used for charts on Days 22 and 23. The practice is your own EDA of a dataset of Indian data and AI job postings, guided by questions and hints only.

**Time:** about 3 hours

## Objectives

By the end of this lesson you will be able to:

- Explain what EDA is and why it comes before modelling
- Turn a vague goal into specific analysis questions
- Run a structured data quality check: missing values, duplicates, validity rules and category consistency
- Clean a dataset and record every decision in a cleaning log
- Carry out univariate, bivariate and multivariate analysis with pandas and seaborn
- Split data into segments with `pd.cut()` and compare them
- Recognise a possible confounding variable
- Write findings that state a number, a comparison and a caveat
- Organise an EDA as a script that anyone can run again

## Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Exploratory data analysis (EDA)** | Examining a dataset with summaries and charts to understand its structure, quality and patterns before modelling | today's workflow |
| **Analysis question** | A specific question that the data can answer, written before the analysis starts | "Do students with internet access score higher, and by how much?" |
| **Target variable** | The column you want to explain or later predict | `final_score` |
| **Data quality check** | A systematic test of a dataset for missing, duplicated, invalid or inconsistent values | `students.isna().sum()` |
| **Validity rule** | A condition that every value in a column must meet to be possible | attendance from 0 to 100 |
| **Cleaning log** | A written record of every cleaning step, the reason for it and the number of rows affected | "Removed 3 duplicate rows" |
| **Univariate analysis** | Analysing one variable at a time | a histogram of `final_score` |
| **Bivariate analysis** | Analysing the relationship between two variables | study hours against final score |
| **Multivariate analysis** | Analysing three or more variables together | score by study band and internet access |
| **Binning** | Converting a numeric column into ranges (bins) so that it can be treated as categories | study hours into `0-5`, `5-10`, ... |
| **Segment** | A subset of rows that share a property and are compared with other subsets | students who study more than 20 hours |
| **Cross-tabulation** | A table that counts the rows for every combination of two categorical columns | `pd.crosstab(gender, internet_access)` |
| **Confounding variable** | A third variable that influences both variables being compared, and can create or hide a relationship between them | motivation affecting both study hours and score |
| **Finding** | A short, specific statement about the data, supported by a number | "Students without internet access score 6 points lower on average." |
| **Caveat** | A stated limitation that tells the reader how far a finding can be trusted | "only 57 students have no internet access" |

Terms used today that were defined earlier: data cleaning, imputation, duplicate row (Day 21); skewed distribution, quartile (Day 20); median, outlier (Day 19); pivot table, `value_counts()`, `groupby()` (Day 21); confidence interval, IQR (Day 23).

## Recall

1. On Day 23, what does the 1.5 x IQR rule flag as an outlier?
2. Why does a correlation of -0.11 between sleep and score not prove that sleep is unrelated to score?
3. On Day 21, what does `df.drop_duplicates()` return, and does it change `df`?

<details>
<summary>Answers</summary>

1. Any value more than 1.5 x IQR below Q1 or more than 1.5 x IQR above Q3.
2. The correlation coefficient measures only straight-line relationships. A curved pattern, such as a rise up to 7 hours followed by a fall, can have a correlation near zero.
3. It returns a new DataFrame without the duplicate rows. It does not change `df` unless you assign the result back: `df = df.drop_duplicates()`.

</details>

---

## 1. What EDA Is and Why It Comes First

**Exploratory data analysis (EDA)** means examining a dataset with summary statistics and charts to understand its structure, its quality and its patterns, before you use it for anything else.

EDA answers three groups of questions:

| Group | Typical questions |
|---|---|
| Structure | How many rows and columns are there? What does one row represent? What type is each column? |
| Quality | Are values missing? Are rows duplicated? Are there impossible values or inconsistent spellings? |
| Patterns | How is each column distributed? Which columns are related to the target? Do groups differ? |

Skipping EDA is the most common and most expensive mistake in data work. Real-world examples of what EDA catches:

- A loan approval model is trained on data where income was entered in rupees for some applicants and in thousands of rupees for others. Without EDA, the model learns that some applicants earn a thousand times more than they do.
- A food delivery company compares average delivery times by city. One city's average is far higher. EDA shows that 40 orders were exported twice, and that a few orders have a delivery time of 9,999 minutes, a placeholder code for "not delivered".
- A model predicts exam results very accurately in testing and badly in use. EDA would have shown that one input column was filled in after the exam, so it contained the answer.

The principle behind all three is often summarised as "garbage in, garbage out": a model cannot be better than the data it learns from. On Day 25 you will train your first models. Today's work is what makes those models trustworthy.

---

## 2. The EDA Workflow

An EDA follows a fixed sequence. Each step depends on the one before it.

![The eight EDA steps: write the questions, first look, quality checks, clean and log, univariate analysis, bivariate analysis, segments, and write the findings.](images/eda-flow.svg)

| Step | Purpose | Main tools |
|---|---|---|
| 1. Ask questions | Decide what you need to find out | a written list |
| 2. First look | Learn the structure: rows, columns, types | `shape`, `info()`, `head()` |
| 3. Quality checks | Find missing, duplicated, invalid and inconsistent values | `isna()`, `duplicated()`, `describe()`, `between()`, `value_counts()` |
| 4. Clean and log | Fix the problems and record every decision | `drop_duplicates()`, `fillna()`, `.str` methods |
| 5. Univariate analysis | Understand each column on its own | `describe()`, `skew()`, histograms, count plots |
| 6. Bivariate analysis | Relate each column to the target | `corr()`, `groupby()`, `crosstab()`, scatter and box plots |
| 7. Segments and multivariate analysis | Compare groups and check for confounding variables | `pd.cut()`, `pivot_table()`, `hue=` |
| 8. Write findings | State what you learned, with numbers and caveats | a `findings.md` file |

The order matters. If you analyse patterns before cleaning, duplicate rows and impossible values distort every average you calculate.

### Project layout

An EDA produces three things: a script that anyone can run again, a folder of charts, and a written summary.

```
my-code/
    eda_students.py      <- the analysis, from loading to charts
    images/              <- charts saved by the script
    findings.md          <- questions, cleaning log and findings, in plain sentences
```

The script is the evidence. The findings file is what a manager, a teammate or an interviewer reads. Both are needed.

---

## 3. Step 1: Write the Questions

"Analyse the student data" is not a question. Without specific questions, an EDA becomes an endless list of charts with no conclusion. An **analysis question** is a specific question that the data can answer, written before the analysis starts.

Start from the goal. Here the goal is: "A college wants to know which study habits are linked to better final exam results, so that it can advise students." The **target variable**, the column you want to explain, is therefore `final_score`.

The questions for this EDA:

1. How are final scores distributed, and are there unusual values?
2. Which numeric habits (study hours, attendance, sleep) are most strongly related to the final score?
3. Do students without internet access score lower, and by how much?
4. Does the internet access gap remain when students with similar study hours are compared?

Good questions are specific ("by how much?"), comparable ("than whom?") and answerable with the columns you have. A question such as "Does family income affect the score?" cannot be answered, because the dataset has no income column. Note such questions as limits of the data instead of guessing.

---

## 4. Step 2: First Look

Create `my-code/eda_students.py`. Load the data with the path pattern from Day 22 and look at its structure:

```python
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
sns.set_theme(style="whitegrid")

students = pd.read_csv(DATA_DIR / "student_performance.csv")
print(students.shape)
students.info()
```

Output:

```
(403, 8)
<class 'pandas.DataFrame'>
RangeIndex: 403 entries, 0 to 402
Data columns (total 8 columns):
 #   Column                Non-Null Count  Dtype  
---  ------                --------------  -----  
 0   student_id            403 non-null    str    
 1   gender                403 non-null    str    
 2   study_hours_per_week  403 non-null    float64
 3   attendance_pct        403 non-null    float64
 4   previous_score        403 non-null    int64  
 5   sleep_hours           396 non-null    float64
 6   internet_access       403 non-null    str    
 7   final_score           403 non-null    int64  
dtypes: float64(3), int64(2), str(3)
memory usage: 25.3 KB
```

What the first look tells you:

- **One row is one student**, identified by `student_id`. Always state what a row represents; every later count depends on it.
- There are 403 rows and 8 columns.
- The types are as expected: identifiers and categories are `str`, measurements are `float64` or `int64`. A numeric column stored as `str` would be the first problem to fix (Day 21).
- `sleep_hours` has 396 non-null values out of 403, so 7 values are missing.

Also read `datasets/README.md`, which describes every column. Reading the documentation is part of the first look: it tells you, for example, that `attendance_pct` is a percentage and `study_hours_per_week` is a weekly total.

---

## 5. Step 3: Data Quality Checks

A **data quality check** is a systematic test of a dataset for missing, duplicated, invalid or inconsistent values. Run all four checks every time, even when the data looks clean.

![The four data quality checks and what each found in the student data. Missing values with isna().sum(): 7 in sleep_hours, which is 1.7 percent. Duplicates with duplicated().sum(): 3 extra rows. Valid ranges with between(): 0 violations. Category consistency with value_counts(): every spelling consistent.](images/quality-checks.svg)

### Check 1: Missing values

```python
missing = students.isna().sum()
print(missing[missing > 0])
print(f"Missing sleep_hours: {missing['sleep_hours'] / len(students):.1%}")
```

Output:

```
sleep_hours    7
dtype: int64
Missing sleep_hours: 1.7%
```

`missing[missing > 0]` keeps only the columns that have missing values, which keeps the report short for wide datasets. Report missing values as a percentage as well as a count: 7 missing values matter little in 403 rows, but a great deal in 20.

### Check 2: Duplicates

![The six duplicated rows, sorted by student_id. Each student appears twice: S243 at index 242 and 400, S246 at 245 and 402, S312 at 311 and 401. duplicated() marks only the later copy True, so its sum is 3. duplicated(keep=False) marks every copy True, so you can see both copies side by side.](images/duplicated-keep.svg)

```python
print(f"Duplicate rows: {students.duplicated().sum()}")
print(f"Duplicate student IDs: {students['student_id'].duplicated().sum()}")

dupes = students[students.duplicated(keep=False)].sort_values("student_id")
print(dupes[["student_id", "gender", "study_hours_per_week", "final_score"]])
```

Output:

```
Duplicate rows: 3
Duplicate student IDs: 3
    student_id  gender  study_hours_per_week  final_score
242       S243  Female                   8.3           70
400       S243  Female                   8.3           70
245       S246  Female                  16.5           66
402       S246  Female                  16.5           66
311       S312    Male                  10.3           74
401       S312    Male                  10.3           74
```

How it works:

- `duplicated()` marks every repeat of an earlier row as `True`; the first copy is `False`. Its sum is the number of extra copies.
- Checking the ID column separately matters. If the number of duplicate IDs were larger than the number of duplicate rows, some students would have two **different** records, which is a more serious problem than an exact copy.
- `keep=False` marks every copy, including the first, so that you can look at the duplicated rows side by side.

The three repeated rows were appended at the end of the file (index 400 to 402). They are exact copies, so the cause is almost certainly a record entered or exported twice.

### Check 3: Valid ranges

Start with `describe()`. Transposing it with `.T` puts one column per row, which is easier to read:

```python
print(students.describe().round(1).T)
```

Output:

```
                      count  mean   std   min   25%   50%   75%    max
study_hours_per_week  403.0  12.0   6.0   2.0   7.6  11.3  15.0   35.0
attendance_pct        403.0  78.7   9.7  52.6  72.6  78.9  84.6  100.0
previous_score        403.0  63.1  12.5  30.0  55.0  63.0  71.0   98.0
sleep_hours           396.0   7.1   0.9   4.4   6.5   7.2   7.7    9.8
final_score           403.0  63.9  10.5  33.0  56.0  64.0  71.0   91.0
```

Read the `min` and `max` columns first. Then write down a **validity rule** for each column: a condition that every value must meet to be possible. Checking the rules in code makes the check repeatable:

```python
rules = {
    "study_hours_per_week from 0 to 168": students["study_hours_per_week"].between(0, 168),
    "attendance_pct from 0 to 100": students["attendance_pct"].between(0, 100),
    "previous_score from 0 to 100": students["previous_score"].between(0, 100),
    "sleep_hours from 0 to 24, or missing": students["sleep_hours"].between(0, 24) | students["sleep_hours"].isna(),
    "final_score from 0 to 100": students["final_score"].between(0, 100),
}
for rule, passed in rules.items():
    print(f"{rule:<40} violations: {(~passed).sum()}")
```

Output:

```
study_hours_per_week from 0 to 168       violations: 0
attendance_pct from 0 to 100             violations: 0
previous_score from 0 to 100             violations: 0
sleep_hours from 0 to 24, or missing     violations: 0
final_score from 0 to 100                violations: 0
```

How it works:

- `between(low, high)` returns a boolean Series: `True` where the value is in the range, including both ends.
- A missing value is never "between" two numbers, so the sleep rule adds `| students["sleep_hours"].isna()`. Missing values were already counted in Check 1; they should not be counted twice as violations.
- `~` is the logical NOT operator for boolean Series: it turns `True` into `False` and the reverse. `(~passed).sum()` therefore counts the rows that fail the rule.
- 168 is the number of hours in a week, the physical maximum for weekly study hours.

No value is impossible. Note the difference between an **impossible** value and an **unusual** one: a student who studies 35 hours a week is unusual, and was flagged as an outlier on Day 23, but it is possible. Impossible values are errors and must be fixed. Unusual values are kept unless there is evidence that they are wrong.

### Check 4: Category consistency

```python
for column in ["gender", "internet_access"]:
    print(students[column].value_counts(dropna=False))
```

Output:

```
gender
Female    209
Male      194
Name: count, dtype: int64
internet_access
Yes    346
No      57
Name: count, dtype: int64
```

Each category column has only the expected values, with consistent spelling and capitalisation. `dropna=False` makes `value_counts()` show missing values as a separate count, so nothing is hidden. On Day 21 you saw what an inconsistent column looks like: `Pune`, `pune` and ` Pune` counted as three different cities. You will meet the same problem in today's practice dataset.

---

## 6. Step 4: Clean the Data and Keep a Cleaning Log

### Remove duplicates

```python
students = students.drop_duplicates().reset_index(drop=True)
print(students.shape)
```

Output:

```
(400, 8)
```

`reset_index(drop=True)` renumbers the rows from 0 to 399, so the index has no gaps. Every result from this point on is calculated on 400 students, so some numbers differ slightly from Day 23, which used all 403 rows.

### Decide how to handle missing values

Seven students have no `sleep_hours` value. There are three options:

![Students with exactly 7.2 hours of sleep: 17 before filling, 24 after filling the 7 missing values with the median 7.2. The 7 invented values form an artificial spike, so the decision is to keep them missing.](images/impute-spike.svg)

| Option | Code | Effect | Risk |
|---|---|---|---|
| Drop the rows | `students.dropna(subset=["sleep_hours"])` | removes 7 students from every analysis | loses their valid data in all other columns |
| Impute the median | `students["sleep_hours"].fillna(median)` | keeps all rows | invents 7 values; makes the column look less varied than it is |
| Keep them missing | no change | pandas and seaborn skip `NaN` in each calculation | each analysis that uses sleep has 7 fewer rows |

The risk of imputation is easy to see:

```python
median_sleep = students["sleep_hours"].median()
filled = students["sleep_hours"].fillna(median_sleep)
print(f"Median sleep: {median_sleep}")
print(f"Students at exactly {median_sleep} hours before filling: {(students['sleep_hours'] == median_sleep).sum()}")
print(f"Students at exactly {median_sleep} hours after filling: {(filled == median_sleep).sum()}")
```

Output:

```
Median sleep: 7.2
Students at exactly 7.2 hours before filling: 17
Students at exactly 7.2 hours after filling: 24
```

Filling would create an artificial spike of 24 students at exactly 7.2 hours. Because only 1.7% of the values are missing, and sleep is needed for only part of the analysis, the best decision here is to keep the values missing. There is no rule that fits every dataset. What matters is that the decision is deliberate, explained and recorded.

### The cleaning log

A **cleaning log** is a written record of every cleaning step, why it was done and how many rows it affected. It goes into `findings.md`. Without it, nobody, including you in three months, can tell how the analysed data differs from the raw file.

| Step | Reason | Rows affected |
|---|---|---|
| Removed exact duplicate rows | the same student record appeared twice (IDs S243, S246, S312) | 3 rows removed; 403 to 400 |
| Kept missing `sleep_hours` as missing | only 1.7% missing; imputing would create an artificial spike at 7.2 hours | 7 rows have no sleep value |
| No changes to ranges or categories | all validity rules passed; categories consistent | 0 |

---

## 7. Step 5: Univariate Analysis

**Univariate analysis** examines one variable at a time. For each numeric column you want its centre, spread and shape; for each category column, the share of each value.

```python
numeric_cols = ["study_hours_per_week", "attendance_pct", "previous_score", "sleep_hours", "final_score"]
print(students[numeric_cols].skew().round(2))
print(students["internet_access"].value_counts(normalize=True).round(3))
```

Output:

```
study_hours_per_week    1.00
attendance_pct         -0.05
previous_score          0.08
sleep_hours             0.01
final_score             0.01
dtype: float64
internet_access
Yes    0.858
No     0.142
Name: proportion, dtype: float64
```

How to read the output:

- `skew()` returns one number per column that describes the shape of its distribution (Day 20). A value near 0 means roughly symmetric. A positive value means a long tail to the right; a negative value, a long tail to the left. As a rough guide, values between -0.5 and 0.5 are close to symmetric, and values beyond 1 or -1 are strongly skewed.
- `study_hours_per_week` has a skew of 1.00: most students study a moderate amount and a few study a great deal. For a skewed column, the median describes a typical student better than the mean.
- `value_counts(normalize=True)` returns proportions instead of counts: 85.8% of students have internet access and 14.2% do not. A minority group of 14% means that every comparison involving it rests on fewer data points.

One chart per column, drawn in a loop:

```python
fig, axes = plt.subplots(2, 3, figsize=(12, 6.5))
for ax, column in zip(axes.flat, numeric_cols):
    sns.histplot(data=students, x=column, bins=20, ax=ax)
    ax.set_title(column)
    ax.set_xlabel("")
sns.countplot(data=students, x="internet_access", order=["Yes", "No"], ax=axes[1, 2])
axes[1, 2].set_title("internet_access")
axes[1, 2].set_xlabel("")
fig.suptitle("Univariate view: every column on its own")
fig.tight_layout()
plt.show()
```

Output:

![Six small charts: five histograms of the numeric columns and a count plot of internet access](images/01-univariate.png)

`axes.flat` iterates over a 2D array of axes as if it were one flat sequence: `axes[0, 0]`, `axes[0, 1]`, `axes[0, 2]`, `axes[1, 0]` and so on. `zip()` stops after the five numeric columns, which leaves `axes[1, 2]` free for the count plot.

Answer to question 1: final scores are roughly symmetric around a median of 64, ranging from 33 to 91, with no impossible values. The visible right tail belongs to study hours, not to the score.

---

## 8. Step 6: Bivariate Analysis

**Bivariate analysis** examines the relationship between two variables. In an EDA with a target variable, the most useful pairs are each column against the target. The method depends on the column types:

| Pair of types | Summary | Chart |
|---|---|---|
| numeric and numeric | correlation coefficient | scatter plot, regression plot |
| category and numeric | `groupby()` with count, mean and median | box plot, bar plot |
| category and category | cross-tabulation | count plot with `hue` |

### Numeric columns against the target

```python
corr_with_target = (
    students[numeric_cols].corr()["final_score"].drop("final_score").sort_values(ascending=False)
)
print(corr_with_target.round(2))
```

Output:

```
previous_score          0.63
study_hours_per_week    0.56
attendance_pct          0.42
sleep_hours            -0.11
Name: final_score, dtype: float64
```

The parentheses around the expression let a long method chain continue over several lines without a backslash.

### Category columns against the target

```python
for column in ["internet_access", "gender"]:
    print(students.groupby(column)["final_score"].agg(["count", "mean", "median"]).round(1))
```

Output:

```
                 count  mean  median
internet_access                     
No                  57  58.6    59.0
Yes                343  64.7    65.0
        count  mean  median
gender                     
Female    207  64.2    64.0
Male      193  63.4    64.0
```

Always print the count beside the mean. A difference between two means is only meaningful when both groups contain enough rows. Here the internet gap is about 6 points (mean and median agree), and the gender gap is under 1 point, with identical medians.

### Two category columns: cross-tabulation

A **cross-tabulation** counts the rows for every combination of two categorical columns. With `normalize="index"`, each row is converted to proportions that add up to 1:

```python
print(pd.crosstab(students["gender"], students["internet_access"], normalize="index").round(2))
```

Output:

```
internet_access    No   Yes
gender                     
Female           0.11  0.89
Male             0.18  0.82
```

11% of female students and 18% of male students have no internet access. This check matters for the next step: if almost all students without internet access were male, an apparent "gender effect" could really be an internet effect. Here the difference is moderate.

### The bivariate charts

```python
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
sns.regplot(data=students, x="previous_score", y="final_score", scatter_kws={"alpha": 0.3}, ax=axes[0])
axes[0].set(title="Previous score (r = 0.63)", xlabel="Previous score", ylabel="Final score")
sns.regplot(data=students, x="study_hours_per_week", y="final_score", scatter_kws={"alpha": 0.3}, ax=axes[1])
axes[1].set(title="Study hours (r = 0.56)", xlabel="Study hours per week", ylabel="")
sns.boxplot(data=students, x="internet_access", y="final_score", order=["Yes", "No"], ax=axes[2])
axes[2].set(title="Internet access", xlabel="", ylabel="")
fig.suptitle("Bivariate view: each factor against the final score")
fig.tight_layout()
plt.show()
```

Output:

![Three charts: two regression plots with upward lines, and box plots showing lower scores without internet access](images/02-bivariate.png)

Putting the correlation coefficient in the title lets the reader connect the number with the picture.

Answer to question 2: previous score (0.63) and study hours (0.56) have the strongest relationships with the final score, followed by attendance (0.42). Sleep has a weak, curved relationship (Day 23, Section 6) that the correlation coefficient understates.

---

## 9. Step 7: Segments and Multivariate Analysis

**Multivariate analysis** examines three or more variables together. Its main purpose in an EDA is to test whether a relationship found in Step 6 survives when another variable is taken into account.

### Is there a confounding variable?

A **confounding variable** is a third variable that influences both variables being compared. It can create a relationship that is not real, or hide one that is. Question 3 found that students without internet access score about 6 points lower. A possible explanation: perhaps they simply study less, and study hours, not internet access, explain the gap. Check it:

![A possible confounding variable. Internet access is linked to the final score: students without it average 58.6, students with it 64.7. Study hours could sit behind both: students without internet study 11.0 hours a week on average and those with it 12.2 hours, and more study goes with higher scores. To test it, compare students with similar study hours.](images/confounder.svg)

```python
print(students.groupby("internet_access")["study_hours_per_week"].mean().round(1))
```

Output:

```
internet_access
No     11.0
Yes    12.2
Name: study_hours_per_week, dtype: float64
```

Students without internet access do study about 1.2 hours less per week. Is that enough to explain a 6-point gap? To find out, compare students with **similar** study hours.

### Binning into segments

![pd.cut turns study hours into five bands using the edges 0, 5, 10, 15, 20 and 40. Each band includes its right edge: 5.0 hours falls in 0-5 and 5.1 in 5-10. The bands hold 33, 132, 135, 59 and 41 students, with mean final scores 53.0, 60.0, 64.4, 69.6 and 74.8. The last edge, 40, is above the maximum of 35 hours.](images/cut-bins.svg)

**Binning** converts a numeric column into ranges, so that it can be used as a category. Each range defines a **segment**: a subset of rows that share a property. `pd.cut()` does the binning:

```python
students["study_band"] = pd.cut(
    students["study_hours_per_week"],
    bins=[0, 5, 10, 15, 20, 40],
    labels=["0-5", "5-10", "10-15", "15-20", "20+"],
)
print(students.groupby("study_band")["final_score"].agg(["count", "mean"]).round(1))
```

Output:

```
            count  mean
study_band             
0-5            33  53.0
5-10          132  60.0
10-15         135  64.4
15-20          59  69.6
20+            41  74.8
```

How `pd.cut()` works:

- `bins` lists the edges. Six edges create five bins: 0 to 5, 5 to 10, and so on.
- Each bin includes its right edge and excludes its left edge. A student with exactly 5.0 hours falls into `0-5`, and 5.1 into `5-10`.
- `labels` names the bins. There must be exactly one label fewer than there are edges.
- The last edge, 40, must be at least as large as the maximum value (35). A value outside every bin becomes `NaN` without an error.
- The result is an ordered categorical column, so `groupby()` and seaborn keep the bands in label order.

The average score rises steadily across the bands, from 53.0 to 74.8, with no sign of levelling off in this data.

### Comparing within segments

A pivot table (Day 21) shows the internet gap inside each study band:

```python
table = students.pivot_table(
    index="study_band", columns="internet_access", values="final_score", aggfunc="mean"
)
print(table.round(1))
counts = students.pivot_table(
    index="study_band", columns="internet_access", values="final_score", aggfunc="count"
)
print(counts)
```

Output:

```
internet_access    No   Yes
study_band                 
0-5              50.0  53.9
5-10             56.8  60.5
10-15            58.9  65.3
15-20            65.3  70.1
20+              70.8  75.2
internet_access  No  Yes
study_band              
0-5               8   25
5-10             18  114
10-15            20  115
15-20             7   52
20+               4   37
```

In every band, students with internet access score between 3.7 and 6.4 points higher than students without it who study a similar amount. The gap does not disappear when study hours are held roughly constant, so the small difference in study hours does not explain it. But the count table is just as important: some cells contain only 4 or 7 students, so those cell averages are uncertain.

The same comparison as a chart. `sns.pointplot()` draws the mean of each group as a point with a confidence interval, and joins the points of each `hue` group with a line. `dodge=0.2` shifts the two groups sideways slightly so that their error bars do not overlap:

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.pointplot(
    data=students,
    x="study_band",
    y="final_score",
    hue="internet_access",
    hue_order=["Yes", "No"],
    dodge=0.2,
    ax=ax,
)
ax.set(
    title="Average final score by study band and internet access",
    xlabel="Study hours per week",
    ylabel="Average final score",
)
plt.show()
```

Output:

![Two rising lines; the line for students with internet access is above the other in every band, with wide error bars for the No group](images/03-segments.png)

Answer to question 4: yes. A gap of 3.7 to 6.4 points appears in every study band. The wide error bars on the `No` line show that the size of the gap in each individual band is uncertain.

---

## 10. Step 8: Write the Findings

A **finding** is a short, specific statement about the data, supported by a number. A **caveat** is a stated limitation that tells the reader how far a finding can be trusted. A finding without a number is an opinion, and a finding without its caveat can mislead.

| Weak statement | Strong finding |
|---|---|
| "Internet matters." | "Students without internet access scored 6.1 points lower on average (58.6 vs 64.7). A gap of 3.7 to 6.4 points remains among students with similar study hours. Caveat: only 57 students have no internet access." |
| "Studying helps." | "Average final score rises in every study band, from 53.0 for 0 to 5 hours a week to 74.8 for more than 20 hours (r = 0.56)." |
| "Gender has an effect." | "Female and male students scored almost the same (means 64.2 and 63.4, identical medians of 64)." |

Rules for writing findings:

1. One finding per sentence or short paragraph, each with at least one number.
2. Compare: "lower than", "higher than", "the same as". A number without a comparison has no meaning.
3. Describe relationships, not causes. Write "is associated with" or "is related to", not "causes" or "improves", unless the data comes from a controlled experiment.
4. State the caveats: small groups, missing values, and how the data was collected.
5. Answer the questions you wrote in Step 1, in the same order.

### An example `findings.md`

```markdown
# Student Performance EDA: Findings

Data: datasets/student_performance.csv. One row per student; 403 rows, 400 after cleaning.

## Cleaning log
| Step | Reason | Rows affected |
|---|---|---|
| Removed exact duplicate rows | records S243, S246 and S312 appeared twice | 3 removed |
| Kept missing sleep_hours as missing | 1.7% missing; imputing would distort the distribution | 7 rows |

## Findings
1. Final scores are roughly symmetric around a median of 64 (range 33 to 91); no values are impossible.
2. Previous score (r = 0.63), study hours (r = 0.56) and attendance (r = 0.42) are the habits
   most strongly related to the final score.
3. Students without internet access scored 6.1 points lower on average (58.6 vs 64.7).
4. An internet gap of 3.7 to 6.4 points remains within every study-hour band, so it is not
   explained by differences in study hours.
5. Gender shows no meaningful difference (means 64.2 and 63.4, identical medians).

## Caveats
- Only 57 students have no internet access; some segment cells hold fewer than 10 students.
- The data is observational: these are associations, not proven causes.
- Study hours and attendance are correlated (r = 0.58), so their separate effects are hard to separate.
```

This file is what turns an analysis into something useful. In a job, it is what you send to the person who asked the question. In an interview, it is what you talk through.

---

## 11. Organising the EDA Script

As an EDA grows, a single long script becomes hard to read. Organise it with one function per step, as you learned in Week 2, and a `main()` function that runs the steps in order:

![main() runs the EDA steps in order: load_data() reads the raw CSV file, check_quality(raw), clean(raw), check_quality(students) again to prove the cleaning worked with 0 duplicates, and analyse(students), which saves the charts. The raw file is only read, never edited.](images/eda-script.svg)

```python
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"
IMAGES_DIR = Path(__file__).resolve().parent / "images"


def load_data() -> pd.DataFrame:
    """Load the raw dataset and print its structure."""
    ...


def check_quality(df: pd.DataFrame) -> None:
    """Print missing values, duplicates, rule violations and category counts."""
    ...


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the cleaning steps listed in the cleaning log and return a new DataFrame."""
    ...


def analyse(df: pd.DataFrame) -> None:
    """Print the univariate, bivariate and segment summaries, and save the charts."""
    ...


def main() -> None:
    sns.set_theme(style="whitegrid")
    IMAGES_DIR.mkdir(exist_ok=True)
    raw = load_data()
    check_quality(raw)
    students = clean(raw)
    check_quality(students)
    analyse(students)


if __name__ == "__main__":
    main()
```

Two habits in this layout matter in professional work:

- **Run the quality checks again after cleaning.** The second run must show 0 duplicates and no rule violations. This proves that the cleaning did what the log says.
- **Never edit the raw file.** All changes happen in code, so the whole analysis can be repeated from the original data, and every change is visible in the script.

The `...` (Ellipsis) inside each function is a placeholder that you replace with the code from Sections 4 to 9.

### Jupyter notebooks

Many data scientists do EDA in a Jupyter notebook, a document that mixes code cells, their output and charts in one file. Notebooks are convenient for exploring, but they make it easy to run cells out of order and hard to review changes in Git. This course uses scripts. If you want to try notebooks later, install JupyterLab in your virtual environment with `pip install jupyterlab` and start it with `jupyter lab`. The method in this lesson is the same in both.

---

## 12. The EDA Checklist

Use this checklist for every dataset you analyse, including today's practice.

```
[ ] 1. Goal and target variable written down
[ ] 2. 3 to 5 specific analysis questions written down
[ ] 3. What one row represents is stated
[ ] 4. shape, info() and the column documentation checked
[ ] 5. Missing values: count and percentage per column
[ ] 6. Duplicates: exact rows and duplicate IDs
[ ] 7. Validity rules written and tested in code for every numeric column
[ ] 8. value_counts(dropna=False) for every category column
[ ] 9. Every cleaning decision made, applied in code and written in the cleaning log
[ ] 10. Quality checks run again after cleaning
[ ] 11. Univariate: describe(), skew(), a chart per column
[ ] 12. Bivariate: every column against the target, with counts beside every mean
[ ] 13. Multivariate: the main finding tested within segments; possible confounders checked
[ ] 14. Findings written with numbers, comparisons and caveats
[ ] 15. The script runs from start to finish and saves every chart
```

---

## Common Errors

| Code | Error | Cause | Fix |
|---|---|---|---|
| `students.drop_duplicates()` | no error, but the duplicates remain | the method returns a new DataFrame; the result was not assigned | `students = students.drop_duplicates()` |
| `students["sleep_hours"].fillna(7.2, inplace=True)` | `ChainedAssignmentError: A value is being set on a copy of a DataFrame or Series through chained assignment using an inplace method.` (a warning; the column is not changed) | with Copy-on-Write (Day 20), `students["sleep_hours"]` behaves as a copy | `students["sleep_hours"] = students["sleep_hours"].fillna(7.2)` |
| `students[students["attendance_pct"] > 100 or students["final_score"] > 100]` | `ValueError: The truth value of a Series is ambiguous. Use a.empty, a.item(), a.any() or a.all().` | `or` cannot combine two Series | use `\|` and wrap each condition in parentheses |
| `students.skew()` | `TypeError: Cannot perform reduction 'skew' with string dtype` | the DataFrame contains text columns | select numeric columns first, or use `students.skew(numeric_only=True)` |
| `students["Sleep_hours"]` | `KeyError: 'Sleep_hours'` | column names are case-sensitive | check `students.columns` |
| `pd.cut(hours, bins=[0, 5, 10, 40], labels=["low", "mid"])` | `ValueError: Bin labels must be one fewer than the number of bin edges` | 4 edges make 3 bins, but only 2 labels were given | give one label per bin |
| `pd.cut(hours, bins=[0, 5, 10, 20], labels=["low", "mid", "high"])` | no error, but 41 values become `NaN` | values above the last edge (20) fall in no bin | make the last edge at least `hours.max()`, then check `isna().sum()` |
| comparing group means without counts | no error, but a misleading conclusion | a mean from 4 rows looks as reliable as a mean from 400 | always print `count` beside `mean` |

---

## Summary

```python
# 2. First look
df.shape  df.info()  df.head()

# 3. Quality checks
missing = df.isna().sum(); missing[missing > 0]           # missing values
df.duplicated().sum()  df["id"].duplicated().sum()          # duplicates
df[df.duplicated(keep=False)]                               # see every copy
df.describe().round(1).T                                    # ranges, one column per row
(~df["col"].between(0, 100)).sum()                          # validity rule violations
df["cat"].value_counts(dropna=False)                        # category consistency

# 4. Clean (and write each step in the cleaning log)
df = df.drop_duplicates().reset_index(drop=True)
df["col"] = df["col"].fillna(value)                         # only if imputation is justified

# 5. Univariate
df[numeric_cols].skew()                                     # 0 symmetric, > 0 long right tail
df["cat"].value_counts(normalize=True)                      # proportions
for ax, col in zip(axes.flat, numeric_cols): ...            # one chart per column

# 6. Bivariate
df[numeric_cols].corr()["target"].drop("target").sort_values(ascending=False)
df.groupby("cat")["target"].agg(["count", "mean", "median"])
pd.crosstab(df["a"], df["b"], normalize="index")

# 7. Segments and multivariate
df["band"] = pd.cut(df["num"], bins=[...], labels=[...])   # binning
df.pivot_table(index="band", columns="cat", values="target", aggfunc="mean")
sns.pointplot(data=df, x="band", y="target", hue="cat", dodge=0.2)

# 8. Findings: number + comparison + caveat, written in findings.md
```

---

## Self-Check

Answer each question before opening the answers.

**1.** Why must data quality checks and cleaning come before univariate and bivariate analysis?

**2.** A dataset has 1,000 rows. `df.duplicated().sum()` is 12 and `df["order_id"].duplicated().sum()` is 30. What does the difference tell you?

**3.** A column `delivery_minutes` contains the values `-5` and `9999`. Which validity rule do they break, and are they outliers or errors?

**4.** Customers who use a mobile app spend more per order than website customers. App users are also younger on average. What should you check before concluding that the app causes higher spending?

**5.** Rewrite this weak statement as a strong finding: "Bengaluru jobs pay well." Assume the median salary is 13.5 lakh in Bengaluru and 12.1 lakh overall, from 170 postings.

<details>
<summary>Answers</summary>

1. Duplicates, impossible values and inconsistent categories distort every count, average and correlation. Analysing uncleaned data produces wrong results that look correct.
2. 12 rows are exact copies. A further 18 rows reuse an existing `order_id` with at least one different value, so some orders have conflicting records. These need investigation, not just `drop_duplicates()`.
3. They break the rule "delivery time is greater than 0 and below a realistic maximum". They are errors, not outliers: a negative time is impossible, and 9999 is probably a placeholder code. Set them to missing and record the step in the cleaning log.
4. Age may be a confounding variable. Compare app and website spending within age groups (segments). If the gap disappears within each age group, age, not the app, explains it.
5. Example: "Bengaluru postings offer a median salary of Rs. 13.5 lakh per year, 1.4 lakh above the median of all postings (12.1 lakh), based on 170 postings with a stated salary." A caveat could add that postings without a stated salary are excluded.

</details>

Pass mark: 4 out of 5. Next: [practice.md](practice.md)
