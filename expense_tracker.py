
import csv
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses from CSV
def load_expenses():
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Save an expense
def save_expense(row):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Add new expense
def add_expense():
    print("\n--- Add Expense ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Try again.")

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
            else:
                break
        except ValueError:
            print("Enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)
    print("Expense added successfully!")


# Display expenses
def display_expenses(rows):
    if not rows:
        print("No expenses found.")
        return

    print("\nDate        Category     Description       Amount")
    print("-" * 60)

    for row in rows:
        print(
            f"{row['date']:<12}"
            f"{row['category']:<13}"
            f"{row['description']:<19}"
            f"Rs. {float(row['amount']):.2f}"
        )


# View all expenses
def view_expenses():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


# Filter expenses
def filter_expenses():
    rows = load_expenses()

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Choose filter: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            r for r in rows
            if r["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            r for r in rows
            if r["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    display_expenses(filtered)


# Category summary
def show_summary():
    rows = load_expenses()

    if not rows:
        print("No expenses available.")
        return

    totals = {}

    grand_total = 0
    biggest = None

    for row in rows:
        category = row["category"]
        amount = float(row["amount"])

        totals[category] = totals.get(category, 0) + amount
        grand_total += amount

        if biggest is None or amount > float(biggest["amount"]):
            biggest = row

    print("\n--- Category Summary ---")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print(biggest["description"])
    print("Category:", biggest["category"])
    print("Amount: Rs.", biggest["amount"])


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
    