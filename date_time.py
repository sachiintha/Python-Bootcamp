import datetime

b_day = datetime.date(1999,6,7)
print(b_day)

today = datetime.date.today()
print(today)

age = today - b_day
print(age)

print(today.isoweekday())


t = datetime.time(9,30,45,20000)
print(t)

t = datetime.datetime.today()
print(t)