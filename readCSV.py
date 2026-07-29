import pandas as pd

df = pd.read_csv('Student_Data_With_NULLs.csv')

# print(df.head())

# print(df.info())

# print(df.describe())

# print(df.isnull())
# print(df.isnull().sum())

# df = df.dropna()

# print(df.isnull())
# print(df.isnull().sum())

# # Find numeric columns
# numeric_columns = df.select_dtypes(include=['number']).columns

# for col in numeric_columns:
#     df[col] = df[col].fillna(df[col].mean())

# print(df.isnull())
# print(df.isnull().sum())

# Kiểm tra cột Mark
# invalid_rows = df[pd.to_numeric(df["Mark"], errors="coerce").isna() & df["Mark"].notna()]

# print(invalid_rows)

# df = df.drop_duplicates()

# print(df.duplicated())

colAge = df['Age']
print(colAge)