"""
insights.py
Generates business insights from the expense data.
"""

from analyzer import (
    category_spending,
    total_spending,
    monthly_spending,
    average_daily_spending,
    highest_spending_category,
)


def percentage_by_category():
    """Return a dict with each category's percentage of total spending."""
    cats = category_spending()
    total = total_spending()
    if total == 0:
        return {}
    return {cat: round((amt / total) * 100, 1) for cat, amt in cats.items()}


def month_over_month_change():
    """
    Return a dict with month-over-month spending change (absolute and %).
    Key: 'YYYY-MM', Value: (change_amount, change_percent)
    """
    monthly = monthly_spending()
    if len(monthly) < 2:
        return {}

    sorted_months = sorted(monthly.keys())
    changes = {}
    for i in range(1, len(sorted_months)):
        prev_month = sorted_months[i - 1]
        curr_month = sorted_months[i]
        prev_amt = monthly[prev_month]
        curr_amt = monthly[curr_month]
        change = round(curr_amt - prev_amt, 2)
        pct = round((change / prev_amt) * 100, 1) if prev_amt != 0 else 0.0
        changes[curr_month] = (change, pct)

    return changes


def get_all_insights():
    """Return a formatted string with all business insights."""
    lines = []
    lines.append("\n" + "=" * 50)
    lines.append("        🧠  BUSINESS INSIGHTS")
    lines.append("=" * 50)

    # Highest spending category
    top_cat, top_amt = highest_spending_category()
    if top_cat:
        lines.append(f"\n🔝 Highest Spending Category: {top_cat} (₹{top_amt})")
    else:
        lines.append("\n⚠️  No expense data available.")
        lines.append("=" * 50)
        return "\n".join(lines)

    # Average daily expense
    avg = average_daily_spending()
    lines.append(f"📅 Average Daily Expense: ₹{avg}")

    # Category percentage breakdown
    pct = percentage_by_category()
    if pct:
        lines.append("\n📊 Spending Breakdown by Category:")
        for cat, p in sorted(pct.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(p // 5) + "░" * (20 - int(p // 5))
            lines.append(f"   {cat:12s}  {bar}  {p}%")

    # Month-over-month change
    mom = month_over_month_change()
    if mom:
        lines.append("\n📈 Month-over-Month Spending Change:")
        for month, (change, pct_change) in sorted(mom.items()):
            arrow = "🔺" if change > 0 else "🔻" if change < 0 else "➡️"
            sign = "+" if change > 0 else ""
            lines.append(
                f"   {month}: {arrow} {sign}₹{change} ({sign}{pct_change}%)"
            )
    else:
        lines.append("\n📈 Month-over-Month Change: Need at least 2 months of data.")

    lines.append("\n" + "=" * 50)
    return "\n".join(lines)
