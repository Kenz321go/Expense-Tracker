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

- Sign up and log in with password protection for separate accounts.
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

User credentials and expense records are automatically saved to local JSON files (users.json and expenses_<username>.json) in the project directory, so your entries are saved even after you exit.

## Team Contributions

Panha Phoun: User Authentication — Registration, login flow, and password security.

Ma Sopheamongkul: Data Persistence — JSON file reading, safe writing, and data loading.

Keo Chansonirath: Expense Operations — Adding, viewing, and input validation.

Sorn Leakhena: Analytics & Search — Spending summaries, percentages, and keyword search.

Hong Rothsokeven: CLI Interface & Docs — Main menu navigation, control flow, and documentation.
