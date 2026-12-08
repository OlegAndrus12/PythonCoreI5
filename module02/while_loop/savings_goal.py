"""Savings goal: how many months until the laptop money is there?

Each month add interest (annual_rate / 12), then the deposit. Print every month.
If nothing is ever added, say the goal is unreachable.

Expected: goal reached in 13 months, 3927.80 UAH of interest.
"""

goal = 60000  # UAH, a new laptop
balance = 5000  # already saved
monthly_deposit = 4000
annual_rate = 12  # % per year, interest is added monthly

MAX_MONTHS = 600  # safety net: 50 years

if balance < goal and monthly_deposit <= 0 and annual_rate <= 0:
    # The balance would never grow, so the loop below would never end.
    print("The goal is unreachable: nothing is added to the balance.")
else:
    month = 0
    total_interest = 0
    # We don't know the number of months in advance -> while.
    while balance < goal and month < MAX_MONTHS:
        month += 1
        interest = round(balance * annual_rate / 100 / 12, 2)
        balance += interest + monthly_deposit
        total_interest += interest
        print(f"Month {month}: +{monthly_deposit} deposit, +{interest:.2f} interest -> {balance:.2f} UAH")

    if balance >= goal:
        years, months = month // 12, month % 12
        print()
        print(f"Goal reached in {month} months ({years} y {months} m).")
        print(f"The bank paid you {total_interest:.2f} UAH in interest.")
    else:
        print(f"Not reached in {MAX_MONTHS} months. Save more per month!")
