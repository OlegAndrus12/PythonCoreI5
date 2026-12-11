from datetime import datetime

# strptime: string -> datetime ("string parse time")
# strftime: datetime -> string ("string format time")
#
# Codes used here (every code is in "../lecture notes.html", tab «Формати»):
# %Y 4-digit year   %y 2-digit year   %m month 01-12    %d day 01-31
# %H hour 00-23     %M minute 00-59   %S second 00-59
# %A weekday name   %B month name     %a / %b short names

# 1. Parse: the format must match the string exactly
d = datetime.strptime("12-10-2023", "%d-%m-%Y")
print(d)  # 2023-10-12 00:00:00
print(type(d))  # <class 'datetime.datetime'>

try:
    datetime.strptime("2023/10/12", "%d-%m-%Y")
except ValueError as error:
    print("ValueError:", error)  # time data '2023/10/12' does not match format '%d-%m-%Y'

# 2. Format: the same moment written for different readers
print(d.strftime("%Y-%m-%d"))  # 2023-10-12 — files and databases
print(d.strftime("%d.%m.%Y"))  # 12.10.2023 — the Ukrainian way
print(d.strftime("%A, %d %B %Y"))  # Thursday, 12 October 2023
print(f"{d:%d %b %Y}")  # 12 Oct 2023 — f-strings take the same codes


# 3. Weekday and month names of any date
def day_of_week(text):
    return datetime.strptime(text, "%d-%m-%Y").strftime("%A")


def month_name(text):
    return datetime.strptime(text, "%d-%m-%Y").strftime("%B")


print(day_of_week("31-05-2004"))  # Monday
print(month_name("31-05-2004"))  # May

# 4. replace() returns a copy with some parts changed: a datetime never changes in place
d2 = d.replace(year=2022)
print(d2)  # 2022-10-12 00:00:00
print(d)  # 2023-10-12 00:00:00 — the original is untouched

# subtracting two datetimes gives a duration (more in 03_timedelta.py)
print(d - d2)  # 365 days, 0:00:00
print(type(d - d2))  # <class 'datetime.timedelta'>
