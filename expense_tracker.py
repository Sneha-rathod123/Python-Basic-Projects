# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================

# List to store all expenses
expenses = []

# Take monthly budget from user
budget = float(input("Enter Monthly Budget (Rs.): "))


# ------------------------------------------
# Function to add expense
# ------------------------------------------
def add_expense():

    # Take expense details
    description = input("Enter Description : ")
    category = input(
        "Enter Category (Food/Travel/Bills/Entertainment/Other) : "
    )

    # Validate amount
    try:
        amount = float(input("Enter Amount : Rs. "))

        if amount <= 0:
            print("Amount must be positive.")
            return

    except ValueError:
        print("Invalid Amount!")
        return

    # Take date
    date = input("Enter Date (DD-MM-YYYY) : ")

    # Create dictionary
    expense = {
        "description": description,
        "category": category,
        "amount": amount,
        "date": date
    }

    # Add dictionary to list
    expenses.append(expense)

    print("Expense Added Successfully!")


# ------------------------------------------
# Function to display all expenses
# ------------------------------------------
def view_expenses():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print("\n========= ALL EXPENSES =========")

    for i, e in enumerate(expenses, start=1):
        print(
            i,
            "|",
            e["description"],
            "|",
            e["category"],
            "| Rs.",
            e["amount"],
            "|",
            e["date"]
        )


# ------------------------------------------
# Function to display category summary
# ------------------------------------------
def category_summary():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    summary = {}

    for e in expenses:

        category = e["category"]

        if category in summary:
            summary[category] += e["amount"]
        else:
            summary[category] = e["amount"]

    print("\n====== CATEGORY SUMMARY ======")

    for category, amount in summary.items():
        print(category, ": Rs.", amount)


# ------------------------------------------
# Function to find top spending category
# ------------------------------------------
def get_top_category():

    if len(expenses) == 0:
        return "None"

    summary = {}

    for e in expenses:

        category = e["category"]

        if category in summary:
            summary[category] += e["amount"]
        else:
            summary[category] = e["amount"]

    top = max(summary, key=summary.get)

    return f"{top} (Rs. {summary[top]})"


# ------------------------------------------
# Function to show budget report
# ------------------------------------------
def budget_report():

    total = 0

    for e in expenses:
        total += e["amount"]

    remaining = budget - total

    if budget > 0:
        percent = (total / budget) * 100
    else:
        percent = 0

    print("\n========= BUDGET REPORT =========")
    print(f"Total Spent : Rs. {total:.2f}")
    print(f"Budget Limit : Rs. {budget:.2f}")
    print(f"Remaining : Rs. {remaining:.2f}")
    print(f"Used : {percent:.2f}%")

    if percent >= 100:
        print("WARNING: Budget Exceeded!")

    elif percent >= 80:
        print(
            f"WARNING: You have used {percent:.0f}% of your budget!"
        )

    print("Top Category :", get_top_category())


# ------------------------------------------
# Function to filter by category
# ------------------------------------------
def filter_category():

    category = input("Enter category : ")

    found = False

    for e in expenses:

        if e["category"].lower() == category.lower():

            print(
                e["description"],
                "| Rs.",
                e["amount"],
                "|",
                e["date"]
            )

            found = True

    if not found:
        print("No expenses found.")


# ------------------------------------------
# Function to find most expensive expense
# ------------------------------------------
def most_expensive():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    highest = max(
        expenses,
        key=lambda x: x["amount"]
    )

    print("\nMost Expensive Expense")
    print("Description :", highest["description"])
    print("Category :", highest["category"])
    print("Amount : Rs.", highest["amount"])
    print("Date :", highest["date"])


# ------------------------------------------
# Function to calculate average daily spending
# ------------------------------------------
def average_daily():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    total = 0
    dates = set()

    for e in expenses:
        total += e["amount"]
        dates.add(e["date"])

    average = total / len(dates)

    print(
        "Average Daily Spending : Rs.",
        round(average, 2)
    )


# ------------------------------------------
# Function to save expenses in text file
# ------------------------------------------
def save_file():

    file = open("expenses.txt", "w")

    for e in expenses:

        file.write(
            f"{e['description']} | "
            f"{e['category']} | "
            f"Rs.{e['amount']} | "
            f"{e['date']}\n"
        )

    file.close()


# ==========================================
# MAIN PROGRAM
# ==========================================

while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print(f"Monthly Budget : Rs. {budget:.2f}")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Budget Report")
    print("5. Filter by Category")
    print("6. Most Expensive Expense")
    print("7. Average Daily Spending")
    print("8. Exit")

    choice = input("Enter Choice : ")

    # Add Expense
    if choice == "1":
        add_expense()

    # View Expenses
    elif choice == "2":
        view_expenses()

    # Category Summary
    elif choice == "3":
        category_summary()

    # Budget Report
    elif choice == "4":
        budget_report()

    # Filter by Category
    elif choice == "5":
        filter_category()

    # Most Expensive Expense
    elif choice == "6":
        most_expensive()

    # Average Daily Spending
    elif choice == "7":
        average_daily()

    # Exit
    elif choice == "8":
        save_file()
        print("Expenses saved to expenses.txt")
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")