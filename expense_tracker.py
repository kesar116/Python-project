
import csv
import os
from datetime import datetime

FILE_NAME = "transactions.csv"


def setup_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount", "Note"])


def add_transaction(transaction_type):
    print(f"\n--- Add {transaction_type.title()} ---")

    try:
        amount = float(input("Enter amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    category = input("Enter category: ")
    note = input("Enter note: ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            date,
            transaction_type,
            category,
            amount,
            note
        ])

    print("Transaction added successfully!")


def get_transactions():
    setup_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def view_summary():
    transactions = get_transactions()

    income = 0
    expense = 0

    for item in transactions:
        amount = float(item["Amount"])

        if item["Type"] == "income":
            income += amount
        else:
            expense += amount

    balance = income - expense

    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Income   : ₹{income:.2f}")
    print(f"Total Expense  : ₹{expense:.2f}")
    print(f"Remaining Balance: ₹{balance:.2f}")
    print("=======================================")


def view_history():
    transactions = get_transactions()

    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions found.")
        return

    for item in transactions:
        print("----------------------------------------")
        print("Date     :", item["Date"])
        print("Type     :", item["Type"])
        print("Category :", item["Category"])
        print("Amount   : ₹", item["Amount"])
        print("Note     :", item["Note"])


def category_report():
    transactions = get_transactions()
    categories = {}

    for item in transactions:
        if item["Type"] == "expense":
            category = item["Category"]
            amount = float(item["Amount"])

            categories[category] = (
                categories.get(category, 0) + amount
            )

    print("\n======= CATEGORY WISE EXPENSES =======")

    if not categories:
        print("No expenses available.")
        return

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")


def monthly_report():
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    transactions = get_transactions()

    income = 0
    expense = 0

    for item in transactions:
        if item["Date"].startswith(month):
            amount = float(item["Amount"])

            if item["Type"] == "income":
                income += amount
            else:
                expense += amount

    print(f"\n======= REPORT FOR {month} =======")
    print(f"Income  : ₹{income:.2f}")
    print(f"Expense : ₹{expense:.2f}")
    print(f"Balance : ₹{income-expense:.2f}")


def main():

    setup_file()

    while True:

        print("\n================================")
        print("       EXPENSE TRACKER")
        print("================================")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Financial Summary")
        print("4. View Transaction History")
        print("5. Category Wise Report")
        print("6. Monthly Report")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction("income")

        elif choice == "2":
            add_transaction("expense")

        elif choice == "3":
            view_summary()

        elif choice == "4":
            view_history()

        elif choice == "5":
            category_report()

        elif choice == "6":
            monthly_report()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
