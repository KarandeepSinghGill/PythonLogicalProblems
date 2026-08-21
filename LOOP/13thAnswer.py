# Count the digits of a number.

n = int(input("Type any number: "))
b = n
c = 0
if b > 0:
    while n>0:
        n = n//10
        c+=1
    print(f"{b} contains {c} digits")
else:
    print("Type number Greater than 0.")