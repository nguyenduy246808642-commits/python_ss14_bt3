students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]
# case 1
def display_students():
    print("---------- DANH SÁCH HIỆN TẠI ----------")
    for i, value in enumerate(students):
        print(f"{i + 1}. Mã: {value['student_id']} | Tên: {value['name']} | Toán: {value['math_score']} | Anh: {value['english_score']}")


#case 2:
def validate_score(score_input):
    score_input = score_input.strip()
    if score_input.isdigit():
        score = int(score_input)
        if score >= 0 and score <= 10:
            return True
    return False
    
def add_student():
    while True:
        check = False
        code_std = input("Nhập mã học viên :").upper().strip()
        for i in students:
            if code_std == i['student_id']:
                check = True
        if check == True:
            print("Sinh viên đã tồn tại")
        else:
            input_name = input("Nhập tên học viên: ").title().strip()
            while True:
                score_input = input("Nhập điểm toán: ")
                if validate_score(score_input):  # True
                   math_sc = int(score_input)
                   break
                else:
                    print("Điểm số không hợp lệ!") #false
            while True:
                score_input = input("Nhập điểm anh: ")
                if validate_score(score_input):
                    enlg_sc = int(score_input)
                    break
                else:
                    print("Điểm số không hợp lệ!") #false
            students.append({
                "student_id": code_std,
                "name": input_name,
                "math_score": math_sc,
                "english_score": enlg_sc
            })
            print("Đã thêm thành công")
            break

# case 3
def find_student_by_id(students, student_id):
    for index, value in enumerate(students):
        if students[index]['student_id'] == student_id:
            return index
    return -1
    
def update_score():
    while True:
        student_id = input("Nhập mã học viên cần cập nhật: ").upper().strip()
        indx = find_student_by_id(students, student_id)
        if indx == -1:
            print("Không tìm thấy sinh viên")
        else:
            break
    while True:
        new_math = input("Nhập điểm toán mới: ")
        if validate_score(new_math):  # True
            math_sc = int(new_math)
            break
        else:
            print("Điểm số không hợp lệ!") #false
    while True:
        new_engl = input("Nhập điểm anh: ")
        if validate_score(new_engl):
            enlg_sc = int(new_engl)
            break
        else:
            print("Điểm số không hợp lệ!") #false
    
    students[indx]['math_score'] = math_sc
    students[indx]['english_score'] = enlg_sc
    print("Cập nhật thành công")

#case 4
def get_rank(average_score):
    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students():
    for student in students:
        average_score = (student["math_score"] + student["english_score"]) / 2

        rank = get_rank(average_score)

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['student_name']} | "
            f"ĐTB: {average_score:.2f} | "
            f"Xếp loại: {rank}"
        )
        

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI ACADEMY =====")
    print("1. Hiển thị danh sách")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã sinh viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case '1':
            display_students()
        case '2':
            add_student()
        case '3':
            update_score()
        case '4':
            evaluate_students()
        case '5':
            break
        case _:
            print("Lựa chọn không hợp lệ")