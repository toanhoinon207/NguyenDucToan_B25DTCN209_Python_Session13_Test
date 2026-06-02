staff_manager = []
next_id = 101

while True:
    print("""
===============================================
        QUẢN LÝ NHÂN SỰ - STAFF MANAGER
===============================================
    1. Thêm nhân viên mới
    2. Danh sách nhân viên
    3. Tìm kiếm nhân viên (theo mã)
    4. Xóa nhân viên khỏi hệ thống
    5. Thoát chương trình
===============================================""")
    try:
        choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
            name = input("\nNhập tên nhân viên: ").strip()
            if name == "":
                print("Tên nhân viên không được để trống!")
                continue
            salary = input("Nhập mức lương cho nhân viên: ").strip()
            if salary == "":
                print("Mức lương không được để trống!")
                continue
            salary = float(salary)
            if salary <= 0:
                print("Mức lương phải là số dương!")
                continue
            new_staff = {
                "id": next_id,
                "name": name,
                "salary": salary
            }
            staff_manager.append(new_staff)
            print(f"Thêm nhân viên thành công! ID: [{next_id}]")
            next_id += 1
        elif choice == 2:
            if len(staff_manager) == 0:
                print("\nChưa có dữ liệu nhân sự!")
            else:
                print(f"\n{'ID':<6} | {'TÊN NHÂN VIÊN':<15} | {'MỨC LƯƠNG':<12}")
                print("-----------------------------------------")
                for staff in staff_manager:
                    print(f"{staff["id"]:<6} | {staff["name"]:<15} | {staff["salary"]:<12}")
        elif choice == 3:
            staff_id = int(input("\nNhập ID nhân viên cần tìm kiếm: "))
            found = False
            for staff in staff_manager:
                if staff["id"] == staff_id:
                    found = True
                    print(f"\n{'ID':<6} | {'TÊN NHÂN VIÊN':<15} | {'MỨC LƯƠNG':<12}")
                    print("-----------------------------------------")
                    print(f"{staff["id"]:<6} | {staff["name"]:<15} | {staff["salary"]:<12}")
                    break
            if not found:
                print(f"\nKhông tìm thấy nhân viên có ID [{staff_id}]!")
        elif choice == 4:
            delete_id = int(input("\nNhập ID nhân viên cần xóa: "))
            found = False
            for staff in staff_manager:
                if staff["id"] == delete_id:
                    found = True
                    staff_manager.remove(staff)
                    print(f"Đã xóa nhân viên ID [{delete_id}] thành công!")
                    break
            if not found:
                print("\nKhông tìm thấy nhân viên để xóa!")
        elif choice == 5:
            print("\nThoát chương trình!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
    except ValueError:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
