import random

# randint(a, b) — a whole number from a to b, BOTH ends included
coin = random.randint(1, 2)
print(coin)  # 1 or 2
dice = random.randint(1, 6)
print(dice)  # 1 … 6

# random() — a float in [0.0, 1.0): 0.0 is possible, 1.0 never
print(random.random())

# uniform(a, b) — a float between a and b
temperature = random.uniform(-10.0, 35.0)
print(f"{temperature:.2f}")

# seed() — fix the starting point to get the same "random" numbers every run:
# useful for tests and for reproducing a bug
random.seed(42)
print([random.randint(1, 100) for _ in range(5)])

random.seed(42)
print([random.randint(1, 100) for _ in range(5)])  # identical output
