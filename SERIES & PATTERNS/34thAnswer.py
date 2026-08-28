# Find the sum of the Fibonacci series.

n = int(input("Enter the number of terms: "))
a = 0
b = 1
fib_sum = 0
count = 0
if n > 0:
    while count < n:
        fib_sum += a
        c = a + b
        a = b
        b = c
        count += 1
    print(f"Sum of first {n} Fibonacci terms is: {fib_sum}")
else:
    print("Type number Greater than 0.")

