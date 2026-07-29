# data = input("Nhập số: ")
# print(data)

# diem = (10, 8)

# dau, *giua, cuoi = diem

# print(dau)   
# print(giua)  
# print(cuoi)  

# Nhờ có *, Python biết rằng biến đó sẽ "hứng" toàn bộ phần còn lại.

# def add_item(item, lst=None):
#           if lst is None:
#               lst = []
#           lst.append(item)
#           return lst

# sau đó mỗi lần add

# mylist = []

# add_item(1, mylist)
# add_item(2, mylist)

# => Tránh tình trạng biến mặc định bị thay đổi khi hàm được gọi nhiều lần


# cách dùng sai
# def add_item(item, lst=[]):
#     lst.append(item)
#     return lst
# add_item("Táo")
# add_item("Cam")

# => ['Táo', 'Cam']  # lst trống nên mỗi lần load một giá trị mới