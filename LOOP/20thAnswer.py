#Find the product of all digits in a number.

n = int(input("Type any number: "))
b = n
product = 1
if b > 0:
    while n > 0:
        rem = n%10
        product *= rem
        n = n//10
    print(f"Product of digits of {b} is {product}")
else:
    print("Type number Greater than 0.")