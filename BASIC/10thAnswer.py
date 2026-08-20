#Check whether a number is a multiple of another number.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))
if a>0 and b>0:
    if a>=b and a%b == 0:
        print(f"{a} is a Multiple of {b}.")
    elif b>=a and b%a==0:
        print(f"{b} is a Multiple of {a}.")
    else:
        print(f"{a} & {b} are not Multiples.")
else:
    print("Invalid Input.")
