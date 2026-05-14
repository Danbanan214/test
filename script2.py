from datetime import datetime


name = input("Введи назву події: ")
date_str = input("Введи дату (рік-місяць-день, наприклад 2005-07-21): ")


event_date = datetime.strptime(date_str, "%Y-%m-%d")


today = datetime.now()


event_this_year = event_date.replace(year=today.year)


if event_this_year < today:
    event_this_year = event_this_year.replace(year=today.year + 1)

days_left = (event_this_year - today).days

print(name, "- залишилось", days_left, "днів")