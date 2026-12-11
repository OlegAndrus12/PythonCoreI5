import random

# shuffle() mixes a list IN PLACE and returns None
cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print(cards)

# Bogosort: shuffle until the list happens to be sorted.
# A joke algorithm, but it shows how unlikely a random order is:
# 6 items have 720 possible orders, so expect hundreds of attempts.
numbers = [1, 2, 4, 2, 122, 13]
target = sorted(numbers)

attempt = 0
while numbers != target:
    attempt += 1
    random.shuffle(numbers)
    print(f"#{attempt}: {numbers}")

print(f"Sorted after {attempt} shuffles")
