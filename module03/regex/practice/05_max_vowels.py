import re

# The longest run of vowels in a text
# Same task with str methods: ../../string_methods/practice/05_max_vowels.py
#
# [aeiou]+  — one or more vowels in a row; findall returns every run


def find_max_vowels(text):
    longest = max(re.findall(r"[aeiou]+", text, flags=re.IGNORECASE), key=len, default="")
    return longest, len(longest)


print(find_max_vowels("codewarriors"))  # ('io', 2)
print(find_max_vowels("suoidea"))  # ('uoi', 3)
print(find_max_vowels("Oleeeeeeeeh"))  # ('eeeeeeee', 8)
