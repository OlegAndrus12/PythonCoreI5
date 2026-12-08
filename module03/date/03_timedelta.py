from datetime import date, datetime, time, timedelta

# timedelta is a duration. Python stores it as days, seconds and microseconds;
# weeks, hours and minutes are converted for you.
print(timedelta(days=1, hours=2, minutes=30))  # 1 day, 2:30:00

# 1. datetime ± timedelta = datetime
start = datetime(2025, 4, 5, 9, 0)
print(start + timedelta(days=2, hours=2))  # 2025-04-07 11:00:00
print(start - timedelta(weeks=1))  # 2025-03-29 09:00:00 — back in time
print(datetime.now() - timedelta(days=1))  # this time yesterday

# 2. datetime - datetime = timedelta
deadline = datetime(2025, 4, 30, 18, 0)
left = deadline - start
print(left)  # 25 days, 9:00:00
print(left.days)  # 25 — whole days only
print(left.total_seconds())  # 2192400.0 — the whole duration in seconds
print(left.total_seconds() / 3600)  # 609.0 hours

# 3. Every day between two dates, both ends included
start_date = date(2023, 10, 12)
end_date = date(2023, 10, 25)

days = (end_date - start_date).days + 1
print(days)  # 14

for i in range(days):
    day = start_date + timedelta(days=i)
    print(day.strftime("%a %Y-%m-%d"))

# 4. combine: a date and a time make one datetime
meeting = datetime.combine(date(2024, 6, 15), time(9, 30))
print(meeting)  # 2024-06-15 09:30:00
print(meeting + timedelta(minutes=45))  # 2024-06-15 10:15:00 — when it ends
