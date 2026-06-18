def input_float(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Giá trị phải lớn hơn hoặc bằng 0!")
                continue

            return value
        except ValueError:
            print("Dữ liệu không hợp lệ!")


def input_int(message, min_value=0, max_value=10000):
    while True:
        try:
            value = int(input(message))

            if value < min_value or value > max_value:
                print(f"Giá trị phải từ {min_value} đến {max_value}!")
                continue

            return value
        except ValueError:
            print("Dữ liệu không hợp lệ!")


def show_menu():
    print(f'''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
======================================
''')