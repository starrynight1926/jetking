a = int(input("Enter A: "))
b = int(input("Enter B: "))

# a*x + b = 0

if a == 0:
    if b == 0:
        print("Infinite solutions")
    else:
        print("No solution")
else:
    x = -b / a
    print(f"The solution is: x = {x}")


