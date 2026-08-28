# Generate the Fibonacci series.

n = int(input("Enter the number of terms: "))

a = 0
b = 1
count = 0
if n > 0:
    while count < n:
        print(a, end=" ")
        c = a + b
        a = b
        b = c
        count += 1
else:
    print("Type number Greater than 0.")