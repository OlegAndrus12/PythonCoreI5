# f-strings: expressions inside {} are evaluated and inserted into the string

name = "Oleh"
price = 49.95
x = 42

print(f"Hello, {name}! Total: {price * 2}")  # Hello, Oleh! Total: 99.9

# = debug shortcut (Python 3.8+): prints "expression=value"
print(f"{x=}")  # x=42
print(f"{price=:.2f}")  # price=49.95

# escaping braces: {{ and }} print a literal { and }
print(f"{{x}} = {x}")  # {x} = 42
print(f"{{{x}}}")  # {42}

# multiline f-string: adjacent strings in parentheses are joined
person = {"name": "Oleh", "age": 25}
card = (
    f"Name : {person['name']}\n"
    f"Age  : {person['age']}\n"
    f"Adult: {person['age'] >= 18}"
)
print(card)

# conditional expression inside an f-string
score = 73
print(f"Result: {'pass' if score >= 60 else 'fail'}")  # Result: pass

# Python 3.12+: the same quotes may be reused inside {} (before 3.12 → SyntaxError)
print(f"Name: {person["name"]}")  # Name: Oleh
