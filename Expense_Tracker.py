from datetime import date

print("\n Expense Tracker ")
print("1.Add Expenses")
print("2.View Expenses")
print("3.Exit")

choice = input("Enter your choice: ")

if choice == "1":

    print("Add Expenses")
    v_date = date.today()
    amount = input("Enter amount: ")
    category = input("Enter category(Food/Drinks/Junkfood): ")
    with open("expenses.txt", "a") as file:
        file.write(f"{v_date}, {amount}, {category}\n")
    print("Expense added successfully!")
elif choice == "2":
    print("View Expenses")
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()
            if not expenses:
                print("No expenses recorded.")
            else:
                for expense in expenses:
                    parts = expense.strip().split(",")
                    if len(parts) != 3:
                        continue
                    v_date, amount, category = parts
                print(f"date: {v_date}, Amount: {amount}, Category: {category}")
    except FileNotFoundError:
        print("No expenses recorded.")

elif choice == "3":
    print("goodbye!")


else:
    print("Invalid choice")