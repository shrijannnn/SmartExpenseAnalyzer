# ✅ Smart Expense Analyzer — Step-by-Step Todo List

> Derived from `prd.txt`, `techstack.txt`, and `design.txt` (empty).

---

## Phase 1: Project Setup

- [x] Install Python 3.10+
- [x] Set up VS Code (or preferred IDE)
- [x] Create project folder structure
- [x] Create `requirements.txt` with dependencies:
  - `pandas`
  - `matplotlib`
  - `scikit-learn`
- [x] Run `pip install -r requirements.txt`
- [x] Create initial `expenses.csv` file with headers: `Date, Category, Amount, Payment Mode`

---

## Phase 2: Core Data Module (CSV Storage)

- [x] Create a module for CSV file handling (`data_manager.py`)
- [x] Implement auto-creation of `expenses.csv` if it doesn't exist (use `os` module)
- [x] Implement function to **add** an expense entry (Date, Category, Amount, Payment Mode)
- [x] Implement function to **view all** expense entries
- [x] Implement function to **delete** an expense entry
- [x] Implement function to **filter** expenses by date range (use `datetime` module)
- [x] Add input validation:
  - Date must be in `YYYY-MM-DD` format
  - Category must be one of: Food, Travel, Shopping, Bills, Others
  - Amount must be numeric
  - Payment Mode must be one of: Cash, UPI, Card
- [x] Handle empty dataset gracefully

---

## Phase 3: Data Analysis Module

- [x] Create an analysis module (`analyzer.py`)
- [x] Compute **total spending**
- [x] Compute **average daily spending**
- [x] Compute **monthly spending** totals
- [x] Compute **category-wise spending** breakdown
- [x] Identify **highest spending category**
- [x] Compute **payment mode distribution**

---

## Phase 4: Business Insights Module

- [x] Create an insights module (`insights.py`)
- [x] Generate insight: highest spending category
- [x] Generate insight: percentage spending per category
- [x] Generate insight: month-over-month spending change
- [x] Generate insight: average daily expense
- [x] Display all insights in a clean, readable CLI format

---

## Phase 5: Data Visualization Module

- [x] Create a visualization module (`visualizer.py`)
- [x] Generate **bar chart** → category-wise spending (using `matplotlib`)
- [x] Generate **pie chart** → payment mode distribution (using `matplotlib`)
- [x] Generate **line chart** → monthly spending trend (using `matplotlib`)
- [x] Ensure charts display correctly and handle edge cases (e.g., no data)

---

## Phase 6: Machine Learning Prediction Module

- [x] Create an ML module (`predictor.py`)
- [x] Aggregate monthly expense totals using `pandas`
- [x] Prepare training data (month number as feature, total expense as target)
- [x] Train a **Linear Regression** model using `scikit-learn`
- [x] Predict next month's expense
- [x] Display the predicted value to the user
- [x] Handle case where there isn't enough data to train the model

---

## Phase 7: CLI Interface (Main Menu)

- [x] Create main entry point (`main.py`)
- [x] Build interactive CLI menu with options:
  1. Add Expense
  2. View All Expenses
  3. Delete an Expense
  4. Filter Expenses by Date Range
  5. View Spending Analysis
  6. View Business Insights
  7. View Charts
  8. Predict Next Month's Expense
  9. Exit
- [x] Route each menu option to the correct module/function
- [x] Handle invalid menu input gracefully
- [x] Ensure the system loops back to menu after each action

---

## Phase 8: Testing & Bug Fixing

- [x] Test adding expenses with valid and invalid inputs
- [x] Test viewing and deleting expenses
- [x] Test date range filtering
- [x] Verify all analytics calculations are correct
- [x] Verify all three charts generate successfully
- [x] Verify ML prediction runs without failure
- [x] Test with empty dataset (no expenses)
- [x] Ensure system executes within 2–3 seconds for normal datasets

---

## Phase 9: Documentation

- [x] Write `README.md` with:
  - Project description
  - Features list
  - Tech stack summary
  - Installation instructions
  - Usage guide
- [ ] Fill in `design.txt` with system design details
- [ ] Prepare final project report (if needed for submission)

---

## 📌 Quick Reference — Tech Stack

| Component      | Technology     |
| -------------- | -------------- |
| Language        | Python 3.10+   |
| Data Handling   | pandas         |
| Visualization   | matplotlib     |
| ML Model        | scikit-learn   |
| Storage         | CSV file       |
| Date Handling   | datetime       |
| File Management | os             |
