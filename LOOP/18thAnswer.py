# Find the sum of even digits in a number.

n = int(input("Type any number: "))
b = n
even_sum = 0
if b > 0:
    while n > 0:
        rem = n%10
        if rem % 2 == 0:
            even_sum += rem
        n = n//10
    print(f"Sum of even digits in {b} is {even_sum}")
else:
    print("Type number Greater than 0.")