# 📊 Employee Data Analyzer (PS No. 24)

A console-based Python application built with **Pandas** and **Matplotlib** to clean, analyze, and visualize employee records from a CSV dataset.

## 📋 Problem Statement

> Analyse employee data from a CSV file to clean it and find insights such as total employees, average and highest salary, department-wise salary, and employees above a salary limit, accompanied by a labeled bar chart visualization.

### Key Concepts & Tech Stack

* **Language:** Python 3

* **Libraries:** `pandas`, `matplotlib`

* **Core Concepts:** Data Cleaning (deduplication & mean imputation), Boolean Filtering, Grouping (`groupby()`), Aggregation, Data Visualization

## ✅ Bare Minimum Requirements Implemented

1. **Single-File Architecture:** Clean, standalone Python 3 console application (`employee_analyzer.py`).

2. **Automated Data Cleaning:** Loads `employees.csv` via Pandas, automatically removes duplicate rows, and imputes missing `Salary` values using the column mean.

3. **Departmental Grouping:** Uses `groupby()` to compute department-wise employee counts and average salaries.

4. **Boolean Filtering:** Filters and lists employees earning above a user-defined salary threshold.

5. **Visualization & Insights:** Identifies the highest-paid employee, calculates total payroll, and renders a labeled Matplotlib bar chart (`Department-wise Average Salary`).

## 📁 Project Structure

```
employee-data-analyzer/
├── employee_analyzer.py    # Main Python script
├── employees.csv           # Sample dummy dataset
├── README.md               # Repository documentation
└── PROJECT_REPORT.md       # Detailed project report & test case verification

```

## 🚀 Setup & Installation

1. **Clone the repository:**

   ```
   git clone https://github.com/your-username/employee-data-analyzer.git
   cd employee-data-analyzer
   
   ```

2. **Install required dependencies:**

   ```
   pip install pandas matplotlib
   
   ```

3. **Run the application:**

   ```
   python employee_analyzer.py
   
   ```

## 📄 Dataset Format (`employees.csv`)

Ensure `employees.csv` is in the same directory as `employee_analyzer.py` and follows this schema:

| Column | Data Type | Description | Example | 
| ----- | ----- | ----- | ----- | 
| `Emp_ID` | String | Unique Employee Identifier | `E1` | 
| `Name` | String | Employee Name | `Aman` | 
| `Department` | String | Assigned Department (`IT`, `HR`, etc.) | `IT` | 
| `Salary` | Float/Int | Numeric Salary (missing values auto-filled with mean) | `50000` | 
| `Experience` | Int | Years of Experience | `3` | 

### Sample `employees.csv`

```
Emp_ID,Name,Department,Salary,Experience
E1,Aman,IT,50000,3
E2,Riya,HR,40000,2
E3,Karan,IT,70000,5

```

## 💻 Usage & Sample Output

When executed, the script cleans the dataset and prompts you to choose between two analysis modes:

* **Option `1` (Summary):** Total employees, average salary, highest-paid employee, and total payroll.

* **Option `2` (Department-wise & Filter):** Department-wise headcount & average salary, salary threshold filter, and a labeled Matplotlib bar chart.

### Example Console Run (Option `2`)

```
--- Data Cleaning Summary ---
Duplicates removed: 0
Missing Salary filled: 0
Cleaned rows: 3

Select Menu Option (1: Summary | 2: Department-wise & Filter): 2
Enter minimum salary limit: 45000

--- Department-wise Analysis ---
IT: 2 employees | Avg salary: 60000.00
HR: 1 employee | Avg salary: 40000.00

--- Employees Earning Above 45000 ---
Aman (50000.0) | Karan (70000.0)
[Displaying Department-wise Average Salary Bar Chart...]

```

## 🧪 Test Cases Verified

| Test Case | Scenario | Input Setup | Verified Output | 
| ----- | ----- | ----- | ----- | 
| **TC 1** | Normal Input | 3 valid rows (`Aman`, `Riya`, `Karan`), Menu `1` | `Employees: 3` | `Average salary: 53333.33` | `Highest paid: Karan (70000)` | `Total payroll: 160000` | 
| **TC 2** | Boundary Input | 1 valid row (`E1,Aman,IT,50000,3`), Menu `1` | `Employees: 1` | `Average salary: 50000.00` | `Highest paid: Aman (50000)` | 
| **TC 3** | Dirty Input | TC 1 + duplicate `Aman` + `E4,Neha,HR,,4`, Menu `1` | `Duplicates removed: 1` | `Missing Salary filled with mean: 53333.33` | `Cleaned rows: 4` | 
| **TC 4** | Filter & Chart | Same CSV as TC 1, Menu `2`, Threshold `45000` | `IT: 2 employees (Avg: 60000.00)` | `HR: 1 employee (Avg: 40000.00)` | `Above 45000: Aman, Karan` + Bar Chart | 

## 👤 Author

* **Name:** Soumya Kumar Jha

* **Enrollment No :** RU-26-00903

* **Problem Statement:** PS No. 24 — Employee Data Analyzer