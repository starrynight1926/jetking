a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

# a*x^2 + b*x + c = 0

delta = b**2 - 4*a*c

if delta > 0:
    x1 = (-b + delta**0.5) / (2*a)
    x2 = (-b - delta**0.5) / (2*a)
    print(f"The solutions are: x1 = {x1}, x2 = {x2}")
elif delta == 0:
    x = -b / (2*a)
    print(f"The solution is: x = {x}")
else:
    print("No solutions")
