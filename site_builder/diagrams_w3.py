"""Extra lesson diagrams, Days 18-29."""
from site_builder.diagrams import D, diagram


@diagram("day-18-*", "## 6. Vectorised Arithmetic")
def vectorised():
    d = D("vectorised", 720, 290, "The celsius array 28.0, 31.5, 33.0, 29.5, 35.0, 36.5 and 30.0 goes through times 9 divided by 5 plus 32 on every element at once, giving the fahrenheit array 82.4, 88.7, 91.4, 85.1, 95.0, 97.7 and 86.0.")
    d.title("One formula, every element")
    cel = ["28.0", "31.5", "33.0", "29.5", "35.0", "36.5", "30.0"]
    fah = ["82.4", "88.7", "91.4", "85.1", "95.0", "97.7", "86.0"]
    x0, cw = 130, 80
    d.text(x0 - 14, 88, "`celsius`", anchor="end")
    d.text(x0 - 14, 244, "`fahrenheit`", anchor="end")
    for i in range(7):
        cx = x0 + i * cw + cw / 2
        d.box(x0 + i * cw, 64, cw, 48, f"`{cel[i]}`", r=0)
        d.arrow((cx, 116), (cx, 142))
        d.arrow((cx, 190), (cx, 216))
        d.box(x0 + i * cw, 220, cw, 48, f"`{fah[i]}`", fill=True, r=0)
    d.box(x0, 146, 7 * cw, 40, "`* 9 / 5 + 32`   on each value, no loop")
    return d


@diagram("day-18-*", "## 8. Indexing 2-D Arrays")
def index_2d():
    d = D("index-2d", 720, 345, "The marks array as a grid of 4 rows and 3 columns. marks[0, 2] is row 0, column 2, the value 92, shown shaded. marks[1] is the whole of row 1: 64, 70 and 58, shown with a dashed outline.")
    d.title("Pick a value with [row, column]")
    marks = [[78, 85, 92], [64, 70, 58], [88, 91, 95], [55, 62, 49]]
    x0, y0, cw, ch = 230, 104, 80, 48
    d.grid(x0, y0, [[f"`{v}`" for v in r] for r in marks], cw, ch, fill_cells={(0, 2)})
    d.box(x0 - 6, y0 + ch - 6, 3 * cw + 12, ch + 12, None, dashed=True)
    d.text(x0 + 1.5 * cw, 64, "column", size=14)
    d.text(x0 - 34, 86, "row", size=14)
    for c in range(3):
        d.text(x0 + c * cw + cw / 2, 86, f"`{c}`", size=14)
    for r in range(4):
        d.text(x0 - 34, y0 + r * ch + ch / 2, f"`{r}`", size=14)
    d.arrow((540, y0 + 24), (x0 + 3 * cw + 6, y0 + 24))
    d.text(552, y0 + 24, "`marks[0, 2]`\nis 92", anchor="start", size=14)
    d.arrow((540, y0 + 72), (x0 + 3 * cw + 12, y0 + 72))
    d.text(552, y0 + 72, "`marks[1]`\nall of row `1`", anchor="start", size=14)
    d.text(x0 + 1.5 * cw, 322, "`marks[row, column]`", size=15)
    return d


@diagram("day-18-*", "## 9. Boolean Masks")
def boolean_mask():
    d = D("boolean-mask", 720, 330, "The amounts array 250, 12000, 899, 45000, 150, 7800 and 23000. The mask amounts > 10000 is True at positions 1, 3 and 6, shown shaded. amounts[is_large] keeps only those values: 12000, 45000 and 23000.")
    d.title("A mask keeps the True positions")
    amounts = [250, 12000, 899, 45000, 150, 7800, 23000]
    x0, cw = 110, 84
    d.text(x0 - 14, 93, "`amounts`", anchor="end")
    d.text(x0 - 14, 173, "`is_large`", anchor="end")
    d.text(x0 - 14, 253, "result", anchor="end", size=14)
    for i, v in enumerate(amounts):
        cx = x0 + i * cw + cw / 2
        big = v > 10000
        d.box(x0 + i * cw, 70, cw, 46, f"`{v}`", r=0)
        d.arrow((cx, 120), (cx, 146))
        d.box(x0 + i * cw, 150, cw, 46, f"`{big}`", fill=big, r=0)
        if big:
            d.arrow((cx, 200), (cx, 226))
            d.box(x0 + i * cw, 230, cw, 46, f"`{v}`", r=0)
    d.text(360, 304, "`is_large = amounts > 10000`   then   `amounts[is_large]`", size=14)
    return d


