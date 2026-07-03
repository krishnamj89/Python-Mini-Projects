import csv
import os

DATA_FILE = "accounts.csv"
FIELDNAMES = ["account_id", "name", "balance"]


def load_accounts():
    accounts = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["balance"] = float(row["balance"])
                accounts.append(row)
    return accounts


def save_accounts(accounts):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(accounts)


def next_id(accounts):
    if not accounts:
        return 1
    return max(int(a["account_id"]) for a in accounts) + 1


def find_account(accounts, account_id):
    for a in accounts:
        if a["account_id"] == account_id:
            return a
    return None


def open_account(accounts):
    name = input("Name: ").strip()
    try:
        balance = float(input("Initial deposit: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    account = {"account_id": str(next_id(accounts)), "name": name, "balance": balance}
    accounts.append(account)
    save_accounts(accounts)
    print(f"Account created with ID {account['account_id']}.")


def deposit(accounts):
    account_id = input("Account ID: ").strip()
    account = find_account(accounts, account_id)
    if not account:
        print("No such account.")
        return
    try:
        amount = float(input("Deposit amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    account["balance"] += amount
    save_accounts(accounts)
    print(f"New balance: {account['balance']:.2f}")


def withdraw(accounts):
    account_id = input("Account ID: ").strip()
    account = find_account(accounts, account_id)
    if not account:
        print("No such account.")
        return
    try:
        amount = float(input("Withdraw amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    if amount > account["balance"]:
        print("Insufficient balance.")
        return
    account["balance"] -= amount
    save_accounts(accounts)
    print(f"New balance: {account['balance']:.2f}")


def check_balance(accounts):
    account_id = input("Account ID: ").strip()
    account = find_account(accounts, account_id)
    if not account:
        print("No such account.")
        return
    print(f"Balance: {account['balance']:.2f}")


def list_accounts(accounts):
    if not accounts:
        print("No accounts yet.")
        return
    for a in accounts:
        print(f"{a['account_id']} | {a['name']} | {a['balance']:.2f}")


MENU = """
1. Open account
2. Deposit
3. Withdraw
4. Check balance
5. List accounts
6. Exit
"""


def main():
    accounts = load_accounts()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            open_account(accounts)
        elif choice == "2":
            deposit(accounts)
        elif choice == "3":
            withdraw(accounts)
        elif choice == "4":
            check_balance(accounts)
        elif choice == "5":
            list_accounts(accounts)
        elif choice == "6":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
