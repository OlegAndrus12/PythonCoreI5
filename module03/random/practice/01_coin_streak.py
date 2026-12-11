"""Flip a coin until one side comes up 4 times in a row.

Print the whole sequence of flips and how many flips it took.
"""

import random

SIDES = {1: "Heads", 2: "Tails"}
STREAK = 4

flips = []
heads_in_row = 0
tails_in_row = 0

while heads_in_row < STREAK and tails_in_row < STREAK:
    side = random.randint(1, 2)
    if side == 1:
        heads_in_row += 1
        tails_in_row = 0
    else:
        tails_in_row += 1
        heads_in_row = 0
    flips.append(SIDES[side])

print(flips)
print(f"{len(flips)} flips")
