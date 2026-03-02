"""
data_manager.py
Handles all CSV CRUD operations for expense records.
"""

import os
import csv
from datetime import datetime

CSV_FILE = "expenses.csv"
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Others"]
PAYMENT_MODES = ["Cash", "UPI", "Card"]
HEADERS = ["Date", "Category", "Amount", "Payment Mode"]


def _ensure_csv_exists():
    """Create the CSV file with headers if it doesn't exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)


def validate_date(date_str):
    """Validate that date is in YYYY-MM-DD format. Returns True/False."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_category(category):
    """Check if category is valid."""
    return category in CATEGORIES


def validate_amount(amount_str):
    """Check if amount is a positive number."""
    try:
        amount = float(amount_str)
        return amount > 0
    except ValueError:
        return False


def validate_payment_mode(mode):
    """Check if payment mode is valid."""
    return mode in PAYMENT_MODES


def add_expense(date, category, amount, payment_mode):
    """
    Add a new expense entry to the CSV.
    Returns (success: bool, message: str).
    """
    _ensure_csv_exists()

    if not validate_date(date):
        return False, "Invalid date format. Use YYYY-MM-DD."
    if not validate_category(category):
        return False, f"Invalid category. Choose from: {', '.join(CATEGORIES)}"
    if not validate_amount(str(amount)):
        return False, "Invalid amount. Must be a positive number."
    if not validate_payment_mode(payment_mode):
        return False, f"Invalid payment mode. Choose from: {', '.join(PAYMENT_MODES)}"

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, float(amount), payment_mode])

    return True, "Expense added successfully!"


def get_all_expenses():
    """
    Retrieve all expenses from the CSV.
    Returns a list of dicts with keys: Date, Category, Amount, Payment Mode.
    """
    _ensure_csv_exists()
    expenses = []
    with open(CSV_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["Amount"] = float(row["Amount"])
            expenses.append(row)
    return expenses


def delete_expense(index):
    """
    Delete an expense by its index (0-based).
    Returns (success: bool, message: str).
    """
    expenses = get_all_expenses()

    if index < 0 or index >= len(expenses):
        return False, "Invalid index. No such expense entry."

    expenses.pop(index)

    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(expenses)

    return True, "Expense deleted successfully!"


def filter_expenses_by_date(start_date, end_date):
    """
    Filter expenses between start_date and end_date (inclusive).
    Dates should be in YYYY-MM-DD format.
    Returns a list of expense dicts.
    """
    if not validate_date(start_date) or not validate_date(end_date):
        return []

    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    expenses = get_all_expenses()

    filtered = []
    for exp in expenses:
        exp_date = datetime.strptime(exp["Date"], "%Y-%m-%d")
        if start <= exp_date <= end:
            filtered.append(exp)

    return filtered
