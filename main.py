import csv
expenses = []
def add_expense():

    amount = float(input("Enter expense amount: "))

    category = input("Enter expense category: ")

    date = input("Enter date (YYYY-MM-DD): ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    save_expenses()
    print("Expense added successfully!")
def view_expenses():

    if len(expenses) == 0:
        print("No expenses found!")

    else:
        print("\n===== YOUR EXPENSES =====")

        for i, expense in enumerate(expenses, start=1):

            print("\nExpense Number:", i)
            print("Amount: Rs.", expense["amount"])
            print("Category:", expense["category"])
            print("Date:", expense["date"])
def delete_expense():
    if len(expenses) == 0:
        print("No expenses to delete!")
        return
    view_expenses()
    number = int(input("Enter the expense number to delete: "))
    if 1 <= number <= len(expenses):
        expenses.pop(number - 1)
        save_expenses()
        print("Expense deleted successfully!")
    else:
        print("Invalid expense number!")
def search_expense():
    category = input("Enter category to search: ").lower()
    found = False
    for expense in expenses:
        if expense["category"].lower() == category:
            print("\nAmount: Rs.", expense["amount"])
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            found = True
    if found == False:
        print("No expenses found in this category!")
def total_expenses():
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print("Total Expenses: Rs.", total)
def monthly_report():

    month = input("Enter month (YYYY-MM): ")

    total = 0
    found = False

    for expense in expenses:

        if expense["date"].startswith(month):

            print("\nCategory:", expense["category"])
            print("Amount: Rs.", expense["amount"])
            print("Date:", expense["date"])

            total = total + expense["amount"]
            found = True

    if found:
        print("\nTotal spending for", month, ": Rs.", total)
    else:
        print("No expenses found for this month!")
def save_expenses():

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["amount", "category", "date"]
        )

        writer.writeheader()

        writer.writerows(expenses)

    print("Expenses saved successfully!")
def load_expenses():

    try:
        with open("expenses.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                row["amount"] = float(row["amount"])

                expenses.append(row)

    except FileNotFoundError:
        pass
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expenses")
    print("4. Delete Expense")
    print("5. Search Expense")
    print("6. Monthly Report")
    print("7. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        search_expense()
    elif choice == "6":
        monthly_report()
    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break

    