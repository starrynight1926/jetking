# init variables
num = 0
sumEven = 0

# main function
while True:
    num = int(input("Enter a number (or 0 to quit): "))
    if(num == 0):
        break
    if(num % 2 == 0):
        sumEven += num
        print(f"Current sum of even numbers: {sumEven}")

print(f"The sum of all even numbers entered is: {sumEven}")