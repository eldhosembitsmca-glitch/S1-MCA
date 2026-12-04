from datetime import date
start_year = date.today().year
end_year = int(input("enter final year: "))
print("leap years")
for year in range(start_year, end_year + 1):
	if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
		print(year)
