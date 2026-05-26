raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:

    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choice:

        case 1:
            print(raw_data)

        case 2:

            employees = raw_data.split("|")

            for emp in employees:

                data = emp.split(";")

                emp_id = data[0].strip().upper()

                full_name = data[1].strip().title()

                phone = data[2].strip().replace("-", "")

                department = data[3].strip().upper()

                print("\nMã nhân viên:", emp_id)
                print("Họ tên:", full_name)
                print("Phòng ban:", department)

                if phone.isdigit():

                    hidden_phone = "******" + phone[-4:]

                    print("Số điện thoại:", hidden_phone)

                else:
                    print("Số điện thoại: Invalid Format")

        case 3:

            search_id = input("Nhập mã nhân viên cần tìm: ")

            search_id = search_id.strip().upper()

            employees = raw_data.split("|")

            found = False

            for emp in employees:

                data = emp.split(";")

                emp_id = data[0].strip().upper()

                full_name = data[1].strip().title()

                phone = data[2].strip()

                department = data[3].strip().upper()

                if emp_id == search_id:

                    print("\n===== THÔNG TIN NHÂN VIÊN =====")
                    print("Mã nhân viên:", emp_id)
                    print("Họ tên:", full_name)
                    print("Số điện thoại:", phone)
                    print("Phòng ban:", department)

                    found = True
                    break

            if found == False:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Nhập không hợp lệ")