# Check whether a number contains all digits from 0 to 9.

n = int(input("Type any number: "))

b = str(n)
all_digits = True

for i in range(10):
    if str(i) not in b:
        all_digits = False
        break

if all_digits:
    print(f"{n} contains all digits from 0 to 9.")
else:
    print(f"{n} does not contain all digits from 0 to 9.")