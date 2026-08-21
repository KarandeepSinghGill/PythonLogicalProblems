#Find the sum of odd digits in a number.

n = int(input("Type any number: "))
b = n
odd_sum = 0
if b > 0:
    while n > 0:
        rem = n%10
        if rem % 2 != 0:
            odd_sum += rem
        n = n//10
    print(f"Sum of odd digits in {b} is {odd_sum}")
else:
    print("Type number Greater than 0.")