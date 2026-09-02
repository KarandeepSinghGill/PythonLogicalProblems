# Find the first non-repeated digit in a number.

n = int(input("Type any number: "))

b = str(n)
found = False

for digit in b:
    if b.count(digit) == 1:
        print(f"First non-repeated digit is: {digit}")
        found = True
        break

if not found:
    print("No non-repeated digit found.")