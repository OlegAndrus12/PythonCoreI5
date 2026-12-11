# The longest run of vowels in a text
# Same task with regex: ../../regex/practice/05_max_vowels.py


def find_max_vowels(text):
    vowels = "aeiou"
    # replace every non-vowel with "." so only vowel runs are left between the dots
    masked = ""
    for character in text:
        masked += character if character.lower() in vowels else "."

    longest = max(masked.split("."), key=len)
    return longest, len(longest)


print(find_max_vowels("codewarriors"))  # ('io', 2)
print(find_max_vowels("suoidea"))  # ('uoi', 3)  ← "uoi" and "ea" are runs, "uoi" is longer
print(find_max_vowels("Oleeeeeeeeh"))  # ('eeeeeeee', 8)
