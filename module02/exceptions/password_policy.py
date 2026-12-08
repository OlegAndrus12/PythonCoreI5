"""Password policy at sign-up, with our own exception type.

WeakPasswordError is a child of ValueError: code that already catches ValueError
keeps working, and code that cares about weak passwords can catch just that.

check_password(password, username) -> nothing, or WeakPasswordError with the broken rule
register(username, password)       -> ValueError for an empty username
"""

MIN_LENGTH = 10
COMMON = ("1234567890", "qwertyuiop", "password123", "iloveyou12")


class WeakPasswordError(ValueError):
    pass


def check_password(password, username):
    if len(password) < MIN_LENGTH:
        raise WeakPasswordError(f"must be at least {MIN_LENGTH} characters")
    if password.lower() in COMMON:
        raise WeakPasswordError("is in the list of the most common passwords")
    if username.lower() in password.lower():
        raise WeakPasswordError("must not contain the username")

    has_letter = False
    has_digit = False
    for ch in password:
        if ch.isalpha():
            has_letter = True
        elif ch.isdigit():
            has_digit = True
    if not (has_letter and has_digit):
        raise WeakPasswordError("needs both letters and digits")


def register(username, password):
    if not username:
        raise ValueError("username is empty")
    check_password(password, username)
    print(f"{username}: account created")


attempts = [
    ("alice", "short1"),
    ("bob", "password123"),
    ("carol", "carol_2026_x"),
    ("dave", "correcthorsebattery"),
    ("", "Tr0ub4dor&3x"),
    ("erin", "Tr0ub4dor&3x"),
]
for username, password in attempts:
    try:
        register(username, password)
    # The child class goes first: in the reverse order "except ValueError"
    # would catch everything and this branch would never run.
    except WeakPasswordError as error:
        print(f"{username}: password {error}")  # never print the password itself
    except ValueError as error:
        print(f"form error: {error}")
