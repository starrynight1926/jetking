a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

if(a > b):
    if(a > c):
        print(f"A is the greatest number: {a}")
    else:
        print(f"C is the greatest number: {c}")
else:
    if(b > c):
        print(f"B is the greatest number: {b}")
    else:
        print(f"C is the greatest number: {c}")
