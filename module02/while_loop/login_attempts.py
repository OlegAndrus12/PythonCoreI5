"""Login with 3 attempts.

Wrong -> "Wrong login or password. Attempts left: N".
After the 3rd wrong attempt -> "Account locked for 15 minutes."
"""

CORRECT_LOGIN = "admin"
CORRECT_PASSWORD = "S3cret!"
MAX_ATTEMPTS = 3

attempts = 0
while attempts < MAX_ATTEMPTS:
    login = input("Login: ").strip()
    password = input("Password: ")

    if login == CORRECT_LOGIN and password == CORRECT_PASSWORD:
        print(f"Welcome, {login}!")
        break

    attempts += 1
    left = MAX_ATTEMPTS - attempts
    # Don't say WHICH part was wrong: that would help someone guessing logins.
    if left > 0:
        print(f"Wrong login or password. Attempts left: {left}")
else:
    # `while ... else`: runs only if the loop ended WITHOUT break,
    # i.e. every attempt was used up.
    print("Too many failed attempts. Account locked for 15 minutes.")
