# 💰 Smart Expense Analyzer

**Spending Prediction for Students** — A Python-based CLI application to record, track, and analyze daily expenses with ML-powered spending predictions.

---

## ✨ Features

- **Add / View / Delete** expenses with validation
- **Filter** expenses by date range
- **Spending Analysis** — totals, daily averages, monthly & category breakdowns
- **Business Insights** — percentage splits, month-over-month changes with visual bars
- **Data Visualization** — bar, pie, and line charts (saved as PNG)
- **ML Prediction** — predicts next month's expense using Linear Regression

---

## 🧰 Tech Stack

| Component     | Technology     |
|---------------|----------------|
| Language      | Python 3.10+   |
| Data Handling | pandas         |
| Visualization | matplotlib     |
| ML Model      | scikit-learn   |
| Storage       | CSV file       |

---

## 🚀 Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python3 main.py
```

### 3. Use the Menu

```
1. ➕  Add Expense
2. 📄  View All Expenses
3. ❌  Delete an Expense
4. 🔍  Filter Expenses by Date
5. 📊  View Spending Analysis
6. 🧠  View Business Insights
7. 📈  View Charts
8. 🤖  Predict Next Month Expense
9. 🚪  Exit
```

---

## 📁 Project Structure

```
SmartExpenseAnalyzer/
├── main.py            # CLI interface & main menu
├── data_manager.py    # CSV CRUD operations & validation
├── analyzer.py        # Spending analysis (pandas)
├── insights.py        # Business insight generation
├── visualizer.py      # Chart generation (matplotlib)
├── predictor.py       # ML prediction (scikit-learn)
├── requirements.txt   # Python dependencies
├── expenses.csv       # Auto-created data file
├── prd.txt            # Product requirements document
├── techstack.txt      # Technology stack document
├── design.txt         # Design document
├── todo.md            # Step-by-step development checklist
└── README.md          # This file
```

---

## 📊 Data Format

Expenses are stored in `expenses.csv` with these fields:

| Field        | Format / Values                          |
|--------------|------------------------------------------|
| Date         | `YYYY-MM-DD`                             |
| Category     | Food, Travel, Shopping, Bills, Others    |
| Amount       | Positive number                          |
| Payment Mode | Cash, UPI, Card                          |

---

## 📈 Charts Generated

When you select "View Charts", three PNG files are saved:

- `chart_category_spending.png` — Bar chart
- `chart_payment_modes.png` — Pie chart
- `chart_monthly_trend.png` — Line chart

---

## 🤖 ML Prediction

Uses **Linear Regression** from scikit-learn on monthly expense totals to forecast next month's spending. Requires at least 2 months of data.

---

## 📄 License

This project is for educational purposes.
