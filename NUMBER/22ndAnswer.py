# Check whether a number is prime.

n = int(input("Type any number: "))
c = 0
if n > 0:
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    if c==2:
        print(f"Yes, {n} is a prime number")
    else:
        print(f"No, {n} is not a prime number")
else:
    print("Type number Greater than 0.")