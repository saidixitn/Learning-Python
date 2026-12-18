# Day 24: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 24 review`.
- Today is one connected project: an EDA of `datasets/job_postings.csv`, a dataset of 606 data and AI job postings in Indian cities. Its columns are described in `datasets/README.md`. Read that section before you start.
- Build one script, `my-code/eda_jobs.py`, step by step. Each exercise adds one step to it. Keep the output of earlier steps; the script should run from start to finish at the end.
- Load the data with `Path(__file__).resolve().parents[3] / "datasets" / "job_postings.csv"`.
- Write your answers to the "Question to answer" tasks in `my-code/findings.md` as you go. That file becomes your project report.
- The printed output must match exactly, as long as you follow the cleaning decisions stated in each exercise.

### The goal

You are preparing to apply for AI engineering jobs. You want to know which roles, skills, cities and experience levels are linked with higher salaries, and whether demand for AI Engineers is growing. The target variable is `salary_lpa`: the advertised salary in lakh rupees per year (1 lakh = Rs. 1,00,000).

---

## Level 1: Fundamentals

### Exercise 1: Questions and first look

Before writing any code, write at least five analysis questions in `findings.md`, under the heading `## Questions`. They must be specific and answerable with the columns in the dataset. At least one question must be about skills and one about time.

Then load the data and print its shape and the type of each column.

Expected output:

```
(606, 9)
job_id                  str
title                   str
company_size            str
city                    str
experience_years    float64
skills                  str
salary_lpa          float64
work_mode               str
posted_date             str
dtype: object
```

Question to answer: what does one row represent? Why is `experience_years` stored as `float64`, even though the file contains only whole numbers? Why is `posted_date` stored as `str`?

<details><summary>Hint 1</summary>

A DataFrame has a `.dtypes` attribute. For the `experience_years` question, open the CSV file in a text editor and look for empty cells in the `experience_years` column. Day 21 explained what pandas does with an integer column that contains missing values.
</details>

<details><summary>Hint 2</summary>

`read_csv()` does not convert dates automatically. You will convert `posted_date` in Exercise 8.
</details>

---

### Exercise 2: Missing value report

Print a table of the columns that have missing values, with the count and the percentage (one decimal place), sorted from most to least missing. Then print the percentage of postings with a missing salary for each company size.

Expected output:

```
                  missing  percent
salary_lpa             36      5.9
experience_years       14      2.3
work_mode              14      2.3
company_size
Enterprise     2.8
Mid-size       3.9
Startup       10.5
Name: salary_lpa, dtype: float64
```

Cleaning decisions for this project (record each one in the cleaning log in `findings.md`, with its reason):

- `salary_lpa`: keep the rows; exclude postings without a salary only from salary calculations. Do **not** impute the target variable.
- `work_mode`: fill missing values with the text `Unknown` (you will do this in Exercise 4).
- `experience_years`: keep as missing.

Question to answer: startups leave the salary out far more often than other companies. How could this affect a comparison of salaries by company size?

<details><summary>Hint 1</summary>

Build a DataFrame from two Series, `isna().sum()` and the percentage, using a dictionary of columns. Then filter its rows and sort it.
</details>

<details><summary>Hint 2</summary>

The mean of a boolean Series is the proportion of `True` values. `jobs["salary_lpa"].isna()` is a boolean Series that you can group by another column, `jobs["company_size"]`.
</details>

---

### Exercise 3: Duplicates

Count the duplicate rows and the duplicate job IDs. Look at the duplicated rows side by side. Then remove the duplicates and print the new shape.

Expected output:

```
Duplicate rows: 6
Duplicate job IDs: 6
Shape after removing duplicates: (600, 9)
```

Question to answer: why is it important that the two counts are equal before you use `drop_duplicates()`?

<details><summary>Hint</summary>

The lesson (Section 5, Check 2) shows how to count both and how to display every copy with `keep=False`. Remember to assign the result of `drop_duplicates()`.
</details>

---

## Level 2: Application

### Exercise 4: Consistent city names

Print the city counts. Some cities are written in more than one way. Standardise the names so that each city appears once, then print the counts again. Also fill the missing `work_mode` values with `Unknown` and print the work mode counts.

Expected output:

```
city
Bengaluru    161
Hyderabad     97
Pune          88
Chennai       53
Mumbai        51
Noida         45
Gurugram      42
Kolkata       36
Bangalore     14
Gurgaon        8
bengaluru      5
Name: count, dtype: int64
city
Bengaluru    180
Hyderabad     97
Pune          88
Chennai       53
Mumbai        51
Gurugram      50
Noida         45
Kolkata       36
Name: count, dtype: int64
work_mode
Onsite     269
Hybrid     223
Remote      94
Unknown     14
Name: count, dtype: int64
```

