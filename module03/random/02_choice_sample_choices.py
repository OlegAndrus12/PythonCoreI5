import random

fruits = ["apple", "banana", "cherry", "date"]

# choice — ONE item
print(random.choice(fruits))

# sample — k UNIQUE items (no replacement): duplicates are impossible
lottery = list(range(1, 50))
ticket = random.sample(lottery, k=6)
print(sorted(ticket))

# choices — k items WITH replacement: the same item can repeat
with_repeats = random.choices(lottery, k=6)
print(sorted(with_repeats))

# choices can also weight the items: "cherry" is picked 5 times more often than the others
print(random.choices(fruits, weights=[1, 1, 5, 1], k=10))
