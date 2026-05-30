expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expense = {
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nExpenses:")
            for expense in expenses:
                print(
                    f"Category: {expense['category']} | Amount: ₹{expense['amount']}"
                )

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")