"""More lesson diagrams for Week 4 (Days 22-30), added to explain each topic step by step.

Colours (see TONES in diagrams.py): blue = code, names, inputs; green = results;
yellow = the one thing to look at; red = errors, removed; purple = types, structure;
orange = a step or action; gray = neutral containers. At most three per diagram.
"""
from site_builder.diagrams import D, diagram


def cw(size):
    """Width of one monospace character drawn by D.text at this size."""
    return 0.6 * (size - 1.5)


# ------------------------------------------------------------------ Day 24
@diagram("day-24-*", "## 5. Step 3: Data Quality Checks")
def quality_checks():
    d = D("quality-checks", 720, 330, "The four data quality checks and what each found in the student data. Missing values with isna().sum(): 7 in sleep_hours, which is 1.7 percent. Duplicates with duplicated().sum(): 3 extra rows. Valid ranges with between(): 0 violations. Category consistency with value_counts(): every spelling consistent.")
    d.title("Four checks, every time")
    cards = (("Missing\nvalues", "`isna().sum()`", "`7` in `sleep_hours`\n(`1.7%`)"),
             ("Duplicates", "`duplicated().sum()`", "`3` extra rows"),
             ("Valid\nranges", "`between()`", "`0` violations"),
             ("Category\nspelling", "`value_counts()`", "All consistent"))
    for i, (name, tool, result) in enumerate(cards):
        x = 18 + i * 174
        d.box(x, 66, 162, 58, name, tone="orange", size=14)
        d.arrow((x + 81, 126), (x + 81, 146))
        d.box(x, 150, 162, 44, tool, tone="blue", size=13)
        d.arrow((x + 81, 196), (x + 81, 216))
        d.box(x, 220, 162, 56, result, tone="green", size=13)
    d.text(360, 306, "Run all four, even when the data looks clean", size=14)
    return d


