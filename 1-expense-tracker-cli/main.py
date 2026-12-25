import json
import os

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def load():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def read_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                return amount
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def read_text(label):
    while True:
        text = input(label).strip()
        if text:
            return text
        print("This field can't be empty.")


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


def add_expense(expenses):
    expense_id = max((e["id"] for e in expenses), default=0) + 1

    amount = read_amount()
    category = read_text("Category: ")
    description = read_text("Description: ")

    expense = {
        "id": expense_id,
        "amount": amount,
        "category": category,
        "description": description,
    }

    expenses.append(expense)
    save(expenses)
    print("Expense added successfully.")


def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    for expense in expenses:
        print(
            f"{expense['id']} | {expense['amount']} | "
            f"{expense['category']} | {expense['description']}"
        )


def update_expense(expenses):
    expense = find_expense(expenses)

    if expense is not None:
        expense["amount"] = read_amount()
        expense["category"] = read_text("Category: ")
        expense["description"] = read_text("Description: ")

        save(expenses)
        print("Expense updated successfully.")


def delete_expense(expenses):
    expense = find_expense(expenses)

    if expense is not None:
        expenses.remove(expense)
        save(expenses)
        print("Expense deleted successfully.")


def view_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total: {total}")


def main():
    expenses = load()

    print("\nHello CATian <3")
    print("Welcome to my Expense Tracker App")

    while True:
        print("\n-----------------------------------")
        print("1- Add")
        print("2- View")
        print("3- Update")
        print("4- Delete")
        print("5- Total")
        print("0- Exit")

        choice = input("Choose: ").strip()

        if choice == "0":
            print("With my Pleasure, Ahmed M.\nGoodbye!")
            break
        elif choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            update_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            view_total(expenses)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
