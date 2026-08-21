# Find the largest digit in a number.

n = int(input("Type any number: "))
b = n
largest_digit = 0
if b > 0:
    while n>0:
        rem = n%10
        if rem > largest_digit:
            largest_digit = rem
        n = n//10
    print(f"Largest digit in {b} is {largest_digit}")
else:
    print("Type number Greater than 0.")