@diagram("day-24-*", "### Check 2: Duplicates")
def duplicated_keep():
    d = D("duplicated-keep", 720, 410, "The six duplicated rows, sorted by student_id. Each student appears twice: S243 at index 242 and 400, S246 at 245 and 402, S312 at 311 and 401. duplicated() marks only the later copy True, so its sum is 3. duplicated(keep=False) marks every copy True, so you can see both copies side by side.")
    d.title("`duplicated()` and `keep=False`")
    rows = ((242, "S243", False), (400, "S243", True), (245, "S246", False),
            (402, "S246", True), (311, "S312", False), (401, "S312", True))
    x0, w, h = 100, 130, 34
    heads = ("index", "`student_id`", "`duplicated()`", "`keep=False`")
    for c, head in enumerate(heads):
        d.box(x0 + c * w, 66, w, h, head, r=0, size=13)
    for i, (idx, sid, dup) in enumerate(rows):
        y = 108 + i * h + (i // 2) * 10
        d.box(x0, y, w, h, f"`{idx}`", r=0, size=13)
        d.box(x0 + w, y, w, h, f"`{sid}`", r=0, size=13)
        d.box(x0 + 2 * w, y, w, h, f"`{dup}`", r=0, size=13, tone="yellow" if dup else None)
        d.box(x0 + 3 * w, y, w, h, "`True`", r=0, size=13, tone="blue")
    for p in range(3):
        y1 = 108 + p * (2 * h + 10)
        d.bracket(x0 - 6, y1 + 3, y1 + 2 * h - 3, side="left", label="Same\nrow", size=12)
    d.text(x0 + 2.5 * w, 354, "`.sum()` = `3`", size=14)
    d.text(x0 + 3.5 * w, 354, "Every copy", size=14)
    d.text(360, 388, "The first copy is `False`; only the extra copy counts", size=13)
    return d


@diagram("day-24-*", "### Decide how to handle missing values")
def impute_spike():
    d = D("impute-spike", 720, 340, "Students with exactly 7.2 hours of sleep: 17 before filling, 24 after filling the 7 missing values with the median 7.2. The 7 invented values form an artificial spike, so the decision is to keep them missing.")
    d.title("Filling with the median builds a spike")
    base, k = 262, 6
    d.line((150, base), (570, base))
    d.text(360, 66, "Students at exactly `7.2` hours of sleep", size=14)
    d.box(200, base - 17 * k, 110, 17 * k, tone="blue", r=0)
    d.text(255, base - 17 * k - 16, "`17`", size=16)
    d.text(255, base + 22, "Before filling", size=14)
    d.box(410, base - 17 * k, 110, 17 * k, tone="blue", r=0)
    d.box(410, base - 24 * k, 110, 7 * k, "`+7`", tone="red", r=0, size=15)
    d.text(465, base - 24 * k - 16, "`24`", size=16)
    d.text(465, base + 22, "After `fillna(7.2)`", size=14)
    d.arrow((590, base - 20 * k), (526, base - 20 * k))
    d.text(596, base - 20 * k - 10, "Invented", size=13, anchor="start")
    d.text(596, base - 20 * k + 10, "values", size=13, anchor="start")
    d.box(170, 300, 380, 30, "Decision: keep the `7` values missing", r=15, tone="green", size=13)
    return d


@diagram("day-24-*", "### Is there a confounding variable?")
def confounder():
    d = D("confounder", 720, 350, "A possible confounding variable. Internet access is linked to the final score: students without it average 58.6, students with it 64.7. Study hours could sit behind both: students without internet study 11.0 hours a week on average and those with it 12.2 hours, and more study goes with higher scores. To test it, compare students with similar study hours.")
    d.title("Could a third variable explain the gap?")
    d.box(250, 66, 220, 56, "`study_hours_per_week`", tone="yellow", size=13)
    d.box(20, 236, 200, 56, "`internet_access`", tone="blue", size=14)
    d.box(500, 236, 200, 56, "`final_score`", tone="green", size=14)
    d.arrow((222, 264), (497, 264))
    d.text(360, 246, "No `58.6`   Yes `64.7`", size=13)
    d.text(360, 284, "a gap of about `6` points", size=12)
    d.arrow((300, 124), (150, 233), dashed=True)
    d.arrow((420, 124), (570, 233), dashed=True)
    d.text(186, 160, "No `11.0` h", size=13, anchor="end")
    d.text(186, 184, "Yes `12.2` h", size=13, anchor="end")
    d.text(534, 172, "More study,\nhigher score", size=13, anchor="start")
    d.text(360, 326, "Test: compare students with similar study hours", size=14)
    return d


@diagram("day-24-*", "### Binning into segments")
def cut_bins():
    d = D("cut-bins", 720, 330, "pd.cut turns study hours into five bands using the edges 0, 5, 10, 15, 20 and 40. Each band includes its right edge: 5.0 hours falls in 0-5 and 5.1 in 5-10. The bands hold 33, 132, 135, 59 and 41 students, with mean final scores 53.0, 60.0, 64.4, 69.6 and 74.8. The last edge, 40, is above the maximum of 35 hours.")
    d.title("`pd.cut()`: six edges make five bands")

    def x(v):
        return 150 + v * 13.5

    labels = ("0-5", "5-10", "10-15", "15-20", "20+")
    edges = (0, 5, 10, 15, 20, 40)
    counts = (33, 132, 135, 59, 41)
    means = ("53.0", "60.0", "64.4", "69.6", "74.8")
    for i, lab in enumerate(labels):
        x1, x2 = x(edges[i]), x(edges[i + 1])
        d.box(x1, 74, x2 - x1, 46, f"`{lab}`", r=0, size=14, tone="blue")
        d.text((x1 + x2) / 2, 214, f"`{counts[i]}`", size=14)
        d.text((x1 + x2) / 2, 246, f"`{means[i]}`", size=14, )
    d.line((x(0), 140), (x(40), 140))
    for e in edges:
        d.line((x(e), 134), (x(e), 146))
        d.text(x(e), 164, f"`{e}`", size=13)
    d.triangle(x(35), 132, 14, tone="yellow")
    d.text(x(35), 186, "max `35`", size=12)
    d.text(20, 97, "Band", size=14, anchor="start")
    d.text(20, 164, "Hours", size=14, anchor="start")
    d.text(20, 214, "Count", size=14, anchor="start")
    d.text(20, 246, "Mean\nscore", size=13, anchor="start", lh=16)
    d.text(360, 296, "Right edge included: `5.0` goes in `0-5`, `5.1` in `5-10`", size=13)
    return d


@diagram("day-24-*", "## 11. Organising the EDA Script")
def eda_script():
    d = D("eda-script", 720, 330, "main() runs the EDA steps in order: load_data() reads the raw CSV file, check_quality(raw), clean(raw), check_quality(students) again to prove the cleaning worked with 0 duplicates, and analyse(students), which saves the charts. The raw file is only read, never edited.")
    d.title("`main()` runs one function per step")
    d.box(12, 74, 696, 120, None, dashed=True)
    d.text(26, 92, "`main()`", size=14, anchor="start")
    steps = ("`load_data()`", "`check_quality`\n`(raw)`", "`clean(raw)`", "`check_quality`\n`(students)`", "`analyse`\n`(students)`")
    w, gap, x0 = 116, 20, 26
    for i, s in enumerate(steps):
        x = x0 + i * (w + gap)
        d.box(x, 108, w, 66, s, size=12, tone="green" if i == 3 else "orange")
        if i < 4:
            d.arrow((x + w + 2, 141), (x + w + gap - 2, 141))
    d.arrow((x0 + w / 2, 254), (x0 + w / 2, 178))
    d.box(x0 - 16, 258, w + 32, 40, "Raw CSV", tone="blue", size=13)
    d.text(x0 + w / 2 + 8, 218, "read only", size=12, anchor="start")
    cx = x0 + 3 * (w + gap) + w / 2
    d.text(cx, 226, "Proves the cleaning:\n`0` duplicates", size=12)
    ax = x0 + 4 * (w + gap) + w / 2
    d.arrow((ax, 178), (ax, 254))
    d.box(ax - 70, 258, 140, 40, "Charts in `images/`", tone="green", size=12)
    return d


# ------------------------------------------------------------------ Day 25
@diagram("day-25-*", "## 5. Your First Model: Linear Regression with One Feature")
def line_model():
    d = D("line-model", 720, 380, "The trained model is a straight line: price = -7.02 + 0.0983 times area. The intercept, -7.02 lakh, is where the line meets an area of 0. The slope, 0.0983 lakh per square foot, is how much the price rises for each extra square foot. Reading the line at 1,200 square feet gives 110.9 lakh; at 800 it gives 71.6 and at 1,600 it gives 150.2.")
    d.title("A model is a line with two learned numbers")

    def X(a):
        return 140 + a * 0.23

    def Y(p):
        return 300 - p * 1.0

    d.line((X(0), Y(-20)), (X(0), Y(205)))
    d.line((X(0), Y(0)), (X(2080), Y(0)))
    for a in (0, 800, 1200, 1600, 2000):
        d.line((X(a), Y(0) - 4), (X(a), Y(0) + 4))
        d.text(X(a), Y(0) + 20, f"`{a}`", size=12)
    for p in (0, 50, 100, 150):
        d.line((X(0) - 4, Y(p)), (X(0) + 4, Y(p)))
        d.text(X(0) - 10, Y(p), f"`{p}`", size=12, anchor="end")
    d.text(X(2080), Y(0) + 46, "Area (sq ft)", size=13, anchor="end")
    d.text(36, Y(100), "Price\n(lakh)", size=13, anchor="start")
    d.line((X(0), Y(-7.02)), (X(2000), Y(-7.02 + 0.0983 * 2000)))
    for a, p in ((800, 71.6), (1600, 150.2)):
        d.circle(X(a), Y(p), 5, tone="green")
    d.line((X(1200), Y(0)), (X(1200), Y(110.9)), dashed=True)
    d.line((X(0), Y(110.9)), (X(1200), Y(110.9)), dashed=True)
    d.circle(X(1200), Y(110.9), 6, tone="yellow")
    d.text(X(1200) + 14, Y(110.9) + 10, "`1200` sq ft gives `110.9`", size=13, anchor="start")
    # slope step: 400 sq ft along, 39.3 up
    sx = X(1600)
    d.line((sx, Y(150.2)), (X(2000), Y(150.2)), dashed=True)
    d.line((X(2000), Y(150.2)), (X(2000), Y(189.6)), dashed=True)
    d.text(X(2000) + 10, Y(170), "slope\n`0.0983`\nper sq ft", size=12, anchor="start", lh=17)
    d.arrow((X(0) + 70, Y(-7.02) + 26), (X(0) + 6, Y(-7.02) + 4))
    d.text(X(0) + 76, Y(-7.02) + 30, "intercept `-7.02`", size=12, anchor="start")
    d.box(170, 58, 380, 36, "`price = -7.02 + 0.0983 * area`", tone="blue", size=14)
    return d


@diagram("day-25-*", "### Making predictions")
def fit_predict():
    d = D("fit-predict", 720, 290, "The estimator pattern. LinearRegression() creates an untrained model with no fitted attributes. fit() learns from the 400 training flats and stores the fitted attributes coef_ 0.0983 and intercept_ -7.02. predict() applies them to new areas of 800, 1,200 and 1,600 square feet and returns 71.6, 110.9 and 150.2 lakh.")
    d.title("Create, `fit()`, then `predict()`")
    d.text(110, 76, "1. Create", size=14)
    d.text(360, 76, "2. Fit", size=14)
    d.text(610, 76, "3. Predict", size=14)
    d.box(20, 100, 176, 84, "`LinearRegression()`\nno `coef_` yet", size=13)
    d.arrow((198, 142), (266, 142))
    d.text(232, 124, "`fit()`", size=13)
    d.box(270, 100, 180, 84, "`coef_` `0.0983`\n`intercept_` `-7.02`", tone="yellow", size=13)
    d.arrow((452, 142), (520, 142))
    d.text(486, 124, "`predict()`", size=12)
    d.box(524, 100, 176, 84, "`71.6`  `110.9`  `150.2`", tone="green", size=13)
    d.text(110, 210, "untrained", size=13)
    d.text(360, 210, "learned from `400` flats", size=13)
    d.text(610, 210, "for `800`, `1200`, `1600` sq ft", size=12)
    d.text(360, 268, "A trailing `_` means: learned during `fit()`", size=14)
    return d


@diagram("day-25-*", "### Errors, the baseline and MAE")
def errors_mae():
    d = D("errors-mae", 720, 340, "The first five test flats: Hyderabad actual 36.6, predicted 56.2, error -19.6; Mumbai 172.1 and 101.1, error 71.0; Hyderabad 74.9 and 92.0, error -17.1; Chennai 61.0 and 64.0, error -3.0; Mumbai 173.3 and 101.2, error 72.1. Taking the absolute value of each error and averaging over all 100 test flats gives the model MAE of 36.0 lakh, against 44.2 lakh for the baseline that always predicts the training mean.")
    d.title("MAE: compare each prediction with the truth")
    rows = (("Hyderabad", 36.6, 56.2), ("Mumbai", 172.1, 101.1), ("Hyderabad", 74.9, 92.0),
            ("Chennai", 61.0, 64.0), ("Mumbai", 173.3, 101.2))
    x0, y0, w, h = 20, 70, 94, 34
    heads = ("`city`", "actual", "predicted", "error", "`|error|`")
    for c, head in enumerate(heads):
        d.box(x0 + c * w, y0, w, h, head, r=0, size=13)
    for r, (city, a, p) in enumerate(rows):
        y = y0 + (r + 1) * h
        err = round(a - p, 1)
        cells = (f"`{city}`", f"`{a}`", f"`{p}`", f"`{err}`", f"`{abs(err)}`")
        for c, val in enumerate(cells):
            d.box(x0 + c * w, y, w, h, val, r=0, size=12, tone="yellow" if c == 4 else None)
    d.text(x0 + 3.5 * w, y0 + 6 * h + 18, "`actual - predicted`", size=12)
    d.text(x0 + 2.5 * w, y0 + 6 * h + 46, "MAE = the average `|error|` over all `100` test flats", size=13)
    d.arrow((x0 + 5 * w + 6, 128), (536, 128))
    d.box(540, 96, 160, 64, "Model MAE\n`36.0` lakh", tone="green", size=14)
    d.box(540, 200, 160, 64, "Baseline MAE\n`44.2` lakh", size=14)
    d.text(620, 286, "always predicts\nthe training mean", size=12)
    return d


@diagram("day-25-*", "### The R2 score")
def r2_scale():
    d = D("r2-scale", 720, 300, "The R2 scale. Below 0 is worse than the baseline. 0 is the baseline that always predicts the average. 1.0 is perfect, and 0.8 or more is usually strong. The one-feature model scores 0.232 and the five-feature model 0.245, both far from strong. On Day 26, adding the city lifts R2 above 0.8.")
    d.title("Where the two models sit on the R2 scale")

    def x(r):
        return 190 + r * 470

    d.box(40, 150, x(0) - 40, 30, None, r=0, tone="red")
    d.box(x(0), 150, x(1) - x(0), 30, None, r=0)
    d.box(x(0.8), 150, x(1) - x(0.8), 30, None, r=0, tone="green")
    for r, lab in ((0, "`0`"), (0.5, "`0.5`"), (0.8, "`0.8`"), (1, "`1.0`")):
        d.line((x(r), 180), (x(r), 190))
        d.text(x(r), 204, lab, size=13)
    d.text((40 + x(0)) / 2, 236, "Worse than\nthe baseline", size=12)
    d.text(x(0) + 8, 246, "Baseline:\nalways the mean", size=12, anchor="start")
    d.text(x(0.9), 165, "Strong", size=13)
    d.arrow((x(0.232) - 24, 108), (x(0.232), 146))
    d.text(x(0.232) - 30, 98, "One feature `0.232`", size=13, anchor="end")
    d.arrow((x(0.245) + 30, 108), (x(0.245) + 2, 146))
    d.text(x(0.245) + 36, 98, "Five features `0.245`", size=13, anchor="start")
    d.path(f"M{x(0.245) + 4} 188 Q {x(0.9)} 290 {x(0.9)} 186")
    d.arrow((x(0.9), 200), (x(0.9), 186))
    d.text(x(0.55), 282, "Day 26: add `city`", size=12)
    return d


@diagram("day-25-*", "### Measuring accuracy")
def accuracy_compare():
    d = D("accuracy-compare", 720, 312, "Accuracy compares predictions with the true classes position by position. The first ten predictions, 0 1 1 1 0 1 2 2 2 2, equal the first ten true classes, so the comparison gives True ten times. Over all 38 test flowers, 36 comparisons are True and 2 are False, and the mean of the Booleans is 36 / 38 = 0.947.")
    d.title("Accuracy: the share of matching answers")
    vals = [0, 1, 1, 1, 0, 1, 2, 2, 2, 2]
    x0, w, h = 200, 44, 38
    rows = (("`iris_predictions`", "blue"), ("`yi_test`", None))
    for r, (name, tone) in enumerate(rows):
        y = 70 + r * h
        d.text(x0 - 12, y + h / 2, name, size=13, anchor="end")
        for i, v in enumerate(vals):
            d.box(x0 + i * w, y, w, h, f"`{v}`", r=0, size=14, tone=tone)
        d.text(x0 + 10 * w + 22, y + h / 2, "...", size=14)
    y = 70 + 2 * h + 24
    d.text(x0 - 12, y + h / 2, "`==`", size=14, anchor="end")
    for i in range(10):
        d.box(x0 + i * w, y, w, h, "`True`", r=0, size=11, tone="green")
    d.text(x0 + 10 * w + 22, y + h / 2, "...", size=14)
    d.text(360, 234, "All `38` test flowers: `36` True, `2` False", size=14)
    d.box(190, 256, 340, 40, "`mean()` = `36 / 38` = `0.947`", tone="green", size=14)
    return d


@diagram("day-25-*", "### Finding what is missing")
def city_gap():
    d = D("city-gap", 720, 334, "Mean price by city: Hyderabad 74.2 lakh, Chennai 75.8, Pune 79.4, Bengaluru 90.3 and Mumbai 189.2, more than twice any other city. The model receives only the five numeric columns, so it cannot see the city and gives a Mumbai flat and a Hyderabad flat of the same size the same estimate.")
    d.title("The price gap the model cannot see")
    cities = (("Hyderabad", 74.2), ("Chennai", 75.8), ("Pune", 79.4), ("Bengaluru", 90.3), ("Mumbai", 189.2))
    x0, k = 150, 2.3
    for i, (city, m) in enumerate(cities):
        y = 70 + i * 40
        d.text(x0 - 12, y + 14, f"`{city}`", size=13, anchor="end")
        d.box(x0, y, m * k, 28, None, r=0, tone="yellow" if city == "Mumbai" else "blue")
        d.text(x0 + m * k + 10, y + 14, f"`{m}`", size=13, anchor="start")
    d.line((x0, 64), (x0, 274))
    d.text(x0 + 100, 286, "Mean price (lakh)", size=12)
    d.box(430, 92, 270, 64, "Features: `area_sqft`,\n`bedrooms`, ... no `city`", tone="red", size=12)
    d.text(360, 316, "Same area, same estimate, in Mumbai or Hyderabad", size=13)
    return d


# ------------------------------------------------------------------ Day 27
@diagram("day-27-*", "## 3. Your First FastAPI Application")
def routing():
    d = D("routing", 720, 322, 'How a request finds its endpoint. GET / matches the endpoint registered with @app.get("/"), so FastAPI calls read_root(), converts the returned dictionary to JSON and sends 200 with {"message": "API is running"}. GET /menu matches no endpoint, so FastAPI sends 404 with {"detail": "Not Found"}.')
    d.title("A request is matched to an endpoint")
    d.text(90, 72, "Request", size=14)
    d.text(602, 72, "Response", size=14)
    d.box(20, 96, 140, 52, "`GET /`", tone="blue", size=14)
    d.box(20, 206, 140, 52, "`GET /menu`", tone="blue", size=14)
    d.box(206, 64, 246, 212, None, dashed=True)
    d.text(220, 82, "`app = FastAPI()`", size=13, anchor="start")
    d.box(226, 98, 214, 60, '`@app.get("/")`\n`read_root()`', tone="orange", size=13)
    d.arrow((162, 122), (222, 122))
    d.arrow((442, 122), (500, 122))
    d.text(478, 104, "JSON", size=12)
    d.box(504, 96, 196, 56, '`200`\n`{"message": "API is running"}`', tone="green", size=11)
    d.arrow((162, 232), (500, 232))
    d.text(333, 214, "no endpoint for `/menu`", size=12)
    d.box(504, 206, 196, 52, '`404`\n`{"detail": "Not Found"}`', tone="red", size=12)
    d.text(360, 302, "Endpoint = HTTP method + path", size=14)
    return d


@diagram("day-27-*", "## 7. Path Parameters")
def path_convert():
    d = D("path-convert", 720, 320, 'Everything in a URL is text. For /orders/101 FastAPI extracts the text "101", the type hint order_id: int converts it to the integer 101, and get_order runs and returns status 200. For /orders/abc the text "abc" cannot be converted, so FastAPI returns 422 and get_order never runs.')
    d.title("The type hint converts the text in the URL")
    heads = ((95, "URL"), (255, "Extracted text"), (420, "Type hint"), (610, "Result"))
    for x, h in heads:
        d.text(x, 72, h, size=13)
    d.box(20, 96, 150, 50, "`/orders/101`", tone="blue", size=14)
    d.box(20, 206, 150, 50, "`/orders/abc`", tone="blue", size=14)
    d.box(200, 96, 110, 50, '`"101"`', size=14)
    d.box(200, 206, 110, 50, '`"abc"`', size=14)
    d.box(345, 96, 150, 160, "`order_id: int`\n\nconvert\nto integer", tone="purple", size=13)
    d.box(526, 96, 174, 50, "`get_order(101)`\n`200`", tone="green", size=13)
    d.box(526, 206, 174, 50, "`422`\nfunction never runs", tone="red", size=12)
    for y in (121, 231):
        d.arrow((172, y), (196, y))
        d.arrow((312, y), (341, y))
        d.arrow((497, y), (522, y))
    d.text(510, 106, "`101`", size=12)
    d.text(360, 296, "Bad input is stopped before your function is called", size=14)
    return d


@diagram("day-27-*", "### Reading a validation error")
def error_422():
    d = D("error-422", 720, 320, "The parts of a 422 response body. detail is a list with one dictionary per problem. type is a short code, int_parsing. loc, the part to read first, gives where the bad value came from and its name: path, order_id. msg is a readable description, Input should be a valid integer. input is the value received, abc.")
    d.title("Read a 422 error: `loc` first")
    lines = ("`{'detail': [`",
             "`  {'type': 'int_parsing',`",
             "`   'loc': ['path', 'order_id'],`",
             "`   'msg': 'Input should be ...',`",
             "`   'input': 'abc'}`",
             "`]}`")
    notes = (None, "kind of error", "where it came from + name\n`'path'`, `'query'` or `'body'`", "readable message", "the value received", None)
    x0, y0, lh = 40, 86, 34
    d.box(20, 66, 370, 6 * lh + 12, None, tone="gray")
    d.box(30, y0 + 2 * lh - 15, 300, 30, None, tone="yellow")
    for i, (line, note) in enumerate(zip(lines, notes)):
        y = y0 + i * lh
        d.text(x0, y, line, size=14, anchor="start")
        if note:
            d.arrow((470, y), (400, y))
            d.text(480, y, note, size=13, anchor="start", lh=20)
    d.text(205, 290, "One dictionary per problem", size=13)
    return d


@diagram("day-27-*", "## 11. Field Constraints")
def field_constraints():
    d = D("field-constraints", 720, 370, 'The three field constraints in OrderRequest. customer_name with min_length=2: "R" has 1 character and is rejected, "Riya" is accepted. items with gt=0 and le=20: 0 is rejected because it is not greater than 0, while 3 is accepted. distance_km with gt=0 and le=30: 45 is rejected for being above 30, while 4.5 is accepted. Pydantic reports all three problems at once.')
    d.title("`Field()` adds a rule to each field")
    rows = ((96, "`customer_name`", "`min_length=2`"), (186, "`items`", "`gt=0, le=20`"), (276, "`distance_km`", "`gt=0, le=30`"))
    for y, name, rule in rows:
        d.text(20, y - 12, name, size=14, anchor="start")
        d.text(20, y + 14, rule, size=13, anchor="start")
    # customer_name: count the characters
    d.box(250, 78, 34, 34, "`R`", r=0, tone="red", size=14)
    d.text(300, 95, "1 character: rejected", size=12, anchor="start")
    for i, ch in enumerate("Riya"):
        d.box(480 + i * 34, 78, 34, 34, f"`{ch}`", r=0, tone="green", size=14)
    d.text(560, 128, "accepted", size=12)

    def line(y, top, scale, ticks):
        x0 = 250
        d.line((x0, y), (x0 + top * scale, y))
        for t in ticks:
            d.line((x0 + t * scale, y - 5), (x0 + t * scale, y + 5))
            d.text(x0 + t * scale, y + 20, f"`{t}`", size=12)
        return lambda v: x0 + v * scale

    xi = line(196, 24, 18, (0, 5, 10, 15, 20))
    d.box(xi(0), 186, xi(20) - xi(0), 20, None, r=0, tone="green")
    d.circle(xi(0), 196, 7)
    d.circle(xi(20), 196, 7, fill=True)
    d.text(xi(0) - 14, 196, "`0` rejected", size=12, anchor="end")
    d.diamond(xi(3), 196, 14, 14, tone="yellow")
    d.text(xi(3), 170, "`3` OK", size=12)
    xd = line(286, 50, 9, (0, 10, 20, 30, 40, 50))
    d.box(xd(0), 276, xd(30) - xd(0), 20, None, r=0, tone="green")
    d.circle(xd(0), 286, 7)
    d.circle(xd(30), 286, 7, fill=True)
    d.diamond(xd(4.5), 286, 14, 14, tone="yellow")
    d.text(xd(4.5), 256, "`4.5` OK", size=12)
    d.box(xd(45) - 18, 274, 36, 24, "`45`", tone="red", size=12)
    d.text(xd(45), 256, "rejected", size=12)
    d.text(360, 346, "Open circle: excluded (`gt`).  Filled: included (`le`).", size=13)
    return d


@diagram("day-27-*", "## 12. Request Bodies with POST")
def param_sources():
    d = D("param-sources", 720, 330, "Where FastAPI reads each parameter. A name that appears in the route, such as order_id in /orders/{order_id}, comes from the path. A simple type that is not in the route, such as city: str, comes from the query string, as in ?city=Pune. A Pydantic model type, such as request: DeliveryRequest, comes from the JSON body. The same word, path, query or body, starts the loc of a 422 error.")
    d.title("Where FastAPI looks for each parameter")
    d.text(170, 72, "You declare", size=14)
    d.text(550, 72, "FastAPI reads it from", size=14)
    rows = (('`"/orders/{order_id}"`\n`order_id: int`', "Path\n`/orders/101`", "`'path'`"),
            ("`city: str`\nnot in the route", "Query string\n`?city=Pune`", "`'query'`"),
            ("`request: DeliveryRequest`\na Pydantic model", 'JSON body\n`{"distance_km": 3.5, ...}`', "`'body'`"))
    for i, (decl, src, loc) in enumerate(rows):
        y = 90 + i * 72
        d.box(20, y, 300, 60, decl, tone="blue", size=13)
        d.arrow((322, y + 30), (396, y + 30))
        d.box(400, y, 300, 60, src, tone="green", size=13)
    d.text(360, 314, "The same word starts `loc` in a `422` error: `'path'`, `'query'`, `'body'`", size=13)
    return d


@diagram("day-27-*", "## 14. Serving a Trained Model")
def load_once():
    d = D("load-once", 720, 320, "train_model.py runs once, or whenever you retrain, and saves iris_model.joblib. main.py loads that file once, when the server starts, which took 1269.7 milliseconds in the sample run. Every request then reuses the model in memory, and one prediction took 7.4 milliseconds.")
    d.title("Train once, load once, predict many times")
    d.box(20, 90, 150, 70, "`train_model.py`", tone="orange", size=13)
    d.arrow((172, 125), (212, 125))
    d.path("M216 90 L346 90 L362 106 L362 160 L216 160 Z", paper=True)
    d.path("M346 90 L346 106 L362 106")
    d.text(289, 125, "`iris_model`\n`.joblib`", size=13)
    d.arrow((364, 125), (404, 125))
    d.box(408, 90, 140, 70, "`main.py`\n`joblib.load()`", tone="orange", size=13)
    for i in range(3):
        y = 76 + i * 34
        d.arrow((550, 125), (590, y + 13))
        d.box(594, y, 106, 26, "`/predict`", tone="green", size=12)
    d.text(95, 186, "Once, or when\nyou retrain", size=12)
    d.text(478, 186, "Once, at startup:\n`1269.7` ms", size=12)
    d.text(647, 196, "Each request:\n`7.4` ms", size=12)
    d.box(130, 240, 460, 40, "Never load the model inside the endpoint", r=20, tone="yellow", size=13)
    d.text(360, 302, "Sample timings; yours will differ", size=12)
    return d


# ------------------------------------------------------------------ Days 29-30
@diagram("day-29-30-*", "## 3. Project Structure")
def folder_roles():
    d = D("folder-roles", 720, 400, "The capstone folders by role. data/ holds used_cars.csv. src/ holds the code you write: cleaning.py, train.py, eda.py and api.py. tests/ holds test_cleaning.py and test_api.py. Generated files live apart: train.py writes car_price_model.joblib and metrics.json into models/, and eda.py writes PNG charts into reports/figures/. The root holds .gitignore, requirements.txt and README.md.")
    d.title("One folder per role")
    d.text(130, 70, "Input", size=14)
    d.text(360, 70, "Code you write", size=14)
    d.text(610, 70, "Generated", size=14)
    d.box(40, 120, 180, 70, tone="gray")
    d.text(54, 138, "`data/`", size=14, anchor="start")
    d.text(54, 168, "`used_cars.csv`", size=12, anchor="start")
    d.box(260, 90, 200, 150, tone="blue")
    d.text(274, 108, "`src/`", size=14, anchor="start")
    files = ("cleaning.py", "train.py", "eda.py", "api.py")
    for i, f in enumerate(files):
        d.text(290, 138 + i * 26, f"`{f}`", size=12, anchor="start")
    d.box(260, 260, 200, 76, tone="blue")
    d.text(274, 278, "`tests/`", size=14, anchor="start")
    d.text(290, 302, "`test_cleaning.py`", size=12, anchor="start")
    d.text(290, 322, "`test_api.py`", size=12, anchor="start")
    d.box(510, 90, 190, 90, tone="green")
    d.text(524, 108, "`models/`", size=14, anchor="start")
    d.text(524, 136, "`car_price_model.joblib`", size=11, anchor="start")
    d.text(524, 160, "`metrics.json`", size=11, anchor="start")
    d.box(510, 210, 190, 70, tone="green")
    d.text(524, 228, "`reports/figures/`", size=14, anchor="start")
    d.text(524, 256, "PNG charts", size=12, anchor="start")
    d.arrow((222, 155), (256, 155))
    d.arrow((362, 164), (506, 136))
    d.arrow((348, 190), (506, 240))
    d.text(360, 372, "Root: `.gitignore`  `requirements.txt`  `README.md`", size=13)
    return d


@diagram("day-29-30-*", "## 6. Milestone 3: Cleaning Decisions")
def imputer_leakage():
    d = D("imputer-leakage", 720, 370, "Two ways to fill missing values. Wrong: take the median of the whole file before splitting, so the test rows help choose the fill value and the test score is too optimistic. Right: split first, then a SimpleImputer inside the pipeline learns the median from the training rows during fit() and applies it to the test rows during predict(), so the test rows stay unseen.")
    d.title("Learn the fill value from training rows only")
    d.text(20, 116, "Wrong", size=15, anchor="start")
    d.box(110, 98, 290, 36, "train", r=0, tone="blue", size=13)
    d.box(400, 98, 70, 36, "test", r=0, tone="yellow", size=13)
    d.hbracket(110, 470, 92, "median of every row", down=False, size=12)
    d.arrow((472, 116), (506, 116))
    d.box(510, 90, 190, 52, "Test rows leak in:\nscore too optimistic", tone="red", size=12)
    d.line((20, 176), (700, 176), dashed=True)
    d.text(20, 226, "Right", size=15, anchor="start")
    d.box(110, 208, 290, 36, "train", r=0, tone="blue", size=13)
    d.box(400, 208, 70, 36, "test", r=0, tone="yellow", size=13)
    d.arrow((255, 248), (255, 282))
    d.box(150, 286, 210, 52, "`SimpleImputer`\nlearns the median: `fit()`", tone="orange", size=12)
    d.arrow((362, 312), (435, 312), (435, 250))
    d.text(445, 292, "applied in\n`predict()`", size=12, anchor="start")
    d.box(510, 200, 190, 52, "Test rows stay\nunseen", tone="green", size=13)
    d.arrow((472, 226), (506, 226))
    return d


@diagram("day-29-30-*", "### Feature engineering")
def shared_features():
    d = D("shared-features", 720, 320, "Training and serving share one function. train.py and api.py both call add_features() from cleaning.py, which computes car_age = 2025 - model_year. A car from 2019 gets car_age 6 in both places, so the model always receives the feature it was trained on. Two separate copies of this code could drift apart, which is called training-serving skew.")
    d.title("One `add_features()` for training and serving")
    d.box(20, 80, 170, 60, "`train.py`\nmany rows", tone="blue", size=13)
    d.box(20, 190, 170, 60, "`api.py`\none request", tone="blue", size=13)
    d.arrow((192, 110), (256, 150))
    d.arrow((192, 220), (256, 180))
    d.box(260, 120, 230, 90, "`add_features()`\nin `cleaning.py`\n`car_age = 2025 - model_year`", tone="orange", size=12)
    d.arrow((492, 165), (536, 165))
    d.box(540, 130, 160, 70, "`model_year` `2019`\n`car_age` `6`", tone="green", size=13)
    d.box(130, 266, 460, 36, "Two copies could drift apart: training-serving skew", r=18, tone="red", size=12)
    return d


@diagram("day-29-30-*", "### Preprocessing")
def capstone_pipeline():
    d = D("capstone-pipeline", 720, 360, "The capstone pipeline. A ColumnTransformer sends the numeric columns car_age, km_driven, engine_cc and owners through SimpleImputer with the median and then StandardScaler, and the categorical columns brand, fuel_type, transmission and city through SimpleImputer with the most frequent value and then OneHotEncoder with handle_unknown set to ignore. The joined result goes into one model: DummyRegressor, LinearRegression or RandomForestRegressor.")
    d.title("The same preprocessing in front of every model")
    d.box(180, 64, 330, 250, None, dashed=True)
    d.text(345, 80, "`ColumnTransformer`", size=13)
    groups = ((96, ("car_age", "km_driven", "engine_cc", "owners"), "`SimpleImputer`\n`median`", "`Standard`\n`Scaler()`"),
              (210, ("brand", "fuel_type", "transmission", "city"), "`SimpleImputer`\n`most_frequent`", "`OneHotEncoder`\n`ignore unknown`"))
    for y, cols, imp, step in groups:
        d.box(20, y, 140, 96, None, tone="blue")
        for i, c in enumerate(cols):
            d.text(32, y + 18 + i * 20, f"`{c}`", size=12, anchor="start")
        d.arrow((162, y + 48), (194, y + 48))
        d.box(198, y + 18, 136, 60, imp, tone="orange", size=12)
        d.arrow((336, y + 48), (354, y + 48))
        d.box(358, y + 18, 136, 60, step, tone="orange", size=12)
    d.arrow((496, 144), (540, 180))
    d.arrow((496, 258), (540, 222))
    d.box(544, 120, 156, 160, tone="green")
    d.text(622, 140, "One model:", size=13)
    for i, m in enumerate(("DummyRegressor", "LinearRegression", "RandomForest", "Regressor")):
        d.text(556, 176 + i * 24, f"`{m}`", size=12, anchor="start")
    d.text(360, 338, "`build_pipeline(model)` gives all three models identical steps", size=13)
    return d


@diagram("day-29-30-*", "## 10. Reference Results")
def results_mae():
    d = D("results-mae", 720, 300, "Test MAE of the three models against the targets. The baseline DummyRegressor has an MAE of 2.85 lakh and R2 -0.03. LinearRegression has 1.27 lakh and R2 0.76, just inside the minimum target of 1.3 lakh. RandomForestRegressor has 0.69 lakh and R2 0.91, inside the strong target of 0.8 lakh.")
    d.title("Test MAE against the targets (lower is better)")
    x0, k = 210, 120
    models = (("Baseline", 2.85, "-0.03", "gray"), ("`LinearRegression`", 1.27, "0.76", "blue"), ("Random forest", 0.69, "0.91", "green"))
    d.text(676, 84, "R2", size=13)
    for i, (name, mae, r2, tone) in enumerate(models):
        y = 104 + i * 50
        d.text(x0 - 12, y + 15, name, size=13, anchor="end")
        d.box(x0, y, mae * k, 30, None, r=0, tone=tone)
        d.text(x0 + mae * k - 8, y + 15, f"`{mae}`", size=13, anchor="end")
        d.text(676, y + 15, f"`{r2}`", size=13)
    for v, lab, ty in ((0.8, "Strong: at most `0.8`", 272), (1.3, "Minimum: at most `1.3`", 82)):
        d.line((x0 + v * k, 92), (x0 + v * k, 256), dashed=True)
        d.text(x0 + v * k, ty, lab, size=12)
    d.line((x0, 92), (x0, 256))
    d.text(560, 272, "MAE in lakh", size=12)
    return d


@diagram("day-29-30-*", "## 12. Milestone 8: Serve the Model")
def predict_steps():
    d = D("predict-steps", 720, 380, "The steps inside POST /predict. The JSON body is validated by Pydantic, which returns 422 for bad input. Then the API builds a one-row DataFrame, calls the same add_features() used in training, selects the feature columns in the saved order, predicts and converts the result to a plain float. The reference response is an estimate of 4.5 lakh with a range from 3.81 to 5.18 lakh: the estimate minus and plus the test MAE.")
    d.title("Inside `POST /predict`")
    steps = ("JSON\nbody", "Pydantic\nchecks it", "One-row\nDataFrame", "`add_features()`", "Select\nfeatures", "`predict()`\nthen `float()`")
    w, gap, x0 = 104, 14, 13
    for i, s in enumerate(steps):
        x = x0 + i * (w + gap)
        d.box(x, 70, w, 64, s, size=11 if i == 3 else 12, tone="blue" if i == 0 else "orange")
        if i < 5:
            d.arrow((x + w + 1, 102), (x + w + gap - 1, 102))
    px = x0 + (w + gap) + w / 2
    d.arrow((px, 136), (px, 168))
    d.box(px - 60, 172, 120, 32, "`422` if bad", tone="red", size=12)
    lx = x0 + 5 * (w + gap) + w / 2
    d.arrow((lx, 136), (lx, 168))
    d.text(lx, 184, "`4.5`", size=14)

    def x(v):
        return 170 + (v - 3.5) * 260

    d.text(360, 236, "The response: estimate plus or minus the test MAE", size=13)
    d.box(x(3.81), 262, x(5.18) - x(3.81), 30, None, r=0, tone="green")
    d.line((x(3.5), 310), (x(5.5), 310))
    for v in (3.5, 4.0, 4.5, 5.0, 5.5):
        d.line((x(v), 306), (x(v), 314))
        d.text(x(v), 328, f"`{v}`", size=11)
    d.diamond(x(4.5), 277, 20, 20, tone="yellow")
    d.text(x(3.81) - 10, 270, "`low_lakh`", size=12, anchor="end")
    d.text(x(3.81) - 10, 288, "`3.81`", size=12, anchor="end")
    d.text(x(5.18) + 10, 270, "`high_lakh`", size=12, anchor="start")
    d.text(x(5.18) + 10, 288, "`5.18`", size=12, anchor="start")
    d.text(x(4.5), 356, "`estimated_price_lakh` `4.5`", size=12)
    return d


# ------------------------------------------------------------------ Day 22
@diagram("day-22-*", "### A grid of charts: a dashboard")
def subplots_grid():
    d = D("subplots-grid", 720, 450, "plt.subplots(2, 2) returns a figure and a 2 by 2 array of axes, axes.shape (2, 2). A row index and a column index pick one axes: axes[0, 0] top left holds the final score histogram, axes[0, 1] top right the study hours scatter plot, axes[1, 0] bottom left the attendance scatter plot, and axes[1, 1] bottom right the bar chart of average final score by internet access.")
    d.title("`plt.subplots(2, 2)`: a grid of axes")
    x0, y0, w, h = 170, 92, 240, 140
    d.box(x0 - 14, y0 - 14, 2 * w + 28, 2 * h + 28, None, tone="gray")
    titles = (("Final score distribution", "hist"), ("Study hours vs final score", "scatter"),
              ("Attendance vs final score", "scatter"), ("Average final score\nby internet access", "bar"))
    for i, (title, kind) in enumerate(titles):
        r, c = divmod(i, 2)
        x, y = x0 + c * w, y0 + r * h
        d.box(x + 6, y + 6, w - 12, h - 12, None)
        d.text(x + 18, y + 24, f"`axes[{r}, {c}]`", size=14, anchor="start")
        d.text(x + w / 2, y + 52 if "\n" not in title else y + 58, title, size=11)
        bx, by = x + 60, y + h - 18
        d.line((bx, by - 52), (bx, by), (bx + 120, by))
        if kind == "hist":
            for j, hh in enumerate((10, 22, 34, 26, 12)):
                d.box(bx + 10 + j * 20, by - hh, 20, hh, None, r=0, tone="blue")
        elif kind == "scatter":
            for px, py in ((16, 10), (34, 18), (50, 16), (66, 28), (84, 30), (100, 40)):
                d.circle(bx + px, by - py, 3.5, tone="blue")
        elif kind == "bar":
            d.box(bx + 24, by - 30, 28, 30, None, r=0, tone="blue")
            d.box(bx + 70, by - 40, 28, 40, None, r=0, tone="blue")
    d.text(x0 - 24, y0 + h / 2, "Row `0`", size=13, anchor="end")
    d.text(x0 - 24, y0 + 1.5 * h, "Row `1`", size=13, anchor="end")
    d.text(x0 + w / 2, y0 + 2 * h + 32, "Column `0`", size=13)
    d.text(x0 + 1.5 * w, y0 + 2 * h + 32, "Column `1`", size=13)
    d.text(360, 430, "`axes.shape` is `(2, 2)`: `axes[row, column]`", size=14)
    return d


@diagram("day-22-*", "## 10. Choosing the Right Chart")
def choose_chart():
    d = D("choose-chart", 720, 300, "Start from the question. Change over time or an ordered sequence: a line chart with ax.plot(). Compare separate categories: a bar chart with ax.bar(). How one numeric column is spread: a histogram with ax.hist(). Whether two numbers are related: a scatter plot with ax.scatter().")
    d.title("Start from the question, then pick the chart")
    cards = (("Change over\ntime?", "line", "`ax.plot()`"), ("Compare\ncategories?", "bar", "`ax.bar()`"),
             ("Spread of\none column?", "hist", "`ax.hist()`"), ("Two numbers\nrelated?", "scatter", "`ax.scatter()`"))
    for i, (q, kind, code) in enumerate(cards):
        x = 20 + i * 175
        d.box(x, 66, 155, 56, q, tone="yellow", size=13)
        d.arrow((x + 77, 124), (x + 77, 146))
        d.box(x, 150, 155, 96, None)
        bx, by = x + 24, 232
        d.line((bx, 162), (bx, by), (bx + 110, by))
        if kind == "line":
            d.path(f"M{bx + 6} {by - 12} L{bx + 30} {by - 24} L{bx + 54} {by - 20} L{bx + 78} {by - 44} L{bx + 104} {by - 58}")
        elif kind == "bar":
            for j, hh in enumerate((50, 38, 26, 14)):
                d.box(bx + 8 + j * 25, by - hh, 18, hh, None, r=0, tone="blue")
        elif kind == "hist":
            for j, hh in enumerate((12, 30, 50, 36, 16)):
                d.box(bx + 6 + j * 20, by - hh, 20, hh, None, r=0, tone="blue")
        else:
            for px, py in ((12, 12), (26, 20), (40, 18), (54, 32), (70, 36), (86, 46), (100, 52)):
                d.circle(bx + px, by - py, 3.5, tone="blue")
        d.text(x + 77, 270, code, size=13)
    return d


# ------------------------------------------------------------------ Day 23
@diagram("day-23-*", "### Scatter plot with semantic mapping")
def semantic_mapping():
    d = D("semantic-mapping", 720, 320, "Semantic mapping assigns columns to visual properties. study_hours_per_week is mapped to x, the horizontal position; final_score to y, the vertical position; internet_access to both hue and style, so each group gets its own colour and marker shape. Seaborn builds the legend from the mapped column.")
    d.title("Each argument maps a column to a visual property")
    rows = (("`x=\"study_hours_per_week\"`", "horizontal\nposition"),
            ("`y=\"final_score\"`", "vertical\nposition"),
            ("`hue=` and `style=`\n`\"internet_access\"`", "colour and\nmarker shape"))
    for i, (code, prop) in enumerate(rows):
        y = 76 + i * 70
        d.box(20, y, 250, 54, code, tone="blue", size=12)
        d.arrow((272, y + 27), (304, y + 27))
        d.text(312, y + 27, prop, size=13, anchor="start")
    cx, cy = 470, 260
    d.line((cx, 76), (cx, cy), (cx + 220, cy))
    pts_yes = ((30, 70), (60, 92), (90, 110), (120, 120), (150, 140), (180, 150))
    pts_no = ((40, 50), (75, 66), (110, 86), (145, 104), (175, 118))
    for px, py in pts_yes:
        d.circle(cx + px, cy - py, 5, tone="blue")
    for px, py in pts_no:
        d.triangle(cx + px, cy - py, 12, tone="yellow")
    lx = cx + 14
    d.box(lx, 82, 80, 50, None)
    d.circle(lx + 16, 96, 5, tone="blue")
    d.text(lx + 28, 96, "`Yes`", size=12, anchor="start")
    d.triangle(lx + 16, 118, 12, tone="yellow")
    d.text(lx + 28, 118, "`No`", size=12, anchor="start")
    d.text(cx + 110, 280, "`study_hours_per_week`", size=11)
    d.text(cx - 8, 66, "`final_score`", size=11, anchor="start")
    d.text(360, 306, "Seaborn builds the legend from the mapped column", size=13)
    return d


# ------------------------------------------------------------------ Day 26
@diagram("day-26-*", "### Why accuracy can mislead")
def accuracy_imbalance():
    d = D("accuracy-imbalance", 720, 344, "100 card payments drawn as 100 dots: 95 normal and 5 fraudulent. A model that always predicts normal is right for all 95 normal payments, so its accuracy is 0.95, but it misses all 5 frauds, so the share of fraud caught is 0.00.")
    d.title("95% accurate, and it catches no fraud")
    x0, y0, g = 40, 76, 22
    for i in range(100):
        r, c = divmod(i, 10)
        d.circle(x0 + c * g + 10, y0 + r * g + 10, 7, tone="red" if i >= 95 else "blue")
    d.circle(300, 100, 7, tone="blue")
    d.text(314, 100, "`95` normal (`0`)", size=13, anchor="start")
    d.circle(300, 128, 7, tone="red")
    d.text(314, 128, "`5` fraud (`1`)", size=13, anchor="start")
    d.box(290, 156, 410, 40, "Model: always predict `0`, normal", size=13)
    d.box(290, 214, 195, 64, "Accuracy\n`0.95`", tone="yellow", size=14)
    d.box(505, 214, 195, 64, "Fraud caught\n`0.00`", tone="red", size=14)
    d.text(360, 322, "With class imbalance, accuracy alone says almost nothing", size=13)
    return d


# ------------------------------------------------------------------ Day 28
@diagram("day-28-*", "## 4. Measuring Complexity")
def list_vs_set():
    d = D("list-vs-set", 720, 330, "Searching for the last item. target in numbers_list checks the items one by one, 0, 1, 2 and so on up to the end: O(n), 682.420 milliseconds for 100 checks at n = 1,000,000 in the sample run. target in numbers_set hashes the target and jumps straight to its slot: O(1), 0.010 milliseconds.")
    d.title("`in` on a list walks; `in` on a set jumps")
    d.text(20, 68, "`target in numbers_list`", size=14, anchor="start")
    x0, w = 20, 60
    cells = ("0", "1", "2", "3", "4", "...", "n-1")
    for i, v in enumerate(cells):
        d.box(x0 + i * w, 100, w, 40, f"`{v}`", r=0, size=13, tone="yellow" if i == 6 else None)
    for i in range(6):
        d.path(f"M{x0 + i * w + 34} 96 Q {x0 + i * w + 60} 80 {x0 + i * w + 86} 96")
    d.arrow((x0 + 5 * w + 80, 92), (x0 + 5 * w + 86, 96))
    d.box(470, 98, 230, 44, "`O(n)`: `682.420` ms", tone="red", size=14)
    d.text(20, 190, "`target in numbers_set`", size=14, anchor="start")
    d.box(20, 212, 120, 44, "`target`", tone="blue", size=14)
    d.arrow((142, 234), (196, 234))
    d.box(200, 212, 90, 44, "hash", tone="orange", size=14)
    d.arrow((292, 234), (346, 234))
    for i in range(3):
        d.box(350 + i * 32, 214, 32, 40, None, r=0, tone="yellow" if i == 1 else None)
    d.box(470, 212, 230, 44, "`O(1)`: `0.010` ms", tone="green", size=14)
    d.text(360, 304, "`n = 1,000,000`, `100` checks each (sample timings)", size=13)
    return d


@diagram("day-28-*", "## 7. Pattern 2: Counting")
def counter_two_pass():
    d = D("counter-two-pass", 720, 340, "first_unique_order_id in two passes. Pass 1: Counter counts the order IDs 101, 102, 101, 103, 102, 104, giving 101: 2, 102: 2, 103: 1 and 104: 1. Pass 2 walks the list again in order and checks each count: 101 has 2, 102 has 2, 101 has 2, then 103 has 1, so the function returns 103.")
    d.title("Count once, then find the first count of `1`")
    ids = (101, 102, 101, 103, 102, 104)
    counts = {101: 2, 102: 2, 103: 1, 104: 1}
    x0, w = 150, 66
    d.text(x0 - 14, 92, "`order_ids`", size=13, anchor="end")
    for i, v in enumerate(ids):
        d.box(x0 + i * w, 72, w, 40, f"`{v}`", r=0, size=13, tone="blue")
    d.text(20, 150, "Pass 1", size=14, anchor="start")
    d.arrow((x0 + 3 * w, 116), (x0 + 3 * w, 140))
    d.text(x0 + 3 * w + 10, 128, "`Counter(order_ids)`", size=12, anchor="start")
    cx = 200
    for i, (k, v) in enumerate(counts.items()):
        d.box(cx + i * 90, 146, 90, 40, f"`{k}: {v}`", r=0, size=13, tone="yellow" if v == 1 and k == 103 else None)
    d.text(20, 236, "Pass 2", size=14, anchor="start")
    for i, v in enumerate(ids[:4]):
        ok = counts[v] == 1
        d.box(x0 + i * w, 216, w, 40, f"`{v}`", r=0, size=13, tone="green" if ok else None)
        d.text(x0 + i * w + w / 2, 272, "`1`: stop" if ok else f"`{counts[v]}`: skip", size=11)
    d.arrow((x0 + 4 * w + 6, 236), (x0 + 4 * w + 46, 236))
    d.box(x0 + 4 * w + 50, 216, 130, 40, "`return 103`", tone="green", size=13)
    d.text(360, 318, "Two passes of `O(n)` each: `O(n)` in total", size=14)
    return d
