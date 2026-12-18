# Datasets

The CSV files in this folder are used by the lessons and practice exercises. They were generated for this course with a fixed random seed, so every learner sees the same values. They contain no real people or businesses. You do not need to download anything: the files are already in your copy of the course.

To open a file from a script in a day's `my-code` folder, start the script with `from pathlib import Path` and `DATA_DIR = Path(__file__).resolve().parents[3] / "datasets"`, then use `DATA_DIR / "food_orders.csv"` as the path. Day 20 explains this step by step.

`Path(__file__).resolve()` is the full path of your script. `.parents[3]` is the folder four levels above it (`my-code`, the day folder, the week folder, then `Learning-Python`), so the path works on any computer.

Each table below lists a file's columns: the column name, its type, and what it means.

## food_orders.csv (Days 20 and 21)

500 food delivery orders from 1 January to 31 March 2026 in five cities. The file is deliberately messy so that Day 21 has real cleaning work: inconsistent city and payment spellings (for example `pune`, ` Pune`, `PUNE`, `Bangalore`, `upi`), missing values in `rating` (59), `delivery_minutes` (9) and `payment_method` (7), and 4 duplicate rows. Orders from restaurants `R041` and `R042` have no entry in `restaurants.csv`.

| Column | Type | Meaning |
|---|---|---|
| `order_id` | integer | order number, 100001 to 100496 (duplicated rows repeat it) |
| `order_date` | text, `YYYY-MM-DD` | date the order was placed |
| `city` | text | city of delivery (Bengaluru, Mumbai, Delhi, Hyderabad, Pune), written inconsistently |
| `restaurant_id` | text | restaurant ID such as `R014`; links to `restaurants.csv` |
| `cuisine` | text | Biryani, Chinese, Desserts, Fast Food, North Indian, Pizza or South Indian |
| `items` | integer | number of items in the order, 1 to 6 |
| `order_value` | integer | amount paid, in rupees |
| `delivery_minutes` | number | minutes from order to delivery; some missing |
| `rating` | number | customer rating from 1 to 5; empty if the customer did not rate |
| `payment_method` | text | UPI, Card, Cash or Wallet, written inconsistently; some missing |

## restaurants.csv (Day 21)

The restaurant list used for merging with `food_orders.csv`: 40 restaurants, 8 per city. Restaurants `R018` and `R040` have no orders in `food_orders.csv`.

| Column | Type | Meaning |
|---|---|---|
| `restaurant_id` | text | unique ID, `R001` to `R040` (the join key) |
| `restaurant_name` | text | restaurant name |
| `city` | text | city of the restaurant (clean spelling) |
| `cuisine` | text | type of food |
| `opened_year` | integer | year the restaurant opened |

## used_cars.csv (Days 29-30, capstone)

600 used car listings from nine Indian cities, priced in lakh rupees (1 lakh = Rs. 1,00,000), as of 2025. The prices follow realistic patterns: newer cars, lower mileage, larger engines, diesel engines, automatic gearboxes and first owners all raise the price, and some brands cost more than others. The file is deliberately imperfect so the capstone includes real cleaning work: 6 duplicate rows; missing values in `km_driven` (16), `engine_cc` (22), `fuel_type` (11) and `transmission` (6); inconsistent `fuel_type` spellings (for example `PETROL`, `petrol`, ` Diesel `); 10 city names in lower case; and 2 impossible `km_driven` values above 5,00,000 km (data entry errors). Brand names are used only to make the categories realistic; the listings and prices are synthetic.

| Column | Type | Meaning |
|---|---|---|
| `brand` | text | car maker, one of 10 (for example Maruti, Hyundai, Tata, Toyota) |
| `model_year` | integer | year the car was manufactured, 2008 to 2024 |
| `km_driven` | number | total kilometres driven; some missing, 2 impossible values |
| `fuel_type` | text | Petrol, Diesel or CNG, written inconsistently; some missing |
| `transmission` | text | Manual or Automatic; some missing |
| `owners` | integer | number of previous owners, 1 to 4 |
| `city` | text | city of the listing (9 cities); some written in lower case |
| `engine_cc` | number | engine capacity in cubic centimetres, 796 to 2755; some missing |
| `price_lakh` | number | listed price in lakh rupees (the target), 0.51 to 28.45 |

