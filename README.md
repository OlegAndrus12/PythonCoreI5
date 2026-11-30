# Python Core

**English** · [Українська](README.uk.md)

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)

Lecture materials for the Python Core course. Each module is one lecture: slides, a lecture plan, and
interactive pages and scripts that make **one idea** concrete — run it, change it, read why the output
changed.

Modules are added as lectures happen; the complete previous iteration is [PythonCoreI4](https://github.com/OlegAndrus12/PythonCoreI4).

<img src="yoda.jpg" alt="May the Force be with you" width="280"> <img src="module01/duck_test.jpg" alt="A dog, a fish, a bird and a duck: each wishes it could do what the others do; the duck can walk, swim and fly" width="280">

## Getting the materials

Download the course once:

```bash
git clone https://github.com/OlegAndrus12/PythonCoreI5.git
cd PythonCoreI5
```

Before each lecture, get the new materials from inside that folder:

```bash
git pull
```

No login is needed: the repository is public. New to Git, or something went wrong?
👉 **[Step-by-step guide: install Git, clone, pull, HTTPS and SSH authentication, fixing common errors](GIT_GUIDE.md)**

> Keep your own exercises **outside** the course folder, so that `git pull` never conflicts with your changes.

## Modules

```
├── module01/   Data types: built-in types, mutability, typing, operator precedence, collections, keywords, conversions
└── module02/   Control flow: if / elif / else, for, while, break and continue, ternary, exceptions
```

**Conventions used throughout:**

- Each module has an `agenda.md` with the lecture plan (in Ukrainian); slides are added as a PDF where there are any.
- The `.html` pages are self-contained: open them straight from disk in a browser (double-click the file), no server or install needed.
- Every result shown in an HTML page comes from actually running that example on CPython 3.14.3.
- Every script runs on its own: `python module01/strings/basics.py`. Scripts marked ⌨️ ask for input.

---

# Module 01 — Data types

What every built-in type is, what it can do, and the ideas that explain most beginner surprises:
names are references, some objects change in place and others never do, and Python checks types at
runtime but never converts them silently.

| File                                                    | What it is                                                                                                                                                                                         |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[lecture notes.html](module01/lecture%20notes.html)** | Interactive cheat sheet (in Ukrainian): one tab per built-in type, five topic tabs and a glossary (below)                                                                                         |
| **[visualizer.html](module01/visualizer.html)**         | Type `a = [1, "hi", True]`, `b = a`, `a.append(99)`, `del a` and watch names point at objects on the heap — with reference counts, small-int interning, garbage collection and the bytecode for each line |
| **[Intro.pdf](module01/Intro.pdf)**                     | Lecture slides                                                                                                                                                                                     |
| [duck_test.jpg](module01/duck_test.jpg)                 | Duck typing, illustrated                                                                                                                                                                           |

**Example scripts** — each one a real-world scenario (a song, a playlist, a deposit):

| Script                                                  | What it shows                                                                                                                                  |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| [strings/basics.py](module01/strings/basics.py)         | Three ways to format a string, multiline strings, case methods, search and check, modify, split and join, slicing, `IndexError`                |
| [lists/basics.py](module01/lists/basics.py)             | A playlist: every list method (`append`, `count`, `index`, `remove`, `extend`, `insert`, `sort` with `key`), slicing, copying, `IndexError`     |
| [tuples/basics.py](module01/tuples/basics.py)           | Creating (and the single-element trailing comma), accessing, unpacking, immutability, methods, tuple vs list, tuples as dict keys             |
| [tuples/use_cases.py](module01/tuples/use_cases.py)     | Eight real uses: coordinates, returning several values, unpacking CSV rows, composite keys, deduplicating records, swap, constants, sort keys  |
| [dicts/basics.py](module01/dicts/basics.py)             | A user profile, a product, a nested API response, a config: reading, `get` with a default, updating, `pop`, `update`; which types can be keys; `KeyError` |
| [dicts/list_of_dicts.py](module01/dicts/list_of_dicts.py) | Starter data for live coding: a list of car records, one dict per car                                                                       |
| [sets/basics.py](module01/sets/basics.py)               | Liked songs: `add`, `remove` vs `discard`, deduplicating a playlist, union, intersection, difference, symmetric difference, subsets          |
| [conversions/basics.py](module01/conversions/basics.py) | Converting between `int`, `float`, `bool`, `None`, `str`, `list`, `set` and `dict`, which conversions fail and why, and chained conversions    |
| [deposit.py](module01/deposit.py) ⌨️                    | A compound-interest calculator: reads three numbers with `input()`, converts them with `float()`, uses `math.pow` and `math.floor`              |

[sets/set_operations.png](module01/sets/set_operations.png) shows the four set operations as Venn diagrams.

**The cheat sheet, tab by tab:**

| Tab                                                   | What's in it                                                                                                                                                         |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `int` `str` `bool` `None` `list` `dict` `tuple` `set` | Literals, key properties, the operations that trip people up, and every public method with an example (rarely used ones folded away). `bool` adds a truth table      |
| **Змінність** — mutability                            | A map of mutable vs immutable types; memory diagrams of `b.append()` vs `t += '!'`; consequences for dict keys, default arguments and copying                        |
| **Типізація** — typing                                | Static/dynamic × strong/weak on one chart; when a type error is caught (compile time, runtime, or mypy); the same expression in Python, JavaScript and Java          |
| **Пріоритети** — operator precedence                  | The short version to remember, then all 18 levels with associativity, an expression tree for `1 + 2 * 3 ** 2 > 10 and not False`, and traps like `-2 ** 2`            |
| **Колекції** — collections                            | `list` / `tuple` / `set` / `dict` / `str` side by side, the Big-O of each operation, why `in` is O(1) for a set, and a "which one do I need?" flowchart              |
| **Порівняння** — comparison                           | All eight types in one table                                                                                                                                         |
| **Словник** — glossary                                | All 35 Python keywords and 4 soft keywords grouped by purpose, each group with runnable examples, plus plain-language definitions of the terms used on the page      |

📋 Full topic list: **[module01/agenda.md](module01/agenda.md)**

---

# Module 02 — Control flow

How a program decides what to run and how many times: branching with `if`, looping with `for` and `while`,
leaving a loop early, and what happens when something goes wrong.

| File                                                        | What it is                                                                                                                                                                       |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[lecture notes.html](module02/lecture%20notes.html)**     | Interactive page (in Ukrainian), one tab each for `if`, `while`, `for` and `try`: syntax, key rules, examples and pitfalls, the exception hierarchy, and a step-by-step animation of how the interpreter runs each statement |
| **[caesar/visualizer.html](module02/caesar/visualizer.html)** | Type a message and a key and watch each letter become a number, shift, and wrap around the alphabet, with the full substitution table                                         |
| [while_loop/while_syntax.jpg](module02/while_loop/while_syntax.jpg) | Anatomy of a `while` loop: keyword, condition, colon, indented body                                                                                                       |

**Example scripts** — ⌨️ marks scripts that ask for input:

| Script                                                                          | What it shows                                                                                                                         |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| [if_statements/compare_numbers.py](module02/if_statements/compare_numbers.py) ⌨️ | `if` / `elif` / `else`: which of two numbers is greater                                                                               |
| [if_statements/login.py](module02/if_statements/login.py) ⌨️                     | Nested `if`: a login check with different passwords per user                                                                          |
| [if_statements/logical_operators.py](module02/if_statements/logical_operators.py) ⌨️ | `and`, `or`, `not`: an age-and-ID check, store opening hours, a login prompt                                                     |
| [if_statements/membership_and_ranges.py](module02/if_statements/membership_and_ranges.py) ⌨️ | `in` / `not in` for roles and banned users; chained comparisons (`90 <= score <= 100`) for grades                         |
| [if_statements/leap_year.py](module02/if_statements/leap_year.py) ⌨️             | Leap-year rules, where the order of the `elif` branches decides the answer                                                            |
| [if_statements/ternary.py](module02/if_statements/ternary.py) ⌨️                 | The conditional expression `a if condition else b` next to the same logic as a full `if`                                              |
| [if_statements/baggage_check.py](module02/if_statements/baggage_check.py) ⌨️     | Airport check-in: refuse first, then two fees that can both apply — why that needs two `if`s, not `elif`                              |
| [if_statements/card_payment.py](module02/if_statements/card_payment.py)         | Card payment approval: a chain of checks whose order matters (a blocked card must not reveal the balance)                             |
| [for_loop/basics.py](module02/for_loop/basics.py)                               | Looping over a list, a string, `range(len(...))` and `range` with a step                                                              |
| [for_loop/break_continue.py](module02/for_loop/break_continue.py)               | `break` at the first CRITICAL log line, `continue` past config comments, both together in a deployment queue                          |
| [for_loop/building_collections.py](module02/for_loop/building_collections.py)   | Building lists and dicts in a loop: filtering files and error codes, parsing `requirements.txt`, counting log levels                  |
| [for_loop/enumerate.py](module02/for_loop/enumerate.py)                         | A numbered git log with `enumerate(..., start=1)`                                                                                     |
| [for_loop/zip.py](module02/for_loop/zip.py)                                     | Walking two lists in step with `zip`: countries and their codes                                                                       |
| [for_loop/nested.py](module02/for_loop/nested.py)                               | Nested loops: a weekly schedule grid and round-robin tournament pairs                                                                 |
| [for_loop/tattoo_removal.py](module02/for_loop/tattoo_removal.py)               | A loop over rows and a loop over characters, building a new string (based on a Codewars kata)                                         |
| [for_loop/bank_statement.py](module02/for_loop/bank_statement.py)               | A month of transactions: income, expenses, closing balance, the biggest expense and coffee-shop spending in one pass                  |
| [while_loop/digit_sum.py](module02/while_loop/digit_sum.py) ⌨️                   | Sum of a number's digits with `% 10` and `// 10`                                                                                      |
| [while_loop/guess_number.py](module02/while_loop/guess_number.py) ⌨️             | Guess-the-number game: loop until the guess matches `random.randint`                                                                  |
| [caesar/cipher.py](module02/caesar/cipher.py)                                   | Caesar cipher: a `for` loop over the message, `str.find` and `%` to wrap around the alphabet                                          |

📋 Full topic list: **[module02/agenda.md](module02/agenda.md)**