@diagram("day-19-*", "## 3. Reshaping, Transposing and Flattening")
def reshape():
    d = D("reshape", 720, 370, "np.arange(12) is one row of 12 numbers, 0 to 11. reshape(3, 4) puts the same numbers into 3 rows and 4 columns, filling row by row, so row 1 holds 4, 5, 6 and 7.")
    d.title("`reshape()` keeps the order, changes the shape")
    x0, cw = 60, 50
    d.text(360, 66, "`np.arange(12)`   shape `(12,)`", size=14)
    for i in range(12):
        d.box(x0 + i * cw, 84, cw, 44, f"`{i}`", fill=4 <= i <= 7, r=0, size=14)
    d.arrow((360, 134), (360, 176))
    d.text(374, 155, "`.reshape(3, 4)`", anchor="start", size=14)
    gx, gy, gw, gh = 230, 182, 65, 44
    d.grid(gx, gy, [[f"`{r * 4 + c}`" for c in range(4)] for r in range(3)], gw, gh, fill_cells={(1, c) for c in range(4)})
    d.text(gx - 20, gy + 1.5 * gh, "shape `(3, 4)`", anchor="end", size=14)
    for r in range(3):
        d.text(gx + 4 * gw + 16, gy + r * gh + gh / 2, f"row `{r}`", anchor="start", size=13)
    d.text(360, 342, "Elements fill the new shape row by row", size=14)
    return d


@diagram("day-19-*", "## 7. Matrix Multiplication with `@`")
def dot_product():
    d = D("dot-product", 720, 340, "The dot product of quantities 2, 1 and 3 with prices 60.0, 150.0 and 56.0. Each pair is multiplied, giving 120, 150 and 168, and the products are added to give 438.0, which is quantities @ prices.")
    d.title("The dot product: multiply pairs, then add")
    rows = [("rice", 2, "60.0", "120.0"), ("oil", 1, "150.0", "150.0"), ("milk", 3, "56.0", "168.0")]
    d.text(210, 70, "`quantities`", size=14)
    d.text(380, 70, "`prices`", size=14)
    d.text(540, 70, "product", size=14)
    for i, (item, q, p, prod) in enumerate(rows):
        y = 90 + i * 56
        d.text(100, y + 23, item, size=14)
        d.box(170, y, 80, 46, f"`{q}`", r=0)
        d.text(295, y + 23, "×", size=20)
        d.box(330, y, 100, 46, f"`{p}`", r=0)
        d.text(460, y + 23, "=", size=20)
        d.box(490, y, 100, 46, f"`{prod}`", r=0)
    d.bracket(598, 90, 248)
    d.arrow((610, 169), (634, 169))
    d.box(638, 145, 72, 48, "`438.0`", fill=True)
    d.text(360, 284, "`2*60 + 1*150 + 3*56 = 438`", size=15)
    d.text(360, 314, "`quantities @ prices`  gives  `438.0`", size=15)
    return d


