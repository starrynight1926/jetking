# Viết một chương trình check password bao gồm , 
# có ký tự hoa thường, 
# có ký tự đặc biệt, chiều dài >= 8

# password = input("Nhập password: ")
# while len(password) < 8 or not any(char.isupper() for char in password) \
#     or not any(char.islower() for char in password) \
#     or not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):

#     print("Password không hợp lệ. Vui lòng nhập lại.")
#     password = input("Nhập password: ")     

while True:
    password = input("Nhập password: ")

    if (
        len(password) >= 8
        and any(char.isupper() for char in password)
        and any(char.islower() for char in password)
        and any(char.isdigit() for char in password)
        and any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password)
    ):
        print("Password hợp lệ.")
        break
    else:
        print("Password không hợp lệ. Vui lòng nhập lại.")


# Tập về cắt chuỗi các kiểu