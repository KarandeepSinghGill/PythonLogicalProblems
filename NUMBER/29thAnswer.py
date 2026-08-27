# Check whether a number is a strong number.

n = int(input("Type any number: "))

b = n
strong_sum = 0

if b > 0:
    while n > 0:
        rem = n % 10

        factorial = 1
        for i in range(1, rem + 1):
            factorial *= i

        strong_sum += factorial
        n = n // 10

    if strong_sum == b:
        print(f"{b} is a Strong Number.")
    else:
        print(f"{b} is not a Strong Number.")
else:
    print("Type number Greater than 0.")