#Check whether a year is a leap year.

year = int(input("Type any YEAR: "))
if year >0:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(f"{year} is a LEAP YEAR.")
    else:
        print(f"{year} is not a LEAP YEAR.")
else:
    print("Invalid Input")