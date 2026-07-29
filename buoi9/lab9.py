import pandas as pd

data_students = pd.read_csv('students.csv')
data_majors = pd.read_csv('majors.csv')

# print(data_students)
# print(data_majors)

# Hiển thị: 5 dòng đầu tiên của mỗi bảng.
# print(data_students.head())
# print(data_majors.head())

#Số dòng và số cột.
# print(data_students.info())
# print(data_majors.info())

#Tên của các cột
# print(data_students.columns)
# print(data_majors.columns)

#Kiểu dữ liệu của từng cột
# print(data_students.dtypes)
# print(data_majors.dtypes)

#Kiểm tra số lượng giá trị NULL trong từng cột của bảng sinh viên.
# print(data_students.isna().sum())
# print(data_majors.isna().sum())

#Thay thế giá trị thiếu trong cột Mark bằng điểm trung bình của toàn bộ sinh viên.
# print(data_majors.isna().fillna(data_majors.mean()))
# data_students = data_students['Mark'].fillna(data_students['Mark'].mean())
# print(data_students)
# print(data_students['Mark'].fillna(data_students['Mark'].mean()))

#Lọc sinh viên có điểm cao
# print(data_students[data_students['Mark'] > 8])

#Lọc theo nhiều điều kiện
# print(data_students[(data_students['Mark'] > 7) & (data_students['Age'] < 22) & (data_students['Age'] > 18)])

#Lọc theo thành phố
# print(data_students)
print(data_students[data_students['City'].isin(["Ha Noi", "Hai Phong"])])

# print(data_students.columns)