@diagram("day-20-*", "## 3. The Series")
def series():
    d = D("series", 720, 345, "The parts of a Series. The shaded index column holds 0 to 4, made by pandas because no index was given. The values column holds 120, 135, 98, 160 and 210. The data type is int64.")
    d.title("A Series: an index plus values")
    vals = [120, 135, 98, 160, 210]
    x0, y0, ch = 240, 90, 40
    for i, v in enumerate(vals):
        d.box(x0, y0 + i * ch, 70, ch, f"`{i}`", fill=True, r=0)
        d.box(x0 + 70, y0 + i * ch, 120, ch, f"`{v}`", r=0)
    d.hbracket(x0, x0 + 70, y0 - 6, "index", down=False, size=14)
    d.hbracket(x0 + 70, x0 + 190, y0 - 6, "values", down=False, size=14)
    d.hbracket(x0 + 70, x0 + 190, y0 + 5 * ch + 6, "`dtype: int64`", size=14)
    d.text(470, 150, "No index given,\nso pandas numbers\nthe rows 0, 1, 2 ...", anchor="start", size=14)
    d.text(470, 232, "Labels on the left,\ndata on the right", anchor="start", size=14)
    return d


@diagram("day-20-*", "## 8. Selecting Rows: `loc` and `iloc`")
def loc_iloc():
    d = D("loc-iloc", 720, 360, "orders_by_id has the order IDs 100001, 100002 and 100003 as its index labels, at positions 0, 1 and 2. iloc[1] picks position 1 and loc[100002] picks the label 100002. Here both give the same shaded row: North Indian, 547.")
    d.title("iloc counts positions, loc reads labels")
    cols = [(175, 110, "`order_id`"), (285, 130, "`cuisine`"), (415, 110, "`order_value`")]
    rows = [("100001", "Chinese", "340"), ("100002", "North Indian", "547"), ("100003", "Desserts", "273")]
    y0, ch = 110, 44
    for x, w, head in cols:
        d.box(x, y0, w, ch, head, r=0, size=14)
    for r, vals in enumerate(rows):
        y = y0 + (r + 1) * ch
        for (x, w, _), v in zip(cols, vals):
            d.box(x, y, w, ch, f"`{v}`", fill=r == 1, r=0, size=14)
        d.text(135, y + ch / 2, f"`{r}`", size=14)
    d.text(135, 90, "position", size=13)
    d.text(230, 90, "label", size=13)
    yr = y0 + 2 * ch + ch / 2
    d.text(100, yr, "`.iloc[1]`", anchor="end", size=15)
    d.arrow((106, yr), (121, yr))
    d.arrow((582, yr), (530, yr))
    d.text(590, yr, "`.loc[100002]`", anchor="start", size=14)
    d.text(360, 310, "`iloc`: by position, from 0      `loc`: by index label", size=14)
    d.text(360, 336, "Here both pick the same row", size=14)
    return d


@diagram("day-21-*", "## 1. The Data Cleaning Workflow")
def cleaning_flow():
    d = D("cleaning-flow", 720, 310, "The six data cleaning steps in order: inspect with info, missing values with isna, duplicates with duplicated, text with the str methods, types with astype, and validate and save with to_csv. Never edit the raw file.")
    d.title("Clean data in six steps")
    steps = ["Inspect\n`info()`", "Missing values\n`isna()`", "Duplicates\n`duplicated()`", "Text\n`.str` methods", "Types\n`astype()`", "Validate, save\n`to_csv()`"]
    for i, s in enumerate(steps):
        row, col = divmod(i, 3)
        col = col if row == 0 else 2 - col
        x, y = 30 + col * 235, 66 + row * 110
        d.box(x, y, 190, 72, s, fill=i == 5, size=14)
        d.text(x + 12, y + 14, f"`{i + 1}`", anchor="start", size=12)
    for c in range(2):
        d.arrow((30 + c * 235 + 192, 102), (30 + (c + 1) * 235 - 2, 102))
        d.arrow((30 + (2 - c) * 235 - 2, 212), (30 + (1 - c) * 235 + 192, 212))
    d.arrow((595, 140), (595, 174))
    d.text(360, 284, "Never edit the raw file: clean in code, save a new file", size=14)
    return d


