#Find the absolute difference between two numbers.

a = int(input("Type value of A: "))
b = int(input("Type value of B: "))
print(f"|({a})-({b})|")
c = a-b
print(f"|{c}|")
if c<0:
    print(f"Absolute Sum is: {-c}")
else:
    print(f"Absolute Sum is: {c}")