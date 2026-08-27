# Check whether a number is a Harshad Number.

n = int(input("Type any number: "))
b = n
digit_sum = 0
if b > 0:
    while n > 0:
        rem = n % 10
        digit_sum += rem
        n = n // 10
    if b % digit_sum == 0:
        print(f"{b} is a Harshad Number.")
    else:
        print(f"{b} is not a Harshad Number.")
else:
    print("Type number Greater than 0.")