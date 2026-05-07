#calendar
'''import calendar
year=2026
month=3
date=3
print(calendar.month(year,month))'''


'''import calendar
year=2026
print(calendar.calendar(year))'''
'''
import calendar
a=int(input())
b=int(input())
print(calendar.month(a,b))
'''
#date and time
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)
'''

#epoch time
'''import time
a=time.time()
print(a)


b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time is {b.tm_hour}:{b.tm_min}:{b,tm_sec}")
print(f"day is {b.tm_yday}-{b.tm_wday}-{b.tm_isdst}")'''

#task
'''import time
import random
for i in range(10):
    a=random.randint(10,40)

    print(a)
    time.sleep(2)'''

#regular expressions(regex):they are powerful tools(modules) embedded in python which is mainly used to find a pattern within a given statement or files an dremaining used for text manipulations

'''a="codegnan\nis\tin\nvijayawada"
print(a)'''
'''#rstring
a=r"codegnan/nis\tin\nvja"
print(a)
'''
#compile(),search(),findall(),split(),sub()
#sequence characters
'''\w ->it matches alphanumeric
\W ->non-alpha numeric
\d ->any digit
\D ->non digit
\s= represents white spaces
\S= represents non white spaces'''  

#compile
import re
'''a="mat cat maths mat cash cup cap money monkey dog"
b=re.compile(r"m\w\w\w")
print(b)
#search
c=b.search(a)
print(c)
d=re.search(r"m\w+",a)
print(d)
#findall()
e=re.findall(r"m\w+",a)
print(e)
#split()
a=re.split(r"m",a)
print(a)
b=re.split(r"\s",a)
print(b)
#sub
b=re.sub(r"m","k",a)
print(b)'''
#digits
'''c="year 2026 month 4 date 18"
d=re.findall(r"\d+",c)
print(d)
'''







