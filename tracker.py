# Expense-Tracker - Installment 7
# Author: Stephen Nigel A. Cabaluna
# A personal expense tracker


def print_banner():
    """Print the tracker banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Print the four menu options."""
    print()
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Stephen Nigel A. Cabaluna  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the message for the size of an expense."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def read_input(prompt):
    """Repeat the prompt if the user presses Ctrl+C."""
    while True:
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print()


def ask_number(prompt):
    """Ask until the user enters a number and return it as a float."""
    while True:
        try:
            return float(read_input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read saved expenses or return an empty list if the file is missing."""
    expenses = []
    try:
        with open("expenses.csv", "r", encoding="utf-8") as file:
            for line in file:
                if line.strip() == "":
                    continue
                fields = line.strip().split(",")
                if len(fields) < 3:
                    continue
                item = fields[0]
                try:
                    amount = float(fields[1])
                except ValueError:
                    continue
                category = ",".join(fields[2:])
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Write the full expense list to the file."""
    with open("expenses.csv", "w", encoding="utf-8") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = read_input("Item? ").replace(",", "")
    amount = ask_number("Amount? ")
    category = read_input("Category? ").lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Print each expense with its number and category."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        item = expense["item"]
        amount = expense["amount"]
        category = expense["category"]
        print(f"  {number}. {item} ({category}):\t${amount:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the totals and show how much of the budget is left."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t\t{count}")
    print(f"  Subtotal:\t\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t\t${tax:.2f}")
    print(f"  Grand total:\t\t${total:.2f}")

    if total > budget:
        over_amount = total - budget
        print(f"  Over budget by ${over_amount:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Set up the tracker and run the menu until the user exits."""
    print_banner()
    expenses = load_expenses()
    name = read_input("What's your name? ").title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = read_input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
