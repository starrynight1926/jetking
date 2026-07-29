num = int(input("Enter a number (or 0 to quit): "))
gt = 1

while num != 0:
    print(f"Current number: {num}")
    gt *= num
    num -= 1

print(f"The factorial of the entered number is: {gt}")