import json
import os

# The file that stores the expenses
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


# The function which loading the 'expenses.json' file and return json file content as LIST (List of dictionaries)
def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)


# The function which saveing list of dictionaries in 'expenses.json' file
def save(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)


# The function at which checks the entered No.
def read_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                return amount
        except ValueError:
            pass
        print("Please enter a positive number.")


# The function at which checks the entered text
def read_text(label):
    while True:
        text = input(label).strip()
        if text:
            return text
        print("This field can't be empty.")


# Find Expenses by ID
def find_expense(expenses):
    try:
        expense_id = int(input("Expense ID: "))
    except ValueError:
        print("ID must be a number.")
        return None
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    print("Expense not found.")
    return None


# Adding new Expense
def add_expense(expenses):
    new_id = max((e["id"] for e in expenses), default=0) + 1
    expenses.append(
        {
            "id": new_id,
            "amount": read_amount(),
            "category": read_text("Category: "),
            "description": read_text("Description: "),
        }
    )
    save(expenses)
    print(f"Added expense #{new_id}")


# Viewing Expense
def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for e in expenses:
        print(f"{e['id']} | {e['amount']} | {e['category']} | {e['description']}")


# Updating Expense
def update_expense(expenses):
    expense = find_expense(expenses)
    if expense:
        expense["amount"] = read_amount()
        expense["category"] = read_text("Category: ")
        expense["description"] = read_text("Description: ")
        save(expenses)
        print("Updated.")


# Deleting Expense
def delete_expense(expenses):
    expense = find_expense(expenses)
    if expense:
        expenses.remove(expense)
        save(expenses)
        print("Deleted.")


# Displays total quantity of amounts
def view_total(expenses):
    print(f"Total: {sum(e['amount'] for e in expenses)}")


def main():
    expenses = load()
    actions = {
        "1": add_expense,
        "2": view_expenses,
        "3": update_expense,
        "4": delete_expense,
        "5": view_total,
    }

    print(
        "\n                Hello CATian <3          \n\n------Welcome to my Expense Tracker App------\n"
    )
    while True:
        print(
            "--------------------------------------------------------\n1) Add  2) View  3) Update  4) Delete  5) Total  0) Exit"
        )
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice in actions:
            actions[choice](expenses)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
