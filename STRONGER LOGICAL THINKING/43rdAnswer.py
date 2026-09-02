# Check whether two numbers are co-prime.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))

gcd = 1

if a > 0 and b > 0:
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            gcd = i

    if gcd == 1:
        print(f"{a} and {b} are Co-Prime.")
    else:
        print(f"{a} and {b} are not Co-Prime.")
else:
    print("Invalid Input.")