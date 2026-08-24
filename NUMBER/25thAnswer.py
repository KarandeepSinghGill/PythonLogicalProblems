# Count the factors of a number.

# Find all factors of a number.

n = int(input("Type any number: "))
c = 0
if n > 0:
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    print(f"Total Factors of {n} are: {c}")
else:
    print("Type number Greater than 0.")