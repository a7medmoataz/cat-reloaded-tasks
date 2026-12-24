# Expense Tracker CLI

This is a simple expense tracker app, it run in the terminal and I wrote it with Python.

## Why Python?
I used Python because I did not study Node.js yet, and Python is the language I know good.
I am excited to learn Node.js and backend, and I hope to learn it with the team.

## Features
- Add new expense (amount, category and description)
- View all expenses
- Update expense by ID
- Delete expense by ID
- Show the total of all expenses

## How to run
    python main.py
Then choose number from the menu, and 0 for exit.

## How the code work
- `load` and `save`: for read and write the expenses in `expenses.json` file.
- `read_amount` and `read_text`: take input from user and check it is not wrong.
- `find_expense`: search for expense by the ID.
- `add_expense`, `view_expenses`, `update_expense`, `delete_expense`, `view_total`: each function do one feature.
- `main`: show the menu and call the function that user choose.

The data is saved after every add, update or delete, so it not lost when you close the app.