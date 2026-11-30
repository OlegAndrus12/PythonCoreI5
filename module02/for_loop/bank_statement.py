"""Monthly bank statement summary.

Print income, expenses, closing balance, the biggest expense,
and how many times / how much was spent in "Coffee shop".

Expected: income 49700.00, expenses 29016.60, closing 23883.40,
biggest: Rent 15000.00, coffee: 4 times, 375.00 UAH.
"""

opening_balance = 3200.00
transactions = [
    {"date": "01.11", "description": "Salary", "amount": 42000.00},
    {"date": "01.11", "description": "Rent", "amount": -15000.00},
    {"date": "02.11", "description": "Supermarket", "amount": -1240.50},
    {"date": "03.11", "description": "Coffee shop", "amount": -85.00},
    {"date": "04.11", "description": "Taxi", "amount": -230.00},
    {"date": "05.11", "description": "Coffee shop", "amount": -95.00},
    {"date": "07.11", "description": "Freelance payment", "amount": 6500.00},
    {"date": "09.11", "description": "Pharmacy", "amount": -412.30},
    {"date": "10.11", "description": "Coffee shop", "amount": -85.00},
    {"date": "12.11", "description": "Mobile top-up", "amount": -250.00},
    {"date": "15.11", "description": "Supermarket", "amount": -2310.80},
    {"date": "18.11", "description": "Streaming subscription", "amount": -199.00},
    {"date": "20.11", "description": "Transfer from Olena", "amount": 1200.00},
    {"date": "22.11", "description": "Coffee shop", "amount": -110.00},
    {"date": "25.11", "description": "Electronics store", "amount": -8999.00},
]

income = 0
expenses = 0
biggest_expense = None  # we haven't seen any expense yet
coffee_count = 0
coffee_total = 0

for tx in transactions:
    amount = tx["amount"]

    if amount > 0:
        income += amount
    else:
        expenses += -amount  # store expenses as a positive number
        # `is None` handles the very first expense; after that compare.
        if biggest_expense is None or amount < biggest_expense["amount"]:
            biggest_expense = tx

    if tx["description"] == "Coffee shop":
        coffee_count += 1
        coffee_total += -amount

closing_balance = opening_balance + income - expenses

# :.2f prints exactly two decimals (format specs come in module 04)
print(f"Opening balance: {opening_balance:.2f} UAH")
print(f"Income:          {income:.2f} UAH")
print(f"Expenses:        {expenses:.2f} UAH")
print(f"Closing balance: {closing_balance:.2f} UAH")
print(f"Biggest expense: {biggest_expense['description']}, {-biggest_expense['amount']:.2f} UAH on {biggest_expense['date']}")
print(f"Coffee: {coffee_count} times, {coffee_total:.2f} UAH")
