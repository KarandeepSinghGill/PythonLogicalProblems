# Find the nth Fibonacci number.

n = int(input("Enter the value of N: "))
a = 0
b = 1
count = 1
if n > 0:
    while count < n:
        c = a + b
        a = b
        b = c
        count += 1

    print(f"The {n}th Fibonacci Number is: {a}")
else:
    print("Type number Greater than 0.")