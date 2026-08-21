# Find the smallest digit in a number.

n = int(input("Type any number: "))
b = n
smallest_digit = 9
if b > 0:
    while n>0:
        rem = n%10
        if rem < smallest_digit:
            smallest_digit = rem
        n = n//10
    print(f"Smallest digit in {b} is {smallest_digit}")
else:
    print("Type number Greater than 0.")