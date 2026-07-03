import csv
import os
from datetime import date
from collections import defaultdict

DATA_FILE = "expenses.csv"
FIELDNAMES = ["id", "date", "category", "amount", "note"]


def load_expenses():
    expenses = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)
    return expenses


def save_expenses(expenses):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)


def next_id(expenses):
    if not expenses:
        return 1
    return max(int(e["id"]) for e in expenses) + 1


def add_expense(expenses):
    category = input("Category: ").strip()
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    note = input("Note: ").strip()
    entry_date = input(f"Date (YYYY-MM-DD, blank for today): ").strip() or date.today().isoformat()
    expenses.append({"id": str(next_id(expenses)), "date": entry_date,
                      "category": category, "amount": amount, "note": note})
    save_expenses(expenses)
    print("Expense added.")


def list_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for e in expenses:
        print(f"{e['id']} | {e['date']} | {e['category']} | {e['amount']:.2f} | {e['note']}")


def filter_by_category(expenses):
    category = input("Category: ").strip().lower()
    matches = [e for e in expenses if e["category"].lower() == category]
    list_expenses(matches)
    print(f"Total: {sum(e['amount'] for e in matches):.2f}")


def monthly_summary(expenses):
    month = input("Month (YYYY-MM): ").strip()
    monthly = [e for e in expenses if e["date"].startswith(month)]
    if not monthly:
        print("No expenses for that month.")
        return
    totals = defaultdict(float)
    for e in monthly:
        totals[e["category"]] += e["amount"]
    for cat, total in totals.items():
        print(f"{cat}: {total:.2f}")
    print(f"TOTAL: {sum(totals.values()):.2f}")


MENU = """
1. Add expense
2. List expenses
3. Filter by category
4. Monthly summary
5. Exit
"""


def main():
    expenses = load_expenses()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            filter_by_category(expenses)
        elif choice == "4":
            monthly_summary(expenses)
        elif choice == "5":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
