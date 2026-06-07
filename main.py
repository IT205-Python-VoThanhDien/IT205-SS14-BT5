student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

def find_student(records, student_id):
    student_id = student_id.strip().upper()
    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            return index
    return -1

def display_statements(records):
    print("--- SAO KÊ ĐIỂM SỐ ---")
    for i, student in enumerate(records, 1):
        points = student["current_points"]
        if points < 500:
            status = "Cần tích lũy thêm"
        elif 500 <= points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']} | Hiện có: {points} | Đã tiêu: {student['spent_points']} | Hoàn trả: {student['refunded_points']} | Hệ số: x{student['multiplier']} | Trạng thái: {status}")
    print("-" * 22)

def redeem_rewards(records):
    student_id = input("Nhập mã học viên đổi quà: ")
    idx = find_student(records, student_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            points_to_spend = int(input("Nhập số điểm cần tiêu: "))
            if points_to_spend <= 0:
                print("Lỗi: Số điểm phải là số nguyên dương!")
                continue
            if points_to_spend > records[idx]["current_points"]:
                print("Số dư điểm không đủ để thực hiện giao dịch!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")
            
    records[idx]["current_points"] -= points_to_spend
    records[idx]["spent_points"] += points_to_spend
    
    print(f">> Giao dịch thành công! '{records[idx]['name']}' đã tiêu {points_to_spend} điểm. Số dư còn lại: {records[idx]['current_points']} điểm.")

def appeal_score(records):
    student_id = input("Nhập mã học viên cần phúc khảo: ")
    idx = find_student(records, student_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            refund_points = int(input("Nhập số điểm hoàn lại: "))
            if refund_points <= 0:
                print("Lỗi: Số điểm phải là số nguyên dương!")
                continue
            if refund_points > records[idx]["spent_points"]:
                print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")
            
    records[idx]["spent_points"] -= refund_points
    records[idx]["current_points"] += refund_points
    records[idx]["refunded_points"] += refund_points
    
    print(f">> Hoàn điểm thành công! '{records[idx]['name']}' được cộng lại {refund_points} điểm.")

def activate_multiplier(records):
    student_id = input("Nhập mã học viên nhận hệ số: ")
    idx = find_student(records, student_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            new_multiplier = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
            if not (1.0 <= new_multiplier <= 3.0):
                print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")
                continue
            break
        except ValueError:
            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")
            
    records[idx]["multiplier"] = new_multiplier
    print(f">> Đã kích hoạt hệ số x{new_multiplier} cho học viên '{records[idx]['name']}'.")

def grade_assignment(records):
    student_id = input("Nhập mã học viên vừa nộp bài: ")
    idx = find_student(records, student_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return
        
    while True:
        try:
            base_score = float(input("Nhập số điểm gốc đạt được: "))
            if base_score <= 0:
                print("Lỗi: Điểm gốc phải là số nguyên dương!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập một số hợp lệ!")
            
    actual_score = base_score * records[idx]["multiplier"]
    records[idx]["current_points"] += actual_score
    
    print(f">> Hệ số hiện tại của '{records[idx]['name']}' là x{records[idx]['multiplier']}. Điểm thực nhận: {actual_score}.")
    print(f">> Đã cộng {actual_score} điểm vào tài khoản!")

def main():
    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_statements(student_records)
        elif choice == "2":
            redeem_rewards(student_records)
        elif choice == "3":
            appeal_score(student_records)
        elif choice == "4":
            activate_multiplier(student_records)
        elif choice == "5":
            grade_assignment(student_records)
        elif choice == "6":
            print("Tạm biệt! Hẹn gặp lại.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")

if __name__ == "__main__":
    main()