import re

# Content moderator (regex version)
# Same task with str methods: ../../string_methods/practice/03_moderate.py
#
# \b...\b      — whole words only: "class" is not touched by a ban on "ass"
# (a|b|c)      — any of the banned words
# re.IGNORECASE — "DAMN" and "Damn" match "damn"
# a function as the replacement gets each Match and returns the text to put instead


def replace_spam_words(text, spam_words):
    pattern = rf"\b({'|'.join(map(re.escape, spam_words))})\b"
    return re.sub(pattern, lambda m: "*" * len(m.group()), text, flags=re.IGNORECASE)


text = "To be or not to be, an [idiot]. BE a good coder!"

# findall with \b and IGNORECASE: every "be" as a separate word, in any case
print(re.findall(r"\bbe\b", text, flags=re.IGNORECASE))  # ['be', 'be', 'BE']

print(replace_spam_words(text, ["idiot", "coder"]))  # To be or not to be, an [*****]. BE a good *****!
print(replace_spam_words("This is a damn good class, holy shit!", ["damn", "shit", "ass"]))
