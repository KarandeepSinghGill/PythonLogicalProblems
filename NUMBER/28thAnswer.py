# Check whether a number is an Armstrong number.

n = int(input("Type any number: "))
b = n
arm_sum = 0
order = len(str(n))
if b > 0:
    while n > 0:
        rem = n % 10
        arm_sum += rem ** order
        n = n // 10
    if arm_sum == b:
        print(f"{b} is an Armstrong Number.")
    else:
        print(f"{b} is not an Armstrong Number.")
else:
    print("Type number Greater than 0.")