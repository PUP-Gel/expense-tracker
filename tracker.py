# Expense-Tracker - Installment 6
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
    print("Made by: Stephen Nigel A. Cabaluna  |  Installment 6")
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


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")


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
        print(f"  {number}. {item} ({category}):\t${amount}")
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
    print(f"  Subtotal:\t\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t\t${tax}")
    print(f"  Grand total:\t\t${total}")

    if total > budget:
        over_amount = total - budget
        print(f"  Over budget by ${over_amount}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Set up the tracker and run the menu until the user exits."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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
