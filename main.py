# main.py
from db import connect
from tracker import add_income, add_expense
from report import monthly_summary, pie_chart

connect()   # Ensure DB exists before starting

def menu():
    print("\n=== Expense Tracker ===")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Monthly Summary")
    print("4. Show Expense Pie Chart")
    print("5. Exit")

while True:
    menu()
    choice = input("Select an option: ")

    if choice == "1":
        amount = float(input("Amount: "))
        date = input("Date (DD/MM/YYYY): ")
        note = input("Note: ")
        add_income(amount, date, note)
        print("Income added.")

    elif choice == "2":
        amount = float(input("Amount: "))
        category = input("Category (Food, Travel, Bills, etc.): ")
        date = input("Date (DD/MM/YYYY): ")
        note = input("Note: ")
        add_expense(amount, category, date, note)
        print("Expense added.")

    elif choice == "3":
        month = int(input("Enter month (1-12): "))
        year = input("Enter year (YYYY): ")
        summary = monthly_summary(month, year)
        print("\n---- Monthly Summary ----")
        print(f"Total Income  : ₹{summary['total_income']}")
        print(f"Total Expense : ₹{summary['total_expense']}")
        print(f"Balance       : ₹{summary['balance']}")

    elif choice == "4":
        month = int(input("Enter month (1-12): "))
        year = input("Enter year (YYYY): ")
        pie_chart(month, year)

    elif choice == "5":
        print("Exiting…")
        break

    else:
        print("Invalid choice, try again.")