@diagram("day-21-*", "## 11. Pivot Tables")
def pivot_table():
    d = D("pivot-table", 720, 330, "A small example of pivot_table. A long table of orders with city and payment_method becomes a grid with one row per city and one column per payment method. Each cell counts the orders, so Pune paid by UPI twice.")
    d.title("pivot_table turns long rows into a grid")
    long_rows = [("Pune", "UPI"), ("Delhi", "Card"), ("Pune", "UPI"), ("Delhi", "UPI"), ("Pune", "Cash"), ("Delhi", "UPI")]
    hot = {(1, 0), (1, 1), (3, 0), (3, 1)}
    d.grid(20, 70, [["`city`", "`payment_method`"]] + [[f"`{a}`", f"`{b}`"] for a, b in long_rows], 120, 32, fill_cells=hot, size=14)
    d.arrow((272, 182), (356, 182))
    d.text(314, 164, "`pivot_table`", size=14)
    grid = [["", "`Card`", "`Cash`", "`UPI`"], ["`Delhi`", "`1`", "`0`", "`2`"], ["`Pune`", "`0`", "`1`", "`2`"]]
    d.grid(370, 124, grid, 80, 44, fill_cells={(2, 3)}, size=14)
    d.text(570, 104, "`columns=\"payment_method\"`", size=13)
    d.text(530, 278, "`index=\"city\"`, each cell is a count", size=13)
    return d


@diagram("day-25-*", "## 3. Features, Target and Samples")
def features_target():
    d = D("features-target", 720, 320, "The first three rows of the house table. The five feature columns, area_sqft, bedrooms, bathrooms, age_years and parking, form X. The shaded price_lakh column is the target y. Each row, one flat, is one sample.")
    d.title("Features in, target out")
    head = ["area_sqft", "bedrooms", "bathrooms", "age_years", "parking", "price_lakh"]
    body = [[1230, 3, 3, 4, 0, "117.0"], [1720, 3, 3, 13, 1, "241.0"], [1140, 2, 2, 9, 2, "67.0"]]
    x0, y0, cw, ch = 110, 100, 98, 42
    d.grid(x0, y0, [[f"`{h}`" for h in head]] + [[f"`{v}`" for v in r] for r in body], cw, ch, fill_cells={(r, 5) for r in range(4)}, size=14)
    d.hbracket(x0, x0 + 5 * cw, y0 - 4, "Features `X`", down=False, size=14)
    d.hbracket(x0 + 5 * cw, x0 + 6 * cw, y0 - 4, "Target `y`", down=False, size=14)
    d.bracket(x0 - 6, y0 + ch, y0 + 2 * ch, side="left", label="One\nsample", size=13)
    d.text(360, 292, "`X = houses[feature_columns]`   `y = houses[\"price_lakh\"]`", size=14)
    return d


@diagram("day-25-*", "## 8. Classification with Logistic Regression")
def predict_proba():
    d = D("predict-proba", 720, 310, "A new flower with measurements 5.0, 3.4, 1.5 and 0.2 goes into predict_proba. It gives one probability per class: setosa 0.972, versicolor 0.028 and virginica 0.000. The model predicts the class with the highest probability, setosa.")
    d.title("Predict the class with the highest probability")
    d.box(20, 120, 150, 70, "New flower\n`5.0 3.4 1.5 0.2`", size=13)
    d.arrow((172, 155), (200, 155))
    d.box(204, 125, 150, 60, "`predict_proba()`", size=14)
    d.arrow((356, 155), (396, 155))
    probs = [("setosa", 0.972), ("versicolor", 0.028), ("virginica", 0.000)]
    for i, (name, p) in enumerate(probs):
        cy = 110 + i * 45
        d.text(406, cy, name, anchor="start", size=14)
        w = max(p * 130, 2)
        d.box(512, cy - 14, w, 28, None, fill=i == 0, r=0)
        d.text(512 + w + 10, cy, f"`{p:.3f}`", anchor="start", size=14)
    d.text(360, 248, "The three probabilities add up to `1`", size=14)
    d.text(360, 280, "Highest wins: `predict()` gives `setosa`", size=15)
    return d


