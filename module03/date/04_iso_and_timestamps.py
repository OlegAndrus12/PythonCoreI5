from datetime import datetime, timezone

# Four ways to store a moment as a plain value, and how to get the datetime back.

d = datetime(2025, 4, 5, 9, 7, 3)

# 1. ISO 8601 string: the standard for files, JSON and APIs.
#    Year first, so ISO strings sort correctly as plain text.
iso = d.isoformat()
print(iso)  # 2025-04-05T09:07:03
print(d.isoformat(sep=" "))  # 2025-04-05 09:07:03
print(datetime.fromisoformat(iso))  # 2025-04-05 09:07:03
print(datetime.fromisoformat("2025-04-05T09:07:03+03:00"))  # the offset is kept

# 2. Timestamp: seconds since 1970-01-01 00:00 UTC (the Unix epoch).
#    Used by databases, logs and other languages (JavaScript counts milliseconds).
#    Give the datetime a time zone, or Python assumes your computer's local time.
moment = datetime(2025, 4, 5, 9, 7, 3, tzinfo=timezone.utc)
ts = moment.timestamp()
print(ts)  # 1743844023.0
print(datetime.fromtimestamp(ts, tz=timezone.utc))  # 2025-04-05 09:07:03+00:00

# 3. Ordinal: a day number, where 1 January of year 1 is day 1. The time of day is lost.
day = d.toordinal()
print(day)  # 739346
print(datetime.fromordinal(day))  # 2025-04-05 00:00:00
