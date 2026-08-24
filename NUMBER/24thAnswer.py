# Find all factors of a number.

n = int(input("Type any number: "))
if n > 0:
    for i in range(1,n+1):
        if n%i==0:
            print(i)
else:
    print("Type number Greater than 0.")