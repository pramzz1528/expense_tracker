import csv
import os

FILENAME = "expenses.csv"

if not os.path.exists(FILENAME):
    with open(FILENAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Amount must be a number.")
        return

    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])
    print("Expense added successfully.\n")

def view_expenses():
    if not os.path.exists(FILENAME):
        print("No expense data found.\n")
        return

    print("\n--- All Expenses ---")
    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print("\t".join(row))
    print()

while True:
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        print("Exiting. Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")