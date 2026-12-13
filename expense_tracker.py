"""
Expense Tracker
---------------
A command-line application to record, view, search and analyse daily expenses.
Data is stored in a CSV file (expenses.csv) so it opens directly in Excel.

Concepts used: lists, dictionaries, functions, file handling (csv module),
input validation, exception handling, string formatting, the datetime module.
"""

import csv
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
FIELDS = ["id", "date", "category", "description", "amount"]
CATEGORIES = [
    "Food", "Travel", "Shopping", "Bills",
    "Education", "Entertainment", "Health", "Other",
]
DATE_FORMAT = "%Y-%m-%d"


# ---------------------------------------------------------------------------
# File handling
# ---------------------------------------------------------------------------
def load_expenses(path=DATA_FILE):
    """Read all expenses from the CSV file. Returns a list of dictionaries."""
    if not os.path.exists(path):
        return []

    expenses = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                expenses.append({
                    "id": int(row["id"]),
                    "date": row["date"],
                    "category": row["category"],
                    "description": row["description"],
                    "amount": float(row["amount"]),
                })
            except (KeyError, ValueError, TypeError):
                continue  # skip corrupted rows instead of crashing
    return expenses


def save_expenses(expenses, path=DATA_FILE):
    """Write all expenses to the CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


# ---------------------------------------------------------------------------
# Validation helpers (pure functions - easy to test)
# ---------------------------------------------------------------------------
def parse_date(text):
    """Return the date as 'YYYY-MM-DD' if valid, otherwise None."""
    try:
        return datetime.strptime(text.strip(), DATE_FORMAT).strftime(DATE_FORMAT)
    except ValueError:
        return None


def parse_amount(text):
    """Return a positive float if valid, otherwise None."""
    try:
        value = float(text.strip())
    except ValueError:
        return None
    if value <= 0 or value != value or value == float("inf"):
        return None
    return round(value, 2)


def next_id(expenses):
    """Return the next unused expense id."""
    return max((e["id"] for e in expenses), default=0) + 1


# ---------------------------------------------------------------------------
# Data operations (pure functions - easy to test)
# ---------------------------------------------------------------------------
def filter_by_category(expenses, category):
    return [e for e in expenses if e["category"].lower() == category.lower()]


def filter_by_month(expenses, month):
    """month is a string like '2026-12'."""
    return [e for e in expenses if e["date"].startswith(month)]


def search_expenses(expenses, keyword):
    keyword = keyword.lower()
    return [e for e in expenses if keyword in e["description"].lower()]


def total_amount(expenses):
    return round(sum(e["amount"] for e in expenses), 2)


def totals_by_category(expenses):
    """Return {category: total}, sorted from highest to lowest."""
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------
def print_table(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print(f"\n{'ID':<5}{'Date':<12}{'Category':<15}{'Description':<28}{'Amount (Rs.)':>12}")
    print("-" * 72)
    for e in sorted(expenses, key=lambda x: (x["date"], x["id"])):
        description = e["description"][:26]
        print(f"{e['id']:<5}{e['date']:<12}{e['category']:<15}{description:<28}{e['amount']:>12.2f}")
    print("-" * 72)
    print(f"{'Total':<60}{total_amount(expenses):>12.2f}")


def print_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarise.")
        return

    grand_total = total_amount(expenses)
    totals = totals_by_category(expenses)
    top_value = max(totals.values())

    print("\n=== Spending Summary ===")
    for category, amount in totals.items():
        percent = amount / grand_total * 100
        bar = "#" * max(1, int(amount / top_value * 25))
        print(f"{category:<15}Rs.{amount:>10.2f}  {percent:>5.1f}%  {bar}")
    print("-" * 60)
    print(f"{'Total':<15}Rs.{grand_total:>10.2f}")
    print(f"Number of expenses: {len(expenses)}")
    print(f"Average per expense: Rs.{grand_total / len(expenses):.2f}")

    highest = max(expenses, key=lambda e: e["amount"])
    print(f"Highest expense: Rs.{highest['amount']:.2f} ({highest['description']} on {highest['date']})")


def print_total(expenses):
    """Show the total of all expenses, plus this month's total."""
    if not expenses:
        print("\nNo expenses recorded yet. Total spent: Rs.0.00")
        return

    this_month = datetime.now().strftime("%Y-%m")
    month_expenses = filter_by_month(expenses, this_month)

    print("\n=== Total Spent ===")
    print(f"All time   : Rs.{total_amount(expenses):.2f}  ({len(expenses)} expenses)")
    print(f"This month : Rs.{total_amount(month_expenses):.2f}  ({len(month_expenses)} expenses)")


