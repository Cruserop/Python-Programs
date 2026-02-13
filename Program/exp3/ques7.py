day = 20
month = 9
year = 2005

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    feb_days = 29
else:
    feb_days = 28

days_in_month = [31, feb_days, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

day += 1

if day > days_in_month[month - 1]:
    day = 1
    month += 1
    if month > 12:
        month = 1
        year += 1

print(f"Next date: day={day} month={month} year={year}")
