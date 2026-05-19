

for employee_number in range(1, 4):
    employee_id = input('nhập mã nhân viên: ')
    full_name = input('nhap ho ten nhân viên: ')
    department = input('nhap phòng ban: ')

    if employee_id.strip() == "" or full_name.strip() == "":
        print('Cảnh báo ! dữ liệu hoặc tên ko hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này . ')
        continue
    else:
        print('phiếu hồ sơ điện tử')
        print(f'mã nhân viên: {employee_id}')
        print(f'họ tên : {full_name}')
        print(f'phong ban: {department}')

print('đã hoàn thành thông tin 3 người. chương trình kết thúc tại đây !')