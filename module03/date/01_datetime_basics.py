from datetime import MAXYEAR, MINYEAR, date, datetime

# 1. Create a datetime: year, month and day are required, the rest default to 0
d = datetime(year=2022, month=1, day=11, hour=19, second=12)
print(d)  # 2022-01-11 19:00:12
print(d.date())  # 2022-01-11 — only the calendar day
print(d.time())  # 19:00:12 — only the clock time

# each part is an attribute
print(d.year, d.month, d.day, d.hour, d.minute, d.second)  # 2022 1 11 19 0 12

# a date has no time at all
print(date(2022, 1, 11))  # 2022-01-11

# 2. The current moment
print(datetime.now())  # e.g. 2025-04-05 09:07:03.123456
print(datetime.today())  # the same as now() without a time zone
print(date.today())  # e.g. 2025-04-05

# 3. The range a datetime can hold: years 1 to 9999
print(MINYEAR, MAXYEAR)  # 1 9999
print(datetime.min)  # 0001-01-01 00:00:00
print(datetime.max)  # 9999-12-31 23:59:59.999999

# 4. Python refuses dates that don't exist
try:
    datetime(10000, 1, 1)
except ValueError as error:
    print("ValueError:", error)  # year 10000 is out of range

try:
    date(2023, 2, 29)  # 2023 is not a leap year, see 05_calendar.py
except ValueError as error:
    print("ValueError:", error)  # day is out of range for month
