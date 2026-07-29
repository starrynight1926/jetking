# class Employee có 3 class kế thừa bao gồm: Director, Manager, Staff
# Tạo 1 dictionary để chưa danh sách Employee (1 trong 3 kiểu Employee)
# Bài tập có các chức năng:
# 1. Tạo Director
# 2. Tạo Manager
# 3. Tạo Staff
# 4. Tìm nhân viên theo ID
# 5. Tìm nhân viên có lương cao nhất
# 6. Cập nhật thông tin Director, Manager, Staff
# 7. Tính tổng thưởng cuối năm, mỗi 1 loại nhân viên có cách tính thưởng khác nhau (là tự nhập hay fix cố định 3 cách khác nhau?)
# 8. Lưu dictionary xuống file
# 9. Đọc dữ liệu từ file và lưu vào dictionary
import pandas as pd

class TextDisplay1():
    print("""
    Bảo Bảo Lucif - 0327350849

    ------------------------------------------------
    Chọn mục tương tác với ứng dụng:
    1. Kiểm tra dữ liệu nạp
    2. Thêm mới nhân sự
    3. Tìm kiếm nhân viên
    4. Check lương cao nhất
    5. Update thông tin vị trí
    6. Tính tổng thưởng
    7. Xuất file
    8. Đọc file, check báo cáo

    ------------------------------------------------
    """)
# choice = int(input("Nhập số nhánh để tiếp tục: "))

class Employee():
    def __init__(self, id, code, name, pos_code, dob, phone, address, city, sex ):
        self.id = id
        self.code = code
        self.name = name
        self.pos_code = pos_code
        self.dob = dob
        self.phone = phone
        self.address = address
        self.city = city
        self.sex = sex
        # print('Tạo đối tượng thành công')

class Director(Employee):
    def unit_kpi(self):
        print(" số phim hoàn thành")

class Manager(Employee):
    def unit_kpi(self):
        print(" số nhân sự quản lý")

class Staff(Employee):
    def unit_kpi(self):
        print(" số ngày công")

class urlFile:
    def __init__(self,url):
        self.url = url

class processStaffFile(urlFile):
    def __init__(self):
       super().__init__("employee_data_v2/staffs.csv")

    def readDataStaff(self):
        return pd.read_csv(self.url)
        
    # def readDataStaff(self):       
        try: 
            data_output = pd.read_csv(self.url)
            print(""" 
            -----------------------
            Load danh sách nhân sự 
            -----------------------
            """)
            return data_output
        except FileNotFoundError:
            print("Mất file rồi má ơi...")
            return None
        except pd.errors.EmptyDataError:
            print("Câu lệnh quỷ thật, nhưng file đang trống :)")
            return None
        # print(data_output)

    def writeDataStaff(self,data):
        # print(type(data))
        # print(data)
        try:
            # print(data)
            df = pd.read_csv('employee_data_v2/staffs.csv')
            df.loc[len(df)]= data #loc truy cập theo index, len ra 3 item thì index tiếp sẽ là 4
            df.to_csv("employee_data_v2/staffs.csv",index=False) #thiếu cái này cột index của DataFrame sẽ bị ghi vào =))

        except Exception as e:
            print('Đọc file staffs lỗi, kiểm tra lại')
            print(e)

    # def updateDataPosition(self,choice,data):

class processPositionFile(urlFile):
    def __init__(self):
        super().__init__("employee_data_v2/positions.csv")

    def readDataPosition(self):
            return pd.read_csv(self.url)

    # def readDataPosition(self): #chỗ này,,,
    #     try: 
    #         data_output = pd.read_csv(self.url)
    #         print(""" 
    #         -----------------------
    #         Load danh sách nhân vị trí
    #         -----------------------
    #         """)
    #         return data_output
    #     except FileNotFoundError:
    #         print("Không thấy file")
    #         return None
    #     except pd.errors.EmptyDataError:
    #         print("File đang trống :)")
    #         return None
    #     # print(data_output)

    def updateDataPosition(self, id, column, data):
        try:
            print(id,column,data)
            df = pd.read_csv(self.url)
            print('Đọc file thành công')

            if id not in df['pos_id'].values:
                print('Nhập sai id vị trí')
                return False

            if column not in df.columns:
                print('Nhập sai tên cột')
                return False

            df.loc[df["pos_id"] == id, column] = data #lọc theo hàng, cột
            df.to_csv(self.url, index=False)    

            print("Cập nhật thành công!")
            
            
        except Exception as e:
            print('Có lỗi, kiểm tra lại')
            print(e)

class processBonusFile(urlFile):
    def __init__(self):
        super().__init__("employee_data_v2/bonus.csv")

    def readDataBonus(self):
        return pd.read_csv(self.url)

    def SumBonus(self):
        pf = pd.read_csv(self.url)
        # print(pf)
        print(pf['tien_thuong'].sum())
    
