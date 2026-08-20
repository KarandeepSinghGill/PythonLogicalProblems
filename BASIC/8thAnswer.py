#Find the middle number among three numbers.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))
c = int(input("Type the value of C: "))
if a<=b<=c or c<=b<=a:
    print(f"Middle: {b}")
elif b<=a<=c or c<=a<=b:
    print(f"Middle: {a}")
else:
    print(f"Middle: {c}")