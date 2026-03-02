"""
main.py
CLI interface for the Smart Expense Analyzer.
Provides an interactive menu linking all modules.
"""

from data_manager import (
    add_expense,
    get_all_expenses,
    delete_expense,
    filter_expenses_by_date,
    CATEGORIES,
    PAYMENT_MODES,
)
from analyzer import get_full_analysis
from insights import get_all_insights
from visualizer import generate_all_charts
from predictor import get_prediction_report


BANNER = """
╔══════════════════════════════════════════════════╗
║     💰  SMART EXPENSE ANALYZER  💰              ║
║     Spending Prediction for Students             ║
╚══════════════════════════════════════════════════╝
"""

MENU = """
┌──────────────────────────────────────┐
│           📋  MAIN MENU              │
├──────────────────────────────────────┤
│  1. ➕  Add Expense                  │
│  2. 📄  View All Expenses            │
│  3. ❌  Delete an Expense            │
│  4. 🔍  Filter Expenses by Date      │
│  5. 📊  View Spending Analysis       │
│  6. 🧠  View Business Insights       │
│  7. 📈  View Charts                  │
│  8. 🤖  Predict Next Month Expense   │
│  9. 🚪  Exit                         │
└──────────────────────────────────────┘
"""


def input_expense():
    """Interactively collect expense details from the user."""
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    print(f"Categories: {', '.join(CATEGORIES)}")
    category = input("Enter category: ").strip()

    amount = input("Enter amount (₹): ").strip()

    print(f"Payment Modes: {', '.join(PAYMENT_MODES)}")
    payment_mode = input("Enter payment mode: ").strip()

    success, message = add_expense(date, category, amount, payment_mode)
    if success:
        print(f"\n✅ {message}")
    else:
        print(f"\n❌ {message}")


def view_expenses():
    """Display all recorded expenses in a formatted table."""
    expenses = get_all_expenses()
    if not expenses:
        print("\n⚠️  No expenses recorded yet.")
        return

    print(f"\n{'─' * 60}")
    print(f"{'No.':<5} {'Date':<12} {'Category':<12} {'Amount':>10} {'Mode':<8}")
    print(f"{'─' * 60}")

    for i, exp in enumerate(expenses):
        print(
            f"{i + 1:<5} {exp['Date']:<12} {exp['Category']:<12} "
            f"₹{exp['Amount']:>8.2f} {exp['Payment Mode']:<8}"
        )

    print(f"{'─' * 60}")
    print(f"Total entries: {len(expenses)}")


def remove_expense():
    """Delete an expense by selecting its number."""
    view_expenses()
    expenses = get_all_expenses()
    if not expenses:
        return

    try:
        idx = int(input("\nEnter the expense number to delete: ")) - 1
        success, message = delete_expense(idx)
        if success:
            print(f"\n✅ {message}")
        else:
            print(f"\n❌ {message}")
    except ValueError:
        print("\n❌ Please enter a valid number.")


def filter_by_date():
    """Filter and display expenses within a date range."""
    print("\n--- Filter Expenses by Date Range ---")
    start = input("Enter start date (YYYY-MM-DD): ").strip()
    end = input("Enter end date (YYYY-MM-DD): ").strip()

    filtered = filter_expenses_by_date(start, end)
    if not filtered:
        print("\n⚠️  No expenses found in the given date range.")
        return

    print(f"\n{'─' * 60}")
    print(f"{'No.':<5} {'Date':<12} {'Category':<12} {'Amount':>10} {'Mode':<8}")
    print(f"{'─' * 60}")

    total = 0
    for i, exp in enumerate(filtered):
        print(
            f"{i + 1:<5} {exp['Date']:<12} {exp['Category']:<12} "
            f"₹{exp['Amount']:>8.2f} {exp['Payment Mode']:<8}"
        )
        total += exp["Amount"]

    print(f"{'─' * 60}")
    print(f"Entries: {len(filtered)}  |  Total: ₹{total:.2f}")


def main():
    """Main application loop."""
    print(BANNER)

    while True:
        print(MENU)
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            input_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            remove_expense()
        elif choice == "4":
            filter_by_date()
        elif choice == "5":
            print(get_full_analysis())
        elif choice == "6":
            print(get_all_insights())
        elif choice == "7":
            generate_all_charts()
        elif choice == "8":
            print(get_prediction_report())
        elif choice == "9":
            print("\n👋 Goodbye! Keep tracking your expenses! 💰\n")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
