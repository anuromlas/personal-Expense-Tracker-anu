
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def load_transactions():
    transactions = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            transactions = list(reader)

    return transactions


def add_transaction(transactions):
    print("\n--- ADD TRANSACTION ---")

    print("1. Income")
    print("2. Expense")

    choice = input("Select transaction type: ")

    if choice == "1":
        transaction_type = "Income"
    elif choice == "2":
        transaction_type = "Expense"
    else:
        print("Invalid choice!")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    transactions.append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        "type": transaction_type,
        "category": category,
        "description": description,
        "amount": amount
    })

    print("Transaction added successfully!")


def save_transactions(transactions):
    fields = [
        "date",
        "type",
        "category",
        "description",
        "amount"
    ]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(transactions)

    print("Data saved successfully!")


def view_transactions(transactions):
    print("\n===== ALL TRANSACTIONS =====")

    if not transactions:
        print("No transactions found.")
        return

    for i, item in enumerate(transactions, start=1):
        print(f"\nTransaction {i}")
        print("Date:", item["date"])
        print("Type:", item["type"])
        print("Category:", item["category"])
        print("Description:", item["description"])
        print("Amount: Rs.", item["amount"])


def delete_transaction(transactions):
    view_transactions(transactions)

    if not transactions:
        return

    try:
        number = int(input("\nEnter transaction number to delete: "))

        if 1 <= number <= len(transactions):
            transactions.pop(number - 1)
            save_transactions(transactions)
            print("Transaction deleted successfully!")
        else:
            print("Invalid transaction number.")

    except ValueError:
        print("Please enter a valid number.")


def show_balance(transactions):
    total_income = 0
    total_expense = 0

    for item in transactions:
        amount = float(item["amount"])

        if item["type"] == "Income":
            total_income += amount
        elif item["type"] == "Expense":
            total_expense += amount

    balance = total_income - total_expense

    print("\n===== FINANCIAL SUMMARY =====")
    print("Total Income: Rs.", total_income)
    print("Total Expense: Rs.", total_expense)
    print("Available Balance: Rs.", balance)


def main():
    transactions = load_transactions()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Income / Expense")
        print("2. View Transactions")
        print("3. Delete Transaction")
        print("4. Financial Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction(transactions)
            save_transactions(transactions)

        elif choice == "2":
            view_transactions(transactions)

        elif choice == "3":
            delete_transaction(transactions)

        elif choice == "4":
            show_balance(transactions)

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
