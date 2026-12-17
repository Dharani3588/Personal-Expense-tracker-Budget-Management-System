from expense import (
    add_expense,
    view_expenses,
    calculate_total,
    check_budget,
    financial_report
)

budget = 0

while True:
    print("1. Set Monthly Budget")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. calculate Total")
    print("5. Check Budget")
    print("6. Financial Report")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            budget = float(input("Enter monthly budget: "))

            if budget <=0:
                print("Enter a valid budget.")
                continue

            print("Budget set successfully!")

        elif choice == 2:
            add_expense()

        elif choice == 3:
            view_expenses()

        elif choice == 4:
            print("Total Expense: ",calculate_total())

        elif choice == 5:
            if budget == 0:
                print("Please set your budget first.")
            else:
                check_budget(budget)

        elif choice == 6:
            if budget == 0:
                print("Please set your budget first.")
            else:
                financial_report(budget)

        elif choice == 7:
            print("Thank you for using Expense tracker!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a vaild number.")