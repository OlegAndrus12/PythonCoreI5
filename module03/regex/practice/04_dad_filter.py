import re

# Remove extra commas (codewars.com/kata/56a24b309f3671608b00003a)
# Same task with str methods: ../../string_methods/practice/04_dad_filter.py
#
# ,+  — one or more commas in a row, replaced by a single comma

EXTRA_COMMAS = re.compile(r",+")


def dad_filter(text):
    return EXTRA_COMMAS.sub(",", text).rstrip(", ")


print(dad_filter("all this,,,, used to be trees,,,,,,"))  # all this, used to be trees
print(dad_filter("I,, need this,,, before,, Friday,,"))  # I, need this, before, Friday
