# Find the second-smallest digit in a number.

n = int(input("Type any number: "))

smallest = 10
second_smallest = 10

while n > 0:
    rem = n % 10

    if rem < smallest:
        second_smallest = smallest
        smallest = rem
    elif rem < second_smallest and rem != smallest:
        second_smallest = rem

    n = n // 10

if second_smallest == 10:
    print("No second-smallest digit exists.")
else:
    print(f"Second-smallest digit is: {second_smallest}")