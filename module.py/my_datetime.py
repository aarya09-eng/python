from datetime import date 

today = date.today()
print(today)

from datetime import datetime 

now = datetime.now()
print(now)

from datetime import time 

t = time(10,3,45)
print(t)

import datetime

x = datetime.datetime.now()
print(x)

import datetime

x = datetime.datetime(2026,3,20)
print(x)
print(x.date)
print(x.month)
print(x.year)

from datetime import date 

d = date(2026,3,19)

print(d.year)
print(d.month)
print(d.day)

from datetime import datetime

now = datetime.now()

print(now.year)
print(now.month)
print(now.day)
print(now.hour)

from datetime import datetime

d1 = datetime(2026,3,23)
d2 = datetime(2006,11,9)

diff = d1 - d2
print(diff.days)

'''
Code	Meaning
%Y	Year (2026)
%m	Month (01–12)
%d	Day
%H	Hour (24h)
%M	Minute
%S	Second



'''