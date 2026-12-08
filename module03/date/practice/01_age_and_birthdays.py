"""HR calendar: exact age and this week's birthdays.

1. calculate_age(birth_date, today): age in whole years. Careful: if this
   year's birthday hasn't happened yet, the person is one year younger.
2. birthdays_this_week(people, today): who has a birthday between Monday and
   Sunday of the week that contains `today`, sorted by date. Someone born on
   29 February celebrates on 1 March in a non-leap year.

Today is fixed to Saturday 2025-04-05, so the output is always the same.
Expected: ages 34 and 35, then Olena (Mon 31 Mar, 30), Ivan (Sat 05 Apr, 35),
Anna (Sun 06 Apr, 33). Petro's birthday is in December.
"""

from datetime import date, timedelta


def calculate_age(birth_date, today):
    # True counts as 1: subtract 1 if this year's birthday is still ahead
    before_birthday = (today.month, today.day) < (birth_date.month, birth_date.day)
    return today.year - birth_date.year - before_birthday


def birthdays_this_week(people, today):
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)

    result = []
    for name, born in people.items():
        try:
            birthday = born.replace(year=today.year)
        except ValueError:  # born on 29 Feb, and this year is not a leap year
            birthday = date(today.year, 3, 1)

        if monday <= birthday <= sunday:
            result.append((name, birthday, today.year - born.year))
    return sorted(result, key=lambda item: item[1])


today = date(2025, 4, 5)

print(calculate_age(date(1990, 4, 20), today))  # 34: the birthday is still ahead this year
print(calculate_age(date(1990, 4, 5), today))  # 35: the birthday is today

team = {
    "Anna": date(1992, 4, 6),
    "Petro": date(1988, 12, 1),
    "Olena": date(1995, 3, 31),
    "Ivan": date(1990, 4, 5),
}
for name, birthday, turns in birthdays_this_week(team, today):
    print(f"{name}: {birthday.strftime('%a %d %b')}, turns {turns}")
