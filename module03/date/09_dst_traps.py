from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# Daylight saving time (DST): twice a year the clocks jump.
# In Kyiv, on the last Sunday of March, 03:00 becomes 04:00 (one hour is skipped),
# and on the last Sunday of October, 04:00 becomes 03:00 again (one hour happens twice).
# Python's datetime handles most of it, but a few results surprise everyone.

kyiv = ZoneInfo("Europe/Kyiv")


def real_duration(start, end):
    """Time that actually passed: compare the two moments in UTC."""
    return end.astimezone(timezone.utc) - start.astimezone(timezone.utc)


# Trap 1. Subtracting two times in the SAME zone compares the clock faces and ignores DST
start = datetime(2025, 3, 30, 0, 0, tzinfo=kyiv)
end = datetime(2025, 3, 30, 6, 0, tzinfo=kyiv)
print(end - start)  # 6:00:00 — what the clock on the wall shows
print(real_duration(start, end))  # 5:00:00 — what really passed: 03:00-04:00 never happened
# (between two DIFFERENT zones, Python always goes through UTC, see 07_time_zones.py)

# Trap 2. Adding a timedelta moves the clock face, not the real time
saturday_noon = datetime(2025, 3, 29, 12, 0, tzinfo=kyiv)
sunday_noon = saturday_noon + timedelta(days=1)
print(sunday_noon, sunday_noon.tzname())  # 2025-03-30 12:00:00+03:00 EEST — noon again, good for "same time tomorrow"
print(real_duration(saturday_noon, sunday_noon))  # 23:00:00 — but only 23 hours passed

# exactly 24 hours later: do the arithmetic in UTC, then convert back
in_24_hours = (saturday_noon.astimezone(timezone.utc) + timedelta(hours=24)).astimezone(kyiv)
print(in_24_hours)  # 2025-03-30 13:00:00+03:00

# Trap 3. A time that doesn't exist: 03:30 on 30 March was skipped.
#         Python doesn't complain; it uses the offset from before the jump.
ghost = datetime(2025, 3, 30, 3, 30, tzinfo=kyiv)
print(ghost, ghost.tzname())  # 2025-03-30 03:30:00+02:00 EET
print(ghost.astimezone(timezone.utc).astimezone(kyiv))  # 2025-03-30 04:30:00+03:00 — the real clock time

# Trap 4. A time that happens twice: 03:30 on 26 October.
#         fold=0 means the first time (summer time), fold=1 the second (winter time).
first = datetime(2025, 10, 26, 3, 30, tzinfo=kyiv)
second = first.replace(fold=1)
print(first, first.tzname())  # 2025-10-26 03:30:00+03:00 EEST
print(second, second.tzname())  # 2025-10-26 03:30:00+02:00 EET
print(second - first)  # 0:00:00 — same zone, so only the clock faces are compared
print(real_duration(first, second))  # 1:00:00 — really an hour apart

# The rule that avoids all four traps: store and calculate in UTC,
# convert to a local zone only to show the time to a person (see 08_utc.py).
