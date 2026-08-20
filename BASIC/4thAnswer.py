#Find the smallest of three numbers.

first_number = int(input("Type the First Number: "))
second_number = int(input("Type the Second Number: "))
third_number = int(input("Type the Third Number: "))
if first_number<=second_number and first_number<=third_number:
    print(f"{first_number} is the Smallest Number.")
elif second_number<=first_number and second_number<=third_number:
    print(f"{second_number} is the Smallest Number.")
else:
    print(f"{third_number} is the Smallest Number.")