"""snake_case <-> camelCase: Python names fields one way, JavaScript the other.

A Python backend has user_first_name, the JS frontend expects userFirstName,
so field names are converted on the way out and on the way back.

snake_to_camel("user_first_name") -> "userFirstName"
camel_to_snake("userFirstName")   -> "user_first_name"
"""


def snake_to_camel(name):
    words = name.split("_")
    result = words[0]
    for word in words[1:]:
        result += word[0].upper() + word[1:]
    return result


def camel_to_snake(name):
    result = ""
    for ch in name:
        if ch.isupper():
            result += "_" + ch.lower()
        else:
            result += ch
    return result


print(snake_to_camel("user_first_name"))  # userFirstName
print(camel_to_snake("userFirstName"))  # user_first_name
print()

# Backend -> frontend -> backend: the names must survive the round trip.
fields = ["user_id", "first_name", "last_login_at", "is_active"]
for field in fields:
    camel = snake_to_camel(field)
    back = camel_to_snake(camel)
    print(f"{field:15} -> {camel:13} -> {back:15} {back == field}")

# The simple rule breaks on abbreviations written in capitals:
print(camel_to_snake("userID"))  # user_i_d, not user_id
