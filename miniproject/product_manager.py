from product import Product
from utils import input_float, input_int
from tabulate import tabulate

class ProductManager:
    def __init__(self):
        self.products = []

    def find_by_id(self, product_id):
        for product in self.products:
            if product.id.lower() == product_id.lower():
                return product
        return None

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return

        table = []

        for product in self.products:
            table.append([
                product.id,
                product.name,
                f"{product.price:,.0f}",
                product.quantity_sold,
                f"{product.discount:,.0f}",
                f"{product.total_revenue:,.0f}",
                product.revenue_type
            ])

        headers = [
            "Mã SP",
            "Tên sản phẩm",
            "Giá bán",
            "SL bán",
            "Giảm giá",
            "Doanh thu",
            "Loại"
        ]

        print(tabulate(table, headers=headers, tablefmt="grid"))

    def add_product(self):
        while True:
            product_id = input("Nhập mã sản phẩm: ").strip()

            if not product_id:
                print("Mã sản phẩm không được rỗng!")
                continue

            if self.find_by_id(product_id):
                print("Mã sản phẩm đã tồn tại!")
                continue

            break

        while True:
            name = input("Nhập tên sản phẩm: ").strip()

            if not name:
                print("Tên sản phẩm không được rỗng!")
                continue

            break

        price = input_float("Nhập giá bán: ")
        quantity_sold = input_int("Nhập số lượng đã bán: ")
        discount = input_float("Nhập giảm giá: ")

        product = Product(
            product_id,
            name,
            price,
            quantity_sold,
            discount
        )

        self.products.append(product)
        print("Thêm sản phẩm thành công.")

    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()

        product = self.find_by_id(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        product.price = input_float("Nhập giá bán mới: ")
        product.quantity_sold = input_int("Nhập số lượng đã bán mới: ")
        product.discount = input_float("Nhập giảm giá mới: ")

        product.calculate_revenue()
        product.classify_revenue()

        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip()

        product = self.find_by_id(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        choice = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().lower()

        if choice == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif choice == "n":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return

        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()

        results = []

        for product in self.products:
            if keyword in product.name.lower():
                results.append(product)

        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        table = []

        for product in results:
            table.append([
                product.id,
                product.name,
                f"{product.price:,.0f}",
                product.quantity_sold,
                f"{product.discount:,.0f}",
                f"{product.total_revenue:,.0f}",
                product.revenue_type
            ])

        headers = [
            "Mã SP",
            "Tên sản phẩm",
            "Giá bán",
            "SL bán",
            "Giảm giá",
            "Doanh thu",
            "Loại"
        ]

        print(tabulate(table, headers=headers, tablefmt="grid"))

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        stats = {
            "Thấp": 0,
            "Trung bình": 0,
            "Khá": 0,
            "Cao": 0
        }

        for product in self.products:
            stats[product.revenue_type] += 1

        print(f'{"Phân loại":<20}{"Số lượng":<10}')

        for revenue_type, quantity in stats.items():
            print(f'{revenue_type:<20}{quantity:<10}')