@diagram("day-26-*", "### The confusion matrix")
def confusion():
    d = D("confusion-matrix", 720, 350, "The confusion matrix for 10 patients. Rows are the actual class and columns the predicted class. True negatives 5 and true positives 2 are on the shaded diagonal of correct answers. There is 1 false positive and 2 false negatives, so recall is 2 out of 4, which is 0.5.")
    d.title("The confusion matrix")
    x0, y0, cw, ch = 260, 120, 140, 70
    cells = [["TN\n`5`", "FP\n`1`"], ["FN\n`2`", "TP\n`2`"]]
    d.grid(x0, y0, cells, cw, ch, fill_cells={(0, 0), (1, 1)}, size=15)
    d.text(x0 + cw / 2, 88, "Predicted `0`\nhealthy", size=13)
    d.text(x0 + 1.5 * cw, 88, "Predicted `1`\ndisease", size=13)
    d.text(x0 - 14, y0 + ch / 2, "Actual `0`\nhealthy", anchor="end", size=13)
    d.text(x0 - 14, y0 + 1.5 * ch, "Actual `1`\ndisease", anchor="end", size=13)
    d.text(x0 + 2 * cw + 18, y0 + ch, "Shaded:\ncorrect", anchor="start", size=13)
    d.text(360, 290, "Recall = `TP / (TP + FN)` = `2 / 4` = `0.5`", size=14)
    d.text(360, 320, "Precision = `TP / (TP + FP)` = `2 / 3` = `0.667`", size=14)
    return d


@diagram("day-26-*", "## 4. Feature Scaling")
def scaling():
    d = D("feature-scaling", 720, 320, "Before scaling, mean area runs from 143.5 to 2,501, a long bar, while mean smoothness runs from 0.053 to 0.163, too small to see. After StandardScaler, both columns are centred on 0 with a similar spread: mean 0 and standard deviation 1.")
    d.title("`StandardScaler` puts features on one scale")
    d.text(200, 70, "Before", size=15)
    d.text(555, 70, "After `StandardScaler`", size=15)
    d.line((375, 60), (375, 290), dashed=True)
    # before: same axis, 0 to 2501 over 280 px
    d.text(40, 104, "`mean area`", anchor="start", size=14)
    d.box(76, 120, 264, 26, None, fill=True, r=0)
    d.text(208, 164, "`143.5` to `2,501`", size=14)
    d.text(40, 196, "`mean smoothness`", anchor="start", size=14)
    d.box(60, 212, 3, 26, None, fill=True, r=0)
    d.text(76, 225, "Too small to see", anchor="start", size=13)
    d.text(40, 256, "`0.053` to `0.163`", anchor="start", size=14)
    # after: centred on 0, about 28 px per standard deviation
    d.text(700, 104, "`mean area`", anchor="end", size=14)
    d.box(481, 120, 188, 26, None, fill=True, r=0)
    d.text(700, 196, "`mean smoothness`", anchor="end", size=14)
    d.box(435, 212, 221, 26, None, fill=True, r=0)
    d.line((522, 100), (522, 262), dashed=True)
    d.text(522, 276, "`0`", size=14)
    d.text(200, 300, "Ranges differ by over `10,000` times", size=13)
    d.text(555, 300, "Both: mean `0`, std `1`", size=13)
    return d


