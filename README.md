# Personal Expense Tracker

A simple command-line program for tracking personal expenses. Add purchases, review spending totals, see a category breakdown, and search your entries.

## Requirements

- Python 3

The program uses only Python's standard library; no packages need to be installed.

## Run the program

Open a terminal in the project folder and run:

```bash
python main.py
```

If your system uses `python3` to launch Python, run:

```bash
python3 main.py
```

## Features

- Record an amount, category, description, and the current date for each expense.
- View all expenses and the total amount spent.
- Summarize total spending by category, including each category's percentage of spending.
- Search expenses by category or by a keyword in the description.
- Validate expense amounts and category selections.

Available categories are **Food**, **Transport**, **School**, **Entertainment**, and **Other**.

## Usage

Choose an option from the menu:

1. Add an expense.
2. View all recorded expenses.
3. Show the spending summary.
4. Search by category or description keyword.
5. Exit.

Enter a positive amount when adding an expense, select a category by its number, and provide a non-empty description.

## Data storage

Expenses are kept in memory while the program is running. They are not saved to a file, so entries are cleared when you exit.
