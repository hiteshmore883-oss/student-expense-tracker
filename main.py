
import csv
import datetime


# 1. ADD EXPENSE
def add_expense():
    category = input("Enter category: ")
    today = datetime.date.today()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Enter a valid amount")
            return

        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([today, category, amount])

        print("Expense saved successfully!")

    except ValueError:
        print("Please enter a valid number.")


# 2. VIEW EXPENSES
def view_expenses():
    print("\n********** EXPENSE HISTORY **********")

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 3:
                    print(row[0], "|", row[1], "| ₹", row[2])

                elif len(row) == 2:
                    print("Old record |", row[0], "| ₹", row[1])

    except FileNotFoundError:
        print("No expenses found.")


# 3. TOTAL SPENDING
def total_spending():
    total = 0

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 3:
                    total += float(row[2])

                elif len(row) == 2:
                    total += float(row[1])

        print("Total spending: ₹", total)

    except FileNotFoundError:
        print("No expenses found.")


# 4. CLEAR HISTORY
def clear_history():
    confirm = input(
        "Are you sure you want to delete all expenses? (yes/no): "
    )

    if confirm.lower() == "yes":
        with open("expenses.csv", "w", newline="") as file:
            pass

        print("Expense history cleared successfully!")

    else:
        print("Operation cancelled.")


# 5. MONTHLY REPORT
def monthly_report():
    expenses = {}

    try:
        month = int(input("Enter the month (1-12): "))
        year = int(input("Enter the year: "))

        if month < 1 or month > 12:
            print("Invalid month! Enter between 1 and 12.")
            return

        if year < 2000 or year > datetime.date.today().year:
            print("Invalid year!")
            return

    except ValueError:
        print("Please enter numbers only.")
        return

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 3:
                    expense_date = datetime.datetime.strptime(
                        row[0], "%Y-%m-%d"
                    ).date()

                    category = row[1]
                    amount = float(row[2])

                    if expense_date.month == month and expense_date.year == year:
                        if category in expenses:
                            expenses[category] += amount
                        else:
                            expenses[category] = amount

        if len(expenses) == 0:
            print("No expenses found for this month.")

        else:
            print("\n******** MONTHLY EXPENSE REPORT ********")

            total = 0

            for category, amount in expenses.items():
                print(category, ": ₹", amount)
                total += amount

            print("----------------------------")
            print("Total spending: ₹", total)

    except FileNotFoundError:
        print("No expense history found.")


# 6. DAILY REPORT
def daily_report():
    expenses = {}

    try:
        date_string = input("Enter date (YYYY-MM-DD): ")

        selected_date = datetime.datetime.strptime(
            date_string, "%Y-%m-%d"
        ).date()

    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 3:
                    expense_date = datetime.datetime.strptime(
                        row[0], "%Y-%m-%d"
                    ).date()

                    category = row[1]
                    amount = float(row[2])

                    if expense_date == selected_date:
                        if category in expenses:
                            expenses[category] += amount
                        else:
                            expenses[category] = amount

        if len(expenses) == 0:
            print("No expenses found for this date.")

        else:
            print("\n******** DAILY EXPENSE REPORT ********")
            print("Date:", selected_date)

            total = 0

            for category, amount in expenses.items():
                print(category, ": ₹", amount)
                total += amount

            print("----------------------------")
            print("Total spending: ₹", total)

    except FileNotFoundError:
        print("No expense history found.")


# 7. MAIN MENU
while True:

    print("\n********** STUDENT EXPENSE TRACKER **********")
    print("1. Add expense")
    print("2. View expense")
    print("3. View total spending")
    print("4. Exit")
    print("5. Clear expense history")
    print("6. Monthly expense report")
    print("7. Daily expense report")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        print("Thank you for using the expense tracker!")
        break

    elif choice == "5":
        clear_history()

    elif choice == "6":
        monthly_report()

    elif choice == "7":
        daily_report()

    else:
        print("Invalid choice, choose between 1-7")
