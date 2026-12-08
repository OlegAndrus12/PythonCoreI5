"""Service log report.

Every log line starts with a timestamp: "2025-04-05 09:07:03 LEVEL message".

1. Print each event with its time in ISO format and in a format people read.
2. How long did the service run, from the first line to the last?
3. How long did it take to recover from the first ERROR (the next INFO line)?
4. How many events happened in each hour?

Expected: uptime 2:37:57, recovered after 0:07:29,
09:00 3 events, 10:00 2 events, 11:00 1 event.
"""

from datetime import datetime

LOG = """\
2025-04-05 09:07:03 INFO  Service started
2025-04-05 09:07:41 ERROR Database timeout
2025-04-05 09:15:10 INFO  Retry succeeded
2025-04-05 10:02:55 ERROR Payment gateway 502
2025-04-05 10:03:20 ERROR Payment gateway 502
2025-04-05 11:45:00 INFO  Deploy finished
"""

TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
TIME_LENGTH = 19  # len("2025-04-05 09:07:03")

# 1. Parse every line into (moment, level, message)
events = []
for line in LOG.splitlines():
    moment = datetime.strptime(line[:TIME_LENGTH], TIME_FORMAT)
    level, _, message = line[TIME_LENGTH:].strip().partition(" ")
    events.append((moment, level, message.strip()))
    # ISO for machines, readable for people
    print(moment.isoformat(), "|", moment.strftime("%d %B %Y, %I:%M %p"), "|", level, message.strip())

# 2. Subtracting two datetimes gives a timedelta
first, last = events[0][0], events[-1][0]
print("Uptime:", last - first)

# 3. From the first ERROR to the INFO line after it
error_at = None
for moment, level, message in events:
    if level == "ERROR" and error_at is None:
        error_at = moment
    elif level == "INFO" and error_at is not None:
        print("Recovered after:", moment - error_at)
        break

# 4. Group by hour: replace() drops minutes and seconds
per_hour = {}
for moment, level, message in events:
    hour = moment.replace(minute=0, second=0)
    per_hour[hour] = per_hour.get(hour, 0) + 1

for hour, count in per_hour.items():
    print(f"{hour:%H:%M} {count} event{'s' if count > 1 else ''}")
