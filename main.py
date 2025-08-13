import csv
import os
from datetime import datetime

FILE = "expenses.csv"

# Agar expenses.csv file nahi hai, to bana do with header
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Type", "Category", "Amount", "Description"])

def choose_type():
    while True:
        print("1. Income")
        print("2. Expense")
        choice = input("Enter choice 1 or 2: ")
        if choice == "1":
            return "Income"
        elif choice == "2":
            return "Expense"
        else:
            print("Invalid choice, please choose 1 or 2")

def add_record():
    date = datetime.now().strftime("%Y-%m-%d")  # Correct date format
    type_ = choose_type()
    category = input("Enter category (e.g. Food, Salary): ")

    while True:
        try:
            amount = float(input("Enter amount (numbers only): "))
            break
        except ValueError:
            print("Please enter a valid number")

    description = input("Enter description: ")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, type_, category, amount, description])

    print("Record added successfully!")

def show_balance():
    income = 0
    expense = 0
    with open(FILE, newline='') as f:
        reader = csv.DictReader(f)
        print("CSV Headers:", reader.fieldnames)
        for row in reader:
            print("Row read:", row)
            try:
                type_ = row["Type"]
                amount = float(row["Amount"])
            except Exception as e:
                print("Error reading row:", e)
                continue
            if type_ == "Income":
                income += amount
            elif type_ == "Expense":
                expense += amount

    print(f"\nTotal Income: ₹{income}")
    print(f"Total Expense: ₹{expense}")
    print(f"Remaining Balance: ₹{income - expense}")


def main():
    while True:
        print("\n=== Smart Expense Tracker ===")
        print("1. Add Record")
        print("2. Show Balance")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            show_balance()
        elif choice == "3":
            print("Exiting program... Bye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
