"""Week 4: Mini Project - Expense Tracker.

Stores expenses in a CSV file and provides category and monthly summaries.
Run from the project root with: python src/expense_tracker.py
"""

import csv
from pathlib import Path
from datetime import date, datetime
from collections import defaultdict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_ROOT / "data" / "expenses.csv"
FIELDS = ["date", "category", "amount"]


def ensure_csv_exists():
    """Create the data directory and CSV header if needed."""
    CSV_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all expense records from the CSV file."""
    ensure_csv_exists()
    expenses = []
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                amount = float(row["amount"])
                datetime.strptime(row["date"], "%Y-%m-%d")
                if amount > 0 and row["category"].strip():
                    expenses.append({
                        "date": row["date"],
                        "category": row["category"].strip().title(),
                        "amount": amount,
                    })
            except (ValueError, KeyError):
                # Skip malformed records rather than stopping the application.
                continue
    return expenses


def save_expense(expense):
    """Append one validated expense to the CSV file."""
    ensure_csv_exists()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


def add_expense():
    """Prompt for and save a new expense."""
    raw_date = input("Date (YYYY-MM-DD): ").strip()
    try:
        parsed_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    category = input("Category: ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Amount: ").strip())
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid amount greater than zero.")
        return

    save_expense({
        "date": parsed_date.isoformat(),
        "category": category,
        "amount": f"{amount:.2f}",
    })
    print("Expense saved successfully.")


def show_expenses(expenses=None):
    """Print all expenses in a readable table."""
    expenses = load_expenses() if expenses is None else expenses
    if not expenses:
        print("No expenses found.")
        return

    print("\nDate        | Category         | Amount")
    print("-" * 43)
    for item in expenses:
        print(f"{item['date']} | {item['category']:<16} | {item['amount']:>8.2f}")


def category_summary(expenses=None):
    """Print the total amount spent in each category."""
    expenses = load_expenses() if expenses is None else expenses
    totals = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]

    if not totals:
        print("No expenses available for a category summary.")
        return

    print("\nSpending by category:")
    for category, total in sorted(totals.items()):
        print(f"{category}: {total:.2f}")
    print(f"Total: {sum(totals.values()):.2f}")


def monthly_summary(month):
    """Print total, highest category, and average per calendar day for YYYY-MM."""
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Month must be in YYYY-MM format.")
        return

    expenses = [
        item for item in load_expenses()
        if item["date"].startswith(month)
    ]
    if not expenses:
        print(f"No expenses found for {month}.")
        return

    total = sum(item["amount"] for item in expenses)
    by_category = defaultdict(float)
    for item in expenses:
        by_category[item["category"]] += item["amount"]

    highest_category = max(by_category, key=by_category.get)
    year, month_number = map(int, month.split("-"))
    days_in_month = (
        date(year + (month_number == 12), 1 if month_number == 12 else month_number + 1, 1)
        - date(year, month_number, 1)
    ).days
    average_per_day = total / days_in_month

    print(f"\nMonthly summary for {month}")
    print(f"Total spent: {total:.2f}")
    print(f"Highest category: {highest_category} ({by_category[highest_category]:.2f})")
    print(f"Average per calendar day: {average_per_day:.2f}")


def main():
    ensure_csv_exists()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Category-wise totals")
        print("4. Monthly summary")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            month = input("Enter month (YYYY-MM): ").strip()
            monthly_summary(month)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select 1 to 5.")


if __name__ == "__main__":
    main()
