# ===== DANH SÁCH SINH VIÊN =====

# SV001
# Tên : An
# Điểm: 8.5

# SV002
# Tên : Bình
# Điểm: 7.0

# SV003
# Tên : Chi
# Điểm: 9.5
listStudent = [
    {"id": "SV001", "name": "An", "score": 8.5},
    {"id": "SV002", "name": "Bình", "score": 7.0},
    {"id": "SV003", "name": "Chi",  "score": 9.5}
]
print(listStudent)

    
def showEditMenu():
    while True:
        print("\nEdit Menu:")
        print("1. Create Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Sort Students")
        print("5. Exit")

        EditFunction()

def createStudent():
    new_id = input("Enter new student ID: ")
    if any(student["id"] == new_id for student in listStudent):
        print(f"'{new_id}' already exists.")
    else:
        name = input("Enter student name: ")
        score = float(input("Enter student score: "))
        listStudent.append({"id": new_id, "name": name, "score": score})
        print(f"'{new_id}' has been added.")

def updateStudent():
    student_id = input("Enter the student ID to update: ")
    for student in listStudent:
        if student["id"] == student_id:
            new_name = input("Enter new name: ")
            new_score = float(input("Enter new score: "))
            student["name"] = new_name
            student["score"] = new_score
            print(f"Student '{student_id}' has been updated.")
            return
    print(f"Student ID '{student_id}' not found.")

def deleteStudent():
    student_id = input("Enter the student ID to delete: ")
    for student in listStudent:
        if student["id"] == student_id:
            listStudent.remove(student)
            print(f"Student '{student_id}' has been deleted.")
            return
    print(f"Student ID '{student_id}' not found.")

def sortStudents():
    listStudent.sort(key=lambda x: x["score"])
    print("Students have been sorted by score.")

def EditFunction():
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        createStudent()
    elif choice == "2":
        updateStudent()
    elif choice == "3":
        deleteStudent()
    elif choice == "4":
        sortStudents()
    elif choice == "5":
        return
    else:
        print("Lựa chọn không đúng!")

def ReportFunction():
    choice = input("Enter your choice: ")
    if choice == "1":
        #tính tổng đoạn này
        score = []
        for student in listStudent:
            score.append(student["score"])
        # print(score)
        sum_score = sum(score)
        # print(sum_score)
        # totalscore = sum(student["score"] for student in listStudent)
        
        #tính trung bình cộng
        item_count = len(score)
        # print(item_count)
        average = sum(score) / item_count
        # print("Trung bình tự tính " + str(average))
        print(f"Trung bình cộng {sum_score / item_count}")

        # Đoạn này bố chỉ cách code =)))
        # total_score = sum(student["score"] for student in listStudent)
        # average_score = total_score / len(listStudent) if listStudent else 0
        # print(f"Average Score: {average_score:.2f}")
    elif choice == "2":
        return
    else:
        print("Lựa chọn không đúng!")


def showReportMenu():
    while True:
        print("\nReport Menu:")
        print("1. Average Score")
        print("2. Exit")

        ReportFunction()



while True:
    print("\nMenu:")
    print("1. Edit Student")
    print("2. Report Student")

    choice = input("Enter your choice (1-2): ")
    if choice == "1":
        showEditMenu()
    elif choice == "2":
        showReportMenu()
    else:
        print("Lựa chọn không đúng")



#Thiếu một cái tính năng tìm nữa =))) tối làm hehe