# =====================================
# CHƯƠNG TRÌNH CHẤM CÔNG NHÂN VIÊN
# =====================================

# Vòng lặp cho phép chạy lại chương trình
while True:

    # Nhập số lượng nhân viên
    employee_count = int(
        input("Nhập số lượng nhân viên: ")
    )

    # Dùng for để nhập từng nhân viên
    for employee_number in range(1, employee_count + 1):

        print("\nNhân viên", employee_number)

        # Nhập tên nhân viên
        employee_name = input("Tên nhân viên: ")

        # Nhập số ngày đi làm
        working_days = int(
            input("Số ngày đi làm: ")
        )

        # Hiển thị thông tin
        print("\nThông tin nhân viên:")

        print("Tên:", employee_name)

        print("Số ngày đi làm:", working_days)

        # Đánh giá chuyên cần
        if working_days < 20:

            print("Cần cải thiện chuyên cần")

        else:

            print("Nhân viên chuyên cần tốt")

    # Hỏi tiếp tục hay không
    continue_program = input(
        "\nTiếp tục chương trình? (y/n): "
    )

    # Nếu nhập n thì kết thúc
    if continue_program == "n":

        print("Chương trình kết thúc")

        break