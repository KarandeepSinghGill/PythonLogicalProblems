# Find the second-largest digit in a number.

n = int(input("Type any number: "))

largest = -1
second_largest = -1

while n > 0:
    rem = n % 10

    if rem > largest:
        second_largest = largest
        largest = rem
    elif rem > second_largest and rem != largest:
        second_largest = rem

    n = n // 10

if second_largest == -1:
    print("No second-largest digit exists.")
else:
    print(f"Second-largest digit is: {second_largest}")