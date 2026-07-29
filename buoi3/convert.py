# number = int(input("Enter a number: "))
result = ""

# while number > 0:
#     if number % 2 == 0:
#         result = result + "0"
#     else:
#         result = result + "1"
#     number = number // 2
# print(result)

while number > 0:
    while number % 2 == 1:
        number = number // 2
        result = result + "1"
    else:
        number = number // 2
        result = result + "0"

print(int(str(result)[::-1]))

# print(14 % 2)
# print(14 //2)