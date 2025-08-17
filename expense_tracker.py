import os
from datetime import datetime

FILE_NAME = "expenses.txt"

def add_expense(amount, category, date=None):
    if date is None:
        date = datetime.today().strftime('%Y-%m-%d')
    with open(FILE_NAME, "a") as f:
        f.write(f"{date},{category},{amount}\n")
    print("✅ Expense added successfully!")

def view_summary():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No expenses found!")
        return
    expenses = {}
    with open(FILE_NAME, "r") as f:
        for line in f:
            date, category, amount = line.strip().split(",")
            amount = float(amount)
            expenses[category] = expenses.get(category, 0) + amount
    print("\n--- Expense Summary ---")
    for category, total in expenses.items():
        print(f"{category}: {total} ₹")

def main():
    while True:
        print("\n📌 Personal Expense Tracker")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category (Food/Travel/Bills/Other): ")
            add_expense(amount, category)
        elif choice == "2":
            view_summary()
        elif choice == "3":
            print("Exiting... Bye 👋")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
