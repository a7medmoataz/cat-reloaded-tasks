# Expense Tracker CLI

A simple expense tracker that runs in the terminal. I wrote it in Python.

## Why Python?
I used Python because I have not studied Node.js yet, and Python is the language I know well. I am excited to learn Node.js and backend, and I hope to learn it with the team.

## Features
- Add a new expense (amount, category and description)
- View all expenses
- Update an expense by ID
- Delete an expense by ID
- Show the total of all expenses

## How to run
python main.py

Then choose a number from the menu, and 0 to exit.

## Screenshots
In the same folder: Add & View.png, Calculate Total.png, Update & Delete.png

## How the code works
- load and save: read and write the expenses in expenses.json.
- read_amount and read_text: take input from the user and check it is valid.
- find_expense: search for an expense by its ID.
- add_expense, view_expenses, update_expense, delete_expense, view_total: each function does one feature.
- main: shows the menu and calls the function the user chooses.

The data is saved after every add, update or delete, so it is not lost when you close the app.