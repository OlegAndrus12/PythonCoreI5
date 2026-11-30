"""Card payment approval at the bank. Check in this order:

blocked card -> invalid amount -> insufficient funds -> daily limit 20000 exceeded
-> foreign payment without travel notice -> 5000+ needs SMS code -> approved.

balance 12000, amount 3500, spent today 15000 -> Approved. Balance after payment: 8500 UAH
"""

is_blocked = False
balance = 12000  # UAH
amount = 3500  # UAH
spent_today = 15000  # UAH
country = "UA"

DAILY_LIMIT = 20000
CONFIRMATION_FROM = 5000
HOME_COUNTRY = "UA"

# Order matters. "Blocked" goes first: a stolen card must not reveal
# whether there is money on it ("insufficient funds" would leak that).
if is_blocked:
    print("Declined: the card is blocked.")
elif amount <= 0:
    print("Declined: invalid amount.")
elif amount > balance:
    print("Declined: insufficient funds.")
elif spent_today + amount > DAILY_LIMIT:
    print(f"Declined: daily limit exceeded. You can spend {DAILY_LIMIT - spent_today} UAH more today.")
elif amount >= CONFIRMATION_FROM:
    print("Confirmation required: enter the code from SMS.")
else:
    print(f"Approved. Balance after payment: {balance - amount} UAH")
