import calendar

# 1. Leap years
print(calendar.isleap(2024))  # True
print(calendar.isleap(2023))  # False


# The same check written by hand (animated step by step in leap_year_visualizer.html):
# divisible by 4 -> leap, except every 100 years, unless also divisible by 400.
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


print(is_leap_year(2024))  # True
print(is_leap_year(2023))  # False
print(is_leap_year(1900))  # False — divisible by 100
print(is_leap_year(2000))  # True — divisible by 400

# Matches calendar.isleap for every year
print(all(is_leap_year(y) == calendar.isleap(y) for y in range(1, 3001)))  # True

# how many leap years from 2000 up to (not including) 2025
print(calendar.leapdays(2000, 2025))  # 7

# 2. monthrange: (weekday of the 1st, number of days in the month)
#    weekday: 0 = Monday … 6 = Sunday
first_weekday, num_days = calendar.monthrange(2024, 2)
print(f"Feb 2024 starts on {calendar.day_name[first_weekday]} and has {num_days} days")  # Thursday, 29

# 3. weekday of any date
print(calendar.weekday(2024, 1, 1))  # 0 — Monday

# 4. Month and day names
print(calendar.month_name[4])  # April
print(calendar.day_name[0])  # Monday
print(list(calendar.month_abbr)[1:])  # ['Jan', 'Feb', …, 'Dec'] — index 0 is an empty string

# 5. A month as a list of weeks: 0 marks a day of the neighbouring month
for week in calendar.monthcalendar(2024, 2):
    print(week)

# 6. Ready-to-print calendars
print(calendar.month(2024, 2))
# calendar.calendar(2024) returns the whole year as one string