<details><summary>Hint 1</summary>

There are two kinds of problem: capitalisation (`bengaluru`), and old city names that are still widely used (`Bangalore` for Bengaluru, `Gurgaon` for Gurugram). Fix the first with a `.str` method, the second with a mapping.
</details>

<details><summary>Hint 2</summary>

`.str.strip().str.title()` removes surrounding spaces and capitalises each word. `Series.replace({"old": "new", ...})` replaces whole values using a dictionary.
</details>

---

### Exercise 5: Salary sanity check

Print the summary statistics of `salary_lpa` (rounded to two decimals). Something is wrong with the maximum. Find and print the postings with a salary above 100 lakh. These are data-entry errors: the salary was typed with an extra digit. Replace them with missing values, record the step in the cleaning log, and print the summary statistics again.

Expected output:

```
count    564.00
mean      14.19
std       14.92
min        3.40
25%        9.10
50%       12.10
75%       16.70
max      300.00
Name: salary_lpa, dtype: float64
   job_id        title  experience_years  salary_lpa
43  J0044  ML Engineer               3.0       158.0
58  J0059  AI Engineer               5.0       300.0
count    562.00
mean      13.42
std        6.36
min        3.40
25%        9.10
50%       12.10
75%       16.60
max       57.80
Name: salary_lpa, dtype: float64
```

Questions to answer: (1) Why did two wrong values change the mean by almost 0.8 lakh but leave the median unchanged? (2) Why is replacing them with missing values safer than dividing them by 10? (3) Is the new maximum, 57.8, an error or a real value? What would you check?

<details><summary>Hint 1</summary>

Use `.loc[condition, "salary_lpa"] = np.nan` to change only the matching cells (Day 20). Import NumPy as `np`.
</details>

<details><summary>Hint 2</summary>

For question 3, print the row with the maximum salary and look at its title, experience and skills. Compare it with the other postings for the same title.
</details>

---

### Exercise 6: Univariate analysis

Print the share of postings for each job title, as a percentage with one decimal place. Print the skewness of `salary_lpa` with two decimal places. Save a figure with a histogram of `salary_lpa` and a count plot of `title`, sorted from most to least frequent.

Expected output:

```
title
Data Analyst        23.5
Data Scientist      18.7
ML Engineer         17.0
Python Developer    14.8
AI Engineer         13.7
Data Engineer       12.3
Name: proportion, dtype: float64
Salary skew: 1.70
```

Question to answer: the salary distribution is strongly skewed. Should you report the mean or the median salary in your findings? Why?

<details><summary>Hint 1</summary>

`value_counts(normalize=True)` returns proportions. Multiply by 100 and round.
</details>

<details><summary>Hint 2</summary>

`sns.countplot()` accepts `order=`. The index of `value_counts()` is already sorted from most to least frequent. Long title names fit better on the y-axis: pass the column as `y=` instead of `x=`.
</details>

---

## Level 3: Challenge

### Exercise 7: What is related to salary?

Use only postings with a stated salary. Print:

1. the number of postings and the median salary per title, sorted by median from highest to lowest
2. the number of postings and the median salary per experience band: `0-2`, `3-5`, `6-9` and `10+` years
3. the same for each city, keeping only cities with at least 30 postings with a salary
4. the correlation between experience and salary

Save a box plot of salary by title, in the same order as table 1.

Expected output:

```
Postings with a salary: 562
                  count  median
title                          
AI Engineer          77   17.80
ML Engineer          94   14.65
Data Scientist      101   13.40
Data Engineer        70   11.90
Python Developer     85    9.50
Data Analyst        135    8.10
          count  median
exp_band               
0-2         236     9.3
3-5         199    13.7
6-9          94    17.1
10+          20    20.1
           count  median
city                    
Bengaluru    170   13.45
Hyderabad     93   12.50
Pune          86   12.50
Gurugram      43   11.80
Mumbai        48   11.75
Kolkata       33   11.50
Chennai       49   10.70
Noida         40   10.65
Correlation between experience and salary: 0.62
```

Questions to answer: (1) Bengaluru has the highest median salary. Before concluding that "Bengaluru pays more", what else could explain it? Check one possible confounding variable with a cross-tabulation of city and title. (2) Why does the `10+` band need a caveat?

<details><summary>Hint 1</summary>

`dropna(subset=["salary_lpa"])` gives a DataFrame of postings with a salary. Use it for every calculation in this exercise.
</details>

<details><summary>Hint 2</summary>

