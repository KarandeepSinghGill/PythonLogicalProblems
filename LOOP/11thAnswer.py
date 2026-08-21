# Find the sum of digits of a number.

n = int(input("Type any number: "))
b = n
sum = 0
if b > 0:
    while n>0:
        rem = n%10
        sum+=rem
        n=n//10
    print(f"Sum of {b} is {sum}")
else:
    print("Type number Greater than 0.")