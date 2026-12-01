
from datetime import date

import datasafe


expenses = []

CATEGORIES = ["Food", "Transport", "School", "Entertainment", "Other"]


def get_valid_amount():
    """Keep asking until the user enters a number greater than zero."""
    while True:
        text = input("Amount ($): ").strip()
        try:
            amount = float(text)
        except ValueError:
            print("Invalid input. Please enter a number (e.g. 3.50).")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
        else:
            return round(amount, 2)


def choose_category():
    """Show the category list and return the one the user picks."""
    print("Categories:")
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")
    while True:
        choice = input("Choose a category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print(f"Invalid choice. Enter a number from 1 to {len(CATEGORIES)}.")


def print_expense(number, expense):
    """Print one expense on a single line."""
    print(f"{number:>3}. {expense['date']} | {expense['category']:<13} | "
          f"${expense['amount']:>8.2f} | {expense['description']}")


def add_expense():
    """Ask for amount, category, and description, then save the expense."""
    print("\n--- Add Expense ---")
    amount = get_valid_amount()
    category = choose_category()

    description = input("Description: ").strip()
    while description == "":
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today()),
    }
    expenses.append(expense)
    print("Expense saved!")


def view_expenses():
    """Print every recorded expense and the overall total."""
    print("\n--- All Expenses ---")
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    total = 0
    for number, expense in enumerate(expenses, start=1):
        print_expense(number, expense)
        total += expense["amount"]
    print(f"\nTotal spent: ${total:.2f}")


def summarize_spending():
    """Show total spending, spending per category, and the top category."""
    print("\n--- Spending Summary ---")
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    # Dictionary that adds up the amount for each category
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    grand_total = sum(totals.values())
    for category, amount in totals.items():
        percent = amount / grand_total * 100
        print(f"{category:<13} ${amount:>8.2f}  ({percent:.1f}%)")

    top_category = max(totals, key=totals.get)
    print(f"\nTotal spent: ${grand_total:.2f}")
    print(f"Number of expenses: {len(expenses)}")
    print(f"Biggest spending category: {top_category}")


def search_expenses():
    """Search expenses by category or by a keyword in the description."""
    print("\n--- Search Expenses ---")
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    print("1. Search by category")
    print("2. Search by keyword")
    choice = input("Choose search type: ").strip()

    results = []
    if choice == "1":
        category = choose_category()
        for expense in expenses:
            if expense["category"] == category:
                results.append(expense)
    elif choice == "2":
        keyword = input("Enter keyword: ").strip().lower()
        if keyword == "":
            print("Keyword cannot be empty.")
            return
        for expense in expenses:
            if keyword in expense["description"].lower():
                results.append(expense)
    else:
        print("Invalid choice.")
        return

    if len(results) == 0:
        print("No matching expenses found.")
    else:
        print(f"\nFound {len(results)} matching expense(s):")
        for number, expense in enumerate(results, start=1):
            print_expense(number, expense)
        print(f"Subtotal: ${sum(e['amount'] for e in results):.2f}")


def show_menu(username):
    """Print the main menu."""
    print(f"\n===== Personal Expense Tracker ({username}) =====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Summarize spending")
    print("4. Search expenses")
    print("5. Save and exit")


def main():
    """Log in, load saved expenses, then run the menu loop until Exit."""
    username = datasafe.auth_menu()
    if username is None:
        print("Goodbye!")
        return

    # Load this user's past expenses into the shared list
    expenses.extend(datasafe.load_expenses(username))
    print(f"Loaded {len(expenses)} saved expense(s).")

    while True:
        show_menu(username)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
            datasafe.save_expenses(username, expenses)  # save right away
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summarize_spending()
        elif choice == "4":
            search_expenses()
        elif choice == "5":
            datasafe.save_expenses(username, expenses)
            print("Saved. Goodbye! Keep tracking your spending.")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
