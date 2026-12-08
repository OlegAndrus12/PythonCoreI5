"""Retry a network request: servers time out, Wi-Fi drops, so the call is repeated.

TimeoutError and ConnectionError are both children of OSError,
so one "except OSError" catches either of them.
The connection must be closed whatever happens: that is what finally is for.

fetch(url, attempt)        -> fake server that fails on purpose on the first attempts
fetch_with_retry(url, 3)   -> the response, or None if every attempt failed
"""

# What the fake server does on each attempt. In real life you never know in advance.
SERVER = {
    "/api/users": ["timeout", "ok"],
    "/api/orders": ["refused", "timeout", "ok"],
    "/api/reports": ["timeout", "timeout", "timeout"],
}


def fetch(url, attempt):
    outcome = SERVER[url][attempt]  # unknown url -> KeyError: a bug, not a network problem
    if outcome == "timeout":
        raise TimeoutError("no answer in 5 s")
    if outcome == "refused":
        raise ConnectionError("connection refused")
    return f"200 OK from {url}"


def fetch_with_retry(url, retries=3):
    for attempt in range(1, retries + 1):
        print(f"  attempt {attempt}: open connection")
        try:
            response = fetch(url, attempt - 1)
        except OSError as error:  # TimeoutError and ConnectionError both land here
            print(f"  attempt {attempt}: {type(error).__name__}: {error}")
        else:
            return response  # finally still runs before the function returns
        finally:
            print(f"  attempt {attempt}: close connection")
    return None


for url in ["/api/users", "/api/orders", "/api/reports", "/api/usres"]:
    print(f"GET {url}")
    try:
        response = fetch_with_retry(url)
    except KeyError:
        # Retrying a typo gives the same error 3 times, so only OSError is retried.
        print("  404: no such endpoint")
        continue

    if response is None:
        print("  gave up, the server is down")
    else:
        print(f"  {response}")
