# Find the sum of proper factors of a number.

n = int(input("Type any number: "))
sum = 0
if n > 0:
    for i in range(1,n):
        if n%i==0:
            sum+=i
    print(f"Total of Proper Factors of {n} is: {sum}")
else:
    print("Type number Greater than 0.")