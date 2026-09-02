# Find the GCD/HCF of two numbers.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))
gcd = 1
if a > 0 and b > 0:
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            gcd = i

    print(f"GCD/HCF of {a} and {b} is: {gcd}")
else:
    print("Invalid Input.")