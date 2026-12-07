import calendar as c
year=int(input("enter a year : "))
if c.isleap(year):
	print(year," is leap year")
else:
	print(year,"is not leap year")

