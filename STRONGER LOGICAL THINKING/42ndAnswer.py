# Find the LCM of two numbers.

a = int(input("Type the value of A: "))
b = int(input("Type the value of B: "))

if a > 0 and b > 0:
    lcm = max(a, b)

    while lcm % a != 0 or lcm % b != 0:
        lcm += 1

    print(f"LCM of {a} and {b} is: {lcm}")
else:
    print("Invalid Input.")