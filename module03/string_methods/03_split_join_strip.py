# split, join and strip: from text to a list and back

# --- split: a string -> a list of strings ---
sentence = "the quick   brown fox"
print(sentence.split())  # ['the', 'quick', 'brown', 'fox']  ← no argument: any run of whitespace
print(sentence.split(" "))  # ['the', 'quick', '', '', 'brown', 'fox']  ← exactly one space each

csv_row = "Kyiv,Lviv,,Odesa"
print(csv_row.split(","))  # ['Kyiv', 'Lviv', '', 'Odesa']
print(csv_row.split(",", maxsplit=1))  # ['Kyiv', 'Lviv,,Odesa']

# practical: the longest word (codewars.com/kata/5939ab6eed348a945f0007b2)
def longest_word(text):
    longest = ""
    for word in text.split():
        if len(word) >= len(longest):  # >= keeps the LAST of equally long words
            longest = word
    return longest


print(longest_word("a b c d each"))  # each

# --- join: a list of strings -> one string, the separator goes between items ---
cars = {"Ford": 2005, "Mitsubishi": 2000, "BMW": 2019, "VW": 2005}
print(" | ".join(sorted(cars)))  # BMW | Ford | Mitsubishi | VW
print(", ".join(str(year) for year in cars.values()))  # join takes strings only: convert numbers first

# --- strip: remove characters from both ends (whitespace by default) ---
BLACK_LIST = ["spammer@example.com"]

for raw in ["spammer@example.com", "  spammer@example.com\n", "olena@example.com"]:
    username = raw.strip()  # what users type often has stray spaces or a new line
    status = "blocked" if username in BLACK_LIST else "welcome"
    print(f"{raw!r:<28} -> {status}")

print("--hello--".strip("-"))  # hello
print("  hello  ".lstrip() + "|")  # "hello  |"  ← left side only
print("  hello  ".rstrip() + "|")  # "  hello|"  ← right side only
