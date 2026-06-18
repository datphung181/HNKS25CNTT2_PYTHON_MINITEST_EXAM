class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = max(revenue, 0)

    def classify_revenue(self):
        revenue = self.total_revenue

        if revenue < 5_000_000:
            self.revenue_type = "Thấp"
        elif revenue < 20_000_000:
            self.revenue_type = "Trung bình"
        elif revenue < 50_000_000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"