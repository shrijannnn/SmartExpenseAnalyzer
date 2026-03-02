"""
predictor.py
Uses Linear Regression to predict next month's expense based on past monthly totals.
"""

import numpy as np
from sklearn.linear_model import LinearRegression
from analyzer import monthly_spending


def predict_next_month():
    """
    Train a Linear Regression model on monthly expense data
    and predict the next month's expense.
    Returns (success: bool, message: str, predicted_value: float or None).
    """
    monthly = monthly_spending()

    if len(monthly) < 2:
        return (
            False,
            "⚠️  Need at least 2 months of data to make a prediction.",
            None,
        )

    sorted_months = sorted(monthly.keys())
    amounts = [monthly[m] for m in sorted_months]

    # Features: month index (1, 2, 3, ...), Target: expense amount
    X = np.arange(1, len(amounts) + 1).reshape(-1, 1)
    y = np.array(amounts)

    model = LinearRegression()
    model.fit(X, y)

    # Predict next month
    next_month_index = np.array([[len(amounts) + 1]])
    predicted = model.predict(next_month_index)[0]
    predicted = round(max(predicted, 0), 2)  # No negative predictions

    return True, "", predicted


def get_prediction_report():
    """Return a formatted prediction report string."""
    lines = []
    lines.append("\n" + "=" * 50)
    lines.append("        🤖  ML SPENDING PREDICTION")
    lines.append("=" * 50)

    monthly = monthly_spending()
    if monthly:
        sorted_months = sorted(monthly.keys())
        lines.append("\n📆 Historical Monthly Spending:")
        for m in sorted_months:
            lines.append(f"   {m}: ₹{monthly[m]}")

    success, message, predicted = predict_next_month()

    if not success:
        lines.append(f"\n{message}")
    else:
        lines.append(f"\n🔮 Predicted Next Month Expense: ₹{predicted}")
        lines.append("   (Based on Linear Regression trend analysis)")

        # Show trend direction
        amounts = [monthly[m] for m in sorted(monthly.keys())]
        if len(amounts) >= 2:
            if predicted > amounts[-1]:
                lines.append("   📈 Trend: Spending is expected to INCREASE")
            elif predicted < amounts[-1]:
                lines.append("   📉 Trend: Spending is expected to DECREASE")
            else:
                lines.append("   ➡️  Trend: Spending is expected to stay STABLE")

    lines.append("\n" + "=" * 50)
    return "\n".join(lines)
