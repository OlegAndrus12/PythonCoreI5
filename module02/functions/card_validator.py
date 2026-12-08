"""Check a card number before sending it to the bank.

Luhn: from the right, double every 2nd digit (minus 9 if > 9); the sum must end in 0.

clean_card_number(raw), luhn_is_valid(number), card_brand(number),
mask_card(number) -> "**** **** **** 1111", check_card(raw) -> one message.
"""


def luhn_is_valid(number):
    """Every second digit from the right is doubled (minus 9 if > 9); the sum must end in 0."""
    total = 0
    position = 0
    for i in range(len(number) - 1, -1, -1):
        digit = int(number[i])
        if position % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
        position += 1
    return total % 10 == 0


def mask_card(number):
    return "**** **** **** " + number[-4:]


print(luhn_is_valid("4111111111111111"))  # True
print(luhn_is_valid("4111111111111112"))  # False
print(mask_card("4111111111111111"))  # **** **** **** 1111
print()

