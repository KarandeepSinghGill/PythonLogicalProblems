#Check whether three numbers can form a triangle.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))
c = int(input("Type the value of C: "))
if a>0 and b>0 and c>0:
    if a + b > c and b + c > a and c + a > b:
        print(f"Yes, {a} {b} {c} can form a triangle.")
    else:
        print(f"No, {a} {b} {c} cannot form a triangle.")
else:
    print("Invalid Input.")