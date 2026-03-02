"""
analyzer.py
Performs spending analysis: totals, averages, category breakdowns, and payment mode distribution.
"""

import pandas as pd
from data_manager import CSV_FILE, _ensure_csv_exists


def _load_data():
    """Load expense data into a pandas DataFrame."""
    _ensure_csv_exists()
    df = pd.read_csv(CSV_FILE)
    if not df.empty:
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df


def total_spending():
    """Return the total amount spent."""
    df = _load_data()
    if df.empty:
        return 0.0
    return round(df["Amount"].sum(), 2)


def average_daily_spending():
    """Return the average daily spending."""
    df = _load_data()
    if df.empty:
        return 0.0
    daily = df.groupby(df["Date"].dt.date)["Amount"].sum()
    return round(daily.mean(), 2)


def monthly_spending():
    """
    Return a dict of monthly totals.
    Key: 'YYYY-MM', Value: total amount.
    """
    df = _load_data()
    if df.empty:
        return {}
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    monthly = df.groupby("Month")["Amount"].sum()
    return monthly.round(2).to_dict()


def category_spending():
    """
    Return a dict of category-wise spending.
    Key: category name, Value: total amount.
    """
    df = _load_data()
    if df.empty:
        return {}
    cat = df.groupby("Category")["Amount"].sum()
    return cat.round(2).to_dict()


def highest_spending_category():
    """Return the category with the highest total spending."""
    cats = category_spending()
    if not cats:
        return None, 0.0
    top = max(cats, key=cats.get)
    return top, cats[top]


def payment_mode_distribution():
    """
    Return a dict of payment mode totals.
    Key: payment mode, Value: total amount.
    """
    df = _load_data()
    if df.empty:
        return {}
    modes = df.groupby("Payment Mode")["Amount"].sum()
    return modes.round(2).to_dict()


def get_full_analysis():
    """Return a formatted string with the complete spending analysis."""
    lines = []
    lines.append("\n" + "=" * 50)
    lines.append("        📊  SPENDING ANALYSIS REPORT")
    lines.append("=" * 50)

    # Total spending
    total = total_spending()
    lines.append(f"\n💰 Total Spending: ₹{total}")

    # Average daily spending
    avg = average_daily_spending()
    lines.append(f"📅 Average Daily Spending: ₹{avg}")

    # Monthly spending
    monthly = monthly_spending()
    if monthly:
        lines.append("\n📆 Monthly Spending:")
        for month, amount in sorted(monthly.items()):
            lines.append(f"   {month}: ₹{amount}")

    # Category-wise spending
    cats = category_spending()
    if cats:
        lines.append("\n🏷️  Category-wise Spending:")
        for cat, amount in sorted(cats.items(), key=lambda x: x[1], reverse=True):
            lines.append(f"   {cat}: ₹{amount}")

    # Highest spending category
    top_cat, top_amount = highest_spending_category()
    if top_cat:
        lines.append(f"\n🔝 Highest Spending Category: {top_cat} (₹{top_amount})")

    # Payment mode distribution
    modes = payment_mode_distribution()
    if modes:
        lines.append("\n💳 Payment Mode Distribution:")
        for mode, amount in sorted(modes.items(), key=lambda x: x[1], reverse=True):
            lines.append(f"   {mode}: ₹{amount}")

    lines.append("\n" + "=" * 50)
    return "\n".join(lines)