Experience values are whole numbers starting at 0. With `pd.cut()`, a bin includes its right edge but not its left edge, so the first edge must be below 0. Edges of `[-1, 2, 5, 9, 20]` produce the four bands. The band counts add up to fewer than 562 because some postings have no experience value.
</details>

<details><summary>Hint 3</summary>

For the city table, aggregate first, then filter the aggregated table on its `count` column.
</details>

---

### Exercise 8: Skills, the LLM premium and the trend

Part A. The `skills` column holds several skills separated by semicolons. Count how often each skill appears and print the 10 most common.

Part B. Does listing `llm` as a skill go with a higher salary? A plain comparison of postings with and without `llm` would be misleading, because almost all AI Engineer postings list it, and AI Engineers are the best-paid title. Compare **within each title** instead: print the count and median salary per title, split by whether the posting lists `llm`.

Part C. Convert `posted_date` to a date type. Count the AI Engineer postings per month and save a line chart of the trend.

Expected output:

```
skills
python          539
sql             344
statistics      188
llm             155
scikit-learn    142
excel           141
cloud           133
docker          117
pandas          102
pytorch          92
Name: count, dtype: int64
                          count  median
title            has_llm               
AI Engineer      True        77    17.8
Data Analyst     False      135     8.1
Data Engineer    False       70    11.9
Data Scientist   False       63    12.0
                 True        38    15.2
ML Engineer      False       67    14.4
                 True        27    14.9
Python Developer False       85     9.5
posted_date
2026-01     1
2026-02     1
2026-03     1
2026-05     3
2026-06     5
2026-07     9
2026-08    10
2026-09    13
2026-10    17
2026-11    22
Freq: M, Name: count, dtype: int64
```

Questions to answer: (1) For which titles can the LLM comparison be made at all, and what does it show for each? (2) Why is this within-title comparison more honest than one overall comparison? (3) April has no row in the monthly table. What does that mean, and how should a chart show it?

<details><summary>Hint 1</summary>

`.str.split(";")` turns each string into a list. The Series method `explode()` turns a Series of lists into one row per list item. Then use `value_counts()`.
</details>

<details><summary>Hint 2</summary>

Create a boolean column `has_llm` with `.str.contains("llm")`. `groupby()` accepts a list of two columns.
</details>

<details><summary>Hint 3</summary>

`pd.to_datetime()` converts the column (Day 21). The `.dt.to_period("M")` method turns each date into its month. Count the months with `value_counts()` and sort by the index.
</details>

---

## Project: Data Job Market Report

Turn your script and notes into a finished EDA report that you could show in an interview.

**Requirements**

- [ ] `my-code/eda_jobs.py` is organised into functions (`load_data`, `check_quality`, `clean`, `analyse`, `main`) with an `if __name__ == "__main__":` block, as in Section 11 of the lesson
- [ ] `check_quality()` runs on the raw data and again on the cleaned data; the second run shows 0 duplicate rows and only the 8 city names
- [ ] At least five charts saved in `my-code/images/`, each with a title and labelled axes: salary distribution, salary by title, salary by experience band, top skills (horizontal bar chart) and AI Engineer postings per month
- [ ] `my-code/findings.md` contains: the goal, your questions, the cleaning log (at least five steps, with rows affected), at least six findings and a caveats section
- [ ] Every finding contains a number and a comparison, and describes an association, not a cause
- [ ] At least one finding uses a within-group comparison (such as the LLM comparison within titles)
- [ ] The script prints a short summary at the end

**Sample run (last lines)**

```
Rows: 606 raw, 600 after cleaning
Postings with a stated salary: 562
Median salary: Rs. 12.1 lakh per year
Highest-paying title (median): AI Engineer, Rs. 17.8 lakh
Most requested skill: python (539 postings)
Saved 5 charts to images/
```

**Extensions**

- Count the skills separately for each title. Which three skills should you learn next for an AI Engineer role, according to this data?
- Compare the median salary of `Remote`, `Hybrid` and `Onsite` postings within each title. Is there a remote-work premium?
- Repeat the experience-band analysis for AI Engineers only. How quickly does the median salary grow with experience compared with Data Analysts?
- Ask a reviewer (or Claude, with `Day 24 review`) to read only your `findings.md`, without the script. If they have to ask what a number means, rewrite that finding.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Every "Question to answer" answered in `findings.md`
- [ ] Data job market report completed: script, charts and findings
- [ ] Self-check score of 4/5 or higher
- [ ] The EDA checklist from Section 12 of the lesson ticked off for this dataset
- [ ] Code committed and pushed to GitHub

Next: [Day 25: Machine Learning with scikit-learn, Part 1](../day-25-scikit-learn-part-1/lesson.md)