## house_prices.csv (Days 25 and 26)

500 flats sold in five cities: Mumbai (117), Hyderabad (109), Bengaluru (106), Pune (97) and Chennai (71). The file is clean (no missing values, no duplicates), so the scikit-learn lessons can focus on modelling. The price depends on area, city, locality type, furnishing, age and parking, with random noise added. The city has the largest effect: the average Mumbai flat costs more than twice as much as a flat in the other cities. Day 25 uses the numeric columns only; Day 26 adds the text columns with one-hot encoding. The classification examples on these days use scikit-learn's bundled `load_iris()` and `load_breast_cancer()` datasets, which need no download.

| Column | Type | Meaning |
|---|---|---|
| `city` | text | Mumbai, Bengaluru, Pune, Hyderabad or Chennai |
| `locality_type` | text | Central, Suburban or Outskirts |
| `area_sqft` | integer | carpet area in square feet, 350 to 2110 |
| `bedrooms` | integer | number of bedrooms, 1 to 4 |
| `bathrooms` | integer | number of bathrooms, 1 to 5 |
| `age_years` | integer | age of the building in years, 0 to 25 |
| `parking` | integer | number of parking spaces, 0 to 2 |
| `furnishing` | text | Unfurnished, Semi-furnished or Furnished |
| `price_lakh` | number | sale price in lakh rupees (the target), 22.1 to 443.7 |

## student_performance.csv (Days 22, 23 and 24)

403 rows describing 400 students, their study habits and their final exam score. Final scores are related to previous score, weekly study hours, attendance and internet access, and have a curved relationship with sleep (highest around 7 hours). Gender has almost no effect. The file has two deliberate quality issues for the Day 24 EDA: 7 missing values in `sleep_hours`, and 3 duplicate rows (students `S243`, `S246` and `S312` appear twice, at the end of the file).

| Column | Type | Meaning |
|---|---|---|
| `student_id` | text | unique student ID, `S001` to `S400` (duplicated rows repeat it) |
| `gender` | text | Female or Male |
| `study_hours_per_week` | number | hours of self-study per week, 2.0 to 35.0 |
| `attendance_pct` | number | share of classes attended, in percent, 52.6 to 100.0 |
| `previous_score` | integer | score in the previous exam, 30 to 98 |
| `sleep_hours` | number | average sleep per night in hours, 4.4 to 9.8; 7 missing |
| `internet_access` | text | Yes or No: whether the student has internet access at home |
| `final_score` | integer | final exam score out of 100 (the target), 33 to 91 |

## job_postings.csv (Day 24)

606 rows describing 600 data and AI job postings in eight Indian cities, posted from 1 January to 29 November 2026. Salaries depend on title, experience, city, company size and some skills (for example `llm`), and AI Engineer postings grow over the year. The file is deliberately messy for the Day 24 EDA practice: missing values in `salary_lpa` (36, more often for startups), `experience_years` (14) and `work_mode` (14); inconsistent city names (`Bangalore`, `bengaluru`, `Gurgaon`); two salaries typed with an extra digit (`J0044` and `J0059`, above 100 lakh); and 6 duplicate rows.

| Column | Type | Meaning |
|---|---|---|
| `job_id` | text | posting ID, `J0001` to `J0600` (duplicated rows repeat it) |
| `title` | text | Data Analyst, Data Scientist, Data Engineer, ML Engineer, AI Engineer or Python Developer |
| `company_size` | text | Startup, Mid-size or Enterprise |
| `city` | text | Bengaluru, Hyderabad, Pune, Chennai, Mumbai, Gurugram, Noida or Kolkata, written inconsistently |
| `experience_years` | integer | minimum years of experience required, 0 to 15; some missing |
| `skills` | text | required skills separated by semicolons, for example `python;llm;rag;docker` |
| `salary_lpa` | number | advertised salary in lakh rupees per year (the target); some missing, two entry errors |
| `work_mode` | text | Onsite, Hybrid or Remote; some missing |
| `posted_date` | text, `YYYY-MM-DD` | date the job was posted |
