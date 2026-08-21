# Reverse a number.

n = int(input("Type any number: "))
b = n
rev = 0
if b > 0:
    while n>0:
        rem = n%10
        rev = rev*10 + rem
        n = n//10
    print(f"Reverse of {b} is {rev}")
else:
    print("Type number Greater than 0.")