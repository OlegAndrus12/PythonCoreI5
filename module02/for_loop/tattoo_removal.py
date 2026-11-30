"""Robotic tattoo removal. Based on https://www.codewars.com/kata/57658f3dedc6f7a751000e7b

A laser robot scans the skin row by row: "X" is ink, "." is clean skin.
Zap every "X" (print "*" instead) and leave clean skin as it is.
"""

skin = [
    "..XX...XX..",
    ".XXXX.XXXX.",
    ".XXXXXXXXX.",
    "..XXXXXXX..",
    "...XXXXX...",
    "....XXX....",
    ".....X.....",
]

for row in skin:
    new_row = ""
    for cell in row:
        if cell == "X":
            new_row += "*"
        else:
            new_row += cell
    print(new_row)
