# a = int(input("Nhập số đầu: "))
# b = int(input("Nhập số thứ 2: "))

# add  = a + b
# mul = a*b

# print("Tổng 2 số là: ", add)
# print("Tích 2 số là: ", mul)   
# print("Ép về dạng float: ", float(add))



# Viết một chương trình nhập vào các thông tin sau đây:
# - tên
# - ngày sinh
# - email (kiểm tra email có đúng định dạng không, nếu không đúng yêu cầu nhập lại) 
# - điểm Toán, Lý, Hóa
# - tính điểm trung bình và in ra  (sử dụng float)
# - nếu điểm trung bình >=5, print PASS, ngược lại in FAILED


name = input("Nhập tên: ")
dob = input("Nhập ngày sinh (dd/mm/yyyy): ")
while "/" not in dob and len(dob) >=10:
    print("Ngày sinh không hợp lệ. Vui lòng nhập lại.")
    dob = input("Nhập ngày sinh (dd/mm/yyyy): ")

email = input("Nhập email: ")
# while "@" not in email or "." not in email:
while "@" not in email:
    print("Email không hợp lệ. Vui lòng nhập lại.")
    email = input("Nhập email: ")

toan = float(input("Nhập điểm Toán: "))
ly = float(input("Nhập điểm Lý: "))
hoa = float(input("Nhập điểm Hóa: "))
avg = (toan + ly + hoa) / 3

print("Điểm trung bình:", float(avg))
if avg >= 5:
    print("PASS")
else:
    print("FAILED") 