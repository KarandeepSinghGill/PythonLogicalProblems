# Count the frequency of a particular digit.

n = int(input("Type any number: "))
b = n
freq_of_digit = 0
if b > 0:
    a = int(input("Type the number whose frequency you want to check: "))
    while n>0:
        rem = n%10
        if rem == a:
            freq_of_digit += 1
        n = n//10
    print(f"The {a} occurs in {b}, {freq_of_digit} times.")
else:
    print("Type number Greater than 0.")