@diagram("day-26-*", "## 6. One-Hot Encoding")
def one_hot():
    d = D("one-hot", 720, 320, "One-hot encoding. The city column Pune, Mumbai, Chennai, Pune becomes three 0 or 1 columns: city_Chennai, city_Mumbai and city_Pune. Each row has a single 1, shaded, in the column of its own city.")
    d.title("One-hot: one `0`/`1` column per category")
    cities = ["Pune", "Mumbai", "Chennai", "Pune"]
    names = ["Chennai", "Mumbai", "Pune"]
    d.grid(30, 76, [["`city`"]] + [[f"`{c}`"] for c in cities], 110, 40, size=14)
    d.arrow((160, 176), (270, 176))
    d.text(215, 158, "`OneHotEncoder`", size=14)
    rows = [[f"`city_{n}`" for n in names]] + [[f"`{int(c == n)}`" for n in names] for c in cities]
    ones = {(r + 1, names.index(c)) for r, c in enumerate(cities)}
    d.grid(290, 76, rows, 130, 40, fill_cells=ones, size=14)
    d.text(360, 296, "Columns sorted A to Z. Each row has a single `1`.", size=14)
    return d


@diagram("day-27-*", "## 8. Query Parameters")
def url_params():
    d = D("url-params", 720, 300, "Two URLs. In /orders/101 the last part, 101, is a path parameter that fills order_id. In /restaurants?city=Pune&min_rating=4.0&limit=5 the part after the question mark is the query string: name=value pairs joined by ampersands.")
    d.title("Path parameters and query parameters")
    x0, cw = 132, 9.9  # monospace at size 18: 16.5 px font, 0.6 em per character
    d.text(20, 96, "Path\nparameter", anchor="start", size=13)
    d.text(x0, 96, "`/orders/101`", anchor="start", size=18)
    d.hbracket(x0 + 8 * cw, x0 + 11 * cw, 110, "path parameter `order_id`", size=14)
    d.text(400, 96, "route  `/orders/{order_id}`", anchor="start", size=14)
    d.text(20, 190, "Query\nparameters", anchor="start", size=13)
    d.text(x0, 190, "`/restaurants?city=Pune&min_rating=4.0&limit=5`", anchor="start", size=18)
    d.hbracket(x0, x0 + 12 * cw, 204, "path", size=14)
    d.hbracket(x0 + 13 * cw, x0 + 45 * cw, 204, "query string, after the ?", size=14)
    d.text(x0 + 29 * cw, 262, "`name=value` pairs joined by `&`", size=14)
    return d


@diagram("day-27-*", "## 10. Pydantic Models")
def pydantic():
    d = D("pydantic-validate", 720, 300, "Data goes into the Customer model, where age is declared as int. The text \"31\" is converted safely to the integer 31. The text \"twenty\" cannot be converted, so Pydantic raises a ValidationError.")
    d.title("Pydantic checks and converts input")
    d.text(115, 74, "Input", size=14)
    d.text(605, 74, "Result", size=14)
    d.box(20, 96, 190, 50, '`age="31"`')
    d.box(20, 196, 190, 50, '`age="twenty"`')
    d.box(270, 106, 180, 130, "`Customer`\n\n`age: int`", fill=True)
    d.arrow((212, 121), (266, 146))
    d.arrow((212, 221), (266, 196))
    d.arrow((452, 146), (506, 121))
    d.arrow((452, 196), (506, 221))
    d.box(510, 96, 190, 50, "`age=31`  int")
    d.box(510, 196, 190, 50, "`ValidationError`")
    d.text(605, 164, "converted", size=13)
    d.text(605, 264, "rejected", size=13)
    d.text(360, 280, "FastAPI sends this error back as a 422 response", size=13)
    return d


