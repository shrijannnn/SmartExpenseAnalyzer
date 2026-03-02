"""
visualizer.py
Generates charts: bar (category spending), pie (payment modes), line (monthly trend).
"""

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving charts

import matplotlib.pyplot as plt
from analyzer import category_spending, payment_mode_distribution, monthly_spending

# Chart styling
plt.rcParams.update({
    "figure.facecolor": "#1e1e2e",
    "axes.facecolor": "#1e1e2e",
    "axes.edgecolor": "#cdd6f4",
    "axes.labelcolor": "#cdd6f4",
    "text.color": "#cdd6f4",
    "xtick.color": "#cdd6f4",
    "ytick.color": "#cdd6f4",
    "font.size": 11,
})

COLORS = ["#f38ba8", "#a6e3a1", "#89b4fa", "#fab387", "#cba6f7",
          "#f9e2af", "#94e2d5", "#f5c2e7", "#74c7ec", "#b4befe"]


def generate_category_bar_chart():
    """Generate and save a bar chart for category-wise spending."""
    cats = category_spending()
    if not cats:
        print("⚠️  No data to generate category bar chart.")
        return

    categories = list(cats.keys())
    amounts = list(cats.values())

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(categories, amounts, color=COLORS[: len(categories)], edgecolor="white", linewidth=0.5)

    for bar, amt in zip(bars, amounts):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + max(amounts) * 0.02,
                f"₹{amt}", ha="center", va="bottom", fontweight="bold", fontsize=10)

    ax.set_title("Category-wise Spending", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount (₹)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig("chart_category_spending.png", dpi=150)
    plt.close()
    print("✅ Category bar chart saved → chart_category_spending.png")


def generate_payment_pie_chart():
    """Generate and save a pie chart for payment mode distribution."""
    modes = payment_mode_distribution()
    if not modes:
        print("⚠️  No data to generate payment mode pie chart.")
        return

    labels = list(modes.keys())
    values = list(modes.values())

    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        values, labels=labels, autopct="%1.1f%%",
        colors=COLORS[: len(labels)],
        startangle=140, textprops={"fontsize": 11},
        wedgeprops={"edgecolor": "#1e1e2e", "linewidth": 2},
    )
    for autotext in autotexts:
        autotext.set_fontweight("bold")

    ax.set_title("Payment Mode Distribution", fontsize=14, fontweight="bold", pad=20)

    plt.tight_layout()
    plt.savefig("chart_payment_modes.png", dpi=150)
    plt.close()
    print("✅ Payment mode pie chart saved → chart_payment_modes.png")


def generate_monthly_line_chart():
    """Generate and save a line chart for monthly spending trend."""
    monthly = monthly_spending()
    if not monthly:
        print("⚠️  No data to generate monthly trend chart.")
        return

    months = sorted(monthly.keys())
    amounts = [monthly[m] for m in months]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(months, amounts, marker="o", color="#89b4fa", linewidth=2.5,
            markersize=8, markerfacecolor="#f38ba8", markeredgecolor="white")

    for i, (m, a) in enumerate(zip(months, amounts)):
        ax.annotate(f"₹{a}", (m, a), textcoords="offset points",
                    xytext=(0, 12), ha="center", fontsize=9, fontweight="bold")

    ax.set_title("Monthly Spending Trend", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (₹)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    if len(months) > 4:
        plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("chart_monthly_trend.png", dpi=150)
    plt.close()
    print("✅ Monthly trend line chart saved → chart_monthly_trend.png")


def generate_all_charts():
    """Generate all three charts."""
    print("\n📊 Generating charts...\n")
    generate_category_bar_chart()
    generate_payment_pie_chart()
    generate_monthly_line_chart()
    print("\n✅ All charts generated!\n")
