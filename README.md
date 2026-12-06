# Python Lab Assignment (FPL19 – FPL24)

## Repository Files
- `fpl19_numpy_analyzer.py` — NumPy array statistics, slicing, and vectorized operations
- `fpl20_pandas_filtering.py` — Pandas filtering and multi-column sorting
- `fpl21_missing_value_cleaning.py` & `cleaned_data.csv` — Missing-value imputation by category mean
- `fpl22_sales_visualization.py`, `sales_line.png`, `sales_bar.png` — Matplotlib & Seaborn sales charts
- `fpl23_student_performance.py` & `student_report.csv` — Student pass/fail performance analytics
- `fpl24_sales_category_report.py`, `category_report.csv`, `category_sales.png` — Sales revenue and category report

---

## FPL19: NumPy Array Analyzer

### Sample 1 (Positive Integers)
**Input:**
```text
5
10 20 30 40 50
```
**Output:**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at Odd Indices: [20 40]
Array After Adding 5: [15 25 35 45 55]
```

### Sample 2 (Negative Numbers and Zero)
**Input:**
```text
6
-5 0 -3 2 4 1
```
**Output:**
```text
Maximum: 4
Minimum: -5
Mean: -0.17
Elements at Odd Indices: [0 2 1]
Array After Adding 5: [0 5 2 7 9 6]
```

### Sample 3 (Minimum Size n = 2)
**Input:**
```text
2
7 12
```
**Output:**
```text
Maximum: 12
Minimum: 7
Mean: 9.50
Elements at Odd Indices: [12]
Array After Adding 5: [12 17]
```

---

## FPL20: Pandas Filtering and Sorting

### Sample 1 (Eligible Students)
**Input:**
```text
4
Asha 85 90
Ravi 55 80
Meera 72 75
Karan 90 60
```
**Output:**
```text
 Name  Marks  Attendance
 Asha     85          90
Meera     72          75
Total Eligible Students: 2
```

### Sample 2 (No Eligible Students)
**Input:**
```text
3
Rohan 58 85
Priya 75 70
Anil 40 50
```
**Output:**
```text
No Eligible Students
```

### Sample 3 (Tied Marks Sorted Alphabetically)
**Input:**
```text
4
Zoya 80 85
Aman 80 90
Neha 95 80
Bina 80 75
```
**Output:**
```text
Name  Marks  Attendance
Neha     95          80
Aman     80          90
Bina     80          75
Zoya     80          85
Total Eligible Students: 4
```

---

## FPL21: Missing-Value Cleaning and Group Summary

> **Note:** `cleaned_data.csv` was generated using **Sample 1**.

### Sample 1 (With Missing Values)
**Input:**
```text
6
Books 20
Electronics 100
Books NA
Electronics 150
Books 30
Electronics NA
```
**Output:**
```text
Missing Values Filled: 2
Category Averages:
Books: 25.00
Electronics: 125.00
```

### Sample 2 (No Missing Values)
**Input:**
```text
4
Food 12.5
Travel 40
Food 17.5
Travel 60
```
**Output:**
```text
Missing Values Filled: 0
Category Averages:
Food: 15.00
Travel: 50.00
```

### Sample 3 (Unsorted Categories & Decimal Averages)
**Input:**
```text
6
Toys 10
Apparel 50
Toys NA
Apparel NA
Toys 20
Toys 25
```
**Output:**
```text
Missing Values Filled: 2
Category Averages:
Apparel: 50.00
Toys: 18.33
```

---

## FPL22: Sales Visualization with Matplotlib and Seaborn

> **Chart Source:** Both submitted charts (`sales_line.png` and `sales_bar.png`) were generated using **Sample 1**.

### Sample 1 (Monthly Sales — Used for Submitted Charts)
**Input:**
```text
5
Jan 1200.50
Feb 1500.00
Mar 1350.75
Apr 1800.25
May 1650.00
```
**Output:**
```text
Total Sales: 7501.50
Highest Sales: Apr (1800.25)
```

### Sample 2 (Tied Highest Sales — First Record Selected)
**Input:**
```text
4
Q1 2500
Q2 3000
Q3 3000
Q4 2000
```
**Output:**
```text
Total Sales: 10500.00
Highest Sales: Q2 (3000.00)
```

### Sample 3 (Includes Zero Sales)
**Input:**
```text
3
StoreA 0
StoreB 450.5
StoreC 299.5
```
**Output:**
```text
Total Sales: 750.00
Highest Sales: StoreB (450.50)
```

---

## FPL23: Student Performance Analytics

> **Note:** `student_report.csv` was generated using **Sample 1**.

### Sample 1 (Attendance Failure & Marks Failure)
**Input:**
```text
4
Asha 85 90 88 92
Ravi 75 80 78 70
Meera 35 70 80 85
Karan 60 65 70 75
```
**Output:**
```text
Class Average: 73.00
Topper: Asha (87.67)
Students Passed: 2
Students Failed: Ravi, Meera
```

### Sample 2 (Topper Tie & All Students Pass)
**Input:**
```text
3
Priya 80 90 85 88
Rohan 85 85 85 95
Neha 70 75 80 80
```
**Output:**
```text
Class Average: 81.67
Topper: Priya (85.00)
Students Passed: 3
Students Failed: None
```

### Sample 3 (Topper Fails Due to Low Attendance)
**Input:**
```text
3
Anil 80 80 81 65
Bina 80 80 80 90
Chetan 50 40 60 75
```
**Output:**
```text
Class Average: 70.11
Topper: Anil (80.33)
Students Passed: 2
Students Failed: Anil
```

---

## FPL24: Sales Data Analysis and Category Report

> **Note:** Both `category_report.csv` and `category_sales.png` were generated using **Sample 1**.

### Sample 1 (Repeated Product Names)
**Input:**
```text
5
Pen Stationery 10 15.00
Notebook Stationery 5 40.00
Mouse Electronics 2 450.00
Pen Stationery 20 15.00
USB Electronics 3 200.00
```
**Output:**
```text
Total Revenue: 2150.00
Top Product: Mouse (900.00)
Category Revenue:
Electronics: 1500.00
Stationery: 650.00
```

### Sample 2 (Tied Product Revenue — Alphabetically First Selected)
**Input:**
```text
4
Chair Furniture 2 500
Desk Furniture 1 1000
Bottle Kitchen 5 100
Bag Travel 2 500
```
**Output:**
```text
Total Revenue: 3500.00
Top Product: Bag (1000.00)
Category Revenue:
Furniture: 2000.00
Kitchen: 500.00
Travel: 1000.00
```

### Sample 3 (Zero Price & Repeated Product)
**Input:**
```text
4
Sticker Promo 10 0
Coffee Beverage 4 75.50
Tea Beverage 6 50.00
Coffee Beverage 2 75.50
```
**Output:**
```text
Total Revenue: 753.00
Top Product: Coffee (453.00)
Category Revenue:
Beverage: 753.00
Promo: 0.00
```
