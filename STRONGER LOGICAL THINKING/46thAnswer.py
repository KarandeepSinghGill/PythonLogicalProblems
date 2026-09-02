# Find the first repeated digit in a number.

n = int(input("Type any number: "))

found = False
checked = ""

while n > 0:
    rem = n % 10

    if str(rem) in checked:
        print(f"First repeated digit is: {rem}")
        found = True
        break

    checked += str(rem)
    n = n // 10

if not found:
    print("No repeated digit found.")