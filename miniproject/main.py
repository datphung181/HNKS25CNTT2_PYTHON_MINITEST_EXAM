from product_manager import ProductManager
from utils import show_menu
from product import Product

manager = ProductManager()

manager.products.append(Product("SP001", "Laptop Dell", 15000000, 3, 2000000))

manager.products.append(Product("SP002", "Chuột Logitech", 350000, 20, 500000))

manager.products.append(Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000))

manager.products.append(Product("SP004", "Màn hình Samsung", 4500000, 5, 0))

manager.products.append(Product("SP005", "Tai nghe Sony", 2500000, 1, 0))

while True:
    show_menu()

    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_product()
        case "3":
            manager.update_product()
        case "4":
            manager.delete_product()
        case "5":
            manager.search_product()
        case "6":
            manager.statistics()
        case "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")