a = int(input("Enter a number (or 0 to quit): "))
b = int(input("Enter another number (or 0 to quit): "))

try:
    c = a / b
    print(f"The result of {a} divided by {b} is: {c}")
except ZeroDivisionError:
    print("Something wrong, please try again")