expenses = []
print("=====Welcome to your expense tracker=====")

while True:
    print("=====Menu=====")
    print("1. Add your expenses")
    print("2. View all expenses ")
    print("3. Show Total Expense")
    print("4. Filter by category")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter date: ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))

        exp = {"date" : date,"category" : category,"amount" : amount}
        expenses.append(exp)

        print("Expense Added.")

    elif choice == "2":
        if len(expenses) == 0:
            print("No Expense Added")
        else:
            print("Your expenses are as follows:")

            count = 1
            for x in expenses:
                print(f"{count} --- {x['date']},{x['category']},{x['amount']}")
                count = count + 1

    elif choice == "3":
        total = 0
        for x in expenses:
            total = total + x["amount"]

        print("Total Amount: " + str(total))

    elif choice == "4":
        if len(expenses) == 0:
            print("No Expense Added")
        else:
            filter_category = input("Enter category to filter by:")

            found = False
            count = 1
            for x in expenses:
                if x["category"].lower() == filter_category.lower():
                    print(f"{count} --- {x['date']},{x['category']},{x['amount']}")
                    count = count + 1
                    found = True

            if not found:
                print("No expenses found in this category.")           

    elif choice == "5":
        print("Exiting Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid Choice. Please try again.")
