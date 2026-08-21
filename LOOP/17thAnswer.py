# Remove the last digit repeatedly and print each step

n = int(input("Type any number: "))
b = n
if b > 0:
    print(n)
    while n>0:
        n = n//10
        print(n)
else:
    print("Type number Greater than 0.")