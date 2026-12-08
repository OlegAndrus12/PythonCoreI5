"""Expense tracker, version 2: the same app as expense_tracker.py, but

- menu options and categories are Enums instead of plain strings,
- expenses is one global list that every function shares, instead of a parameter.

Menu: 1 - Add, 2 - List, 3 - Report, 4 - Delete, 5 - Clear, 6 - Limit, 0 - Exit.
"""

from enum import Enum


class Menu(Enum):
    ADD = "1"
    LIST = "2"
    REPORT = "3"
    DELETE = "4"
    CLEAR = "5"
    LIMIT = "6"
    EXIT = "0"


class Category(Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    HOME = "home"
    FUN = "fun"
    OTHER = "other"


MAX_AMOUNT = 1_000_000  # a typo guard: 1200000 instead of 1200.00

# One list for the whole program. Every function below reads and changes it directly.
expenses = []


def parse_amount(raw):
    """Text -> positive amount. ValueError with a clear message otherwise."""
    try:
        amount = float(raw.strip().replace(",", "."))
    except ValueError:
        # Python's own text "could not convert string to float" is for programmers, not users.
        raise ValueError(f"{raw.strip()!r} is not a number")
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > MAX_AMOUNT:
        raise ValueError(f"amount over {MAX_AMOUNT} UAH, looks like a typo")
    return round(amount, 2)


def read_amount(prompt):
    """Ask until the user types a valid amount."""
    while True:
        try:
            return parse_amount(input(prompt))
        except ValueError as error:
            print(f"  {error}, try again.")


def read_category():
    """Ask until the text matches one of the Category values."""
    names = ", ".join(c.value for c in Category)
    print(f"  Categories: {names}")
    while True:
        try:
            return Category(input("Category: ").strip().lower())  # Category("pets") -> ValueError
        except ValueError:
            print("  Unknown category, try again.")


def add_expense():
    # Optional here: append changes the list, it does not create a new one,
    # so the code works the same without this line (compare with clear_expenses).
    global expenses
    amount = read_amount("Amount, UAH: ")
    category = read_category()
    note = input("Note (optional): ").strip()
    expenses.append({"amount": amount, "category": category, "note": note})
    print(f"Saved: {amount:.2f} UAH, {category.value}")


def show_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    for number, e in enumerate(expenses, start=1):
        note = f" ({e['note']})" if e["note"] else ""
        print(f"{number}. {e['amount']:.2f} UAH, {e['category'].value}{note}")


def delete_expense():
    if not expenses:
        print("No expenses yet.")
        return
    show_expenses()
    try:
        number = int(input("Number to delete: "))
        if number < 1:
            # expenses[-1] is valid Python and would silently delete the LAST expense
            raise IndexError
        removed = expenses.pop(number - 1)  # IndexError if the number is too big
    except ValueError:
        print("  Not a number, nothing deleted.")
    except IndexError:
        print(f"  No expense #{number}, choose 1-{len(expenses)}.")
    else:
        print(f"Deleted: {removed['amount']:.2f} UAH, {removed['category'].value}")


def clear_expenses():
    # "expenses = []" creates a NEW list. Without "global" Python would make a local
    # variable with the same name, and the shared list would stay untouched.
    # (expenses.clear() empties the same list and needs no "global".)
    global expenses
    expenses = []
    print("All expenses deleted.")


def set_max_amount():
    # MAX_AMOUNT = ... is an assignment, so "global" IS required here.
    # Without it Python would create a local MAX_AMOUNT, and parse_amount would keep the old limit.
    # (UPPER_CASE says "constant" by convention only: Python does not stop you from changing it.)
    global MAX_AMOUNT
    print(f"Current limit: {MAX_AMOUNT} UAH")
    try:
        new_limit = int(input("New limit, UAH: "))
        if new_limit <= 0:
            raise ValueError
    except ValueError:
        print("  Limit must be a positive whole number, nothing changed.")
    else:
        MAX_AMOUNT = new_limit
        print(f"Limit set to {MAX_AMOUNT} UAH.")


def totals_by_category():
    totals = {}
    for e in expenses:
        if e["category"] in totals:
            totals[e["category"]] += e["amount"]
        else:
            totals[e["category"]] = e["amount"]
    return totals


def show_report():
    if not expenses:
        print("No expenses yet.")
        return
    total = 0
    biggest = expenses[0]
    for e in expenses:
        total += e["amount"]
        if e["amount"] > biggest["amount"]:
            biggest = e

    print(f"Total: {total:.2f} UAH in {len(expenses)} expenses")
    print(f"Average: {total / len(expenses):.2f} UAH")
    print(f"Biggest: {biggest['amount']:.2f} UAH ({biggest['category'].value})")
    print("By category:")
    for category, amount in totals_by_category().items():
        share = round(amount / total * 100)
        print(f"  {category.value}: {amount:.2f} UAH ({share}%)")


def main():
    try:
        while True:
            # The menu text is built from the Enum, so a new option shows up by itself.
            print()
            print("   ".join(f"{option.value} - {option.name.title()}" for option in Menu))
            choice = input("Choose: ").strip()
            try:
                option = Menu(choice)  # Menu("9") -> ValueError
            except ValueError:
                print(f"Unknown option {choice!r}.")
                continue

            match option:
                case Menu.ADD:
                    add_expense()
                case Menu.LIST:
                    show_expenses()
                case Menu.REPORT:
                    show_report()
                case Menu.DELETE:
                    delete_expense()
                case Menu.CLEAR:
                    clear_expenses()
                case Menu.LIMIT:
                    set_max_amount()
                case Menu.EXIT:
                    break  # leaves the while loop, not just the match
    except KeyboardInterrupt:  # Ctrl+C
        print("\nInterrupted.")
    except EOFError:  # Ctrl+D (Ctrl+Z on Windows): input has ended
        print("\nInput closed.")
    finally:
        # Runs on "0", on Ctrl+C and on Ctrl+D alike.
        print(f"Bye! {len(expenses)} expenses recorded. Spend wisely.")


main()
