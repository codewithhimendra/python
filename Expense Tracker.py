import csv
import os

# Global file to store expenses
EXPENSE_FILE = "expenses.csv"

# Check if the file exists, if not create it with headers
if not os.path.exists(EXPENSE_FILE):
    with open(EXPENSE_FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])

# Function to add an expense
def add_expense():
    date = input("Enter the date (YYYY-MM-DD): ")
    category = input("Enter the category (e.g., Food, Transport, Rent, etc.): ")
    description = input("Enter a description of the expense: ")
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid amount! Please enter a valid number.")
        return

    with open(EXPENSE_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print(f"Expense added: {date}, {category}, {description}, {amount}")

# Function to view all expenses
def view_expenses():
    if not os.path.exists(EXPENSE_FILE):
        print("No expenses found!")
        return

    with open(EXPENSE_FILE, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header
        print("\nAll Expenses:")
        print(f"{'Date':<12} {'Category':<15} {'Description':<30} {'Amount':<10}")
        print("-" * 70)
        for row in reader:
            print(f"{row[0]:<12} {row[1]:<15} {row[2]:<30} {row[3]:<10}")
        print("-" * 70)

# Function to calculate total expenses
def calculate_total():
    if not os.path.exists(EXPENSE_FILE):
        print("No expenses found!")
        return

    total = 0
    with open(EXPENSE_FILE, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header
        for row in reader:
            total += float(row[3])

    print(f"Total expenses: {total}")

# Function to view expenses by category
def view_by_category():
    if not os.path.exists(EXPENSE_FILE):
        print("No expenses found!")
        return

    category = input("Enter the category to view expenses: ").strip().lower()
    found = False
    total = 0

    with open(EXPENSE_FILE, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header
        print(f"\nExpenses for category: {category.capitalize()}")
        print(f"{'Date':<12} {'Description':<30} {'Amount':<10}")
        print("-" * 50)
        for row in reader:
            if row[1].strip().lower() == category:
                found = True
                total += float(row[3])
                print(f"{row[0]:<12} {row[2]:<30} {row[3]:<10}")
        print("-" * 50)

    if found:
        print(f"Total for {category.capitalize()}: {total}")
    else:
        print(f"No expenses found for category: {category.capitalize()}")

# Main menu
def main():
    while True:
        print("\nExpense Tracker Menu")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. Calculate total expenses")
        print("4. View expenses by category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            calculate_total()
        elif choice == '4':
            view_by_category()
        elif choice == '5':
            print("Exiting the expense tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please choose a valid option.")

# Run the Expense Tracker
if __name__ == "__main__":
    main()