@diagram("day-28-*", "## 6. Pattern 1: Hash Map")
def two_sum():
    d = D("two-sum", 720, 410, "two_sum walks the prices 450, 1200, 799, 350, 2100 and 650 with a budget of 1000, storing each price and its index in the dictionary seen. At index 5 the price is 650, so it needs 350. 350 is already in seen at index 3, so it returns (3, 5).")
    d.title("Two Sum: remember what you have seen")
    prices = [450, 1200, 799, 350, 2100, 650]
    x0, cw = 150, 80
    d.text(x0 - 14, 103, "`prices`", anchor="end")
    for i, p in enumerate(prices):
        d.text(x0 + i * cw + cw / 2, 64, f"`{i}`", size=13)
        d.box(x0 + i * cw, 80, cw, 46, f"`{p}`", fill=i in (3, 5), r=0)
    d.arrow((x0 + 5.5 * cw, 130), (x0 + 5.5 * cw, 192))
    d.text(250, 184, "`seen`: price to index", size=14)
    rows = [["`price`", "`index`"]] + [[f"`{p}`", f"`{i}`"] for i, p in enumerate(prices[:5])]
    d.grid(170, 204, rows, 80, 26, fill_cells={(4, 0), (4, 1)}, size=13)
    d.text(420, 212, "At index 5, price `650`", anchor="start", size=14)
    d.text(420, 246, "Needed: `1000 - 650 = 350`", anchor="start", size=14)
    d.arrow((410, 321), (336, 321))
    d.text(420, 321, "`350` is in `seen`: index 3", anchor="start", size=14)
    d.box(420, 348, 180, 44, "`return (3, 5)`", fill=True)
    return d


@diagram("day-28-*", "## 9. Pattern 4: Sliding Window")
def sliding_window():
    d = D("sliding-window", 720, 330, "A sliding window of 3 days over ten daily step counts. The first window, days 0 to 2, totals 18,800. Sliding one day adds 12,000 and subtracts 4,200, giving 26,600. The best window, days 5 to 7, shaded, totals 28,500.")
    d.title("Sliding window, `k = 3` days")
    steps = [4200, 8100, 6500, 12000, 3000, 9900, 11000, 7600, 5000, 10400]
    x0, cw = 50, 62
    for i, s in enumerate(steps):
        d.text(x0 + i * cw + cw / 2, 66, f"`{i}`", size=13)
        d.box(x0 + i * cw, 82, cw, 44, f"`{s}`", r=0, size=13)
        d.box(x0 + i * cw, 202, cw, 44, f"`{s}`", fill=5 <= i <= 7, r=0, size=13)
    d.box(x0 - 4, 78, 3 * cw + 8, 52, None, dashed=True)
    d.hbracket(x0, x0 + 3 * cw, 136, "First window: `18800`", size=14)
    d.text(300, 162, "Next: `18800 + 12000 - 4200 = 26600`", anchor="start", size=14)
    d.hbracket(x0 + 5 * cw, x0 + 8 * cw, 252, "Best, days 5 to 7: `28500`", size=14)
    d.text(360, 308, "Each slide adds the day entering and drops the day leaving", size=13)
    return d


@diagram("day-29-30-*", "## 4. The Two-Day Plan")
def two_day_plan():
    d = D("two-day-plan", 720, 290, "The ten capstone milestones as a timeline. Day 29: set up, load and inspect, clean, features and EDA, train models. Day 30: evaluate, save the model, serve the API, test, and publish.")
    d.title("Ten milestones over two days")
    days = [["Set up", "Load and\ninspect", "Clean", "Features\nand EDA", "Train\nmodels"],
            ["Evaluate", "Save the\nmodel", "Serve\nthe API", "Test", "Publish"]]
    x0, w, gap = 110, 98, 20
    for r, labels in enumerate(days):
        y = 70 + r * 130
        d.text(20, y + 32, f"Day {29 + r}", anchor="start", size=15)
        for i, s in enumerate(labels):
            x = x0 + i * (w + gap)
            d.box(x, y, w, 64, s, fill=r == 1 and i == 4, size=13)
            if i < 4:
                d.arrow((x + w + 2, y + 32), (x + w + gap - 2, y + 32))
    end = x0 + 4 * (w + gap) + w
    d.line((end + 2, 102), (706, 102), (706, 167), (90, 167), (90, 232))
    d.arrow((90, 232), (x0 - 4, 232))
    return d
