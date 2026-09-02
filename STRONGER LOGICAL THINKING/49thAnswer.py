# Find the missing number from a sequence.

n = int(input("Enter the value of N: "))

total = 0
sequence_sum = 0

for i in range(1, n + 1):
    total += i

print(f"Expected Sum: {total}")

for i in range(n - 1):
    num = int(input("Enter number: "))
    sequence_sum += num

missing = total - sequence_sum

print(f"Missing Number is: {missing}")