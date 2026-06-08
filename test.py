students = [{
    "id": "SV001",
    "name": "Nguyễn Văn A",
    "math": 8.5,
    "physics": 7.0,
    "chemical": 8.17,
    "avg_score": 7.89,
    "rank": "Giỏi"
}]

# Hàm hiển thị sinh viên
def render_students(students):
    print("---- Danh sách sinh viên ----")
    if not students:
        print("Danh sách sinh viên rỗng")
        return
    print(f"{'ID':<10} | {'Họ tên':<20} | {'Điểm Toán':<10} | {'Điểm lý':<10} | {'Điểm hóa':<10} | {'Điểm tb':<10} | {'Xếp loại'}")
    for stu in students:
        print("{id:<10} | {name:<20} | {math:<10} | {physics:<10} | {chemical:<10} | {avg_score:<10} | {rank}".format_map(stu))

# Hàm xếp lại sinh viên có học lực 
def set_rank(avg_score):
    if avg_score >= 8:
        return "Giỏi"
    elif avg_score >= 7.0:
        return "Khá"
    elif avg_score >= 5:
        return "Trung bình"
    else :
        return "Yếu"

# Hàm thêm mới sinh viên
def add_students(students):
    while True:
        add_id = input("Nhập vào id sinh viên: ").strip().upper()
        for stu in students:
            if stu['id'] == add_id:
                print("Id sinh viên không được trùng")
                continue
        if not add_id:
            print("Id sinh viên không được để trống!")
            continue
        else: 
            break

    while True: 
        add_name = input("Nhập vào tên sinh viên: ").strip().title()
        if not add_name:
            print("Tên sinh viên không được để trống")
            continue
        else:
            break
    
    while True:
        try:
            add_math = float(input("Nhập vào điểm toán: "))
            if not (0 <= add_math <= 10):
                print("Điểm phải nhập trong khoảng từ 0 - 10")
                continue
        except:
            print("Giá trị nhập không hợp lệ")
            continue
        else:
            break

    while True:
        try:
            add_physics = float(input("Nhập vào điểm lý: "))
            if not (0 <= add_physics <= 10):
                print("Điểm phải nhập trong khoảng từ 0 - 10")
                continue
        except:
            print("Giá trị nhập không hợp lệ")
            continue
        else:
            break

    while True:
        try:
            add_chemical = float(input("Nhập vào điểm hóa: "))
            if not (0 <= add_chemical <= 10):
                print("Điểm phải nhập trong khoảng từ 0 - 10")
                continue
        except:
            print("Giá trị nhập không hợp lệ")
            continue
        else:
            break

    avg_score = (add_math + add_physics + add_chemical) / 3

    new_students = {
        "id": add_id,
        "name": add_name,
        "math": add_math,
        "physics": add_physics,
        "chemical": add_chemical,
        "avg_score": avg_score,
        "rank": set_rank(avg_score)
    }

    students.append(new_students)

def update_students(students):
    while True:
        update_id = input("Nhập vào id sinh viên cập nhật: ").strip().upper()
        for stu in students:
            if stu['id'] == update_id:
                print("Đã tìm thấy sinh viên")
                print("{id:<10} | {name:<20} | {math:<10} | {physics:<10} | {chemical:<10} | {avg_score:<10} | {rank}".format_map(stu))
                while True:
                    try:
                        update_math = float(input("Nhập vào điểm toán: "))
                        if not (0 <= update_math <= 10):
                            print("Điểm phải nhập trong khoảng từ 0 - 10")
                            continue
                    except:
                        print("Giá trị nhập không hợp lệ")
                        continue
                    else:
                        break

                while True:
                    try:
                        update_physics = float(input("Nhập vào điểm lý: "))
                        if not (0 <= update_physics <= 10):
                            print("Điểm phải nhập trong khoảng từ 0 - 10")
                            continue
                    except:
                        print("Giá trị nhập không hợp lệ")
                        continue
                    else:
                        break

                while True:
                    try:
                        update_chemical = float(input("Nhập vào điểm hóa: "))
                        if not (0 <= update_chemical <= 10):
                            print("Điểm phải nhập trong khoảng từ 0 - 10")
                            continue
                    except:
                        print("Giá trị nhập không hợp lệ")
                        continue
                    else:
                        break
            
                avg_score = (update_math + update_physics + update_chemical) / 3

                stu['math'] = update_math
                stu['physics'] = update_physics
                stu['chemical'] = update_chemical
                stu['avg_score'] = avg_score
                stu['rank'] = set_rank(avg_score)

                print("Cập nhật sinh viên thành công!")
            else:
                print(f"Không tìm thấy sinh viên có id {update_id}")
                break
        if not update_id:
            print("Id sinh viên không được để trống!")
            continue
        else:
            break

def remove_students(students):
    while True:
        remove_id = input("Nhập vào id sinh viên cập nhật: ").strip().upper()
        for stu in students:
            if stu['id'] == remove_id:
                print("Đã tìm thấy sinh viên")
                print("{id:<10} | {name:<20} | {math:<10} | {physics:<10} | {chemical:<10} | {avg_score:<10} | {rank}".format_map(stu))
                comfirm = input("Bạn có chắc chắn xóa? (y/n)").strip().lower()
                if comfirm == 'y':
                    students.remove(stu)
                    print("Xóa sinh viên thành công")
                else:
                    print("Đã hủy thao tác xóa")
            else:
                print(f"Không tìm thấy sinh viên có id {remove_id}")
                break
        if not remove_id:
            print("Id sinh viên không được để trống!")
            continue
        else:
            break

def search_student(students):
    keyword = input("Nhập mã sinh viên hoặc tên cần tìm: ").strip().upper()
    found = False
    print("Tìm thấy sinh viên")
    for stu in students:
        if stu["id"] == keyword:
            found = True
        elif keyword in stu["name"].upper():
            found = True
        else:
            continue
        print(f"{'ID':<10} | {'Họ tên':<20} | {'Điểm Toán':<10} | {'Điểm lý':<10} | {'Điểm hóa':<10} | {'Điểm tb':<10} | {'Xếp loại'}")
        print("{id:<10} | {name:<20} | {math:<10} | {physics:<10} | {chemical:<10} | {avg_score:<10} | {rank}".format_map(stu))
        return

    print("Không tìm thấy sinh viên")

def statistical_rank(students):
    count_good = 0
    count_rather = 0
    count_medium = 0
    count_weak = 0
    for student in students:
        if student["rank"] == "Giỏi":
            count_good += 1
        elif student["rank"] == "Khá":
            count_rather += 1
        elif student["rank"] == "Trung Bình":
            count_medium += 1
        else:
            count_weak += 1
    print(f"Số sinh viên xếp hạng giỏi là: {count_good}")
    print(f"Số sinh viên xếp hạng khá là: {count_rather}")
    print(f"Số sinh viên xếp hạng trung bình là: {count_medium}")
    print(f"Số sinh viên xếp hạng yếu là: {count_weak}")

def main(): 
    while True:
        choice = input("""
----- MENU QUẢN LÝ SINH VIÊN -----
1. Hiển thị danh sách sinh viên
2. Tiếp nhân sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm trung bình
7. Thoát
Mời bạn chọn chức năng từ (1 - 8): """)
        match choice:
            case "1":
                render_students(students)
            case "2":
                add_students(students)
            case "3":
                update_students(students)
            case "4":
                remove_students(students)
            case "5":
                search_student(students)
            case "6":
                statistical_rank(students)
            case "7":
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()
