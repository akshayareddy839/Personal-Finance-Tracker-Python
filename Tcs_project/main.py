
from abc import ABC, abstractmethod
from datetime import date

#-------------------------TRANSACTION (ABSTRACTION)--------------------------------
class Transaction(ABC):
    def __init__(self,amount,category,trans_date=None):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.amount=amount
        self.category=category
        self.date= trans_date if trans_date else date.today()

    @abstractmethod
    def apply(self, summary):
        pass
#----------------------Derived Class: Income------------------------------------

class Income(Transaction):
    def apply(self, account):
        account._apply_income(self.amount)

#-----------------------Derived Class: Expense------------------------------------
class Expense(Transaction):
    def apply(self, account):
        account._apply_expense(self.amount)

#-----------------------Account Class---------------------------------------------
class Account:
    def __init__(self):
        self.__balance = 0
        self.__transactions = []

    #private method
    def __update_balance(self,amount):
        self.__balance += amount
    #protected helpers
    def _apply_income(self, amount):
        self.__update_balance(amount)

    def _apply_expense(self, amount):
        self.__update_balance(-amount)

    #Public methods
    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Invalid Transaction type")

        self.__transactions.append(transaction)
        transaction.apply(self)

    def get_balance(self):
        return self.__balance

    def get_transactions(self):
        return self.__transactions
#------------------------Abstract Report----------------------------------
class Report(ABC):
    @abstractmethod
    def generate_report(self,account):
        pass
#------------------------Report Generator--------------------------------
class ReportGenerator(Report):
   def generate_report(self,account):
        income = sum(
           t.amount for t in account.get_transactions()
           if isinstance(t , Income)
        )
        expense = sum(
            t.amount for t in account.get_transactions()
            if isinstance(t, Expense)
        )
        print("\n------------REPORT-----------")
        print(f"Total Income :{income}")
        print(f"Total Expense:{expense}")
        print(f"Net Balance  :{account.get_balance()}")
        print("----------------------")

#------------------------CLI MENU-------------------------------------
def display_menu():
    print("\n----------Personal Finance Tracker--------")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Report")
    print("4. Exit")

#--------------------------MAIN------------------------------------------
def main():
    account = Account()
    report = ReportGenerator()


    while True:
        display_menu()
        choice = (input("Enter Your Choice: "))
        try:
            if choice == "1":
                income_amount = float(input("Enter income amount: "))
                income_category = input("Enter income category: ")
                account.add_transaction(Income(income_amount,income_category))
                print("✅ Income added successfully\n")

            elif choice == "2":
                expense_amount = float(input("Enter expense amount: "))
                expense_category = input("Enter expense category: ")
                account.add_transaction(Expense(expense_amount, expense_category))
                print("✅ Expense added successfully.")

            elif choice == "3":
                report.generate_report(account)

            elif choice == "4":
                print("👋 exiting application.Thank you!")
                break

            else:
                print("❌Invalid choice.Try Again.\n")
        except ValueError as e:
            print(f" ⚠ Error: {e}\n")

#--------------------------------Run Program----------------------------
if __name__ == "__main__":
    main()