# ---------------------------------------------------------------------------
# User input helpers
# ---------------------------------------------------------------------------
def ask_date():
    today = datetime.now().strftime(DATE_FORMAT)
    while True:
        text = input(f"Date (YYYY-MM-DD) [Enter for today {today}]: ").strip()
        if text == "":
            return today
        date = parse_date(text)
        if date:
            return date
        print("Invalid date. Use the format YYYY-MM-DD, e.g. 2026-12-13.")


def ask_amount():
    while True:
        amount = parse_amount(input("Amount (Rs.): "))
        if amount is not None:
            return amount
        print("Invalid amount. Enter a number greater than 0.")


def ask_category():
    print("\nCategories:")
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")
    while True:
        choice = input("Choose a category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print(f"Please enter a number between 1 and {len(CATEGORIES)}.")


def ask_description():
    while True:
        text = input("Description: ").strip()
        if text:
            return text
        print("Description cannot be empty.")


# ---------------------------------------------------------------------------
# Menu actions
# ---------------------------------------------------------------------------
def add_expense(expenses):
    print("\n--- Add Expense ---")
    expense = {
        "id": next_id(expenses),
        "date": ask_date(),
        "category": ask_category(),
        "description": ask_description(),
        "amount": ask_amount(),
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"\nSaved: Rs.{expense['amount']:.2f} on {expense['category']} ({expense['date']})")


def view_by_category(expenses):
    category = ask_category()
    print_table(filter_by_category(expenses, category))


def view_by_month(expenses):
    month = input("Enter month (YYYY-MM), e.g. 2026-12: ").strip()
    if parse_date(month + "-01") is None:
        print("Invalid month. Use the format YYYY-MM.")
        return
    results = filter_by_month(expenses, month)
    print_table(results)
    if results:
        print_summary(results)


def search(expenses):
    keyword = input("Search description for: ").strip()
    if not keyword:
        print("Nothing to search.")
        return
    print_table(search_expenses(expenses, keyword))


def delete_expense(expenses):
    print_table(expenses)
    if not expenses:
        return
    choice = input("\nEnter the ID to delete (or press Enter to cancel): ").strip()
    if not choice.isdigit():
        print("Cancelled.")
        return
    target = next((e for e in expenses if e["id"] == int(choice)), None)
    if target is None:
        print("No expense with that ID.")
        return
    confirm = input(f"Delete '{target['description']}' (Rs.{target['amount']:.2f})? (y/n): ").lower()
    if confirm == "y":
        expenses.remove(target)
        save_expenses(expenses)
        print("Deleted.")
    else:
        print("Cancelled.")


MENU = """
=============================
      EXPENSE TRACKER
=============================
1. Add expense
2. View all expenses
3. View by category
4. View by month
5. Spending summary
6. Search by description
7. Delete an expense
8. Show total spent
0. Exit
"""


def main():
    expenses = load_expenses()
    actions = {
        "1": add_expense,
        "2": lambda data: print_table(data),
        "3": view_by_category,
        "4": view_by_month,
        "5": lambda data: print_summary(data),
        "6": search,
        "7": delete_expense,
        "8": lambda data: print_total(data),
    }

    while True:
        print(MENU)
        print(f"Total spent so far: Rs.{total_amount(expenses):.2f} ({len(expenses)} expenses)\n")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice, please try again.")
            continue
        try:
            action(expenses)
        except (KeyboardInterrupt, EOFError):
            print("\nAction cancelled.")


if __name__ == "__main__":
    main()
