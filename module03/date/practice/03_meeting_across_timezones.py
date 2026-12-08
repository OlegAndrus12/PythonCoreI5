"""A team call across three offices: Kyiv, Stockholm and Texas.

1. Show a meeting set for 16:00 Kyiv time in every office's local time.
2. Find the start times on 7 April 2025 when everyone is at work
   (a one-hour call starting between 9:00 and 17:00 local time).
3. Show why naive and aware datetimes can't be mixed.

ZoneInfo knows each city's daylight saving time (DST) rules, so the offsets
are right for the date you pick.

Expected: Kyiv 16:00 = Stockholm 15:00 = Texas 08:00 (too early for Texas);
the only start time that suits everyone is 17:00 Kyiv / 16:00 Stockholm / 09:00 Texas.
"""

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

OFFICES = {
    "Kyiv": ZoneInfo("Europe/Kyiv"),
    "Stockholm": ZoneInfo("Europe/Stockholm"),
    "Texas": ZoneInfo("America/Chicago"),
}
FIRST_START, LAST_START = 9, 17  # local hours when a one-hour call may begin


def show_meeting(start, label):
    print(f"--- {label}")
    for office, zone in OFFICES.items():
        local = start.astimezone(zone)
        print(f"{office:<10} {local:%a %d %b %H:%M} ({local.tzname()})")


# 1. One moment, three local times
meeting = datetime(2025, 4, 7, 16, 0, tzinfo=ZoneInfo("Europe/Kyiv"))
show_meeting(meeting, "Kyiv 16:00")

# 2. Try every hour of the day and keep the ones that suit all offices
day_start = datetime(2025, 4, 7, 0, 0, tzinfo=ZoneInfo("Europe/Kyiv"))
for hours in range(24):
    start = day_start + timedelta(hours=hours)
    if all(FIRST_START <= start.astimezone(zone).hour <= LAST_START for zone in OFFICES.values()):
        show_meeting(start, f"Works for everyone: Kyiv {start:%H:%M}")

# 3. Naive vs aware: never mix them
naive = datetime(2025, 4, 7, 12, 0)
aware = datetime(2025, 4, 7, 12, 0, tzinfo=OFFICES["Kyiv"])
try:
    print(aware - naive)
except TypeError as error:
    print("TypeError:", error)
