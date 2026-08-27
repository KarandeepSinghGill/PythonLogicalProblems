# Check whether a number is a perfect number.

n = int(input("Type any number: "))
sum = 0
if n > 0:
    for i in range(1,n):
        if n%i==0:
            sum+=i
    if sum == n:
        print(f"{n} is a perfect number.")
    else:
        print(f"{n} is not a perfect number.")

else:
    print("Type number Greater than 0.")