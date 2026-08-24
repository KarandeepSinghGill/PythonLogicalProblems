# Find all prime numbers between two numbers.

a = int(input("Type value of A: "))
b = int(input("Type value of B: "))
if a<b and a>0:
    print(f"Number between {a} & {b} are:")
    for i in range(a+1,b):
        c=0
        for j in range(1,i+1):
            if i%j == 0:
                c+=1
        if c == 2:
            print(f"{i} : Prime Number.")
        else:
            print(f"{i} : Not a Prime Number.")
else:
    print("Invalid Input.")