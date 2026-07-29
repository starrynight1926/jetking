import pandas as pd

df = pd.read_csv('Student_Data_With_NULLs.csv')

# print(df.head()) #lấy 5 dòng đầu
# print(df.info()) #lấy info
# print(df.describe()) #thống kê: trung bình, độ lệch chuẩn, min max
# print(df.isnull()) #check null, có sẽ hiện true
# print(df.isnull().sum()) #thống kê số lương null của từng cột

# print(df.fillna(0)) #tìm null (na) thay vào giá trị (0)
# print(df.duplicated()) #tìm lặp, hiện true
# print(df.drop_duplicates()) #tìm lặp, loại bỏ lặp và in ra

df = pd.DataFrame(df)
young_people = df[df['Age'] < 20]
print(young_people)