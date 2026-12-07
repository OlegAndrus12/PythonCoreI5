"""Why a list as a default value, or as an argument, can bite you.

1. def f(cart=[]): the [] is created ONCE, when Python reads the def line,
   so every call without cart shares that same list.
2. A list passed as an argument is not copied: the function gets the same list,
   and any change inside is visible to the caller.

Numbers, strings, tuples and None are safe defaults: they cannot be changed in place.
"""


# 1. Mutable default: two customers end up with one cart -----------------------
def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart


anna = add_to_cart("Laptop")
print(anna)  # ['Laptop']
petro = add_to_cart("Phone")  # another customer, so a new empty cart... right?
print(petro)  # ['Laptop', 'Phone']  <- Anna's laptop is in Petro's cart
print(anna)  # ['Laptop', 'Phone']  <- and Petro's phone is in Anna's
print(anna is petro)  # True: one list for everyone
print(add_to_cart.__defaults__)  # (['Laptop', 'Phone'],): the default value itself has changed


# Fix: None as the default, and a new list created inside on every call.
def add_to_cart_fixed(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


anna = add_to_cart_fixed("Laptop")
petro = add_to_cart_fixed("Phone")
print(anna, petro)  # ['Laptop'] ['Phone']
print(add_to_cart_fixed("Mouse", anna))  # ['Laptop', 'Mouse']: passing your own cart still works
print()


# 2. List as an argument: the function changes the caller's list ---------------
def sale_prices(prices, percent):
    for i in range(len(prices)):
        prices[i] = round(prices[i] * (1 - percent / 100), 2)
    return prices


catalog = [32999, 599, 249.5]
preview = sale_prices(catalog, 20)  # only a Black Friday preview...
print(preview)  # [26399.2, 479.2, 199.6]
print(catalog)  # [26399.2, 479.2, 199.6]  <- the real shop prices dropped too
print(preview is catalog)  # True: no copy was made


# Fix: build a new list and leave the input alone.
def sale_prices_fixed(prices, percent):
    result = []
    for price in prices:
        result.append(round(price * (1 - percent / 100), 2))
    return result


catalog = [32999, 599, 249.5]
preview = sale_prices_fixed(catalog, 20)
print(preview)  # [26399.2, 479.2, 199.6]
print(catalog)  # [32999, 599, 249.5]: untouched

# Python itself makes the difference visible:
#   list.sort() changes the list and returns None,
#   sorted(list) returns a new list and leaves the original alone.
# The bug in sale_prices is the surprise: its name says "calculate", but it also changes
# the caller's data. If a function changes its argument, its name should say so
# (add_to_cart: you pass a cart to add to it), otherwise return a new list.
