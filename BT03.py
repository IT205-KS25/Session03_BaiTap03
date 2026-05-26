for employee_number in range(1,4):
    employee_id = input("Nhập vào mã nhân viên: ")
    employee_name = input("Nhập vào tên nhân viên: ")
    department = input("Nhập vào phòng ban công tác: ")

    if employee_id.strip() == "" or employee_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    
    print("\n---------- PHIẾU HỒ SƠ ĐIỆN TỬ ----------")
    print(f"    Mã nhân viên : {employee_id}")
    print(f"    Họ và tên    : {employee_name}")
    print(f"    Phòng ban    : {department}")
    print("-----------------------------------------")