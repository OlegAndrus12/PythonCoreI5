from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones

# A time zone is a region that shares one set of clock rules: its offset from UTC
# and when daylight saving time (DST) starts and ends. Python's zoneinfo module
# (standard library since 3.9) reads them from the IANA time zone database, the
# same one used by Linux, macOS, Android, iOS and every major database.
# On Windows that database is missing: run `pip install tzdata` once.

# 1. The list of zones: names are "Region/City", e.g. Europe/Kyiv, America/New_York
zones = available_timezones()  # a set of strings
print(len(zones))  # about 600
print(sorted(zones)[:3])  # ['Africa/Abidjan', 'Africa/Accra', 'Africa/Addis_Ababa']

# only one region
europe = sorted(name for name in zones if name.startswith("Europe/"))
print(len(europe), europe[:5])  # 64 ['Europe/Amsterdam', 'Europe/Andorra', …]

# search by city
print(sorted(name for name in zones if "Kyiv" in name or "Kiev" in name))  # ['Europe/Kiev', 'Europe/Kyiv']
# Europe/Kiev is the old name, kept so old code still works. Use Europe/Kyiv.

# a name that isn't in the database is an error, not a silent mistake
try:
    ZoneInfo("Kyiv")
except ZoneInfoNotFoundError as error:
    print("ZoneInfoNotFoundError:", error)

# 2. Attach a zone at creation, or to a naive datetime with replace()
kyiv = ZoneInfo("Europe/Kyiv")
new_york = ZoneInfo("America/New_York")

meeting = datetime(2025, 4, 5, 16, 0, tzinfo=kyiv)
print(meeting)  # 2025-04-05 16:00:00+03:00

naive = datetime(2024, 6, 15, 12, 0)
print(naive.replace(tzinfo=kyiv))  # 2024-06-15 12:00:00+03:00

# the zone of the computer this runs on
print(datetime.now().astimezone().tzname())  # e.g. EET

# 3. Convert: astimezone() shows the same moment on another clock
print(meeting.astimezone(new_york))  # 2025-04-05 09:00:00-04:00
print(meeting.astimezone(new_york) == meeting)  # True: one moment, two clocks

# a world clock
for city in ["Europe/Kyiv", "Europe/London", "America/New_York", "Asia/Tokyo", "Australia/Sydney"]:
    local = meeting.astimezone(ZoneInfo(city))
    print(f"{city:<18} {local:%a %H:%M} UTC{local:%z}")

# 4. Time between two moments in different zones: just subtract.
#    Python converts both to UTC first, so the zones don't matter.
#    A flight leaves Warsaw at 10:30 local time and lands in New York at 13:45 local time.
departure = datetime(2025, 4, 5, 10, 30, tzinfo=ZoneInfo("Europe/Warsaw"))
arrival = datetime(2025, 4, 5, 13, 45, tzinfo=new_york)
print(arrival - departure)  # 9:15:00, not 3:15


# 5. The difference between two zones' clocks: compare their offsets from UTC.
#    It changes during the year, because countries switch to summer time on different dates.
def clock_difference(zone_a, zone_b, moment):
    return moment.astimezone(zone_a).utcoffset() - moment.astimezone(zone_b).utcoffset()


for day in ["2025-01-15", "2025-03-15", "2025-04-15", "2025-11-01"]:
    moment = datetime.fromisoformat(day + "T12:00+00:00")
    print(day, "Kyiv is ahead of New York by", clock_difference(kyiv, new_york, moment))
# 7 hours most of the year, but 6 hours from mid-March (the US has switched, Europe
# hasn't yet) and again from late October (Europe has switched back, the US hasn't).

# 6. Offsets are not always whole hours
noon_utc = datetime(2025, 4, 5, 12, 0, tzinfo=timezone.utc)
for city in ["Asia/Kolkata", "Asia/Kathmandu", "Australia/Adelaide", "Pacific/Kiritimati"]:
    local = noon_utc.astimezone(ZoneInfo(city))
    print(f"{city:<19} UTC{local:%z}  {local:%a %H:%M}")
# +05:30 India, +05:45 Nepal, +10:30 Adelaide in summer, +14:00 Kiribati: already tomorrow

# 7. An offset is not a zone. Many zones are at UTC+3 right now,
#    but they change clocks differently (Kyiv has summer time, Istanbul doesn't).
plus3 = sorted(n for n in zones if "/" in n and noon_utc.astimezone(ZoneInfo(n)).utcoffset() == timedelta(hours=3))
print(len(plus3), plus3[:6])

# Abbreviations aren't unique either: IST is India, Ireland and Israel.
# So store the zone NAME ("Europe/Kyiv"), never "+03:00" or "EEST".
