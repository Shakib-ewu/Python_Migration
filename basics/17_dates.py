# DATES: two systems often write the same date in different ways

from datetime import date, datetime, timedelta

# 1. Text -> date. %d = day, %m = month, %Y = 4-digit year
old_value = "13/11/2025"
new_value = "2025-11-13"

old_date = datetime.strptime(old_value, "%d/%m/%Y").date()
new_date = date.fromisoformat(new_value)    # for YYYY-MM-DD

# 2. The text is different, but the date is the same
print("Same text:", old_value == new_value)
print("Same date:", old_date == new_date)

# 3. Date -> text, in the format you want
print(new_date.strftime("%d.%m.%Y"))

# 4. Date maths
expiry = new_date + timedelta(days=30)
print("Expires:", expiry)
print("Days between:", (expiry - new_date).days)
print("Expired before 2026:", expiry < date(2026, 1, 1))

# 5. Be careful: day first and month first give different dates
text = "01/02/2025"
print(datetime.strptime(text, "%d/%m/%Y").date())   # 1 February
print(datetime.strptime(text, "%m/%d/%Y").date())   # 2 January

# 6. A date that does not exist raises ValueError
for value in ["28/02/2025", "30/02/2025", ""]:
    try:
        datetime.strptime(value, "%d/%m/%Y")
        print(repr(value), "PASS")
    except ValueError:
        print(repr(value), "FAIL: not a valid date")
