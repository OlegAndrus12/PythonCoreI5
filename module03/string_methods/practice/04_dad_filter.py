# Remove extra commas (codewars.com/kata/56a24b309f3671608b00003a)
# Same task with regex: ../../regex/practice/04_dad_filter.py
#
# "Dad" types too many commas: collapse every run of commas into one
# and drop commas and spaces at the end.


def dad_filter(text):
    while ",," in text:
        text = text.replace(",,", ",")
    return text.rstrip(", ")


print(dad_filter("all this,,,, used to be trees,,,,,,"))  # all this, used to be trees
print(dad_filter("I,, need this,,, before,, Friday,,"))  # I, need this, before, Friday
