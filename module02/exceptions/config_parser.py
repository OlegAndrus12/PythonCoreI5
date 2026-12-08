"""Read app settings from .env-style text: one KEY=value per line.

One broken line must not crash the app on start: report it and keep the default.

parse_line("PORT=8080") -> ("PORT", "8080"); ValueError if there is no "="
parse_port("8080")      -> 8080; ValueError for "80a" or "70000"
parse_bool("true")      -> True; ValueError for "yes please"
load_config(text)       -> settings, with DEFAULTS for every bad line
"""

DEFAULTS = {"PORT": 8000, "DEBUG": False, "TIMEOUT": 30}


def parse_line(line):
    if "=" not in line:
        raise ValueError(f"expected KEY=value, got {line!r}")
    key, value = line.split("=", 1)  # 1: only the first "=", values may contain "=" too
    return key.strip(), value.strip()


def parse_port(value):
    port = int(value)  # int("80a") raises ValueError on its own
    if not 1 <= port <= 65535:
        raise ValueError(f"port {port} is out of range 1-65535")  # a number, but a wrong one
    return port


def parse_bool(value):
    if value.lower() in ("true", "1"):
        return True
    if value.lower() in ("false", "0"):
        return False
    raise ValueError(f"expected true or false, got {value!r}")


def load_config(text):
    config = DEFAULTS.copy()
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            key, value = parse_line(line)
            if key == "PORT":
                config[key] = parse_port(value)
            elif key == "DEBUG":
                config[key] = parse_bool(value)
            elif key == "TIMEOUT":
                config[key] = int(value)
            else:
                print(f"line {number}: unknown setting {key}, ignored")
        except ValueError as error:
            print(f"line {number}: {error} -> default is used")
    return config


good = """
# production
PORT=8080
DEBUG=false
TIMEOUT=60
"""
print(load_config(good))  # {'PORT': 8080, 'DEBUG': False, 'TIMEOUT': 60}
print()

broken = """
PORT=70000
DEBUG=yes please
TIMEOUT=30s
DATABASE_URL
COLOR=blue
"""
print(load_config(broken))  # all three defaults: {'PORT': 8000, 'DEBUG': False, 'TIMEOUT': 30}
