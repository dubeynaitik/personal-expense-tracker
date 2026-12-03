
# PERSONAL EXPENSE TRACKER
# This program is used to manage daily expenses.

import json


# All expenses will be stored in this list.
expenses = []


# --------------------------------
# LOAD SAVED EXPENSES
# --------------------------------

# Read previously saved expenses from the file.
def load_expenses():

    global expenses

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        expenses = []

    except json.JSONDecodeError:
        expenses = []


# --------------------------------
# SAVE EXPENSES
# --------------------------------

# Save all expenses in a JSON file.
def save_expenses():

    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# --------------------------------
# 1. ADD NEW EXPENSE
# --------------------------------

def add_expense():

    print("\n----- ADD EXPENSE -----")

    # Take category from the user.
    while True:
        category = input("Enter expense category: ").strip().capitalize()

        if category == "":
            print("Category cannot be empty.")

        else:
            break

    # Take amount and check whether it is valid.
    while True:
        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")

            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    # Take expense description.
    while True:
        description = input("Enter expense description: ").strip().capitalize()

        if description == "":
            print("Description cannot be empty.")

        else:
            break

    # Store all details in a dictionary.
    expense = {
        "category": category,
        "amount": amount,
        "description": description
    }

    # Add the expense to the list.
    expenses.append(expense)

    # Save the updated list in the file.
    save_expenses()

    print("\nExpense added successfully!")


# --------------------------------
# 2. VIEW ALL EXPENSES
# --------------------------------

def view_expenses():

    print("\n----- ALL EXPENSES -----")

    if len(expenses) == 0:
        print("No expenses found.")

    else:
        print("-" * 55)
        print(f"{'Category':<15} {'Amount':<15} {'Description':<20}")
        print("-" * 55)

        # Display every expense one by one.
        for expense in expenses:
            print(f"{expense['category']:<15} "
                  f"{expense['amount']:<15.2f} "
                  f"{expense['description']:<20}")

        print("-" * 55)


# --------------------------------
# 3. CALCULATE TOTAL EXPENSES
# --------------------------------

def total_expenses():

    print("\n----- TOTAL EXPENSES -----")

    if len(expenses) == 0:
        print("No expenses found.")

    else:
        total = 0

        # Add the amount of every expense.
        for expense in expenses:
            total = total + expense["amount"]

        print("Total Expenses: Rs.", round(total, 2))


# --------------------------------
# 4. SEARCH EXPENSE BY CATEGORY
# --------------------------------

def search_expense():

    print("\n----- SEARCH EXPENSE -----")

    category = input("Enter category to search: ").strip().capitalize()

    if category == "":
        print("Please enter a category.")

    else:
        found = False

        # Check every expense in the list.
        for expense in expenses:

            if expense["category"] == category:

                print("\nCategory:", expense["category"])
                print("Amount: Rs.", expense["amount"])
                print("Description:", expense["description"])
                print("-" * 30)

                found = True

        if found == False:
            print("No expense found in this category.")


# --------------------------------
# 5. FIND HIGHEST EXPENSE
# --------------------------------

def highest_expense():

    print("\n----- HIGHEST EXPENSE -----")

    if len(expenses) == 0:
        print("No expenses found.")

    else:
        # Assume the first expense is the highest.
        highest = expenses[0]

        # Compare all expenses.
        for expense in expenses:

            if expense["amount"] > highest["amount"]:
                highest = expense

        print("Category:", highest["category"])
        print("Amount: Rs.", highest["amount"])
        print("Description:", highest["description"])


# --------------------------------
# MAIN PROGRAM
# --------------------------------

# Load old expenses when the program starts.
load_expenses()

# Keep showing the menu until the user exits.
while True:

    print("""
================================
     PERSONAL EXPENSE TRACKER
================================

1. Add Expense
2. View All Expenses
3. Show Total Expenses
4. Search Expense by Category
5. Show Highest Expense
6. Exit

""")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        search_expense()

    elif choice == "5":
        highest_expense()

    elif choice == "6":
        print("\nThank you for using Personal Expense Tracker!")
        break

    else:
        print("\nInvalid choice! Please enter a number from 1 to 6.")
