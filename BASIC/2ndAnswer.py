#Check whether a number is positive, negative, or zero.

n = int(input("Type Any Number: "))
if n >0:
    print(f"{n} is a Positive Number.")
elif n<0:
    print(f"{n} is a Negative Number.")
else:
    print(f"Zero({n}) Number.")