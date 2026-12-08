"""Check installed package versions against requirements, like pip does.

A version is "major.minor.patch": "3.12.1". Lists compare item by item,
so [3, 12, 1] >= [3, 10, 0] is True, and [4, 2, 7] >= [5, 0, 0] is False.

parse_version("3.12.1") -> [3, 12, 1]; ValueError for "2.31" or "1.26.x"
check(installed, requirements) -> prints OK / TOO OLD / NOT INSTALLED / BAD VERSION
"""


def parse_version(text):
    parts = text.split(".")
    if len(parts) != 3:
        raise ValueError(f"{text!r}: expected 3 numbers like 1.2.3")
    numbers = []
    for part in parts:
        if not part.isdigit():
            raise ValueError(f"{text!r}: {part!r} is not a number")
        numbers.append(int(part))
    return numbers


def check(installed, requirements):
    for name, required in requirements:
        try:
            have = parse_version(installed[name])  # KeyError if not installed
            need = parse_version(required)
        except KeyError:
            print(f"{name:10} NOT INSTALLED (need {required})")
        except ValueError as error:
            print(f"{name:10} BAD VERSION {error}")
        else:  # runs only when the try block raised nothing
            if have >= need:
                print(f"{name:10} OK ({installed[name]} >= {required})")
            else:
                print(f"{name:10} TOO OLD ({installed[name]} < {required})")


installed = {
    "python": "3.12.1",
    "django": "4.2.7",
    "requests": "2.31",
    "numpy": "1.26.x",
}
requirements = [
    ("python", "3.10.0"),
    ("django", "5.0.0"),
    ("requests", "2.28.0"),
    ("numpy", "1.24.0"),
    ("pandas", "2.1.0"),
]
check(installed, requirements)
