# Print the first n prime numbers.

n = int(input("Enter the number of prime numbers: "))
count = 0
num = 2
if n > 0:
    while count < n:
        divisor_count = 0
        for i in range(1, num + 1):
            if num % i == 0:
                divisor_count += 1
        if divisor_count == 2:
            print(num, end=" ")
            count += 1
        num += 1
else:
    print("Type number Greater than 0.")