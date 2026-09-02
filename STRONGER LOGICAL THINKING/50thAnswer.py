# Find the duplicate number in a sequence.

n = int(input("Enter the number of elements: "))

numbers = []

for i in range(n):
    num = int(input("Enter number: "))

    if num in numbers:
        print(f"Duplicate Number is: {num}")
        break

    numbers.append(num)