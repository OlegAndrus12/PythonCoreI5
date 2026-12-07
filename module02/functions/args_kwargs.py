"""Functions that take any number of arguments: *args and **kwargs.

*args    -> extra positional arguments, packed into a tuple
**kwargs -> extra named arguments, packed into a dict

order_total(*items, discount=0, delivery=0) -> total price of any number of cart items
build_url(base, *path, **params)            -> "https://api.shop.com/products?sort=price&page=2"
"""


# 1. *args: the caller decides how many items to pass, like print() and max() ------
def order_total(*items, discount=0, delivery=0):
    # items is a tuple of dicts: ({"name": "Laptop", "price": 32999, "qty": 1}, ...)
    # discount and delivery come after *items, so they can only be passed by name
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    total = total * (1 - discount / 100) + delivery
    return round(total, 2)


laptop = {"name": "Laptop", "price": 32999, "qty": 1}
mouse = {"name": "Mouse", "price": 599, "qty": 2}
cable = {"name": "USB-C cable", "price": 249.5, "qty": 3}

print(order_total(laptop))  # 32999.0
print(order_total(laptop, mouse, cable))  # 34945.5
print(order_total(mouse, cable, discount=10, delivery=80))  # 1831.85
print(order_total())  # 0.0: no items, items is an empty tuple

cart = [laptop, mouse, cable]
print(order_total(*cart))  # 34945.5: * unpacks the list into separate arguments
# order_total(cart) -> TypeError: items would be ([...],), one list inside a tuple,
#                      and cart["price"] does not work on a list
print()


# 2. *args + **kwargs: path parts and query parameters of a web address ----------
def build_url(base, *path, **params):
    # path is a tuple ("products",), params is a dict {"sort": "price", "page": 2}
    url = base
    for part in path:
        url += "/" + str(part)
    if params:
        url += "?" + "&".join(f"{key}={value}" for key, value in params.items())
    return url


print(build_url("https://api.shop.com"))  # https://api.shop.com
print(build_url("https://api.shop.com", "users", 42))  # https://api.shop.com/users/42
print(build_url("https://api.shop.com", "products", sort="price", page=2))
# https://api.shop.com/products?sort=price&page=2

filters = {"category": "laptops", "max_price": 30000}
print(build_url("https://api.shop.com", "products", **filters))  # ** unpacks the dict into named arguments
# https://api.shop.com/products?category=laptops&max_price=30000