class lastRecord:
    @staticmethod
    def lastId():
        data = processStaffFile().readDataStaff()
        # print(data)
        lastId = data.iloc[-1]["staff_id"]
        return lastId

class processChoice(urlFile):
    def __init__(self,choice):
        self.choice = choice

    def checkData(self):
        print ('Đây là function checkData')
        # pf = processFile()
        # data = pf.readData()
        
        data = processStaffFile().readDataStaff()
        if data is None:
            print('Dữ liệu chưa sẵn sàng đâu')
            return
        print (data)

    def addStaff(self):
        print ('Đây là function addStaff')
        input_newstaff = input("Vui lòng nhập dữ liệu mới, phân cách bởi dấu ',' data gồm: Họ tên, Mã vị trí, Ngày sinh (YYYY-mm-dd), SDT, Địa chỉ, Thành phố, Giới tính: ")
        # print(input_newstaff)
        lastId = int(lastRecord.lastId()) #chỗ này không convert đoạn dưới gắn string lỗi lung tung
        newId = int(lastId+1) #không convert, nó sẽ hiện numpy np.int64(21)
        codeStaff = "NV0" + str(newId)
        data_newstaff = input_newstaff.split(",")
        data_newstaff.insert(0, newId)
        data_newstaff.insert(1, codeStaff)
        # print(data_newstaff)
        
        try:
            # new_staff = Employee(*data_newstaff)
            pf = processStaffFile()
            pf.writeDataStaff(data_newstaff)

            print("Tạo mới nhân sự thành công!")
            print(f"Chào mừng {data_newstaff[2]}")
        except Exception as e:
            print("Có lỗi trong quá trình tạo mới!")
            print(e)
        
        # print(lastId)
        # print(f"{newId} - {codeStaff}")
        # print(new_staff)
        # Bảo, POS01, 1995-09-19, 0327350489, 59ntn, Hà Nội, Nam

    def checkStaff(self):
        print ('Đây là function checkStaff')
        idStaff = int(input('Nhập id nhân sự cần tìm kiếm: '))
        dataSheet = processStaffFile().readDataStaff()
        resultSearch = dataSheet[dataSheet['staff_id'] == idStaff]
        print(resultSearch)

    def checkHighestSalary(self):
        print ('Đây là function checkHighestSalary')
        data_staffs = processStaffFile().readDataStaff()
        data_pos = processPositionFile().readDataPosition()
        data_all = data_staffs.merge(data_pos, on="pos_code")
        # HighestSalary = data_all['salary'].max()
        HighestSalary = data_all[data_all['salary'] == data_all['salary'].max()] #lấy những row có giá trị == max

        print(HighestSalary[['staff_id','ma_nhan_vien','ho_ten','pos_code','pos_name','salary','ngay_cong_chuan']]) #một [] lấy 1 cột - series, nhiều cột phải [[]] - DataFrame
        # print(dataSheet)
    
    def sumBonus(self):
        print ('Đây là function sumBonus')
        processBonusFile().SumBonus()

    def updatePosition(self):
        print ('Đây là function updatePosition')
        idPos = int(input("Nhập id pos cần sửa: "))
        columnPos = str(input("Nhập tên trường muốn sửa (pos_id,pos_code,pos_name,salary,ngay_cong_chuan): "))
        updateDataPos = input("Giá trị mới: ")
        update = processPositionFile().updateDataPosition(idPos,columnPos,updateDataPos)
        print(update)
    
    def exportData(self):
        print ('Đây là function exportData')

        data_staff = processStaffFile().readDataStaff()
        data_position = processPositionFile().readDataPosition()
        data_bonus = processBonusFile().readDataBonus()

        # data_staff_pos = data_staff.merge(data_position, on='pos_id',how="left")
        data_pos_bonus = data_position.merge(data_bonus, on="pos_code",how="left")
        report = data_staff.merge(data_pos_bonus, on='pos_code',how='left')

        report.to_csv('exportData.txt', sep="\t",index=False) #in ra dạng bảng, txt không tự tạo bảng như csv
        print ('Xuất thành công!')
    
    def genData(self):
        print ('Đây là function genData')
        try:
            # print(pd.read_csv('exportData.txt',sep=","))
             print(pd.read_csv('exportData.txt',sep="\t"))
            
        except Exception as e:
            print("chưa có file báo cáo")
            print(e)

    
# menu = processChoice(choice)

while True:
    choice = int(input("Nhập số nhánh để tiếp tục: "))
    process = processChoice(choice)

    if choice == 1:
        process.checkData()

    elif choice == 2:
        process.addStaff()

    elif choice == 3:
        process.checkStaff()

    elif choice == 4:
        process.checkHighestSalary()

    elif choice == 5:
        process.updatePosition()

    elif choice == 6:
        process.sumBonus()

    elif choice == 7:
        process.exportData()

    elif choice == 8:
        process.genData()

    else:
        break
    