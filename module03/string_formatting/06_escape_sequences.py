# Escape sequences: a backslash plus a letter stands for a special character

# \n — new line
print("Jingle bells,\njingle bells")

# \t — horizontal tab: jump to the next tab stop (usually every 8 columns)
print("Name\tAge")
print("Oleh\t25")

# \r — carriage return: go back to the start of the line and overwrite it
# (what you see depends on the terminal)
print("Loading...\rDone")

# \f — form feed (new page) and \v — vertical tab: old printer commands,
# most terminals show them as a line break or a strange symbol
print("Jingle bells,\fjingle bells")
print("Jingle bells,\vjingle bells")

# \\ — a backslash itself, \" and \' — quotes inside a string
print("C:\\Users\\oleh")
print("She said \"hi\"")

# raw strings: r"..." turns escapes off (handy for Windows paths and regex)
print(r"C:\Users\new")  # without r, \n would become a new line

# repr() shows the escapes instead of applying them
print(repr("a\tb\nc"))  # 'a\tb\nc'
