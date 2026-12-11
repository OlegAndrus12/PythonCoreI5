"""Generate a random Ukrainian-style licence plate, e.g. "AI 1234 BK".

Only the letters that look the same in Latin and Cyrillic are used on plates.
"""

import random
import string

LETTERS = "ABCEHIKMOPTX"
DIGITS = string.digits  # "0123456789"


def random_plate(region="AI"):
    numbers = "".join(random.choices(DIGITS, k=4))  # choices: digits may repeat
    series = "".join(random.choices(LETTERS, k=2))
    return f"{region} {numbers} {series}"


print(random_plate())
print(random_plate("KA"))
