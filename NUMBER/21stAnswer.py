# Check whether a number is a palindrome.

n = int(input("Type any number: "))
b = n
rev = 0
if b > 0:
    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10
    if b == rev:
        print(f"Yes, {b} is a Palindrome.")
    else:
        print(f"No, {b} is not a Palindrome.")
else:
    print("Type number Greater then 0.")