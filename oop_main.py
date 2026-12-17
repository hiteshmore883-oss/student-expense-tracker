# import csv
# import datetime
# class Expense:
#   def __init__(self,date,category,amount):
#     self.date = date
#     self.category = category
#     self.amount = amount

# expense1 = Expense("2026-12-15","shopping",2500)
# expense2 = Expense("2026-12-18","food",3200)

# class ExpenseTracker:
#   def __init__(self):
#     self.expenses = []
#   def addexpense(self,expense):
#     self.expenses.append(expense)

#     with open("expense.csv", "a" , newline="") as file:
#       writer = csv.writer(file)
#       writer.writerow([expense.date,expense.category,expense.amount]
#                       )
#   def view_expense(self):
#     for expense in self.expenses:
#       print("Date:",expense.date)
#       print("Category:",expense.category)
#       print("Amount:",expense.amount)
#   def total_spending(self):
#     total = 0
#     for expense in self.expenses:
#       total += expense.amount
      
#     print("Total: ",total)

#   def load_expenses(self):
#     self.expenses = []

#     with open ("expense.csv", "r") as file:
#       reader = csv.reader(file)

#       for row in reader:
#         expense = Expense(row[0], row[1], float(row[2]))
#         self.expenses.append(expense)
#   def add_new_expense(self):
#     category = input("Enter category: ")
#     today = datetime.date.today()

#     try:
#         amount = float(input("Enter the amount: "))

#         if amount <= 0:
#             print("Enter a valid amount")
#             return

#         expense = Expense(today, category, amount)
#         self.addexpense(expense)

#         print("Expense saved successfully!")

#     except ValueError:
#         print("Enter a valid number")


    


# tracker = ExpenseTracker()
# tracker.load_expenses()
# while True:
#   print("\n========== Student Expense Tracker ===========")
#   print("1. Add Expense: ")
#   print("2. View Expense: ")
#   print("3. View Total Spending: ")
#   print("4. Exit: ")

#   choice = input("Enter your choice: ")
#   if choice == "1":
#     tracker.add_new_expense()
#   elif choice == "2":
#     tracker.view_expense()
#   elif choice == "3":
#     tracker.total_spending()
#   elif choice == "4":
#     print("Thank you for using Student Expense Tracker!!")
#     break
#   else:
#     print("invalid choice! Try again.")

class BankAccount:
  def __init__(self,owner,balance):
    self.owner = owner
    self.__balance = balance
  def get_balance(self):
    return self.__balance
  def deposit(self,amount):
    if amount > 0:
      self.__balance += amount
      print("Deposit successfully!!")
    else:
      print("Invalid deposit amount")

account = BankAccount("Alex", 1500)

print(account.get_balance())
account.deposit(2000)
print(account.get_balance())