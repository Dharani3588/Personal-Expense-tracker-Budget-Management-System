class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category

    def display(self):
        print(self.name, self.amount, self.category)


class MonthlyExpense(Expense):
    def display(self):
        print("Name:", self.name,
              "Amount:", self.amount,
              "Category:", self.category)

class BudgetError(Exception):
    pass

def add_expense():
    try:
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        assert amount > 0, "Amount must be positive"

        expense = MonthlyExpense(name, amount, category)

        with open("expense.txt","a") as file:
            file.write(f"{name},{amount},{category}\n")

        print("Expense added Successfully!")

    except ValueError:
        print("Please enter a valid amount.")
    except AssertionError as e:
        print(e)


def view_expenses():
    try:
        with open("expense.txt","r") as file:
            records = file.readlines()

            if not records:
                print("NO expenses found.")
                return

            for record in records:
                print(record.strip())

    except FileNotFoundError:
        print("No expense records found.")


def calculate_total():
    try:
        with open("expense.txt","r") as file:
            records = file.readlines()

            amounts = list(map(lambda x: float(x.split(",")[1]),records))
            total = sum(amounts)

            return total

    except FileNotFoundError:
        return 0
    except (ValueError, IndexError):
        print("Invalid expense record.")
        return 0


def check_budget(budget):
    total = calculate_total()

    try:
        if total > budget:
            raise BudgetError("Monthly budget exceeded!")

        print("Remaining Budget:",budget - total)

    except BudgetError as e:
        print(e)


def financial_report(budget):
    total = calculate_total()

    print("Monthly Budget: ",budget)
    print("Total Expense: ",total)
    print("Remaining Amount: ",budget - total)

    if total > budget:
        print("Status: Budget Exceeded")
    else:
        print("Status: Within Budget")